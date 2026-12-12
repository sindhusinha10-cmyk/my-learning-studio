import json
import importlib.util
import sys
from pathlib import Path

import pytest

NOV_ROOT = Path(__file__).resolve().parents[2]
CHECKERS_DIR = NOV_ROOT / "step3" / "checkers"
REPORT_PATH = Path(__file__).resolve().parent / "xss_sanitization_report.json"

if str(NOV_ROOT) not in sys.path:
    sys.path.insert(0, str(NOV_ROOT))


def _load_package_module(dotted_name, file_path):
    spec = importlib.util.spec_from_file_location(dotted_name, file_path)
    mod = importlib.util.module_from_spec(spec)
    mod.__package__ = ".".join(dotted_name.split(".")[:-1])
    sys.modules[dotted_name] = mod
    spec.loader.exec_module(mod)
    return mod


XSS_VECTORS = [
    '<script>alert("xss")</script>',
    '<script src="https://evil.com/payload.js"></script>',
    '<img onerror="alert(1)" src="x">',
    '<div onclick="alert(1)">click</div>',
    '<body onload="alert(1)">',
    '<a href="javascript:alert(1)">click</a>',
    '<iframe src="javascript:alert(1)"></iframe>',
    '<svg onload="alert(1)">',
    '<details open ontoggle="alert(1)">',
]

CLEAN_HTML = """<html><body>
<h1>Chapter Title</h1>
<p>Why did this happen? Because of historical context.</p>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-labelledby="t d">
  <title id="t">Chart</title>
  <desc id="d">A chart showing data.</desc>
  <text class="label" x="10" y="10">Data</text>
</svg>
<p class="svg-story">This shows the trend over time.</p>
<div class="exam-companion" id="exam-companion">MCQs and mains practice at the end.</div>
</body></html>"""


def _contains_xss(html):
    low = html.lower()
    hits = []
    if "<script" in low:
        hits.append("script tag")
    for handler in (
        "onclick", "onload", "onerror", "onchange",
        "onsubmit", "onmouseover", "ontoggle",
    ):
        if handler + "=" in low:
            hits.append(handler)
    if "javascript:" in low:
        hits.append("javascript URL")
    return hits


def _safe_call(checker_mod, fn_name, html):
    fn = getattr(checker_mod, fn_name)
    try:
        result = fn(chapter_html=html)
    except Exception as e:
        return {"ok": False, "error": str(e), "crashed": True}
    return {
        "ok": bool(result.get("ok")),
        "score": result.get("score", 0),
        "failures": result.get("failures", []),
        "crashed": False,
    }


def test_xss_sanitization_through_step3_checkers():
    section_10 = _load_package_module(
        "step3.checkers.section_10", CHECKERS_DIR / "section_10.py"
    )
    svg_checker = _load_package_module(
        "step3.checkers.svg_image_validation", CHECKERS_DIR / "svg_image_validation.py"
    )
    style_checker = _load_package_module(
        "step3.checkers.storytelling_teaching_style",
        CHECKERS_DIR / "storytelling_teaching_style.py",
    )

    report = {"vectors": [], "all_rejected": True, "no_crashes": True}

    for vector in XSS_VECTORS:
        malicious_html = CLEAN_HTML + "\n" + vector
        xss_hits = _contains_xss(malicious_html)
        assert xss_hits, "test vector not present: " + vector

        svg_result = _safe_call(
            svg_checker, "check_svg_image_validation", malicious_html
        )
        style_result = _safe_call(
            style_checker, "check_storytelling_teaching_style", malicious_html
        )

        if svg_result["crashed"] or style_result["crashed"]:
            report["no_crashes"] = False

        rejected = (not svg_result["ok"]) or (not style_result["ok"])
        report["vectors"].append({
            "vector": vector[:90],
            "xss_hits": xss_hits,
            "svg_checker_ok": svg_result["ok"],
            "svg_checker_score": svg_result["score"],
            "svg_checker_crashed": svg_result["crashed"],
            "style_checker_ok": style_result["ok"],
            "style_checker_score": style_result["score"],
            "style_checker_crashed": style_result["crashed"],
            "rejected_by_checkers": rejected,
        })
        if not rejected:
            report["all_rejected"] = False

    svg_clean = _safe_call(
        svg_checker, "check_svg_image_validation", CLEAN_HTML
    )
    style_clean = _safe_call(
        style_checker, "check_storytelling_teaching_style", CLEAN_HTML
    )
    report["control"] = {
        "clean_html_svg_ok": svg_clean["ok"],
        "clean_html_style_ok": style_clean["ok"],
        "clean_html_svg_crashed": svg_clean["crashed"],
        "clean_html_style_crashed": style_clean["crashed"],
    }

    REPORT_PATH.write_text(json.dumps(report, indent=2), encoding="utf-8")
    assert report["no_crashes"], "checker crashed on XSS input"
    assert report["all_rejected"], "XSS vector accepted as clean by both checkers: " + json.dumps(
        report["vectors"], indent=2
    )
