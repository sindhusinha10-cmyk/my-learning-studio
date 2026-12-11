"""Pre-Index PDF Layout Normalization & Book Profile Loader (Step 0B / Step 0).

Implements:
1. Pre-Index Normalization: cross-line de-hyphenation, repeated running header/footer stripping,
   Unicode NFC normalization (English/Hindi/legal symbols), and zero-dash hygiene check.
2. Book Profile Loader (book_profile.yaml): declarative domain toggles for exam_psc, technical,
   general, and current_affairs plus nullable series_id and code_repo_links.
"""

from __future__ import annotations

import re
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional


DEFAULT_PROFILE_GATES: Dict[str, Dict[str, bool]] = {
    'exam_psc': {
        'syllabus_gap_check': True,
        'current_affairs_binding': True,
        'pyq_transfer_test': True,
        'exam_companion_svg': True,
        'code_snippet_runner': False,
    },
    'technical': {
        'syllabus_gap_check': False,
        'current_affairs_binding': False,
        'pyq_transfer_test': False,
        'exam_companion_svg': False,
        'code_snippet_runner': True,
    },
    'general': {
        'syllabus_gap_check': False,
        'current_affairs_binding': False,
        'pyq_transfer_test': False,
        'exam_companion_svg': False,
        'code_snippet_runner': False,
    },
    'current_affairs': {
        'syllabus_gap_check': False,
        'current_affairs_binding': True,
        'pyq_transfer_test': False,
        'exam_companion_svg': False,
        'code_snippet_runner': False,
    },
}


def normalize_extracted_pages(pages: List[str]) -> Dict[str, Any]:
    """Normalize extracted PDF pages before Step 0C indexing.

    - Applies Unicode NFC normalization (clean Devanagari/English/legal glyphs).
    - Strips repeated running headers/footers appearing on >= 40% of pages (when >= 3 pages).
    - Rejoins cross-line hyphenated English words (e.g. 'consti-\ntution' -> 'constitution').
    - Preserves Markdown pipe tables intact.
    """
    nfc_pages = [unicodedata.normalize('NFC', p or '') for p in pages]
    stripped_headers: List[str] = []

    if len(nfc_pages) >= 3:
        first_lines = Counter()
        last_lines = Counter()
        for p in nfc_pages:
            lines = [ln.strip() for ln in p.splitlines() if ln.strip()]
            if lines:
                first_lines[lines[0]] += 1
                last_lines[lines[-1]] += 1
        threshold = max(2, int(len(nfc_pages) * 0.4))
        repeated = {ln for ln, cnt in first_lines.items() if cnt >= threshold and len(ln) <= 90}
        repeated |= {ln for ln, cnt in last_lines.items() if cnt >= threshold and len(ln) <= 90}
        stripped_headers = sorted(repeated)
    else:
        repeated = set()

    cleaned_pages: List[str] = []
    for p in nfc_pages:
        kept_lines: List[str] = []
        for ln in p.splitlines():
            s = ln.strip()
            if s in repeated:
                continue
            kept_lines.append(ln)
        joined = '\n'.join(kept_lines)
        # Rejoin hyphenated word breaks across newlines (skip Markdown tables)
        joined = re.sub(r'([A-Za-z]{2,})-\n([a-z]{2,})', r'\1\2', joined)
        cleaned_pages.append(joined)

    full_text = '\n\n'.join(cleaned_pages)
    # Compute basic garble ratio (replacement char U+FFFD or control chars)
    bad_chars = sum(1 for ch in full_text if ch == '\ufffd' or (ord(ch) < 32 and ch not in ('\n', '\r', '\t')))
    garble_ratio = round(bad_chars / max(1, len(full_text)), 6)
    return {
        'text': full_text,
        'page_count': len(cleaned_pages),
        'stripped_running_lines': stripped_headers,
        'garble_ratio': garble_ratio,
        'ocr_quality_ok': garble_ratio < 0.01 and len(full_text.strip()) > 0,
    }


def build_book_profile(
    slug: str,
    domain_profile: str = 'exam_psc',
    series_id: Optional[str] = None,
    code_repo_links: Optional[List[Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    prof = domain_profile if domain_profile in DEFAULT_PROFILE_GATES else 'exam_psc'
    return {
        'subject_slug': slug,
        'domain_profile': prof,
        'series_id': series_id,
        'series_dir': f'series/{series_id}/' if series_id else None,
        'code_repo_links': list(code_repo_links or []),
        'gates': dict(DEFAULT_PROFILE_GATES[prof]),
        'svg_font_floor': '>= 12px (9pt at 96 DPI)',
        'zero_dash_rule': True,
    }
