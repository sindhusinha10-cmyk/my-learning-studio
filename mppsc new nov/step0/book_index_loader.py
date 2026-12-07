"""Book Markdown index loader for Step 0.

Reads runtime/step0/book_md_index.json (the 227/229 linked-book index) and
exposes two helpers:

- load_book_md_index(): return the parsed index dict, or rebuild an equivalent
  index from runtime/step0/jobs.json when the index file is missing or invalid.
- get_book_md(book_id): return the index entry for one book_id, or None.

Standard library only. No network, no subprocess, no randomness. Only ASCII
hyphens are used in this file; no en-dash (U+2013) or em-dash (U+2014)
characters appear anywhere.
"""

import hashlib
import json
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
RUNTIME_STEP0 = PROJECT / 'runtime' / 'step0'
INDEX_PATH = RUNTIME_STEP0 / 'book_md_index.json'
JOBS_PATH = RUNTIME_STEP0 / 'jobs.json'
CATALOG_PATH = RUNTIME_STEP0 / 'catalog.json'

INDEX_SCHEMA = 'step0.book_md_index.v1'


def _read_json(path, fallback=None):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return fallback


def _sha256_file(path):
    try:
        digest = hashlib.sha256()
        with Path(path).open('rb') as handle:
            for chunk in iter(lambda: handle.read(65536), b''):
                digest.update(chunk)
        return digest.hexdigest()
    except OSError:
        return None


SUBJECT_TOKENS = {
    'modern': 'Modern History',
    'ancient': 'Ancient History',
    'medieval': 'Medieval History',
    'polity': 'Polity',
    'economy': 'Economy',
    'geography': 'Geography',
    'environment': 'Environment',
    'science': 'Science and Technology',
    'current': 'Current Affairs',
    'mp': 'Madhya Pradesh',
}


def _subject_from_path(relative_path):
    if not isinstance(relative_path, str) or not relative_path:
        return None
    parts = [part for part in relative_path.replace('\\', '/').split('/') if part]
    lowered = [part.lower() for part in parts]
    for token, label in SUBJECT_TOKENS.items():
        if any(token in part for part in lowered[:-1]):
            return label
    for token, label in SUBJECT_TOKENS.items():
        if any(part.startswith(token) for part in lowered[:-1]):
            return label
    if len(parts) >= 2:
        return parts[0]
    return None


def _build_from_jobs():
    """Rebuild an index-shaped dict from jobs.json when the index is absent.

    Each COMPLETED job whose run_dir holds book.md contributes one linked entry.
    The most recent COMPLETED job per book wins, matching the server's own
    latest-completed selection. Jobs that never produced a book.md are reported
    as non_completed with their recorded error.
    """
    jobs = _read_json(JOBS_PATH, {})
    if not isinstance(jobs, dict):
        jobs = {}
    catalog = _read_json(CATALOG_PATH, {})
    if not isinstance(catalog, dict):
        catalog = {}

    latest = {}
    non_completed = []
    for job_id, job in jobs.items():
        if not isinstance(job, dict):
            continue
        book_id = job.get('book_id')
        if not isinstance(book_id, str) or not book_id:
            continue
        run_dir = Path(job.get('run_dir') or '')
        md_path = run_dir / 'book.md'
        pages_path = run_dir / 'pages.json'
        entry_book = catalog.get(book_id) if isinstance(catalog.get(book_id), dict) else {}
        title = entry_book.get('title') or job.get('title') or book_id
        relative_path = entry_book.get('relative_path') or ''
        subject = entry_book.get('subject') or _subject_from_path(relative_path) or _subject_from_path(job.get('source') or '')
        stamp = str(job.get('created_at') or '')

        if job.get('status') == 'COMPLETED' and md_path.is_file():
            pages = _read_json(pages_path, {}) or {}
            total_pages = pages.get('page_count') if isinstance(pages, dict) else None
            pages_done = len(pages.get('pages') or []) if isinstance(pages, dict) else None
            entry = {
                'book_id': book_id,
                'title': title,
                'subject': subject,
                'relative_path': relative_path,
                'pdf_path': job.get('source') or entry_book.get('pdf_path'),
                'status': 'COMPLETED',
                'md_ready': True,
                'md_path': str(md_path),
                'md_sha256': _sha256_file(md_path),
                'pages_done': pages_done,
                'total_pages': total_pages,
                'error': None,
            }
            prior = latest.get(book_id)
            if prior is None or stamp >= prior.get('_stamp', ''):
                entry['_stamp'] = stamp
                latest[book_id] = entry
        else:
            non_completed.append({
                'book_id': book_id,
                'title': title,
                'subject': subject,
                'relative_path': relative_path,
                'pdf_path': job.get('source') or entry_book.get('pdf_path'),
                'status': job.get('status') or 'ERROR',
                'md_ready': False,
                'md_path': None,
                'md_sha256': None,
                'pages_done': None,
                'total_pages': None,
                'error': job.get('error'),
            })

    books = []
    for entry in latest.values():
        entry.pop('_stamp', None)
        books.append(entry)
    books.sort(key=lambda item: (item.get('subject') or '', item.get('title') or ''))

    by_subject = {}
    for entry in books:
        bucket = by_subject.setdefault(entry.get('subject') or 'unknown', {'total': 0, 'linked_md': 0})
        bucket['total'] += 1
        if entry.get('md_ready'):
            bucket['linked_md'] += 1
    for entry in non_completed:
        bucket = by_subject.setdefault(entry.get('subject') or 'unknown', {'total': 0, 'linked_md': 0})
        bucket['total'] += 1

    return {
        'schema_version': INDEX_SCHEMA,
        'source': 'jobs.json',
        'total_books': len(books) + len(non_completed),
        'linked_md_count': len(books),
        'non_completed_count': len(non_completed),
        'by_subject': by_subject,
        'non_completed': non_completed,
        'books': books,
    }


def load_book_md_index():
    """Return the book Markdown index dict.

    Prefers runtime/step0/book_md_index.json. When that file is missing or not
    valid JSON, rebuilds an equivalent index from jobs.json so callers always
    receive a dict with a 'books' list.
    """
    data = _read_json(INDEX_PATH, None)
    if isinstance(data, dict) and isinstance(data.get('books'), list):
        return data
    return _build_from_jobs()


def get_book_md(book_id):
    """Return the index entry for book_id, or None when it is not present."""
    if not isinstance(book_id, str) or not book_id:
        return None
    index = load_book_md_index()
    for entry in index.get('books', []):
        if isinstance(entry, dict) and entry.get('book_id') == book_id:
            return entry
    for entry in index.get('non_completed', []):
        if isinstance(entry, dict) and entry.get('book_id') == book_id:
            return entry
    return None