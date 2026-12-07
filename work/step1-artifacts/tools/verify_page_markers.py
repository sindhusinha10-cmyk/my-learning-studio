"""Verify that inline '## PDF sheet N' markers in book.md match visible PDF text.

Instruction B rule: inline page markers may be used to locate headings when
pages.json is absent, but only after proving on at least three books that the
derived pages match visible text. This script performs that proof against the
original PDFs for books that carry BOTH a pages.json ledger and marker lines,
then reports which books pass.

Read-only. Writes only its evidence JSON when --out is given.
"""
import argparse
import json
import random
import re
import sys
from pathlib import Path

import pypdf

SHEET_RE = re.compile(r'^[ \t]*##[ \t]+PDF sheet[ \t]+([0-9]{1,6})[ \t]*$', re.M)
WORD_RE = re.compile(r'[A-Za-z]{5,}')


def normalize(text):
    return re.sub(r'[^a-z0-9 ]+', ' ', str(text or '').lower())


def md_segments(md_text):
    """Return {sheet_number: segment_text} from marker lines."""
    positions = [(m.start(), int(m.group(1))) for m in SHEET_RE.finditer(md_text)]
    segments = {}
    for index, (start, number) in enumerate(positions):
        end = positions[index + 1][0] if index + 1 < len(positions) else len(md_text)
        segments[number] = md_text[start:end]
    return segments, [n for _, n in positions]


def tokens(text, limit=8):
    counts = {}
    for word in WORD_RE.findall(text):
        w = word.lower()
        counts[w] = counts.get(w, 0) + 1
    distinctive = sorted((w for w, c in counts.items() if c <= 3), key=lambda w: (-len(w), w))
    return distinctive[:limit]


def check_book(pdf_path, md_path, sample_pages=12, hit_fraction=0.5):
    md_text = Path(md_path).read_text(encoding='utf-8', errors='replace')
    segments, marker_order = md_segments(md_text)
    reader = pypdf.PdfReader(str(pdf_path))
    pdf_pages = len(reader.pages)
    result = dict(pdf=str(pdf_path), md=str(md_path), pdf_pages=pdf_pages,
                  marker_pages=len(segments), marker_monotonic=marker_order == sorted(set(marker_order)),
                  pages_checked=0, pages_matched=0, failures=[], status='CHECKED')
    if not segments or not marker_order:
        result['status'] = 'NO_MARKERS'
        return result
    common = sorted(set(segments) & set(range(1, pdf_pages + 1)))
    if len(common) < sample_pages:
        result['status'] = 'INSUFFICIENT_OVERLAP'
        return result
    rng = random.Random(20261118)
    chosen = rng.sample(common, min(sample_pages, len(common)))
    for page in chosen:
        try:
            pdf_text = reader.pages[page - 1].extract_text() or ''
        except Exception as exc:  # unreadable page: record, do not pass it silently
            result['failures'].append({'page': page, 'error': str(exc)[:160]})
            continue
        words = tokens(pdf_text)
        if len(words) < 4:
            # Page has too little text to test; skip without counting as match.
            continue
        seg = normalize(segments[page])
        hits = [w for w in words if w in seg]
        result['pages_checked'] += 1
        matched = len(hits) >= max(3, int(len(words) * hit_fraction))
        if matched:
            result['pages_matched'] += 1
        else:
            result['failures'].append({'page': page, 'expected_tokens': words,
                                       'found': len(hits), 'total': len(words)})
    if result['pages_checked'] >= 8 and result['pages_matched'] == result['pages_checked']:
        result['status'] = 'MATCH'
    elif result['pages_checked'] >= 8:
        result['status'] = 'MISMATCH'
    else:
        result['status'] = 'TOO_FEW_TESTABLE_PAGES'
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', default=r'F:\Code by Akshat\mppsc\mppsc new nov')
    parser.add_argument('--out', default='')
    parser.add_argument('--max-books', type=int, default=6)
    args = parser.parse_args()
    root = Path(args.root)
    runs = root / 'runtime' / 'step0' / 'runs'
    catalog = json.loads((root / 'runtime' / 'step0' / 'catalog.json').read_text(encoding='utf-8'))
    reports = []
    # Candidate books: nested runs that carry book.md, pages.json AND marker lines.
    candidates = []
    for d in sorted(runs.iterdir()):
        if not d.is_dir():
            continue
        for run in ([x for x in d.iterdir() if x.is_dir()] if not (d / 'book.md').is_file() else []):
            md = run / 'book.md'
            pages = run / 'pages.json'
            if md.is_file() and pages.is_file() and d.name in catalog:
                head = md.read_text(encoding='utf-8', errors='replace')
                if SHEET_RE.search(head):
                    pdf = Path(catalog[d.name].get('path') or '')
                    if pdf.is_file():
                        candidates.append((d.name, pdf, md))
    checked = 0
    matched = 0
    for book_id, pdf, md in candidates:
        if checked >= max(args.max_books, 3) and matched >= 3:
            break
        rep = check_book(pdf, md)
        rep['book_id'] = book_id
        reports.append(rep)
        if rep['status'] == 'CHECKED' or rep['status'] in ('MATCH', 'MISMATCH', 'TOO_FEW_TESTABLE_PAGES', 'INSUFFICIENT_OVERLAP'):
            checked += 1
        if rep['status'] == 'MATCH':
            matched += 1
        if checked >= 10:
            break
    summary = dict(books_checked=checked, books_match=matched,
                   marker_use_authorized=matched >= 3,
                   rule='At least three books must show every sampled PDF page matching its marker-derived segment',
                   reports=reports)
    print(json.dumps({k: v for k, v in summary.items() if k != 'reports'}, indent=1))
    for rep in reports:
        print(rep['book_id'], rep['status'], 'checked', rep['pages_checked'], 'matched', rep['pages_matched'],
              'markers', rep['marker_pages'], 'pdf_pages', rep['pdf_pages'], 'monotonic', rep['marker_monotonic'])
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(summary, indent=2, ensure_ascii=False, sort_keys=True) + '\n', encoding='utf-8')
        print('wrote', out)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
