#!/usr/bin/env python3
"""List the prose blocks of a page that trip the register, with the reason.

    python3 work/hits.py polity/book/src/07-union-and-territories.html

Each line is: block number, tag, the offending categories, and the text. Text
inside quotation marks is ignored, as it is in tools/register_check.py.
SVG labels are listed separately at the end, prefixed with 'svg'.
"""
import re
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from register_check import MARKERS, REPRODUCED  # noqa: E402

BLOCK = re.compile(r'<(h[1-5]|p|li|figcaption|summary|td|th)\b[^>]*>(.*?)</\1>', re.S)
QUOTE = [re.compile(r'<blockquote\b.*?</blockquote>', re.S),
         re.compile(r'\u201c[^\u201d]{0,400}\u201d'),
         re.compile(r'"[^"\n]{0,300}"')]


def strip(t):
    for q in QUOTE:
        t = q.sub(' Q ', t)
    return re.sub(r'<[^>]+>', ' ', t)


def hits(t):
    out = []
    for label, _, pattern in MARKERS:
        n = len(re.findall(pattern, t, re.I))
        if n:
            out.append(f'{label} {n}')
    return out


def blank(pattern, text):
    return pattern.sub(lambda m: ' ' * (m.end() - m.start()), text)


def main(path):
    src = open(path, encoding='utf-8').read()
    src_nosvg = blank(re.compile(r'<svg\b.*?</svg>', re.S), src)
    src_nosvg = blank(re.compile(r'<blockquote\b.*?</blockquote>', re.S), src_nosvg)
    for pat in REPRODUCED:
        src_nosvg = blank(pat, src_nosvg)
    for i, m in enumerate(BLOCK.finditer(src_nosvg)):
        if m.group(1) == 'summary':
            continue
        text = re.sub(r'\s+', ' ', m.group(2)).strip()
        h = hits(strip(text))
        if h:
            limit = None if '--full' in sys.argv else 150
            print(f'{i:3} {m.group(1):10} {", ".join(h):45} {text[:limit]}')
    for m in re.finditer(r'<svg\b.*?</svg>', src, re.S):
        for label in re.findall(r'>([^<>]{3,}[—–][^<>]*)<', m.group(0)):
            print(f'svg {"":10} {"; ".join(hits(strip(label))):45} {label.strip()[:150]}')
        for label in re.findall(r'>([^<>]{3,})<', m.group(0)):
            h = hits(strip(label))
            if h:
                print(f'svg {"":10} {"; ".join(h):45} {label.strip()[:150]}')


if __name__ == '__main__':
    main([a for a in sys.argv[1:] if not a.startswith('--')][0])
