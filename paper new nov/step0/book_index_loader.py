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

try:
    from step0.linked_runs import discover_linked_runs
except ImportError:  # pragma: no cover
    import sys as _sys
    _HERE = Path(__file__).resolve().parents[1]
    if str(_HERE) not in _sys.path:
        _sys.path.insert(0, str(_HERE))
    from step0.linked_runs import discover_linked_runs

# Step 0 silent-poisoning guards
try:
    import step0_guards as _guards
except ImportError:  # pragma: no cover
    _guards = None

PROJECT = Path(__file__).resolve().parents[1]
REPO_ROOT = Path(__file__).resolve().parents[2]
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


def _apply_guards_to_books(books):
    """Apply silent-poisoning guards to a list of book entries."""
    if _guards is None:
        return books
    for entry in books:
        if isinstance(entry, dict):
            _guards.apply_guards_to_entry(entry)
    return books


def _build_from_jobs():
    """Rebuild an index-shaped dict from jobs.json when the index is absent.

    Latest COMPLETED job per book wins, matching the server's own
    latest-completed selection. Linked run directories that hold book.md
    directly (the AVD lane layout with no jobs.json entry and no state.json) are
    merged with the same evidence and recency rules used by Step 1. Jobs that
    never produced a visible book.md are reported as non_completed with their
    recorded error.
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
            try:
                md_stamp = md_path.stat().st_mtime
            except OSError:
                md_stamp = 0.0
            entry = {
                'book_id': book_id,
                'title': title,
                'subject': subject,
                'relative_path': relative_path,
                'pdf_path': _repo_relative(job.get('source'), REPO_ROOT) if job.get('source') else _repo_relative(entry_book.get('pdf_path'), REPO_ROOT) if entry_book.get('pdf_path') else None,
                'status': 'COMPLETED',
                'md_ready': True,
                'md_path': _repo_relative(md_path, REPO_ROOT),
                'md_sha256': _sha256_file(md_path),
                'pages_done': pages_done,
                'total_pages': total_pages,
                'discovery': 'job',
                '_stamp': max(md_stamp, 0.0),
                '_has_pages': pages_path.is_file(),
                'error': None,
            }
            _guards.apply_guards_to_entry(entry) if _guards else None
            prior = latest.get(book_id)
            if prior is None or stamp >= prior.get('_job_stamp', ''):
                entry['_job_stamp'] = stamp
                latest[book_id] = entry
        else:
            non_completed.append({
                'book_id': book_id,
                'title': title,
                'subject': subject,
                'relative_path': relative_path,
                'pdf_path': _repo_relative(job.get('source'), REPO_ROOT) if job.get('source') else _repo_relative(entry_book.get('pdf_path'), REPO_ROOT) if entry_book.get('pdf_path') else None,
                'status': job.get('status') or 'ERROR',
                'md_ready': False,
                'md_path': None,
                'md_sha256': None,
                'pages_done': None,
                'total_pages': None,
                'error': job.get('error'),
            })

    # Merge linked run directories: runs/<name>/book.md with no jobs.json entry.
    # The runs root sits beside jobs.json so tests that redirect JOBS_PATH keep
    # reading a hermetic directory instead of the real runtime.
    linked, unresolved = discover_linked_runs(Path(JOBS_PATH).parent / 'runs', catalog)
    for item in linked:
        book_id = str(item.get('book_id'))
        entry_book = catalog.get(book_id) if isinstance(catalog.get(book_id), dict) else {}
        pages = _read_json(Path(item['pages_path']), {}) or {}
        total_pages = pages.get('page_count') if isinstance(pages, dict) else None
        pages_done = len(pages.get('pages') or []) if isinstance(pages, dict) else None
        entry = {
            'book_id': book_id,
            'title': entry_book.get('title') or item.get('title') or book_id,
            'subject': entry_book.get('subject') or _subject_from_path(entry_book.get('relative_path') or ''),
            'relative_path': entry_book.get('relative_path') or '',
            'pdf_path': _repo_relative(entry_book.get('path'), REPO_ROOT) if entry_book.get('path') else _repo_relative(entry_book.get('pdf_path'), REPO_ROOT) if entry_book.get('pdf_path') else None,
            'status': 'COMPLETED',
            'md_ready': True,
            'md_path': _repo_relative(item['md_path'], REPO_ROOT),
            'md_sha256': item['md_sha256'] or _sha256_file(Path(item['md_path'])),
            'pages_done': pages_done,
            'total_pages': total_pages,
            'discovery': 'linked_run',
            'identity': item.get('identity'),
            'md_status': item.get('md_status'),
            '_stamp': float(item.get('evidence_stamp') or 0.0),
            '_has_pages': Path(item['pages_path']).is_file(),
            'error': None,
        }
        _guards.apply_guards_to_entry(entry) if _guards else None
        current = latest.get(book_id)
        if current is None:
            # A linked book.md makes an earlier failed job's evidence visible.
            non_completed = [n for n in non_completed if n.get('book_id') != book_id]
            latest[book_id] = entry
            continue
        cand_ok = entry['_has_pages']
        cur_ok = bool(current.get('_has_pages'))
        if cand_ok != cur_ok:
            if cand_ok:
                entry['_job_stamp'] = current.get('_job_stamp', '')
                latest[book_id] = entry
        elif entry['_stamp'] > float(current.get('_stamp') or 0.0):
            entry['_job_stamp'] = current.get('_job_stamp', '')
            latest[book_id] = entry
    for item in unresolved:
        non_completed.append({
            'book_id': None,
            'name': item.get('name'),
            'title': item.get('title'),
            'subject': None,
            'relative_path': '',
            'pdf_path': None,
            'status': 'LINKED_UNRESOLVED',
            'md_ready': False,
            'md_path': item.get('run_dir'),
            'md_sha256': None,
            'pages_done': None,
            'total_pages': None,
            'error': item.get('reason'),
        })

    # The same book can appear as an older failed job and a later successful
    # extraction (or a linked run directory). Visible evidence wins; a book with
    # readable book.md must never be double counted as non completed.
    non_completed = [n for n in non_completed
                     if not (n.get('book_id') and str(n.get('book_id')) in latest)]

    # Catalog books with neither a visible book.md nor any job row are disclosed
    # too, so "no run" is never silently the same as "nothing missing".
    listed = {str(n.get('book_id')) for n in non_completed if n.get('book_id')}
    listed |= {str(k) for k in latest}
    linked_book_ids = {str(item.get('book_id')) for item in linked}
    for book_id, entry in catalog.items():
        if not isinstance(entry, dict) or str(book_id) in listed or str(book_id) in linked_book_ids:
            continue
        if entry.get('missing'):
            status, reason = 'SOURCE_MISSING', 'catalog entry but the PDF is missing on this host'
        else:
            # Reuse a failure already recorded through jobs (any job row, even a
            # non terminal status) instead of inventing a NO_RUN entry.
            corresponding = [j for j in jobs.values()
                             if isinstance(j, dict) and str(j.get('book_id')) == str(book_id)]
            if corresponding:
                continue
            status, reason = 'NO_RUN', 'no Step 0 job and no book.md on this host'
        relative_path = entry.get('relative_path') or ''
        non_completed.append({
            'book_id': str(book_id),
            'title': entry.get('title') or str(book_id),
            'subject': entry.get('subject') or _subject_from_path(relative_path),
            'relative_path': relative_path,
            'pdf_path': entry.get('path') or entry.get('pdf_path'),
            'status': status,
            'md_ready': False,
            'md_path': None,
            'md_sha256': None,
            'pages_done': None,
            'total_pages': None,
            'error': reason,
        })

    books = []
    for entry in latest.values():
        entry.pop('_stamp', None)
        entry.pop('_job_stamp', None)
        entry.pop('_has_pages', None)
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


def _pages_count(pages):
    if isinstance(pages, list):
        return len(pages)
    if isinstance(pages, dict):
        items = pages.get('pages')
        if isinstance(items, list) and items:
            return len(items)
        try:
            return int(pages.get('page_count') or 0)
        except (TypeError, ValueError):
            return 0
    return 0


def _subject_book_dirs(subject_dir):
    dirs = []
    books_dir = subject_dir / 'books'
    if books_dir.is_dir():
        dirs.extend((books_dir, d) for d in sorted(books_dir.iterdir()) if d.is_dir())
    if subject_dir.name == 'current_affairs':
        current_dir = subject_dir / 'current'
        if current_dir.is_dir():
            dirs.extend((current_dir, d) for d in sorted(current_dir.iterdir()) if d.is_dir())
    return dirs


def _repo_relative(path, root):
    """Convert an absolute path to a repo-relative POSIX path."""
    try:
        rel = Path(path).resolve().relative_to(Path(root).resolve())
        return str(rel).replace('\\', '/')
    except ValueError:
        return str(path).replace('\\', '/')


def _discover_work_subjects_books(root, target_subject=None):
    """Discover books from work/subjects/<subject>/books/<book_id>/book.md.

    Also discovers work/subjects/current_affairs/current/<book_id>/book.md.
    """
    work_subjects_root = Path(root) / 'work' / 'subjects'
    if not work_subjects_root.is_dir():
        return []
    target_norm = str(target_subject or '').strip().lower() or None
    books = []
    for subject_dir in sorted(work_subjects_root.iterdir()):
        if not subject_dir.is_dir():
            continue
        subject_slug = subject_dir.name
        is_direct = (not target_norm) or (subject_slug.lower() == target_norm)
        is_ca_crosslink = bool(target_norm) and subject_slug.lower() == 'current_affairs' and target_norm != 'current_affairs'
        if not is_direct and not is_ca_crosslink:
            continue
        for parent_dir, book_dir in _subject_book_dirs(subject_dir):
            if is_ca_crosslink:
                ca_meta = _read_json(book_dir / 'step0_meta.json', None)
                linked = [str(s).strip().lower() for s in (ca_meta.get('linked_subjects') or [])] if isinstance(ca_meta, dict) else []
                if target_norm not in linked:
                    continue
            book_id = book_dir.name
            book_md = book_dir / 'book.md'
            if not book_md.is_file() or book_md.stat().st_size == 0:
                continue
            pages_path = book_dir / 'pages.json'
            meta_path = book_dir / 'step0_meta.json'
            title = book_id
            subject = subject_slug
            total_pages = None
            method = 'extracted'
            source_sha256 = None
            source_path = None
            archive_path = None
            meta = _read_json(meta_path, None)
            if isinstance(meta, dict):
                title = meta.get('title') or title
                method = meta.get('method') or method
                if meta.get('total_pages'):
                    total_pages = meta.get('total_pages')
                source_sha256 = meta.get('source_sha256') or meta.get('sha256') or None
                source_path = meta.get('source_path') or None
                archive_path = meta.get('archive_path') or None
            if title == book_id:
                try:
                    with book_md.open('r', encoding='utf-8') as handle:
                        first = handle.readline().strip()
                    if first.startswith('# '):
                        title = first[2:].strip()
                    elif first:
                        title = first
                except OSError:
                    pass
            pages = _read_json(pages_path, None)
            # A missing pages.json is unknown evidence, not zero pages: the
            # guards must not downgrade an archived book.md on a guess.
            pages_done = _pages_count(pages) if pages is not None else None
            if total_pages is None:
                total_pages = pages.get('page_count') if isinstance(pages, dict) else (pages_done or None)
            rel_sub = 'current' if parent_dir.name == 'current' else 'books'
            entry = {
                'book_id': book_id,
                'title': title,
                'subject': subject,
                'relative_path': 'work/subjects/%s/%s/%s/book.md' % (subject_slug, rel_sub, book_id),
                'pdf_path': '',
                'status': 'COMPLETED',
                'md_ready': True,
                'md_path': _repo_relative(book_md, root),
                'md_sha256': _sha256_file(book_md),
                'pages_done': pages_done,
                'total_pages': total_pages,
                'method': method,
                'source_sha256': source_sha256,
                'source_path': _repo_relative(source_path, root) if source_path else None,
                'archive_path': _repo_relative(archive_path, root) if archive_path else None,
                'linked_subjects': list(meta.get('linked_subjects') or []) if isinstance(meta, dict) and meta.get('linked_subjects') else [],
                'discovery': 'work_subjects',
                'error': None,
            }
            _guards.apply_guards_to_entry(entry) if _guards else None
            books.append(entry)
    return books


def _apply_runtime_runs(base):
    """Attach book.md evidence that exists on this host but is not in the index.

    A run directory can hold a complete book.md while jobs.json was pruned or
    never written (the AVD lane layout) and while the saved index still lists the
    book as NO_RUN. Step 0 validation then reports the book as unbuilt even
    though the transcript exists, so the index is repaired in place from the
    evidence on disk. Only a real file is trusted: no entry is invented and no
    missing book is hidden.
    """
    if not isinstance(base, dict) or not isinstance(base.get('books'), list):
        return base, []
    books = base['books']
    by_id = {str(entry.get('book_id')): entry for entry in books
             if isinstance(entry, dict) and entry.get('book_id')}
    non_completed = base.get('non_completed') if isinstance(base.get('non_completed'), list) else []
    catalog = _read_json(CATALOG_PATH, {})
    if not isinstance(catalog, dict):
        catalog = {}
    # Runs sit beside the index actually in use. A caller (a test, a sibling
    # store) can redirect INDEX_PATH to its own runtime, and reading the real
    # runtime here would mix one host's evidence into another's index.
    runs_root = Path(INDEX_PATH).parent / 'runs'
    repaired = []
    for run_dir in sorted(p for p in runs_root.glob('*') if p.is_dir()) if runs_root.is_dir() else []:
        book_md = run_dir / 'book.md'
        if not book_md.is_file():
            continue
        try:
            head = book_md.open('r', encoding='utf-8', errors='replace').readline().strip()
        except OSError:
            continue
        title = head[2:].strip() if head.startswith('# ') else head
        book = _match_book_id(title, by_id, non_completed, catalog)
        if not book:
            continue
        book_id = str(book.get('book_id'))
        stale = by_id.get(book_id)
        if stale is not None and str(stale.get('md_path') or '') and Path(str(stale.get('md_path'))).is_file():
            continue
        if stale is None:
            stale = next((row for row in non_completed
                          if isinstance(row, dict) and row.get('book_id') == book_id), None)
        entry_book = catalog.get(book_id) if isinstance(catalog.get(book_id), dict) else {}
        pages_path = run_dir / 'pages.json'
        pages = _read_json(pages_path, {}) or {}
        entry = {
            'book_id': book_id,
            'title': entry_book.get('title') or (stale or {}).get('title') or title,
            'subject': entry_book.get('subject') or (stale or {}).get('subject'),
            'relative_path': entry_book.get('relative_path') or (stale or {}).get('relative_path') or '',
            'pdf_path': entry_book.get('path') or (stale or {}).get('pdf_path'),
            'status': 'COMPLETED',
            'md_ready': True,
            'md_path': _repo_relative(book_md, REPO_ROOT),
            'md_sha256': _sha256_file(book_md),
            'pages_done': len(pages.get('pages') or []) if isinstance(pages, dict) else None,
            'total_pages': pages.get('page_count') if isinstance(pages, dict) else None,
            'discovery': 'runtime_run_repair',
            'repaired_from_index_entry': bool(stale),
            'error': None,
        }
        _guards.apply_guards_to_entry(entry) if _guards else None
        if stale is not None:
            # Replacing a NO_RUN row in place is the whole repair, so an entry
            # the index already lists is not reported twice: the caller sees one
            # book with evidence instead of two rows for one book.
            stale.clear()
            stale.update(entry)
        else:
            # A book whose run exists but that no index row mentions is appended
            # and declared in the repairs list, so it is visible, not silent.
            books.append(entry)
            by_id[book_id] = entry
            base['non_completed'] = [row for row in non_completed
                                     if not (isinstance(row, dict) and row.get('book_id') == book_id)]
            repaired.append(book_id)
    if repaired:
        declared = {str(row.get('book_id')) for row in base.get('repairs') or [] if isinstance(row, dict)}
        for book_id in repaired:
            if book_id in declared:
                continue
            base.setdefault('repairs', []).append(
                dict(book_id=book_id, reason='book.md exists on this host but the saved index had none'))
            base['source'] = str(base.get('source') or '') + '+runtime_run_repair'
    return base, repaired


def _match_book_id(title, by_id, non_completed, catalog):
    """Match a run's book.md title to one catalog book id, refusing to guess."""
    plain = ' '.join(str(title or '').replace('_unlocked', '').split()).casefold()
    if not plain:
        return None
    candidates = []
    for book_id, book in catalog.items():
        name = ' '.join(str(book.get('title') or '').split()).casefold() if isinstance(book, dict) else ''
        if not name:
            continue
        if name == plain or name.replace(' ', '') == plain.replace(' ', ''):
            candidates.append(book_id)
    known = [book_id for book_id in candidates if book_id in by_id or
             any(isinstance(row, dict) and row.get('book_id') == book_id for row in non_completed)]
    unique = sorted(set(known or candidates))
    return {'book_id': unique[0]} if len(unique) == 1 else None


def load_book_md_index():
    """Return the book Markdown index dict.

    Prefers runtime/step0/book_md_index.json. When that file is missing or not
    valid JSON, rebuilds an equivalent index from jobs.json so callers always
    receive a dict with a 'books' list.

    Books materialised under work/subjects/<subject>/books/<book_id>/book.md are
    merged in only when INDEX_PATH is the default runtime path (not when a test
    redirects it to a hermetic directory), so the library survives an empty or
    refreshed runtime directory without polluting isolated test fixtures.
    """
    data = _read_json(INDEX_PATH, None)
    if isinstance(data, dict) and isinstance(data.get('books'), list):
        base = data
    else:
        base = _build_from_jobs()
    books = base.get('books') if isinstance(base.get('books'), list) else []
    existing = {str(b.get('book_id')) for b in books if isinstance(b, dict)}
    added = 0
    # Only merge work_subjects books when INDEX_PATH is the default runtime path.
    # Tests that redirect INDEX_PATH to a hermetic directory must not pick up
    # books from the real project's work/subjects tree.
    if INDEX_PATH == RUNTIME_STEP0 / 'book_md_index.json':
        for entry in _discover_work_subjects_books(REPO_ROOT):
            if entry.get('book_id') in existing:
                continue
            books.append(entry)
            existing.add(entry.get('book_id'))
            added += 1
    if added:
        base.setdefault('books', books)
        base['source'] = (base.get('source') or 'jobs.json') + '+work_subjects'
        base['total_books'] = int(base.get('total_books') or 0) + added
        base['linked_md_count'] = int(base.get('linked_md_count') or 0) + added
        by_subject = base.get('by_subject') if isinstance(base.get('by_subject'), dict) else {}
        for entry in books:
            if isinstance(entry, dict) and entry.get('discovery') == 'work_subjects':
                bucket = by_subject.setdefault(entry.get('subject') or 'unknown', {'total': 0, 'linked_md': 0})
                bucket['total'] += 1
                bucket['linked_md'] += 1
        base['by_subject'] = by_subject
        # Archived books with verified non-empty book.md + step0_meta.json must not
        # remain flagged SOURCE_MISSING in non_completed.
        if isinstance(base.get('non_completed'), list):
            verified_ids = {
                str(b.get('book_id')) for b in books
                if isinstance(b, dict) and b.get('md_ready') and b.get('book_id')
            }
            verified_shas = {
                str(b.get('source_sha256')).strip().lower() for b in books
                if isinstance(b, dict) and b.get('md_ready') and b.get('source_sha256')
            }
            filtered_nc = []
            for nc in base['non_completed']:
                if not isinstance(nc, dict):
                    continue
                nc_id = str(nc.get('book_id') or '')
                nc_sha = str(nc.get('source_sha256') or '').strip().lower()
                if (nc_id and nc_id in verified_ids) or (nc_sha and nc_sha in verified_shas):
                    continue
                filtered_nc.append(nc)
            base['non_completed'] = filtered_nc
            base['non_completed_count'] = len(filtered_nc)
    # Attach book.md evidence that exists on this host but is missing from the
    # saved index, so Step 0 never reports a built book as unbuilt.
    base, repaired = _apply_runtime_runs(base)
    if repaired:
        # A repaired book moved out of non_completed, so the counts declared by
        # the saved index no longer describe the books it returns.
        base['total_books'] = len(books) + len(base.get('non_completed') or [])
        base['linked_md_count'] = len(books)
        base['non_completed_count'] = len(base.get('non_completed') or [])
        summary = base.get('summary')
        if isinstance(summary, dict):
            summary['count'] = len(books)
            summary['md_ready'] = len(books)
    return base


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


def find_book_by_source_sha256(subject, sha256):
    """Return the completed book entry matching subject and source_sha256, or None."""
    if not isinstance(sha256, str) or not sha256.strip():
        return None
    target_sha = sha256.strip().lower()
    target_subject = subject.strip().lower() if isinstance(subject, str) and subject.strip() else None
    index = load_book_md_index()
    for entry in index.get('books', []):
        if not isinstance(entry, dict):
            continue
        if target_subject is not None:
            entry_subject = str(entry.get('subject') or '').strip().lower()
            if entry_subject != target_subject:
                continue
        entry_sha = str(entry.get('source_sha256') or '').strip().lower()
        if entry_sha and entry_sha == target_sha:
            return entry
    return None


import os as _os
import re as _re
import tempfile as _tempfile
from datetime import datetime as _dt, timezone as _tz

_PAGE_SPLIT_RE = _re.compile(
    r'^[ \t]*(?:##[ \t]+(?:PDF[ \t]+sheet|Page)|<!--[ \t]*page|\[[ \t]*Page)[ \t]*:?[ \t]*([0-9]{1,6})[ \t]*(?:-->|\])?[ \t]*$',
    _re.M | _re.I,
)


def _atomic_write_json(path, payload):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    handle = _tempfile.NamedTemporaryFile(
        'w', encoding='utf-8', dir=str(path.parent),
        prefix=path.name + '.', suffix='.tmp', delete=False,
    )
    try:
        with handle:
            json.dump(payload, handle, indent=2, ensure_ascii=False)
            handle.write('\n')
        _os.replace(handle.name, path)
    except BaseException:
        try:
            _os.unlink(handle.name)
        except OSError:
            pass
        raise


def _ensure_pages_json(book_dir, book_md):
    """Ensure pages.json exists and is non-empty for a subject book."""
    pages_path = Path(book_dir) / 'pages.json'
    existing = _read_json(pages_path, None)
    if _pages_count(existing) > 0:
        return pages_path, _pages_count(existing), False
    text = Path(book_md).read_text(encoding='utf-8-sig', errors='replace')
    chunks = _PAGE_SPLIT_RE.split(text)
    pages = []
    for idx in range(1, len(chunks), 2):
        try:
            pnum = int(chunks[idx])
        except (TypeError, ValueError):
            continue
        body = (chunks[idx + 1] if idx + 1 < len(chunks) else '').strip()
        pages.append({'page': pnum, 'text': body})
    if not pages:
        pages = [{'page': 1, 'text': text.strip()}]
    _atomic_write_json(pages_path, pages)
    return pages_path, len(pages), True


def amend_subject_books(subject, repo_root=None, nov_root=None, index_path=None):
    """Incrementally amend book_md_index.json for ONE subject by SHA-256 diff.

    Skips unchanged books across the entire corpus and processes only new or
    modified books under work/subjects/<subject>/{books,current}/*/.
    """
    subj = str(subject or '').strip().lower()
    if not subj:
        return {'ok': False, 'error': 'subject is required'}

    repo = Path(repo_root) if repo_root else REPO_ROOT
    nov = Path(nov_root) if nov_root else (repo / 'paper new nov')
    idx_path = Path(index_path) if index_path else (nov / 'runtime' / 'step0' / 'book_md_index.json')

    data = _read_json(idx_path, None)
    if not isinstance(data, dict) or not isinstance(data.get('books'), list):
        data = {
            'schema_version': INDEX_SCHEMA,
            'generated_at': _dt.now(_tz.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z'),
            'source': 'amend_subject_books',
            'books': [],
            'non_completed': [],
            'by_subject': {},
            'total_books': 0,
            'linked_md_count': 0,
            'non_completed_count': 0,
            'summary': {'count': 0, 'md_ready': 0},
        }

    books = list(data.get('books') or [])
    by_id = {str(b.get('book_id')): i for i, b in enumerate(books) if isinstance(b, dict) and b.get('book_id')}

    # Ensure pages.json exists for any subject book missing it before discovery.
    subj_dir = repo / 'work' / 'subjects' / subj
    pages_repaired = 0
    if subj_dir.is_dir():
        for _parent, bdir in _subject_book_dirs(subj_dir):
            bmd = bdir / 'book.md'
            if bmd.is_file() and bmd.stat().st_size > 0:
                _pp, _cnt, created = _ensure_pages_json(bdir, bmd)
                if created:
                    pages_repaired += 1

    discovered = _discover_work_subjects_books(repo, target_subject=subj)

    # Prune deleted books of THIS subject only. A book is prunable only when
    # its index entry was itself discovered from the work/subjects tree
    # (discovery == 'work_subjects') and its directory has vanished, so it is
    # absent from `discovered`. Off-host books (jobs.json / linked runs with
    # discovery 'job' or 'linked_run', or legacy entries with no discovery
    # field) are preserved untouched - this amend cannot prove they deleted.
    # Books of other subjects are never pruned by this subject's amend.
    discovered_ids = {str(e.get('book_id')) for e in discovered if e.get('book_id')}
    subj_norm = str(subj).strip().lower()
    deleted_ids = set()
    for bid, idx in by_id.items():
        if bid in discovered_ids:
            continue
        prev_entry = books[idx] or {}
        if str(prev_entry.get('discovery') or '') != 'work_subjects':
            continue
        entry_subject = str(prev_entry.get('subject') or '').strip().lower()
        linked = {str(s).strip().lower() for s in (prev_entry.get('linked_subjects') or [])}
        if entry_subject == subj_norm or (entry_subject == 'current_affairs' and subj_norm in linked):
            deleted_ids.add(bid)
    for bid in deleted_ids:
        idx = by_id.pop(bid)
        books[idx] = None
    books = [b for b in books if b is not None]
    # Rebuild by_id after pruning
    by_id = {str(b.get('book_id')): i for i, b in enumerate(books) if isinstance(b, dict)}

    added = []
    updated = []
    unchanged = []

    for entry in discovered:
        bid = str(entry.get('book_id') or '')
        if not bid:
            continue
        if bid in by_id:
            prev = books[by_id[bid]]
            prev_sha = str(prev.get('md_sha256') or '')
            prev_pages = prev.get('pages_done')
            prev_title = str(prev.get('title') or '')
            prev_linked = set(prev.get('linked_subjects') or [])
            curr_sha = str(entry.get('md_sha256') or '')
            curr_pages = entry.get('pages_done')
            curr_title = str(entry.get('title') or '')
            curr_linked = set(entry.get('linked_subjects') or [])
            if (prev_sha == curr_sha and prev_pages == curr_pages and
                prev_title == curr_title and prev_linked == curr_linked and
                str(prev.get('md_path') or '') == str(entry.get('md_path') or '')):
                unchanged.append(bid)
                continue
            books[by_id[bid]] = entry
            updated.append(bid)
        else:
            by_id[bid] = len(books)
            books.append(entry)
            added.append(bid)

    changed_ids = added + updated
    if changed_ids or deleted_ids or not idx_path.is_file():
        data['books'] = books
        data['generated_at'] = _dt.now(_tz.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')
        src = str(data.get('source') or 'jobs.json')
        if 'amend_subject_books' not in src:
            data['source'] = src + '+amend_subject_books'
        non_completed = [
            nc for nc in (data.get('non_completed') or [])
            if isinstance(nc, dict) and str(nc.get('book_id') or '') not in set(by_id)
        ]
        data['non_completed'] = non_completed
        data['non_completed_count'] = len(non_completed)
        data['linked_md_count'] = len(books)
        data['total_books'] = len(books) + len(non_completed)
        by_subject = {}
        for b in books:
            if isinstance(b, dict):
                skey = str(b.get('subject') or 'unknown')
                bucket = by_subject.setdefault(skey, {'total': 0, 'linked_md': 0})
                bucket['total'] += 1
                if b.get('md_ready'):
                    bucket['linked_md'] += 1
        data['by_subject'] = by_subject
        if isinstance(data.get('summary'), dict):
            data['summary']['count'] = len(books)
            data['summary']['md_ready'] = sum(1 for b in books if isinstance(b, dict) and b.get('md_ready'))
        _atomic_write_json(idx_path, data)

    return {
        'ok': True,
        'subject': subj,
        'discovered': len(discovered),
        'added': added,
        'updated': updated,
        'unchanged': unchanged,
        'changed_book_ids': changed_ids,
        'pages_repaired': pages_repaired,
        'deleted': sorted(deleted_ids),
        'total_index_books': len(books),
        'entries': discovered,
    }
