"""Regression tests for incremental Step 0 amend and Step 1 rebuild."""

import json
import sys
import tempfile
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
STEP1_DIR = TESTS_DIR.parent
NOV_ROOT = STEP1_DIR.parent
REPO_ROOT = NOV_ROOT.parent

for p in (str(REPO_ROOT / 'tools'), str(NOV_ROOT / 'step0'), str(STEP1_DIR), str(NOV_ROOT)):
    if p not in sys.path:
        sys.path.insert(0, p)

import book_index_loader
import amend_step0_and_step1


def test_amend_subject_books_incremental_and_idempotent():
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        nov = repo / 'paper new nov'
        idx_path = nov / 'runtime' / 'step0' / 'book_md_index.json'
        idx_path.parent.mkdir(parents=True, exist_ok=True)
        idx_path.write_text(json.dumps({
            'schema_version': 'step0.book_md_index.v1',
            'books': [{'book_id': 'offhost_eco_1', 'subject': 'economy', 'title': 'Offhost Eco', 'md_ready': True, 'md_sha256': 'abc'}],
            'non_completed': [],
        }), encoding='utf-8')

        bdir = repo / 'work' / 'subjects' / 'polity' / 'books' / 'pol_test_01'
        bdir.mkdir(parents=True)
        bmd = bdir / 'book.md'
        bmd.write_text(
            "# Constitutional Amendment\n\n<!-- page: 1 -->\n\n## Article 368 Procedure\n\nParliamentary procedure details.\n",
            encoding='utf-8',
        )

        r1 = book_index_loader.amend_subject_books('polity', repo_root=repo, nov_root=nov, index_path=idx_path)
        assert r1['ok'] is True
        assert r1['added'] == ['pol_test_01']
        assert r1['updated'] == []
        assert r1['pages_repaired'] == 1
        assert r1['total_index_books'] == 2
        assert (bdir / 'pages.json').is_file()

        r2 = book_index_loader.amend_subject_books('polity', repo_root=repo, nov_root=nov, index_path=idx_path)
        assert r2['added'] == []
        assert r2['updated'] == []
        assert r2['unchanged'] == ['pol_test_01']

        bmd.write_text(
            "# Constitutional Amendment\n\n<!-- page: 1 -->\n\n## Article 368 Procedure\n\nUpdated text with Basic Structure doctrine.\n",
            encoding='utf-8',
        )
        r3 = book_index_loader.amend_subject_books('polity', repo_root=repo, nov_root=nov, index_path=idx_path)
        assert r3['added'] == []
        assert r3['updated'] == ['pol_test_01']


def test_amend_step0_and_step1_preserves_offhost_and_never_auto_accepts():
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        nov = repo / 'paper new nov'
        idx_path = nov / 'runtime' / 'step0' / 'book_md_index.json'
        idx_path.parent.mkdir(parents=True, exist_ok=True)
        idx_path.write_text(json.dumps({
            'schema_version': 'step0.book_md_index.v1',
            'books': [{'book_id': 'offhost_mh_1', 'subject': 'modern-history', 'title': 'Offhost MH', 'md_ready': True, 'md_sha256': 'def'}],
            'non_completed': [],
        }), encoding='utf-8')

        s1_dir = nov / 'runtime' / 'step1' / 'modern-history'
        s1_dir.mkdir(parents=True)
        (s1_dir / 'toc.json').write_text(json.dumps({
            'schema_version': 'step1.toc.v1',
            'generated_at': '2026-12-01T00:00:00Z',
            'books': [{'book_id': 'offhost_mh_1', 'title': 'Offhost MH', 'pages_total': 10}],
            'toc': [{'id': 'row-off-1', 'book_id': 'offhost_mh_1', 'title': 'Revolt of 1857', 'level': 1, 'sheet_start': 1, 'sheet_end': 5, 'status': 'CONFIRMED'}],
            'sheets': [],
            'gaps': [],
            'refused': [],
        }), encoding='utf-8')

        bdir = repo / 'work' / 'subjects' / 'modern-history' / 'books' / 'mh_test_01'
        bdir.mkdir(parents=True)
        (bdir / 'book.md').write_text(
            "# Bundela Rebellion 1842\n\n<!-- page: 1 -->\n\n## Bundela Uprising in Sagar and Narhut\n\nMadhukar Shah and Jawahar Singh Bundela led the 1842 uprising.\n",
            encoding='utf-8',
        )

        # Copy canonical_topics and syllabus so story_coverage can run
        import shutil
        shutil.copytree(NOV_ROOT / 'step1' / 'syllabus', nov / 'step1' / 'syllabus')
        for fn in ('canonical_topics.modern-history.json',):
            shutil.copy2(NOV_ROOT / 'step1' / fn, nov / 'step1' / fn)

        res = amend_step0_and_step1.amend_step0_and_step1(
            'modern-history', repo_root=repo, nov_root=nov, index_path=idx_path, run_step1=True, validate=False
        )
        assert res['ok'] is True
        assert res['step1']['extracted_books'] == ['mh_test_01']
        assert res['step1']['preserved_books'] == 1
        assert res['step1']['books_in_toc'] == 2
        assert res['step1']['is_accepted_toc'] is False
        assert res['step1']['acceptance_status'] == 'PENDING_M4_REVIEW'


def test_gap_notifications_general_technical_and_psc():
    import gap_notifications

    # 1. Technical subject with missing chapter
    tech_cov = {
        'syllabus': {'title': 'Distributed Systems Engineering'},
        'totals': {'units': 10, 'covered_real': 8, 'partial': 1, 'gap': 1, 'topic_coverage_pct': 80.0},
        'rows': [
            {'topic': 'Consensus Protocols', 'subtopic': 'Raft Leader Election', 'status': 'GAP'},
            {'topic': 'Storage Engines', 'subtopic': 'LSM-Tree Compaction', 'status': 'PARTIAL'},
        ],
    }
    n_tech = gap_notifications.build_gap_notification('distributed-systems', tech_cov)
    assert n_tech['has_gaps'] is True
    assert n_tech['blocking'] is False
    assert n_tech['domain_type'] == 'technical'
    assert 'Raft Leader Election' in n_tech['assisted_research_prompt']
    assert 'amend_step0_and_step1.py --subject distributed-systems' in n_tech['assisted_research_prompt']

    # 2. Non-technical general subject with no gaps
    gen_cov = {
        'syllabus': {'title': 'World Literature'},
        'totals': {'units': 5, 'covered_real': 5, 'partial': 0, 'gap': 0, 'topic_coverage_pct': 100.0},
        'rows': [],
    }
    n_gen = gap_notifications.build_gap_notification('world-literature', gen_cov)
    assert n_gen['has_gaps'] is False
    assert n_gen['blocking'] is False
    assert n_gen['domain_type'] == 'general'
    assert n_gen['assisted_research_prompt'] == ''

    # 3. PSC subject with regional gaps
    psc_cov = {
        'syllabus': {'title': 'MPPSC Economy'},
        'totals': {'units': 10, 'covered_real': 9, 'partial': 0, 'gap': 1, 'topic_coverage_pct': 90.0},
        'rows': [
            {'topic': 'Agriculture in Madhya Pradesh', 'subtopic': 'Cropping Pattern', 'status': 'GAP'},
        ],
    }
    n_psc = gap_notifications.build_gap_notification('economy', psc_cov)
    assert n_psc['has_gaps'] is True
    assert n_psc['blocking'] is False
    assert n_psc['domain_type'] == 'exam_psc'
    assert 'completely fine' in n_psc['user_message']


# ---------------------------------------------------------------------------
# Regression tests for the five Step 0 / Step 1 amend pipeline fixes.
# Fix 1: repo-relative POSIX paths in book index entries.
# Fix 2: title-only / linked_subjects-only changes mark a book updated.
# Fix 3: deleted book directories are pruned from the index on next amend.
# Fix 4: amend response lists pending_pdfs and honours extract_pdfs.
# Fix 5: invalid subject slugs return HTTP 400 on both endpoints.
# All cases use temporary directories; the real work/subjects tree is
# never read or written.
# ---------------------------------------------------------------------------

import importlib.util
import re
import shutil
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

_DRIVE_RE = re.compile(r'^[A-Za-z]:')


def _assert_repo_relative_posix(value):
    assert isinstance(value, str) and value, value
    assert '\\' not in value, value
    assert not value.startswith('/'), value
    assert not _DRIVE_RE.match(value), value
    assert '://' not in value, value


def _make_book(repo, subject, book_id, title=None, meta_extra=None, md_text=None):
    bdir = repo / 'work' / 'subjects' / subject / 'books' / book_id
    bdir.mkdir(parents=True, exist_ok=True)
    if md_text is None:
        md_text = '# Book %s\n\n<!-- page: 1 -->\n\nBody text.\n' % book_id
    (bdir / 'book.md').write_text(md_text, encoding='utf-8')
    meta = {}
    if title is not None:
        meta['title'] = title
    if meta_extra:
        meta.update(meta_extra)
    if meta:
        (bdir / 'step0_meta.json').write_text(json.dumps(meta), encoding='utf-8')
    return bdir


def _amend_paths(repo):
    nov = repo / 'paper new nov'
    idx_path = nov / 'runtime' / 'step0' / 'book_md_index.json'
    return nov, idx_path


def _read_index(idx_path):
    return json.loads(idx_path.read_text(encoding='utf-8'))


def _index_book(idx_path, book_id):
    for entry in _read_index(idx_path).get('books') or []:
        if entry.get('book_id') == book_id:
            return entry
    return None


# --- Fix 1: repo-relative POSIX paths --------------------------------------

def test_fix1_discover_returns_repo_relative_posix_paths():
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        source_abs = str(repo / 'sources' / 'polity' / 'raw.pdf')
        archive_abs = str(repo / 'archive' / 'polity' / 'raw.pdf')
        _make_book(repo, 'polity', 'pol_fix1_01', title='Fix1 Book',
                   meta_extra={'source_path': source_abs, 'archive_path': archive_abs})
        entries = book_index_loader._discover_work_subjects_books(repo, target_subject='polity')
        assert [e['book_id'] for e in entries] == ['pol_fix1_01']
        entry = entries[0]
        for field in ('md_path', 'source_path', 'archive_path'):
            _assert_repo_relative_posix(entry.get(field))
        assert entry['source_path'] == 'sources/polity/raw.pdf'
        assert entry['archive_path'] == 'archive/polity/raw.pdf'
        # pdf_path is empty for work_subjects discovery; when present it
        # must obey the same repo-relative POSIX rule.
        if entry.get('pdf_path'):
            _assert_repo_relative_posix(entry['pdf_path'])
        # Direct helper check with a Windows-style absolute input.
        converted = book_index_loader._repo_relative(str(repo / 'a' / 'b.md'), repo)
        assert converted == 'a/b.md'


def test_fix1_amend_index_entries_paths_are_repo_relative():
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        nov, idx_path = _amend_paths(repo)
        _make_book(repo, 'polity', 'pol_fix1_02', title='Fix1 Amend Book',
                   meta_extra={'source_path': str(repo / 'sources' / 'x.pdf')})
        result = book_index_loader.amend_subject_books(
            'polity', repo_root=repo, nov_root=nov, index_path=idx_path)
        assert result['ok'] is True
        entry = _index_book(idx_path, 'pol_fix1_02')
        assert entry is not None
        for field in ('md_path', 'source_path'):
            _assert_repo_relative_posix(entry.get(field))
        if entry.get('archive_path'):
            _assert_repo_relative_posix(entry['archive_path'])
        if entry.get('pdf_path'):
            _assert_repo_relative_posix(entry['pdf_path'])
        assert entry['md_path'] == 'work/subjects/polity/books/pol_fix1_02/book.md'


# --- Fix 2: title-only / linked_subjects-only changes -----------------------

def test_fix2_title_only_change_marks_book_updated():
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        nov, idx_path = _amend_paths(repo)
        bdir = _make_book(repo, 'polity', 'pol_fix2_01', title='Original Title')
        r1 = book_index_loader.amend_subject_books(
            'polity', repo_root=repo, nov_root=nov, index_path=idx_path)
        assert r1['added'] == ['pol_fix2_01']
        sha_before = _index_book(idx_path, 'pol_fix2_01')['md_sha256']
        # Change only the title in step0_meta.json; book.md is untouched.
        meta_path = bdir / 'step0_meta.json'
        meta = json.loads(meta_path.read_text(encoding='utf-8'))
        meta['title'] = 'Renamed Title'
        meta_path.write_text(json.dumps(meta), encoding='utf-8')
        r2 = book_index_loader.amend_subject_books(
            'polity', repo_root=repo, nov_root=nov, index_path=idx_path)
        assert r2['added'] == []
        assert r2['updated'] == ['pol_fix2_01']
        assert 'pol_fix2_01' not in r2['unchanged']
        entry = _index_book(idx_path, 'pol_fix2_01')
        assert entry['title'] == 'Renamed Title'
        assert entry['md_sha256'] == sha_before


def test_fix2_linked_subjects_only_change_marks_book_updated():
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        nov, idx_path = _amend_paths(repo)
        bdir = _make_book(repo, 'polity', 'pol_fix2_02', title='Linked Book',
                           meta_extra={'linked_subjects': []})
        r1 = book_index_loader.amend_subject_books(
            'polity', repo_root=repo, nov_root=nov, index_path=idx_path)
        assert r1['added'] == ['pol_fix2_02']
        sha_before = _index_book(idx_path, 'pol_fix2_02')['md_sha256']
        meta_path = bdir / 'step0_meta.json'
        meta = json.loads(meta_path.read_text(encoding='utf-8'))
        meta['linked_subjects'] = ['geography']
        meta_path.write_text(json.dumps(meta), encoding='utf-8')
        r2 = book_index_loader.amend_subject_books(
            'polity', repo_root=repo, nov_root=nov, index_path=idx_path)
        assert r2['added'] == []
        assert r2['updated'] == ['pol_fix2_02']
        assert 'pol_fix2_02' not in r2['unchanged']
        entry = _index_book(idx_path, 'pol_fix2_02')
        assert entry.get('linked_subjects') == ['geography']
        assert entry['md_sha256'] == sha_before


# --- Fix 3: deleted books pruned from the index -----------------------------

def test_fix3_deleted_book_pruned_from_index_on_next_amend():
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        nov, idx_path = _amend_paths(repo)
        _make_book(repo, 'polity', 'pol_fix3_keep', title='Keep Me')
        gone_dir = _make_book(repo, 'polity', 'pol_fix3_gone', title='Delete Me')
        r1 = book_index_loader.amend_subject_books(
            'polity', repo_root=repo, nov_root=nov, index_path=idx_path)
        assert sorted(r1['added']) == ['pol_fix3_gone', 'pol_fix3_keep']
        assert _index_book(idx_path, 'pol_fix3_gone') is not None
        shutil.rmtree(gone_dir)
        r2 = book_index_loader.amend_subject_books(
            'polity', repo_root=repo, nov_root=nov, index_path=idx_path)
        assert r2.get('deleted') == ['pol_fix3_gone']
        remaining = {b['book_id'] for b in _read_index(idx_path).get('books') or []}
        assert 'pol_fix3_gone' not in remaining
        assert 'pol_fix3_keep' in remaining
        assert r2['total_index_books'] == 1


def test_fix3_amend_preserves_books_of_other_subjects():
    # Pruning must be scoped to the amended subject: an off-host book of
    # another subject already in the index is not deleted by this amend.
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        nov, idx_path = _amend_paths(repo)
        idx_path.parent.mkdir(parents=True, exist_ok=True)
        idx_path.write_text(json.dumps({
            'schema_version': 'step0.book_md_index.v1',
            'books': [{'book_id': 'offhost_eco_fix3', 'subject': 'economy',
                       'title': 'Offhost Eco', 'md_ready': True, 'md_sha256': 'abc'}],
            'non_completed': [],
        }), encoding='utf-8')
        _make_book(repo, 'polity', 'pol_fix3_02', title='Scoped Book')
        r1 = book_index_loader.amend_subject_books(
            'polity', repo_root=repo, nov_root=nov, index_path=idx_path)
        assert r1['ok'] is True
        assert _index_book(idx_path, 'offhost_eco_fix3') is not None
        assert _index_book(idx_path, 'pol_fix3_02') is not None


# --- Fixes 4 and 5: server endpoints ---------------------------------------
# The server module is imported lazily so a mid-edit server cannot break
# collection of the loader-only tests above.

_SERVER_MODULE = None


def _load_server_module():
    global _SERVER_MODULE
    if _SERVER_MODULE is None:
        for p in (str(NOV_ROOT / 'step0'), str(NOV_ROOT)):
            if p not in sys.path:
                sys.path.insert(0, p)
        spec = importlib.util.spec_from_file_location(
            'step0_server_amend_tests', NOV_ROOT / 'step0' / 'server.py')
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        _SERVER_MODULE = module
    return _SERVER_MODULE


class _AmendFakeStore:
    # server.build_handler persists the CSRF token under store.storage; the real
    # Store exposes it, so the double must too. It is set by _serve_amend_server
    # to a directory under the test's tmp repo, never the live runtime directory.
    storage = None

    def read(self, path, fallback=None):
        try:
            return json.loads(Path(path).read_text(encoding='utf-8'))
        except (OSError, ValueError):
            return fallback

    def snapshot(self, *args, **kwargs):
        return {'books': []}

    def ai_review_models(self):
        return dict(models=[], auto=True, configured=False, reason='No key.')


def _serve_amend_server(repo, monkeypatch):
    server = _load_server_module()
    nov = repo / 'paper new nov'
    monkeypatch.setattr(server, 'REPO', repo, raising=False)
    monkeypatch.setattr(server, 'PROJECT', nov, raising=False)
    monkeypatch.setattr(server, 'RUNTIME', nov / 'runtime', raising=False)
    monkeypatch.delenv('STEP0_PASSWORD', raising=False)
    store = _AmendFakeStore()
    store.storage = repo / 'runtime' / 'step0'
    store.storage.mkdir(parents=True, exist_ok=True)
    httpd = ThreadingHTTPServer(('127.0.0.1', 0), server.build_handler(store))
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    port = httpd.server_address[1]
    root_html = urllib.request.urlopen(
        'http://127.0.0.1:' + str(port) + '/', timeout=10).read().decode('utf-8')
    match = re.search(r'const token = "([^"]+)"', root_html)
    if not match:
        match = re.search(r'name="csrf-token"\s+content="([^"]+)"', root_html)
    assert match, 'csrf token not found in root html'
    return httpd, port, match.group(1)


def _request_json(port, method, path, body=None, token=None):
    url = 'http://127.0.0.1:' + str(port) + path
    data = None
    headers = {}
    if body is not None:
        data = json.dumps(body).encode('utf-8')
        headers['Content-Type'] = 'application/json'
    if token:
        headers['X-Step0-Token'] = token
    request = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        # The amend route scans the work tree; under a full-suite load 10s was
        # occasionally not enough and the test failed with a socket timeout.
        with urllib.request.urlopen(request, timeout=60) as response:
            raw = response.read().decode('utf-8')
            return response.status, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as error:
        raw = error.read().decode('utf-8')
        try:
            payload = json.loads(raw) if raw else {}
        except ValueError:
            payload = {'raw': raw}
        return error.code, payload


def _make_pending_layout(repo, subject='economy'):
    done_dir = _make_book(repo, subject, 'done_book', title='Done Book')
    (done_dir / 'raw_done.pdf').write_bytes(b'%PDF-1.4 done')
    pending_dir = repo / 'work' / 'subjects' / subject / 'books' / 'pending_book'
    pending_dir.mkdir(parents=True, exist_ok=True)
    (pending_dir / 'raw.pdf').write_bytes(b'%PDF-1.4 pending')
    return pending_dir


def _normalized_pending(payload):
    step0 = payload.get('step0') if isinstance(payload, dict) else None
    assert isinstance(step0, dict), 'response has no step0 object: %r' % (payload,)
    pending = step0.get('pending_pdfs')
    assert isinstance(pending, list), 'step0.pending_pdfs missing: %r' % (step0,)
    return [str(p).replace('\\', '/') for p in pending]


def test_fix4_amend_response_lists_pending_pdfs_without_book_md(tmp_path, monkeypatch):
    repo = tmp_path / 'repo'
    _make_pending_layout(repo)
    httpd, port, token = _serve_amend_server(repo, monkeypatch)
    try:
        status, payload = _request_json(
            port, 'POST', '/api/step0/amend-subject', {'subject': 'economy'}, token)
        assert status == 200, payload
        pending = _normalized_pending(payload)
        assert any(p.endswith('books/pending_book/raw.pdf') for p in pending), pending
        assert not any('done_book' in p for p in pending), pending
    finally:
        httpd.shutdown()
        httpd.server_close()


def test_fix4_extract_pdfs_true_sets_extraction_triggered(tmp_path, monkeypatch):
    repo = tmp_path / 'repo'
    _make_pending_layout(repo)
    server = _load_server_module()

    class _Completed:
        returncode = 0
        stdout = ''
        stderr = ''

    # Stub subprocess so no real PDF extraction runs during the test.
    monkeypatch.setattr(server.subprocess, 'run', lambda *a, **k: _Completed(), raising=False)
    monkeypatch.setattr(server.subprocess, 'Popen', lambda *a, **k: None, raising=False)
    httpd, port, token = _serve_amend_server(repo, monkeypatch)
    try:
        status, payload = _request_json(
            port, 'POST', '/api/step0/amend-subject',
            {'subject': 'economy', 'extract_pdfs': True}, token)
        assert status == 200, payload
        step0 = payload.get('step0') or {}
        assert 'extraction_triggered' in step0, step0
        assert step0['extraction_triggered'] is True
        pending = _normalized_pending(payload)
        assert any(p.endswith('books/pending_book/raw.pdf') for p in pending), pending
    finally:
        httpd.shutdown()
        httpd.server_close()


_INVALID_SLUGS = [
    'Economy',          # uppercase
    'POLITY',           # all uppercase
    'a/b',              # slash
    '..',               # dot-dot
    '../secret',        # traversal
    '',                 # empty
    'a' * 65,           # over 64 chars
    '-polity',          # leading hyphen
    'polity!',          # punctuation
    'a b',              # space
]


def test_fix5_invalid_subject_slugs_return_400_on_amend_endpoint(tmp_path, monkeypatch):
    repo = tmp_path / 'repo'
    repo.mkdir(parents=True)
    httpd, port, token = _serve_amend_server(repo, monkeypatch)
    try:
        for bad in _INVALID_SLUGS:
            status, payload = _request_json(
                port, 'POST', '/api/step0/amend-subject', {'subject': bad}, token)
            assert status == 400, (bad, status, payload)
    finally:
        httpd.shutdown()
        httpd.server_close()


def test_fix5_invalid_subject_slugs_return_400_on_gap_notification_endpoint(tmp_path, monkeypatch):
    repo = tmp_path / 'repo'
    repo.mkdir(parents=True)
    httpd, port, token = _serve_amend_server(repo, monkeypatch)
    try:
        for bad in _INVALID_SLUGS:
            query = 'subject=' + urllib.request.quote(bad, safe='') + '&subject_slug=' + urllib.request.quote(bad, safe='')
            status, payload = _request_json(
                port, 'GET', '/api/step1/gap-notification?' + query, token=token)
            assert status == 400, (bad, status, payload)
    finally:
        httpd.shutdown()
        httpd.server_close()
