#!/usr/bin/env python3
"""Extract the source text for each chapter into polity/corpus/.

The notes were being written from the plan instead of from the books. This
puller fixes that: it reads `polity/resource/laxmikanth-index.md`, takes the
page list for every chapter, and writes the actual text of those pages to
`polity/corpus/NN-laxmikanth.txt`. Coverage is then measured against real
text instead of memory.

    python3 tools/corpus.py              # all chapters, Laxmikanth
    python3 tools/corpus.py 08b 13       # only these
    python3 tools/corpus.py --book vision

Requires pypdf. If it is missing, run:  python3 -m venv /tmp/v && /tmp/v/bin/pip install pypdf
"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
RES = os.path.join(ROOT, 'polity', 'resource')
OUT = os.path.join(ROOT, 'polity', 'corpus')

# book key -> filename fragment
BOOKS = {
    'laxmikanth': '*Laxmikant*8th*',
    'vision': '*Polity Part-1*',
    'basu': '*Basu*',
    'pandey': '*JN Pandey*',
}


def reader(path):
    from pypdf import PdfReader
    return PdfReader(path)


def book_path(key):
    hits = glob.glob(os.path.join(RES, BOOKS[key]))
    if not hits:
        raise SystemExit(f'no file for book {key!r} in {RES}')
    return hits[0]


def page_map():
    """Parse the index table: chapter key -> [(chapter no, first, last)] pypdf INDICES.

    The ranges in laxmikanth-index.md are already pdf indices (chapter 1 is
    11-24, printed 25-38). They are used as given; the offset is applied only
    when writing the `[[page N]]` marker, so everything downstream speaks in
    the book's own printed page numbers.
    """
    text = open(os.path.join(RES, 'laxmikanth-index.md'), encoding='utf-8').read()
    out = {}
    for line in text.splitlines():
        if not line.startswith('| `'):
            continue
        m = re.match(r'\| `(\S+)\s+([^`]+)`\s*\|(.*)\|', line)
        if not m:
            continue
        key, rest = m.group(1), m.group(3)
        spans = [(ch, int(lo), int(hi)) for ch, _name, lo, hi in re.findall(
            r'\*\*(\d+)\*\*\s*([^()]*?)\(\s*(\d+)\s*[\u2013-]\s*(\d+)\s*\)', rest)]
        if not spans:
            m2 = re.search(r'--pages ([\d,\s]+)', line)
            if m2:
                for n in re.findall(r'\d+', m2.group(1)):
                    spans.append(('?', int(n), int(n) + 12))
        out[key] = spans
    return out


def calibrate(r):
    """printed page = pdf index + offset, measured from the page numbers printed on the page."""
    votes = {}
    for i in range(min(len(r.pages), 300)):
        try:
            t = (r.pages[i].extract_text() or '')[:400]
        except Exception:
            continue
        for line in t.split('\n')[:6]:
            line = line.strip()
            if line.isdigit() and 1 <= int(line) <= 1200:
                off = int(line) - i
                votes[off] = votes.get(off, 0) + 1
                break
    if not votes:
        return None
    return max(votes.items(), key=lambda kv: kv[1])[0]


def pull(path, spans, offset):
    """spans are pdf indices; markers carry the printed page number."""
    r = reader(path)
    chunks, missed = [], []
    for ch, lo, hi in spans:
        for idx in range(lo, hi + 1):
            if not (0 <= idx < len(r.pages)):
                missed.append((ch, idx))
                continue
            try:
                page = r.pages[idx].extract_text() or ''
            except Exception:
                page = ''
            chunks.append(f'\n[[page {idx + (offset or 0)}]]\n' + page)
    return '\n'.join(chunks), missed


def main(argv):
    only = [a for a in argv if not a.startswith('--')]
    book = 'laxmikanth'
    for a in argv:
        if a.startswith('--book'):
            book = a.split('=', 1)[1] if '=' in a else book
    os.makedirs(OUT, exist_ok=True)
    m = page_map()
    path = book_path(book)
    from pypdf import PdfReader
    r = PdfReader(path)
    offset = calibrate(r)
    print(f'{book}: {len(r.pages)} pages, printed = index + {offset}\n')
    made = 0
    for key, spans in m.items():
        if only and key not in only:
            continue
        text, missed = pull(path, spans, offset)
        label = ', '.join(f'ch {c}' for c, _lo, _hi in spans)
        if missed:
            print(f'   ! {key}: {len(missed)} page(s) outside the file: {missed[:4]}')
        text = re.sub(r'\n{3,}', '\n\n', text).strip()
        dst = os.path.join(OUT, f'{key}-{book}.txt')
        open(dst, 'w', encoding='utf-8').write(text)
        made += 1
        print(f'{key:5s} {len(text.split()):>7,} words  {label[:60]}')
    print(f'\n{made} corpus files in polity/corpus/')


if __name__ == '__main__':
    main(sys.argv[1:])
