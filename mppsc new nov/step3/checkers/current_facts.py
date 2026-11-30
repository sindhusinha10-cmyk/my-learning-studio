"""
current_facts.py: check current affairs coverage and dated facts.

Extended Step 3 scope:
- 2020-2024: basic current affairs facts and key details.
- Post-2024 to today: comprehensive current affairs with full details.
- MP-related facts and MP current affairs must be represented.
- Current facts should include an 'As of <year>' date where applicable.
"""

from __future__ import annotations

import re
from typing import Any, Dict, List

_AS_OF_RE = re.compile(r"\bas of\s+(20\d{2})\b", re.IGNORECASE)
_YEAR_RE = re.compile(r"\b(20[0-9]{2})\b")
_CURRENT_HINTS = [
    "current",
    "now",
    "today",
    "latest",
    "currently",
    "recent",
    "as of",
]
_MP_KEYWORDS = [
    "madhya pradesh",
    "m.p.",
    " mp ",
    "bhopal",
    "gwalior",
    "indore",
    "jabalpur",
    "ujjain",
    "malwa",
    "bundelkhand",
    "narmada",
    "chambal",
    "vindhya",
    "satpura",
]

WINDOW_2020_2024 = "2020-2024"
WINDOW_POST_2024 = "post-2024"
WINDOW_UNDATED = "undated"


def _extract_year(text: str) -> int | None:
    m = _AS_OF_RE.search(text)
    if m:
        try:
            return int(m.group(1))
        except ValueError:
            return None
    years = []
    for ym in _YEAR_RE.finditer(text):
        try:
            y = int(ym.group(1))
        except ValueError:
            continue
        if 2000 <= y <= 2100:
            years.append(y)
    if not years:
        return None
    # Prefer the most recent explicit year for current-affairs classification.
    return max(years)


def _classify_window(year: int | None) -> str:
    if year is None:
        return WINDOW_UNDATED
    if 2020 <= year <= 2024:
        return WINDOW_2020_2024
    if year > 2024:
        return WINDOW_POST_2024
    return WINDOW_UNDATED


def _is_current_fact(text: str) -> bool:
    lower = text.lower()
    if _AS_OF_RE.search(text):
        return True
    return any(h in lower for h in _CURRENT_HINTS)


def _is_mp_related(text: str) -> bool:
    lower = f" {text.lower()} "
    return any(kw in lower for kw in _MP_KEYWORDS)


def _item_summary(text: str, index: int) -> Dict[str, Any]:
    year = _extract_year(text)
    return {
        "index": index,
        "year": year,
        "window": _classify_window(year),
        "mp_related": _is_mp_related(text),
        "snippet": text[:160],
    }


def check_current_facts(texts: List[str]) -> Dict[str, Any]:
    """
    Check current-affairs facts for date/window coverage.

    Returns:
      - ok: True when no current-hint fact is missing an 'As of <year>' date.
      - flagged: items missing 'As of <year>' where a current hint is present.
      - windows: counts for 2020-2024 basic and post-2024 comprehensive coverage.
      - mp_current_affairs: MP-related current affairs presence/status.
      - extended_ok: True when date flags are clear and required windows/MP signals are present.
    """
    flagged: List[Dict[str, Any]] = []
    windows: Dict[str, Dict[str, Any]] = {
        WINDOW_2020_2024: {
            "label": "basic",
            "required_detail": "basic facts and key details",
            "count": 0,
            "items": [],
        },
        WINDOW_POST_2024: {
            "label": "comprehensive",
            "required_detail": "comprehensive coverage with full details",
            "count": 0,
            "items": [],
        },
        WINDOW_UNDATED: {"label": "undated", "count": 0, "items": []},
    }
    mp_current_items: List[Dict[str, Any]] = []
    current_items: List[Dict[str, Any]] = []

    for i, t in enumerate(texts or []):
        if not t or not isinstance(t, str):
            continue
        text = t.strip()
        if not text:
            continue
        is_current = _is_current_fact(text)
        has_as_of = bool(_AS_OF_RE.search(text))
        has_current_hint = any(w in text.lower() for w in _CURRENT_HINTS)

        if is_current:
            summary = _item_summary(text, i)
            current_items.append(summary)
            windows[summary["window"]]["count"] += 1
            windows[summary["window"]]["items"].append(summary)
            if summary["mp_related"]:
                mp_current_items.append(summary)

        if has_current_hint and not has_as_of:
            flagged.append(
                {
                    "index": i,
                    "snippet": text[:120],
                    "reason": "missing 'As of' date",
                    "mp_related": _is_mp_related(text),
                    "window": _classify_window(_extract_year(text)),
                }
            )

    has_2020_2024 = windows[WINDOW_2020_2024]["count"] > 0
    has_post_2024 = windows[WINDOW_POST_2024]["count"] > 0
    has_mp_current = len(mp_current_items) > 0

    return {
        "ok": len(flagged) == 0,
        "flagged": flagged,
        "windows": windows,
        "mp_current_affairs": {
            "ok": has_mp_current,
            "count": len(mp_current_items),
            "items": mp_current_items,
            "message": (
                "MP-related current affairs present"
                if has_mp_current
                else "No MP-related current affairs detected"
            ),
        },
        "coverage": {
            "has_2020_2024_basic": has_2020_2024,
            "has_post_2024_comprehensive": has_post_2024,
            "has_mp_current_affairs": has_mp_current,
            "current_fact_count": len(current_items),
        },
        "extended_ok": len(flagged) == 0 and has_2020_2024 and has_post_2024 and has_mp_current,
    }
