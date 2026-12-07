"""
step1/validator_guard.py: mechanism that stops a validator from silently passing.

Why this exists (2026-12-07): step1/service.py validate() hardcoded
{'ok': True} for gap_coverage and coverage_map, so a skeleton with 117 of 10277
nodes covered (1.1%) was reported as PASS and the pipeline relayed it as
"Step 1 PASS 100%". The Owner caught it. This module makes that class of defect
detectable instead of invisible.

Two checks:
1. assert_no_constant_verdict(checks): a check whose verdict is always True by
   construction is not a check. We cannot read source here, so we assert the
   weaker but useful invariant: a report must not claim PASS while its own
   detail text discloses a ratio below the configured minimum.
2. assert_ratio_checks_real(report, minimums): parse ratio-style details
   ("a/b nodes (x%)") and fail when x is below the minimum for that check name.
   Check rows are identified by the "check", "name", "id" or "check_id" key
   (in that order), and ok is parsed strictly: only boolean True and the
   string "true" (case-insensitive) count as claiming success; "False",
   None, 0, empty string, dicts and any other unknown value never claim,
   so an unrecognized ok is never treated as a pass.

Deterministic, stdlib-only. Zero U+2013/U+2014 in authored text.
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional

RATIO_RE = re.compile(r"(\d+)\s*/\s*(\d+)[^\d%]*\((\d+(?:\.\d+)?)\s*%\)")

# check name -> minimum percent that must be met for the check to be credible
DEFAULT_MINIMUMS: Dict[str, float] = {
    "coverage_map": 90.0,
    "gap_coverage": 90.0,  # gap check detail expresses the covered share
}


class ValidatorGuardError(AssertionError):
    """Raised when a validator report is not credible."""


def _checks(report: Any) -> List[Dict[str, Any]]:
    if isinstance(report, dict):
        checks = report.get("checks")
        if isinstance(checks, list):
            return [c for c in checks if isinstance(c, dict)]
    return []


def _claim_ok(check: Dict[str, Any]) -> bool:
    """Decide whether a check row actually claims success via its ok field.

    Strict, fail-safe parsing: only boolean True and the string "true"
    (case-insensitive) claim success. Boolean False, None, 0, empty string,
    the string "false", other numbers, dicts and any unknown type or value
    never claim, so an unrecognized ok is never treated as a pass.
    """
    ok = check.get("ok")
    if ok is True:
        return True
    if isinstance(ok, str):
        return ok.lower() == "true"
    return False


def find_ratio_violations(report: Any, minimums: Optional[Dict[str, float]] = None) -> List[Dict[str, Any]]:
    """Return checks that claim ok=True but disclose a ratio below the minimum."""
    minimums = minimums or DEFAULT_MINIMUMS
    violations: List[Dict[str, Any]] = []
    for check in _checks(report):
        if not _claim_ok(check):
            continue
        name = str(check.get("check") or check.get("name") or check.get("id") or check.get("check_id") or "")
        floor = minimums.get(name)
        if floor is None:
            continue
        detail = str(check.get("detail") or "")
        match = RATIO_RE.search(detail)
        if not match:
            continue
        pct = float(match.group(3))
        if pct < floor:
            violations.append({
                "check": name,
                "detail": detail,
                "percent": pct,
                "minimum": floor,
                "reason": "check reports ok=True while disclosing %s%% (minimum %s%%)" % (pct, floor),
            })
    return violations


def assert_ratio_checks_real(report: Any, minimums: Optional[Dict[str, float]] = None) -> None:
    violations = find_ratio_violations(report, minimums)
    if violations:
        first = violations[0]
        raise ValidatorGuardError(
            "validator credibility failure: %s (%s)" % (first["reason"], first["check"])
        )


def summarize(report: Any) -> Dict[str, Any]:
    """Compact, honest summary for pipeline logs and reports."""
    checks = _checks(report)
    total = len(checks)
    passed = sum(1 for c in checks if _claim_ok(c))
    return {
        "checks_total": total,
        "checks_passed": passed,
        "score": round(100.0 * passed / total, 1) if total else 0.0,
        "ratio_violations": find_ratio_violations(report),
    }
