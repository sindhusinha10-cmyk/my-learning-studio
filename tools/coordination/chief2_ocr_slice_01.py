#!/usr/bin/env python3
"""Chief2 bounded OCR/source-mapping slice 01 (Step 1 only).

Uses only locally verified tools (pypdf). No OCR engine is installed locally
(tesseract, ocrmypdf, pdftotext, PyMuPDF, pytesseract all absent), so this slice:
1. Classifies the 13 assigned PDFs by text-layer availability (probe JSON).
2. Builds a per-sheet structural anchor index for the two sources that do have a
   partial text layer: slide deck 1 (SRC-MOD-15) and NCERT Class 12 History
   Part 3 (SRC-MOD-09). Body text is NOT dumped (Step 2 is gated).
3. Records the exact tool blocker for the remaining sources.

Scope guard: this session is Chief2 (deepai-avd). It does NOT touch Squad 4
Spectrum seed work or any other lane's owned files.
"""
import json
import re
from pathlib import Path

from pypdf import PdfReader

REPO = Path(__file__).resolve().parents[2]
MODERN = REPO / 'history' / 'resource' / 'modern'
OUT = REPO / 'work' / 'factory' / 'evidence'

GARBLE = re.compile(r'[?:]')
ASSIGNED = [
    'B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf',
    'NCERT_Class_12_History_Part3_Modern.pdf',
    '1.MODERNHISTORYSlides (1).pdf',
    '3.Governors1773-1828infographic.pdf',
    '4.GGofIndia1833-1856infographics.pdf',
    '5.Viceroys1856-1948infographics.pdf',
    '6.ModernHistory-EuropeanExpansionbefore1857supM (1).pdf',
    '8.ModernHistory-1905-1918supM.pdf',
    '9.ModernHistory-1918-27supM.pdf',
    '10.ModernHistory-1927-35supM.pdf',
    '11.ModernHistory-1935-47supM.pdf',
    '12.NewspapersandJournals.pdf',
    '15.tribalandpeasantsrevolt.pdf',
]


def classify():
    probe = []
    for name in ASSIGNED:
        path = MODERN / name
        reader = PdfReader(str(path))
        counts = []
        for page in reader.pages:
            try:
                text = (page.extract_text() or '').strip()
            except Exception:
                text = ''
            counts.append(len(text))
        if all(c == 0 for c in counts):
            verdict = 'ZERO_TEXT_LAYER_OCR_REQUIRED'
        elif all(c <= 100 for c in counts):
            verdict = 'WATERMARK_ONLY_OCR_REQUIRED'
        elif all(c > 100 for c in counts):
            verdict = 'FULL_TEXT_LAYER_MAPPED_HERE'
        else:
            verdict = 'PARTIAL_TEXT_LAYER_HEADERS_ONLY_BODY_OCR_REQUIRED'
        probe.append({
            'file': name,
            'pages': len(reader.pages),
            'total_chars': sum(counts),
            'pages_over_50ch': sum(1 for c in counts if c > 50),
            'min_chars': min(counts),
            'max_chars': max(counts),
            'verdict': verdict,
        })
    return probe


def clean_lines(text, limit):
    """Return first `limit` meaningful lines (drop garbled CFF '? ' runs)."""
    kept = []
    for raw in text.splitlines():
        line = raw.strip()
        if len(line) < 3 or len(line) > 120:
            continue
        garbled = sum(1 for ch in line if ch in '?')
        if garbled * 2 >= len(line):
            continue
        kept.append(line)
        if len(kept) >= limit:
            break
    return kept


def slide_deck_index():
    path = MODERN / '1.MODERNHISTORYSlides (1).pdf'
    reader = PdfReader(str(path))
    sheets = []
    for i, page in enumerate(reader.pages):
        try:
            text = page.extract_text() or ''
        except Exception:
            text = ''
        sheets.append({
            'sheet': i,
            'chars': len(text.strip()),
            'anchors': clean_lines(text, 3),
        })
    return {
        'source_id': 'SRC-MOD-15',
        'file': 'history/resource/modern/1.MODERNHISTORYSlides (1).pdf',
        'method': 'pypdf text layer only; no OCR',
        'step': 'STEP1_STRUCTURAL_INDEX_ONLY_NOT_STEP2_EXTRACTION',
        'sheet_count': len(sheets),
        'sheets': sheets,
    }


def ncert_index():
    path = MODERN / 'NCERT_Class_12_History_Part3_Modern.pdf'
    reader = PdfReader(str(path))
    header_pat = re.compile(
        r'^(\d{3})([A-Z][A-Z &:\'-]{3,60})?$|^(THEMES IN INDIAN HISTORY\D*PART III)(\d{3})$')
    theme_pat = re.compile(r'^THEME\s+([A-Z]+)$', re.I)
    title_pat = re.compile(r'^[A-Z][A-Z &:\'-]{8,60}$')
    sheets = []
    for i, page in enumerate(reader.pages):
        try:
            text = page.extract_text() or ''
        except Exception:
            text = ''
        found = {'printed_page': None, 'theme_numeral': None, 'titles': []}
        for line in clean_lines(text, 40):
            m = header_pat.match(line)
            if m and found['printed_page'] is None:
                found['printed_page'] = m.group(4) or m.group(1)
                if m.group(2) and m.group(2) not in found['titles']:
                    found['titles'].append(m.group(2))
                continue
            m = theme_pat.match(line)
            if m and found['theme_numeral'] is None:
                found['theme_numeral'] = m.group(1).upper()
                continue
            if title_pat.match(line) and line not in found['titles']:
                found['titles'].append(line)
        if found['printed_page'] or found['theme_numeral'] or found['titles']:
            sheets.append({'sheet': i, **found})
    return {
        'source_id': 'SRC-MOD-09',
        'file': 'history/resource/modern/NCERT_Class_12_History_Part3_Modern.pdf',
        'method': 'pypdf text layer; running headers + structural anchors only (CFF body garbled)',
        'step': 'STEP1_STRUCTURAL_INDEX_ONLY_NOT_STEP2_EXTRACTION',
        'sheet_count': len(reader.pages),
        'anchored_sheets': sheets,
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    probe = classify()
    (OUT / 'CHIEF2-OCR-SLICE-TEXTLAYER-PROBE-01.json').write_text(
        json.dumps({'generated_by': 'deepai-avd (Chief2)',
                    'tool': 'pypdf text extraction only; local OCR engines ABSENT',
                    'scope': 'C2-A/C2-B bounded slice; no Squad 4 Spectrum work touched',
                    'results': probe}, indent=1) + '\n', encoding='utf-8')
    deck = slide_deck_index()
    (OUT / 'CHIEF2-SLIDE-DECK-1-SHEET-INDEX-01.json').write_text(
        json.dumps(deck, indent=1) + '\n', encoding='utf-8')
    ncert = ncert_index()
    (OUT / 'CHIEF2-NCERT-PART3-SHEET-INDEX-01.json').write_text(
        json.dumps(ncert, indent=1) + '\n', encoding='utf-8')
    for r in probe:
        print(r['file'][:50], '|', r['pages'], 'p |', r['verdict'])
    print('deck sheets:', deck['sheet_count'],
          '| ncert anchored sheets:', len(ncert['anchored_sheets']))


if __name__ == '__main__':
    main()
