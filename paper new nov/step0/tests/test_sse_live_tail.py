"""Live SSE tail tests for the native /api/v2/events/stream handler.

Boots a real ThreadingHTTPServer on 127.0.0.1:0 (ephemeral port) around
build_handler(store), opens the stream with urllib, and proves that:
- a broadcast_event() fired AFTER connecting arrives as a live frame,
- an idle stream emits ': keepalive' lines,
- a Last-Event-ID reconnect does not crash and still delivers new events.
"""
from __future__ import annotations

import sys
import threading
import time
import urllib.request
from pathlib import Path

import pytest

STEP0_DIR = Path(__file__).resolve().parents[1]
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

from db_store import FactoryDBStore  # noqa: E402
import server as server_module  # noqa: E402
from server import REPO, Store, _FACTORY_CACHE, _V2_CACHE_LOCK, build_handler  # noqa: E402


@pytest.fixture()
def store(tmp_path, monkeypatch):
    """Isolated SQLite store; env is cleared so no Postgres backend is picked up."""
    monkeypatch.delenv('NEON_DATABASE_URL', raising=False)
    monkeypatch.delenv('DATABASE_URL', raising=False)
    monkeypatch.delenv('FACTORY_ALLOW_DRIVE_SYNC', raising=False)
    return FactoryDBStore(repo_root=tmp_path, sqlite_path=tmp_path / 'factory.db')


@pytest.fixture()
def live_server(store, tmp_path, monkeypatch):
    """Real HTTP server on an ephemeral port with the isolated store injected."""
    monkeypatch.delenv('STEP0_PASSWORD', raising=False)
    with _V2_CACHE_LOCK:
        _FACTORY_CACHE[str(REPO.resolve())] = store
    app_store = Store([], tmp_path / 'storage')
    httpd = server_module.ThreadingHTTPServer(('127.0.0.1', 0), build_handler(app_store))
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        yield 'http://127.0.0.1:' + str(httpd.server_address[1]), store
    finally:
        httpd.shutdown()
        httpd.server_close()
        app_store.closed = True
        with _V2_CACHE_LOCK:
            _FACTORY_CACHE.pop(str(REPO.resolve()), None)
        thread.join(timeout=5)


class LineReader:
    """Read SSE lines from a urlopen response in a background thread."""

    def __init__(self, response):
        self.response = response
        self.lines = []
        self.lock = threading.Lock()
        self.done = threading.Event()
        self.thread = threading.Thread(target=self._run, daemon=True)

    def _run(self):
        try:
            while True:
                raw = self.response.readline()
                if not raw:
                    break
                with self.lock:
                    self.lines.append(raw.decode('utf-8', errors='replace'))
        except Exception:
            pass
        finally:
            self.done.set()

    def start(self):
        self.thread.start()
        return self

    def snapshot(self):
        with self.lock:
            return list(self.lines)

    def wait_for(self, needle, timeout):
        deadline = time.time() + timeout
        while time.time() < deadline:
            if any(needle in line for line in self.snapshot()):
                return True
            time.sleep(0.1)
        return False

    def close(self):
        try:
            self.response.close()
        except Exception:
            pass
        self.thread.join(timeout=5)


def _open_stream(base_url, query, last_event_id=None):
    request = urllib.request.Request(base_url + '/api/v2/events/stream?' + query)
    if last_event_id:
        request.add_header('Last-Event-ID', last_event_id)
    return urllib.request.urlopen(request, timeout=15)


def test_live_tail_delivers_broadcast_and_keepalive(live_server):
    base_url, store = live_server
    reader = LineReader(_open_stream(base_url, 'keepalive=1&max_seconds=8')).start()
    try:
        # Give the handler a moment to enter the poll loop before broadcasting.
        time.sleep(0.5)
        store.broadcast_event('presence', detail='live tail probe')
        assert reader.wait_for('live tail probe', timeout=4), reader.snapshot()
        # keepalive=1: with no further rows, an idle line must appear shortly.
        assert reader.wait_for(': keepalive', timeout=4), reader.snapshot()
        frames = [line for line in reader.snapshot() if line.startswith('id: ')]
        assert frames, 'expected at least one id: line carrying <created_at>|<event_id>'
        assert all('|' in line for line in frames)
    finally:
        reader.close()


def test_last_event_id_reconnect_delivers_new_events(live_server):
    base_url, store = live_server
    first = store.broadcast_event('presence', detail='before reconnect')
    assert first is not None
    resume_id = str(first.get('created_at') or '') + '|' + str(first.get('event_id') or '')

    reader = LineReader(_open_stream(base_url, 'max_seconds=5', last_event_id=resume_id)).start()
    try:
        time.sleep(0.5)
        store.broadcast_event('presence', detail='after reconnect')
        assert reader.wait_for('after reconnect', timeout=4), reader.snapshot()
        # The resume cursor must not replay the whole snapshot: only rows at or
        # after the cursor created_at are tailed.
        ids = [line for line in reader.snapshot() if line.startswith('id: ')]
        assert all(line.strip('id: ').split('|')[0] >= resume_id.split('|')[0] for line in ids)
    finally:
        reader.close()
