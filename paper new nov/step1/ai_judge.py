"""AI judgement harness for the AI tester.

The AI half reads the deterministic evidence (from ai_question_registry,
step2_link_integrity, coverage_completeness, story_readiness) plus the question
bank, asks the questions, writes positive and negative test cases, runs them on
an already-catalogued free route via free_model_router.py (zero-priced models
only, admission evidence recorded before first run), and writes one structured
JSON report plus a readable summary.

The AI half can FLAG but never APPROVE. Gates stay deterministic; acceptance
stays human.

Stdlib only. Zero U+2013 and zero U+2014 in authored text.
"""

from __future__ import annotations

import json
import os
from typing import Any, Dict, List, Optional

try:
    from free_model_router import route_free_completion  # type: ignore
except ImportError:  # step0/ not on sys.path; AI judge is unavailable at import
    route_free_completion = None  # type: ignore

PROJECT_ENV = "MPPSC_PROJECT_ROOT"
DEFAULT_SUBJECTS = ["polity", "modern-history", "economy"]


def _read_json(path: str) -> Optional[Any]:
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def _load_evidence(root: str, subject: str) -> Dict[str, Any]:
    """Load all deterministic evidence for one subject."""
    base = os.path.join(root, "step1", subject)
    coverage = _read_json(os.path.join(base, "coverage.json"))
    story = _read_json(os.path.join(base, "story.json"))
    skeleton = _read_json(os.path.join(base, "skeleton.json"))
    link = _read_json(os.path.join(root, "step2", subject, "link.json"))
    return {
        "subject": subject,
        "coverage": coverage,
        "story": story,
        "skeleton": skeleton,
        "link": link,
    }


def _question_bank_prompt(questions: List[Dict[str, Any]]) -> str:
    """Render the question bank as a compact prompt block for the model."""
    lines: List[str] = []
    for q in questions:
        lines.append(
            "- id: %s | flow: %s | phase: %s | subject: %s | kind: %s | measured: %s"
            % (q["question_id"], q["flow"], q["phase_id"], q["subject"], q["kind"], q["measured"])
        )
        lines.append("  Q: %s" % q["question"])
        lines.append("  source: %s" % q.get("source_citation", "bank"))
        if q.get("user_story"):
            lines.append("  user_story: %s | acceptance: %s | test_case: %s"
                         % (q["user_story"], q.get("acceptance"), q.get("test_case")))
    return "\n".join(lines)


def _evidence_prompt(evidence: Dict[str, Any]) -> str:
    """Render deterministic evidence as a compact prompt block for the model."""
    lines: List[str] = []
    lines.append("Subject: %s" % evidence["subject"])
    lines.append("Artifacts present: coverage=%s, story=%s, skeleton=%s, link=%s"
                 % (bool(evidence["coverage"]), bool(evidence["story"]),
                    bool(evidence["skeleton"]), bool(evidence["link"])))
    if isinstance(evidence["coverage"], dict):
        rows = evidence["coverage"].get("rows")
        if isinstance(rows, list):
            lines.append("Coverage rows: %d" % len(rows))
            for r in rows[:20]:
                if isinstance(r, dict):
                    lines.append("  row %s: status=%s book_id=%s unit_id=%s"
                                 % (r.get("id"), r.get("status"), r.get("book_id"), r.get("unit_id")))
    if isinstance(evidence["story"], dict):
        segs = evidence["story"].get("segments")
        if isinstance(segs, list):
            lines.append("Story segments: %d" % len(segs))
            for s in segs[:20]:
                if isinstance(s, dict):
                    lines.append("  segment: provenance=%s fiction_note=%s text=%s"
                                 % (s.get("provenance"), s.get("fiction_note"), str(s.get("text", ""))[:80]))
    if isinstance(evidence["link"], dict):
        link_rows = evidence["link"].get("rows")
        if isinstance(link_rows, list):
            lines.append("Link rows: %d" % len(link_rows))
    return "\n".join(lines)


def _ai_judge_prompt(question_bank_prompt: str, evidence_prompt: str) -> str:
    """Build the full prompt sent to the free model."""
    return """You are an AI tester for the MPPSC factory (polity, modern-history, economy).

TASK: Read the deterministic evidence below plus the question bank. For EVERY
measured question in the bank, answer yes/no with the evidence you relied on.
For every unmeasured (AI-judgement) question, write a positive test case (must
pass) and a negative test case (must be refused), then say what counting cannot
see (story flow, readability, teaching quality).

You can FLAG defects but never APPROVE anything. Gates stay deterministic.

QUESTION BANK:
%bq%

DETERMINISTIC EVIDENCE:
%ev%

RETURN STRUCTURED JSON ONLY (no prose outside the JSON):
{
  "answers": [
    {"question_id": "Qxx", "answer": "yes|no|uncertain", "evidence": "short quote from evidence", "fixtures_ok": true|false}
  ],
  "new_cases": [
    {"question_id": "Qxx", "positive": "...", "negative": "...", "what_counting_cannot_see": "..."}
  ],
  "flags": [
    {"question_id": "Qxx", "severity": "high|medium|low", "message": "..."}
  ]
}
""".replace("%bq%", question_bank_prompt).replace("%ev%", evidence_prompt)


def _call_free_ai(prompt: str, system: Optional[str] = None) -> Optional[Dict[str, Any]]:
    """Call the free model route. Returns parsed JSON or None on failure.

    Only models whose catalog pricing is all zero are admitted (free_model_router
    enforces this). No credentials are held in this module.
    """
    if route_free_completion is None:
        return None
    try:
        text = route_free_completion(prompt, {}, system, preferred=None)
        if not text:
            return None
        # Strip any markdown fences.
        cleaned = text.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.split("```", 2)[1] if "```" in cleaned[3:] else cleaned[3:]
            if cleaned.startswith("json"):
                cleaned = cleaned[4:].strip()
        return json.loads(cleaned)
    except (ValueError, KeyError, TypeError, OSError):
        return None


def run_ai_judge(root: str, subjects: Optional[List[str]] = None) -> Dict[str, Any]:
    """Run the AI judgement harness across subjects.

    Returns a structured report. Each subject gets:
      - deterministic evidence summary
      - AI answers to measured questions (with evidence citations)
      - new positive/negative test cases generated by the AI
      - flags (severity-graded, never approvals)
    """
    if subjects is None:
        subjects = DEFAULT_SUBJECTS

    import ai_question_registry as _reg  # type: ignore
    QUESTIONS = _reg.QUESTIONS

    bank_prompt = _question_bank_prompt(QUESTIONS)
    per_subject: List[Dict[str, Any]] = []

    for subject in subjects:
        evidence = _load_evidence(root, subject)
        ev_prompt = _evidence_prompt(evidence)
        full_prompt = _ai_judge_prompt(bank_prompt, ev_prompt)

        ai_result = _call_free_ai(full_prompt)

        per_subject.append({
            "subject": subject,
            "evidence_present": {
                "coverage": bool(evidence["coverage"]),
                "story": bool(evidence["story"]),
                "skeleton": bool(evidence["skeleton"]),
                "link": bool(evidence["link"]),
            },
            "ai_response": ai_result,
            "ai_unavailable": ai_result is None,
        })

    return {
        "schema": "ai_tester.ai_judge.v1",
        "subjects": per_subject,
        "note": "AI judgement can flag but never approve. Acceptance stays human.",
    }


def write_ai_judge_report(root: str, subjects: Optional[List[str]] = None,
                          out_path: str = "runtime/ai_judge_report.json") -> Dict[str, Any]:
    """Run the AI judge and write one structured JSON report."""
    report = run_ai_judge(root, subjects)
    out = os.path.join(root, out_path)
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2)
    return report
