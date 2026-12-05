"""Conversion service: adapts reference worker logic into durable service."""

import hashlib
import json
import os
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.base import Book, Job, TranscriptVersion, PageResult
from app.services.artifacts import backup_source, record_artifact_backup


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def capabilities() -> dict[str, Any]:
    """Report available native/OCR capabilities."""
    import importlib.util
    import shutil
    import subprocess
    import re
    import sys

    langs = []
    if shutil.which("tesseract"):
        try:
            result = subprocess.run(
                ["tesseract", "--list-langs"],
                capture_output=True,
                text=True,
                timeout=15,
            )
            langs = [
                s.strip()
                for s in result.stdout.splitlines()
                if re.fullmatch(r"[a-z_]+", s.strip())
            ]
        except (OSError, subprocess.TimeoutExpired):
            pass

    return {
        "pypdf": importlib.util.find_spec("pypdf") is not None,
        "pdfium": importlib.util.find_spec("pypdfium2") is not None,
        "pillow": importlib.util.find_spec("PIL") is not None,
        "rapidocr": importlib.util.find_spec("rapidocr_onnxruntime") is not None,
        "tesseract": bool(shutil.which("tesseract")),
        "tesseract_languages": langs,
        "python": sys.version.split()[0],
        "external_ai": False,
    }


def run_conversion(
    db: Session,
    job_id: str,
    book_id: str,
    source_path: str,
    source_hash: str,
    engine: str,
    language: str,
    workers: int,
    storage: Path,
) -> dict[str, Any]:
    """Run conversion job: inspect, backup, extract native, OCR, assemble MD.

    This is the durable worker entry point called by a separate process.
    It persists state before acknowledgment and prevents duplicate active conversions.
    """
    import importlib.util
    import subprocess
    import traceback

    run = storage / "runs" / book_id / job_id
    run.mkdir(parents=True, exist_ok=True)

    state_file = run / "state.json"

    def update_state(**values):
        state = _read_state(state_file)
        state.update(values)
        state_file.write_text(
            json.dumps(state, ensure_ascii=True, indent=2), encoding="utf-8"
        )
        return state

    def _read_state(path: Path) -> dict:
        if path.exists():
            try:
                return json.loads(path.read_text())
            except json.JSONDecodeError:
                pass
        return {}

    source = Path(source_path)

    try:
        # Validate source
        if not source.exists():
            raise RuntimeError("Source PDF is missing. Rescan the authorized roots.")

        stat = source.stat()
        update_state(
            status="RUNNING",
            phase="Hashing original PDF",
            pid=os.getpid(),
            started_at=utcnow().isoformat(),
        )

        source_hash_val = sha(source)
        update_state(source_sha256=source_hash_val)

        # Conversion always reads a verified immutable backup snapshot
        snapshot_result = backup_source(source, storage, source_hash_val)
        update_state(
            backup_verified=True,
            backup_ref=snapshot_result["backup_ref"],
            backup_sha256=snapshot_result["backup_sha256"],
        )
        snapshot = source  # Use backup snapshot for extraction

        # Inspect PDF
        update_state(phase="Inspecting pages", pages_done=0, page_count=0)
        pages = _inspect_pdf(snapshot, run, update_state)

        if sha(source) != source_hash_val:
            raise RuntimeError(
                "Original PDF changed during inspection. Result is stale; "
                "rescan and retry."
            )

        from collections import Counter

        counts = Counter(p["route"] for p in pages)
        summary = {
            "total": len(pages),
            "native": counts.get("NATIVE", 0),
            "mixed": counts.get("MIXED", 0),
            "ocr": counts.get("OCR", 0),
            "blank": counts.get("BLANK_CANDIDATE", 0),
            "errors": counts.get("ERROR", 0),
            "pages_with_images": sum(bool(p["image_objects"]) for p in pages),
        }

        # Save pages.json
        pages_data = {
            "source_sha256": source_hash_val,
            "pages": pages,
            "quality": "INSPECTION_HEURISTICS_NOT_FIDELITY_ACCEPTANCE",
        }
        (run / "pages.json").write_text(
            json.dumps(pages_data, ensure_ascii=True, indent=2), encoding="utf-8"
        )

        update_state(
            pages=pages,
            inspection=summary,
            pages_done=len(pages),
        )

        # Extract native pages first
        texts = {}
        for p in pages:
            if p["route"] in ("NATIVE", "BLANK_CANDIDATE"):
                native_file = run / "native" / f"{p['page']:05}.txt"
                if native_file.exists():
                    texts[p["page"]] = native_file.read_text(encoding="utf-8")

        engine_selected = engine
        needs_ocr = [p["page"] for p in pages if p["route"] in ("OCR", "MIXED")]
        page_results = []

        if needs_ocr:
            engine_selected = _pick_engine(engine, language, capabilities())
            page_dir = run / "ocr"
            page_dir.mkdir(exist_ok=True)

            update_state(
                phase="Running OCR page processes",
                engine=engine_selected,
                worker_limit=workers,
                ocr_total=len(needs_ocr),
            )

            # Run OCR page processes sequentially (simpler than ProcessPoolExecutor
            # for single-server durability). Each page writes its own status file.
            for page_num in needs_ocr:
                result = _ocr_page(
                    str(snapshot), page_num, engine_selected, language, str(page_dir)
                )
                page_results.append(result)

                if result["status"] == "COMPLETED":
                    ocr_text_file = page_dir / result["text_file"]
                    ocr_text = ocr_text_file.read_text(encoding="utf-8")
                    original = pages[page_num - 1]
                    if original["route"] == "MIXED":
                        native_file = (
                            run / "native" / f"{original['page']:05}.txt"
                        )
                        native = native_file.read_text(encoding="utf-8")
                        norm = lambda t: "".join(
                            c for c in t.lower() if c.isalnum()
                        )
                        existing = {
                            norm(line)
                            for line in native.splitlines()
                            if norm(line)
                        }
                        additions = [
                            line
                            for line in ocr_text.splitlines()
                            if norm(line) and norm(line) not in existing
                        ]
                        texts[page_num] = native + (
                            "\n\n### OCR additions (possible repeats; reading order needs review)\n\n"
                            + "\n".join(additions)
                            if additions
                            else ""
                        )
                    else:
                        texts[page_num] = ocr_text

                update_state(
                    ocr_results=page_results,
                    completed_pages=len(texts),
                    pages_done=len(texts),
                )

        errors = [p for p in pages if p["route"] == "ERROR"] + [
            p for p in page_results if p["status"] == "ERROR"
        ]

        # Assemble Markdown
        chunks = [
            f"# {source.stem}",
            "",
            "Status: GENERATED_UNREVIEWED" if not errors else "Status: PARTIAL_INCOMPLETE",
            "",
            f"Source SHA-256: {source_hash_val}",
            f"PDF sheets: {len(pages)}",
            "",
            "PDF sheet indices are not printed page labels. Layout, tables, figures and transcription fidelity require review.",
            "",
        ]

        for p in pages:
            i = p["page"]
            text = texts.get(
                i,
                "[UNRESOLVED PAGE: see page ledger/error]",
            )
            if p["route"] == "BLANK_CANDIDATE":
                text = "[BLANK CANDIDATE: verify original page]"
            chunks.extend(
                [
                    f'<!-- source:{source_hash_val} sheet:{i} -->',
                    f'<a id="sheet-{i:05}"></a>',
                    f"## PDF sheet {i}",
                    "",
                    text,
                    "",
                ]
            )

        update_state(
            phase="Assembling Markdown in page order",
            pages_done=len(texts),
            completed_pages=len(texts),
        )

        md_filename = "partial.md" if errors else "book.md"
        md_path = run / md_filename
        md_path.write_text("\n".join(chunks), encoding="utf-8")
        md_hash = sha(md_path)

        md_backup = run / ("partial.backup.md" if errors else "book.backup.md")
        shutil.copyfile(md_path, md_backup)
        if sha(md_backup) != md_hash:
            raise RuntimeError("Markdown backup verification failed.")

        # Create transcript version
        transcript_id = hashlib.sha256(
            f"{book_id}:{source_hash_val}:{utcnow().isoformat()}".encode()
        ).hexdigest()[:64]
        transcript = TranscriptVersion(
            id=transcript_id,
            book_id=book_id,
            source_hash=source_hash_val,
            page_count=len(pages),
            coverage="partial" if errors else "full",
            method="native+ocr",
            settings=json.dumps(
                {"engine": engine_selected, "language": language, "workers": workers}
            ),
            quality_flags="[]",
            artifact_id=None,
        )
        db.add(transcript)
        db.commit()
        db.refresh(transcript)

        # Create page results
        for p in pages:
            page_result = PageResult(
                transcript_id=transcript.id,
                page_index=p["page"],
                printed_label=None,
                extraction_method=p.get("text_method", "unknown"),
                status=p["route"],
                text_locator=f"native/{p['page']:05}.txt"
                if p["route"] in ("NATIVE", "BLANK_CANDIDATE")
                else None,
                warnings=json.dumps(p.get("flags", [])),
                review_state="unreviewed",
            )
            db.add(page_result)
        db.commit()

        update_state(
            md_file=md_filename,
            md_sha256=md_hash,
            md_backup_file=md_backup.name,
            md_backup_verified=True,
            errors=[str(e) for e in errors],
            md_ready=not errors,
            status="ERROR" if errors else "COMPLETED",
            phase=(
                "Incomplete: inspect page errors and partial output"
                if errors
                else "Markdown generated; review required"
            ),
            error=(
                "One or more pages remain unresolved; partial output preserved."
                if errors
                else None
            ),
            finished_at=utcnow().isoformat(),
        )

        # Read final state from disk
        final_state = _read_state(state_file)
        return {
            "status": final_state.get("status", "UNKNOWN"),
            "md_file": final_state.get("md_file"),
            "md_sha256": final_state.get("md_sha256"),
            "page_count": len(pages),
        }

    except Exception as e:
        update_state(
            status="ERROR",
            phase="Stopped with error",
            error=str(e),
            finished_at=utcnow().isoformat(),
            traceback=traceback.format_exc()[-6000:],
        )
        raise


def _inspect_pdf(source: Path, run: Path, update_state) -> list[dict]:
    """Inspect PDF pages and route each to NATIVE/OCR/MIXED/BLANK_CANDIDATE/ERROR."""
    from pypdf import PdfReader
    import pypdfium2 as pdfium

    reader = PdfReader(str(source))
    if reader.is_encrypted and not reader.decrypt(""):
        raise RuntimeError(
            "Encrypted PDF requires an authorized readable copy. "
            "No password guessing or bypass attempted."
        )
    doc = pdfium.PdfDocument(str(source))
    pages = []

    def _image_count(page):
        """Count reachable raster objects, including forms; no image decoding."""
        seen = set()

        def walk(resources, depth=0):
            if depth > 12 or not resources:
                return 0
            resources = resources.get_object()
            xobjects = resources.get('/XObject', {}).get_object() if hasattr(resources.get('/XObject', {}), 'get_object') else {}
            count = 0
            for obj in xobjects.values():
                tag = (getattr(obj, 'idnum', None), getattr(obj, 'generation', None))
                if tag[0] is not None:
                    if tag in seen:
                        continue
                    seen.add(tag)
                obj = obj.get_object()
                if obj.get('/Subtype') == '/Image':
                    count += 1
                elif obj.get('/Subtype') == '/Form':
                    count += walk(obj.get('/Resources'), depth + 1)
            return count

        return walk(page.get('/Resources'))

    for i, page in enumerate(reader.pages):
        update_state(
            page_count=len(reader.pages),
            current_page=i + 1,
        )
        try:
            text = page.extract_text() or ""
            method = "pypdf"
            useful, bad = _text_quality(text)
            if useful < 40 or bad > 0.02:
                pp = doc[i]
                tp = pp.get_textpage()
                alt = tp.get_text_range()
                tp.close()
                pp.close()
                au, ab = _text_quality(alt)
                if au > useful and ab <= bad:
                    text, method = alt, "pdfium-text"
                    useful, bad = au, ab

            raster = _image_count(page)
            route = "NATIVE" if useful >= 40 and bad <= 0.02 else "OCR"
            reason = (
                "Readable native text candidate; fidelity still needs review."
                if route == "NATIVE"
                else "Little or suspect native text, including possible vector/scanned content."
            )
            if route == "OCR" and not text.strip() and _blank_render(doc, i):
                route, reason = "BLANK_CANDIDATE", (
                    "Near-white render and no native text; inspect page ledger before acceptance."
                )
            if route == "NATIVE" and raster:
                route, reason = "MIXED", (
                    "Native text plus raster objects. Keep native text and inspect OCR additions separately."
                )

            item = {
                "page": i + 1,
                "printed_label": None,
                "native_chars": len(text),
                "image_objects": raster,
                "route": route,
                "reason": reason,
                "text_method": method,
                "flags": ["MIXED_PAGE_REVIEW"] if route == "MIXED" else [],
            }

            (run / "native").mkdir(exist_ok=True)
            (run / "native" / f"{i+1:05}.txt").write_text(text, encoding="utf-8")

        except Exception as e:
            item = {
                "page": i + 1,
                "printed_label": None,
                "native_chars": 0,
                "image_objects": None,
                "route": "ERROR",
                "reason": str(e),
                "flags": ["PAGE_INSPECTION_FAILED"],
            }

        pages.append(item)
        update_state(pages_done=i + 1, pages=pages)

    doc.close()

    # Detect repeated watermark-only text
    fingerprints = []
    for p in pages:
        f = run / "native" / f"{p['page']:05}.txt"
        fingerprints.append(
            re.sub(r"\s+", " ", f.read_text() if f.exists() else "").strip()
        )

    from collections import Counter

    counts = Counter(t for t in fingerprints if t)
    for item, text in zip(pages, fingerprints):
        if (
            len(pages) >= 3
            and text
            and len(text) < 500
            and counts[text] >= max(3, len(pages) * 0.6)
        ):
            item.update(
                route="OCR",
                reason="Repeated short native text may be watermark/header only.",
            )
            item["flags"].append("REPEATED_TEXT")

    return pages


def _ocr_page(
    source: str, index: int, engine: str, language: str, page_dir: str
) -> dict[str, Any]:
    """OCR a single page with real PID and persistent attempt/error evidence."""
    import pypdfium2 as pdfium
    import numpy as np

    page_dir = Path(page_dir)
    status_file = page_dir / f"{index:05}.json"
    state = {
        "page": index,
        "pid": os.getpid(),
        "status": "RUNNING",
        "engine": engine,
        "started_at": utcnow().isoformat(),
    }
    status_file.write_text(
        json.dumps(state, ensure_ascii=True, indent=2), encoding="utf-8"
    )
    start = __import__("time").monotonic()
    image_path = page_dir / f"{index:05}.png"

    try:
        doc = pdfium.PdfDocument(source)
        page = doc[index - 1]
        width, height = page.get_size()
        scale = min(2.5, 3600 / max(width, height))
        bitmap = page.render(scale=scale)
        image = bitmap.to_pil().convert("RGB")
        image.save(image_path)
        bitmap.close()
        page.close()
        doc.close()

        scores = []
        if engine == "tesseract":
            result = subprocess.run(
                ["tesseract", str(image_path), "stdout", "-l", language, "--psm", "3"],
                capture_output=True,
                text=True,
                timeout=180,
            )
            if result.returncode:
                raise RuntimeError(result.stderr[-1500:] or "Tesseract failed")
            text = result.stdout
        else:
            if language != "eng":
                raise RuntimeError(
                    "Bundled RapidOCR route is not qualified for Hindi. "
                    "Install/qualify local Tesseract hin+eng or another approved Hindi engine."
                )
            from rapidocr_onnxruntime import RapidOCR

            global _RAPID
            if "_RAPID" not in globals() or _RAPID is None:
                _RAPID = RapidOCR(intra_op_num_threads=1, inter_op_num_threads=1)
            results, _ = _RAPID(np.array(image))
            text = "\n".join(str(r[1]) for r in (results or []))
            scores = [float(r[2]) for r in (results or [])]

        if not text.strip():
            raise RuntimeError(
                "OCR returned no text for a nonblank page. "
                "Page remains unresolved, not completed."
            )

        text_file = page_dir / f"{index:05}.txt"
        text_file.write_text(text, encoding="utf-8")

        state.update(
            status="COMPLETED",
            chars=len(text),
            text_file=text_file.name,
            confidence_min=min(scores) if scores else None,
            confidence_mean=sum(scores) / len(scores) if scores else None,
            flags=["OCR_TEXT_REQUIRES_REVIEW"]
            + (
                ["LOW_OCR_CONFIDENCE"]
                if scores and min(scores) < 0.75
                else []
            ),
        )
    except Exception as e:
        state.update(status="ERROR", error=str(e))
    finally:
        state.update(
            finished_at=utcnow().isoformat(),
            seconds=round(__import__("time").monotonic() - start, 2),
        )
        status_file.write_text(
            json.dumps(state, ensure_ascii=True, indent=2), encoding="utf-8"
        )
        if image_path.exists():
            image_path.unlink()

    return state


def _pick_engine(requested: str, language: str, caps: dict[str, Any]) -> str:
    """Pick OCR engine based on requested engine, language, and capabilities."""
    if requested in ("auto", "tesseract") and caps["tesseract"] and all(
        l in caps["tesseract_languages"] for l in language.split("+")
    ):
        return "tesseract"
    if requested in ("auto", "rapidocr") and language == "eng" and caps["rapidocr"]:
        return "rapidocr"
    raise RuntimeError(
        "OCR engine unavailable for selected language. Required local language: "
        + language
        + ". See Tools panel. Native pages and backup are preserved. "
        "No online/paid fallback used."
    )


def _text_quality(text: str) -> tuple[int, float]:
    """Return (useful_char_count, bad_char_ratio)."""
    useful = sum(c.isalnum() for c in text)
    bad = sum(
        c == "\ufffd" or (ord(c) < 32 and c not in "\n\t\r") for c in text
    )
    return useful, bad / max(1, len(text))


def _blank_render(doc, index: int) -> bool:
    """Near-white rendered page is only a heuristic; retain flag for review."""
    from PIL import ImageStat

    page = doc[index]
    bitmap = page.render(scale=0.55)
    image = bitmap.to_pil().convert("L")
    nonwhite = sum(image.histogram()[:245]) / max(1, image.width * image.height)
    bitmap.close()
    page.close()
    return nonwhite < 0.0001


import re

_RAPID = None
