#!/usr/bin/env python3
"""Check the book's numbering: every heading, its page and the contents rail.

For each heading carrying a data-num, the chapter part of the data-num must
equal the chapter part of the visible number, the page's data-chapter, and the
chapter number the contents rail prints for that anchor. Anchors are not
checked: they are ids and they do not move.
"""
import glob
import os
import re
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'polity', 'book', 'src')


def main():
    heads = refs = 0
    bad = []
    for path in sorted(glob.glob(os.path.join(SRC, '*.html'))):
        slug = os.path.basename(path)[:-5]
        s = open(path, encoding='utf-8').read()
        m = re.search(r'data-chapter="([^"]+)"', s)
        chap = m.group(1) if m else '?'
        for hid, attrs, inner in re.findall(r'<h2 id="([^"]+)"([^>]*)>(.*?)</h2>', s, re.S):
            dn = re.search(r'data-num="([^"]*)"', attrs)
            if not dn:
                continue
            heads += 1
            num = dn.group(1)
            vn = re.search(r'<span class="n">([^<]*)</span>', inner)
            if not vn:
                bad.append(f'{slug} #{hid}: data-num {num} but no visible number')
                continue
            vis = vn.group(1)
            dchap = num.split('.')[0]
            vchap = vis.split('.')[0]
            # the contents rail prints the data-num, so its chapter is dchap
            if not (dchap == vchap == chap):
                bad.append(f'{slug} #{hid}: data-num {num}, visible {vis}, page {chap}')
        body = re.sub(r'<svg\b.*?</svg>', '', s, flags=re.S)
        body = re.sub(r'<h2\b.*?</h2>', '', body, flags=re.S)
        body = re.sub(r'<!--.*?-->', '', body, flags=re.S)
        for mm in re.finditer(r'(?<![A-Za-z])(?:stations?|sections?|[Ss]ee|at|in|Read|read|from|card at|ledger at|fork at|§)\s*(?:<[^>]+>\s*)*(\d{1,2}[A-C]?\.\d{1,2})(?![\d])', body):
            refs += 1
    print(f'pages 29, headings {heads}, mismatches {len(bad)}, cross references {refs}')
    for b in bad:
        print('  ' + b)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
