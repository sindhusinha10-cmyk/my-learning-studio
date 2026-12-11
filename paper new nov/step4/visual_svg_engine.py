"""
step4/visual_svg_engine.py: Phase 2/3 Deterministic SVG Compiler, Auto-Split Mega-Infographics,
2-Layer SVG Map Composer, and Optional Annotated Image-Overlay SVG Frame.

Design principles:
- Palette: #FAF8F5 warm paper canvas, #1E293B slate ink, restrained documentary accents.
- Font floor: >= 12px (9pt at 96 DPI) enforced on every <text> / <tspan> element.
- Semantic layers: <g data-step="1">, <g data-step="2">, ... for step-through digital / animation use.
- Security: Strict SVG XSS sanitization stripping <script>, on* event handlers, and javascript: URIs.
- Zero-Dash Rule: 0 U+2013 (en-dash) and 0 U+2014 (em-dash). Plain ASCII "-" only.
"""

from __future__ import annotations

import html
import math
import re
from typing import Any, Dict, List, Optional, Sequence, Tuple


PALETTE_BG = "#FAF8F5"
PALETTE_INK = "#1E293B"
PALETTE_MUTED = "#475569"
PALETTE_BORDER = "#CBD5E1"
PALETTE_SURFACE = "#FFFFFF"
PALETTE_ACCENT = "#0F766E"
PALETTE_ACCENT_SOFT = "#CCFBF1"
PALETTE_WARN = "#B45309"
PALETTE_WARN_SOFT = "#FEF3C7"
PALETTE_ALT = "#1D4ED8"
PALETTE_ALT_SOFT = "#DBEAFE"

FONT_FAMILY = "Inter, 'Noto Sans', Arial, Helvetica, sans-serif"
MIN_FONT_PX = 12

SUPPORTED_DIAGRAM_TYPES = (
    "timeline",
    "before_after_diff",
    "fact_relation_web",
    "power_web",
    "domino_chain",
    "decision_tree",
)

# Regex patterns for SVG XSS sanitization
_SCRIPT_BLOCK_RE = re.compile(
    r"<\s*(?:script|iframe|object|embed)\b[^>]*>.*?<\s*/\s*(?:script|iframe|object|embed)\s*>",
    re.IGNORECASE | re.DOTALL,
)
_SCRIPT_SELF_CLOSING_RE = re.compile(
    r"<\s*(?:script|iframe|object|embed)\b[^>]*/\s*>",
    re.IGNORECASE | re.DOTALL,
)
_EVENT_HANDLER_ATTR_RE = re.compile(
    r"""\s+on[a-z0-9_-]+\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+)""",
    re.IGNORECASE,
)
_JS_URI_ATTR_RE = re.compile(
    r"""(\s+(?:xlink:)?(?:href|src|action|formaction)\s*=\s*)(?:"\s*(?:javascript|vbscript|data\s*:\s*text/html)[^"]*"|'\s*(?:javascript|vbscript|data\s*:\s*text/html)[^']*'|[^\s>]*javascript:[^\s>]*)""",
    re.IGNORECASE,
)
_JS_STYLE_URL_RE = re.compile(
    r"""url\(\s*['"]?\s*(?:javascript|vbscript):[^)]*\)""",
    re.IGNORECASE,
)
_FONT_SIZE_ATTR_RE = re.compile(
    r"""font-size\s*=\s*["']\s*([0-9]+(?:\.[0-9]+)?)\s*(px|pt)?\s*["']""",
    re.IGNORECASE,
)


def strip_bad_dashes(text: str) -> str:
    """Replace U+2013 and U+2014 dashes with plain ASCII '-'."""
    return str(text).replace("\u2013", "-").replace("\u2014", "-")


def _esc(text: Any) -> str:
    """Escape XML text and enforce the zero-bad-dash rule."""
    cleaned = strip_bad_dashes("" if text is None else str(text))
    return html.escape(cleaned, quote=True)


def _clamp_font(size: Optional[float], default: int = 13) -> int:
    """Enforce the >= 12px (9pt at 96 DPI) typography floor."""
    if size is None:
        return max(MIN_FONT_PX, int(default))
    return max(MIN_FONT_PX, int(round(float(size))))


def _wrap_lines(text: str, max_chars: int = 34, max_lines: int = 4) -> List[str]:
    """Deterministically wrap text into short lines for SVG <tspan> blocks."""
    cleaned = strip_bad_dashes(str(text or "")).strip()
    if not cleaned:
        return [""]
    words = cleaned.split()
    lines: List[str] = []
    cur: List[str] = []
    cur_len = 0
    for word in words:
        add_len = len(word) + (1 if cur else 0)
        if cur and cur_len + add_len > max_chars:
            lines.append(" ".join(cur))
            cur = [word]
            cur_len = len(word)
            if len(lines) >= max_lines - 1:
                break
        else:
            cur.append(word)
            cur_len += add_len
    if cur and len(lines) < max_lines:
        lines.append(" ".join(cur))
    if len(lines) == max_lines:
        # Ensure remainder is truncated cleanly if needed
        consumed_words = sum(len(ln.split()) for ln in lines)
        if consumed_words < len(words) and not lines[-1].endswith("..."):
            lines[-1] = lines[-1][: max(1, max_chars - 3)].rstrip() + "..."
    return lines


def _svg_text_block(
    x: float,
    y: float,
    text: str,
    font_size: int = 13,
    weight: str = "400",
    fill: str = PALETTE_INK,
    anchor: str = "start",
    max_chars: int = 36,
    max_lines: int = 3,
    line_height: Optional[int] = None,
) -> str:
    fs = _clamp_font(font_size)
    lh = line_height if line_height is not None else int(round(fs * 1.35))
    lines = _wrap_lines(text, max_chars=max_chars, max_lines=max_lines)
    if len(lines) == 1:
        return (
            f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT_FAMILY}" '
            f'font-size="{fs}px" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}">{_esc(lines[0])}</text>'
        )
    tspans = []
    for idx, line in enumerate(lines):
        dy = "0" if idx == 0 else str(lh)
        tspans.append(f'<tspan x="{x:.1f}" dy="{dy}">{_esc(line)}</tspan>')
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT_FAMILY}" '
        f'font-size="{fs}px" font-weight="{weight}" fill="{fill}" '
        f'text-anchor="{anchor}">{"".join(tspans)}</text>'
    )


def sanitize_svg(svg_content: str) -> str:
    """
    Strip XSS vectors from an SVG string:
    - Removes <script>, <iframe>, <object>, <embed> elements
    - Removes inline on* event handler attributes
    - Removes javascript:, vbscript:, and data:text/html URIs
    - Normalizes any U+2013 / U+2014 dashes to ASCII '-'
    """
    cleaned = strip_bad_dashes(svg_content)
    # Iteratively strip script/embed blocks to defeat nested tricks
    prev = None
    while prev != cleaned:
        prev = cleaned
        cleaned = _SCRIPT_BLOCK_RE.sub("", cleaned)
        cleaned = _SCRIPT_SELF_CLOSING_RE.sub("", cleaned)
    cleaned = _EVENT_HANDLER_ATTR_RE.sub("", cleaned)
    cleaned = _JS_URI_ATTR_RE.sub(r'\1""', cleaned)
    cleaned = _JS_STYLE_URL_RE.sub("none", cleaned)
    return cleaned


def inspect_svg_font_floor(svg_content: str, min_px: int = MIN_FONT_PX) -> Dict[str, Any]:
    """Verify all explicit font-size attributes in an SVG meet >= min_px (9pt at 96 DPI)."""
    violations: List[Dict[str, Any]] = []
    min_found: Optional[float] = None
    for match in _FONT_SIZE_ATTR_RE.finditer(svg_content):
        val = float(match.group(1))
        unit = (match.group(2) or "px").lower()
        px_val = val * (96.0 / 72.0) if unit == "pt" else val
        if min_found is None or px_val < min_found:
            min_found = px_val
        if px_val < float(min_px):
            violations.append({"raw": match.group(0), "px": round(px_val, 2)})
    return {
        "passed": len(violations) == 0,
        "min_required_px": min_px,
        "min_found_px": round(min_found, 2) if min_found is not None else None,
        "violations": violations,
    }


def _svg_shell(
    width: int,
    height: int,
    title: str,
    subtitle: str,
    body_layers: Sequence[str],
    diagram_type: str,
    extra_defs: str = "",
    footer_note: str = "",
) -> str:
    defs = (
        "<defs>"
        '<marker id="arrow-ink" viewBox="0 0 10 10" refX="8" refY="5" '
        'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 10 5 L 0 9 z" fill="{PALETTE_INK}"/>'
        "</marker>"
        '<marker id="arrow-accent" viewBox="0 0 10 10" refX="8" refY="5" '
        'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 10 5 L 0 9 z" fill="{PALETTE_ACCENT}"/>'
        "</marker>"
        f"{extra_defs}"
        "</defs>"
    )
    header_parts = [
        f'<rect x="0" y="0" width="{width}" height="{height}" fill="{PALETTE_BG}" rx="8"/>',
        f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" fill="none" stroke="{PALETTE_BORDER}" stroke-width="1.5" rx="8"/>',
        '<g data-layer="header">',
        _svg_text_block(28, 36, title or "Visual Diagram", font_size=18, weight="700", fill=PALETTE_INK, max_chars=74, max_lines=1),
    ]
    if subtitle:
        header_parts.append(
            _svg_text_block(28, 56, subtitle, font_size=12, weight="400", fill=PALETTE_MUTED, max_chars=96, max_lines=1)
        )
    header_parts.append(
        f'<line x1="28" y1="68" x2="{width - 28}" y2="68" stroke="{PALETTE_BORDER}" stroke-width="1"/>'
    )
    header_parts.append("</g>")

    footer_svg = ""
    if footer_note:
        footer_svg = (
            '<g data-layer="footer">'
            f'<line x1="28" y1="{height - 34}" x2="{width - 28}" y2="{height - 34}" stroke="{PALETTE_BORDER}" stroke-width="1"/>'
            + _svg_text_block(28, height - 15, footer_note, font_size=12, weight="400", fill=PALETTE_MUTED, max_chars=110, max_lines=1)
            + "</g>"
        )

    raw_svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" '
        f'data-diagram-type="{_esc(diagram_type)}" data-palette="{PALETTE_BG}/{PALETTE_INK}">'
        f"<title>{_esc(title or diagram_type)}</title>"
        f"{defs}"
        f'{"".join(header_parts)}'
        f'{"".join(body_layers)}'
        f"{footer_svg}"
        "</svg>"
    )
    return sanitize_svg(raw_svg)


# ---------------------------------------------------------------------------
# Lane 1 Deterministic SVG Compilers (6 core diagram types)
# ---------------------------------------------------------------------------

def _compile_timeline(spec: Dict[str, Any]) -> Tuple[str, int]:
    events = list(spec.get("events") or spec.get("items") or [])
    width = int(spec.get("width", 920))
    row_h = 84
    top_y = 92
    height = max(260, top_y + max(1, len(events)) * row_h + 44)
    spine_x = 175
    layers: List[str] = []

    if events:
        spine_end = top_y + (len(events) - 1) * row_h + 24
        layers.append(
            f'<g data-layer="timeline-spine">'
            f'<line x1="{spine_x}" y1="{top_y + 10}" x2="{spine_x}" y2="{spine_end}" '
            f'stroke="{PALETTE_INK}" stroke-width="2.5"/>'
            f"</g>"
        )

    for idx, ev in enumerate(events, start=1):
        cy = top_y + (idx - 1) * row_h + 20
        date_str = str(ev.get("date") or ev.get("year") or f"Step {idx}")
        label = str(ev.get("label") or ev.get("title") or "")
        detail = str(ev.get("detail") or ev.get("description") or "")
        card_x = spine_x + 30
        card_w = width - card_x - 28
        layer = (
            f'<g data-step="{idx}" data-item-type="timeline-event">'
            f'<rect x="28" y="{cy - 14}" width="124" height="28" rx="6" fill="{PALETTE_ACCENT_SOFT}" stroke="{PALETTE_ACCENT}" stroke-width="1"/>'
            + _svg_text_block(90, cy + 5, date_str, font_size=12, weight="700", fill=PALETTE_INK, anchor="middle", max_chars=18, max_lines=1)
            + f'<circle cx="{spine_x}" cy="{cy}" r="7" fill="{PALETTE_ACCENT}" stroke="{PALETTE_BG}" stroke-width="2"/>'
            + f'<rect x="{card_x}" y="{cy - 22}" width="{card_w}" height="64" rx="6" fill="{PALETTE_SURFACE}" stroke="{PALETTE_BORDER}" stroke-width="1"/>'
            + _svg_text_block(card_x + 14, cy - 2, label, font_size=14, weight="700", fill=PALETTE_INK, max_chars=70, max_lines=1)
            + _svg_text_block(card_x + 14, cy + 20, detail, font_size=12, weight="400", fill=PALETTE_MUTED, max_chars=82, max_lines=2)
            + "</g>"
        )
        layers.append(layer)

    svg = _svg_shell(
        width=width,
        height=height,
        title=str(spec.get("title") or "Chronological Timeline"),
        subtitle=str(spec.get("subtitle") or ""),
        body_layers=layers,
        diagram_type="timeline",
        footer_note=str(spec.get("footer_note") or ""),
    )
    return svg, len(events)


def _compile_before_after_diff(spec: Dict[str, Any]) -> Tuple[str, int]:
    rows = list(spec.get("rows") or spec.get("comparisons") or spec.get("items") or [])
    left_heading = str(spec.get("before_label") or spec.get("left_label") or "Before")
    right_heading = str(spec.get("after_label") or spec.get("right_label") or "After")
    width = int(spec.get("width", 920))
    col_gap = 24
    col_w = (width - 56 - col_gap) / 2.0
    left_x = 28.0
    right_x = left_x + col_w + col_gap
    header_y = 86
    row_h = 84
    height = max(280, header_y + 42 + max(1, len(rows)) * row_h + 44)

    layers: List[str] = [
        '<g data-layer="diff-headers">'
        f'<rect x="{left_x:.1f}" y="{header_y}" width="{col_w:.1f}" height="32" rx="6" fill="{PALETTE_WARN_SOFT}" stroke="{PALETTE_WARN}" stroke-width="1"/>'
        + _svg_text_block(left_x + 14, header_y + 21, left_heading, font_size=14, weight="700", fill=PALETTE_INK, max_chars=44, max_lines=1)
        + f'<rect x="{right_x:.1f}" y="{header_y}" width="{col_w:.1f}" height="32" rx="6" fill="{PALETTE_ACCENT_SOFT}" stroke="{PALETTE_ACCENT}" stroke-width="1"/>'
        + _svg_text_block(right_x + 14, header_y + 21, right_heading, font_size=14, weight="700", fill=PALETTE_INK, max_chars=44, max_lines=1)
        + "</g>"
    ]

    for idx, row in enumerate(rows, start=1):
        ry = header_y + 44 + (idx - 1) * row_h
        dim = str(row.get("dimension") or row.get("topic") or f"Point {idx}")
        before_val = str(row.get("before") or row.get("left") or "")
        after_val = str(row.get("after") or row.get("right") or "")
        arrow_y = ry + 36
        layer = (
            f'<g data-step="{idx}" data-item-type="diff-row">'
            f'<rect x="{left_x:.1f}" y="{ry}" width="{col_w:.1f}" height="72" rx="6" fill="{PALETTE_SURFACE}" stroke="{PALETTE_BORDER}" stroke-width="1"/>'
            + _svg_text_block(left_x + 12, ry + 20, dim, font_size=12, weight="700", fill=PALETTE_WARN, max_chars=46, max_lines=1)
            + _svg_text_block(left_x + 12, ry + 40, before_val, font_size=12, weight="400", fill=PALETTE_INK, max_chars=48, max_lines=2)
            + f'<line x1="{left_x + col_w + 2:.1f}" y1="{arrow_y}" x2="{right_x - 4:.1f}" y2="{arrow_y}" stroke="{PALETTE_INK}" stroke-width="2" marker-end="url(#arrow-ink)"/>'
            + f'<rect x="{right_x:.1f}" y="{ry}" width="{col_w:.1f}" height="72" rx="6" fill="{PALETTE_SURFACE}" stroke="{PALETTE_BORDER}" stroke-width="1"/>'
            + _svg_text_block(right_x + 12, ry + 20, dim, font_size=12, weight="700", fill=PALETTE_ACCENT, max_chars=46, max_lines=1)
            + _svg_text_block(right_x + 12, ry + 40, after_val, font_size=12, weight="400", fill=PALETTE_INK, max_chars=48, max_lines=2)
            + "</g>"
        )
        layers.append(layer)

    svg = _svg_shell(
        width=width,
        height=height,
        title=str(spec.get("title") or "Before vs After Comparison"),
        subtitle=str(spec.get("subtitle") or ""),
        body_layers=layers,
        diagram_type="before_after_diff",
        footer_note=str(spec.get("footer_note") or ""),
    )
    return svg, len(rows)


def _compile_fact_relation_web(spec: Dict[str, Any]) -> Tuple[str, int]:
    center = str(spec.get("center") or spec.get("core_topic") or spec.get("title") or "Core Concept")
    facts = list(spec.get("facts") or spec.get("nodes") or [])
    width = int(spec.get("width", 960))
    height = int(spec.get("height", 620))
    cx = width / 2.0
    cy = 82.0 + (height - 120.0) / 2.0
    rx = min(315.0, width * 0.34)
    ry = min(200.0, (height - 140.0) * 0.38)

    layers: List[str] = [
        '<g data-step="1" data-item-type="hub-node">'
        f'<rect x="{cx - 115:.1f}" y="{cy - 34:.1f}" width="230" height="68" rx="12" fill="{PALETTE_INK}" stroke="{PALETTE_INK}" stroke-width="1.5"/>'
        + _svg_text_block(cx, cy - 4, center, font_size=14, weight="700", fill=PALETTE_BG, anchor="middle", max_chars=24, max_lines=2)
        + "</g>"
    ]

    n = max(1, len(facts))
    for i, fact in enumerate(facts):
        step_idx = i + 2
        angle = (-math.pi / 2.0) + (2.0 * math.pi * i / n)
        nx = cx + rx * math.cos(angle)
        ny = cy + ry * math.sin(angle)
        card_w = 196.0
        card_h = 68.0
        box_x = max(20.0, min(width - card_w - 20.0, nx - card_w / 2.0))
        box_y = max(82.0, min(height - card_h - 42.0, ny - card_h / 2.0))
        rel = str(fact.get("relation") or fact.get("tag") or "")
        label = str(fact.get("label") or fact.get("fact") or fact.get("title") or "")
        mid_x = (cx + (box_x + card_w / 2.0)) / 2.0
        mid_y = (cy + (box_y + card_h / 2.0)) / 2.0

        parts = [
            f'<g data-step="{step_idx}" data-item-type="fact-node">',
            f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{box_x + card_w / 2.0:.1f}" y2="{box_y + card_h / 2.0:.1f}" '
            f'stroke="{PALETTE_MUTED}" stroke-width="1.5" marker-end="url(#arrow-ink)"/>',
            f'<rect x="{box_x:.1f}" y="{box_y:.1f}" width="{card_w:.1f}" height="{card_h:.1f}" rx="8" '
            f'fill="{PALETTE_SURFACE}" stroke="{PALETTE_ACCENT}" stroke-width="1.5"/>',
            _svg_text_block(box_x + 10, box_y + 22, label, font_size=12, weight="700", fill=PALETTE_INK, max_chars=24, max_lines=3),
        ]
        if rel:
            parts.append(
                f'<rect x="{mid_x - 46:.1f}" y="{mid_y - 11:.1f}" width="92" height="20" rx="4" fill="{PALETTE_BG}" stroke="{PALETTE_BORDER}" stroke-width="1"/>'
            )
            parts.append(
                _svg_text_block(mid_x, mid_y + 3, rel, font_size=12, weight="600", fill=PALETTE_ACCENT, anchor="middle", max_chars=14, max_lines=1)
            )
        parts.append("</g>")
        layers.append("".join(parts))

    svg = _svg_shell(
        width=width,
        height=height,
        title=str(spec.get("title") or f"Fact Relation Web: {center}"),
        subtitle=str(spec.get("subtitle") or ""),
        body_layers=layers,
        diagram_type="fact_relation_web",
        footer_note=str(spec.get("footer_note") or ""),
    )
    return svg, 1 + len(facts)


def _compile_power_web(spec: Dict[str, Any]) -> Tuple[str, int]:
    actors = list(spec.get("actors") or spec.get("nodes") or [])
    edges = list(spec.get("edges") or spec.get("links") or [])
    width = int(spec.get("width", 960))
    height = int(spec.get("height", 600))
    cx = width / 2.0
    cy = 84.0 + (height - 124.0) / 2.0
    rx = min(320.0, width * 0.34)
    ry = min(190.0, (height - 140.0) * 0.36)

    positions: Dict[str, Tuple[float, float]] = {}
    layers: List[str] = []
    n = max(1, len(actors))
    step = 0

    for i, actor in enumerate(actors):
        step += 1
        actor_id = str(actor.get("id") or f"actor_{i + 1}")
        name = str(actor.get("label") or actor.get("name") or actor_id)
        role = str(actor.get("role") or "")
        angle = (-math.pi / 2.0) + (2.0 * math.pi * i / n)
        ax = cx + rx * math.cos(angle)
        ay = cy + ry * math.sin(angle)
        positions[actor_id] = (ax, ay)
        w, h = 176.0, 58.0
        bx = max(20.0, min(width - w - 20.0, ax - w / 2.0))
        by = max(82.0, min(height - h - 42.0, ay - h / 2.0))
        positions[actor_id] = (bx + w / 2.0, by + h / 2.0)
        layers.append(
            f'<g data-step="{step}" data-item-type="power-actor" data-actor-id="{_esc(actor_id)}">'
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{w:.1f}" height="{h:.1f}" rx="8" '
            f'fill="{PALETTE_SURFACE}" stroke="{PALETTE_INK}" stroke-width="1.5"/>'
            + _svg_text_block(bx + w / 2.0, by + 24, name, font_size=13, weight="700", fill=PALETTE_INK, anchor="middle", max_chars=22, max_lines=1)
            + _svg_text_block(bx + w / 2.0, by + 44, role, font_size=12, weight="400", fill=PALETTE_MUTED, anchor="middle", max_chars=24, max_lines=1)
            + "</g>"
        )

    for edge in edges:
        src = str(edge.get("from") or edge.get("source") or "")
        dst = str(edge.get("to") or edge.get("target") or "")
        if src not in positions or dst not in positions:
            continue
        step += 1
        x1, y1 = positions[src]
        x2, y2 = positions[dst]
        kind = str(edge.get("kind") or "alliance").lower()
        stroke = PALETTE_WARN if kind in ("rivalry", "conflict", "opposition") else PALETTE_ACCENT
        dash = ' stroke-dasharray="6,4"' if kind in ("rivalry", "conflict", "opposition") else ""
        label = str(edge.get("label") or kind)
        mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0
        layers.append(
            f'<g data-step="{step}" data-item-type="power-edge" data-edge-kind="{_esc(kind)}">'
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{stroke}" stroke-width="2"{dash} marker-end="url(#arrow-accent)"/>'
            f'<rect x="{mx - 58:.1f}" y="{my - 12:.1f}" width="116" height="22" rx="4" fill="{PALETTE_BG}" stroke="{stroke}" stroke-width="1"/>'
            + _svg_text_block(mx, my + 3, label, font_size=12, weight="600", fill=PALETTE_INK, anchor="middle", max_chars=18, max_lines=1)
            + "</g>"
        )

    svg = _svg_shell(
        width=width,
        height=height,
        title=str(spec.get("title") or "Power Web & Alliance Graph"),
        subtitle=str(spec.get("subtitle") or ""),
        body_layers=layers,
        diagram_type="power_web",
        footer_note=str(spec.get("footer_note") or ""),
    )
    return svg, step


def _compile_domino_chain(spec: Dict[str, Any]) -> Tuple[str, int]:
    steps_data = list(spec.get("steps") or spec.get("chain") or spec.get("items") or [])
    width = int(spec.get("width", 960))
    per_row = min(4, max(1, len(steps_data)))
    rows_count = max(1, math.ceil(len(steps_data) / per_row)) if steps_data else 1
    card_w = (width - 56 - (per_row - 1) * 32) / per_row
    card_h = 112
    row_gap = 42
    height = max(270, 96 + rows_count * card_h + (rows_count - 1) * row_gap + 50)
    layers: List[str] = []

    for idx, item in enumerate(steps_data, start=1):
        r = (idx - 1) // per_row
        c = (idx - 1) % per_row
        bx = 28.0 + c * (card_w + 32.0)
        by = 92.0 + r * (card_h + row_gap)
        stage = str(item.get("stage") or f"Stage {idx}")
        label = str(item.get("label") or item.get("title") or "")
        effect = str(item.get("effect") or item.get("detail") or "")
        connector = ""
        if idx < len(steps_data) and c < per_row - 1:
            ay = by + card_h / 2.0
            connector = (
                f'<line x1="{bx + card_w + 2:.1f}" y1="{ay:.1f}" '
                f'x2="{bx + card_w + 28:.1f}" y2="{ay:.1f}" '
                f'stroke="{PALETTE_INK}" stroke-width="2" marker-end="url(#arrow-ink)"/>'
            )
        elif idx < len(steps_data) and c == per_row - 1:
            # Downward step indicator to next row
            connector = (
                f'<path d="M {bx + card_w / 2.0:.1f} {by + card_h + 2:.1f} '
                f'L {bx + card_w / 2.0:.1f} {by + card_h + 20:.1f} '
                f'L {28.0 + card_w / 2.0:.1f} {by + card_h + 20:.1f} '
                f'L {28.0 + card_w / 2.0:.1f} {by + card_h + row_gap - 4:.1f}" '
                f'fill="none" stroke="{PALETTE_INK}" stroke-width="1.8" marker-end="url(#arrow-ink)"/>'
            )

        layers.append(
            f'<g data-step="{idx}" data-item-type="domino-step">'
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{card_w:.1f}" height="{card_h}" rx="8" '
            f'fill="{PALETTE_SURFACE}" stroke="{PALETTE_INK}" stroke-width="1.5"/>'
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{card_w:.1f}" height="26" rx="8" '
            f'fill="{PALETTE_ALT_SOFT}" stroke="{PALETTE_ALT}" stroke-width="1"/>'
            + _svg_text_block(bx + 10, by + 18, stage, font_size=12, weight="700", fill=PALETTE_ALT, max_chars=24, max_lines=1)
            + _svg_text_block(bx + 10, by + 48, label, font_size=13, weight="700", fill=PALETTE_INK, max_chars=24, max_lines=2)
            + _svg_text_block(bx + 10, by + 84, effect, font_size=12, weight="400", fill=PALETTE_MUTED, max_chars=26, max_lines=2)
            + connector
            + "</g>"
        )

    svg = _svg_shell(
        width=width,
        height=height,
        title=str(spec.get("title") or "Cause-Effect Domino Chain"),
        subtitle=str(spec.get("subtitle") or ""),
        body_layers=layers,
        diagram_type="domino_chain",
        footer_note=str(spec.get("footer_note") or ""),
    )
    return svg, len(steps_data)


def _compile_decision_tree(spec: Dict[str, Any]) -> Tuple[str, int]:
    root = spec.get("root") or {}
    nodes = list(spec.get("nodes") or [])
    width = int(spec.get("width", 960))
    layers: List[str] = []

    # Support either explicit root + branches or flat list of decision nodes
    if root and not nodes:
        branches = list(root.get("branches") or [])
        height = max(320, 260 + (60 if branches else 0))
        rx, ry, rw, rh = width / 2.0 - 140.0, 92.0, 280.0, 62.0
        layers.append(
            '<g data-step="1" data-item-type="decision-root">'
            f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" rx="10" '
            f'fill="{PALETTE_INK}" stroke="{PALETTE_INK}" stroke-width="1.5"/>'
            + _svg_text_block(width / 2.0, ry + 28, str(root.get("question") or root.get("label") or "Decision?"), font_size=13, weight="700", fill=PALETTE_BG, anchor="middle", max_chars=34, max_lines=2)
            + "</g>"
        )
        b_count = max(1, len(branches))
        bw = min(260.0, (width - 56 - (b_count - 1) * 24) / b_count)
        start_x = (width - (b_count * bw + (b_count - 1) * 24)) / 2.0
        by = 216.0
        for i, br in enumerate(branches, start=1):
            bx = start_x + (i - 1) * (bw + 24.0)
            cond = str(br.get("condition") or br.get("label") or f"Branch {i}")
            outcome = str(br.get("outcome") or br.get("result") or "")
            mx = (width / 2.0 + (bx + bw / 2.0)) / 2.0
            my = (ry + rh + by) / 2.0
            layers.append(
                f'<g data-step="{i + 1}" data-item-type="decision-branch">'
                f'<line x1="{width / 2.0:.1f}" y1="{ry + rh:.1f}" x2="{bx + bw / 2.0:.1f}" y2="{by:.1f}" '
                f'stroke="{PALETTE_INK}" stroke-width="1.8" marker-end="url(#arrow-ink)"/>'
                f'<rect x="{mx - 42:.1f}" y="{my - 12:.1f}" width="84" height="22" rx="4" fill="{PALETTE_ACCENT_SOFT}" stroke="{PALETTE_ACCENT}" stroke-width="1"/>'
                + _svg_text_block(mx, my + 3, cond, font_size=12, weight="700", fill=PALETTE_INK, anchor="middle", max_chars=14, max_lines=1)
                + f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="76" rx="8" fill="{PALETTE_SURFACE}" stroke="{PALETTE_BORDER}" stroke-width="1.5"/>'
                + _svg_text_block(bx + 12, by + 26, outcome, font_size=12, weight="600", fill=PALETTE_INK, max_chars=30, max_lines=3)
                + "</g>"
            )
        step_count = 1 + len(branches)
    else:
        row_h = 92
        height = max(280, 96 + max(1, len(nodes)) * row_h + 44)
        for idx, node in enumerate(nodes, start=1):
            ny = 92.0 + (idx - 1) * row_h
            q = str(node.get("question") or node.get("label") or f"Check {idx}")
            yes_txt = str(node.get("yes") or "")
            no_txt = str(node.get("no") or "")
            layers.append(
                f'<g data-step="{idx}" data-item-type="decision-node">'
                f'<rect x="28" y="{ny:.1f}" width="320" height="68" rx="8" fill="{PALETTE_SURFACE}" stroke="{PALETTE_INK}" stroke-width="1.5"/>'
                + _svg_text_block(42, ny + 26, q, font_size=13, weight="700", fill=PALETTE_INK, max_chars=36, max_lines=2)
                + f'<line x1="348" y1="{ny + 22:.1f}" x2="404" y2="{ny + 22:.1f}" stroke="{PALETTE_ACCENT}" stroke-width="2" marker-end="url(#arrow-accent)"/>'
                + f'<rect x="408" y="{ny + 4:.1f}" width="246" height="32" rx="6" fill="{PALETTE_ACCENT_SOFT}" stroke="{PALETTE_ACCENT}" stroke-width="1"/>'
                + _svg_text_block(420, ny + 24, f"YES: {yes_txt}", font_size=12, weight="600", fill=PALETTE_INK, max_chars=32, max_lines=1)
                + f'<line x1="348" y1="{ny + 52:.1f}" x2="674" y2="{ny + 52:.1f}" stroke="{PALETTE_WARN}" stroke-width="1.5" stroke-dasharray="4,3"/>'
                + f'<rect x="678" y="{ny + 34:.1f}" width="254" height="32" rx="6" fill="{PALETTE_WARN_SOFT}" stroke="{PALETTE_WARN}" stroke-width="1"/>'
                + _svg_text_block(690, ny + 54, f"NO: {no_txt}", font_size=12, weight="600", fill=PALETTE_INK, max_chars=32, max_lines=1)
                + "</g>"
            )
        step_count = len(nodes)

    svg = _svg_shell(
        width=width,
        height=height,
        title=str(spec.get("title") or "Decision Tree"),
        subtitle=str(spec.get("subtitle") or ""),
        body_layers=layers,
        diagram_type="decision_tree",
        footer_note=str(spec.get("footer_note") or ""),
    )
    return svg, step_count


def compile_visual_spec(spec: Dict[str, Any]) -> Dict[str, Any]:
    """
    Lane 1 Deterministic SVG Compiler.
    Compiles a Visual Spec JSON dict into a sanitized #FAF8F5/#1E293B vector SVG
    with >= 12px font floor and semantic data-step="1,2,3..." <g> layers.
    """
    diagram_type = str(spec.get("diagram_type") or spec.get("type") or "").strip().lower()
    if diagram_type not in SUPPORTED_DIAGRAM_TYPES:
        raise ValueError(
            f"Unsupported diagram_type '{diagram_type}'. Supported: {', '.join(SUPPORTED_DIAGRAM_TYPES)}"
        )

    dispatch = {
        "timeline": _compile_timeline,
        "before_after_diff": _compile_before_after_diff,
        "fact_relation_web": _compile_fact_relation_web,
        "power_web": _compile_power_web,
        "domino_chain": _compile_domino_chain,
        "decision_tree": _compile_decision_tree,
    }
    svg, step_count = dispatch[diagram_type](spec)
    font_audit = inspect_svg_font_floor(svg, min_px=MIN_FONT_PX)
    return {
        "diagram_type": diagram_type,
        "svg": svg,
        "step_count": step_count,
        "palette": {"background": PALETTE_BG, "ink": PALETTE_INK},
        "font_floor_check": font_audit,
    }


# ---------------------------------------------------------------------------
# Auto-Split Mega-Infographics (Readable Density at >= 12px / 9pt)
# ---------------------------------------------------------------------------

def compile_exam_companion_infographic(
    spec: Dict[str, Any],
    max_facts_per_panel: int = 8,
) -> Dict[str, Any]:
    """
    Compile an exam companion infographic. If the fact count exceeds readable
    density at >= 12px (9pt), automatically splits into linked Part 1 / Part 2 ...
    SVG panels.
    """
    facts = list(spec.get("facts") or spec.get("items") or [])
    cap = max(2, int(max_facts_per_panel))
    base_id = str(spec.get("id") or "exam_companion")
    base_title = str(spec.get("title") or "Exam Companion Infographic")
    core_topic = str(spec.get("center") or spec.get("core_topic") or base_title)

    if len(facts) <= cap:
        chunks = [facts]
    else:
        chunks = [facts[i : i + cap] for i in range(0, len(facts), cap)]

    total_parts = len(chunks)
    panels: List[Dict[str, Any]] = []
    for idx, chunk in enumerate(chunks, start=1):
        panel_id = f"{base_id}_part{idx}" if total_parts > 1 else base_id
        prev_id = f"{base_id}_part{idx - 1}" if idx > 1 else None
        next_id = f"{base_id}_part{idx + 1}" if idx < total_parts else None

        title_suffix = f" (Part {idx} of {total_parts})" if total_parts > 1 else ""
        nav_notes = []
        if prev_id:
            nav_notes.append(f"Continued from Part {idx - 1} [{prev_id}]")
        if next_id:
            nav_notes.append(f"Continued in Part {idx + 1} [{next_id}]")
        footer_note = " | ".join(nav_notes) if nav_notes else str(spec.get("footer_note") or "")

        panel_spec = {
            "diagram_type": "fact_relation_web",
            "title": f"{base_title}{title_suffix}",
            "subtitle": str(spec.get("subtitle") or f"Readable density: {len(chunk)} facts at >= 12px (9pt)"),
            "center": f"{core_topic} ({idx}/{total_parts})" if total_parts > 1 else core_topic,
            "facts": chunk,
            "footer_note": footer_note,
            "width": int(spec.get("width", 960)),
            "height": int(spec.get("height", 620)),
        }
        compiled = compile_visual_spec(panel_spec)
        panels.append(
            {
                "panel_id": panel_id,
                "part_index": idx,
                "total_parts": total_parts,
                "linked_prev_id": prev_id,
                "linked_next_id": next_id,
                "fact_count": len(chunk),
                "step_count": compiled["step_count"],
                "font_floor_check": compiled["font_floor_check"],
                "svg": compiled["svg"],
            }
        )

    return {
        "base_id": base_id,
        "auto_split": total_parts > 1,
        "total_facts": len(facts),
        "max_facts_per_panel": cap,
        "total_parts": total_parts,
        "panels": panels,
    }


# ---------------------------------------------------------------------------
# 2-Layer SVG Map Composer
# ---------------------------------------------------------------------------

def _extract_svg_inner_and_viewbox(svg_str: str) -> Tuple[str, str]:
    """Extract viewBox and inner markup from a verified base-map SVG."""
    cleaned = sanitize_svg(svg_str).strip()
    vb_match = re.search(r'viewBox\s*=\s*["\']([^"\']+)["\']', cleaned, re.IGNORECASE)
    view_box = vb_match.group(1) if vb_match else "0 0 960 640"
    open_match = re.search(r"<svg\b[^>]*>", cleaned, re.IGNORECASE | re.DOTALL)
    close_idx = cleaned.lower().rfind("</svg>")
    if open_match and close_idx != -1:
        inner = cleaned[open_match.end() : close_idx]
    else:
        inner = cleaned
    return view_box, inner


def compose_two_layer_map(
    base_map_svg: str,
    overlay_spec: Dict[str, Any],
) -> Dict[str, Any]:
    """
    2-Layer SVG Map Composer:
    - Layer 1: Verified open base-map SVG (borders/coastlines never drawn freehand).
    - Layer 2: Editable overlay JSON rendered as semantic <g data-step="..."> layers:
      shaded_regions, route_arrows, dated_pins, callout_labels, legend.
    """
    view_box, base_inner = _extract_svg_inner_and_viewbox(base_map_svg)
    parts = [float(x) for x in view_box.replace(",", " ").split()[:4]]
    if len(parts) == 4:
        vb_w, vb_h = int(round(parts[2])), int(round(parts[3]))
    else:
        vb_w, vb_h = 960, 640

    title = str(overlay_spec.get("title") or "Two-Layer Historical / Geographic Map")
    subtitle = str(overlay_spec.get("subtitle") or "")

    step = 0
    overlay_layers: List[str] = []

    # 1. Shaded Regions
    shaded_regions = list(overlay_spec.get("shaded_regions") or [])
    if shaded_regions:
        step += 1
        items = [f'<g data-step="{step}" data-layer="shaded_regions">']
        for reg in shaded_regions:
            rid = _esc(reg.get("region_id") or reg.get("id") or "region")
            fill = _esc(reg.get("fill") or PALETTE_ACCENT_SOFT)
            opacity = float(reg.get("opacity", 0.55))
            path_d = reg.get("path_d")
            label = str(reg.get("label") or "")
            if path_d:
                items.append(
                    f'<path data-region-id="{rid}" d="{_esc(path_d)}" fill="{fill}" '
                    f'fill-opacity="{opacity:.2f}" stroke="{PALETTE_INK}" stroke-width="1.2"/>'
                )
            elif "x" in reg and "y" in reg:
                rw = float(reg.get("width", 90))
                rh = float(reg.get("height", 46))
                items.append(
                    f'<rect data-region-id="{rid}" x="{float(reg["x"]):.1f}" y="{float(reg["y"]):.1f}" '
                    f'width="{rw:.1f}" height="{rh:.1f}" rx="8" fill="{fill}" '
                    f'fill-opacity="{opacity:.2f}" stroke="{PALETTE_INK}" stroke-width="1.2"/>'
                )
            if label and "label_x" in reg and "label_y" in reg:
                items.append(
                    _svg_text_block(
                        float(reg["label_x"]),
                        float(reg["label_y"]),
                        label,
                        font_size=12,
                        weight="700",
                        fill=PALETTE_INK,
                        anchor="middle",
                        max_chars=24,
                        max_lines=1,
                    )
                )
        items.append("</g>")
        overlay_layers.append("".join(items))

    # 2. Route Arrows
    route_arrows = list(overlay_spec.get("route_arrows") or [])
    if route_arrows:
        step += 1
        items = [f'<g data-step="{step}" data-layer="route_arrows">']
        for rt in route_arrows:
            color = _esc(rt.get("color") or PALETTE_WARN)
            label = str(rt.get("label") or "")
            if rt.get("path_d"):
                items.append(
                    f'<path d="{_esc(rt["path_d"])}" fill="none" stroke="{color}" '
                    f'stroke-width="2.5" marker-end="url(#arrow-ink)"/>'
                )
                lx = float(rt.get("label_x", vb_w * 0.5))
                ly = float(rt.get("label_y", vb_h * 0.5))
            else:
                x1, y1 = float(rt.get("x1", 100)), float(rt.get("y1", 100))
                x2, y2 = float(rt.get("x2", 240)), float(rt.get("y2", 180))
                items.append(
                    f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                    f'stroke="{color}" stroke-width="2.5" marker-end="url(#arrow-ink)"/>'
                )
                lx, ly = (x1 + x2) / 2.0, (y1 + y2) / 2.0 - 8.0
            if label:
                items.append(
                    _svg_text_block(lx, ly, label, font_size=12, weight="700", fill=PALETTE_INK, anchor="middle", max_chars=28, max_lines=1)
                )
        items.append("</g>")
        overlay_layers.append("".join(items))

    # 3. Dated Pins
    dated_pins = list(overlay_spec.get("dated_pins") or [])
    if dated_pins:
        step += 1
        items = [f'<g data-step="{step}" data-layer="dated_pins">']
        for pin in dated_pins:
            px = float(pin.get("x", 150))
            py = float(pin.get("y", 150))
            date_txt = str(pin.get("date") or pin.get("year") or "")
            label = str(pin.get("label") or "")
            caption = f"{date_txt}: {label}" if date_txt and label else (date_txt or label)
            items.append(
                f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" fill="{PALETTE_ACCENT}" stroke="{PALETTE_BG}" stroke-width="2"/>'
            )
            if caption:
                items.append(
                    _svg_text_block(px + 10, py + 4, caption, font_size=12, weight="700", fill=PALETTE_INK, max_chars=30, max_lines=1)
                )
        items.append("</g>")
        overlay_layers.append("".join(items))

    # 4. Callout Labels
    callout_labels = list(overlay_spec.get("callout_labels") or [])
    if callout_labels:
        step += 1
        items = [f'<g data-step="{step}" data-layer="callout_labels">']
        for co in callout_labels:
            x = float(co.get("x", 220))
            y = float(co.get("y", 220))
            tx = co.get("target_x")
            ty = co.get("target_y")
            text = str(co.get("text") or co.get("label") or "")
            if tx is not None and ty is not None:
                items.append(
                    f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{float(tx):.1f}" y2="{float(ty):.1f}" '
                    f'stroke="{PALETTE_INK}" stroke-width="1.2" stroke-dasharray="3,2"/>'
                )
            items.append(
                f'<rect x="{x - 6:.1f}" y="{y - 16:.1f}" width="184" height="28" rx="5" '
                f'fill="{PALETTE_SURFACE}" stroke="{PALETTE_BORDER}" stroke-width="1"/>'
            )
            items.append(
                _svg_text_block(x + 4, y + 2, text, font_size=12, weight="600", fill=PALETTE_INK, max_chars=26, max_lines=1)
            )
        items.append("</g>")
        overlay_layers.append("".join(items))

    # 5. Legend
    legend_entries = list(overlay_spec.get("legend") or [])
    if legend_entries:
        step += 1
        leg_h = 26 + len(legend_entries) * 24
        leg_w = 228
        leg_x = max(20, vb_w - leg_w - 24)
        leg_y = max(84, vb_h - leg_h - 40)
        items = [
            f'<g data-step="{step}" data-layer="legend">',
            f'<rect x="{leg_x}" y="{leg_y}" width="{leg_w}" height="{leg_h}" rx="6" '
            f'fill="{PALETTE_SURFACE}" fill-opacity="0.94" stroke="{PALETTE_BORDER}" stroke-width="1"/>',
            _svg_text_block(leg_x + 12, leg_y + 20, "Legend", font_size=12, weight="700", fill=PALETTE_INK, max_chars=20, max_lines=1),
        ]
        for idx, entry in enumerate(legend_entries):
            ey = leg_y + 38 + idx * 24
            swatch = _esc(entry.get("color") or PALETTE_ACCENT)
            lbl = str(entry.get("label") or "")
            items.append(f'<rect x="{leg_x + 12}" y="{ey - 11}" width="14" height="14" rx="3" fill="{swatch}" stroke="{PALETTE_INK}" stroke-width="0.8"/>')
            items.append(_svg_text_block(leg_x + 34, ey, lbl, font_size=12, weight="400", fill=PALETTE_INK, max_chars=26, max_lines=1))
        items.append("</g>")
        overlay_layers.append("".join(items))

    combined_layers = [
        f'<g data-layer="base-map">{base_inner}</g>',
        *overlay_layers,
    ]
    svg = _svg_shell(
        width=vb_w,
        height=vb_h,
        title=title,
        subtitle=subtitle,
        body_layers=combined_layers,
        diagram_type="two_layer_map",
        footer_note=str(overlay_spec.get("source_attribution") or "Layer 1: Verified Open Base Map | Layer 2: Editable Semantic Overlay"),
    )
    return {
        "diagram_type": "two_layer_map",
        "step_count": step,
        "layers_present": [
            name
            for name, arr in (
                ("shaded_regions", shaded_regions),
                ("route_arrows", route_arrows),
                ("dated_pins", dated_pins),
                ("callout_labels", callout_labels),
                ("legend", legend_entries),
            )
            if arr
        ],
        "font_floor_check": inspect_svg_font_floor(svg, min_px=MIN_FONT_PX),
        "svg": svg,
    }


# ---------------------------------------------------------------------------
# Optional Annotated Image-Overlay SVG Frame
# ---------------------------------------------------------------------------

def compose_annotated_image_frame(
    image_spec: Dict[str, Any],
    annotations: Optional[Sequence[Dict[str, Any]]] = None,
    force_frame: bool = False,
) -> Dict[str, Any]:
    """
    Optional Annotated Image-Overlay SVG Frame (Researcher 2 correction):
    - Never forced around every raster image: when annotations are absent and
      force_frame is False, returns wrapped=False so the image renders natively.
    - When callout pins/arrows add teaching value, wraps the raster image in a
      clean safe-frame SVG with semantic data-step callout layers and a mandatory
      provenance / AI-disclosure bar.
    """
    source_type = str(image_spec.get("source_type") or "ARCHIVAL").upper()
    disclosure_text = strip_bad_dashes(str(image_spec.get("disclosure_text") or "")).strip()
    provenance_text = strip_bad_dashes(str(image_spec.get("provenance_text") or image_spec.get("attribution") or "")).strip()

    if source_type == "AI_GENERATED_IMAGINATION" and not disclosure_text:
        raise ValueError(
            "CRIT-MEDIA-DISC: AI_GENERATED_IMAGINATION image requires non-empty disclosure_text."
        )

    bar_parts = [p for p in (disclosure_text, provenance_text) if p]
    if not bar_parts:
        raise ValueError(
            "Mandatory provenance or AI-disclosure text is required for image_spec."
        )
    provenance_bar = " | ".join(bar_parts)

    ann_list = list(annotations or [])
    if not ann_list and not force_frame:
        return {
            "wrapped": False,
            "reason": "optional_no_annotations",
            "source_type": source_type,
            "provenance_bar": provenance_bar,
            "svg": None,
        }

    img_href = str(image_spec.get("href") or image_spec.get("url") or "")
    # Reject unsafe URI schemes before embedding
    if re.match(r"^\s*(?:javascript|vbscript|data\s*:\s*text/html):", img_href, re.IGNORECASE):
        raise ValueError("Unsafe URI scheme rejected in image_spec href.")

    width = int(image_spec.get("width", 900))
    img_h = int(image_spec.get("height", 500))
    header_h = 74
    bar_h = 42
    total_h = header_h + img_h + bar_h + 16
    img_x, img_y, img_w = 28, header_h, width - 56

    extra_defs = (
        f'<clipPath id="safe-frame">'
        f'<rect x="{img_x}" y="{img_y}" width="{img_w}" height="{img_h}" rx="6"/>'
        f"</clipPath>"
    )

    body_layers: List[str] = [
        '<g data-layer="base-image" clip-path="url(#safe-frame)">'
        f'<image x="{img_x}" y="{img_y}" width="{img_w}" height="{img_h}" '
        f'href="{_esc(img_href)}" preserveAspectRatio="xMidYMid slice"/>'
        "</g>"
    ]

    for idx, ann in enumerate(ann_list, start=1):
        ax = img_x + float(ann.get("x", 120))
        ay = img_y + float(ann.get("y", 120))
        tx = img_x + float(ann.get("target_x", ann.get("x", 120)))
        ty = img_y + float(ann.get("target_y", ann.get("y", 120)))
        label = str(ann.get("label") or ann.get("text") or f"Callout {idx}")
        parts = [f'<g data-step="{idx}" data-item-type="image-callout">']
        if tx != ax or ty != ay:
            parts.append(
                f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" '
                f'stroke="{PALETTE_ACCENT}" stroke-width="2" marker-end="url(#arrow-accent)"/>'
            )
        parts.append(
            f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="6" fill="{PALETTE_ACCENT}" stroke="{PALETTE_BG}" stroke-width="2"/>'
        )
        parts.append(
            f'<rect x="{ax - 8:.1f}" y="{ay - 18:.1f}" width="196" height="28" rx="5" '
            f'fill="{PALETTE_SURFACE}" fill-opacity="0.94" stroke="{PALETTE_INK}" stroke-width="1.2"/>'
        )
        parts.append(
            _svg_text_block(ax + 2, ay, label, font_size=12, weight="700", fill=PALETTE_INK, max_chars=26, max_lines=1)
        )
        parts.append("</g>")
        body_layers.append("".join(parts))

    # Mandatory provenance / AI-disclosure bar
    bar_y = header_h + img_h + 10
    body_layers.append(
        '<g data-layer="provenance-disclosure-bar">'
        f'<rect x="{img_x}" y="{bar_y}" width="{img_w}" height="{bar_h - 6}" rx="4" '
        f'fill="{PALETTE_WARN_SOFT if source_type == "AI_GENERATED_IMAGINATION" else PALETTE_SURFACE}" '
        f'stroke="{PALETTE_WARN if source_type == "AI_GENERATED_IMAGINATION" else PALETTE_BORDER}" stroke-width="1.2"/>'
        + _svg_text_block(
            img_x + 12,
            bar_y + 23,
            provenance_bar,
            font_size=12,
            weight="600",
            fill=PALETTE_INK,
            max_chars=104,
            max_lines=1,
        )
        + "</g>"
    )

    svg = _svg_shell(
        width=width,
        height=total_h,
        title=str(image_spec.get("title") or "Annotated Visual Frame"),
        subtitle=str(image_spec.get("subtitle") or ""),
        body_layers=body_layers,
        diagram_type="annotated_image_frame",
        extra_defs=extra_defs,
    )
    return {
        "wrapped": True,
        "source_type": source_type,
        "step_count": len(ann_list),
        "provenance_bar": provenance_bar,
        "font_floor_check": inspect_svg_font_floor(svg, min_px=MIN_FONT_PX),
        "svg": svg,
    }
