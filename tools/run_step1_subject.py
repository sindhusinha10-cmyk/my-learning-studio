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
NOV = PROJECT / 'mppsc new nov'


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


def _book_paths(book):
    """The compiled book directory first, because it holds both files.

    `runtime/step2/books/<book_id>/` is where the Step 0 extraction keeps the
    markdown and the page ledger together. Without the ledger every row loses its
    page count, so it must be found before anything else is tried.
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
    pages = _first_existing([compiled / 'pages.json'])
    if pages is None and md is not None:
        pages = _first_existing([md.with_name('pages.json')])
    if pages is None:
        found = sorted(NOV.glob('runtime/step0/runs/*/%s/pages.json' % book_id))
        pages = found[-1] if found else None
    return md, pages


def _legacy():
    for path in (PROJECT / 'step1' / 'canonical_topics.json',
                 NOV / 'step1' / 'canonical_topics.json'):
        payload = _read(path)
        if not isinstance(payload, dict):
            continue
        raw = payload.get('chapters') or payload.get('nodes') or []
        if isinstance(raw, list):
            return [dict(source_file=path.name, item=item, is_accepted=False)
                    for item in raw if isinstance(item, dict)]
    return []


def main(argv=None):
    parser = argparse.ArgumentParser(description='Rebuild one subject Step 1 artifacts.')
    parser.add_argument('--subject', required=True)
    parser.add_argument('--nov', default=str(NOV))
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
    for book in books:
        md, pages = _book_paths(book)
        if md is None:
            missing.append(str(book.get('book_id') or ''))
            continue
        specs.append(dict(book_id=str(book.get('book_id') or ''),
                          title=str(book.get('title') or ''),
                          md_path=str(md),
                          pages_path=str(pages) if pages else str(md.with_name('pages.json')),
                          md_rel=str(md.relative_to(PROJECT)) if md.is_relative_to(PROJECT) else str(md),
                          relative_path=str(book.get('relative_path') or '')))

    generated_at = current.get('generated_at')
    toc = toc_extractor.build_toc(specs, generated_at=generated_at)
    for entry in toc.get('books') or []:
        entry.setdefault('md_status', 'COMPLETED')
    toc_path = root / 'toc.json'
    toc_path.write_text(json.dumps(toc, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')

    rows = [dict(title=item.get('title'), book_id=item.get('book_id'),
                 sheet_start=item.get('sheet_start'), sheet_end=item.get('sheet_end'))
            for item in toc.get('toc') or []
            if isinstance(item, dict) and item.get('book_id') and item.get('title')
            and int(item.get('level') or 0) == 1 and not item.get('whole_book')]
    spine = None
    try:
        spine = topic_spine.derive_topic_spine(rows, root=PROJECT)
    except Exception as error:  # a spine is optional; the skeleton still builds
        print('topic spine not derived: %s' % error)
    skeleton = skeleton_builder.build_skeleton(toc, legacy=_legacy(), generated_at=generated_at,
                                               spine=spine)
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
