"""
step4/step_critic.py: per-step critic for the single pipeline (Owner direction
2026-12-06). After each step's deterministic substeps run, the critic grades the
step output against the teaching/storytelling spec and the SVG+image requirement,
records concrete issues, and returns an advisory score. It never approves Owner
gates and never changes the pipeline pass/fail verdict on its own.

The storytelling rubric is derived from the teaching manuals:
- work/factory/manuals/teaching-style/HISTORY-TEACHING-STYLE-MASTER-SPEC.md
- work/factory/manuals/teaching-style/BOOKSTAWA-TEACHING-METHODOLOGY.md
Documentary narrative flow (History Connect + Khabargaon Alif Laila style) paired
with Bookstawa frame-based clarity: open with real stakes, backstory, turning
point, mechanism, consequence; dated current-affairs separated from history;
no invented facts; no banned phase templates; every visual paired with an
accessible text twin.

Deterministic, stdlib-only. Zero U+2013 and U+2014 characters.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List

# Rubric ids map to STORYTELLING-STYLE-AC-SPEC.md AC-STORY-xx where possible.
RUBRIC = [
    {"id": "CRIT-STAKES", "ac": "AC-STORY-01", "question": "Does the step open with a real historical stake or contradiction?"},
    {"id": "CRIT-FLOW", "ac": "AC-STORY-02", "question": "Does the narrative move through backstory, turning point, mechanism, consequence?"},
    {"id": "CRIT-FRAME", "ac": "AC-STORY-03", "question": "Is the frame clear (before / change / after) for a learner?"},
    {"id": "CRIT-DATE", "ac": "AC-STORY-05", "question": "Are modern/current references dated and separated from historical narrative?"},
    {"id": "CRIT-NOFAKE", "ac": "AC-STORY-06", "question": "Are there any invented facts, dialogue, or page numbers?"},
    {"id": "CRIT-TEMPLATE", "ac": "AC-STORY-07", "question": "Are banned phase templates (phase-trigger/mech/outcome/trap) absent?"},
    {"id": "CRIT-SVG", "ac": "AC-STORY-12", "question": "Is every visual paired with an accessible sr-only text twin?"},
    {"id": "CRIT-MP", "ac": "AC-STORY-08", "question": "Is Madhya Pradesh / Indian regional context woven in where relevant?"},
]


def _now() -> str:
    return datetime.now(tz=timezone.utc).isoformat().replace("+00:00", "Z")


def _collect_text(results: List[Dict[str, Any]]) -> str:
    parts = []
    for r in results:
        summary = r.get("result_summary")
        if isinstance(summary, dict):
            for key in ("detail", "checks", "text", "content"):
                val = summary.get(key)
                if isinstance(val, str):
                    parts.append(val)
                elif isinstance(val, list):
                    for item in val:
                        if isinstance(item, dict) and isinstance(item.get("detail"), str):
                            parts.append(item["detail"])
    return "\n".join(parts)


def criticize(subject: str, step_no: int, results: List[Dict[str, Any]]) -> Dict[str, Any]:
    text = _collect_text(results)
    low = text.lower()
    issues: List[Dict[str, Any]] = []
    passed = 0

    def check(crit_id: str, ok: bool, detail: str) -> None:
        nonlocal passed
        if ok:
            passed += 1
        else:
            issues.append({"id": crit_id, "detail": detail})

    # CRIT-TEMPLATE: banned templates must be absent.
    banned = ("phase-trigger", "phase-mech", "phase-outcome", "phase-trap")
    check("CRIT-TEMPLATE", not any(b in low for b in banned),
          "banned phase template token present" if any(b in low for b in banned) else "no banned template token")
    # CRIT-NOFAKE: crude fabrication scan on obvious invented markers.
    fake_markers = ("lorem ipsum", "todo:", "tbd", "xxx", "placeholder text")
    check("CRIT-NOFAKE", not any(m in low for m in fake_markers),
          "possible placeholder/fabrication marker present" if any(m in low for m in fake_markers) else "no obvious fabrication marker")
    # CRIT-SVG: if any svg/image mention exists, an sr-only twin should too.
    has_visual = ("<svg" in low or "svg" in low or "image" in low or "illustration" in low)
    has_twin = ("sr-only" in low or "text twin" in low or "aria" in low or "accessible" in low)
    check("CRIT-SVG", (not has_visual) or has_twin,
          "visual present without accessible text twin" if (has_visual and not has_twin) else "visual/accessible pairing ok or no visual")
    # CRIT-DATE / CRIT-STAKES / CRIT-FLOW / CRIT-FRAME / CRIT-MP are content
    # judgments; mark as ADVISORY (needs human or free-model review) rather than
    # asserting a deterministic verdict on prose we did not author here.
    for item in RUBRIC:
        crit_id = item["id"]
        if crit_id in ("CRIT-TEMPLATE", "CRIT-NOFAKE", "CRIT-SVG"):
            continue
        issues.append({"id": crit_id, "detail": "ADVISORY: " + item["question"], "ac": item["ac"]})

    score = round(100.0 * passed / len(RUBRIC), 1) if RUBRIC else 0.0
    return {
        "schema_version": "step4.step_critic.v1",
        "subject": subject,
        "step": step_no,
        "score": score,
        "deterministic_passed": passed,
        "rubric_total": len(RUBRIC),
        "issues": issues,
        "generated_at": _now(),
        "note": "advisory critique; does not gate the pipeline and never approves Owner gates",
    }
