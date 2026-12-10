"""Discovery of compiled Step 2 books as Step 1 evidence.

Step 0 records extraction evidence in jobs.json and in runtime/step0/runs.
Step 2 keeps one compiled copy per book in runtime/step2/books/<book_id>/ with
book.md, pages.json and the placement side files. For several subjects those
compiled copies are the evidence the Owner means by the corpus, yet Step 1 saw
only the few books that jobs.json or a linked Step 0 run directory still knew
about, because nothing in the service read runtime/step2/books.

This module lists those compiled books deterministically:

1. The directory name must be a catalog book_id. Nothing is matched by fuzzy
   title similarity, so a renamed directory is skipped and disclosed.
2. book.md must exist. A directory without it carries no readable evidence and
   no entry is invented for it.
3. Selection is scoped, never global. Explicit book_ids select exactly those
   books. Otherwise each candidate's own catalogued source path decides its
   subject and only the requested subject's books are returned. A scan with
   neither scope returns nothing, so one subject's books cannot leak into
   another subject's build.

pages.json is optional here. A compiled book without a page ledger is still
returned, so Step 1 discloses the absent ledger and never invents a page
locator; the caller decides how to mark it.

The subject classifier and the book.md readers are the repository's existing
ones (step0.subject_pipeline.subject_for_book, with
step0.subject_reports.slug_for_relative_path as the narrower fallback, and
step0.linked_runs for the heading and hash helpers). No second taxonomy is
introduced here.

Only the Python standard library is used. No en dash (U+2013) or em dash
(U+2014) appears in this file.
"""
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
if str(PROJECT) not in sys.path:
    sys.path.insert(0, str(PROJECT))

try:
    from step0.linked_runs import read_book_md_head, sha256_file
except ImportError:  # pragma: no cover - flat import when only step1 is importable
    from linked_runs import read_book_md_head, sha256_file

SOURCE_KIND = 'step2_compiled'


def book_subject(book, registry=None):
    """Subject slug of one catalog book, derived from its catalogued source path.

    subject_pipeline.subject_for_book is the canonical classifier: it honours an
    explicit subject_id binding, then path tokens, then a registered subject
    folder name. subject_reports.slug_for_relative_path is the narrower
    path-only classifier the server uses when no registry is at hand, so it is
    only the fallback. Both read the catalogued relative path; neither is given
    a hardcoded book id or title here.
    """
    entry = book if isinstance(book, dict) else {}
    if registry is not None:
        try:
            from step0.subject_pipeline import subject_for_book
            resolved = subject_for_book(entry, registry)
        except Exception:
            resolved = None
        if resolved:
            return resolved
    try:
        from step0.subject_reports import slug_for_relative_path
    except ImportError:
        return None
    try:
        return slug_for_relative_path(entry.get('relative_path') or entry.get('path') or '')
    except Exception:
        return None


def discover_compiled_books(books_dir, catalog, subject=None, book_ids=None, registry=None):
    """Scan <books_dir>/<book_id>/book.md and return (entries, skipped).

    books_dir is the runtime/step2/books directory of the store being read, so a
    test or a sibling store never reaches this host's real evidence.

    Selection scope is required: an explicit book_ids iterable, or a subject
    slug that each candidate's catalogued source path must resolve to. With
    neither, the result is empty rather than every book in the repository.

    Each entry carries book_id, title, relative_path, md_path, pages_path,
    language, md_status, identity, evidence_stamp, md_sha256, book_dir,
    discovery and source_kind. has_pages is deliberately not set here: the
    service sets it from the real file check at the single place that already
    discloses an absent page ledger.
    """
    entries = []
    skipped = []
    if not books_dir:
        return entries, skipped
    books_dir = Path(books_dir)
    if not books_dir.is_dir():
        return entries, skipped
    wanted = {str(item) for item in book_ids} if book_ids else None
    slug = str(subject or '').strip() or None
    if wanted is None and slug is None:
        return entries, skipped
    catalog = catalog if isinstance(catalog, dict) else {}
    for child in sorted(books_dir.iterdir()):
        if not child.is_dir():
            continue
        md = child / 'book.md'
        if not md.is_file():
            continue
        book = catalog.get(child.name)
        if not isinstance(book, dict):
            skipped.append(dict(book_id=child.name, book_dir=str(child),
                                reason='directory name is not a catalog book_id; refusing to guess'))
            continue
        if wanted is not None:
            if child.name not in wanted:
                continue
        elif book_subject(book, registry) != slug:
            continue
        pages = child / 'pages.json'
        title, md_status = read_book_md_head(md)
        try:
            stamp = float(md.stat().st_mtime)
        except OSError:
            stamp = 0.0
        entries.append(dict(book_id=str(child.name),
                            title=book.get('title') or title or str(child.name),
                            relative_path=book.get('relative_path') or '',
                            md_path=str(md),
                            pages_path=str(pages),
                            language=book.get('language') or 'unknown',
                            md_status=md_status or 'UNREVIEWED',
                            identity='book_id_exact',
                            evidence_stamp=stamp,
                            md_sha256=sha256_file(md),
                            book_dir=str(child),
                            run_dir='',
                            discovery=SOURCE_KIND,
                            source_kind=SOURCE_KIND))
    return entries, skipped
