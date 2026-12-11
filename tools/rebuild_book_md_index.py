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


def _repo_relative(path, root):
    """Convert an absolute path to a repo-relative POSIX path."""
    if not path:
        return path
    try:
        rel = Path(path).resolve().relative_to(Path(root).resolve())
        return str(rel).replace('\\', '/')
    except ValueError:
        return str(path).replace('\\', '/')


def _abs_path(path):
    """Resolve a stored path against ROOT when it is not absolute."""
    p = Path(path)
    return p if p.is_absolute() else ROOT / p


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
    Returns an absolute path for stat/hashing; callers must convert to repo-relative for storage.
    """
    if md_path and _abs_path(md_path).is_file():
        return str(_abs_path(md_path))
    candidate = ROOT / 'paper new nov' / 'book_md' / f'{book_id}.md'
    if candidate.is_file():
        return str(candidate)
    return md_path


def _has_real_pages_json(md_path):
    """Return True if sibling pages.json exists, is > 2 bytes, and holds >= 1 page."""
    try:
        pages_path = _abs_path(md_path).parent / 'pages.json'
        if not pages_path.is_file() or pages_path.stat().st_size <= 2:
            return False
        data = json.loads(pages_path.read_text(encoding='utf-8'))
        if isinstance(data, list):
            return len(data) > 0
        if isinstance(data, dict):
            return len(data.get('pages') or []) > 0 or int(data.get('page_count') or 0) > 0
    except (OSError, ValueError, TypeError):
        return False
    return False


def _is_real_md_book(book, md_path):
    """Reject pointer stubs (Original PDF remains at source path) and 0-page extracts."""
    if not md_path or not _abs_path(md_path).is_file():
        return False
    p = _abs_path(md_path)
    try:
        if p.stat().st_size < 300:
            head = p.read_text(encoding='utf-8', errors='ignore')
            if 'Original PDF remains at source path' in head:
                return False
    except OSError:
        return False
    pages_done = book.get('pages_done')
    if (pages_done is None or pages_done == 0) and not _has_real_pages_json(md_path):
        return False
    return True


def _normalize_md_paths(books):
    """Rewrite md_path entries and gate md_ready on real extracted content (B-012)."""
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
        if not _is_real_md_book(b, resolved):
            b['md_ready'] = False
            b['status'] = 'STUB_OR_EMPTY_PAGES'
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
