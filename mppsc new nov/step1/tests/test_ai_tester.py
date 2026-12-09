"""Tests for the deterministic AI tester evidence layer.

The point of these tests is the same as the point of the tester: a check that
has never been shown to fail is not a check. Every question is proven to
discriminate between a good fixture and a bad one, and the measurements are
proven to count what they claim to count.

Zero U+2013 and zero U+2014 in authored text.
"""

from __future__ import annotations

import json
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
STEP1 = os.path.dirname(HERE)
if STEP1 not in sys.path:
    sys.path.insert(0, STEP1)

import ai_tester  # noqa: E402


# ------------------------------------------------------------ self check


def test_every_question_discriminates():
    """Each question must pass its positive fixture and refuse its negative."""
    result = ai_tester.verify_questions()
    assert result["questions"] == len(ai_tester.QUESTIONS)
    assert result["defective"] == [], "questions that do not discriminate: %s" % (
        result["defective"],
    )
    assert result["discriminating"] == result["questions"]


def test_questions_have_both_fixtures():
    for q in ai_tester.QUESTIONS:
        assert "positive" in q, "%s has no positive fixture" % q["id"]
        assert "negative" in q, "%s has no negative fixture" % q["id"]
        assert callable(q["check"]), "%s check is not callable" % q["id"]
        assert q.get("question"), "%s has no question text" % q["id"]


# ------------------------------------------------------------ measurement


def _cov(rows):
    return {"rows": rows}


def test_coverage_counts_by_status():
    cov = _cov(
        [
            {"status": "COVERED"},
            {"status": "COVERED"},
            {"status": "PARTIAL"},
            {"status": "GAP"},
        ]
    )
    m = ai_tester.measure_coverage(cov)
    assert m["units"] == 4
    assert m["covered"] == 2
    assert m["partial"] == 1
    assert m["gap"] == 1
    assert m["covered_pct"] == 50.0


def test_coverage_unknown_status_is_counted_not_ignored():
    """An unrecognised status must not silently vanish from the denominator."""
    m = ai_tester.measure_coverage(_cov([{"status": "COVERED"}, {"status": "WEIRD"}]))
    assert m["units"] == 2
    assert m["status_counts"].get("WEIRD") == 1


def test_empty_coverage_scores_zero_not_hundred():
    """The original defect: an empty artifact must fail, never pass."""
    m = ai_tester.measure_coverage(_cov([]))
    assert m["units"] == 0
    assert m["covered_pct"] == 0.0


def test_missing_link_block_is_counted():
    m = ai_tester.measure_link_integrity(
        _cov([{"link": {"locator": {"sheet": 3}}}, {"status": "COVERED"}])
    )
    assert m["rows"] == 2
    assert m["missing_link_block"] == 1


def test_missing_locator_is_counted():
    m = ai_tester.measure_link_integrity(
        _cov([{"link": {"locator": None}}, {"link": {"locator": {"sheet": 3}}}])
    )
    assert m["missing_locator"] == 1


def test_refused_scope_is_counted():
    m = ai_tester.measure_link_integrity(_cov([{"link": {"scope": "REFUSED", "locator": 1}}]))
    assert m["scope_refused"] == 1


def test_provenance_counts_real_and_fictional():
    story = {
        "segments": [
            {"provenance": "REAL"},
            {"provenance": "REAL"},
            {"provenance": "FICTIONAL", "fiction_note": "illustrative example"},
        ]
    }
    m = ai_tester.measure_provenance(story)
    assert m["segments"] == 3
    assert m["real"] == 2
    assert m["fictional"] == 1
    assert m["real_pct"] == 66.7
    assert m["unlabelled_fiction"] == 0


def test_fiction_without_a_note_is_flagged():
    story = {"segments": [{"provenance": "FICTIONAL", "fiction_note": ""}]}
    m = ai_tester.measure_provenance(story)
    assert m["unlabelled_fiction"] == 1


def test_story_placement_reads_the_summary():
    story = {"coverage_summary": {"units": 100, "unplaced_units": 25}, "unframed_topics": [1, 2]}
    m = ai_tester.measure_story_placement(story)
    assert m["units"] == 100
    assert m["unplaced_units"] == 25
    assert m["unplaced_pct"] == 25.0
    assert m["unframed_topics"] == 2


# ------------------------------------------------------------ end to end


def _write(path, payload):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(payload, fh)


def test_run_on_a_temp_subject(tmp_path):
    root = str(tmp_path)
    base = os.path.join(root, "step1", "demo")
    _write(
        os.path.join(base, "coverage.json"),
        {
            "rows": [
                {"status": "COVERED", "link": {"locator": {"sheet": 1}}},
                {"status": "COVERED", "link": {"locator": {"sheet": 2}}},
            ]
        },
    )
    _write(
        os.path.join(base, "story.json"),
        {
            "segments": [{"provenance": "REAL", "fiction_note": ""}],
            "coverage_summary": {"units": 2, "unplaced_units": 0},
            "unframed_topics": [],
        },
    )
    _write(os.path.join(base, "skeleton.json"), {"nodes": [{"id": "n1", "title": "T"}]})

    result = ai_tester.test_subject(root, "demo")
    assert result["evidence"]["present"]["coverage"] is True
    assert result["evidence"]["present"]["skeleton"] is True
    # Q07 is the history actuality question: one REAL segment is 100 percent.
    verdicts = {v["id"]: v["ok"] for v in result["verdicts"]}
    assert verdicts["Q01"] is True
    assert verdicts["Q02"] is True
    assert verdicts["Q03"] is True
    assert verdicts["Q04"] is True
    assert verdicts["Q05"] is True
    assert verdicts["Q06"] is True
    assert verdicts["Q07"] is True
    assert verdicts["Q08"] is True
    assert result["failed"] == 0


def test_missing_artifacts_fail_closed(tmp_path):
    result = ai_tester.test_subject(str(tmp_path), "absent")
    assert result["evidence"]["present"]["coverage"] is False
    verdicts = {v["id"]: v["ok"] for v in result["verdicts"]}
    assert verdicts["Q01"] is False
    assert result["score_pct"] < 100.0


def test_report_is_written(tmp_path):
    root = str(tmp_path)
    out = os.path.join(root, "report.json")
    report = ai_tester.write_report(root, ["absent"], out)
    assert os.path.exists(out)
    with open(out, encoding="utf-8") as fh:
        on_disk = json.load(fh)
    assert on_disk["schema"] == ai_tester.SCHEMA
    assert on_disk["tester_self_check"]["defective"] == []
    assert report["summary"]["subjects"] == 1


def test_no_forbidden_dashes_in_module():
    """The repository rule applies to this file too."""
    with open(os.path.join(STEP1, "ai_tester.py"), encoding="utf-8") as fh:
        text = fh.read()
    assert "\u2013" not in text
    assert "\u2014" not in text
