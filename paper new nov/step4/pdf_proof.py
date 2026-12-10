"""
Step 4 PDF proof builder: render runtime/step4/book.html to a PDF proof.

Reads  runtime/step4/book.html   (or --input, produced by assemble.py)
Writes runtime/step4/book_proof.pdf (or --output)
Also writes the intermediate proof HTML runtime/step4/book_proof.html, which
holds the generated table of contents and index placeholder. It is a build
intermediate only, not a deliverable.

Engine: WeasyPrint (optional dependency). If WeasyPrint cannot be imported or its
native libraries cannot load, the builder falls back to headless Microsoft Edge
(`msedge --headless --print-to-pdf`) so the proof PDF generates cleanly on
Windows. A fake or placeholder PDF is never produced.

Usage:
    python pdf_proof.py
    python pdf_proof.py --input FILE --output FILE
"""

from __future__ import annotations

import argparse
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import List, Tuple

HERE = Path(__file__).resolve().parent
DEFAULT_INPUT = HERE.parent / "runtime" / "step4" / "book.html"
DEFAULT_OUTPUT = HERE.parent / "runtime" / "step4" / "book_proof.pdf"
DEFAULT_INTERMEDIATE = HERE.parent / "runtime" / "step4" / "book_proof.html"

INSTALL_HINT = (
    "WeasyPrint is not installed. Install it with: pip install weasyprint "
    "(it also needs the native Pango/Cairo libraries on Windows; see "
    "https://doc.courtbouillon.org/weasyprint/stable/first_steps.html)"
)

# Forbidden punctuation (AGENTS.md section 2): em dash and en dash.
DASHES = re.compile("[\u2014\u2013]")

_HEADING_RE = re.compile(r"<(h[12])(\s[^>]*)?>([\s\S]*?)</\1>", re.IGNORECASE)
_ID_RE = re.compile(r"""\sid\s*=\s*["']([^"']+)["']""", re.IGNORECASE)
_BODY_OPEN_RE = re.compile(r"<body[^>]*>", re.IGNORECASE)
_BODY_CLOSE_RE = re.compile(r"</body\s*>", re.IGNORECASE)
_TITLE_RE = re.compile(r"<title[^>]*>([\s\S]*?)</title>", re.IGNORECASE)
_TAG_RE = re.compile(r"<[^>]+>")

PROOF_CSS = """
.proof-toc { page-break-after: always; }
.proof-toc h2, .proof-index h2 { font-size: 1.6em; margin-bottom: 0.6em; }
.proof-toc ol { list-style: none; padding-left: 0; }
.proof-toc li { margin: 0.2em 0; }
.proof-toc li.toc-h2 { padding-left: 1.5em; font-size: 0.95em; }
.proof-toc a { color: inherit; text-decoration: none; }
.proof-index { page-break-before: always; }
.proof-index .index-placeholder { color: #444444; font-style: italic; }
"""


class PdfEngineUnavailable(RuntimeError):
    """Raised when WeasyPrint is not importable. No PDF is produced."""


def _clean(raw: str) -> str:
    return html.unescape(_TAG_RE.sub("", raw)).strip()


def _slug(text: str, index: int) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return f"proof-{index:03d}-{slug[:60] or 'heading'}"


def _add_heading_ids(page: str) -> Tuple[str, List[Tuple[str, str, str]]]:
    """Ensure every h1/h2 has an id; return the page and (level, id, text) entries."""
    entries: List[Tuple[str, str, str]] = []
    counter = [0]

    def repl(match: "re.Match[str]") -> str:
        tag, attrs, inner = match.group(1), match.group(2) or "", match.group(3)
        counter[0] += 1
        id_match = _ID_RE.search(attrs)
        if id_match:
            anchor = id_match.group(1)
        else:
            anchor = _slug(_clean(inner), counter[0])
            attrs = f' id="{anchor}"' + attrs
        entries.append((tag.lower(), anchor, _clean(inner)))
        return f"<{tag}{attrs}>{inner}</{tag}>"

    return _HEADING_RE.sub(repl, page), entries


def _toc(entries: List[Tuple[str, str, str]]) -> str:
    items = []
    for level, anchor, text in entries:
        css = "toc-h1" if level == "h1" else "toc-h2"
        items.append(
            f'<li class="{css}"><a href="#{html.escape(anchor)}">'
            f"{html.escape(text)}</a></li>"
        )
    body = "".join(items) if items else "<li>No headings found.</li>"
    return (
        '<nav class="proof-toc" aria-label="Contents">'
        "<h2>Contents</h2><ol>" + body + "</ol></nav>"
    )


def _index_placeholder() -> str:
    return (
        '<section class="proof-index" id="proof-index" aria-labelledby="proof-index-title">'
        '<h2 id="proof-index-title">Index</h2>'
        '<p class="index-placeholder">Index entries are not generated yet in this '
        "proof. This section marks where the index will appear.</p></section>"
    )


def build_proof_html(book_html: str) -> str:
    """Return proof HTML: book HTML plus generated TOC, index placeholder, and proof CSS."""
    page, entries = _add_heading_ids(book_html)

    body_open = _BODY_OPEN_RE.search(page)
    body_close = _BODY_CLOSE_RE.search(page)
    if not body_open or not body_close:
        raise ValueError("input is not an HTML document with a <body> element")

    before = page[: body_open.end()]
    inner = page[body_open.end(): body_close.start()]
    after = page[body_close.start():]

    proof = before + "\n" + _toc(entries) + "\n" + inner + "\n" + _index_placeholder() + "\n" + after
    style = f"<style>{PROOF_CSS}</style>"
    if "</head>" in proof:
        proof = proof.replace("</head>", style + "\n</head>", 1)
    else:
        proof = style + proof

    found = DASHES.findall(proof)
    if found:
        raise ValueError(f"{len(found)} em/en dash(es) in proof HTML; fix the source text")
    return proof


def _load_engine():
    try:
        import weasyprint  # noqa: F401  (import check)
        from weasyprint import HTML
    except Exception as exc:  # ImportError or native library load failure
        raise PdfEngineUnavailable(f"{INSTALL_HINT} (import error: {exc})") from exc
    return HTML


def _render_with_edge(proof_html_path: Path, output_pdf_path: Path) -> Path:
    """Fallback PDF renderer: headless Microsoft Edge --print-to-pdf (Windows)."""
    edge = (
        shutil.which("msedge")
        or r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
        or r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"
    )
    if not edge or not Path(edge).is_file():
        raise PdfEngineUnavailable(
            "weasyprint is unavailable and Microsoft Edge (msedge.exe) was not found on this machine"
        )
    url = "file:///" + str(proof_html_path).replace("\\", "/").lstrip("/")
    cmd = [
        edge,
        "--headless=new",
        "--disable-gpu",
        "--no-first-run",
        "--print-to-pdf=" + str(output_pdf_path),
        url,
    ]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    except OSError as exc:
        raise PdfEngineUnavailable(f"weasyprint is unavailable and Edge could not be launched: {exc}") from exc
    if proc.returncode != 0:
        raise PdfEngineUnavailable(
            "weasyprint is unavailable and Edge headless printing failed "
            f"(exit {proc.returncode}): {proc.stderr.strip()[:500]}"
        )
    if not output_pdf_path.is_file() or output_pdf_path.stat().st_size == 0:
        raise PdfEngineUnavailable("weasyprint is unavailable and Edge headless produced no PDF")
    return output_pdf_path


def build_proof_pdf(book_html_path: Path | str = DEFAULT_INPUT,
                    output_pdf_path: Path | str = DEFAULT_OUTPUT,
                    intermediate_html_path: Path | str = DEFAULT_INTERMEDIATE) -> Path:
    """Render book HTML to a proof PDF with WeasyPrint.

    Falls back to headless Microsoft Edge (`msedge --headless --print-to-pdf`)
    when WeasyPrint cannot be imported or its native libraries cannot load, so
    the proof PDF generates cleanly on Windows without a fake or placeholder PDF.

    Raises FileNotFoundError if the input is missing, PdfEngineUnavailable if
    neither engine can render, and ValueError on dash or structure errors.
    """
    book_html_path = Path(book_html_path)
    output_pdf_path = Path(output_pdf_path)
    intermediate_html_path = Path(intermediate_html_path)

    if not book_html_path.is_file():
        raise FileNotFoundError(f"book HTML not found: {book_html_path}")

    proof = build_proof_html(book_html_path.read_text(encoding="utf-8"))
    intermediate_html_path.parent.mkdir(parents=True, exist_ok=True)
    intermediate_html_path.write_text(proof, encoding="utf-8")

    output_pdf_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        HTML = _load_engine()
        HTML(filename=str(intermediate_html_path), base_url=str(intermediate_html_path.parent)).write_pdf(
            str(output_pdf_path)
        )
    except PdfEngineUnavailable:
        _render_with_edge(intermediate_html_path, output_pdf_path)
    return output_pdf_path


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args(argv)
    try:
        out = build_proof_pdf(args.input, args.output)
    except PdfEngineUnavailable as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    except (FileNotFoundError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
