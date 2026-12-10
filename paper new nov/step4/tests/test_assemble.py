"""Tests for step4 assemble.build_book."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from assemble import build_book  # noqa: E402

CHAPTER_A = """<!DOCTYPE html><html><head><title>Chapter Alpha</title>
<style>.x{color:red}</style></head><body>
<h1>Alpha Heading</h1><p>Alpha body text.</p>
<script>alert("should be stripped")</script>
</body></html>"""

CHAPTER_B = """<!DOCTYPE html><html><head><title>Chapter Beta</title></head><body>
<h1>Beta Heading</h1><p>Beta body text.</p></body></html>"""


def _make_chapters(root: Path) -> Path:
    src = root / "chapters"
    src.mkdir()
    (src / "a_alpha.html").write_text(CHAPTER_A, encoding="utf-8")
    (src / "b_beta.html").write_text(CHAPTER_B, encoding="utf-8")
    return src


def test_build_book_contains_each_chapter(tmp_path):
    src = _make_chapters(tmp_path)
    out = build_book(src, tmp_path / "out" / "book.html", "Test Book")
    assert out.is_file()
    text = out.read_text(encoding="utf-8")
    assert "Alpha Heading" in text and "Alpha body text." in text
    assert "Beta Heading" in text and "Beta body text." in text
    assert "a_alpha.html" in text and "b_beta.html" in text
    assert "Test Book" in text
    assert text.count('class="chapter"') == 2
    # table of contents uses plain anchor links pointing at each section
    assert text.count('href="#ch-') == 2


def test_build_book_separates_exam_companion_boundary_files(tmp_path):
    src = _make_chapters(tmp_path)
    (src / "a_alpha.exam_companion.html").write_text(
        "<!DOCTYPE html><html><body><h1>Companion Notes Only</h1></body></html>",
        encoding="utf-8",
    )
    out = build_book(src, tmp_path / "book.html", "Filtered Book")
    text = out.read_text(encoding="utf-8")
    assert text.count('class="chapter"') == 2
    assert 'class="exam-companion-module"' in text
    assert 'class="exam-companion-boundary"' in text
    assert "Companion Notes Only" in text


def test_build_book_inlines_print_css(tmp_path):
    src = _make_chapters(tmp_path)
    text = build_book(src, tmp_path / "book.html").read_text(encoding="utf-8")
    print_css = (Path(__file__).resolve().parents[1] / "templates" / "print.css").read_text(encoding="utf-8")
    assert "<style>" in text
    assert "@media print" in print_css or "@page" in print_css
    # the stylesheet is inlined verbatim, no unresolved placeholders remain
    assert "@media print" in text or "@page" in text
    assert "{{ css }}" not in text and "{{ content }}" not in text


def test_build_book_has_no_script_and_strips_chapter_script(tmp_path):
    src = _make_chapters(tmp_path)
    text = build_book(src, tmp_path / "book.html").read_text(encoding="utf-8")
    assert "<script" not in text.lower()
    assert "should be stripped" not in text
    # chapter-level <style> is removed; the book supplies its own CSS
    assert ".x{color:red}" not in text


def test_build_book_rejects_empty_input_dir(tmp_path):
    empty = tmp_path / "empty"
    empty.mkdir()
    with pytest.raises(FileNotFoundError):
        build_book(empty, tmp_path / "book.html")


def test_build_book_rejects_dash_in_source(tmp_path):
    src = tmp_path / "chapters"
    src.mkdir()
    bad = CHAPTER_B.replace("Beta body text.", "Beta \u2014 body text.")
    (src / "c.html").write_text(bad, encoding="utf-8")
    with pytest.raises(ValueError):
        build_book(src, tmp_path / "book.html")
    assert not (tmp_path / "book.html").exists()
