#!/usr/bin/env python3
"""Static checks for the polity notes: tag balance, SVG validity,
diagram text overflow and label collisions. No third-party deps."""
import glob
import os
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', 'polity')
sys.path.insert(0, HERE)
import byhand_check  # noqa: E402  (the three rules of a BY HAND block)
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link',
        'meta', 'param', 'source', 'track', 'wbr', 'path', 'circle', 'rect',
        'line', 'polygon', 'polyline', 'ellipse', 'stop', 'use', 'image'}
SIZE = {'t-title': 15, 't-label': 12, 't-mute': 11, 't-year': 12}
BOLD = {'t-title', 't-strong', 't-year'}


class Balance(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.errors = [], []

    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            self.stack.append((tag, self.getpos()))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack:
            self.errors.append(f'stray </{tag}> at {self.getpos()}')
            return
        if self.stack[-1][0] != tag:
            for i in range(len(self.stack) - 1, -1, -1):
                if self.stack[i][0] == tag:
                    self.errors.append(
                        f'</{tag}> at {self.getpos()} closes open '
                        f'<{self.stack[-1][0]}> from {self.stack[-1][1]}')
                    del self.stack[i:]
                    return
            self.errors.append(f'unmatched </{tag}> at {self.getpos()}')
        else:
            self.stack.pop()


def font_of(node):
    fs, bold = None, False
    for token in (node.get('class') or '').split():
        if token in SIZE:
            fs = SIZE[token]
        if token in BOLD:
            bold = True
    m = re.search(r'font-size:\s*([\d.]+)px', node.get('style') or '')
    if m:
        fs = float(m.group(1))
    return (fs or 16), bold


def check_svg(svg_text, where):
    problems = []
    try:
        root = ET.fromstring(svg_text)
    except Exception as exc:  # noqa: BLE001
        return [f'{where}: invalid SVG → {exc}']

    vb = root.get('viewBox')
    if not vb:
        return problems
    width, height = [float(v) for v in vb.split()][2:]
    boxes = []
    for node in root.iter('text'):
        label = ' '.join(''.join(node.itertext()).split())
        if not label:
            continue
        fs, bold = font_of(node)
        w = len(label) * fs * (0.60 if bold else 0.55)
        x = float(node.get('x') or 0)
        y = float(node.get('y') or 0)
        anchor = node.get('text-anchor')
        if anchor == 'middle':
            x -= w / 2
        elif anchor == 'end':
            x -= w
        boxes.append((x, y, w, fs, label))

    for x, y, w, fs, label in boxes:
        if x < -2 or x + w > width + 2:
            problems.append(f'{where}: text overflows box → "{label[:60]}"')
        if y > height or y - fs < 0:
            problems.append(f'{where}: text outside height → "{label[:60]}"')
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            ax, ay, aw, afs, at = boxes[i]
            bx, by, bw, bfs, bt = boxes[j]
            if abs(ay - by) < min(afs, bfs) * 0.8 and not (ax + aw < bx - 2 or bx + bw < ax - 2):
                problems.append(
                    f'{where}: labels collide → "{at[:34]}" / "{bt[:34]}"')
    return problems


def check_structure(pages):
    """Cross-page invariants the tag/SVG checks cannot see: duplicate ids,
    a page missing its shell, and the course-wide nav graph."""
    problems = []
    seen = {}
    for path in pages:
        name = os.path.basename(path)
        with open(path, encoding='utf-8') as fh:
            html = fh.read()
        local = {}
        for m in re.finditer(r'\sid="([^"]+)"', html):
            ident = m.group(1)
            if ident in local:
                problems.append(f'{name}: duplicate id "{ident}"')
            local[ident] = True
            seen.setdefault(ident, []).append(name)
        for token in ('<!DOCTYPE html>', 'name="viewport"', 'notes.css',
                      'notes.js', '<main'):
            if token not in html:
                problems.append(f'{name}: shell missing {token!r}')
        if name != 'index.html' and '<nav class="toplinks">' not in html:
            problems.append(f'{name}: no top navigation strip')
    return problems


def check_byhand(pages):
    """Every BY HAND block is well formed, and both surfaces style it.

    The block is the part of the chapter a candidate carries into the hall. A
    card of five bullets or a marks column adding to nine is not a style defect,
    it is a wrong instruction, so the block rule is a gate and not a review note.
    """
    problems = []
    for name in byhand_check.PAGES:
        page = os.path.join(ROOT, '..', name)
        if os.path.exists(page):
            _, found = byhand_check.check_page(page)
            problems.extend(found)

    sheet = open(os.path.join(ROOT, 'assets', 'notes.css'), encoding='utf-8').read()
    for token in ('/* byhand:start */', '.bh-card{', 'table.bh-order'):
        if token not in sheet:
            problems.append(f'assets/notes.css: BY HAND block missing {token!r}')
    book = os.path.join(ROOT, 'book')
    for path in sorted(glob.glob(os.path.join(book, '*.html'))):
        html = open(path, encoding='utf-8').read()
        if 'class="byhand"' not in html:
            continue
        style = ' '.join(re.findall(r'<style>(.*?)</style>', html, re.S))
        for token in ('.byhand{', '.bh-card{', 'table.bh-order'):
            if token not in style:
                problems.append(
                    f'book/{os.path.basename(path)}: BY HAND styling not imported '
                    f'({token!r})')
        if style.count('.bh-tag{display:inline-block') > 1:
            problems.append(f'book/{os.path.basename(path)}: BY HAND styling in two places')
    return problems


def main():
    pages = sorted(glob.glob(os.path.join(ROOT, '*.html')))
    if not pages:
        print('no pages found under', ROOT)
        return 1
    problems = []
    svg_total = 0
    for path in pages:
        name = os.path.basename(path)
        with open(path, encoding='utf-8') as fh:
            html = fh.read()
        parser = Balance()
        parser.feed(html)
        for err in parser.errors:
            problems.append(f'{name}: {err}')
        for tag, pos in parser.stack:
            problems.append(f'{name}: unclosed <{tag}> from line {pos[0]}')
        svgs = re.findall(r'<svg\b.*?</svg>', html, re.S)
        svg_total += len(svgs)
        for idx, svg in enumerate(svgs):
            problems.extend(check_svg(svg, f'{name} svg#{idx}'))
            if 'role="img"' not in svg:
                problems.append(f'{name} svg#{idx}: missing role="img"')
            if 'aria-label' not in svg:
                problems.append(f'{name} svg#{idx}: missing aria-label')
            if re.search(r'<svg[^>]*\s(width|height)=', svg.split('>', 1)[0] + '>'):
                problems.append(
                    f'{name} svg#{idx}: fixed width/height (use viewBox only)')

    problems.extend(check_structure(pages))
    problems.extend(check_byhand(pages))

    print(f'checked {len(pages)} pages, {svg_total} diagrams')
    if problems:
        print(f'{len(problems)} problem(s):')
        for item in problems:
            print('  -', item)
        return 1
    print('all clean')
    return 0


if __name__ == '__main__':
    sys.exit(main())
