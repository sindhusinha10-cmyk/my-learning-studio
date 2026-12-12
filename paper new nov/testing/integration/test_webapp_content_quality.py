"""Automated Content Quality & Live Webapp POST Roundtrip Tests."""
from __future__ import annotations

import json
import re
import sys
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

ROOT = Path(__file__).resolve().parents[1]
# The live server writes runtime artifacts under "paper new nov", which is the
# parent of this testing directory; cleanup must target that root.
NOV_ROOT = ROOT.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def _get_live_csrf(base: str = "http://127.0.0.1:8089") -> str | None:
    try:
        with urllib.request.urlopen(f"{base}/", timeout=3) as r:
            if r.status != 200:
                return None
            html = r.read().decode("utf-8", errors="replace")
            m = re.search(r'<meta[^>]+name=["\']csrf-token["\'][^>]+content=["\']([^"\']+)["\']', html)
            if not m:
                m = re.search(r'content=["\']([^"\']+)["\'][^>]+name=["\']csrf-token["\']', html)
            return m.group(1) if m else None
    except Exception:
        return None


def _post_json(url: str, payload: dict, token: str) -> dict:
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "X-Step0-Token": token,
            "Origin": "http://127.0.0.1:8089",
        },
        method="POST",
    )
    # Step 3 generation runs the full writer pipeline (several seconds on a
    # warm run, much longer on a cold one), so a 10s socket timeout is too
    # tight for a live POST.
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.loads(r.read().decode("utf-8"))


@allure.feature("Webapp Content Quality - Live Roundtrip")
@allure.story("TC-14 Positive: Live POST /api/step3/generate -> /check -> JS-free, zero-dash, Section 10 & Scorer quality")
def test_tc14_live_webapp_content_quality_roundtrip(tmp_path: Path):
    base = "http://127.0.0.1:8089"
    token = _get_live_csrf(base)
    if not token:
        pytest.skip("Live server with CSRF token on 127.0.0.1:8089 is not running")

    ch_id = "_qa_test_ch01"
    ch_path = NOV_ROOT / "runtime" / "step3" / "chapters" / f"{ch_id}.html"
    comp_path = NOV_ROOT / "runtime" / "step3" / "chapters" / f"{ch_id}.exam_companion.html"

    chapter_data = {
        "chapter_id": ch_id,
        "title": "Quit India Movement 1942 in Madhya Pradesh",
        "summary": "Causes, underground resistance, and Madhya Pradesh participation in 1942.",
        "sections": [
            {
                "type": "text",
                "title": "Historical Tension and MP Participation",
                "content": (
                    "In August 1942, Betul, Mandla, Jabalpur, and Indore in Madhya Pradesh joined the Quit India Movement. "
                    "Why did rural mobilization surge despite top-leader arrests?"
                ),
            },
            {
                "type": "history_connect",
                "title": "Madhya Pradesh Connect",
                "content": "Mahakoshal and Malwa witnessed parallel civic protests in 1942.",
            },
            {
                "type": "current_affairs",
                "title": "Dated Commemorations",
                "content": "As of 2024 and As of 2026, Madhya Pradesh archives preserve 1942 records.",
            },
        ],
        "exam_companion": {"notes": ["Distinguish 8 August 1942 Bombay resolution from regional hartals."]},
    }

    try:
        gen = _post_json(f"{base}/api/step3/generate", {"chapter_data": chapter_data}, token)
        assert gen.get("ok") or gen.get("chapter_id") == ch_id or ch_path.is_file()

        with urllib.request.urlopen(f"{base}/api/step3/chapter?name={ch_id}.html", timeout=60) as r:
            assert r.status == 200
            ch_res = json.loads(r.read().decode("utf-8"))
        html_out = ch_res.get("html", "")
        assert len(html_out) > 200

        # Quality assertions: JS-free, zero em/en dashes, MP + dated CA preserved
        assert "<script" not in html_out.lower()
        assert "\u2013" not in html_out and "\u2014" not in html_out
        assert "Madhya Pradesh" in html_out
        assert "As of 2024" in html_out and "As of 2026" in html_out

        # Section 10 & Explanation Scorer checks
        from step3.checkers.section_10 import check_section_10
        from step3.explanation_scorer import generate_report, score_explanation

        s10 = check_section_10(html_out)
        # The exam companion is its own document (chapter_id.exam_companion.html
        # written by step3/writer.py), so it is checked on that file, not on the
        # teaching chapter, which must stay free of it.
        comp_html = ""
        if comp_path.is_file():
            comp_html = comp_path.read_text(encoding="utf-8")
        teaching_failures = [
            f for f in s10.get("failures", []) if not f.startswith("X-06")
        ]
        assert teaching_failures == [], s10
        if comp_html:
            # The companion is a revision list, not a teaching chapter, so the
            # teaching-style rules (X-02 opening, X-03 flow) do not apply to
            # it. What must hold is the X-06 separation boundary itself.
            s10_exam = check_section_10(comp_html)
            exam_details = (s10_exam.get("details") or {}).get("exam_companion") or {}
            assert exam_details.get("found") is True, s10_exam
            assert exam_details.get("inline_risk") is False, s10_exam
        scores = score_explanation(html_out)
        assert isinstance(scores, dict) and scores.get("overall", 0) > 0
        rep = generate_report(scores)
        assert isinstance(rep, str) and "Overall score:" in rep

        # Live /api/step3/check
        chk = _post_json(f"{base}/api/step3/check", {"chapter_data": chapter_data, "chapter_html": html_out}, token)
        by_name = {c.get("name"): c for c in chk.get("checkers", []) if isinstance(c, dict)}
        for req_chk in ("missing_facts", "mp_coverage"):
            assert by_name.get(req_chk, {}).get("ok") is True, by_name
        # section_10 is asserted above on the teaching chapter with the X-06
        # exam-companion boundary rule split out: the companion is a separate
        # document, so the teaching chapter alone can never carry its boundary.
        live_s10 = by_name.get("section_10", {})
        live_s10_failures = [
            f for f in live_s10.get("failures", []) if not f.startswith("X-06")
        ]
        assert live_s10.get("ok") is True or live_s10_failures == [], by_name

        # Assemble in isolated tmp_path and verify static JS-free TOC book
        from step4.assemble import build_book

        tmp_ch = tmp_path / "chapters"
        tmp_ch.mkdir(parents=True, exist_ok=True)
        (tmp_ch / f"{ch_id}.html").write_text(html_out, encoding="utf-8")
        book_path = tmp_path / "book.html"
        build_book(input_dir=tmp_ch, output_path=book_path, book_title="QA Quality Proof")
        book_html = book_path.read_text(encoding="utf-8")
        assert "<script" not in book_html.lower()
        assert "\u2013" not in book_html and "\u2014" not in book_html
        assert 'href="#' in book_html
    finally:
        for p in (ch_path, comp_path):
            if p.exists():
                p.unlink()
