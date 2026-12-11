"""
step4/quality_evaluator.py: Non-Limiting, Outcome-Based Quality & Storytelling Evaluator.

Strictly advisory evaluation module for MPPSC/UPSC chapters. Never enforces rigid
template quotas, never uses paid APIs, and never auto-approves Owner gates.

Core functions:
1. evaluate_storytelling(chapter_html, subject="", topic_id="", use_ai=False)
   - Plus build_storytelling_judge_prompt(...) for independent cross-model review
2. run_blind_transfer_test(chapter_html, subject="", use_ai=False)
3. audit_visual_fact_consistency(chapter_html, our_data_claims=None)
4. detect_cross_source_contradictions(static_text, current_entries)
5. generate_owner_scorecard(subject, chapter_id, chapter_html,
                            our_data_claims=None, current_entries=None, use_ai=False)
"""

from __future__ import annotations

import datetime
import html as html_lib
import json
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from typing import Any, Dict, List, Optional, Sequence, Tuple


SCHEMA_VERSION = "step4.quality_scorecard.v1"

BANNED_TEMPLATES: Tuple[str, ...] = (
    "phase-trigger",
    "phase-mech",
    "phase-mechanism",
    "phase-outcome",
    "phase-trap",
)

# Outcome-oriented signal patterns (not rigid structural quotas)
STAKES_PATTERNS: Tuple[str, ...] = (
    r"\?",
    r"\bwhy\b",
    r"\bhow\b",
    r"\bwhat if\b",
    r"\bstakes?\b",
    r"\bmatters?\b",
    r"\bconsequence\b",
    r"\bcrisis\b",
    r"\bdilemma\b",
    r"\bpuzzle\b",
    r"\bparadox\b",
    r"\bturning point\b",
    r"\bimagine\b",
    r"\bconsider\b",
    r"\btension\b",
    r"\bquestion\b",
    r"\bchallenge\b",
    r"\bpressure\b",
)

FLOW_CAUSAL_PATTERNS: Tuple[str, ...] = (
    r"\bbecause\b",
    r"\btherefore\b",
    r"\bas a result\b",
    r"\bconsequently\b",
    r"\bwhich meant\b",
    r"\bthis meant\b",
    r"\bled to\b",
    r"\bin turn\b",
    r"\btriggered\b",
    r"\bhowever\b",
    r"\byet\b",
    r"\bmeanwhile\b",
    r"\bthis forced\b",
    r"\bthis created\b",
    r"\bso that\b",
    r"\bdue to\b",
    r"\bresulted in\b",
    r"\bhence\b",
)

FRAME_PATTERNS: Tuple[str, ...] = (
    r"\bthink of\b",
    r"\bmental model\b",
    r"\bframework\b",
    r"\bcore idea\b",
    r"\bat its core\b",
    r"\bin essence\b",
    r"\bessentially\b",
    r"\bfundamentally\b",
    r"\blike a\b",
    r"\banalogy\b",
    r"\bbig picture\b",
    r"\bsimply put\b",
    r"\bin plain terms\b",
    r"\blens\b",
    r"\barchitecture\b",
    r"\bworks like\b",
    r"\bcan be understood as\b",
    r"\bfirst, understand\b",
)

MP_LINKAGE_PATTERNS: Tuple[str, ...] = (
    r"\bmadhya pradesh\b",
    r"\bmppsc\b",
    r"\bmp\s+(?:budget|economy|government|cabinet|high court|vidhan sabha|districts?|agriculture|industry|policy|scheme|state|gsdp|growth|tribal|power|energy|water)\b",
    r"\bbhopal\b",
    r"\bindore\b",
    r"\bgwalior\b",
    r"\bjabalpur\b",
    r"\brewa\b",
    r"\bujjain\b",
    r"\bnarmada\b",
    r"\bmalwa\b",
    r"\bbundelkhand\b",
    r"\bbaghelkhand\b",
    r"\bmahakoshal\b",
    r"\bchambal\b",
    r"\bsatpura\b",
    r"\bvindhya\b",
    r"\bmauganj\b",
    r"\bpandhurna\b",
    r"\bmaihar\b",
    r"\bken-betwa\b",
    r"\bpithampur\b",
)

EXPLICIT_DATE_PATTERN = re.compile(
    r"\b(?:FY\s*\d{2,4}(?:-\d{2,4})?|"
    r"(?:1[789]\d{2}|20\d{2})(?:-\d{2,4})?|"
    r"(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}|"
    r"as of\s+(?:[A-Za-z]+\s+)?20\d{2}|"
    r"Census\s+\d{4})\b",
    re.IGNORECASE,
)

VAGUE_TIME_PATTERN = re.compile(
    r"\b(?:currently|recently|nowadays|at present|these days|presently|lately)\b",
    re.IGNORECASE,
)

# 8 Comprehensive Depth Dimensions
DEPTH_DIMENSIONS_SPEC: Dict[str, Dict[str, Any]] = {
    "facts_and_values": {
        "label": "Facts and Verified Values",
        "patterns": (
            r"\b\d+(?:\.\d+)?\s*%",
            r"\b(?:Rs\.?|INR|USD|\$)\s*\d",
            r"\b\d+(?:\.\d+)?\s*(?:crore|lakh|billion|million|trillion|km|gw|mw|bps|basis points|districts?)\b",
            r"\bArticle\s+\d+[A-Z]?\b",
            r"\bSection\s+\d+[A-Z]?\b",
            r"\bAct,?\s+(?:1[89]\d{2}|20\d{2})\b",
        ),
    },
    "backstory_and_context": {
        "label": "Backstory and Historical/Institutional Context",
        "patterns": (
            r"\bbackstory\b",
            r"\borigin(?:ally|ated|s)?\b",
            r"\bhistoric(?:al|ally)?\b",
            r"\bevolved\b",
            r"\bbackground\b",
            r"\bprior to\b",
            r"\bbefore\s+(?:1[789]\d{2}|20\d{2})\b",
            r"\bestablished in\b",
            r"\bemerged\b",
            r"\broot(?:ed|s)? in\b",
            r"\blegacy\b",
        ),
    },
    "mechanism": {
        "label": "Causal Mechanism (How It Works)",
        "patterns": (
            r"\bmechanism\b",
            r"\btransmission\b",
            r"\bchannel\b",
            r"\bstep by step\b",
            r"\bworks by\b",
            r"\boperates through\b",
            r"\bwhen\b[^.]{10,120}\b(?:rises|falls|increases|decreases|tightens|expands|shifts|triggers)\b",
            r"\bthrough which\b",
            r"\bcausal\b",
            r"\bprocess\b",
        ),
    },
    "decision_making_and_tradeoffs": {
        "label": "Decision-Making and Trade-Offs",
        "patterns": (
            r"\btrade-?offs?\b",
            r"\bopportunity cost\b",
            r"\bbalanc(?:e|ing)\b",
            r"\bdilemma\b",
            r"\bchoice\b",
            r"\bcompeting\b",
            r"\bconstraint(?:s)?\b",
            r"\bat the expense of\b",
            r"\bversus\b|\bvs\.?\b",
            r"\bpolicymakers?\s+(?:must|face|weigh|choose)\b",
        ),
    },
    "overlooked_and_second_order_factors": {
        "label": "Overlooked and Second-Order Factors",
        "patterns": (
            r"\bsecond-?order\b",
            r"\bunintended\b",
            r"\boverlooked\b",
            r"\bhidden\b",
            r"\bbottleneck\b",
            r"\bspillover\b",
            r"\blag(?:s|ged)?\b",
            r"\bincentive(?:s)?\b",
            r"\bimplementation gap\b",
            r"\bripple effect\b",
            r"\boften missed\b",
            r"\bnuance\b",
        ),
    },
    "research_and_committee_conclusions": {
        "label": "Research and Committee Conclusions",
        "patterns": (
            r"\bcommittee\b",
            r"\bcommission\b",
            r"\beconomic survey\b",
            r"\bniti aayog\b",
            r"\brbi\s+(?:report|bulletin|working group|study|mpc)\b",
            r"\bcag\b",
            r"\bmospi\b",
            r"\bncert\b",
            r"\bstudy\b",
            r"\bempirical\b",
            r"\brecommended\b",
            r"\bfindings?\b",
            r"\bconcluded\b",
        ),
    },
    "multidimensional_and_geopolitical_impacts": {
        "label": "Multi-Dimensional and Geopolitical Impacts",
        "patterns": (
            r"\bgeopolitic(?:al|s)\b",
            r"\bglobal\b",
            r"\bsupply chain\b",
            r"\bexport(?:s|ers)?\b",
            r"\bimport(?:s|ers)?\b",
            r"\bexchange rate\b",
            r"\bcapital flows?\b",
            r"\bfederal(?:ism)?\b",
            r"\binter-?state\b",
            r"\bclimate\b",
            r"\bsocial\b",
            r"\bdiplomatic\b",
            r"\bstrategic\b",
            r"\bcrude oil\b|\bsanctions?\b|\btariffs?\b",
        ),
    },
    "core_concept_bridge": {
        "label": "Core-Concept Bridge",
        "patterns": (
            r"\bconnects? back to\b",
            r"\bbridges? to\b",
            r"\bfoundational\b",
            r"\bcore concept\b",
            r"\bbroader principle\b",
            r"\blinked to\b",
            r"\bties? into\b",
            r"\bsame principle\b",
            r"\bexplains? why\b",
            r"\bin broader terms\b",
            r"\bconstitutional\b|\bmacroeconomic\b|\bstructural\b",
        ),
    },
}

# Named CSS colors for monochrome print contrast checking
NAMED_COLOR_RGB: Dict[str, Tuple[int, int, int]] = {
    "white": (255, 255, 255),
    "snow": (255, 250, 250),
    "ivory": (255, 255, 240),
    "ghostwhite": (248, 248, 255),
    "whitesmoke": (245, 245, 245),
    "aliceblue": (240, 248, 255),
    "gainsboro": (220, 220, 220),
    "lightgray": (211, 211, 211),
    "lightgrey": (211, 211, 211),
    "silver": (192, 192, 192),
    "beige": (245, 245, 220),
    "linen": (250, 240, 230),
    "cornsilk": (255, 248, 220),
    "lightyellow": (255, 255, 224),
    "black": (0, 0, 0),
    "navy": (0, 0, 128),
    "darkblue": (0, 0, 139),
    "darkgreen": (0, 100, 0),
    "darkred": (139, 0, 0),
    "charcoal": (54, 69, 79),
    "darkslategray": (47, 79, 79),
    "darkslategrey": (47, 79, 79),
    "dimgray": (105, 105, 105),
    "dimgrey": (105, 105, 105),
    "gray": (128, 128, 128),
    "grey": (128, 128, 128),
    "blue": (0, 0, 255),
    "red": (255, 0, 0),
    "green": (0, 128, 0),
}

TRANSITION_EXPLANATION_PATTERNS: Tuple[str, ...] = (
    r"\bearlier\b",
    r"\bpreviously\b",
    r"\bformerly\b",
    r"\bprior to\b",
    r"\brevised\s+from\b",
    r"\bupdated\s+from\b",
    r"\bchanged\s+from\b",
    r"\bincreased\s+from\b",
    r"\bexpanded\s+from\b",
    r"\breduced\s+from\b",
    r"\bcut\s+from\b",
    r"\bshifted\s+from\b",
    r"\brebased\s+from\b",
    r"\btransition(?:ed|ing)?\b",
    r"\breplaced\b",
    r"\bcarved\s+out\b",
    r"\bnew\s+districts?\b",
    r"\bfrom\s+\d+(?:\.\d+)?(?:-\d{2,4})?%?\s+to\s+\d+(?:\.\d+)?(?:-\d{2,4})?%?\b",
)

INLINE_JS_HANDLER_RE = re.compile(r"\bon[a-z]{2,20}\s*=", re.IGNORECASE)


def _load_free_model_router():
    """Optionally import free_model_router.route_free_completion ($0.00 free routes only)."""
    for mod_name in ("step0.free_model_router", "free_model_router"):
        try:
            mod = __import__(mod_name, fromlist=["route_free_completion"])
            fn = getattr(mod, "route_free_completion", None)
            if callable(fn):
                return fn
        except Exception:
            continue
    return None


class _TextExtractor(HTMLParser):
    """Extracts readable prose text and structural list/paragraph counts from HTML."""

    def __init__(self, skip_svg: bool = True) -> None:
        super().__init__(convert_charrefs=True)
        self.skip_svg = skip_svg
        self._skip_depth = 0
        self._skip_tags = {"script", "style"}
        if skip_svg:
            self._skip_tags.add("svg")
        self.chunks: List[str] = []
        self.paragraph_count = 0
        self.list_item_count = 0
        self.heading_texts: List[str] = []
        self._in_heading = False
        self._heading_buf: List[str] = []
        self._in_p = False
        self._p_buf: List[str] = []
        self.paragraphs: List[str] = []

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        t = tag.lower()
        if t in self._skip_tags:
            self._skip_depth += 1
            return
        if self._skip_depth > 0:
            return
        if t in {"p", "div", "section", "article", "li", "h1", "h2", "h3", "h4", "br", "figcaption"}:
            self.chunks.append("\n")
        if t == "p":
            self.paragraph_count += 1
            self._in_p = True
            self._p_buf = []
        elif t == "li":
            self.list_item_count += 1
        elif t in {"h1", "h2", "h3", "h4"}:
            self._in_heading = True
            self._heading_buf = []

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in self._skip_tags and self._skip_depth > 0:
            self._skip_depth -= 1
            return
        if self._skip_depth > 0:
            return
        if t == "p" and self._in_p:
            text = _normalize_ws("".join(self._p_buf))
            if text:
                self.paragraphs.append(text)
            self._in_p = False
            self._p_buf = []
        elif t in {"h1", "h2", "h3", "h4"} and self._in_heading:
            text = _normalize_ws("".join(self._heading_buf))
            if text:
                self.heading_texts.append(text)
            self._in_heading = False
            self._heading_buf = []

    def handle_data(self, data: str) -> None:
        if self._skip_depth > 0:
            return
        self.chunks.append(data)
        if self._in_p:
            self._p_buf.append(data)
        if self._in_heading:
            self._heading_buf.append(data)

    def get_text(self) -> str:
        raw = "".join(self.chunks)
        lines = [_normalize_ws(line) for line in raw.splitlines()]
        return "\n".join(line for line in lines if line)


def _normalize_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def _strip_html(raw: str, skip_svg: bool = True) -> Tuple[str, _TextExtractor]:
    extractor = _TextExtractor(skip_svg=skip_svg)
    extractor.feed(raw or "")
    extractor.close()
    return extractor.get_text(), extractor


def _split_sentences(text: str) -> List[str]:
    """Splits text into clean sentences suitable for verbatim evidence excerpts."""
    if not text:
        return []
    sentences: List[str] = []
    for block in text.splitlines():
        block = _normalize_ws(block)
        if not block:
            continue
        parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(])", block)
        for part in parts:
            cleaned = _normalize_ws(part)
            if len(cleaned) >= 12:
                sentences.append(cleaned)
    return sentences


def _trim_excerpt(sentence: str, max_len: int = 240) -> str:
    s = _normalize_ws(sentence)
    if len(s) <= max_len:
        return s
    return s[: max_len - 3].rstrip() + "..."


def _find_matching_excerpts(
    sentences: Sequence[str],
    patterns: Sequence[str],
    max_excerpts: int = 2,
) -> Tuple[List[str], List[str]]:
    """Returns (matched_excerpts, matched_pattern_hits) from verbatim chapter sentences."""
    excerpts: List[str] = []
    hits: List[str] = []
    compiled = [re.compile(p, re.IGNORECASE) for p in patterns]
    seen_excerpts = set()
    for sent in sentences:
        for pat, rx in zip(patterns, compiled):
            if rx.search(sent):
                trimmed = _trim_excerpt(sent)
                if trimmed not in seen_excerpts:
                    seen_excerpts.add(trimmed)
                    excerpts.append(trimmed)
                if pat not in hits:
                    hits.append(pat)
                break
        if len(excerpts) >= max_excerpts:
            break
    return excerpts, hits


def _call_free_ai(prompt: str, system: str) -> Dict[str, Any]:
    """Attempts $0.00 free_model_router completion with graceful deterministic fallback."""
    router_fn = _load_free_model_router()
    if router_fn is None:
        return {
            "used": False,
            "mode": "deterministic_fallback",
            "cost_usd": 0.0,
            "reason": "free_model_router unavailable in local runtime",
            "response": None,
        }
    try:
        raw_res = router_fn(prompt, system=system)
        text_out = ""
        model_used = "free_route"
        if isinstance(raw_res, dict):
            text_out = str(raw_res.get("text") or raw_res.get("content") or raw_res.get("output") or "")
            model_used = str(raw_res.get("model") or raw_res.get("provider") or "free_route")
        else:
            text_out = str(raw_res or "")
        parsed = None
        if text_out:
            json_match = re.search(r"\{.*\}", text_out, re.DOTALL)
            if json_match:
                try:
                    parsed = json.loads(json_match.group(0))
                except json.JSONDecodeError:
                    parsed = None
        return {
            "used": True,
            "mode": "free_model_router",
            "model": model_used,
            "cost_usd": 0.0,
            "reason": "completed via $0.00 free route",
            "response": parsed if parsed is not None else text_out,
        }
    except Exception as exc:
        return {
            "used": False,
            "mode": "deterministic_fallback",
            "cost_usd": 0.0,
            "reason": f"free_model_router error: {type(exc).__name__}: {exc}",
            "response": None,
        }


# ---------------------------------------------------------------------------
# 1. Storytelling & Depth Evaluator + Cross-Model Judge Prompt
# ---------------------------------------------------------------------------

def build_storytelling_judge_prompt(
    chapter_html: str,
    subject: str = "",
    topic_id: str = "",
    deterministic_summary: Optional[Dict[str, Any]] = None,
) -> str:
    """Builds an independent cross-model / fresh-session AI judge prompt.

    Explicitly rewards free-form teacher clarity and rejects robotic list-dumping
    or rigid template quotas. Strictly advisory (never auto-approves Owner gates).
    """
    plain_text, _ = _strip_html(chapter_html, skip_svg=True)
    excerpt_for_judge = plain_text[:12000]
    det_json = json.dumps(deterministic_summary or {}, indent=2, ensure_ascii=True)
    subject_label = subject or "Unspecified Subject"
    topic_label = topic_id or "Unspecified Topic"

    return (
        "You are an independent, fresh-session pedagogical reviewer for MPPSC/UPSC chapters.\n"
        "Your review is STRICTLY ADVISORY (auto_signed must remain false; only the Owner can approve).\n\n"
        f"Subject: {subject_label}\n"
        f"Topic ID: {topic_label}\n\n"
        "EVALUATION PHILOSOPHY (NON-LIMITING, OUTCOME-BASED):\n"
        "- Reward free-form teacher clarity, natural storytelling momentum, vivid intuition, and honest nuance.\n"
        "- Do NOT impose rigid template quotas, fixed section counts, or forced box formats.\n"
        "- REJECT robotic list-dumping, disconnected bullet walls, and banned phase-* templates "
        "(phase-trigger, phase-mech, phase-mechanism, phase-outcome, phase-trap).\n\n"
        "EVALUATE THESE 5 CORE CRITERIA WITH VERBATIM QUOTED EXCERPTS FROM THE CHAPTER:\n"
        "1. CRIT-STAKES: Does the opening establish real-world stakes, tension, or a curiosity hook?\n"
        "2. CRIT-FLOW: Does the narrative move smoothly via causal continuity rather than robotic list-dumping?\n"
        "3. CRIT-FRAME: Does the chapter build a clear conceptual mental model before technical jargon?\n"
        "4. CRIT-DATE: Are statistics, policies, and base years explicitly dated without vague undated claims?\n"
        "5. CRIT-MP: Is Madhya Pradesh linkage woven authentically into the explanation?\n\n"
        "EVALUATE THE 8 COMPREHENSIVE DEPTH DIMENSIONS:\n"
        "1. facts_and_values\n"
        "2. backstory_and_context\n"
        "3. mechanism\n"
        "4. decision_making_and_tradeoffs\n"
        "5. overlooked_and_second_order_factors\n"
        "6. research_and_committee_conclusions\n"
        "7. multidimensional_and_geopolitical_impacts\n"
        "8. core_concept_bridge\n\n"
        "Return strict JSON with keys: advisory_only (true), auto_signed (false), "
        "criteria, depth_dimensions, teacher_clarity_verdict, and revision_suggestions. "
        "Every finding MUST quote a verbatim excerpt from the chapter text.\n\n"
        f"DETERMINISTIC PRE-CHECK SUMMARY:\n{det_json}\n\n"
        f"CHAPTER TEXT:\n{excerpt_for_judge}\n"
    )


def evaluate_storytelling(
    chapter_html: str,
    subject: str = "",
    topic_id: str = "",
    use_ai: bool = False,
) -> Dict[str, Any]:
    """Evaluates CRIT-STAKES, CRIT-FLOW, CRIT-FRAME, CRIT-DATE, CRIT-MP,
    banned template absence, and the 8 Comprehensive Depth Dimensions with
    verbatim quoted text excerpts as evidence.
    """
    raw_html = chapter_html or ""
    plain_text, extractor = _strip_html(raw_html, skip_svg=True)
    sentences = _split_sentences(plain_text)

    # Opening window for CRIT-STAKES (~first 1200 chars or first 5 sentences)
    opening_text = plain_text[:1200]
    opening_sentences = _split_sentences(opening_text) or sentences[:5]

    # 1. CRIT-STAKES
    stakes_excerpts, stakes_hits = _find_matching_excerpts(opening_sentences, STAKES_PATTERNS, max_excerpts=2)
    stakes_passed = len(stakes_excerpts) > 0
    crit_stakes = {
        "criterion": "CRIT-STAKES",
        "passed": stakes_passed,
        "status": "pass" if stakes_passed else "needs_work",
        "evidence_excerpts": stakes_excerpts,
        "note": (
            "Opening establishes clear curiosity or real-world stakes."
            if stakes_passed
            else "Opening lacks a clear curiosity hook or real-world stakes statement."
        ),
    }

    # 2. CRIT-FLOW (causal narrative continuity vs robotic list-dumping)
    flow_excerpts, flow_hits = _find_matching_excerpts(sentences, FLOW_CAUSAL_PATTERNS, max_excerpts=3)
    p_count = max(extractor.paragraph_count, len(extractor.paragraphs))
    li_count = extractor.list_item_count
    list_dump_ratio = li_count / max(p_count + li_count, 1)
    robotic_list_dump = li_count >= 6 and (p_count == 0 or list_dump_ratio > 0.72)
    flow_passed = (len(flow_hits) >= 2 or len(flow_excerpts) >= 2) and not robotic_list_dump
    if robotic_list_dump:
        flow_note = (
            f"Robotic list-dumping risk detected ({li_count} list items vs {p_count} prose paragraphs); "
            "convert bullet walls into connected explanatory prose."
        )
    elif flow_passed:
        flow_note = "Narrative uses causal transitions and connected explanatory prose."
    else:
        flow_note = "Weak causal transitions; weave stronger cause-and-effect continuity between ideas."
    crit_flow = {
        "criterion": "CRIT-FLOW",
        "passed": flow_passed,
        "status": "pass" if flow_passed else "needs_work",
        "evidence_excerpts": flow_excerpts,
        "robotic_list_dump_risk": robotic_list_dump,
        "prose_paragraphs": p_count,
        "list_items": li_count,
        "note": flow_note,
    }

    # 3. CRIT-FRAME
    frame_excerpts, _ = _find_matching_excerpts(sentences, FRAME_PATTERNS, max_excerpts=2)
    frame_passed = len(frame_excerpts) > 0
    crit_frame = {
        "criterion": "CRIT-FRAME",
        "passed": frame_passed,
        "status": "pass" if frame_passed else "needs_work",
        "evidence_excerpts": frame_excerpts,
        "note": (
            "Chapter provides a clear conceptual frame or mental model."
            if frame_passed
            else "Missing an explicit conceptual frame or plain-language mental model."
        ),
    }

    # 4. CRIT-DATE
    dated_excerpts: List[str] = []
    undated_warnings: List[str] = []
    for sent in sentences:
        has_date = bool(EXPLICIT_DATE_PATTERN.search(sent))
        has_vague = bool(VAGUE_TIME_PATTERN.search(sent))
        if has_date and len(dated_excerpts) < 3:
            dated_excerpts.append(_trim_excerpt(sent))
        if has_vague and not has_date and len(undated_warnings) < 3:
            undated_warnings.append(_trim_excerpt(sent))
    date_passed = len(dated_excerpts) > 0 and len(undated_warnings) == 0
    if not dated_excerpts:
        date_note = "No explicitly dated facts, base years, or fiscal periods found."
    elif undated_warnings:
        date_note = f"Found {len(undated_warnings)} undated temporal claim(s) using vague words without a year."
    else:
        date_note = "Facts and figures are explicitly anchored to dates or fiscal years."
    crit_date = {
        "criterion": "CRIT-DATE",
        "passed": date_passed,
        "status": "pass" if date_passed else "needs_work",
        "evidence_excerpts": dated_excerpts,
        "undated_claim_excerpts": undated_warnings,
        "note": date_note,
    }

    # 5. CRIT-MP
    mp_excerpts, _ = _find_matching_excerpts(sentences, MP_LINKAGE_PATTERNS, max_excerpts=3)
    mp_passed = len(mp_excerpts) > 0
    crit_mp = {
        "criterion": "CRIT-MP",
        "passed": mp_passed,
        "status": "pass" if mp_passed else "needs_work",
        "evidence_excerpts": mp_excerpts,
        "note": (
            "Madhya Pradesh linkage is explicitly grounded in the chapter."
            if mp_passed
            else "No Madhya Pradesh linkage detected in chapter text."
        ),
    }

    criteria = {
        "CRIT-STAKES": crit_stakes,
        "CRIT-FLOW": crit_flow,
        "CRIT-FRAME": crit_frame,
        "CRIT-DATE": crit_date,
        "CRIT-MP": crit_mp,
    }

    # Banned template absence
    banned_violations: List[Dict[str, str]] = []
    for pat in BANNED_TEMPLATES:
        rx = re.compile(re.escape(pat), re.IGNORECASE)
        for match in rx.finditer(raw_html):
            start = max(0, match.start() - 40)
            end = min(len(raw_html), match.end() + 60)
            snippet = _normalize_ws(raw_html[start:end])
            banned_violations.append({"pattern": pat, "excerpt": snippet})
            break  # one clear excerpt per banned pattern
    banned_templates = {
        "passed": len(banned_violations) == 0,
        "checked_patterns": list(BANNED_TEMPLATES),
        "violations": banned_violations,
    }

    # 8 Comprehensive Depth Dimensions
    depth_dimensions: Dict[str, Dict[str, Any]] = {}
    covered_count = 0
    for dim_key, spec in DEPTH_DIMENSIONS_SPEC.items():
        excerpts, hits = _find_matching_excerpts(sentences, spec["patterns"], max_excerpts=2)
        covered = len(excerpts) > 0
        if covered:
            covered_count += 1
        status = "strong" if len(excerpts) >= 2 else ("present" if covered else "missing")
        depth_dimensions[dim_key] = {
            "label": spec["label"],
            "covered": covered,
            "status": status,
            "evidence_excerpts": excerpts,
            "signal_count": len(hits),
        }

    criteria_passed_count = sum(1 for c in criteria.values() if c["passed"])
    summary = {
        "criteria_passed": criteria_passed_count,
        "criteria_total": len(criteria),
        "banned_templates_clean": banned_templates["passed"],
        "depth_dimensions_covered": covered_count,
        "depth_dimensions_total": len(DEPTH_DIMENSIONS_SPEC),
        "word_count": len(plain_text.split()),
        "passed": (
            criteria_passed_count == len(criteria)
            and banned_templates["passed"]
            and covered_count >= 6
        ),
    }

    judge_prompt = build_storytelling_judge_prompt(
        chapter_html=raw_html,
        subject=subject,
        topic_id=topic_id,
        deterministic_summary=summary,
    )

    ai_review: Dict[str, Any] = {
        "used": False,
        "mode": "deterministic_only",
        "cost_usd": 0.0,
        "reason": "use_ai=False",
        "response": None,
    }
    if use_ai:
        ai_review = _call_free_ai(
            prompt=judge_prompt,
            system=(
                "You are an independent pedagogical quality reviewer. Return strict JSON. "
                "Reward free-form teacher clarity; reject robotic list-dumping; never auto-approve."
            ),
        )

    return {
        "advisory_only": True,
        "auto_signed": False,
        "subject": subject,
        "topic_id": topic_id,
        "criteria": criteria,
        "banned_templates": banned_templates,
        "depth_dimensions": depth_dimensions,
        "summary": summary,
        "judge_prompt": judge_prompt,
        "ai_review": ai_review,
    }


# ---------------------------------------------------------------------------
# 2. Blind Learner-Transfer Test
# ---------------------------------------------------------------------------

def _infer_chapter_focus(plain_text: str, extractor: _TextExtractor, subject: str) -> str:
    """Extracts a concise topic label from the chapter heading or opening text."""
    for h in extractor.heading_texts:
        if len(h) >= 4:
            return h[:90]
    if subject:
        return subject
    first_line = plain_text.splitlines()[0] if plain_text.splitlines() else "this chapter topic"
    return first_line[:90]


def run_blind_transfer_test(
    chapter_html: str,
    subject: str = "",
    use_ai: bool = False,
) -> Dict[str, Any]:
    """Builds 3 blind learner-transfer probes:
    1. Conceptual mechanism ("how/why")
    2. Current-affairs / geopolitical trade-off
    3. Madhya Pradesh linkage
    Checks whether the chapter text alone contains sufficient self-contained
    explanation to answer each probe without external lookup.
    """
    plain_text, extractor = _strip_html(chapter_html or "", skip_svg=True)
    sentences = _split_sentences(plain_text)
    focus = _infer_chapter_focus(plain_text, extractor, subject)
    subj_ctx = f" ({subject})" if subject else ""

    probe_specs = [
        {
            "probe_id": "probe_1_conceptual_mechanism",
            "category": "conceptual_mechanism",
            "question": (
                f"Using only the chapter text on '{focus}'{subj_ctx}, explain how and why "
                "the core causal mechanism operates step by step without external lookup."
            ),
            "required_groups": {
                "mechanism_process": DEPTH_DIMENSIONS_SPEC["mechanism"]["patterns"],
                "causal_explanation": FLOW_CAUSAL_PATTERNS,
            },
        },
        {
            "probe_id": "probe_2_current_geopolitical_tradeoff",
            "category": "current_affairs_geopolitical_tradeoff",
            "question": (
                f"Using only the chapter text on '{focus}'{subj_ctx}, explain a current-affairs "
                "or geopolitical trade-off policymakers must balance and its second-order impact."
            ),
            "required_groups": {
                "tradeoff_reasoning": DEPTH_DIMENSIONS_SPEC["decision_making_and_tradeoffs"]["patterns"],
                "geopolitical_or_current_context": (
                    DEPTH_DIMENSIONS_SPEC["multidimensional_and_geopolitical_impacts"]["patterns"]
                    + (r"\b202[3-9]\b", r"\bFY\s*202[3-9]")
                ),
            },
        },
        {
            "probe_id": "probe_3_madhya_pradesh_linkage",
            "category": "madhya_pradesh_linkage",
            "question": (
                f"Using only the chapter text on '{focus}'{subj_ctx}, explain how this concept "
                "or policy specifically connects to or affects Madhya Pradesh."
            ),
            "required_groups": {
                "mp_grounding": MP_LINKAGE_PATTERNS,
                "explanatory_substance": (
                    FLOW_CAUSAL_PATTERNS
                    + DEPTH_DIMENSIONS_SPEC["facts_and_values"]["patterns"]
                ),
            },
        },
    ]

    probes: List[Dict[str, Any]] = []
    for spec in probe_specs:
        group_results: Dict[str, List[str]] = {}
        missing_elements: List[str] = []
        all_excerpts: List[str] = []
        seen = set()

        for grp_name, patterns in spec["required_groups"].items():
            excerpts, _ = _find_matching_excerpts(sentences, patterns, max_excerpts=2)
            group_results[grp_name] = excerpts
            if not excerpts:
                missing_elements.append(grp_name)
            for ex in excerpts:
                if ex not in seen:
                    seen.add(ex)
                    all_excerpts.append(ex)

        # For MP linkage, also verify that at least one MP sentence itself carries
        # substantive explanation (length >= 45 chars or contains a number/causal cue)
        # rather than a bare two-word label.
        if spec["category"] == "madhya_pradesh_linkage" and group_results.get("mp_grounding"):
            substantive_mp = any(len(ex) >= 45 for ex in group_results["mp_grounding"])
            if not substantive_mp and "substantive_mp_explanation" not in missing_elements:
                missing_elements.append("substantive_mp_explanation")

        total_groups = len(spec["required_groups"])
        satisfied_groups = total_groups - len([m for m in missing_elements if m in spec["required_groups"]])
        answerable = len(missing_elements) == 0
        confidence = round(satisfied_groups / max(total_groups, 1), 2)
        if not answerable and confidence == 1.0:
            confidence = 0.65

        verdict = "pass" if answerable else ("partial" if satisfied_groups > 0 else "fail")
        probes.append(
            {
                "probe_id": spec["probe_id"],
                "category": spec["category"],
                "question": spec["question"],
                "answerable_from_chapter_only": answerable,
                "verdict": verdict,
                "confidence": confidence,
                "supporting_excerpts": all_excerpts[:3],
                "missing_elements": missing_elements,
            }
        )

    passed_count = sum(1 for p in probes if p["answerable_from_chapter_only"])
    ai_review: Dict[str, Any] = {
        "used": False,
        "mode": "deterministic_only",
        "cost_usd": 0.0,
        "reason": "use_ai=False",
        "response": None,
    }
    if use_ai:
        blind_prompt = (
            "You are a blind learner who may ONLY use the provided chapter text. "
            "Do NOT use outside knowledge. Answer each of the 3 probes strictly from the text "
            "and return JSON with key 'probes' listing probe_id, answerable_from_chapter_only, "
            "and quoted_evidence.\n\n"
            f"PROBES:\n{json.dumps([{'probe_id': p['probe_id'], 'question': p['question']} for p in probes], indent=2)}\n\n"
            f"CHAPTER TEXT:\n{plain_text[:12000]}\n"
        )
        ai_review = _call_free_ai(
            prompt=blind_prompt,
            system="Answer strictly from the supplied chapter text. Never use external facts.",
        )

    return {
        "advisory_only": True,
        "auto_signed": False,
        "subject": subject,
        "chapter_focus": focus,
        "probes": probes,
        "passed_count": passed_count,
        "total_probes": len(probes),
        "self_contained": passed_count == len(probes),
        "ai_review": ai_review,
    }


# ---------------------------------------------------------------------------
# 3. Visual & Fact Consistency Auditor
# ---------------------------------------------------------------------------

def _parse_color_to_rgb(color_str: Optional[str]) -> Optional[Tuple[int, int, int]]:
    """Parses hex (#rgb, #rrggbb), rgb(r,g,b), or named CSS colors into (r, g, b)."""
    if not color_str:
        return None
    c = color_str.strip().lower()
    if c in {"none", "transparent", "currentcolor", "inherit"}:
        return None
    if c in NAMED_COLOR_RGB:
        return NAMED_COLOR_RGB[c]
    hex_m = re.fullmatch(r"#([0-9a-f]{3}|[0-9a-f]{6})", c)
    if hex_m:
        h = hex_m.group(1)
        if len(h) == 3:
            return (int(h[0] * 2, 16), int(h[1] * 2, 16), int(h[2] * 2, 16))
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))
    rgb_m = re.fullmatch(r"rgb\(\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})\s*\)", c)
    if rgb_m:
        return (
            min(255, int(rgb_m.group(1))),
            min(255, int(rgb_m.group(2))),
            min(255, int(rgb_m.group(3))),
        )
    return None


def _relative_luminance(rgb: Tuple[int, int, int]) -> float:
    """Computes WCAG 2.x relative luminance in [0.0, 1.0]."""
    def _lin(ch: int) -> float:
        s = ch / 255.0
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def _extract_style_prop(style_attr: str, prop: str) -> Optional[str]:
    if not style_attr:
        return None
    m = re.search(rf"(?:^|;)\s*{re.escape(prop)}\s*:\s*([^;]+)", style_attr, re.IGNORECASE)
    return m.group(1).strip() if m else None


def _extract_numeric_and_year_tokens(text: str) -> Tuple[List[str], List[str]]:
    """Extracts 4-digit years / fiscal years and salient numeric metrics from text."""
    years: List[str] = []
    numbers: List[str] = []
    if not text:
        return years, numbers

    # Fiscal years (e.g. 2024-25, 2011-12) and 4-digit years (1700-2099)
    for m in re.finditer(r"\b((?:1[789]\d{2}|20\d{2})(?:-\d{2,4})?)\b", text):
        tok = m.group(1)
        if tok not in years:
            years.append(tok)
        base_yr = tok[:4]
        if base_yr not in years:
            years.append(base_yr)

    # Salient numeric metrics: percentages, decimals, or multi-digit numbers (excluding already-captured years)
    year_set = set(years)
    for m in re.finditer(r"\b(\d+(?:\.\d+)?)(%)?(?!\w)", text):
        tok = m.group(1) + (m.group(2) or "")
        plain = tok.rstrip("%")
        if plain in year_set:
            continue
        # Keep percentages, decimals, or numbers >= 10 (avoid bare step numbers 0..9)
        if "%" in tok or "." in tok or (plain.isdigit() and len(plain) >= 2):
            if tok not in numbers:
                numbers.append(tok)
    return years, numbers


def _flatten_claims_text(our_data_claims: Optional[Sequence[Any]]) -> str:
    if not our_data_claims:
        return ""
    parts: List[str] = []
    for item in our_data_claims:
        if isinstance(item, str):
            parts.append(item)
        elif isinstance(item, dict):
            for v in item.values():
                if v is not None:
                    parts.append(str(v))
        else:
            parts.append(str(item))
    return " \n ".join(parts)


def _extract_balanced_blocks(html_text: str, start_pattern: re.Pattern) -> List[Tuple[int, int, str]]:
    """Extracts balanced HTML element blocks matching start_pattern (e.g. .visual-showcase or <svg>)."""
    blocks: List[Tuple[int, int, str]] = []
    pos = 0
    while True:
        m = start_pattern.search(html_text, pos)
        if not m:
            break
        start_idx = m.start()
        tag_name = m.group("tag").lower()
        open_rx = re.compile(rf"<{tag_name}\b[^>]*>", re.IGNORECASE)
        close_rx = re.compile(rf"</{tag_name}\s*>", re.IGNORECASE)
        depth = 0
        cursor = start_idx
        end_idx = len(html_text)
        while cursor < len(html_text):
            next_open = open_rx.search(html_text, cursor)
            next_close = close_rx.search(html_text, cursor)
            if next_close is None:
                break
            if next_open is not None and next_open.start() < next_close.start():
                # Check self-closing
                if not next_open.group(0).rstrip().endswith("/>"):
                    depth += 1
                cursor = next_open.end()
            else:
                depth -= 1
                cursor = next_close.end()
                if depth <= 0:
                    end_idx = cursor
                    break
        blocks.append((start_idx, end_idx, html_text[start_idx:end_idx]))
        pos = max(end_idx, m.end())
    return blocks


def _validate_viewbox(viewbox_val: Optional[str]) -> bool:
    if not viewbox_val:
        return False
    parts = re.split(r"[\s,]+", viewbox_val.strip())
    if len(parts) != 4:
        return False
    try:
        nums = [float(p) for p in parts]
        return nums[2] > 0 and nums[3] > 0
    except ValueError:
        return False


def audit_visual_fact_consistency(
    chapter_html: str,
    our_data_claims: Optional[List[Any]] = None,
) -> Dict[str, Any]:
    """Audits every <svg> and .visual-showcase block for:
    - responsive viewBox
    - <title> and <desc>
    - .sr-only text twin
    - <figcaption class="svg-story">
    - zero inline JS handlers / <script> / javascript: URLs
    - monochrome print legibility (flags ultra-light text fills like #eee/#fff without dark stroke)
    - numeric/year token cross-check from SVG <text> against our_data_claims
    """
    raw_html = chapter_html or ""
    claims_text = _flatten_claims_text(our_data_claims)
    claim_years, claim_numbers = _extract_numeric_and_year_tokens(claims_text)
    claim_tokens_norm = set(claim_years) | set(claim_numbers) | {n.rstrip("%") for n in claim_numbers}
    has_claims = bool(our_data_claims)

    showcase_rx = re.compile(
        r"<(?P<tag>figure|div|section|aside)\b[^>]*\bclass\s*=\s*[\"'][^\"']*\bvisual-showcase\b[^\"']*[\"'][^>]*>",
        re.IGNORECASE,
    )
    svg_rx = re.compile(r"<(?P<tag>svg)\b[^>]*>", re.IGNORECASE)

    showcase_blocks = _extract_balanced_blocks(raw_html, showcase_rx)
    svg_blocks = _extract_balanced_blocks(raw_html, svg_rx)

    # Pair each SVG with its enclosing .visual-showcase (or enclosing <figure>) if present
    figure_rx = re.compile(r"<(?P<tag>figure)\b[^>]*>", re.IGNORECASE)
    figure_blocks = _extract_balanced_blocks(raw_html, figure_rx)

    containers: List[Dict[str, Any]] = []
    used_svg_spans = set()

    for idx, (s_start, s_end, s_html) in enumerate(showcase_blocks):
        inner_svgs = [
            (a, b, h) for (a, b, h) in svg_blocks if a >= s_start and b <= s_end
        ]
        for a, b, _ in inner_svgs:
            used_svg_spans.add((a, b))
        containers.append(
            {
                "index": idx,
                "container_type": "visual-showcase",
                "container_html": s_html,
                "svgs": [h for _, _, h in inner_svgs],
            }
        )

    for a, b, svg_html in svg_blocks:
        if (a, b) in used_svg_spans:
            continue
        # Check if wrapped in a <figure>
        enclosing = svg_html
        ctype = "standalone-svg"
        for f_start, f_end, f_html in figure_blocks:
            if a >= f_start and b <= f_end:
                enclosing = f_html
                ctype = "figure-svg"
                break
        containers.append(
            {
                "index": len(containers),
                "container_type": ctype,
                "container_html": enclosing,
                "svgs": [svg_html],
            }
        )

    visual_reports: List[Dict[str, Any]] = []
    all_issues: List[Dict[str, Any]] = []
    all_hallucinations: List[Dict[str, Any]] = []
    all_print_issues: List[Dict[str, Any]] = []

    for entry in containers:
        v_idx = entry["index"]
        c_html = entry["container_html"]
        svgs = entry["svgs"]
        v_issues: List[str] = []
        v_print_issues: List[Dict[str, Any]] = []
        v_hallucinations: List[Dict[str, Any]] = []

        # Check .sr-only text twin inside container
        sr_match = re.search(
            r"<([a-z0-9]+)\b[^>]*\bclass\s*=\s*[\"'][^\"']*\bsr-only\b[^\"']*[\"'][^>]*>(.*?)</\1>",
            c_html,
            re.IGNORECASE | re.DOTALL,
        )
        has_sr_only = bool(sr_match and _normalize_ws(re.sub(r"<[^>]+>", " ", sr_match.group(2))))
        if not has_sr_only:
            v_issues.append("Missing non-empty .sr-only text twin for accessibility/print parity.")

        # Check <figcaption class="svg-story">
        figcap_match = re.search(
            r"<figcaption\b[^>]*\bclass\s*=\s*[\"'][^\"']*\bsvg-story\b[^\"']*[\"'][^>]*>(.*?)</figcaption>",
            c_html,
            re.IGNORECASE | re.DOTALL,
        )
        has_svg_story = bool(figcap_match and _normalize_ws(re.sub(r"<[^>]+>", " ", figcap_match.group(1))))
        if not has_svg_story:
            v_issues.append('Missing non-empty <figcaption class="svg-story"> narrative pairing.')

        # Check zero inline JS handlers / <script> / javascript: URLs in container
        js_hits = INLINE_JS_HANDLER_RE.findall(c_html)
        has_script_tag = bool(re.search(r"<script\b", c_html, re.IGNORECASE))
        has_js_proto = bool(re.search(r"javascript\s*:", c_html, re.IGNORECASE))
        zero_inline_js = not js_hits and not has_script_tag and not has_js_proto
        if not zero_inline_js:
            v_issues.append("Inline JavaScript handler, <script> tag, or javascript: URL detected in visual block.")

        has_valid_viewbox = bool(svgs)
        has_title = bool(svgs)
        has_desc = bool(svgs)
        extracted_svg_texts: List[str] = []
        extracted_years: List[str] = []
        extracted_numbers: List[str] = []

        if not svgs:
            v_issues.append("Visual showcase container has no <svg> element.")

        for svg_html in svgs:
            # ViewBox check
            vb_m = re.search(r'\bviewBox\s*=\s*["\']([^"\']+)["\']', svg_html, re.IGNORECASE)
            if not _validate_viewbox(vb_m.group(1) if vb_m else None):
                has_valid_viewbox = False
                v_issues.append("SVG missing valid responsive viewBox attribute.")

            # <title> and <desc> check
            title_m = re.search(r"<title\b[^>]*>(.*?)</title>", svg_html, re.IGNORECASE | re.DOTALL)
            if not (title_m and _normalize_ws(html_lib.unescape(title_m.group(1)))):
                has_title = False
                v_issues.append("SVG missing non-empty <title> element.")

            desc_m = re.search(r"<desc\b[^>]*>(.*?)</desc>", svg_html, re.IGNORECASE | re.DOTALL)
            if not (desc_m and _normalize_ws(html_lib.unescape(desc_m.group(1)))):
                has_desc = False
                v_issues.append("SVG missing non-empty <desc> element.")

            # Inspect <text> elements (parse with ET if valid XML, fallback to regex)
            text_nodes: List[Tuple[Dict[str, str], str]] = []
            try:
                # Strip namespaces for clean tag matching
                cleaned_svg = re.sub(r'\s+xmlns(?::\w+)?\s*=\s*["\'][^"\']*["\']', "", svg_html)
                root = ET.fromstring(cleaned_svg)
                for elem in root.iter():
                    tag_local = elem.tag.split("}")[-1].lower()
                    if tag_local in {"text", "tspan"}:
                        txt = _normalize_ws("".join(elem.itertext()))
                        if txt:
                            attrs_low = {k.lower(): v for k, v in elem.attrib.items()}
                            text_nodes.append((attrs_low, txt))
            except ET.ParseError:
                for tm in re.finditer(r"<text\b([^>]*)>(.*?)</text>", svg_html, re.IGNORECASE | re.DOTALL):
                    attr_str, body = tm.group(1), tm.group(2)
                    attrs_low: Dict[str, str] = {}
                    for am in re.finditer(r'([a-zA-Z0-9_-]+)\s*=\s*["\']([^"\']*)["\']', attr_str):
                        attrs_low[am.group(1).lower()] = am.group(2)
                    txt = _normalize_ws(html_lib.unescape(re.sub(r"<[^>]+>", " ", body)))
                    if txt:
                        text_nodes.append((attrs_low, txt))

            seen_text_vals = set()
            for attrs_low, txt in text_nodes:
                if txt not in seen_text_vals:
                    seen_text_vals.add(txt)
                    extracted_svg_texts.append(txt)

                # Monochrome print legibility check
                style_str = attrs_low.get("style", "")
                fill_val = attrs_low.get("fill") or _extract_style_prop(style_str, "fill")
                stroke_val = attrs_low.get("stroke") or _extract_style_prop(style_str, "stroke")
                stroke_w_val = attrs_low.get("stroke-width") or _extract_style_prop(style_str, "stroke-width")

                fill_rgb = _parse_color_to_rgb(fill_val)
                if fill_rgb is not None:
                    lum = _relative_luminance(fill_rgb)
                    if lum >= 0.70:
                        # Check if protected by a dark stroke
                        stroke_rgb = _parse_color_to_rgb(stroke_val)
                        has_dark_stroke = (
                            stroke_rgb is not None
                            and _relative_luminance(stroke_rgb) <= 0.35
                            and stroke_w_val not in {"0", "0px", "none"}
                        )
                        if not has_dark_stroke:
                            issue_obj = {
                                "visual_index": v_idx,
                                "text": _trim_excerpt(txt, 120),
                                "fill": fill_val,
                                "luminance": round(lum, 3),
                                "reason": "Ultra-light SVG text fill lacks dark stroke/contrast for monochrome print.",
                            }
                            v_print_issues.append(issue_obj)
                            all_print_issues.append(issue_obj)

                # Extract numeric/year tokens for cross-checking against our_data_claims
                yrs, nums = _extract_numeric_and_year_tokens(txt)
                for y in yrs:
                    if y not in extracted_years:
                        extracted_years.append(y)
                for n in nums:
                    if n not in extracted_numbers:
                        extracted_numbers.append(n)

                if has_claims:
                    for tok in yrs + nums:
                        norm = tok.rstrip("%")
                        if tok not in claim_tokens_norm and norm not in claim_tokens_norm:
                            halluc = {
                                "visual_index": v_idx,
                                "token": tok,
                                "token_type": "year" if tok in yrs else "numeric",
                                "svg_text_excerpt": _trim_excerpt(txt, 140),
                                "reason": f"SVG token '{tok}' not found in verified our_data_claims.",
                            }
                            v_hallucinations.append(halluc)
                            all_hallucinations.append(halluc)

        if v_print_issues:
            v_issues.append(
                f"Monochrome print legibility warning: {len(v_print_issues)} ultra-light text element(s)."
            )
        if v_hallucinations:
            v_issues.append(
                f"Potential visual fact hallucination: {len(v_hallucinations)} unverified token(s) in SVG text."
            )

        v_passed = len(v_issues) == 0
        visual_reports.append(
            {
                "visual_index": v_idx,
                "container_type": entry["container_type"],
                "passed": v_passed,
                "has_valid_viewbox": has_valid_viewbox,
                "has_title": has_title,
                "has_desc": has_desc,
                "has_sr_only": has_sr_only,
                "has_svg_story": has_svg_story,
                "zero_inline_js": zero_inline_js,
                "monochrome_print_ok": len(v_print_issues) == 0,
                "monochrome_print_issues": v_print_issues,
                "extracted_svg_texts": extracted_svg_texts,
                "extracted_years": extracted_years,
                "extracted_numbers": extracted_numbers,
                "potential_visual_hallucinations": v_hallucinations,
                "issues": v_issues,
            }
        )
        for msg in v_issues:
            all_issues.append({"visual_index": v_idx, "issue": msg})

    return {
        "advisory_only": True,
        "auto_signed": False,
        "visual_count": len(visual_reports),
        "svg_count": len(svg_blocks),
        "claims_checked": has_claims,
        "passed": len(all_issues) == 0,
        "visuals": visual_reports,
        "issues": all_issues,
        "monochrome_print_issues": all_print_issues,
        "potential_visual_hallucinations": all_hallucinations,
    }


# ---------------------------------------------------------------------------
# 4. Cross-Source Contradiction Detector
# ---------------------------------------------------------------------------

def _has_dated_transition_explanation(sentences: Sequence[str], old_val: str, new_val: str) -> Tuple[bool, List[str]]:
    """Checks if chapter text explicitly dates and explains the transition between old_val and new_val."""
    old_rx = re.compile(rf"\b{re.escape(old_val)}\b", re.IGNORECASE)
    new_rx = re.compile(rf"\b{re.escape(new_val)}\b", re.IGNORECASE)
    trans_rxs = [re.compile(p, re.IGNORECASE) for p in TRANSITION_EXPLANATION_PATTERNS]

    # Check single sentences or adjacent sentence pairs
    excerpts: List[str] = []
    for i, sent in enumerate(sentences):
        window = sent
        if i + 1 < len(sentences):
            window = sent + " " + sentences[i + 1]
        has_old = bool(old_rx.search(window))
        has_new = bool(new_rx.search(window))
        if has_old and has_new:
            has_trans_cue = any(rx.search(window) for rx in trans_rxs)
            has_date = bool(EXPLICIT_DATE_PATTERN.search(window))
            if has_trans_cue and has_date:
                excerpts.append(_trim_excerpt(window, 260))
                return True, excerpts
    return False, excerpts


def _extract_entry_text(entry: Any) -> str:
    if isinstance(entry, str):
        return entry
    if isinstance(entry, dict):
        return " ".join(str(v) for v in entry.values() if v is not None)
    return str(entry)


def _find_sentence_with(sentences: Sequence[str], rx: re.Pattern) -> str:
    for s in sentences:
        if rx.search(s):
            return _trim_excerpt(s, 220)
    return ""


def detect_cross_source_contradictions(
    static_text: str,
    current_entries: Optional[List[Any]] = None,
) -> Dict[str, Any]:
    """Detects dated transition conflicts between static chapter text and current
    affairs / official updates (e.g., MP 52 vs 55 districts, GDP base year
    2011-12 vs 2022-23, RBI repo rate or fiscal deficit shifts).

    Distinguishes between:
    - explained_transition: chapter explicitly dates and explains the old-to-new shift
    - unexplained_contradiction: chapter silently mixes old and new values or retains
      an outdated static value without dating/explaining the update
    """
    plain_static, _ = _strip_html(static_text or "", skip_svg=True)
    sentences = _split_sentences(plain_static)
    entries = current_entries or []
    entries_blob = "\n".join(_extract_entry_text(e) for e in entries)

    contradictions: List[Dict[str, Any]] = []
    seen_keys = set()

    def _record_conflict(
        topic_key: str,
        label: str,
        old_val: str,
        new_val: str,
        static_excerpt: str,
        current_excerpt: str,
    ) -> None:
        dedup_key = (topic_key, old_val.lower(), new_val.lower())
        if dedup_key in seen_keys:
            return
        seen_keys.add(dedup_key)

        explained, trans_excerpts = _has_dated_transition_explanation(sentences, old_val, new_val)
        contradictions.append(
            {
                "conflict_type": topic_key,
                "label": label,
                "old_value": old_val,
                "new_value": new_val,
                "status": "explained_transition" if explained else "unexplained_contradiction",
                "is_silent_contradiction": not explained,
                "static_excerpt": static_excerpt,
                "current_excerpt": current_excerpt,
                "transition_excerpts": trans_excerpts,
                "note": (
                    f"Transition from {old_val} to {new_val} is explicitly dated and explained."
                    if explained
                    else f"Unexplained conflict between {old_val} and {new_val}; date and explain the transition."
                ),
            }
        )

    # Rule 1: Madhya Pradesh district count (52 or 53 vs 55)
    mp_old_rx = re.compile(r"\b(52|53)\s+districts?\b", re.IGNORECASE)
    mp_new_rx = re.compile(r"\b(55)\s+districts?\b", re.IGNORECASE)
    mp_context = bool(re.search(r"\b(?:madhya pradesh|mp\b|bhopal|mauganj|pandhurna|maihar)", plain_static + " " + entries_blob, re.IGNORECASE))
    if mp_context:
        m_old_static = mp_old_rx.search(plain_static)
        m_new_static = mp_new_rx.search(plain_static)
        m_new_curr = mp_new_rx.search(entries_blob)
        if m_old_static and (m_new_static or m_new_curr):
            old_v = m_old_static.group(1)
            new_v = (m_new_curr or m_new_static).group(1)
            _record_conflict(
                topic_key="mp_district_count",
                label="Madhya Pradesh District Count",
                old_val=old_v,
                new_val=new_v,
                static_excerpt=_find_sentence_with(sentences, mp_old_rx),
                current_excerpt=_trim_excerpt(
                    next((_extract_entry_text(e) for e in entries if mp_new_rx.search(_extract_entry_text(e))), "")
                    or _find_sentence_with(sentences, mp_new_rx)
                ),
            )

    # Rule 2: India GDP base year (2011-12 vs 2022-23)
    gdp_context = bool(re.search(r"\b(?:gdp|gva|base year|national accounts|mospi)\b", plain_static + " " + entries_blob, re.IGNORECASE))
    gdp_old_rx = re.compile(r"\b(2011-12)\b")
    gdp_new_rx = re.compile(r"\b(2022-23)\b")
    if gdp_context:
        g_old = gdp_old_rx.search(plain_static)
        g_new_static = gdp_new_rx.search(plain_static)
        g_new_curr = gdp_new_rx.search(entries_blob)
        if g_old and (g_new_static or g_new_curr):
            _record_conflict(
                topic_key="gdp_base_year",
                label="GDP Base Year",
                old_val="2011-12",
                new_val="2022-23",
                static_excerpt=_find_sentence_with(sentences, gdp_old_rx),
                current_excerpt=_trim_excerpt(
                    next((_extract_entry_text(e) for e in entries if gdp_new_rx.search(_extract_entry_text(e))), "")
                    or _find_sentence_with(sentences, gdp_new_rx)
                ),
            )

    # Rule 3: RBI Repo Rate conflicts
    repo_rx = re.compile(r"\brepo\s+rate\b[^.]{0,45}?(\d+(?:\.\d+)?)\s*%", re.IGNORECASE)
    static_repos = [m.group(1) for m in repo_rx.finditer(plain_static)]
    curr_repos = [m.group(1) for m in repo_rx.finditer(entries_blob)]
    if static_repos and curr_repos:
        for sr in static_repos:
            for cr in curr_repos:
                if float(sr) != float(cr):
                    _record_conflict(
                        topic_key="rbi_repo_rate",
                        label="RBI Repo Rate",
                        old_val=f"{sr}%",
                        new_val=f"{cr}%",
                        static_excerpt=_find_sentence_with(sentences, repo_rx),
                        current_excerpt=_trim_excerpt(
                            next((_extract_entry_text(e) for e in entries if repo_rx.search(_extract_entry_text(e))), "")
                        ),
                    )
    elif len({float(r) for r in static_repos}) >= 2:
        unique_repos: List[str] = []
        for r in static_repos:
            if r not in unique_repos:
                unique_repos.append(r)
        _record_conflict(
            topic_key="rbi_repo_rate",
            label="RBI Repo Rate",
            old_val=f"{unique_repos[0]}%",
            new_val=f"{unique_repos[1]}%",
            static_excerpt=_find_sentence_with(sentences, repo_rx),
            current_excerpt="",
        )

    # Rule 4: Fiscal Deficit (% of GDP) conflicts
    fd_rx = re.compile(r"\bfiscal\s+deficit\b[^.]{0,55}?(\d+(?:\.\d+)?)\s*%", re.IGNORECASE)
    static_fds = [m.group(1) for m in fd_rx.finditer(plain_static)]
    curr_fds = [m.group(1) for m in fd_rx.finditer(entries_blob)]
    if static_fds and curr_fds:
        for sf in static_fds:
            for cf in curr_fds:
                if float(sf) != float(cf):
                    _record_conflict(
                        topic_key="fiscal_deficit",
                        label="Fiscal Deficit (% of GDP)",
                        old_val=f"{sf}%",
                        new_val=f"{cf}%",
                        static_excerpt=_find_sentence_with(sentences, fd_rx),
                        current_excerpt=_trim_excerpt(
                            next((_extract_entry_text(e) for e in entries if fd_rx.search(_extract_entry_text(e))), "")
                        ),
                    )
    elif len({float(f) for f in static_fds}) >= 2:
        unique_fds: List[str] = []
        for f in static_fds:
            if f not in unique_fds:
                unique_fds.append(f)
        _record_conflict(
            topic_key="fiscal_deficit",
            label="Fiscal Deficit (% of GDP)",
            old_val=f"{unique_fds[0]}%",
            new_val=f"{unique_fds[1]}%",
            static_excerpt=_find_sentence_with(sentences, fd_rx),
            current_excerpt="",
        )

    # Rule 5: Structured current_entries with explicit old_value / new_value
    for entry in entries:
        if isinstance(entry, dict) and entry.get("old_value") and entry.get("new_value"):
            old_v = str(entry["old_value"]).strip()
            new_v = str(entry["new_value"]).strip()
            if old_v.lower() == new_v.lower():
                continue
            old_pat = re.compile(rf"\b{re.escape(old_v)}\b", re.IGNORECASE)
            if old_pat.search(plain_static):
                metric_label = str(entry.get("metric") or entry.get("topic") or "Structured Metric")
                topic_key = re.sub(r"[^a-z0-9]+", "_", metric_label.lower()).strip("_") or "structured_metric"
                _record_conflict(
                    topic_key=topic_key,
                    label=metric_label,
                    old_val=old_v,
                    new_val=new_v,
                    static_excerpt=_find_sentence_with(sentences, old_pat),
                    current_excerpt=_trim_excerpt(_extract_entry_text(entry)),
                )

    unexplained_count = sum(1 for c in contradictions if c["is_silent_contradiction"])
    explained_count = sum(1 for c in contradictions if not c["is_silent_contradiction"])

    return {
        "advisory_only": True,
        "auto_signed": False,
        "contradictions": contradictions,
        "total_detected": len(contradictions),
        "unexplained_count": unexplained_count,
        "explained_transition_count": explained_count,
        "passed": unexplained_count == 0,
    }


# ---------------------------------------------------------------------------
# 5. Unified Owner Review Scorecard (JSON + 1-Page Markdown)
# ---------------------------------------------------------------------------

def _render_owner_scorecard_markdown(scorecard: Dict[str, Any]) -> str:
    """Renders a clean, scannable 1-page Markdown Owner Review Scorecard.
    Strictly zero U+2013/U+2014 dashes.
    """
    st = scorecard["storytelling"]
    bt = scorecard["blind_transfer"]
    va = scorecard["visual_audit"]
    cc = scorecard["cross_source_contradictions"]
    rollup = scorecard["summary"]

    lines: List[str] = [
        f"# Owner Quality & Storytelling Scorecard: {scorecard['subject']} / {scorecard['chapter_id']}",
        "",
        f"- **Schema Version:** `{scorecard['schema_version']}`",
        f"- **Owner Gate Status:** `{scorecard['owner_gate_status']}` (`auto_signed: {scorecard['auto_signed']}`, `advisory_only: {scorecard['advisory_only']}`)",
        f"- **Advisory Recommendation:** `{scorecard['overall_advisory_status']}`",
        f"- **Evaluated At (UTC):** `{scorecard['evaluated_at']}`",
        "",
        "## 1. Core Storytelling Criteria (Outcome-Based)",
        "| Criterion | Status | Evidence Excerpt |",
        "| --- | --- | --- |",
    ]
    for crit_key, crit_val in st["criteria"].items():
        excerpt = crit_val["evidence_excerpts"][0] if crit_val["evidence_excerpts"] else crit_val["note"]
        excerpt_safe = excerpt.replace("|", "/").replace("\n", " ")[:140]
        lines.append(f"| `{crit_key}` | `{crit_val['status']}` | {excerpt_safe} |")

    banned_status = "CLEAN" if st["banned_templates"]["passed"] else f"VIOLATIONS ({len(st['banned_templates']['violations'])})"
    lines.extend(
        [
            "",
            f"- **Banned Phase Templates:** `{banned_status}`",
            f"- **Comprehensive Depth Dimensions Covered:** `{rollup['depth_dimensions_covered']}/{rollup['depth_dimensions_total']}`",
            "",
            "## 2. Blind Learner-Transfer Probes",
            f"- **Self-Contained Pass Rate:** `{bt['passed_count']}/{bt['total_probes']}`",
        ]
    )
    for p in bt["probes"]:
        lines.append(f"  - `{p['category']}`: `{p['verdict']}` (confidence: {p['confidence']})")

    lines.extend(
        [
            "",
            "## 3. Visual & Fact Consistency Audit",
            f"- **Visual Blocks Audited:** `{va['visual_count']}` (`svg_count: {va['svg_count']}`, `passed: {va['passed']}`)",
            f"- **Monochrome Print Warnings:** `{len(va['monochrome_print_issues'])}`",
            f"- **Potential Visual Hallucinations:** `{len(va['potential_visual_hallucinations'])}`",
            "",
            "## 4. Cross-Source Contradiction Check",
            f"- **Unexplained Contradictions:** `{cc['unexplained_count']}`",
            f"- **Dated & Explained Transitions:** `{cc['explained_transition_count']}`",
        ]
    )
    for c in cc["contradictions"][:5]:
        lines.append(f"  - `{c['label']}` ({c['old_value']} vs {c['new_value']}): `{c['status']}`")

    lines.extend(
        [
            "",
            "## Owner Sign-Off Notice",
            "This scorecard is strictly advisory (`advisory_only: True`, `auto_signed: False`). "
            "Human Owner review is required before any pipeline gate approval.",
        ]
    )
    return "\n".join(lines) + "\n"


def generate_owner_scorecard(
    subject: str,
    chapter_id: str,
    chapter_html: str,
    our_data_claims: Optional[List[Any]] = None,
    current_entries: Optional[List[Any]] = None,
    use_ai: bool = False,
) -> Dict[str, Any]:
    """Combines all 4 evaluators into a clean JSON + Markdown 1-page Owner Review
    Scorecard (`schema_version: "step4.quality_scorecard.v1"`, `auto_signed: False`,
    `advisory_only: True`).
    """
    storytelling = evaluate_storytelling(
        chapter_html=chapter_html,
        subject=subject,
        topic_id=chapter_id,
        use_ai=use_ai,
    )
    blind_transfer = run_blind_transfer_test(
        chapter_html=chapter_html,
        subject=subject,
        use_ai=use_ai,
    )
    visual_audit = audit_visual_fact_consistency(
        chapter_html=chapter_html,
        our_data_claims=our_data_claims,
    )
    contradictions = detect_cross_source_contradictions(
        static_text=chapter_html,
        current_entries=current_entries or [],
    )

    all_passed = (
        storytelling["summary"]["passed"]
        and blind_transfer["self_contained"]
        and visual_audit["passed"]
        and contradictions["passed"]
    )

    scorecard: Dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "auto_signed": False,
        "advisory_only": True,
        "owner_gate_status": "PENDING_OWNER_REVIEW",
        "overall_advisory_status": (
            "READY_FOR_OWNER_REVIEW" if all_passed else "NEEDS_REVISION_ADVISORY"
        ),
        "subject": subject,
        "chapter_id": chapter_id,
        "evaluated_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "summary": {
            "storytelling_passed": storytelling["summary"]["passed"],
            "criteria_passed": storytelling["summary"]["criteria_passed"],
            "criteria_total": storytelling["summary"]["criteria_total"],
            "banned_templates_clean": storytelling["banned_templates"]["passed"],
            "depth_dimensions_covered": storytelling["summary"]["depth_dimensions_covered"],
            "depth_dimensions_total": storytelling["summary"]["depth_dimensions_total"],
            "blind_transfer_passed": blind_transfer["passed_count"],
            "blind_transfer_total": blind_transfer["total_probes"],
            "visual_audit_passed": visual_audit["passed"],
            "visual_issues_count": len(visual_audit["issues"]),
            "unexplained_contradictions": contradictions["unexplained_count"],
            "explained_transitions": contradictions["explained_transition_count"],
        },
        "storytelling": storytelling,
        "blind_transfer": blind_transfer,
        "visual_audit": visual_audit,
        "cross_source_contradictions": contradictions,
    }
    scorecard["markdown_scorecard"] = _render_owner_scorecard_markdown(scorecard)
    return scorecard
