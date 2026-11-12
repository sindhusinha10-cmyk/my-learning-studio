#!/usr/bin/env python3
"""Audit chapter 1 against the books on the shelf.

For every readable book, find the passages that describe the instruments of
1773 to 1947, pull the checkable particulars out of those passages (numbers,
names, clauses), and ask whether the chapter carries them.

    python3 tools/audit_books.py            # full report to polity/work/01/14-book-audit.md
    python3 tools/audit_books.py --list     # just the flagged passages

Nothing here decides whether a fact is true. It only says whether the chapter
has it. The truth of each fact is a separate question, settled by the
verification protocol in work/01/10-verification-and-comparison.md.
"""
import argparse
import hashlib
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
SHELF = os.path.join(HERE, '..', 'polity', 'resource')
SRC = [os.path.join(HERE, '..', 'polity', 'book', 'src', f) for f in
       ('01a-trading-company.html', '01b-company-rule.html', '01c-crown-and-transfer.html')]
OUT = os.path.join(HERE, '..', 'polity', 'work', '01', '14-book-audit.md')
CACHE = '/tmp/shelf'
POL = os.path.join(HERE, '..', 'polity')

INSTRUMENTS = [
    ('1773', ['Regulating Act']),
    ('1781', ['Amending Act', 'Act of Settlement']),
    ('1784', ['Pitt', 'Board of Control']),
    ('1786', ['1786']),
    ('1793', ['Charter Act of 1793', 'Charter Act 1793']),
    ('1813', ['Charter Act of 1813', 'Charter Act 1813']),
    ('1833', ['Charter Act of 1833', 'Charter Act 1833']),
    ('1853', ['Charter Act of 1853', 'Charter Act 1853']),
    ('1858', ['Government of India Act 1858', 'Act of 1858', 'Queen', 'Viceroy']),
    ('1861', ['Indian Councils Act 1861', 'Indian Councils Act, 1861']),
    ('1892', ['Indian Councils Act 1892', 'Indian Councils Act, 1892']),
    ('1909', ['Morley', 'Minto', 'Indian Councils Act 1909']),
    ('1919', ['1919', 'Montagu', 'Chelmsford', 'dyarchy']),
    ('1935', ['1935', 'Federal Court', 'provincial autonomy']),
    ('1947', ['Independence Act', '1947', 'Mountbatten']),
]

# Words that carry no identifying weight when we test for presence.
STOP = set('''the a an and or of to in on for by with from as at is are was were be been
this that these those it its his her their he she they them we you i not no if then than
which who whom whose what when where how all any both each few more most other some such
only own same so too very can will just should now also into over under about after before
act acts india indian british government committee council members member year years
during between within without upon shall may must would could'''.split())


def norm(s):
    s = s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"')
    s = s.replace('\u2014', ' ').replace('\u2013', '-')
    return re.sub(r'\s+', ' ', s).lower()


def chapter_text():
    out = []
    for p in SRC:
        out.append(open(p, encoding='utf-8').read())
    raw = '\n'.join(out)
    raw = re.sub(r'<[^>]+>', ' ', raw)
    return norm(raw)


def cache_path(rel):
    h = hashlib.sha1(rel.encode()).hexdigest()[:12]
    return os.path.join(CACHE, h + '.txt')


def book_texts():
    """Yield (name, rel, text) for every file with a usable text layer."""
    from pypdf import PdfReader
    seen = set()
    for dirpath, _, files in os.walk(SHELF):
        for f in sorted(files):
            if not f.lower().endswith('.pdf'):
                continue
            path = os.path.join(dirpath, f)
            rel = os.path.relpath(path, SHELF)
            cp = cache_path(rel)
            if os.path.exists(cp):
                text = open(cp, encoding='utf-8', errors='ignore').read()
            else:
                try:
                    r = PdfReader(path)
                    parts = []
                    for pg in r.pages:
                        try:
                            parts.append(pg.extract_text() or '')
                        except Exception:
                            parts.append('')
                    text = '\n'.join(parts)
                except Exception as e:
                    text = ''
                os.makedirs(CACHE, exist_ok=True)
                open(cp, 'w', encoding='utf-8', errors='ignore').write(text)
            if len(text.strip()) < 2000:
                seen.add(rel)
                continue
            if rel in seen:
                continue
            seen.add(rel)
            yield f, rel, text
    # The scanned books have no text layer, so they arrive through the OCR
    # window in tools/ocr_shelf.py instead. Each one is audited on the same
    # terms as a PDF, so a passage from Basu can be quoted beside a passage
    # from Laxmikanth without a footnote about method.
    ocr = os.path.join(POL, 'work', '01', 'ocr')
    if os.path.isdir(ocr):
        for f in sorted(os.listdir(ocr)):
            if not f.endswith('.txt'):
                continue
            text = open(os.path.join(ocr, f), encoding='utf-8', errors='ignore').read()
            if len(text.strip()) < 2000:
                continue
            yield f, 'OCR · ' + f[:-4], text


def sentences(text):
    t = text.replace('\n', ' ')
    t = re.sub(r'\s+', ' ', t)
    parts = re.split(r'(?<=[.;])\s+(?=[A-Z0-9])', t)
    return [p for p in parts if 40 < len(p) < 420]


def particulars(s):
    """The checkable bits of a sentence: numbers and capitalised names."""
    nums = re.findall(r'\b\d[\d,.]*\b', s)
    caps = re.findall(r"\b([A-Z][a-z]{2,}(?:\s+[A-Z][a-z]{2,})?)", s)
    caps = [c for c in caps if c.split()[0].lower() not in STOP]
    return nums, caps


_CH = {'raw': None, 'flat': None}


def present(s, ch):
    """How much of this sentence's particulars the chapter already carries.

    OCR output glues words together ("theCouncilofIndia"), so a name is also
    looked for with every space removed on both sides. Without that, an OCR
    book scores low for a reason that has nothing to do with the chapter.
    """
    if _CH['raw'] is not ch:
        _CH['raw'] = ch
        _CH['flat'] = re.sub(r'[\s,.]', '', ch.lower())
    nums, caps = particulars(s)
    keys = [n.replace(',', '') for n in nums] + [c.lower() for c in caps]
    if not keys:
        return None, []
    hit, miss = 0, []
    for k in keys:
        if k in ch.replace(',', '') or re.sub(r'[\s,.]', '', k) in _CH['flat']:
            hit += 1
        else:
            miss.append(k)
    return hit / len(keys), miss


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--list', action='store_true')
    args = ap.parse_args()
    ch = chapter_text()
    rows, flagged = [], {}
    for name, rel, text in book_texts():
        per = defaultdict(lambda: [0, 0, []])
        for sent in sentences(text):
            for year, keys in INSTRUMENTS:
                if not any(k.lower() in sent.lower() for k in keys):
                    continue
                score, miss = present(sent, ch)
                if score is None:
                    continue
                per[year][1] += 1
                if score >= 0.75:
                    per[year][0] += 1
                elif len(miss) >= 2:
                    per[year][2].append((score, sent.strip()[:300], miss[:6]))
        tot_hit = sum(v[0] for v in per.values())
        tot = sum(v[1] for v in per.values())
        rows.append((name, rel, tot_hit, tot, dict(per)))
        for y, (a, b, c) in per.items():
            if c:
                flagged.setdefault(name, []).extend([(y, *x) for x in c])

    rows.sort(key=lambda r: -r[3])
    lines = ['# Chapter 1 audited against every readable book on the shelf', '',
             '*Generated by `tools/audit_books.py`. The method is deliberately crude: every '
             'sentence in a book that names an instrument is reduced to its numbers and proper '
             'names, and each of those is looked for in the chapter. A passage counts as '
             'carried when three quarters of its particulars appear. This finds omissions. It '
             'cannot find errors, and it cannot judge whether the book itself is right.*', '',
             '| Book | Passages naming an instrument | Carried | Rate |',
             '|---|---|---|---|']
    for name, rel, hit, tot, per in rows:
        rate = f'{100 * hit / tot:.0f}%' if tot else '-'
        lines.append(f'| {name[:60]} | {tot} | {hit} | {rate} |')

    lines += ['', '## By instrument, across all books', '',
              '| Instrument | Passages | Carried | Rate |', '|---|---|---|---|']
    agg = defaultdict(lambda: [0, 0])
    for name, rel, hit, tot, per in rows:
        for y, (a, b, c) in per.items():
            agg[y][0] += a
            agg[y][1] += b
    for y, _k in INSTRUMENTS:
        a, b = agg[y]
        lines.append(f'| {y} | {b} | {a} | {100 * a / b:.0f}% |' if b else f'| {y} | 0 | 0 | - |')

    lines += ['', '## The passages the chapter does not carry', '',
              'Each line is a sentence from a book whose numbers or names are largely absent '
              'from the chapter. These are the candidates for addition, and each must still be '
              'checked before it is written.', '']
    for name in sorted(flagged):
        lines.append(f'### {name}')
        seen = set()
        for y, score, sent, miss in flagged[name][:14]:
            key = sent[:80]
            if key in seen:
                continue
            seen.add(key)
            lines.append(f'- **{y}** ({score:.2f}) missing: `{", ".join(miss)}` : {sent}')
        lines.append('')

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print(f'books audited: {len(rows)}')
    print(f'passages: {sum(r[3] for r in rows)}, carried: {sum(r[2] for r in rows)}')
    print(f'written {OUT}')
    if args.list:
        for name in sorted(flagged):
            print('\n##', name)
            for y, score, sent, miss in flagged[name][:8]:
                print(f'  {y} {score:.2f} {sent[:140]}')


if __name__ == '__main__':
    main()
