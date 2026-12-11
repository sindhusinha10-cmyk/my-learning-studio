"""
step3/quality_gate.py: Phase 2 Unified Book Quality Gate, Active Critics & P11 Consistency.

Follows TEACHING-STANDARD-02.md ("Freedom in Form, Rigor in Outcomes"):
- Bans legacy .phase-trigger / .phase-mech / .phase-mechanism / .phase-outcome / .phase-trap templates.
- Never enforces rigid beat counts or visual quotas.
- ZERO U+2013 (en-dash) and ZERO U+2014 (em-dash) characters anywhere.

Core capabilities:
1. Active 5 Critics replacing static ADVISORY stubs:
   CRIT-STAKES, CRIT-FLOW, CRIT-FRAME, CRIT-DATE, CRIT-MP.
2. AC-STORY-06 Claim-Lineage & Quote Grounding verifier (returns yellow ungrounded_spans).
3. N-gram Verbatim-Copy Copyright Guard (3C/4C) against Step 0 source chunks,
   exempting <blockquote> and Constitutional Article / Section legal definitions.
4. Hard Legacy Contamination Quarantine Gate (NEEDS_CLEAN_REGEN).
5. P11 Cross-Chapter & Cross-Subject Consistency checker (conflicting dates/figures
   and broken chapter cross-references).
6. Max-2-Retry 4D Repair Circuit Breaker (escalates to OWNER_TRIAGE after attempt >= 2).
7. Unified run_gate_check() returning structured implementation/testing/validation
   report dicts + proactive suggestions[] list.
"""

from __future__ import annotations

import datetime
import re
from html.parser import HTMLParser
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

try:
    from .book_readiness_v2 import (
        BANNED_PHASE_TOKENS,
        FORBIDDEN_DASHES_RE,
        evaluate_book_readiness,
    )
except ImportError:
    from book_readiness_v2 import (
        BANNED_PHASE_TOKENS,
        FORBIDDEN_DASHES_RE,
        evaluate_book_readiness,
    )

SCHEMA_VERSION = "step3.quality_gate.v2"

# Active critic signal patterns (outcome-oriented, no rigid beat/visual quotas)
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
    r"\btension\b",
    r"\bchallenge\b",
    r"\bpressure\b",
    r"\bconflict\b",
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

EXPLICIT_DATE_RE = re.compile(
    r"\b(?:FY\s*\d{2,4}(?:-\d{2,4})?|"
    r"(?:1[789]\d{2}|20\d{2})(?:-\d{2,4})?|"
    r"(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+(?:\d{1,2},?\s+)?\d{4}|"
    r"as of\s+(?:[A-Za-z]+\s+)?20\d{2}|"
    r"Census\s+\d{4})\b",
    re.IGNORECASE,
)

VAGUE_TIME_RE = re.compile(
    r"\b(?:currently|recently|nowadays|at present|these days|presently|lately)\b",
    re.IGNORECASE,
)

# Quote and factual span extractors for AC-STORY-06
QUOTE_SPAN_RE = re.compile(r'"([^"\n]{8,400})"|\u201c([^\u201d\n]{8,400})\u201d')
STAT_SPAN_RE = re.compile(
    r"\b(?:\d+(?:\.\d+)?\s*%|"
    r"(?:Rs\.?|INR|USD|\$)\s*\d[\d,]*(?:\.\d+)?(?:\s*(?:crore|lakh|billion|million|trillion))?|"
    r"\d+(?:\.\d+)?\s*(?:crore|lakh|billion|million|trillion|bps|basis points))\b",
    re.IGNORECASE,
)
YEAR_SPAN_RE = re.compile(r"\b(?:1[789]\d{2}|20\d{2})\b")

# Constitutional Article / Section legal definition exemption detector
LEGAL_DEF_REF_RE = re.compile(
    r"\b(?:Article|Section|Schedule)\s+\d+[A-Z]?(?:\(\d+\))?\b",
    re.IGNORECASE,
)
LEGAL_DEF_CUE_RE = re.compile(
    r"\b(?:shall|provides?\s+that|states?\s+that|reads?\s+as|defines?|declares?\s+that|"
    r"guarantees?|no\s+person\s+shall|the\s+state\s+shall|procedure\s+established\s+by\s+law|"
    r"constitution\s+of\s+india|indian\s+penal\s+code|bharatiya\s+nyaya\s+sanhita)\b",
    re.IGNORECASE,
)

# P11 extraction patterns
ENTITY_DATE_PATTERNS: Tuple[re.Pattern[str], ...] = (
    re.compile(
        r"\b([A-Z][A-Za-z0-9&\-]+(?:\s+[A-Z][A-Za-z0-9&\-]+){0,5})\s+"
        r"(?:was\s+)?(?:launched|enacted|passed|adopted|established|founded|started|began|signed|introduced|implemented|formed|carved\s+out|held)\s+"
        r"(?:in|on(?:\s+[A-Za-z]+\s+\d{1,2},?)?)\s+(1[789]\d{2}|20\d{2})\b"
    ),
    re.compile(
        r"\b([A-Z][A-Za-z0-9&\-]+(?:\s+[A-Z][A-Za-z0-9&\-]+){0,5})\s*"
        r"\((1[789]\d{2}|20\d{2})\)"
    ),
    re.compile(
        r"\b([A-Z][A-Za-z0-9&\-]+(?:\s+[A-Z][A-Za-z0-9&\-]+){0,5}\s+(?:Act|Movement|Commission|Mission|Scheme|Policy|Treaty|Revolt|Pact|Reform|Constitution))\s*"
        r"(?:,?\s+of\s+|,?\s+)(1[789]\d{2}|20\d{2})\b"
    ),
)

METRIC_FIGURE_RE = re.compile(
    r"\b(repo\s+rate|fiscal\s+deficit|gdp\s+growth|inflation\s+target|mp\s+districts|"
    r"madhya\s+pradesh\s+districts|literacy\s+rate|sex\s+ratio|gst\s+rate|"
    r"statutory\s+liquidity\s+ratio|cash\s+reserve\s+ratio)\b"
    r"[^.\n]{0,45}?\b(\d+(?:\.\d+)?\s*%?)\b",
    re.IGNORECASE,
)

TRANSITION_CUES_RE = re.compile(
    r"\b(?:earlier|previously|formerly|prior\s+to|revised\s+from|updated\s+from|"
    r"increased\s+from|reduced\s+from|changed\s+from|expanded\s+from|from\s+\d+(?:\.\d+)?%?\s+to)\b",
    re.IGNORECASE,
)

CHAPTER_REF_TEXT_RE = re.compile(
    r"\b(?:see\s+|refer\s+to\s+|in\s+)?(?:Chapter|Ch\.?)\s+(\d{1,3})\b",
    re.IGNORECASE,
)
CHAPTER_REF_ATTR_RE = re.compile(
    r"(?:href=[\"']#ch(?:apter)?[_-]?(\d{1,3})[\"']|data-ref-chapter=[\"'](?:ch(?:apter)?[_-]?)?(\d{1,3})[\"'])",
    re.IGNORECASE,
)

STOPWORDS = frozenset({
    "the", "a", "an", "and", "or", "of", "to", "in", "on", "at", "by", "for",
    "with", "is", "are", "was", "were", "be", "been", "being", "that", "this",
    "it", "as", "from", "its", "their", "our", "we", "they", "he", "she",
})


def _utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _normalize_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def _tokenize_words(text: str) -> List[str]:
    return re.findall(r"[a-z0-9]+", (text or "").lower())


def _trim_excerpt(text: str, max_len: int = 220) -> str:
    s = _normalize_ws(text)
    if len(s) <= max_len:
        return s
    return s[: max_len - 3].rstrip() + "..."


class _ChapterHTMLParser(HTMLParser):
    """Extracts plain text, paragraphs, list counts, blockquotes, and <q> spans."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._skip_depth = 0
        self._skip_tags = {"script", "style", "svg"}
        self.all_chunks: List[str] = []
        self.non_blockquote_chunks: List[str] = []
        self._blockquote_depth = 0
        self._blockquote_buf: List[str] = []
        self.blockquotes: List[str] = []
        self._q_depth = 0
        self._q_buf: List[str] = []
        self.q_spans: List[str] = []
        self.paragraph_count = 0
        self.list_item_count = 0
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
        if t in {"p", "div", "section", "article", "li", "h1", "h2", "h3", "h4", "br", "blockquote", "figcaption"}:
            self.all_chunks.append("\n")
            if self._blockquote_depth == 0:
                self.non_blockquote_chunks.append("\n")
        if t == "blockquote":
            if self._blockquote_depth == 0:
                self._blockquote_buf = []
            self._blockquote_depth += 1
        elif t == "q":
            if self._q_depth == 0:
                self._q_buf = []
            self._q_depth += 1
        elif t == "p":
            self.paragraph_count += 1
            self._in_p = True
            self._p_buf = []
        elif t == "li":
            self.list_item_count += 1

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in self._skip_tags and self._skip_depth > 0:
            self._skip_depth -= 1
            return
        if self._skip_depth > 0:
            return
        if t == "blockquote" and self._blockquote_depth > 0:
            self._blockquote_depth -= 1
            if self._blockquote_depth == 0:
                bq = _normalize_ws("".join(self._blockquote_buf))
                if bq:
                    self.blockquotes.append(bq)
                self._blockquote_buf = []
        elif t == "q" and self._q_depth > 0:
            self._q_depth -= 1
            if self._q_depth == 0:
                qs = _normalize_ws("".join(self._q_buf))
                if qs:
                    self.q_spans.append(qs)
                self._q_buf = []
        elif t == "p" and self._in_p:
            p_text = _normalize_ws("".join(self._p_buf))
            if p_text:
                self.paragraphs.append(p_text)
            self._in_p = False
            self._p_buf = []

    def handle_data(self, data: str) -> None:
        if self._skip_depth > 0:
            return
        self.all_chunks.append(data)
        if self._blockquote_depth > 0:
            self._blockquote_buf.append(data)
        else:
            self.non_blockquote_chunks.append(data)
        if self._q_depth > 0:
            self._q_buf.append(data)
        if self._in_p:
            self._p_buf.append(data)

    def get_plain_text(self) -> str:
        lines = [_normalize_ws(line) for line in "".join(self.all_chunks).splitlines()]
        return "\n".join(line for line in lines if line)

    def get_non_blockquote_text(self) -> str:
        lines = [_normalize_ws(line) for line in "".join(self.non_blockquote_chunks).splitlines()]
        return "\n".join(line for line in lines if line)


def _parse_chapter(chapter_html: str) -> _ChapterHTMLParser:
    parser = _ChapterHTMLParser()
    parser.feed(chapter_html or "")
    parser.close()
    return parser


def _split_sentences(text: str) -> List[str]:
    if not text:
        return []
    out: List[str] = []
    for block in text.splitlines():
        block = _normalize_ws(block)
        if not block:
            continue
        for part in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(])", block):
            cleaned = _normalize_ws(part)
            if len(cleaned) >= 10:
                out.append(cleaned)
    return out


def _find_matching_excerpts(
    sentences: Sequence[str],
    patterns: Sequence[str],
    max_excerpts: int = 2,
) -> Tuple[List[str], List[str]]:
    excerpts: List[str] = []
    hits: List[str] = []
    compiled = [re.compile(p, re.IGNORECASE) for p in patterns]
    seen: Set[str] = set()
    for sent in sentences:
        for pat, rx in zip(patterns, compiled):
            if rx.search(sent):
                trimmed = _trim_excerpt(sent)
                if trimmed not in seen:
                    seen.add(trimmed)
                    excerpts.append(trimmed)
                if pat not in hits:
                    hits.append(pat)
                break
        if len(excerpts) >= max_excerpts:
            break
    return excerpts, hits


# ---------------------------------------------------------------------------
# 1. Active 5 Critics (Replacing Static ADVISORY Stubs)
# ---------------------------------------------------------------------------

def evaluate_active_critics(
    chapter_html: str,
    domain_profile: str = "exam_psc",
    subject: str = "",
) -> Dict[str, Any]:
    """Actively evaluates CRIT-STAKES, CRIT-FLOW, CRIT-FRAME, CRIT-DATE, CRIT-MP.

    Replaces the 5 static ADVISORY stubs with real content checks while adhering to
    TEACHING-STANDARD-02.md (no rigid beat or visual quotas).
    """
    parsed = _parse_chapter(chapter_html)
    plain_text = parsed.get_plain_text()
    sentences = _split_sentences(plain_text)
    opening_sentences = _split_sentences(plain_text[:1200]) or sentences[:5]
    profile = (domain_profile or "exam_psc").strip().lower()

    # CRIT-STAKES
    stakes_excerpts, _ = _find_matching_excerpts(opening_sentences, STAKES_PATTERNS, max_excerpts=2)
    stakes_passed = len(stakes_excerpts) > 0
    crit_stakes = {
        "criterion": "CRIT-STAKES",
        "active_check": True,
        "applicable": True,
        "passed": stakes_passed,
        "status": "PASS" if stakes_passed else "FAIL",
        "evidence_excerpts": stakes_excerpts,
        "note": (
            "Opening establishes real-world stakes, tension, or curiosity."
            if stakes_passed
            else "Opening lacks a clear curiosity hook or real-world stakes."
        ),
    }

    # CRIT-FLOW
    flow_excerpts, flow_hits = _find_matching_excerpts(sentences, FLOW_CAUSAL_PATTERNS, max_excerpts=3)
    p_count = max(parsed.paragraph_count, len(parsed.paragraphs))
    li_count = parsed.list_item_count
    list_ratio = li_count / max(p_count + li_count, 1)
    robotic_list_dump = li_count >= 6 and (p_count == 0 or list_ratio > 0.72)
    flow_passed = (len(flow_hits) >= 2 or len(flow_excerpts) >= 2) and not robotic_list_dump
    crit_flow = {
        "criterion": "CRIT-FLOW",
        "active_check": True,
        "applicable": True,
        "passed": flow_passed,
        "status": "PASS" if flow_passed else "FAIL",
        "evidence_excerpts": flow_excerpts,
        "robotic_list_dump_risk": robotic_list_dump,
        "prose_paragraphs": p_count,
        "list_items": li_count,
        "note": (
            "Robotic list-dumping detected; convert bullet wall into causal prose."
            if robotic_list_dump
            else (
                "Narrative uses active causal continuity across explanatory prose."
                if flow_passed
                else "Insufficient causal transitions connecting ideas."
            )
        ),
    }

    # CRIT-FRAME
    frame_excerpts, _ = _find_matching_excerpts(sentences, FRAME_PATTERNS, max_excerpts=2)
    frame_passed = len(frame_excerpts) > 0
    crit_frame = {
        "criterion": "CRIT-FRAME",
        "active_check": True,
        "applicable": True,
        "passed": frame_passed,
        "status": "PASS" if frame_passed else "FAIL",
        "evidence_excerpts": frame_excerpts,
        "note": (
            "Clear conceptual mental model or framing detected."
            if frame_passed
            else "Missing an explicit conceptual frame or mental model."
        ),
    }

    # CRIT-DATE
    dated_excerpts: List[str] = []
    undated_warnings: List[str] = []
    for sent in sentences:
        has_date = bool(EXPLICIT_DATE_RE.search(sent))
        has_vague = bool(VAGUE_TIME_RE.search(sent))
        if has_date and len(dated_excerpts) < 3:
            dated_excerpts.append(_trim_excerpt(sent))
        if has_vague and not has_date and len(undated_warnings) < 3:
            undated_warnings.append(_trim_excerpt(sent))
    if profile in {"exam_psc", "current_affairs"}:
        date_passed = len(dated_excerpts) > 0 and len(undated_warnings) == 0
    else:
        date_passed = len(undated_warnings) == 0
    crit_date = {
        "criterion": "CRIT-DATE",
        "active_check": True,
        "applicable": True,
        "passed": date_passed,
        "status": "PASS" if date_passed else "FAIL",
        "evidence_excerpts": dated_excerpts,
        "undated_claim_excerpts": undated_warnings,
        "note": (
            "Temporal claims are explicitly anchored to dates or fiscal periods."
            if date_passed
            else (
                f"Found {len(undated_warnings)} undated vague temporal claim(s)."
                if undated_warnings
                else "No explicit dates, years, or fiscal periods found."
            )
        ),
    }

    # CRIT-MP
    mp_excerpts, _ = _find_matching_excerpts(sentences, MP_LINKAGE_PATTERNS, max_excerpts=3)
    mp_required = profile == "exam_psc"
    mp_passed = (len(mp_excerpts) > 0) if mp_required else True
    crit_mp = {
        "criterion": "CRIT-MP",
        "active_check": True,
        "applicable": mp_required,
        "passed": mp_passed,
        "status": "PASS" if mp_passed else "FAIL",
        "evidence_excerpts": mp_excerpts,
        "note": (
            "Madhya Pradesh linkage is explicitly grounded in the chapter."
            if mp_excerpts
            else (
                "No Madhya Pradesh linkage detected for exam_psc chapter."
                if mp_required
                else "MP linkage not required for non-exam_psc domain profile."
            )
        ),
    }

    criteria = {
        "CRIT-STAKES": crit_stakes,
        "CRIT-FLOW": crit_flow,
        "CRIT-FRAME": crit_frame,
        "CRIT-DATE": crit_date,
        "CRIT-MP": crit_mp,
    }
    failed_criteria = [k for k, v in criteria.items() if not v["passed"]]
    return {
        "passed": len(failed_criteria) == 0,
        "status": "PASS" if len(failed_criteria) == 0 else "FAIL",
        "passed_count": len(criteria) - len(failed_criteria),
        "total_count": len(criteria),
        "failed_criteria": failed_criteria,
        "criteria": criteria,
        "rigid_quotas_enforced": False,
        "subject": subject,
        "domain_profile": profile,
    }


# ---------------------------------------------------------------------------
# 2. AC-STORY-06 Claim-Lineage & Quote Grounding Verifier
# ---------------------------------------------------------------------------

def _normalize_claim_records(claims: Optional[Sequence[Any]]) -> List[Dict[str, str]]:
    records: List[Dict[str, str]] = []
    if not claims:
        return records
    for idx, item in enumerate(claims):
        if isinstance(item, dict):
            cid = str(item.get("claim_id") or item.get("id") or f"claim_{idx + 1}")
            parts = [
                str(item.get("text") or ""),
                str(item.get("quote") or ""),
                str(item.get("claim") or ""),
                str(item.get("date") or ""),
                str(item.get("value") or ""),
                str(item.get("source") or ""),
            ]
            combined = _normalize_ws(" ".join(p for p in parts if p))
            records.append({"claim_id": cid, "text": combined})
        else:
            records.append({"claim_id": f"claim_{idx + 1}", "text": _normalize_ws(str(item))})
    return records


def _match_quote_to_claims(quote_text: str, claim_records: Sequence[Dict[str, str]]) -> Optional[str]:
    q_norm = " ".join(_tokenize_words(quote_text))
    if not q_norm:
        return None
    q_tokens = [t for t in q_norm.split() if t not in STOPWORDS]
    for rec in claim_records:
        c_norm = " ".join(_tokenize_words(rec["text"]))
        if not c_norm:
            continue
        if q_norm in c_norm:
            return rec["claim_id"]
        if q_tokens:
            c_set = set(c_norm.split())
            overlap = sum(1 for t in q_tokens if t in c_set) / len(q_tokens)
            if overlap >= 0.85 and len(q_tokens) >= 3:
                return rec["claim_id"]
    return None


def _match_token_to_claims(token_text: str, claim_records: Sequence[Dict[str, str]]) -> Optional[str]:
    needle = re.sub(r"\s+", "", token_text.lower())
    for rec in claim_records:
        haystack = re.sub(r"\s+", "", rec["text"].lower())
        if needle and needle in haystack:
            return rec["claim_id"]
    return None


def verify_claim_lineage(
    chapter_html: str,
    claims: Optional[Sequence[Any]] = None,
    check_stats_and_dates: bool = True,
) -> Dict[str, Any]:
    """AC-STORY-06 Claim-Lineage & Quote Grounding verifier.

    Extracts quoted strings and key dates/stats from chapter prose and checks
    them against Step 2 claims. Returns a yellow ungrounded_spans list whenever
    an invented quote or ungrounded key date/stat is found.
    """
    parsed = _parse_chapter(chapter_html)
    plain_text = parsed.get_plain_text()
    claim_records = _normalize_claim_records(claims)

    grounded_spans: List[Dict[str, Any]] = []
    ungrounded_spans: List[Dict[str, Any]] = []
    error_codes: List[str] = []

    # 1. Extract quoted strings from plain text and <q> tags
    candidate_quotes: List[str] = []
    seen_quotes: Set[str] = set()
    for m in QUOTE_SPAN_RE.finditer(plain_text):
        q_raw = _normalize_ws(m.group(1) or m.group(2) or "")
        if len(q_raw.split()) >= 3 and q_raw not in seen_quotes:
            seen_quotes.add(q_raw)
            candidate_quotes.append(q_raw)
    for qs in parsed.q_spans:
        if len(qs.split()) >= 3 and qs not in seen_quotes:
            seen_quotes.add(qs)
            candidate_quotes.append(qs)

    ungrounded_quote_count = 0
    for q_text in candidate_quotes:
        matched_cid = _match_quote_to_claims(q_text, claim_records)
        if matched_cid:
            grounded_spans.append({
                "span": q_text,
                "kind": "quote",
                "claim_id": matched_cid,
                "highlight": "green",
            })
        else:
            ungrounded_quote_count += 1
            ungrounded_spans.append({
                "span": q_text,
                "kind": "quote",
                "highlight": "yellow",
                "error_code": "UNGROUNDED_QUOTE_OR_SCENE",
                "reason": "Quoted string or dialogue is absent from Step 2 claim ledger.",
            })
            if "UNGROUNDED_QUOTE_OR_SCENE" not in error_codes:
                error_codes.append("UNGROUNDED_QUOTE_OR_SCENE")

    # 2. Check key stats and years against Step 2 claims (when claims are supplied)
    if check_stats_and_dates and claim_records:
        seen_facts: Set[str] = set()
        for m in STAT_SPAN_RE.finditer(plain_text):
            val = _normalize_ws(m.group(0))
            key = val.lower()
            if key in seen_facts:
                continue
            seen_facts.add(key)
            matched_cid = _match_token_to_claims(val, claim_records)
            if matched_cid:
                grounded_spans.append({
                    "span": val,
                    "kind": "stat",
                    "claim_id": matched_cid,
                    "highlight": "green",
                })
            else:
                ungrounded_spans.append({
                    "span": val,
                    "kind": "stat",
                    "highlight": "yellow",
                    "error_code": "UNGROUNDED_STAT",
                    "reason": f"Statistic '{val}' not verified in Step 2 claim ledger.",
                })
                if "UNGROUNDED_STAT" not in error_codes:
                    error_codes.append("UNGROUNDED_STAT")

        seen_years: Set[str] = set()
        for m in YEAR_SPAN_RE.finditer(plain_text):
            yr = m.group(0)
            if yr in seen_years:
                continue
            seen_years.add(yr)
            matched_cid = _match_token_to_claims(yr, claim_records)
            if matched_cid:
                grounded_spans.append({
                    "span": yr,
                    "kind": "date",
                    "claim_id": matched_cid,
                    "highlight": "green",
                })
            else:
                ungrounded_spans.append({
                    "span": yr,
                    "kind": "date",
                    "highlight": "yellow",
                    "error_code": "UNGROUNDED_DATE",
                    "reason": f"Year '{yr}' not verified in Step 2 claim ledger.",
                })
                if "UNGROUNDED_DATE" not in error_codes:
                    error_codes.append("UNGROUNDED_DATE")

    total_checked = len(grounded_spans) + len(ungrounded_spans)
    grounding_ratio = 1.0 if total_checked == 0 else round(len(grounded_spans) / total_checked, 4)
    passed = len(ungrounded_spans) == 0

    return {
        "criterion": "AC-STORY-06",
        "passed": passed,
        "status": "PASS" if passed else "FAIL",
        "claims_count": len(claim_records),
        "quote_count": len(candidate_quotes),
        "ungrounded_quote_count": ungrounded_quote_count,
        "grounded_spans": grounded_spans,
        "ungrounded_spans": ungrounded_spans,
        "grounding_ratio": grounding_ratio,
        "error_codes": error_codes,
    }


# ---------------------------------------------------------------------------
# 3. N-gram Verbatim-Copy Copyright Guard (3C/4C)
# ---------------------------------------------------------------------------

def _is_constitutional_legal_definition(sentence: str) -> bool:
    """Returns True if sentence quotes or defines a Constitutional Article / Section."""
    return bool(LEGAL_DEF_REF_RE.search(sentence) and LEGAL_DEF_CUE_RE.search(sentence))


def check_verbatim_copyright(
    chapter_html: str,
    source_chunks: Optional[Sequence[Any]] = None,
    ngram_size: int = 8,
) -> Dict[str, Any]:
    """N-gram Verbatim-Copy Copyright Guard (3C/4C).

    Flags long verbatim word n-gram overlaps against Step 0 source chunks while
    exempting <blockquote> passages and Constitutional Article / Section legal definitions.
    """
    n = max(4, int(ngram_size))
    parsed = _parse_chapter(chapter_html)
    exempted_spans: List[Dict[str, str]] = []

    for bq in parsed.blockquotes:
        exempted_spans.append({
            "exemption_reason": "blockquote",
            "excerpt": _trim_excerpt(bq),
        })

    non_bq_text = parsed.get_non_blockquote_text()
    non_exempt_sentences: List[str] = []
    for sent in _split_sentences(non_bq_text):
        if _is_constitutional_legal_definition(sent):
            exempted_spans.append({
                "exemption_reason": "constitutional_legal_definition",
                "excerpt": _trim_excerpt(sent),
            })
        else:
            non_exempt_sentences.append(sent)

    if not source_chunks:
        return {
            "criterion": "COPYRIGHT-NGRAM-3C-4C",
            "passed": True,
            "status": "PASS",
            "ngram_size": n,
            "flagged_overlaps": [],
            "exempted_spans": exempted_spans,
            "error_codes": [],
        }

    # Index n-grams from Step 0 source chunks
    source_ngrams: Dict[Tuple[str, ...], str] = {}
    for idx, chunk in enumerate(source_chunks):
        if isinstance(chunk, dict):
            sid = str(chunk.get("chunk_id") or chunk.get("source_id") or chunk.get("id") or f"src_{idx + 1}")
            text = str(chunk.get("text") or chunk.get("content") or "")
        else:
            sid = f"src_{idx + 1}"
            text = str(chunk or "")
        words = _tokenize_words(text)
        for i in range(0, max(0, len(words) - n + 1)):
            gram = tuple(words[i : i + n])
            if gram not in source_ngrams:
                source_ngrams[gram] = sid

    # Scan non-exempt chapter sentences for overlapping n-grams
    flagged_overlaps: List[Dict[str, Any]] = []
    seen_phrases: Set[str] = set()
    for sent in non_exempt_sentences:
        words = _tokenize_words(sent)
        if len(words) < n:
            continue
        i = 0
        while i <= len(words) - n:
            gram = tuple(words[i : i + n])
            if gram in source_ngrams:
                sid = source_ngrams[gram]
                # Extend contiguous verbatim match
                end = i + n
                while end < len(words) and tuple(words[end - n + 1 : end + 1]) in source_ngrams:
                    end += 1
                phrase = " ".join(words[i:end])
                if phrase not in seen_phrases:
                    seen_phrases.add(phrase)
                    flagged_overlaps.append({
                        "source_id": sid,
                        "word_count": end - i,
                        "matched_phrase": phrase,
                        "sentence_excerpt": _trim_excerpt(sent),
                        "error_code": "VERBATIM_COPY_RISK",
                    })
                i = end
            else:
                i += 1

    passed = len(flagged_overlaps) == 0
    return {
        "criterion": "COPYRIGHT-NGRAM-3C-4C",
        "passed": passed,
        "status": "PASS" if passed else "FAIL",
        "ngram_size": n,
        "flagged_overlaps": flagged_overlaps,
        "exempted_spans": exempted_spans,
        "error_codes": [] if passed else ["VERBATIM_COPY_RISK"],
    }


# ---------------------------------------------------------------------------
# 4. Hard Legacy Contamination Quarantine Gate (NEEDS_CLEAN_REGEN)
# ---------------------------------------------------------------------------

def check_legacy_contamination(chapter_html: str) -> Dict[str, Any]:
    """Hard Legacy Contamination Quarantine Gate.

    Blocks any chapter containing banned phase-* template tokens
    (.phase-trigger, .phase-mech, .phase-mechanism, .phase-outcome, .phase-trap)
    and quarantines it with NEEDS_CLEAN_REGEN.
    """
    raw = chapter_html or ""
    violations: List[Dict[str, str]] = []
    for token in BANNED_PHASE_TOKENS:
        rx = re.compile(re.escape(token), re.IGNORECASE)
        matches = list(rx.finditer(raw))
        if matches:
            first = matches[0]
            start = max(0, first.start() - 30)
            end = min(len(raw), first.end() + 50)
            violations.append({
                "token": token,
                "occurrences": str(len(matches)),
                "excerpt": _normalize_ws(raw[start:end]),
            })

    contaminated = len(violations) > 0
    return {
        "criterion": "LEGACY-QUARANTINE-GATE",
        "passed": not contaminated,
        "blocked": contaminated,
        "quarantine_status": "NEEDS_CLEAN_REGEN" if contaminated else "CLEAN",
        "status": "NEEDS_CLEAN_REGEN" if contaminated else "PASS",
        "checked_tokens": list(BANNED_PHASE_TOKENS),
        "violations": violations,
        "error_codes": ["NEEDS_CLEAN_REGEN"] if contaminated else [],
    }


# ---------------------------------------------------------------------------
# 5. P11 Cross-Chapter & Cross-Subject Consistency Checker
# ---------------------------------------------------------------------------

def _normalize_chapter_num(chapter_id: str) -> Optional[str]:
    m = re.search(r"(\d{1,3})", str(chapter_id or ""))
    if not m:
        return None
    return str(int(m.group(1)))


def check_p11_consistency(
    chapters: Sequence[Dict[str, Any]],
    known_chapter_ids: Optional[Sequence[str]] = None,
) -> Dict[str, Any]:
    """P11 Cross-Chapter & Cross-Subject Consistency checker.

    Detects:
    - Conflicting dates/years for the same entity/event/Act across chapters or subjects.
    - Conflicting numerical figures for the same metric across chapters or subjects.
    - Broken chapter cross-references (e.g., 'See Chapter 9' when Chapter 9 is absent).
    """
    # Build known chapter number registry
    known_nums: Set[str] = set()
    for ch in chapters or []:
        num = _normalize_chapter_num(str(ch.get("chapter_id") or ""))
        if num:
            known_nums.add(num)
    for cid in known_chapter_ids or []:
        num = _normalize_chapter_num(str(cid))
        if num:
            known_nums.add(num)

    # Track entity -> {year: [occurrences]} and metric -> {value: [occurrences]}
    entity_years: Dict[str, Dict[str, List[Dict[str, str]]]] = {}
    metric_values: Dict[str, Dict[str, List[Dict[str, str]]]] = {}
    broken_refs: List[Dict[str, Any]] = []

    for ch in chapters or []:
        subject = str(ch.get("subject") or "unknown").strip().lower()
        chapter_id = str(ch.get("chapter_id") or "unknown").strip()
        raw_html = str(ch.get("html") or ch.get("text") or "")
        plain_text = _parse_chapter(raw_html).get_plain_text()

        # Structured facts if supplied
        for fact in ch.get("facts") or []:
            if not isinstance(fact, dict):
                continue
            entity = _normalize_ws(str(fact.get("entity") or "")).lower()
            if not entity:
                continue
            if fact.get("year") is not None:
                yr = str(fact["year"]).strip()
                entity_years.setdefault(entity, {}).setdefault(yr, []).append({
                    "subject": subject,
                    "chapter_id": chapter_id,
                    "excerpt": f"{entity}: {yr}",
                })
            if fact.get("value") is not None:
                val = _normalize_ws(str(fact["value"])).lower()
                metric_values.setdefault(entity, {}).setdefault(val, []).append({
                    "subject": subject,
                    "chapter_id": chapter_id,
                    "excerpt": f"{entity}: {val}",
                })

        # Automatic sentence-level extraction
        for sent in _split_sentences(plain_text):
            has_transition = bool(TRANSITION_CUES_RE.search(sent))
            if not has_transition:
                for rx in ENTITY_DATE_PATTERNS:
                    for m in rx.finditer(sent):
                        ent = _normalize_ws(m.group(1)).lower()
                        yr = m.group(2)
                        if len(ent) < 3 or ent in {"the", "in", "on", "this", "that"}:
                            continue
                        entity_years.setdefault(ent, {}).setdefault(yr, []).append({
                            "subject": subject,
                            "chapter_id": chapter_id,
                            "excerpt": _trim_excerpt(sent, 160),
                        })

                for m in METRIC_FIGURE_RE.finditer(sent):
                    metric = _normalize_ws(m.group(1)).lower()
                    val = re.sub(r"\s+", "", m.group(2).lower())
                    metric_values.setdefault(metric, {}).setdefault(val, []).append({
                        "subject": subject,
                        "chapter_id": chapter_id,
                        "excerpt": _trim_excerpt(sent, 160),
                    })

        # Broken chapter cross-references
        if known_nums:
            referenced_nums: Set[str] = set()
            for m in CHAPTER_REF_TEXT_RE.finditer(plain_text):
                referenced_nums.add(str(int(m.group(1))))
            for m in CHAPTER_REF_ATTR_RE.finditer(raw_html):
                num_str = m.group(1) or m.group(2)
                if num_str:
                    referenced_nums.add(str(int(num_str)))
            for ref_num in sorted(referenced_nums, key=int):
                if ref_num not in known_nums:
                    broken_refs.append({
                        "conflict_type": "broken_cross_reference",
                        "error_code": "P11_BROKEN_CROSS_REFERENCE",
                        "severity": "high",
                        "subject": subject,
                        "chapter_id": chapter_id,
                        "referenced_chapter": f"Chapter {ref_num}",
                        "reason": f"Cross-reference to Chapter {ref_num} does not match any known chapter.",
                    })

    date_conflicts: List[Dict[str, Any]] = []
    for ent, yr_map in entity_years.items():
        if len(yr_map) > 1:
            subjects_involved = sorted({
                occ["subject"] for occs in yr_map.values() for occ in occs
            })
            is_cross_subject = len(subjects_involved) > 1
            date_conflicts.append({
                "conflict_type": "cross_subject_date_conflict" if is_cross_subject else "cross_chapter_date_conflict",
                "error_code": "P11_CROSS_SUBJECT_DATE_CONFLICT" if is_cross_subject else "P11_CROSS_CHAPTER_DATE_CONFLICT",
                "severity": "high",
                "entity": ent,
                "conflicting_years": sorted(yr_map.keys()),
                "subjects": subjects_involved,
                "occurrences": yr_map,
            })

    figure_conflicts: List[Dict[str, Any]] = []
    for metric, val_map in metric_values.items():
        if len(val_map) > 1:
            subjects_involved = sorted({
                occ["subject"] for occs in val_map.values() for occ in occs
            })
            figure_conflicts.append({
                "conflict_type": "figure_conflict",
                "error_code": "P11_FIGURE_CONFLICT",
                "severity": "high",
                "entity": metric,
                "conflicting_values": sorted(val_map.keys()),
                "subjects": subjects_involved,
                "occurrences": val_map,
            })

    conflicts = date_conflicts + figure_conflicts + broken_refs
    error_codes = sorted({c["error_code"] for c in conflicts})
    passed = len(conflicts) == 0

    return {
        "criterion": "P11-CONSISTENCY",
        "passed": passed,
        "status": "PASS" if passed else "FAIL",
        "chapters_inspected": len(chapters or []),
        "date_conflicts": date_conflicts,
        "figure_conflicts": figure_conflicts,
        "broken_cross_references": broken_refs,
        "conflicts": conflicts,
        "error_codes": error_codes,
    }


# ---------------------------------------------------------------------------
# 6. Max-2-Retry 4D Repair Circuit Breaker
# ---------------------------------------------------------------------------

def evaluate_repair_circuit_breaker(
    attempt: int,
    failed_checks: Optional[Sequence[str]] = None,
    attempt_diffs: Optional[Sequence[Dict[str, Any]]] = None,
    max_retries: int = 2,
) -> Dict[str, Any]:
    """Max-2-Retry 4D Repair Circuit Breaker.

    - When failed_checks is empty: returns HEALTHY / NONE.
    - When failed_checks is non-empty and attempt < max_retries: returns RETRY_4D / AUTO_REPAIR.
    - When failed_checks is non-empty and attempt >= max_retries (default 2):
      opens circuit and escalates to OWNER_TRIAGE.
    """
    attempts_used = max(0, int(attempt))
    limit = max(1, int(max_retries))
    failures = list(failed_checks or [])
    diffs = list(attempt_diffs or [])

    if not failures:
        return {
            "status": "HEALTHY",
            "action": "NONE",
            "attempt": attempts_used,
            "max_retries": limit,
            "retries_remaining": max(0, limit - attempts_used),
            "escalated": False,
            "circuit_open": False,
            "failed_checks": [],
            "attempt_diffs": diffs,
            "reason": "All blocking quality gates passed; no 4D repair required.",
        }

    if attempts_used >= limit:
        return {
            "status": "OWNER_TRIAGE",
            "action": "OWNER_TRIAGE",
            "attempt": attempts_used,
            "max_retries": limit,
            "retries_remaining": 0,
            "escalated": True,
            "circuit_open": True,
            "failed_checks": failures,
            "attempt_diffs": diffs,
            "reason": (
                f"Max {limit} automated 4D repair attempts reached (attempt={attempts_used}); "
                "circuit open and escalated to OWNER_TRIAGE."
            ),
        }

    return {
        "status": "RETRY_4D",
        "action": "AUTO_REPAIR",
        "attempt": attempts_used,
        "next_attempt": attempts_used + 1,
        "max_retries": limit,
        "retries_remaining": limit - attempts_used,
        "escalated": False,
        "circuit_open": False,
        "failed_checks": failures,
        "attempt_diffs": diffs,
        "reason": (
            f"Automated 4D repair permitted (attempt {attempts_used + 1} of {limit})."
        ),
    }


class RepairCircuitBreaker:
    """Stateful per-chapter 4D repair circuit breaker (max 2 retries -> OWNER_TRIAGE)."""

    def __init__(self, max_retries: int = 2) -> None:
        self.max_retries = max(1, int(max_retries))
        self._state: Dict[str, Dict[str, Any]] = {}

    def record_attempt(
        self,
        chapter_key: str,
        failed_checks: Sequence[str],
        diff_summary: str = "",
    ) -> Dict[str, Any]:
        entry = self._state.setdefault(chapter_key, {"attempt": 0, "diffs": []})
        if failed_checks:
            entry["attempt"] += 1
            entry["diffs"].append({
                "attempt": entry["attempt"],
                "failed_checks": list(failed_checks),
                "diff_summary": diff_summary,
                "recorded_at": _utc_now(),
            })
        return evaluate_repair_circuit_breaker(
            attempt=entry["attempt"],
            failed_checks=failed_checks,
            attempt_diffs=entry["diffs"],
            max_retries=self.max_retries,
        )

    def get_state(self, chapter_key: str) -> Dict[str, Any]:
        entry = self._state.get(chapter_key, {"attempt": 0, "diffs": []})
        return {
            "chapter_key": chapter_key,
            "attempt": entry["attempt"],
            "max_retries": self.max_retries,
            "diffs": list(entry["diffs"]),
        }


# ---------------------------------------------------------------------------
# 7. Unified run_gate_check()
# ---------------------------------------------------------------------------

def run_gate_check(
    chapter_html: str,
    subject: str = "",
    chapter_id: str = "",
    domain_profile: str = "exam_psc",
    claims: Optional[Sequence[Any]] = None,
    source_chunks: Optional[Sequence[Any]] = None,
    peer_chapters: Optional[Sequence[Dict[str, Any]]] = None,
    known_chapter_ids: Optional[Sequence[str]] = None,
    repair_attempt: int = 0,
    attempt_diffs: Optional[Sequence[Dict[str, Any]]] = None,
    ngram_size: int = 8,
    require_code_snippets: bool = False,
) -> Dict[str, Any]:
    """Unified Phase 2 Quality Gate orchestrator.

    Runs:
      1. Hard Legacy Contamination Quarantine Gate (NEEDS_CLEAN_REGEN)
      2. Zero-Dash Check (U+2013 / U+2014)
      3. Active 5 Critics (CRIT-STAKES, CRIT-FLOW, CRIT-FRAME, CRIT-DATE, CRIT-MP)
      4. AC-STORY-06 Claim-Lineage & Quote Grounding verifier
      5. N-gram Verbatim-Copy Copyright Guard (3C/4C)
      6. Multi-Domain Book Readiness v2 (exam_psc, current_affairs, technical, general)
      7. P11 Cross-Chapter & Cross-Subject Consistency checker
      8. Max-2-Retry 4D Repair Circuit Breaker (escalates to OWNER_TRIAGE after attempt >= 2)

    Returns structured implementation / testing / validation report dicts + proactive suggestions[].
    """
    raw_html = chapter_html or ""
    profile = (domain_profile or "exam_psc").strip().lower()
    subj = (subject or "").strip().lower()
    cid = str(chapter_id or "ch01")

    legacy_res = check_legacy_contamination(raw_html)
    dash_count = len(FORBIDDEN_DASHES_RE.findall(raw_html))
    dash_res = {
        "criterion": "ZERO-UNICODE-DASH",
        "passed": dash_count == 0,
        "status": "PASS" if dash_count == 0 else "FAIL",
        "forbidden_dash_count": dash_count,
        "error_codes": [] if dash_count == 0 else ["FORBIDDEN_UNICODE_DASH"],
    }

    critics_res = evaluate_active_critics(raw_html, domain_profile=profile, subject=subj)
    lineage_res = verify_claim_lineage(raw_html, claims=claims)
    copyright_res = check_verbatim_copyright(raw_html, source_chunks=source_chunks, ngram_size=ngram_size)
    readiness_res = evaluate_book_readiness(
        raw_html,
        domain_profile=profile,
        subject=subj,
        claims=claims,
        require_code_snippets=require_code_snippets,
    )

    p11_chapters: List[Dict[str, Any]] = [
        {"subject": subj or "default", "chapter_id": cid, "html": raw_html}
    ]
    if peer_chapters:
        p11_chapters.extend(peer_chapters)
    p11_res = check_p11_consistency(p11_chapters, known_chapter_ids=known_chapter_ids)

    checks: Dict[str, Any] = {
        "legacy_quarantine": legacy_res,
        "zero_dash": dash_res,
        "active_critics": critics_res,
        "ac_story_06_lineage": lineage_res,
        "copyright_ngram": copyright_res,
        "book_readiness": readiness_res,
        "p11_consistency": p11_res,
    }

    failed_checks: List[str] = [name for name, res in checks.items() if not res.get("passed", False)]
    circuit_res = evaluate_repair_circuit_breaker(
        attempt=repair_attempt,
        failed_checks=failed_checks,
        attempt_diffs=attempt_diffs,
        max_retries=2,
    )

    if legacy_res["blocked"]:
        verdict = "NEEDS_CLEAN_REGEN"
    elif circuit_res["escalated"]:
        verdict = "OWNER_TRIAGE"
    elif failed_checks:
        verdict = "FAIL"
    else:
        verdict = "PASS"

    passed = verdict == "PASS"

    # Build proactive suggestions[] list
    suggestions: List[Dict[str, Any]] = []
    if legacy_res["blocked"]:
        suggestions.append({
            "category": "legacy_quarantine",
            "severity": "critical",
            "target": cid,
            "message": "Chapter contains legacy phase-* template tokens and is quarantined as NEEDS_CLEAN_REGEN.",
            "actionable_fix": "Regenerate chapter cleanly under TEACHING-STANDARD-02.md without phase-* templates.",
        })
    if not dash_res["passed"]:
        suggestions.append({
            "category": "typography_hygiene",
            "severity": "high",
            "target": cid,
            "message": f"Found {dash_count} forbidden U+2013/U+2014 dash character(s).",
            "actionable_fix": "Replace all en-dashes and em-dashes with plain ASCII '-'.",
        })
    for crit_name in critics_res["failed_criteria"]:
        suggestions.append({
            "category": "active_critic",
            "severity": "medium",
            "target": crit_name,
            "message": critics_res["criteria"][crit_name]["note"],
            "actionable_fix": f"Strengthen {crit_name} naturally in prose without rigid template boxes.",
        })
    if not lineage_res["passed"]:
        suggestions.append({
            "category": "claim_lineage",
            "severity": "high",
            "target": "AC-STORY-06",
            "message": f"{len(lineage_res['ungrounded_spans'])} ungrounded span(s) highlighted in yellow.",
            "actionable_fix": "Verify or remove ungrounded quotes, dates, and stats against the Step 2 claim ledger.",
        })
    if not copyright_res["passed"]:
        suggestions.append({
            "category": "copyright_guard",
            "severity": "high",
            "target": "COPYRIGHT-NGRAM-3C-4C",
            "message": f"Detected {len(copyright_res['flagged_overlaps'])} verbatim n-gram overlap(s) with Step 0 sources.",
            "actionable_fix": "Paraphrase overlapping prose in original teaching voice or move primary quotes into <blockquote>.",
        })
    if not p11_res["passed"]:
        suggestions.append({
            "category": "p11_consistency",
            "severity": "high",
            "target": "P11-CONSISTENCY",
            "message": f"Detected {len(p11_res['conflicts'])} cross-chapter or cross-subject consistency conflict(s).",
            "actionable_fix": "Reconcile conflicting dates/figures to the canonical source and fix broken chapter cross-references.",
        })
    for rs in readiness_res.get("suggestions", []):
        suggestions.append(rs)
    if circuit_res["escalated"]:
        suggestions.append({
            "category": "owner_triage",
            "severity": "critical",
            "target": cid,
            "message": "Automated 4D repair exhausted max 2 retries; escalated to OWNER_TRIAGE.",
            "actionable_fix": "Review attempt diffs in Editorial Studio and resolve manually before approving.",
        })

    # Structured 3-report bundle compatible with db_store.record_step_bundle()
    now_ts = _utc_now()
    test_results = [
        {
            "check": name,
            "passed": bool(res.get("passed", False)),
            "status": str(res.get("status", "FAIL")),
        }
        for name, res in checks.items()
    ]
    passed_count = sum(1 for r in test_results if r["passed"])
    failed_count = len(test_results) - passed_count

    implementation_report: Dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "status": "PASS" if passed else "FAIL",
        "generated_at": now_ts,
        "subject": subj,
        "chapter_id": cid,
        "domain_profile": profile,
        "teaching_standard": "TEACHING-STANDARD-02",
        "rigid_quotas_enforced": False,
        "gates_executed": list(checks.keys()),
        "metrics": {
            "word_count": readiness_res["word_count"],
            "critics_passed": critics_res["passed_count"],
            "critics_total": critics_res["total_count"],
            "grounding_ratio": lineage_res["grounding_ratio"],
            "ungrounded_spans_count": len(lineage_res["ungrounded_spans"]),
            "verbatim_overlaps_count": len(copyright_res["flagged_overlaps"]),
            "p11_conflicts_count": len(p11_res["conflicts"]),
            "repair_attempt": repair_attempt,
        },
    }

    testing_report: Dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "status": "PASS" if failed_count == 0 else "FAIL",
        "generated_at": now_ts,
        "passed_count": passed_count,
        "failed_count": failed_count,
        "total_count": len(test_results),
        "test_results": test_results,
    }

    validation_report: Dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "status": "PASS" if passed else "FAIL",
        "verdict": verdict,
        "quarantine_status": legacy_res["quarantine_status"],
        "owner_gate_auto_approved": False,
        "generated_at": now_ts,
        "failed_checks": failed_checks,
        "ungrounded_spans": lineage_res["ungrounded_spans"],
        "verbatim_overlaps": copyright_res["flagged_overlaps"],
        "p11_conflicts": p11_res["conflicts"],
        "circuit_breaker": circuit_res,
    }

    return {
        "schema_version": SCHEMA_VERSION,
        "subject": subj,
        "chapter_id": cid,
        "domain_profile": profile,
        "verdict": verdict,
        "passed": passed,
        "quarantine_status": legacy_res["quarantine_status"],
        "circuit_breaker": circuit_res,
        "checks": checks,
        "implementation": implementation_report,
        "testing": testing_report,
        "validation": validation_report,
        "suggestions": suggestions,
    }
