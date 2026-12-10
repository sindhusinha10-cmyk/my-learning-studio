"""Say, row by row, what keeps an ambiguous Step 1 row ambiguous.

The ambiguous count is a number a reader cannot act on. This script turns it into
a bounded list: for every `AMBIGUOUS_HEADING` row it names the cause, says whether
the book identity and the section path separate it, and says what the leftover
genuinely cannot resolve. It reads `runtime/step1/<subject>/toc.json` and writes a
markdown report beside the subject artifacts. It changes no gate and no artifact.

    "paper new nov/step0/.venv/Scripts/python.exe" tools/explain_ambiguous_rows.py --subject polity

Four causes are separated, and each is decided from the row's own recorded evidence:

  REPEATED_TITLE_AND_PATH   two rows of the same book print the same title under the
                            same path. The book and the path are already tried and
                            they do not separate the pair, so nothing here can.
  HEADING_ON_SEVERAL_SHEETS one title is printed on more than one sheet and the
                            computed sheet matches none of them. The nearest printed
                            sheet is named, but the row still refuses credit.
  TITLE_NOT_READABLE        the title is OCR debris, not a chapter name. No sheet is
                            needed to see that it cannot be a heading.
  SAME_TITLE_ELSEWHERE      the title is printed once, on a sheet the row does not
                            claim. The sighting is evidence, not a locator.
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
NOV = PROJECT / 'paper new nov'
DASHES = (chr(8211), chr(8212))

ASCII_WORD = re.compile(r"^[A-Za-z0-9 ,.;:'()&/\-]+$")


def _read(path):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8-sig'))
    except (OSError, ValueError):
        return None


def _readable(title):
    """True when a title is plain ASCII words, so it could be a chapter name."""
    text = str(title or '').strip()
    return bool(text) and bool(ASCII_WORD.match(text))


def _ascii(text):
    """The report is ASCII only, so a title full of OCR debris is shown as such.

    The characters themselves are the evidence that the title is not readable, and
    a run of them is shortened to three question marks. Nothing is invented: the
    original stays in the TOC row.
    """
    out = []
    for char in str(text or ''):
        if ord(char) < 128:
            out.append(char)
        elif not out or out[-1] != '?':
            out.append('?')
    text = ''.join(out)
    while '????' in text:
        text = text.replace('????', '???')
    return ' '.join(text.split())


def cause(row):
    """One cause word for an ambiguous row, decided from its own evidence."""
    reason = str(row.get('ambiguous_reason') or '')
    evidence = row.get('locator_evidence') or {}
    if reason.startswith('same title and same section path'):
        return 'REPEATED_TITLE_AND_PATH'
    if evidence.get('kind') == 'ambiguous_body_heading':
        return 'HEADING_ON_SEVERAL_SHEETS'
    if evidence.get('kind') == 'heading_seen_elsewhere':
        return 'SAME_TITLE_ELSEWHERE'
    return 'HEADING_ON_SEVERAL_SHEETS'


def explain(row, siblings):
    """(cause, separated_by, residual) for one ambiguous row."""
    kind = cause(row)
    evidence = row.get('locator_evidence') or {}
    raw_title = str(row.get('title') or '')
    if not _readable(raw_title):
        return ('TITLE_NOT_READABLE',
                'nothing: the title cannot be a chapter name',
                'the row is OCR debris; dropping it needs the book re-read, not a rule')
    title = raw_title
    if kind == 'REPEATED_TITLE_AND_PATH':
        twin_sheets = sorted({str(other.get('sheet_start')) for other in siblings
                              if other is not row and str(other.get('title')) == title})
        return ('REPEATED_TITLE_AND_PATH',
                'no: book and path are already equal',
                'the same title at the same path on sheet(s) %s; only the body text '
                'could tell the two apart' % ', '.join(twin_sheets))
    if kind == 'HEADING_ON_SEVERAL_SHEETS':
        sheets = [sheet for sheet in evidence.get('sheets') or [] if isinstance(sheet, int)]
        own = row.get('sheet_start')
        nearest = ''
        if sheets and isinstance(own, int):
            nearest = min(sheets, key=lambda sheet: abs(sheet - own))
        separated = ('partly: the nearest printed sheet is %s and the row claims %s'
                     % (nearest, own)) if nearest else 'no'
        return ('HEADING_ON_SEVERAL_SHEETS', separated,
                'the title is printed on %s; which of them opens the chapter is not in '
                'the data' % ', '.join(str(sheet) for sheet in sheets))
    seen = evidence.get('seen_sheet')
    return ('SAME_TITLE_ELSEWHERE',
            'no: the only sighting is on sheet %s and the row claims %s'
            % (seen, row.get('sheet_start')),
            'a body line can name a heading anywhere, so the sighting cannot move the row')


def main(argv=None):
    parser = argparse.ArgumentParser(description='Explain ambiguous Step 1 rows.')
    parser.add_argument('--subject', required=True)
    args = parser.parse_args(argv)

    root = NOV / 'runtime' / 'step1' / args.subject
    toc = _read(root / 'toc.json') or {}
    rows = [row for row in toc.get('toc') or [] if isinstance(row, dict)]
    books = {str(book.get('book_id')): book for book in toc.get('books') or []
             if isinstance(book, dict)}
    ambiguous = [row for row in rows if row.get('status') == 'AMBIGUOUS_HEADING']
    unconfirmed = [row for row in rows if row.get('status') == 'UNCONFIRMED_LOCATOR']

    by_book = {}
    for row in rows:
        by_book.setdefault(str(row.get('book_id') or ''), []).append(row)

    entries = []
    counts = {}
    for row in ambiguous:
        kind, separated, residual = explain(row, by_book.get(str(row.get('book_id') or ''), []))
        counts[kind] = counts.get(kind, 0) + 1
        book = books.get(str(row.get('book_id') or ''), {})
        entries.append(dict(book_id=row.get('book_id'), book=_ascii(book.get('title')),
                            title=_ascii(row.get('title'))[:160],
                            section_path=_ascii(row.get('section_path'))[:200],
                            sheet=row.get('sheet_start'), cause=kind,
                            separated_by=separated, residual=residual,
                            ledger_pages=book.get('pages_total') or 0))

    lines = ['# Ambiguous Step 1 rows explained: %s' % args.subject, '',
             'Rows with status `AMBIGUOUS_HEADING` refuse coverage credit. This report says, '
             'for every one of them, what keeps it ambiguous and what the leftover genuinely '
             'cannot resolve. It changes no artifact.',
             '',
             'rows: %d' % len(rows),
             'ambiguous rows: %d' % len(ambiguous),
             'unconfirmed-locator rows: %d' % len(unconfirmed),
             '']
    lines.append('## By cause')
    lines.append('')
    lines.append('| Cause | Rows |')
    lines.append('| --- | --- |')
    for kind in sorted(counts):
        lines.append('| %s | %d |' % (kind, counts[kind]))
    lines.append('')
    lines.append('## By book')
    lines.append('')
    lines.append('| Book | Ambiguous rows of its %d | Ledger pages |' % 0)
    lines[-1] = '| Book | Ambiguous rows | Ledger pages |'
    lines.append('| --- | --- | --- |')
    per_book = {}
    for entry in entries:
        key = (entry['book_id'], entry['book'])
        per_book[key] = per_book.get(key, 0) + 1
    for (book_id, book), count in sorted(per_book.items(), key=lambda item: -item[1]):
        lines.append('| %s | %d | %s |' % ((book or book_id)[:70], count,
                                           books.get(book_id, {}).get('pages_total') or 0))
    lines.append('')
    lines.append('## Every ambiguous row')
    lines.append('')
    lines.append('| Book | Title | Sheet | Cause | Separated by | Residual |')
    lines.append('| --- | --- | --- | --- | --- | --- |')
    for entry in entries:
        lines.append('| %s | %s | %s | %s | %s | %s |' % (
            (entry['book'] or entry['book_id'])[:40], entry['title'], entry['sheet'],
            entry['cause'], entry['separated_by'], entry['residual']))
    lines.append('')
    text = '\n'.join(lines)
    for dash in DASHES:
        text = text.replace(dash, '-')
    target = root / 'ambiguous_rows.md'
    target.write_text(text, encoding='utf-8')
    payload = dict(subject=args.subject, rows=len(rows), ambiguous=len(ambiguous),
                   unconfirmed=len(unconfirmed), by_cause=counts, entries=entries,
                   written=str(target))
    print(json.dumps(payload, indent=2)[:4000])
    return 0


if __name__ == '__main__':
    sys.exit(main())
