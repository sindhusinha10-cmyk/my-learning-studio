"""
step3/book_readiness_v2.py: Multi-Domain Story & Technical Readiness Evaluator.

Follows TEACHING-STANDARD-02.md ("Freedom in Form, Rigor in Outcomes"):
- Bans legacy .phase-trigger / .phase-mech / .phase-mechanism / .phase-outcome / .phase-trap templates.
- Never enforces rigid beat counts or visual quotas.
- Enforces domain-specific outcome rigor across 4 domain profiles:
  1. exam_psc:
     - modern-history / history: >= 99% real grounded prose (no fictional framing).
     - polity / economy: labelled fiction allowed ONLY when explicitly labelled
       AND containing 0 real facts (no dates, percentages, currency, Articles/Sections, Acts)
       inside the fictional block.
     - geography / science: grounded real-world mechanisms and fact-clean analogies.
  2. current_affairs:
     - Dated primary-source updates required; flags undated vague temporal claims.
  3. technical:
     - Syntax-checked runnable Python code snippet verification via ast.parse.
  4. general:
     - Coherent, template-free, dash-clean explanatory narrative.
"""

from __future__ import annotations

import ast
import html as html_lib
import re
import textwrap
from html.parser import HTMLParser
from typing import Any, Dict, List, Optional, Sequence, Tuple

SCHEMA_VERSION = "step3.book_readiness.v2"

SUPPORTED_DOMAIN_PROFILES: Tuple[str, ...] = (
    "exam_psc",
    "current_affairs",
    "technical",
    "general",
)

BANNED_PHASE_TOKENS: Tuple[str, ...] = (
    "phase-trigger",
    "phase-mech",
    "phase-mechanism",
    "phase-outcome",
    "phase-trap",
)

FORBIDDEN_DASHES_RE = re.compile(r"[\u2013\u2014]")

# Subjects under exam_psc with strict >= 99% real-grounded history rule
STRICT_REAL_GROUNDED_SUBJECTS = frozenset({
    "modern-history",
    "modern_history",
    "history",
    "ancient-history",
    "ancient_history",
    "medieval-history",
    "medieval_history",
    "indian-history",
    "indian_history",
})

# Subjects under exam_psc permitting labelled fiction with 0 facts inside fiction
LABELLED_FICTION_SUBJECTS = frozenset({
    "polity",
    "economy",
    "indian-economy",
    "indian_economy",
    "indian-polity",
    "indian_polity",
})

# Fact patterns that must NOT appear inside a labelled fiction block
FACT_IN_FICTION_PATTERNS: Tuple[Tuple[str, re.Pattern[str]], ...] = (
    ("percentage", re.compile(r"\b\d+(?:\.\d+)?\s*%")),
    ("currency_figure", re.compile(r"\b(?:Rs\.?|INR|USD|\$)\s*\d[\d,]*(?:\.\d+)?", re.IGNORECASE)),
    ("scale_figure", re.compile(r"\b\d+(?:\.\d+)?\s*(?:crore|lakh|billion|million|trillion|bps|basis points)\b", re.IGNORECASE)),
    ("year_or_fy", re.compile(r"\b(?:FY\s*\d{2,4}(?:-\d{2,4})?|(?:1[789]\d{2}|20\d{2})(?:-\d{2,4})?)\b", re.IGNORECASE)),
    ("constitutional_article", re.compile(r"\b(?:Article|Section|Schedule)\s+\d+[A-Z]?\b", re.IGNORECASE)),
    ("statute_act", re.compile(r"\b[A-Z][A-Za-z]+\s+Act,?\s+(?:1[89]\d{2}|20\d{2})\b")),
)

# Fiction markers (HTML attributes/classes or explicit text labels)
FICTION_ATTR_CLASS_RE = re.compile(
    r"(?:fiction|illustrative-scenario|hypothetical-box|fictional-analogy|story-analogy)",
    re.IGNORECASE,
)
FICTION_TEXT_LABEL_RE = re.compile(
    r"(?:\[\s*(?:Fictional|Illustrative|Hypothetical)[^\]]*\]|"
    r"\b(?:Fictional\s+(?:Scenario|Example|Analogy|Case)|"
    r"Illustrative\s+(?:Scenario|Story|Example)|"
    r"Hypothetical\s+(?:Scenario|Example|Case))\s*:)",
    re.IGNORECASE,
)
UNLABELLED_FICTION_CUES_RE = re.compile(
    r"\b(?:imagine\s+a\s+fictional|suppose\s+a\s+fictional|let\s+us\s+invent\s+a\s+character|"
    r"fictional\s+(?:village|town|citizen|farmer|merchant|character)\s+named)\b",
    re.IGNORECASE,
)

# Current affairs date & primary source patterns
EXPLICIT_DATE_RE = re.compile(
    r"\b(?:"
    r"20\d{2}-\d{2}-\d{2}|"
    r"FY\s*\d{2,4}(?:-\d{2,4})?|"
    r"(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+20\d{2}|"
    r"(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+20\d{2}|"
    r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\.?\s+\d{1,2},?\s+20\d{2}|"
    r"Q[1-4]\s*(?:FY)?\s*20\d{2}|"
    r"as\s+of\s+(?:[A-Za-z]+\s+)?20\d{2}|"
    r"20\d{2}-\d{2,4}|"
    r"\b20[12]\d\b"
    r")",
    re.IGNORECASE,
)

VAGUE_TIME_RE = re.compile(
    r"\b(?:currently|recently|nowadays|at present|these days|presently|lately)\b",
    re.IGNORECASE,
)

PRIMARY_SOURCE_RE = re.compile(
    r"\b(?:"
    r"PIB|Press Information Bureau|RBI|Reserve Bank of India|SEBI|NITI Aayog|"
    r"Economic Survey|Union Budget|MP Budget|Gazette|Supreme Court|High Court|"
    r"Parliament|Lok Sabha|Rajya Sabha|Ministry of|Department of|"
    r"MOSPI|NSO|CAG|Election Commission|Finance Commission|ISRO|DRDO|"
    r"WHO|UN|UNESCO|IMF|World Bank|WTO|IPCC|Official Release|Notification"
    r")\b",
    re.IGNORECASE,
)

# HTML code block & markdown fenced code extractors
HTML_PYTHON_CODE_RE = re.compile(
    r"<code\b([^>]*)>(.*?)</code>",
    re.IGNORECASE | re.DOTALL,
)
FENCED_PYTHON_CODE_RE = re.compile(
    r"```(?:python|py)\s*\n(.*?)```",
    re.IGNORECASE | re.DOTALL,
)


def _normalize_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


class _SimpleHTMLStripper(HTMLParser):
    """Extracts plain text and labelled fiction blocks from HTML."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._skip_depth = 0
        self._skip_tags = {"script", "style", "svg"}
        self.text_chunks: List[str] = []
        self._fiction_stack: List[str] = []
        self._fiction_buf: List[str] = []
        self.fiction_blocks: List[Dict[str, str]] = []

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        t = tag.lower()
        if t in self._skip_tags:
            self._skip_depth += 1
            return
        if self._skip_depth > 0:
            return
        if t in {"p", "div", "section", "article", "aside", "li", "h1", "h2", "h3", "h4", "br", "blockquote"}:
            self.text_chunks.append("\n")

        attr_map = {k.lower(): (v or "") for k, v in attrs}
        cls = attr_map.get("class", "")
        data_fiction = attr_map.get("data-fiction", "").lower()
        data_role = attr_map.get("data-role", "").lower()
        is_fiction = (
            data_fiction in {"true", "1", "yes"}
            or "fiction" in data_role
            or bool(FICTION_ATTR_CLASS_RE.search(cls))
        )
        if is_fiction and not self._fiction_stack:
            self._fiction_stack.append(t)
            self._fiction_buf = []
        elif self._fiction_stack:
            self._fiction_stack.append(t)

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in self._skip_tags and self._skip_depth > 0:
            self._skip_depth -= 1
            return
        if self._skip_depth > 0:
            return
        if self._fiction_stack:
            self._fiction_stack.pop()
            if not self._fiction_stack:
                content = _normalize_ws("".join(self._fiction_buf))
                if content:
                    self.fiction_blocks.append({"source": "html_block", "text": content})
                self._fiction_buf = []

    def handle_data(self, data: str) -> None:
        if self._skip_depth > 0:
            return
        self.text_chunks.append(data)
        if self._fiction_stack:
            self._fiction_buf.append(data)

    def get_text(self) -> str:
        raw = "".join(self.text_chunks)
        lines = [_normalize_ws(line) for line in raw.splitlines()]
        return "\n".join(line for line in lines if line)


def _extract_plain_and_fiction(chapter_html: str) -> Tuple[str, List[Dict[str, str]]]:
    parser = _SimpleHTMLStripper()
    parser.feed(chapter_html or "")
    parser.close()
    plain_text = parser.get_text()
    fiction_blocks = list(parser.fiction_blocks)

    # Also detect inline text-labelled fiction paragraphs not wrapped in a fiction HTML class
    existing_texts = {b["text"] for b in fiction_blocks}
    for line in plain_text.splitlines():
        if FICTION_TEXT_LABEL_RE.search(line) and line not in existing_texts:
            fiction_blocks.append({"source": "text_label", "text": line})
            existing_texts.add(line)

    return plain_text, fiction_blocks


def check_labelled_fiction_isolation(
    chapter_html: str,
    allow_labelled_fiction: bool = True,
) -> Dict[str, Any]:
    """Verifies labelled fiction blocks contain 0 real facts (dates, stats, Articles, Acts).

    When allow_labelled_fiction is False (e.g., modern-history), any fiction block fails.
    """
    plain_text, fiction_blocks = _extract_plain_and_fiction(chapter_html)
    violations: List[Dict[str, Any]] = []
    unlabelled_warnings: List[str] = []

    # Check for unlabelled fiction cues outside labelled blocks
    labelled_joined = "\n".join(b["text"] for b in fiction_blocks)
    for line in plain_text.splitlines():
        if UNLABELLED_FICTION_CUES_RE.search(line) and line not in labelled_joined:
            unlabelled_warnings.append(line[:200])

    if not allow_labelled_fiction:
        for idx, block in enumerate(fiction_blocks):
            violations.append({
                "block_index": idx,
                "error_code": "FICTION_DISALLOWED_IN_SUBJECT",
                "excerpt": block["text"][:200],
                "reason": "Fictional framing is not permitted in this real-grounded subject.",
            })
        for excerpt in unlabelled_warnings:
            violations.append({
                "block_index": -1,
                "error_code": "UNLABELLED_FICTION_IN_REAL_SUBJECT",
                "excerpt": excerpt,
                "reason": "Unlabelled fictional scenario detected in a >= 99% real-grounded subject.",
            })
    else:
        for idx, block in enumerate(fiction_blocks):
            text = block["text"]
            found_facts: List[Dict[str, str]] = []
            for fact_kind, rx in FACT_IN_FICTION_PATTERNS:
                for m in rx.finditer(text):
                    found_facts.append({"kind": fact_kind, "match": m.group(0)})
            if found_facts:
                violations.append({
                    "block_index": idx,
                    "error_code": "FACTS_INSIDE_FICTION",
                    "excerpt": text[:200],
                    "facts_found": found_facts,
                    "reason": (
                        "Labelled fiction must contain 0 real facts/figures/dates/Articles "
                        "so learners never confuse analogy with exam facts."
                    ),
                })
        for excerpt in unlabelled_warnings:
            violations.append({
                "block_index": -1,
                "error_code": "UNLABELLED_FICTION_DETECTED",
                "excerpt": excerpt,
                "reason": "Fictional scenario must be explicitly labelled (e.g., data-fiction='true' or [Illustrative Scenario]).",
            })

    total_words = max(len(plain_text.split()), 1)
    fiction_words = sum(len(b["text"].split()) for b in fiction_blocks)
    real_grounded_ratio = max(0.0, 1.0 - (fiction_words / total_words))

    return {
        "passed": len(violations) == 0,
        "status": "PASS" if len(violations) == 0 else "FAIL",
        "allow_labelled_fiction": allow_labelled_fiction,
        "fiction_block_count": len(fiction_blocks),
        "fiction_word_count": fiction_words,
        "total_word_count": total_words,
        "real_grounded_ratio": round(real_grounded_ratio, 4),
        "violations": violations,
    }


def check_current_affairs_readiness(chapter_html: str) -> Dict[str, Any]:
    """Checks current_affairs chapters for dated primary-source updates."""
    plain_text, _ = _extract_plain_and_fiction(chapter_html)
    sentences = [
        _normalize_ws(s)
        for block in plain_text.splitlines()
        for s in re.split(r"(?<=[.!?])\s+", block)
        if len(_normalize_ws(s)) >= 10
    ]

    dated_matches = EXPLICIT_DATE_RE.findall(plain_text)
    primary_sources = sorted({m.group(0) for m in PRIMARY_SOURCE_RE.finditer(plain_text)})
    undated_vague_sentences = [
        s[:200]
        for s in sentences
        if VAGUE_TIME_RE.search(s) and not EXPLICIT_DATE_RE.search(s)
    ]

    issues: List[Dict[str, str]] = []
    if not dated_matches:
        issues.append({
            "error_code": "CA_MISSING_EXPLICIT_DATE",
            "reason": "Current affairs content must anchor updates to explicit dates (YYYY, Month YYYY, or FY).",
        })
    if not primary_sources:
        issues.append({
            "error_code": "CA_MISSING_PRIMARY_SOURCE",
            "reason": "Current affairs content must cite at least one dated primary source (e.g., PIB, RBI, Ministry, Gazette, Economic Survey).",
        })
    if undated_vague_sentences:
        issues.append({
            "error_code": "CA_UNDATED_VAGUE_CLAIM",
            "reason": f"Found {len(undated_vague_sentences)} vague temporal statement(s) without an explicit date.",
        })

    return {
        "passed": len(issues) == 0,
        "status": "PASS" if len(issues) == 0 else "FAIL",
        "explicit_date_count": len(dated_matches),
        "primary_sources_detected": primary_sources,
        "undated_vague_sentences": undated_vague_sentences,
        "issues": issues,
    }


def extract_python_code_blocks(chapter_html: str) -> List[Dict[str, Any]]:
    """Extracts Python code snippets from HTML <code> blocks and Markdown fenced blocks."""
    raw = chapter_html or ""
    blocks: List[Dict[str, Any]] = []
    seen_code: List[str] = []

    for match in HTML_PYTHON_CODE_RE.finditer(raw):
        attrs = match.group(1) or ""
        body = match.group(2) or ""
        is_python = bool(
            re.search(r"(?:language-python|lang-python|\bpython\b|data-lang=[\"']py(?:thon)?[\"'])", attrs, re.IGNORECASE)
        )
        if not is_python:
            continue
        code = html_lib.unescape(re.sub(r"<[^>]+>", "", body))
        code = textwrap.dedent(code).strip("\n")
        if code.strip():
            blocks.append({"index": len(blocks), "source": "html_code_tag", "code": code})
            seen_code.append(code.strip())

    for match in FENCED_PYTHON_CODE_RE.finditer(raw):
        code = textwrap.dedent(match.group(1) or "").strip("\n")
        if code.strip() and code.strip() not in seen_code:
            blocks.append({"index": len(blocks), "source": "markdown_fence", "code": code})
            seen_code.append(code.strip())

    return blocks


def check_python_code_blocks(
    chapter_html: str,
    require_at_least_one: bool = False,
) -> Dict[str, Any]:
    """Syntax-checks all Python code snippets via ast.parse for technical domain readiness."""
    blocks = extract_python_code_blocks(chapter_html)
    checked: List[Dict[str, Any]] = []
    errors: List[Dict[str, Any]] = []

    for blk in blocks:
        code = blk["code"]
        try:
            ast.parse(code)
            checked.append({
                "index": blk["index"],
                "source": blk["source"],
                "syntax_ok": True,
                "line_count": len(code.splitlines()),
            })
        except SyntaxError as exc:
            err_entry = {
                "index": blk["index"],
                "source": blk["source"],
                "syntax_ok": False,
                "error_code": "PYTHON_SYNTAX_ERROR",
                "lineno": exc.lineno,
                "offset": exc.offset,
                "message": str(exc.msg),
                "excerpt": code[:200],
            }
            checked.append(err_entry)
            errors.append(err_entry)

    if require_at_least_one and not blocks:
        errors.append({
            "index": -1,
            "source": "chapter",
            "syntax_ok": False,
            "error_code": "NO_CODE_SNIPPETS_FOUND",
            "message": "Technical chapter requires at least one syntax-checked code snippet.",
        })

    return {
        "passed": len(errors) == 0,
        "status": "PASS" if len(errors) == 0 else "FAIL",
        "snippets_checked": len(blocks),
        "snippets_passed": sum(1 for c in checked if c.get("syntax_ok")),
        "snippets_failed": len(errors),
        "results": checked,
        "errors": errors,
    }


def evaluate_book_readiness(
    chapter_html: str,
    domain_profile: str = "exam_psc",
    subject: str = "",
    claims: Optional[Sequence[Any]] = None,
    require_code_snippets: bool = False,
) -> Dict[str, Any]:
    """Evaluates multi-domain book/story readiness under TEACHING-STANDARD-02.md.

    Supported domain_profile values:
      - exam_psc (subject-aware: modern-history >= 99% real grounded; polity/economy
        labelled fiction with 0 facts inside fiction; geography/science grounded)
      - current_affairs (dated primary updates)
      - technical (ast.parse syntax-checked Python code blocks)
      - general (coherent, template-free, dash-clean narrative)
    """
    raw_html = chapter_html or ""
    profile = (domain_profile or "exam_psc").strip().lower()
    if profile not in SUPPORTED_DOMAIN_PROFILES:
        profile = "general"
    subject_norm = (subject or "").strip().lower().replace(" ", "-")
    plain_text, _ = _extract_plain_and_fiction(raw_html)
    word_count = len(plain_text.split())

    # Universal hygiene checks (no rigid beat/visual quotas)
    banned_hits = [tok for tok in BANNED_PHASE_TOKENS if re.search(re.escape(tok), raw_html, re.IGNORECASE)]
    dash_hits = len(FORBIDDEN_DASHES_RE.findall(raw_html))

    domain_checks: Dict[str, Any] = {}
    blocking_issues: List[Dict[str, Any]] = []
    suggestions: List[Dict[str, Any]] = []

    if banned_hits:
        blocking_issues.append({
            "error_code": "LEGACY_PHASE_TEMPLATE_DETECTED",
            "tokens": banned_hits,
            "reason": "Banned phase-* templates violate TEACHING-STANDARD-02.md; chapter requires clean regeneration.",
        })
    if dash_hits > 0:
        blocking_issues.append({
            "error_code": "FORBIDDEN_UNICODE_DASH",
            "count": dash_hits,
            "reason": "Replace all U+2013/U+2014 dashes with plain ASCII '-'.",
        })

    if profile == "exam_psc":
        if subject_norm in STRICT_REAL_GROUNDED_SUBJECTS:
            # Modern History / History: >= 99% real grounded
            fiction_res = check_labelled_fiction_isolation(raw_html, allow_labelled_fiction=False)
            grounded_ratio = fiction_res["real_grounded_ratio"]
            meets_threshold = grounded_ratio >= 0.99 and fiction_res["passed"]
            domain_checks["modern_history_grounding"] = {
                "passed": meets_threshold,
                "status": "PASS" if meets_threshold else "FAIL",
                "required_min_ratio": 0.99,
                "actual_real_grounded_ratio": grounded_ratio,
                "fiction_check": fiction_res,
            }
            if not meets_threshold:
                blocking_issues.append({
                    "error_code": "HISTORY_REAL_GROUNDING_BELOW_99PCT",
                    "actual_ratio": grounded_ratio,
                    "required_ratio": 0.99,
                    "reason": "History chapters must remain >= 99% real grounded with zero fictional framing.",
                })
                suggestions.append({
                    "category": "story_readiness",
                    "severity": "high",
                    "target": subject_norm or "modern-history",
                    "message": "Remove fictional framing so history narrative stays >= 99% real grounded.",
                    "actionable_fix": "Replace any imagined scenario with a verified archival/primary-source episode from Step 2 claims.",
                })
        elif subject_norm in LABELLED_FICTION_SUBJECTS:
            # Polity / Economy: labelled fiction permitted ONLY with 0 facts inside fiction
            fiction_res = check_labelled_fiction_isolation(raw_html, allow_labelled_fiction=True)
            domain_checks["labelled_fiction_isolation"] = fiction_res
            if not fiction_res["passed"]:
                for v in fiction_res["violations"]:
                    blocking_issues.append({
                        "error_code": v["error_code"],
                        "reason": v["reason"],
                        "excerpt": v.get("excerpt", ""),
                    })
                suggestions.append({
                    "category": "story_readiness",
                    "severity": "high",
                    "target": subject_norm,
                    "message": "Keep labelled fiction blocks 100% free of real dates, percentages, currency, and Articles/Acts.",
                    "actionable_fix": "Move real exam statistics and legal citations into the grounded explanatory prose outside the fiction container.",
                })
        else:
            # Geography / Science / other exam_psc subjects: labelled analogies must also keep 0 facts inside fiction
            fiction_res = check_labelled_fiction_isolation(raw_html, allow_labelled_fiction=True)
            domain_checks["exam_psc_grounding"] = fiction_res
            if not fiction_res["passed"]:
                for v in fiction_res["violations"]:
                    blocking_issues.append({
                        "error_code": v["error_code"],
                        "reason": v["reason"],
                        "excerpt": v.get("excerpt", ""),
                    })
    elif profile == "current_affairs":
        ca_res = check_current_affairs_readiness(raw_html)
        domain_checks["current_affairs_freshness"] = ca_res
        if not ca_res["passed"]:
            for iss in ca_res["issues"]:
                blocking_issues.append(iss)
            suggestions.append({
                "category": "current_affairs_freshness",
                "severity": "high",
                "target": subject_norm or "current_affairs",
                "message": "Anchor every current affairs update to an explicit date and primary source.",
                "actionable_fix": "Add exact month/year or FY dates and cite PIB, RBI, Economic Survey, or Gazette notifications.",
            })
    elif profile == "technical":
        code_res = check_python_code_blocks(raw_html, require_at_least_one=require_code_snippets)
        domain_checks["python_code_verification"] = code_res
        if not code_res["passed"]:
            for err in code_res["errors"]:
                blocking_issues.append({
                    "error_code": err["error_code"],
                    "lineno": err.get("lineno"),
                    "message": err.get("message", "Python syntax error"),
                })
            suggestions.append({
                "category": "technical_code_quality",
                "severity": "high",
                "target": subject_norm or "technical",
                "message": "Fix Python syntax errors in embedded code blocks before publication.",
                "actionable_fix": "Validate every Python snippet with ast.parse and ensure runnable syntax.",
            })
    else:
        # general domain: outcome-focused narrative coherence without exam/code quotas
        has_substance = word_count >= 20
        domain_checks["general_narrative_readiness"] = {
            "passed": has_substance,
            "status": "PASS" if has_substance else "FAIL",
            "word_count": word_count,
            "note": "Freedom in form preserved; no rigid beat or visual quotas applied.",
        }
        if not has_substance:
            blocking_issues.append({
                "error_code": "INSUFFICIENT_CONTENT",
                "reason": "General chapter has insufficient prose content (< 20 words).",
            })

    passed = len(blocking_issues) == 0
    return {
        "schema_version": SCHEMA_VERSION,
        "domain_profile": profile,
        "subject": subject_norm,
        "passed": passed,
        "status": "PASS" if passed else "FAIL",
        "teaching_standard": "TEACHING-STANDARD-02 (Freedom in Form, Rigor in Outcomes)",
        "rigid_quotas_enforced": False,
        "word_count": word_count,
        "claims_supplied": len(claims) if claims else 0,
        "banned_phase_tokens": banned_hits,
        "forbidden_dash_count": dash_hits,
        "domain_checks": domain_checks,
        "blocking_issues": blocking_issues,
        "suggestions": suggestions,
    }
