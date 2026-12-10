"""Tests for coverage completeness.

For every book, every topic and every subtopic: covered, partly covered or
refused, by what method. Coverage both with and without quarantined-book rows.

Stdlib only. Zero U+2013 and zero U+2014 in authored text.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STEP1 = os.path.dirname(HERE)
if STEP1 not in sys.path:
    sys.path.insert(0, STEP1)

import coverage_completeness as cc  # noqa: E402


def _write(path, payload):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False)


def _coverage(rows):
    return {"schema": "step1.coverage.v1", "subject": "modern-history", "rows": rows}


def test_all_covered_passes(tmp_path):
    rows = [
        {"id": "u1", "book_id": "b1", "status": "COVERED", "unit_id": "u1"},
        {"id": "u2", "book_id": "b1", "status": "COVERED", "unit_id": "u2"},
        {"id": "u3", "book_id": "b1", "status": "PARTIAL", "unit_id": "u3"},
    ]
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "modern-history", "coverage.json"), _coverage(rows))
    result = cc.test_coverage_completeness(root, "modern-history")
    assert result["coverage_artifact_exists"] is True
    assert result["total_units"] == 3
    assert result["covered"] == 2
    assert result["gap"] == 0
    assert result["every_unit_has_status"] is True


def test_unknown_status_fails(tmp_path):
    rows = [
        {"id": "u1", "book_id": "b1", "status": "UNKNOWN", "unit_id": "u1"},
    ]
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "modern-history", "coverage.json"), _coverage(rows))
    result = cc.test_coverage_completeness(root, "modern-history")
    assert result["unknown"] == 1
    assert result["every_unit_has_status"] is False


def test_quarantined_rows_reported_separately(tmp_path):
    """Quarantine comes from the tracked QUARANTINE.md record, not a row field."""
    rows = [
        {"id": "u1", "status": "COVERED", "unit_id": "u1",
         "evidence": [{"book_id": "b1", "sheet_start": 2, "sheet_end": 5}]},
        {"id": "u2", "status": "GAP", "unit_id": "u2",
         "evidence": [{"book_id": "b2", "sheet_start": 2, "sheet_end": 5}]},
    ]
    root = str(tmp_path / "runtime")
    _write(os.path.join(root, "step1", "modern-history", "coverage.json"), _coverage(rows))
    qdir = os.path.join(str(tmp_path), "work", "subjects", "modern-history", "books", "b2")
    os.makedirs(qdir, exist_ok=True)
    with open(os.path.join(qdir, "QUARANTINE.md"), "w", encoding="utf-8") as fh:
        fh.write("Status: NOT_USABLE\n")
    result = cc.test_coverage_completeness(root, "modern-history")
    assert result["quarantined_units"] == 1
    assert result["non_quarantined_units"] == 1
    assert result["quarantined_books"] == ["b2"]


def test_books_come_from_the_evidence_locators(tmp_path):
    rows = [
        {"id": "u1", "status": "COVERED", "unit_id": "u1",
         "evidence": [{"book_id": "b1", "sheet_start": 2, "sheet_end": 5}]},
        {"id": "u2", "status": "PARTIAL", "unit_id": "u2",
         "evidence": [{"book_id": "b1", "sheet_start": 6, "sheet_end": 8},
                      {"book_id": "b2", "sheet_start": 1, "sheet_end": 3}]},
        {"id": "u3", "status": "GAP", "unit_id": "u3", "evidence": []},
    ]
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "modern-history", "coverage.json"), _coverage(rows))
    result = cc.test_coverage_completeness(root, "modern-history")
    assert result["books_touched"] == 2
    assert result["by_book"]["b1"] == {"COVERED": 1, "PARTIAL": 1}
    assert result["units_without_book"] == 1


def test_how_each_unit_was_covered_is_counted(tmp_path):
    rows = [
        {"id": "u1", "status": "COVERED", "unit_id": "u1", "evidence": [],
         "link": {"fully_covered": "ALL_UNIT_WORDS_PRESENT"}},
        {"id": "u2", "status": "PARTIAL", "unit_id": "u2", "evidence": [],
         "link": {"fully_covered": "SOME_UNIT_WORDS_MISSING"}},
        {"id": "u3", "status": "GAP", "unit_id": "u3"},
    ]
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "modern-history", "coverage.json"), _coverage(rows))
    result = cc.test_coverage_completeness(root, "modern-history")
    assert result["how_covered"]["ALL_UNIT_WORDS_PRESENT"] == 1
    assert result["how_covered"]["SOME_UNIT_WORDS_MISSING"] == 1
    assert result["how_covered"]["NO_LINK_BLOCK"] == 1


def test_an_empty_artifact_is_not_a_pass(tmp_path):
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "modern-history", "coverage.json"), _coverage([]))
    result = cc.test_coverage_completeness(root, "modern-history")
    assert result["has_units"] is False
    run = cc.run_coverage_completeness(root, ["modern-history"])
    assert run["all_ok"] is False


def test_missing_coverage_artifact_handled(tmp_path):
    root = str(tmp_path)
    result = cc.test_coverage_completeness(root, "modern-history")
    assert result["coverage_artifact_exists"] is False
