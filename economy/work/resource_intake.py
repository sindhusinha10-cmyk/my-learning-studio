#!/usr/bin/env python3
"""Inventory deposited Economy resources without mutating the manifest.

The tool is the executable first step for WU-E0. It scans a resource
folder, hashes every non placeholder file, compares actual files with
RESOURCE-MANIFEST-01.tsv, samples PDF text layers and writes a candidate
intake report. It never marks a resource as deposited and never edits the
canonical manifest. Bibliographic identity, permitted use and chapter
mapping remain human verified fields.

PDF sampling uses PyMuPDF when it is installed and otherwise pypdf. The
repository follows the existing project pattern of keeping those packages
outside the repository, for example:

    python3 -m venv /tmp/econ-vp
    /tmp/econ-vp/bin/pip install pymupdf pypdf
    /tmp/econ-vp/bin/python economy/work/resource_intake.py --check-manifest

When no PDF engine is available the report says UNKNOWN_NO_PDF_ENGINE.
It must never call such a file image based merely because extraction was
not attempted.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Iterable, Sequence


EXPECTED_MANIFEST_HEADERS = [
    "resource_id", "deposit_status", "file_path", "file_sha256", "title",
    "author", "publisher", "edition", "publication_year", "isbn",
    "page_count", "ocr_status", "ocr_sample_pages", "chapter_map_status",
    "permitted_use", "primary_display_range", "source_class", "reviewer",
    "last_verified", "notes",
]

REPORT_HEADERS = [
    "inventory_id", "resource_id", "resource_id_basis", "file_path",
    "file_name", "extension", "size_bytes", "sha256",
    "manifest_deposit_status", "manifest_sha256", "hash_status",
    "page_count", "metadata_title", "metadata_author", "pdf_engine",
    "sample_pages", "sample_text_pages", "sample_total_chars",
    "sample_total_words", "text_layer_class", "ocr_status_candidate",
    "next_action", "issues",
]

TEXT_EXTENSIONS = {
    ".csv", ".htm", ".html", ".json", ".md", ".text", ".tsv", ".txt", ".xml",
}
CHECK_ISSUES = {
    "HASH_MISMATCH",
    "MANIFEST_STATUS_NOT_DEPOSITED",
    "MISSING_DEPOSITED_FILE",
    "PAGE_COUNT_MISMATCH",
    "UNREGISTERED_FILE",
}
STRICT_PDF_CLASSES = {
    "ENCRYPTED_OR_UNREADABLE",
    "EXTRACTION_FAILED",
    "UNKNOWN_NO_PDF_ENGINE",
    "UNREADABLE_EMPTY_PDF",
}


@dataclass
class PdfSample:
    page_number: int
    chars: int
    words: int
    error: str = ""

    @property
    def has_text(self) -> bool:
        return self.chars >= 200 and self.words >= 25


@dataclass
class PdfAnalysis:
    engine: str = "NONE"
    page_count: int | None = None
    metadata_title: str = ""
    metadata_author: str = ""
    encrypted: bool = False
    samples: list[PdfSample] = field(default_factory=list)
    error: str = ""


PdfExtractor = Callable[[Path, int], PdfAnalysis]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def choose_sample_pages(page_count: int, max_samples: int = 15) -> list[int]:
    """Return deterministic one based sample pages across a PDF."""

    if page_count <= 0:
        return []
    candidates = set(range(1, min(page_count, 5) + 1))
    for fraction in (0.10, 0.25, 0.50, 0.75, 0.90):
        candidates.add(max(1, min(page_count, round(page_count * fraction))))
    candidates.update(range(max(1, page_count - 2), page_count + 1))
    pages = sorted(candidates)
    if len(pages) <= max_samples:
        return pages
    # Preserve the opening and closing samples while thinning the middle.
    keep = set(pages[:5] + pages[-3:])
    middle = [page for page in pages if page not in keep]
    slots = max(0, max_samples - len(keep))
    if slots:
        step = max(1, len(middle) // slots)
        keep.update(middle[::step][:slots])
    return sorted(keep)[:max_samples]


def _sample_from_text(page_number: int, text: str) -> PdfSample:
    cleaned = text or ""
    return PdfSample(
        page_number=page_number,
        chars=len(cleaned.strip()),
        words=len(re.findall(r"\S+", cleaned)),
    )


def _extract_with_pymupdf(path: Path, max_samples: int) -> PdfAnalysis:
    try:
        import pymupdf  # type: ignore
    except ImportError:
        import fitz as pymupdf  # type: ignore

    analysis = PdfAnalysis(engine="PyMuPDF")
    try:
        doc = pymupdf.open(path)
    except Exception as exc:  # pragma: no cover: exercised by real bad files
        analysis.error = f"{type(exc).__name__}: {exc}"
        return analysis
    try:
        analysis.page_count = int(doc.page_count)
        metadata = doc.metadata or {}
        analysis.metadata_title = str(metadata.get("title") or "").strip()
        analysis.metadata_author = str(metadata.get("author") or "").strip()
        analysis.encrypted = bool(getattr(doc, "needs_pass", False))
        if analysis.encrypted:
            analysis.error = "PDF requires a password"
            return analysis
        for page_number in choose_sample_pages(analysis.page_count, max_samples):
            try:
                text = doc[page_number - 1].get_text() or ""
                analysis.samples.append(_sample_from_text(page_number, text))
            except Exception as exc:  # pragma: no cover: malformed page path
                analysis.samples.append(
                    PdfSample(page_number, 0, 0, f"{type(exc).__name__}: {exc}")
                )
    finally:
        doc.close()
    return analysis


def _extract_with_pypdf(path: Path, max_samples: int) -> PdfAnalysis:
    from pypdf import PdfReader  # type: ignore

    analysis = PdfAnalysis(engine="pypdf")
    try:
        reader = PdfReader(str(path))
    except Exception as exc:  # pragma: no cover: exercised by real bad files
        analysis.error = f"{type(exc).__name__}: {exc}"
        return analysis
    analysis.page_count = len(reader.pages)
    metadata = reader.metadata or {}
    analysis.metadata_title = str(getattr(metadata, "title", "") or "").strip()
    analysis.metadata_author = str(getattr(metadata, "author", "") or "").strip()
    analysis.encrypted = bool(getattr(reader, "is_encrypted", False))
    if analysis.encrypted:
        try:
            unlocked = reader.decrypt("")
        except Exception:
            unlocked = 0
        if not unlocked:
            analysis.error = "PDF requires a password"
            return analysis
        analysis.encrypted = False
    for page_number in choose_sample_pages(analysis.page_count, max_samples):
        try:
            text = reader.pages[page_number - 1].extract_text() or ""
            analysis.samples.append(_sample_from_text(page_number, text))
        except Exception as exc:  # pragma: no cover: malformed page path
            analysis.samples.append(
                PdfSample(page_number, 0, 0, f"{type(exc).__name__}: {exc}")
            )
    return analysis


def extract_pdf_samples(path: Path, max_samples: int = 15) -> PdfAnalysis:
    """Extract sampled PDF text with the first available supported engine."""

    errors: list[str] = []
    for extractor in (_extract_with_pymupdf, _extract_with_pypdf):
        try:
            return extractor(path, max_samples)
        except ImportError as exc:
            errors.append(str(exc))
            continue
    return PdfAnalysis(
        engine="NONE",
        error="No supported PDF engine installed: " + "; ".join(errors),
    )


def classify_pdf(analysis: PdfAnalysis) -> tuple[str, str, str]:
    """Return text class, OCR candidate status and next action."""

    if analysis.engine == "NONE":
        return (
            "UNKNOWN_NO_PDF_ENGINE",
            "NOT_ASSESSED",
            "Install PyMuPDF or pypdf in the intake environment and rerun",
        )
    if analysis.encrypted or "password" in analysis.error.lower():
        return (
            "ENCRYPTED_OR_UNREADABLE",
            "NOT_ASSESSED",
            "Supply an unprotected copy or an authorised password record",
        )
    if analysis.page_count in (None, 0):
        return (
            "UNREADABLE_EMPTY_PDF",
            "NOT_ASSESSED",
            "Open the file manually and replace it if it is corrupt",
        )
    if analysis.samples and all(sample.error for sample in analysis.samples):
        return (
            "EXTRACTION_FAILED",
            "NOT_ASSESSED",
            "Inspect the PDF encoding and extraction errors before OCR",
        )
    if analysis.error and not analysis.samples:
        return (
            "EXTRACTION_FAILED",
            "NOT_ASSESSED",
            "Inspect the PDF manually before deciding whether OCR is required",
        )
    if not analysis.samples:
        return (
            "UNREADABLE_EMPTY_PDF",
            "NOT_ASSESSED",
            "Open the file manually and replace it if it is corrupt",
        )
    readable = sum(sample.has_text for sample in analysis.samples)
    ratio = readable / len(analysis.samples)
    if ratio >= 0.80:
        return (
            "TEXT_NATIVE",
            "NOT_REQUIRED",
            "Extract the table of contents and map internal chapters",
        )
    if ratio >= 0.30:
        return (
            "MIXED",
            "SAMPLE_OCR_REQUIRED",
            "Build a page level text map and OCR only failed page ranges",
        )
    return (
        "IMAGE_BASED",
        "OCR_REQUIRED",
        "OCR a bounded sample, proof it, then decide the full OCR range",
    )


def load_manifest(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        if reader.fieldnames != EXPECTED_MANIFEST_HEADERS:
            raise ValueError("resource manifest headers do not match the frozen schema")
        return [dict(row) for row in reader]


def _display_path(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return str(path)


def _normalise_manifest_path(value: str) -> str:
    return value.strip().replace("\\", "/").lstrip("./")


def _text_file_counts(path: Path) -> tuple[int, int]:
    text = path.read_text(encoding="utf-8", errors="ignore")
    return len(text.strip()), len(re.findall(r"\S+", text))


def build_inventory(
    root: Path,
    resource_root: Path,
    manifest_rows: Sequence[dict[str, str]],
    pdf_extractor: PdfExtractor = extract_pdf_samples,
    max_sample_pages: int = 15,
) -> tuple[list[dict[str, str]], dict[str, object]]:
    root = root.resolve()
    resource_root = resource_root.resolve()
    manifest_by_path: dict[str, dict[str, str]] = {}
    for row in manifest_rows:
        file_path = _normalise_manifest_path(row.get("file_path", ""))
        if file_path:
            manifest_by_path[file_path] = row

    empty_slots = [
        row.get("resource_id", "")
        for row in manifest_rows
        if not _normalise_manifest_path(row.get("file_path", ""))
        and row.get("deposit_status") != "DEPOSITED"
    ]
    empty_slot_iter = iter(empty_slots)

    actual_files: list[Path] = []
    ignored_placeholders = 0
    if resource_root.exists():
        for path in sorted(p for p in resource_root.rglob("*") if p.is_file()):
            if path.name == ".gitkeep":
                ignored_placeholders += 1
                continue
            actual_files.append(path)

    rows: list[dict[str, str]] = []
    seen_manifest_paths: set[str] = set()
    for index, path in enumerate(actual_files, start=1):
        display_path = _display_path(path, root)
        manifest = manifest_by_path.get(display_path)
        if manifest:
            seen_manifest_paths.add(display_path)
            resource_id = manifest.get("resource_id", "")
            resource_basis = "MATCHED_FILE_PATH"
        else:
            resource_id = next(empty_slot_iter, "")
            resource_basis = "SUGGESTED_EMPTY_SLOT" if resource_id else "NONE"

        digest = sha256_file(path)
        manifest_hash = (manifest or {}).get("file_sha256", "").strip()
        issues: list[str] = []
        if not manifest:
            issues.append("UNREGISTERED_FILE")
        elif manifest.get("deposit_status") != "DEPOSITED":
            issues.append("MANIFEST_STATUS_NOT_DEPOSITED")
        if manifest_hash:
            hash_status = "MATCH" if manifest_hash.lower() == digest.lower() else "MISMATCH"
            if hash_status == "MISMATCH":
                issues.append("HASH_MISMATCH")
        else:
            hash_status = "NOT_RECORDED"

        page_count = ""
        metadata_title = ""
        metadata_author = ""
        pdf_engine = "NONE"
        sample_pages = ""
        sample_text_pages = ""
        sample_chars = ""
        sample_words = ""
        extension = path.suffix.lower()
        if extension == ".pdf":
            analysis = pdf_extractor(path, max_sample_pages)
            text_class, ocr_candidate, next_action = classify_pdf(analysis)
            page_count = "" if analysis.page_count is None else str(analysis.page_count)
            metadata_title = analysis.metadata_title
            metadata_author = analysis.metadata_author
            pdf_engine = analysis.engine
            sample_pages = ";".join(str(s.page_number) for s in analysis.samples)
            sample_text_pages = str(sum(s.has_text for s in analysis.samples))
            sample_chars = str(sum(s.chars for s in analysis.samples))
            sample_words = str(sum(s.words for s in analysis.samples))
            if analysis.error:
                issues.append("PDF_EXTRACTION_NOTE")
            manifest_page_count = (manifest or {}).get("page_count", "").strip()
            if manifest_page_count and page_count and manifest_page_count != page_count:
                issues.append("PAGE_COUNT_MISMATCH")
        elif extension in TEXT_EXTENSIONS:
            chars, words = _text_file_counts(path)
            text_class = "TEXT_FILE"
            ocr_candidate = "NOT_REQUIRED"
            next_action = "Verify identity and map the document structure"
            sample_chars = str(chars)
            sample_words = str(words)
        else:
            text_class = "BINARY_NOT_PDF"
            ocr_candidate = "NOT_ASSESSED"
            next_action = "Verify the file type and permitted use manually"

        rows.append(
            {
                "inventory_id": f"RI-{index:03d}",
                "resource_id": resource_id,
                "resource_id_basis": resource_basis,
                "file_path": display_path,
                "file_name": path.name,
                "extension": extension,
                "size_bytes": str(path.stat().st_size),
                "sha256": digest,
                "manifest_deposit_status": (manifest or {}).get("deposit_status", ""),
                "manifest_sha256": manifest_hash,
                "hash_status": hash_status,
                "page_count": page_count,
                "metadata_title": metadata_title,
                "metadata_author": metadata_author,
                "pdf_engine": pdf_engine,
                "sample_pages": sample_pages,
                "sample_text_pages": sample_text_pages,
                "sample_total_chars": sample_chars,
                "sample_total_words": sample_words,
                "text_layer_class": text_class,
                "ocr_status_candidate": ocr_candidate,
                "next_action": next_action,
                "issues": ";".join(sorted(set(issues))),
            }
        )

    next_index = len(rows) + 1
    for manifest in manifest_rows:
        file_path = _normalise_manifest_path(manifest.get("file_path", ""))
        if manifest.get("deposit_status") != "DEPOSITED" or not file_path:
            continue
        if file_path in seen_manifest_paths or (root / file_path).exists():
            continue
        rows.append(
            {
                "inventory_id": f"RI-{next_index:03d}",
                "resource_id": manifest.get("resource_id", ""),
                "resource_id_basis": "MATCHED_FILE_PATH",
                "file_path": file_path,
                "file_name": Path(file_path).name,
                "extension": Path(file_path).suffix.lower(),
                "size_bytes": "",
                "sha256": "",
                "manifest_deposit_status": manifest.get("deposit_status", ""),
                "manifest_sha256": manifest.get("file_sha256", ""),
                "hash_status": "NOT_APPLICABLE",
                "page_count": manifest.get("page_count", ""),
                "metadata_title": manifest.get("title", ""),
                "metadata_author": manifest.get("author", ""),
                "pdf_engine": "NONE",
                "sample_pages": "",
                "sample_text_pages": "",
                "sample_total_chars": "",
                "sample_total_words": "",
                "text_layer_class": "MISSING_FILE",
                "ocr_status_candidate": manifest.get("ocr_status", ""),
                "next_action": "Deposit the file at the manifest path or correct the manifest",
                "issues": "MISSING_DEPOSITED_FILE",
            }
        )
        next_index += 1

    issue_counts: Counter[str] = Counter()
    for row in rows:
        issue_counts.update(issue for issue in row["issues"].split(";") if issue)
    class_counts = Counter(row["text_layer_class"] for row in rows)
    summary: dict[str, object] = {
        "actual_files": len(actual_files),
        "ignored_placeholder_files": ignored_placeholders,
        "inventory_rows": len(rows),
        "manifest_rows": len(manifest_rows),
        "matched_files": sum(
            row["resource_id_basis"] == "MATCHED_FILE_PATH"
            and row["text_layer_class"] != "MISSING_FILE"
            for row in rows
        ),
        "unregistered_files": issue_counts.get("UNREGISTERED_FILE", 0),
        "missing_deposited_files": issue_counts.get("MISSING_DEPOSITED_FILE", 0),
        "hash_mismatches": issue_counts.get("HASH_MISMATCH", 0),
        "text_layer_classes": dict(sorted(class_counts.items())),
        "issues": dict(sorted(issue_counts.items())),
    }
    return rows, summary


def write_tsv(path: Path, rows: Iterable[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=REPORT_HEADERS, delimiter="\t", lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


def write_markdown(path: Path, rows: Sequence[dict[str, str]], summary: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Economy Resource Intake Report",
        "",
        "This report is a candidate intake record. It does not mark a file as",
        "deposited and does not verify bibliography, licence or chapter mapping.",
        "",
        "## Summary",
        "",
        "| Measure | Count |",
        "|---|---:|",
    ]
    for key in (
        "actual_files", "ignored_placeholder_files", "inventory_rows",
        "manifest_rows", "matched_files", "unregistered_files",
        "missing_deposited_files", "hash_mismatches",
    ):
        lines.append(f"| {key} | {summary.get(key, 0)} |")
    lines.extend(
        [
            "",
            "## Files",
            "",
            "| ID | Resource | File | Class | Pages | Hash | Issues |",
            "|---|---|---|---|---:|---|---|",
        ]
    )
    for row in rows:
        file_label = row["file_path"].replace("|", "/")
        lines.append(
            "| {inventory_id} | {resource_id} | `{file}` | {klass} | {pages} | "
            "{hash_status} | {issues} |".format(
                inventory_id=row["inventory_id"],
                resource_id=row["resource_id"] or "UNASSIGNED",
                file=file_label,
                klass=row["text_layer_class"],
                pages=row["page_count"] or "",
                hash_status=row["hash_status"],
                issues=row["issues"] or "None",
            )
        )
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def main(argv: Sequence[str] | None = None) -> int:
    default_root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=default_root)
    parser.add_argument("--resource-root", type=Path)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--out-tsv", type=Path)
    parser.add_argument("--out-md", type=Path)
    parser.add_argument("--max-sample-pages", type=int, default=15)
    parser.add_argument("--check-manifest", action="store_true")
    parser.add_argument("--strict-pdf", action="store_true")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    resource_root = (args.resource_root or root / "economy/resource").resolve()
    manifest_path = (
        args.manifest or root / "economy/research/RESOURCE-MANIFEST-01.tsv"
    ).resolve()
    try:
        manifest_rows = load_manifest(manifest_path)
    except (OSError, ValueError) as exc:
        print(f"RESOURCE INTAKE ERROR: {exc}", file=sys.stderr)
        return 2

    rows, summary = build_inventory(
        root=root,
        resource_root=resource_root,
        manifest_rows=manifest_rows,
        max_sample_pages=max(1, args.max_sample_pages),
    )
    if args.out_tsv:
        write_tsv(args.out_tsv.resolve(), rows)
    if args.out_md:
        write_markdown(args.out_md.resolve(), rows, summary)

    print(json.dumps(summary, indent=2, sort_keys=True))
    issues = {
        issue
        for row in rows
        for issue in row["issues"].split(";")
        if issue
    }
    if args.check_manifest and issues.intersection(CHECK_ISSUES):
        return 1
    if args.strict_pdf and any(
        row["text_layer_class"] in STRICT_PDF_CLASSES for row in rows
    ):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
