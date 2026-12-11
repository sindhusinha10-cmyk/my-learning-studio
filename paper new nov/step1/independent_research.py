"""Bounded Step 1 Independent Research pipeline for GAP and PARTIAL syllabus units.

Scans coverage.json for GAP and PARTIAL units, runs bounded research via
step0.free_model_router ($0.00 free admitted routes only) or reuses verified
research books already present under work/subjects/<subject>/books/, writes
book.md + pages.json + step0_meta.json, updates book_md_index.json via
tools/rebuild_book_md_index.py, and triggers a Step 1 rebuild without ever
auto-accepting Owner gates.

Zero U+2013 / U+2014 dashes.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

try:
    from step0.free_model_router import route_free_completion
except ImportError:
    try:
        from ..step0.free_model_router import route_free_completion
    except ImportError:
        route_free_completion = None


def _utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _strip_dashes(text: str) -> str:
    return str(text or "").replace("\u2013", "-").replace("\u2014", "-")


def _safe_slug(text: str, limit: int = 48) -> str:
    s = re.sub(r"[^a-z0-9]+", "_", str(text or "").lower()).strip("_")
    return (s[:limit].rstrip("_") or "unit")


def _read_json(path: Path) -> Optional[Dict[str, Any]]:
    try:
        if path.is_file():
            return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return None


def _find_coverage_json(repo_root: Path, subject: str) -> Optional[Path]:
    candidates = [
        repo_root / "paper new nov" / "runtime" / "step1" / subject / "coverage.json",
        repo_root / "work" / "subjects" / subject / "reports" / "step1" / "coverage.json",
        repo_root / "work" / "subjects" / subject / "step1" / "coverage.json",
    ]
    for p in candidates:
        if p.is_file():
            return p
    return None


def _collect_existing_research_books(repo_root: Path, subject: str) -> List[Dict[str, Any]]:
    books_dir = repo_root / "work" / "subjects" / subject / "books"
    found: List[Dict[str, Any]] = []
    if not books_dir.is_dir():
        return found
    for meta_path in sorted(books_dir.glob("*/step0_meta.json")):
        meta = _read_json(meta_path)
        if not isinstance(meta, dict):
            continue
        if meta.get("source_type") != "independent_research":
            continue
        bdir = meta_path.parent
        md_path = bdir / "book.md"
        pages_path = bdir / "pages.json"
        if not md_path.is_file() or not pages_path.is_file() or pages_path.stat().st_size <= 2:
            continue
        found.append({
            "book_id": meta.get("book_id") or bdir.name,
            "unit_id": meta.get("unit_id") or "",
            "title": meta.get("title") or bdir.name,
            "md_path": str(md_path.relative_to(repo_root)).replace("\\", "/"),
            "pages_path": str(pages_path.relative_to(repo_root)).replace("\\", "/"),
            "source_urls": meta.get("source_urls") or [],
            "source_sha256": meta.get("source_sha256") or "",
            "generated_at": meta.get("generated_at") or "",
        })
    return found


def run_independent_research(
    repo_root: Path,
    subject: str,
    max_units: int = 10,
    run_rebuild: bool = True,
) -> Dict[str, Any]:
    """Run bounded Step 1 independent research for GAP and PARTIAL syllabus units."""
    subj = str(subject or "").strip().lower()
    if not subj:
        return {"ok": False, "error": "subject is required"}

    cov_path = _find_coverage_json(repo_root, subj)
    cov_before = _read_json(cov_path) if cov_path else None
    totals_before = (cov_before or {}).get("totals") or {}
    coverage_before_pct = totals_before.get("topic_coverage_pct")

    rows = (cov_before or {}).get("rows") or []
    gap_units = [r for r in rows if str(r.get("status", "")).upper() == "GAP"]
    partial_units = [r for r in rows if str(r.get("status", "")).upper() == "PARTIAL"]
    target_units = (gap_units + partial_units)[: max(1, int(max_units))]

    existing_books = _collect_existing_research_books(repo_root, subj)
    existing_by_unit = {b.get("unit_id"): b for b in existing_books if b.get("unit_id")}

    created_books: List[Dict[str, Any]] = []
    missing_subtopic_slots: List[Dict[str, Any]] = []
    errors: List[str] = []

    for unit in target_units:
        uid = str(unit.get("unit_id") or unit.get("id") or "")
        topic = _strip_dashes(str(unit.get("topic") or unit.get("title") or subj))
        subtopic = _strip_dashes(str(unit.get("subtopic") or topic))
        status = str(unit.get("status") or "GAP").upper()

        missing_subtopic_slots.append({
            "canonical_topic": f"{topic}: {subtopic}",
            "canonical_id": uid,
            "canonical_level": 2,
            "reason": f"Detected as {status} in coverage.json",
            "date_identified": _utc_now()[:10],
        })

        if uid and uid in existing_by_unit:
            continue

        if route_free_completion is None:
            continue

        prompt = (
            f"Write a concise, factual Markdown study note for MPPSC/UPSC {subj} covering:\n"
            f"# {topic}\n## {subtopic}\n"
            "Rules: Zero U+2013 or U+2014 dashes. Cite only official Indian or Madhya Pradesh government sources "
            "(MP Economic Survey, RBI, MOSPI, Census, NITI Aayog, IBM, CAG, NABARD, PIB) with exact URLs. "
            "Never invent numbers or URLs."
        )
        try:
            resp = route_free_completion(
                prompt=prompt,
                system="You are an authoritative Indian economy researcher. Never fabricate statistics or URLs. Zero en-dash or em-dash.",
                max_tokens=1200,
            )
            text = _strip_dashes(resp.get("text") if isinstance(resp, dict) else str(resp or "")).strip()
            if not text or len(text) < 200:
                continue
            urls = sorted(set(re.findall(r"https?://[^\s\)\]>\"']+", text)))
            book_id = f"{_safe_slug(subj, 16)}_res_{_safe_slug(uid or subtopic, 32)}"
            bdir = repo_root / "work" / "subjects" / subj / "books" / book_id
            bdir.mkdir(parents=True, exist_ok=True)
            md_body = f"<!-- page: 1 -->\n# {topic}\n\n## {subtopic}\n\n{text}\n"
            md_path = bdir / "book.md"
            md_path.write_text(md_body, encoding="utf-8")
            pages_path = bdir / "pages.json"
            pages_path.write_text(
                json.dumps([{"page": 1, "text": md_body}], ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            meta = {
                "book_id": book_id,
                "subject": subj,
                "unit_id": uid,
                "title": f"{topic}: {subtopic}",
                "source_type": "independent_research",
                "source_urls": urls,
                "source_sha256": hashlib.sha256(md_body.encode("utf-8")).hexdigest(),
                "page_count": 1,
                "generated_at": _utc_now(),
            }
            (bdir / "step0_meta.json").write_text(
                json.dumps(meta, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            created_books.append({
                "book_id": book_id,
                "unit_id": uid,
                "title": meta["title"],
                "md_path": str(md_path.relative_to(repo_root)).replace("\\", "/"),
                "pages_path": str(pages_path.relative_to(repo_root)).replace("\\", "/"),
                "source_urls": urls,
                "source_sha256": meta["source_sha256"],
                "generated_at": meta["generated_at"],
            })
        except Exception as exc:
            errors.append(f"{uid}: {exc}")

    # Refresh book_md_index.json and trigger Step 1 rebuild when scripts are present
    rebuild_ok = False
    if run_rebuild:
        idx_script = repo_root / "tools" / "rebuild_book_md_index.py"
        if idx_script.is_file():
            try:
                subprocess.run([sys.executable, str(idx_script)], cwd=str(repo_root), check=False, timeout=120)
            except Exception as exc:
                errors.append(f"rebuild_book_md_index: {exc}")
        step1_script = repo_root / "tools" / "run_step1_subject.py"
        if step1_script.is_file():
            try:
                res = subprocess.run(
                    [sys.executable, str(step1_script), "--subject", subj],
                    cwd=str(repo_root),
                    check=False,
                    timeout=300,
                )
                rebuild_ok = res.returncode == 0
            except Exception as exc:
                errors.append(f"run_step1_subject: {exc}")

    cov_after = _read_json(cov_path) if cov_path else None
    totals_after = (cov_after or {}).get("totals") or {}
    coverage_after_pct = totals_after.get("topic_coverage_pct", coverage_before_pct)

    all_books = _collect_existing_research_books(repo_root, subj)
    return {
        "ok": True,
        "subject": subj,
        "generated_at": _utc_now(),
        "gap_units_found": len(gap_units),
        "partial_units_found": len(partial_units),
        "researched_books": all_books,
        "newly_created_count": len(created_books),
        "total_slots_added": len(all_books) or len(missing_subtopic_slots),
        "missing_subtopic_slots": missing_subtopic_slots,
        "current_affairs_slots": [],
        "exam_trend_slots": [],
        "research_domains": ["official_government_surveys", "state_economy_gaps"],
        "coverage_before_pct": coverage_before_pct,
        "coverage_after_pct": coverage_after_pct,
        "step1_rebuilt": rebuild_ok,
        "errors": errors,
        "owner_gate_note": "Owner gates (Step 1 accept_toc, Step 5 sign-off) remain PENDING and are never auto-accepted.",
    }
