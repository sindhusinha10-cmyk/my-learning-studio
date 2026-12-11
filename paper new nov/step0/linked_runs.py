"""Discovery of linked Step 0 run directories that hold a book.md directly.

Step 0 normally writes evidence to runtime/step0/runs/<book_id>/<job_id>/book.md
and records the job in jobs.json. The AVD lane publishes a second layout:
runtime/step0/runs/<name>/book.md with no jobs.json entry and no state.json.
Those directories are real completed extraction evidence but were invisible to
Step 1, which only read jobs.json.

This module resolves each linked directory to a catalog book deterministically:

1. Exact identity: the directory name is a book_id in the catalog.
2. Unique title join: the first ATX heading line of book.md matches exactly one
   catalog title (casefolded, whitespace-collapsed). Ambiguous or missing title
   matches are refused, never guessed.

Only the Python standard library is used. No en dash (U+2013) or em dash
(U+2014) characters appear in this file.
"""
import hashlib
import json
import re
from pathlib import Path


def _repo_relative(path, root):
    """Convert an absolute path to a repo-relative POSIX path."""
    try:
        rel = Path(path).resolve().relative_to(Path(root).resolve())
        return str(rel).replace('\\', '/')
    except ValueError:
        return str(path).replace('\\', '/')

TITLE_RE = re.compile(r'^#[ \t]+(.+?)[ \t]*$', re.M)
STATUS_RE = re.compile(r'^Status:[ \t]*(.+?)[ \t]*$', re.M)
HEAD_BYTES = 8192


NOISE_TOKENS = ('unlocked', 'z library', 'z-lib', 'z lib', '1lib', 'pdf', 'ocr')


def _title_key(text):
    return ' '.join(str(text or '').casefold().split())


def _base_title_key(text):
    """Title key with punctuation and distributor noise removed, not guessed away.

    The AVD manifest calls one book 'Vision_2021_Modern_History_unlocked' while the
    catalog calls it 'Vision_2021_Modern_History'. Both refer to one file: the
    suffix is a distributor marker, not a different edition. Stripping only known
    noise tokens keeps the join checkable and refuses everything else.
    """
    raw = str(text or '').casefold().replace('_', ' ').replace('-', ' ')
    cleaned = re.sub(r'[^a-z0-9 ]+', ' ', raw)
    words = [word for word in cleaned.split() if word not in NOISE_TOKENS]
    return ' '.join(words)


def read_book_md_head(md_path):
    """Return (title, status) from the first lines of a book.md, lossy-safe."""
    try:
        raw = Path(md_path).open('rb').read(HEAD_BYTES)
    except OSError:
        return '', ''
    head = raw.decode('utf-8', errors='replace')
    title = TITLE_RE.search(head)
    status = STATUS_RE.search(head)
    return (title.group(1).strip() if title else ''), (status.group(1).strip() if status else '')


def build_title_index(catalog):
    """Map casefolded trimmed catalog titles to their book_ids."""
    index = {}
    for book_id, book in (catalog or {}).items():
        if not isinstance(book, dict):
            continue
        key = _title_key(book.get('title'))
        if key:
            index.setdefault(key, []).append(str(book_id))
    return index


def sha256_file(path):
    digest = hashlib.sha256()
    try:
        with Path(path).open('rb') as handle:
            for chunk in iter(lambda: handle.read(65536), b''):
                digest.update(chunk)
    except OSError:
        return None
    return digest.hexdigest()


def discover_linked_runs(runs_dir, catalog):
    """Scan runs_dir for <name>/book.md directories not visible through jobs.json.

    Returns (entries, unresolved). Each entry is a dict with book_id, title,
    relative_path, md_path, pages_path, md_status, identity (book_id_exact |
    title_unique), evidence_stamp (book.md mtime), md_sha256 and run_dir.
    Unresolved records the directory name, observed title and refusal reason.
    """
    runs_dir = Path(runs_dir)
    entries = []
    unresolved = []
    if not runs_dir.is_dir():
        return entries, unresolved
    title_index = build_title_index(catalog)
    base_index = {}
    for book_id, book in (catalog or {}).items():
        if not isinstance(book, dict):
            continue
        base_key = _base_title_key(book.get('title'))
        if base_key:
            base_index.setdefault(base_key, []).append(str(book_id))
    catalog_ids = {str(key) for key in (catalog or {})}
    for child in sorted(runs_dir.iterdir()):
        if not child.is_dir():
            continue
        md = child / 'book.md'
        if not md.is_file():
            continue
        # Nested evidence (runs/<book_id>/<job_id>/book.md) is reached through
        # jobs.json elsewhere; only directories that hold book.md directly are
        # linked-run candidates here.
        pages = child / 'pages.json'
        title, md_status = read_book_md_head(md)
        identity = None
        book_id = None
        if child.name in catalog_ids:
            identity = 'book_id_exact'
            book_id = child.name
        else:
            matches = title_index.get(_title_key(title), [])
            unique = sorted(set(matches))
            if not unique:
                base_matches = base_index.get(_base_title_key(title), [])
                base_unique = sorted(set(base_matches))
                if len(base_unique) == 1:
                    unique = base_unique
                    identity = 'title_base_unique'
            if len(unique) == 1:
                identity = identity or 'title_unique'
                book_id = unique[0]
            elif len(unique) > 1:
                unresolved.append(dict(run_dir=str(child), name=child.name, title=title,
                                       reason='title matches ' + str(len(unique)) + ' catalog entries; refusing to guess'))
                continue
            else:
                unresolved.append(dict(run_dir=str(child), name=child.name, title=title,
                                       reason='name is not a catalog book_id and title matches no catalog entry'))
                continue
        book = catalog.get(book_id) or {}
        try:
            stamp = md.stat().st_mtime
        except OSError:
            stamp = 0.0
        entries.append(dict(book_id=str(book_id), title=book.get('title') or title or str(book_id),
                            relative_path=book.get('relative_path') or '',
                            md_path=_repo_relative(md, Path(md).resolve().parents[3]),
                            pages_path=_repo_relative(pages, Path(pages).resolve().parents[3]),
                            language=book.get('language') or 'unknown',
                            md_status=md_status or 'UNREVIEWED', identity=identity,
                            evidence_stamp=float(stamp), md_sha256=sha256_file(md),
                            run_dir=str(child), discovery='linked_run'))
    return entries, unresolved
