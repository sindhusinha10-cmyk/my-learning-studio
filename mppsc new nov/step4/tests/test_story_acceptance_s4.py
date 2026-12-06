"""Step 4 story acceptance suite: assembly of the static reading and print surfaces.

Every test here is one Test Case from testing/stories/STEP4-STORIES-AC-TESTS.md.
The module never prints a PASS label. A passing test means the observed behaviour
matched the statement in the named Acceptance Criterion on this revision.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
STEP4 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(STEP4))

import assemble  # noqa: E402
import pdf_proof  # noqa: E402
import visual_options  # noqa: E402

STORY_DOC = ROOT / "testing" / "stories" / "STEP4-STORIES-AC-TESTS.md"
EM_DASH = chr(0x2014)
EN_DASH = chr(0x2013)

CHAPTER_A = ("<!DOCTYPE html><html><head><title>Chapter Alpha</title></head><body>"
             "<h1>Alpha Heading</h1><p>Alpha body text.</p>"
             "<script>alert(1)</script></body></html>")
CHAPTER_B = ("<!DOCTYPE html><html><head><title>Chapter Beta</title></head><body>"
             "<h1>Beta Heading</h1><p>Beta body text.</p></body></html>")

STORY_INDEX = [
    {"ac": "AC-S4-01", "tc": "TC-S4-01", "test": "test_tc_s4_01_every_chapter_is_assembled_with_an_anchor", "severity": "HIGH"},
    {"ac": "AC-S4-01", "tc": "TC-S4-02", "test": "test_tc_s4_02_exam_companion_stays_separate", "severity": "HIGH"},
    {"ac": "AC-S4-02", "tc": "TC-S4-03", "test": "test_tc_s4_03_no_script_survives_assembly", "severity": "CRITICAL"},
    {"ac": "AC-S4-02", "tc": "TC-S4-04", "test": "test_tc_s4_04_no_external_network_asset", "severity": "HIGH"},
    {"ac": "AC-S4-03", "tc": "TC-S4-05", "test": "test_tc_s4_05_forbidden_dash_in_a_chapter_fails_closed", "severity": "CRITICAL"},
    {"ac": "AC-S4-03", "tc": "TC-S4-06", "test": "test_tc_s4_06_clean_input_stays_dash_free", "severity": "HIGH"},
    {"ac": "AC-S4-04", "tc": "TC-S4-07", "test": "test_tc_s4_07_print_stylesheet_and_page_breaks", "severity": "HIGH"},
    {"ac": "AC-S4-04", "tc": "TC-S4-08", "test": "test_tc_s4_08_monochrome_print_palette", "severity": "HIGH"},
    {"ac": "AC-S4-05", "tc": "TC-S4-09", "test": "test_tc_s4_09_rebuild_is_byte_identical", "severity": "MEDIUM"},
    {"ac": "AC-S4-06", "tc": "TC-S4-10", "test": "test_tc_s4_10_proof_html_has_page_rules_and_contents", "severity": "HIGH"},
    {"ac": "AC-S4-07", "tc": "TC-S4-11", "test": "test_tc_s4_11_visual_options_are_offered_and_loadable", "severity": "MEDIUM"},
    {"ac": "AC-S4-08", "tc": "TC-S4-12", "test": "test_tc_s4_12_story_document_and_index_agree", "severity": "MEDIUM"},
]


def _chapters(root: Path, a: str = CHAPTER_A, b: str = CHAPTER_B) -> Path:
    src = root / "chapters"
    src.mkdir(parents=True, exist_ok=True)
    (src / "a_alpha.html").write_text(a, encoding="utf-8")
    (src / "b_beta.html").write_text(b, encoding="utf-8")
    return src


def _built(tmp_path: Path, a: str = CHAPTER_A, b: str = CHAPTER_B) -> str:
    src = _chapters(tmp_path, a, b)
    out = assemble.build_book(src, tmp_path / "out" / "book.html", "Story Test Book")
    return out.read_text(encoding="utf-8")


def test_tc_s4_01_every_chapter_is_assembled_with_an_anchor(tmp_path):
    """AC-S4-01: each chapter appears once with a table of contents anchor."""
    text = _built(tmp_path)
    assert "Alpha Heading" in text and "Beta Heading" in text
    assert text.count('class="chapter"') == 2
    assert text.count('href="#ch-') == 2


def test_tc_s4_02_exam_companion_stays_separate(tmp_path):
    """AC-S4-01: the exam companion is a separate module, never mixed into a chapter body."""
    src = _chapters(tmp_path)
    (src / "a_alpha.exam_companion.html").write_text(
        "<!DOCTYPE html><html><body><h1>Companion Notes Only</h1></body></html>", encoding="utf-8")
    out = assemble.build_book(src, tmp_path / "book.html", "Story Test Book")
    text = out.read_text(encoding="utf-8")
    assert text.count('class="chapter"') == 2
    assert 'class="exam-companion-boundary"' in text
    assert "Companion Notes Only" in text


def test_tc_s4_03_no_script_survives_assembly(tmp_path):
    """AC-S4-02: teaching is complete with JavaScript disabled, so no script tag survives."""
    text = _built(tmp_path)
    assert "<script" not in text.lower()
    assert "alert(1)" not in text


def test_tc_s4_04_no_external_network_asset(tmp_path):
    """AC-S4-02: a static reading surface must not fetch remote assets at read time."""
    text = _built(tmp_path)
    lowered = text.lower()
    assert "http://" not in lowered
    assert "https://" not in lowered


def test_tc_s4_05_forbidden_dash_in_a_chapter_fails_closed(tmp_path):
    """AC-S4-03: a chapter that carries U+2014 or U+2013 is refused, not silently rewritten."""
    src = _chapters(tmp_path, a=CHAPTER_A.replace("Alpha body text.", "Alpha " + EM_DASH + " body text."))
    with pytest.raises(ValueError) as excinfo:
        assemble.build_book(src, tmp_path / "out" / "book.html", "Story Test Book")
    assert "dash" in str(excinfo.value).lower()


def test_tc_s4_06_clean_input_stays_dash_free(tmp_path):
    """AC-S4-03: clean input never gains a forbidden dash during assembly."""
    text = _built(tmp_path)
    assert EM_DASH not in text
    assert EN_DASH not in text


def test_tc_s4_07_print_stylesheet_and_page_breaks(tmp_path):
    """AC-S4-04: the book declares print rules and explicit page breaks."""
    text = _built(tmp_path).lower()
    assert "@media print" in text
    assert "page-break" in text or "break-before" in text


def test_tc_s4_08_monochrome_print_palette(tmp_path):
    """AC-S4-04: the print surface uses the monochrome-safe pair #FAF8F5 and #1E293B."""
    text = _built(tmp_path).lower()
    assert "#faf8f5" in text, "print surface must use the paper colour #FAF8F5"
    assert "#1e293b" in text, "print surface must use the ink colour #1E293B"


def test_tc_s4_09_rebuild_is_byte_identical(tmp_path):
    """AC-S4-05: assembly is deterministic, so the artifact hash identifies the revision."""
    src = _chapters(tmp_path)
    first = assemble.build_book(src, tmp_path / "out1" / "book.html", "Story Test Book")
    second = assemble.build_book(src, tmp_path / "out2" / "book.html", "Story Test Book")
    assert first.read_bytes() == second.read_bytes()


def test_tc_s4_10_proof_html_has_page_rules_and_contents(tmp_path):
    """AC-S4-06: the print proof carries page rules and a contents list."""
    proof = pdf_proof.build_proof_html(_built(tmp_path))
    lowered = proof.lower()
    assert "@page" in lowered
    assert "contents" in lowered


def test_tc_s4_11_visual_options_are_offered_and_loadable(tmp_path):
    """AC-S4-07: each topic offers multiple visual options and stored decisions load as a mapping."""
    options = visual_options._default_options("topic-story")
    assert len(options) >= 2
    assert visual_options.get_all_candidates() is not None
    assert isinstance(visual_options.load_decisions(), dict)


def test_tc_s4_12_story_document_and_index_agree():
    """AC-S4-08: every indexed test exists, and every AC and TC in the index is in the document."""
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
