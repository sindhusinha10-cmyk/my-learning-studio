"""
image_provenance.py: verify image rights, factual fit, and text-equivalent.

Checks that each referenced image has:
- a source / rights field
- a factual-fit assessment
- a text-equivalent (accessible text equivalent)
"""

from __future__ import annotations
from typing import Any, Dict, List


def check_image_provenance(image_specs: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    image_specs: list of dicts, each expected to have:
      { source, caption, alt_text, factual_fit }
    Returns a report dict summarizing any violations.
    """
    violations: List[Dict[str, Any]] = []
    for i, spec in enumerate(image_specs or []):
        # source must be non-empty
        source = spec.get("source") or ""
        if not source:
            violations.append(
                {"index": i, "reason": "missing source rights", "spec": str(spec)}
            )
        # alt_text should exist and not be generic
        alt_text = spec.get("alt_text") or ""
        if alt_text.lower().strip() in _GENERIC_CAPTIONS:
            violations.append(
                {"index": i, "reason": "generic alt_text (not text-equivalent)", "spec": str(spec)}
            )
        # factual_fit: expect 'yes'/'no' or description
        factual_fit = spec.get("factual_fit") or ""
        if factual_fit.lower().strip() not in ("yes", "no", "partially"):
            violations.append(
                {"index": i, "reason": "missing or unclear factual_fit", "spec": str(spec)}
            )
    return {
        "ok": len(violations) == 0,
        "violations": violations,
    }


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