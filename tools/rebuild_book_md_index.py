"""Rebuild runtime/step0/book_md_index.json from measured evidence and keep a
tracked copy.

The index lives under runtime/, which is gitignored. When a fresh checkout or a
new agent session starts, the file is simply absent, the Studio grid resolves zero
markdown books, and Step 0 looks unrun even though every book.md is committed in
work/. This script derives the index from catalog, jobs and linked run directories
with the same loader the server uses, writes the runtime file, and snapshots it
under work/state/ so the last measured index survives the checkout.
"""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / 'paper new nov'
INDEX = APP / 'runtime' / 'step0' / 'book_md_index.json'
SNAPSHOT = ROOT / 'work' / 'state' / 'book_md_index.json'


def utc_now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def _sha256_file(path):
    try:
        digest = hashlib.sha256()
        with Path(path).open('rb') as handle:
            for chunk in iter(lambda: handle.read(65536), b''):
                digest.update(chunk)
        return digest.hexdigest()
    except OSError:
        return None


def _resolve_md_path(book_id, md_path):
    """Resolve a stale md_path to the canonical book_md location on this host.

    Older runs indexed book.md under the previous host's mppsc avd workspace.
    On this host the canonical markdown lives under paper new nov/book_md/<book_id>.md.
    """
    if md_path and Path(md_path).is_file():
        return md_path
    candidate = ROOT / 'paper new nov' / 'book_md' / f'{book_id}.md'
    if candidate.is_file():
        return str(candidate)
    return md_path


def _normalize_md_paths(books):
    """Rewrite md_path entries that no longer resolve on this host."""
    for b in books:
        if not isinstance(b, dict) or not b.get('md_ready'):
            continue
        book_id = b.get('book_id')
        if not book_id:
            continue
        resolved = _resolve_md_path(book_id, b.get('md_path'))
        if resolved != b.get('md_path'):
            b['md_path'] = resolved
            b['md_sha256'] = _sha256_file(Path(resolved)) if resolved else None
    return books


def main():
    sys.path.insert(0, str(APP))
    sys.path.insert(0, str(APP / 'step0'))
    from book_index_loader import load_book_md_index
    index = load_book_md_index()
    books = _normalize_md_paths(index.get('books') or [])
    md_ready = [b for b in books if isinstance(b, dict) and b.get('md_ready')]
    payload = {
        'schema_version': 'step0.book_md_index.v1',
        'generated_at': utc_now(),
        'source': 'derived by tools/rebuild_book_md_index.py',
        'books': books,
        'total_books': len(books) + len(index.get('non_completed') or []),
        'linked_md_count': len(md_ready),
        'non_completed': index.get('non_completed') or [],
        'summary': {
            'count': len(books),
            'md_ready': len(md_ready),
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
