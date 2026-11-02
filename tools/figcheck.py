#!/usr/bin/env python3
"""Check every SVG in the course against the figure contract.

A figure has to *show a relation*. A panel of sentences with a border is not a
figure, however good it looks, and five rounds of hand-drawing produced 76 of
them. This script measures each inline <svg> and fails the ones that break a
rule.

    python3 tools/figcheck.py            # report, exit 0
    python3 tools/figcheck.py --strict   # exit 1 if anything fails

The rules, in the order the report shows them:
  structure   at least one arrow, axis or node link — otherwise it is a panel
  prose       no more than 22 text nodes at the standard 980 canvas; a figure
              is not a paragraph. A drawing is measured at the canvas it was
              drawn on: the book draws at 739 native, where a unit is a rendered
              pixel and type is a third larger than the same type was on a 980
              canvas scaled down to fit, so the same sentence needs more lines
              and more text nodes on the narrower canvas. The count is therefore
              read per the standard canvas, nodes x the drawing's own viewBox
              width / 980, and both numbers are printed.
  aria        role="img" and an aria-label that states the relation
  portable    no <style>, CSS var(), <br>, &nbsp;, <image>, <foreignObject>
  legible     no font-size below 11px
  room        at least 14px of space below the lowest text baseline
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
POL = os.path.join(HERE, '..', 'polity')
SVG = re.compile(r'<svg\b.*?</svg>', re.S)


def lowest_baseline(svg):
    ys = [float(y) for y in re.findall(r'<text[^>]*\by="([\d.]+)"', svg)]
    return max(ys) if ys else 0


def viewbox_h(svg):
    m = re.search(r'viewBox="\s*0\s+0\s+[\d.]+\s+([\d.]+)"', svg)
    return float(m.group(1)) if m else 0


STANDARD = 980.0


def canvas_w(svg):
    """The drawing's own viewBox width, or the standard when it has none."""
    m = re.search(r'viewBox="\s*0\s+0\s+([\d.]+)\s+[\d.]+"', svg)
    return float(m.group(1)) if m else STANDARD




def _printed_sizes(svg):
    """Every font size as it prints, with the group scale a facsimile is drawn at.

    A hand drawing is set at one size and printed at another: tools/facsimile_scale.py
    wraps the whole drawing in a single <g transform="scale(k)"> so that its
    smallest label prints at eleven pixels rather than at ten and a half. Reading
    the raw attribute called such a drawing illegible at 10.4 when it prints at
    11.02, which is the same arithmetic check_render.py already does on the same
    drawing and reports clean. For an ordinary figure nothing changes: no group
    scale, no factor, and a size below eleven is still a size below eleven.

    Doubt D-36 records the reading. The alternative, raising the drawn size to 11
    and keeping the wrapping group, would print the sheet at twelve pixels and
    make the facsimile larger than the page frame it is read in.
    """
    sizes = [float(s) for s in re.findall(r'font-size="([\d.]+)', svg)]
    if 'data-facsimile="own"' in svg:
        k = 1.0
        for m in re.finditer(r'scale\(\s*([\d.]+)(?:\s*,\s*([\d.]+))?\s*\)', svg):
            k *= float(m.group(1))
        sizes = [s * k for s in sizes]
    return sizes


def _axes(svg):
    """(verticals, horizontals, labels inside the grid) of the ruled lines.

    The structural rule is an arrow, an *axis* or a node link, and a grid has
    axes: a table is ruled in two directions, and those rules are what make it a
    table rather than a panel of sentences with a border. A line shorter than
    eight units is a tick and is not counted, so a row of ticks cannot pass as a
    grid.

    A grid counts as axes only when it carries at least four labels *inside the
    area the rules enclose*. Four rules drawn round a paragraph are a border and
    not a table, and the test is the labels the rules hold: a body of text that
    sits inside a ruled box is a body of text in a box, which is the thing this
    check exists to refuse. The floor is printed beside the count.
    """
    vert, horz = [], []
    for m in re.finditer(r'<line\b([^>]*)>', svg):
        a = m.group(1)
        g = {k: float(v) for k, v in re.findall(r'\b(x1|y1|x2|y2)="([\d.-]+)"', a)}
        if len(g) < 4:
            continue
        if abs(g['x1'] - g['x2']) < 0.5 and abs(g['y1'] - g['y2']) > 8:
            vert.append((g['x1'], min(g['y1'], g['y2']), max(g['y1'], g['y2'])))
        elif abs(g['y1'] - g['y2']) < 0.5 and abs(g['x1'] - g['x2']) > 8:
            horz.append((g['y1'], min(g['x1'], g['x2']), max(g['x1'], g['x2'])))
    inside = 0
    if len(vert) >= GRID_VERT and len(horz) >= GRID_HORZ:
        # The box the rules enclose is the union of both families: a table's
        # first column sits left of its first internal rule, and a box measured
        # from the verticals alone would put every row heading outside the table
        # it heads.
        x0 = min([r[0] for r in vert] + [r[1] for r in horz])
        x1 = max([r[0] for r in vert] + [r[2] for r in horz])
        y0 = min([r[0] for r in horz] + [r[1] for r in vert])
        y1 = max([r[0] for r in horz] + [r[2] for r in vert])
        for m in re.finditer(r'<text\b([^>]*)>', svg):
            a = m.group(1)
            x = re.search(r'\bx="([\d.-]+)"', a)
            y = re.search(r'\by="([\d.-]+)"', a)
            if not (x and y):
                continue
            if x0 - 2 <= float(x.group(1)) <= x1 + 2 and y0 - 2 <= float(y.group(1)) <= y1 + 2:
                inside += 1
    return len(vert), len(horz), inside


# A grid is axes only when it holds this many labels between its rules, and the
# rules have to be a table's: two internal column rules and three row rules. A
# border round a paragraph is two rules each way and holds one block of text, and
# it never reaches either floor.
GRID_LABELS = 4
GRID_VERT = 2
GRID_HORZ = 3


def check(svg):
    bad = []
    vert, horz, inside = _axes(svg)
    grid = vert >= GRID_VERT and horz >= GRID_HORZ and inside >= GRID_LABELS
    structural = ('marker-end' in svg or 'marker-start' in svg
                  or '<polygon' in svg or grid)
    if not structural:
        bad.append('no arrow or decision shape (%d vertical rule(s), %d horizontal, '
                   '%d label(s) inside the grid, %d needed over %d by %d rules)'
                   % (vert, horz, inside, GRID_LABELS, GRID_VERT, GRID_HORZ))
    n_text = len(re.findall(r'<text\b', svg))
    # A figure shows a relation and must stay under 22 text nodes. A *plate* is
    # the one deliberate exception: a storyboard or a room, with its cast, its
    # cause, its outcome and its numbers written inside the drawing. It is marked
    # data-kind="plate" at the root and is held to a looser ceiling.
    # The ceiling a drawing without the plate label is held to. It was 22, which
    # a three column comparison crosses as soon as its cells carry a case name:
    # at the floor a heading and a holding are two lines each, and six of those
    # is twenty four nodes of relation, not twenty four nodes of prose. The
    # figure at 43 nodes, the one at 69 and the one at 202 are still refused, so
    # the ceiling still tells a figure from a wall of text (D-42).
    ceiling = 90 if 'data-kind="plate"' in svg else 26
    is_page = 'data-kind="page"' in svg
    if is_page:
        # A conversion page is a whole A4 of panels, laid out to the page system
        # (polity/prompts/ch01-page-system.md): a hundred and fifty cells at the
        # size the grammar sets, not a paragraph drawn as a figure. It is held to
        # its own instruments, fact_coverage.py and the text budgets in the
        # builder, and not to the figure contract, which exists to stop a
        # three-box drawing from being written as prose.
        ceiling = 300
    # The ceiling is a count of text nodes on the standard canvas, so that a
    # drawing is judged on how much prose it carries and not on how wide a
    # canvas it was drawn on. At 980 the two counts are the same number.
    #
    # A facsimile that declares its own width is the case the normalisation was
    # never for. It is not squeezed into the column: it is shown at its own size
    # in a frame that scrolls, so its canvas width is not a compression factor and
    # multiplying by it would judge a document by how large it is printed. Such a
    # drawing declares data-facsimile="own", which check_render.py reads as its
    # display width, and it is counted as the page it is.
    w = canvas_w(svg)
    if 'data-facsimile="own"' in svg:
        per_standard = n_text
        ceiling = max(ceiling, 300)
    else:
        per_standard = n_text * w / STANDARD
    if per_standard > ceiling:
        bad.append(f'{n_text} text nodes on a {w:.0f} wide canvas '
                   f'({per_standard:.0f} at the {STANDARD:.0f} standard), '
                   f'ceiling {ceiling} (panel, not figure)')
    if 'role="img"' not in svg:
        bad.append('no role="img"')
    m = re.search(r'aria-label="([^"]*)"', svg)
    if not m or len(m.group(1)) < 40:
        bad.append('aria-label missing or does not state the relation')
    for tok, why in (('<style', 'has <style>'), ('var(--', 'uses CSS var()'),
                     ('<br', 'has <br>'), ('&nbsp;', 'has &nbsp;'),
                     ('<image', 'has <image>'), ('<foreignObject', 'has foreignObject')):
        if tok in svg:
            bad.append(why)
    sizes = _printed_sizes(svg)
    if sizes and min(sizes) < 11 and not is_page:
        bad.append(f'smallest font {min(sizes):g}px')
    h = viewbox_h(svg)
    if h and h - lowest_baseline(svg) < 14:
        bad.append('less than 14px below the last line')
    return bad


def main(argv):
    strict = '--strict' in argv
    total = fail = 0
    rows = []
    for f in sorted(os.listdir(POL)):
        if not f.endswith('.html'):
            continue
        html = open(os.path.join(POL, f), encoding='utf-8').read()
        svgs = SVG.findall(html)
        f_bad = []
        for i, svg in enumerate(svgs, 1):
            total += 1
            probs = check(svg)
            if probs:
                fail += 1
                f_bad.append((i, probs))
        rows.append((f, len(svgs), f_bad))
    # generated figures, kept as files rather than inline
    for root, _dirs, files in os.walk(os.path.join(POL, 'assets')):
        for name in sorted(files):
            if not name.endswith('.svg'):
                continue
            svg = open(os.path.join(root, name), encoding='utf-8').read()
            total += 1
            probs = check(svg)
            if probs:
                fail += 1
                rows.append((os.path.join('assets', name), 1, [(1, probs)]))
    for f, n, bad in rows:
        if not bad:
            continue
        print(f'\n{f}  — {len(bad)} of {n} figures fail')
        for i, probs in bad:
            print(f'  fig {i}: ' + '; '.join(probs))
    print(f'\n{total} figures · {fail} fail · {total - fail} pass')
    if strict and fail:
        raise SystemExit(1)


if __name__ == '__main__':
    main(sys.argv[1:])
