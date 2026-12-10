"""Tests for story readiness.

Polity: actual story exists, not only a teaching frame.
History: real-versus-invented proportion measured from provenance (99% threshold).
Economics: real segments vs labelled fiction, fiction never carries facts.

Every check has a refusing case.

Stdlib only. Zero U+2013 and zero U+2014 in authored text.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STEP1 = os.path.dirname(HERE)
if STEP1 not in sys.path:
    sys.path.insert(0, STEP1)

import story_readiness as sr  # noqa: E402


def _write(path, payload):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False)


def _story(segments, coverage_summary=None, unframed=None, fiction_refused=None):
    payload = {"schema": "step1.story.v1", "segments": segments}
    if coverage_summary is not None:
        payload["coverage_summary"] = coverage_summary
    if unframed is not None:
        payload["unframed_topics"] = unframed
    if fiction_refused is not None:
        payload["fiction_refused"] = fiction_refused
    return payload


def test_polity_actual_story_passes(tmp_path):
    segs = [
        {"provenance": "REAL", "text": "The event of 1950 saw Article 136 adopted by the Constituent Assembly."},
        {"provenance": "REAL", "text": "The Supreme Court may grant SLP against any judgment, as occurred in multiple cases."},
    ]
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "polity", "story.json"),
           _story(segs, coverage_summary={"units": 2, "unplaced_units": 0}))
    result = sr.test_story_readiness(root, "polity")
    assert result["polity_has_actual_story"] is True
    assert result["actual_story_segments"] == 2


def test_polity_no_story_fails(tmp_path):
    segs = [
        {"provenance": "FICTIONAL", "text": "Imagine a classroom where Article 136 is taught."},
    ]
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "polity", "story.json"),
           _story(segs, coverage_summary={"units": 1, "unplaced_units": 0}))
    result = sr.test_story_readiness(root, "polity")
    assert result["polity_has_actual_story"] is False


def test_history_99_percent_passes(tmp_path):
    segs = [{"provenance": "REAL", "text": "The Battle of Plassey was fought in 1757."}] * 99
    segs.append({"provenance": "FICTIONAL", "text": "An imagined conversation between Clive and Mir Jafar.",
                 "fiction_note": "Illustrative example only."})
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "modern-history", "story.json"), _story(segs))
    result = sr.test_story_readiness(root, "modern-history")
    assert result["history_real_pct"] == 99.0
    assert result["history_meets_99_percent"] is True


def test_history_below_99_fails(tmp_path):
    segs = [{"provenance": "REAL", "text": "Fact."}] * 50
    segs.extend([{"provenance": "FICTIONAL", "text": "Invented."}] * 50)
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "modern-history", "story.json"), _story(segs))
    result = sr.test_story_readiness(root, "modern-history")
    assert result["history_real_pct"] == 50.0
    assert result["history_meets_99_percent"] is False


def test_economics_fiction_labelled_passes(tmp_path):
    segs = [
        {"provenance": "REAL", "text": "GDP growth was 7 percent in 2023-24."},
        {"provenance": "FICTIONAL", "text": "Imagine a farmer selling wheat at the mandi.",
         "fiction_note": "Illustrative example only."},
    ]
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "economy", "story.json"), _story(segs))
    result = sr.test_story_readiness(root, "economy")
    assert result["economics_fiction_clean"] is True
    assert result["unlabelled_fiction"] == 0
    assert result["fiction_carrying_facts"] == 0


def test_economics_unlabelled_fiction_fails(tmp_path):
    segs = [
        {"provenance": "REAL", "text": "GDP growth was 7 percent."},
        {"provenance": "FICTIONAL", "text": "A farmer sells wheat."},
    ]
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "economy", "story.json"), _story(segs))
    result = sr.test_story_readiness(root, "economy")
    assert result["unlabelled_fiction"] == 1
    assert result["economics_fiction_clean"] is False


def test_economics_fiction_carrying_facts_fails(tmp_path):
    segs = [
        {"provenance": "FICTIONAL", "text": "In 1991, India liberalised its economy under PV Narasimha Rao.",
         "fiction_note": "Illustrative."},
    ]
    root = str(tmp_path)
    _write(os.path.join(root, "step1", "economy", "story.json"), _story(segs))
    result = sr.test_story_readiness(root, "economy")
    assert result["fiction_carrying_facts"] == 1
    assert result["economics_fiction_clean"] is False


def test_missing_story_artifact_handled(tmp_path):
    root = str(tmp_path)
    result = sr.test_story_readiness(root, "polity")
    assert result["story_artifact_exists"] is False
