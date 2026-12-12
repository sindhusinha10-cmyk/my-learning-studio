"""Tests for step4 paged_export: dual PDF generation, engine selection, preflight integration.

Unit tests never launch a browser: the renderer is monkeypatched to emit a tiny
synthetic PDF or skipped with a clear reason when Chrome is absent.
The one optional integration test runs a real Chrome render only when
PAGED_EXPORT_INTEGRATION=1 is set, writing output into tmp_path only.
"""
import json
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import paged_export  # noqa: E402
from paged_export import (  # noqa: E402
    NoEngineError,
    PagedExportError,
    _analyze_pdf,
    _compact_pdf,
    _find_chrome,
    _normalize_outline_items,
    build_dual_pdf,
    build_paged_html,
)

BOOK = """<!DOCTYPE html><html><head><title>Book</title></head><body>
<header><h1 class="book-title">Book</h1></header>
<section class="chapter"><h1>Chapter One</h1><p>Text one.</p>
<h2>Section A</h2><p>More.</p></section>
<section class="chapter"><h1 id="custom-two">Chapter Two</h1><p>Text two.</p></section>
</body></html>"""

BOOK_FILE = Path(__file__).resolve().parents[2] / "runtime" / "step4" / "subjects" / "economy" / "book.html"


def _write_synthetic_pdf(pdf_path: Path) -> Path:
    """Write a tiny valid one-page PDF without any browser."""
    from pypdf import PdfWriter

    writer = PdfWriter()
    writer.add_blank_page(width=595, height=842)
    with open(pdf_path, "wb") as fh:
        writer.write(fh)
    return pdf_path


# ---------------------------------------------------------------------------
# HTML assembly
# ---------------------------------------------------------------------------

def test_build_paged_html_digital_generates_toc_and_css():
    html, entries = build_paged_html(BOOK, "digital")
    assert '<nav class="proof-toc" aria-label="Contents">' in html
    assert 'href="#custom-two"' in html
    assert 'href="#toc-002-chapter-one"' in html
    assert 'href="#toc-003-section-a"' in html
    assert "@page" in html
    assert "@page :left" in html and "@page :right" in html


def test_build_paged_html_print_generates_print_css():
    html, entries = build_paged_html(BOOK, "print")
    assert '<nav class="proof-toc" aria-label="Contents">' in html
    assert "@page :left" in html
    assert "@page :right" in html
    assert "@media print" in html
    assert "break-before: page" in html
    assert "page-break-before: always" in html


def test_build_paged_html_rejects_forbidden_dashes():
    bad_book = BOOK.replace("Text one.", "Text one " + chr(0x2013) + " dash")
    with pytest.raises(ValueError) as exc:
        build_paged_html(bad_book, "digital")
    assert "dash" in str(exc.value).lower()

    bad_book = BOOK.replace("Text one.", "Text one " + chr(0x2014) + " dash")
    with pytest.raises(ValueError):
        build_paged_html(bad_book, "digital")


def test_build_paged_html_rejects_non_document():
    with pytest.raises(ValueError):
        build_paged_html("no document structure", "digital")


def test_build_paged_html_rejects_unknown_edition():
    with pytest.raises(ValueError):
        build_paged_html(BOOK, "web")


def test_toc_entries_structure():
    _, entries = build_paged_html(BOOK, "digital")
    assert len(entries) == 4  # book-title h1, chapter one h1, section a h2, chapter two h1
    for entry in entries:
        level, anchor, text = entry
        assert level in ("h1", "h2")
        assert isinstance(anchor, str) and anchor
        assert isinstance(text, str) and text


def test_duplicate_heading_ids_are_made_unique():
    """Repeated source ids (e.g. id='chapter-title' on every chapter) must not collide."""
    book = (
        '<html><body><section class="chapter"><h1 id="chapter-title">One</h1></section>'
        '<section class="chapter"><h1 id="chapter-title">Two</h1></section>'
        '<section class="chapter"><h1 id="chapter-title">Three</h1></section></body></html>'
    )
    html, entries = build_paged_html(book, "digital")
    anchors = [anchor for _, anchor, _ in entries]
    assert anchors == ["chapter-title", "chapter-title-2", "chapter-title-3"]
    assert len(set(anchors)) == len(anchors)
    assert html.count('id="chapter-title"') == 1
    assert 'id="chapter-title-2"' in html and 'id="chapter-title-3"' in html


# ---------------------------------------------------------------------------
# Engine discovery and error surface
# ---------------------------------------------------------------------------

def test_find_chrome_finds_executable():
    chrome = _find_chrome()
    if chrome is None:
        pytest.skip("Chrome not installed on this machine")
    assert Path(chrome).is_file()


def test_no_engine_at_all_raises_clear_error(tmp_path, monkeypatch):
    book = tmp_path / "book.html"
    book.write_text(BOOK, encoding="utf-8")
    monkeypatch.setattr(paged_export, "_find_chrome", lambda: None)
    with pytest.raises(NoEngineError) as exc:
        build_dual_pdf(book, tmp_path / "out")
    message = str(exc.value).lower()
    assert "chrome" in message or "engine" in message
    assert not (tmp_path / "out" / "book_digital.pdf").exists()
    assert not (tmp_path / "out" / "book_print.pdf").exists()


def test_missing_input_raises_file_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        build_dual_pdf(tmp_path / "missing.html", tmp_path / "out")


def test_error_classes_are_runtime_errors():
    assert issubclass(NoEngineError, RuntimeError)
    assert issubclass(PagedExportError, RuntimeError)
    assert issubclass(NoEngineError, PagedExportError)


def test_normalize_outline_starts_at_level_one_and_never_jumps():
    """Skipped entries must not leave the first item at level 2 or a level jump."""
    entries = [
        ("h1", "a", "Unresolved H1"),
        ("h2", "b", "Resolved H2"),
        ("h1", "c", "Resolved H1"),
        ("h2", "d", "Resolved H2"),
        ("h2", "e", "Second H2"),
    ]
    anchor_pages = {"b": 3, "c": 4, "d": 5, "e": 6}
    outline = _normalize_outline_items(entries, anchor_pages)
    assert outline[0][0] == 1, "first item must be level 1"
    for prev, cur in zip(outline, outline[1:]):
        assert cur[0] <= prev[0] + 1, "level may deepen by at most one"
    # pymupdf accepts the normalized structure
    import fitz
    doc = fitz.open()
    doc.new_page()
    for _ in range(10):
        doc.new_page()
    doc.set_toc(outline)
    assert len(doc.get_toc()) == len(outline)
    doc.close()


def test_normalize_outline_empty():
    assert _normalize_outline_items([("h1", "x", "T")], {}) == []


def test_compact_pdf_rewrites_in_place_and_reports_sizes(tmp_path):
    """_compact_pdf rewrites the PDF in place, keeps it readable, and reports sizes."""
    import pypdf

    pdf_path = _write_synthetic_pdf(tmp_path / "compact.pdf")
    before = pdf_path.stat().st_size
    info = _compact_pdf(pdf_path)
    assert info["before_bytes"] == before
    assert info["after_bytes"] == pdf_path.stat().st_size
    assert info["after_bytes"] > 0
    # The compacted PDF is still a valid, readable PDF with the same page count.
    assert len(pypdf.PdfReader(str(pdf_path)).pages) == 1
    # No leftover temp file.
    assert not pdf_path.with_suffix(".compacted.pdf").exists()


# ---------------------------------------------------------------------------
# PDF analysis
# ---------------------------------------------------------------------------

def test_analyze_pdf_returns_expected_keys(tmp_path):
    pdf_path = _write_synthetic_pdf(tmp_path / "test.pdf")
    result = _analyze_pdf(pdf_path)
    for key in (
        "page_count", "internal_links", "named_destination_count", "embedded_fonts",
        "font_details", "fonts_embedded_count", "fonts_total_count", "file_size_mb",
        "color_spaces", "has_cmyk", "raster_count", "min_raster_dpi",
    ):
        assert key in result, f"Missing key: {key}"
    assert result["page_count"] == 1
    assert result["internal_links"] == 0
    assert result["raster_count"] == 0
    assert result["min_raster_dpi"] is None


# ---------------------------------------------------------------------------
# Full pipeline with the renderer monkeypatched (no browser launched)
# ---------------------------------------------------------------------------

def test_build_dual_pdf_mocked_chrome(tmp_path, monkeypatch):
    book = tmp_path / "book.html"
    book.write_text(BOOK, encoding="utf-8")
    out_dir = tmp_path / "out"

    def mock_render(html_path: Path, pdf_path: Path, edition: str = "digital") -> Path:
        return _write_synthetic_pdf(pdf_path)

    monkeypatch.setattr(paged_export, "_render_with_chrome", mock_render)

    result = build_dual_pdf(book, out_dir)

    assert Path(result["digital_pdf"]).is_file()
    assert Path(result["print_pdf"]).is_file()

    preflight = result["preflight"]
    assert "checks" in preflight
    assert "digital_edition" in preflight
    assert "print_edition" in preflight

    digital = preflight["digital_edition"]
    assert digital["page_count"] == 1
    assert digital["file_size_bytes"] > 0
    assert "size_within_target" in digital
    assert "internal_link_count" in digital
    assert "outline_item_count" in digital

    print_ed = preflight["print_edition"]
    assert print_ed["page_count"] == 1
    assert "cmyk_safe" in print_ed
    assert "cmyk_reason" in print_ed
    assert "print_dpi_ok" in print_ed
    # CMYK can never be claimed when Ghostscript is absent.
    if paged_export._find_ghostscript() is None:
        assert print_ed["cmyk_safe"] is False
        assert "ghostscript" in print_ed["cmyk_reason"].lower()

    for gate in ("CRIT-COMM-LIC", "CRIT-MEDIA-DISC", "CRIT-IMG-QUAL", "5B-Preflight"):
        assert gate in result["gate_verdicts"]
        assert isinstance(result["gate_verdicts"][gate], bool)


def test_build_dual_pdf_preflight_fails_honestly_without_approvals(tmp_path, monkeypatch):
    """Chapters without recorded approval must not fabricate a passing 5B-Preflight."""
    book = tmp_path / "book.html"
    book.write_text(BOOK, encoding="utf-8")

    monkeypatch.setattr(
        paged_export, "_render_with_chrome",
        lambda html_path, pdf_path, edition="digital": _write_synthetic_pdf(pdf_path),
    )
    result = build_dual_pdf(book, tmp_path / "out")
    preflight = result["preflight"]
    assert preflight["passed"] is False
    assert preflight["checks"]["unapproved_chapter_count"] > 0
    assert result["gate_verdicts"]["5B-Preflight"] is False
    assert preflight["owner_signed"] is False


def test_release_spec_passthrough(tmp_path, monkeypatch):
    """A caller-supplied release_spec is used unchanged for the preflight."""
    book = tmp_path / "book.html"
    book.write_text(BOOK, encoding="utf-8")
    monkeypatch.setattr(
        paged_export, "_render_with_chrome",
        lambda html_path, pdf_path, edition="digital": _write_synthetic_pdf(pdf_path),
    )
    spec = {
        "book_id": "custom_book",
        "edition_version": "v1.1",
        "chapters": [{"chapter_id": "c1", "approval_state": "APPROVED"}],
        "media_assets": [],
        "artifacts": [],
        "pdf_metadata": {"fonts_embedded": True, "min_print_raster_dpi": 300},
        "expected_sha256_manifest": {},
    }
    result = build_dual_pdf(book, tmp_path / "out", spec)
    assert result["preflight"]["book_id"] == "custom_book"
    assert result["preflight"]["edition_version"] == "v1.1"


# ---------------------------------------------------------------------------
# Optional integration test: real Chrome render into tmp_path only
# ---------------------------------------------------------------------------

@pytest.mark.skipif(
    os.environ.get("PAGED_EXPORT_INTEGRATION") != "1",
    reason="set PAGED_EXPORT_INTEGRATION=1 to run the real Chrome render",
)
def test_build_dual_pdf_integration(tmp_path):
    if _find_chrome() is None:
        pytest.skip("Chrome not installed on this machine")
    if not BOOK_FILE.is_file():
        pytest.skip(f"book HTML not found: {BOOK_FILE}")

    result = build_dual_pdf(BOOK_FILE, tmp_path / "out")

    digital_pdf = Path(result["digital_pdf"])
    print_pdf = Path(result["print_pdf"])
    assert digital_pdf.is_file() and digital_pdf.stat().st_size > 0
    assert print_pdf.is_file() and print_pdf.stat().st_size > 0

    preflight = result["preflight"]
    digital = preflight["digital_edition"]
    print_ed = preflight["print_edition"]

    assert digital["page_count"] > 0
    assert print_ed["page_count"] > 0
    # TOC anchor links must survive into the PDF as link annotations.
    assert digital["internal_link_count"] > 0
    assert digital["named_destination_count"] > 0
    # Sidebar bookmarks are added after the Chrome render, to both editions.
    assert digital["outline_item_count"] > 0, f"outline_error: {digital.get('outline_error')}"
    assert print_ed["outline_item_count"] > 0, f"outline_error: {print_ed.get('outline_error')}"

    # Digital compaction is lossless and reported with before/after sizes.
    compaction = digital["compaction"]
    assert compaction.get("before_bytes", 0) > 0
    assert compaction.get("after_bytes", 0) > 0
    # Chrome embeds font subsets.
    assert digital["embedded_fonts"] is True
    assert print_ed["embedded_fonts"] is True
    # No rasters in this book, so the print DPI check holds vacuously.
    assert print_ed["print_dpi_ok"] is True
    # CMYK is honestly reported, never fabricated.
    if paged_export._find_ghostscript() is None:
        assert print_ed["cmyk_safe"] is False
        assert print_ed["cmyk_reason"]

    # Independent read-back with pymupdf get_toc: the outline must be present
    # in both PDFs, not just counted by our own writer.
    import pymupdf

    digital_toc = pymupdf.open(digital_pdf).get_toc()
    print_toc = pymupdf.open(print_pdf).get_toc()
    assert len(digital_toc) > 0, "digital PDF has no outline per get_toc"
    assert len(print_toc) > 0, "print PDF has no outline per get_toc"

    for gate in ("CRIT-COMM-LIC", "CRIT-MEDIA-DISC", "CRIT-IMG-QUAL", "5B-Preflight"):
        assert gate in result["gate_verdicts"]

    summary = {
        "digital": {
            "pages": digital["page_count"],
            "links": digital["internal_link_count"],
            "named_destinations": digital["named_destination_count"],
            "outline_items": digital["outline_item_count"],
            "get_toc_items": len(digital_toc),
            "size_mb": digital["file_size_mb"],
            "size_within_target": digital["size_within_target"],
            "embedded_fonts": digital["embedded_fonts"],
            "compaction": digital["compaction"],
        },
        "print": {
            "pages": print_ed["page_count"],
            "links": print_ed["internal_link_count"],
            "outline_items": print_ed["outline_item_count"],
            "get_toc_items": len(print_toc),
            "size_mb": print_ed["file_size_mb"],
            "embedded_fonts": print_ed["embedded_fonts"],
            "min_raster_dpi": print_ed["min_raster_dpi"],
            "cmyk_safe": print_ed["cmyk_safe"],
            "cmyk_reason": print_ed["cmyk_reason"],
        },
        "preflight_passed": preflight["passed"],
        "failures": preflight["failures"],
    }
    print("PAGED_EXPORT_SUMMARY " + json.dumps(summary, default=str))
