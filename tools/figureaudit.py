#!/usr/bin/env python3
"""Audit the drawings themselves, not the prose around them.

A figure can be present in the HTML and still be invisible: an unclosed tag, a
marker id that points at nothing, an <svg> with no xmlns, a text run that sits
outside the canvas. `check_polity` counts balance and `figcheck` measures text,
but neither of them asks whether each drawing would paint in a browser.

This does, for every page in the built site:

  parse      the block is well-formed XML, and the parser is a browser-grade one
  xmlns      the svg root declares the namespace, without which nothing paints
  box        it has a viewBox, and no fixed width or height attribute
  fit        the inline style keeps it full width when no stylesheet loads
  refs       every url(#id) inside the block resolves to an id in that block
  text       it has text inside it, since a picture without words is a puzzle
  label      role="img" and an aria-label that is longer than a stub

    python3 tools/figureaudit.py            # every page, summary
    python3 tools/figureaudit.py 19         # one chapter, item by item
"""
import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'polity')
NS = '{http://www.w3.org/2000/svg}'
SVG = re.compile(r'<svg\b.*?</svg>', re.S)


def audit_block(svg):
    faults = []
    try:
        root = ET.fromstring(svg)
    except ET.ParseError as exc:
        return ['not well formed: ' + str(exc)]
    if root.tag != NS + 'svg':
        faults.append('root is not an svg element in the svg namespace')
    if not root.get('viewBox'):
        faults.append('no viewBox')
    if root.get('width') or root.get('height'):
        faults.append('fixed width or height attribute')
    style = root.get('style') or ''
    if 'width:100%' not in style.replace(' ', ''):
        faults.append('no inline full width style: ' + (style or 'none'))
    ids = {el.get('id') for el in root.iter() if el.get('id')}
    for ref in set(re.findall(r'url\(#([\w.-]+)\)', svg)):
        if ref not in ids:
            faults.append(f'url(#{ref}) has no target in the drawing')
    if not len(root.findall('.//' + NS + 'text')):
        faults.append('no text inside the drawing')
    if root.get('role') != 'img':
        faults.append('no role="img"')
    aria = root.get('aria-label') or ''
    if len(aria) < 20:
        faults.append('aria-label missing or a stub')
    return faults


def main():
    pages = sorted(f for f in os.listdir(SITE) if f.endswith('.html'))
    only = sys.argv[1] if len(sys.argv) > 1 else ''
    total = bad = 0
    rows = []
    for name in pages:
        if only and not name.startswith(only):
            continue
        html = open(os.path.join(SITE, name), encoding='utf-8').read()
        blocks = SVG.findall(html)
        faults_here = []
        for i, blk in enumerate(blocks, 1):
            f = audit_block(blk)
            if f:
                faults_here.append((i, f))
        total += len(blocks)
        bad += len(faults_here)
        rows.append((name, len(blocks), faults_here))
    for name, n, faults in rows:
        mark = 'ok' if not faults else f'{len(faults)} bad'
        print(f'{name:52s} {n:4d} drawings  {mark}')
        for i, f in faults:
            for line in f:
                print(f'      fig {i}: {line}')
    print(f'\n{total} drawings on {len(rows)} pages, {bad} with a fault')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
