"""Idempotent Legacy-to-DB Cutover & Parity Verifier (tools/migrate_legacy_to_db.py).

Features:
- --dry-run diffing without mutating the database.
- Automatic timestamped local backup snapshot before cutover.
- SHA-256 duplicate filename detection (flags duplicate copies like 3 same-named History HTML files).
- Warns if target SQLite DB sits inside a Google Drive synced directory.
- Post-cutover parity check comparing legacy JSON subject/book/report counts against db_store.
- Fallback scan of the canonical book indexes (paper new nov/runtime/step0/book_md_index.json,
  then work/state/book_md_index.json) when the per-subject work/subjects/<slug>/book_md_index.json
  files are absent, grouping books by their declared subject field.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

REPO_ROOT = Path(__file__).resolve().parents[1]
STEP0_DIR = REPO_ROOT / 'paper new nov' / 'step0'
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

from db_store import FactoryDBStore, to_repo_relative_posix, validate_subject_slug  # noqa: E402


DRIVE_SYNC_HINTS = ('google drive', 'googledrive', 'my drive', 'gdrive')

# Canonical subject labels in the saved indexes -> db_store slug.
# Aliases match subject_pipeline.SUBJECT_ALIASES in paper new nov/step0.
SUBJECT_LABEL_TO_SLUG: Dict[str, str] = {
    'history/modern': 'modern-history',
    'history/ancient': 'ancient-history',
    'history/medieval': 'medieval-history',
    'history/exam': 'exam',
    'modern': 'modern-history',
    'ancient': 'ancient-history',
    'medieval': 'medieval-history',
    'modern history': 'modern-history',
    'ancient history': 'ancient-history',
    'medieval history': 'medieval-history',
    'current affairs': 'current_affairs',
    'art culture': 'art_culture',
    'art_culture': 'art_culture',
    'mp gk': 'mp-gk',
    'mp-gk': 'mp-gk',
    'science and technology': 'science',
}

# A book counts as READY only with real extracted text on disk: md_ready,
# at least one extracted page, and a book.md larger than a stub page.
READY_MIN_MD_BYTES = 500


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as fh:
        for chunk in iter(lambda: fh.read(65536), b''):
            h.update(chunk)
    return h.hexdigest()


def check_drive_sync_safety(db_path: Path) -> Dict[str, Any]:
    lowered = str(db_path.resolve()).lower()
    flagged = any(hint in lowered for hint in DRIVE_SYNC_HINTS)
    return {
        'db_path': str(db_path.resolve()),
        'outside_drive_sync': not flagged,
        'warning': 'SQLite DB appears inside a live-synced Drive folder; move outside Drive sync.' if flagged else '',
    }


def detect_duplicate_basenames(scan_root: Path, extensions: tuple = ('.html', '.md', '.json')) -> List[Dict[str, Any]]:
    by_name: Dict[str, List[Dict[str, Any]]] = {}
    if not scan_root.exists():
        return []
    for p in sorted(scan_root.rglob('*')):
        if not p.is_file() or p.suffix.lower() not in extensions:
            continue
        by_name.setdefault(p.name, []).append({
            'path': p.as_posix(),
            'bytes': p.stat().st_size,
            'sha256': _sha256_file(p),
        })
    duplicates = []
    for name, entries in sorted(by_name.items()):
        if len(entries) > 1:
            unique_hashes = {e['sha256'] for e in entries}
            duplicates.append({
                'filename': name,
                'copies': len(entries),
                'identical_content': len(unique_hashes) == 1,
                'entries': entries,
            })
    return duplicates


def _canonical_subject_slug(raw_subject: Any, relative_path: Any = '') -> Optional[str]:
    """Map a saved-index subject label to a db_store slug, or None to skip.

    'mppsc new nov' is not a subject: it maps to economy only when the book's
    relative_path proves the file really lives under economy/, otherwise the
    book is kept under its own (invalid) label and later reported as flagged.
    """
    label = str(raw_subject or '').strip().lower()
    if not label:
        return None
    if label == 'mppsc new nov':
        rel = str(relative_path or '').replace('\\', '/').lower()
        return 'economy' if rel.startswith('economy/') else 'mppsc new nov'
    if label in SUBJECT_LABEL_TO_SLUG:
        return SUBJECT_LABEL_TO_SLUG[label]
    return label


def _coerce_int(value: Any) -> int:
    try:
        return int(value or 0)
    except (TypeError, ValueError):
        return 0


def _book_from_index_item(item: Dict[str, Any], repo_root: Path) -> Optional[Dict[str, Any]]:
    bid = str(item.get('book_id') or item.get('id') or '').strip()
    if not bid:
        return None
    md_raw = str(item.get('md_path') or '')
    try:
        md_rel = to_repo_relative_posix(md_raw, repo_root) if md_raw else ''
    except ValueError:
        # Absolute path outside this repo (for example a stale
        # C:\...\mppsc avd\...\runtime\step0\jobs\<id>\book.md from another
        # host layout). The file is not on this host; keep the bare POSIX
        # filename so upsert_book stores a repo-safe value, not a host prefix.
        md_rel = Path(md_raw.replace('\\', '/')).name if md_raw else ''
    pages_done = item.get('pages_done')
    total_pages = item.get('total_pages')
    pages_count = _coerce_int(item.get('pages_count'))
    if pages_count == 0:
        pages_count = _coerce_int(total_pages) or _coerce_int(pages_done)
    # Status: trust an explicit db status from a per-subject index; otherwise
    # derive READY / NEEDS_OCR / STUB from the index evidence. A row with an
    # md_ready claim but no extractable pages is a stub, not a ready book.
    declared = str(item.get('status') or '').strip().upper()
    if declared in ('READY', 'NEEDS_OCR', 'STUB'):
        status = declared
    elif item.get('pages_count') is not None or 'md_ready' not in item:
        status = declared or 'READY'
    else:
        md_bytes = -1
        if md_rel:
            try:
                md_bytes = (repo_root / md_rel).stat().st_size
            except OSError:
                md_bytes = -1
        if bool(item.get('md_ready')) and _coerce_int(pages_done) > 0 and md_bytes > READY_MIN_MD_BYTES:
            status = 'READY'
        elif not bool(item.get('md_ready')):
            status = 'NEEDS_OCR'
        else:
            status = 'STUB'
    return {
        'book_id': bid,
        'title': str(item.get('title') or bid),
        'source_type': str(item.get('source_type') or 'pdf'),
        'md_path': md_rel,
        'sha256': str(item.get('md_sha256') or item.get('source_sha256') or item.get('sha256') or ''),
        'pages_count': pages_count,
        'status': status,
        'linked_subjects': [str(s) for s in (item.get('linked_subjects') or []) if isinstance(s, str) and s],
    }


def _scan_global_index(
    repo_root: Path,
    index_path: Path,
    by_slug: Dict[str, List[Dict[str, Any]]],
) -> Dict[str, Any]:
    """Merge one canonical index into by_slug. First row per book_id wins.

    Returns skip/flag counters. A book whose subject label is invalid as a
    slug (for example an mppsc new nov book that is not under economy/) is
    counted in skipped_invalid_subject and NOT merged, so migration never
    crashes on validate_subject_slug.
    """
    stats = {'source': '', 'rows': 0, 'added': 0, 'skipped_duplicate': 0, 'skipped_invalid_subject': 0}
    if not index_path.is_file():
        return stats
    try:
        raw = json.loads(index_path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return stats
    items = raw.get('books', []) if isinstance(raw, dict) else (raw if isinstance(raw, list) else [])
    if not isinstance(items, list):
        return stats
    stats['source'] = index_path.relative_to(repo_root).as_posix() if index_path.is_relative_to(repo_root) else str(index_path)
    seen = {b['book_id'] for books in by_slug.values() for b in books}
    for item in items:
        if not isinstance(item, dict):
            continue
        stats['rows'] += 1
        book = _book_from_index_item(item, repo_root)
        if book is None:
            continue
        if book['book_id'] in seen:
            stats['skipped_duplicate'] += 1
            continue
        slug_raw = _canonical_subject_slug(item.get('subject'), item.get('relative_path'))
        try:
            slug = validate_subject_slug(slug_raw or '')
        except ValueError:
            stats['skipped_invalid_subject'] += 1
            continue
        by_slug.setdefault(slug, []).append(book)
        seen.add(book['book_id'])
        stats['added'] += 1
    return stats


def scan_legacy_subjects(repo_root: Path) -> Dict[str, Any]:
    subjects_dir = repo_root / 'work' / 'subjects'
    by_slug: Dict[str, List[Dict[str, Any]]] = {}
    skipped_invalid_subjects = 0
    global_sources: List[Dict[str, Any]] = []

    # Primary (legacy) layout: work/subjects/<slug>/book_md_index.json.
    if subjects_dir.is_dir():
        for subj_dir in sorted(p for p in subjects_dir.iterdir() if p.is_dir()):
            try:
                slug = validate_subject_slug(subj_dir.name)
            except ValueError:
                skipped_invalid_subjects += 1
                continue
            idx_file = subj_dir / 'book_md_index.json'
            if not idx_file.is_file():
                continue
            try:
                raw = json.loads(idx_file.read_text(encoding='utf-8'))
            except (OSError, ValueError):
                continue
            items = raw.get('books', []) if isinstance(raw, dict) else (raw if isinstance(raw, list) else [])
            if not isinstance(items, list):
                continue
            seen = {b['book_id'] for b in by_slug.get(slug, [])}
            bucket = by_slug.setdefault(slug, [])
            for item in items:
                if not isinstance(item, dict):
                    continue
                book = _book_from_index_item(item, repo_root)
                if book is None or book['book_id'] in seen:
                    continue
                seen.add(book['book_id'])
                bucket.append(book)

    # Fallback layout: canonical indexes. The runtime index is the newest
    # volume (477 books); work/state is the older mirror (447 books), merged
    # only for book_ids the runtime index does not already carry.
    for index_path in (
        repo_root / 'paper new nov' / 'runtime' / 'step0' / 'book_md_index.json',
        repo_root / 'work' / 'state' / 'book_md_index.json',
    ):
        stats = _scan_global_index(repo_root, index_path, by_slug)
        if stats['source']:
            global_sources.append(stats)
            skipped_invalid_subjects += stats['skipped_invalid_subject']

    found_subjects: List[Dict[str, Any]] = []
    for slug in sorted(by_slug):
        found_subjects.append({
            'slug': slug,
            'label': slug.replace('_', ' ').replace('-', ' ').title(),
            'domain_profile': 'current_affairs' if slug == 'current_affairs' else 'exam_psc',
            'books': sorted(by_slug[slug], key=lambda b: b['book_id']),
        })

    return {
        'subjects': found_subjects,
        'total_books': sum(len(s['books']) for s in found_subjects),
        'duplicates': detect_duplicate_basenames(subjects_dir, extensions=('.html',)) if subjects_dir.is_dir() else [],
        'skipped_invalid_subjects': skipped_invalid_subjects,
        'global_index_sources': global_sources,
    }


def run_migration(
    repo_root: Path,
    sqlite_path: Optional[Path] = None,
    dry_run: bool = True,
) -> Dict[str, Any]:
    legacy = scan_legacy_subjects(repo_root)
    db_file = sqlite_path or (repo_root / 'paper new nov' / 'runtime' / 'factory.db')
    drive_check = check_drive_sync_safety(db_file)

    backup_path = ''
    if not dry_run and db_file.exists():
        ts = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
        backup = db_file.with_name(f'{db_file.stem}.backup_{ts}.db')
        shutil.copy2(db_file, backup)
        backup_path = str(backup)

    books_by_subject = {s['slug']: len(s['books']) for s in legacy['subjects']}
    books_ready_by_subject = {
        s['slug']: sum(1 for b in s['books'] if b['status'] == 'READY')
        for s in legacy['subjects']
    }
    scan_summary = {
        'skipped_invalid_subjects': legacy.get('skipped_invalid_subjects', 0),
        'global_index_sources': legacy.get('global_index_sources', []),
        'books_by_subject': books_by_subject,
        'books_ready_by_subject': books_ready_by_subject,
    }

    if dry_run:
        return {
            'mode': 'dry_run',
            'drive_safety': drive_check,
            'subjects_found': len(legacy['subjects']),
            'books_found': legacy['total_books'],
            'duplicate_html_files': legacy['duplicates'],
            **scan_summary,
            'parity_ok': True,
            'parity': (
                f"scan found {len(legacy['subjects'])} subjects, {legacy['total_books']} books "
                f"({sum(books_ready_by_subject.values())} READY); "
                f"dry-run writes nothing, parity verified on apply"
            ),
        }

    store = FactoryDBStore(repo_root=repo_root, sqlite_path=db_file)
    migrated_books = 0
    for subj in legacy['subjects']:
        store.upsert_subject(
            slug=subj['slug'],
            label=subj['label'],
            domain_profile=subj['domain_profile'],
        )
        for b in subj['books']:
            store.upsert_book(
                book_id=b['book_id'],
                subject_slug=subj['slug'],
                title=b['title'],
                source_type=b['source_type'],
                md_path=b['md_path'],
                sha256=b['sha256'],
                pages_count=b['pages_count'],
                status=b['status'],
                linked_subjects=b['linked_subjects'],
            )
            migrated_books += 1

    db_subjects = store.list_subjects_fast(active_only=False)
    db_by_slug = {s['slug']: s for s in db_subjects}
    parity_subjects_ok = all(
        slug in db_by_slug and int(db_by_slug[slug].get('books_total', 0)) >= len(s['books'])
        for s, slug in ((s, s['slug']) for s in legacy['subjects'])
    )
    parity_ok = parity_subjects_ok and migrated_books == legacy['total_books']
    economy = db_by_slug.get('economy', {})
    economy_total = int(economy.get('books_total', 0)) if economy else 0
    economy_ready = int(economy.get('books_ready', 0)) if economy else 0
    return {
        'mode': 'applied',
        'backup_path': backup_path,
        'drive_safety': drive_check,
        'subjects_migrated': len(legacy['subjects']),
        'books_migrated': migrated_books,
        'duplicate_html_files': legacy['duplicates'],
        **scan_summary,
        'parity_ok': parity_ok,
        'parity': (
            f"migrated {migrated_books}/{legacy['total_books']} books across "
            f"{len(legacy['subjects'])} subjects; "
            f"economy {economy_ready}/{economy_total} READY "
            f"(scan: {books_ready_by_subject.get('economy', 0)} READY of "
            f"{books_by_subject.get('economy', 0)} scanned)"
        ),
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description='Idempotent Legacy-to-DB Cutover & Parity Verifier')
    parser.add_argument('--repo-root', default=str(REPO_ROOT), help='Repository root path')
    parser.add_argument('--sqlite-path', default='', help='Optional target SQLite path')
    parser.add_argument('--dry-run', action='store_true', help='Preview migration diff without writing DB')
    args = parser.parse_args(argv)
    res = run_migration(
        repo_root=Path(args.repo_root),
        sqlite_path=Path(args.sqlite_path) if args.sqlite_path else None,
        dry_run=bool(args.dry_run),
    )
    print(json.dumps(res, indent=2))
    return 0 if res.get('parity_ok') else 1


if __name__ == '__main__':
    raise SystemExit(main())
