"""Re-run Step 1 for one subject from the books already recorded in its TOC.

The live Step 1 build runs inside the Step 0 server against the jobs database.
This script rebuilds the same three artifacts offline, from the book records the
last real build left in `runtime/step1/<subject>/toc.json`, so a repair can be
re-measured without the server and without inventing a book list:

  toc.json       re-extracted with step1/toc_extractor.build_toc
  skeleton.json  rebuilt from that TOC, with the topic spine when one exists
  story.json, coverage.json, coverage.md  rebuilt by step1/story_coverage.run

It never accepts a gate. The rebuilt skeleton keeps the same PENDING_M4_REVIEW
and HELD markers the server writes.

    .venv/Scripts/python.exe tools/run_step1_subject.py --subject polity
"""

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
NOV = PROJECT / 'paper new nov'


def _read(path):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8-sig'))
    except (OSError, ValueError):
        return None


def _first_existing(candidates):
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            return Path(candidate)
    return None


def _ledger_pages(path):
    """Pages in one ledger file, or 0 when it is missing, unreadable or empty.

    A file that exists but holds an empty list is not a ledger. Counting the file
    instead of its pages once hid this: 32 polity books carry a `pages.json` that
    is `[]`, and the earlier report read their presence as evidence.
    """
    payload = _read(path) if path else None
    if isinstance(payload, list):
        return len(payload)
    if isinstance(payload, dict):
        pages = payload.get('pages')
        if isinstance(pages, list) and pages:
            return len(pages)
        try:
            return int(payload.get('page_count') or 0)
        except (TypeError, ValueError):
            return 0
    return 0


def _usable_ledger(candidates):
    """First candidate path that holds at least one page, with its page count."""
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            count = _ledger_pages(candidate)
            if count:
                return Path(candidate), count
    return None, 0


def _book_paths(book, subject=''):
    """The markdown and a ledger that actually holds pages, for one book.

    Order is the wiring fix for this pass. The real ledgers live at
    `runtime/step2/books/<book_id>/pages.json` (171 files on this host).
    `runtime/step0/runs/` holds 85 directories and zero ledgers, so it is kept
    only as a last fallback and must never outrank step2. A candidate counts
    only when it holds at least one page, so an empty placeholder in
    `work/subjects/<subject>/books/<book_id>/` never wins over a real ledger.
    `runtime/step2/books/<book_id>/pages.json` is checked first explicitly.
    """
    book_id = str(book.get('book_id') or '')
    md_rel = str(book.get('md_rel') or '')
    compiled = NOV / 'runtime' / 'step2' / 'books' / book_id
    md = _first_existing([
        compiled / 'book.md',
        NOV / 'book_md' / (book_id + '.md'),
        PROJECT / md_rel,
        NOV / md_rel,
    ])
    step2_ledger = NOV / 'runtime' / 'step2' / 'books' / book_id / 'pages.json'
    candidates = [step2_ledger, compiled / 'pages.json']
    if md is not None:
        candidates.append(md.with_name('pages.json'))
    if subject:
        candidates.extend(sorted((PROJECT / 'work' / 'subjects').glob(
            '*/books/%s/pages.json' % book_id)))
        candidates.append(NOV / 'runtime' / 'step1' / subject / 'rebuilt_ledgers' /
                          ('%s.pages.json' % book_id))
    candidates.extend(sorted(NOV.glob('runtime/step0/runs/*/%s/pages.json' % book_id)))
    pages, _ = _usable_ledger(candidates)
    return md, pages


def _legacy(subject=''):
    """The canonical scaffold of this subject only.

    A single global scaffold was read for every subject, which put the polity
    topics into the economy and modern-history skeletons.
    """
    names = {'polity': 'canonical_topics.json',
             'modern-history': 'canonical_topics.modern-history.json',
             'economy': 'canonical_topics.economy.json',
             'geography': 'canonical_topics.geography.json',
             'science': 'canonical_topics.science.json'}
    name = names.get(str(subject or '').strip().casefold())
    paths = [] if not name else [PROJECT / 'step1' / name, NOV / 'step1' / name]
    for path in paths:
        payload = _read(path)
        if not isinstance(payload, dict):
            continue
        raw = payload.get('chapters') or payload.get('nodes') or []
        if isinstance(raw, list):
            return [dict(source_file=path.name, item=item, is_accepted=False)
                    for item in raw if isinstance(item, dict)]
    return []


def _quarantine(nov, book_id):
    """The recorded NOT_USABLE decision for one book, or None.

    A quarantined book is never dropped and never hidden: its rows are still
    extracted and still visible. The decision is copied onto the book record so
    the artifact itself says the book is not usable, instead of leaving that
    only in a side file.
    """
    state = _read(Path(nov) / 'runtime' / 'step2' / 'books' / str(book_id) / 'state.json')
    if not isinstance(state, dict):
        return None
    quarantine = state.get('quarantine')
    if state.get('usable') is False or str(state.get('status') or '') == 'NOT_USABLE':
        return quarantine if isinstance(quarantine, dict) else dict(decision='NOT_USABLE')
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(description='Rebuild one subject Step 1 artifacts.')
    parser.add_argument('--subject', required=True)
    parser.add_argument('--nov', default=str(NOV))
    parser.add_argument('--locators-only', action='store_true',
                        help='write section paths and locator evidence only; no coverage number')
    parser.add_argument('--ledgers-only', action='store_true',
                        help='report which books have a usable page ledger and stop')
    args = parser.parse_args(argv)

    nov = Path(args.nov)
    root = nov / 'runtime' / 'step1' / args.subject
    current = _read(root / 'toc.json') or {}
    books = [book for book in current.get('books') or [] if isinstance(book, dict)]
    if not books:
        print('no recorded books in %s' % (root / 'toc.json'))
        return 2

    sys.path.insert(0, str(nov))
    sys.path.insert(0, str(nov / 'step1'))
    import toc_extractor
    import skeleton_builder
    import story_coverage
    import topic_spine

    specs = []
    missing = []
    ledgers = []
    for book in books:
        md, pages = _book_paths(book, args.subject)
        if md is None:
            missing.append(str(book.get('book_id') or ''))
            continue
        ledgers.append(dict(book_id=str(book.get('book_id') or ''),
                            ledger=str(pages.relative_to(PROJECT)) if pages is not None
                            and pages.is_relative_to(PROJECT) else (str(pages) if pages else ''),
                            pages=_ledger_pages(pages) if pages is not None else 0))
        specs.append(dict(book_id=str(book.get('book_id') or ''),
                          title=str(book.get('title') or ''),
                          md_path=str(md),
                          pages_path=str(pages) if pages else str(md.with_name('pages.json')),
                          md_rel=str(md.relative_to(PROJECT)) if md.is_relative_to(PROJECT) else str(md),
                          relative_path=str(book.get('relative_path') or '')))

    if args.ledgers_only:
        with_ledger = [item for item in ledgers if item['pages']]
        print(json.dumps(dict(subject=args.subject, books=len(ledgers),
                              with_usable_ledger=len(with_ledger),
                              without_usable_ledger=[item['book_id'] for item in ledgers
                                                     if not item['pages']],
                              ledgers=ledgers), indent=2))
        return 0

    generated_at = current.get('generated_at')
    toc = toc_extractor.build_toc(specs, generated_at=generated_at)
    quarantined = []
    for entry in toc.get('books') or []:
        entry.setdefault('md_status', 'COMPLETED')
        decision = _quarantine(nov, entry.get('book_id'))
        if decision is None:
            continue
        entry['usable'] = False
        entry['quarantine'] = decision
        quarantined.append(str(entry.get('book_id') or ''))
        notes = entry.get('toc_notes')
        if isinstance(notes, list):
            notes.append('NOT_USABLE: ' + str(decision.get('reason') or 'no reason recorded'))

    if args.locators_only:
        rows = [dict(book_id=row.get('book_id'), id=row.get('id'), title=row.get('title'),
                     level=row.get('level'), sheet_start=row.get('sheet_start'),
                     sheet_end=row.get('sheet_end'), status=row.get('status'),
                     part_title=row.get('part_title'), chapter_title=row.get('chapter_title'),
                     section_path=row.get('section_path'),
                     location_method=row.get('location_method'),
                     locator_evidence=row.get('locator_evidence'))
                for row in toc.get('toc') or []]
        payload = dict(schema='step1.locators.v1', subject=args.subject,
                       generated_at=toc.get('generated_at'), rows=rows,
                       books=[dict(book_id=book.get('book_id'), title=book.get('title'),
                                   pages_total=book.get('pages_total'),
                                   sheets_mapped=book.get('sheets_mapped'),
                                   section_path=book.get('section_path'),
                                   blockers=book.get('blockers'))
                              for book in toc.get('books') or []],
                       totals=dict(rows=len(rows),
                                   with_part=sum(1 for row in rows if row.get('part_title')),
                                   with_chapter=sum(1 for row in rows
                                                    if row.get('chapter_title')),
                                   ambiguous=sum(1 for row in rows
                                                 if row.get('status') == 'AMBIGUOUS_HEADING'),
                                   unconfirmed=sum(1 for row in rows
                                                   if row.get('status') == 'UNCONFIRMED_LOCATOR'),
                                   observed=sum(1 for row in rows
                                                if (row.get('locator_evidence') or {}).get('kind')
                                                == 'observed_body_heading'),
                                   contents=sum(1 for row in rows
                                                if (row.get('locator_evidence') or {}).get('kind')
                                                == 'contents_offset')))
        target = root / 'locators.json'
        target.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + '\n',
                          encoding='utf-8')
        print(json.dumps(dict(subject=args.subject, books=len(payload['books']),
                              rows=payload['totals']['rows'],
                              books_without_usable_ledger=sum(1 for item in ledgers
                                                              if not item['pages']),
                              totals=payload['totals'], written=str(target)),
                         indent=2))
        return 0

    toc_path = root / 'toc.json'
    toc_path.write_text(json.dumps(toc, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')

    rows = [dict(title=item.get('title'), book_id=item.get('book_id'),
                 sheet_start=item.get('sheet_start'), sheet_end=item.get('sheet_end'))
            for item in toc.get('toc') or []
            if isinstance(item, dict) and item.get('book_id') and item.get('title')
            and int(item.get('level') or 0) == 1 and not item.get('whole_book')]
    spine = None
    try:
        spine = topic_spine.derive_topic_spine(rows, root=nov, subject=args.subject)
    except Exception as error:  # a spine is optional; the skeleton still builds
        print('topic spine not derived: %s' % error)
    skeleton = skeleton_builder.build_skeleton(toc, legacy=_legacy(args.subject),
                                               generated_at=generated_at, spine=spine)
    skeleton['acceptance_status'] = 'PENDING_M4_REVIEW'
    skeleton['is_accepted_toc'] = False
    skeleton['step2_status'] = 'HELD'
    skeleton['step3_status'] = 'HELD_STEP3'
    skeleton['holds'] = ['HELD_STEP2', 'HELD_STEP3']
    (root / 'skeleton.json').write_text(json.dumps(skeleton, indent=2, ensure_ascii=False) + '\n',
                                       encoding='utf-8')

    result = story_coverage.run(root, args.subject)
    totals = (result.get('coverage') or {}).get('totals') or {}
    story = result.get('story') or {}
    print(json.dumps(dict(subject=args.subject,
                          books_in_toc=len(toc.get('books') or []),
                          books_unreadable=missing,
                          books_without_usable_ledger=sum(1 for item in ledgers
                                                          if not item['pages']),
                          ambiguous_rows=sum(1 for row in toc.get('toc') or []
                                             if row.get('status') == 'AMBIGUOUS_HEADING'),
                          unconfirmed_rows=sum(1 for row in toc.get('toc') or []
                                               if row.get('status') == 'UNCONFIRMED_LOCATOR'),
                          unlegible_rows=sum(1 for row in toc.get('toc') or []
                                             if row.get('status') == 'UNLEGIBLE_TEXT'),
                          quarantined_books=quarantined,
                          skeleton_nodes_unlegible=(skeleton.get('coverage') or {}).get('nodes_unlegible'),
                          rows_with_part=sum(1 for row in toc.get('toc') or []
                                             if row.get('part_title')),
                          rows_with_chapter=sum(1 for row in toc.get('toc') or []
                                                if row.get('chapter_title')),
                          toc_rows=len(toc.get('toc') or []),
                          skeleton_nodes=len(skeleton.get('nodes') or []),
                          units=totals.get('units'),
                          covered=totals.get('covered_real'),
                          pct=totals.get('topic_coverage_pct'),
                          refused_part=totals.get('coverage_refused_part'),
                          segments=story.get('segments'),
                          gates=result.get('gates'),
                          units_note=result.get('units_note')), indent=2, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
