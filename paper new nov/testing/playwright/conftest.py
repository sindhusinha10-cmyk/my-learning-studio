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

def _server_reachable(timeout=1.5):
    try:
        urllib.request.urlopen(SERVER_URL + "/api/subjects", timeout=timeout)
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

def pytest_configure(config):
    config._server_proc = None
    if not _server_reachable():
        if os.path.isfile(VENV_PYTHON) and os.path.isfile(SERVER_PY):
            config._server_proc = subprocess.Popen(
                [VENV_PYTHON, SERVER_PY, "--port", "8089"],
                cwd=NOV_ROOT,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            for _ in range(40):
                if _server_reachable():
                    break
                time.sleep(0.25)

def pytest_unconfigure(config):
    proc = getattr(config, "_server_proc", None)
    if proc is not None:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except Exception:
            proc.kill()
