"""
step1/validator_guard.py: mechanism that stops a validator from silently passing.

Why this exists (2026-12-07): step1/service.py validate() hardcoded
{'ok': True} for gap_coverage and coverage_map, so a skeleton with 117 of 10277
nodes covered (1.1%) was reported as PASS and the pipeline relayed it as
"Step 1 PASS 100%". The Owner caught it. This module makes that class of defect
detectable instead of invisible.

Two checks:
1. assert_no_constant_verdict(checks): a check whose verdict is always True by
   construction is not a check. We cannot read source here, so we assert the
   weaker but useful invariant: a report must not claim PASS while its own
   detail text discloses a ratio below the configured minimum.
2. assert_ratio_checks_real(report, minimums): parse ratio-style details
   ("a/b nodes (x%)") and fail when x is below the minimum for that check name.
   Check rows are identified by the "check", "name", "id" or "check_id" key
   (in that order), and ok is parsed strictly: only boolean True and the
   string "true" (case-insensitive) count as claiming success; "False",
   None, 0, empty string, dicts and any other unknown value never claim,
   so an unrecognized ok is never treated as a pass.

Deterministic, stdlib-only. Zero U+2013/U+2014 in authored text.
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional

try:
    from . import legibility
except ImportError:  # pragma: no cover - direct script import path
    import legibility

RATIO_RE = re.compile(r"(\d+)\s*/\s*(\d+)[^\d%]*\((\d+(?:\.\d+)?)\s*%\)")

# check name -> minimum percent that must be met for the check to be credible
DEFAULT_MINIMUMS: Dict[str, float] = {
    "coverage_map": 90.0,
    "gap_coverage": 90.0,  # gap check detail expresses the covered share
}


class ValidatorGuardError(AssertionError):
    """Raised when a validator report is not credible."""


def _checks(report: Any) -> List[Dict[str, Any]]:
    if isinstance(report, dict):
        checks = report.get("checks")
        if isinstance(checks, list):
            return [c for c in checks if isinstance(c, dict)]
    return []


def _claim_ok(check: Dict[str, Any]) -> bool:
    """Decide whether a check row actually claims success via its ok field.

    Strict, fail-safe parsing: only boolean True and the string "true"
    (case-insensitive) claim success. Boolean False, None, 0, empty string,
    the string "false", other numbers, dicts and any unknown type or value
    never claim, so an unrecognized ok is never treated as a pass.
    """
    ok = check.get("ok")
    if ok is True:
        return True
    if isinstance(ok, str):
        return ok.lower() == "true"
    return False


def find_ratio_violations(report: Any, minimums: Optional[Dict[str, float]] = None) -> List[Dict[str, Any]]:
    """Return checks that claim ok=True but disclose a ratio below the minimum."""
    minimums = minimums or DEFAULT_MINIMUMS
    violations: List[Dict[str, Any]] = []
    for check in _checks(report):
        if not _claim_ok(check):
            continue
        name = str(check.get("check") or check.get("name") or check.get("id") or check.get("check_id") or "")
        floor = minimums.get(name)
        if floor is None:
            continue
        detail = str(check.get("detail") or "")
        match = RATIO_RE.search(detail)
        if not match:
            continue
        pct = float(match.group(3))
        if pct < floor:
            violations.append({
                "check": name,
                "detail": detail,
                "percent": pct,
                "minimum": floor,
                "reason": "check reports ok=True while disclosing %s%% (minimum %s%%)" % (pct, floor),
            })
    return violations


def assert_ratio_checks_real(report: Any, minimums: Optional[Dict[str, float]] = None) -> None:
    violations = find_ratio_violations(report, minimums)
    if violations:
        first = violations[0]
        raise ValidatorGuardError(
            "validator credibility failure: %s (%s)" % (first["reason"], first["check"])
        )


def summarize(report: Any) -> Dict[str, Any]:
    """Compact, honest summary for pipeline logs and reports."""
    checks = _checks(report)
    total = len(checks)
    passed = sum(1 for c in checks if _claim_ok(c))
    return {
        "checks_total": total,
        "checks_passed": passed,
        "score": round(100.0 * passed / total, 1) if total else 0.0,
        "ratio_violations": find_ratio_violations(report),
    }


# ---------------------------------------------------------------------------
# Story TOC (step1.story.v1) and coverage (step1.coverage.v1) gates
#
# Each gate function returns a list of problem strings and an empty list means
# pass. Every problem string is prefixed with its gate id, so
# run_story_coverage_gates can group problems without re-running the logic.
# G-STORY-4 is deliberately unused: the provenance gate is G-STORY-1, the
# fiction-listing gate is G-STORY-2, and the evidence gate is G-COV-4, which
# serves story segments and coverage rows alike.
# ---------------------------------------------------------------------------

STORY_PROVENANCE = ("REAL", "MIXED", "FICTIONAL")
COVERAGE_STATUS = ("COVERED", "PARTIAL", "GAP")
FICTION_HEADING = "## Fictional segments"
STORY_GATE_IDS = ("G-STORY-1", "G-STORY-2", "G-COV-1", "G-COV-2", "G-COV-3", "G-COV-4")
COVERAGE_FLOOR_PCT = 90.0


def _as_list(value: Any) -> List[Any]:
    return list(value) if isinstance(value, list) else []


def _text(value: Any) -> str:
    return value.strip() if isinstance(value, str) else ""


def _blank(value: Any) -> bool:
    """True for None, blank or whitespace-only strings, and empty containers."""
    if value is None:
        return True
    if isinstance(value, str):
        return not value.strip()
    if isinstance(value, (list, tuple, dict, set)):
        return len(value) == 0
    return False


def _flag(value: Any) -> bool:
    """Strict true parsing, the same fail-safe rule as _claim_ok."""
    if value is True:
        return True
    if isinstance(value, str):
        return value.strip().lower() == "true"
    return False


def _number(value: Any) -> Optional[float]:
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        try:
            return float(value.strip())
        except ValueError:
            return None
    return None


def _story_segments(story: Any) -> List[Dict[str, Any]]:
    if isinstance(story, dict):
        return [s for s in _as_list(story.get("segments")) if isinstance(s, dict)]
    return []


def _coverage_rows(coverage: Any) -> List[Dict[str, Any]]:
    if isinstance(coverage, dict):
        return [r for r in _as_list(coverage.get("rows")) if isinstance(r, dict)]
    return []


def _provenance(item: Dict[str, Any]) -> str:
    """Normalized provenance, matching the case handling already used in
    step1/fiction.py: strip and upper, then compare against the allowed set."""
    return _text(item.get("provenance")).upper()


def _status(row: Dict[str, Any]) -> str:
    return _text(row.get("status")).upper()


def _segment_label(segment: Dict[str, Any], index: int) -> str:
    # The pinned story shape uses "id"; fiction.py proposals historically used
    # "segment_id". Read "id" first, then the alias, so labels stay readable.
    label = _text(segment.get("id")) or _text(segment.get("segment_id"))
    return label or "segment[%d]" % index


def _row_label(row: Dict[str, Any], index: int) -> str:
    topic = _text(row.get("topic_id"))
    return "row[%d]%s" % (index, " (%s)" % topic if topic else "")


def _has_book_id(source_map: Any) -> bool:
    return any(
        isinstance(item, dict) and not _blank(item.get("book_id"))
        for item in _as_list(source_map)
    )


def _row_counts_as_coverage(row: Dict[str, Any]) -> bool:
    """The honest test for coverage credit: status COVERED, provenance REAL and
    non-empty evidence. The stored counts_as_coverage flag is checked
    separately and is never trusted as the source of the count."""
    return _status(row) == "COVERED" and _provenance(row) == "REAL" and not _blank(row.get("evidence"))


def check_story_gates(story: Any) -> List[str]:
    """G-STORY-1 plus the story half of G-COV-4.

    G-STORY-1: every segment carries a provenance in the allowed set, and a
    segment that is not REAL carries a non-empty fiction_note.
    G-COV-4 (story half): a REAL segment must carry a non-empty source_map.
    """
    problems: List[str] = []
    for index, segment in enumerate(_story_segments(story)):
        label = _segment_label(segment, index)
        provenance = _provenance(segment)
        if provenance not in STORY_PROVENANCE:
            problems.append(
                "G-STORY-1: %s provenance %r is not one of %s"
                % (label, segment.get("provenance"), "/".join(STORY_PROVENANCE))
            )
            continue
        if provenance != "REAL" and _blank(segment.get("fiction_note")):
            problems.append(
                "G-STORY-1: %s provenance %s needs a non-empty fiction_note"
                % (label, provenance)
            )
        if provenance == "REAL" and _blank(segment.get("source_map")):
            problems.append("G-COV-4: %s is REAL with an empty source_map" % label)
    return problems


def _fiction_section(coverage_md_text: Any) -> Optional[List[str]]:
    """Return the stripped lines under the fiction heading, or None if the
    heading is absent. The section ends at the next markdown heading."""
    lines = coverage_md_text.splitlines() if isinstance(coverage_md_text, str) else []
    start = None
    for index, line in enumerate(lines):
        if line.strip() == FICTION_HEADING:
            start = index + 1
            break
    if start is None:
        return None
    section: List[str] = []
    for line in lines[start:]:
        stripped = line.strip()
        if stripped.startswith("#"):
            break
        section.append(stripped)
    return section


def check_fiction_listed(story: Any, coverage_md_text: Any) -> List[str]:
    """G-STORY-2: every FICTIONAL or MIXED segment id is listed in coverage.md
    as "- <segment id>: <note>" under the exact heading "## Fictional segments".
    """
    required = [
        _segment_label(segment, index)
        for index, segment in enumerate(_story_segments(story))
        if _provenance(segment) in ("FICTIONAL", "MIXED")
    ]
    problems: List[str] = []
    if not required:
        return problems
    section = _fiction_section(coverage_md_text)
    if section is None:
        problems.append(
            "G-STORY-2: heading %r missing, %d fictional or mixed segments need a line: %s"
            % (FICTION_HEADING, len(required), ", ".join(required))
        )
        return problems
    notes: Dict[str, str] = {}
    for line in section:
        if not line.startswith("- "):
            continue
        body = line[2:]
        if ":" not in body:
            continue
        segment_id, note = body.split(":", 1)
        notes[segment_id.strip()] = note.strip()
    for segment_id in required:
        if segment_id not in notes:
            problems.append(
                "G-STORY-2: segment %s has no line '- %s: <note>' under %s"
                % (segment_id, segment_id, FICTION_HEADING)
            )
        elif not notes[segment_id]:
            problems.append(
                "G-STORY-2: segment %s is listed under %s with an empty note"
                % (segment_id, FICTION_HEADING)
            )
    return problems


def check_coverage_rows(coverage: Any) -> List[str]:
    """G-COV-2 and G-COV-3 over coverage rows.

    G-COV-2: counts_as_coverage may be true only when status is COVERED,
    provenance is REAL and evidence is non-empty.
    G-COV-3: every row status is one of COVERED/PARTIAL/GAP and every unit_id
    appears exactly once.
    """
    problems: List[str] = []
    rows = _coverage_rows(coverage)
    seen: Dict[str, int] = {}
    for index, row in enumerate(rows):
        label = _row_label(row, index)
        status = _status(row)
        unit_id = _text(row.get("unit_id"))
        if status not in COVERAGE_STATUS:
            problems.append(
                "G-COV-3: %s status %r is not one of %s"
                % (label, row.get("status"), "/".join(COVERAGE_STATUS))
            )
        if not unit_id:
            problems.append("G-COV-3: %s has no unit_id" % label)
        else:
            seen[unit_id] = seen.get(unit_id, 0) + 1
        if _flag(row.get("counts_as_coverage")) and not _row_counts_as_coverage(row):
            problems.append(
                "G-COV-2: %s counts_as_coverage is true but status=%r provenance=%r evidence_empty=%s"
                % (label, row.get("status"), row.get("provenance"), _blank(row.get("evidence")))
            )
    for unit_id in sorted(seen):
        if seen[unit_id] > 1:
            problems.append(
                "G-COV-3: unit_id %s appears %d times, exactly once required"
                % (unit_id, seen[unit_id])
            )
    return problems


def _floor_counts(coverage: Any) -> Dict[str, Any]:
    rows = _coverage_rows(coverage)
    topics = len(rows)
    covered_real = sum(1 for row in rows if _row_counts_as_coverage(row))
    partial = sum(1 for row in rows if _status(row) == "PARTIAL")
    gap = sum(1 for row in rows if _status(row) == "GAP")
    units = {_text(row.get("unit_id")) for row in rows if _text(row.get("unit_id"))}
    pct = round(100.0 * covered_real / topics, 1) if topics else 0.0
    return {
        "topics": topics,
        "units": len(units),
        "covered_real": covered_real,
        "partial": partial,
        "gap": gap,
        "topic_coverage_pct": pct,
    }


def _floor_ratio(counts: Dict[str, Any]) -> str:
    """Ratio text in the exact shape RATIO_RE reads: "a/b units (x.x%)"."""
    return "%d/%d units (%.1f%%)" % (
        counts["covered_real"], counts["topics"], counts["topic_coverage_pct"]
    )


def coverage_floor_detail(coverage: Any, minimum: float = COVERAGE_FLOOR_PCT) -> str:
    """Ratio-style detail line that find_ratio_violations can parse."""
    counts = _floor_counts(coverage)
    return (
        "%s real topic coverage (covered_real=%d partial=%d gap=%d topics=%d distinct units=%d), minimum %.1f%%"
        % (
            _floor_ratio(counts),
            counts["covered_real"],
            counts["partial"],
            counts["gap"],
            counts["topics"],
            counts["units"],
            float(minimum),
        )
    )


def check_coverage_floor(coverage: Any, minimum: float = COVERAGE_FLOOR_PCT) -> List[str]:
    """G-COV-1: totals must agree with a fresh recomputation from rows, and the
    recomputed real topic coverage must meet the minimum.

    Both failures are reported when both hold; an inconsistent total is never
    allowed to hide, or to manufacture, a floor failure.
    """
    counts = _floor_counts(coverage)
    problems: List[str] = []
    totals = coverage.get("totals") if isinstance(coverage, dict) else None
    totals = totals if isinstance(totals, dict) else {}
    for key in ("units", "covered_real", "partial", "gap", "topic_coverage_pct"):
        expected = counts[key]
        if key not in totals:
            problems.append(
                "G-COV-1: totals.%s is missing, rows recompute to %s" % (key, expected)
            )
            continue
        declared = _number(totals.get(key))
        if declared is None:
            problems.append(
                "G-COV-1: totals.%s=%r is not a number, rows recompute to %s"
                % (key, totals.get(key), expected)
            )
            continue
        if abs(declared - float(expected)) > 0.05:
            problems.append(
                "G-COV-1: totals.%s=%r disagrees with rows, which recompute to %s"
                % (key, totals.get(key), expected)
            )
    if counts["topic_coverage_pct"] < float(minimum):
        problems.append(
            "G-COV-1: %s real topic coverage is below the %.1f%% minimum"
            % (_floor_ratio(counts), float(minimum))
        )
    return problems


def check_segment_evidence(story: Any) -> List[str]:
    """G-COV-4 for story segments: a REAL segment needs a source range, and a
    REAL segment whose source_map items all lack a book_id is unlocatable."""
    problems: List[str] = []
    for index, segment in enumerate(_story_segments(story)):
        if _provenance(segment) != "REAL":
            continue
        label = _segment_label(segment, index)
        source_map = _as_list(segment.get("source_map"))
        if not source_map:
            problems.append(
                "G-COV-4: %s claims REAL with no source range (source_map empty)" % label
            )
        elif not _has_book_id(source_map):
            problems.append(
                "G-COV-4: %s claims REAL but no source_map item has a book_id" % label
            )
    return problems


EMPTY_STORY_REASON = ("NOT_RUN: this subject has no story segment and no topic node, so the "
                      "check has an empty denominator and a pass would prove nothing")


def _story_empty(story: Any, segments: List[Any]) -> bool:
    """True when there is nothing at all for a story check to look at."""
    if segments:
        return False
    topics = story.get("topics") if isinstance(story, dict) else None
    return not _as_list(topics)


def _gate_row(check_id: str, problems: List[str], summary: str,
              not_run: str = "") -> Dict[str, Any]:
    problems = list(problems)
    if problems:
        detail = "%s; %d problem(s): %s" % (summary, len(problems), "; ".join(problems))
    else:
        detail = summary
    row = {"check": check_id, "ok": not problems, "detail": detail}
    if not_run:
        # A check with nothing to look at is not a pass. The state says NOT_RUN
        # so no reader mistakes it for evidence.
        row["state"] = "NOT_RUN"
        row["ok"] = False
        row["detail"] = not_run + "; " + detail
    return row


def run_story_coverage_gates(
    story: Any,
    coverage: Any,
    coverage_md_text: Any,
    minimum: float = COVERAGE_FLOOR_PCT,
) -> Dict[str, Any]:
    """Run G-STORY-1, G-STORY-2, G-COV-1, G-COV-2, G-COV-3, G-COV-4 in order.

    Returns {"ok": bool, "checks": [{"check", "ok", "detail"}, ...]}. Detail
    strings always carry counts, and the G-COV-1 detail always carries the real
    "a/b units (x.x%)" ratio so the existing ratio guard can read it.
    """
    story_problems = check_story_gates(story)
    fiction_problems = check_fiction_listed(story, coverage_md_text)
    row_problems = check_coverage_rows(coverage)
    floor_problems = check_coverage_floor(coverage, minimum)
    segment_problems = check_segment_evidence(story)

    story_only = [p for p in story_problems if not p.startswith("G-COV-4:")]
    evidence_problems: List[str] = []
    for problem in [p for p in story_problems if p.startswith("G-COV-4:")] + list(segment_problems):
        if problem not in evidence_problems:
            evidence_problems.append(problem)

    segments = _story_segments(story)
    rows = _coverage_rows(coverage)
    counts = _floor_counts(coverage)
    fiction_count = sum(1 for s in segments if _provenance(s) in ("FICTIONAL", "MIXED"))
    real_count = sum(1 for s in segments if _provenance(s) == "REAL")

    # A subject with no segment at all cannot pass a story check: a pass on an
    # empty denominator is not evidence that the story is sound. Both story gates
    # report NOT_RUN with the reason instead (Owner direction, 2026-12-09).
    empty_story = _story_empty(story, segments)
    checks = [
        _gate_row(
            "G-STORY-1",
            story_only,
            "%d segments checked, provenance in %s, non-empty fiction_note required when not REAL"
            % (len(segments), "/".join(STORY_PROVENANCE)),
            not_run=EMPTY_STORY_REASON if empty_story else "",
        ),
        _gate_row(
            "G-STORY-2",
            fiction_problems,
            "%d fictional or mixed segments checked against %s"
            % (fiction_count, FICTION_HEADING),
            not_run=EMPTY_STORY_REASON if empty_story else "",
        ),
        _gate_row(
            "G-COV-1",
            floor_problems,
            coverage_floor_detail(coverage, minimum),
        ),
        _gate_row(
            "G-COV-2",
            [p for p in row_problems if p.startswith("G-COV-2:")],
            "%d rows checked, counts_as_coverage true requires COVERED plus REAL plus evidence"
            % len(rows),
        ),
        _gate_row(
            "G-COV-3",
            [p for p in row_problems if p.startswith("G-COV-3:")],
            "%d rows across %d unit ids, status in %s"
            % (len(rows), counts["units"], "/".join(COVERAGE_STATUS)),
        ),
        _gate_row(
            "G-COV-4",
            evidence_problems,
            "%d REAL segments checked for a source_map with a book_id" % real_count,
        ),
    ]
    return {"ok": all(check["ok"] for check in checks), "checks": checks,
            "story_empty": empty_story}


# ---------------------------------------------------------------------------
# Title hygiene gate
#
# Owner direction, 2026-12-10: an English TOC must not carry a heading that is
# left over from a legacy Devanagari font ('¬⁄U ÷Ê⁄UÃ ∑§Ê'), and must not carry
# a trailing underscore or dot leader ('9. MISCELLANEOUS __________________').
# The first is refused by the one legibility detector, the second by the one
# dot leader rule in topic_dedup. This gate re-checks the stored artifacts, so a
# title that reaches toc.json or skeleton.json by any path fails validation
# instead of being displayed.
# ---------------------------------------------------------------------------

# A trailing leader on a stored title: two or more underscores or dots, with an
# optional page number the typesetter printed after them.
DOT_LEADER_TAIL_RE = re.compile(r"[_.]{2,}[ \t]*(?:[0-9]{1,4})?[ \t]*$")


def check_title_hygiene(rows: Any, nodes: Any) -> List[str]:
    """Return one problem string per heading that fails title hygiene."""
    problems: List[str] = []
    for label, items in (("toc", rows), ("skeleton", nodes)):
        for index, item in enumerate(items or []):
            if not isinstance(item, dict):
                continue
            title = str(item.get("title") or "")
            if not title:
                continue
            name = str(item.get("id") or index)
            if legibility.is_unlegible(title):
                problems.append("%s %s: unreadable heading (%s offending character(s), %s)"
                                % (label, name, legibility.count_offending(title),
                                   " ".join(legibility.format_codepoint(p)
                                            for p in sorted(set(legibility.offending_codepoints(title))))))
                continue
            if DOT_LEADER_TAIL_RE.search(title):
                problems.append("%s %s: trailing dot leader on a stored title (%r)"
                                % (label, name, title[:80]))
    return problems


def title_hygiene_row(rows: Any, nodes: Any) -> Dict[str, Any]:
    """One check row for the validation report. Fails closed, names its counts."""
    problems = check_title_hygiene(rows, nodes)
    rows_count = len([r for r in rows or [] if isinstance(r, dict)])
    nodes_count = len([n for n in nodes or [] if isinstance(n, dict)])
    if problems:
        shown = "; ".join(problems[:5])
        if len(problems) > 5:
            shown += "; and %d more" % (len(problems) - 5)
        return {"check": "title_hygiene", "ok": False,
                "detail": ("%d of %d stored heading(s) carry a legacy font signature or a trailing "
                           "dot leader: %s" % (len(problems), rows_count + nodes_count, shown))}
    return {"check": "title_hygiene", "ok": True,
            "detail": ("0 of %d stored heading(s) carry a legacy font signature or a trailing dot "
                       "leader" % (rows_count + nodes_count))}


# ---------------------------------------------------------------------------
# Extended Step 1 TOC Quality Guards: G-LEG-PUA-NFKC, G-LEG-TRUNC, G-CANON-SLUG
# ---------------------------------------------------------------------------

def check_pua_nfkc(rows: Any, nodes: Any) -> List[str]:
    """G-LEG-PUA-NFKC: fail if any TOC or skeleton title has PUA glyphs or presentation ligatures."""
    problems: List[str] = []
    for label, items in (("toc", rows), ("skeleton", nodes)):
        for index, item in enumerate(items or []):
            if not isinstance(item, dict):
                continue
            title = str(item.get("title") or "")
            if title and legibility.has_pua_or_ligature(title):
                name = str(item.get("id") or index)
                problems.append("%s %s: PUA or ligature glyph in title (%r)" % (label, name, title[:80]))
    return problems


def pua_nfkc_row(rows: Any, nodes: Any) -> Dict[str, Any]:
    problems = check_pua_nfkc(rows, nodes)
    total = len([r for r in rows or [] if isinstance(r, dict)]) + len([n for n in nodes or [] if isinstance(n, dict)])
    if problems:
        shown = "; ".join(problems[:5])
        if len(problems) > 5:
            shown += "; and %d more" % (len(problems) - 5)
        return {
            "check": "G-LEG-PUA-NFKC",
            "ok": False,
            "detail": "%d of %d heading(s) contain PUA bullets or NFKC ligatures: %s" % (len(problems), total, shown),
        }
    return {
        "check": "G-LEG-PUA-NFKC",
        "ok": True,
        "detail": "0 of %d heading(s) contain PUA bullets or NFKC ligatures" % total,
    }


def check_truncated_headings(rows: Any, nodes: Any) -> List[str]:
    """G-LEG-TRUNC: fail if any TOC or skeleton title is truncated at a comma, trailing stopword, or body prose."""
    problems: List[str] = []
    for label, items in (("toc", rows), ("skeleton", nodes)):
        for index, item in enumerate(items or []):
            if not isinstance(item, dict):
                continue
            title = str(item.get("title") or "")
            if title and legibility.is_truncated_or_prose_heading(title):
                name = str(item.get("id") or index)
                problems.append("%s %s: truncated or prose heading (%r)" % (label, name, title[:80]))
    return problems


def truncated_headings_row(rows: Any, nodes: Any) -> Dict[str, Any]:
    problems = check_truncated_headings(rows, nodes)
    total = len([r for r in rows or [] if isinstance(r, dict)]) + len([n for n in nodes or [] if isinstance(n, dict)])
    if problems:
        shown = "; ".join(problems[:5])
        if len(problems) > 5:
            shown += "; and %d more" % (len(problems) - 5)
        return {
            "check": "G-LEG-TRUNC",
            "ok": False,
            "detail": "%d of %d heading(s) are truncated or incomplete prose fragments: %s" % (len(problems), total, shown),
        }
    return {
        "check": "G-LEG-TRUNC",
        "ok": True,
        "detail": "0 of %d heading(s) are truncated or incomplete prose fragments" % total,
    }


_TRUNCATED_SLUG_TAIL_RE = re.compile(r"-[a-z]$")


def check_canonical_slugs(nodes: Any) -> List[str]:
    """G-CANON-SLUG: fail if any canonical topic id ends in a single-character chopped fragment (e.g. '-o')."""
    problems: List[str] = []
    for index, item in enumerate(nodes or []):
        if not isinstance(item, dict):
            continue
        nid = str(item.get("id") or "")
        is_canonical = item.get("kind") == "CANONICAL_TOPIC" or nid.startswith("topic-")
        if not is_canonical or not nid:
            continue
        if _TRUNCATED_SLUG_TAIL_RE.search(nid):
            problems.append("skeleton %s: canonical slug appears mid-word truncated (%r)" % (index, nid))
    return problems


def canonical_slugs_row(nodes: Any) -> Dict[str, Any]:
    problems = check_canonical_slugs(nodes)
    canon_count = sum(
        1 for n in (nodes or [])
        if isinstance(n, dict) and (n.get("kind") == "CANONICAL_TOPIC" or str(n.get("id") or "").startswith("topic-"))
    )
    if problems:
        shown = "; ".join(problems[:5])
        return {
            "check": "G-CANON-SLUG",
            "ok": False,
            "detail": "%d of %d canonical slug(s) failed slug integrity: %s" % (len(problems), canon_count, shown),
        }
    return {
        "check": "G-CANON-SLUG",
        "ok": True,
        "detail": "0 of %d canonical slug(s) appear truncated" % canon_count,
    }


def step1_legibility_gates(rows: Any, nodes: Any) -> List[Dict[str, Any]]:
    """Combined Step 1 legibility/TOC-quality gate rows.

    Returns check rows for G-LEG-PUA-NFKC, G-LEG-TRUNC, G-CANON-SLUG and
    title_hygiene so the snapshot validator can append them to the service
    report. An empty list means nothing to check.
    """
    return [
        pua_nfkc_row(rows, nodes),
        truncated_headings_row(rows, nodes),
        canonical_slugs_row(nodes),
        title_hygiene_row(rows, nodes),
    ]
