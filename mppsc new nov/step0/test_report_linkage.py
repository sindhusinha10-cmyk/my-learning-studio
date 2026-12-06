"""Report linkage regression: subject scoped reports must be readable and openable."""
import json
import sys
from pathlib import Path

STEP0 = Path(__file__).resolve().parent
if str(STEP0) not in sys.path:
    sys.path.insert(0, str(STEP0))

from audit_log import get_report, save_report
from server import resolve_report_html


def test_subject_scoped_report_is_readable_by_id(tmp_path):
    payload = {'ok': True, 'verdict': 'PASS', 'step': 'step1', 'kind': 'validation',
               'cases': [{'name': 'subject binding', 'status': 'PASS'}]}
    meta = save_report(tmp_path, 'step1', 'validation', payload, subject_id='modern-history')
    stored = tmp_path / 'reports' / 'subjects' / 'modern-history' / 'step1' / 'validation' / meta['filename']
    assert stored.is_file()
    loaded = get_report(tmp_path, meta['id'])
    assert loaded is not None
    assert loaded['verdict'] == 'PASS'
    assert get_report(tmp_path, 'missing-report-id') is None


def test_report_html_route_resolves_subject_paths(tmp_path):
    payload = {'ok': True, 'verdict': 'PASS', 'step': 'step1', 'kind': 'validation'}
    meta = save_report(tmp_path, 'step1', 'validation', payload, subject_id='modern-history')
    html = resolve_report_html(tmp_path / 'reports', meta['id'])
    assert html is not None and html.is_file()
    assert html.name == meta['html_filename']
    run_wide = save_report(tmp_path, 'step0', 'testing', {'ok': True, 'verdict': 'PASS'})
    assert resolve_report_html(tmp_path / 'reports', run_wide['id']).is_file()
    assert resolve_report_html(tmp_path / 'reports', '', 'step0').name == 'latest_step0.html'
    assert resolve_report_html(tmp_path / 'reports', '...') is None


def test_subject_report_index_lists_the_entry(tmp_path):
    meta = save_report(tmp_path, 'step1', 'validation', {'ok': True}, subject_id='modern-history')
    index = json.loads((tmp_path / 'reports' / 'index.json').read_text(encoding='utf-8'))
    assert index[0]['id'] == meta['id']
    assert index[0]['subject_id'] == 'modern-history'

def test_subject_slug_resolves_to_its_step_report(tmp_path):
    save_report(tmp_path, 'step1', 'validation', {'ok': True, 'subject': 'Modern History'},
                subject_id='modern-history')
    html = resolve_report_html(tmp_path / 'reports', 'modern-history', 'step1')
    assert html is not None and html.is_file()
    assert 'subjects/modern-history/step1/validation/' in html.as_posix()


def test_allure_html_names_subject_and_counts_cases(tmp_path):
    payload = {'ok': True, 'step': 'step1', 'kind': 'testing', 'subject': 'Modern History',
               'tests': [{'file': 'a.py', 'ok': True}, {'file': 'b.py', 'ok': True}]}
    save_report(tmp_path, 'step1', 'testing', payload)
    text = (tmp_path / 'reports' / 'latest_step1.html').read_text(encoding='utf-8')
    assert 'Modern History' in text
    assert 'Total Cases</span><b>2' in text