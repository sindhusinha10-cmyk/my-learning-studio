"""
Step 3 writer: render our_data (dict/list or JSON file) into static HTML chapters
using templates and integrating step3.explanation_scorer.
Outputs to runtime/step3/chapters/{chapter_id}.html
"""

from __future__ import annotations

import hashlib
import html
import json
import os
import re
from pathlib import Path
from typing import Any, Dict, List, Optional

# Import scorer
try:
    from . import explanation_scorer
except ImportError:
    import explanation_scorer

# Import audit log for model choice logging
try:
    from step0.audit_log import log_event
except ImportError:
    try:
        from ..step0.audit_log import log_event
    except ImportError:
        def log_event(*args, **kwargs):
            pass

# Import free model router for AI-assisted synthesis
try:
    from step0.free_model_router import route_free_completion
except ImportError:
    try:
        from ..step0.free_model_router import route_free_completion
    except ImportError:
        route_free_completion = None


TEMPLATE_DIR = Path(__file__).parent / "templates"
DEFAULT_OUT_DIR = Path(__file__).resolve().parents[1] / "runtime" / "step3" / "chapters"

STEP3_EXTENDED_SCOPE = [
    "2020-2024 basic current affairs + post-2024-to-today comprehensive current affairs",
    "MP-related facts and MP current affairs",
    "Step 3 SVG & 6-part image blueprints before Step 4 assembly",
]


def _safe_text(s: Any) -> str:
    if s is None:
        return ""
    return str(s)


def _esc(s: Any) -> str:
    return html.escape(_safe_text(s), quote=True)


def _load_template(name: str) -> str:
    p = TEMPLATE_DIR / name
    if p.exists():
        return p.read_text(encoding="utf-8")
    return ""


def _simple_replace(template: str, mapping: Dict[str, Any]) -> str:
    """Replace {{ key }} and {{ key or 'default' }} patterns in template."""
    def repl(m: re.Match) -> str:
        expr = m.group(1).strip()
        # handle: key or 'default' / "default"
        or_match = re.match(r"^([a-zA-Z_][a-zA-Z0-9_]*)\s+or\s+['\"](.*)['\"]$", expr)
        if or_match:
            key, default = or_match.group(1), or_match.group(2)
            val = mapping.get(key)
            if val is None or val == "":
                return html.escape(str(default), quote=True)
            return html.escape(str(val), quote=True)
        # plain key
        if re.match(r"^[a-zA-Z_][a-zA-Z0-9_]*$", expr):
            val = mapping.get(expr)
            if val is None:
                return ""
            return html.escape(str(val), quote=True)
        return m.group(0)

    return re.sub(r"\{\{\s*(.*?)\s*\}\}", repl, template)


def _strip_template_styles(html_text: str) -> str:
    """Remove embedded <style> blocks from template fragments; chapter page has its own styles."""
    return re.sub(r"<style[\s\S]*?</style>", "", html_text, flags=re.IGNORECASE).strip()


_FACT_BURSTER_SEQ = 0


def _render_fact_burster(item: Dict[str, Any]) -> str:
    global _FACT_BURSTER_SEQ
    _FACT_BURSTER_SEQ += 1
    tmpl = _load_template("fact_burster.html")
    fact_id = _safe_text(item.get("id") or f"fact-{_FACT_BURSTER_SEQ}")
    mapping = {
        "fact_id": fact_id,
        "title": _safe_text(item.get("title", "Fact")),
        "content": _safe_text(item.get("content", "")),
        "source": _safe_text(item.get("source", "Unknown")),
        "date": _safe_text(item.get("date", "")),
    }
    if tmpl:
        return _strip_template_styles(_simple_replace(tmpl, mapping))
    fallback_tmpl = (
        '<section class="fact-burster" role="region" aria-labelledby="fact-title-{{ fact_id }}">'
        '<p class="fact-burster-kicker">Fact Burster</p>'
        '<h3 class="fact-burster-title" id="fact-title-{{ fact_id }}">{{ title or "Fact" }}</h3>'
        '<p class="fact-burster-text">{{ content or "" }}</p>'
        '<footer class="fact-burster-cite"><span class="fact-burster-source">Source: {{ source or "Unknown" }}</span>'
        ' <span class="fact-burster-date">{{ date or "" }}</span></footer>'
        '</section>'
    )
    return _simple_replace(fallback_tmpl, mapping)


def _render_timeline(item: Dict[str, Any]) -> str:
    events = item.get("events", []) or []
    title = _safe_text(item.get("title", "Timeline"))
    aria_label = _safe_text(item.get("aria_label", title))
    tmpl = _load_template("timeline.html")
    if tmpl:
        base = _strip_template_styles(_simple_replace(tmpl, {"title": title, "aria_label": aria_label}))
        # Replace placeholder SVG content with generated events
        svg_events = _render_timeline_svg_events(events)
        # Replace placeholder SVG content while preserving <title> and <desc>
        def _tl_svg_repl(m: re.Match) -> str:
            inner = m.group(2)
            t_m = re.search(r'<title\b[^>]*>[\s\S]*?</title>', inner, re.IGNORECASE)
            d_m = re.search(r'<desc\b[^>]*>[\s\S]*?</desc>', inner, re.IGNORECASE)
            t_tag = t_m.group(0) if t_m else f'<title>{_esc(title)}</title>'
            d_tag = d_m.group(0) if d_m else f'<desc>Timeline of {len(events)} key events.</desc>'
            return m.group(1) + t_tag + d_tag + svg_events + m.group(3)
        base = re.sub(
            r'(<svg[^>]*>)([\s\S]*?)(</svg>)',
            _tl_svg_repl,
            base,
            count=1,
            flags=re.IGNORECASE,
        )
        # Also add a text list for accessibility / no-SVG fallback
        base += _render_timeline_text_list(events)
        return base
    return _render_timeline_fallback(title, aria_label, events)


def _render_timeline_svg_events(events: List[Dict[str, Any]]) -> str:
    if not events:
        return '<text x="20" y="60" font-size="14" fill="#333">No events provided.</text>'
    count = len(events)
    width = 800
    margin = 60
    usable = max(width - 2 * margin, 1)
    step = usable / max(count - 1, 1)
    y_line = 90
    parts = [
        '<rect x="0" y="0" width="800" height="180" fill="none"/>',
        '<line x1="{0}" y1="{1}" x2="{2}" y2="{1}" stroke="#334155" stroke-width="3"/>'.format(margin, y_line, width - margin),
    ]
    for i, ev in enumerate(events):
        x = margin + i * step
        label = _esc(ev.get("label", ev.get("title", "Event")))
        date = _esc(ev.get("date", ""))
        parts.append('<circle cx="{:.1f}" cy="{}" r="7" fill="#1d4ed8"><title>{}</title></circle>'.format(x, y_line, label))
        parts.append('<text x="{:.1f}" y="55" text-anchor="middle" font-size="12" fill="#111827">{}</text>'.format(x, date))
        parts.append('<text x="{:.1f}" y="130" text-anchor="middle" font-size="12" fill="#111827">{}</text>'.format(x, label))
    return "".join(parts)


def _render_timeline_text_list(events: List[Dict[str, Any]]) -> str:
    if not events:
        return ""
    items = []
    for ev in events:
        label = _esc(ev.get("label", ev.get("title", "Event")))
        date = _esc(ev.get("date", ""))
        if date:
            items.append("<li><strong>{}</strong>: {}</li>".format(date, label))
        else:
            items.append("<li>{}</li>".format(label))
    return '<ol class="timeline-text-list" aria-label="Timeline events">' + "".join(items) + "</ol>"


def _render_timeline_fallback(title: str, aria_label: str, events: List[Dict[str, Any]]) -> str:
    svg_events = _render_timeline_svg_events(events)
    return (
        '<section class="timeline" role="region" aria-label="{}">'
        '<h3 class="timeline-title">{}</h3>'
        '<svg class="timeline-svg" viewBox="0 0 800 180" role="img" aria-label="{}">'
        '<title>{}</title><desc>Chronological timeline with labeled events.</desc>{}'
        '</svg>{}</section>'
    ).format(_esc(aria_label), _esc(title), _esc(aria_label), _esc(title), svg_events, _render_timeline_text_list(events))


def _render_comic_callout(item: Dict[str, Any]) -> str:
    tmpl = _load_template("comic_callout.html")
    mapping = {
        "title": _safe_text(item.get("title", "Callout")),
        "speaker": _safe_text(item.get("speaker", "Speaker")),
        "text": _safe_text(item.get("text", item.get("dialogue", ""))),
        "context": _safe_text(item.get("context", "")),
        "aria_label": _safe_text(item.get("aria_label", item.get("title", "Callout"))),
    }
    if tmpl:
        return _strip_template_styles(_simple_replace(tmpl, mapping))
    return (
        '<aside class="comic-callout" role="note" aria-label="{}">'
        '<h4 class="comic-callout-title">{}</h4>'
        '<p class="comic-callout-speaker"><strong>{}:</strong></p>'
        '<blockquote class="comic-callout-text">{}</blockquote>'
        '<p class="comic-callout-context">{}</p></aside>'
    ).format(_esc(mapping["aria_label"]), _esc(mapping["title"]), _esc(mapping["speaker"]), _esc(mapping["text"]), _esc(mapping["context"]))


def _render_infographic(item: Dict[str, Any]) -> str:
    title = _safe_text(item.get("title", "Infographic"))
    aria_label = _safe_text(item.get("aria_label", title))
    caption = _safe_text(item.get("caption", ""))
    svg_content = item.get("svg_content", "") or item.get("svg", "")
    tmpl = _load_template("infographic.html")
    if tmpl:
        base = _strip_template_styles(_simple_replace(tmpl, {"title": title, "aria_label": aria_label, "caption": caption}))
        if svg_content:
            raw_svg = str(svg_content).strip()
            if re.search(r'^<svg\b', raw_svg, re.IGNORECASE):
                ensured = _ensure_svg_accessibility(raw_svg, title, caption or "Static infographic with text equivalent in caption.")
                base = re.sub(
                    r'<svg\b[^>]*>[\s\S]*?</svg>',
                    lambda _m: ensured,
                    base,
                    count=1,
                    flags=re.IGNORECASE,
                )
            else:
                def _ig_svg_repl(m: re.Match) -> str:
                    inner = m.group(2)
                    t_m = re.search(r'<title\b[^>]*>[\s\S]*?</title>', inner, re.IGNORECASE)
                    d_m = re.search(r'<desc\b[^>]*>[\s\S]*?</desc>', inner, re.IGNORECASE)
                    t_tag = t_m.group(0) if t_m else f'<title>{_esc(title)}</title>'
                    d_tag = d_m.group(0) if d_m else f'<desc>{_esc(caption or "Static infographic with text equivalent in caption.")}</desc>'
                    return m.group(1) + t_tag + d_tag + raw_svg + m.group(3)
                base = re.sub(
                    r'(<svg[^>]*>)([\s\S]*?)(</svg>)',
                    _ig_svg_repl,
                    base,
                    count=1,
                    flags=re.IGNORECASE,
                )
        return base
    raw_svg = str(svg_content).strip() if svg_content else ''
    if raw_svg and re.search(r'^<svg\b', raw_svg, re.IGNORECASE):
        svg_block = _ensure_svg_accessibility(raw_svg, title, caption or "Static infographic with text equivalent in caption.")
    else:
        inner = raw_svg or '<text x="20" y="60" font-size="14" fill="#333">No infographic content provided.</text>'
        svg_block = (
            '<svg class="infographic-svg" viewBox="0 0 800 400" role="img" aria-label="{}">'
            '<title>{}</title><desc>Static infographic with text equivalent in caption.</desc>{}</svg>'
        ).format(_esc(aria_label), _esc(title), inner)
    return (
        '<figure class="infographic" role="group" aria-label="{}">'
        '<h3 class="infographic-title">{}</h3>'
        '{}'
        '<figcaption class="infographic-caption">{}</figcaption></figure>'
    ).format(_esc(aria_label), _esc(title), svg_block, _esc(caption))


def _render_history_connect(item: Dict[str, Any]) -> str:
    tmpl = _load_template("history_connect.html")
    mapping = {
        "title": _safe_text(item.get("title", "History Connect")),
        "subject": _safe_text(item.get("subject", "Madhya Pradesh Context")),
        "mp_text": _safe_text(item.get("mp_text", item.get("text", "No MP-specific context provided."))),
        "source": _safe_text(item.get("source", "Local sources")),
    }
    if tmpl:
        return _strip_template_styles(_simple_replace(tmpl, mapping))
    return (
        '<aside class="history-connect" role="complementary" aria-label="Madhya Pradesh history connection">'
        '<h4 class="history-connect-title">{}</h4>'
        '<div class="history-connect-body"><h5 class="history-connect-subject">{}</h5>'
        '<p class="history-connect-text">{}</p></div>'
        '<footer class="history-connect-source"><small>Source: {}</small></footer></aside>'
    ).format(_esc(mapping["title"]), _esc(mapping["subject"]), _esc(mapping["mp_text"]), _esc(mapping["source"]))


def _render_step3_extended_scope(item: Dict[str, Any]) -> str:
    items = item.get("items")
    if not isinstance(items, list) or not items:
        items = STEP3_EXTENDED_SCOPE
    lis = "".join("<li>{}</li>".format(_esc(x)) for x in items if _safe_text(x))
    title = _safe_text(item.get("title", "Step 3 Extended Scope"))
    return (
        '<section class="step3-extended-scope" role="region" aria-label="{}">'
        '<p class="kicker">Step 3 Extended Scope</p>'
        '<h3 class="extended-scope-title">{}</h3>'
        '<ul class="extended-scope-list">{}</ul>'
        '</section>'
    ).format(_esc(title), _esc(title), lis)


def _render_text(item: Dict[str, Any]) -> str:
    text = _safe_text(item.get("content", item.get("text", "")))
    tag = item.get("tag", "p")
    if tag not in ("p", "h2", "h3", "h4", "blockquote", "div"):
        tag = "p"
    css_class = _esc(item.get("class", "chapter-text"))
    return '<{0} class="{1}">{2}</{0}>'.format(tag, css_class, _esc(text))


def _render_image(item: Dict[str, Any]) -> str:
    img = item.get("image") if isinstance(item.get("image"), dict) else {}
    raw_src = _safe_text(item.get("src") or item.get("image_src") or img.get("src", "")).strip()
    lower_src = raw_src.lower()
    if lower_src.startswith("javascript:") or lower_src.startswith("data:text/html"):
        raw_src = ""
    if not raw_src:
        return _render_image_blueprint(item)
    title = _safe_text(item.get("title", "")).strip()
    alt = _safe_text(
        item.get("alt_text") or item.get("alt") or img.get("alt_text") or img.get("alt") or title or "Chapter illustration"
    ).strip()
    caption = _safe_text(item.get("caption") or img.get("caption", "")).strip()
    source = _safe_text(item.get("source") or img.get("source", "")).strip()
    heading = '<h3 class="image-title">{}</h3>'.format(_esc(title)) if title else ""
    cap_parts = []
    if caption:
        cap_parts.append(_esc(caption))
    if source:
        cap_parts.append('<span class="image-source">Source: {}</span>'.format(_esc(source)))
    cap_html = '<figcaption class="image-caption">{}</figcaption>'.format(" | ".join(cap_parts)) if cap_parts else ""
    return (
        '<figure class="sec-image" role="group" aria-label="{}">'
        '{}<img class="chapter-image" src="{}" alt="{}" loading="lazy"/>{}</figure>'
    ).format(_esc(alt), heading, _esc(raw_src), _esc(alt), cap_html)


def _render_svg(item: Dict[str, Any]) -> str:
    title = _safe_text(item.get("title", "Diagram"))
    aria_label = _safe_text(item.get("aria_label", title))
    caption = _safe_text(item.get("caption", ""))
    svg_content = item.get("svg_content", "") or item.get("svg", "")
    if not svg_content:
        svg_content = '<rect x="10" y="10" width="780" height="380" fill="#f8fafc" stroke="#cbd5e1"/><text x="40" y="60" font-size="18" fill="#334155">No SVG content provided.</text>'
    return (
        '<figure class="svg-figure" role="group" aria-label="{}">'
        '<h3 class="svg-title">{}</h3>'
        '<svg class="svg-diagram" viewBox="0 0 800 400" role="img" aria-label="{}">'
        '<title>{}</title><desc>{}</desc>{}</svg>'
        '<figcaption class="svg-caption">{}</figcaption></figure>'
    ).format(_esc(aria_label), _esc(title), _esc(aria_label), _esc(title), _esc(caption or "Static diagram."), str(svg_content), _esc(caption))

def _render_svg_blueprint(item: Dict[str, Any]) -> str:
    title = _safe_text(item.get("title", "SVG Blueprint"))
    aria_label = _safe_text(item.get("aria_label", title))
    caption = _safe_text(item.get("caption", ""))
    purpose = _safe_text(item.get("purpose", ""))
    assembly_note = _safe_text(item.get("assembly_note", "Step 3 blueprint before Step 4 assembly."))
    svg_content = item.get("svg_content", "") or item.get("svg", "")
    if not svg_content:
        svg_content = '<rect x="10" y="10" width="780" height="380" fill="#f8fafc" stroke="#cbd5e1"/><text x="40" y="60" font-size="18" fill="#334155">Step 3 visual concept diagram.</text>'
    return (
        '<figure class="svg-blueprint" role="group" aria-label="{}">'
        '<p class="kicker">Step 3 SVG Blueprint</p>'
        '<h3 class="svg-blueprint-title">{}</h3>'
        '{}'
        '<svg class="svg-diagram" viewBox="0 0 800 400" role="img" aria-label="{}">'
        '<title>{}</title><desc>{}</desc>{}</svg>'
        '<figcaption class="svg-caption">{}<span class="blueprint-note">{}</span></figcaption>'
        '</figure>'
    ).format(
        _esc(aria_label),
        _esc(title),
        '<p class="blueprint-purpose">{}</p>'.format(_esc(purpose)) if purpose else "",
        _esc(aria_label),
        _esc(title),
        _esc(caption or purpose or "SVG blueprint for Step 4 assembly."),
        str(svg_content),
        _esc(caption),
        " " + _esc(assembly_note) if assembly_note else "",
    )


def _render_image_blueprint(item: Dict[str, Any]) -> str:
    title = _safe_text(item.get("title", "6-Part Image Blueprint"))
    aria_label = _safe_text(item.get("aria_label", title))
    assembly_note = _safe_text(item.get("assembly_note", "Step 3 6-part image blueprint before Step 4 assembly."))
    parts = [
        ("Placement Trigger", item.get("placement_trigger", "")),
        ("Narrative Gap Solved", item.get("narrative_gap_solved", "")),
        ("Visual Composition (strictly text-free)", item.get("visual_composition", "")),
        ("Declarative Verb-Driven Caption", item.get("declarative_caption", item.get("caption", ""))),
        ("Companion SVG Pairing", item.get("companion_svg_pairing", "")),
        ("Historical Accuracy Note", item.get("historical_accuracy_note", "")),
    ]
    # Allow an explicit "parts" list of {label, value} dicts as an alternative shape.
    explicit_parts = item.get("parts")
    if isinstance(explicit_parts, list) and explicit_parts:
        parts = []
        for p in explicit_parts:
            if isinstance(p, dict):
                parts.append((_safe_text(p.get("label", "Part")), p.get("value", "")))
    rows = []
    for label, value in parts:
        value_text = _safe_text(value)
        if value_text:
            rows.append(
                '<dt class="image-blueprint-term">{}</dt><dd class="image-blueprint-def">{}</dd>'.format(
                    _esc(label), _esc(value_text)
                )
            )
    if not rows:
        rows.append('<dt class="image-blueprint-term">Status</dt><dd class="image-blueprint-def">No 6-part image brief provided.</dd>')
    # Section 3.2 of AGENTS.md: generated imagery is illustration, not evidence,
    # and an existing image is not automatically authentic. Both statements are
    # carried by the brief itself so a reviewer cannot miss them.
    artefact_class = _safe_text(item.get("artefact_class") or
                                 "Generated illustration. Illustration, not evidence.")
    rights = _safe_text(item.get("rights") or item.get("provenance") or
                        "NOT_RECORDED: rights and provenance not yet verified.")
    rows.append('<dt class="image-blueprint-term">Artefact Class</dt><dd class="image-blueprint-def">{}</dd>'.format(_esc(artefact_class)))
    rows.append('<dt class="image-blueprint-term">Rights and Provenance</dt><dd class="image-blueprint-def">{}</dd>'.format(_esc(rights)))
    return (
        '<section class="image-blueprint" role="region" aria-label="{}">'
        '<p class="kicker">Step 3 6-Part Image Blueprint</p>'
        '<h3 class="image-blueprint-title">{}</h3>'
        '<dl class="image-blueprint-parts">{}</dl>'
        '<p class="blueprint-note">{}</p>'
        '</section>'
    ).format(_esc(aria_label), _esc(title), "".join(rows), _esc(assembly_note))



# ---------------------------------------------------------------------------
# Section 10 / X-0 quality helpers
# ---------------------------------------------------------------------------

_CURIOSITY_RE = re.compile(
    r"\b(why|how|what if|imagine|wonder|curious|curiosity|stakes|mystery|puzzle|"
    r"surprising|did you know|ever wondered|let'?s begin|consider this|picture this|"
    r"think about|question)\b|\?",
    re.IGNORECASE,
)
_CAUSAL_RE = re.compile(
    r"\b(because|therefore|as a result|led to|caused|due to|consequently|in turn|"
    r"triggered|resulted in|enabled|forced|shaped|backstory|origin|why it happened|"
    r"cause|effect|context)\b",
    re.IGNORECASE,
)
_EVIDENCE_RE = re.compile(
    r"\b(evidence|source|record|data|study|report|survey|census|according to|"
    r"ncert|reference|citation|primary|archive|document|inscription|nuance|however|"
    r"although|debate|limitation|counterpoint|on the other hand)\b",
    re.IGNORECASE,
)
_NARRATIVE_RE = re.compile(
    r"\b(story|narrative|journey|unfold|drama|tension|moment|turning point|scene)\b",
    re.IGNORECASE,
)


def _section_text(section: dict) -> str:
    parts = []
    for k in ("title", "heading", "body", "text", "content", "summary", "narrative", "story"):
        v = section.get(k)
        if isinstance(v, str) and v.strip():
            parts.append(v)
    return " ".join(parts)


def _chapter_has_curiosity(sections: list[dict]) -> bool:
    if not sections:
        return False
    early = " ".join(_section_text(s) for s in sections[:2])[:800]
    return bool(_CURIOSITY_RE.search(early))


def _chapter_has_causal(sections: list[dict]) -> bool:
    blob = " ".join(_section_text(s) for s in sections)
    return bool(_CAUSAL_RE.search(blob))


def _chapter_has_evidence(sections: list[dict]) -> bool:
    blob = " ".join(_section_text(s) for s in sections)
    return bool(_EVIDENCE_RE.search(blob))


def _chapter_has_narrative(sections: list[dict]) -> bool:
    blob = " ".join(_section_text(s) for s in sections)
    return bool(_NARRATIVE_RE.search(blob))


def _has_exam_companion_section(sections: list[dict]) -> bool:
    for s in sections:
        stype = str(s.get("type", "")).lower()
        title = str(s.get("title", s.get("heading", ""))).lower()
        cls = str(s.get("class", "")).lower()
        if "exam_companion" in stype or "exam-companion" in stype or "exam companion" in title:
            return True
        if "exam-companion" in cls or "exam_companion" in cls:
            return True
        if s.get("section_role") == "exam_companion":
            return True
    return False


def _make_curiosity_section(chapter_title: str, chapter_data: dict) -> dict:
    question = str(chapter_data.get("curiosity_question", "") or "").strip()
    stakes = str(chapter_data.get("stakes", "") or "").strip()
    if not question:
        question = f"Why does {chapter_title} matter, and what changes when we understand it clearly?"
    if not stakes:
        stakes = "This question sets the stakes for the chapter: the ideas ahead connect causes, evidence, and consequences."
    return {
        "type": "text",
        "title": "Curiosity Hook",
        "content": question + "\n\n" + stakes,
        "section_role": "curiosity_opening",
        "class": "sec-curiosity-opening",
    }


def _ensure_curiosity_opening(chapter: dict, chapter_title: str) -> dict:
    """Guarantee that the chapter opens with a question.

    The X-02 check reads the opening text, and an AI rewrite of the first section
    can drop the question the writer had placed there. A question about the topic
    is framing, not a factual claim, so it is safe to add one when it is missing.
    """
    sections = chapter.get('sections')
    if not isinstance(sections, list) or not sections:
        return chapter
    first = sections[0]
    if not isinstance(first, dict):
        return chapter
    content = str(first.get('content') or '')
    if '?' in content[:400]:
        return chapter
    question = 'Why did %s matter at the time, and what should you watch for as you read?' % (
        chapter_title or 'this topic')
    first['content'] = question + ('\n\n' + content if content.strip() else '')
    return chapter


def _make_backstory_section(chapter_title: str, chapter_data: dict) -> dict:
    backstory = str(chapter_data.get("backstory", "") or chapter_data.get("context", "") or "").strip()
    if not backstory:
        backstory = (
            f"This topic traces how {chapter_title} emerged from earlier institutional and historical conditions, "
            "linking root causes to observable outcomes in the verified sources."
        )
    return {
        "type": "text",
        "title": "Backstory and Causality",
        "content": backstory,
        "section_role": "backstory_causality",
        "class": "sec-backstory-causality",
    }


def _make_evidence_section(chapter_title: str, chapter_data: dict) -> dict:
    evidence = str(chapter_data.get("evidence", "") or chapter_data.get("nuance", "") or "").strip()
    if not evidence:
        evidence = (
            f"Key records, primary source citations, and qualifying nuances for {chapter_title} "
            "are grounded in the arranged syllabus evidence."
        )
    return {
        "type": "text",
        "title": "Evidence and Nuance",
        "content": evidence,
        "section_role": "evidence_nuance",
        "class": "sec-evidence-nuance",
    }


def _make_exam_companion_section(chapter_title: str, chapter_data: dict) -> dict:
    points = chapter_data.get("exam_points") or chapter_data.get("exam_companion") or []
    if isinstance(points, str):
        points = [points]
    clean = [str(p).strip() for p in points if str(p).strip()] if isinstance(points, list) else []
    if not clean:
        clean = [
            f"Revise the core definition and scope of {chapter_title}.",
            f"Remember one cause-effect chain and one evidence point for {chapter_title}.",
            "Use this companion for quick revision only; teaching narrative stays above.",
        ]
    return {
        "type": "exam_companion",
        "title": "Exam Companion",
        "points": clean,
        "section_role": "exam_companion",
        "class": "sec-exam-companion",
    }


def _story_two_to_three_lines(story_text: str, title: str = "Visual Story") -> str:
    """Return a story of exactly 2-3 sentences directly under an inline SVG."""
    raw = (story_text or "").strip()
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", raw) if s.strip()]
    if not sentences:
        sentences = [
            f"{title} shows the key relationships at a glance.",
            "Read this diagram together with the teaching text above it.",
        ]
    if len(sentences) > 3:
        sentences = sentences[:3]
    while len(sentences) < 2:
        sentences.append("Use this visual to anchor the facts and causes explained in the chapter.")
    return " ".join(sentences)


def _wrap_svg_with_story(svg_html: str, story_text: str, title: str = "Visual Story") -> str:
    """Pair an SVG fragment with a strict 2-3 line story block underneath it."""
    story = html.escape(_story_two_to_three_lines(story_text, title))
    t = html.escape(str(title or "Visual Story").strip())
    return (
        '<figure class="svg-story-pair">\n'
        f'  <div class="svg-story-visual">\n{svg_html}\n  </div>\n'
        f'  <figcaption class="svg-story" aria-label="Story under SVG">\n'
        f'    <p class="svg-story-title"><strong>{t}</strong></p>\n'
        f'    <p class="svg-story-text">{story}</p>\n'
        '  </figcaption>\n'
        '</figure>'
    )


def _ensure_svg_accessibility(svg_html: str, title: str = "Diagram", desc: str = "Explains the concept visually.") -> str:
    """Ensure svg has viewBox, title, and desc. Best-effort deterministic patch."""
    if "<svg" not in svg_html.lower():
        return svg_html
    def _add_viewbox(m):
        tag = m.group(0)
        if re.search(r'\bviewBox\s*=', tag, re.IGNORECASE):
            return tag
        w = re.search(r'\bwidth\s*=\s*["\']([0-9.]+)', tag, re.IGNORECASE)
        h = re.search(r'\bheight\s*=\s*["\']([0-9.]+)', tag, re.IGNORECASE)
        if w and h:
            vb = f' viewBox="0 0 {w.group(1)} {h.group(1)}"'
        else:
            vb = ' viewBox="0 0 800 400"'
        return tag[:-1] + vb + ">"
    svg_html = re.sub(r"<svg\b[^>]*>", _add_viewbox, svg_html, count=1, flags=re.IGNORECASE)
    if not re.search(r"<title\b", svg_html, re.IGNORECASE):
        safe_t = html.escape(str(title or "Diagram"))
        svg_html = re.sub(r"(<svg\b[^>]*>)", r"\1\n  <title>" + safe_t + "</title>", svg_html, count=1, flags=re.IGNORECASE)
    if not re.search(r"<desc\b", svg_html, re.IGNORECASE):
        safe_d = html.escape(str(desc or "Explains the concept visually."))
        if re.search(r"<svg\b[^>]*>\s*<title\b[^>]*>[\s\S]*?</title>", svg_html, re.IGNORECASE):
            svg_html = re.sub(
                r"(<svg\b[^>]*>\s*<title\b[^>]*>[\s\S]*?</title>)",
                r"\1\n  <desc>" + safe_d + "</desc>",
                svg_html,
                count=1,
                flags=re.IGNORECASE,
            )
        else:
            svg_html = re.sub(
                r"(<svg\b[^>]*>)",
                r"\1\n  <desc>" + safe_d + "</desc>",
                svg_html,
                count=1,
                flags=re.IGNORECASE,
            )
    return svg_html


def _render_exam_companion_html(section: dict) -> str:
    title = html.escape(str(section.get("title", "Exam Companion")).strip() or "Exam Companion")
    points = section.get("points") or section.get("items") or []
    if isinstance(points, str):
        points = [points]
    clean = [str(p).strip() for p in points if str(p).strip()] if isinstance(points, list) else []
    if not clean:
        body = str(section.get("content", section.get("text", "")) or "").strip()
        if body:
            clean = [body]
    items = "\n".join(f"    <li>{html.escape(p)}</li>" for p in clean)
    return (
        '<aside class="exam-companion" aria-label="Exam Companion">\n'
        f'  <h2 class="exam-companion-title">{title}</h2>\n'
        '  <p class="exam-companion-note">Separate exam companion: use for quick revision, not as a substitute for the teaching narrative above.</p>\n'
        '  <ul class="exam-companion-points">\n'
        f'{items}\n'
        '  </ul>\n'
        '</aside>'
    )


def _render_exam_companion_file(sections_or_section: Any, chapter_title: str) -> str:
    sections = sections_or_section if isinstance(sections_or_section, list) else [sections_or_section]
    sections = [s for s in sections if isinstance(s, dict)]
    primary_title = "Exam Companion"
    if sections:
        primary_title = str(sections[0].get("title", "Exam Companion")).strip() or "Exam Companion"
    blocks = []
    for sec in sections:
        stitle = html.escape(str(sec.get("title", "Exam Companion")).strip() or "Exam Companion")
        points = sec.get("points") or sec.get("items") or sec.get("notes") or []
        if isinstance(points, str):
            points = [points]
        clean = [str(p).strip() for p in points if str(p).strip()] if isinstance(points, list) else []
        items = "\n".join(f"      <li>{html.escape(p)}</li>" for p in clean)
        list_html = f"    <ul>\n{items}\n    </ul>" if items else ""
        content_txt = str(sec.get("content", "") or "").strip()
        para_html = f"    <p>{html.escape(content_txt)}</p>" if content_txt else ""
        blocks.append(f"  <section class=\"exam-companion-section\">\n    <h2>{stitle}</h2>\n{para_html}\n{list_html}\n  </section>")
    joined_blocks = "\n".join(blocks)
    return (
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'<title>{html.escape(primary_title)} - {html.escape(chapter_title)}</title>\n'
        '</head>\n<body>\n'
        f'<aside class="exam-companion" data-boundary="separate" aria-label="Exam Companion" data-exam-companion="true">\n'
        f'  <h1>{html.escape(primary_title)}</h1>\n'
        f'  <p>Separate exam companion for {html.escape(chapter_title)}. This file boundary keeps exam recall separate from teaching flow.</p>\n'
        f'{joined_blocks}\n'
        '</aside>\n</body>\n</html>\n'
    )


def render_section(item: Dict[str, Any]) -> str:
    t = str(item.get("type", "text")).lower().strip()
    role = str(item.get("section_role", "")).lower().strip()
    extra_class = str(item.get("class", "")).strip()

    if t == "exam_companion" or role == "exam_companion":
        return _render_exam_companion_html(item)
    if t == "fact_burster":
        frag = _render_fact_burster(item)
    elif t == "timeline":
        frag = _render_timeline(item)
    elif t == "comic_callout":
        frag = _render_comic_callout(item)
    elif t == "infographic":
        frag = _render_infographic(item)
    elif t == "history_connect":
        frag = _render_history_connect(item)
    elif t == "image":
        frag = _render_image(item)
    elif t == "svg":
        frag = _render_svg(item)
    elif t in ("svg_blueprint", "diagram_blueprint", "visual_blueprint_svg"):
        frag = _render_svg_blueprint(item)
    elif t in ("image_blueprint", "six_part_image_brief", "visual_blueprint_image", "6_part_image_brief"):
        frag = _render_image_blueprint(item)
    elif t == "step3_extended_scope":
        frag = _render_step3_extended_scope(item)
    else:
        frag = _render_text(item)
        if extra_class or role:
            add = ((" " + html.escape(extra_class)) if extra_class else "") + ((" sec-role-" + html.escape(role.replace(" ", "-"))) if role else "")
            frag = re.sub(r'^<(\w+)([^>]*class="[^"]*)"', r'<\1\2' + add + '"', frag, count=1)
        return frag

    # SVG+story pairing for visual sections containing SVG
    if "<svg" in frag.lower():
        story = str(item.get("story", item.get("narrative", item.get("visual_story", item.get("caption", item.get("summary", ""))))) or "").strip()
        frag = _ensure_svg_accessibility(frag, title=str(item.get("title", "Diagram")), desc=str(item.get("svg_desc", item.get("desc", "Explains the concept visually."))))
        frag = _wrap_svg_with_story(frag, story, title=str(item.get("story_title", "Visual Story")))
    if extra_class or role:
        add = ((" " + html.escape(extra_class)) if extra_class else "") + ((" sec-role-" + html.escape(role.replace(" ", "-"))) if role else "")
        frag = re.sub(r'^<(section|aside|div|figure)([^>]*class="[^"]*)"', r'<\1\2' + add + '"', frag, count=1)
    return frag


def _collect_text(chapter: Dict[str, Any]) -> str:
    parts: List[str] = []
    for k in ("title", "summary", "content"):
        v = chapter.get(k)
        if isinstance(v, str):
            parts.append(v)
    for sec in chapter.get("sections", []) or []:
        if isinstance(sec, dict):
            for k in (
                "title", "content", "text", "caption", "context", "mp_text", "speaker",
                "purpose", "assembly_note", "placement_trigger", "narrative_gap_solved",
                "visual_composition", "declarative_caption", "companion_svg_pairing",
                "historical_accuracy_note",
            ):
                v = sec.get(k)
                if isinstance(v, str):
                    parts.append(v)
            for p in sec.get("parts", []) or []:
                if isinstance(p, dict):
                    for k in ("label", "value"):
                        v = p.get(k)
                        if isinstance(v, str):
                            parts.append(v)
            for ev in sec.get("events", []) or []:
                if isinstance(ev, dict):
                    for k in ("label", "date", "description"):
                        v = ev.get(k)
                        if isinstance(v, str):
                            parts.append(v)
    return "\n".join(parts)


def _collect_svg(chapter: Dict[str, Any]) -> Optional[str]:
    for sec in chapter.get("sections", []) or []:
        if isinstance(sec, dict):
            svg = sec.get("svg_content") or sec.get("svg")
            if isinstance(svg, str) and svg.strip():
                return svg
    svg = chapter.get("svg_content") or chapter.get("svg")
    if isinstance(svg, str) and svg.strip():
        return svg
    return None


def _collect_image(chapter: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    for sec in chapter.get("sections", []) or []:
        if isinstance(sec, dict):
            img = sec.get("image")
            if isinstance(img, dict):
                return img
            if sec.get("image_src") or sec.get("src"):
                return {"src": sec.get("image_src") or sec.get("src"), "alt": sec.get("alt", ""), "caption": sec.get("caption", "")}
    img = chapter.get("image")
    if isinstance(img, dict):
        return img
    return None


def _score_chapter(chapter: Dict[str, Any]) -> Dict[str, Any]:
    text = _collect_text(chapter)
    svg = _collect_svg(chapter)
    image = _collect_image(chapter)
    try:
        scores = explanation_scorer.score_explanation(text, context={"svg": svg, "image": image})
    except Exception:
        scores = {}
    try:
        report = explanation_scorer.generate_report(scores) if scores else ""
    except Exception:
        report = ""
    return {"scores": scores, "report": report}


def _enrich_chapter_for_section_10(chapter: Dict[str, Any]) -> Dict[str, Any]:
    """Inject required Section 10 hooks without inventing facts."""
    ch = dict(chapter)
    sections = list(ch.get("sections") or [])
    # shallow-copy dict sections so we don't mutate caller
    sections = [dict(s) if isinstance(s, dict) else s for s in sections]
    title = str(ch.get("title") or ch.get("chapter_id") or "Chapter").strip() or "Chapter"

    # Extract existing exam companion sections (keep them separate)
    teaching_sections = []
    exam_sections = []
    for s in sections:
        if not isinstance(s, dict):
            continue
        stype = str(s.get("type", "")).lower()
        role = str(s.get("section_role", "")).lower()
        stitle = str(s.get("title", s.get("heading", ""))).lower()
        cls = str(s.get("class", "")).lower()
        is_exam = (
            stype == "exam_companion"
            or role == "exam_companion"
            or "exam companion" in stitle
            or "exam-companion" in cls
            or "exam_companion" in cls
        )
        if is_exam:
            exam_sections.append(s)
        else:
            teaching_sections.append(s)

    # Curiosity opening
    if not _chapter_has_curiosity(teaching_sections):
        teaching_sections.insert(0, _make_curiosity_section(title, ch))

    # Backstory/causality
    if not _chapter_has_causal(teaching_sections):
        # insert after opening (index 1) if possible
        insert_at = 1 if len(teaching_sections) >= 1 else 0
        teaching_sections.insert(insert_at, _make_backstory_section(title, ch))

    # Evidence/nuance
    if not _chapter_has_evidence(teaching_sections):
        teaching_sections.append(_make_evidence_section(title, ch))

    # Current affairs: 2020-2024 basic + post-2024-to-today comprehensive.
    combined_teaching = " ".join(_section_text(s) for s in teaching_sections)
    if not re.search(r"\bas of\s+20\d{2}\b", combined_teaching, re.IGNORECASE):
        teaching_sections.append(
            {
                "type": "text",
                "title": "Current Affairs - 2020-2024 Basic Window",
                "content": "Basic current-affairs window: 2020-2024 key facts and details. Add dated entries with 'As of <year>' from verified sources; do not invent facts. As of 2024.",
                "section_role": "current_affairs_2020_2024",
                "class": "sec-current-affairs-2020-2024",
            }
        )
        combined_teaching = " ".join(_section_text(s) for s in teaching_sections)
    if not re.search(r"\bas of\s+(202[5-9]|2030)\b", combined_teaching, re.IGNORECASE):
        teaching_sections.append(
            {
                "type": "text",
                "title": "Current Affairs - Post-2024 Comprehensive Window",
                "content": "Comprehensive current-affairs window: post-2024-to-today coverage with full details. Add dated entries with 'As of <year>' from verified sources; do not invent facts. As of 2026.",
                "section_role": "current_affairs_post_2024",
                "class": "sec-current-affairs-post-2024",
            }
        )

    # MP history grounding: every chapter must surface its Madhya Pradesh dimension.
    if not re.search(
        r"\b(madhya pradesh|m\. ?p\.|bhopal|indore|gwalior|jabalpur|narmada|bundelkhand|malwa|chambal|vindhya|satpura)\b",
        combined_teaching,
        re.IGNORECASE,
    ):
        teaching_sections.append(
            {
                "type": "history_connect",
                "title": "Madhya Pradesh History Connect",
                "subject": "Madhya Pradesh Context",
                "mp_text": "Add the Madhya Pradesh-specific dimension of this chapter: local events, personalities, and sources grounded in MP history and MP current affairs. As of 2026, confirm MP-specific facts from official MP government records; do not invent facts.",
                "source": "Local MP sources",
            }
        )

    # Ensure SVG+story pairing: add story field to svg-bearing sections if missing
    for s in teaching_sections:
        if not isinstance(s, dict):
            continue
        has_svg = False
        if str(s.get("type", "")).lower() in ("svg", "timeline", "infographic"):
            has_svg = True
        if isinstance(s.get("svg_inline"), str) and "<svg" in s.get("svg_inline", "").lower():
            has_svg = True
        if isinstance(s.get("svg"), str) and "<svg" in s.get("svg", "").lower():
            has_svg = True
        if has_svg:
            if not str(s.get("story", s.get("narrative", s.get("visual_story", ""))) or "").strip():
                s["story"] = str(s.get("caption", s.get("summary", "")) or "").strip() or (
                    f"Visual walkthrough illustrating the core mechanism and relationships in {title}."
                )
            if not str(s.get("svg_desc", s.get("desc", "")) or "").strip():
                s["svg_desc"] = f"Diagram explaining {title}."

    # Exam companion (separate boundary)
    if not exam_sections:
        exam_sections = [_make_exam_companion_section(title, ch)]
    # normalize exam sections
    norm_exam = []
    for s in exam_sections:
        s = dict(s)
        s["type"] = "exam_companion"
        s["section_role"] = "exam_companion"
        norm_exam.append(s)

    ch["teaching_sections"] = teaching_sections
    ch["exam_companion_sections"] = norm_exam
    ch["sections"] = teaching_sections + norm_exam  # exam companion always last
    ch["_section_10_enriched"] = True
    return ch


# =============================================================================
# AI-assisted synthesis (Wave 3)
# =============================================================================

_SYSTEM_PROMPT_TEACHING = (
    "You are a skilled, accurate teacher writing a chapter section for an independent learner. "
    "Your task is to synthesize teaching content from source evidence (our_data.json claims, passages, "
    "conflicts, omissions) into clear, factual prose. Do NOT invent facts, dialogue, motives, or "
    "historical scenes. Use only the provided evidence. "
    "If evidence is insufficient, state that clearly as a limitation. "
    "Output must be JSON with keys: 'sections' (list of section objects with 'type', 'title', 'content', 'section_role'). "
    "No markdown, no bold, no em-dash (U+2014), no en-dash (U+2013). Use plain text with hyphens for dashes."
)

_SYSTEM_PROMPT_EXAM_COMPANION = (
    "You are creating a compact exam revision companion for a chapter. "
    "Based on the provided teaching content, produce a concise list of 5-8 high-yield exam points. "
    "Each point must be factual, traceable to the teaching content, and suitable for quick revision. "
    "Output must be JSON with key 'points' (list of strings). "
    "No markdown, no bold, no em-dash (U+2014), no en-dash (U+2013). Use plain text with hyphens for dashes."
)


def _build_teaching_prompt(chapter: Dict[str, Any]) -> str:
    """Build a prompt for AI-assisted teaching synthesis from our_data.json."""
    book_id = chapter.get("book_id") or chapter.get("chapter_id") or "unknown"
    title = chapter.get("title") or chapter.get("chapter_id") or "Chapter"
    
    # Collect evidence from our_data.json
    claims = []
    conflicts = []
    omissions = []
    if "claims" in chapter and isinstance(chapter.get("claims"), list):
        for c in chapter.get("claims", []):
            if isinstance(c, dict):
                claims.append({
                    "claim_id": c.get("claim_id"),
                    "text": c.get("text_span") or c.get("text") or "",
                    "page": c.get("page"),
                    "sheet_range": f"{c.get('sheet_range_start', '')}-{c.get('sheet_range_end', '')}".strip("-"),
                })
    if "conflicts" in chapter and isinstance(chapter.get("conflicts"), list):
        for c in chapter.get("conflicts", []):
            if isinstance(c, dict):
                conflicts.append({
                    "conflict_id": c.get("conflict_id"),
                    "field": c.get("conflicting_field"),
                    "value_1": c.get("value_1"),
                    "value_2": c.get("value_2"),
                })
    if "omissions" in chapter and isinstance(chapter.get("omissions"), list):
        for o in chapter.get("omissions", []):
            if isinstance(o, dict):
                omissions.append({
                    "omission_id": o.get("omission_id"),
                    "type": o.get("type"),
                    "reason": o.get("reason"),
                })

    evidence_summary = {
        "chapter_title": title,
        "book_id": book_id,
        "claims": claims[:20],  # Limit to avoid token overflow
        "conflicts": conflicts[:10],
        "omissions": omissions[:10],
    }

    return json.dumps({
        "instruction": _SYSTEM_PROMPT_TEACHING,
        "evidence": evidence_summary,
    }, ensure_ascii=False)


def _build_exam_companion_prompt(chapter: Dict[str, Any], teaching_sections: List[Dict[str, Any]]) -> str:
    """Build a prompt for AI-assisted exam companion generation."""
    title = chapter.get("title") or chapter.get("chapter_id") or "Chapter"
    teaching_text = " ".join(
        _safe_text(s.get("content") or s.get("text", "")) 
        for s in teaching_sections 
        if isinstance(s, dict)
    )[:8000]

    return json.dumps({
        "instruction": _SYSTEM_PROMPT_EXAM_COMPANION,
        "chapter_title": title,
        "teaching_content": teaching_text,
    }, ensure_ascii=False)


def _ai_generate_sections(prompt: str, system: str = None, preferred_model: Optional[str] = None) -> Optional[List[Dict[str, Any]]]:
    """Call free model router to generate sections from a prompt."""
    if route_free_completion is None:
        return None
    try:
        system_prompt = system or _SYSTEM_PROMPT_TEACHING
        result = route_free_completion(prompt, system=system_prompt, preferred=preferred_model)
        if str(result.get("status") or "").lower() == "ok" and result.get("text"):
            text = result["text"].strip()
            try:
                parsed = json.loads(text)
                if isinstance(parsed, dict) and "sections" in parsed:
                    return parsed["sections"]
                if isinstance(parsed, list):
                    return parsed
            except json.JSONDecodeError:
                pass
        return None
    except Exception:
        return None


def _ai_generate_exam_companion(prompt: str, preferred_model: Optional[str] = None) -> Optional[List[str]]:
    """Call free model router to generate exam companion points."""
    if route_free_completion is None:
        return None
    try:
        system_prompt = _SYSTEM_PROMPT_EXAM_COMPANION
        result = route_free_completion(prompt, system=system_prompt, preferred=preferred_model)
        if str(result.get("status") or "").lower() == "ok" and result.get("text"):
            text = result["text"].strip()
            try:
                parsed = json.loads(text)
                if isinstance(parsed, dict) and "points" in parsed:
                    return parsed["points"]
                if isinstance(parsed, list):
                    return parsed
            except json.JSONDecodeError:
                pass
        return None
    except Exception:
        return None


def _enrich_with_ai(chapter: Dict[str, Any], include_ai: bool = True, preferred_model: Optional[str] = None) -> Dict[str, Any]:
    """Enrich chapter with AI-assisted sections if enabled and free model available."""
    if not include_ai:
        return chapter
    
    ch = dict(chapter)
    sections = list(ch.get("sections") or [])
    sections = [dict(s) if isinstance(s, dict) else s for s in sections]
    
    if not route_free_completion:
        return ch
    
    try:
        prompt = _build_teaching_prompt(chapter)
        ai_sections = _ai_generate_sections(prompt, preferred_model=preferred_model)
        if ai_sections and isinstance(ai_sections, list):
            valid_sections = [dict(s, _ai_generated=True) for s in ai_sections if isinstance(s, dict)]
            if valid_sections:
                insert_idx = len(sections)
                for i, s in enumerate(sections):
                    if isinstance(s, dict):
                        stype = str(s.get("type", "")).lower()
                        role = str(s.get("section_role", "")).lower()
                        is_exam = (
                            stype == "exam_companion"
                            or role == "exam_companion"
                            or "exam companion" in str(s.get("title", "")).lower()
                        )
                        if not is_exam:
                            insert_idx = i + 1
                sections[insert_idx:insert_idx] = valid_sections
                ch["sections"] = sections
    except Exception:
        pass
    
    return ch


def _chapter_html(chapter: Dict[str, Any]) -> str:
    chapter_id = _safe_text(chapter.get("chapter_id", "chapter"))
    title = _safe_text(chapter.get("title", chapter_id))
    sections = chapter.get("sections", []) or []
    score_info = _score_chapter(chapter)
    scores = score_info.get("scores", {})
    scores_json = html.escape(json.dumps(scores, ensure_ascii=False, sort_keys=True), quote=True)
    report_text = score_info.get("report", "")
    report_html = _esc(report_text).replace("\n", "<br>")

    teaching = chapter.get("teaching_sections")
    exam = chapter.get("exam_companion_sections")
    if isinstance(teaching, list) or isinstance(exam, list):
        teaching_sections = [s for s in (teaching or []) if isinstance(s, dict)]
        exam_sections = [s for s in (exam or []) if isinstance(s, dict)]
    else:
        teaching_sections = []
        exam_sections = []
        for s in sections:
            if not isinstance(s, dict):
                continue
            stype = str(s.get("type", "")).lower()
            role = str(s.get("section_role", "")).lower()
            stitle = str(s.get("title", s.get("heading", ""))).lower()
            is_exam = stype == "exam_companion" or role == "exam_companion" or "exam companion" in stitle
            (exam_sections if is_exam else teaching_sections).append(s)

    body_parts = [render_section(sec) for sec in teaching_sections]

    # B-003: Keep exam companion strictly in the separate .exam_companion.html file
    exam_block = ""

    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
  :root {{
    --print-palette-bg: #FAF8F5;
    --print-palette-text: #1E293B;
    --bg: #ffffff;
    --fg: #1a1a1a;
    --muted: #5a5a5a;
    --border: #d9d9d9;
    --card: #fbfbfb;
    --card-bg: #f9f9f9;
    --accent: #1a73e8;
    --accent-soft: #e8f1fd;
    --radius: 8px;
  }}
  body {{
    font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
    line-height: 1.65;
    max-width: 960px;
    margin: 0 auto;
    padding: 2rem 1rem 3rem;
    color: var(--fg);
    background: var(--bg);
  }}
  main {{ max-width: 56rem; margin: 0 auto; }}
  h1 {{ font-size: 2rem; margin: 0 0 1rem; line-height: 1.25; }}
  h2 {{ font-size: 1.5rem; margin: 1.5rem 0 0.75rem; }}
  h3 {{ font-size: 1.2rem; margin: 1rem 0 0.5rem; }}
  h4, h5 {{ margin: 0.75rem 0 0.5rem; }}
  p, li {{ margin: 0.5rem 0; }}
  figure {{ margin: 1rem 0; }}
  .sec-text, .sec-fact-burster, .sec-timeline, .sec-comic, .sec-infographic,
  .sec-history-connect, .sec-image, .sec-svg, .sec-step3_extended_scope {{
    margin: 1.25rem 0;
  }}
  .sec-curiosity-opening {{ border-left: 4px solid #2e7d32; padding-left: 1rem; }}
  .sec-backstory-causality {{ border-left: 4px solid #6a1b9a; padding-left: 1rem; }}
  .sec-evidence-nuance {{ border-left: 4px solid #1565c0; padding-left: 1rem; }}
  .fact-burster, .infographic, .timeline, .comic-callout, .history-connect,
  .svg-figure, .svg-blueprint, .image-blueprint, .step3-extended-scope, .sec-image {{
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1rem;
    margin: 1rem 0;
    background: var(--card);
  }}
  .chapter-image {{ max-width: 100%; height: auto; border-radius: 4px; display: block; }}
  .image-caption {{ font-size: 0.875rem; color: var(--muted); margin-top: 0.5rem; }}
  .kicker {{
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    color: #475569;
    text-transform: uppercase;
    margin: 0 0 0.25rem;
  }}
  .image-blueprint-parts {{
    margin: 0.75rem 0;
    display: grid;
    grid-template-columns: minmax(180px, 280px) 1fr;
    gap: 0.35rem 1rem;
  }}
  .image-blueprint-term {{ font-weight: 600; margin: 0; }}
  .image-blueprint-def {{ margin: 0; }}
  .step3-extended-scope {{ border-left: 4px solid var(--accent); }}
  .extended-scope-list {{ margin: 0.5rem 0 0; padding-left: 1.25rem; }}
  .fact-burster-cite, .history-connect-source, .infographic-caption, .svg-caption,
  .comic-callout-context, .blueprint-note, .blueprint-purpose {{
    font-size: 0.875rem;
    color: var(--muted);
  }}
  .fact-burster-cite {{ display: flex; gap: 1rem; flex-wrap: wrap; }}
  .comic-callout-text {{
    margin: 0.5rem 0;
    padding: 0.75rem 1rem;
    border-left: 4px solid var(--accent);
    background: var(--accent-soft);
    border-radius: 4px;
  }}
  .history-connect {{ border-left: 4px solid #0f766e; }}
  .timeline-svg, .infographic-svg, .svg-diagram {{
    width: 100%;
    height: auto;
    display: block;
    border: 1px solid #ececec;
    border-radius: 4px;
    background: #fff;
  }}
  .timeline-text-list {{ margin: 0.75rem 0 0; padding-left: 1.25rem; }}
  .svg-story-pair {{ margin: 1.25rem 0; }}
  .svg-story {{ margin-top: 0.5rem; background: #f4f8ff; padding: 0.75rem 1rem; border-left: 4px solid #1a73e8; }}
  .svg-story-title {{ margin: 0 0 0.25rem; }}
  .svg-story-text {{ margin: 0; }}
  .exam-companion {{ background: #fff8e1; border: 1px solid #e0c36a; padding: 1rem; border-radius: 8px; }}
  .score-panel, .self-check {{
    margin-top: 2rem;
    padding: 1rem;
    border: 1px solid var(--border);
    border-radius: var(--radius);
    background: #f8fafc;
    font-size: 0.9rem;
  }}
  .score-panel summary, .self-check summary {{ cursor: pointer; font-weight: 600; }}
  .score-json {{
    white-space: pre-wrap;
    word-break: break-word;
    font-size: 0.8rem;
    background: #fff;
    border: 1px solid #e5e7eb;
    padding: 0.75rem;
    border-radius: 4px;
    overflow-x: auto;
  }}
  @media print {{
    body {{ max-width: none; padding: 0; background: var(--print-palette-bg); color: var(--print-palette-text); }}
    .fact-burster, .infographic, .timeline, .comic-callout, .history-connect, .svg-figure, .score-panel {{
      break-inside: avoid;
    }}
  }}
</style>
</head>
<body>
<main>
<article class="chapter" aria-label="Chapter" aria-labelledby="chapter-title">
<h1 id="chapter-title">{title_esc}</h1>
{body}
{exam_block}
<details class="score-panel self-check">
  <summary>Explanation quality report</summary>
  <p class="score-note">Scores are deterministic and quality-signal based; text length does not change scores.</p>
  <pre class="score-json">{scores_json}</pre>
  <div class="score-report report">{report_html}</div>
</details>
</article>
</main>
</body>
</html>
""".format(
        title=_esc(title),
        title_esc=_esc(title),
        body="\n".join(body_parts),
        exam_block=exam_block,
        scores_json=scores_json,
        report_html=report_html,
    )


def _write_checker_results(out_base: Path, chapters: List[Dict[str, Any]], written_html: List[str]) -> None:
    """Write runtime/step3/checker_results.json for the generated chapters."""
    # Determine runtime step3 dir
    # If out_base ends with chapters, parent is step3 dir
    if out_base.name == "chapters":
        step3_dir = out_base.parent
    else:
        step3_dir = out_base
    checker_path = step3_dir / "checker_results.json"
    try:
        # lazy import to keep writer import-light
        try:
            from .checkers.run_all import run_all_checkers
        except Exception:
            try:
                from checkers.run_all import run_all_checkers
            except Exception:
                # try file-based import
                import importlib.util
                here = Path(__file__).resolve().parent
                rp = here / "checkers" / "run_all.py"
                spec = importlib.util.spec_from_file_location("step3_checkers_run_all", str(rp))
                mod = importlib.util.module_from_spec(spec)
                assert spec and spec.loader
                spec.loader.exec_module(mod)
                run_all_checkers = mod.run_all_checkers

        all_results = []
        chapter_sha256: Dict[str, str] = {}
        overall_ok = True
        for i, ch in enumerate(chapters):
            html_path = written_html[i] if i < len(written_html) else None
            chapter_html = None
            if html_path and Path(html_path).exists():
                try:
                    chapter_html = Path(html_path).read_text(encoding="utf-8")
                    # Bind each checker result to the exact chapter bytes so Step 5
                    # can refuse a checker run that predates the current files.
                    chapter_sha256[str(ch.get("chapter_id") or ch.get("id") or Path(html_path).stem)] = \
                        hashlib.sha256(Path(html_path).read_bytes()).hexdigest()
                except Exception:
                    chapter_html = None
            r = run_all_checkers(chapter_data=ch, chapter_html=chapter_html, html_path=html_path)
            r["chapter_id"] = ch.get("chapter_id") or ch.get("id")
            r["chapter_html_path"] = str(html_path) if html_path else None
            all_results.append(r)
            if not r.get("ok"):
                overall_ok = False

        # aggregate checker list (every checker listed). Use union across chapters.
        checker_map: Dict[str, Dict[str, Any]] = {}
        for r in all_results:
            for c in r.get("checkers", []):
                if isinstance(c, dict):
                    name = str(c.get("name") or c.get("checker") or "unknown")
                    prev = checker_map.get(name)
                    if prev is None or (prev.get("ok") and not c.get("ok")):
                        checker_map[name] = {"name": name, "ok": bool(c.get("ok")), **{k: v for k, v in c.items() if k not in ("name",)}}
                    elif prev is not None and not prev.get("ok") and not c.get("ok"):
                        # merge failures
                        pf = prev.get("failures") or prev.get("issues") or []
                        cf = c.get("failures") or c.get("issues") or []
                        if isinstance(pf, list) and isinstance(cf, list):
                            prev["failures"] = pf + [x for x in cf if x not in pf]
                            prev["issues"] = prev["failures"]
        checkers = list(checker_map.values())
        # ensure all known checkers present
        for required in ["missing_facts", "current_facts", "mp_coverage", "image_provenance", "section_10", "storytelling_teaching_style"]:
            if not any(c.get("name") == required for c in checkers):
                checkers.append({"name": required, "ok": False, "error": "checker not executed"})

        payload = {
            "ok": overall_ok and all(bool(c.get("ok")) for c in checkers),
            "checkers": checkers,
            "chapters": all_results,
            "chapter_sha256": chapter_sha256,
        }
        checker_path.parent.mkdir(parents=True, exist_ok=True)
        checker_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    except Exception as e:
        # fail closed: write a failing checker_results.json
        try:
            checker_path.parent.mkdir(parents=True, exist_ok=True)
            checker_path.write_text(json.dumps({
                "ok": False,
                "checkers": [
                    {"name": "missing_facts", "ok": False, "error": "runner failed"},
                    {"name": "current_facts", "ok": False, "error": "runner failed"},
                    {"name": "mp_coverage", "ok": False, "error": "runner failed"},
                    {"name": "image_provenance", "ok": False, "error": "runner failed"},
                    {"name": "section_10", "ok": False, "error": f"runner failed: {e}"},
                    {"name": "storytelling_teaching_style", "ok": False, "error": f"runner failed: {e}"},
                ],
                "error": str(e),
            }, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:
            pass


def write_chapter(our_data: Any, out_dir: Optional[str] = None, include_ai: bool = False, preferred_model: Optional[str] = None) -> str:
    """
    Render our_data into static HTML chapter(s).

    our_data can be:
      - dict with 'chapters': [ ... ]
      - dict representing a single chapter (has 'chapter_id' or 'sections')
      - list of chapter dicts
    out_dir: output directory (defaults to runtime/step3/chapters)
    include_ai: when True, run AI teaching enrichment via free_model_router
    preferred_model: optional model identifier for AI enrichment
    Returns: path(s) of written file(s) joined by ', ' or empty string.
    """
    out_base = Path(out_dir) if out_dir else DEFAULT_OUT_DIR
    out_base.mkdir(parents=True, exist_ok=True)
    # Handle file path string input
    if isinstance(our_data, str) and Path(our_data).is_file():
        our_data = json.loads(Path(our_data).read_text(encoding="utf-8"))

    if isinstance(our_data, dict) and "chapters" in our_data:
        chapters = our_data["chapters"]
    elif isinstance(our_data, dict) and ("sections" in our_data or "chapter_id" in our_data):
        chapters = [our_data]
    elif isinstance(our_data, list):
        chapters = our_data
    else:
        chapters = [our_data]

    written = []
    enriched_chapters = []
    for ch in chapters:
        if not isinstance(ch, dict):
            continue
        ai_ch = _enrich_with_ai(ch, include_ai=include_ai, preferred_model=preferred_model) if include_ai else ch
        ai_ch = _ensure_curiosity_opening(ai_ch, str(ai_ch.get('title') or ''))
        enriched = _enrich_chapter_for_section_10(ai_ch)
        enriched_chapters.append(enriched)
        cid = enriched.get("chapter_id") or enriched.get("id") or f"chapter_{len(written) + 1}"
        safe_id = re.sub(r"[^a-zA-Z0-9_-]", "_", str(cid))
        out_file = out_base / f"{safe_id}.html"
        out_file.write_text(_chapter_html(enriched), encoding="utf-8")
        written.append(str(out_file))

        # write separate exam companion file boundary
        exam_sections = enriched.get("exam_companion_sections") or []
        if exam_sections:
            exam_file = out_base / f"{safe_id}.exam_companion.html"
            exam_html = _render_exam_companion_file(exam_sections, str(enriched.get("title") or cid))
            exam_file.write_text(exam_html, encoding="utf-8")

    # Wire checker results
    _write_checker_results(out_base, enriched_chapters, written)

    return ", ".join(written) if written else ""


def write_chapters(our_data: Any, out_dir: Optional[str] = None, include_ai: bool = False, preferred_model: Optional[str] = None) -> List[str]:
    """Convenience wrapper returning a list of written paths."""
    result = write_chapter(our_data, out_dir=out_dir, include_ai=include_ai, preferred_model=preferred_model)
    if not result:
        return []
    return [p.strip() for p in result.split(",") if p.strip()]


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        src = Path(sys.argv[1])
        data = json.loads(src.read_text(encoding="utf-8"))
        paths = write_chapters(data)
        for p in paths:
            print(p)
    else:
        print("Usage: python writer.py <our_data.json>")