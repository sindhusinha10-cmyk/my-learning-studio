"""Tests for step1/validator_guard.py and the Step 1 coverage gates.

Regression guard for the 2026-12-07 defect: validate() hardcoded ok=True for
gap_coverage and coverage_map, so 117/10277 nodes (1.1% coverage) was reported
as PASS and the pipeline relayed "Step 1 PASS 100%".
"""
import sys
from pathlib import Path

import pytest

STEP1 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(STEP1))

import validator_guard as vg  # noqa: E402


def test_guard_catches_low_coverage_claimed_as_pass():
    bad = {"ok": True, "checks": [
        {"check": "coverage_map", "ok": True, "detail": "Coverage: 117/10277 nodes (1.1%)"},
    ]}
    violations = vg.find_ratio_violations(bad)
    assert len(violations) == 1
    assert violations[0]["percent"] == 1.1
    with pytest.raises(vg.ValidatorGuardError):
        vg.assert_ratio_checks_real(bad)


def test_guard_accepts_healthy_coverage():
    good = {"ok": True, "checks": [
        {"check": "coverage_map", "ok": True, "detail": "Coverage: 9500/10277 nodes (92.4%)"},
    ]}
    assert vg.find_ratio_violations(good) == []
    vg.assert_ratio_checks_real(good)


def test_guard_ignores_failing_checks():
    # A check that already reports ok=False is honest; the guard is for false PASSes.
    report = {"ok": False, "checks": [
        {"check": "coverage_map", "ok": False, "detail": "Coverage 117/10277 nodes (1.1%), below minimum"},
    ]}
    assert vg.find_ratio_violations(report) == []


def test_guard_ignores_checks_without_ratio():
    report = {"ok": True, "checks": [
        {"check": "forbidden_dashes", "ok": True, "detail": "No forbidden dashes"},
    ]}
    assert vg.find_ratio_violations(report) == []


def test_summarize_reports_honest_counts():
    report = {"ok": False, "checks": [
        {"check": "a", "ok": True},
        {"check": "coverage_map", "ok": True, "detail": "Coverage: 1/100 nodes (1.0%)"},
        {"check": "c", "ok": False},
    ]}
    summary = vg.summarize(report)
    assert summary["checks_total"] == 3
    assert summary["checks_passed"] == 2
    assert summary["score"] == pytest.approx(66.7, abs=0.1)
    assert len(summary["ratio_violations"]) == 1


def test_id_alias_ratio_violation_is_caught():
    # Chief1 mail 467e2ea5 DEFECT 2: rows keyed by "id" were invisible to
    # the guard, so a contradictory ratio slipped through as a PASS claim.
    bad = {"ok": True, "checks": [
        {"id": "coverage_map", "ok": True, "detail": "117/10277 nodes (1.1%)"},
    ]}
    violations = vg.find_ratio_violations(bad)
    assert len(violations) == 1
    assert violations[0]["check"] == "coverage_map"
    assert violations[0]["percent"] == 1.1
    with pytest.raises(vg.ValidatorGuardError):
        vg.assert_ratio_checks_real(bad)


def test_check_id_alias_also_caught():
    bad = {"ok": True, "checks": [
        {"check_id": "gap_coverage", "ok": True, "detail": "50/10277 nodes (0.5%)"},
    ]}
    violations = vg.find_ratio_violations(bad)
    assert len(violations) == 1
    assert violations[0]["check"] == "gap_coverage"
    assert violations[0]["percent"] == 0.5
    with pytest.raises(vg.ValidatorGuardError):
        vg.assert_ratio_checks_real(bad)


def test_string_ok_false_is_not_a_claim():
    # Real reports contain ok as the STRING "True"/"False"; plain truthiness
    # treats both as truthy, so a failed check would look like a pass claim.
    report = {"ok": False, "checks": [
        {"check": "coverage_map", "ok": "False", "detail": "5/100 nodes (5.0%)"},
    ]}
    assert vg.find_ratio_violations(report) == []
    summary = vg.summarize(report)
    assert summary["checks_passed"] == 0


def test_string_ok_true_still_claiming():
    bad = {"ok": True, "checks": [
        {"check": "coverage_map", "ok": "True", "detail": "5/100 nodes (5.0%)"},
    ]}
    violations = vg.find_ratio_violations(bad)
    assert len(violations) == 1
    assert violations[0]["percent"] == 5.0
    with pytest.raises(vg.ValidatorGuardError):
        vg.assert_ratio_checks_real(bad)


def test_unknown_ok_type_is_not_a_claim():
    # Fail safe: a dict or a number like 7 is not a recognizable success
    # claim, so it must never be treated as a pass.
    report = {"ok": False, "checks": [
        {"check": "coverage_map", "ok": {"claimed": True}, "detail": "5/100 nodes (5.0%)"},
        {"check": "gap_coverage", "ok": 7, "detail": "5/100 nodes (5.0%)"},
    ]}
    assert vg.find_ratio_violations(report) == []
    summary = vg.summarize(report)
    assert summary["checks_total"] == 2
    assert summary["checks_passed"] == 0


def test_service_constants_are_real_gates():
    from step1 import service
    assert service.COVERAGE_MIN_PCT == 90.0
    assert service.GAP_SHARE_MAX_PCT == 10.0


# ---------------------------------------------------------------------------
# Story TOC and coverage artifact gates (step1.story.v1 / step1.coverage.v1).
# Fixtures are built in memory so the gates never depend on runtime files.
# ---------------------------------------------------------------------------

FICTION_HEADING = "## Fictional segments"
GATE_ORDER = ["G-STORY-1", "G-STORY-2", "G-COV-1", "G-COV-2", "G-COV-3", "G-COV-4"]


def _segment(seg_id, provenance="REAL", note="", source_map=None):
    return {
        "id": seg_id,
        "order": 1,
        "part": "Part 1",
        "title": "Title %s" % seg_id,
        "beat": "Explain the topic.",
        "provenance": provenance,
        "fiction_note": note,
        "subjects": ["polity"],
        "source_map": [{"book_id": "laxmikanth", "source_range": "ch 1"}]
        if source_map is None else source_map,
        "children": [],
    }


def _cov_row(unit_id, topic_id, status="COVERED", provenance="REAL", evidence=None, counts=None):
    if evidence is None:
        evidence = [{"book_id": "laxmikanth", "source_range": "ch 1"}]
    return {
        "unit_id": unit_id,
        "topic_id": topic_id,
        "topic": "Topic %s" % topic_id,
        "subtopic": "Subtopic",
        "story_segment": "seg-1",
        "story_title": "Title seg-1",
        "evidence": evidence,
        "status": status,
        "provenance": provenance,
        "counts_as_coverage": (
            status == "COVERED" and provenance == "REAL" and bool(evidence)
        ) if counts is None else counts,
    }


def _healthy_story():
    return {
        "schema": "step1.story.v1",
        "subject": "polity",
        "segments": [
            _segment("seg-1"),
            _segment("seg-2"),
            _segment("seg-3", provenance="FICTIONAL",
                     note="Illustrative classroom scene, not evidence.", source_map=[]),
        ],
    }


def _healthy_coverage():
    return {
        "schema": "step1.coverage.v1",
        "subject": "polity",
        "syllabus": {"file": "syllabus_polity.json", "units": 3},
        "rows": [
            _cov_row("unit-1", "t1"),
            _cov_row("unit-2", "t2"),
            _cov_row("unit-3", "t3"),
        ],
        "totals": {
            "units": 3,
            "covered_real": 3,
            "partial": 0,
            "gap": 0,
            "topic_coverage_pct": 100.0,
            "fiction_segments": 1,
            "segments": 3,
        },
    }


def _healthy_md():
    return (
        "# Coverage\n\n"
        "## Unit rollup\n\n"
        "- unit-1: covered\n"
        "- unit-2: covered\n"
        "- unit-3: covered\n\n"
        + FICTION_HEADING + "\n\n"
        "- seg-3: Illustrative classroom scene, not evidence.\n"
    )


def test_story_and_coverage_gates_pass_on_healthy_artifacts():
    result = vg.run_story_coverage_gates(_healthy_story(), _healthy_coverage(), _healthy_md())
    assert result["ok"] is True
    assert all(check["ok"] for check in result["checks"])
    assert vg.check_story_gates(_healthy_story()) == []
    assert vg.check_coverage_rows(_healthy_coverage()) == []
    assert vg.check_coverage_floor(_healthy_coverage()) == []
    assert vg.check_fiction_listed(_healthy_story(), _healthy_md()) == []


def test_fictional_segment_with_empty_note_fails_story1():
    story = _healthy_story()
    story["segments"][2]["fiction_note"] = "   "
    problems = vg.check_story_gates(story)
    assert any(p.startswith("G-STORY-1:") and "seg-3" in p for p in problems)
    # The two REAL segments are untouched by this defect.
    assert not any("seg-1" in p or "seg-2" in p for p in problems)


def test_fictional_segment_missing_from_md_section_fails_story2():
    no_heading = "# Coverage\n\n## Unit rollup\n\n- unit-1: 2 topics\n"
    problems = vg.check_fiction_listed(_healthy_story(), no_heading)
    assert problems and all(p.startswith("G-STORY-2:") for p in problems)
    assert any("seg-3" in p for p in problems)

    wrong_entry = FICTION_HEADING + "\n\n- seg-9: something else\n"
    problems = vg.check_fiction_listed(_healthy_story(), wrong_entry)
    assert any("seg-3" in p for p in problems)

    listed = FICTION_HEADING + "\n\n- seg-3:\n"
    problems = vg.check_fiction_listed(_healthy_story(), listed)
    assert any("empty note" in p for p in problems)


def test_fiction_row_claimed_as_coverage_fails_cov2():
    coverage = _healthy_coverage()
    coverage["rows"].append(
        _cov_row("unit-4", "t4", status="GAP", provenance="FICTIONAL", evidence=[], counts=True)
    )
    problems = vg.check_coverage_rows(coverage)
    assert any(p.startswith("G-COV-2:") and "row[3]" in p for p in problems)
    assert not any(p.startswith("G-COV-3:") for p in problems)


def test_duplicate_unit_id_fails_cov3():
    coverage = _healthy_coverage()
    coverage["rows"].append(_cov_row("unit-1", "t4"))
    problems = vg.check_coverage_rows(coverage)
    assert any(p.startswith("G-COV-3:") and "unit-1" in p and "2 times" in p for p in problems)

    bad_status = _healthy_coverage()
    bad_status["rows"][0]["status"] = "MOSTLY"
    problems = vg.check_coverage_rows(bad_status)
    assert any(p.startswith("G-COV-3:") and "status" in p for p in problems)


def test_totals_disagreeing_with_rows_fail_cov1_with_recomputed_pct():
    coverage = _healthy_coverage()
    coverage["rows"].append(
        _cov_row("unit-4", "t4", status="GAP", provenance="FICTIONAL", evidence=[])
    )
    # Rows now give 3 of 4 topics covered, but totals still claim 100.0.
    problems = vg.check_coverage_floor(coverage)
    assert any(p.startswith("G-COV-1:") and "topic_coverage_pct" in p for p in problems)
    assert any("75.0" in p for p in problems)
    assert any("below" in p and "75.0" in p for p in problems)

    result = vg.run_story_coverage_gates(_healthy_story(), coverage, _healthy_md())
    g_cov_1 = [c for c in result["checks"] if c["check"] == "G-COV-1"][0]
    assert g_cov_1["ok"] is False
    assert "3/4 units (75.0%)" in g_cov_1["detail"]
    assert result["ok"] is False

    # Inconsistent totals alone, with the floor genuinely met, is a totals
    # problem only: it must not be relabelled as a floor failure.
    inflated = _healthy_coverage()
    inflated["totals"]["covered_real"] = 2
    only_totals = vg.check_coverage_floor(inflated)
    assert any("covered_real" in p for p in only_totals)
    assert not any("below" in p for p in only_totals)


def test_real_segment_with_empty_source_map_fails_cov4():
    story = _healthy_story()
    story["segments"][0]["source_map"] = []
    assert any(
        p.startswith("G-COV-4:") and "seg-1" in p for p in vg.check_story_gates(story)
    )
    assert any(
        p.startswith("G-COV-4:") and "seg-1" in p for p in vg.check_segment_evidence(story)
    )

    bookless = _healthy_story()
    bookless["segments"][0]["source_map"] = [{"source_range": "ch 1"}]
    problems = vg.check_segment_evidence(bookless)
    assert any("book_id" in p for p in problems)

    result = vg.run_story_coverage_gates(story, _healthy_coverage(), _healthy_md())
    g_cov_4 = [c for c in result["checks"] if c["check"] == "G-COV-4"][0]
    assert g_cov_4["ok"] is False
    assert "seg-1" in g_cov_4["detail"]


def test_run_story_coverage_gates_returns_six_checks_in_order():
    result = vg.run_story_coverage_gates(_healthy_story(), _healthy_coverage(), _healthy_md())
    assert [c["check"] for c in result["checks"]] == GATE_ORDER
    assert GATE_ORDER == list(vg.STORY_GATE_IDS)
    for check in result["checks"]:
        assert set(check) == {"check", "ok", "detail"}
        assert check["ok"] is True
        assert any(ch.isdigit() for ch in check["detail"])
