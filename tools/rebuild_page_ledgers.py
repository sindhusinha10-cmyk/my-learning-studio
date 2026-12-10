"""Rebuild a page ledger from the PDF when the Step 0 ledger holds no pages.

32 of the 41 polity books carry a `pages.json` that is an empty list, and one
carries none at all. The Step 0 ledger files under `runtime/step0/runs/` are gone,
so the page count, the printed labels and the per-page char counts cannot be
recovered from them. The PDF that a book was extracted from is still on this host,
so this script reads it with pypdf and writes a new ledger beside the Step 1
artifacts, never over the Step 0 evidence:

    paper new nov/runtime/step1/<subject>/rebuilt_ledgers/<book_id>.pages.json

What the rebuilt ledger holds, and what it does not:

  page_count    real: the PDF page count.
  pages[n]      page number, printed label when the page prints one as a bare
                number line, native char count, and a route word.
  no OCR text   none is stored. The page text that Step 1 reads comes from
                `book.md`, exactly as before.

A page whose PDF text layer is empty is recorded as route EMPTY, not as a page
with no content. Nothing here guesses a page number or an OCR result.

    "paper new nov/step0/.venv/Scripts/python.exe" tools/rebuild_page_ledgers.py --subject polity
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
NOV = PROJECT / 'paper new nov'

LABEL_RE = re.compile(r'^[\[\(]?([0-9]{1,4})[\]\)]?$')
DASHES = (chr(8211), chr(8212))


def _read_json(path):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8-sig'))
    except (OSError, ValueError):
        return None


def _pdf_path(book_id):
    """The source PDF recorded in the Step 0 catalog, or None."""
    catalog = _read_json(NOV / 'runtime' / 'step0' / 'catalog.json') or {}
    books = list(catalog.values()) if isinstance(catalog, dict) else catalog
    for book in books:
        if not isinstance(book, dict) or book.get('id') != book_id:
            continue
        for key in ('path', 'pdf_path'):
            candidate = book.get(key)
            if candidate and Path(candidate).is_file():
                return Path(candidate)
    return None


def _printed_label(lines):
    """A bare page number printed at the top or the foot of one page.

    The rule is deliberately narrow: only a line that is nothing but digits, with
    an optional bracket pair, and only at the first or the last two lines of the
    page. A number inside prose is never a page label.
    """
    for line in list(lines[:2]) + list(lines[-2:]):
        text = ' '.join(str(line or '').split())
        match = LABEL_RE.match(text)
        if match:
            return str(int(match.group(1)))
    return None


def rebuild(pdf_path):
    """A ledger dict for one PDF, built from its own pages."""
    from pypdf import PdfReader

    reader = PdfReader(str(pdf_path))
    pages = []
    for index, page in enumerate(reader.pages, 1):
        try:
            text = page.extract_text() or ''
        except Exception:  # a broken page is recorded, never skipped
            text = ''
        lines = text.splitlines()
        chars = len(''.join(text.split()))
        if not text.strip():
            route = 'EMPTY'
        elif chars >= 20:
            route = 'NATIVE'
        else:
            route = 'THIN'
        pages.append(dict(page=index, printed_label=_printed_label(lines),
                          native_chars=chars, route=route, flags=[]))
    digest = hashlib.sha256(pdf_path.read_bytes()).hexdigest()
    return dict(schema='step0.pages.rebuilt.v1', source_sha256=digest,
                page_count=len(pages), pages=pages,
                ledger_source='REBUILT_PYPDF',
                rebuilt_from=str(pdf_path.relative_to(PROJECT))
                if pdf_path.is_relative_to(PROJECT) else str(pdf_path),
                method='pypdf page extract_text, page count and printed labels only',
                note=('Rebuilt by freebuff on 2026-12-09 because the Step 0 page ledger '
                      'for this book holds no pages. No OCR text and no image path is '
                      'stored; page text comes from book.md.'))


def main(argv=None):
    parser = argparse.ArgumentParser(description='Rebuild empty page ledgers from PDFs.')
    parser.add_argument('--subject', required=True)
    parser.add_argument('--limit', type=int, default=0, help='stop after this many books')
    args = parser.parse_args(argv)

    root = NOV / 'runtime' / 'step1' / args.subject
    toc = _read_json(root / 'toc.json') or {}
    books = [book for book in toc.get('books') or [] if isinstance(book, dict)]
    target = root / 'rebuilt_ledgers'
    target.mkdir(parents=True, exist_ok=True)

    rows = []
    done = 0
    for book in books:
        book_id = str(book.get('book_id') or '')
        if not book_id:
            continue
        existing = target / ('%s.pages.json' % book_id)
        if existing.is_file():
            rows.append(dict(book_id=book_id, state='ALREADY_REBUILT'))
            continue
        pdf = _pdf_path(book_id)
        if pdf is None:
            rows.append(dict(book_id=book_id, state='NO_PDF'))
            continue
        if args.limit and done >= args.limit:
            rows.append(dict(book_id=book_id, state='SKIPPED_LIMIT'))
            continue
        try:
            ledger = rebuild(pdf)
        except Exception as error:
            rows.append(dict(book_id=book_id, state='FAILED', detail=str(error)[:200]))
            continue
        done += 1
        text = json.dumps(ledger, indent=2, ensure_ascii=False)
        for dash in DASHES:
            text = text.replace(dash, '-')
        existing.write_text(text + '\n', encoding='utf-8')
        labelled = sum(1 for page in ledger['pages'] if page.get('printed_label'))
        rows.append(dict(book_id=book_id, state='REBUILT', pages=ledger['page_count'],
                         labelled=labelled,
                         empty=sum(1 for page in ledger['pages'] if page['route'] == 'EMPTY'),
                         pdf=ledger['rebuilt_from']))

    print(json.dumps(dict(subject=args.subject, rebuilt=done, books=len(rows), rows=rows),
                     indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
