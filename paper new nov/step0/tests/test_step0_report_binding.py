"""Step 0 report binding regression tests.

Covers the Owner dispatch requirement that canonical Step 0 validation and
testing pillar rows are hash bound to the book.md they describe and carry a
real boolean ok, including legacy cached rows that stored ok as a string.
"""
import importlib.util
import sys
from pathlib import Path

STEP0 = Path(__file__).resolve().parents[1]
PROJECT_HOME = STEP0.parent
if str(PROJECT_HOME) not in sys.path:
    sys.path.insert(0, str(PROJECT_HOME))
if str(STEP0) not in sys.path:
    sys.path.insert(0, str(STEP0))

spec = importlib.util.spec_from_file_location("step0_server_report_binding_mod", STEP0 / "server.py")
server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server)


def _isolate(tmp_path, monkeypatch):
    """Point the server module globals at tmp_path so no real runtime is touched."""
    monkeypatch.setattr(server, "PROJECT", tmp_path)
    monkeypatch.setattr(server, "RUNTIME", tmp_path / "runtime" / "step0")


def test_pillar_row_is_hash_bound_and_strictly_boolean(tmp_path, monkeypatch):
    _isolate(tmp_path, monkeypatch)
    written = server.write_step0_pillars(
        {'b1': {'relative_path': 'history/modern/a.pdf'}},
        [{'book_id': 'b1', 'ok': True, 'status': 'PASS', 'md_sha256': 'a' * 64, 'reasons': []}],
        'validation', 'deterministic', 5.0,
    )
    assert len(written) == 1, "the pillar report must persist exactly one subject entry"
    entry = written[0]
    check = entry['checks'][0]
    assert check['ok'] is True and isinstance(check['ok'], bool)
    assert check['md_sha256'] == 'a' * 64
    assert 'sha256=' + 'a' * 12 in check['detail']
    assert entry['counts'] == {'total': 1, 'passed': 1, 'failed': 0}


def test_legacy_string_ok_values_coerce_to_real_booleans(tmp_path, monkeypatch):
    _isolate(tmp_path, monkeypatch)
    books = {
        'b1': {'relative_path': 'history/modern/a.pdf'},
        'b2': {'relative_path': 'history/modern/b.pdf'},
    }
    rows = [
        {'book_id': 'b1', 'ok': 'True', 'status': 'PASS', 'reasons': []},
        {'book_id': 'b2', 'ok': 'False', 'status': 'FAIL', 'reasons': ['Empty or watermark-only Markdown']},
    ]
    written = server.write_step0_pillars(books, rows, 'validation', 'deterministic', 5.0)
    assert len(written) == 1
    checks = {check['name']: check for check in written[0]['checks']}
    assert checks['b1']['ok'] is True and isinstance(checks['b1']['ok'], bool)
    assert checks['b2']['ok'] is False and isinstance(checks['b2']['ok'], bool)
    assert written[0]['counts'] == {'total': 2, 'passed': 1, 'failed': 1}


def test_row_without_md_sha256_has_empty_binding_and_no_suffix(tmp_path, monkeypatch):
    _isolate(tmp_path, monkeypatch)
    written = server.write_step0_pillars(
        {'b1': {'relative_path': 'history/modern/a.pdf'}},
        [{'book_id': 'b1', 'ok': True, 'status': 'PASS', 'reasons': []}],
        'testing', 'deterministic_test', 5.0,
    )
    assert len(written) == 1
    check = written[0]['checks'][0]
    assert check['md_sha256'] == ''
    assert 'sha256=' not in check['detail']


def test_skipped_encrypted_row_keeps_honest_empty_binding(tmp_path, monkeypatch):
    _isolate(tmp_path, monkeypatch)
    written = server.write_step0_pillars(
        {'b1': {'relative_path': 'history/modern/a.pdf'}},
        [{
            'book_id': 'b1', 'ok': True, 'skipped_encrypted': True,
            'status': 'SKIPPED_ENCRYPTED', 'md_sha256': None,
            'bytes': 0, 'dash_count': 0, 'checks_run': ['encrypted_pdf_ignored'],
            'duration_ms': 0.0, 'reasons': ['Encrypted PDF ignored for further steps'],
        }],
        'validation', 'deterministic', 5.0,
    )
    assert len(written) == 1
    check = written[0]['checks'][0]
    assert check['ok'] is True
    assert check['md_sha256'] == ''
    assert 'sha256=' not in check['detail']


def test_edited_module_has_zero_en_and_em_dashes():
    for path in (STEP0 / 'server.py', Path(__file__)):
        text = path.read_text(encoding='utf-8')
        assert '\u2013' not in text, 'en dash found in ' + str(path)
        assert '\u2014' not in text, 'em dash found in ' + str(path)
