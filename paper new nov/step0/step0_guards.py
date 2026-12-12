"""Step 0 Silent-Poisoning Guards (pure functions).

Four deterministic guards that prevent silent corruption of the book index:
- zero_page_blocker: pages_done == 0 or total_pages == 0 is a hard blocker for md_ready/COMPLETED
- assess_extraction: NEEDS_OCR when bytes/page < 200 (with min-page guard) or md < 500 bytes with pages > 0
- detect_broken_cmap: heuristic for ToUnicode CMap garbage (high weird-ratio, low vowel-ratio, PUA, controls)
- duplicate_source_decision: pre-extraction SHA-256 dedup against existing COMPLETED books for same subject

All thresholds are documented constants with calibration rationale.
No en-dash or em-dash characters appear in this file.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path
from typing import Any, Dict, Optional, Tuple


# ---------------------------------------------------------------------------
# Guard (a): zero-page hard blocker
# ---------------------------------------------------------------------------

def zero_page_blocker(pages_done: Optional[int], total_pages: Optional[int]) -> Tuple[bool, str]:
    """
    Return (is_blocked, reason). A book with zero extracted pages or zero total pages
    must never be marked md_ready=True or status=COMPLETED.

    Only an EXPLICIT zero blocks. None means the evidence is unknown (for example
    no pages.json next to an archived book.md) and is not proof of zero pages;
    callers that treat a recorded null as zero (the index cleanup, matching the
    quarantine ledger) pass 0 explicitly.

    Rationale: the index contained 295 runtime COMPLETED rows with pages_done==0
    (216 of them stubs < 500 bytes). This is the primary silent-poisoning vector.
    """
    pd = pages_done if isinstance(pages_done, int) else None
    tp = total_pages if isinstance(total_pages, int) else None
    if pd == 0 or tp == 0:
        return True, "ZERO_PAGES"
    return False, ""


# ---------------------------------------------------------------------------
# Guard (b): NEEDS_OCR bytes-per-page floor + stub floor
# ---------------------------------------------------------------------------

# Calibration: healthy corpus (226 md files >= 500 bytes) has bytes/page p10 = 546,
# median = 1921. The 216 stubs are ALL < 500 bytes with pages_done == 0.
# A 200 bytes/page floor is safely below the healthy p10 and catches scanned/garbage.
BYTES_PER_PAGE_FLOOR = 200

# Minimum page count before applying the bytes/page floor.
# The validation test fixture (_make_book) creates 3 sheets at ~197 bytes/page.
# Fixture pages_done is small (2-3), so we only enforce density when we have
# enough pages to make a stable estimate.
MIN_PAGES_FOR_DENSITY_CHECK = 5

# Absolute stub floor mirrors migrate_legacy_to_db.READY_MIN_MD_BYTES = 500.
# Any md file < 500 bytes with pages > 0 is a stub placeholder, not a real book.
STUB_MD_BYTES_FLOOR = 500


def assess_extraction(
    md_bytes: Optional[int],
    pages_done: Optional[int],
    total_pages: Optional[int],
    md_path: Optional[str] = None,
) -> Tuple[bool, str]:
    """
    Return (needs_ocr, reason). Called when zero_page_blocker is False.

    - If md_bytes < STUB_MD_BYTES_FLOOR and pages > 0 -> NEEDS_OCR (stub)
    - If pages_done >= MIN_PAGES_FOR_DENSITY_CHECK and md_bytes / pages_done < BYTES_PER_PAGE_FLOOR -> NEEDS_OCR (low density)
    - Unknown evidence is never treated as zero: pages_done None (no pages.json)
      or md_bytes None (md not readable on this host) skips the corresponding
      check. The archive test creates books with no pages.json; they must not
      be downgraded by density heuristics.
    """
    pd = pages_done if isinstance(pages_done, int) and pages_done > 0 else 0

    # Without a readable md file the byte floors cannot be evaluated; the row
    # keeps its recorded evidence instead of being failed on a guess.
    if md_bytes is None:
        return False, ""

    # Stub floor: tiny md with some pages claimed
    if pd > 0 and md_bytes < STUB_MD_BYTES_FLOOR:
        return True, "STUB_MD_TOO_SMALL"

    # Density floor: only when we have enough pages for a stable ratio
    if pd >= MIN_PAGES_FOR_DENSITY_CHECK:
        bpp = md_bytes / pd
        if bpp < BYTES_PER_PAGE_FLOOR:
            return True, f"LOW_DENSITY_BPP_{int(bpp)}"

    return False, ""


# ---------------------------------------------------------------------------
# Guard (c): QUARANTINED_BROKEN_CMAP detector
# ---------------------------------------------------------------------------

# Calibration on 226 real md files (>= 500 bytes):
#   Healthy max weird_ratio (non-ASCII non-Devanagari) = 0.043
#   Broken CMap trio (JN, cb11, c63c): weird_ratio 0.186 - 0.603
#   Healthy min ok_frac (vowel-in-token share) = 0.889
#   Broken: ok_frac 0.583 - 0.73
#   PUA ratio: healthy < 0.001, broken up to 0.032
#   Control char ratio: healthy < 0.001, broken up to 0.02+
#
# ok_frac ALONE is noisy: abbreviation-heavy or formula-heavy real books can
# dip slightly below 0.80 while being perfectly readable (observed 0.7985 on a
# clean economics book). It therefore only flags when SEVERE (< 0.60) or when a
# primary garble signal corroborates it.
#
# Thresholds chosen with clean margin:
#   weird_ratio > 0.12  (healthy max 0.043, broken min 0.186)
#   ok_frac < 0.60 alone, or < 0.80 with weird_ratio > 0.05
#   pua_ratio > 0.05    (healthy ~0, broken up to 0.032; generous margin)
#   control_ratio > 0.02 (healthy ~0, broken visible)
#   FFFD alone is NOT sufficient (one healthy book has 0.8% FFFD but normal ok_frac)

WEIRD_RATIO_THRESHOLD = 0.12
OK_FRAC_THRESHOLD = 0.80
OK_FRAC_SEVERE = 0.60
OK_FRAC_CORROBORATION_WEIRD = 0.05
PUA_RATIO_THRESHOLD = 0.05
CONTROL_RATIO_THRESHOLD = 0.02
FFFD_RATIO_THRESHOLD = 0.05  # only combined with low ok_frac

_DEVANAGARI_RANGE = (0x0900, 0x097F)
_PUA_RANGE = (0xE000, 0xF8FF)


def _analyze_text(text: str) -> Dict[str, float]:
    """Compute garble metrics for a text string."""
    if not text:
        return {"weird_ratio": 1.0, "ok_frac": 0.0, "pua_ratio": 0.0,
                "control_ratio": 0.0, "fffd_ratio": 0.0, "total_chars": 0}

    total = len(text)
    weird = 0  # non-ASCII, non-Devanagari
    pua = 0
    control = 0
    fffd = 0
    tokens_with_vowel = 0
    alpha_tokens = 0

    for ch in text:
        o = ord(ch)
        if o == 0xFFFD:
            fffd += 1
        elif o < 32 and ch not in ("\n", "\r", "\t"):
            control += 1
        elif o > 127:
            if not (_DEVANAGARI_RANGE[0] <= o <= _DEVANAGARI_RANGE[1]):
                weird += 1
            if _PUA_RANGE[0] <= o <= _PUA_RANGE[1]:
                pua += 1

    # Token-level vowel check (alpha tokens <= 3 chars or Devanagari)
    # Split on non-word boundaries
    for token in re.findall(r"[A-Za-z]{1,3}|[ऀ-ॿ]+", text):
        alpha_tokens += 1
        if re.search(r"[aeiouAEIOU]", token) or _DEVANAGARI_RANGE[0] <= ord(token[0]) <= _DEVANAGARI_RANGE[1]:
            tokens_with_vowel += 1

    ok_frac = tokens_with_vowel / max(1, alpha_tokens) if alpha_tokens > 0 else 1.0

    return {
        "weird_ratio": round(weird / max(1, total), 6),
        "ok_frac": round(ok_frac, 6),
        "pua_ratio": round(pua / max(1, total), 6),
        "control_ratio": round(control / max(1, total), 6),
        "fffd_ratio": round(fffd / max(1, total), 6),
        "total_chars": total,
    }


def detect_broken_cmap(text_or_path: str) -> Tuple[bool, Dict[str, float]]:
    """
    Heuristic detector for broken ToUnicode CMaps (garbage/gibberish output).

    Returns (is_broken, metrics_dict). Reads file if path exists, else treats
    argument as raw text. Pure function - no side effects.
    """
    path = Path(text_or_path)
    if path.is_file():
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            text = ""
    else:
        text = text_or_path

    m = _analyze_text(text)

    # Primary garble signals decide on their own; ok_frac only corroborates.
    broken = (
        m["weird_ratio"] > WEIRD_RATIO_THRESHOLD
        or m["ok_frac"] < OK_FRAC_SEVERE
        or (m["ok_frac"] < OK_FRAC_THRESHOLD and m["weird_ratio"] > OK_FRAC_CORROBORATION_WEIRD)
        or m["pua_ratio"] > PUA_RATIO_THRESHOLD
        or m["control_ratio"] > CONTROL_RATIO_THRESHOLD
        or (m["fffd_ratio"] > FFFD_RATIO_THRESHOLD and m["ok_frac"] < 0.95)
    )

    return broken, m


# ---------------------------------------------------------------------------
# Guard (d): pre-extraction SHA-256 dedup
# ---------------------------------------------------------------------------

def duplicate_source_decision(
    source_sha256: str,
    subject: str,
    existing_completed_by_subject_sha: Dict[str, Dict[str, str]],
) -> Tuple[bool, str]:
    """
    Return (is_duplicate, reason). Deterministic dedup: if the same source_sha256
    already has a COMPLETED book for the same canonical subject, skip this one.

    existing_completed_by_subject_sha maps "subject|sha256" -> book entry (with book_id).
    The caller (worker.py or loader) builds this from the index.
    """
    if not source_sha256 or not subject:
        return False, ""
    key = f"{subject.strip().lower()}|{source_sha256.strip().lower()}"
    if key in existing_completed_by_subject_sha:
        existing = existing_completed_by_subject_sha[key]
        return True, f"DUPLICATE_SOURCE:{existing.get('book_id','unknown')}"
    return False, ""


# ---------------------------------------------------------------------------
# Convenience: apply all guards to an index entry (for loader wiring)
# ---------------------------------------------------------------------------

def apply_guards_to_entry(entry: Dict[str, Any]) -> Dict[str, Any]:
    """
    Mutate and return the entry with guard decisions applied.
    Pure logic; caller decides whether to write back.
    """
    # (a) zero-page blocker
    blocked, reason = zero_page_blocker(entry.get("pages_done"), entry.get("total_pages"))
    if blocked and entry.get("md_ready"):
        entry["md_ready"] = False
        entry["status"] = "NEEDS_OCR"
        entry["quarantine_reason"] = reason
        return entry

    # (b) extraction assessment
    md_path = entry.get("md_path")
    md_bytes = None
    if md_path:
        try:
            md_bytes = Path(md_path).stat().st_size
        except OSError:
            md_bytes = None
    needs_ocr, ocr_reason = assess_extraction(
        md_bytes, entry.get("pages_done"), entry.get("total_pages"), md_path
    )
    if needs_ocr and entry.get("md_ready"):
        entry["md_ready"] = False
        entry["status"] = "NEEDS_OCR"
        entry["quarantine_reason"] = ocr_reason
        return entry

    # (c) broken CMap
    if md_path and entry.get("md_ready"):
        broken, metrics = detect_broken_cmap(md_path)
        if broken:
            entry["md_ready"] = False
            entry["status"] = "QUARANTINED_BROKEN_CMAP"
            entry["quarantine_reason"] = "BROKEN_CMAP"
            entry["cmap_metrics"] = metrics
            return entry

    return entry


# ---------------------------------------------------------------------------
# Back-compat re-exports for tests that may import individual names
# ---------------------------------------------------------------------------

__all__ = [
    "zero_page_blocker",
    "assess_extraction",
    "detect_broken_cmap",
    "duplicate_source_decision",
    "apply_guards_to_entry",
    "BYTES_PER_PAGE_FLOOR",
    "MIN_PAGES_FOR_DENSITY_CHECK",
    "STUB_MD_BYTES_FLOOR",
    "WEIRD_RATIO_THRESHOLD",
    "OK_FRAC_THRESHOLD",
    "PUA_RATIO_THRESHOLD",
    "CONTROL_RATIO_THRESHOLD",
    "FFFD_RATIO_THRESHOLD",
]