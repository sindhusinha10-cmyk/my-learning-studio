"""Tests for linked run directory discovery and pages-optional Step 1 evidence.

Covers the Step 1 rebuild rules:
- runtime/step0/runs/<name>/book.md is completed extraction evidence when the
  name resolves as a catalog book_id or its heading joins uniquely to one
  catalog title; unresolved directories are disclosed, never guessed.
- pages.json is optional. A missing ledger is disclosed and never replaced by
  invented page numbers; only inline '## PDF sheet' markers already present in
  book.md can locate headings.
- Newest evidence wins and duplicate book_ids cannot appear.
"""
import json
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from step1.service import Step1Service
from step0.linked_runs import discover_linked_runs


def _write_job_run(base, book_id, *, md=True, pages=True, status='COMPLETED', marker_pages=2):
    run = base / 'jobs' / book_id / ('job-' + book_id)
    run.mkdir(parents=True, exist_ok=True)
    if md:
        lines = []
        for page in range(1, marker_pages + 1):
            lines.append('## PDF sheet ' + str(page))
            lines.append('# Chapter ' + str(page) + ' of ' + book_id)
            lines.append('body text')
        (run / 'book.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    if pages:
        (run / 'pages.json').write_text(json.dumps({'page_count': marker_pages, 'pages': [
            {'page': p, 'printed_label': str(p)} for p in range(1, marker_pages + 1)]}), encoding='utf-8')
    (run / 'state.json').write_text(json.dumps({'status': status, 'md_ready': md}), encoding='utf-8')
    return run


class LinkedStore:
    """Fake store whose storage points at a temp step0 home."""

    def __init__(self, home, jobs, catalog):
        self.storage = home
        self.jobs = jobs
        self.catalog = catalog

    def read(self, path, fallback=None):
        try:
            return json.loads(Path(path).read_text(encoding='utf-8'))
        except (OSError, ValueError):
            return fallback

    def secrets_snapshot(self):
        return {}


def _home(tmp_path):
    home = tmp_path / 'step0'
    (home / 'runs').mkdir(parents=True)
    return home


def _linked_dir(home, name, title, *, pages=False, mtime=None):
    run = home / 'runs' / name
    run.mkdir(parents=True, exist_ok=True)
    (run / 'book.md').write_text(
        '# ' + title + '\n\nStatus: GENERATED_UNREVIEWED\n\n## PDF sheet 1\n# Alpha Section\nbody\n'
        '## PDF sheet 2\n# Beta Section\nbody\n', encoding='utf-8')
    if pages:
        (run / 'pages.json').write_text(json.dumps({'page_count': 2, 'pages': [
            {'page': 1, 'printed_label': None}, {'page': 2, 'printed_label': None}]}), encoding='utf-8')
    if mtime is not None:
        os.utime(run / 'book.md', (mtime, mtime))
    return run


def test_exact_id_linked_run_is_discovered(tmp_path):
    home = _home(tmp_path)
    _linked_dir(home, 'a' * 24, 'Whatever Heading')
    catalog = {'a' * 24: {'title': 'Catalog Title', 'relative_path': 'history/x.pdf'}}
    svc = Step1Service(LinkedStore(home, {}, catalog))
    rows = svc.inventory()
    assert [r['book_id'] for r in rows] == ['a' * 24]
    assert rows[0]['discovery'] == 'linked_run'
    assert rows[0]['has_pages'] is False


def test_unique_title_join_and_no_duplicate_ids(tmp_path):
    home = _home(tmp_path)
    _write_job_run(home, 'b1', md=True, pages=True)
    catalog = {'b1': {'title': 'Book One', 'relative_path': 'history/b1.pdf'}}
    # A linked directory with a DIFFERENT name but the same title must resolve to
    # the same catalog book and must not create a duplicate book_id.
    _linked_dir(home, 'c' * 24, 'Book One', mtime=1_500_000_000)
    svc = Step1Service(LinkedStore(home, {
        'j1': {'id': 'j1', 'book_id': 'b1', 'run_dir': str(home / 'jobs' / 'b1' / ('job-b1')),
               'created_at': '2026-01-01'},
    }, catalog))
    rows = svc.inventory()
    assert [r['book_id'] for r in rows] == ['b1']
    # Job evidence keeps the pages.json ledger and wins over the older-timestamped
    # linked candidate.
    assert rows[0]['has_pages'] is True


def test_ambiguous_title_is_refused_and_disclosed(tmp_path):
    home = _home(tmp_path)
    _linked_dir(home, 'd' * 24, 'Shared Title')
    catalog = {
        'e' * 24: {'title': 'Shared Title', 'relative_path': 'history/one.pdf'},
        'f' * 24: {'title': 'shared title', 'relative_path': 'history/two.pdf'},
    }
    svc = Step1Service(LinkedStore(home, {}, catalog))
    assert svc.inventory() == []
    assert len(svc.linked_unresolved) == 1
    assert 'refusing to guess' in svc.linked_unresolved[0]['reason']


def test_newest_ledgerless_evidence_wins(tmp_path):
    home = _home(tmp_path)
    job_run = _write_job_run(home, 'b1', md=True, pages=True)
    old = job_run / 'book.md'
    os.utime(old, (1_600_000_000, 1_600_000_000))
    _linked_dir(home, 'g' * 24, 'Book One', mtime=1_800_000_000)
    catalog = {'b1': {'title': 'Book One', 'relative_path': 'history/b1.pdf'}}
    svc = Step1Service(LinkedStore(home, {
        'j1': {'id': 'j1', 'book_id': 'b1', 'run_dir': str(job_run), 'created_at': '2020-09-13'},
    }, catalog))
    rows = svc.inventory()
    # The linked push carries no ledger, so the newest candidate with BOTH
    # artifacts wins: a ledgerless push must not erase a complete ledger.
    assert rows[0]['has_pages'] is True
    assert rows[0]['discovery'] == 'job'


def test_ledgerless_build_uses_markers_and_discloses(tmp_path):
    home = _home(tmp_path)
    _linked_dir(home, 'h' * 24, 'Ledgerless Book')
    catalog = {'h' * 24: {'title': 'Ledgerless Book', 'relative_path': 'history/h.pdf'}}
    svc = Step1Service(LinkedStore(home, {}, catalog), root=tmp_path / 'step1')
    svc._legacy = lambda: []
    state = svc.build()
    assert state['acceptance_status'] == 'PENDING_M4_REVIEW'
    toc = json.loads((tmp_path / 'step1' / 'toc.json').read_text(encoding='utf-8'))
    rows = [r for r in toc['toc'] if r['book_id'] == 'h' * 24]
    by_title = {r['title']: r for r in rows}
    # Marker-derived sheets are used only because they are visible in book.md.
    assert by_title['Alpha Section']['sheet_start'] == 1
    assert by_title['Alpha Section']['sheet_end'] == 1
    assert by_title['Alpha Section']['printed_label'] is None
    assert by_title['Alpha Section']['status'] == 'COVERED'
    book = [b for b in toc['books'] if b['book_id'] == 'h' * 24][0]
    assert any('pages.json is missing' in str(item) for item in book['blockers'])
    assert book['page_ledger_present'] is False
    assert book['discovery'] == 'linked_run'
    validation = svc.validate()
    joined = ' '.join(validation['limitations'])
    assert 'pages.json is missing' in joined
    assert svc.linked_unresolved == []


def test_markerless_ledgerless_headings_stay_gap(tmp_path):
    home = _home(tmp_path)
    run = home / 'runs' / ('i' * 24)
    run.mkdir(parents=True)
    (run / 'book.md').write_text('# Plain Book\n\n## First Heading\nbody\n## Second Heading\nbody\n',
                                 encoding='utf-8')
    catalog = {'i' * 24: {'title': 'Plain Book', 'relative_path': 'history/i.pdf'}}
    result = discover_linked_runs(home / 'runs', catalog)[0]
    assert [r['book_id'] for r in result] == ['i' * 24]
    svc = Step1Service(LinkedStore(home, {}, catalog), root=tmp_path / 'step1')
    svc._legacy = lambda: []
    state = svc.build()
    assert all(n['status'] == 'GAP' for n in state['nodes'])
    assert all(not n.get('source_map') for n in state['nodes'])
    toc = json.loads((tmp_path / 'step1' / 'toc.json').read_text(encoding='utf-8'))
    gaps = [g for g in toc['gaps'] if 'pages.json' in str(g.get('detail', ''))]
    assert gaps


def test_skeleton_nodes_carry_explicit_kind(tmp_path):
    home = _home(tmp_path)
    _write_job_run(home, 'b1', md=True, pages=True)
    catalog = {'b1': {'title': 'Book One', 'relative_path': 'history/b1.pdf'}}
    svc = Step1Service(LinkedStore(home, {
        'j1': {'id': 'j1', 'book_id': 'b1', 'run_dir': str(home / 'jobs' / 'b1' / ('job-b1')),
               'created_at': '2026-01-01'},
    }, catalog), root=tmp_path / 'step1')
    svc._legacy = lambda: []
    state = svc.build()
    kinds = {n['kind'] for n in state['nodes']}
    assert kinds and kinds <= {'SOURCE_DERIVED', 'GAP_CANDIDATE', 'CANONICAL_TOPIC',
                               'LEGACY_REFERENCE', 'AI_DRAFT'}
    for row in state['c1_checklist']:
        if row['id'] == 'C1-06':
            assert row['verdict'] == 'PASS'
