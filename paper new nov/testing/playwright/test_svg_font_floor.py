import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

NOV_ROOT = Path(__file__).resolve().parents[2]
SVG_DIR = NOV_ROOT / "step3" / "templates" / "svg"
REPORT_PATH = Path(__file__).resolve().parent / "svg_font_floor_report.json"

EXPECTED_SVGS = [
    "timeline.svg",
    "infographic.svg",
    "history_connect_mp.svg",
    "fact_burster.svg",
    "comic_callout.svg",
]

MIN_FONT_SIZE_PX = 12
SVG_NS = "http://www.w3.org/2000/svg"


def _parse_font_size(value):
    if not value:
        return None
    v = str(value).strip().lower().replace("!important", "").strip()
    m = re.match(r"([0-9]*\.?[0-9]+)\s*(px|pt|em|rem)?", v)
    if not m:
        return None
    try:
        num = float(m.group(1))
    except ValueError:
        return None
    unit = m.group(2)
    if unit == "pt":
        return num * 1.333
    if unit in ("em", "rem"):
        return num * 16
    return num


def _style_prop(style, prop):
    if not style:
        return ""
    for part in style.split(";"):
        if ":" in part:
            k, v = part.split(":", 1)
            if k.strip().lower() == prop.lower():
                return v.strip()
    return ""


def _local_tag(tag):
    if "}" in tag:
        return tag.split("}", 1)[1]
    return tag


def _extract_css_class_sizes(css_text):
    class_sizes = {}
    for rule_match in re.finditer(r"\.([a-zA-Z0-9_-]+)\s*\{([^}]*)\}", css_text):
        cls = rule_match.group(1)
        body = rule_match.group(2)
        fs = None
        font_m = re.search(r"\bfont\s*:\s*([^;}]+)", body)
        if font_m:
            fs = _parse_font_size(font_m.group(1))
        if fs is None:
            size_m = re.search(r"\bfont-size\s*:\s*([^;}]+)", body)
            if size_m:
                fs = _parse_font_size(size_m.group(1))
        if fs is not None:
            class_sizes[cls] = fs
    return class_sizes


def _check_svg_file(svg_path):
    results = []
    errors = []
    text_content = svg_path.read_text(encoding="utf-8", errors="replace")
    try:
        root = ET.fromstring(text_content)
    except ET.ParseError as e:
        errors.append("XML parse error: " + str(e))
        return results, errors

    class_sizes = {}
    for style_el in root.iter():
        if _local_tag(style_el.tag) == "style":
            class_sizes.update(_extract_css_class_sizes(style_el.text or ""))

    for text_el in root.iter():
        if _local_tag(text_el.tag) != "text":
            continue
        attrs = text_el.attrib
        fs = _parse_font_size(attrs.get("font-size", ""))
        if fs is None:
            fs = _parse_font_size(_style_prop(attrs.get("style", ""), "font-size"))
        if fs is None:
            classes = (attrs.get("class", "") or "").split()
            for cls in classes:
                if cls in class_sizes:
                    fs = class_sizes[cls]
                    break
        results.append({
            "text": (text_el.text or "").strip()[:50],
            "x": attrs.get("x", ""),
            "y": attrs.get("y", ""),
            "class": attrs.get("class", ""),
            "font_size_px": fs,
            "floor_ok": fs is not None and fs >= MIN_FONT_SIZE_PX,
        })
    return results, errors


def test_svg_font_floor_print_safety():
    report = {"checked_files": [], "all_ok": True, "failures": []}

    for name in EXPECTED_SVGS:
        svg_path = SVG_DIR / name
        if not svg_path.is_file():
            report["failures"].append("missing expected SVG: " + name)
            report["all_ok"] = False
            continue
        results, errors = _check_svg_file(svg_path)
        file_ok = True
        if errors:
            file_ok = False
            report["failures"].extend([name + ": " + e for e in errors])
        for r in results:
            if not r["floor_ok"]:
                file_ok = False
                report["failures"].append(
                    name + ": text below 12px floor: " + str(r)
                )
        report["checked_files"].append({
            "file": name,
            "text_elements": len(results),
            "below_floor": sum(1 for r in results if not r["floor_ok"]),
            "ok": file_ok,
        })
        if not file_ok:
            report["all_ok"] = False

    for search_root in (NOV_ROOT / "work", NOV_ROOT / "runtime"):
        if not search_root.is_dir():
            continue
        for svg_path in sorted(search_root.rglob("*.svg")):
            rel = svg_path.relative_to(NOV_ROOT)
            results, errors = _check_svg_file(svg_path)
            file_ok = True
            if errors:
                file_ok = False
                report["failures"].append(str(rel) + ": " + "; ".join(errors))
            for r in results:
                if not r["floor_ok"]:
                    file_ok = False
                    report["failures"].append(
                        str(rel) + ": text below 12px floor: " + str(r)
                    )
            report["checked_files"].append({
                "file": str(rel),
                "text_elements": len(results),
                "below_floor": sum(1 for r in results if not r["floor_ok"]),
                "ok": file_ok,
                "rendered_output": True,
            })
            if not file_ok:
                report["all_ok"] = False

    REPORT_PATH.write_text(json.dumps(report, indent=2), encoding="utf-8")
    assert report["all_ok"], "SVG font-floor violations: " + "; ".join(report["failures"])
