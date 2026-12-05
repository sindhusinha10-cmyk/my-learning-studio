"""
step4/visual_options.py: per-topic visual candidates and Owner selection
decisions for Step 4 multi-option SVG / image approval.

Each topic can carry several visual candidates (for example 3 SVG/image
options per topic). The Owner picks one, keeps all, or comments to revise.
Decisions are persisted to runtime/step4/visual_decisions.json.

Deterministic, stdlib-only.
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
STEP4_DIR = PROJECT / "runtime" / "step4"
CANDIDATES_PATH = STEP4_DIR / "visual_candidates.json"
DECISIONS_PATH = STEP4_DIR / "visual_decisions.json"

_TOPIC_SLUG_RE = re.compile(r"[^A-Za-z0-9._-]+")


def _now() -> str:
    return datetime.now(tz=timezone.utc).isoformat().replace("+00:00", "Z")


def _safe_topic(topic_id: str) -> str:
    return _TOPIC_SLUG_RE.sub("_", str(topic_id)).strip("._") or "topic"


def _ensure_default_svg(path: Path, title: str, subtitle: str) -> None:
    """Materialize a minimal valid SVG diagram on disk if missing."""
    if path.is_file():
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    import html as _html
    t = _html.escape(title[:60])
    s = _html.escape(subtitle[:90])
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 200" role="img" '
        f'aria-label="{t}">'
        '<rect x="4" y="4" width="632" height="192" rx="10" fill="#f8fafc" stroke="#334155" stroke-width="2"/>'
        '<rect x="28" y="34" width="170" height="60" rx="6" fill="#e2e8f0" stroke="#475569"/>'
        '<rect x="235" y="34" width="170" height="60" rx="6" fill="#e2e8f0" stroke="#475569"/>'
        '<rect x="442" y="34" width="170" height="60" rx="6" fill="#e2e8f0" stroke="#475569"/>'
        '<line x1="198" y1="64" x2="235" y2="64" stroke="#334155" stroke-width="2"/>'
        '<line x1="405" y1="64" x2="442" y2="64" stroke="#334155" stroke-width="2"/>'
        f'<text x="320" y="135" text-anchor="middle" font-family="sans-serif" font-size="16" font-weight="bold" fill="#0f172a">{t}</text>'
        f'<text x="320" y="162" text-anchor="middle" font-family="sans-serif" font-size="12" fill="#475569">{s}</text>'
        '</svg>\n'
    )
    path.write_text(svg, encoding="utf-8")


def _default_options(topic_id: str) -> List[Dict[str, Any]]:
    """Built-in candidate options when no visual_candidates.json exists."""
    slug = _safe_topic(topic_id)
    opt_a_rel = f"runtime/step4/visuals/{slug}-a.svg"
    opt_b_rel = f"runtime/step4/visuals/{slug}-b.svg"
    opt_c_rel = f"runtime/step4/visuals/{slug}-c.svg"
    _ensure_default_svg(PROJECT / opt_a_rel, f"{topic_id}: Diagram", "Structural diagram showing main components and relationships.")
    _ensure_default_svg(PROJECT / opt_b_rel, f"{topic_id}: Context Map", "Grounded historical and regional context diagram.")
    _ensure_default_svg(PROJECT / opt_c_rel, f"{topic_id}: Timeline", "Chronological timeline and key statistics for revision.")
    return [
        {
            "id": f"{slug}-opt-1",
            "topic_id": topic_id,
            "kind": "svg",
            "title": "Diagram Option A",
            "src": opt_a_rel,
            "caption": "Structural diagram showing the main components and their relationships.",
            "text_twin": "Accessible text equivalent: Structural diagram showing main components and relationships.",
            "note": "Clean inline SVG with accessible text twin.",
        },
        {
            "id": f"{slug}-opt-2",
            "topic_id": topic_id,
            "kind": "svg",
            "title": "Context Diagram Option B",
            "src": opt_b_rel,
            "caption": "Period-appropriate diagram grounded in MP/local visual history.",
            "text_twin": "Accessible text equivalent: Period-appropriate diagram grounded in MP/local visual history.",
            "note": "Grounded diagram with explanatory alt text.",
        },
        {
            "id": f"{slug}-opt-3",
            "topic_id": topic_id,
            "kind": "infographic",
            "title": "Infographic Option C",
            "src": opt_c_rel,
            "caption": "Data-rich infographic with timeline and statistics for quick revision.",
            "text_twin": "Accessible text equivalent: Chronological timeline and key statistics for revision.",
            "note": "Best for exam-companion recall; keeps text minimal inside the visual.",
        },
    ]


def load_candidates() -> Dict[str, List[Dict[str, Any]]]:
    """Load the full topic -> candidate-options map from visual_candidates.json."""
    if not CANDIDATES_PATH.is_file() or CANDIDATES_PATH.is_symlink():
        return {}
    try:
        data = json.loads(CANDIDATES_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    if not isinstance(data, dict):
        return {}
    cleaned: Dict[str, List[Dict[str, Any]]] = {}
    for topic, options in data.items():
        if isinstance(options, list):
            cleaned[str(topic)] = [o for o in options if isinstance(o, dict)]
    return cleaned


def get_visual_candidates(topic_id: str) -> List[Dict[str, Any]]:
    """Return the candidate options for one topic (built-in defaults if none recorded)."""
    candidates = load_candidates()
    options = candidates.get(topic_id)
    if isinstance(options, list) and options:
        return options
    return _default_options(topic_id)


def get_all_candidates() -> Dict[str, List[Dict[str, Any]]]:
    """Return candidates for every recorded topic, with defaults for known chapters."""
    candidates = load_candidates()
    chapters_dir = PROJECT / "runtime" / "step3" / "chapters"
    topics: Dict[str, List[Dict[str, Any]]] = dict(candidates)
    if chapters_dir.is_dir():
        for path in sorted(chapters_dir.glob("*.html")):
            if path.is_file() and not path.is_symlink() and not path.name.endswith(".exam_companion.html"):
                topic = path.stem
                if topic not in topics:
                    topics[topic] = get_visual_candidates(topic)
    return topics


def load_decisions() -> Dict[str, Dict[str, Any]]:
    """Load all persisted visual decisions."""
    if not DECISIONS_PATH.is_file() or DECISIONS_PATH.is_symlink():
        return {}
    try:
        data = json.loads(DECISIONS_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def get_decision(topic_id: str) -> Optional[Dict[str, Any]]:
    """Return the persisted decision for one topic, or None."""
    return load_decisions().get(topic_id)


def select_visual_options(
    topic_id: str,
    selected_ids: List[str],
    comment: str,
    mode: str = "pick",
) -> Dict[str, Any]:
    """
    Record the Owner's visual decision for a topic.

    mode:
      - "pick":  selected_ids must be a non-empty subset of candidates (pick one or more).
      - "keep":  keep all candidates for the topic.
      - "revise": comment required; candidates are sent back for revision.

    Persisted to runtime/step4/visual_decisions.json.
    """
    topic_id = str(topic_id)
    options = get_visual_candidates(topic_id)
    option_ids = {str(o.get("id")) for o in options}
    selected_ids = [str(s) for s in (selected_ids or [])]
    comment = str(comment or "").strip()
    mode = str(mode or "pick")

    if mode == "pick":
        if not selected_ids:
            raise ValueError("selected_ids must be non-empty when mode is 'pick'")
        unknown = [s for s in selected_ids if s not in option_ids]
        if unknown:
            raise ValueError(f"Unknown visual option id(s): {', '.join(unknown)}")
        selected_options = [o for o in options if str(o.get("id")) in selected_ids]
    elif mode == "keep":
        selected_ids = list(option_ids)
        selected_options = list(options)
    elif mode == "revise":
        if not comment:
            raise ValueError("comment is required when mode is 'revise'")
        selected_options = []
    else:
        raise ValueError("mode must be one of: pick, keep, revise")

    decision = {
        "topic_id": topic_id,
        "mode": mode,
        "selected_ids": selected_ids,
        "selected_options": selected_options,
        "comment": comment,
        "candidate_count": len(options),
        "decided_at": _now(),
    }

    decisions = load_decisions()
    decisions[topic_id] = decision
    STEP4_DIR.mkdir(parents=True, exist_ok=True)
    tmp = DECISIONS_PATH.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(decisions, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(DECISIONS_PATH)
    return decision
