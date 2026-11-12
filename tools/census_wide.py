#!/usr/bin/env python3
"""Count drawings that are shown wider than the page column in a plain frame.

A drawing is drawn on a grid. When the grid is wider than the page column, the
drawing has two ways to be shown: squeezed into the column, where its labels
print below the type floor and print clips its right edge, or at its own width
inside a frame that scrolls, which is what `figure.fig.page` is for
(`polity/assets/notes.css`, the overflow rule).

So the measurement is a join of two facts, and neither alone is it: how wide the
drawing declares itself in `style="...width:NNNpx"`, and whether the `<figure>`
around it carries `page`. A drawing declaring 980 in a plain `fig` is the defect;
the same drawing in a `fig page` is the repair.

`viewBox` is not the signal. The emitters draw on 980, 1029 and 1038.8 by
default, so the viewBox says what the canvas is and the style says what the
sheet is shown at, which is the number that decides whether a label prints at
eleven pixels.

    python3 tools/census_wide.py             # the count, by surface
    python3 tools/census_wide.py --list      # and the figures themselves
    python3 tools/census_wide.py --strict    # exit 1 when any plain frame is wide
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
POL = os.path.join(os.path.dirname(HERE), 'polity')

# The column the book is set to, and the width past which a drawing is no longer
# comfortably inside it. 950 is the round's number: a drawing at 900 still reads
# at the column with its type a shade under the floor, and one over 950 does not.
COLUMN = 739.0
WIDE = 950.0

FIGURE = re.compile(r'(<figure\b[^>]*>)(.*?)(</figure>)', re.S)
HEAD = re.compile(r'<svg\b[^>]*>')


def surfaces():
    """Every page a reader can reach: the site, the book, and the assembled book."""
    out = []
    for name in sorted(os.listdir(POL)):
        if name.endswith('.html'):
            out.append((name, os.path.join(POL, name)))
    book = os.path.join(POL, 'book')
    if os.path.isdir(book):
        for name in sorted(os.listdir(book)):
            if name.endswith('.html'):
                out.append(('book/' + name, os.path.join(book, name)))
    for name in ('read.html',):
        path = os.path.join(POL, name)
        if os.path.exists(path) and not any(s == name for s, _ in out):
            out.append((name, path))
    return out


def measure(path):
    """(plain wide drawings, framed wide drawings) on one page."""
    html = open(path, encoding='utf-8').read()
    plain = framed = 0
    rows = []
    for m in FIGURE.finditer(html):
        tag, inner = m.group(1), m.group(2)
        head = HEAD.search(inner)
        if not head:
            continue
        own = re.search(r'width:\s*([\d.]+)px', head.group(0))
        if not own or float(own.group(1)) <= WIDE:
            continue
        label = re.search(r'data-slug="([^"]*)"', tag)
        label = label.group(1) if label else (re.search(r'id="([^"]*)"', tag) or [None, '?'])[1]
        cls = re.search(r'class="([^"]*)"', tag)
        cls = cls.group(1) if cls else ''
        if 'page' in cls.split():
            framed += 1
        else:
            plain += 1
            rows.append((label, own.group(1), cls))
    return plain, framed, rows


def main(argv):
    listing = '--list' in argv or '--strict' in argv
    total = framed_all = 0
    for name, path in surfaces():
        plain, framed, rows = measure(path)
        total += plain
        framed_all += framed
        if plain or framed:
            print('%-34s plain %3d   framed %3d' % (name, plain, framed))
            if listing:
                for label, width, cls in rows:
                    print('    %-40s %8s px   class="%s"' % (label, width, cls))
    print('\n%d own-width drawing(s) in a plain frame over %.0f px, '
          '%d already in `fig page`' % (total, WIDE, framed_all))
    if '--strict' in argv and total:
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
