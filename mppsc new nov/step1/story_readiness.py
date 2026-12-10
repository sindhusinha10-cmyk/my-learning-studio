"""Story readiness tester.

Subject-specific content rules, measured not asserted:

- Polity: does an actual story exist here, not only a teaching frame? Reported
  per segment, including where there is no story.
- History: real-versus-invented proportion measured from provenance - the
  number, the method, and the exceptions. The 99% threshold is the Owner's;
  this tester measures and reports it, never decides it is met.
- Economics: how many segments are real, how many are labelled fiction, and
  whether any fiction carries a factual claim (dates, statutes, numbers).

Deterministic only. Stdlib only. Zero U+2013 and zero U+2014 in authored text.
"""

from __future__ import annotations

import json
import os
import re
from typing import Any, Dict, List, Optional

HISTORY_REAL_MIN_PCT = 99.0
_POLITY_STORY_KEYS = ("story", "narrative", "actual", "event", "happened", "occurred")


def _read_json(path: str) -> Optional[Any]:
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def load_story(root: str, subject: str) -> Optional[Dict[str, Any]]:
    """Load the Step 1 story artifact for one subject."""
    path = os.path.join(root, "step1", subject, "story.json")
    return _read_json(path)


def _segments(story: Optional[Dict[str, Any]]) -> List[Dict[str, Any]]:
    if not isinstance(story, dict):
        return []
    segs = story.get("segments")
    if isinstance(segs, list):
        return [s for s in segs if isinstance(s, dict)]
    return []


def _pct(part: int, whole: int) -> float:
    if whole <= 0:
        return 0.0
    return round(100.0 * part / whole, 1)


def _text_of(segment: Dict[str, Any]) -> str:
    parts = []
    for key in ("text", "content", "prose", "body", "summary"):
        v = segment.get(key)
        if isinstance(v, str) and v.strip():
            parts.append(v.strip())
    return " ".join(parts)


def _has_factual_claim(text: str) -> bool:
    """Crude detector: dates, statutes, section numbers, years, or numbers."""
    patterns = [
        r"\b\d{4}\b",                 # year
        r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2}",  # month date
        r"\b(?:Article|Section|Act|Rule|Clause)\s+\d+",  # statute/section
        r"\b\d+(\.\d+)?\s*(?:crore|lakh|million|billion|percent|%)",  # numbers with units
    ]
    return any(re.search(p, text, re.IGNORECASE) for p in patterns)


def test_story_readiness(root: str, subject: str) -> Dict[str, Any]:
    """Run story readiness checks against one subject's story artifact.

    Returns measured facts only - counts, percentages, provenance classification.
    """
    story = load_story(root, subject)
    segs = _segments(story)

    total = len(segs)
    real = sum(1 for s in segs if str(s.get("provenance") or "").upper() == "REAL")
    fictional = sum(1 for s in segs if str(s.get("provenance") or "").upper() == "FICTIONAL")
    other = total - real - fictional

    unlabelled_fiction = 0
    fiction_carrying_facts = 0
    actual_story_segments = 0
    teaching_frame_segments = 0

    for s in segs:
        prov = str(s.get("provenance") or "").upper()
        if prov == "FICTIONAL":
            if not str(s.get("fiction_note") or "").strip():
                unlabelled_fiction += 1
            if _has_factual_claim(_text_of(s)):
                fiction_carrying_facts += 1
        if prov == "REAL":
            txt = _text_of(s)
            if any(k in txt.lower() for k in _POLITY_STORY_KEYS):
                actual_story_segments += 1
            else:
                teaching_frame_segments += 1

    summary = story.get("coverage_summary") if isinstance(story, dict) else None
    unplaced = int(summary.get("unplaced_units") or 0) if isinstance(summary, dict) else 0
    units = int(summary.get("units") or 0) if isinstance(summary, dict) else 0

    unframed = story.get("unframed_topics") if isinstance(story, dict) else None
    unframed_count = len(unframed) if isinstance(unframed, list) else 0

    fiction_refused = story.get("fiction_refused") if isinstance(story, dict) else None
    fiction_refused_count = len(fiction_refused) if isinstance(fiction_refused, list) else 0

    # Subject-specific assessments
    polity_has_actual_story = (
        subject.casefold() == "polity"
        and real > 0
        and unplaced == 0
    )
    history_real_pct = _pct(real, total) if subject.casefold() == "modern-history" else 0.0
    history_meets_99 = history_real_pct >= HISTORY_REAL_MIN_PCT
    economics_fiction_clean = (
        subject.casefold() == "economy"
        and unlabelled_fiction == 0
        and fiction_carrying_facts == 0
    )

    return {
        "subject": subject,
        "story_artifact_exists": story is not None,
        "total_segments": total,
        "real_segments": real,
        "fictional_segments": fictional,
        "other_segments": other,
        "real_pct": _pct(real, total),
        "fictional_pct": _pct(fictional, total),
        "unlabelled_fiction": unlabelled_fiction,
        "fiction_carrying_facts": fiction_carrying_facts,
        "actual_story_segments": actual_story_segments,
        "teaching_frame_segments": teaching_frame_segments,
        "unplaced_units": unplaced,
        "total_units": units,
        "unframed_topics": unframed_count,
        "fiction_refused": fiction_refused_count,
        # Subject-specific booleans
        "polity_has_actual_story": polity_has_actual_story,
        "history_real_pct": history_real_pct,
        "history_meets_99_percent": history_meets_99,
        "economics_fiction_clean": economics_fiction_clean,
    }


def run_story_readiness(root: str, subjects: List[str]) -> Dict[str, Any]:
    """Run story readiness across subjects."""
    per_subject = [test_story_readiness(root, s) for s in subjects]
    return {
        "schema": "step1.story.readiness.v1",
        "subjects": per_subject,
    }
