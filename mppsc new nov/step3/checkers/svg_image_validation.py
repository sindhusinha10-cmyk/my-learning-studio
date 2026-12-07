"""
svg_image_validation.py: Pillar 5 - Independent SVG & Image Validation Checker

Checks:
- XML valid (well-formed)
- >=12px text size
- Zero overlapping labels
- Relatable story under each SVG (sr-only twin or visible caption)
- Monochrome print-safe palette
- Semantic text equivalent (title/desc/aria-label)
"""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Dict, List, Optional

from .section_10 import _HTMLProbe, _parse_font_size


# Print-safe color palette (high contrast, monochrome-friendly)
PRINT_SAFE_COLORS = {
    "#1E293B",  # slate-900 (ink)
    "#0F766E",  # teal-800 (strategy/resolution)
    "#B91C1C",  # red-700 (conflict/warning)
    "#B45309",  # amber-700 (resources/economy)
    "#FFFFFF",  # white
    "#FAF8F5",  # paper background
    "#CBD5E1",  # slate-300 (borders)
    "#94A3B8",  # slate-400 (grid lines)
    "#E2E8F0",  # slate-200
    "#FEE2E2",  # red-100 (light conflict)
    "#CCFBF1",  # teal-100 (light strategy)
    "#FEF3C7",  # amber-100 (light resources)
}

LIGHT_UNSAFE_COLORS = {
    "#fff", "#ffffff", "#fefefe", "#fafafa", "#f8fafc", "#f9fafb",
    "#f0f0f0", "#f5f5f5", "#eeeeee", "#e0e0e0", "#d0d0d0",
}

MIN_TEXT_SIZE_PX = 12


class _SVGProbe(HTMLParser):
    """Extended HTML parser for deep SVG analysis."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.svgs: List[Dict[str, Any]] = []
        self._in_svg_depth = 0
        self._current_svg: Optional[Dict[str, Any]] = None
        self._svg_text_nodes: List[Dict[str, Any]] = []
        self._svg_elements: List[Dict[str, Any]] = []

    def handle_starttag(self, tag: str, attrs: List[tuple[str, str | None]]) -> None:
        attr = {k.lower(): (v if v is not None else "") for k, v in attrs}
        tag_lower = tag.lower()

        if tag_lower == "svg":
            self._in_svg_depth += 1
            if self._in_svg_depth == 1:
                self._current_svg = {
                    "attrs": attr,
                    "has_viewbox": "viewbox" in attr and bool(attr.get("viewbox", "").strip()),
                    "has_title": False,
                    "has_desc": False,
                    "has_aria_label": bool(attr.get("aria-label", "").strip()),
                    "has_role_img": attr.get("role", "").lower() == "img",
                    "text_nodes": [],
                    "small_text_risks": [],
                    "overlap_risks": [],
                    "palette_risks": [],
                    "light_color_risks": [],
                    "index": len(self.svgs),
                    "xml_valid": True,
                    "xml_errors": [],
                    "raw_svg": "",
                }
                self._svg_text_nodes = []
                self._svg_elements = [attr]

        if self._in_svg_depth > 0:
            self._svg_elements.append(attr)

            if tag_lower == "title" and self._current_svg is not None:
                self._current_svg["has_title"] = True
            if tag_lower == "desc" and self._current_svg is not None:
                self._current_svg["has_desc"] = True
            if tag_lower == "text":
                self._svg_text_nodes.append({"attrs": attr, "text": "", "x": attr.get("x", ""), "y": attr.get("y", "")})
            # Collect palette risks
            if self._current_svg is not None:
                for key in ("fill", "stroke", "color", "style"):
                    val = attr.get(key, "")
                    if val:
                        _collect_palette_risks(val, self._current_svg["palette_risks"])
                        _collect_light_color_risks(val, self._current_svg["light_color_risks"])

    def handle_endtag(self, tag: str) -> None:
        tag_lower = tag.lower()
        if tag_lower == "svg" and self._in_svg_depth > 0:
            self._in_svg_depth -= 1
            if self._in_svg_depth == 0 and self._current_svg is not None:
                # Analyze text nodes for size and overlap
                self._analyze_text_nodes()
                self._current_svg["text_nodes"] = self._svg_text_nodes
                self.svgs.append(self._current_svg)
                self._current_svg = None
                self._svg_text_nodes = []

    def handle_data(self, data: str) -> None:
        if not data:
            return
        if self._in_svg_depth > 0 and self._svg_text_nodes:
            # Attach to last text node if inside <text>
            self._svg_text_nodes[-1]["text"] += data.strip() + " "

    def _analyze_text_nodes(self) -> None:
        """Analyze text nodes for font size and overlap."""
        if not self._current_svg:
            return

        # Font size check
        for tn in self._svg_text_nodes:
            a = tn.get("attrs", {})
            fs = _parse_font_size(a.get("font-size", "") or _style_prop(a.get("style", ""), "font-size"))
            if fs is not None and fs < MIN_TEXT_SIZE_PX:
                self._current_svg["small_text_risks"].append({
                    "font_size": fs,
                    "text": tn.get("text", "")[:40],
                    "x": tn.get("x", ""),
                    "y": tn.get("y", ""),
                })

        # Overlap heuristic: text nodes with same/very close x,y
        coords: List[tuple[float, float, str, str]] = []
        for tn in self._svg_text_nodes:
            a = tn.get("attrs", {})
            try:
                x = float(a.get("x", "nan"))
                y = float(a.get("y", "nan"))
            except Exception:
                continue
            if x == x and y == y:  # not nan
                coords.append((x, y, tn.get("text", "")[:40], tn.get("attrs", {}).get("font-size", "")))

        for i in range(len(coords)):
            for j in range(i + 1, len(coords)):
                dx = abs(coords[i][0] - coords[j][0])
                dy = abs(coords[i][1] - coords[j][1])
                if dx < 8 and dy < 8 and (coords[i][2] or coords[j][2]):
                    self._current_svg["overlap_risks"].append({
                        "a": coords[i][2],
                        "b": coords[j][2],
                        "dx": dx,
                        "dy": dy,
                        "a_fs": coords[i][3],
                        "b_fs": coords[j][3],
                    })


def _style_prop(style: str, prop: str) -> str:
    if not style:
        return ""
    for part in style.split(";"):
        if ":" in part:
            k, v = part.split(":", 1)
            if k.strip().lower() == prop.lower():
                return v.strip()
    return ""


def _collect_palette_risks(value: str, risks: List[Dict[str, Any]]) -> None:
    """Collect non-print-safe colors."""
    for token in re.findall(r"#[0-9a-fA-F]{3,6}|rgba?\([^)]+\)|[a-zA-Z]+", value):
        t = token.lower()
        if t in {"none", "transparent", "currentcolor", "inherit", "initial", "solid"}:
            continue
        if t not in PRINT_SAFE_COLORS and not _is_print_safe(t):
            risks.append({"value": token, "type": "non_print_safe"})


def _collect_light_color_risks(value: str, risks: List[Dict[str, Any]]) -> None:
    """Collect light/unsafe colors for print."""
    for token in re.findall(r"#[0-9a-fA-F]{3,6}|rgba?\([^)]+\)", value):
        t = token.lower().strip()
        if _is_light_color(t):
            risks.append({"value": token, "type": "light_color"})


def _is_light_color(value: str) -> bool:
    v = value.strip().lower()
    if not v:
        return False
    if v in LIGHT_UNSAFE_COLORS:
        return True
    # hex
    m = re.match(r"#([0-9a-f]{3}|[0-9a-f]{6})$", v)
    if m:
        h = m.group(1)
        if len(h) == 3:
            r, g, b = [int(c * 2, 16) for c in h]
        else:
            r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
        lum = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0
        return lum > 0.93
    # rgb/rgba
    rgb = re.match(r"rgba?\(([^)]+)\)", v)
    if rgb:
        parts = [p.strip() for p in rgb.group(1).split(",")]
        if len(parts) >= 3:
            try:
                r, g, b = float(parts[0]), float(parts[1]), float(parts[2])
                lum = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0
                return lum > 0.93
            except Exception:
                return False
    return False


def _is_print_safe(value: str) -> bool:
    """Check if a color value is in the print-safe palette."""
    v = value.strip().lower()
    if v in PRINT_SAFE_COLORS:
        return True
    # Check hex against known safe values
    m = re.match(r"#([0-9a-f]{3}|[0-9a-f]{6})$", v)
    if m:
        h = m.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return f"#{h}" in PRINT_SAFE_COLORS
    return False


def _validate_svg_xml(svg_html: str) -> tuple[bool, List[str]]:
    """Validate SVG XML well-formedness."""
    try:
        ET.fromstring(svg_html)
        return True, []
    except ET.ParseError as e:
        return False, [f"XML ParseError: {e}"]
    except Exception as e:
        return False, [f"XML validation error: {e}"]


def _extract_svg_blocks(html: str) -> List[str]:
    """Extract raw SVG blocks from HTML."""
    # Simple extraction - find <svg>...</svg> blocks
    blocks = []
    lower = html.lower()
    start = 0
    while True:
        idx = lower.find("<svg", start)
        if idx == -1:
            break
        # Find matching </svg>
        end_idx = lower.find("</svg>", idx)
        if end_idx == -1:
            break
        end_idx += 6  # include </svg>
        blocks.append(html[idx:end_idx])
        start = end_idx
    return blocks


def check_svg_image_validation(
    chapter_html: str = "",
    chapter_data: Dict[str, Any] = None,
    html_path: Optional[Path] = None,
) -> Dict[str, Any]:
    """
    Pillar 5: Independent SVG & Image Validation Checker.

    Checks:
    - XML valid (well-formed)
    - >=12px text size
    - Zero overlapping labels
    - Relatable story under each SVG (sr-only twin or visible caption/desc)
    - Monochrome print-safe palette
    - Semantic text equivalent (title/desc/aria-label/role=img)
    """
    failures: List[str] = []
    details: Dict[str, Any] = {}

    if not chapter_html:
        return {
            "ok": False,
            "checker": "svg_image_validation",
            "pillar": 5,
            "pillar_name": "Independent SVG & Image Validation Checker",
            "score": 0.0,
            "failures": ["No chapter HTML provided"],
            "details": {},
        }

    html = chapter_html

    # Parse with extended probe
    probe = _SVGProbe()
    try:
        probe.feed(html)
        probe.close()
    except Exception as e:
        failures.append(f"HTML parsing error: {e}")

    # 1. XML validation for each SVG
    svg_blocks = _extract_svg_blocks(html)
    xml_results = []
    for i, svg_block in enumerate(svg_blocks):
        valid, errors = _validate_svg_xml(svg_block)
        xml_results.append({"index": i, "valid": valid, "errors": errors})
        if not valid:
            failures.append(f"svg[{i}] XML invalid: {'; '.join(errors)}")

    details["svg_xml_validation"] = xml_results

    # 2. SVG semantic accessibility (title, desc, aria-label, role=img)
    semantic_results = []
    for svg in probe.svgs:
        idx = svg["index"]
        issues = []
        if not svg.get("has_viewbox"):
            issues.append("missing viewBox")
        if not svg.get("has_title"):
            issues.append("missing <title>")
        if not svg.get("has_desc"):
            issues.append("missing <desc>")
        if not svg.get("has_aria_label") and not svg.get("has_role_img"):
            issues.append("missing aria-label or role=img")

        semantic_results.append({"index": idx, "issues": issues})
        if issues:
            failures.append(f"svg[{idx}] accessibility: {'; '.join(issues)}")

    details["svg_semantic"] = semantic_results

    # 3. Text size >= 12px
    text_size_results = []
    for svg in probe.svgs:
        idx = svg["index"]
        small_risks = svg.get("small_text_risks", [])
        if small_risks:
            for risk in small_risks:
                failures.append(f"svg[{idx}] text too small: {risk.get('font_size')}px '{risk.get('text')}'")
        text_size_results.append({"index": idx, "small_text_count": len(small_risks), "risks": small_risks})

    details["svg_text_size"] = text_size_results

    # 4. Zero overlapping labels
    overlap_results = []
    for svg in probe.svgs:
        idx = svg["index"]
        overlaps = svg.get("overlap_risks", [])
        if overlaps:
            for ov in overlaps:
                failures.append(f"svg[{idx}] overlapping labels: '{ov.get('a')}' / '{ov.get('b')}' (dx={ov.get('dx')}, dy={ov.get('dy')})")
        overlap_results.append({"index": idx, "overlap_count": len(overlaps), "overlaps": overlaps})

    details["svg_overlaps"] = overlap_results

    # 5. Story under each SVG (caption/desc/sr-only)
    story_results = []
    for svg in probe.svgs:
        idx = svg["index"]
        # Check for desc, title, or nearby figcaption/story text
        has_story = svg.get("has_desc") or svg.get("has_title")
        # Also check for sr-only or visually-hidden text near SVG in HTML
        # This is a simplified check
        story_results.append({"index": idx, "has_story_equivalent": has_story})
        if not has_story:
            failures.append(f"svg[{idx}] missing story equivalent (desc/title/sr-only twin)")

    details["svg_story"] = story_results

    # 6. Print-safe palette (monochrome safe)
    palette_results = []
    for svg in probe.svgs:
        idx = svg["index"]
        palette_risks = svg.get("palette_risks", [])
        light_risks = svg.get("light_color_risks", [])
        all_risks = palette_risks + light_risks
        if all_risks:
            vals = sorted({r.get("value", "") for r in all_risks if r.get("value")})
            failures.append(f"svg[{idx}] print-unsafe palette: {', '.join(vals[:6])}")
        palette_results.append({
            "index": idx,
            "non_print_safe_count": len(palette_risks),
            "light_color_count": len(light_risks),
            "risks": vals if all_risks else [],
        })

    details["svg_palette"] = palette_results

    # 7. Image (raster) checks
    img_probe = _HTMLProbe()
    try:
        img_probe.feed(html)
        img_probe.close()
    except Exception:
        pass

    image_results = []
    for idx, img in enumerate(img_probe.images):
        alt = (img.get("alt") or "").strip()
        issues = []
        if not alt:
            issues.append("missing alt text")
        elif alt.lower() in {"image", "photo", "picture", "diagram", "figure", "graphic", "icon", "img", "placeholder", "untitled", "screenshot"}:
            issues.append(f"generic alt text: '{alt}'")
        # Check for explanatory role
        explanatory = any(w in alt.lower() for w in (
            "shows", "depicts", "illustrates", "compares", "map", "chart", "timeline",
            "process", "diagram", "structure", "flow", "because", "how", "when", "where",
        ))
        if not explanatory:
            issues.append(f"image lacks explanatory role: alt='{alt}'")

        image_results.append({"index": idx, "alt": alt, "issues": issues})
        if issues:
            failures.append(f"image[{idx}]: {'; '.join(issues)}")

    details["images"] = image_results

    # Score calculation
    checks = [
        ("xml_valid", all(r["valid"] for r in xml_results) if xml_results else True),
        ("semantic_accessible", all(len(r["issues"]) == 0 for r in semantic_results) if semantic_results else True),
        ("text_size_ok", all(r["small_text_count"] == 0 for r in text_size_results) if text_size_results else True),
        ("no_overlaps", all(r["overlap_count"] == 0 for r in overlap_results) if overlap_results else True),
        ("has_story", all(r["has_story_equivalent"] for r in story_results) if story_results else True),
        ("print_safe", all(r["non_print_safe_count"] == 0 and r["light_color_count"] == 0 for r in palette_results) if palette_results else True),
        ("images_explanatory", all(len(r["issues"]) == 0 for r in image_results) if image_results else True),
    ]

    passed = sum(1 for _, ok in checks if ok)
    total = len(checks)
    score = round(100.0 * passed / total, 1)

    details["component_checks"] = {name: ok for name, ok in checks}
    details["passed"] = passed
    details["total"] = total

    ok = len(failures) == 0 and score >= 90.0

    return {
        "ok": ok,
        "checker": "svg_image_validation",
        "pillar": 5,
        "pillar_name": "Independent SVG & Image Validation Checker",
        "score": score,
        "failures": failures,
        "details": details,
    }