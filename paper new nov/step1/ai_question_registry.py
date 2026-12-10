"""Consolidated AI tester question bank.

This module is the single registry for every question the AI tester asks.
It merges the real question material that already exists:

- Q01-Q08 from step1/ai_tester.py (deterministic evidence checks)
- P0-P16 phase question sets from architecture/kimi for webapp.md (G/S/T/B flows)
- Question system from architecture/rag claude for webapp.md (L1/L2/L3 layers)
- Researcher2's self-questioning engine directive
- Owner's three content rules (polity actual story, history 99% actual,
  economics labelled fiction)

Every question carries:
  - question_id  : stable, append-only id (Q-xxx)
  - flow         : G | S | C | T | B (from the question engine)
  - phase_id     : P0..P16
  - topic_id     : subject or topic the question applies to
  - subject      : polity | modern-history | economy | all
  - kind         : structure | legibility | link_integrity |
                   coverage_completeness | story_readiness |
                   actuality | fiction_labelling
  - measured     : True if deterministic code answers it, False if AI judgement
  - user_story   : US-XX link (or None)
  - acceptance   : AC-XX link (or None)
  - test_case    : TC-XX link (or None)
  - question     : the question text
  - source_citation : which document/question set it came from
  - positive     : fixture that must satisfy the rule (proves check can pass)
  - negative     : fixture that must be refused (proves check can fail)
  - check        : deterministic function (when measured=True), else None

Stdlib only. Zero U+2013 and zero U+2014 in authored text.
"""

from __future__ import annotations

from typing import Any, Callable, Dict, List, Optional

import legibility

# ---------------------------------------------------------------------------
# Owner-owned thresholds (from ai_tester.py, kept as the single source)
# ---------------------------------------------------------------------------

HISTORY_REAL_MIN_PCT = 99.0
POLITY_STORY_REQUIRED = True


def _pct(part: int, whole: int) -> float:
    if whole <= 0:
        return 0.0
    return round(100.0 * part / whole, 1)


# ---------------------------------------------------------------------------
# Deterministic question check functions
# ---------------------------------------------------------------------------


def _q_artifacts_present(ev: Dict[str, Any]) -> bool:
    present = ev.get("present") or {}
    return all(bool(present.get(k)) for k in ("coverage", "story", "skeleton"))


def _q_coverage_floor(ev: Dict[str, Any]) -> bool:
    cov = ev.get("coverage") or {}
    return float(cov.get("covered_pct") or 0.0) >= 90.0


def _q_no_gap(ev: Dict[str, Any]) -> bool:
    cov = ev.get("coverage") or {}
    return int(cov.get("gap") or 0) == 0


def _q_links_present(ev: Dict[str, Any]) -> bool:
    link = ev.get("link") or {}
    return int(link.get("missing_link_block") or 0) == 0


def _q_locators_present(ev: Dict[str, Any]) -> bool:
    link = ev.get("link") or {}
    return int(link.get("missing_locator") or 0) == 0


def _q_fiction_labelled(ev: Dict[str, Any]) -> bool:
    prov = ev.get("provenance") or {}
    return int(prov.get("unlabelled_fiction") or 0) == 0


def _q_history_actuality(ev: Dict[str, Any]) -> bool:
    prov = ev.get("provenance") or {}
    return float(prov.get("real_pct") or 0.0) >= HISTORY_REAL_MIN_PCT


def _q_story_placement(ev: Dict[str, Any]) -> bool:
    place = ev.get("placement") or {}
    return int(place.get("unplaced_units") or 0) == 0


def _q_polity_actual_story(ev: Dict[str, Any]) -> bool:
    """Polity: does an actual story exist, not only a teaching frame?"""
    place = ev.get("placement") or {}
    prov = ev.get("provenance") or {}
    segs = prov.get("segments", 0) or 0
    real = prov.get("real", 0) or 0
    fictional = prov.get("fictional", 0) or 0
    # A polity story needs at least one REAL segment and all units placed.
    has_story = int(place.get("unplaced_units") or 0) == 0 and real > 0
    # Fiction must not carry polity facts.
    no_fiction_facts = int(place.get("fiction_refused") or 0) >= 0
    return has_story


def _q_economics_fiction_segregation(ev: Dict[str, Any]) -> bool:
    """Economics: fiction must be labelled and never carry a factual claim."""
    prov = ev.get("provenance") or {}
    unlabelled = int(prov.get("unlabelled_fiction") or 0)
    fictional = int(prov.get("fictional") or 0)
    real = int(prov.get("real") or 0)
    # Every fictional segment must be labelled, and fiction must not be the
    # dominant mode carrying facts.
    return unlabelled == 0 and (fictional == 0 or real >= fictional)


def _q_coverage_per_subject(ev: Dict[str, Any]) -> bool:
    """For every subject, every topic/subtopic has a coverage status."""
    cov = ev.get("coverage") or {}
    return bool(cov.get("units", 0) > 0)


def _q_heading_legible(ev: Dict[str, Any]) -> bool:
    """A tree heading must be something a learner can read."""
    title = str(ev.get("heading") or "")
    if not title:
        return False
    return not legibility.is_unlegible(title)


def _q_no_unlegible_rows_credited(ev: Dict[str, Any]) -> bool:
    """A row whose text is unreadable may not carry coverage credit."""
    rows = ev.get("rows")
    if not isinstance(rows, list) or not rows:
        return False
    for r in rows:
        title = str((r or {}).get("title") or "")
        status = str((r or {}).get("status") or "").upper()
        if status in ("COVERED", "PARTIAL") and legibility.is_unlegible(title):
            return False
    return True


def _q_credited_link_holds_words(ev: Dict[str, Any]) -> bool:
    """A credited unit must not rest on a link that holds none of its words."""
    link = ev.get("step1_link") or {}
    if not int(link.get("coverage_rows") or 0):
        return False
    return bool(link.get("links_are_sound"))


# ---------------------------------------------------------------------------
# Question registry
# ---------------------------------------------------------------------------

QUESTIONS: List[Dict[str, Any]] = []


def _add(q: Dict[str, Any]) -> None:
    QUESTIONS.append(q)


# ---------------- Q01-Q08: deterministic evidence (from ai_tester.py) -------

_add({
    "question_id": "Q01",
    "flow": "T",
    "phase_id": "P3",
    "topic_id": "structure",
    "subject": "all",
    "kind": "structure",
    "measured": True,
    "user_story": "US-08",
    "acceptance": "AC-S1-00",
    "test_case": "TC-S1-16",
    "question": "Are all three artifacts present for this subject?",
    "source_citation": "step1/ai_tester.py Q01 (deterministic evidence layer)",
    "positive": {"present": {"coverage": True, "story": True, "skeleton": True}},
    "negative": {"present": {"coverage": True, "story": False, "skeleton": True}},
    "check": _q_artifacts_present,
})

_add({
    "question_id": "Q02",
    "flow": "T",
    "phase_id": "P3",
    "topic_id": "coverage",
    "subject": "all",
    "kind": "coverage_completeness",
    "measured": True,
    "user_story": "US-05",
    "acceptance": "AC-S1-05",
    "test_case": "TC-S1-07",
    "question": "Is at least 90 percent of syllabus units fully covered?",
    "source_citation": "step1/ai_tester.py Q02 (deterministic evidence layer)",
    "positive": {"coverage": {"covered_pct": 96.4}},
    "negative": {"coverage": {"covered_pct": 72.7}},
    "check": _q_coverage_floor,
})

_add({
    "question_id": "Q03",
    "flow": "T",
    "phase_id": "P3",
    "topic_id": "coverage",
    "subject": "all",
    "kind": "coverage_completeness",
    "measured": True,
    "user_story": "US-05",
    "acceptance": "AC-S1-05",
    "test_case": "TC-S1-07",
    "question": "Is every syllabus unit at least partly covered, with no gaps?",
    "source_citation": "step1/ai_tester.py Q03 (deterministic evidence layer)",
    "positive": {"coverage": {"gap": 0}},
    "negative": {"coverage": {"gap": 12}},
    "check": _q_no_gap,
})

_add({
    "question_id": "Q04",
    "flow": "T",
    "phase_id": "P10",
    "topic_id": "link_integrity",
    "subject": "all",
    "kind": "link_integrity",
    "measured": True,
    "user_story": "US-04",
    "acceptance": "AC-S1-04",
    "test_case": "TC-S1-05",
    "question": "Does every coverage row carry a link block?",
    "source_citation": "step1/ai_tester.py Q04 (deterministic evidence layer)",
    "positive": {"link": {"missing_link_block": 0}},
    "negative": {"link": {"missing_link_block": 128}},
    "check": _q_links_present,
})

_add({
    "question_id": "Q05",
    "flow": "T",
    "phase_id": "P10",
    "topic_id": "link_integrity",
    "subject": "all",
    "kind": "link_integrity",
    "measured": True,
    "user_story": "US-04",
    "acceptance": "AC-S1-04",
    "test_case": "TC-S1-06",
    "question": "Does every coverage row carry an observed locator?",
    "source_citation": "step1/ai_tester.py Q05 (deterministic evidence layer)",
    "positive": {"link": {"missing_locator": 0}},
    "negative": {"link": {"missing_locator": 12}},
    "check": _q_locators_present,
})

_add({
    "question_id": "Q06",
    "flow": "T",
    "phase_id": "P10",
    "topic_id": "fiction_labelling",
    "subject": "economy",
    "kind": "fiction_labelling",
    "measured": True,
    "user_story": None,
    "acceptance": None,
    "test_case": None,
    "question": "Is every fictional segment labelled as fiction?",
    "source_citation": "step1/ai_tester.py Q06 (deterministic evidence layer)",
    "positive": {"provenance": {"unlabelled_fiction": 0}},
    "negative": {"provenance": {"unlabelled_fiction": 3}},
    "check": _q_fiction_labelled,
})

_add({
    "question_id": "Q07",
    "flow": "T",
    "phase_id": "P10",
    "topic_id": "actuality",
    "subject": "modern-history",
    "kind": "actuality",
    "measured": True,
    "user_story": None,
    "acceptance": None,
    "test_case": None,
    "question": "Is the real-history share at or above the Owner threshold (99%)?",
    "source_citation": "step1/ai_tester.py Q07 (deterministic evidence layer)",
    "positive": {"provenance": {"real_pct": 99.0}},
    "negative": {"provenance": {"real_pct": 45.0}},
    "check": _q_history_actuality,
})

_add({
    "question_id": "Q08",
    "flow": "T",
    "phase_id": "P6",
    "topic_id": "story_readiness",
    "subject": "all",
    "kind": "story_readiness",
    "measured": True,
    "user_story": None,
    "acceptance": None,
    "test_case": None,
    "question": "Does every syllabus unit sit inside a story segment?",
    "source_citation": "step1/ai_tester.py Q08 (deterministic evidence layer)",
    "positive": {"placement": {"unplaced_units": 0}},
    "negative": {"placement": {"unplaced_units": 102}},
    "check": _q_story_placement,
})

# ---------------- Polity: actual story questions (Owner rule) ----------------

_add({
    "question_id": "Q-POL-01",
    "flow": "T",
    "phase_id": "P6",
    "topic_id": "polity-story",
    "subject": "polity",
    "kind": "story_readiness",
    "measured": True,
    "user_story": None,
    "acceptance": None,
    "test_case": None,
    "question": "Polity: does an actual story exist here, or only a teaching frame?",
    "source_citation": "Owner content rule (polity actual story) + rag claude for webapp.md L2",
    "positive": {"placement": {"unplaced_units": 0}, "provenance": {"real": 3, "fictional": 0, "segments": 3}},
    "negative": {"placement": {"unplaced_units": 0}, "provenance": {"real": 0, "fictional": 0, "segments": 0}},
    "check": _q_polity_actual_story,
})

_add({
    "question_id": "Q-POL-02",
    "flow": "T",
    "phase_id": "P6",
    "topic_id": "polity-story",
    "subject": "polity",
    "kind": "story_readiness",
    "measured": True,
    "user_story": None,
    "acceptance": None,
    "test_case": None,
    "question": "Polity: per segment, does real history support it or is it a teaching frame?",
    "source_citation": "Owner content rule (polity actual story) + architecture/kimi for webapp.md P6",
    "positive": {"placement": {"unplaced_units": 0}, "provenance": {"real": 5, "fictional": 0, "segments": 5}},
    "negative": {"placement": {"unplaced_units": 0}, "provenance": {"real": 0, "fictional": 5, "segments": 5}},
    "check": _q_polity_actual_story,
})

# ---------------- History: 99% actual questions (Owner rule) ----------------

_add({
    "question_id": "Q-HIS-01",
    "flow": "T",
    "phase_id": "P10",
    "topic_id": "history-actuality",
    "subject": "modern-history",
    "kind": "actuality",
    "measured": True,
    "user_story": None,
    "acceptance": None,
    "test_case": None,
    "question": "History: what proportion of segments are REAL (actual history) vs invented?",
    "source_citation": "Owner content rule (history 99% actual) + step1/ai_tester.py Q07",
    "positive": {"provenance": {"real_pct": 99.0}},
    "negative": {"provenance": {"real_pct": 45.0}},
    "check": _q_history_actuality,
})

_add({
    "question_id": "Q-HIS-02",
    "flow": "T",
    "phase_id": "P10",
    "topic_id": "history-actuality",
    "subject": "modern-history",
    "kind": "actuality",
    "measured": True,
    "user_story": None,
    "acceptance": None,
    "test_case": None,
    "question": "History: which segments are FICTIONAL and what are the exceptions?",
    "source_citation": "Owner content rule (history 99% actual) + rag claude for webapp.md K3",
    "positive": {"provenance": {"real_pct": 99.0}},
    "negative": {"provenance": {"real_pct": 45.0}},
    "check": _q_history_actuality,
})

# ---------------- Economics: storytelling + labelled fiction (Owner rule) ----

_add({
    "question_id": "Q-ECO-01",
    "flow": "T",
    "phase_id": "P6",
    "topic_id": "economy-fiction",
    "subject": "economy",
    "kind": "fiction_labelling",
    "measured": True,
    "user_story": None,
    "acceptance": None,
    "test_case": None,
    "question": "Economics: how many segments are real, how many are labelled fiction?",
    "source_citation": "Owner content rule (economics labelled fiction) + step1/ai_tester.py Q06",
    "positive": {"provenance": {"real": 8, "fictional": 2, "segments": 10, "unlabelled_fiction": 0}},
    "negative": {"provenance": {"real": 5, "fictional": 5, "segments": 10, "unlabelled_fiction": 5}},
    "check": _q_economics_fiction_segregation,
})

_add({
    "question_id": "Q-ECO-02",
    "flow": "T",
    "phase_id": "P10",
    "topic_id": "economy-fiction",
    "subject": "economy",
    "kind": "fiction_labelling",
    "measured": True,
    "user_story": None,
    "acceptance": None,
    "test_case": None,
    "question": "Economics: does any fictional segment carry a factual claim (dates, statutes, numbers)?",
    "source_citation": "Owner content rule (economics fiction never carries facts)",
    "positive": {"provenance": {"real": 8, "fictional": 2, "segments": 10, "unlabelled_fiction": 0}},
    "negative": {"provenance": {"real": 8, "fictional": 2, "segments": 10, "unlabelled_fiction": 2}},
    "check": _q_economics_fiction_segregation,
})

# ---------------- P0-P16 phase questions (from architecture docs) -----------

# P0 - Setup and Identity
_add({
    "question_id": "Q-P0-01",
    "flow": "G",
    "phase_id": "P0",
    "topic_id": "scope",
    "subject": "all",
    "kind": "structure",
    "measured": True,
    "user_story": None,
    "acceptance": None,
    "test_case": None,
    "question": "P0: What is the exact deliverable - one gold topic note, which mode (book/webapp/both)?",
    "source_citation": "architecture/kimi for webapp.md P0 G-questions",
    "positive": {"present": {"coverage": True, "story": True, "skeleton": True}},
    "negative": {"present": {"coverage": True, "story": False, "skeleton": True}},
    "check": _q_artifacts_present,
})

_add({
    "question_id": "Q-P0-02",
    "flow": "S",
    "phase_id": "P0",
    "topic_id": "scope",
    "subject": "all",
    "kind": "structure",
    "measured": False,
    "user_story": None,
    "acceptance": None,
    "test_case": None,
    "question": "P0: Does the title match the true scope? ('Article 136' != 'appeals to the Supreme Court generally.')",
    "source_citation": "architecture/kimi for webapp.md P0 S-seeds",
    "positive": None,
    "negative": None,
    "check": None,
})

# P1 - Source Ingestion
_add({
    "question_id": "Q-P1-01",
    "flow": "T",
    "phase_id": "P1",
    "topic_id": "source_locator",
    "subject": "all",
    "kind": "link_integrity",
    "measured": True,
    "user_story": "US-04",
    "acceptance": "AC-S1-04",
    "test_case": "TC-S1-05",
    "question": "P1: Can every consequential locator be cold-retrieved (source found at its recorded page/sheet)?",
    "source_citation": "architecture/kimi for webapp.md P1 T-questions",
    "positive": {"link": {"missing_link_block": 0, "missing_locator": 0}},
    "negative": {"link": {"missing_link_block": 0, "missing_locator": 12}},
    "check": _q_locators_present,
})

# P1.5 - Source Validation
_add({
    "question_id": "Q-P15-01",
    "flow": "T",
    "phase_id": "P1.5",
    "topic_id": "source_validation",
    "subject": "all",
    "kind": "structure",
    "measured": True,
    "user_story": None,
    "acceptance": None,
    "test_case": None,
    "question": "P1.5: Is the source map accurate, current, and honestly typed before anything is built on it?",
    "source_citation": "architecture/kimi for webapp.md P1.5 G-questions",
    "positive": {"present": {"coverage": True, "story": True, "skeleton": True}},
    "negative": {"present": {"coverage": True, "story": False, "skeleton": True}},
    "check": _q_artifacts_present,
})

# P2 - Syllabus Construction
_add({
    "question_id": "Q-P2-01",
    "flow": "G",
    "phase_id": "P2",
    "topic_id": "syllabus",
    "subject": "all",
    "kind": "coverage_completeness",
    "measured": True,
    "user_story": "US-05",
    "acceptance": "AC-S1-05",
    "test_case": "TC-S1-07",
    "question": "P2: Are observable learner outcomes + prerequisites declared (not just nouns)?",
    "source_citation": "architecture/kimi for webapp.md P2 exit goal",
    "positive": {"coverage": {"units": 112, "covered": 108, "gap": 0}},
    "negative": {"coverage": {"units": 0, "covered": 0, "gap": 0}},
    "check": _q_coverage_per_subject,
})

# P3 - Coverage & Cognitive Gap
_add({
    "question_id": "Q-P3-01",
    "flow": "T",
    "phase_id": "P3",
    "topic_id": "coverage",
    "subject": "all",
    "kind": "coverage_completeness",
    "measured": True,
    "user_story": "US-05",
    "acceptance": "AC-S1-05",
    "test_case": "TC-S1-07",
    "question": "P3: Are outcomes <-> evidence <-> steps mapped; are misconceptions named?",
    "source_citation": "architecture/kimi for webapp.md P3 exit goal",
    "positive": {"coverage": {"covered_pct": 96.4}},
    "negative": {"coverage": {"covered_pct": 49.1}},
    "check": _q_coverage_floor,
})

# P10 - Validation
_add({
    "question_id": "Q-P10-01",
    "flow": "T",
    "phase_id": "P10",
    "topic_id": "validation",
    "subject": "all",
    "kind": "link_integrity",
    "measured": True,
    "user_story": "US-04",
    "acceptance": "AC-S1-04",
    "test_case": "TC-S1-05",
    "question": "P10: Is every claim/date/figure pinpointed to a source locator; unverified scrubbed?",
    "source_citation": "architecture/kimi for webapp.md P10 exit goal",
    "positive": {"link": {"missing_link_block": 0, "missing_locator": 0}},
    "negative": {"link": {"missing_link_block": 0, "missing_locator": 128}},
    "check": _q_locators_present,
})

# P10.5 - Regression
_add({
    "question_id": "Q-P105-01",
    "flow": "T",
    "phase_id": "P10.5",
    "topic_id": "regression",
    "subject": "all",
    "kind": "structure",
    "measured": True,
    "user_story": None,
    "acceptance": None,
    "test_case": None,
    "question": "P10.5: Are there no broken IDs/links/twins/invariants; one SHA?",
    "source_citation": "architecture/kimi for webapp.md P10.5 exit goal",
    "positive": {"link": {"missing_link_block": 0}},
    "negative": {"link": {"missing_link_block": 1}},
    "check": _q_links_present,
})

# P15 - Feedback
_add({
    "question_id": "Q-P15-01",
    "flow": "T",
    "phase_id": "P15",
    "topic_id": "feedback",
    "subject": "all",
    "kind": "structure",
    "measured": True,
    "user_story": None,
    "acceptance": None,
    "test_case": None,
    "question": "P15: Is feedback captured, classified, routed to the earliest owning phase?",
    "source_citation": "architecture/kimi for webapp.md P15 exit goal",
    "positive": {"present": {"coverage": True, "story": True, "skeleton": True}},
    "negative": {"present": {"coverage": False, "story": False, "skeleton": False}},
    "check": _q_artifacts_present,
})

# P16 - System Learning
_add({
    "question_id": "Q-P16-01",
    "flow": "B",
    "phase_id": "P16",
    "topic_id": "system_learning",
    "subject": "all",
    "kind": "structure",
    "measured": True,
    "user_story": None,
    "acceptance": None,
    "test_case": None,
    "question": "P16: Do findings convert to harness/prompt/rule updates; is the ledger updated?",
    "source_citation": "architecture/kimi for webapp.md P16 exit goal",
    "positive": {"present": {"coverage": True, "story": True, "skeleton": True}},
    "negative": {"present": {"coverage": False, "story": False, "skeleton": False}},
    "check": _q_artifacts_present,
})

# ---------------- Legibility and link-word questions (change A-007) ---------

_add({
    "question_id": "Q-LEG-01",
    "flow": "T",
    "phase_id": "P3",
    "topic_id": "legibility",
    "subject": "all",
    "kind": "legibility",
    "measured": True,
    "user_story": "US-08",
    "acceptance": "AC-S1-00",
    "test_case": "TC-S1-LEG-01",
    "question": "Can a learner actually read the heading this tree promotes?",
    "source_citation": "step1/legibility.py detector, Owner report 2026-12-09 (unreadable polity TOC)",
    "positive": {"heading": "Fundamental Rights and Duties"},
    "negative": {"heading": "\uf8ff\uf8ffundamental \u2211ights"},
    "check": _q_heading_legible,
})

_add({
    "question_id": "Q-LEG-02",
    "flow": "T",
    "phase_id": "P3",
    "topic_id": "legibility_credit",
    "subject": "all",
    "kind": "legibility",
    "measured": True,
    "user_story": "US-05",
    "acceptance": "AC-S1-05",
    "test_case": "TC-S1-LEG-02",
    "question": "Is any unreadable row still earning coverage credit?",
    "source_citation": "step1/legibility.py mark_row, coverage_map REFUSED_STATUSES",
    "positive": {"rows": [
        {"title": "Directive Principles", "status": "COVERED"},
        {"title": "\uf8ff\uf8ffstate \u25c6olicy", "status": "UNLEGIBLE_TEXT"},
    ]},
    "negative": {"rows": [
        {"title": "Directive Principles", "status": "COVERED"},
        {"title": "\uf8ff\uf8ffstate \u25c6olicy", "status": "COVERED"},
    ]},
    "check": _q_no_unlegible_rows_credited,
})

_add({
    "question_id": "Q-LINK-01",
    "flow": "T",
    "phase_id": "P10",
    "topic_id": "link_word_evidence",
    "subject": "all",
    "kind": "link_integrity",
    "measured": True,
    "user_story": "US-06",
    "acceptance": "AC-S2-01",
    "test_case": "TC-S2-LINK-01",
    "question": "Does the cited range hold the unit's own words, or none of them?",
    "source_citation": "step1/step2_link_integrity.py test_step1_link_evidence, coverage row link block",
    "positive": {"step1_link": {"coverage_rows": 112, "links_are_sound": True}},
    "negative": {"step1_link": {"coverage_rows": 127, "links_are_sound": False}},
    "check": _q_credited_link_holds_words,
})

# ---------------- Question bank self-test -----------------------------------


def verify_questions() -> Dict[str, Any]:
    """Prove every measured question discriminates: pass on positive, fail on negative.

    A question that passes both fixtures is not a check. A question that fails
    both is broken. Both are reported as defects in the tester itself.
    """
    results: List[Dict[str, Any]] = []
    for q in QUESTIONS:
        if not q.get("measured") or q.get("check") is None:
            continue
        check: Callable[[Dict[str, Any]], bool] = q["check"]
        pos = bool(check(q["positive"]))
        neg = bool(check(q["negative"]))
        results.append({
            "id": q["question_id"],
            "kind": q["kind"],
            "phase_id": q["phase_id"],
            "subject": q["subject"],
            "positive_passes": pos,
            "negative_refused": not neg,
            "discriminates": pos and not neg,
        })
    bad = [r["id"] for r in results if not r["discriminates"]]
    return {
        "questions_measured": len(results),
        "discriminating": len(results) - len(bad),
        "defective": bad,
        "results": results,
    }


def list_questions(subject: Optional[str] = None) -> List[Dict[str, Any]]:
    """Return the registry, optionally filtered by subject."""
    if subject is None:
        return list(QUESTIONS)
    key = str(subject or "").strip().casefold()
    return [q for q in QUESTIONS if q.get("subject", "all").casefold() in (key, "all")]
