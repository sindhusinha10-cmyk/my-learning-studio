"""Contract tests for GET /api/v2/subjects/{slug}/step1/evidence.

The endpoint is read-only: it serves the real Step 1 artifacts on disk
(runtime/step1/<slug>/coverage.json + toc.json), the Step 0 book.md passages
they point at, and the CA-tagging blueprint. These tests build a throwaway
repo layout under pytest tmp_path, so the real runtime tree is never touched.

Covered here:
- coverage KPIs mapped from coverage.json totals
- a coverage unit linked to its matched TOC node
- a TOC node's line_range and evidence excerpt computed from book.md
- the CA applicable count from blueprint-ca-tagging.json (and null when absent)
- 400 for an invalid slug, 404 for an unknown subject
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

# step0 on sys.path so db_store / routers import without packaging the tree.
STEP0_DIR = Path(__file__).resolve().parents[1]
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

from db_store import FactoryDBStore  # noqa: E402


@pytest.fixture()
def store(tmp_path, monkeypatch):
    """Isolated SQLite store; env is cleared so no Postgres backend is picked up."""
    monkeypatch.delenv('NEON_DATABASE_URL', raising=False)
    monkeypatch.delenv('DATABASE_URL', raising=False)
    monkeypatch.delenv('FACTORY_ALLOW_DRIVE_SYNC', raising=False)
    return FactoryDBStore(repo_root=tmp_path, sqlite_path=tmp_path / 'factory.db')


@pytest.fixture()
def client(store, tmp_path):
    """TestClient over the real v2 router, with the isolated store injected."""
    from fastapi import FastAPI
    from fastapi.testclient import TestClient
    from routers.factory_v2 import build_fastapi_v2_router

    app = FastAPI()
    app.include_router(build_fastapi_v2_router(tmp_path, store=store))
    return TestClient(app)


def _write_json(path: Path, payload) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2), encoding='utf-8')


@pytest.fixture()
def economy_repo(tmp_path):
    """Synthetic Step 1 artifacts for one subject plus the Step 0 book markdown."""
    project = tmp_path / 'paper new nov'
    step1 = project / 'runtime' / 'step1' / 'economy'
    step1.mkdir(parents=True)

    book_md = project / 'runtime' / 'step2' / 'books' / 'book_econ' / 'book.md'
    book_md.parent.mkdir(parents=True)
    book_md.write_text('\n'.join([
        '# Economy Book',
        '<!-- source:aaa sheet:1 -->',
        '## PDF sheet 1',
        'Introduction to the economy.',
        '',
        '<!-- source:aaa sheet:2 -->',
        '## PDF sheet 2',
        'Fiscal policy is the use of government spending.',
        'Taxation funds public services.',
        '<!-- source:aaa sheet:3 -->',
        '## PDF sheet 3',
        'Monetary policy controls the money supply.',
    ]) + '\n', encoding='utf-8')

    _write_json(step1 / 'toc.json', {
        'generated_at': '2026-12-12T00:00:00Z',
        'books': [{
            'book_id': 'book_econ',
            'title': 'Indian Economy',
            'md_rel': 'paper new nov/runtime/step2/books/book_econ/book.md',
        }],
        'toc': [
            {'id': 'toc-fiscal', 'title': 'Fiscal Policy', 'level': 1, 'book_id': 'book_econ',
             'sheet_start': 2, 'sheet_end': 2, 'section_path': ['Economy', 'Fiscal Policy'],
             'chapter_title': 'Public Finance'},
            {'id': 'toc-money', 'title': 'Monetary Policy', 'level': 1, 'book_id': 'book_econ',
             'sheet_start': 3, 'sheet_end': 3, 'section_path': ['Economy', 'Monetary Policy'],
             'chapter_title': 'Money'},
        ],
    })
    _write_json(step1 / 'coverage.json', {
        'generated_at': '2026-12-12T01:00:00Z',
        'totals': {'units': 2, 'covered_real': 1, 'partial': 1, 'gap': 0,
                   'topic_coverage_pct': 87.5, 'segments': 3},
        'rows': [
            {'unit_id': 'u-fiscal', 'topic': 'Fiscal Policy', 'subtopic': 'Budget',
             'matched_row_id': 'toc-fiscal', 'matched_row_title': 'Fiscal Policy',
             'evidence': [{'book_id': 'book_econ', 'sheet_start': 2, 'sheet_end': 2}],
             'status': 'COVERED', 'verdict': 'FULL', 'counts_as_coverage': True},
            {'unit_id': 'u-money', 'topic': 'Monetary Policy', 'subtopic': 'Money supply',
             'matched_row_id': 'toc-money', 'matched_row_title': 'Monetary Policy',
             'evidence': [{'book_id': 'book_econ', 'sheet_start': 3, 'sheet_end': 3}],
             'status': 'PARTIAL', 'verdict': 'PARTIAL', 'counts_as_coverage': False},
        ],
    })
    _write_json(tmp_path / 'work' / 'subjects' / 'economy' / 'blueprints' / 'blueprint-ca-tagging.json', {
        'schema': 'blueprint-ca-tagging.v1',
        'subject': 'economy',
        'totals': {'units': 2, 'ca_applicable': 1, 'static_only': 1},
        'units': [
            {'unit_id': 'u-fiscal', 'title': 'Fiscal Policy', 'ca_applicable': True,
             'reason': 'current budget'},
            {'unit_id': 'u-money', 'title': 'Monetary Policy', 'ca_applicable': False,
             'reason': 'static theory'},
        ],
    })
    return tmp_path


CA_BLUEPRINT = Path('work') / 'subjects' / 'economy' / 'blueprints' / 'blueprint-ca-tagging.json'


def test_step1_evidence_reports_coverage_units_and_toc_nodes(client, economy_repo):
    resp = client.get('/api/v2/subjects/economy/step1/evidence')
    assert resp.status_code == 200
    body = resp.json()
    assert body['ok'] is True
    assert body['subject'] == 'economy'

    # Coverage KPIs come straight from coverage.json totals.
    cov = body['coverage']
    assert cov['coverage_pct'] == 87.5
    assert cov['covered_real'] == 1
    assert cov['partial'] == 1
    assert cov['gaps'] == 0
    assert cov['units'] == 2
    assert cov['ca_applicable_count'] == 1

    # A coverage unit is linked to the TOC node it matched.
    fiscal = [u for u in body['units'] if u['unit_id'] == 'u-fiscal'][0]
    assert fiscal['matched_toc_nodes'] == [{'id': 'toc-fiscal', 'title': 'Fiscal Policy'}]
    assert fiscal['status'] == 'COVERED'
    assert fiscal['verdict'] == 'FULL'
    assert fiscal['ca_applicable'] is True
    money = [u for u in body['units'] if u['unit_id'] == 'u-money'][0]
    assert money['ca_applicable'] is False

    # The TOC node points at the real book.md line range and excerpt.
    node = [n for n in body['toc_nodes'] if n['id'] == 'toc-fiscal'][0]
    assert node['book_id'] == 'book_econ'
    assert node['book_title'] == 'Indian Economy'
    assert node['line_range'] == [7, 10]
    assert '## PDF sheet 2' in node['source_headings']
    assert node['evidence_excerpt'].startswith('Fiscal policy is the use of government spending.')
    assert 'Taxation funds public services.' in node['evidence_excerpt']
    assert node['unit_ids'] == ['u-fiscal']
    assert node['ca_applicable'] is True

    other = [n for n in body['toc_nodes'] if n['id'] == 'toc-money'][0]
    assert other['line_range'] == [11, 12]
    assert other['evidence_excerpt'] == 'Monetary policy controls the money supply.'

    assert body['notes'] == []


def test_step1_evidence_without_ca_blueprint_reports_null_count(client, economy_repo):
    (economy_repo / CA_BLUEPRINT).unlink()
    body = client.get('/api/v2/subjects/economy/step1/evidence').json()
    assert body['coverage']['ca_applicable_count'] is None
    assert any('ca_tagging unavailable' in note for note in body['notes'])
    assert all(u['ca_applicable'] is None for u in body['units'])


def test_step1_evidence_rejects_invalid_slug(client):
    resp = client.get('/api/v2/subjects/Bad%20Slug/step1/evidence')
    assert resp.status_code == 400


def test_step1_evidence_unknown_subject_is_404(client):
    resp = client.get('/api/v2/subjects/no-such-subject/step1/evidence')
    assert resp.status_code == 404
    assert 'no-such-subject' in resp.json()['detail']
