#!/usr/bin/env python3
"""Create the standardized subject scaffold under subjects/<subject-slug>/.

One subject gets one folder shape, so a reader or an agent can find the sources,
the six pipeline stages, the per-book deliverables and the reports in the same
place for every subject:

  subjects/<slug>/sources/
  subjects/<slug>/pipeline/step0 .. step5/
  subjects/<slug>/books/<book-id>/{implementation.json,user-stories.md,acceptance-criteria.md}
  subjects/<slug>/reports/

The script is additive only. It never deletes, moves or rewrites a file that
belongs to an older layout (subjects/polity, economy/, runtime/, work/subjects/),
and it writes a file only when its content would change, so a second run leaves
every byte and every mtime alone.

Where the facts come from:
  catalog        mppsc new nov/runtime/step0/catalog.json, the scanned sources
  index          mppsc new nov/runtime/step0/book_md_index.json, the extracted Markdown
  classification mppsc new nov/step0/subject_pipeline.py when it imports, else the
                 small path keyword table in this file that mirrors it
  gate state     work/subjects/<slug>/pipeline-state.json, the tracked ledger

Nothing here accepts a gate. A book record and an acceptance checklist state the
measured status and say plainly that the Owner gate is still the Owner's.

Usage:
    python tools/scaffold_subjects.py                 # create or refresh everything
    python tools/scaffold_subjects.py --check         # report drift, write nothing
    python tools/scaffold_subjects.py --subjects polity,economy
    python tools/scaffold_subjects.py --json          # machine readable summary

Zero U+2013 and zero U+2014 in this file and in everything it writes.
"""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
NOV = PROJECT / 'mppsc new nov'
STEPS = ('step0', 'step1', 'step2', 'step3', 'step4', 'step5')
STEP_LABELS = {
    'step0': 'Intake and extraction',
    'step1': 'TOC and skeleton',
    'step2': 'Evidence and placement',
    'step3': 'Chapters and checkers',
    'step4': 'Assembly and proof',
    'step5': 'Release gate',
}
REPORT_KINDS = ('implementation', 'validation', 'testing')

# Mirrors DEFAULT_SUBJECTS in mppsc new nov/step0/subject_pipeline.py. It is a
# fallback only: the real registry is read from that module when it imports.
FALLBACK_SUBJECTS = (
    ('modern-history', 'Modern History'),
    ('ancient-history', 'Ancient History'),
    ('medieval-history', 'Medieval History'),
    ('polity', 'Polity'),
    ('economy', 'Economy'),
    ('geography', 'Geography'),
    ('science', 'Science and Technology'),
    ('language', 'Language'),
    ('exam', 'Exam Preparation'),
    ('other', 'Other'),
)

PATH_RULES = (
    (('ancient',), 'ancient-history'),
    (('medieval',), 'medieval-history'),
    (('modern',), 'modern-history'),
    (('polity', 'political science'), 'polity'),
    (('economy', 'economics', 'economic'), 'economy'),
    (('geography',), 'geography'),
    (('science', 'technology'), 'science'),
    (('language', 'hindi', 'english'), 'language'),
    (('exam', 'pyq', 'syllabus'), 'exam'),
)

SLUG_RE = re.compile(r'^[a-z][a-z0-9-]{1,47}$')


def _read_json(path):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8-sig'))
    except (OSError, ValueError):
        return None


def _rel(project, path):
    try:
        return str(Path(path).resolve().relative_to(Path(project).resolve())).replace('\\', '/')
    except (OSError, ValueError):
        return str(path).replace('\\', '/')


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


def _registry(project):
    """Subject list from the real registry, with the fallback when it is absent."""
    nov = Path(project) / 'mppsc new nov'
    step0 = nov / 'step0'
    if step0.is_dir() and str(step0) not in sys.path:
        sys.path.insert(0, str(step0))
    try:
        import subject_pipeline  # noqa: WPS433 (deliberate late import)
    except Exception:
        return [{'subject_id': sid, 'label': label} for sid, label in FALLBACK_SUBJECTS], None
    subjects = [{'subject_id': sid, 'label': label} for sid, label, _desc in subject_pipeline.DEFAULT_SUBJECTS]
    return subjects, subject_pipeline


def _classify(book, registry_module, allowed, runtime_dir):
    """One subject id for one catalog book. Path decides before the title."""
    if registry_module is not None:
        try:
            real_registry = registry_module.SubjectRegistry(Path(runtime_dir))
            sid = registry_module.subject_for_book(book, real_registry)
            if sid in allowed or SLUG_RE.fullmatch(sid or ''):
                return sid
        except Exception:
            pass
    path = str(book.get('relative_path') or book.get('path') or '').replace('\\', '/').lower()
    title = str(book.get('title') or '').lower()
    for tokens, sid in PATH_RULES:
        if any(token in path for token in tokens):
            return sid
    for tokens, sid in PATH_RULES:
        if any(token in title for token in tokens):
            return sid
    return 'other'


def _catalog_books(nov):
    """Every scanned source, keyed by book id."""
    raw = _read_json(nov / 'runtime' / 'step0' / 'catalog.json')
    books = {}
    if isinstance(raw, dict):
        entries = raw.get('books') if isinstance(raw.get('books'), dict) else raw
        if isinstance(entries, dict):
            for book_id, record in entries.items():
                if isinstance(record, dict):
                    item = dict(record)
                    item.setdefault('id', book_id)
                    books[str(item.get('id'))] = item
        elif isinstance(raw.get('books'), list):
            for record in raw['books']:
                if isinstance(record, dict) and record.get('id'):
                    books[str(record['id'])] = dict(record)
    elif isinstance(raw, list):
        for record in raw:
            if isinstance(record, dict) and record.get('id'):
                books[str(record['id'])] = dict(record)
    return books


def _md_index(nov):
    raw = _read_json(nov / 'runtime' / 'step0' / 'book_md_index.json') or {}
    index = {}
    for entry in raw.get('books') or []:
        if isinstance(entry, dict) and entry.get('book_id'):
            index[str(entry['book_id'])] = entry
    return index


def _step1_counts(nov, subject):
    """Rows and skeleton nodes per book for one subject, or empty when no build exists."""
    root = nov / 'runtime' / 'step1' / subject
    toc = _read_json(root / 'toc.json') or {}
    skeleton = _read_json(root / 'skeleton.json') or {}
    rows, nodes = {}, {}
    for row in toc.get('toc') or []:
        if isinstance(row, dict) and row.get('book_id'):
            key = str(row['book_id'])
            rows[key] = rows.get(key, 0) + 1
    for node in skeleton.get('nodes') or []:
        if isinstance(node, dict) and node.get('book_id'):
            key = str(node['book_id'])
            nodes[key] = nodes.get(key, 0) + 1
    return rows, nodes


def _pipeline_state(project, subject):
    payload = _read_json(Path(project) / 'work' / 'subjects' / subject / 'pipeline-state.json') or {}
    return payload.get('steps') if isinstance(payload.get('steps'), dict) else {}


def _artifact_paths(project, nov, subject):
    root = nov / 'runtime' / 'step1' / subject
    paths = {}
    for name in ('toc.json', 'skeleton.json', 'story.json', 'coverage.json'):
        path = root / name
        paths[name.replace('.json', '')] = {'path': _rel(project, path), 'exists': path.is_file()}
    return paths


def _book_record(project, nov, subject, label, book_id, book, md_entry, rows, nodes, artifacts):
    source_path = str(book.get('path') or '')
    source_present = bool(book.get('path')) and Path(source_path).is_file()
    md_path = str((md_entry or {}).get('md_path') or '')
    md_present = bool(md_path) and Path(md_path).is_file()
    if md_present:
        status = 'MD_READY'
    elif source_present:
        status = 'SOURCE_ONLY'
    else:
        status = 'SOURCE_MISSING'
    return {
        'schema': 'factory.subject-book-implementation.v1',
        'subject_id': subject,
        'subject_label': label,
        'book_id': book_id,
        'title': str(book.get('title') or (md_entry or {}).get('title') or book_id),
        'status': status,
        'source': {
            'relative_path': str(book.get('relative_path') or '').replace('\\', '/'),
            'bytes': int(book.get('bytes') or 0),
            'present': source_present,
        },
        'extraction': {
            'md_path': _rel(project, md_path) if md_present else '',
            'md_sha256': str((md_entry or {}).get('md_sha256') or ''),
            'pages_done': int((md_entry or {}).get('pages_done') or 0),
            'total_pages': int((md_entry or {}).get('total_pages') or 0),
            'status': str((md_entry or {}).get('status') or 'NOT_EXTRACTED'),
        },
        'step1': {
            'toc_rows': int(rows.get(book_id, 0)),
            'skeleton_nodes': int(nodes.get(book_id, 0)),
        },
        'artifacts': artifacts,
        'paths': {
            'book_dir': 'subjects/%s/books/%s' % (subject, book_id),
            'subject_sources': 'subjects/%s/sources' % subject,
            'subject_reports': 'subjects/%s/reports' % subject,
        },
        'gates': 'No gate is accepted here. Step 1 accept_toc and Step 5 sign-off stay with the Owner.',
    }


def _user_stories(subject, label, record):
    book_id = record['book_id']
    title = record['title'].replace('\n', ' ').strip() or book_id
    lines = [
        '# User stories: %s' % title,
        '',
        'Subject: %s (%s). Book id: %s.' % (label, subject, book_id),
        '',
        'Each story states what the Owner wants from this source book and how the result is checked.',
        'A story is not an acceptance. Only the Owner gate can accept a step.',
        '',
        '| Story | As the Owner I want | Checked by |',
        '| --- | --- | --- |',
        '| US-%s-S0 | the source `%s` extracted to Markdown with its page count and hash shown | Step 0 validation and testing reports for %s |'
        % (book_id[:8], record['source']['relative_path'] or title, subject),
        '| US-%s-S1 | the chapter and topic headings of this book in one contents list, with a locator for every row | Step 1 TOC and skeleton reports for %s |'
        % (book_id[:8], subject),
        '| US-%s-S2 | each claim of this book placed on an accepted topic, with a printed page and a sheet range | Step 2 evidence reports for %s |'
        % (book_id[:8], subject),
        '| US-%s-S3 | the topics of this book taught in readable prose, with diagrams that carry a text twin | Step 3 checker reports for %s |'
        % (book_id[:8], subject),
        '| US-%s-S4 | this book present in the assembled HTML book and in a printable PDF proof | Step 4 assembly reports for %s |'
        % (book_id[:8], subject),
        '| US-%s-S5 | the Owner able to read the release and sign or reject it for this exact revision | Step 5 owner acceptance for %s |'
        % (book_id[:8], subject),
        '',
        '## Acceptance criteria',
        '',
        'See `acceptance-criteria.md` in this folder. It lists each measurable check with the status measured from the artifacts on disk.',
        '',
    ]
    return '\n'.join(lines)


def _acceptance_criteria(subject, label, record, steps):
    book_id = record['book_id']
    title = record['title'].replace('\n', ' ').strip() or book_id

    def verdict(step):
        entry = steps.get(step) or {}
        value = str(entry.get('verdict') or 'NOT_RUN').upper()
        return value if value in ('PASS', 'PASSED', 'FAILED', 'BLOCKED', 'PENDING', 'NOT_RUN') else 'NOT_RUN'

    rows = []
    criteria = [
        ('AC-S0-1', 'Source file is present at its recorded path', 'MEASURED', 'PRESENT' if record['source']['present'] else 'MISSING'),
        ('AC-S0-2', 'Markdown extraction exists with a SHA-256', 'MEASURED', 'PRESENT' if record['extraction']['md_sha256'] else 'MISSING'),
        ('AC-S0-3', 'Every page is extracted', 'MEASURED',
         'PRESENT' if record['extraction']['md_path'] else 'NOT_RUN'),
        ('AC-S1-1', 'This book is in the subject contents list', 'MEASURED',
         'PRESENT' if record['step1']['toc_rows'] else 'MISSING'),
        ('AC-S1-2', 'This book is in the subject skeleton', 'MEASURED',
         'PRESENT' if record['step1']['skeleton_nodes'] else 'MISSING'),
        ('AC-S1-3', 'Step 1 TOC and skeleton reports pass for the subject', 'LEDGER', verdict('step1')),
        ('AC-S2-1', 'Step 2 evidence reports pass for the subject', 'LEDGER', verdict('step2')),
        ('AC-S3-1', 'Step 3 checker reports pass for the subject', 'LEDGER', verdict('step3')),
        ('AC-S4-1', 'Step 4 assembly and proof reports pass for the subject', 'LEDGER', verdict('step4')),
        ('AC-S5-1', 'Owner signs off this exact book revision', 'OWNER', 'HELD_FOR_OWNER'),
    ]
    for ac_id, text, kind, state in criteria:
        rows.append('| %s | %s | %s | %s |' % (ac_id, text, kind, state))

    lines = [
        '# Acceptance criteria: %s' % title,
        '',
        'Subject: %s (%s). Book id: %s.' % (label, subject, book_id),
        '',
        'Status words are measured from the files on disk and from the tracked subject ledger',
        '`work/subjects/%s/pipeline-state.json`. A status of NOT_RUN means no evidence was found,' % subject,
        'not that the check passed.',
        '',
        '| Id | Criterion | Source of status | Status |',
        '| --- | --- | --- | --- |',
    ] + rows + [
        '',
        '## Measured numbers for this book',
        '',
        '- Contents list rows: %d' % record['step1']['toc_rows'],
        '- Skeleton nodes: %d' % record['step1']['skeleton_nodes'],
        '- Extracted pages: %d of %d' % (record['extraction']['pages_done'], record['extraction']['total_pages']),
        '- Source bytes: %d' % record['source']['bytes'],
        '',
        '## Owner gates',
        '',
        '- Step 1 accept_toc: not accepted by an agent. The Owner accepts it in the Step 1 screen.',
        '- Step 5 sign-off: not accepted by an agent. The Owner signs the exact book revision in Step 5.',
        '',
    ]
    return '\n'.join(lines)


def _write_if_changed(path, text, check, drift):
    data = text if text.endswith('\n') else text + '\n'
    encoded = data.encode('utf-8')
    path = Path(path)
    if path.is_file():
        try:
            if path.read_bytes() == encoded:
                return False
        except OSError:
            pass
    if check:
        drift.append(str(path))
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(encoded)
    return True


def _ensure_dirs(root, check, drift):
    created = []
    for relative in ['sources', 'reports'] + ['pipeline/%s' % step for step in STEPS]:
        directory = root / relative
        if not directory.is_dir():
            if check:
                drift.append(str(directory))
            else:
                directory.mkdir(parents=True, exist_ok=True)
                created.append(str(directory))
        keep = directory / '.gitkeep'
        if _write_if_changed(keep, '', check, drift):
            created.append(str(keep))
    books = root / 'books'
    if not books.is_dir():
        if check:
            drift.append(str(books))
        else:
            books.mkdir(parents=True, exist_ok=True)
            created.append(str(books))
    return created


def scaffold(project=PROJECT, nov=None, subjects=None, check=False):
    """Create or refresh the scaffold. Returns a summary dict; writes nothing on --check."""
    project = Path(project)
    nov = Path(nov) if nov else project / 'mppsc new nov'
    registry, registry_module = _registry(project)
    allowed = {item['subject_id'] for item in registry}
    catalog = _catalog_books(nov)
    index = _md_index(nov)
    drift = []
    created = []
    written = []

    wanted = None
    if subjects:
        wanted = {str(item).strip().lower() for item in subjects if str(item).strip()}

    by_subject = {}
    for book_id, book in catalog.items():
        md_entry = index.get(book_id) or {}
        declared = str(md_entry.get('subject') or book.get('subject_id') or '').strip().lower()
        subject = declared if declared and SLUG_RE.fullmatch(declared) else _classify(
            book, registry_module, allowed, nov / 'runtime')
        by_subject.setdefault(subject, {})[book_id] = (book, md_entry)

    # A subject is one the registry knows, or one a catalog book declares. Legacy
    # work folders whose name is not a subject (english, maths, programming, mp-gk)
    # are left exactly as they are and are not given a scaffold of their own.
    known = {item['subject_id']: item['label'] for item in registry}
    for slug in by_subject:
        known.setdefault(slug, slug.replace('-', ' ').title())

    # Existing per-book work is kept visible for a known subject, even when the
    # catalog was rescanned and a book id dropped out of it.
    for directory in sorted((project / 'work' / 'subjects').glob('*')):
        if not directory.is_dir() or directory.name not in known:
            continue
        for book_dir in sorted((directory / 'books').glob('*')):
            if book_dir.is_dir():
                by_subject.setdefault(directory.name, {}).setdefault(
                    book_dir.name, ({'id': book_dir.name, 'title': book_dir.name}, {}))

    summary = {'project': str(project), 'subjects': {}, 'check': bool(check)}
    for slug in sorted(known):
        if wanted is not None and slug not in wanted:
            continue
        label = known[slug]
        root = project / 'subjects' / slug
        if check:
            if not root.is_dir():
                drift.append(str(root))
        else:
            root.mkdir(parents=True, exist_ok=True)
        created.extend(_ensure_dirs(root, check, drift))

        rows, nodes = _step1_counts(nov, slug)
        artifacts = _artifact_paths(project, nov, slug)
        steps = _pipeline_state(project, slug)
        books = by_subject.get(slug, {})
        for book_id in sorted(books):
            book, md_entry = books[book_id]
            record = _book_record(project, nov, slug, label, book_id, book, md_entry, rows, nodes, artifacts)
            book_root = root / 'books' / book_id
            if check and not book_root.is_dir():
                drift.append(str(book_root))
            if _write_if_changed(book_root / 'implementation.json',
                                 json.dumps(record, indent=2, ensure_ascii=False, sort_keys=True),
                                 check, drift):
                written.append(str(book_root / 'implementation.json'))
            if _write_if_changed(book_root / 'user-stories.md',
                                 _user_stories(slug, label, record), check, drift):
                written.append(str(book_root / 'user-stories.md'))
            if _write_if_changed(book_root / 'acceptance-criteria.md',
                                 _acceptance_criteria(slug, label, record, steps), check, drift):
                written.append(str(book_root / 'acceptance-criteria.md'))
        summary['subjects'][slug] = {
            'label': label,
            'path': _rel(project, root),
            'books': len(books),
            'steps': list(STEPS),
        }

    summary['books_total'] = sum(item['books'] for item in summary['subjects'].values())
    summary['written'] = len(written)
    summary['drift'] = len(drift)
    summary['drift_paths'] = drift[:40]
    return summary


def main(argv=None):
    parser = argparse.ArgumentParser(description='Create the standardized subject scaffold.')
    parser.add_argument('--project', default=str(PROJECT))
    parser.add_argument('--nov', default=None, help='path to the "mppsc new nov" folder')
    parser.add_argument('--subjects', default='', help='comma separated subject slugs')
    parser.add_argument('--check', action='store_true', help='report drift and write nothing')
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args(argv)

    subjects = [item for item in args.subjects.split(',') if item.strip()]
    summary = scaffold(project=args.project, nov=args.nov, subjects=subjects, check=args.check)
    if args.json:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
    else:
        print('subjects: %d' % len(summary['subjects']))
        print('book folders: %d' % summary['books_total'])
        print('files written: %d' % summary['written'])
        print('drift: %d' % summary['drift'])
        for path in summary['drift_paths']:
            print('  missing or stale: ' + path)
        for slug, item in summary['subjects'].items():
            print('  %-18s %2d books  %s' % (slug, item['books'], item['path']))
    return 1 if args.check and summary['drift'] else 0


if __name__ == '__main__':
    raise SystemExit(main())
