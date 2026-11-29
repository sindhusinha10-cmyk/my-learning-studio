"""Explanation quality scorer.

Pure Python standard library only. Deterministic. Zero word-count/length bias:
every dimension is scored from presence/absence of quality signals with fixed
small thresholds, so repeating or truncating text cannot change a score.

Dimensions (each 0.0 - 1.0):
- conceptual clarity
- causal depth
- learner-question coverage
- SVG accuracy/legibility
- image relevance/captioning
- teaching-style adherence
"""

import os
import re
from typing import Any, Dict, Optional

__all__ = [
    "score_explanation",
    "score_svg_accuracy",
    "score_image_captioning",
    "score_teaching_style",
    "generate_report",
]

# Fixed signal thresholds. Small constants keep scores length-independent.
_CLEAR_SIGNALS = (
    "means",
    "refers to",
    "defined as",
    "is a",
    "are",
    "definition",
    "in other words",
    "that is",
    "namely",
    "for example",
    "e.g.",
    "such as",
    "for instance",
    "specifically",
)

_CAUSE_SIGNALS = (
    "because",
    "since",
    "as a result",
    "therefore",
    "thus",
    "hence",
    "leads to",
    "led to",
    "results in",
    "resulted in",
    "causes",
    "caused by",
    "due to",
    "owing to",
    "mechanism",
    "process",
    "step by step",
    "how it works",
)

_QUESTION_SIGNALS = (
    "what",
    "why",
    "how",
    "when",
    "where",
    "who",
    "question",
    "ask",
    "wonder",
    "doubt",
    "confus",
    "misconception",
    "learner",
    "student",
)

_TEACHING_SIGNALS = (
    "why",
    "how",
    "before",
    "earlier",
    "background",
    "context",
    "previously",
    "turning",
    "mechanism",
    "process",
    "step",
    "unfolded",
    "consequence",
    "resulted",
    "led to",
    "after",
    "later",
    "following",
    "impact",
    "misconception",
    "myth",
    "however",
    "although",
    "actually",
    "debunk",
    "uncertain",
    "map",
    "timeline",
    "table",
    "diagram",
    "figure",
    "chart",
)

_GUIDE_LEXICON = (
    "hook",
    "question",
    "tension",
    "narrative",
    "story",
    "context",
    "backstory",
    "mechanism",
    "turning point",
    "consequence",
    "ripples",
    "present",
    "myth",
    "misconception",
    "nuance",
    "uncertainty",
    "qualification",
    "map",
    "timeline",
    "table",
    "visual",
    "anchor",
    "exam",
    "mcq",
    "practice",
    "learner",
)

_GENERIC_CAPTIONS = (
    "image",
    "photo",
    "picture",
    "figure",
    "fig.",
    "fig",
    "diagram",
    "chart",
    "map",
    "illustration",
)

_DESCRIPTIVE_WORDS = (
    "shows",
    "depicts",
    "illustrates",
    "displays",
    "presents",
    "contains",
    "includes",
    "highlights",
    "outlines",
    "summarizes",
)

_SVG_SHAPES = (
    "<rect",
    "<circle",
    "<line",
    "<polyline",
    "<polygon",
    "<path",
    "<text",
)


def _has_phrase(text: str, phrase: str) -> bool:
    """Deterministic whole-phrase match, case-insensitive."""
    return re.search(r"\b" + re.escape(phrase.lower()) + r"\b", text) is not None


def _signals_found(text: str, signals: tuple) -> int:
    return sum(1 for sig in signals if _has_phrase(text, sig))


def _bounded_score(found: int, threshold: int) -> float:
    """Map signal count to 0.0-1.0, capped at threshold. Length-independent."""
    if threshold <= 0:
        return 0.0
    return max(0.0, min(1.0, found / float(threshold)))


def _sentences(text: str) -> list:
    parts = re.split(r"[.!?]+(?:\s+|$)", text)
    return [p.strip() for p in parts if p.strip()]


def _words(text: str) -> list:
    return re.findall(r"[A-Za-z0-9]+", text.lower())


def score_conceptual_clarity(text: str) -> float:
    """Score how clearly the explanation defines and illustrates concepts."""
    if not text or not text.strip():
        return 0.0
    lower = text.lower()
    found = _signals_found(lower, _CLEAR_SIGNALS)
    # Structure signal: more than one sentence helps explain, but capped.
    if len(_sentences(text)) >= 2:
        found += 1
    return _bounded_score(found, 3)


def score_causal_depth(text: str) -> float:
    """Score whether the explanation covers causes and mechanisms."""
    if not text or not text.strip():
        return 0.0
    lower = text.lower()
    found = _signals_found(lower, _CAUSE_SIGNALS)
    return _bounded_score(found, 3)


def score_learner_question_coverage(text: str) -> float:
    """Score whether the explanation addresses likely learner questions."""
    if not text or not text.strip():
        return 0.0
    lower = text.lower()
    found = _signals_found(lower, _QUESTION_SIGNALS)
    if "?" in text:
        found += 1
    return _bounded_score(found, 3)


def score_svg_accuracy(svg_content: str) -> float:
    """Score SVG accuracy and legibility (0.0 - 1.0).

    Based on structural signals only: root svg element, closing tag,
    viewBox for scaling, at least one graphic/text element, and a
    title or desc for accessibility. Markup repetition does not raise
    the score because each signal is presence-based.
    """
    if not svg_content or not svg_content.strip():
        return 0.0
    text = svg_content.lower()
    found = 0
    if "<svg" in text:
        found += 1
    if "</svg>" in text:
        found += 1
    if "viewbox" in text:
        found += 1
    if any(shape in text for shape in _SVG_SHAPES):
        found += 1
    if "<title>" in text or "<desc>" in text:
        found += 1
    score = _bounded_score(found, 5)
    # An opened svg element that is never closed is not legible.
    if "<svg" in text and "</svg>" not in text:
        score = min(score, 0.5)
    return max(0.0, min(1.0, score))


def score_image_captioning(image_desc: str, context: str) -> float:
    """Score image relevance and caption quality (0.0 - 1.0).

    Signals: substantive caption length, descriptive wording, and keyword
    overlap between the caption and the surrounding context. None of these
    depend on caption length beyond a small fixed word floor.
    """
    if not image_desc or not image_desc.strip():
        return 0.0
    desc = image_desc.strip()
    lower = desc.lower()
    words = _words(desc)
    ctx_words = set(_words(context or ""))

    score = 0.0
    # Substantive caption (fixed floor, not a ratio).
    if len(words) >= 3:
        score += 0.3
    # Descriptive wording names what the image is.
    if any(w in lower for w in _DESCRIPTIVE_WORDS):
        score += 0.3
    # Relevance: caption shares content words with context.
    overlap = len(set(words) & ctx_words)
    if overlap >= 2:
        score += 0.4
    elif overlap == 1:
        score += 0.2
    # Generic-only captions are penalized.
    if lower in _GENERIC_CAPTIONS or len(words) == 1:
        score *= 0.5
    return max(0.0, min(1.0, score))


def _read_style_guide(style_guide: Optional[str]) -> str:
    """Read the style guide from a file path, or use the value as text."""
    if not style_guide:
        return ""
    try:
        if os.path.isfile(str(style_guide)):
            with open(str(style_guide), "r", encoding="utf-8") as handle:
                return handle.read()
    except OSError:
        pass
    return str(style_guide)


def score_teaching_style(text: str, style_guide: str) -> float:
    """Score adherence to teaching-style guidance (0.0 - 1.0).

    Combines six pedagogical signals from the explanation with alignment
    to the terminology of the supplied style guide. All checks are
    presence-based, so text length cannot bias the result.
    """
    if not text or not text.strip():
        return 0.0
    lower = text.lower()

    # Pedagogical pattern signals from the text.
    signals = 0
    first = _sentences(text)[0] if _sentences(text) else ""
    first_lower = first.lower()
    if _has_phrase(first_lower, "why") or _has_phrase(first_lower, "how") \
            or _has_phrase(first_lower, "what") or "?" in first:
        signals += 1
    if any(sig in lower for sig in ("before", "earlier", "background",
                                     "context", "prior", "previously")):
        signals += 1
    if any(sig in lower for sig in ("turning", "mechanism", "process",
                                     "step", "unfolded", "how it works")):
        signals += 1
    if any(sig in lower for sig in ("consequence", "resulted", "led to",
                                     "after", "later", "following", "impact")):
        signals += 1
    if any(sig in lower for sig in ("misconception", "myth", "however",
                                     "although", "actually", "debunk",
                                     "uncertain", "qualification")):
        signals += 1
    if any(sig in lower for sig in ("map", "timeline", "table", "diagram",
                                     "figure", "chart", "visual")):
        signals += 1
    pattern_score = _bounded_score(signals, 5)

    # Alignment with the style guide's own vocabulary.
    guide = _read_style_guide(style_guide).lower()
    guide_terms = [term for term in _GUIDE_LEXICON if term in guide]
    matched = sum(1 for term in guide_terms if _has_phrase(lower, term))
    if guide_terms:
        guide_score = _bounded_score(matched, min(5, len(guide_terms)))
    else:
        guide_score = pattern_score  # no guide to compare against

    return max(0.0, min(1.0, (pattern_score + guide_score) / 2.0))


def score_explanation(text: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Score an explanation across all quality dimensions.

    Returns a dict with per-dimension scores (0.0 - 1.0), an overall score,
    and applicability flags for SVG and image dimensions.
    """
    if text is None:
        text = ""
    context = context or {}
    if not isinstance(context, dict):
        context = {}

    clarity = score_conceptual_clarity(text)
    causal = score_causal_depth(text)
    coverage = score_learner_question_coverage(text)

    svg_content = context.get("svg_content") or ""
    text_contains_svg = "<svg" in text
    svg_applicable = bool(str(svg_content).strip()) or text_contains_svg
    svg_source = svg_content if str(svg_content).strip() else (text if text_contains_svg else "")
    svg_score = score_svg_accuracy(svg_source) if svg_applicable else 0.0

    image_desc = context.get("image_desc") or ""
    topic = context.get("topic") or ""
    # The image dimension applies only when a description is actually provided;
    # a mere mention of "map" or "figure" in the prose does not make it applicable.
    image_applicable = bool(str(image_desc).strip())
    image_score = score_image_captioning(image_desc, topic or text) if image_applicable else 0.0

    style_guide = context.get("style_guide") or ""
    teaching = score_teaching_style(text, style_guide)

    applicable = [clarity, causal, coverage, teaching]
    if svg_applicable:
        applicable.append(svg_score)
    if image_applicable:
        applicable.append(image_score)

    overall = sum(applicable) / len(applicable) if applicable else 0.0

    return {
        "conceptual_clarity": round(clarity, 4),
        "causal_depth": round(causal, 4),
        "learner_question_coverage": round(coverage, 4),
        "svg_accuracy": round(svg_score, 4),
        "image_captioning": round(image_score, 4),
        "teaching_style": round(teaching, 4),
        "overall": round(overall, 4),
        "svg_applicable": svg_applicable,
        "image_applicable": image_applicable,
    }


def generate_report(scores: Dict[str, Any]) -> str:
    """Generate a human-readable report from a scores dict."""
    if not scores:
        return "Explanation Quality Score Report\n" + "-" * 42 + "\nNo scores available.\n"

    lines = []
    lines.append("Explanation Quality Score Report")
    lines.append("-" * 42)
    lines.append("Overall score: {:.2f}".format(float(scores.get("overall", 0.0))))
    lines.append("")
    lines.append("Dimensions:")
    dimension_labels = [
        ("conceptual_clarity", "Conceptual clarity"),
        ("causal_depth", "Causal depth"),
        ("learner_question_coverage", "Learner-question coverage"),
        ("svg_accuracy", "SVG accuracy/legibility"),
        ("image_captioning", "Image relevance/captioning"),
        ("teaching_style", "Teaching-style adherence"),
    ]
    for key, label in dimension_labels:
        if key in scores:
            lines.append("- {}: {:.2f}".format(label, float(scores[key])))
    lines.append("")
    if scores.get("svg_applicable") is False:
        lines.append("SVG: not applicable (no SVG content detected).")
    if scores.get("image_applicable") is False:
        lines.append("Image: not applicable (no image content detected).")
    lines.append("")
    lines.append("Scores are quality-based only; explanation length does not affect them.")
    return "\n".join(lines)
