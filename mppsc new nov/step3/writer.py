"""
Step 3 writer: render our_data (dict/list or JSON file) into static HTML chapters
using templates and integrating step3.explanation_scorer.
Outputs to runtime/step3/chapters/{chapter_id}.html
"""

from __future__ import annotations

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


TEMPLATE_DIR = Path(__file__).parent / "templates"
DEFAULT_OUT_DIR = Path(__file__).resolve().parents[1] / "runtime" / "step3" / "chapters"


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


def _render_fact_burster(item: Dict[str, Any]) -> str:
    tmpl = _load_template("fact_burster.html")
    mapping = {
        "title": _safe_text(item.get("title", "Fact")),
        "content": _safe_text(item.get("content", "")),
        "source": _safe_text(item.get("source", "Unknown")),
        "date": _safe_text(item.get("date", "")),
    }
    if tmpl:
        return _strip_template_styles(_simple_replace(tmpl, mapping))
    return (
        '<section class="fact-burster" role="region" aria-label="Fact">'
        '<h3 class="fact-burster-title">{}</h3>'
        '<p class="fact-burster-text">{}</p>'
        '<footer class="fact-burster-cite"><span class="fact-burster-source">Source: {}</span>'
        ' <span class="fact-burster-date">{}</span></footer>'
        '</section>'
    ).format(_esc(mapping["title"]), _esc(mapping["content"]), _esc(mapping["source"]), _esc(mapping["date"]))


def _render_timeline(item: Dict[str, Any]) -> str:
    events = item.get("events", []) or []
    title = _safe_text(item.get("title", "Timeline"))
    aria_label = _safe_text(item.get("aria_label", title))
    tmpl = _load_template("timeline.html")
    if tmpl:
        base = _strip_template_styles(_simple_replace(tmpl, {"title": title, "aria_label": aria_label}))
        # Replace placeholder SVG content with generated events
        svg_events = _render_timeline_svg_events(events)
        # Replace the inner content of the svg element
        base = re.sub(
            r'(<svg[^>]*>)([\s\S]*?)(</svg>)',
            lambda m: m.group(1) + svg_events + m.group(3),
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
            # Replace svg body with provided content
            base = re.sub(
                r'(<svg[^>]*>)([\s\S]*?)(</svg>)',
                lambda m: m.group(1) + str(svg_content) + m.group(3),
                base,
                count=1,
                flags=re.IGNORECASE,
            )
        return base
    inner = str(svg_content) if svg_content else '<text x="20" y="60" font-size="14" fill="#333">No infographic content provided.</text>'
    return (
        '<figure class="infographic" role="group" aria-label="{}">'
        '<h3 class="infographic-title">{}</h3>'
        '<svg class="infographic-svg" viewBox="0 0 800 400" role="img" aria-label="{}">'
        '<title>{}</title><desc>Static infographic with text equivalent in caption.</desc>{}</svg>'
        '<figcaption class="infographic-caption">{}</figcaption></figure>'
    ).format(_esc(aria_label), _esc(title), _esc(aria_label), _esc(title), inner, _esc(caption))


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


def _render_text(item: Dict[str, Any]) -> str:
    text = _safe_text(item.get("content", item.get("text", "")))
    tag = item.get("tag", "p")
    if tag not in ("p", "h2", "h3", "h4", "blockquote", "div"):
        tag = "p"
    css_class = _esc(item.get("class", "chapter-text"))
    return '<{0} class="{1}">{2}</{0}>'.format(tag, css_class, _esc(text))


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


def render_section(item: Dict[str, Any]) -> str:
    t = item.get("type", "text")
    if t == "fact_burster":
        return _render_fact_burster(item)
    if t == "timeline":
        return _render_timeline(item)
    if t == "comic_callout":
        return _render_comic_callout(item)
    if t == "infographic":
        return _render_infographic(item)
    if t == "history_connect":
        return _render_history_connect(item)
    if t == "svg":
        return _render_svg(item)
    return _render_text(item)


def _collect_text(chapter: Dict[str, Any]) -> str:
    parts: List[str] = []
    for k in ("title", "summary", "content"):
        v = chapter.get(k)
        if isinstance(v, str):
            parts.append(v)
    for sec in chapter.get("sections", []) or []:
        if isinstance(sec, dict):
            for k in ("title", "content", "text", "caption", "context", "mp_text", "speaker"):
                v = sec.get(k)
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


def _chapter_html(chapter: Dict[str, Any]) -> str:
    chapter_id = _safe_text(chapter.get("chapter_id", "chapter"))
    title = _safe_text(chapter.get("title", chapter_id))
    sections = chapter.get("sections", []) or []
    score_info = _score_chapter(chapter)
    scores = score_info["scores"]
    report = score_info["report"]

    body_parts: List[str] = []
    for sec in sections:
        if isinstance(sec, dict):
            body_parts.append(render_section(sec))

    scores_json = html.escape(json.dumps(scores, ensure_ascii=False, sort_keys=True), quote=True)
    report_html = html.escape(report, quote=True).replace("\n", "<br>")

    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
  :root {{
    --bg: #ffffff;
    --fg: #1a1a1a;
    --muted: #5a5a5a;
    --border: #d9d9d9;
    --card: #fbfbfb;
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
  h1 {{ font-size: 2rem; margin: 0 0 1rem; line-height: 1.25; }}
  h2 {{ font-size: 1.5rem; margin: 1.5rem 0 0.75rem; }}
  h3 {{ font-size: 1.2rem; margin: 1rem 0 0.5rem; }}
  h4, h5 {{ margin: 0.75rem 0 0.5rem; }}
  p, li {{ margin: 0.5rem 0; }}
  figure {{ margin: 1rem 0; }}
  .fact-burster, .infographic, .timeline, .comic-callout, .history-connect, .svg-figure {{
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1rem;
    margin: 1rem 0;
    background: var(--card);
  }}
  .fact-burster-cite, .history-connect-source, .infographic-caption, .svg-caption, .comic-callout-context {{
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
  .score-panel {{
    margin-top: 2rem;
    padding: 1rem;
    border: 1px solid var(--border);
    border-radius: var(--radius);
    background: #f8fafc;
    font-size: 0.9rem;
  }}
  .score-panel summary {{ cursor: pointer; font-weight: 600; }}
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
    body {{ max-width: none; padding: 0; }}
    .fact-burster, .infographic, .timeline, .comic-callout, .history-connect, .svg-figure, .score-panel {{
      break-inside: avoid;
    }}
  }}
</style>
</head>
<body>
<main>
<article aria-labelledby="chapter-title">
<h1 id="chapter-title">{title_esc}</h1>
{body}
<details class="score-panel">
  <summary>Explanation quality report</summary>
  <p class="score-note">Scores are deterministic and quality-signal based; text length does not change scores.</p>
  <pre class="score-json">{scores_json}</pre>
  <div class="score-report">{report_html}</div>
</details>
</article>
</main>
</body>
</html>
""".format(
        title=_esc(title),
        title_esc=_esc(title),
        body="\n".join(body_parts),
        scores_json=scores_json,
        report_html=report_html,
    )


def write_chapter(our_data: Any, out_dir: Optional[str] = None) -> str:
    """
    Render our_data into static HTML chapter(s).

    our_data can be:
      - dict with 'chapters': [ ... ]
      - dict representing a single chapter (has 'chapter_id' or 'sections')
      - list of chapter dicts
      - str path to a JSON file

    Returns comma-separated string of written file paths, or empty string.
    """
    if isinstance(our_data, (str, os.PathLike)):
        p = Path(our_data)
        data = json.loads(p.read_text(encoding="utf-8"))
    else:
        data = our_data

    if isinstance(data, dict) and "chapters" in data and isinstance(data["chapters"], list):
        chapters = data["chapters"]
    elif isinstance(data, dict) and ("chapter_id" in data or "sections" in data or "title" in data):
        chapters = [data]
    elif isinstance(data, list):
        chapters = data
    else:
        chapters = []

    out_base = Path(out_dir) if out_dir else DEFAULT_OUT_DIR
    out_base.mkdir(parents=True, exist_ok=True)

    written: List[str] = []
    for ch in chapters:
        if not isinstance(ch, dict):
            continue
        chapter_id = _safe_text(ch.get("chapter_id") or f"chapter_{len(written) + 1}")
        # sanitize filename
        safe_id = re.sub(r"[^A-Za-z0-9._-]+", "_", chapter_id).strip("_") or f"chapter_{len(written) + 1}"
        out_file = out_base / f"{safe_id}.html"
        out_file.write_text(_chapter_html(ch), encoding="utf-8")
        written.append(str(out_file))

    return ", ".join(written) if written else ""


def write_chapters(our_data: Any, out_dir: Optional[str] = None) -> List[str]:
    """Convenience wrapper returning a list of written paths."""
    result = write_chapter(our_data, out_dir=out_dir)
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
