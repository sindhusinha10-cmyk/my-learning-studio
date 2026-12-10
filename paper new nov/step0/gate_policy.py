"""
GatePolicy v1 - Pure, deterministic policy evaluation module.

Stdlib-only, zero U+2013/U+2014 dashes.
"""

from enum import Enum, auto
from typing import Any, Callable, Dict, List, Optional, Tuple, Union


class GateStatus(Enum):
    """Typed gate statuses."""
    PASSED = auto()
    FAIL = auto()
    BLOCKED = auto()
    STALE = auto()
    PENDING = auto()


class GatePolicy:
    """Policy evaluator with deny-by-default behavior."""

    DENY_BY_DEFAULT_REASONS = frozenset({
        "missing_required_field",
        "invalid_format",
        "out_of_policy",
        "security_violation",
        "rate_limit_exceeded",
        "authentication_failed",
        "authorization_denied",
        "service_unavailable",
        "timeout_exceeded",
        "data_corruption",
    })

    def __init__(self, rules: Optional[List[Callable[[Any], Tuple[bool, str]]]] = None):
        """Initialize policy with optional rule validators."""
        self.rules = rules or []

    def add_rule(self, rule: Callable[[Any], Tuple[bool, str]]) -> None:
        """Add a rule to the policy."""
        self.rules.append(rule)

    def validate_report(self, report: Any) -> GateStatus:
        """
        Evaluate report against all rules.

        Returns:
            GateStatus: PASSED if all rules pass, first failing status otherwise.
        """
        if not self.rules:
            return GateStatus.PASSED

        for rule in self.rules:
            passed, reason = rule(report)
            if not passed:
                if reason in self.DENY_BY_DEFAULT_REASONS:
                    return GateStatus.FAIL
                return GateStatus.BLOCKED

        return GateStatus.PASSED

    def validate_with_details(self, report: Any) -> List[Tuple[GateStatus, str]]:
        """
        Evaluate report and return all rule results.

        Returns:
            List of (status, reason) tuples for each rule.
        """
        results: List[Tuple[GateStatus, str]] = []
        for rule in self.rules:
            passed, reason = rule(report)
            if passed:
                results.append((GateStatus.PASSED, reason))
            else:
                if reason in self.DENY_BY_DEFAULT_REASONS:
                    results.append((GateStatus.FAIL, reason))
                else:
                    results.append((GateStatus.BLOCKED, reason))
        return results


def gate_decision(
    report: Any,
    rules: Optional[List[Callable[[Any], Tuple[bool, str]]]] = None,
    deny_by_default: bool = True,
) -> GateStatus:
    """
    Convenience function for gate evaluation.

    Args:
        report: Data to evaluate
        rules: List of (predicate, reason) callables
        deny_by_default: Use deny-by-default reasoning

    Returns:
        GateStatus: Evaluation result
    """
    policy = GatePolicy(rules)
    if not deny_by_default:
        policy.DENY_BY_DEFAULT_REASONS = frozenset()
    return policy.validate_report(report)
