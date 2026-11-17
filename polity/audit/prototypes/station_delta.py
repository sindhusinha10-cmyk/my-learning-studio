#!/usr/bin/env python3
"""station_delta.py, what a station lost when it was rewritten.

For every station present in both trees, prints the numbers that were in the baseline
station and are no longer in the new one, plus the word change. Exits 1 if any number is
missing, so it can gate a tranche.

    python3 station_delta.py <baseline-root> <new-root> [station ...]

Roots are repository roots or polity directories; the script looks for the html in both
places. Numbers inside SVG count as present, because a figure may legitimately carry a fact
that the prose dropped. With no station arguments it checks every station it finds.

This is the chapter 02 instrument: those stations are edited in place, not converted to
separate pages, so the test compares the same station against its earlier self. The chapter
01 equivalent for a converted page is fact_coverage.py, which must be run against the
baseline tree for the same reason.
"""
import html
import os
import re
import sys

NUM = re.compile(r'(?<![\w.])\d{1,4}(?![\w.])')
FIGREF = re.compile(r'(?:Fig|Figure|fig)\.?\s*$')
STATION = re.compile(r'(?=<h2 id="(?:s\d+-\d+|p\d+-s\d+)")')


def find(root, name):
    for candidate in (os.path.join(root, name), os.path.join(root, 'polity', name)):
        if os.path.exists(candidate):
            return candidate
    return None


def stations(path):
    raw = open(path, encoding='utf-8').read()
    out = {}
    for part in re.split(STATION, raw):
        m = re.match(r'<h2 id="([^"]+)"', part)
        if not m:
            continue
        text = html.unescape(re.sub(r'<[^>]+>', ' ', part))
        text = re.sub(r'\s+', ' ', text)
        nums = {}
        for n in NUM.finditer(text):
            if FIGREF.search(text[max(0, n.start() - 12):n.start()]):
                continue
            nums.setdefault(n.group(0), text[max(0, n.start() - 60):n.start() + 40].strip())
        words = len(re.sub(r'<svg.*?</svg>', ' ', part, flags=re.S)
                    .replace('<', ' <').split())
        out[m.group(1)] = {'nums': nums, 'words': words}
    return out


def main(argv):
    if len(argv) < 3:
        raise SystemExit(__doc__)
    base, new = argv[1], argv[2]
    only = set(argv[3:])
    files = sorted({f for f in os.listdir(os.path.join(base, 'polity')
                                          if os.path.isdir(os.path.join(base, 'polity')) else base)
                    if f.endswith('.html')})
    bad = 0
    checked = 0
    for name in files:
        p0, p1 = find(base, name), find(new, name)
        if not p0 or not p1:
            continue
        a, b = stations(p0), stations(p1)
        for sid in sorted(set(a) & set(b), key=lambda s: (len(s), s)):
            if only and sid not in only:
                continue
            checked += 1
            lost = sorted((n for n in a[sid]['nums'] if n not in b[sid]['nums']),
                          key=lambda n: (len(n), n))
            dw = b[sid]['words'] - a[sid]['words']
            flag = f'{len(lost)} numbers gone' if lost else 'ok'
            print(f'{name:34} {sid:8} words {dw:+6d}  {flag}')
            for n in lost[:8]:
                print(f'    {n:>5}  ...{a[sid]["nums"][n]}...')
            if lost:
                bad += 1
    print(f'\nchecked {checked} stations, {bad} with numbers missing')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
