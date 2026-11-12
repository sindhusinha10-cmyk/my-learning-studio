#!/usr/bin/env python3
"""Count the words in every station of a built page, and say how.

The counter that a report quotes has to be re-runnable by the person reading the
report, so it lives here and the report quotes the command:

    python3 tools/station_words.py 26-elections-rpa

The rules, so that two people counting the same page get the same number:

  * the unit is the page in polity/book/src/, because the served page adds the
    rail, the running head and the nav, which are not the chapter's text
  * a station is an h2 with an id, and its text runs to the next h2 or to the
    end of the page
  * <svg> is removed before counting, so a plate's words are not the chapter's
    prose, and a fact moved from prose into a plate shows up as a fall rather
    than as a phantom
  * tags are removed and the entities a page uses are unescaped, then the text
    is split on whitespace
  * the block before the first h2 is counted separately as the opening block

Options:
    --min N     flag every station below N words
    --max N     flag every station above N words
    --all       every page under polity/book/src/
"""
import argparse
import glob
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'polity', 'book', 'src')

SVG = re.compile(r'<svg\b.*?</svg>', re.S)
COMMENT = re.compile(r'<!--.*?-->', re.S)
TAG = re.compile(r'<[^>]+>')
H2 = re.compile(r'<h2\b([^>]*)>(.*?)</h2>', re.S)


def words(t):
    return len(html.unescape(TAG.sub(' ', t)).split())


def stations(path):
    raw = open(path, encoding='utf-8').read()
    body = COMMENT.sub('', SVG.sub('', raw))
    heads = list(H2.finditer(body))
    rows = []
    opening = words(body[:heads[0].start()]) if heads else words(body)
    for i, m in enumerate(heads):
        hid = re.search(r'id="([^"]+)"', m.group(1))
        end = heads[i + 1].start() if i + 1 < len(heads) else len(body)
        text = body[m.end():end]
        title = html.unescape(TAG.sub('', m.group(2))).strip()
        rows.append((hid.group(1) if hid else '(no id)', words(text), title[:58]))
    return opening, rows


def report(slug, a):
    path = os.path.join(SRC, slug + '.html')
    if not os.path.exists(path):
        sys.exit(f'no source page at {path}')
    opening, rows = stations(path)
    total = opening + sum(w for _, w, _ in rows)
    print(f'python3 tools/station_words.py {slug}')
    print(f'{slug}: {len(rows)} stations, opening block {opening} words, '
          f'stations {total - opening}, page {total} words '
          f'({total // max(1, len(rows))} per station)')
    print(f'  {"station":12s} {"words":>5s}  heading')
    bad = 0
    for hid, w, title in rows:
        flag = ''
        if a.min and w < a.min:
            flag, bad = '  under', bad + 1
        if a.max and w > a.max:
            flag, bad = '  OVER', bad + 1
        print(f'  {hid:12s} {w:5d}  {title}{flag}')
    if a.min or a.max:
        band = f'{a.min or 0} to {a.max or "no ceiling"}'
        print(f'BAND {band}: {bad} station(s) outside it, {len(rows)} measured')
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('slug', nargs='*')
    ap.add_argument('--min', type=int, default=0)
    ap.add_argument('--max', type=int, default=0)
    ap.add_argument('--all', action='store_true')
    a = ap.parse_args()
    slugs = a.slug
    if a.all or not slugs:
        slugs = [os.path.basename(p)[:-5] for p in sorted(glob.glob(os.path.join(SRC, '*.html')))]
    bad = 0
    for slug in slugs:
        bad += report(slug, a)
        print()
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
