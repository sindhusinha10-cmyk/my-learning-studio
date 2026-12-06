#!/usr/bin/env python3
"""Deterministic typography sanitizer for Step 0 book.md files.

The Step 0 pipeline gate (pipeline_runner.run_step0 -> validate_books) fails
books whose generated book.md contains U+2013 (EN DASH) or U+2014 (EM DASH).
This module replaces those two characters with an ASCII hyphen-minus and
leaves every other byte unchanged. Stdlib only, deterministic, no network.

Usage:
    python step0/dash_sanitizer.py [--dry-run] [--subject modern-history]
                                   [--report PATH]

Reads entries from runtime/step0/book_md_index.json where md_ready is true
and md_path exists on disk, sanitizes each, prints a summary and writes a
JSON report to runtime/step0/dash_sanitization_report.json.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

# Characters targeted by this sanitizer. Kept as escapes so this source file
# itself never contains a literal U+2013/U+2014.
EN_DASH = "\u2013"
EM_DASH = "\u2014"
REPLACEMENT = "-"

PROJECT_DIR = Path(__file__).resolve().parent.parent  # "mppsc new nov"
RUNTIME_STEP0 = PROJECT_DIR / "runtime" / "step0"
INDEX_PATH = RUNTIME_STEP0 / "book_md_index.json"
DEFAULT_REPORT_PATH = RUNTIME_STEP0 / "dash_sanitization_report.json"

# Subject filter -> relative_path prefix.
SUBJECT_PREFIXES = {
    "modern-history": ("history/",),
}


def sanitize_text(text: str) -> str:
    """Replace EN DASH and EM DASH with an ASCII hyphen-minus.

    Everything else is preserved exactly (including line endings, BOM-free
    content, non-dash Unicode). Empty string returns empty string.
    """
    if not text:
        return text
    return text.replace(EN_DASH, REPLACEMENT).replace(EM_DASH, REPLACEMENT)


def count_dashes(text: str) -> int:
    return text.count(EN_DASH) + text.count(EM_DASH)


def sanitize_file(path: Path) -> Dict[str, Any]:
    """Sanitize one UTF-8 file. Writes back only when the content changed.

    Returns {"path": str, "replaced": int, "changed": bool}.
    """
    path = Path(path)
    original = path.read_text(encoding="utf-8")
    cleaned = sanitize_text(original)
    replaced = count_dashes(original)
    changed = cleaned != original
    if changed:
        path.write_text(cleaned, encoding="utf-8", newline="")
    return {"path": str(path), "replaced": replaced, "changed": changed}


def load_index(index_path: Path = INDEX_PATH) -> Dict[str, Any]:
    return json.loads(Path(index_path).read_text(encoding="utf-8"))


def select_entries(
    index: Dict[str, Any], subject: Optional[str] = None
) -> List[Dict[str, Any]]:
    """Return md_ready entries with an existing md_path file, subject-filtered."""
    prefixes: Optional[tuple] = None
    if subject:
        try:
            prefixes = SUBJECT_PREFIXES[subject]
        except KeyError:
            raise SystemExit(
                "unknown subject %r; known: %s"
                % (subject, ", ".join(sorted(SUBJECT_PREFIXES)))
            )
    selected = []
    for entry in index.get("books", []):
        if not isinstance(entry, dict):
            continue
        if not entry.get("md_ready"):
            continue
        md_path = entry.get("md_path")
        if not md_path or not Path(md_path).is_file():
            continue
        if prefixes is not None:
            rel = str(entry.get("relative_path") or "")
            if not rel.startswith(prefixes):
                continue
        selected.append(entry)
    return selected


def run(
    dry_run: bool = False,
    subject: Optional[str] = None,
    report_path: Path = DEFAULT_REPORT_PATH,
    index_path: Path = INDEX_PATH,
) -> Dict[str, Any]:
    """Scan, optionally sanitize, and write the report. Returns summary dict."""
    index = load_index(index_path)
    entries = select_entries(index, subject=subject)

    per_bucket: Dict[str, Dict[str, int]] = {}
    file_details: List[Dict[str, Any]] = []
    files_scanned = 0
    files_changed = 0
    total_replacements = 0
    errors: List[Dict[str, str]] = []

    for entry in entries:
        files_scanned += 1
        bucket = str(entry.get("subject") or "unknown")
        b = per_bucket.setdefault(bucket, {"scanned": 0, "changed": 0, "replaced": 0})
        b["scanned"] += 1
        md_path = Path(entry["md_path"])
        try:
            result = sanitize_file(md_path) if not dry_run else _sanitize_file_dry(md_path)
        except (OSError, UnicodeDecodeError) as exc:
            errors.append({"path": str(md_path), "error": str(exc)})
            continue
        if result["replaced"]:
            b["replaced"] += result["replaced"]
            total_replacements += result["replaced"]
        if result["changed"]:
            b["changed"] += 1
            files_changed += 1
        if result["replaced"] or result["changed"]:
            file_details.append(
                {
                    "book_id": entry.get("book_id"),
                    "title": entry.get("title"),
                    "subject": bucket,
                    "relative_path": entry.get("relative_path"),
                    "path": result["path"],
                    "replaced": result["replaced"],
                    "changed": result["changed"],
                }
            )

    summary = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "dry_run": bool(dry_run),
        "subject_filter": subject,
        "index_path": str(index_path),
        "files_scanned": files_scanned,
        "files_changed": files_changed if not dry_run else 0,
        "files_with_replacements": sum(1 for d in file_details if d["replaced"]),
        "total_replacements": total_replacements,
        "per_bucket": per_bucket,
        "errors": errors,
        "files": file_details,
    }

    if not dry_run:
        Path(report_path).parent.mkdir(parents=True, exist_ok=True)
        Path(report_path).write_text(
            json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
        )

    return summary


def _sanitize_file_dry(path: Path) -> Dict[str, Any]:
    original = path.read_text(encoding="utf-8")
    replaced = count_dashes(original)
    return {"path": str(path), "replaced": replaced, "changed": replaced > 0}


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="report only, no writes")
    parser.add_argument(
        "--subject",
        default=None,
        choices=sorted(SUBJECT_PREFIXES),
        help="limit to books whose relative_path starts with the subject prefix",
    )
    parser.add_argument(
        "--report",
        type=Path,
        default=DEFAULT_REPORT_PATH,
        help="report JSON path (ignored in dry-run mode)",
    )
    args = parser.parse_args(argv)

    summary = run(dry_run=args.dry_run, subject=args.subject, report_path=args.report)

    mode = "DRY RUN" if args.dry_run else "SANITIZE"
    print("=== dash_sanitizer %s ===" % mode)
    print("files scanned:          %d" % summary["files_scanned"])
    print("files changed:          %d" % summary["files_changed"])
    print("total replacements:     %d" % summary["total_replacements"])
    print("per-bucket counts:")
    for bucket in sorted(summary["per_bucket"]):
        b = summary["per_bucket"][bucket]
        print("  %-20s scanned=%d changed=%d replaced=%d" % (bucket, b["scanned"], b["changed"], b["replaced"]))
    if summary["errors"]:
        print("errors:")
        for e in summary["errors"]:
            print("  %s: %s" % (e["path"], e["error"]))
    if not args.dry_run:
        print("report written to:      %s" % args.report)
    return 0


if __name__ == "__main__":
    sys.exit(main())