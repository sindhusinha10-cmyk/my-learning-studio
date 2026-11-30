"""
current_facts.py: check that current facts include 'As of' dates where applicable.
"""

from __future__ import annotations
import re
from typing import Any, Dict, List


_AS_OF_RE = re.compile(r"as of\s+\d{4}", re.IGNORECASE)


def check_current_facts(texts: List[str]) -> Dict[str, Any]:
    """
    For each text, check if it appears to be a current fact but lacks 'As of <year>'.
    Returns report with flagged items.
    """
    flagged: List[Dict[str, Any]] = []
    for i, t in enumerate(texts):
        if not t or not isinstance(t, str):
            continue
        # heuristic: contains words like 'current','now','today','latest','currently'
        lower = t.lower()
        has_current_hint = any(w in lower for w in ["current", "now", "today", "latest", "currently", "recent"])
        if has_current_hint and not _AS_OF_RE.search(t):
            flagged.append({"index": i, "snippet": t[:120], "reason": "missing 'As of' date"})
    return {
        "ok": len(flagged) == 0,
        "flagged": flagged,
    }