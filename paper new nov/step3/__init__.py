"""Step 3 Book Quality, Active Critics & Multi-Domain Readiness package."""

from __future__ import annotations

from .book_readiness_v2 import (
    BANNED_PHASE_TOKENS,
    SUPPORTED_DOMAIN_PROFILES,
    check_current_affairs_readiness,
    check_labelled_fiction_isolation,
    check_python_code_blocks,
    evaluate_book_readiness,
)
from .quality_gate import (
    RepairCircuitBreaker,
    check_legacy_contamination,
    check_p11_consistency,
    check_verbatim_copyright,
    evaluate_active_critics,
    evaluate_repair_circuit_breaker,
    run_gate_check,
    verify_claim_lineage,
)

__all__ = [
    "BANNED_PHASE_TOKENS",
    "SUPPORTED_DOMAIN_PROFILES",
    "RepairCircuitBreaker",
    "check_current_affairs_readiness",
    "check_labelled_fiction_isolation",
    "check_legacy_contamination",
    "check_p11_consistency",
    "check_python_code_blocks",
    "check_verbatim_copyright",
    "evaluate_active_critics",
    "evaluate_book_readiness",
    "evaluate_repair_circuit_breaker",
    "run_gate_check",
    "verify_claim_lineage",
]
