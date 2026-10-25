#!/usr/bin/env python3
"""The figure map: every old figure id to the figure that carries it now.

The split renumbers figures per part, because a reader inside part 2 should not be told to
look at Fig 63 of something else. That makes every figure id in the chapter move, and a
renumbering with no map is the kind of silent change the master brief forbids. So the map is
built here, from the captions themselves rather than from arithmetic: a caption is a figure's
name, and matching on it means the map is right even after four figures cross a part boundary.

    python3 tools/figure_map.py            # write polity/work/01/30-figure-map.csv
    python3 tools/figure_map.py --report    # summary only
"""
import argparse
import csv
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
WORK = os.path.join(ROOT, 'polity', 'work', '01')
REV = 'b37b6cb'

OLD = [('01-historical-background.html', '1A'), ('01b-crown-rule.html', '1B')]
NEW = [('01a-trading-company.html', 1), ('01b-company-rule.html', 2),
       ('01c-crown-and-transfer.html', 3)]


def figures(html):
    """[(id, caption)] in reading order. The caption is the figure's name."""
    out = []
    for m in re.finditer(r'<figure id="([^"]+)".*?<figcaption>(.*?)</figcaption>', html, re.S):
        text = re.sub(r'<[^>]+>', ' ', m.group(2))
        text = ' '.join(text.split())
        text = re.sub(r'^Fig(?:ure)?\s*[\d.]+\s*', '', text).strip()
        out.append((m.group(1), text))
    return out


def main(argv):
    show = '--report' in argv
    olds = []
    for name, half in OLD:
        html = subprocess.check_output(['git', '-C', ROOT, 'show', f'{REV}:polity/{name}'],
                                       text=True)
        for fid, cap in figures(html):
            olds.append((fid, cap, half))
    news = []
    for name, part in NEW:
        html = open(os.path.join(ROOT, 'polity', name), encoding='utf-8').read()
        for fid, cap in figures(html):
            news.append((fid, cap, part))
    index = {}
    for fid, cap, part in news:
        index.setdefault(cap, []).append((fid, part))
    rows, missing = [], []
    for fid, cap, half in olds:
        got = index.get(cap)
        if not got:
            missing.append((fid, cap))
            continue
        nfid, part = got.pop(0)
        rows.append([fid, half, nfid, part, cap[:110]])
    # A figure drawn after the split has no old id and is not a lost figure. What the
    # map must refuse is a *shrink*: fewer new figures than old ones means something
    # was dropped without a map, which is the silent loss the brief forbids.
    born = sum(len(v) for v in index.values())
    print(f'{len(olds)} old figures, {len(news)} new figures, {len(rows)} mapped, '
          f'{len(missing)} unmatched, {born} drawn since the split')
    for fid, cap in missing[:8]:
        print(f'  UNMATCHED {fid}: {cap[:80]}')
    if len(news) < len(olds):
        print(f'REFUSED: the count fell, {len(olds)} to {len(news)}')
        return 1
    if missing:
        return 1
    if not show:
        path = os.path.join(WORK, '30-figure-map.csv')
        os.makedirs(WORK, exist_ok=True)
        with open(path, 'w', encoding='utf-8', newline='') as fh:
            w = csv.writer(fh)
            w.writerow(['old_id', 'old_part', 'new_id', 'new_part', 'caption'])
            w.writerows(rows)
        print(f'wrote {path}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
