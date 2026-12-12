import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.request

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOV_ROOT = ROOT
VENV_PYTHON = os.path.join(NOV_ROOT, "step0", ".venv", "Scripts", "python.exe")
SERVER_PY = os.path.join(NOV_ROOT, "step0", "server.py")
SERVER_URL = "http://127.0.0.1:8089"
LOCK_FILE = os.path.join(NOV_ROOT, "runtime", "step0", "server.lock")
SERVER_LOG = os.environ.get("STUDIO_E2E_SERVER_LOG") or os.path.join(
    __import__("tempfile").gettempdir(), "studio-e2e-server.log"
)
# The step0 server can take minutes to boot on this box (catalog scan of the
# runtime tree), so wait generously instead of giving up after a few seconds.
READINESS_SECONDS = float(os.environ.get("STUDIO_E2E_READY_SECONDS", "600"))
# /api/subjects answers only after the server has indexed the whole catalog,
# so a single probe needs more than a second or two to see a cold server.
PROBE_SECONDS = float(os.environ.get("STUDIO_E2E_PROBE_SECONDS", "120"))

def _server_reachable(timeout=1.5):
    try:
        urllib.request.urlopen(SERVER_URL + "/api/subjects", timeout=max(timeout, PROBE_SECONDS))
        return True
    except Exception:
        return False

def _fetch_csrf_token():
    try:
        with urllib.request.urlopen(SERVER_URL + "/", timeout=5) as resp:
            html = resp.read().decode("utf-8", errors="replace")
        m = re.search(r'name="csrf-token"\s+content="([^"]+)"', html)
        if m:
            return m.group(1)
    except Exception:
        pass
    return None

def _api_post(path, payload, token=None):
    if token is None:
        token = _fetch_csrf_token()
    data = json.dumps(payload).encode("utf-8")
    headers = {"Content-Type": "application/json"}
    if token:
        headers["X-Step0-Token"] = token
    req = urllib.request.Request(SERVER_URL + path, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
    except Exception:
        return None, b""

@pytest.fixture
def csrf_token():
    return _fetch_csrf_token()

@pytest.fixture
def api_post(csrf_token):
    def _post(path, payload):
        return _api_post(path, payload, csrf_token)
    return _post

def _log_tail(lines=40):
    try:
        with open(SERVER_LOG, encoding="utf-8", errors="replace") as fh:
            return "".join(fh.readlines()[-lines:]).strip()
    except OSError:
        return "(no server log at %s)" % SERVER_LOG

def _boot_failure(reason, proc=None):
    parts = [reason]
    if proc is not None:
        parts.append("server exit code: %r" % (proc.poll(),))
    if os.path.exists(LOCK_FILE):
        parts.append(
            "server.lock present at %s (may be stale; remove it only if no server is running)"
            % LOCK_FILE
        )
    parts.append("server log (%s) tail:" % SERVER_LOG)
    parts.append(_log_tail())
    return chr(10).join(parts)

def _stop_server(config):
    proc = getattr(config, "_server_proc", None)
    if proc is not None and proc.poll() is None:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except Exception:
            proc.kill()
    # Terminating the server can leave its runtime lock behind, which makes
    # the next boot exit immediately; the server we started is gone now, so
    # the lock is stale by construction.
    if proc is not None and os.path.exists(LOCK_FILE):
        try:
            os.remove(LOCK_FILE)
        except OSError:
            pass
    log_fh = getattr(config, "_server_log_fh", None)
    if log_fh is not None:
        try:
            log_fh.close()
        except Exception:
            pass
        config._server_log_fh = None

def pytest_configure(config):
    config._server_proc = None
    config._server_log_fh = None
    if _server_reachable():
        return
    if not (os.path.isfile(VENV_PYTHON) and os.path.isfile(SERVER_PY)):
        raise pytest.UsageError(
            _boot_failure(
                "step0 server cannot be started: missing %s or %s" % (VENV_PYTHON, SERVER_PY)
            )
        )
    log_fh = open(SERVER_LOG, "w", encoding="utf-8", errors="replace")
    config._server_log_fh = log_fh
    config._server_proc = subprocess.Popen(
        [VENV_PYTHON, SERVER_PY, "--port", "8089"],
        cwd=NOV_ROOT,
        stdout=log_fh,
        stderr=subprocess.STDOUT,
    )
    deadline = time.time() + READINESS_SECONDS
    while time.time() < deadline:
        if _server_reachable(timeout=1.0):
            return
        exit_code = config._server_proc.poll()
        if exit_code is not None:
            _stop_server(config)
            raise pytest.UsageError(
                _boot_failure(
                    "step0 server exited during boot (exit code %r)" % (exit_code,),
                    config._server_proc,
                )
            )
        time.sleep(0.5)
    _stop_server(config)
    raise pytest.UsageError(
        _boot_failure(
            "step0 server not reachable after %.0f seconds" % READINESS_SECONDS,
            config._server_proc,
        )
    )

def pytest_unconfigure(config):
    _stop_server(config)
