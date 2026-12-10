"""
mp_coverage.py: check MP (Madhya Pradesh) coverage in chapter content.
"""

from __future__ import annotations
from typing import Any, Dict


_MP_KEYWORDS = [
    "madhya pradesh",
    "m.p.",
    "mp ",
    " bhopal",
    "gwalior",
    "indore",
    "jabalpur",
    "ujjain",
    "malwa",
    "bundelkhand",
]


def check_mp_coverage(text: str) -> Dict[str, Any]:
    """
    Check if text contains any MP-related keywords.
    """
    if not text:
        return {"ok": False, "found": [], "message": "No text provided"}
    lower = text.lower()
    found = [kw.strip() for kw in _MP_KEYWORDS if kw in lower]
    return {
        "ok": len(found) > 0,
        "found": found,
        "message": "MP coverage present" if found else "No MP coverage detected",
    }