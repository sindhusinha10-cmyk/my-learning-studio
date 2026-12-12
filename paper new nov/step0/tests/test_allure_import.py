"""Tests for Allure summary import endpoint and helper function.

Every test runs against a throwaway SQLite file under pytest tmp_path, so the
real runtime/factory.db is never touched.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

STEP0_DIR = Path(__file__).resolve().parents[1]
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

from db_store import FactoryDBStore  # noqa: E402
from routers.factory_v2 import build_fastapi_v2_router, import_allure_summary_file  # noqa: E402
from fastapi import FastAPI
from fastapi.testclient import TestClient


@pytest.fixture()
def store(tmp_path):
    return FactoryDBStore(repo_root=tmp_path, sqlite_path=tmp_path / 'factory.db')


@pytest.fixture()
def client(store, tmp_path):
    app = FastAPI()
    app.include_router(build_fastapi_v2_router(tmp_path, store=store))
    return TestClient(app)


def _make_summary_dir(tmp_path: Path) -> Path:
    """Create the testing directory structure and return the allure_summary.json path."""
    testing_dir = tmp_path / 'paper new nov' / 'testing'
    testing_dir.mkdir(parents=True, exist_ok=True)
    return testing_dir


def _write_fake_summary(testing_dir: Path, passed: int = 2, failed: int = 1, skipped: int = 0):
    """Write a fake allure_summary.json with the given counts."""
    tests = []
    for i in range(passed):
        tests.append({
            'title': f'test_passed_{i}',
            'full_name': f'test_module#test_passed_{i}',
            'status': 'passed',
            'raw_status': 'passed',
            'user_story': 'test_story',
            'suite': 'test_suite',
            'source': f'{i}-result.json',
        })
    for i in range(failed):
        tests.append({
            'title': f'test_failed_{i}',
            'full_name': f'test_module#test_failed_{i}',
            'status': 'failed',
            'raw_status': 'failed',
            'user_story': 'test_story',
            'suite': 'test_suite',
            'source': f'{passed + i}-result.json',
        })
    for i in range(skipped):
        tests.append({
            'title': f'test_skipped_{i}',
            'full_name': f'test_module#test_skipped_{i}',
            'status': 'skipped',
            'raw_status': 'skipped',
            'user_story': 'test_story',
            'suite': 'test_suite',
            'source': f'{passed + failed + i}-result.json',
        })

    total = passed + failed + skipped
    summary = {
        'totals': {
            'passed': passed,
            'failed': failed,
            'skipped': skipped,
            'total': total,
            'generated_at': '2026-12-12T14:03:58.038681+00:00',
        },
        'tests': tests,
    }
    summary_path = testing_dir / 'allure_summary.json'
    summary_path.write_text(json.dumps(summary), encoding='utf-8')
    return summary_path


def test_import_allure_summary_file_direct(store, tmp_path):
    """Unit test calling import_allure_summary_file directly."""
    testing_dir = _make_summary_dir(tmp_path)
    _write_fake_summary(testing_dir, passed=2, failed=1, skipped=0)

    res = import_allure_summary_file(store, storage_dir=testing_dir)

    assert res['ok'] is True
    assert res['imported'] is True
    assert res['passed'] == 2
    assert res['failed'] == 1
    assert res['skipped'] == 0
    assert res['cases'] == 3
    assert res['run_id'].startswith('allure_summary_')

    # Verify the run was stored
    runs = store.list_allure_runs()
    assert len(runs) == 1
    run = runs[0]
    assert run['run_id'] == res['run_id']
    assert run['passed'] == 2
    assert run['failed'] == 1
    assert run['skipped'] == 0
    assert len(run['cases']) == 3

    # Verify cases have correct structure
    for case in run['cases']:
        assert case['run_id'] == res['run_id']
        assert case['linked_ac_id'] == ''
        assert 'name' in case
        assert case['status'] in ('passed', 'failed')
        assert case['duration_ms'] == 0
        assert case['ai_thought_test_design'] == ''
        if case['status'] == 'passed':
            assert case['failure_detail'] == ''
        else:
            assert case['failure_detail'] == 'failed'


def test_import_allure_summary_file_idempotent(store, tmp_path):
    """Importing the same summary twice yields the same run_id and case count."""
    testing_dir = _make_summary_dir(tmp_path)
    _write_fake_summary(testing_dir, passed=2, failed=1, skipped=0)

    # First import
    res1 = import_allure_summary_file(store, storage_dir=testing_dir)
    assert res1['ok'] is True
    run_id_1 = res1['run_id']

    # Second import
    res2 = import_allure_summary_file(store, storage_dir=testing_dir)
    assert res2['ok'] is True
    run_id_2 = res2['run_id']

    # Same run_id (idempotent)
    assert run_id_1 == run_id_2

    # Still only 1 run and 3 cases
    runs = store.list_allure_runs()
    assert len(runs) == 1
    assert len(runs[0]['cases']) == 3


def test_import_allure_summary_file_missing(store, tmp_path):
    """Importing when summary file is missing returns ok=False."""
    testing_dir = _make_summary_dir(tmp_path)
    # Don't create the file

    res = import_allure_summary_file(store, storage_dir=testing_dir)

    assert res['ok'] is False
    assert res['imported'] is False
    assert res['reason'] == 'summary not found'


def test_import_allure_summary_endpoint_success(client, tmp_path):
    """POST /api/v2/allure/import returns 200 with imported true."""
    testing_dir = _make_summary_dir(tmp_path)
    _write_fake_summary(testing_dir, passed=2, failed=1, skipped=0)

    res = client.post('/api/v2/allure/import', json={})

    assert res.status_code == 200
    data = res.json()
    assert data['ok'] is True
    assert data['imported'] is True
    assert data['passed'] == 2
    assert data['failed'] == 1
    assert data['skipped'] == 0
    assert data['cases'] == 3
    assert data['run_id'].startswith('allure_summary_')


def test_import_allure_summary_endpoint_idempotent(client, tmp_path, store):
    """Importing again via endpoint returns same run_id and still exactly 1 run and 3 cases."""
    testing_dir = _make_summary_dir(tmp_path)
    _write_fake_summary(testing_dir, passed=2, failed=1, skipped=0)

    # First import
    res1 = client.post('/api/v2/allure/import', json={})
    assert res1.status_code == 200
    run_id_1 = res1.json()['run_id']

    # Second import
    res2 = client.post('/api/v2/allure/import', json={})
    assert res2.status_code == 200
    run_id_2 = res2.json()['run_id']

    # Same run_id
    assert run_id_1 == run_id_2

    # Store has exactly 1 run with 3 cases
    runs = store.list_allure_runs()
    assert len(runs) == 1
    assert len(runs[0]['cases']) == 3


def test_import_allure_summary_endpoint_not_found(client, tmp_path):
    """With no summary file the endpoint returns 404."""
    testing_dir = _make_summary_dir(tmp_path)
    # Don't create the file

    res = client.post('/api/v2/allure/import', json={})

    assert res.status_code == 404
    # HTTPException(detail=res) nests the result under 'detail'.
    data = res.json()['detail']
    assert data['ok'] is False
    assert data['imported'] is False
    assert data['reason'] == 'summary not found'