"""Deterministic evidence layer for the AI tester.

Why this exists (2026-12-09): the Owner asked for a tester that asks real
questions, generates positive and negative cases, and tests the artifacts by
itself. The lesson behind it is the unreadable-headings incident: every
structural check passed because a garbage title is still a non-empty string.
A gate that has never been shown to fail is not a gate.

This module is the half that never guesses. It reads the artifacts and counts
what is true. It does not call a model, does not hold credentials, and cannot
approve anything. The AI judgement half reads this output.

Every question carries two fixtures:
  positive - a fixture that must satisfy the rule, proving the check can pass
  negative - a fixture that must be refused, proving the check can fail

Stdlib only. Zero U+2013 and zero U+2014 in authored text.
"""

from __future__ import annotations

import json
import os
from typing import Any, Callable, Dict, List, Optional

SCHEMA = "ai_tester.evidence.v1"

# Owner owned thresholds. The tester measures against them and reports the
# number. It never decides that a threshold is satisfied.
HISTORY_REAL_MIN_PCT = 99.0
POLITY_STORY_REQUIRED = True


# ---------------------------------------------------------------- loading


def _read_json(path: str) -> Optional[Any]:
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def load_artifacts(root: str, subject: str) -> Dict[str, Any]:
    """Load the three artifacts the tester reads for one subject."""
    base = os.path.join(root, "step1", subject)
    return {
        "subject": subject,
        "coverage": _read_json(os.path.join(base, "coverage.json")),
        "story": _read_json(os.path.join(base, "story.json")),
        "skeleton": _read_json(os.path.join(base, "skeleton.json")),
    }


# ---------------------------------------------------------------- evidence


def _rows(coverage: Any) -> List[Dict[str, Any]]:
    if isinstance(coverage, dict):
        rows = coverage.get("rows")
        if isinstance(rows, list):
            return [r for r in rows if isinstance(r, dict)]
    return []


def _segments(story: Any) -> List[Dict[str, Any]]:
    if isinstance(story, dict):
        segs = story.get("segments")
        if isinstance(segs, list):
            return [s for s in segs if isinstance(s, dict)]
    return []


def _pct(part: int, whole: int) -> float:
    if whole <= 0:
        return 0.0
    return round(100.0 * part / whole, 1)


def measure_coverage(coverage: Any) -> Dict[str, Any]:
    """Count coverage rows by status. No interpretation, only counts."""
    rows = _rows(coverage)
    counts: Dict[str, int] = {}
    for r in rows:
        status = str(r.get("status") or "UNKNOWN").upper()
        counts[status] = counts.get(status, 0) + 1
    total = len(rows)
    covered = counts.get("COVERED", 0)
    partial = counts.get("PARTIAL", 0)
    gap = counts.get("GAP", 0)
    return {
        "units": total,
        "covered": covered,
        "partial": partial,
        "gap": gap,
        "covered_pct": _pct(covered, total),
        "not_gap_pct": _pct(covered + partial, total),
        "status_counts": counts,
    }


def measure_link_integrity(coverage: Any) -> Dict[str, Any]:
    """Count rows whose link evidence is missing or refused.

    A row that claims coverage but carries no locator has not shown where the
    claim came from. That is the defect this check exists to catch.
    """
    rows = _rows(coverage)
    no_link = 0
    no_locator = 0
    refused = 0
    for r in rows:
        link = r.get("link")
        if not isinstance(link, dict) or not link:
            no_link += 1
            continue
        scope = str(link.get("scope") or "").upper()
        if scope == "REFUSED":
            refused += 1
        loc = link.get("locator")
        if loc in (None, "", [], {}):
            no_locator += 1
    return {
        "rows": len(rows),
        "missing_link_block": no_link,
        "missing_locator": no_locator,
        "scope_refused": refused,
    }


def measure_provenance(story: Any) -> Dict[str, Any]:
    """Count story segments by provenance.

    REAL means the segment is supported by the sources. FICTIONAL means it is
    an invented illustration. The counts are the evidence; the threshold is the
    Owner's.
    """
    segs = _segments(story)
    real = sum(1 for s in segs if str(s.get("provenance") or "").upper() == "REAL")
    fictional = sum(1 for s in segs if str(s.get("provenance") or "").upper() == "FICTIONAL")
    other = len(segs) - real - fictional
    unlabelled_fiction = 0
    for s in segs:
        if str(s.get("provenance") or "").upper() == "FICTIONAL":
            if not str(s.get("fiction_note") or "").strip():
                unlabelled_fiction += 1
    return {
        "segments": len(segs),
        "real": real,
        "fictional": fictional,
        "other": other,
        "real_pct": _pct(real, len(segs)),
        "fictional_pct": _pct(fictional, len(segs)),
        "unlabelled_fiction": unlabelled_fiction,
    }


def measure_story_placement(story: Any) -> Dict[str, Any]:
    """Count units the story does not hold, and topics with no frame."""
    unframed = story.get("unframed_topics") if isinstance(story, dict) else None
    summary = story.get("coverage_summary") if isinstance(story, dict) else None
    unplaced = 0
    units = 0
    if isinstance(summary, dict):
        unplaced = int(summary.get("unplaced_units") or 0)
        units = int(summary.get("units") or 0)
    return {
        "units": units,
        "unplaced_units": unplaced,
        "unplaced_pct": _pct(unplaced, units),
        "unframed_topics": len(unframed) if isinstance(unframed, list) else 0,
        "fiction_refused": len(story.get("fiction_refused") or [])
        if isinstance(story, dict)
        else 0,
    }


def _title_items(skeleton: Any, coverage: Any) -> List[Dict[str, Any]]:
    """Every stored heading the tester can see, from the two artifacts it loads."""
    items: List[Dict[str, Any]] = []
    if isinstance(skeleton, dict):
        for node in skeleton.get("nodes") or []:
            if isinstance(node, dict):
                items.append(node)
    items.extend(_rows(coverage))
    return items


def measure_title_hygiene(skeleton: Any, coverage: Any) -> Dict[str, Any]:
    """Count stored headings that carry a legacy font signature or a dot leader.

    Owner direction, 2026-12-10: the books being built are English, so a
    heading left in a legacy Devanagari font, or a title that still ends in the
    printed dot leader, must not be stored. This measurement uses the two rules
    that own those decisions (step1/legibility.py and step1/topic_dedup.py) and
    only counts what they refuse.
    """
    try:
        from . import legibility
        from . import topic_dedup
    except ImportError:  # pragma: no cover - flat import when step1 is on sys.path
        import legibility
        import topic_dedup
    items = _title_items(skeleton, coverage)
    unreadable = 0
    leaders = 0
    examples: List[str] = []
    for item in items:
        title = str(item.get("title") or "")
        if not title:
            continue
        problem = ""
        if legibility.is_unlegible(title):
            unreadable += 1
            problem = "unreadable heading with %d offending character(s)" % legibility.count_offending(title)
        elif topic_dedup.strip_dot_leader(title) != " ".join(title.split()):
            leaders += 1
            problem = "trailing dot leader"
        if problem and len(examples) < 5:
            examples.append("%s: %s" % (item.get("id") or "?", problem))
    return {
        "headings": len([i for i in items if str(i.get("title") or "")]),
        "unreadable": unreadable,
        "dot_leaders": leaders,
        "problems": unreadable + leaders,
        "examples": examples,
    }


def evidence(root: str, subject: str) -> Dict[str, Any]:
    """All measured facts for one subject, in one structure."""
    arts = load_artifacts(root, subject)
    return {
        "schema": SCHEMA,
        "subject": subject,
        "present": {
            "coverage": arts["coverage"] is not None,
            "story": arts["story"] is not None,
            "skeleton": arts["skeleton"] is not None,
        },
        "coverage": measure_coverage(arts["coverage"]),
        "link": measure_link_integrity(arts["coverage"]),
        "provenance": measure_provenance(arts["story"]),
        "placement": measure_story_placement(arts["story"]),
        "title_hygiene": measure_title_hygiene(arts["skeleton"], arts["coverage"]),
    }


# ---------------------------------------------------------------- questions
#
# A question is a rule plus two fixtures. The fixture is a small artifact shaped
# like the real one. The check must pass on the positive and fail on the
# negative. That is how we prove the check discriminates rather than always
# agreeing.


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


def _q_artifacts_present(ev: Dict[str, Any]) -> bool:
    present = ev.get("present") or {}
    return all(bool(present.get(k)) for k in ("coverage", "story", "skeleton"))


def _q_title_hygiene(ev: Dict[str, Any]) -> bool:
    """No stored heading may carry a legacy font signature or a dot leader."""
    hygiene = ev.get("title_hygiene") or {}
    return int(hygiene.get("problems") or 0) == 0


QUESTIONS: List[Dict[str, Any]] = [
    {
        "id": "Q01",
        "kind": "structure",
        "question": "Are all three artifacts present for this subject?",
        "check": _q_artifacts_present,
        "positive": {"present": {"coverage": True, "story": True, "skeleton": True}},
        "negative": {"present": {"coverage": True, "story": False, "skeleton": True}},
    },
    {
        "id": "Q02",
        "kind": "coverage completeness",
        "question": "Is at least 90 percent of syllabus units fully covered?",
        "check": _q_coverage_floor,
        "positive": {"coverage": {"covered_pct": 96.4}},
        "negative": {"coverage": {"covered_pct": 72.7}},
    },
    {
        "id": "Q03",
        "kind": "coverage completeness",
        "question": "Is every syllabus unit at least partly covered, with no gaps?",
        "check": _q_no_gap,
        "positive": {"coverage": {"gap": 0}},
        "negative": {"coverage": {"gap": 12}},
    },
    {
        "id": "Q04",
        "kind": "link integrity",
        "question": "Does every coverage row carry a link block?",
        "check": _q_links_present,
        "positive": {"link": {"missing_link_block": 0}},
        "negative": {"link": {"missing_link_block": 128}},
    },
    {
        "id": "Q05",
        "kind": "link integrity",
        "question": "Does every coverage row carry an observed locator?",
        "check": _q_locators_present,
        "positive": {"link": {"missing_locator": 0}},
        "negative": {"link": {"missing_locator": 12}},
    },
    {
        "id": "Q06",
        "kind": "fiction labelling",
        "question": "Is every fictional segment labelled as fiction?",
        "check": _q_fiction_labelled,
        "positive": {"provenance": {"unlabelled_fiction": 0}},
        "negative": {"provenance": {"unlabelled_fiction": 3}},
    },
    {
        "id": "Q07",
        "kind": "actuality",
        "question": "Is the real-history share at or above the Owner threshold?",
        "check": _q_history_actuality,
        "positive": {"provenance": {"real_pct": 99.0}},
        "negative": {"provenance": {"real_pct": 45.0}},
    },
    {
        "id": "Q08",
        "kind": "story readiness",
        "question": "Does every syllabus unit sit inside a story segment?",
        "check": _q_story_placement,
        "positive": {"placement": {"unplaced_units": 0}},
        "negative": {"placement": {"unplaced_units": 102}},
    },
    {
        "id": "Q09",
        "kind": "legibility",
        "question": "Is every stored heading free of legacy font text and trailing dot leaders?",
        "check": _q_title_hygiene,
        "positive": {"title_hygiene": {"problems": 0}},
        "negative": {"title_hygiene": {"problems": 148}},
    },
]


# ---------------------------------------------------------------- self test


def verify_questions() -> Dict[str, Any]:
    """Prove every question discriminates: pass on positive, fail on negative.

    A question that passes both fixtures is not a check. A question that fails
    both is broken. Both are reported as defects in the tester itself.
    """
    results = []
    for q in QUESTIONS:
        check: Callable[[Dict[str, Any]], bool] = q["check"]
        pos = bool(check(q["positive"]))
        neg = bool(check(q["negative"]))
        results.append(
            {
                "id": q["id"],
                "kind": q["kind"],
                "positive_passes": pos,
                "negative_refused": not neg,
                "discriminates": pos and not neg,
            }
        )
    bad = [r["id"] for r in results if not r["discriminates"]]
    return {
        "questions": len(results),
        "discriminating": len(results) - len(bad),
        "defective": bad,
        "results": results,
    }


def run_questions(ev: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Run every question against real evidence and record the verdict."""
    out = []
    for q in QUESTIONS:
        check: Callable[[Dict[str, Any]], bool] = q["check"]
        try:
            ok = bool(check(ev))
            error = ""
        except Exception as exc:  # noqa: BLE001
            ok = False
            error = str(exc)
        out.append(
            {
                "id": q["id"],
                "kind": q["kind"],
                "question": q["question"],
                "ok": ok,
                "error": error,
            }
        )
    return out


def test_subject(root: str, subject: str) -> Dict[str, Any]:
    """Evidence plus verdicts for one subject."""
    ev = evidence(root, subject)
    verdicts = run_questions(ev)
    passed = sum(1 for v in verdicts if v["ok"])
    return {
        "schema": SCHEMA,
        "subject": subject,
        "evidence": ev,
        "verdicts": verdicts,
        "passed": passed,
        "failed": len(verdicts) - passed,
        "score_pct": _pct(passed, len(verdicts)),
    }


def run(root: str, subjects: List[str]) -> Dict[str, Any]:
    """Run the tester across subjects and write one report."""
    self_check = verify_questions()
    per_subject = [test_subject(root, s) for s in subjects]
    from coverage_completeness import run_coverage_completeness
    from step2_link_integrity import run_link_integrity
    from story_readiness import run_story_readiness
    deep = {
        "coverage_completeness": run_coverage_completeness(root, subjects),
        "step2_link_integrity": run_link_integrity(root, subjects),
        "story_readiness": run_story_readiness(root, subjects),
    }
    return {
        "schema": SCHEMA,
        "tester_self_check": self_check,
        "subjects": per_subject,
        "deep_checks": deep,
        "summary": {
            "subjects": len(per_subject),
            "questions": len(QUESTIONS),
            "total_failed": sum(s["failed"] for s in per_subject),
            "coverage_all_ok": deep["coverage_completeness"]["all_ok"],
            "step1_links_sound": deep["step2_link_integrity"]["step1_links_sound"],
            "step2_record": [
                {"subject": s["subject"], "verdict": s["verdict"]}
                for s in deep["step2_link_integrity"]["subjects"]
            ],
        },
    }


def write_report(root: str, subjects: List[str], out_path: str) -> Dict[str, Any]:
    report = run(root, subjects)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2)
    return report


if __name__ == "__main__":
    import sys

    project = os.path.join("mppsc new nov", "runtime")
    if len(sys.argv) > 1:
        project = sys.argv[1]
    subs = ["polity", "modern-history", "economy"]
    rep = run(project, subs)
    print(json.dumps(rep["tester_self_check"], indent=2))
    for s in rep["subjects"]:
        print("=" * 16, s["subject"], "score", s["score_pct"])
        for v in s["verdicts"]:
            print("  %s %-24s %s" % (v["id"], v["kind"], "PASS" if v["ok"] else "FAIL"))
    print("=" * 16, "deep checks")
    print("  summary", json.dumps(rep["summary"], sort_keys=True))
    for cov in rep["deep_checks"]["coverage_completeness"]["subjects"]:
        print("  %-16s covered %s/%s (%s%%) books %s how %s" % (
            cov["subject"], cov["covered"], cov["total_units"], cov["covered_pct"],
            cov["books_touched"], json.dumps(cov["how_covered"], sort_keys=True)))
    for ev in rep["deep_checks"]["step2_link_integrity"]["step1_link_evidence"]:
        print("  %-16s links sound %s median word match %s%% min %s%%" % (
            ev["subject"], ev["links_are_sound"], ev["text_match_pct_median"],
            ev["text_match_pct_min"]))
    for st in rep["deep_checks"]["story_readiness"]["subjects"]:
        print("  %-16s segments %s real %s actual_story %s unplaced %s" % (
            st["subject"], st["total_segments"], st["real_segments"],
            st["actual_story_segments"], st["unplaced_units"]))
