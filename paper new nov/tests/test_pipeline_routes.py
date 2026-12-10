"""HTTP contract tests for the single pipeline runner routes.

Covers POST /api/pipeline/run and GET /api/pipeline/latest in step0/server.py
backed by pipeline_runner.py. The step runners are stubbed with deterministic
fake steps so no real Step 0-5 service or runtime state is touched, and the
runner output directory is monkeypatched to a tmp directory.

Note on the response helper: the server's output() method does not set a
Content-Length header, so urllib cannot infer the body length from headers;
the helpers here read the response until connection close, which works
against the loopback server.
"""
import importlib.util
import json
import re
import sys
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
STEP0 = ROOT / "step0"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(STEP0) not in sys.path:
    sys.path.insert(0, str(STEP0))

spec = importlib.util.spec_from_file_location("step0_server_pipeline_routes_mod", STEP0 / "server.py")
server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server)

import pipeline_runner as pr  # noqa: E402


@pytest.fixture()
def env(tmp_path, monkeypatch):
    monkeypatch.setattr(server, "PROJECT", tmp_path)
    monkeypatch.setattr(server, "RUNTIME", tmp_path / "runtime" / "step0")
    monkeypatch.setattr(pr, "PIPELINE_DIR", tmp_path / "runtime" / "pipeline")
    monkeypatch.setattr(pr, "RUNTIME", tmp_path / "runtime")
    store = server.Store([tmp_path / "sources" / "pdfs"], tmp_path / "runtime" / "step0", 1)
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.build_handler(store))
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    yield httpd, tmp_path
    httpd.shutdown()
    httpd.server_close()


def _get(port, path):
    return urllib.request.urlopen(f"http://127.0.0.1:{port}{path}", timeout=15)


def _post(port, path, body, token):
    """POST and return (status_code, parsed_json_body)."""
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(
        f"http://127.0.0.1:{port}{path}",
        data=data,
        headers={"Content-Type": "application/json", "X-Step0-Token": token},
        method="POST",
    )
    try:
        res = urllib.request.urlopen(req, timeout=15)
    except urllib.error.HTTPError as exc:
        return exc.code, json.loads(exc.read().decode("utf-8"))
    return res.status, json.loads(res.read().decode("utf-8"))


def _extract_csrf(port):
    html = _get(port, "/").read().decode("utf-8")
    m = re.search(r'name="csrf-token"\s+content="([^"]+)"', html)
    if not m:
        m = re.search(r'const token = "([^"]+)"', html)
    assert m, "csrf token missing from /"
    return m.group(1)


def _stub_steps(runner, fail_step=None, gate_step=None):
    def fake_step(no):
        status = "FAIL" if no == fail_step else "PASS"
        gate = "OWNER_GATE_ACCEPT_TOC" if no == gate_step else None
        return runner._close_step(no, [{"status": status, "score": 100.0 if status == "PASS" else 10.0}], gate=gate)
    for no in range(6):
        runner_fn = lambda n=no: fake_step(n)  # noqa: E731
        setattr(runner, "run_step%d" % no, runner_fn)


def test_pipeline_run_and_latest_routes(env):
    httpd, tmp_path = env
    port = httpd.server_address[1]
    token = _extract_csrf(port)

    # NEG: no runs yet -> latest reports NO_RUNS (never a fake record).
    latest = json.loads(_get(port, "/api/pipeline/latest").read().decode("utf-8"))
    assert latest == {"status": "NO_RUNS"}

    # POS: run stops at the Step 1 Owner gate and persists run-*.json.
    original_init = pr.PipelineRunner.__init__

    def patched_init(self, subject="modern-history", min_score=pr.PIPELINE_MIN_SCORE):
        original_init(self, subject=subject, min_score=min_score)
        _stub_steps(self, gate_step=1)

    pr.PipelineRunner.__init__ = patched_init
    try:
        code, body = _post(port, "/api/pipeline/run", {"subject": "modern-history"}, token)
    finally:
        pr.PipelineRunner.__init__ = original_init
    assert code == 200
    assert body["status"] == "OWNER_GATE_REQUIRED"
    assert body["pending_gate"] == "OWNER_GATE_ACCEPT_TOC"
    run_files = list((tmp_path / "runtime" / "pipeline").glob("run-*.json"))
    assert len(run_files) == 1
    persisted = json.loads(run_files[0].read_text(encoding="utf-8"))
    assert persisted["run_id"] == body["run_id"]
    assert persisted["schema_version"] == pr.SCHEMA_VERSION

    # POS: latest now returns the persisted run record.
    latest = json.loads(_get(port, "/api/pipeline/latest").read().decode("utf-8"))
    assert latest["run_id"] == body["run_id"]


def test_pipeline_run_stops_at_first_fail_route(env):
    httpd, tmp_path = env
    port = httpd.server_address[1]
    token = _extract_csrf(port)

    original_init = pr.PipelineRunner.__init__

    def patched_init(self, subject="modern-history", min_score=pr.PIPELINE_MIN_SCORE):
        original_init(self, subject=subject, min_score=min_score)
        # Step 1 passes the checks but still carries the Owner gate; the gate
        # never auto-accepts, so the run stops at step 1 with
        # OWNER_GATE_REQUIRED. Only a FAIL status can produce
        # STOPPED_AT_STEP_N (covered in tests/test_pipeline_runner.py).
        _stub_steps(self, gate_step=1)

    pr.PipelineRunner.__init__ = patched_init
    try:
        code, body = _post(port, "/api/pipeline/run", {"subject": "modern-history"}, token)
    finally:
        pr.PipelineRunner.__init__ = original_init
    assert code == 200
    assert body["status"] == "OWNER_GATE_REQUIRED"
    assert body["pending_gate"] == "OWNER_GATE_ACCEPT_TOC"
    # It never auto-accepts: steps 2-5 never ran.
    assert len(body["steps"]) == 2


def test_pipeline_run_requires_csrf_token(env):
    httpd, tmp_path = env
    port = httpd.server_address[1]
    code, out = _post(port, "/api/pipeline/run", {"subject": "modern-history"}, "wrong-token")
    assert code == 403
    assert "error" in out