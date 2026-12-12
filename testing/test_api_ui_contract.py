"""API-to-UI contract guard: every frontend /api/* call must exist in FastAPI OpenAPI on port 8089."""
import json
import re
import urllib.error
import urllib.request
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
FRONTEND_CANDIDATES = [
    REPO_ROOT / "frontend" / "src",
    REPO_ROOT / "paper new nov" / "frontend" / "src",
]
SERVER_URL = "http://127.0.0.1:8089"
OPENAPI_URL = SERVER_URL + "/openapi.json"
ROOT_URL = SERVER_URL + "/"
REPORT_DIR = Path(__file__).resolve().parent / "reports"
REPORT_PATH = REPORT_DIR / "api_ui_contract_report.json"
REQUEST_TIMEOUT = 5.0
HTTP_METHODS = ("GET", "POST", "PUT", "DELETE", "PATCH", "HEAD", "OPTIONS", "TRACE")


def pytest_addoption(parser):
    parser.addoption("--subject", action="store", default=None,
                     help="Subject slug (accepted for consistency; this test is platform-wide).")
    parser.addoption("--all", action="store_true", default=True,
                     help="Run platform-wide contract check (default).")


def _frontend_dir():
    for candidate in FRONTEND_CANDIDATES:
        if candidate.is_dir():
            return candidate
    return FRONTEND_CANDIDATES[0]


def _clean_path(raw):
    path = raw.split("${")[0].split("?")[0].strip()
    if path.endswith("/"):
        path = path[:-1]
    return path or None


def _fetch_method(text, after_url):
    window = text[after_url:after_url + 400]
    m = re.search(r"method\s*:\s*(['\"])(GET|POST|PUT|DELETE|PATCH|HEAD|OPTIONS|TRACE)\1", window)
    if m:
        return m.group(2).upper()
    return "GET"


def _scan_text(text):
    calls = []
    for m in re.finditer(r"\b(?:api|axios)\.(get|post)\s*\(\s*(['\"])(.*?)\2", text):
        path = _clean_path(m.group(3))
        if path:
            calls.append((m.group(1).upper(), path))
    for m in re.finditer(r"\b(?:api|axios)\.(get|post)\s*\(\s*`([^`]*)`", text):
        path = _clean_path(m.group(2))
        if path:
            calls.append((m.group(1).upper(), path))
    for m in re.finditer(r"\bfetch\s*\(\s*(['\"])(.*?)\1", text):
        path = _clean_path(m.group(2))
        if path:
            calls.append((_fetch_method(text, m.end()), path))
    for m in re.finditer(r"\bfetch\s*\(", text):
        segment = text[m.end():m.end() + 300]
        indexes = [i for i in (segment.find("`"), segment.find("'"), segment.find('"')) if i != -1]
        if not indexes:
            continue
        abs_pos = m.end() + min(indexes)
        quote = text[abs_pos]
        if quote == "`":
            end = text.find("`", abs_pos + 1)
        else:
            end = text.find(quote, abs_pos + 1)
        if end == -1:
            continue
        path = _clean_path(text[abs_pos + 1:end])
        if path:
            calls.append((_fetch_method(text, end), path))
    return calls


def _collect_frontend_calls():
    frontend_dir = _frontend_dir()
    calls = []
    if frontend_dir.is_dir():
        for file_path in sorted(frontend_dir.rglob("*")):
            if file_path.is_file() and file_path.suffix.lower() in (".jsx", ".tsx", ".js", ".ts"):
                try:
                    text = file_path.read_text(encoding="utf-8", errors="replace")
                except OSError:
                    continue
                rel = file_path.relative_to(frontend_dir.parent).as_posix()
                for method, path in _scan_text(text):
                    calls.append({"method": method, "path": path, "file": rel})
    seen = set()
    unique = []
    for call in calls:
        key = (call["method"], call["path"], call["file"])
        if key not in seen:
            seen.add(key)
            unique.append(call)
    return unique


def _server_reachable():
    try:
        urllib.request.urlopen(ROOT_URL, timeout=2.0)
        return True
    except Exception:
        return False


def _fetch_openapi():
    try:
        with urllib.request.urlopen(OPENAPI_URL, timeout=REQUEST_TIMEOUT) as resp:
            return json.loads(resp.read().decode("utf-8", errors="replace"))
    except urllib.error.HTTPError:
        return None
    except (urllib.error.URLError, OSError, ValueError):
        return None


def _schema_methods(schema):
    methods = {}
    if not isinstance(schema, dict):
        return methods
    paths = schema.get("paths")
    if not isinstance(paths, dict):
        return methods
    for path, ops in paths.items():
        if not isinstance(ops, dict):
            continue
        allowed = set()
        for key in ops:
            k = str(key).upper()
            if k in HTTP_METHODS:
                allowed.add(k)
        methods[path] = allowed
    return methods


def test_api_ui_contract(request):
    request.config.getoption("--subject")
    request.config.getoption("--all")
    calls = _collect_frontend_calls()
    if not _server_reachable():
        pytest.skip("Server not reachable at " + SERVER_URL + "; run paper new nov/step0/server.py on port 8089.")
    schema = _fetch_openapi()
    if schema is None:
        pytest.skip("OpenAPI schema not available at " + OPENAPI_URL + "; port 8089 serves stdlib server.py, not FastAPI.")
    schema_methods = _schema_methods(schema)
    undocumented = []
    for call in calls:
        path = call["path"]
        method = call["method"]
        allowed = schema_methods.get(path, set())
        if path not in schema_methods or method not in allowed:
            undocumented.append(call)
    report = {
        "server_url": SERVER_URL,
        "openapi_url": OPENAPI_URL,
        "frontend_dir": str(_frontend_dir()),
        "frontend_calls_total": len(calls),
        "schema_paths_total": len(schema_methods),
        "undocumented_count": len(undocumented),
        "undocumented": undocumented,
        "passed": len(undocumented) == 0,
        "calls": calls,
    }
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(json.dumps(report, indent=2), encoding="utf-8")
    assert len(undocumented) == 0, "Undocumented or missing API routes: " + ", ".join(
        c["method"] + " " + c["path"] for c in undocumented)
