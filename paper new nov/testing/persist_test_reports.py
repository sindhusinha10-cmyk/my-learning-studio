"""Persist test and validation evidence as durable, SHA-256 bound reports.

Reads the runner summary (runtime/testing/latest_summary.json) and the story score
(runtime/testing/stories-score.json), then writes one report through
step0/audit_log.save_report with an explicit subject_id, so the evidence lands under
runtime/reports/subjects/<subject>/<step>/<kind>/ with JSON and Allure HTML twins.

This is evidence persistence only. It never marks a chapter ACCEPTED and never
replaces the Owner accept_toc or sign-off gate.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNTIME = ROOT / "runtime"
TESTING = RUNTIME / "testing"
sys.path.insert(0, str(ROOT / "step0"))

from audit_log import save_report  # noqa: E402  (path insert must happen first)


def _read_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Persist test and validation evidence as a durable report.")
    parser.add_argument("--subject", default="modern-history")
    parser.add_argument("--step", default="step1")
    parser.add_argument("--kind", default="validation")
    args = parser.parse_args(argv)

    summary = _read_json(TESTING / "latest_summary.json")
    score = _read_json(TESTING / "stories-score.json")
    if not summary and not score:
        print("ERROR: no summary or score found under " + str(TESTING) + "; run the tests first.")
        return 2

    steps = {s.get("step"): s for s in score.get("steps", []) if isinstance(s, dict)}
    wanted_step = args.step.replace("step", "")
    try:
        step_number = int(wanted_step)
    except ValueError:
        step_number = None
    step_score = steps.get(step_number, {})

    pytest_rc = summary.get("pytest_rc")
    met = bool(step_score.get("meets_90"))
    passed = int(summary.get("passed") or 0)
    failed = int(summary.get("failed") or 0)
    skipped = int(summary.get("skipped") or 0)
    total = int(summary.get("total") or 0)

    payload = {
        "ok": bool(met and pytest_rc == 0),
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "subject_id": args.subject,
        "step": args.step,
        "kind": args.kind,
        "run_summary": summary,
        "counts": {
            "pytest_passed": passed,
            "pytest_failed": failed,
            "pytest_skipped": skipped,
            "pytest_total": total,
            "pytest_rc": pytest_rc,
        },
        "story_score": step_score,
        "threshold_percent": score.get("threshold_percent", 90.0),
        "gate": {
            "owner_gate": "accept_toc" if step_number == 1 else ("sign-off" if step_number == 5 else None),
            "owner_decision": "PENDING",
            "note": "This report is evidence only. The Owner decision is recorded separately.",
        },
        "scope_limits": [
            "Counts come from one pytest run on this working tree revision.",
            "A passing suite does not prove factual accuracy or reader understanding.",
        ],
    }

    meta = save_report(RUNTIME, args.step, args.kind, payload, subject_id=args.subject)
    print(json.dumps(meta, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())