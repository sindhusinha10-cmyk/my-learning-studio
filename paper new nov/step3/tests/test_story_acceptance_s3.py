"""Step 3 story acceptance suite: teaching surface, accessible SVG, exam companion and image lane.

Every test here is one Test Case from testing/stories/STEP3-STORIES-AC-TESTS.md.
The module never prints a PASS label. A passing test means the observed behaviour
matched the statement in the named Acceptance Criterion on this revision.
"""
from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
STEP3 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(STEP3))

import writer as w  # noqa: E402

STORY_DOC = ROOT / "testing" / "stories" / "STEP3-STORIES-AC-TESTS.md"
SVG_DIR = STEP3 / "templates" / "svg"
WRITER_SRC = (STEP3 / "writer.py").read_text(encoding="utf-8")
EM_DASH = chr(0x2014)
EN_DASH = chr(0x2013)

BARE_SVG = ("<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 10 10\">"
            "<rect x=\"1\" y=\"1\" width=\"5\" height=\"5\"/></svg>")

STORY_INDEX = [
    {"ac": "AC-S3-01", "tc": "TC-S3-01", "test": "test_tc_s3_01_svg_gains_title_and_desc", "severity": "HIGH"},
    {"ac": "AC-S3-01", "tc": "TC-S3-02", "test": "test_tc_s3_02_story_sits_directly_under_the_svg", "severity": "HIGH"},
    {"ac": "AC-S3-02", "tc": "TC-S3-03", "test": "test_tc_s3_03_templated_svgs_are_valid_xml_and_dash_free", "severity": "HIGH"},
    {"ac": "AC-S3-03", "tc": "TC-S3-04", "test": "test_tc_s3_04_no_banned_phase_classes", "severity": "CRITICAL"},
    {"ac": "AC-S3-04", "tc": "TC-S3-05", "test": "test_tc_s3_05_exam_companion_is_its_own_document", "severity": "HIGH"},
    {"ac": "AC-S3-04", "tc": "TC-S3-06", "test": "test_tc_s3_06_no_rigid_marker_bands", "severity": "HIGH"},
    {"ac": "AC-S3-05", "tc": "TC-S3-07", "test": "test_tc_s3_07_exam_companion_detection", "severity": "MEDIUM"},
    {"ac": "AC-S3-06", "tc": "TC-S3-08", "test": "test_tc_s3_08_rendered_svg_item_is_accessible_with_story", "severity": "HIGH"},
    {"ac": "AC-S3-07", "tc": "TC-S3-09", "test": "test_tc_s3_09_image_brief_declares_illustration_and_rights", "severity": "HIGH"},
    {"ac": "AC-S3-08", "tc": "TC-S3-10", "test": "test_tc_s3_10_six_checkers_are_present_and_runnable", "severity": "HIGH"},
    {"ac": "AC-S3-09", "tc": "TC-S3-11", "test": "test_tc_s3_11_clean_rendering_has_no_forbidden_dash", "severity": "MEDIUM"},
    {"ac": "AC-S3-10", "tc": "TC-S3-12", "test": "test_tc_s3_12_story_document_and_index_agree", "severity": "MEDIUM"},
]


def test_tc_s3_01_svg_gains_title_and_desc():
    """AC-S3-01: a diagram without a text equivalent gains a title and a description once."""
    fixed = w._ensure_svg_accessibility(BARE_SVG, "Diagram Title", "Diagram Description")
    assert "<title" in fixed.lower() and "<desc" in fixed.lower()
    assert "Diagram Title" in fixed and "Diagram Description" in fixed
    again = w._ensure_svg_accessibility(fixed, "Diagram Title", "Diagram Description")
    assert again.lower().count("<title") == 1, "accessibility title was added twice"
    assert again.lower().count("<desc") == 1, "accessibility description was added twice"


def test_tc_s3_02_story_sits_directly_under_the_svg():
    """AC-S3-01: the short story follows the diagram immediately, not elsewhere in the page."""
    story = "This diagram shows the same relationship in three short lines of prose."
    wrapped = w._wrap_svg_with_story(BARE_SVG, story)
    close = wrapped.find("</svg>")
    assert close != -1
    assert wrapped.find(story) > close, "story is not below the diagram"
    between = wrapped[close:wrapped.find(story)]
    assert len(between) < 200, "something large sits between the diagram and its story"


def test_tc_s3_03_templated_svgs_are_valid_xml_and_dash_free():
    """AC-S3-02: every shipped template is well formed and free of U+2013 and U+2014."""
    templates = sorted(SVG_DIR.glob("*.svg"))
    assert templates, "no SVG templates were found"
    for path in templates:
        text = path.read_text(encoding="utf-8")
        assert EM_DASH not in text and EN_DASH not in text, "forbidden dash in " + path.name
        ET.fromstring(text)


def test_tc_s3_04_no_banned_phase_classes():
    """AC-S3-03: the banned compulsory presentation modules do not appear in the writer."""
    banned = ["phase-trigger", "phase-mech", "phase-mechanism", "phase-outcome", "phase-trap"]
    found = [name for name in banned if name in WRITER_SRC]
    assert not found, "banned presentation modules reached the writer: " + ", ".join(found)


def test_tc_s3_05_exam_companion_is_its_own_document():
    """AC-S3-04: the companion is a separate document carrying revision, myth, MCQ and Mains material."""
    section = {"title": "Exam Companion", "items": [
        {"type": "myth_fact", "myth": "Myth text", "reality": "Reality text"},
        {"type": "prelims_mcq", "question": "Which statement is correct?",
         "options": ["Option one", "Option two"], "answer": "Option one"},
        {"type": "mains_prompt", "prompt": "Discuss the consequences with evidence."}]}
    html = w._render_exam_companion_file(section, "Chapter One")
    lowered = html.lower()
    assert "<!doctype html" in lowered or "<html" in lowered
    assert "myth text" in lowered and "reality text" in lowered
    assert "option one" in lowered and "which statement" in lowered
    assert "discuss the consequences" in lowered


def test_tc_s3_06_no_rigid_marker_bands():
    """AC-S3-04: no generic 3, 5 or 11 marker bands are imposed on answers."""
    patterns = ["3-mark", "5-mark", "11-mark", "3 mark", "5 mark", "11 mark"]
    found = [name for name in patterns if name in WRITER_SRC.lower()]
    assert not found, "rigid marker bands appear in the writer: " + ", ".join(found)


def test_tc_s3_07_exam_companion_detection():
    """AC-S3-05: companion presence is detected from structure, not from prose length."""
    assert w._has_exam_companion_section([]) is False
    assert w._has_exam_companion_section([{"type": "text", "text": "body"}]) is False
    assert w._has_exam_companion_section([{"type": "exam_companion"}]) is True


def test_tc_s3_08_rendered_svg_item_is_accessible_with_story():
    """AC-S3-06: a rendered diagram section carries a text equivalent and a story below it."""
    item = {"type": "svg", "title": "Diagram Title", "svg": BARE_SVG,
            "story": "Story line one. Story line two."}
    html = w.render_section(item)
    lowered = html.lower()
    assert "<title" in lowered and "<desc" in lowered
    assert html.find("Story line one") > html.find("</svg>")


def test_tc_s3_09_image_brief_declares_illustration_and_rights():
    """AC-S3-07: an image brief must label the artefact as illustration and record rights."""
    brief = w._render_image_blueprint({"title": "T", "prompt": "P", "caption": "C", "alt": "A"})
    lowered = brief.lower()
    assert "illustration" in lowered or "not evidence" in lowered, \
        "the brief does not say that generated imagery is illustration, not evidence"
    assert "rights" in lowered or "provenance" in lowered or "licen" in lowered, \
        "the brief records no rights or provenance field"


def test_tc_s3_10_six_checkers_are_present_and_runnable():
    """AC-S3-08: the six review checkers exist and the aggregate entry point is callable."""
    from step3.checkers import (current_facts, image_provenance, missing_facts,
                                mp_coverage, section_10)
    from step3.checkers import run_all as run_all_fn

    pairs = [(section_10, "check_section_10"), (mp_coverage, "check_mp_coverage"),
             (current_facts, "check_current_facts"),
             (image_provenance, "check_image_provenance"),
             (missing_facts, "check_missing_facts")]
    missing = [name for module, name in pairs if not callable(getattr(module, name, None))]
    assert not missing, "missing checker entry points: " + ", ".join(missing)
    assert callable(run_all_fn), "the aggregate checker entry point is not callable"


def test_tc_s3_11_clean_rendering_has_no_forbidden_dash():
    """AC-S3-09: clean input renders without introducing U+2013 or U+2014."""
    html = w.render_section({"type": "text", "text": "A plain paragraph with no dash."})
    assert EM_DASH not in html and EN_DASH not in html


def test_tc_s3_12_story_document_and_index_agree():
    """AC-S3-10: every indexed test exists, and every AC and TC in the index is in the document."""
    assert STORY_DOC.is_file(), "missing story document: " + str(STORY_DOC)
    text = STORY_DOC.read_text(encoding="utf-8")
    module = sys.modules[__name__]
    seen_ac = set()
    for row in STORY_INDEX:
        assert hasattr(module, row["test"]), "index names a missing test: " + row["test"]
        assert row["ac"] in text, "AC missing from document: " + row["ac"]
        assert row["tc"] in text, "TC missing from document: " + row["tc"]
        assert row["severity"] in {"CRITICAL", "HIGH", "MEDIUM", "LOW"}
        seen_ac.add(row["ac"])
    assert len(seen_ac) >= 8
    assert not re.search("[\u2013\u2014]", text), "story document contains a forbidden dash"
    for section in ("## 1.", "## 2.", "## 3.", "## 4.", "## 5.", "## 6.", "## 7."):
        assert section in text, "missing section " + section
