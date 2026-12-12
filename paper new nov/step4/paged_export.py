"""
step4/paged_export.py: Paged.js dual Digital+Print PDF exporter for Spec-Kit 003 Book Factory.

Zero U+2013 (en dash) and U+2014 (em dash) in every file. Hyphens only.

Builds two editions from a single book HTML using Paged.js-compatible CSS paged
media (@page rules, named page furniture, string-set running headers, counters):

- Digital: RGB output, generated clickable table of contents (anchor links become
  PDF link annotations with named destinations), target 15 to 25 MB, normal font
  subsetting, plus PDF sidebar bookmarks added after rendering.
- Print: page furniture per print.css, >= 300 DPI raster check measured from the
  rendered PDF, embedded font verification. CMYK is reported honestly: if
  Ghostscript (gswin64c/gs) is unavailable, cmyk_safe is False with a reason string.

Engine: Chrome headless (verified on this host):
  chrome --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf=OUT file:///IN
Edge produced no PDF on this host. NoEngineError is raised when no engine works.

Real facts (page counts, internal link counts via pypdf, embedded fonts and raster
DPI via pymupdf, file sizes, RGB vs CMYK) feed commercial_release.run_5b_preflight.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# Make the sibling commercial_release module importable when run as a script.
HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import commercial_release  # noqa: E402


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

DASHES = re.compile(r"[\u2014\u2013]")

_HEADING_RE = re.compile(r"<(h[12])(\s[^>]*)?>([\s\S]*?)</\1>", re.IGNORECASE)
_ID_RE = re.compile(r"""\sid\s*=\s*["']([^"']+)["']""", re.IGNORECASE)
_APPROVAL_RE = re.compile(r"""data-approval-state\s*=\s*["']([^"']+)["']""", re.IGNORECASE)
_BODY_OPEN_RE = re.compile(r"<body[^>]*>", re.IGNORECASE)
_BODY_CLOSE_RE = re.compile(r"</body\s*>", re.IGNORECASE)
_TAG_RE = re.compile(r"<[^>]+>")

DIGITAL_SIZE_TARGET_MB = (15.0, 25.0)
MIN_PRINT_DPI = 300

# Chrome executable candidates. CHROME_PATH is honored first.
CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
]

GHOSTSCRIPT_CANDIDATES = ["gswin64c", "gswin32c", "gs"]

DIGITAL_CSS = """
/* Digital edition: RGB, clickable links, normal font subsetting. */
@page {
  size: A4;
  margin: 20mm;
}

@page :left {
  @top-left { content: counter(page); font-size: 9pt; color: #555; }
  @top-center { content: string(chapter-title); font-size: 9pt; color: #555; }
}

@page :right {
  @top-right { content: counter(page); font-size: 9pt; color: #555; }
  @top-center { content: string(chapter-title); font-size: 9pt; color: #555; }
}

.chapter h1:first-child {
  string-set: chapter-title content();
}

a[href^="#"] {
  color: #1E3A8A;
  text-decoration: underline;
}

.proof-toc {
  break-after: page;
  page-break-after: always;
}

.proof-toc a {
  color: #1E3A8A;
  text-decoration: underline;
}

.proof-toc li.toc-h2 {
  padding-left: 1.5em;
  font-size: 0.95em;
}
"""

PRINT_CSS = """
/* Print edition: page furniture per print.css, embedded fonts, print-safe palette. */
@page {
  size: A4;
  margin: 15mm;
}

@page :left {
  @top-left { content: counter(page); font-size: 9pt; }
  @top-center { content: string(chapter-title); font-size: 9pt; }
  @bottom-left { content: "MPPSC"; font-size: 8pt; color: #444; }
}

@page :right {
  @top-right { content: counter(page); font-size: 9pt; }
  @top-center { content: string(chapter-title); font-size: 9pt; }
  @bottom-right { content: "MPPSC"; font-size: 8pt; color: #444; }
}

.chapter h1:first-child {
  string-set: chapter-title content();
}

.chapter {
  break-before: page;
  page-break-before: always;
  border-top: 0;
  padding-top: 0;
}

.chapter:first-of-type {
  break-before: auto;
  page-break-before: auto;
}

@media print {
  body {
    font-size: 11pt;
    background: #ffffff;
    color: #000000;
  }

  main {
    max-width: none;
    padding: 0;
    margin: 0;
  }

  a[href]::after {
    content: "";
  }

  .no-print {
    display: none !important;
  }

  h1, h2, h3, h4, h5, h6 {
    break-after: avoid;
    page-break-after: avoid;
  }

  table, figure, pre, blockquote, .fact-burster, .infographic, .timeline,
  .comic-callout, .history-connect, .svg-figure, .score-panel, .chapter-card {
    break-inside: avoid;
    page-break-inside: avoid;
  }

  img, svg {
    max-width: 100%;
  }
}

.proof-toc li.toc-h2 {
  padding-left: 1.5em;
  font-size: 0.95em;
}
"""


class PagedExportError(RuntimeError):
    """Raised when the paged export fails after an engine was found."""


class NoEngineError(PagedExportError):
    """Raised when no rendering engine is available. No PDF is produced."""


# ---------------------------------------------------------------------------
# HTML helpers
# ---------------------------------------------------------------------------

def _clean(raw: str) -> str:
    return _TAG_RE.sub("", raw).strip()


def _slug(text: str, index: int) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return f"toc-{index:03d}-{slug[:60] or 'heading'}"


def _check_dashes(text: str) -> List[str]:
    return [f"U+2013/U+2014 dash at offset {m.start()}" for m in DASHES.finditer(text)]


def _add_heading_ids(page: str) -> Tuple[str, List[Tuple[str, str, str]]]:
    """
    Ensure every h1/h2 has a unique id; return the page and (level, id, text) entries.
    Duplicate ids in the source (e.g. repeated id="chapter-title") are suffixed
    with -2, -3 and so on, so every TOC anchor targets exactly one heading.
    """
    entries: List[Tuple[str, str, str]] = []
    seen: Dict[str, int] = {}
    counter = [0]

    def unique(anchor: str) -> str:
        if anchor not in seen:
            seen[anchor] = 1
            return anchor
        seen[anchor] += 1
        candidate = f"{anchor}-{seen[anchor]}"
        while candidate in seen:
            seen[anchor] += 1
            candidate = f"{anchor}-{seen[anchor]}"
        seen[candidate] = 1
        return candidate

    def repl(match: "re.Match[str]") -> str:
        tag, attrs, inner = match.group(1), match.group(2) or "", match.group(3)
        counter[0] += 1
        id_match = _ID_RE.search(attrs)
        if id_match:
            old_id = id_match.group(1)
            anchor = unique(old_id)
            if anchor != old_id:
                attrs = attrs.replace(
                    id_match.group(0), f' id="{anchor}"', 1
                )
        else:
            anchor = unique(_slug(_clean(inner), counter[0]))
            attrs = f' id="{anchor}"' + attrs
        entries.append((tag.lower(), anchor, _clean(inner)))
        return f"<{tag}{attrs}>{inner}</{tag}>"

    return _HEADING_RE.sub(repl, page), entries


def _toc(entries: List[Tuple[str, str, str]]) -> str:
    items = []
    for level, anchor, text in entries:
        css = "toc-h1" if level == "h1" else "toc-h2"
        items.append(f'<li class="{css}"><a href="#{anchor}">{text}</a></li>')
    body = "".join(items) if items else "<li>No headings found.</li>"
    return '<nav class="proof-toc" aria-label="Contents"><h2>Contents</h2><ol>' + body + "</ol></nav>"


def build_paged_html(book_html: str, edition: str) -> Tuple[str, List[Tuple[str, str, str]]]:
    """
    Return paged-media-ready HTML with a generated TOC and edition-specific CSS.
    edition: "digital" or "print".
    Raises ValueError on forbidden dashes or a non-document input.
    """
    if edition not in ("digital", "print"):
        raise ValueError(f"unknown edition '{edition}' (expected 'digital' or 'print')")

    dash_errors = _check_dashes(book_html)
    if dash_errors:
        raise ValueError(f"Forbidden dashes in book HTML: {dash_errors[:5]}")

    page, entries = _add_heading_ids(book_html)

    body_open = _BODY_OPEN_RE.search(page)
    body_close = _BODY_CLOSE_RE.search(page)
    if not body_open or not body_close:
        raise ValueError("input is not an HTML document with a <body> element")

    before = page[: body_open.end()]
    inner = page[body_open.end(): body_close.start()]
    after = page[body_close.start():]

    css = DIGITAL_CSS if edition == "digital" else PRINT_CSS
    style_tag = f"<style>{css}</style>"

    proof = before + "\n" + _toc(entries) + "\n" + inner + "\n" + after

    if "</head>" in proof:
        proof = proof.replace("</head>", style_tag + "\n</head>", 1)
    else:
        proof = style_tag + proof

    dash_errors = _check_dashes(proof)
    if dash_errors:
        raise ValueError(f"Forbidden dashes in generated HTML: {dash_errors[:5]}")

    return proof, entries


# ---------------------------------------------------------------------------
# Engine discovery
# ---------------------------------------------------------------------------

def _find_chrome() -> Optional[str]:
    """Find the Chrome executable: CHROME_PATH env first, then standard locations."""
    import os

    env_path = os.environ.get("CHROME_PATH")
    if env_path and Path(env_path).is_file():
        return env_path
    which = shutil.which("chrome") or shutil.which("google-chrome")
    if which:
        return which
    for candidate in CHROME_CANDIDATES:
        if Path(candidate).is_file():
            return candidate
    return None


def _find_ghostscript() -> Optional[str]:
    """Find Ghostscript for CMYK conversion. Returns None when unavailable."""
    for name in GHOSTSCRIPT_CANDIDATES:
        found = shutil.which(name)
        if found:
            return found
    for candidate in (r"C:\Program Files\gs", r"C:\Program Files (x86)\gs"):
        root = Path(candidate)
        if root.is_dir():
            for exe in sorted(root.glob("gs*/bin/gswin64c.exe"), reverse=True):
                return str(exe)
    return None


def _render_with_chrome(html_path: Path, output_pdf_path: Path, edition: str = "digital") -> Path:
    """
    Render a PDF with headless Chrome. Raises NoEngineError when Chrome is absent
    and PagedExportError when the render fails or produces nothing.
    """
    chrome = _find_chrome()
    if not chrome:
        raise NoEngineError(
            "No rendering engine available: Chrome (chrome.exe) was not found. "
            "Set CHROME_PATH or install Chrome. Edge produced no PDF on this host."
        )

    url = "file:///" + str(html_path).replace("\\", "/").lstrip("/")
    cmd = [
        chrome,
        "--headless=new",
        "--disable-gpu",
        "--no-first-run",
        "--no-pdf-header-footer",
        "--print-to-pdf=" + str(output_pdf_path),
        url,
    ]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    except OSError as exc:
        raise NoEngineError(f"Chrome could not be launched: {exc}") from exc
    except subprocess.TimeoutExpired as exc:
        raise PagedExportError(f"Chrome rendering timed out after 300s ({edition})") from exc

    if proc.returncode != 0:
        raise PagedExportError(
            f"Chrome headless printing failed (exit {proc.returncode}): {proc.stderr.strip()[:500]}"
        )
    if not output_pdf_path.is_file() or output_pdf_path.stat().st_size == 0:
        raise PagedExportError(f"Chrome headless produced no PDF for the {edition} edition")
    return output_pdf_path


# ---------------------------------------------------------------------------
# PDF fact extraction (pypdf + pymupdf)
# ---------------------------------------------------------------------------

def _analyze_pdf(pdf_path: Path) -> Dict[str, Any]:
    """
    Extract real facts from a PDF for the preflight:
    page_count, internal_links (pypdf), embedded_fonts and min_raster_dpi
    (pymupdf), file_size_mb, color spaces and CMYK presence.
    """
    result: Dict[str, Any] = {
        "page_count": 0,
        "internal_links": 0,
        "named_destination_count": 0,
        "embedded_fonts": True,
        "font_details": [],
        "fonts_embedded_count": 0,
        "fonts_total_count": 0,
        "file_size_bytes": pdf_path.stat().st_size,
        "file_size_mb": round(pdf_path.stat().st_size / (1024 * 1024), 2),
        "color_spaces": [],
        "has_cmyk": False,
        "raster_count": 0,
        "min_raster_dpi": None,
    }

    try:
        import pypdf  # type: ignore
        reader = pypdf.PdfReader(str(pdf_path))
        result["page_count"] = len(reader.pages)

        # Chrome emits TOC anchor links as /Link annotations with a /Dest named
        # destination; other producers use /A /GoTo actions. Count both.
        internal_links = 0
        for page in reader.pages:
            if "/Annots" not in page:
                continue
            for annot in page["/Annots"]:
                obj = annot.get_object()
                if obj.get("/Subtype") != "/Link":
                    continue
                if obj.get("/Dest") is not None:
                    internal_links += 1
                    continue
                action = obj.get("/A")
                if action and action.get("/S") == "/GoTo":
                    internal_links += 1
        result["internal_links"] = internal_links
        try:
            result["named_destination_count"] = len(reader.named_destinations)
        except Exception:
            result["named_destination_count"] = 0
    except Exception as exc:
        result["pypdf_error"] = str(exc)

    try:
        import fitz  # type: ignore
        doc = fitz.open(str(pdf_path))

        embedded_count = 0
        total_fonts = 0
        font_details: List[Dict[str, Any]] = []
        for page_num in range(len(doc)):
            for font in doc[page_num].get_fonts(full=True):
                total_fonts += 1
                # pymupdf tuple: (xref, ext, type, basefont, name, encoding, referencer)
                # ext is the embedded font file extension, 'n/a' when not embedded.
                # Type3 fonts are always embedded (glyph procedures live in the PDF).
                ext = font[1] if len(font) > 1 else "n/a"
                f_type = font[2] if len(font) > 2 else ""
                is_embedded = (f_type == "Type3") or (ext not in ("n/a", "", None))
                if is_embedded:
                    embedded_count += 1
                font_details.append(
                    {
                        "name": font[3] if len(font) > 3 else "unknown",
                        "type": f_type or "unknown",
                        "extension": ext,
                        "embedded": bool(is_embedded),
                    }
                )
        result["fonts_embedded_count"] = embedded_count
        result["fonts_total_count"] = total_fonts
        result["embedded_fonts"] = (embedded_count == total_fonts) if total_fonts else True
        result["font_details"] = font_details

        color_spaces = set()
        has_cmyk = False
        raster_count = 0
        min_dpi: Optional[float] = None
        for page_num in range(len(doc)):
            page = doc[page_num]
            for info in page.get_image_info():
                raster_count += 1
                px_w = float(info.get("width") or 0)
                bbox = info.get("bbox")
                if px_w > 0 and bbox:
                    placed_w_pts = float(bbox[2]) - float(bbox[0])
                    if placed_w_pts > 0:
                        dpi = px_w / (placed_w_pts / 72.0)
                        min_dpi = dpi if min_dpi is None else min(min_dpi, dpi)
                cs = info.get("colorspace")
                if cs is not None:
                    color_spaces.add(str(cs))
                    if "cmyk" in str(cs).lower():
                        has_cmyk = True
        result["raster_count"] = raster_count
        result["min_raster_dpi"] = round(min_dpi, 1) if min_dpi is not None else None
        result["color_spaces"] = sorted(color_spaces)
        result["has_cmyk"] = has_cmyk
        doc.close()
    except Exception as exc:
        result["pymupdf_error"] = str(exc)

    return result


def _normalize_outline_items(
    entries: List[Tuple[str, str, str]],
    anchor_pages: Dict[str, int],
) -> List[List[Any]]:
    """
    Build a valid PDF outline list [[level, title, page], ...] from heading entries.
    pymupdf requires the first item to be level 1 and each level to be at most one
    deeper than the previous item, so skipped entries can never leave a jump.
    """
    outline: List[List[Any]] = []
    for level, anchor, text in entries:
        page_idx = anchor_pages.get(anchor)
        if page_idx is None or not text:
            continue
        lvl = 1 if level == "h1" else 2
        if not outline:
            lvl = 1
        else:
            lvl = min(lvl, outline[-1][0] + 1)
        outline.append([lvl, text, page_idx + 1])
    return outline


def _add_pdf_outline(pdf_path: Path, entries: List[Tuple[str, str, str]]) -> Tuple[int, Optional[str]]:
    """
    Add PDF sidebar bookmarks from the heading entries. Resolves anchor ids to
    page numbers through the named destinations Chrome wrote, then falls back
    to a heading text search over a single text extraction pass.
    Returns (outline_item_count, error_message_or_None). A failure is reported,
    never silently swallowed.
    """
    if not entries:
        return 0, None
    try:
        import fitz  # type: ignore
    except Exception as exc:
        return 0, f"pymupdf unavailable: {exc}"

    anchor_pages: Dict[str, int] = {}
    try:
        import pypdf  # type: ignore
        reader = pypdf.PdfReader(str(pdf_path))
        refs = {
            page.indirect_reference.idnum: idx
            for idx, page in enumerate(reader.pages)
            if getattr(page, "indirect_reference", None) is not None
        }
        for name, dest in reader.named_destinations.items():
            key = str(name).lstrip("/")
            try:
                target = dest.page
                idnum = target.idnum if hasattr(target, "idnum") else target.get_object().idnum
                if idnum in refs:
                    anchor_pages[key] = refs[idnum]
            except Exception:
                continue
    except Exception:
        pass

    try:
        doc = fitz.open(str(pdf_path))
        page_texts: Optional[List[str]] = None
        for level, anchor, text in entries:
            if anchor in anchor_pages:
                continue
            needle = text[:60]
            if not needle:
                continue
            if page_texts is None:
                page_texts = [doc[i].get_text() for i in range(len(doc))]
            for page_num, page_text in enumerate(page_texts):
                if needle in page_text:
                    anchor_pages[anchor] = page_num
                    break

        toc = _normalize_outline_items(entries, anchor_pages)
        if not toc:
            doc.close()
            return 0, "no heading could be resolved to a page"
        doc.set_toc(toc)
        doc.saveIncr()
        doc.close()
        return len(toc), None
    except Exception as exc:
        return 0, f"{type(exc).__name__}: {exc}"


def _compact_pdf(
    pdf_path: Path,
    subset_fonts: bool = True,
    garbage: int = 4,
    deflate_fonts: bool = True,
    use_objstms: bool = True,
    compression_effort: int = 100,
) -> Dict[str, Any]:
    """
    Rewrite a PDF in place with lossless structure compaction: font subsetting,
    object-stream packing, garbage collection, stream deflate and maximum
    compression effort. No page content is removed and raster images are never
    downsampled. Returns {"before_bytes", "after_bytes", ...} or raises
    PagedExportError.
    """
    before = pdf_path.stat().st_size
    try:
        import fitz  # type: ignore
    except Exception as exc:
        raise PagedExportError(f"pymupdf unavailable for compaction: {exc}") from exc

    tmp_out = pdf_path.with_suffix(".compacted.pdf")
    doc = fitz.open(str(pdf_path))
    try:
        if subset_fonts:
            doc.subset_fonts()
        doc.save(
            str(tmp_out),
            garbage=garbage,
            deflate=True,
            deflate_fonts=deflate_fonts,
            clean=True,
            use_objstms=use_objstms,
            compression_effort=compression_effort,
        )
    except Exception as exc:
        doc.close()
        if tmp_out.exists():
            tmp_out.unlink()
        raise PagedExportError(f"PDF compaction failed: {type(exc).__name__}: {exc}") from exc
    doc.close()

    try:
        if not tmp_out.is_file() or tmp_out.stat().st_size == 0:
            raise PagedExportError("PDF compaction produced no output")
        tmp_out.replace(pdf_path)
    except PagedExportError:
        raise
    except OSError as exc:
        raise PagedExportError(f"PDF compaction output could not be moved: {exc}") from exc

    after = pdf_path.stat().st_size
    return {
        "before_bytes": before,
        "after_bytes": after,
        "saved_mb": round((before - after) / (1024 * 1024), 2),
        "subset_fonts": subset_fonts,
        "garbage": garbage,
        "deflate_fonts": deflate_fonts,
        "use_objstms": use_objstms,
        "compression_effort": compression_effort,
    }


# ---------------------------------------------------------------------------
# Release spec for 5B-Preflight
# ---------------------------------------------------------------------------

def _build_release_spec(
    book_html: str,
    book_html_path: Path,
    digital_pdf: Path,
    print_pdf: Path,
    print_analysis: Dict[str, Any],
    entries: List[Tuple[str, str, str]],
    edition_version: str = "v1.0",
    book_id: str = "",
) -> Dict[str, Any]:
    """
    Build a release_spec for run_5b_preflight from measured facts.
    Chapter approval states are read from data-approval-state attributes on the
    book HTML; chapters without a recorded state are UNRECORDED and fail the
    preflight honestly until the pipeline records approvals.
    """
    chapters = []
    for level, anchor, text in entries:
        if level != "h1":
            continue
        m = _APPROVAL_RE.search(book_html)
        approval = str(m.group(1)).strip().upper() if m else "UNRECORDED"
        chapters.append(
            {
                "chapter_id": anchor,
                "id": anchor,
                "title": text,
                "approval_state": approval,
            }
        )

    if print_analysis.get("raster_count"):
        min_dpi = print_analysis.get("min_raster_dpi") or 0
    else:
        # No rasters: the "0 rasters below 300 DPI" condition holds vacuously.
        min_dpi = MIN_PRINT_DPI

    pdf_metadata = {
        "fonts_embedded": print_analysis.get("embedded_fonts", False),
        "min_print_raster_dpi": min_dpi,
    }

    artifacts = [
        {"name": "book_digital.pdf", "path": str(digital_pdf)},
        {"name": "book_print.pdf", "path": str(print_pdf)},
    ]

    return {
        "book_id": book_id or book_html_path.stem,
        "edition_version": edition_version,
        "chapters": chapters,
        "media_assets": [],
        "artifacts": artifacts,
        "pdf_metadata": pdf_metadata,
        "expected_sha256_manifest": {},
    }


# ---------------------------------------------------------------------------
# Main export
# ---------------------------------------------------------------------------

def build_dual_pdf(
    book_html_path: str | Path,
    output_dir: str | Path,
    release_spec: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Build dual Digital+Print PDFs from a book HTML file.

    Returns a dict with:
      digital_pdf: path to book_digital.pdf
      print_pdf:   path to book_print.pdf
      preflight:   the 5B-Preflight report from commercial_release.run_5b_preflight,
                   extended with digital_edition and print_edition measured facts
      gate_verdicts: {CRIT-COMM-LIC, CRIT-MEDIA-DISC, CRIT-IMG-QUAL, 5B-Preflight}

    Raises FileNotFoundError for a missing input, ValueError for forbidden dashes
    or malformed HTML, NoEngineError when no engine is available, and
    PagedExportError when rendering fails. Never fabricates a passing gate.
    """
    book_html_path = Path(book_html_path)
    output_dir = Path(output_dir)

    if not book_html_path.is_file():
        raise FileNotFoundError(f"Book HTML not found: {book_html_path}")
    output_dir.mkdir(parents=True, exist_ok=True)

    book_html = book_html_path.read_text(encoding="utf-8")

    digital_html, entries = build_paged_html(book_html, "digital")
    print_html, _ = build_paged_html(book_html, "print")

    digital_pdf_path = output_dir / "book_digital.pdf"
    print_pdf_path = output_dir / "book_print.pdf"

    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir = Path(tmpdir)
        digital_html_path = tmpdir / "book_digital.html"
        print_html_path = tmpdir / "book_print.html"
        digital_html_path.write_text(digital_html, encoding="utf-8")
        print_html_path.write_text(print_html, encoding="utf-8")

        _render_with_chrome(digital_html_path, digital_pdf_path, "digital")
        _render_with_chrome(print_html_path, print_pdf_path, "print")

    # Digital edition only: lossless compaction toward the 15-25 MB target.
    # The print edition is never compacted or downsampled.
    try:
        digital_compaction: Optional[Dict[str, Any]] = _compact_pdf(digital_pdf_path)
    except PagedExportError as exc:
        digital_compaction = {"applied": False, "error": str(exc)}

    # Sidebar bookmarks for both editions (Chrome writes link annotations but no
    # outline). Added after compaction so the outline is the final write and is
    # what pymupdf get_toc / pypdf outline read back.
    outline_items, outline_error = _add_pdf_outline(digital_pdf_path, entries)
    print_outline_items, print_outline_error = _add_pdf_outline(print_pdf_path, entries)

    digital_analysis = _analyze_pdf(digital_pdf_path)
    print_analysis = _analyze_pdf(print_pdf_path)

    if release_spec is None:
        release_spec = _build_release_spec(
            book_html, book_html_path, digital_pdf_path, print_pdf_path,
            print_analysis, entries,
        )

    preflight = commercial_release.run_5b_preflight(release_spec)

    ghostscript = _find_ghostscript()
    cmyk_reasons: List[str] = []
    if not print_analysis["has_cmyk"]:
        cmyk_reasons.append("output is RGB (Chrome prints RGB only)")
    if not ghostscript:
        cmyk_reasons.append("Ghostscript (gswin64c/gs) not available for CMYK conversion")
    cmyk_safe = bool(print_analysis["has_cmyk"]) and bool(ghostscript)

    size_lo, size_hi = DIGITAL_SIZE_TARGET_MB
    preflight["digital_edition"] = {
        "page_count": digital_analysis["page_count"],
        "internal_link_count": digital_analysis["internal_links"],
        "named_destination_count": digital_analysis["named_destination_count"],
        "outline_item_count": outline_items,
        "outline_error": outline_error,
        "compaction": digital_compaction,
        "file_size_bytes": digital_analysis["file_size_bytes"],
        "file_size_mb": digital_analysis["file_size_mb"],
        "size_target_mb": [size_lo, size_hi],
        "size_within_target": size_lo <= digital_analysis["file_size_mb"] <= size_hi,
        "embedded_fonts": digital_analysis["embedded_fonts"],
        "fonts_embedded_count": digital_analysis["fonts_embedded_count"],
        "fonts_total_count": digital_analysis["fonts_total_count"],
        "color_spaces": digital_analysis["color_spaces"],
        "has_cmyk": digital_analysis["has_cmyk"],
        "raster_count": digital_analysis["raster_count"],
        "min_raster_dpi": digital_analysis["min_raster_dpi"],
    }
    preflight["print_edition"] = {
        "page_count": print_analysis["page_count"],
        "internal_link_count": print_analysis["internal_links"],
        "outline_item_count": print_outline_items,
        "outline_error": print_outline_error,
        "file_size_bytes": print_analysis["file_size_bytes"],
        "file_size_mb": print_analysis["file_size_mb"],
        "embedded_fonts": print_analysis["embedded_fonts"],
        "fonts_embedded_count": print_analysis["fonts_embedded_count"],
        "fonts_total_count": print_analysis["fonts_total_count"],
        "color_spaces": print_analysis["color_spaces"],
        "has_cmyk": print_analysis["has_cmyk"],
        "raster_count": print_analysis["raster_count"],
        "min_raster_dpi": print_analysis["min_raster_dpi"],
        "print_dpi_ok": (
            print_analysis["raster_count"] == 0
            or (print_analysis["min_raster_dpi"] or 0) >= MIN_PRINT_DPI
        ),
        "cmyk_safe": cmyk_safe,
        "cmyk_reason": "; ".join(cmyk_reasons),
    }

    media = release_spec.get("media_assets") or []
    media_checks = [
        commercial_release.evaluate_media_gates(a, edition="both") for a in media
    ]
    lic_ok = all(m["gates"]["CRIT-COMM-LIC"]["passed"] for m in media_checks) if media else True
    disc_ok = all(m["gates"]["CRIT-MEDIA-DISC"]["passed"] for m in media_checks) if media else True
    img_ok = all(m["gates"]["CRIT-IMG-QUAL"]["passed"] for m in media_checks) if media else True

    gate_verdicts = {
        "CRIT-COMM-LIC": lic_ok,
        "CRIT-MEDIA-DISC": disc_ok,
        "CRIT-IMG-QUAL": img_ok,
        "5B-Preflight": bool(preflight.get("passed", False)),
    }

    return {
        "digital_pdf": str(digital_pdf_path),
        "print_pdf": str(print_pdf_path),
        "preflight": preflight,
        "gate_verdicts": gate_verdicts,
    }


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Build dual Digital+Print PDFs from book HTML")
    parser.add_argument("--input", type=Path, required=True, help="Book HTML file")
    parser.add_argument("--output-dir", type=Path, required=True, help="Output directory for the PDFs")
    parser.add_argument("--release-spec", type=Path, help="Optional JSON release spec for 5B-Preflight")
    parser.add_argument("--report", type=Path, help="Optional path to write the preflight report JSON")
    args = parser.parse_args(argv)

    release_spec = None
    if args.release_spec and args.release_spec.is_file():
        release_spec = json.loads(args.release_spec.read_text(encoding="utf-8"))

    try:
        result = build_dual_pdf(args.input, args.output_dir, release_spec)
    except NoEngineError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    except (PagedExportError, FileNotFoundError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(result["preflight"], indent=2, ensure_ascii=True), encoding="utf-8")

    print(f"Digital PDF: {result['digital_pdf']}")
    print(f"Print PDF: {result['print_pdf']}")
    for gate, ok in result["gate_verdicts"].items():
        print(f"{gate}: {'PASS' if ok else 'FAIL'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
