#!/usr/bin/env python3
"""Show a facsimile sheet at its own size, and scale it until its type is legible.

A facsimile is a drawing of a document: an A4 sheet, a page of a report, a table
set in eleven point and photographed. It is not a diagram that can be re-flowed,
because its whole point is that it is the document and not a redrawing of it. Two
things follow, and this tool does both.

First, a sheet is shown at its own size inside a frame that scrolls. Scaled into
the page column, a sheet drawn at 1240 units would print its 8.2 unit labels at
4.9 rendered pixels, which is a page nobody can read; shown at 1240 the same label
prints at 8.2. The drawing therefore declares `style="...width:<W>px"`, and
`tools/check_render.py` measures it at that width rather than at the column.

Second, the sheet is scaled up until its smallest label prints at eleven pixels.
The scale is a group around the whole drawing, so every coordinate and every type
size move together: the sheet gets bigger, and nothing on it moves relative to
anything else. That is what makes this the one honest way to raise a facsimile's
type, since its grid is fixed and its cells cannot grow to hold a larger word.

    python3 tools/facsimile_scale.py --check        # what would change, no writes
    python3 tools/facsimile_scale.py                # rewrite the pages
    python3 tools/facsimile_scale.py --page 02-making-of-constitution.html

The floor is 11.0 rendered pixels, and a drawing that is shown at its own width
prints one unit at one pixel, so the target in units is 11.0 and the scale is
11.0 divided by the smallest size on the sheet. A sheet already at 11.0 or above
needs no scale: it only declares its width.
"""
import argparse
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, 'polity', 'book', 'src')

FLOOR = 11.0
MARGIN = 0.02          # a hundredth of a pixel over the floor, so a round number
                       # such as 8.2 does not land at 10.9999

FIGURE = re.compile(r'(<figure\b[^>]*>)(.*?)(</figure>)', re.S)
SVG = re.compile(r'(<svg\b)([^>]*)(>)(.*?)(</svg>)', re.S)
TEXT = re.compile(r'<text\b([^>]*)>', re.S)


def _attrs(s):
    return dict(re.findall(r'([\w:-]+)\s*=\s*"([^"]*)"', s))


def sizes_of(body):
    """Every font size drawn in the body, in the body's own units."""
    out = []
    for m in TEXT.finditer(body):
        a = _attrs(m.group(1))
        size = None
        if 'font-size' in a:
            size = re.match(r'([\d.]+)', a['font-size'])
        if size:
            out.append(float(size.group(1)))
            continue
        m2 = re.search(r'font-size:\s*([\d.]+)px', a.get('style', ''))
        if m2:
            out.append(float(m2.group(1)))
    return out


# The pages that carry hand written sheets drawn inline rather than by a tool.
# On these two pages a drawing whose type is under the floor at the column is a
# document, and it is shown at its own size; everywhere else a drawing under the
# floor is a layout to be repaired, not a facsimile to be scaled.
HANDSHEETS = {'02-making-of-constitution.html', '03a-the-assembly.html'}


def floor_at_column(w):
    """The unit size that prints at eleven pixels in a 739px column."""
    return round(FLOOR * w / 739.0, 2)


def is_facsimile(attrs, body, page=''):
    """A page kind drawing, or a hand written sheet on one of the two pages."""
    if 'data-kind="page"' in attrs:
        return True
    if page not in HANDSHEETS:
        return False
    vb = re.search(r'viewBox="0 0 ([\d.]+)', attrs)
    sizes = sizes_of(body)
    if not vb or not sizes:
        return False
    return min(sizes) < floor_at_column(float(vb.group(1)))


def scale_one(tag, attrs, body):
    """(new tag, new body, k) for one drawing, or None when nothing is needed."""
    vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', attrs)
    if not vb:
        return None
    w, h = float(vb.group(1)), float(vb.group(2))
    sizes = sizes_of(body)
    if not sizes:
        return None
    smallest = min(sizes)
    own = re.search(r'width:\s*([\d.]+)px', _attrs(tag + attrs + '>').get('style', ''))
    if own and 'data-facsimile="own"' in attrs:
        return None                      # already done, and done once
    k = 1.0 if smallest >= FLOOR else round((FLOOR + MARGIN) / smallest, 3)
    nw, nh = round(w * k, 1), round(h * k, 1)
    new_attrs = attrs
    new_attrs = re.sub(r'viewBox="0 0 [\d.]+ [\d.]+"',
                       'viewBox="0 0 %.1f %.1f"' % (nw, nh), new_attrs, count=1)
    style = _attrs('x ' + new_attrs).get('style', '')
    new_style = re.sub(r'width:[^;"]*', 'width:%.1fpx' % nw, style)
    if 'width:' not in new_style:
        new_style = (style + ';' if style else '') + 'width:%.1fpx' % nw
    if 'style="' in new_attrs:
        new_attrs = re.sub(r'style="[^"]*"', 'style="%s"' % new_style, new_attrs, count=1)
    else:
        new_attrs += ' style="%s"' % new_style
    new_attrs += ' data-facsimile="own" data-facsimile-scale="%s"' % k
    if k != 1.0:
        body = '<g transform="scale(%s)">%s</g>' % (k, body)
    return new_attrs, body, k


def rewrite(page_text, page_name=''):
    """(new text, [(figure caption, k, old width, new width)]) for one page."""
    changes = []

    def one_figure(m):
        open_tag, inner, close = m.group(1), m.group(2), m.group(3)
        svg = SVG.search(inner)
        if not svg:
            return m.group(0)
        attrs = svg.group(2)
        if 'data-facsimile="own"' in attrs:
            return m.group(0)
        if not is_facsimile(attrs, svg.group(4), page_name):
            return m.group(0)
        got = scale_one(svg.group(1), attrs, svg.group(4))
        if not got:
            return m.group(0)
        new_attrs, new_body, k = got
        old_w = re.search(r'viewBox="0 0 ([\d.]+)', attrs).group(1)
        new_w = re.search(r'viewBox="0 0 ([\d.]+)', new_attrs).group(1)
        caption = re.search(r'<figcaption[^>]*>(.*?)</figcaption>', inner, re.S)
        label = re.sub(r'<[^>]+>', '', caption.group(1))[:60].strip() if caption else '(no caption)'
        changes.append((label, k, old_w, new_w))
        new_svg = '%s%s%s%s%s' % (svg.group(1), new_attrs, svg.group(3), new_body, svg.group(5))
        return open_tag + inner[:svg.start()] + new_svg + inner[svg.end():] + close

    out = FIGURE.sub(one_figure, page_text)
    return out, changes


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--page', default='', help='one page file name under polity/book/src')
    a = ap.parse_args(argv)
    pages = ([os.path.join(SRC, a.page)] if a.page
             else sorted(glob.glob(os.path.join(SRC, '*.html'))))
    total = 0
    for path in pages:
        text = open(path, encoding='utf-8').read()
        new, changes = rewrite(text, os.path.basename(path))
        if not changes:
            continue
        total += len(changes)
        print('%s: %d facsimile(s)' % (os.path.basename(path), len(changes)))
        for label, k, old_w, new_w in changes:
            print('  scale %-6s width %s to %s  %s' % (k, old_w, new_w, label))
        if not a.check:
            with open(path, 'w', encoding='utf-8') as fh:
                fh.write(new)
    print('%d facsimile(s) %s' % (total, 'would change' if a.check else 'written'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
