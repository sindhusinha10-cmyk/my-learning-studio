"""Tests for the AI tester question registry.

Every measured question must discriminate: pass on its positive fixture and
refuse its negative. A gate that has never been shown to fail is not a gate.

Stdlib only. Zero U+2013 and zero U+2014 in authored text.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STEP1 = os.path.dirname(HERE)
if STEP1 not in sys.path:
    sys.path.insert(0, STEP1)

import ai_question_registry as reg  # noqa: E402


def test_registry_is_non_empty():
    qs = reg.list_questions()
    assert len(qs) > 0


def test_every_question_has_required_fields():
    for q in reg.list_questions():
        for key in ("question_id", "flow", "phase_id", "topic_id", "subject",
                    "kind", "measured", "question", "source_citation",
                    "positive", "negative"):
            assert key in q, "question %r missing %r" % (q.get("question_id"), key)
        assert isinstance(q["question_id"], str) and q["question_id"]
        assert q["flow"] in ("G", "S", "C", "T", "B")
        assert q["kind"] in ("structure", "legibility", "link_integrity",
                             "coverage_completeness", "story_readiness",
                             "actuality", "fiction_labelling")
        assert q["subject"] in ("polity", "modern-history", "economy", "all")


def test_every_measured_question_discriminates():
    result = reg.verify_questions()
    assert result["defective"] == [], "defective questions: %r" % (result["defective"],)
    assert result["discriminating"] == result["questions_measured"]
    for r in result["results"]:
        assert r["discriminates"] is True, "%s does not discriminate" % (r["id"],)


def test_subject_filter_returns_only_that_subject():
    polity = reg.list_questions("polity")
    for q in polity:
        assert q["subject"] in ("polity", "all")


def test_subject_filter_returns_all_when_none():
    all_q = reg.list_questions(None)
    assert len(all_q) == len(reg.QUESTIONS)


def test_subject_filter_case_insensitive():
    lower = reg.list_questions("POLITY")
    mixed = reg.list_questions("Polity")
    assert len(lower) == len(mixed)


def test_owner_rules_are_present():
    ids = {q["question_id"] for q in reg.list_questions()}
    assert "Q-POL-01" in ids, "polity story question missing"
    assert "Q-HIS-01" in ids, "history actuality question missing"
    assert "Q-ECO-01" in ids, "economics fiction question missing"


def test_measured_questions_have_check_functions():
    for q in reg.list_questions():
        if q["measured"]:
            assert q.get("check") is not None, "%s is measured but has no check" % (q["question_id"],)
            assert callable(q["check"])
