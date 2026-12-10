"""Tests for Step 2 link integrity.

Verifies every Step 2 link points to a real sheet in a real book, with an
observed locator. Every check has a refusing case.

Stdlib only. Zero U+2013 and zero U+2014 in authored text.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STEP1 = os.path.dirname(HERE)
if STEP1 not in sys.path:
    sys.path.insert(0, STEP1)

import step2_link_integrity as li  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(STEP1))


def _write(path, payload):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False)


def _toc(book_ids):
    books = [{"book_id": bid, "title": "Book " + bid} for bid in book_ids]
    rows = []
    for i, bid in enumerate(book_ids):
        rows.append({
            "id": "r%d" % i,
            "title": "Row %d" % i,
            "book_id": bid,
            "source_map": [{"book_id": bid, "sheet_start": 1, "sheet_end": 2}],
        })
    return {"books": books, "toc": rows, "sheets": [], "gaps": []}


def _link_record(rows, subject="modern-history"):
    return {
        "schema": "step2.link.v1",
        "subject": subject,
        "rows": rows,
    }


def _skeleton(accepted=True):
    return {
        "acceptance_status": "ACCEPTED_M4" if accepted else "PENDING_M4_REVIEW",
        "is_accepted_toc": accepted,
    }


def test_all_rows_linked_passes(tmp_path):
    toc = _toc(["b1", "b2"])
    link = _link_record([
        {"row_id": "r0", "title": "Row 0", "book_id": "b1", "status": "LINKED",
         "locators": [{"book_id": "b1", "sheet_start": 1, "sheet_end": 2}],
         "unit_ids": ["u1"]},
        {"row_id": "r1", "title": "Row 1", "book_id": "b2", "status": "LINKED",
         "locators": [{"book_id": "b2", "sheet_start": 3, "sheet_end": 4}],
         "unit_ids": ["u2"]},
    ])
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "modern-history", "toc.json"), toc)
    _write(os.path.join(root, "step1", "modern-history", "skeleton.json"), _skeleton(True))
    _write(os.path.join(root, "step2", "modern-history", "link.json"), link)
    result = li.test_link_integrity(root, "modern-history")
    assert result["all_rows_linked"] is True
    assert result["all_unlinked_disclosed"] is True
    assert result["step1_accepted"] is True


def test_missing_link_block_fails(tmp_path):
    toc = _toc(["b1"])
    link = _link_record([
        {"row_id": "r0", "title": "Row 0", "book_id": "b1", "status": "UNLINKED",
         "locators": [], "unit_ids": []},
    ])
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "modern-history", "toc.json"), toc)
    _write(os.path.join(root, "step1", "modern-history", "skeleton.json"), _skeleton(True))
    _write(os.path.join(root, "step2", "modern-history", "link.json"), link)
    result = li.test_link_integrity(root, "modern-history")
    assert result["missing_link_block"] == 1
    assert result["all_rows_linked"] is False


def test_locator_book_not_in_toc_fails(tmp_path):
    toc = _toc(["b1"])
    link = _link_record([
        {"row_id": "r0", "title": "Row 0", "book_id": "b9", "status": "LINKED",
         "locators": [{"book_id": "b9", "sheet_start": 1, "sheet_end": 2}],
         "unit_ids": ["u1"]},
    ])
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "modern-history", "toc.json"), toc)
    _write(os.path.join(root, "step1", "modern-history", "skeleton.json"), _skeleton(True))
    _write(os.path.join(root, "step2", "modern-history", "link.json"), link)
    result = li.test_link_integrity(root, "modern-history")
    assert result["locator_book_not_in_toc"] == 1
    assert result["all_rows_linked"] is False


def test_unlinked_not_disclosed_fails(tmp_path):
    toc = _toc(["b1"])
    link = _link_record([
        {"row_id": "r0", "title": "Row 0", "book_id": "b1", "status": "UNLINKED",
         "locators": []},
    ])
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "modern-history", "toc.json"), toc)
    _write(os.path.join(root, "step1", "modern-history", "skeleton.json"), _skeleton(True))
    _write(os.path.join(root, "step2", "modern-history", "link.json"), link)
    result = li.test_link_integrity(root, "modern-history")
    assert result["unlinked_undisclosed"] == 1
    assert result["all_unlinked_disclosed"] is False


def test_step1_not_accepted_fails(tmp_path):
    toc = _toc(["b1"])
    link = _link_record([
        {"row_id": "r0", "title": "Row 0", "book_id": "b1", "status": "LINKED",
         "locators": [{"book_id": "b1", "sheet_start": 1, "sheet_end": 2}],
         "unit_ids": ["u1"]},
    ])
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "modern-history", "toc.json"), toc)
    _write(os.path.join(root, "step1", "modern-history", "skeleton.json"), _skeleton(False))
    _write(os.path.join(root, "step2", "modern-history", "link.json"), link)
    result = li.test_link_integrity(root, "modern-history")
    assert result["step1_accepted"] is False


def test_missing_link_record_handled(tmp_path):
    toc = _toc(["b1"])
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "modern-history", "toc.json"), toc)
    _write(os.path.join(root, "step1", "modern-history", "skeleton.json"), _skeleton(True))
    result = li.test_link_integrity(root, "modern-history")
    assert result["link_record_exists"] is False


def test_no_record_is_not_run_and_never_a_green_link(tmp_path):
    """Zero audited rows cannot report that every row is linked."""
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "polity", "toc.json"), _toc(["b1"]))
    _write(os.path.join(root, "step1", "polity", "skeleton.json"), _skeleton(True))
    result = li.test_link_integrity(root, "polity")
    assert result["total_rows"] == 0
    assert result["verdict"] == "NOT_RUN"
    assert result["has_evidence"] is False
    assert result["all_rows_linked"] is False
    assert result["all_unlinked_disclosed"] is False


def _coverage(rows, subject="polity"):
    return {"schema": "step1.coverage.v1", "subject": subject, "rows": rows}


def test_credited_row_without_a_locator_is_flagged(tmp_path):
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "polity", "toc.json"), _toc(["b1"]))
    _write(os.path.join(root, "step1", "polity", "coverage.json"), _coverage([
        {"unit_id": "u1", "status": "COVERED", "evidence": [],
         "link": {"scope": "SATISFIED", "text_match_pct": 55.6}},
    ]))
    result = li.test_step1_link_evidence(root, "polity")
    assert result["coverage_rows"] == 1
    assert result["credited_without_locator"] == 1
    assert result["links_are_sound"] is False


def test_located_credited_rows_are_measured_sound(tmp_path):
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "polity", "toc.json"), _toc(["b1"]))
    _write(os.path.join(root, "step1", "polity", "coverage.json"), _coverage([
        {"unit_id": "u1", "status": "COVERED",
         "evidence": [{"book_id": "b1", "sheet_start": 4, "sheet_end": 9}],
         "link": {"scope": "SATISFIED", "text_match_pct": 100.0}},
        {"unit_id": "u2", "status": "GAP", "evidence": [], "link": {}},
    ]))
    result = li.test_step1_link_evidence(root, "polity")
    assert result["credited_without_locator"] == 0
    assert result["locator_book_not_in_toc"] == 0
    assert result["bad_sheet_range"] == 0
    assert result["links_are_sound"] is True


def test_a_locator_outside_the_toc_or_a_reversed_range_is_flagged(tmp_path):
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "polity", "toc.json"), _toc(["b1"]))
    _write(os.path.join(root, "step1", "polity", "coverage.json"), _coverage([
        {"unit_id": "u1", "status": "COVERED",
         "evidence": [{"book_id": "ghost", "sheet_start": 9, "sheet_end": 3}],
         "link": {"scope": "SATISFIED", "text_match_pct": 80.0}},
    ]))
    result = li.test_step1_link_evidence(root, "polity")
    assert result["locator_book_not_in_toc"] == 1
    assert result["bad_sheet_range"] == 1
    assert result["links_are_sound"] is False


def test_a_credited_unit_with_zero_word_match_is_not_sound(tmp_path):
    """A unit may not be credited on a link that holds none of its words."""
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "economy", "toc.json"), _toc(["b1"]))
    _write(os.path.join(root, "step1", "economy", "coverage.json"), _coverage([
        {"unit_id": "u1", "status": "COVERED",
         "evidence": [{"book_id": "b1", "sheet_start": 4, "sheet_end": 9}],
         "link": {"scope": "SATISFIED", "text_match_pct": 0.0}},
        {"unit_id": "u2", "status": "PARTIAL",
         "evidence": [{"book_id": "b1", "sheet_start": 4, "sheet_end": 9}],
         "link": {"scope": "SATISFIED", "text_match_pct": 33.3}},
    ], subject="economy"))
    result = li.test_step1_link_evidence(root, "economy")
    assert result["credited_zero_match"] == 1
    assert result["credited_below_half_match"] == 1
    assert result["links_are_sound"] is False


def test_empty_coverage_cannot_report_sound_links(tmp_path):
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "polity", "toc.json"), _toc(["b1"]))
    _write(os.path.join(root, "step1", "polity", "coverage.json"), _coverage([]))
    result = li.test_step1_link_evidence(root, "polity")
    assert result["links_are_sound"] is False

