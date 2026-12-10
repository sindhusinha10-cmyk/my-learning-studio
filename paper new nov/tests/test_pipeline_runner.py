"""Unit tests for pipeline_runner.py (single end-to-end pipeline)."""
import json
import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT))

import pipeline_runner as pr  # noqa: E402


@pytest.fixture(autouse=True)
def isolated_runtime(tmp_path, monkeypatch):
    monkeypatch.setattr(pr, "PIPELINE_DIR", tmp_path / "pipeline")
    monkeypatch.setattr(pr, "RUNTIME", tmp_path / "runtime")


def test_score_helpers():
    assert pr._score([{"ok": True}, {"ok": False}, {"ok": True}]) == pytest.approx(66.7, abs=0.1)
    assert pr._score([]) == 0.0
    assert pr._score(None) == 0.0
    assert pr._report_ok({"ok": True}) is True
    assert pr._report_ok({"ok": False}) is False
    assert pr._report_ok(None) is False


def test_runner_defaults():
    runner = pr.PipelineRunner(subject="modern-history")
    assert runner.subject == "modern-history"
    assert runner.min_score == pr.PIPELINE_MIN_SCORE == 90
    assert runner.continuous_mode is False
    assert runner.run_id.startswith("run-")


def test_run_default_is_single_step_and_recorded(monkeypatch):
    runner = pr.PipelineRunner(subject="modern-history")
    for no in range(6):
        monkeypatch.setattr(
            runner,
            "run_step%d" % no,
            lambda no=no: runner._close_step(no, [{"status": "PASS", "score": 100.0}]),
        )
    record = runner.run()
    assert record["continuous_mode"] is False
    assert record["status"] == "OWNER_GATE_REQUIRED"
    assert record["pending_gate"] == "OWNER_GATE_ACCEPT_TOC"
    assert len(record["steps"]) == 2  # Steps 0 and 1 only, never chained


def test_close_step_fails_below_min_score():
    runner = pr.PipelineRunner(min_score=90)
    results = [
        {"status": "PASS", "score": 95.0},
        {"status": "FAIL", "score": 40.0},
    ]
    step = runner._close_step(1, results)
    assert step["status"] == "FAIL"
    assert step["score"] == pytest.approx(67.5)


def test_close_step_passes_at_or_above_min_score():
    runner = pr.PipelineRunner(min_score=90)
    results = [
        {"status": "PASS", "score": 100.0},
        {"status": "PASS", "score": 92.0},
    ]
    step = runner._close_step(1, results)
    assert step["status"] == "PASS"


def test_close_step_gate_recorded():
    runner = pr.PipelineRunner()
    step = runner._close_step(1, [{"status": "PASS", "score": 100.0}], gate="OWNER_GATE_ACCEPT_TOC")
    assert step["gate"] == "OWNER_GATE_ACCEPT_TOC"


def test_run_persists_record_and_stops_at_gate(monkeypatch):
    runner = pr.PipelineRunner(subject="modern-history")
    # Stub every step runner so the test does not touch real runtime state.
    calls = []

    def fake_step(no, status="PASS", gate=None):
        calls.append(no)
        return runner._close_step(no, [{"status": status, "score": 100.0 if status == "PASS" else 10.0}], gate=gate)

    monkeypatch.setattr(runner, "run_step0", lambda: fake_step(0))
    monkeypatch.setattr(runner, "run_step1", lambda: fake_step(1, gate="OWNER_GATE_ACCEPT_TOC"))
    monkeypatch.setattr(runner, "run_step2", lambda: fake_step(2))
    monkeypatch.setattr(runner, "run_step3", lambda: fake_step(3))
    monkeypatch.setattr(runner, "run_step4", lambda: fake_step(4))
    monkeypatch.setattr(runner, "run_step5", lambda: fake_step(5))
    record = runner.run()
    # Stops at the Step 1 Owner gate and never advances.
    assert record["status"] == "OWNER_GATE_REQUIRED"
    assert record["pending_gate"] == "OWNER_GATE_ACCEPT_TOC"
    assert calls == [0, 1]
    assert record["path"].endswith(".json")
    persisted = json.loads((pr.PIPELINE_DIR / (record["run_id"] + ".json")).read_text(encoding="utf-8"))
    assert persisted["run_id"] == record["run_id"]


def test_run_stops_on_first_fail(monkeypatch):
    runner = pr.PipelineRunner()
    calls = []

    def fake_step(no, status="PASS"):
        calls.append(no)
        return runner._close_step(no, [{"status": status, "score": 100.0 if status == "PASS" else 10.0}])

    monkeypatch.setattr(runner, "run_step0", lambda: fake_step(0))
    monkeypatch.setattr(runner, "run_step1", lambda: fake_step(1, status="FAIL"))
    monkeypatch.setattr(runner, "run_step2", lambda: fake_step(2))
    record = runner.run()
    assert record["status"] == "STOPPED_AT_STEP_1"
    assert calls == [0, 1]


def test_latest_run_none_when_empty():
    assert pr.latest_run() is None
