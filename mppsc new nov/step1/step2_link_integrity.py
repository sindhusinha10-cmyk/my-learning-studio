"""Step 2 link integrity tester.

Tests that every Step 2 link points to a real sheet in a real book, with an
observed locator. Reads the Step 2a link.json record produced by
step2/link_stage.py and verifies:

1. Every coverage row carries a link block.
2. Every linked row's locator (book_id + sheet range) resolves to a real
   book that exists in the Step 1 TOC artifacts.
3. Every unlinked row is disclosed (never silently hidden).

With no Step 2a record it reports NOT_RUN instead of a pass, and it separately
audits the link block each Step 1 coverage row already carries.

Deterministic only - never guesses, never calls a model.
Stdlib only. Zero U+2013 and zero U+2014 in authored text.
"""

from __future__ import annotations

import json
import os
from typing import Any, Dict, List, Optional


def _pct(part: int, whole: int) -> float:
    if whole <= 0:
        return 0.0
    return round(100.0 * part / whole, 1)


def _read_json(path: str) -> Optional[Any]:
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def load_link_record(root: str, subject: str) -> Optional[Dict[str, Any]]:
    """Load the Step 2a link record for one subject."""
    path = os.path.join(root, "step2", subject, "link.json")
    return _read_json(path)


def load_toc(root: str, subject: str) -> Optional[Dict[str, Any]]:
    """Load the Step 1 TOC artifact for one subject."""
    path = os.path.join(root, "step1", subject, "toc.json")
    return _read_json(path)


def load_skeleton(root: str, subject: str) -> Optional[Dict[str, Any]]:
    """Load the Step 1 skeleton artifact for one subject."""
    path = os.path.join(root, "step1", subject, "skeleton.json")
    return _read_json(path)


def _book_ids_in_toc(toc: Optional[Dict[str, Any]]) -> set:
    """Return the set of book ids that exist in the TOC."""
    if not isinstance(toc, dict):
        return set()
    books = toc.get("books")
    if isinstance(books, dict):
        books = list(books.values())
    if not isinstance(books, list):
        return set()
    ids = set()
    for b in books:
        if isinstance(b, dict) and b.get("book_id"):
            ids.add(str(b["book_id"]))
    return ids


def test_link_integrity(root: str, subject: str) -> Dict[str, Any]:
    """Run link integrity checks against one subject's Step 2 link record.

    Returns a measured evidence structure - no interpretation, only counts.
    """
    link = load_link_record(root, subject)
    toc = load_toc(root, subject)
    skeleton = load_skeleton(root, subject)

    toc_book_ids = _book_ids_in_toc(toc)

    rows: List[Dict[str, Any]] = []
    if isinstance(link, dict):
        raw_rows = link.get("rows")
        if isinstance(raw_rows, list):
            rows = [r for r in raw_rows if isinstance(r, dict)]

    total_rows = len(rows)
    linked_rows = 0
    unlinked_rows = 0
    missing_link_block = 0
    missing_locator = 0
    locator_book_not_in_toc = 0
    unlinked_disclosed = 0
    unlinked_undisclosed = 0

    for r in rows:
        status = str(r.get("status") or "").upper()
        locators = r.get("locators")
        locators_ok = isinstance(locators, list) and len(locators) > 0

        if not locators_ok:
            missing_link_block += 1

        if status == "LINKED":
            linked_rows += 1
        elif status == "UNLINKED":
            unlinked_rows += 1
            if r.get("unit_ids") is not None:
                unlinked_disclosed += 1
            else:
                unlinked_undisclosed += 1

        if locators_ok:
            for loc in locators:
                if not isinstance(loc, dict):
                    continue
                book_id = str(loc.get("book_id") or "")
                sheet_start = loc.get("sheet_start")
                sheet_end = loc.get("sheet_end")
                if not book_id:
                    missing_locator += 1
                    continue
                if not isinstance(sheet_start, int) or not isinstance(sheet_end, int):
                    missing_locator += 1
                    continue
                if book_id not in toc_book_ids:
                    locator_book_not_in_toc += 1

    skeleton_exists = skeleton is not None
    toc_exists = toc is not None
    link_exists = link is not None

    # A record with no rows proves nothing. Reporting all_rows_linked on zero
    # audited rows is the same lie the coverage badges told.
    has_evidence = link_exists and total_rows > 0
    verdict = "NOT_RUN" if not link_exists else ("NO_ROWS" if total_rows == 0 else "MEASURED")

    accepted = False
    if isinstance(skeleton, dict):
        status = str(skeleton.get("acceptance_status") or "").upper()
        accepted = skeleton.get("is_accepted_toc") is True or status in ("ACCEPTED_M4", "ACCEPTED")

    return {
        "subject": subject,
        "link_record_exists": link_exists,
        "toc_exists": toc_exists,
        "skeleton_exists": skeleton_exists,
        "step1_accepted": accepted,
        "total_rows": total_rows,
        "linked_rows": linked_rows,
        "unlinked_rows": unlinked_rows,
        "missing_link_block": missing_link_block,
        "missing_locator": missing_locator,
        "locator_book_not_in_toc": locator_book_not_in_toc,
        "unlinked_disclosed": unlinked_disclosed,
        "unlinked_undisclosed": unlinked_undisclosed,
        "linked_pct": _pct(linked_rows, total_rows),
        "verdict": verdict,
        "has_evidence": has_evidence,
        "all_rows_linked": has_evidence and missing_link_block == 0 and missing_locator == 0 and locator_book_not_in_toc == 0,
        "all_unlinked_disclosed": has_evidence and unlinked_undisclosed == 0,
    }


def test_step1_link_evidence(root: str, subject: str) -> Dict[str, Any]:
    """Audit the link block each Step 1 coverage row carries today.

    The Step 2a record may not exist yet, but every unit that earns coverage
    credit already names a locator. That claim is checkable now, so it is
    checked now instead of waiting for a later step.
    """
    coverage = _read_json(os.path.join(root, "step1", subject, "coverage.json"))
    rows = []
    if isinstance(coverage, dict):
        raw = coverage.get("rows") or coverage.get("units") or []
        if isinstance(raw, list):
            rows = [r for r in raw if isinstance(r, dict)]

    toc_book_ids = _book_ids_in_toc(load_toc(root, subject))

    total = len(rows)
    with_link_block = 0
    credited_without_locator = 0
    credited_zero_match = 0
    credited_below_half_match = 0
    locator_book_not_in_toc = 0
    bad_sheet_range = 0
    scopes: Dict[str, int] = {}
    match_pcts: List[float] = []

    for r in rows:
        link = r.get("link")
        credited = str(r.get("status") or "").upper() in ("COVERED", "PARTIAL")
        if isinstance(link, dict):
            with_link_block += 1
            scopes[str(link.get("scope") or "NONE")] = scopes.get(str(link.get("scope") or "NONE"), 0) + 1
            pct = link.get("text_match_pct")
            if isinstance(pct, (int, float)):
                match_pcts.append(float(pct))
                if credited:
                    if float(pct) <= 0.0:
                        credited_zero_match += 1
                    elif float(pct) < 50.0:
                        credited_below_half_match += 1
        evs = r.get("evidence") or []
        has_locator = False
        if isinstance(evs, list):
            for ev in evs:
                if not isinstance(ev, dict):
                    continue
                bid = str(ev.get("book_id") or "")
                if not bid:
                    continue
                has_locator = True
                if toc_book_ids and bid not in toc_book_ids:
                    locator_book_not_in_toc += 1
                s, e = ev.get("sheet_start"), ev.get("sheet_end")
                if not isinstance(s, int) or not isinstance(e, int) or e < s:
                    bad_sheet_range += 1
        if credited and not has_locator:
            credited_without_locator += 1

    return {
        "subject": subject,
        "coverage_rows": total,
        "rows_with_link_block": with_link_block,
        "credited_without_locator": credited_without_locator,
        "credited_zero_match": credited_zero_match,
        "credited_below_half_match": credited_below_half_match,
        "locator_book_not_in_toc": locator_book_not_in_toc,
        "bad_sheet_range": bad_sheet_range,
        "scopes": scopes,
        "text_match_pct_min": round(min(match_pcts), 1) if match_pcts else None,
        "text_match_pct_median": round(sorted(match_pcts)[len(match_pcts) // 2], 1) if match_pcts else None,
        "text_match_pct_max": round(max(match_pcts), 1) if match_pcts else None,
        "links_are_sound": (
            total > 0
            and credited_without_locator == 0
            and locator_book_not_in_toc == 0
            and bad_sheet_range == 0
            and credited_zero_match == 0
        ),
    }


def run_link_integrity(root: str, subjects: List[str]) -> Dict[str, Any]:
    """Run link integrity across subjects."""
    per_subject = [test_link_integrity(root, s) for s in subjects]
    evidence = [test_step1_link_evidence(root, s) for s in subjects]
    all_ok = all(
        s["all_rows_linked"] and s["all_unlinked_disclosed"] and s["step1_accepted"]
        for s in per_subject
    )
    return {
        "schema": "step2.link.integrity.v1",
        "subjects": per_subject,
        "step1_link_evidence": evidence,
        "step1_links_sound": all(e["links_are_sound"] for e in evidence),
        "all_ok": all_ok,
        "total_failed": sum(
            1 for s in per_subject
            if not (s["all_rows_linked"] and s["all_unlinked_disclosed"] and s["step1_accepted"])
        ),
    }
