import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from step1.service import Step1Busy, Step1Service


class FakeStore:
    def __init__(self, run_dir):
        self.jobs = {'j1': {'id': 'j1', 'book_id': 'b1', 'run_dir': str(run_dir), 'created_at': '2026-01-01'}}
        self.catalog = {'b1': {'title': 'Book One', 'relative_path': 'history/book.pdf'}}

    def read(self, path, fallback=None):
        try:
            return json.loads(Path(path).read_text(encoding='utf-8'))
        except (OSError, ValueError):
            return fallback

    def secrets_snapshot(self):
        return {}


def _run_dir(tmp_path):
    run = tmp_path / 'run'
    run.mkdir()
    (run / 'book.md').write_text(
        '## PDF sheet 1\n# Chapter One\nbody\n## PDF sheet 2\n# Chapter Two\nbody\n', encoding='utf-8')
    (run / 'pages.json').write_text(json.dumps({'page_count': 2, 'pages': [
        {'page': 1, 'printed_label': '1'}, {'page': 2, 'printed_label': '2'}]}), encoding='utf-8')
    (run / 'state.json').write_text(json.dumps({'status': 'COMPLETED', 'md_ready': True}), encoding='utf-8')
    return run


def test_build_state_node_and_export(tmp_path):
    run = _run_dir(tmp_path)
    service = Step1Service(FakeStore(run), root=tmp_path / 'step1')
    service._legacy = lambda: []
    state = service.build()
    assert state['acceptance_status'] == 'PENDING_M4_REVIEW'
    assert state['is_accepted_toc'] is False
    assert len(state['nodes']) == 2
    assert state['coverage']['nodes_covered'] == 2
    node = service.node(state['nodes'][0]['id'])
    assert node['is_accepted_toc'] is False
    assert node['node']['source_map'][0]['md_rel'] == 'book.md'
    packet = service.export()
    assert packet['acceptance_status'] == 'PENDING_M4_REVIEW'
    assert len(packet['files']) == 4
    restored = service.state()
    assert restored['export']['acceptance_status'] == 'PENDING_M4_REVIEW'
    assert {item['name'] for item in restored['export']['files']} == {'manifest.json', 'skeleton.json', 'coverage.md', 'GAPS.md'}
    assert service.packet_file('manifest.json').is_file()
    rebuilt = service.build()
    assert rebuilt['export'] is None
    assert rebuilt['has_skeleton'] is True
    try:
        service.packet_file('../state.json')
    except ValueError:
        pass
    else:
        raise AssertionError('path traversal was accepted')


def test_build_rejects_empty_scope_and_busy(tmp_path):
    run = _run_dir(tmp_path)
    service = Step1Service(FakeStore(run), root=tmp_path / 'step1')
    try:
        service.build(book_id='missing')
    except ValueError:
        pass
    else:
        raise AssertionError('missing book was accepted')
    service.lock.acquire()
    try:
        try:
            service.build()
        except Step1Busy:
            pass
        else:
            raise AssertionError('concurrent build was accepted')
    finally:
        service.lock.release()


def test_state_has_no_absolute_source_path(tmp_path):
    run = _run_dir(tmp_path)
    service = Step1Service(FakeStore(run), root=tmp_path / 'step1')
    service._legacy = lambda: []
    state = service.build()
    text = json.dumps(state, ensure_ascii=False)
    assert str(tmp_path) not in text
    assert chr(8211) not in text and chr(8212) not in text


def test_missing_markdown_is_reported_as_blocker(tmp_path):
    run = _run_dir(tmp_path)
    (run / 'book.md').unlink()
    service = Step1Service(FakeStore(run), root=tmp_path / 'step1')
    service._legacy = lambda: []
    state = service.build()
    assert state['nodes'] == []
    assert state['blockers']
    assert 'book.md is missing' in state['blockers'][0]['detail']
    assert state['acceptance_status'] == 'PENDING_M4_REVIEW'
    assert state['is_accepted_toc'] is False
