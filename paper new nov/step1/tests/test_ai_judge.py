"""Tests for the AI judge harness.

The AI judge calls free_model_router.route_free_completion, so these tests
monkeypatch it to return structured JSON without any real model call.

Stdlib only. Zero U+2013 and zero U+2014 in authored text.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STEP1 = os.path.dirname(HERE)
if STEP1 not in sys.path:
    sys.path.insert(0, STEP1)

import ai_judge as aj  # noqa: E402


def _write(path, payload):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False)


def _fake_route(prompt, secrets, system, preferred=None):
    return json.dumps({
        "answers": [
            {"question_id": "Q01", "answer": "yes", "evidence": "coverage.json present", "fixtures_ok": True},
        ],
        "new_cases": [
            {"question_id": "Q01", "positive": "all artifacts present", "negative": "story missing",
             "what_counting_cannot_see": "story flow"},
        ],
        "flags": [
            {"question_id": "Q01", "severity": "low", "message": "minor observation"},
        ],
    })


def test_ai_judge_returns_structured_report(tmp_path, monkeypatch):
    monkeypatch.setattr(aj, "route_free_completion", _fake_route)
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "modern-history", "coverage.json"), {"rows": []})
    _write(os.path.join(root, "step1", "modern-history", "story.json"), {"segments": []})
    _write(os.path.join(root, "step1", "modern-history", "skeleton.json"), {"nodes": []})
    _write(os.path.join(root, "step2", "modern-history", "link.json"), {"rows": []})

    report = aj.run_ai_judge(root, ["modern-history"])
    assert report["schema"] == "ai_tester.ai_judge.v1"
    assert len(report["subjects"]) == 1
    subj = report["subjects"][0]
    assert subj["subject"] == "modern-history"
    assert subj["ai_unavailable"] is False
    assert subj["ai_response"]["answers"][0]["question_id"] == "Q01"


def test_ai_judge_handles_unavailable_model(tmp_path, monkeypatch):
    def _failing_route(*a, **k):
        raise OSError("model not admitted")
    monkeypatch.setattr(aj, "route_free_completion", _failing_route)
    root = str(tmp_path)
    report = aj.run_ai_judge(root, ["polity"])
    subj = report["subjects"][0]
    assert subj["ai_unavailable"] is True
    assert subj["ai_response"] is None


def test_ai_judge_default_subjects():
    assert aj.DEFAULT_SUBJECTS == ["polity", "modern-history", "economy"]


def test_ai_judge_never_approves_in_code():
    source = open(__import__("inspect").getfile(aj), encoding="utf-8").read()
    assert "never approve" in source.lower() or "can flag but never approve" in source
