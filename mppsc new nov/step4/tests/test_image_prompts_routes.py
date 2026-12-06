"""HTTP contract tests for the Step 4 Image Prompt Manager routes.

Covers the /api/step4/image-prompts* surface in step0/server.py backed by
step4/image_prompts.py. Every test runs an in-process loopback server and
never touches the real runtime/step4 state (the module paths are monkeypatched
to tmp directories before the server handler is built).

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

ROOT = Path(__file__).resolve().parents[2]
STEP0 = ROOT / "step0"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(STEP0) not in sys.path:
    sys.path.insert(0, str(STEP0))

spec = importlib.util.spec_from_file_location("step0_server_ipm_routes_mod", STEP0 / "server.py")
server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server)

from step4 import image_prompts as ip  # noqa: E402


@pytest.fixture()
def env(tmp_path, monkeypatch):
    """In-process server with the image prompt state isolated in tmp."""
    monkeypatch.setattr(server, "PROJECT", tmp_path)
    monkeypatch.setattr(server, "RUNTIME", tmp_path / "runtime" / "step0")
    monkeypatch.setattr(ip, "PROMPTS_PATH", tmp_path / "image_prompts.json")
    monkeypatch.setattr(ip, "IMAGES_DIR", tmp_path / "images")
    monkeypatch.setattr(ip, "STEP4_DIR", tmp_path)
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


def _all_prompts(state):
    return [p for b in state.get("batches", []) for p in b.get("prompts", [])]


def test_image_prompts_routes_contract(env):
    httpd, tmp_path = env
    port = httpd.server_address[1]
    token = _extract_csrf(port)
    subject = "route-subject"

    # POS: generate 40 prompts -> exactly 2 batches of 20.
    code, body = _post(port, "/api/step4/image-prompts", {"subject": subject, "count": 40}, token)
    assert code == 200 and body["ok"] is True
    assert len(body["state"]["batches"]) == 2
    assert all(len(b["prompts"]) <= 20 for b in body["state"]["batches"])
    assert sum(len(b["prompts"]) for b in body["state"]["batches"]) == 40

    # NEG: over-cap count (500) is rejected by the cap, never accepted.
    code, body = _post(port, "/api/step4/image-prompts", {"subject": subject, "count": 500}, token)
    assert code == 200
    assert sum(len(b["prompts"]) for b in body["state"]["batches"]) <= ip.MAX_PROMPTS_PER_STEP

    pid = body["state"]["batches"][0]["prompts"][0]["id"]

    # NEG: unknown prompt id -> 404 on copy, done, reject, text, generate.
    for route in ("copy", "done", "reject", "text"):
        code, out = _post(port, "/api/step4/image-prompts/" + route,
                          {"subject": subject, "id": "img-nope-00-00", "text": "x", "topic": ""}, token)
        assert code == 404, "expected 404 on %s, got %s" % (route, code)
        assert "error" in out
    code, out = _post(port, "/api/step4/image-prompts/generate",
                      {"subject": subject, "id": "img-nope-00-00"}, token)
    assert code == 404 and "error" in out

    # NEG: empty prompt text on generate -> 400 (fail closed, no subprocess).
    code, out = _post(port, "/api/step4/image-prompts/generate",
                      {"subject": subject, "id": pid, "via": "perchance"}, token)
    assert code == 400
    assert "empty" in out["error"].lower()

    # NEG: via=cloudflare fails closed with CLOUDFLARE_ROUTE_NOT_WIRED (409).
    code, _ = _post(port, "/api/step4/image-prompts/text",
                    {"subject": subject, "id": pid, "text": "clean prompt text, no dashes", "topic": "t"}, token)
    assert code == 200
    code, out = _post(port, "/api/step4/image-prompts/generate",
                      {"subject": subject, "id": pid, "via": "cloudflare"}, token)
    assert code == 409
    assert "CLOUDFLARE_ROUTE_NOT_WIRED" in out["error"]

    # POS: copy sets the copied flag and promotes new -> copied status.
    code, body = _post(port, "/api/step4/image-prompts/copy", {"subject": subject, "id": pid}, token)
    assert code == 200
    copied = next(p for p in _all_prompts(body["state"]) if p["id"] == pid)
    assert copied["copied"] is True
    assert copied["status"] == "copied"

    # NEG: dash in prompt text -> 400 (en-dash and em-dash both).
    for dash in ("\u2013", "\u2014"):
        code, out = _post(port, "/api/step4/image-prompts/text",
                          {"subject": subject, "id": pid, "text": "bad" + dash + "dash"}, token)
        assert code == 400, "expected 400 for dash code %s, got %s" % (ord(dash), code)
        assert "dash" in out["error"].lower()

    # NEG: unknown subject query -> empty state, never another subject's data.
    listing = json.loads(_get(port, "/api/step4/image-prompts?subject=other-subject").read().decode("utf-8"))
    assert listing["batches"] == []

    # POS: reject keeps arena eligibility; done removes it from targets.
    pid2 = body["state"]["batches"][0]["prompts"][1]["id"]
    code, _ = _post(port, "/api/step4/image-prompts/reject", {"subject": subject, "id": pid2}, token)
    assert code == 200
    code, arena = _post(port, "/api/step4/image-prompts/arena", {"subject": subject}, token)
    assert code == 200
    assert pid2 in arena["arena_prompt"]["targets"]
    code, _ = _post(port, "/api/step4/image-prompts/done",
                    {"subject": subject, "id": pid2, "image_path": "runtime/step4/images/x.png"}, token)
    assert code == 200
    code, arena = _post(port, "/api/step4/image-prompts/arena", {"subject": subject}, token)
    assert code == 200
    assert pid2 not in arena["arena_prompt"]["targets"]

    # POS: state persists and reloads over HTTP after the mutations above.
    listing = json.loads(_get(port, "/api/step4/image-prompts?subject=" + subject).read().decode("utf-8"))
    assert listing["subject"] == subject
    assert sum(len(b["prompts"]) for b in listing["batches"]) <= ip.MAX_PROMPTS_PER_STEP
    assert "sha256" in listing


def test_image_prompts_routes_require_csrf_token(env):
    httpd, tmp_path = env
    port = httpd.server_address[1]
    # NEG: POST with a bad X-Step0-Token fails closed with 403.
    code, out = _post(port, "/api/step4/image-prompts", {"subject": "s", "count": 20}, "wrong-token")
    assert code == 403
    assert "error" in out