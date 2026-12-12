#!/usr/bin/env python3
"""Clean book_md_index.json in both runtime/step0 and work/state.

Applies Wave 1 Task 1 silent-poisoning guards and subject remapping:
- Remap 47 non-canonical subject labels to canonical slugs
- Downgrade 216 stubs (<500 bytes) from COMPLETED/md_ready to NEEDS_OCR/md_ready=false
- Downgrade pages_done==0 COMPLETED rows
- Quarantine 3 misclassified ids with QUARANTINED status
- Quarantine broken-CMap rows
- Backup original to .bak.<timestamp> before editing
- Preserve schema_version, keep POSIX relative paths, do not invent pdf_path existence
"""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

# Add step0 to path for imports
STEP0_DIR = Path(__file__).resolve().parents[1] / "paper new nov" / "step0"
sys.path.insert(0, str(STEP0_DIR))

import step0_guards as guards


# ---------------------------------------------------------------------------
# Canonical subject remapping (matches migrate_legacy_to_db.py + evidence)
# ---------------------------------------------------------------------------

SUBJECT_REMAP = {
    "history/modern": "modern-history",
    "history/ancient": "ancient-history",
    "history/medieval": "medieval-history",
    "history/exam": "exam",
    # mppsc new nov -> modern-history based on relative_path "mppsc new nov/sources/pdfs/modern/..."
    # and content "Vision_2021_Modern_History_unlocked"
    "mppsc new nov": "modern-history",
}

# Baseline misclassified ids from quarantine_ledger.json
MISCLASSIFIED_IDS = {
    "371b694d8fd27689b4d17588",
    "49c9ee2a3463df28520d6eed",
    "7d0dc8deb224664642330ae6",
}

# Broken CMap ids (calibrated on full corpus)
BROKEN_CMAP_IDS = {
    "1307f2201fea6637d62961de",  # JN Pandey - polity in runtime, already QUARANTINED in work/state
    "cb11a9b4031d69eee8db991a",  # history/ancient
    "c63c45aca3b55c99ff90cba9",  # history/modern
}


def canonical_subject(subject: str, relative_path: str = "", book_id: str = "") -> str:
    """Map subject to canonical slug, with special-case evidence for mppsc."""
    if subject in SUBJECT_REMAP:
        mapped = SUBJECT_REMAP[subject]
        # Extra evidence check for mppsc new nov
        if subject == "mppsc new nov":
            # Check relative_path for modern/ evidence
            if "modern" in relative_path.lower() or "modern" in book_id.lower():
                return "modern-history"
            # migrate tool only maps to economy when path starts with economy/
            # This one does not, so modern-history by content evidence
        return mapped
    return subject


def backup_index(index_path: Path) -> Path:
    """Create timestamped backup of index file."""
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    backup_path = index_path.with_suffix(f".bak.{ts}.json")
    backup_path.write_bytes(index_path.read_bytes())
    return backup_path


def clean_index(index_path: Path) -> dict:
    """Apply all cleaning rules to a single index file."""
    data = json.loads(index_path.read_text(encoding="utf-8"))
    books = data.get("books", [])
    non_completed = data.get("non_completed", [])

    stats = {
        "subjects_remapped": 0,
        "stubs_downgraded": 0,
        "zero_pages_downgraded": 0,
        "misclassified_quarantined": 0,
        "broken_cmap_quarantined": 0,
        "total_books": len(books),
    }

    for book in books:
        bid = book.get("book_id", "")
        subject = book.get("subject", "")
        relative_path = book.get("relative_path", "")
        status = book.get("status", "")
        md_ready = book.get("md_ready", False)
        pages_done = book.get("pages_done")
        total_pages = book.get("total_pages")
        md_path = book.get("md_path")

        # 1. Subject remapping
        new_subject = canonical_subject(subject, relative_path, bid)
        if new_subject != subject:
            book["subject"] = new_subject
            stats["subjects_remapped"] += 1

        # 2. Misclassified baseline ids -> QUARANTINED (takes precedence)
        if bid in MISCLASSIFIED_IDS and not str(status).upper().startswith("QUARANTINED"):
            book["status"] = "QUARANTINED_MISCLASSIFIED"
            book["md_ready"] = False
            book["quarantine_reason"] = "MISCLASSIFIED_BASELINE"
            stats["misclassified_quarantined"] += 1
            continue  # baseline misclassified always quarantined, skip other guards

        # 3. Broken CMap quarantine (known ids)
        if bid in BROKEN_CMAP_IDS and not str(status).upper().startswith("QUARANTINED"):
            book["status"] = "QUARANTINED_BROKEN_CMAP"
            book["md_ready"] = False
            book["quarantine_reason"] = "BROKEN_CMAP"
            stats["broken_cmap_quarantined"] += 1
            continue

        # 4. Zero-page blocker (guard a). A recorded null is zero evidence for
        # the quarantine ledger (which counts pages_done or 0), so pass 0.
        if status == "COMPLETED" and md_ready:
            blocked, reason = guards.zero_page_blocker(pages_done or 0, total_pages or 0)
            if blocked:
                book["md_ready"] = False
                book["status"] = "NEEDS_OCR"
                book["quarantine_reason"] = reason
                stats["zero_pages_downgraded"] += 1
                continue  # skip further guards for this book

            # 5. Extraction assessment (guard b) - stub floor and density
            md_bytes = None
            if md_path:
                try:
                    md_bytes = Path(md_path).stat().st_size
                except OSError:
                    md_bytes = None

            needs_ocr, ocr_reason = guards.assess_extraction(
                md_bytes, pages_done, total_pages, md_path
            )
            if needs_ocr:
                book["md_ready"] = False
                book["status"] = "NEEDS_OCR"
                book["quarantine_reason"] = ocr_reason
                stats["stubs_downgraded"] += 1
                continue

            # 6. Broken CMap detector (guard c) - for any not yet caught
            if md_path:
                broken, metrics = guards.detect_broken_cmap(md_path)
                if broken:
                    book["md_ready"] = False
                    book["status"] = "QUARANTINED_BROKEN_CMAP"
                    book["quarantine_reason"] = "BROKEN_CMAP"
                    book["cmap_metrics"] = metrics
                    stats["broken_cmap_quarantined"] += 1

    # Recompute summary counts
    md_ready_count = sum(1 for b in books if b.get("md_ready"))
    by_subject = {}
    for b in books:
        if not isinstance(b, dict):
            continue
        skey = str(b.get("subject") or "unknown")
        bucket = by_subject.setdefault(skey, {"total": 0, "linked_md": 0})
        bucket["total"] += 1
        if b.get("md_ready"):
            bucket["linked_md"] += 1

    data["books"] = books
    data["linked_md_count"] = md_ready_count
    data["total_books"] = len(books) + len(non_completed)
    data["by_subject"] = by_subject
    if isinstance(data.get("summary"), dict):
        data["summary"]["count"] = len(books)
        data["summary"]["md_ready"] = md_ready_count
        # Update subject breakdown
        data["summary"]["subjects"] = {k: v["total"] for k, v in by_subject.items()}

    data["generated_at"] = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    src = str(data.get("source") or "")
    if "clean_book_md_index" not in src:
        data["source"] = (src + "+clean_book_md_index").strip("+")

    return {"data": data, "stats": stats}


def main():
    repo_root = Path(__file__).resolve().parents[1]
    indexes = [
        repo_root / "paper new nov" / "runtime" / "step0" / "book_md_index.json",
        repo_root / "work" / "state" / "book_md_index.json",
    ]

    all_stats = {}
    for idx_path in indexes:
        if not idx_path.is_file():
            print(f"SKIP: {idx_path} not found")
            continue

        print(f"Processing {idx_path}")
        backup = backup_index(idx_path)
        print(f"  Backup: {backup.name}")

        result = clean_index(idx_path)
        stats = result["stats"]
        all_stats[str(idx_path)] = stats

        # Write back
        idx_path.write_text(json.dumps(result["data"], indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"  Stats: {stats}")

    print("\n=== SUMMARY ===")
    for path, stats in all_stats.items():
        print(f"{path}:")
        for k, v in stats.items():
            print(f"  {k}: {v}")

    # Verify no md_ready with pages_done==0 remains
    print("\n=== VERIFICATION ===")
    for idx_path in indexes:
        if not idx_path.is_file():
            continue
        data = json.loads(idx_path.read_text(encoding="utf-8"))
        bad = [b for b in data.get("books", []) if b.get("md_ready") and (b.get("pages_done") or 0) == 0]
        mis = [b for b in data.get("books", []) if b.get("book_id") in MISCLASSIFIED_IDS and not str(b.get("status","")).upper().startswith("QUARANTINED")]
        print(f"{idx_path}: md_ready&&pages_done==0 = {len(bad)}, misclassified_not_quarantined = {len(mis)}")


if __name__ == "__main__":
    main()