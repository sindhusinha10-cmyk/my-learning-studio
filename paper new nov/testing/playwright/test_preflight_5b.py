import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

NOV_ROOT = Path(__file__).resolve().parents[2]
SVG_DIR = NOV_ROOT / "step3" / "templates" / "svg"
REPORT_PATH = Path(__file__).resolve().parent / "preflight_5b_report.json"

if str(NOV_ROOT) not in sys.path:
    sys.path.insert(0, str(NOV_ROOT))

EXPECTED_SVGS = [
    "timeline.svg",
    "infographic.svg",
    "history_connect_mp.svg",
    "fact_burster.svg",
    "comic_callout.svg",
]

EM_DASH = "\u2014"
EN_DASH = "\u2013"
_DASH_RE = re.compile("[" + EM_DASH + EN_DASH + "]")

_DOT = chr(46)
_PHASE_SUBSTR_RE = re.compile(r"phase-[A-Za-z0-9_-]*", re.IGNORECASE)


def _local_tag(tag):
    if "}" in tag:
        return tag.split("}", 1)[1]
    return tag


def _check_svg_viewbox(svg_path):
    text_content = svg_path.read_text(encoding="utf-8", errors="replace")
    try:
        root = ET.fromstring(text_content)
    except ET.ParseError as e:
        return {"valid": False, "error": "XML parse error: " + str(e)}
    attrs = root.attrib
    vb = attrs.get("viewBox", "") or attrs.get("viewbox", "")
    if not vb:
        return {"valid": False, "error": "missing viewBox"}
    parts = vb.split()
    if len(parts) != 4:
        return {"valid": False, "error": "viewBox must have 4 values: " + vb}
    try:
        [float(p) for p in parts]
    except ValueError:
        return {"valid": False, "error": "viewBox values not numeric: " + vb}
    return {"valid": True, "viewBox": vb}


def _check_svg_title_desc(svg_path):
    text_content = svg_path.read_text(encoding="utf-8", errors="replace")
    try:
        root = ET.fromstring(text_content)
    except ET.ParseError as e:
        return {"has_title": False, "has_desc": False, "error": "XML parse error: " + str(e)}
    has_title = False
    has_desc = False
    for el in root.iter():
        tag = _local_tag(el.tag)
        if tag == "title":
            has_title = True
        if tag == "desc":
            has_desc = True
    return {"has_title": has_title, "has_desc": has_desc}


def _scan_content(text):
    dash_hits = []
    phase_hits = []
    for i, line in enumerate(text.splitlines(), 1):
        if _DASH_RE.search(line):
            dash_hits.append({"line": i, "snippet": line.strip()[:120]})
        for m in _PHASE_SUBSTR_RE.finditer(line):
            phase_hits.append({"line": i, "token": m.group(0), "snippet": line.strip()[:120]})
    return dash_hits, phase_hits


def test_preflight_5b_before_rendering():
    report = {"checks": [], "all_pass": True, "failures": []}

    # Preflight checks run on source SVG templates BEFORE rendering:
    # 1. no dashes (U+2013/U+2014)
    # 2. no phase-* tokens
    # 3. valid SVG viewBox
    # 4. svg title + desc present
    # 5. story caption present (desc serves as story caption)

    for name in EXPECTED_SVGS:
        svg_path = SVG_DIR / name
        if not svg_path.is_file():
            report["failures"].append("missing expected SVG: " + name)
            report["all_pass"] = False
            continue
        content = svg_path.read_text(encoding="utf-8", errors="replace")
        dash_hits, phase_hits = _scan_content(content)
        vb = _check_svg_viewbox(svg_path)
        td = _check_svg_title_desc(svg_path)

        check_results = {
            "1_no_dashes": len(dash_hits) == 0,
            "2_no_phase_tokens": len(phase_hits) == 0,
            "3_valid_viewbox": vb["valid"],
            "4_title_and_desc": bool(td.get("has_title") and td.get("has_desc")),
            "5_story_caption": bool(td.get("has_desc")),
        }
        all_pass = all(check_results.values())

        entry = {
            "file": "step3/templates/svg/" + name,
            "checks": check_results,
            "dash_hits": dash_hits,
            "phase_hits": phase_hits,
            "viewbox": vb.get("viewBox", vb.get("error", "")),
            "all_pass": all_pass,
        }
        report["checks"].append(entry)
        if not all_pass:
            report["all_pass"] = False
            failed = [k for k, v in check_results.items() if not v]
            report["failures"].append("step3/templates/svg/" + name + ": failed checks " + ", ".join(failed))

    # Rendered SVG output (runtime/work): objective safety checks only (1, 2, 3).
    # Title/desc + story caption are authoring-time requirements on source templates.
    for search_root in (NOV_ROOT / "work", NOV_ROOT / "runtime"):
        if not search_root.is_dir():
            continue
        for svg_path in sorted(search_root.rglob("*.svg")):
            try:
                rel = svg_path.relative_to(NOV_ROOT)
            except ValueError:
                rel = svg_path
            content = svg_path.read_text(encoding="utf-8", errors="replace")
            dash_hits, phase_hits = _scan_content(content)
            vb = _check_svg_viewbox(svg_path)

            check_results = {
                "1_no_dashes": len(dash_hits) == 0,
                "2_no_phase_tokens": len(phase_hits) == 0,
                "3_valid_viewbox": vb["valid"],
            }
            all_pass = all(check_results.values())

            entry = {
                "file": str(rel),
                "checks": check_results,
                "dash_hits": dash_hits,
                "phase_hits": phase_hits,
                "viewbox": vb.get("viewBox", vb.get("error", "")),
                "all_pass": all_pass,
                "rendered_output": True,
            }
            report["checks"].append(entry)
            if not all_pass:
                report["all_pass"] = False
                failed = [k for k, v in check_results.items() if not v]
                report["failures"].append(str(rel) + ": failed checks " + ", ".join(failed))

    REPORT_PATH.write_text(json.dumps(report, indent=2), encoding="utf-8")
    assert report["all_pass"], "5B-Preflight violations: " + "; ".join(report["failures"])
