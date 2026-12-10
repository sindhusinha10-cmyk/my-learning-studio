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
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "step0"))
from worker import atomic_json


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")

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
    """Render approved visual options as inline SVGs or verified images with sr-only text twins."""
    if not decision:
        return ""
    options = decision.get("selected_options") or []
    if not options:
        return ""
    figures = []
    for opt in options:
        raw_src = str(opt.get("src") or "").strip()
        caption = html.escape(str(opt.get("caption") or ""))
        kind = html.escape(str(opt.get("kind") or "visual"))
        title = html.escape(str(opt.get("title") or "Visual"))
        twin = html.escape(str(opt.get("text_twin") or opt.get("caption") or opt.get("title") or "Visual description"))
        if raw_src and not raw_src.startswith(("http://", "https://", "data:")):
            asset_path = Path(raw_src) if Path(raw_src).is_absolute() else (HERE.parent / raw_src)
            if not asset_path.is_file():
                continue
            if asset_path.suffix.lower() == ".svg":
                svg_markup = asset_path.read_text(encoding="utf-8", errors="replace").strip()
                figures.append(
                    f'<figure class="visual-approved" data-kind="{kind}">'
                    f'{svg_markup}'
                    f'<span class="sr-only">{twin}</span>'
                    f'<figcaption>{caption}</figcaption></figure>'
                )
                continue
        src = html.escape(raw_src)
        figures.append(
            f'<figure class="visual-approved" data-kind="{kind}">'
            f'<img src="{src}" alt="{title}" loading="lazy"/>'
            f'<span class="sr-only">{twin}</span>'
            f'<figcaption>{caption}</figcaption></figure>'
        )
    mode = decision.get("mode", "pick")
    note = f"Approved visual{'s' if len(options) != 1 else ''} ({mode}, {len(options)} option(s)): "
    note += ", ".join(html.escape(str(o.get("title") or "")) for o in options)
    return f'<div class="visual-decisions" aria-label="{html.escape(note)}">{"".join(figures)}</div>'


def _is_sample_or_test_chapter(name: str) -> bool:
    low = name.lower()
    return low == "sample_chapter.html" or low.startswith("test-")


def _validate_deterministic(input_dir: Path, output_path: Path, book_title: str, include_samples: bool) -> dict:
    """Run deterministic validation checks on the assembled book."""
    checks = []
    ok = True

    # Check 1: Input directory exists
    if not input_dir.is_dir():
        ok = False
        checks.append({'check': 'input_dir_exists', 'ok': False, 'detail': f'Input directory not found: {input_dir}'})
    else:
        checks.append({'check': 'input_dir_exists', 'ok': True, 'detail': f'Input directory exists: {input_dir}'})

    # Check 2: Chapter HTML files exist
    all_files = [p for p in sorted(input_dir.glob("*.html")) if not p.name.endswith(".exam_companion.html")]
    real_files = [p for p in all_files if not (p.name.lower() == "sample_chapter.html" or p.name.lower().startswith("test-"))]
    files = real_files if real_files else all_files
    if not files:
        ok = False
        checks.append({'check': 'chapters_exist', 'ok': False, 'detail': f'No chapter HTML files in {input_dir}'})
    else:
        checks.append({'check': 'chapters_exist', 'ok': True, 'detail': f'Found {len(files)} chapter(s)'})

    # Check 3: Output file exists
    if not output_path.is_file():
        ok = False
        checks.append({'check': 'output_exists', 'ok': False, 'detail': f'Output file not found: {output_path}'})
    else:
        checks.append({'check': 'output_exists', 'ok': True, 'detail': f'Output file exists: {output_path} (size: {output_path.stat().st_size} bytes)'})

    # Check 4: Output HTML structure
    if output_path.is_file():
        page = output_path.read_text(encoding="utf-8", errors="replace")
        # Check for DOCTYPE
        if not page.lstrip().startswith("<!DOCTYPE html>"):
            ok = False
            checks.append({'check': 'html_doctype', 'ok': False, 'detail': 'Missing DOCTYPE declaration'})
        else:
            checks.append({'check': 'html_doctype', 'ok': True, 'detail': 'Valid DOCTYPE present'})
        
        # Check for title
        import re
        title_match = re.search(r"<title[^>]*>([\s\S]*?)</title>", page, re.IGNORECASE)
        if not title_match or not title_match.group(1).strip():
            ok = False
            checks.append({'check': 'html_title', 'ok': False, 'detail': 'Missing <title> tag'})
        else:
            checks.append({'check': 'html_title', 'ok': True, 'detail': f'Title: {html.unescape(title_match.group(1)).strip()}'})
        
        # Check for body
        body_match = re.search(r"<body[^>]*>([\s\S]*?)</body>", page, re.IGNORECASE)
        if not body_match:
            ok = False
            checks.append({'check': 'html_body', 'ok': False, 'detail': 'Missing <body> tag'})
        else:
            checks.append({'check': 'html_body', 'ok': True, 'detail': 'Body tag present'})
        
        # Check for TOC
        toc_match = re.search(r'<nav class="book-toc"', page)
        if not toc_match:
            ok = False
            checks.append({'check': 'toc_present', 'ok': False, 'detail': 'Missing table of contents'})
        else:
            checks.append({'check': 'toc_present', 'ok': True, 'detail': 'Table of contents present'})
        
        # Check for chapter sections
        section_count = page.count('class="chapter"')
        if section_count == 0:
            ok = False
            checks.append({'check': 'chapters_in_book', 'ok': False, 'detail': 'No chapter sections found in output'})
        else:
            checks.append({'check': 'chapters_in_book', 'ok': True, 'detail': f'{section_count} chapter sections found'})

        # Check 5: Forbidden dashes
        found = re.findall(r"[\u2014\u2013]", page)
        if found:
            ok = False
            checks.append({'check': 'forbidden_dashes', 'ok': False, 'detail': f'{len(found)} em/en dash(es) found in generated book'})
        else:
            checks.append({'check': 'forbidden_dashes', 'ok': True, 'detail': 'No forbidden em/en dashes (U+2013/U+2014)'})

        # Check 6: SVG validity
        svg_count = page.count('<svg')
        if svg_count > 0:
            # Basic SVG check
            svg_errors = 0
            for match in re.finditer(r'<svg[^>]*>', page):
                tag = match.group(0)
                if 'xmlns=' not in tag:
                    svg_errors += 1
            if svg_errors > 0:
                ok = False
                checks.append({'check': 'svg_validity', 'ok': False, 'detail': f'{svg_errors} SVG element(s) missing xmlns attribute'})
            else:
                checks.append({'check': 'svg_validity', 'ok': True, 'detail': f'{svg_count} SVG element(s) valid'})
        else:
            checks.append({'check': 'svg_validity', 'ok': True, 'detail': 'No SVG elements in output'})

        # Check 7: Broken links (href="#")
        empty_anchors = page.count('href="#"')
        if empty_anchors > 0:
            ok = False
            checks.append({'check': 'broken_links', 'ok': False, 'detail': f'{empty_anchors} empty anchor(s) (href="#") found'})
        else:
            checks.append({'check': 'broken_links', 'ok': True, 'detail': 'No empty anchor links'})

    return {'ok': ok, 'checks': checks, 'checked_at': _utc_now()}


def _run_unit_tests() -> dict:
    """Run Step 4 unit/integration tests."""
    import subprocess
    import sys
    project_root = Path(__file__).resolve().parent.parent
    test_files = [
        'step4/tests/test_assemble.py',
        'step4/tests/test_pdf_proof.py',
    ]
    results = []
    all_ok = True
    for tf in test_files:
        test_path = project_root / tf
        if not test_path.is_file():
            results.append({'file': tf, 'ok': False, 'error': 'test file not found'})
            continue
        try:
            proc = subprocess.run(
                [sys.executable, '-m', 'pytest', tf, '-v', '--tb=short'],
                cwd=project_root,
                capture_output=True,
                text=True,
                timeout=120,
            )
            ok = proc.returncode == 0
            if not ok:
                all_ok = False
            results.append({'file': tf, 'ok': ok, 'stdout': proc.stdout[-2000:], 'stderr': proc.stderr[-1000:]})
        except subprocess.TimeoutExpired:
            all_ok = False
            results.append({'file': tf, 'ok': False, 'error': 'timeout'})
        except Exception as e:
            all_ok = False
            results.append({'file': tf, 'ok': False, 'error': str(e)})
    return {'ok': all_ok, 'tests': results, 'tested_at': _utc_now()}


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
    exam_companions: List[str] = []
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
        comp_path = input_dir / f"{path.stem}.exam_companion.html"
        if comp_path.is_file():
            comp_title, comp_body = _chapter_parts(comp_path)
            comp_anchor = f"{anchor}-exam-companion"
            entries.append((comp_anchor, f"{title}: Exam Companion"))
            exam_companions.append(
                f'<aside class="exam-companion-boundary" id="{comp_anchor}" aria-label="{html.escape(comp_title)}">\n'
                f'{comp_body}\n</aside>'
            )

    header = (
        '<header class="book-header">'
        f'<h1 class="book-title">{html.escape(book_title)}</h1>'
        f'<p class="book-meta">{len(files)} chapter(s)</p>'
        "</header>"
    )
    companion_block = (
        '\n<section class="exam-companion-module" id="exam-companions" aria-label="End-of-Module Exam Companions">\n'
        '<h2>End-of-Module Exam Companion</h2>\n'
        + "\n".join(exam_companions)
        + "\n</section>"
    ) if exam_companions else ""
    content = header + "\n".join(sections) + companion_block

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


def _run_validation(input_dir: Path | str = DEFAULT_INPUT,
                    output_path: Path | str = DEFAULT_OUTPUT,
                    book_title: str = "MPPSC Book",
                    include_samples: bool = False) -> dict:
    """Run deterministic validation and return report."""
    report = _validate_deterministic(Path(input_dir), Path(output_path), book_title, include_samples)
    report['schema_version'] = 'step4.validation.v1'
    # Persist report
    RUNTIME_STEP4 = Path(__file__).resolve().parent.parent / 'runtime' / 'step4'
    RUNTIME_STEP4.mkdir(parents=True, exist_ok=True)
    atomic_json(RUNTIME_STEP4 / 'latest_step4_validation.json', report)
    return report


def _run_testing(input_dir: Path | str = DEFAULT_INPUT,
                 output_path: Path | str = DEFAULT_OUTPUT,
                 book_title: str = "MPPSC Book",
                 include_samples: bool = False) -> dict:
    """Run Step 4 tests and return report."""
    report = _run_unit_tests()
    report['schema_version'] = 'step4.testing.v1'
    RUNTIME_STEP4 = Path(__file__).resolve().parent.parent / 'runtime' / 'step4'
    RUNTIME_STEP4.mkdir(parents=True, exist_ok=True)
    atomic_json(RUNTIME_STEP4 / 'latest_step4_testing.json', report)
    return report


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
