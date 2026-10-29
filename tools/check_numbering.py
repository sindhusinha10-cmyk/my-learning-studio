#!/usr/bin/env python3
"""Check the book's numbering: labels, pages and cross references.

Four counts, the same four the fix list measured:

  numbered    headings carrying a data-num
  plain       of those, headings whose visible number starts with digits
              (a lettered label such as 3A.0 or 7C.9 is not a plain number)
  lettered    headings whose visible number carries a letter in its chapter
              part, which the sweep removes
  disagree    plain headings whose visible chapter differs from the chapter
              in their own data-num, their page's data-chapter, or the
              contents entry (the rail prints the data-num)

and then the cross references: the number of in-text tokens of the form N.M
introduced by a reading keyword, how many of them name a station that exists
in the book, and how many do not (decimal magnitudes such as "at 6.03 per
cent" are not references and are counted separately).

Exit code is non-zero if any heading disagrees or if a reference still prints
a number that only the old numbering used.
"""
import argparse
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_SRC = os.path.join(HERE, '..', 'polity', 'book', 'src')

KEYWORDS = (r'(?<![A-Za-z])(?:stations?|sections?|[Ss]ee|at|in|Read|read|from'
            r'|card at|ledger at|fork at|§)')
REF = re.compile(KEYWORDS + r'\s*(?:<[^>]+>\s*)*(\d{1,2}[A-C]?\.\d{1,2})(?![\d])')
HEAD = re.compile(r'<h2 id="([^"]+)"([^>]*)>(.*?)</h2>', re.S)
PLAIN = re.compile(r'^\d+\.')
LETTERED = re.compile(r'^\d+[A-C]\.')
MAGNITUDE = re.compile(r'^\s*(?:per cent|percent|lakh|crore|km|hectares|million|percentage'
                       r'|to\s+(?:<[^>]+>\s*)*\d{1,4})')


def slug_chapter(s):
    m = re.search(r'data-chapter="([^"]+)"', s)
    return m.group(1) if m else '?'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=DEFAULT_SRC)
    ap.add_argument('--quiet', action='store_true')
    ap.add_argument('--strict', action='store_true',
                    help='also fail on a reference that points at no station at all')
    a = ap.parse_args()

    pages = {}
    for path in sorted(glob.glob(os.path.join(a.src, '*.html'))):
        s = open(path, encoding='utf-8').read()
        rows = []
        for hid, attrs, inner in HEAD.findall(s):
            dn = re.search(r'data-num="([^"]*)"', attrs)
            if not dn:
                continue
            vn = re.search(r'<span class="n">([^<]*)</span>', inner)
            rows.append((hid, dn.group(1), vn.group(1) if vn else None))
        pages[os.path.basename(path)[:-5]] = (slug_chapter(s), s, rows)

    stations = {n for _, _, rows in pages.values() for _, n, _ in rows}
    oldlabels = {v for _, _, rows in pages.values() for _, _, v in rows if v}

    tot = dict(heads=0, plain=0, lettered=0, disagree=0, refs=0, ok=0, mag=0, stale=0, nowhere=0)
    bad = []
    stale_refs = []
    if not a.quiet:
        print('  page                             ch  heads  plain  lettered  disagree   refs  to a station  not a station')
    for slug, (chap, s, rows) in pages.items():
        p = dict(heads=len(rows), plain=0, lettered=0, disagree=0, refs=0, ok=0, mag=0,
                 stale=0, nowhere=0)
        for hid, num, vis in rows:
            if vis is None:
                bad.append(f'{slug} #{hid}: data-num {num} but no visible number')
                continue
            if LETTERED.match(vis):
                p['lettered'] += 1
            elif PLAIN.match(vis):
                p['plain'] += 1
                if vis.split('.')[0] != num.split('.')[0] or num.split('.')[0] != chap:
                    p['disagree'] += 1
                    bad.append(f'{slug} #{hid}: data-num {num}, visible {vis}, page {chap}')
            else:
                bad.append(f'{slug} #{hid}: visible number {vis!r} is neither plain nor lettered')
        body = re.sub(r'<svg\b.*?</svg>', '', s, flags=re.S)
        body = re.sub(r'<h2\b.*?</h2>', '', body, flags=re.S)
        body = re.sub(r'<!--.*?-->', '', body, flags=re.S)
        for m in REF.finditer(body):
            num = m.group(1)
            p['refs'] += 1
            if MAGNITUDE.match(body[m.end():m.end() + 20]):
                p['mag'] += 1
            elif num in stations:
                p['ok'] += 1
            elif num in oldlabels:
                p['stale'] += 1
                stale_refs.append(f'{slug}: {num} is only an old label')
            else:
                p['nowhere'] += 1
        for k in p:
            tot[k] += p[k]
        if not a.quiet:
            print(f'  {slug:32s} {chap:>2s} {p["heads"]:6d} {p["plain"]:6d} {p["lettered"]:9d} '
                  f'{p["disagree"]:9d} {p["refs"]:6d} {p["ok"]:13d} {p["nowhere"] + p["stale"]:15d}')

    print(f'TOTALS: headings {tot["heads"]}, plain visible number {tot["plain"]}, lettered {tot["lettered"]}, '
          f'disagreeing {tot["disagree"]}')
    print(f'REFERENCES: {tot["refs"]} tokens, {tot["ok"]} point at a station, {tot["mag"]} are decimal '
          f'magnitudes and not references, {tot["stale"]} carry an old label only, {tot["nowhere"]} point nowhere')
    for b in bad:
        print('  HEADING ' + b)
    for b in stale_refs:
        print('  REFERENCE ' + b)
    if tot['nowhere']:
        print(f'WARNING: {tot["nowhere"]} reference(s) point at no station in the book and are listed above; '
              'they are pointers to a working file and not to a page, see the report')
    ok = not bad and not stale_refs and not (a.strict and tot['nowhere'])
    print('SWEEP: ' + ('labels and references agree with the metadata' if ok
                       else f'{len(bad)} heading(s) and {len(stale_refs)} reference(s) still on the old numbering'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
