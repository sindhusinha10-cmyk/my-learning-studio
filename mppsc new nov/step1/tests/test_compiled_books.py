"""Tests for compiled Step 2 book discovery as Step 1 evidence.

Covers the Step 1 discovery extension:
- a book whose only evidence is runtime/step2/books/<book_id>/book.md is found
  and included when it belongs to the subject being built;
- a compiled book of another subject is excluded from a subject build that does
  not name it explicitly, so subjects cannot leak into each other;
- explicit book_ids still select exactly those books;
- a compiled book without pages.json is kept, marked, and never given an
  invented page locator;
- a shared (legacy) root with no subject and no book_ids scans nothing rather
  than every book in the repository;
- evidence already resolved through jobs.json is not replaced by the compiled
  copy.

Only ASCII hyphens appear in this file. No en dash or em dash.
"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from step1.service import Step1Service, set_db_path_override  # noqa: E402

MODERN = 'history/resource/modern/one.pdf'
POLITY = 'history/resource/polity/one.pdf'


class CompiledStore:
    """Fake store whose storage sits beside a temp runtime/step2 tree."""

    def __init__(self, step0_home, jobs, catalog):
        self.storage = step0_home
        self.jobs = jobs
        self.catalog = catalog

    def read(self, path, fallback=None):
        try:
            return json.loads(Path(path).read_text(encoding='utf-8'))
        except (OSError, ValueError):
            return fallback

    def secrets_snapshot(self):
        return {}


@pytest.fixture(autouse=True)
def isolated_db(tmp_path):
    """Keep the Step 1 node persistence out of the real runtime tree."""
    old = set_db_path_override(tmp_path / 'step1.db')
    yield
    set_db_path_override(old)


def _compiled_book(tmp_path, book_id, title, *, pages=True, markers=2):
    """Write one compiled Step 2 book and return its directory."""
    book_dir = tmp_path / 'step2' / 'books' / book_id
    book_dir.mkdir(parents=True, exist_ok=True)
    lines = ['# ' + title, '', 'Status: GENERATED_UNREVIEWED', '']
    for page in range(1, markers + 1):
        lines.append('## PDF sheet ' + str(page))
        lines.append('# Chapter ' + str(page) + ' of ' + title)
        lines.append('body text')
    (book_dir / 'book.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    if pages:
        (book_dir / 'pages.json').write_text(json.dumps({'page_count': markers, 'pages': [
            {'page': p, 'printed_label': str(p)} for p in range(1, markers + 1)]}), encoding='utf-8')
    return book_dir


def _catalog():
    return {
        'mh1': {'title': 'Modern One', 'relative_path': MODERN, 'language': 'eng'},
        'mh2': {'title': 'Modern Two', 'relative_path': 'history/resource/modern/two.pdf'},
        'pol1': {'title': 'Polity One', 'relative_path': POLITY},
    }


def _service(tmp_path, jobs=None, *, subject='modern-history'):
    store = CompiledStore(tmp_path / 'step0', jobs or {}, _catalog())
    root = tmp_path / 'step1' / subject if subject else Path(tmp_path / 'step1')
    return Step1Service(store, root=root)


def _toc_books(svc):
    payload = json.loads((svc.root / 'toc.json').read_text(encoding='utf-8'))
    return payload['books']


def test_compiled_book_is_discovered_for_its_subject(tmp_path):
    _compiled_book(tmp_path, 'mh1', 'Modern One')
    svc = _service(tmp_path)
    svc._legacy = lambda: []
    svc.build()
    books = _toc_books(svc)
    assert [book['book_id'] for book in books] == ['mh1']
    book = books[0]
    assert book['discovery'] == 'step2_compiled'
    assert book['source_kind'] == 'step2_compiled'
    assert book['page_ledger_present'] is True
    assert book['md_rel'].endswith('book.md')
    assert 'step2' in book['md_rel'] or book['md_rel'] == 'book.md'
    rows = [row for row in json.loads((svc.root / 'toc.json').read_text(encoding='utf-8'))['toc']
            if row['book_id'] == 'mh1']
    assert {row['title'] for row in rows} == {'Chapter 1 of Modern One', 'Chapter 2 of Modern One'}


def test_other_subject_compiled_book_is_excluded_without_explicit_ids(tmp_path):
    _compiled_book(tmp_path, 'mh1', 'Modern One')
    _compiled_book(tmp_path, 'pol1', 'Polity One')
    modern = _service(tmp_path, subject='modern-history')
    modern._legacy = lambda: []
    modern.build()
    assert [book['book_id'] for book in _toc_books(modern)] == ['mh1']
    polity = _service(tmp_path, subject='polity')
    polity._legacy = lambda: []
    polity.build()
    assert [book['book_id'] for book in _toc_books(polity)] == ['pol1']


def test_explicit_book_ids_select_compiled_books(tmp_path):
    _compiled_book(tmp_path, 'mh1', 'Modern One')
    _compiled_book(tmp_path, 'pol1', 'Polity One')
    # A shared root has no subject: explicit ids are the only scope, and they
    # are honoured for compiled books too.
    shared = _service(tmp_path, subject=None)
    shared._legacy = lambda: []
    shared.build(book_ids=['mh1', 'pol1'])
    assert [book['book_id'] for book in _toc_books(shared)] == ['mh1', 'pol1']
    # On a subject root an explicit id wins over the subject scope.
    modern = _service(tmp_path, subject='modern-history')
    modern._legacy = lambda: []
    modern.build(book_ids=['pol1'])
    assert [book['book_id'] for book in _toc_books(modern)] == ['pol1']


def test_missing_pages_json_is_marked_and_never_invented(tmp_path):
    _compiled_book(tmp_path, 'mh2', 'Modern Two', pages=False)
    svc = _service(tmp_path)
    specs = svc._book_specs()
    assert [spec['book_id'] for spec in specs] == ['mh2']
    assert specs[0]['has_pages'] is False
    assert specs[0]['source_kind'] == 'step2_compiled'
    svc._legacy = lambda: []
    svc.build()
    book = _toc_books(svc)[0]
    assert book['book_id'] == 'mh2'
    assert book['page_ledger_present'] is False
    assert any('pages.json is missing' in str(item) for item in book['blockers'])
    rows = [row for row in json.loads((svc.root / 'toc.json').read_text(encoding='utf-8'))['toc']
            if row['book_id'] == 'mh2']
    # Inline PDF sheet markers still locate headings; no number is derived from
    # the absent ledger.
    assert {row['sheet_start'] for row in rows} == {1, 2}


def test_shared_root_without_ids_does_not_dump_every_compiled_book(tmp_path):
    _compiled_book(tmp_path, 'mh1', 'Modern One')
    _compiled_book(tmp_path, 'pol1', 'Polity One')
    shared = _service(tmp_path, subject=None)
    assert shared._book_specs() == []
    with pytest.raises(ValueError):
        shared.build()


def test_job_evidence_is_not_replaced_by_a_compiled_copy(tmp_path):
    run = tmp_path / 'step0' / 'jobs' / 'mh1' / 'job-mh1'
    run.mkdir(parents=True)
    (run / 'book.md').write_text(
        '# Modern One\n\n## PDF sheet 1\n# Job Chapter\nbody\n', encoding='utf-8')
    (run / 'pages.json').write_text(json.dumps({'page_count': 1, 'pages': [
        {'page': 1, 'printed_label': '1'}]}), encoding='utf-8')
    (run / 'state.json').write_text(json.dumps({'status': 'COMPLETED', 'md_ready': True}),
                                    encoding='utf-8')
    _compiled_book(tmp_path, 'mh1', 'Modern One')
    jobs = {'j1': {'id': 'j1', 'book_id': 'mh1', 'run_dir': str(run), 'created_at': '2026-01-01'}}
    svc = _service(tmp_path, jobs)
    specs = svc._book_specs()
    assert len(specs) == 1
    assert specs[0]['source_kind'] == 'step0_run'
    assert specs[0]['md_path'] == str(run / 'book.md')
    svc._legacy = lambda: []
    svc.build()
    assert _toc_books(svc)[0]['discovery'] == 'job'


def test_uncatalogued_compiled_directory_is_disclosed_not_guessed(tmp_path):
    _compiled_book(tmp_path, 'unknown-book', 'Mystery Book')
    svc = _service(tmp_path)
    assert svc._book_specs() == []
    assert [row['book_id'] for row in svc.compiled_unresolved] == ['unknown-book']
    assert 'not a catalog book_id' in svc.compiled_unresolved[0]['reason']


def test_subject_root_build_excludes_another_subjects_step0_job(tmp_path):
    """The Step 0 evidence is shared by every subject root and must be scoped."""
    polity_run = tmp_path / 'step0' / 'jobs' / 'pol1' / 'job-pol1'
    polity_run.mkdir(parents=True)
    (polity_run / 'book.md').write_text(
        '# Polity One\n\n## PDF sheet 1\n# Polity Chapter\nbody\n', encoding='utf-8')
    (polity_run / 'pages.json').write_text(json.dumps({'page_count': 1, 'pages': [
        {'page': 1, 'printed_label': '1'}]}), encoding='utf-8')
    (polity_run / 'state.json').write_text(json.dumps({'status': 'COMPLETED', 'md_ready': True}),
                                           encoding='utf-8')
    _compiled_book(tmp_path, 'mh1', 'Modern One')
    jobs = {'j1': {'id': 'j1', 'book_id': 'pol1', 'run_dir': str(polity_run), 'created_at': '2026-01-01'}}
    modern = _service(tmp_path, jobs, subject='modern-history')
    assert [spec['book_id'] for spec in modern._book_specs()] == ['mh1']
    # The legacy shared root keeps the unscoped Step 0 view when no subject is
    # declared; compiled books still need an explicit scope, as above.
    shared = _service(tmp_path, jobs, subject=None)
    assert [spec['book_id'] for spec in shared._book_specs()] == ['pol1']
    # An explicit scope always wins over the root's subject.
    assert [spec['book_id'] for spec in modern._book_specs(book_ids=['pol1'])] == ['pol1']
