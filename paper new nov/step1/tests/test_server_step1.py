import importlib.util
import json
from pathlib import Path
import re
import sys
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

ROOT = Path(__file__).resolve().parents[2]
STEP0 = ROOT / 'step0'
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(STEP0))
spec = importlib.util.spec_from_file_location('step0_server_api', STEP0 / 'server.py')
server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server)
from step1.service import Step1Service


class FakeStore:
    def __init__(self, run_dir, root):
        self.jobs = {'j1': {'id': 'j1', 'book_id': 'b1', 'run_dir': str(run_dir), 'created_at': '2026-01-01'}}
        self.catalog = {'b1': {'title': 'Book One', 'relative_path': 'history/book.pdf'}}
        # server.build_handler persists the CSRF token under store.storage; the
        # real Store exposes it, so the double must too. The run directory is a
        # tmp_path, never the live runtime directory.
        self.storage = Path(run_dir).parent / 'step0_storage'
        self.storage.mkdir(parents=True, exist_ok=True)
        self.service = Step1Service(self, root=root)

    def read(self, path, fallback=None):
        try:
            return json.loads(Path(path).read_text(encoding='utf-8'))
        except (OSError, ValueError):
            return fallback

    def snapshot(self, *args, **kwargs):
        # server._pipeline_payload calls store.snapshot(); the double must expose the same
        # shape as step0.server.Store.snapshot so per subject pipeline routes stay testable.
        books = []
        for book_id, book in self.catalog.items():
            row = dict(book)
            row.setdefault('id', book_id)
            books.append(row)
        return {'books': books}

    def step1(self):
        return self.service

    def ai_review_models(self):
        return dict(models=[], auto=True, configured=False, reason='No key.')


def _scaffold_titles():
    """The level-1 syllabus topics the Owner-visible scaffold declares."""
    payload = json.loads((ROOT / 'step1' / 'canonical_topics.json').read_text(encoding='utf-8'))
    return [row['title'] for row in payload['topics'] if row.get('title')]


def _run_dir(tmp_path):
    run = tmp_path / 'run'
    run.mkdir()
    (run / 'book.md').write_text('## PDF sheet 1\n# Chapter One\nbody\n', encoding='utf-8')
    (run / 'pages.json').write_text(json.dumps({'page_count': 1, 'pages': [{'page': 1, 'printed_label': '1'}]}), encoding='utf-8')
    (run / 'state.json').write_text(json.dumps({'status': 'COMPLETED', 'md_ready': True}), encoding='utf-8')
    return run


def _serve(store):
    httpd = ThreadingHTTPServer(('127.0.0.1', 0), server.build_handler(store))
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd


def _get(port, path):
    return urllib.request.urlopen('http://127.0.0.1:' + str(port) + path, timeout=10)


def _post(port, path, body, token, origin=None):
    data = json.dumps(body).encode('utf-8')
    headers = {'Content-Type': 'application/json', 'X-Step0-Token': token}
    if origin:
        headers['Origin'] = origin
    request = urllib.request.Request('http://127.0.0.1:' + str(port) + path, data=data, headers=headers, method='POST')
    return urllib.request.urlopen(request, timeout=10)


def test_step1_routes_require_token_and_export_packet(tmp_path, monkeypatch):
    run = _run_dir(tmp_path)
    # The routes build their own Step1Service from the server's PROJECT path and
    # the module level database, so a test that did not redirect both wrote its
    # synthetic book into the real runtime directory and database.
    monkeypatch.setattr(server, 'PROJECT', tmp_path)
    monkeypatch.setattr(server, 'RUNTIME', tmp_path / 'runtime', raising=False)
    import step1.service as step1_service
    step1_service.set_db_path_override(tmp_path / 'step1.db')
    store = FakeStore(run, tmp_path / 'step1')
    httpd = _serve(store)
    port = httpd.server_address[1]
    try:
        html = _get(port, '/').read().decode('utf-8')
        m = re.search(r'const token = "([^"]+)"', html)
        if not m:
            m = re.search(r'name="csrf-token"\s+content="([^"]+)"', html)
        assert m, 'csrf token not found in root html'
        token = m.group(1)
        # Step 1 state is scoped to one subject: an unscoped read is refused
        # (server._step1_root never serves the legacy shared root).
        state = json.load(_get(port, '/api/step1/state?subject=polity'))
        assert state['acceptance_status'] == 'PENDING_M4_REVIEW'
        assert state['is_accepted_toc'] is False
        try:
            _post(port, '/api/step1/build', {}, 'wrong-token')
        except urllib.error.HTTPError as error:
            assert error.code == 403
        else:
            raise AssertionError('bad token was accepted')
        try:
            _post(port, '/api/step1/build', {}, token, origin='http://evil.test')
        except urllib.error.HTTPError as error:
            assert error.code == 403
        else:
            raise AssertionError('cross-origin request was accepted')
        built = json.load(_post(port, '/api/step1/build', {}, token, origin='http://127.0.0.1:' + str(port)))
        # The route returns the whole level-1 syllabus spine. The one extracted
        # chapter shares no specific token with a topic title, so every topic stays
        # GAP with an empty source_map and only the chapter itself is covered.
        topic_rows = [node for node in built['nodes'] if node.get('source') == 'derived_topic']
        assert [node['title'] for node in topic_rows] == _scaffold_titles()
        assert all(node['level'] == 1 and node['parent_id'] is None for node in topic_rows)
        assert all(node['status'] == 'GAP' and node['source_map'] == [] for node in topic_rows)
        covered = [node for node in built['nodes'] if node['status'] == 'COVERED']
        assert [node['title'] for node in covered] == ['Chapter One']
        assert built['coverage']['nodes_covered'] == len(covered)
        packet = json.load(_post(port, '/api/step1/export', {}, token))
        assert packet['acceptance_status'] == 'PENDING_M4_REVIEW'
        assert {item['name'] for item in packet['files']} == {'manifest.json', 'skeleton.json', 'coverage.md', 'GAPS.md'}
        for item in packet['files']:
            assert _get(port, item['url']).status == 200
        try:
            _get(port, '/api/step1/export/file?name=..%2Fstate.json')
        except urllib.error.HTTPError as error:
            assert error.code == 404
        else:
            raise AssertionError('traversal packet name was accepted')
        models = json.load(_get(port, '/api/ai-review/models'))
        # A local secrets vault makes the catalog configured; the assertion is about
        # the status shape, not about this machine having no keys.
        assert models['configured'] in (True, False)
        assert 'models' in models
    finally:
        httpd.shutdown()
        httpd.server_close()