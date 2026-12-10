"""UI & Asset Verification Tests (Matte Light/Dark Theme, CSRF Meta, 404 Handling)."""
from __future__ import annotations

import urllib.error
import urllib.request
from pathlib import Path

try:
    import allure
except ModuleNotFoundError:  # allure reporting is optional; the tests must still run without it
    class _AllureStandIn:
        """Minimal decorator stand-in used when allure-python is not installed."""

        def __getattr__(self, _name):
            def _decorator(*args, **kwargs):
                if len(args) == 1 and callable(args[0]) and not kwargs:
                    return args[0]
                return lambda fn: fn

            return _decorator

    allure = _AllureStandIn()
import pytest

ROOT = Path(__file__).resolve().parents[2]


def _live_server_up(base: str = "http://127.0.0.1:8089") -> bool:
    try:
        with urllib.request.urlopen(f"{base}/api/state", timeout=2) as r:
            return r.status == 200
    except Exception:
        return False


@allure.feature("Frontend UI - Matte Theme & Bundle")
@allure.story("TC-12 Positive: Built React CSS includes Matte Light and Dark themes + live CSRF meta")
def test_tc12_ui_matte_themes_and_live_html():
    css_files = list((ROOT / "frontend" / "dist" / "assets").glob("*.css"))
    assert css_files, "Built frontend CSS missing"
    css_text = css_files[0].read_text(encoding="utf-8")
    assert '[data-theme="light"]' in css_text or '[data-theme=light]' in css_text
    assert '[data-theme="dark"]' in css_text or '[data-theme=dark]' in css_text

    if _live_server_up():
        with urllib.request.urlopen("http://127.0.0.1:8089/", timeout=5) as r:
            html = r.read().decode("utf-8")
            assert r.status == 200
            assert 'name="csrf-token"' in html
            assert "MPPSC Factory Studio" in html or "root" in html


@allure.feature("Frontend & API - Error Handling")
@allure.story("TC-13 Negative: Unknown /api route returns 404")
@pytest.mark.skipif(not _live_server_up(), reason="Live server on 127.0.0.1:8089 is not running")
def test_tc13_unknown_api_route_returns_404():
    with pytest.raises(urllib.error.HTTPError) as exc:
        urllib.request.urlopen("http://127.0.0.1:8089/api/does-not-exist", timeout=5)
    assert exc.value.code == 404
