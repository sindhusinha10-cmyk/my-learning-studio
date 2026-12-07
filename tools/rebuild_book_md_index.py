"""Rebuild runtime/step0/book_md_index.json from measured evidence and keep a
tracked copy.

The index lives under runtime/, which is gitignored. When a fresh checkout or a
new agent session starts, the file is simply absent, the Studio grid resolves zero
markdown books, and Step 0 looks unrun even though every book.md is committed in
work/. This script derives the index from catalog, jobs and linked run directories
with the same loader the server uses, writes the runtime file, and snapshots it
under work/state/ so the last measured index survives the checkout.
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / 'mppsc new nov'
INDEX = APP / 'runtime' / 'step0' / 'book_md_index.json'
SNAPSHOT = ROOT / 'work' / 'state' / 'book_md_index.json'


def utc_now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def main():
    sys.path.insert(0, str(APP))
    sys.path.insert(0, str(APP / 'step0'))
    from book_index_loader import load_book_md_index
    index = load_book_md_index()
    books = index.get('books') or []
    payload = {
        'schema_version': 'step0.book_md_index.v1',
        'generated_at': utc_now(),
        'source': 'derived by tools/rebuild_book_md_index.py',
        'books': books,
        'non_completed': index.get('non_completed') or [],
        'summary': {
            'count': len(books),
            'md_ready': len([b for b in books if isinstance(b, dict) and b.get('md_ready')]),
            'subjects': _subjects(books),
        },
    }
    for target in (INDEX, SNAPSHOT):
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(payload, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(json.dumps({'books': len(books), 'md_ready': payload['summary']['md_ready'],
                      'subjects': payload['summary']['subjects'], 'runtime': str(INDEX),
                      'snapshot': str(SNAPSHOT)}, ensure_ascii=True))
    return 0


def _subjects(books):
    counts = {}
    for book in books:
        if not isinstance(book, dict):
            continue
        subject = book.get('subject') or 'unlabelled'
        counts[subject] = counts.get(subject, 0) + 1
    return dict(sorted(counts.items()))


if __name__ == '__main__':
    sys.exit(main())
