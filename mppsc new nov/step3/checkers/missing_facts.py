"""
missing_facts.py: check for missing required facts in chapter data.
Returns a report dict with missing items.
"""

from __future__ import annotations
from typing import Any, Dict, List


def check_missing_facts(chapter_data: Dict[str, Any], required_fields: List[str] | None = None) -> Dict[str, Any]:
    """
    Check for missing facts/fields in chapter_data.
    required_fields: list of dot-like keys to check at top level (e.g. ['title','chapter_id']).
    """
    if required_fields is None:
        required_fields = ["chapter_id", "title"]
    missing: List[str] = []
    for k in required_fields:
        if k not in chapter_data or chapter_data.get(k) in (None, "", []):
            missing.append(k)
    sections = chapter_data.get("sections", [])
    if not sections:
        missing.append("sections")
    return {
        "ok": len(missing) == 0,
        "missing": missing,
        "chapter_id": chapter_data.get("chapter_id", "<unknown>"),
    }