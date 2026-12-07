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
