"""Coverage completeness tester.

For every book, every topic and every subtopic: is it covered, partly covered or
refused, and by what method? Reads the Step 1 coverage.json artifact and reports
coverage both with and without quarantined-book rows, with denominators stated,
so the 96.4% vs 49.1% confusion can never recur.

Deterministic only. Stdlib only. Zero U+2013 and zero U+2014 in authored text.
"""

from __future__ import annotations

import json
import os
from typing import Any, Dict, List, Optional


def _read_json(path: str) -> Optional[Any]:
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def load_coverage(root: str, subject: str) -> Optional[Dict[str, Any]]:
    """Load the Step 1 coverage artifact for one subject."""
    path = os.path.join(root, "step1", subject, "coverage.json")
    return _read_json(path)


def _rows(coverage: Optional[Dict[str, Any]]) -> List[Dict[str, Any]]:
    if not isinstance(coverage, dict):
        return []
    rows = coverage.get("rows")
    if isinstance(rows, list):
        return [r for r in rows if isinstance(r, dict)]
    return []


def _pct(part: int, whole: int) -> float:
    if whole <= 0:
        return 0.0
    return round(100.0 * part / whole, 1)


def _books_of(row: Dict[str, Any]) -> List[str]:
    """Every book a row actually cites.

    A unit may be supported by several books, and the real locators live in the
    evidence list, not on a single book_id field.
    """
    books = []
    for ev in row.get("evidence") or []:
        if isinstance(ev, dict):
            bid = str(ev.get("book_id") or "")
            if bid and bid not in books:
                books.append(bid)
    if not books:
        single = str(row.get("book_id") or row.get("book") or row.get("source_book") or "")
        if single:
            books.append(single)
    return books


def _quarantined_book_ids(root: str, subject: str) -> set:
    """Book ids a QUARANTINE.md record marks NOT_USABLE (the tracked record)."""
    ids = set()
    here = os.path.abspath(root)
    for _ in range(4):
        cand = os.path.join(here, "work", "subjects", subject, "books")
        if os.path.isdir(cand):
            for book in sorted(os.listdir(cand)):
                rec = os.path.join(cand, book, "QUARANTINE.md")
                try:
                    with open(rec, "r", encoding="utf-8") as fh:
                        if "NOT_USABLE" in fh.read():
                            ids.add(book)
                except OSError:
                    continue
            return ids
        here = os.path.dirname(here)
    return ids


def test_coverage_completeness(root: str, subject: str) -> Dict[str, Any]:
    """Run coverage completeness checks against one subject's coverage artifact.

    Returns measured facts only - counts, percentages, denominators.
    """
    coverage = load_coverage(root, subject)
    rows = _rows(coverage)
    quarantined_ids = _quarantined_book_ids(root, subject)

    total_units = len(rows)
    by_status: Dict[str, int] = {}
    by_book: Dict[str, Dict[str, int]] = {}
    units_without_book = 0
    quarantined_units = 0
    how_covered: Dict[str, int] = {}

    for r in rows:
        status = str(r.get("status") or "UNKNOWN").upper()
        by_status[status] = by_status.get(status, 0) + 1
        link = r.get("link")
        if isinstance(link, dict):
            key = str(link.get("fully_covered") or "NO_VERDICT")
        else:
            key = "NO_LINK_BLOCK"
        how_covered[key] = how_covered.get(key, 0) + 1
        books = _books_of(r)
        if not books:
            units_without_book += 1
        if any(b in quarantined_ids for b in books):
            quarantined_units += 1
        for book in books:
            b = by_book.setdefault(book, {})
            b[status] = b.get(status, 0) + 1

    covered = by_status.get("COVERED", 0)
    partial = by_status.get("PARTIAL", 0)
    gap = by_status.get("GAP", 0)
    refused = by_status.get("REFUSED", 0)
    unknown = by_status.get("UNKNOWN", 0)

    # Coverage both ways: with and without quarantined-book rows.
    all_denominator = total_units
    non_quarantined = total_units - quarantined_units

    return {
        "subject": subject,
        "coverage_artifact_exists": coverage is not None,
        "total_units": total_units,
        "by_status": by_status,
        "covered": covered,
        "partial": partial,
        "gap": gap,
        "refused": refused,
        "unknown": unknown,
        "covered_pct": _pct(covered, all_denominator),
        "not_gap_pct": _pct(covered + partial, all_denominator),
        "quarantined_units": quarantined_units,
        "non_quarantined_units": non_quarantined,
        "covered_pct_excl_quarantined": _pct(covered, non_quarantined),
        "units_without_book": units_without_book,
        "books_touched": len(by_book),
        "by_book": by_book,
        "quarantined_books": sorted(quarantined_ids),
        "how_covered": how_covered,
        "has_units": total_units > 0,
        "every_unit_has_status": unknown == 0,
    }


def run_coverage_completeness(root: str, subjects: List[str]) -> Dict[str, Any]:
    """Run coverage completeness across subjects."""
    per_subject = [test_coverage_completeness(root, s) for s in subjects]
    all_ok = all(
        s["coverage_artifact_exists"] and s["every_unit_has_status"] and s["has_units"]
        for s in per_subject
    )
    return {
        "schema": "step1.coverage.completeness.v1",
        "subjects": per_subject,
        "all_ok": all_ok,
    }
