"""Tests for step4 pdf_proof: engine selection, fallback behavior and TOC helper."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pdf_proof  # noqa: E402
from pdf_proof import (  # noqa: E402
    PdfEngineUnavailable,
    build_proof_html,
    build_proof_pdf,
)

BOOK = """<!DOCTYPE html><html><head><title>Book</title></head><body>
<header><h1 class="book-title">Book</h1></header>
<section class="chapter"><h1>Chapter One</h1><p>Text one.</p>
<h2>Section A</h2><p>More.</p></section>
<section class="chapter"><h1 id="custom-two">Chapter Two</h1><p>Text two.</p></section>
</body></html>"""


def test_missing_weasyprint_falls_back_to_edge_and_writes_pdf(tmp_path, monkeypatch):
    """Without weasyprint, headless Edge (msedge --print-to-pdf) renders the proof PDF."""
    book = tmp_path / "book.html"
    book.write_text(BOOK, encoding="utf-8")
    out_pdf = tmp_path / "proof.pdf"
    inter = tmp_path / "proof.html"
    monkeypatch.setitem(sys.modules, "weasyprint", None)
    edge = (
        pdf_proof.shutil.which("msedge")
        or r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
        or r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"
    )
    if not edge or not Path(edge).is_file():
        pytest.skip("msedge not installed on this machine")
    out = build_proof_pdf(book, out_pdf, inter)
    assert out == out_pdf
    assert out_pdf.is_file() and out_pdf.stat().st_size > 0
    assert inter.is_file()


def test_no_engine_at_all_raises_and_writes_nothing(tmp_path, monkeypatch):
    """Without weasyprint and with Edge unavailable, no PDF is produced."""
    book = tmp_path / "book.html"
    book.write_text(BOOK, encoding="utf-8")
    out_pdf = tmp_path / "proof.pdf"
    inter = tmp_path / "proof.html"
    monkeypatch.setitem(sys.modules, "weasyprint", None)
    monkeypatch.setattr(pdf_proof.subprocess, "run", lambda *a, **k: (_ for _ in ()).throw(OSError("no edge")))
    with pytest.raises(PdfEngineUnavailable) as info:
        build_proof_pdf(book, out_pdf, inter)
    message = str(info.value)
    assert "weasyprint" in message.lower() or "edge" in message.lower()
    assert not out_pdf.exists(), "no PDF may be produced without any engine"


def test_missing_input_raises_file_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        build_proof_pdf(tmp_path / "missing.html", tmp_path / "p.pdf", tmp_path / "i.html")


def test_engine_unavailable_is_runtime_error():
    assert issubclass(PdfEngineUnavailable, RuntimeError)
    assert pdf_proof.INSTALL_HINT.startswith("WeasyPrint is not installed")


def test_toc_helper_lists_headings_with_anchors():
    proof = build_proof_html(BOOK)
    assert '<nav class="proof-toc" aria-label="Contents">' in proof
    # existing id is reused, missing ids are generated
    assert 'href="#custom-two"' in proof
    # heading counter includes the book-title h1, so chapter one is 002
    assert 'href="#proof-002-chapter-one"' in proof
    assert 'href="#proof-003-section-a"' in proof
    assert 'class="toc-h2"' in proof and 'class="toc-h1"' in proof


def test_proof_html_has_index_placeholder_and_css():
    proof = build_proof_html(BOOK)
    assert 'id="proof-index"' in proof
    assert "Index entries are not generated yet" in proof
    assert "<style>" in proof and ".proof-toc" in proof
    assert "</body>" in proof


def test_toc_helper_without_headings_reports_none():
    page = "<html><head></head><body><p>plain</p></body></html>"
    proof = build_proof_html(page)
    assert "No headings found." in proof


def test_proof_html_rejects_dash_and_non_document():
    with pytest.raises(ValueError):
        build_proof_html("<html><body><p>bad \u2013 dash</p></body></html>")
    with pytest.raises(ValueError):
        build_proof_html("no document structure")
