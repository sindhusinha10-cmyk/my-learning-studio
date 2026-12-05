"""
Step 4 assembler: combine Step 3 chapter HTML files into one static book.

Reads  runtime/step3/chapters/*.html  (or --input-dir)
Writes runtime/step4/book.html          (or --output)

The result is a single self-contained HTML file: CSS is inlined from
templates/print.css, and a table of contents uses plain anchor links, so the
book reads completely with JavaScript disabled and prints cleanly.

Usage:
    python assemble.py
    python assemble.py --input-dir DIR --output FILE
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path
from typing import List, Tuple

HERE = Path(__file__).resolve().parent
TEMPLATE_DIR = HERE / "templates"
DEFAULT_INPUT = HERE.parent / "runtime" / "step3" / "chapters"
DEFAULT_OUTPUT = HERE.parent / "runtime" / "step4" / "book.html"
VISUAL_DECISIONS_PATH = HERE.parent / "runtime" / "step4" / "visual_decisions.json"

# Forbidden punctuation (AGENTS.md section 2): em dash and en dash.
DASHES = re.compile("[\u2014\u2013]")

_BODY_RE = re.compile(r"<body[^>]*>([\s\S]*?)</body>", re.IGNORECASE)
_TITLE_RE = re.compile(r"<title[^>]*>([\s\S]*?)</title>", re.IGNORECASE)
_H1_RE = re.compile(r"<h1[^>]*>([\s\S]*?)</h1>", re.IGNORECASE)
_STYLE_RE = re.compile(r"<style[\s\S]*?</style>", re.IGNORECASE)
_SCRIPT_RE = re.compile(r"<script[\s\S]*?</script>", re.IGNORECASE)
_TAG_RE = re.compile(r"<[^>]+>")


def _clean_title(raw: str) -> str:
    return html.unescape(_TAG_RE.sub("", raw)).strip()


def _chapter_parts(path: Path) -> Tuple[str, str]:
    """Return (title, body fragment) for one Step 3 chapter file."""
    text = path.read_text(encoding="utf-8")
    body_match = _BODY_RE.search(text)
    body = body_match.group(1) if body_match else text
    # Remove embedded styles and scripts; the book supplies its own CSS and
    # must work with JavaScript disabled.
    body = _SCRIPT_RE.sub("", _STYLE_RE.sub("", body)).strip()

    title_match = _H1_RE.search(body) or _TITLE_RE.search(text)
    title = _clean_title(title_match.group(1)) if title_match else path.stem
    return title, body


def _slug(name: str, index: int) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", name).strip("-").lower()
    return f"ch-{index:02d}-{slug or 'chapter'}"


def _toc(entries: List[Tuple[str, str]]) -> str:
    if not entries:
        return ""
    items = "".join(
        f'<li><a href="#{anchor}">{html.escape(title)}</a></li>'
        for anchor, title in entries
    )
    return (
        '<nav class="book-toc" aria-label="Contents">'
        '<h2>Contents</h2><ol>' + items + '</ol></nav>'
    )


def _load_template(name: str) -> str:
    return (TEMPLATE_DIR / name).read_text(encoding="utf-8")


def _load_visual_decisions() -> dict:
    """Load approved visual decisions from runtime/step4/visual_decisions.json."""
    try:
        data = json.loads(VISUAL_DECISIONS_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def _visual_html(decision: dict) -> str:
    """Render approved visual options as figure elements for a chapter."""
    if not decision:
        return ""
    options = decision.get("selected_options") or []
    if not options:
        return ""
    figures = []
    for opt in options:
        src = html.escape(str(opt.get("src") or ""))
        caption = html.escape(str(opt.get("caption") or ""))
        kind = html.escape(str(opt.get("kind") or "visual"))
        title = html.escape(str(opt.get("title") or "Visual"))
        if kind == "svg":
            figures.append(
                f'<figure class="visual-approved" data-kind="{kind}">'
                f'<img src="{src}" alt="{title}" loading="lazy"/>'
                f'<figcaption>{caption}</figcaption></figure>'
            )
        else:
            figures.append(
                f'<figure class="visual-approved" data-kind="{kind}">'
                f'<img src="{src}" alt="{title}" loading="lazy"/>'
                f'<figcaption>{caption}</figcaption></figure>'
            )
    mode = decision.get("mode", "pick")
    count = decision.get("selected_ids", [])
    note = f"Approved visual{'s' if len(options) != 1 else ''} ({mode}, {len(options)} option(s)): "
    note += ", ".join(html.escape(str(o.get("title") or "")) for o in options)
    return f'<div class="visual-decisions" aria-label="{html.escape(note)}">{"".join(figures)}</div>'


def _is_sample_or_test_chapter(name: str) -> bool:
    low = name.lower()
    return low == "sample_chapter.html" or low.startswith("test-")


def build_book(input_dir: Path | str = DEFAULT_INPUT,
               output_path: Path | str = DEFAULT_OUTPUT,
               book_title: str = "MPPSC Book",
               include_samples: bool = False) -> Path:
    """Assemble all chapter HTML files in input_dir into one book file.

    Approved Step 4 visual decisions (runtime/step4/visual_decisions.json) are
    injected into their matching chapter sections (topic_id == chapter stem).
    Excludes sample_chapter.html and test-*.html when real chapters exist unless
    include_samples is True.

    Raises FileNotFoundError if there are no chapters, and ValueError if the
    generated page still contains an em dash or en dash.
    """
    input_dir = Path(input_dir)
    output_path = Path(output_path)

    visual_decisions = _load_visual_decisions()

    all_files = [
        p for p in sorted(input_dir.glob("*.html"))
        if not p.name.endswith(".exam_companion.html")
    ]
    if not include_samples:
        real_files = [p for p in all_files if not _is_sample_or_test_chapter(p.name)]
        files = real_files if real_files else all_files
    else:
        files = all_files
    if not files:
        raise FileNotFoundError(f"no chapter HTML files in {input_dir}")

    entries: List[Tuple[str, str]] = []
    sections: List[str] = []
    for index, path in enumerate(files, start=1):
        title, body = _chapter_parts(path)
        anchor = _slug(path.stem, index)
        entries.append((anchor, title))
        decision = visual_decisions.get(path.stem)
        visual_block = _visual_html(decision)
        sections.append(
            f'<section class="chapter" id="{anchor}" aria-labelledby="{anchor}-title">\n'
            f'<p class="chapter-source">Source file: {html.escape(path.name)}</p>\n'
            f"{visual_block}\n{body}\n</section>"
        )

    header = (
        '<header class="book-header">'
        f'<h1 class="book-title">{html.escape(book_title)}</h1>'
        f'<p class="book-meta">{len(files)} chapter(s)</p>'
        "</header>"
    )
    content = header + "\n" + "\n".join(sections)

    page = _load_template("layout.html")
    page = (
        page.replace("{{ title }}", html.escape(book_title))
        .replace("{{ css }}", _load_template("print.css"))
        .replace("{{ toc }}", _toc(entries))
        .replace("{{ content }}", content)
    )

    found = DASHES.findall(page)
    if found:
        raise ValueError(f"{len(found)} em/en dash(es) in generated book; fix the source text")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(page, encoding="utf-8")
    return output_path


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("--input-dir", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--title", default="MPPSC Book")
    args = parser.parse_args(argv)
    try:
        out = build_book(args.input_dir, args.output, args.title)
    except (FileNotFoundError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
