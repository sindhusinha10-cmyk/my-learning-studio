"""
storytelling_teaching_style.py: Pillar 4 - Storytelling & Teaching-Style Checker

Audits against HISTORY-TEACHING-STYLE-MASTER-SPEC.md Section 10
and BOOKSTAWA-TEACHING-METHODOLOGY.md:
- Zero banned phase-* templates
- Separate .exam_companion.html
- Documentary engagement (curiosity opening, narrative momentum)
- Visual richness & SVG-story pairing
- Evidence & nuance (no invented scenes, honest contested accounts)
- Uninterrupted flow + endcap (MCQs/Mains at end)
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Dict, List, Optional

from .section_10 import check_section_10, _HTMLProbe


# Banned phase-template patterns (from Section 10)
BANNED_PHASE_PATTERNS = (
    "phase-trigger",
    "phase-mech",
    "phase-mechanism",
    "phase-outcome",
    "phase-trap",
    "phase-",
)

# Required teaching style markers from Section 10
CURIOSITY_MARKERS = (
    "why", "how", "what if", "imagine", "wonder", "curious", "curiosity",
    "stakes", "hook", "mystery", "puzzle", "surprising", "strange",
    "ever wondered", "did you know", "let us begin", "let's begin",
    "question", "consider", "picture this", "think about",
)

CAUSAL_MARKERS = (
    "because", "therefore", "as a result", "led to", "caused", "due to",
    "consequently", "so that", "which meant", "this meant", "in turn",
    "triggered", "resulted in", "enabled", "forced", "shaped",
    "backstory", "context", "origin", "why it happened", "cause", "effect",
)

NARRATIVE_MARKERS = (
    "story", "narrative", "journey", "unfold", "drama", "tension",
    "character", "moment", "turning point", "chapter", "scene",
)

EVIDENCE_MARKERS = (
    "evidence", "source", "record", "data", "study", "report", "survey",
    "census", "according to", "ncert", "reference", "citation", "primary",
    "archive", "document", "inscription", "nuance", "however", "although",
    "debate", "limitation", "counter", "on the other hand",
)

# Exam companion markers
EXAM_COMPANION_MARKERS = (
    "exam companion", "exam-companion", "exam_companion", "examcompanion",
    "mcq", "mains practice", "prelims practice", "answer writing",
)

# Bookstawa visual markers
BOOKSTAWA_VISUAL_MARKERS = (
    "before", "after", "change", "shift", "diff", "comparison",
    "voting math", "dot simulation", "seat", "electorate",
    "classification", "bucket", "tree", "branching",
    "origin story", "everyday", "metaphor", "prop",
    "formula ladder", "ratio chart", "layered",
)

# Invented scene indicators
INVENTED_INDICATORS = (
    "imagine a", "picture a", "let us imagine", "visualize a",
    "he said", "she said", "they whispered", "he shouted",
    "dialogue", "conversation", "exclaimed", "muttered",
    "fictional", "invented", "made up", "hypothetical scene",
)


def _has_marker(text: str, markers: tuple[str, ...]) -> bool:
    low = text.lower()
    for m in markers:
        if m == "?":
            if "?" in low:
                return True
        elif m in low:
            return True
    return False


def _check_banned_phase_templates(html: str, probe: _HTMLProbe) -> List[str]:
    """Check for banned phase-* template classes/IDs."""
    failures = []
    lower = html.lower()

    # Check raw HTML for banned patterns
    for pattern in BANNED_PHASE_PATTERNS:
        if pattern in lower:
            failures.append(f"Banned phase-template pattern found: '{pattern}'")

    # Check element classes/IDs
    for elem_list in (probe.sections, probe.headings, probe.svgs, probe.images):
        for elem in elem_list:
            classes = (elem.get("classes", "") + " " + elem.get("id", "")).lower()
            for pattern in BANNED_PHASE_PATTERNS:
                if pattern in classes:
                    failures.append(f"Banned phase-template in element class/id: '{pattern}' in {elem.get('tag', 'unknown')}")

    return failures


def _check_exam_companion_separation(html: str, probe: _HTMLProbe, chapter_path: Optional[Path] = None) -> Dict[str, Any]:
    """Check for separate .exam_companion.html file and no inline mixing."""
    result = {
        "has_separate_file": False,
        "inline_risk": False,
        "locations": [],
        "separate_file_path": None,
    }

    lower = html.lower()

    # Check for separate exam companion file
    if chapter_path:
        companion_path = chapter_path.with_name(chapter_path.stem + ".exam_companion.html")
        if companion_path.is_file():
            result["has_separate_file"] = True
            result["separate_file_path"] = str(companion_path)

    # Check for inline exam companion content
    for sec in probe.sections:
        cls = sec.get("classes", "").lower()
        sid = sec.get("id", "").lower()
        attrs = sec.get("attrs", {})
        data_boundary = str(attrs.get("data-boundary", "")).lower()
        hay = " ".join([cls, sid, data_boundary])
        if any(m in hay for m in ("exam-companion", "exam_companion", "examcompanion")):
            result["locations"].append(sec.get("tag", "section"))
            if sec.get("tag") not in {"section", "aside"}:
                result["inline_risk"] = True

    # Raw string search
    if not result["locations"]:
        if any(m in lower for m in EXAM_COMPANION_MARKERS):
            result["locations"].append("raw")
            result["inline_risk"] = True

    return result


def _check_documentary_engagement(text: str) -> Dict[str, Any]:
    """Check for documentary engagement: curiosity opening, narrative momentum."""
    # Opening ~600 chars
    opening = text[:600].lower()

    has_curiosity = _has_marker(opening, CURIOSITY_MARKERS)
    has_causal = _has_marker(text.lower(), CAUSAL_MARKERS)
    has_narrative = _has_marker(text.lower(), NARRATIVE_MARKERS)
    has_evidence = _has_marker(text.lower(), EVIDENCE_MARKERS)

    # Check for flat textbook flow (absence of markers)
    flow_signals = sum([has_causal, has_narrative, has_evidence])

    return {
        "curiosity_opening": has_curiosity,
        "has_causal": has_causal,
        "has_narrative": has_narrative,
        "has_evidence": has_evidence,
        "flow_signals": flow_signals,
        "flat_textbook_risk": flow_signals < 2,
    }


def _check_visual_richness(html: str, probe: _HTMLProbe) -> Dict[str, Any]:
    """Check for visual richness and SVG-story pairing."""
    svg_count = len(probe.svgs)
    image_count = len(probe.images)

    # Check each SVG has story underneath
    svg_story_pairs = 0
    svg_issues = []
    for idx, svg in enumerate(probe.svgs):
        # Look for story markers after SVG
        has_story = False
        # The section_10 checker has this logic, we reuse the concept
        # Here we check for text content after SVG in the raw HTML
        # This is a simplified check - the real one is in section_10
        if svg.get("has_desc") or svg.get("has_title"):
            has_story = True

        if not has_story:
            svg_issues.append(f"svg[{idx}] missing story/desc/title")
        else:
            svg_story_pairs += 1

    # Check for multiple purposeful visuals (not just 1-2)
    total_visuals = svg_count + image_count

    return {
        "svg_count": svg_count,
        "image_count": image_count,
        "total_visuals": total_visuals,
        "svg_with_story": svg_story_pairs,
        "svg_issues": svg_issues,
        "multiple_visuals": total_visuals >= 3,
        "bookstawa_markers": _has_marker(html.lower(), BOOKSTAWA_VISUAL_MARKERS),
    }


def _check_invented_scenes(text: str) -> List[str]:
    """Check for invented dialogue/scenes."""
    issues = []
    lower = text.lower()
    for indicator in INVENTED_INDICATORS:
        if indicator in lower:
            issues.append(f"Potential invented scene indicator: '{indicator}'")
    return issues


def _check_uninterrupted_flow(text: str) -> Dict[str, Any]:
    """Check for uninterrupted flow with endcap (MCQs/Mains at end)."""
    # Check if exam practice appears only at the end (last 20% of text)
    text_len = len(text)
    end_section = text[int(text_len * 0.8):].lower()

    exam_in_end = any(m in end_section for m in EXAM_COMPANION_MARKERS)
    exam_in_middle = any(m in text[:int(text_len * 0.8)].lower() for m in EXAM_COMPANION_MARKERS)

    return {
        "exam_in_end": exam_in_end,
        "exam_in_middle": exam_in_middle,
        "uninterrupted": not exam_in_middle,
        "has_endcap": exam_in_end,
    }


def check_storytelling_teaching_style(
    chapter_html: str = "",
    chapter_data: Dict[str, Any] = None,
    html_path: Optional[Path] = None,
) -> Dict[str, Any]:
    """
    Pillar 4: Storytelling & Teaching-Style Checker.

    Audits against:
    - HISTORY-TEACHING-STYLE-MASTER-SPEC.md Section 10
    - BOOKSTAWA-TEACHING-METHODOLOGY.md

    Checks:
    - Zero banned phase-* templates
    - Separate .exam_companion.html
    - Documentary engagement (curiosity opening, narrative momentum)
    - Visual richness & SVG-story pairing
    - Evidence & nuance (no invented scenes, honest contested accounts)
    - Uninterrupted flow + endcap (MCQs/Mains at end)
    """
    failures: List[str] = []
    details: Dict[str, Any] = {}

    if not chapter_html:
        return {
            "ok": False,
            "checker": "storytelling_teaching_style",
            "pillar": 4,
            "pillar_name": "Storytelling & Teaching-Style Checker",
            "score": 0.0,
            "failures": ["No chapter HTML provided"],
            "details": {},
        }

    html = chapter_html
    probe = _HTMLProbe()
    try:
        probe.feed(html)
        probe.close()
    except Exception:
        pass

    text = probe.text.strip()

    # 1. Banned phase templates
    banned_failures = _check_banned_phase_templates(html, probe)
    if banned_failures:
        failures.extend(banned_failures)
    details["banned_phase_templates"] = banned_failures

    # 2. Exam companion separation
    exam_result = _check_exam_companion_separation(html, probe, html_path)
    details["exam_companion"] = exam_result
    if not exam_result["has_separate_file"]:
        failures.append("Missing separate .exam_companion.html file")
    if exam_result["inline_risk"]:
        failures.append("Exam companion content appears inline/mixed into teaching flow")

    # 3. Documentary engagement
    engagement = _check_documentary_engagement(text)
    details["documentary_engagement"] = engagement
    if not engagement["curiosity_opening"]:
        failures.append("Missing curiosity/stakes opening (documentary engagement)")
    if engagement["flat_textbook_risk"]:
        failures.append("Flat textbook flow: missing causal/narrative/evidence structure")

    # 4. Visual richness & SVG-story pairing
    visual = _check_visual_richness(html, probe)
    details["visual_richness"] = visual
    if not visual["multiple_visuals"]:
        failures.append("Insufficient visuals: need multiple purposeful visuals (>=3)")
    if visual["svg_issues"]:
        failures.extend([f"SVG-story pairing: {issue}" for issue in visual["svg_issues"]])

    # 5. No invented scenes
    invented = _check_invented_scenes(text)
    details["invented_scene_checks"] = invented
    if invented:
        failures.extend(invented)

    # 6. Uninterrupted flow + endcap
    flow = _check_uninterrupted_flow(text)
    details["flow_check"] = flow
    if not flow["uninterrupted"]:
        failures.append("Exam practice content interrupts narrative flow (should be at end only)")
    if not flow["has_endcap"]:
        failures.append("Missing exam practice endcap (MCQs/Mains at end)")

    # 7. Evidence & nuance markers
    has_evidence = engagement["has_evidence"]
    details["has_evidence_markers"] = has_evidence
    if not has_evidence:
        failures.append("Missing evidence/source markers (no citations, primary sources, nuance)")

    # Score calculation
    checks = [
        ("banned_templates", len(banned_failures) == 0),
        ("separate_exam_companion", exam_result["has_separate_file"] and not exam_result["inline_risk"]),
        ("curiosity_opening", engagement["curiosity_opening"]),
        ("narrative_flow", not engagement["flat_textbook_risk"]),
        ("visual_richness", visual["multiple_visuals"] and not visual["svg_issues"]),
        ("no_invented", len(invented) == 0),
        ("uninterrupted_flow", flow["uninterrupted"] and flow["has_endcap"]),
        ("evidence_nuance", has_evidence),
    ]

    passed = sum(1 for _, ok in checks if ok)
    total = len(checks)
    score = round(100.0 * passed / total, 1)

    details["component_checks"] = {name: ok for name, ok in checks}
    details["passed"] = passed
    details["total"] = total

    ok = len(failures) == 0 and score >= 90.0

    return {
        "ok": ok,
        "checker": "storytelling_teaching_style",
        "pillar": 4,
        "pillar_name": "Storytelling & Teaching-Style Checker",
        "score": score,
        "failures": failures,
        "details": details,
    }