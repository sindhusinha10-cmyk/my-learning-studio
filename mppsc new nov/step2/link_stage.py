"""Step 2a: deterministic link of Step 1 rows to the source locator they name.

The Owner split Step 2 in two parts (change log A-002). This module is part 2a
only. It takes the Step 1 artifacts exactly as accepted and attaches every table
of contents row to the source locator that Step 1 already recorded: book id, book
title and PDF sheet range.

It writes no prose, no claim, no placement and no story. The output is a link
record that can be checked mechanically. Step 2b, detail and story, stays out of
this module.

Acceptance is the gate. While the Step 1 TOC is not accepted, this module refuses
to run, so Step 2 stays held for the Owner.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path

SCHEMA = 'step2.link.v1'
LINK_FILE = 'link.json'
ACCEPTED_STATUSES = ('ACCEPTED_M4', 'ACCEPTED')
NOTE = ('Step 2a only. Each row names the source locator Step 1 already recorded. '
        'No prose, claim, placement or story is written here.')


class LinkGateError(Exception):
    """Step 1 is not accepted, so Step 2a must not run."""


def canonical_slug(subject):
    return re.sub(r'[^a-z0-9]+', '-', str(subject or '').strip().lower()).strip('-')


def step1_root(project, subject):
    return Path(project) / 'runtime' / 'step1' / canonical_slug(subject)


def link_path(project, subject):
    return Path(project) / 'runtime' / 'step2' / canonical_slug(subject) / LINK_FILE


def _read_json(path):
    with Path(path).open('r', encoding='utf-8-sig') as handle:
        return json.load(handle)


def _sha256_file(path):
    path = Path(path)
    if not path.exists():
        return ''
    digest = hashlib.sha256()
    with path.open('rb') as handle:
        for chunk in iter(lambda: handle.read(65536), b''):
            digest.update(chunk)
    return digest.hexdigest()


def _atomic_json(path, payload):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    handle = tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=str(path.parent),
                                         prefix=path.name + '.', suffix='.tmp', delete=False)
    try:
        with handle:
            json.dump(payload, handle, indent=2, ensure_ascii=False)
            handle.write('\n')
        os.replace(handle.name, path)
    except BaseException:
        try:
            os.unlink(handle.name)
        except OSError:
            pass
        raise


def step1_gate(skeleton):
    """(ok, reason). Owner acceptance of the Step 1 TOC is the only thing that opens Step 2."""
    if not isinstance(skeleton, dict) or not skeleton:
        return False, 'Step 1 skeleton is missing for this subject.'
    status = str(skeleton.get('acceptance_status') or '').upper()
    if skeleton.get('is_accepted_toc') is True or status in ACCEPTED_STATUSES:
        return True, ''
    return False, ('Step 1 TOC is not accepted (status %s). Step 2a stays held until the Owner '
                   'accepts the Step 1 TOC.' % (status or 'UNKNOWN'))


def _locators(row):
    """Real locators only. A row with no book id or no sheet pair is not linked."""
    items = [item for item in (row.get('source_map') or []) if isinstance(item, dict)]
    if not items:
        start, end = row.get('sheet_start'), row.get('sheet_end')
        if isinstance(start, int) and isinstance(end, int):
            items = [dict(book_id=row.get('book_id'), sheet_start=start, sheet_end=end)]
    out = []
    for item in items:
        book = str(item.get('book_id') or '')
        start, end = item.get('sheet_start'), item.get('sheet_end')
        if not book or not isinstance(start, int) or not isinstance(end, int):
            continue
        if end < start:
            continue
        out.append(dict(book_id=book, sheet_start=start, sheet_end=end))
    return out


def _book_titles(toc):
    titles = {}
    for book in toc.get('books') or []:
        if not isinstance(book, dict):
            continue
        book_id = str(book.get('book_id') or '')
        if book_id:
            titles[book_id] = str(book.get('title') or book.get('relative_path') or book_id)
    return titles


def _unit_index(coverage):
    """row id -> the coverage unit ids that point at it."""
    index = {}
    for row in (coverage or {}).get('rows') or []:
        if not isinstance(row, dict):
            continue
        row_id = str(row.get('matched_row_id') or '')
        if not row_id:
            continue
        index.setdefault(row_id, []).append(str(row.get('unit_id') or ''))
    return index


def build_link(project, subject):
    """Build the Step 2a link record for one subject. Writes nothing."""
    root = step1_root(project, subject)
    toc_file = root / 'toc.json'
    skeleton_file = root / 'skeleton.json'
    coverage_file = root / 'coverage.json'
    if not toc_file.exists() or not skeleton_file.exists():
        raise LinkGateError('Step 1 artifacts are missing under %s.' % root)
    toc = _read_json(toc_file) or {}
    skeleton = _read_json(skeleton_file) or {}
    ok, reason = step1_gate(skeleton)
    if not ok:
        raise LinkGateError(reason)
    coverage = _read_json(coverage_file) if coverage_file.exists() else {}
    titles = _book_titles(toc)
    units = _unit_index(coverage)

    rows = []
    for row in toc.get('toc') or []:
        if not isinstance(row, dict):
            continue
        row_id = str(row.get('id') or '')
        if not row_id:
            continue
        locators = _locators(row)
        first = locators[0] if locators else {}
        book_id = str(first.get('book_id') or '')
        rows.append(dict(
            row_id=row_id,
            title=str(row.get('title') or ''),
            book_id=book_id,
            book_title=titles.get(book_id, book_id),
            sheet_start=first.get('sheet_start'),
            sheet_end=first.get('sheet_end'),
            locators=locators,
            unit_ids=units.get(row_id, []),
            status='LINKED' if locators else 'UNLINKED',
        ))

    linked = [row for row in rows if row['status'] == 'LINKED']
    return dict(
        schema=SCHEMA,
        subject=canonical_slug(subject),
        step1=dict(
            toc_sha256=_sha256_file(toc_file),
            skeleton_sha256=_sha256_file(skeleton_file),
            coverage_sha256=_sha256_file(coverage_file),
            acceptance_status=str(skeleton.get('acceptance_status') or ''),
        ),
        rows=rows,
        totals=dict(
            rows=len(rows),
            linked=len(linked),
            unlinked=len(rows) - len(linked),
            books=len({row['book_id'] for row in linked}),
            covered_units=sum(len(row['unit_ids']) for row in linked),
        ),
        note=NOTE,
    )


def write_link(project, subject, payload=None):
    payload = payload if isinstance(payload, dict) else build_link(project, subject)
    path = link_path(project, subject)
    _atomic_json(path, payload)
    return path


def run(project, subject):
    payload = build_link(project, subject)
    path = write_link(project, subject, payload)
    return dict(path=str(path), totals=payload['totals'])


def main(argv=None):
    parser = argparse.ArgumentParser(description='Step 2a deterministic link of Step 1 rows.')
    parser.add_argument('--project', default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument('--subject', required=True)
    args = parser.parse_args(argv)
    try:
        result = run(args.project, args.subject)
    except LinkGateError as error:
        print('HELD: %s' % error)
        return 2
    totals = result['totals']
    print('wrote %s' % result['path'])
    print('rows %d, linked %d, unlinked %d, books %d, covered units %d'
          % (totals['rows'], totals['linked'], totals['unlinked'], totals['books'],
             totals['covered_units']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
