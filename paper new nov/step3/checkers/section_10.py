"""
section_10.py: Step 3 Section 10 / X-0 quality gate checker.

Enforces teaching style, SVG quality, exam companion separation, and the no-dash
rule on generated chapter HTML (and optional chapter data/manifest).

Deterministic, stdlib-only.
"""
from __future__ import annotations

import json
import re
from html.parser import HTMLParser
from pathlib import Path
from typing import Any


EM_DASH = "\u2014"
EN_DASH = "\u2013"
_DASH_RE = re.compile("[" + EM_DASH + EN_DASH + "]")

CURIOSITY_MARKERS = (
    "why", "how", "what if", "imagine", "wonder", "curious", "curiosity",
    "stakes", "hook", "mystery", "puzzle", "surprising", "strange",
    "ever wondered", "did you know", "let us begin", "let's begin",
    "question", "?", "consider", "picture this", "think about",
)

CAUSAL_MARKERS = (
    "because", "therefore", "as a result", "led to", "caused", "due to",
    "consequently", "so that", "which meant", "this meant", "in turn",
    "triggered", "resulted in", "enabled", "forced", "shaped",
    "backstory", "context", "origin", "why it happened", "cause", "effect",
)

NARRATIVE_MARKERS = (
    "story", "narrative", "journey", "unfold", "drama", "tension",
    "character", "moment", "turning point", "chapter", "scene",
)

EVIDENCE_MARKERS = (
    "evidence", "source", "record", "data", "study", "report", "survey",
    "census", "according to", "ncert", "reference", "citation", "primary",
    "archive", "document", "inscription", "nuance", "however", "although",
    "debate", "limitation", "counter", "on the other hand",
)

EXAM_COMPANION_MARKERS = (
    "exam companion", "exam-companion", "exam_companion", "examcompanion",
)

STORY_MARKERS = (
    "svg-story", "story-under-svg", "visual-story", "figure-story",
    "story", "narration", "narrative", "explanation", "what this shows",
    "what the diagram shows", "reading the",
)

GENERIC_ALT = {
    "image", "photo", "picture", "diagram", "figure", "graphic", "icon",
    "img", "placeholder", "untitled", "screenshot",
}


class _HTMLProbe(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.svgs: list[dict[str, Any]] = []
        self.images: list[dict[str, Any]] = []
        self.headings: list[dict[str, Any]] = []
        self.sections: list[dict[str, Any]] = []
        self._stack: list[dict[str, Any]] = []
        self._text_chunks: list[str] = []
        self._in_svg_depth = 0
        self._current_svg: dict[str, Any] | None = None
        self._svg_text_content: list[str] = []
        self._svg_text_nodes: list[dict[str, Any]] = []
        self._svg_has_title = False
        self._svg_has_desc = False
        self._svg_elements: list[dict[str, Any]] = []

    @property
    def text(self) -> str:
        return " ".join(self._text_chunks)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr = {k.lower(): (v if v is not None else "") for k, v in attrs}
        classes = attr.get("class", "")
        elem_id = attr.get("id", "")
        entry = {"tag": tag.lower(), "attrs": attr, "classes": classes, "id": elem_id}
        self._stack.append(entry)

        if tag.lower() == "svg":
            self._in_svg_depth += 1
            if self._in_svg_depth == 1:
                self._current_svg = {
                    "attrs": attr,
                    "has_viewbox": "viewbox" in attr and bool(attr.get("viewbox", "").strip()),
                    "has_title": False,
                    "has_desc": False,
                    "text_nodes": [],
                    "small_text_risks": [],
                    "palette_risks": [],
                    "index": len(self.svgs),
                }
                self._svg_text_nodes = []
                self._svg_elements = [attr]

        if self._in_svg_depth > 0:
            self._svg_elements.append(attr)
            if tag.lower() == "title" and self._current_svg is not None:
                self._current_svg["has_title"] = True
            if tag.lower() == "desc" and self._current_svg is not None:
                self._current_svg["has_desc"] = True
            if tag.lower() == "text":
                self._svg_text_nodes.append({"attrs": attr, "text": ""})
            # palette checks
            if self._current_svg is not None:
                for key in ("fill", "stroke", "color", "style"):
                    val = attr.get(key, "")
                    if val:
                        _collect_palette_risks(val, self._current_svg["palette_risks"])

        if tag.lower() == "img":
            self.images.append({
                "attrs": attr,
                "alt": attr.get("alt", ""),
                "src": attr.get("src", ""),
                "classes": classes,
                "id": elem_id,
                "parent_classes": " ".join(s.get("classes", "") for s in self._stack[-4:]),
            })

        if tag.lower() in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.headings.append({"tag": tag.lower(), "attrs": attr, "text": "", "classes": classes, "id": elem_id})
        if tag.lower() in {"section", "aside", "div", "article"}:
            self.sections.append({"tag": tag.lower(), "attrs": attr, "classes": classes, "id": elem_id})

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag == "svg" and self._in_svg_depth > 0:
            self._in_svg_depth -= 1
            if self._in_svg_depth == 0 and self._current_svg is not None:
                # compute small-text risks
                for tn in self._svg_text_nodes:
                    a = tn.get("attrs", {})
                    fs = _parse_font_size(a.get("font-size", "") or _style_prop(a.get("style", ""), "font-size"))
                    if fs is not None and fs < 10:
                        self._current_svg["small_text_risks"].append(
                            {"font_size": fs, "text": tn.get("text", "")[:40]}
                        )
                # overlap heuristic: text nodes with same/very close x,y
                coords: list[tuple[float, float, str]] = []
                for tn in self._svg_text_nodes:
                    a = tn.get("attrs", {})
                    try:
                        x = float(a.get("x", "nan"))
                        y = float(a.get("y", "nan"))
                    except Exception:
                        continue
                    if x == x and y == y:  # not nan
                        coords.append((x, y, tn.get("text", "")[:40]))
                for i in range(len(coords)):
                    for j in range(i + 1, len(coords)):
                        dx = abs(coords[i][0] - coords[j][0])
                        dy = abs(coords[i][1] - coords[j][1])
                        if dx < 8 and dy < 8 and (coords[i][2] or coords[j][2]):
                            self._current_svg["small_text_risks"].append(
                                {"overlap": True, "a": coords[i][2], "b": coords[j][2], "dx": dx, "dy": dy}
                            )
                            break
                self._current_svg["text_nodes"] = self._svg_text_nodes
                self.svgs.append(self._current_svg)
                self._current_svg = None
                self._svg_text_nodes = []
        for i in range(len(self._stack) - 1, -1, -1):
            if self._stack[i]["tag"] == tag:
                self._stack.pop(i)
                break

    def handle_data(self, data: str) -> None:
        if not data:
            return
        if any(s["tag"] in {"style", "script", "head", "noscript"} for s in self._stack):
            return
        self._text_chunks.append(data)
        # attach to current heading if inside one
        for i in range(len(self._stack) - 1, -1, -1):
            t = self._stack[i]["tag"]
            if t in {"h1", "h2", "h3", "h4", "h5", "h6"}:
                for h in reversed(self.headings):
                    if h["tag"] == t and h["text"] == "":
                        h["text"] = data.strip()
                        break
                break
        if self._in_svg_depth > 0 and self._svg_text_nodes:
            # attach to last text node if we are inside <text>
            for i in range(len(self._stack) - 1, -1, -1):
                if self._stack[i]["tag"] == "text":
                    self._svg_text_nodes[-1]["text"] += data.strip() + " "
                    break


def _style_prop(style: str, prop: str) -> str:
    if not style:
        return ""
    for part in style.split(";"):
        if ":" in part:
            k, v = part.split(":", 1)
            if k.strip().lower() == prop.lower():
                return v.strip()
    return ""


def _parse_font_size(value: str) -> float | None:
    if not value:
        return None
    v = value.strip().lower().replace("!important", "").strip()
    m = re.match(r"([0-9]*\.?[0-9]+)", v)
    if not m:
        return None
    try:
        num = float(m.group(1))
    except Exception:
        return None
    if v.endswith("px"):
        return num
    if v.endswith("pt"):
        return num * 1.333
    if v.endswith("em") or v.endswith("rem"):
        return num * 16
    # bare number in svg often means px
    if v.endswith("%"):
        return None
    return num


def _is_light_color(value: str) -> bool:
    v = value.strip().lower()
    if not v:
        return False
    if v in {"white", "#fff", "#ffffff", "#fefefe", "#fafafa", "#f8fafc", "#f9fafb"}:
        return True
    # hex
    m = re.match(r"#([0-9a-f]{3}|[0-9a-f]{6})$", v)
    if m:
        h = m.group(1)
        if len(h) == 3:
            r, g, b = [int(c * 2, 16) for c in h]
        else:
            r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
        # relative luminance approximation
        lum = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0
        return lum > 0.93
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


def _collect_palette_risks(value: str, risks: list[dict[str, Any]]) -> None:
    # scan all color-like tokens in value/style fragment
    for token in re.findall(r"#[0-9a-fA-F]{3,6}|rgba?\([^)]+\)|[a-zA-Z]+", value):
        t = token.lower()
        if t in {"none", "transparent", "currentcolor", "inherit", "initial", "solid"}:
            continue
        if _is_light_color(t):
            risks.append({"value": token})


def _has_marker(text: str, markers: tuple[str, ...]) -> bool:
    low = text.lower()
    for m in markers:
        if m == "?":
            if "?" in low:
                return True
        elif m in low:
            return True
    return False


def _slice_opening(html_text: str, probe: _HTMLProbe) -> str:
    # first ~600 chars of visible text, or until second heading
    text = probe.text.strip()
    return text[:800]


def _find_exam_companion(html: str, probe: _HTMLProbe) -> dict[str, Any]:
    low_html = html.lower()
    found = False
    inline_risk = False
    locations: list[str] = []
    for sec in probe.sections:
        cls = sec.get("classes", "").lower()
        sid = sec.get("id", "").lower()
        attrs = sec.get("attrs", {})
        data_boundary = str(attrs.get("data-boundary", "")).lower()
        hay = " ".join([cls, sid, data_boundary])
        if any(m in hay for m in ("exam-companion", "exam_companion", "examcompanion")):
            found = True
            locations.append(sec.get("tag", "section"))
    # also raw string search
    if not found:
        if "exam companion" in low_html or "exam-companion" in low_html or "exam_companion" in low_html:
            found = True
            locations.append("raw")
    # inline risk: exam companion appears inside p/span or not as a separate section/aside boundary
    if found:
        has_boundary = any(
            sec.get("tag") in {"section", "aside"} and
            any(m in (sec.get("classes", "").lower() + " " + sec.get("id", "").lower())
                for m in ("exam-companion", "exam_companion", "examcompanion"))
            for sec in probe.sections
        )
        if not has_boundary:
            # if mentioned only inline, flag
            inline_risk = True
    return {"found": found, "inline_risk": inline_risk, "locations": locations}


def _svg_has_nearby_story(html: str, svg_index: int) -> bool:
    # heuristic: find the nth svg and look for story marker in a window after it
    lower = html.lower()
    starts = [m.start() for m in re.finditer(r"<svg", lower)]
    if svg_index >= len(starts):
        return False
    start = starts[svg_index]
    # find end of this svg
    end_match = re.search(r"</svg>", lower[start:])
    end = start + end_match.end() if end_match else start + 2000
    window = lower[end:end + 1200]
    if any(m in window for m in STORY_MARKERS):
        return True
    # also look just before svg (caption above)
    before = lower[max(0, start - 600):start]
    if any(m in before for m in ("svg-story", "story-under-svg", "visual-story", "figure-story")):
        return True
    # figcaption nearby
    if "<figcaption" in window[:400] or "<figcaption" in before[-200:]:
        return True
    return False


def _check_image_explanatory(img: dict[str, Any]) -> list[str]:
    failures: list[str] = []
    alt = (img.get("alt") or "").strip()
    alt_low = alt.lower()
    classes = (img.get("classes") or "").lower()
    parent = (img.get("parent_classes") or "").lower()
    if not alt:
        failures.append("image missing alt text")
        return failures
    if alt_low in GENERIC_ALT or len(alt) < 5:
        failures.append(f"decorative/generic image alt: {alt!r}")
    explanatory_hint = any(w in alt_low for w in (
        "shows", "depicts", "illustrates", "compares", "map", "chart", "timeline",
        "process", "diagram", "structure", "flow", "because", "how", "when", "where",
    ))
    has_caption_context = any(k in classes or k in parent for k in (
        "figure", "caption", "story", "explanatory", "annotated", "infographic",
    ))
    if not explanatory_hint and not has_caption_context:
        failures.append(f"image lacks explanatory role: alt={alt!r}")
    return failures


def check_section_10(
    chapter_html: str | None = None,
    chapter_data: dict[str, Any] | None = None,
    manifest: dict[str, Any] | None = None,
    html_path: str | Path | None = None,
) -> dict[str, Any]:
    """
    Check Section 10 / X-0 quality gates.

    Accepts either raw HTML, a path to HTML, or chapter_data containing html/content.
    Returns dict with ok, failures, details.
    """
    failures: list[str] = []
    details: dict[str, Any] = {}

    html = chapter_html or ""
    if not html and html_path:
        try:
            html = Path(html_path).read_text(encoding="utf-8")
            details["html_path"] = str(html_path)
        except Exception as e:
            return {"ok": False, "failures": [f"unable to read html_path: {e}"], "details": {"html_path": str(html_path)}}

    if not html and isinstance(chapter_data, dict):
        for key in ("html", "content", "rendered_html", "body", "chapter_html"):
            val = chapter_data.get(key)
            if isinstance(val, str) and val.strip():
                html = val
                break
        if not html:
            # try sections concatenation
            sections = chapter_data.get("sections")
            if isinstance(sections, list):
                parts = []
                for s in sections:
                    if isinstance(s, dict):
                        for k in ("html", "content", "text", "body", "svg_inline", "svg"):
                            v = s.get(k)
                            if isinstance(v, str) and v.strip():
                                parts.append(v)
                html = "\n".join(parts)

    if not html or not str(html).strip():
        return {
            "ok": False,
            "failures": ["missing chapter HTML/content for Section 10 check"],
            "details": {"has_chapter_data": isinstance(chapter_data, dict)},
        }

    html = str(html)
    details["html_length"] = len(html)

    # 1. No-dash rule
    dash_hits = []
    for i, line in enumerate(html.splitlines(), start=1):
        if _DASH_RE.search(line):
            dash_hits.append({"line": i, "snippet": line.strip()[:120]})
    if dash_hits:
        failures.append("X-01 no-dash: contains em/en dash (U+2013/U+2014): " + str(len(dash_hits)) + " occurrence(s)")
    details["dash_hits"] = dash_hits[:20]
    details["dash_rule"] = "X-01"

    # parse
    probe = _HTMLProbe()
    try:
        probe.feed(html)
        probe.close()
    except Exception:
        # still try to run text-based checks
        pass

    text = probe.text.strip()
    low_text = text.lower()
    details["text_length"] = len(text)

    # 2. Curiosity/stakes opening
    opening = _slice_opening(text, probe)
    has_curiosity = _has_marker(opening, CURIOSITY_MARKERS)
    if not has_curiosity:
        failures.append("X-02 curiosity-opening: missing curiosity/stakes opening")
    details["curiosity_opening"] = has_curiosity
    details["curiosity_rule"] = "X-02"

    # 3. Flat textbook flow
    has_causal = _has_marker(low_text, CAUSAL_MARKERS)
    has_narrative = _has_marker(low_text, NARRATIVE_MARKERS)
    has_evidence = _has_marker(low_text, EVIDENCE_MARKERS)
    section_count = len([s for s in probe.sections if s.get("tag") in {"section", "article"}])
    heading_count = len(probe.headings)
    flow_signals = sum([has_causal, has_narrative, has_evidence, section_count >= 2, heading_count >= 2])
    if flow_signals < 2:
        failures.append("X-03 flow: flat textbook flow: missing causal/narrative/evidence structure")
    details["flow"] = {
        "flow_rule": "X-03",
        "has_causal": has_causal,
        "has_narrative": has_narrative,
        "has_evidence": has_evidence,
        "section_count": section_count,
        "heading_count": heading_count,
        "flow_signals": flow_signals,
    }

    # 4. SVG checks
    svg_failures: list[str] = []
    for idx, svg in enumerate(probe.svgs):
        label = f"svg[{idx}]"
        if not svg.get("has_viewbox"):
            svg_failures.append(f"{label} missing viewBox")
        if not svg.get("has_title"):
            svg_failures.append(f"{label} missing semantic <title>")
        if not svg.get("has_desc"):
            svg_failures.append(f"{label} missing semantic <desc>")
        for risk in svg.get("small_text_risks", []):
            if risk.get("overlap"):
                svg_failures.append(f"{label} overlapping/too-close labels risk: {risk.get('a','')!r} / {risk.get('b','')!r}")
            else:
                fs = risk.get("font_size")
                svg_failures.append(f"{label} too-small label risk: {fs}px {risk.get('text','')!r}")
        if svg.get("palette_risks"):
            # dedupe
            vals = sorted({r.get("value","") for r in svg["palette_risks"] if r.get("value")})
            if vals:
                svg_failures.append(f"{label} print-unsafe/light palette risk: {', '.join(vals[:6])}")
        if not _svg_has_nearby_story(html, idx):
            svg_failures.append(f"{label} missing story-under-svg")
    if svg_failures:
        failures.extend([f"X-04 svg: {msg}" for msg in svg_failures])
    details["svg_count"] = len(probe.svgs)
    details["svg_issues"] = svg_failures
    details["svg_rule"] = "X-04"

    # 5. Decorative image without explanatory role
    image_failures: list[str] = []
    for idx, img in enumerate(probe.images):
        for issue in _check_image_explanatory(img):
            image_failures.append(f"image[{idx}]: {issue}")
    if image_failures:
        failures.extend([f"X-05 image: {msg}" for msg in image_failures])
    details["image_count"] = len(probe.images)
    details["image_issues"] = image_failures
    details["image_rule"] = "X-05"

    # 6. Exam companion separation
    exam = _find_exam_companion(html, probe)
    if not exam["found"]:
        failures.append("X-06 exam-companion: missing exam companion block/file boundary")
    elif exam["inline_risk"]:
        failures.append("X-06 exam-companion: exam companion appears inline/mixed into teaching flow (missing separated boundary)")
    details["exam_companion"] = exam
    details["exam_companion_rule"] = "X-06"

    # 7. Manifest/data dash check (if provided)
    manifest_dash_hits: list[str] = []
    if manifest is not None:
        try:
            manifest_text = json.dumps(manifest, ensure_ascii=False)
            if _DASH_RE.search(manifest_text):
                manifest_dash_hits.append("manifest contains em/en dash")
                failures.append("manifest contains em/en dash (U+2013/U+2014)")
        except Exception:
            pass
    if isinstance(chapter_data, dict):
        try:
            data_text = json.dumps(chapter_data, ensure_ascii=False)
            if _DASH_RE.search(data_text):
                manifest_dash_hits.append("chapter_data contains em/en dash")
                failures.append("chapter_data contains em/en dash (U+2013/U+2014)")
        except Exception:
            pass
    details["manifest_dash_hits"] = manifest_dash_hits

    ok = len(failures) == 0
    return {
        "ok": ok,
        "checker": "section_10",
        "failures": failures,
        "issues": failures,
        "details": details,
    }


# convenience aliases
check = check_section_10
