#!/usr/bin/env python3
"""figkit: draw diagrams as diagrams, not as paragraphs in a box.

Every figure is generated from a few words of data by a named layout, so the
same layout always looks the same and the text can never overflow. Five
layouts cover the shapes a polity chapter actually needs:

    timeline  axis + dated nodes            (how a provision came to exist)
    ladder    ascending steps               (a doctrine, case by case)
    flow      boxes, arrows, one diamond    (a process, with a fork)
    tree      root -> branches -> leaves    (a scheme's parts)
    matrix    2x2 axes, plotted items       (a comparison that has a trade-off)

Rules the renderer enforces, because five rounds of hand-drawn SVG broke them:
  * a figure must contain a structural mark: an arrow, an axis, or a node link
  * no <style>, no CSS variables, no <br>/&nbsp;, no JS, no <image>
  * text is measured and wrapped, never left to overrun its box
  * minimum font size 11px, minimum bottom padding 14px
  * one arrow marker definition, reused

    python3 tools/figkit.py demo /tmp/figs     # writes svg + png for review
"""
import math
import os
import re
import sys

INK = '#23211e'
MUTE = '#6f675c'
RULE = '#ddd5c6'
PAPER = '#fdfcf8'
FONT = "'DejaVu Sans',Verdana,sans-serif"
# The plate titles are set in a serif, because a chapter of statutes reads as a
# record, not as a dashboard.
SERIF = "Georgia,'DejaVu Serif',Palatino,serif"
# A matte set, taken from ledgers rather than screenshots: slate blue for
# structure, burnt sienna for what failed, bottle green for what followed,
# oxblood for what was struck out, old gold for money, taupe for the second voice.
C = {'amber': '#96603f', 'indigo': '#33475b', 'green': '#3e5a4c',
     'crimson': '#74383c', 'gold': '#8b7434', 'slate': '#5a544b'}
TINT = {'amber': '#f3e9e1', 'indigo': '#eceef1', 'green': '#e9eee9',
        'crimson': '#f1e5e5', 'gold': '#f2eddd', 'slate': '#edebe6'}

W = 980.0   # the drawing grid; the page column is 739.0px, and the re-base to it

# The width past which a drawing is shown at its own size in a frame that
# scrolls rather than squeezed into the column. It is one number in one place:
# every emitter asks `frame_class()` instead of carrying the threshold itself.
WIDE = 950.0

            # is row P20. One unit is not yet one rendered pixel at this width.

# The type floor, computed from the canvas. A label renders at
#
#     size x display width / viewBox width
#
# so a drawing that is printed at 739.0 px needs a size of 11.0 x viewBox width /
# 739.0 to print at 11.00 px, whatever grid it was drawn on. That is the floor,
# and it is a function of the drawing's own width instead of a constant:
#
#     width  739 gets 11.00 units    one unit is one rendered pixel
#     width  980 gets 14.59 units    renders at 11.00 px
#     width 1,240 gets 18.46 units   renders at 11.00 px
#     width  640 gets  9.53 units    renders above 11.00 px, and is already clear
#
# The floor is applied inside the three primitives that set type, wrap(), text()
# and para(), so a layout cannot forget it, and it is applied to the *measure* as
# well as the paint: wrapping a sentence at 10.4 and painting it at 14.59 would
# put the last words of every line outside the box the layout measured. The
# height of a drawing is free, so the answer to a label that no longer fits is a
# taller drawing, never a shorter fact.
FLOOR = 11.0
FLOOR_AT = 739.0


def floor_for(w=None):
    """The smallest type this canvas may print, in the canvas's own units."""
    w = W if w is None else float(w)
    return round(FLOOR * w / FLOOR_AT, 2)


# ---------------------------------------------------------------- primitives
def esc(s):
    s = '' if s is None else str(s)
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def tw(s, size, bold=False):
    """Rough advance width of DejaVu Sans. Deliberately generous."""
    k = 0.60 if bold else 0.565
    return len(s) * size * k


def wrap(s, size, max_w, bold=False):
    size = fs(size)
    words, lines, cur = s.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if tw(t, size, bold) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fs(size, w=None):
    """The type floor for this canvas: a size below floor_for(w) is the floor.

    A drawing is measured against its own width, because the label it prints is
    scaled into the page column: at 980 a unit is 0.754 of a rendered pixel, so
    10.4 units of type is 7.84 px on the page, and 14.59 units is 11.00 px.
    """
    size = float(size or 0)
    smallest = floor_for(w)
    return smallest if size < smallest else size


def text(x, y, s, size=13, color=INK, bold=False, anchor='start', italic=False,
         family=FONT, extra=''):
    """One label line, or one line carrying a second cell as a tspan.

    `extra` is appended inside the same text element, for a line that holds two
    cells on one baseline (a year and the case it belongs to). Same line, same
    font, one node: a reader sees what the two separate texts showed.
    """
    size = fs(size)
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    b = ' font-weight="600"' if bold else ''
    i = ' font-style="italic"' if italic else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" font-size="{size}" '
            f'fill="{color}"{a}{b}{i}>{esc(s)}{extra}</text>')


def para(x, y, s, size=13, max_w=200, color=INK, bold=False, anchor='start',
         leading=1.35):
    size = fs(size)
    out = []
    for i, line in enumerate(wrap(s, size, max_w, bold)):
        out.append(text(x, y + i * size * leading, line, size, color, bold, anchor))
    return '\n'.join(out), len(wrap(s, size, max_w, bold))


def card(x, y, w, head, lines, tone='indigo', pad=14.0, head_size=13.0,
         body_size=12.6, min_h=0.0, head_lc=False):
    """A tinted card whose height comes from the words it holds.

    A card drawn at a fixed height has to be filled with fixed lines, and at the
    floor those lines are wider than the card, so the card either overflows or the
    canvas is widened to hold it. This card is measured: the head and each of the
    sentences are wrapped to the card's own width and the card grows downward to
    hold the lines they need. Height is free and width is not.

    Returns (svg, height).
    """
    body, n = [], 0
    yy = y + pad + fs(head_size) * 0.86
    for ln in wrap(head, head_size, w - 2 * pad, True):
        body.append(text(x + pad, yy, ln, head_size, C[tone], True))
        yy += fs(head_size) * 1.3
    yy += 2.0
    for sentence in lines:
        svg_para, n = para(x + pad, yy, sentence, body_size, w - 2 * pad,
                           MUTE if head_lc else INK)
        body.append(svg_para)
        yy += n * fs(body_size) * 1.35 + 2.0
    h = max(min_h, yy - y + pad - 2.0)
    out = [rect(x, y, w, h, TINT[tone], C[tone], 7, sw=1.2)] + body
    return '\n'.join(out), h


def notes(x, y, sentences, size=12.6, color=None, width=None, gap=None):
    """Two or more sentences of prose, each wrapped to the column, stacked down.

    A note written with `text` is one line, so a sentence longer than the column
    runs past the canvas, and the canvas is then widened to hold it, which lowers
    every rendered pixel on the drawing. A note written with `notes` takes the
    lines it needs and grows downward: height is free and width is not.

    Returns (svg, next_y), where next_y is the baseline below the last line.
    """
    color = INK if color is None else color
    width = (W - x - 40.0) if width is None else width
    gap = (size * 0.55) if gap is None else gap
    out = []
    yy = y
    for sentence in sentences:
        body, n = para(x, yy, sentence, size, width, color)
        out.append(body)
        yy = yy + n * fs(size) * 1.35 + gap
    return '\n'.join(out), yy - gap


def rect(x, y, w, h, fill='white', stroke=RULE, r=8, dash=None, sw=1.2):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def line(x1, y1, x2, y2, color=RULE, sw=1.4, dash=None, arrow=False):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    a = ' marker-end="url(#ar)"' if arrow else ''
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{color}" stroke-width="{sw}"{d}{a}/>')


def path(d, color=RULE, sw=1.4, dash=None, arrow=False, fill='none'):
    ds = f' stroke-dasharray="{dash}"' if dash else ''
    a = ' marker-end="url(#ar)"' if arrow else ''
    return (f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{sw}"'
            f'{ds}{a}/>')


DEFS = ('<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{MUTE}"/></marker></defs>')


def note_band(y, note, w=W):
    """A quiet band of explanation inside the figure itself.

    A diagram should say what is happening in it, not leave the reader to
    reconstruct the point from the caption. This draws that sentence inside
    the frame, tinted, so it travels with the picture.
    """
    if not note:
        return '', 0
    lines = wrap(note, 12.4, w - 150)
    # 34 above the first baseline for the label, 18 per line, and 10 below the
    # last one so descenders clear the border.
    band_h = 34 + len(lines) * 18
    out = [f'<rect x="28" y="{y:.0f}" width="{w - 56:.0f}" height="{band_h:.0f}" '
           f'rx="7" fill="{TINT["gold"]}" stroke="{RULE}" stroke-width="1"/>',
           f'<rect x="28" y="{y:.0f}" width="4" height="{band_h:.0f}" '
           f'fill="{C["gold"]}"/>',
           text(46, y + 20, 'WHAT THIS SHOWS', 11.5, C['gold'], True)]
    for i, line in enumerate(lines):
        out.append(text(46, y + 40 + i * 18, line, 12.4, INK))
    return '\n'.join(out), band_h + 22


def _bottom(svg):
    """The lowest y a drawing actually reaches, in its own units.

    Width is not free: a word that reaches past the right edge widens the canvas
    and lowers every rendered pixel on it. Height is free, so a drawing whose text
    was wrapped after its height was computed grows downward here instead of
    printing outside the frame it was given.
    """
    ys = []
    for m in re.finditer(r'<rect\b[^>]*\by="([\d.]+)"[^>]*\bheight="([\d.]+)"', svg):
        ys.append(float(m.group(1)) + float(m.group(2)))
    for m in re.finditer(r'<circle\b[^>]*\bcy="([\d.]+)"[^>]*\br="([\d.]+)"', svg):
        ys.append(float(m.group(1)) + float(m.group(2)))
    for m in re.finditer(r'<line\b[^>]*\by1="([\d.]+)"[^>]*\by2="([\d.]+)"', svg):
        ys.append(max(float(m.group(1)), float(m.group(2))))
    for m in re.finditer(r'<text\b([^>]*)>(.*?)</text>', svg, re.S):
        attrs, text_body = m.group(1), m.group(2)
        y = re.search(r'\by="([\d.]+)"', attrs)
        size = re.search(r'font-size="([\d.]+)"', attrs)
        if y:
            # a paragraph is one text with one tspan per line, so the ink runs to
            # the last line, not to the first
            drop = sum(float(d) for d in re.findall(r'\bdy="([\d.]+)"', text_body))
            ys.append(float(y.group(1)) + drop + (0.32 * float(size.group(1)) if size else 4.0))
    return max(ys) if ys else 0.0


_TEXT_EL = re.compile(r'<text\b([^>]*)>(.*?)</text>', re.S)


def _pack_lines(body):
    """Draw a wrapped label as one text with one tspan per line.

    A line of prose wrapped to the width of its cell is one label, not four, and
    the kit has always drawn a paragraph that way in K.para. Hand-built labels
    that emit one text per line read as four labels to anything that counts the
    text nodes on a drawing, which is how a paragraph became a crowd. This
    rewrites them, keeping every word and every baseline where it was: the first
    line stays the text's own y and every later line is a tspan carrying its own
    x and the dy from the line above it.
    """
    found = list(_TEXT_EL.finditer(body))
    groups, cur = [], []
    for m in found:
        attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(1)))
        if cur:
            prev = cur[-1][0]
            # the stack has to line up and be set in one size; colour and weight
            # may change line by line, because a heading and the line under it are
            # one label and the tspan carries its own fill and weight.
            same = all(attrs.get(k) == prev.get(k) for k in
                       ('x', 'font-size', 'font-family', 'font-style',
                        'text-anchor', 'opacity'))
            try:
                dy = float(attrs.get('y')) - float(prev.get('y'))
            except (TypeError, ValueError):
                dy = 999.0
            # nothing may stand between two lines of one label: a rule, an arrow
            # or a box between them makes them two labels and they stay two nodes
            touching = body[cur[-1][1].end():m.start()].strip() == ''
            if (same and touching and 10.0 <= dy <= 30.0
                    and '<tspan' not in cur[-1][1].group(2)
                    and '<tspan' not in m.group(2)):
                cur.append((attrs, m, dy))
                continue
        cur = [(attrs, m, 0.0)]
        groups.append(cur)
    out, pos = [], 0
    for g in groups:
        first = g[0][1]
        out.append(body[pos:first.start()])
        if len(g) < 2:
            out.append(first.group(0))
        else:
            merged = first.group(2)
            for attrs, m, dy in g[1:]:
                # every line keeps its own presentation, so a checker that reads a
                # tspan finds the size and the colour that line is set in
                keep = ''.join(' %s="%s"' % (k, v) for k, v in
                               re.findall(r'([\w-]+)="([^"]*)"', m.group(1))
                               if k not in ('x', 'y', 'dy'))
                merged += '<tspan x="%s" dy="%.1f"%s>%s</tspan>' % (
                    attrs.get('x'), dy, keep, m.group(2))
            out.append('<text%s>%s</text>' % (first.group(1), merged))
        pos = g[-1][1].end()
    out.append(body[pos:])
    return ''.join(out)


def frame(h, body, title, aria, w=W, note='', plate=False, attrs='', layout=None):
    # 14 units of clearance under the lowest ink, which is the bottom padding the
    # render gate asks for. A drawing is allowed to be taller than it was drawn.
    body = _pack_lines(body)
    h = max(h, _bottom(body) + 14.0)
    band, extra = note_band(h - 26 if note else 0, note, w)
    if extra:
        # the band sits below the drawing; the canvas grows to hold it
        body = body + '\n' + band
        h = h + extra - 12
    # The layout's own name labels the drawing, so a checker can count distinct
    # figure kinds without guessing from the geometry.
    kind = layout or sys._getframe(1).f_code.co_name
    # A plate is a drawing meant to be read rather than glanced at, so it is
    # allowed more text than a diagram. A flow of five dated boxes with a
    # sentence inside each is a plate; the ceiling it used to break was written
    # for three word diagrams.
    is_plate = plate or kind in ('storyboard', 'cascade', 'story', 'actors', 'matrix',
                                 'room', 'bench', 'demand', 'flow', 'tree')
    plate_attr = ' data-kind="plate"' if is_plate else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}"' + plate_attr + attrs + ' '
            # No width/height attributes: the layout must size itself from the
            # viewBox. The inline style keeps the drawing full width even when the
            # page's stylesheet has not loaded, which is how these pages are
            # reviewed outside the site.
            f'style="display:block;width:100%;height:auto" '
            f'data-layout="{kind}" '
            f'role="img" aria-label="{esc(aria)}">{DEFS}'
            f'<rect x="0" y="0" width="{w:.0f}" height="{h:.0f}" fill="{PAPER}"/>'
            + (text(28, 40, title, 17, INK, bold=True, family=SERIF) if title else '')
            + body + '</svg>')


# ---------------------------------------------------------------- name and description
def titled(svg, title, desc):
    """Put a real accessible name and a description inside the drawing.

    `frame()` writes one `aria-label`, which is a name and only a name: a screen
    reader announces the whole sentence as the figure's title and a reader who
    wants to know what the drawing shows gets nothing further. SVG defines two
    elements for this and both must be the first children of `<svg>`, `<title>`
    for the name and `<desc>` for the description, so this moves the long string
    from the attribute into the element it belongs in.

    The attribute stays. `figcheck.py` fails a figure with no `aria-label` of at
    least forty characters, so this adds the two elements and removes nothing.
    An `aria-label` overrides `<title>` as the accessible name, which is why the
    drawing also carries a linear transcript in the page: the name, the
    description and the transcript are three ways into the same drawing, and the
    reader who needs the third is not served by the first two alone.

    Ids are not used: `inline_svg.unique_ids()` suffixes `id="x"` to `id="x-7"`
    but does not rewrite `aria-labelledby`, so a reference by id would dangle on
    every page after the first. A `<title>` as the first child needs no id.
    """
    m = re.search(r'<svg\b[^>]*>', svg)
    if not m:
        return svg
    head = '<title>%s</title><desc>%s</desc>' % (esc(title), esc(desc))
    return svg[:m.end()] + head + svg[m.end():]


# ---------------------------------------------------------------- the decision band
def decides(body, h, sentence, tone='gold', x=None, w=None):

    """Close a plate on a decision instead of on a list.

    A plate that sets out a comparison and stops has left the reader to do the
    work the plate was drawn for. This draws the last step: a rule down from the
    body into a band carrying the sentence the comparison supports, with an
    arrow, so the drawing answers as well as compares. It returns the new height,
    and it appends to `body` in place, so a caller is one line longer and not
    restructured.
    """
    if isinstance(body, str):
        body = [body]
    w = w or W
    left = 40.0
    inner = w - 80.0
    y = h - 52
    cx = x if x is not None else left + inner / 2.0
    band_h = 20 + 19 * max(1, len(wrap(sentence, 12.4, inner - 34)))
    # a short arrow, drawn only in the gap the caller left between its last
    # baseline and the band, so it never strikes through a footnote
    body.append(line(cx, y - 22, cx, y - 6, C[tone], 1.8, arrow=True))
    body.append(rect(left, y, inner, band_h, TINT[tone], C[tone], 6, sw=1.3))
    p, lines = para(left + 16, y + 24, sentence, 12.4, inner - 34, C[tone], bold=True)
    body.append(p)
    # clearance for the WHAT THIS SHOWS band, which frame() places at h - 26
    return body, y + band_h + 40


# ---------------------------------------------------------------- the ladder
def ladder(rungs, title='', aria='', note=''):
    """A rising sequence of cases. rungs = [(year, name, holding, tone)].

    Up to four rungs climb as a staircase across the page; five or more fall
    back to a rising column, because a staircase that wide makes every box too
    narrow to hold a holding.
    """
    n = len(rungs)
    body = []
    if n <= 4:                                   # staircase
        bw, bh, run, rise, top = 200, 104, 232, 62, 92
        h = top + rise * (n - 1) + bh + 96
        for i, (year, name, hold, tone) in enumerate(rungs):
            tone = tone or ('indigo' if i % 2 == 0 else 'amber')
            x, y = 58 + i * run, top + (n - 1 - i) * rise
            body.append(rect(x, y, bw, bh, TINT[tone], C[tone], 9, sw=1.3))
            body.append(text(x + 14, y + 24, str(year), 13, C[tone], True))
            body.append(text(x + 14, y + 45, name, 13, INK, True))
            pp, _ = para(x + 14, y + 66, hold, 11.2, bw - 26, MUTE)
            body.append(pp)
        body.append(line(58, h - 62, 58 + run * (n - 1) + bw, h - 62, RULE, 1.5, arrow=True))
        body.append(text(58, h - 42, 'earlier · narrower', 11, MUTE))
        body.append(text(58 + run * (n - 1) + bw, h - 42, 'later · wider',
                         11, MUTE, anchor='end'))
        return frame(h, '\n'.join(body), title, aria, note=note), h

    ramp, top, x0 = 14, 88, 54                   # rising column
    bw = W - x0 - 44 - (n - 1) * ramp
    # each rung is as tall as its own wrapped holding needs, never one fixed height
    boxes, y = [], top
    for year, name, hold, tone in rungs:
        tone = tone or 'indigo'
        bh = 52 + 18 * len(wrap(hold, 11.6, bw - 100))
        boxes.append((y, bh, tone, year, name, hold))
        y += bh + 22
    h = y + 34
    for i, (y, bh, tone, year, name, hold) in enumerate(boxes):
        x = x0 + i * ramp
        body.append(rect(x, y, bw, bh, TINT[tone], C[tone], 8, sw=1.2))
        body.append(text(x + 18, y + 30, str(year), 13.5, C[tone], True,
                         extra=' <tspan x="%.1f" font-size="%s" fill="%s">%s</tspan>'
                               % (x + 82, fs(13.2), INK, esc(name))))
        pp, _ = para(x + 82, y + 52, hold, 11.6, bw - 100, MUTE)
        body.append(pp)
        if i < n - 1:
            body.append(line(x + 30, y + bh, x + 30 + ramp, y + bh + 22,
                             MUTE, 1.2, arrow=True))
    # The note band begins 26 units above the drawing's bottom, so the closing
    # label is placed above that line: it used to be drawn at h - 10, which put
    # it inside the band on every ladder of five rungs or more that carried a note.
    body.append(path(f'M 40 {top - 8} L {40 + (n - 1) * ramp} {h - 52}', RULE, 1.2, dash='5 5'))
    body.append(text(36, h - 34, 'earlier', 11, MUTE))
    return frame(h, '\n'.join(body), title, aria, note=note), h


# ---------------------------------------------------------------- a timeline
def timeline(steps, title='', aria='', note=''):
    """steps = [(year, label, tone)].

    Up to three beats sit on one horizontal axis; four or more become a vertical
    spine, because a horizontal axis with five labels makes every label too
    narrow to read and they collide.
    """
    n = len(steps)
    body = []
    if n <= 3:
        left, right = 66, W - 66
        step = (right - left) / max(n - 1, 1)
        lw = min(236.0, step + 40.0)
        lh = fs(11.6) * 1.35
        lines = [wrap(label, 11.6, lw) for _y, label, _t in steps]
        above = max([len(ls) for i, ls in enumerate(lines) if i % 2 == 0] or [0])
        below = max([len(ls) for i, ls in enumerate(lines) if i % 2 == 1] or [0])
        # the axis moves down far enough for the tallest block above it, and the
        # canvas grows for the tallest block below it, so an edge beat can wrap
        # instead of printing half its label outside the frame
        axis = max(128.0, 62.0 + fs(12.5) + above * lh + 30.0)
        h = axis + 42.0 + below * lh + 26.0
        body.append(line(left, axis, right + 6, axis, MUTE, 1.6, arrow=True))
        for i, (year, label, tone) in enumerate(steps):
            x = left + i * step
            tone = tone or ('indigo' if i % 2 else 'amber')
            up = i % 2 == 0
            body.append(f'<circle cx="{x:.1f}" cy="{axis}" r="7" fill="{C[tone]}" '
                        f'stroke="{PAPER}" stroke-width="2"/>')
            # the label is centred on a box that is kept inside the canvas, and
            # the pointer jogs to it: at the last beat the beat itself sits 26
            # units from the edge, which no centred sentence of any length fits in
            cx = min(max(x, 40 + lw / 2), W - 40 - lw / 2)
            yy = axis - 24 if up else axis + 24
            body.append(line(x, axis, x, yy, C[tone], 1.2))
            if abs(cx - x) > 0.5:
                body.append(line(x, yy, cx, yy, C[tone], 1.2))
            body.append(text(cx, yy - 8 if up else yy + 18, str(year), 12.5, C[tone],
                             True, 'middle'))
            if up:
                y0 = yy - 28 - (len(lines[i]) - 1) * lh
            else:
                y0 = yy + 38
            pp, _ = para(cx, y0, label, 11.6, lw, INK, anchor='middle')
            body.append(pp)
        return frame(h, '\n'.join(body), title, aria, note=note), h

    top = 86
    row = 58
    # the canvas must clear the last caption, which may wrap to two or three lines
    last_lines = len(wrap(steps[-1][1], 12.6, W - 172 - 300)) or 1
    h = top + (n - 1) * row + 6 + (last_lines - 1) * 17 + 44
    spine_x, dot = 172, 172
    # The rail points at the last dot and stops at its edge. Ending below the dot
    # put an arrowhead in empty space, which reads as a sixth, undated beat.
    body.append(line(spine_x, top - 18, spine_x, top + row * (n - 1) - 11, RULE, 1.6,
                     arrow=True))
    for i, (year, label, tone) in enumerate(steps):
        tone = tone or ('indigo' if i % 2 else 'amber')
        y = top + i * row
        body.append(text(58, y + 6, str(year), 13.5, C[tone], True))
        body.append(f'<circle cx="{dot}" cy="{y}" r="7" fill="{C[tone]}" '
                    f'stroke="{PAPER}" stroke-width="2"/>')
        pp, lines = para(dot + 26, y + 6, label, 12.6, W - dot - 300, INK)
        body.append(pp)
    return frame(h, '\n'.join(body), title, aria, note=note), h


# ---------------------------------------------------------------- a flow
def flow(boxes, title='', aria='', decision_at=None, note=''):
    """boxes = [(short label, tone)] left to right, one optional diamond."""
    n = len(boxes)
    gap = 26
    bw = (W - 120 - gap * (n - 1)) / n
    # A box has to hold its own caption. Four short boxes across the page are
    # narrow, and a caption that wraps to four lines used to spill out of the
    # 62 pixel box and over the note band, so the height is measured first.
    most = 1
    for i, (label, tone) in enumerate(boxes):
        if decision_at == i:
            continue
        most = max(most, len(wrap(label, 12, bw - 24)) or 1)
    bh = max(62, 26 + (most - 1) * 16 + 16)
    h = 88 + bh + 44
    body, y = [], 88
    for i, (label, tone) in enumerate(boxes):
        x = 60 + i * (bw + gap)
        tone = tone or 'indigo'
        if decision_at == i:
            cx, cy = x + bw / 2, y + bh / 2
            body.append(f'<polygon points="{cx},{cy-34} {cx+44},{cy} {cx},{cy+34} '
                        f'{cx-44},{cy}" fill="{TINT["crimson"]}" stroke="{C["crimson"]}" '
                        f'stroke-width="1.3"/>')
            p, _ = para(cx, cy - 4, label, 11, 62, INK, anchor='middle')
            body.append(p)
        else:
            body.append(rect(x, y, bw, bh, TINT[tone], C[tone], 8, sw=1.2))
            p, lines = para(x + 12, y + 26, label, 12, bw - 24, INK)
            body.append(p)
        if i < n - 1:
            body.append(line(x + bw, y + bh / 2, x + bw + gap - 4, y + bh / 2, MUTE, 1.5,
                             arrow=True))
    return frame(h, '\n'.join(body), title, aria, note=note), h


# ---------------------------------------------------------------- a tree
def tree(root, branches, title='', aria='', note=''):
    """root = (label, tone); branches = [(label, [leaves], tone)].

    A leaf is wrapped to the room that is left on the canvas and the branch grows
    to hold the lines it takes. A leaf printed as one line ran past the right edge
    as soon as the floor raised its type, and the canvas was then widened to hold
    it, which pushed every rendered pixel down again.
    """
    rx, ry, rw = 44, 82, 206
    spine = rx + rw + 34
    leaf_x = spine + 364
    leaf_w = max(120.0, W - 26.0 - leaf_x)
    body = []
    body.append(rect(rx, ry, rw, 62, TINT['indigo'], C['indigo'], 8, sw=1.4))
    p, _n = para(rx + 14, ry + 25, root[0], 12.6, rw - 30, INK, bold=True)
    body.append(p)
    body.append(line(rx + rw, ry + 27, spine, ry + 27, C['indigo'], 1.5))
    y = ry + 6
    for label, leaves, tone in branches:
        tone = tone or 'green'
        wrapped = [wrap(leaf, 11.5, leaf_w) or [''] for leaf in leaves]
        head_lines = wrap(label, 12.2, 258, True) or ['']
        row_h = max(50.0, 24.0 + len(head_lines) * 15.5 + 6.0,
                    18.0 + sum(len(ls) for ls in wrapped) * 26.0 + 8.0)
        body.append(line(spine, y + 22, spine + 26, y + 22, C[tone], 1.4, arrow=True))
        body.append(rect(spine + 26, y, 288, row_h, TINT[tone], C[tone], 7, sw=1.1))
        p, _n = para(spine + 40, y + 24, label, 12.2, 258, INK, bold=True)
        body.append(p)
        ly = y + 18
        for lines in wrapped:
            first = True
            for line_text in lines:
                ly += 26
                if first:
                    body.append(line(spine + 316, y + 24, spine + 348, ly, RULE, 1.1,
                                     arrow=True))
                    body.append(f'<circle cx="{spine + 352}" cy="{ly}" r="3" '
                                f'fill="{C[tone]}"/>')
                    first = False
                body.append(text(leaf_x, ly + 4, line_text, 11.5, MUTE))
        y += row_h + 8.0
    h = max(y + 24, ry + 62 + 24)
    body.append(line(spine, ry + 27, spine, y - 6, C['indigo'], 1.5))
    return frame(h, '\n'.join(body), title, aria, note=note), h


# ---------------------------------------------------------------- a matrix
def matrix(xlab, ylab, quads, title='', aria='', note=''):
    """quads = {(x, y): (heading, items, tone)} with x, y in {-1, +1}.

    Each quadrant is tinted and carries its own heading, because a label
    floating near a corner is not a diagram; the reader has to see which
    square it belongs to.
    """
    cx, cy, w, ht = 96, 66, 780, 300
    h = cy + ht + 96
    body = [rect(cx, cy, w, ht, 'white', RULE, 6, sw=1.2)]
    for (qx, qy), (head, items, tone) in quads.items():
        tone = tone or 'indigo'
        x = cx + (w / 2 if qx > 0 else 0)
        y = cy + (0 if qy > 0 else ht / 2)
        body.append(rect(x + 2, y + 2, w / 2 - 4, ht / 2 - 4, TINT[tone], 'none', 0, sw=0))
        body.append(text(x + 22, y + 34, head, 13, C[tone], True))
        for j, it in enumerate(items):
            body.append(text(x + 22, y + 58 + j * 19, '- ' + it, 11.4, INK))
    body += [line(cx + w / 2, cy, cx + w / 2, cy + ht, RULE, 1.6),
             line(cx, cy + ht / 2, cx + w, cy + ht / 2, RULE, 1.6),
             line(cx, cy + ht + 40, cx + w + 24, cy + ht + 40, MUTE, 1.5, arrow=True),
             line(cx - 40, cy + ht, cx - 40, cy - 16, MUTE, 1.5, arrow=True),
             text(cx + w, cy + ht + 28, xlab, 12, MUTE, True, 'end'),
             text(cx - 52, cy + ht + 18, ylab, 12, MUTE, True)]
    return frame(h, '\n'.join(body), title, aria, note=note), h


# ---------------------------------------------------------------- a stack
def stack(layers, title='', aria='', note=''):
    """layers = [(clause, effect, tone)] drawn as a widening stack.

    Each band is as tall as its wrapped effect needs, and no band is wider than
    the frame, because a band that outruns the canvas loses its own text.
    """
    n = len(layers)
    step = min(62, max(18, int((W - 120 - 300) / max(n - 1, 1))))
    widths = [min(W - 190, 300 + i * step) for i in range(n)]
    wrapped = [wrap(effect, 11.2, w - 28) for (_c, effect, _t), w in zip(layers, widths)]
    heights = [34 + 15.5 * len(w) for w in wrapped]
    h = 88 + sum(heights) + 24 * (n - 1) + 52
    body, y = [], 88
    for i, (clause, effect, tone) in enumerate(layers):
        tone = tone or 'green'
        bw, bh = widths[i], heights[i]
        body.append(rect(44, y, bw, bh, TINT[tone], C[tone], 6, sw=1.2))
        body.append(text(58, y + 20, clause, 12.5, C[tone], True))
        for j, line_txt in enumerate(wrapped[i]):
            body.append(text(58, y + 37 + j * 15.5, line_txt, 11.2, MUTE))
        if i:
            body.append(line(44 + min(bw, widths[i - 1]) / 2, y - 20,
                             44 + min(bw, widths[i - 1]) / 2, y, RULE, 1.2, arrow=True))
        y += bh + 24
    return frame(h, '\n'.join(body), title, aria, note=note), h


def bars(title, unit, series, caption='', aria='', note=''):
    """series = [(label, value, tone)] drawn as a bar chart with a real axis.

    A bar may carry a fourth element, the value it used to have, and the old
    figure is then drawn struck through with the new one beside it. A chapter
    that corrects a count on its own page has to show the correction in the
    drawing, because the drawing is the thing a reader remembers.
    """
    top, row = 92, 46
    h = top + row * len(series) + 92
    mx = max(v for _s in series for v in [_s[1]]) or 1
    # The label column is measured from the longest label at the size it prints,
    # not fixed at 320: at the floor a label of forty characters is 346 units and
    # an end-anchored one at a fixed 320 began outside the left edge of the plate.
    lab = max(tw(item[0], fs(12)) for item in series)
    left, right = max(320.0, min(lab + 40.0, W * 0.52)), W - 120
    axis = top + row * len(series) + 6
    body = [line(left, top - 18, left, axis, MUTE, 1.4),
            line(left, axis, right + 26, axis, MUTE, 1.4, arrow=True)]
    for i, item in enumerate(series):
        label, val, tone = item[0], item[1], item[2]
        old = item[3] if len(item) > 3 else None
        tone = tone or 'indigo'
        y = top + i * row
        bw = (right - left) * val / mx
        body.append(text(left - 14, y + 20, label, 12, INK, False, 'end'))
        body.append(rect(left + 2, y + 4, max(bw, 2), 24, C[tone], C[tone], 4, sw=0))
        if old is None:
            body.append(text(left + bw + 12, y + 21, f'{val:,}', 11.6, C[tone], True))
        else:
            old_s = f'{old:,}'
            ox = left + bw + 12
            ow = tw(old_s, 11.6, bold=True)
            body.append(text(ox, y + 21, old_s, 11.6, C['crimson'], True))
            body.append(line(ox - 1, y + 16, ox + ow + 1, y + 16, C['crimson'], 1.5))
            body.append(text(ox + ow + 10, y + 21, f'{val:,}', 12.4, C[tone], True))
    body.append(text(right + 26, axis + 22, unit, 11, MUTE, False, 'end'))
    if caption:
        # the caption is a sentence, so it is wrapped to the canvas and the canvas
        # grows downward for the lines it takes; printed as one line it reached
        # past the right edge and the whole plate was widened to hold it
        for i, ln in enumerate(wrap(caption, 11.0, W - 88)):
            body.append(text(44, axis + 40 + i * fs(11.0) * 1.35, ln, 11.0, MUTE))
    return frame(h, '\n'.join(body), title, aria, note=note), h



# ---------------------------------------------------------------- actors
def actors(left, right, links, title='', aria='', note=''):
    """Two institutional columns and the traffic between them.

    left/right = (heading, [(name, role, tone)]); links = [(label, tone)] drawn
    as arrows crossing the gap, down the page, in the order they happen.
    """
    top, row = 96, 62
    n = max(len(left[1]), len(right[1]))
    # the boxes end at top + (n-1)*row + 46; the canvas needs room for them and
    # for the note band that frame() will add underneath
    h = top + (n - 1) * row + 46 + 34
    lx, rx, bw = 40, W - 40 - 330, 330
    body = []
    for (head, items), x, tone in ((left, lx, 'indigo'), (right, rx, 'green')):
        body.append(text(x, top - 22, head, 12.5, C[tone], True))
        for i, (name, role, t) in enumerate(items):
            t = t or tone
            y = top + i * row
            body.append(rect(x, y, bw, 46, TINT[t], C[t], 7, sw=1.1))
            body.append(text(x + 14, y + 20, name, 12.3, INK, True))
            body.append(text(x + 14, y + 36, role, 11, MUTE))
    for j, link in enumerate(links):
        label, tone = link[0], link[1]
        direction = link[2] if len(link) > 2 else 'ltr'
        tone = tone or 'crimson'
        y = top + 23 + j * row
        if direction == 'rtl':
            body.append(line(rx, y, lx + bw, y, C[tone], 1.4, arrow=True))
        else:
            body.append(line(lx + bw, y, rx, y, C[tone], 1.4, arrow=True))
        body.append(text((lx + bw + rx) / 2, y - 6, label, 11.2, C[tone], False, 'middle'))
    return frame(h, '\n'.join(body), title, aria, note=note), h


# ---------------------------------------------------------------- before / after
def delta(before, after, act, title='', aria='', note=''):
    """Two panels with the instrument between them.

    before/after = (heading, [(line, tone)]); act = (name, year, tone).
    """
    bw, gap = 360, 180
    n = max(len(before[1]), len(after[1]))
    h = 130 + n * 40 + 40
    body = []
    for (head, items), x, tone in ((before, 40, 'gold'), (after, 40 + bw + gap + 120 - 0, 'green')):
        pass
    x1, x2 = 40, W - 40 - bw
    for (head, items), x, tone in ((before, x1, 'gold'), (after, x2, 'green')):
        body.append(rect(x, 74, bw, h - 110, 'white', C[tone], 8, sw=1.3))
        for j, hl in enumerate(wrap(head, 12.5, bw - 32, bold=True)):
            body.append(text(x + 16, 98 + j * 16, hl, 12.5, C[tone], True))
        for i, (item, t) in enumerate(items):
            t = t or tone
            y = 124 + i * 40
            body.append(f'<circle cx="{x + 22}" cy="{y - 4}" r="4" fill="{C[t]}"/>')
            # wrap the item inside its own panel: a long criterion is a line and
            # a half, not a line that runs off the page
            for j, ln in enumerate(wrap(item, 11.4, bw - 46)):
                body.append(text(x + 36, y + j * 15, ln, 11.4, INK))
    mx = (x1 + bw + x2) / 2
    gap_w = x2 - x1 - bw - 12
    body.append(text(mx, h / 2 - 30, str(act[1]), 11.6, C[act[2] or 'crimson'], True, 'middle'))
    pp, _ = para(mx, h / 2 + 22, act[0], 11.2, gap_w, C[act[2] or 'crimson'],
                 bold=True, anchor='middle')
    body.append(pp)
    body.append(line(x1 + bw + 6, h / 2 - 4, x2 - 6, h / 2 - 4, MUTE, 1.6, arrow=True))
    # sixteen wrapped lines is a plate and not a figure, by the same rule as every
    # other layout that carries prose inside the drawing
    svg = frame(h, '\n'.join(body), title, aria, note=note)
    return svg, h


def story(steps, title='', aria='', note=''):
    """A staged sequence: each beat appears in order when the figure is seen.

    steps = [(label, detail, tone)], drawn as one row of panels, wrapped into
    two rows if there are more than four. The <g class="s" style="--step:n">
    wrapper is what notes.js animates; with no JS every step is simply visible.
    """
    n = len(steps)
    per_row = n if n <= 4 else (3 if n <= 6 else 4)
    rows = (n + per_row - 1) // per_row
    bw, gap = (W - 120 - (per_row - 1) * 18) / per_row, 18
    # The panel is measured, not fixed: a fixed 112px box clipped every beat whose
    # sentence ran past four lines, and the label could collide with the detail.
    lab = [len(wrap(l, 12.4, bw - 58, True)) for l, _d, _t in steps]
    det = [len(wrap(d, 11.4, bw - 34)) for _l, d, _t in steps]
    bh = max(112, max(56 + lab[i] * 15 + det[i] * 15.6 + 14 for i in range(n)))
    row_gap = 40
    h = 96 + rows * (bh + row_gap) + 20
    body = [f'<g class="s" style="--step:0">', text(28, 62, 'STEP BY STEP', 11, MUTE, True), '</g>']
    for i, (label, detail, tone) in enumerate(steps):
        tone = tone or ('indigo' if i % 2 == 0 else 'amber')
        r, c = divmod(i, per_row)
        x = 60 + c * (bw + gap)
        y = 88 + r * (bh + row_gap)
        body.append(f'<g class="s" style="--step:{i + 1}">')
        body.append(rect(x, y, bw, bh, TINT[tone], C[tone], 9, sw=1.3))
        body.append(f'<circle cx="{x + 22:.1f}" cy="{y + 22:.1f}" r="11" fill="{C[tone]}"/>')
        body.append(text(x + 22, y + 27, str(i + 1), 11.5, 'white', True, 'middle'))
        pp, _ = para(x + 46, y + 27, label, 12.4, bw - 58, INK, bold=True)
        body.append(pp)
        pd, _ = para(x + 18, y + 34 + lab[i] * 15, detail, 11.4, bw - 34, MUTE)
        body.append(pd)
        body.append('</g>')
        if c < per_row - 1 and i < n - 1:
            body.append(line(x + bw + 2, y + bh / 2, x + bw + gap - 4, y + bh / 2,
                             MUTE, 1.3, arrow=True))
    svg = frame(h, '\n'.join(body), title, aria, note=note)
    return svg.replace('<svg ', '<svg data-story="1" ', 1), h



# ---------------------------------------------------------------- icons
# A small line-art set, drawn on a 24 by 24 grid and scaled to whatever the
# layout asks for. Nothing here is decorative: each glyph names the kind of fact
# in the panel it sits beside, so a reader can see at a glance whether a beat is
# a battle, a treaty, a payment or a consequence.
GLYPHS = {
    'sword': [('l', 5, 19, 18, 6), ('l', 5, 5, 18, 18), ('l', 8, 16, 11, 19),
              ('l', 8, 8, 11, 5)],
    'scroll': [('r', 5, 4, 14, 16, 2), ('l', 8, 9, 16, 9), ('l', 8, 13, 16, 13),
               ('l', 8, 17, 13, 17)],
    'coin': [('c', 12, 12, 8.5), ('c', 12, 12, 3.6)],
    'ledger': [('r', 4, 3, 16, 18, 2), ('l', 4, 8, 20, 8), ('l', 9, 8, 9, 21)],
    'crown': [('p', 'M4 18 L4 8 L9 12 L12 5 L15 12 L20 8 L20 18 Z'), ('l', 4, 21, 20, 21)],
    'map': [('p', 'M3 6 L9 4 L15 7 L21 5 L21 18 L15 20 L9 17 L3 19 Z'),
            ('p', 'M9 4 L9 17'), ('p', 'M15 7 L15 20')],
    'scale': [('l', 12, 4, 12, 20), ('l', 4, 7, 20, 7), ('p', 'M4 7 L1 14 L7 14 Z'),
              ('p', 'M20 7 L17 14 L23 14 Z'), ('l', 8, 20, 16, 20)],
    'flag': [('l', 5, 3, 5, 21), ('p', 'M5 4 L19 8 L5 12 Z')],
    'factory': [('p', 'M3 20 L3 11 L9 14 L9 11 L15 14 L15 11 L21 14 L21 20 Z'),
                ('l', 3, 20, 21, 20), ('l', 17, 4, 17, 10)],
    'ship': [('p', 'M3 15 L21 15 L17 20 L7 20 Z'), ('l', 12, 3, 12, 15),
             ('p', 'M12 4 L19 11 L12 11 Z')],
    'fort': [('r', 4, 9, 16, 11, 1),
             ('p', 'M4 9 L4 5 L7 5 L7 8 L10 8 L10 5 L14 5 L14 8 L17 8 L17 5 L20 5 L20 9'),
             ('l', 10, 20, 10, 15), ('l', 14, 20, 14, 15)],
    'hourglass': [('p', 'M6 3 L18 3 L12 12 L18 21 L6 21 L12 12 Z')],
    'globe': [('c', 12, 12, 9), ('p', 'M12 3 C7.5 8 7.5 16 12 21'),
              ('p', 'M12 3 C16.5 8 16.5 16 12 21'), ('l', 3, 12, 21, 12)],
    'temple': [('p', 'M12 3 L21 9 L3 9 Z'), ('l', 6, 9, 6, 19), ('l', 12, 9, 12, 19),
               ('l', 18, 9, 18, 19), ('l', 3, 20, 21, 20)],
    'ballot': [('r', 4, 9, 12, 11, 2), ('l', 7, 13, 16, 13), ('p', 'M13 6 L18 2 L21 5 L16 9')],
    'handshake': [('l', 2, 8, 9, 12), ('l', 22, 8, 15, 12),
                  ('r', 8, 10, 8, 6, 3), ('l', 11, 16, 9, 19), ('l', 13, 16, 15, 19)],
    'people': [('c', 8, 8, 3.2), ('p', 'M2.5 20 C2.5 15 5 13 8 13 C11 13 13.5 15 13.5 20'),
               ('c', 17, 9, 2.6), ('p', 'M14 20 C14 16 15.5 14.2 17.5 14.2 C20 14.2 21.5 16 21.5 20')],
    'crowd': [('c', 12, 6.5, 2.6), ('c', 5.5, 9, 2.2), ('c', 18.5, 9, 2.2),
              ('p', 'M6 20 C6 15 8.5 13 12 13 C15.5 13 18 15 18 20'),
              ('p', 'M1 20 C1 16 3 14.2 5.5 14.2'), ('p', 'M23 20 C23 16 21 14.2 18.5 14.2')],
    'masjid': [('p', 'M5 20 L5 12 C5 6.5 19 6.5 19 12 L19 20 Z'), ('l', 2, 20, 22, 20),
               ('l', 12, 6, 12, 3), ('l', 3, 20, 3, 11), ('l', 21, 20, 21, 11),
               ('p', 'M7 20 L7 15 C7 12 17 12 17 15 L17 20')],
    'church': [('p', 'M7 20 L7 9 L12 4 L17 9 L17 20'), ('l', 12, 4, 12, 0.5),
               ('l', 10, 2.5, 14, 2.5), ('l', 2, 20, 22, 20), ('l', 10, 20, 10, 14),
               ('l', 14, 20, 14, 14)],
    'cannon': [('l', 5, 15, 19, 7), ('l', 17, 4, 21, 8), ('c', 9, 17.5, 3.6),
               ('l', 2, 20.5, 15, 20.5), ('l', 15, 20.5, 21, 15)],
    'musket': [('p', 'M2 21 L8 15'), ('l', 8, 15, 20, 4), ('l', 6, 17, 5, 14),
               ('l', 12, 11, 15, 14)],
    'palace': [('p', 'M4 20 L4 11 C4 5.5 20 5.5 20 11 L20 20 Z'), ('l', 1.5, 20, 22.5, 20),
               ('l', 12, 5.5, 12, 2.5), ('p', 'M8 20 L8 16 C8 13 16 13 16 16 L16 20')],
    'parliament': [('p', 'M2.5 8.5 L12 3.5 L21.5 8.5 Z'), ('l', 4, 9, 4, 18),
                   ('l', 9, 9, 9, 18), ('l', 15, 9, 15, 18), ('l', 20, 9, 20, 18),
                   ('l', 1.5, 19.5, 22.5, 19.5)],
    'gavel': [('p', 'M5 19 L11 13'), ('l', 9, 8, 16, 15), ('l', 13, 5, 19, 11),
              ('l', 2.5, 21.5, 8.5, 21.5)],
    'prison': [('r', 4, 3, 16, 18, 1.5), ('l', 9, 3, 9, 21), ('l', 12, 3, 12, 21),
               ('l', 15, 3, 15, 21)],
    'quill': [('p', 'M3 21 C9 17 15 11 21 3 C13 4 7 10 3 21 Z'), ('l', 7, 16, 13, 10)],
    'seal': [('c', 12, 10, 7), ('p', 'M9 16 L7.5 22 L12 19.5 L16.5 22 L15 16')],
    'stamp': [('r', 5, 12, 14, 8, 1.5), ('l', 8, 12, 10, 6), ('l', 16, 12, 14, 6),
              ('l', 9.5, 6, 14.5, 6)],
    'telegraph': [('l', 8, 21, 8, 4), ('l', 4, 7, 12, 7),
                  ('p', 'M14 6 C17 8 17 12 14 14'), ('p', 'M16 3.5 C21 7 21 15 16 18.5')],
    'railway': [('l', 4, 3, 10, 21), ('l', 20, 3, 14, 21), ('l', 5, 18, 19, 18),
                ('l', 6, 13, 18, 13), ('l', 7.5, 8, 16.5, 8)],
    'press': [('r', 3, 13, 18, 8, 1.5), ('l', 12, 13, 12, 7), ('l', 5, 7, 19, 7),
              ('c', 12, 4, 1.8)],
    'school': [('p', 'M3 20 L3 10 L12 3.5 L21 10 L21 20 Z'), ('l', 1.5, 20, 22.5, 20),
               ('r', 10, 14, 4, 6, 0.6), ('l', 7, 12, 12, 12)],
    'famine': [('p', 'M3 13 L21 13 C21 19 3 19 3 13 Z'), ('l', 6, 21, 18, 21),
               ('p', 'M8 9 C9 6 11 6 12 9'), ('p', 'M15 9 C16 6 18 6 19 9')],
    'plough': [('l', 3, 9, 21, 9), ('l', 3, 14, 21, 14), ('l', 3, 19, 21, 19),
               ('l', 12, 9, 12, 3), ('l', 9, 3, 15, 3)],
    'loom': [('r', 4, 6, 16, 13, 1), ('l', 8, 6, 8, 19), ('l', 12, 6, 12, 19),
             ('l', 16, 6, 16, 19), ('l', 2, 3, 22, 3)],
    'anchor': [('l', 12, 3, 12, 20), ('p', 'M5 14 C5 20.5 19 20.5 19 14'),
               ('l', 8, 7, 16, 7), ('c', 12, 3, 1.6)],
    'clock': [('c', 12, 12, 9), ('l', 12, 5, 12, 12), ('l', 12, 12, 17, 14)],
    'briefcase': [('r', 2.5, 7, 19, 13, 2), ('l', 9, 7, 9, 4), ('l', 15, 7, 15, 4),
                  ('l', 9, 4, 15, 4), ('l', 2.5, 13, 21.5, 13)],
    'document': [('p', 'M6 3 L15 3 L19 7 L19 21 L6 21 Z'), ('p', 'M15 3 L15 7 L19 7'),
                 ('l', 9, 11, 16, 11), ('l', 9, 15, 16, 15)],
    'treaty': [('r', 3, 5, 11, 15, 1), ('r', 10, 4, 11, 15, 1), ('c', 16, 17, 2.6),
               ('l', 6, 10, 10, 10), ('l', 6, 14, 10, 14)],
    'fist': [('p', 'M8 20 L8 10 C8 8 11 8 11 10 L11 6 C11 4 14 4 14 6 L14 10'),
             ('l', 8, 20, 17, 20), ('l', 17, 20, 17, 13)],
    'lamp': [('p', 'M4 12 C4 7 20 7 20 12 C16 9 8 9 4 12 Z'), ('l', 12, 4, 12, 8),
             ('l', 9, 20, 15, 20), ('l', 12, 12, 12, 20)],
    'vote': [('r', 3, 8, 13, 12, 1.5), ('l', 6, 12, 13, 12), ('l', 13, 8, 18, 3),
             ('l', 20, 5, 22, 7)],
}


def icon(glyph, x, y, s, color, tint=None):
    """A glyph in a tinted tile, with its top left corner at x, y."""
    out = []
    if tint:
        out.append(rect(x, y, s, s, tint, 'none', s * 0.22, sw=0))
    k = s / 24.0
    ox, oy = x + s * 0.16, y + s * 0.16
    kk = s * 0.68 / 24.0
    sw = max(1.2, 1.9 * s / 54.0)
    for item in GLYPHS.get(glyph, GLYPHS['scroll']):
        kind = item[0]
        if kind == 'c':
            _, cx, cy, r = item
            out.append(f'<circle cx="{ox + cx * kk:.2f}" cy="{oy + cy * kk:.2f}" '
                       f'r="{r * kk:.2f}" fill="none" stroke="{color}" stroke-width="{sw:.2f}"/>')
        elif kind == 'l':
            _, x1, y1, x2, y2 = item
            out.append(f'<line x1="{ox + x1 * kk:.2f}" y1="{oy + y1 * kk:.2f}" '
                       f'x2="{ox + x2 * kk:.2f}" y2="{oy + y2 * kk:.2f}" '
                       f'stroke="{color}" stroke-width="{sw:.2f}" stroke-linecap="round"/>')
        elif kind == 'r':
            _, rx, ry, rw, rh, rr = item
            out.append(f'<rect x="{ox + rx * kk:.2f}" y="{oy + ry * kk:.2f}" '
                       f'width="{rw * kk:.2f}" height="{rh * kk:.2f}" rx="{rr * kk:.2f}" '
                       f'fill="none" stroke="{color}" stroke-width="{sw:.2f}"/>')
        elif kind == 'p':
            # Path data is written in the 24 by 24 grid, with numbers separated by
            # spaces or commas. Walk the token stream and scale every coordinate
            # pair; a naive substitution here silently collapses a curve to the
            # origin, which is how a crown once came out as a dash.
            tokens = re.findall(r'[A-Za-z]|-?\d*\.?\d+', item[1])
            pending, out_tokens = [], []

            def flush():
                for i in range(0, len(pending) - 1, 2):
                    out_tokens.append(f'{ox + pending[i] * kk:.2f}')
                    out_tokens.append(f'{oy + pending[i + 1] * kk:.2f}')
                pending.clear()

            for tok in tokens:
                if tok.isalpha():
                    flush()
                    out_tokens.append(tok)
                else:
                    pending.append(float(tok))
            flush()
            out.append(f'<path d="{" ".join(out_tokens)}" fill="none" stroke="{color}" '
                       f'stroke-width="{sw:.2f}" stroke-linejoin="round" '
                       f'stroke-linecap="round"/>')
    return '\n'.join(out)


# ---------------------------------------------------------------- hand drawn
def rough(x1, y1, x2, y2, color=None, sw=1.4, jitter=2.2, seed=0):
    """A line drawn twice, off true, the way a pen leaves a line on paper.

    Answer diagrams in an examination are drawn by hand, so a printed one that is
    too straight teaches the wrong thing: the candidate has to be shown what a
    sketch that scores looks like, and a sketch is never ruled.
    """
    color = color or MUTE
    import random
    rnd = random.Random(seed)
    out = []
    for k in range(2):
        mx, my = (x1 + x2) / 2 + rnd.uniform(-jitter, jitter), (y1 + y2) / 2 + rnd.uniform(-jitter, jitter)
        out.append(f'<path d="M{x1 + rnd.uniform(-jitter, jitter):.1f} {y1 + rnd.uniform(-jitter, jitter):.1f} '
                   f'Q{mx:.1f} {my:.1f} {x2 + rnd.uniform(-jitter, jitter):.1f} '
                   f'{y2 + rnd.uniform(-jitter, jitter):.1f}" fill="none" stroke="{color}" '
                   f'stroke-width="{sw}" stroke-linecap="round" opacity="{0.85 if k else 0.55}"/>')
    return '\n'.join(out)


def rough_box(x, y, w, h, color=None, sw=1.4, seed=1):
    color = color or MUTE
    return '\n'.join([rough(x, y, x + w, y, color, sw, seed=seed),
                      rough(x + w, y, x + w, y + h, color, sw, seed=seed + 1),
                      rough(x + w, y + h, x, y + h, color, sw, seed=seed + 2),
                      rough(x, y + h, x, y, color, sw, seed=seed + 3)])


def rough_arrow(x1, y1, x2, y2, color=None, sw=1.6, seed=7):
    color = color or INK
    # a real triangle, so the drawing reads as an arrow to a reader and to a checker
    head = (f'<polygon points="{x2:.1f},{y2:.1f} {x2 - 10:.1f},{y2 - 5.5:.1f} '
            f'{x2 - 10:.1f},{y2 + 5.5:.1f}" fill="{color}" stroke="{color}" '
            f'stroke-width="1"/>')
    return rough(x1, y1, x2, y2, color, sw, seed=seed) + head


# ---------------------------------------------------------------- the storyboard
def storyboard(panels, title='', aria='', note='', chips=None, chips_head='THE NUMBERS', cast=None):
    """A story of four or five beats, each beat drawn with its own glyph.

    panels = [(glyph, kicker, head, [line, ...], tone)] read downwards as a
    filmstrip: why it happened, what was done, what it cost or paid, and what
    followed. `chips` is an optional row of numbers, [(value, label)], for the
    figures a reader is expected to carry away.
    """
    pad, tile = 40.0, 54.0
    tx = pad + tile + 22
    col_w = W - tx - pad - 26
    rows = []
    for glyph, kicker, head, lines, tone in panels:
        tone = tone or 'indigo'
        hl = wrap(head, 15.0, col_w, bold=True)
        ll = [(ln, wrap(ln, 12.4, col_w)) for ln in lines]
        h = 18 + len(hl) * 20 + 12 + sum(len(w) * 17 for _t, w in ll) + 10 * (len(ll) - 1) + 14
        rows.append((glyph, kicker, hl, ll, tone, max(h, tile + 30)))
    chip_w = (W - 2 * pad - (len(chips) - 1) * 12) / len(chips) if chips else 0.0
    chip_lines = [wrap(lab, 11.0, chip_w - 26) for _v, lab in chips] if chips else []
    chip_h = 34 + max((len(c) for c in chip_lines), default=0) * 14 if chips else 0.0
    cast_rows, cast_h = [], 0.0
    if cast:
        cols_c = min(4, len(cast))
        cw_c = (W - 2 * pad - (cols_c - 1) * 12) / cols_c
        cards = []
        for name, office, aim, tone in cast:
            nm = wrap(name, 12.6, cw_c - 36, bold=True)
            off = wrap(office, 11.0, cw_c - 36)
            am = wrap(aim, 11.2, cw_c - 36)
            hh = 12 + len(nm) * 16 + 6 + len(off) * 14 + 6 + len(am) * 15 + 10
            cards.append((nm, off, am, tone or 'slate', hh))
        cast_rows = [cards[i:i + cols_c] for i in range(0, len(cards), cols_c)]
        cast_h = 24 + sum(max(c[4] for c in row) for row in cast_rows) + 10 * (len(cast_rows) - 1) + 14

    y0 = 96.0 + cast_h
    total = y0 + sum(r[5] for r in rows) + 12 * (len(rows) - 1) + 24
    if chips:
        total += 10 + 20 + chip_h + 34
    body = []
    if cast:
        cols_c = min(4, len(cast))
        cw_c = (W - 2 * pad - (cols_c - 1) * 12) / cols_c
        body.append(text(pad, 100, 'WHO WAS IN IT, THE OFFICE EACH HELD, AND WHAT EACH WANTED', 11.2, MUTE, True))
        yy = 110
        for row in cast_rows:
            rh = max(c[4] for c in row)
            for j, (nm, off, am, tone, hh) in enumerate(row):
                x = pad + j * (cw_c + 12)
                body.append(rect(x, yy, cw_c, rh, 'white', RULE, 8, sw=1.0))
                body.append(f'<rect x="{x}" y="{yy}" width="4" height="{rh}" fill="{C[tone]}"/>')
                body.append(text(x + 14, yy + 20, nm[0] if nm else '', 12.6, INK, True))
                ty = yy + 20
                for k, ln in enumerate(nm):
                    if k:
                        body.append(text(x + 14, ty + k * 16, ln, 12.6, INK, True))
                ty += (len(nm) - 1) * 16 + 18
                for k, ln in enumerate(off):
                    body.append(text(x + 14, ty + k * 14, ln, 11.0, C[tone], True))
                ty += len(off) * 14 + 4
                for k, ln in enumerate(am):
                    body.append(text(x + 14, ty + k * 15, ln, 11.2, MUTE))
            yy += rh + 10
    y = y0
    for i, (glyph, kicker, hl, ll, tone, h) in enumerate(rows):
        body.append(rect(pad, y, W - 2 * pad - 26, h, 'white', RULE, 10, sw=1.1))
        body.append(f'<rect x="{pad}" y="{y}" width="5" height="{h}" fill="{C[tone]}"/>')
        body.append(icon(glyph, pad + 16, y + (h - tile) / 2, tile, C[tone], TINT[tone]))
        body.append(text(tx, y + 22, kicker, 11.2, C[tone], True))
        for j, ln in enumerate(hl):
            body.append(text(tx, y + 22 + 21 + j * 20, ln, 15.0, INK, True))
        ly = y + 22 + 21 + len(hl) * 20 + 8
        for _t, wl in ll:
            for ln in wl:
                body.append(text(tx, ly, ln, 12.4, INK))
                ly += 17
            ly += 10
        if i < len(rows) - 1:
            cx = pad + 16 + tile / 2
            body.append(line(cx, y + h + 1, cx, y + h + 11, RULE, 1.6, arrow=True))
        y += h + 12
    if chips:
        y += 10
        body.append(text(pad, y + 12, chips_head, 11.2, MUTE, True))
        yy = y + 20
        for j, (value, label) in enumerate(chips):
            x = pad + j * (chip_w + 12)
            body.append(rect(x, yy, chip_w, chip_h, TINT['gold'], RULE, 8, sw=0.9))
            body.append(text(x + 13, yy + 24, str(value), 15.5, C['gold'], True))
            for k, ln in enumerate(chip_lines[j]):
                body.append(text(x + 13, yy + 42 + k * 14, ln, 11.0, MUTE))
    return frame(total, '\n'.join(body), title, aria, note=note), total


LAYOUTS = {'story': story, 'storyboard': storyboard, 'bars': bars, 'actors': actors, 'delta': delta, 'ladder': ladder, 'timeline': timeline, 'flow': flow,
           'tree': tree, 'matrix': matrix, 'stack': stack}


def render(kind, *a, **kw):
    return LAYOUTS[kind](*a, **kw)


# ---------------------------------------------------------------- the bench
def bench(bench_line, question, parties, holding, dissent='', title='', aria='',
          note=''):
    """A courtroom seen from the bar: who sat, what was asked, how it was answered.

    bench_line  the court and its composition, e.g. 'Five judges, Chief Justice Chandrachud'
    question    the question the case had to answer, in one sentence
    parties     [(who, what they argued, tone)] exactly two, petitioner and respondent
    holding     the answer the majority gave
    dissent     the minority view, or '' where the bench was unanimous

    The shape is deliberate. The bench sits above, the question hangs between the
    parties, and the arrows run from the arguments up to the question and from the
    question up to the court, because that is the direction in which a case moves.
    """
    party_tone = ['amber', 'crimson']
    top, bw = 78.0, 660.0
    bx = (W - bw) / 2
    q_w = 520.0
    qx = (W - q_w) / 2
    lead = 1.35
    # Every band is measured at the size it prints, which is the floor. The bench
    # caption and each party's name used to be drawn as one line on a pitch of 17
    # units that the floor outgrew, so a name of forty characters printed past the
    # right edge of the plate and the canvas was widened to keep it.
    bench_lines = wrap(bench_line, 12.2, bw - 36)
    bench_h = 42 + (len(bench_lines) - 1) * fs(12.2) * lead + 16
    y_q = top + bench_h + 44
    q_lines = wrap(question, 11.6, q_w - 44)
    q_h = 28 + len(q_lines) * fs(11.6) * lead + 6
    p_w = 410.0
    who_lines = [wrap(who, 12, p_w - 32, True) for who, _w, _t in parties[:2]]
    p_lines = [wrap(what, 11.4, p_w - 32) for _w, what, _t in parties[:2]]
    p_h = (40 + max(len(a) * fs(12) * 1.3 + 8 + len(b) * fs(11.4) * lead
                    for a, b in zip(who_lines, p_lines))) if p_lines else 60.0
    y_p = y_q + q_h + 46
    y_h = y_p + p_h + 40
    hold_lines = wrap(holding, 11.4, W - 150)
    h_h = 30 + len(hold_lines) * fs(11.4) * lead
    y_d = y_h + h_h + 16
    dis_lines = wrap(dissent, 11.4, W - 150) if dissent else []
    d_h = 34 + len(dis_lines) * fs(11.4) * lead if dissent else 0
    h = y_d + d_h + (28 if dissent else 22)

    body = [rect(bx, top, bw, bench_h, TINT['indigo'], C['indigo'], 8, sw=1.3),
            text(bx + 18, top + 22, 'THE BENCH', 11, C['indigo'], True)]
    for i, ln in enumerate(bench_lines):
        body.append(text(bx + 18, top + 42 + i * fs(12.2) * lead, ln, 12.2, INK))
    # the case rises: question to bench, arguments to question
    body.append(line(W / 2, y_q - 10, W / 2, top + bench_h + 4, MUTE, 1.5, arrow=True))
    body.append(rect(qx, y_q, q_w, q_h, TINT['gold'], C['gold'], 7, sw=1.2))
    body.append(text(qx + 16, y_q + 18, 'THE QUESTION AT THE BAR', 11, C['gold'], True))
    for i, ln in enumerate(q_lines):
        body.append(text(qx + 16, y_q + 38 + i * fs(11.6) * lead, ln, 11.6, INK))
    for i, (who, what, tone) in enumerate(parties[:2]):
        tone = tone or party_tone[i]
        x = 46 if i == 0 else W - 46 - p_w
        body.append(rect(x, y_p, p_w, p_h, TINT[tone], C[tone], 8, sw=1.2))
        yy = y_p + 22
        for ln in who_lines[i]:
            body.append(text(x + 16, yy, ln, 12, C[tone], True))
            yy += fs(12) * 1.3
        body.append(para(x + 16, yy + 6, what, 11.4, p_w - 32, INK)[0])
        sx = x + p_w / 2
        ex = qx + 70 if i == 0 else qx + q_w - 70
        body.append(path(f'M {sx} {y_p - 4} C {sx} {y_p - 26}, {ex} {y_q + q_h + 26}, {ex} '
                         f'{y_q + q_h + 4}', MUTE, 1.4, arrow=True))
    body.append(rect(46, y_h, W - 92, h_h, TINT['green'], C['green'], 8, sw=1.3))
    body.append(text(62, y_h + 20, 'WHAT THE COURT HELD', 11, C['green'], True))
    for i, ln in enumerate(hold_lines):
        body.append(text(62, y_h + 40 + i * fs(11.4) * lead, ln, 11.4, INK))
    if dissent:
        body.append(rect(46, y_d, W - 92, d_h, TINT['crimson'], C['crimson'], 8, sw=1.1))
        body.append(text(62, y_d + 20, 'THE DISSENT', 11, C['crimson'], True))
        for i, ln in enumerate(dis_lines):
            body.append(text(62, y_d + 40 + i * fs(11.4) * lead, ln, 11.4, INK))
    # the dissent band runs into the note band without this padding
    return frame(h + 22, '\n'.join(body), title, aria, note=note), h + 22


# ---------------------------------------------------------------- the event card
def event(when, where, what, why, after, tone='amber', title='', aria='', note=''):
    """One dated fact, drawn as an image: when, where, what, why, and what followed.

    This is the layout for an event that a reader has to remember as an event
    rather than as a clause: a demolition, a dismissal, an assassination, a
    swearing in. The spine down the left is a real arrow, so the card reads as a
    moment in a sequence rather than as a box of text.
    """
    tone = tone or 'amber'
    dx = 56.0
    spine = 300.0
    tx = spine + 34
    col_w = W - tx - 46
    rows = [('WHAT HAPPENED', what, tone), ('WHY IT HAPPENED', why, 'indigo'),
            ('WHAT FOLLOWED', after, 'green')]
    wrapped = [(lab, wrap(txt, 11.6, col_w), t) for lab, txt, t in rows]
    heights = [34 + 17 * len(ls) for _l, ls, _t in wrapped]
    y0 = 108.0
    h = y0 + sum(heights) + 24 * 2 + 74
    body = [rect(dx - 12, 84, 230, 56, TINT[tone], 'none', 6, sw=0),
            text(dx, 104, str(when), 25, C[tone], True),
            text(dx, 128, where, 12, MUTE)]
    body.append(line(spine, 96, spine, h - 46, RULE, 1.6, arrow=True))
    body.append(f'<circle cx="{spine}" cy="96" r="6" fill="{C[tone]}"/>')
    y = y0
    for (lab, lines, t), bh in zip(wrapped, heights):
        body.append(f'<circle cx="{spine}" cy="{y + 18}" r="4.5" fill="{C[t]}"/>')
        body.append(text(tx, y + 16, lab, 11, C[t], True))
        for i, ln in enumerate(lines):
            body.append(text(tx, y + 36 + i * 17, ln, 11.6, INK))
        y += bh + 24
    return frame(h, '\n'.join(body), title, aria, note=note), h


# ---------------------------------------------------------------- the stat panel
def stat(items, title='', aria='', note='', footer=''):
    """An infographic of three or four numbers, each with the sentence it proves.

    items = [(value, unit, what it means, tone)]. A number on its own is trivia;
    the caption underneath is why the figure exists. The axis under the row is
    the structural mark that keeps this a figure rather than a panel.
    """
    n = max(1, len(items))
    gap = 20.0
    cw = (W - 92 - gap * (n - 1)) / n
    top = 92.0
    # The card is measured from the sentence under the number, not fixed at a
    # height that only holds three lines of smaller type: a meaning that needs a
    # fourth line gets a taller card, because a cut line is a lost fact.
    deepest = max(len(wrap(m, 11.4, cw - 32)) for _v, _u, m, _t in items)
    ch = 78 + deepest * 16 + 16
    h = top + ch + 96
    body = []
    for i, (value, unit, meaning, tone) in enumerate(items):
        tone = tone or 'indigo'
        x = 46 + i * (cw + gap)
        body.append(rect(x, top, cw, ch, TINT[tone], C[tone], 9, sw=1.3))
        body.append(text(x + 16, top + 52, str(value), 34, C[tone], True))
        ux = x + 16 + tw(str(value), 34, True) + 8
        if unit:
            body.append(text(ux, top + 50, unit, 11.6, MUTE, True))
        lines = wrap(meaning, 11.4, cw - 32)
        for j, ln in enumerate(lines):
            body.append(text(x + 16, top + 78 + j * 16, ln, 11.4, INK))
    y_axis = top + ch + 26
    body.append(line(46, y_axis, W - 46, y_axis, MUTE, 1.4, arrow=True))
    if footer:
        body.append(text(46, y_axis + 20, footer, 11, MUTE))
    return frame(h, '\n'.join(body), title, aria, note=note), h


# ---------------------------------------------------------------- demo
DEMO = {
    'ladder': ([(1950, 'A.K. Gopalan', 'Art 19 and 21 are separate cells', 'crimson'),
                (1978, 'Maneka Gandhi', 'procedure must be fair, just, reasonable', 'amber'),
                (1980, 'Minerva Mills', 'rights and directives are not rivals', 'gold'),
                (1985, 'Olga Tellis', 'livelihood is part of life', 'green'),
                (2017, 'Puttaswamy', 'privacy read into Art 21; proportionality', 'indigo')],
               'Article 21: from procedure to substance',
               'Five judgments climb a staircase; each step widens what Article 21 '
               'protects, from procedure in 1950 to proportionality in 2017.'),
    'timeline': ([(1773, 'Regulating Act', 'amber'), (1861, 'Indian Councils Act', 'indigo'),
                  (1919, 'Dyarchy in provinces', 'green'), (1935, 'Provincial autonomy', 'gold'),
                  (1947, 'Independence', 'crimson')],
                 'The chain that produced 1950',
                 'A horizontal axis runs 1773 to 1947; each dated node is an instrument '
                 'that handed the next one its problem.'),
    'flow': ([('Bill introduced', 'indigo'), ('Second reading', 'indigo'),
              ('Money Bill?', 'crimson'), ('Rajya Sabha 14 days', 'amber'),
              ('Assent', 'green')], 'How a Money Bill passes',
             'A bill moves left to right; at the third box the route forks on whether '
             'the Speaker certifies it a Money Bill, after which the Rajya Sabha has '
             'fourteen days and no power of amendment.', 2),
    'tree': (('Article 19', 'indigo'),
             [('6 rights', ['speech', 'assembly', 'association'], 'green'),
              ('6 clauses', ['2) sovereignty', '3) public order'], 'amber')],
             'Article 19 at a glance',
             'A root box for Article 19 branches into the six rights and the six '
             'restriction clauses, each with its leaves.'),
    'matrix': ('the right reaches further ->', 'private conduct',
               {(1, 1): ('horizontal review', ['Art 17, 23, 24', 'writ against a person'], 'crimson'),
                (-1, 1): ('no remedy', ['Art 19(1)(a) dropped', 'against private censors'], 'gold'),
                (1, -1): ('ordinary law', ['Art 14 binds the State', 'contract, tort, IPC'], 'green'),
                (-1, -1): ('status quo', ['no claim at all', 'the residual'], 'indigo')},
               'Who the right binds',
               'Two axes cross at state action and private action; the four quadrants '
               'separate horizontal review from no remedy at all.'),
    'bars': ('Where the money went, 2025-26', 'rupees crore',
             [('Ladli Behna', 18669, 'amber'), ('Farm loan waiver', 0 + 8000, 'green'),
              ('Roads', 12500, 'indigo'), ('Health', 9800, 'crimson')],
             'budget estimates, not revised', 'Four bars share one baseline, so the '
             'comparison between them is the point of the figure.'),
    'bench': ('Five judges, Chief Justice Chandrachud',
              'Whether a Governor may keep a bill on his desk for ever',
              [('The State of Punjab', 'the bill was passed twice and is still on the file', 'amber'),
               ('The Governor', 'the Constitution prescribes no time limit', 'crimson')],
              'He must return the bill as soon as possible, and there is no pocket veto',
              'One judge dissented on the reach of Article 142',
              'A case at the bar',
              'A bench above, two parties arguing into a question, and the holding below.'),
    'event': ('16 Dec 1992', 'Bhopal',
              'President rule is imposed and the Assembly is suspended',
              'the state government was held responsible for the demolition at Ayodhya',
              'an election in November 1993, and a judgment in March 1994',
              'crimson', 'A dated fact, as an image',
              'A date, a place, and three labelled rows for what happened, why and what followed.'),
    'stat': ([('34', 'judges', 'the sanctioned strength since 2019', 'indigo'),
              ('53', 'posts', 'sanctioned in the state High Court', 'amber'),
              ('33', 'sitting', 'in September 2026, twenty short', 'crimson')],
             'The judiciary by the numbers',
             'Three numbers, each with the sentence it proves, on one axis.',
             '', 'read across: the gap is the story'),
    'stack': ([('15(4)', 'backward classes, SC/ST', 'green'),
               ('15(5)', 'SEBCs in aided institutions', 'amber'),
               ('15(6)', 'EWS, 103rd Amendment', 'indigo')],
              'Article 15: the enabling clauses',
              'Three layers stack and widen downward, each clause adding one more '
              'group that the State may treat favourably.'),
}


def main(argv):
    out = argv[1] if len(argv) > 1 else '.'
    os.makedirs(out, exist_ok=True)
    for kind, args in DEMO.items():
        svg, h = render(kind, *args)
        p = os.path.join(out, f'{kind}.svg')
        open(p, 'w', encoding='utf-8').write(svg)
        print(f'{p}  height {h:.0f}')
    print('\nopen the .svg files; rasterise with resvg-py to inspect')


# the entry point sits at the foot of the file, after every layout is registered
def _cli():
    main(sys.argv)


# ---------------------------------------------------------------- a cascade
def cascade(stages, title='', aria='', note=''):
    """A cause-and-consequence chain, left to right.

    stages = [(date, heading, what happened, tone)] with three to five stages.
    Each stage is a card, and every arrow between two cards carries the reason
    the next stage followed, so the reader can see the mechanism rather than a
    row of dates.
    """
    n = len(stages)
    pad, top = 26.0, 96.0
    gap = 18.0
    cw = (W - 2 * pad - gap * (n - 1)) / n
    # The card grows to fit its text instead of clipping it. A stage that needs
    # more than ten lines is not a stage, it is a paragraph, and the writer has
    # to split the event rather than shrink the type. The ceiling is a share of
    # the canvas rather than a count of lines, because a canvas drawn at native
    # 739 carries the same sentence in a third more lines than the same sentence
    # did at 980, and the sentence is not the thing that should give way.
    wrapped = []
    # The ceiling is a share of the page, not a count of lines: the same block of
    # text takes more lines when the type is larger, and the type is larger on a
    # wider canvas because the floor is computed from the canvas.
    ceiling = int(round(10 * floor_for(W) / FLOOR))
    for date, head, what, _tone in stages:
        lines = wrap(what, 11.2, cw - 24)
        if len(lines) > ceiling:
            raise ValueError(f'cascade stage {date!r} needs {len(lines)} lines; '
                             'shorten it or split the event')
        wrapped.append((wrap(head, 12.6, cw - 24), lines))
    ch = 96 + max(len(l) for _h, l in wrapped) * 15.5 + 12
    body = []
    for i, (date, head, what, tone) in enumerate(stages):
        tone = tone or ('amber' if i == 0 else 'indigo')
        x = pad + i * (cw + gap)
        body.append(rect(x, top, cw, ch, TINT[tone], C[tone], 8, sw=1.3))
        body.append(text(x + 12, top + 24, date, 12.4, C[tone], True))
        hlines, wlines = wrapped[i]
        for j, ln in enumerate(hlines):
            body.append(text(x + 12, top + 46 + j * 16, ln, 12.6, INK, True))
        for j, ln in enumerate(wlines):
            body.append(text(x + 12, top + 96 + j * 15.5, ln, 11.2, MUTE))
        if i < n - 1:
            ax = x + cw + 3
            body.append(line(ax, top + ch / 2, ax + gap - 6, top + ch / 2,
                             C['crimson'], 1.8, arrow=True))
    svg = frame(top + ch + 62, '\n'.join(body), title, aria, note=note)
    # A plate carries prose inside the drawing by design; mark it so the figure
    # contract can hold it to a plate ceiling instead of the figure ceiling.
    return svg, top + ch + 62


# ---------------------------------------------------------------- a house of seats
def _chiprow(x, y, total_w, items, h=62.0, gap=10.0):
    """A row of count chips: the number large, its label beneath, the tone on the left."""
    k = len(items)
    cw_ = (total_w - gap * (k - 1)) / k
    out = []
    for i, (lab, cnt, tone) in enumerate(items):
        cx = x + i * (cw_ + gap)
        out.append(rect(cx, y, cw_, h, TINT[tone], RULE, 6, sw=1.0))
        out.append(f'<rect x="{cx:.1f}" y="{y:.1f}" width="4" height="{h:.1f}" fill="{C[tone]}"/>')
        out.append(text(cx + 14, y + 30, str(cnt), 21, C[tone], True, family=SERIF))
        out.append(text(cx + 14, y + 50, lab, 11.0, MUTE))
    return '\n'.join(out)


def seats(groups, title, aria, note='', cols=40, cell=12, gap=9, footer='',
          arrow=True, subtitle='', chips=(), strip=(), strip_head='', strip_mark='',
          panel=None, lens=None, ledger=(), attrs='', center=False):
    """A legislature drawn seat by seat, coloured by category.

    groups = [(label, count, tone)] in seating order, or (label, count, tone,
    'hollow') for a block allotted and never filled. The reader can count the
    blocks, which is the point: a table of 145 numbers tells you nothing about
    who could outvote whom, and a grid tells you at a glance.

    The optional parts (subtitle, chips, strip, panel, lens, ledger) exist for
    the chapter 02 plate, which has to carry the plan, the election and the
    first sitting in one drawing. With none of them passed, the drawing is the
    plain grid it always was, to the coordinate.
    """
    n = sum(g[1] for g in groups)
    rows = max(1, math.ceil(n / cols))
    cw = cell + gap
    body, idx = [], 0
    if not (subtitle or chips or strip or panel or lens or ledger or center):
        return _seats_plain(groups, title, aria, note, cols, cell, gap, footer, arrow)
    grid_w = cols * cw - gap
    left = (W - grid_w) / 2.0 if center else 54.0
    top = 96.0
    y = top
    if subtitle:
        p, k = para(28, 64, subtitle, 12.5, W - 56, MUTE)
        body.append(p)
        y = 64 + (k - 1) * 16.9 + 30
    if chips:
        body.append(_chiprow(28, y, W - 56, chips))
        y += 62 + 28
    top = y
    for g in groups:
        label, count, tone = g[0], g[1], g[2]
        hollow = len(g) > 3 and g[3] == 'hollow'
        for _ in range(count):
            r, c = divmod(idx, cols)
            x, yy = left + c * cw, top + r * cw
            if hollow:
                body.append(f'<rect x="{x:.1f}" y="{yy:.1f}" width="{cell}" height="{cell}" '
                            f'rx="2.5" fill="none" stroke="{C[tone]}" stroke-width="1.4"/>')
            else:
                body.append(f'<rect x="{x:.1f}" y="{yy:.1f}" width="{cell}" height="{cell}" '
                            f'rx="2.5" fill="{C[tone]}" stroke="{PAPER}" stroke-width="0.7"/>')
            idx += 1
    grid_h = rows * cw - gap
    y = top + grid_h + 12
    right = left + grid_w
    body.append(line(left, y, right, y, MUTE, 1.4, arrow=True) if arrow
                else line(left, y, right, y, MUTE, 1.2))
    body.append(text(right, y + 16, f'{n} seats, in seating order', 11, MUTE, anchor='end'))
    y += 16

    if lens:
        lab, tone = lens
        lx = left + 12
        body.append(f'<polygon points="{lx:.1f},{y + 16:.1f} {lx + 12:.1f},{y + 16:.1f} '
                    f'{lx + 6:.1f},{y + 4:.1f}" fill="{C[tone]}"/>')
        body.append(text(lx + 22, y + 15, lab, 11.2, INK))
        y += 26

    y += 12
    per_col = math.ceil(len(groups) / 2)
    for i, g in enumerate(groups):
        label, count, tone = g[0], g[1], g[2]
        hollow = len(g) > 3 and g[3] == 'hollow'
        col, row = divmod(i, per_col)
        x = 28 + col * 462
        yy = y + row * 22
        if hollow:
            body.append(f'<rect x="{x:.1f}" y="{yy - 10:.1f}" width="13" height="13" rx="2.5" '
                        f'fill="none" stroke="{C[tone]}" stroke-width="1.4"/>')
        else:
            body.append(f'<rect x="{x:.1f}" y="{yy - 10:.1f}" width="13" height="13" rx="2.5" '
                        f'fill="{C[tone]}"/>')
        body.append(text(x + 20, yy + 1, f'{label}', 11.4, INK))
        body.append(text(x + 20 + tw(label, 11.4) + 8, yy + 1, str(count), 11.4, C[tone], True))
    y += per_col * 22 + 4

    if panel:
        head, ptext, tone = panel
        plines = wrap(ptext, 12.4, W - 100)
        bh = 42 + len(plines) * 18
        body.append(rect(28, y + 8, W - 56, bh, TINT[tone], RULE, 7, sw=1.0))
        body.append(f'<rect x="28" y="{y + 8:.1f}" width="4" height="{bh:.0f}" fill="{C[tone]}"/>')
        body.append(text(46, y + 30, head, 11.5, C[tone], True))
        for i, ln in enumerate(plines):
            body.append(text(46, y + 50 + i * 18, ln, 12.4, INK))
        y += bh + 8 + 18

    if strip:
        body.append(text(28, y + 12, strip_head, 11.5, C['gold'], True))
        if strip_mark:
            body.append(text(W - 28, y + 12, strip_mark, 11.2, MUTE, anchor='end'))
        yy = y + 34
        per = math.ceil(len(strip) / 2)
        for i, (lab, cnt, pct, tone) in enumerate(strip):
            col, row = divmod(i, per)
            x = 28 + col * 462
            ry = yy + row * 22
            body.append(f'<rect x="{x:.1f}" y="{ry - 11:.1f}" width="3" height="13" fill="{C[tone]}"/>')
            body.append(text(x + 12, ry, lab, 11.4, INK))
            body.append(text(x + 320, ry, str(cnt), 11.4, INK, True, anchor='end'))
            body.append(text(x + 420, ry, pct, 11.4, MUTE, anchor='end'))
        y = yy + per * 22 + 4

    if footer:
        y += 10
        pp, flines = para(28, y + 10, footer, 11.6, W - 56, INK)
        body.append(pp)
        y += 10 + 15.6 * flines

    if ledger:
        y += 12
    for lab, txt in ledger:
        tlines = wrap(txt, 11.6, W - 56 - 152)
        body.append(text(28, y + 11, lab, 11.2, C['gold'], True))
        for i, ln in enumerate(tlines):
            body.append(text(180, y + 11 + i * 15.6, ln, 11.6, INK))
        y += 11 + 15.6 * (len(tlines) - 1) + 12

    svg = frame(y + 18, '\n'.join(body), title, aria, note=note, plate=True, attrs=attrs)
    return svg, y + 18


def _seats_plain(groups, title, aria, note, cols, cell, gap, footer, arrow):
    """The original grid, kept to the coordinate for every figure that came first."""
    n = sum(g[1] for g in groups)
    rows = max(1, math.ceil(n / cols))
    left, top = 54.0, 96.0
    cw = cell + gap
    body, idx = [], 0
    for label, count, tone in groups:
        for _ in range(count):
            r, c = divmod(idx, cols)
            x, y = left + c * cw, top + r * cw
            body.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" '
                        f'rx="2.5" fill="{C[tone]}" stroke="{PAPER}" stroke-width="0.7"/>')
            idx += 1
    grid_h = rows * cw
    y_axis = top + grid_h + 16
    body.append(line(left, y_axis, left + cols * cw - 10, y_axis, MUTE, 1.4, arrow=arrow))
    body.append(text(left + cols * cw - 12, y_axis + 16, f'{n} seats, in seating order',
                     11, MUTE, anchor='end'))
    y = y_axis + 34
    per_col = math.ceil(len(groups) / 2)
    for i, (label, count, tone) in enumerate(groups):
        col, row = divmod(i, per_col)
        x = left + col * 460
        yy = y + row * 22
        body.append(f'<rect x="{x:.1f}" y="{yy - 9:.1f}" width="12" height="12" rx="2.5" '
                    f'fill="{C[tone]}"/>')
        body.append(text(x + 20, yy + 1, f'{label}', 11.4, INK))
        body.append(text(x + 20 + tw(label, 11.4) + 8, yy + 1, str(count), 11.4, C[tone], True))
    y += per_col * 22 + 8
    if footer:
        pp, lines = para(left, y, footer, 11.6, W - 110, INK)
        body.append(pp)
        y += 18 * lines
    svg = frame(y + 18, '\n'.join(body), title, aria, note=note, layout='seats')
    return svg, y + 18


# ---------------------------------------------------------------- asked vs granted
def demand(rows, title, aria, note='', left_head='WHAT WAS ASKED', right_head='WHAT THE ACT GAVE',
           footer='read down: each row is one demand and one answer'):
    """One row per demand: who asked, what they asked, what the statute did.

    This is the shape of every colonial Act, and of half the Constitution's
    amendments: a group asks for something, and the enacted text answers it
    fully, partly or not at all. The verdict chip is the row's whole point.
    """
    lx, lw = 46.0, 372.0
    ax = lx + lw + 14
    rx, rw = ax + 30, 320.0
    cx = rx + rw + 12
    cw = W - cx - 42
    top = 96.0
    body = [text(lx, top - 16, left_head, 11, MUTE, True),
            text(rx, top - 16, right_head, 11, MUTE, True),
            text(cx, top - 16, 'VERDICT', 11, MUTE, True)]
    y = top
    for who, asked, gave, verdict, tone in rows:
        pa, la = para(lx + 6, y + 30, asked, 11.3, lw - 22, INK)
        pg, lg = para(rx + 6, y + 16, gave, 11.3, rw - 22, MUTE)
        n = max(la + 1, lg)
        bh = 14 + n * 15.4 + 8
        body.append(rect(lx - 6, y - 6, lw, bh, TINT['gold'], RULE, 6, sw=1.0))
        body.append(rect(rx - 6, y - 6, rw, bh, TINT['indigo'], RULE, 6, sw=1.0))
        body.append(text(lx + 2, y + 12, who, 11.0, C[tone], True))
        body.append(pa)
        body.append(pg)
        body.append(line(ax + 2, y + bh / 2 - 6, rx - 12, y + bh / 2 - 6, C['crimson'], 1.6,
                         arrow=True))
        vlines = wrap(verdict, 11.2, cw - 18)
        ch = 16 + len(vlines) * 14
        cy = y + max(0, (bh - ch) / 2)
        body.append(rect(cx - 4, cy, cw, ch, TINT[tone], C[tone], 5, sw=1.1))
        for j, ln in enumerate(vlines):
            body.append(text(cx + 7, cy + 15 + j * 14, ln, 11.2, C[tone], True))
        y += bh + 18
    body.append(line(lx - 6, y + 2, lx + 150, y + 2, MUTE, 1.3, arrow=True))
    body.append(text(lx + 160, y + 6, footer, 11, MUTE))
    svg = frame(y + 46, '\n'.join(body), title, aria, note=note)
    return svg, y + 46


LAYOUTS.update({'seats': seats, 'demand': demand, 'bench': bench,
                'event': event, 'stat': stat})


if __name__ == '__main__':
    _cli()


# ---------------------------------------------------------------- before and after
def switch(before, after, act, title='', aria='', note=''):
    """One statute, and the world on either side of it.

    before, after = (heading, [line, ...]) and act = (name, tone). The panels
    stack, because a side by side split leaves each half too narrow to hold the
    five or six facts that make the change worth seeing. The act sits between
    them as the hinge, so the reader meets the date at the moment of change.
    """
    pad, lw = 40.0, W - 92
    tone_b, tone_a = 'gold', 'green'
    wrapped = [wrap(s, 11.5, lw - 62) for s in before[1]]
    wrapped_a = [wrap(s, 11.5, lw - 62) for s in after[1]]
    hb = 34 + sum(len(w) for w in wrapped) * 15.6 + 14 * len(wrapped) + 10
    ha = 34 + sum(len(w) for w in wrapped_a) * 15.6 + 14 * len(wrapped_a) + 10
    y0 = 84.0
    hinge = 58.0
    h = y0 + hb + hinge + ha + 30
    body = []
    for (head, _items), hh, yy, tone in ((before, hb, y0, tone_b),
                                         (after, ha, y0 + hb + hinge, tone_a)):
        lines = wrapped if tone == tone_b else wrapped_a
        body.append(rect(pad, yy, lw, hh, TINT[tone], C[tone], 8, sw=1.3))
        body.append(text(pad + 18, yy + 22, head, 11.4, C[tone], True))
        ly = yy + 40
        for wl in lines:
            body.append(f'<rect x="{pad + 20:.1f}" y="{ly - 8:.1f}" width="6" height="6" '
                        f'fill="{C[tone]}"/>')
            for j, ln in enumerate(wl):
                body.append(text(pad + 36, ly + j * 15.6, ln, 11.5, INK))
            ly += len(wl) * 15.6 + 14
    # the hinge: the statute, and the arrow that carries the reader through it
    hy = y0 + hb + 8
    body.append(line(W / 2, hy, W / 2, hy + hinge - 16, C[act[1]], 2.0, arrow=True))
    body.append(text(W / 2 + 14, hy + 24, act[0], 13.0, C[act[1]], True))
    svg = frame(h, '\n'.join(body), title, aria, note=note)
    return svg, h


# ---------------------------------------------------------------- the defect chain
def chain(rows, title='', aria='', note=''):
    """What each instrument built, the defect it built in, and the crisis the defect caused.

    rows = [(act, built, defect, crisis)] rendered as a spine: the act on the
    left, what it settled in the middle, the hole it left, and the trouble the
    hole produced, with a downward arrow to the next act because the next act
    is always an answer to that trouble.
    """
    pad = 40.0
    c1, c2, c3 = 196.0, 316.0, 288.0
    x1 = pad + c1 + 16
    x2 = x1 + c2 + 16
    top = 104.0
    body = [text(pad, top - 18, 'THE INSTRUMENT', 11, MUTE, True),
            text(x1, top - 18, 'WHAT IT SETTLED', 11, MUTE, True),
            text(x2, top - 18, 'THE HOLE IT LEFT, AND THE TROUBLE IT CAUSED', 11, MUTE, True)]
    y = top
    for i, (act, built, defect, crisis) in enumerate(rows):
        lb = wrap(built, 11.4, c1 - 20)
        lact = wrap(act, 11.8, c1 - 20, bold=True)
        ld = wrap(defect, 11.4, c2 - 24)
        lc = wrap(crisis, 11.4, c3 - 24)
        rh = 18 + max(len(lb) + len(lact) * 0.96, len(ld), len(lc)) * 15.6 + 16
        body.append(rect(pad, y, c1, rh, TINT['indigo'], C['indigo'], 6, sw=1.2))
        for j, ln in enumerate(lact):
            body.append(text(pad + 12, y + 22 + j * 15.0, ln, 11.8, C['indigo'], True))
        for j, ln in enumerate(lb):
            body.append(text(pad + 12, y + 24 + len(lact) * 15.0 + j * 15.6, ln, 11.4, INK))
        body.append(rect(x1, y, c2, rh, TINT['green'], C['green'], 6, sw=1.1))
        for j, ln in enumerate(ld):
            body.append(text(x1 + 12, y + 24 + j * 15.6, ln, 11.4, INK))
        body.append(rect(x2, y, c3, rh, TINT['crimson'], C['crimson'], 6, sw=1.1))
        for j, ln in enumerate(lc):
            body.append(text(x2 + 12, y + 24 + j * 15.6, ln, 11.4, INK))
        body.append(line(pad + c1 + 3, y + rh / 2, x1 - 4, y + rh / 2, MUTE, 1.4, arrow=True))
        body.append(line(x1 + c2 + 3, y + rh / 2, x2 - 4, y + rh / 2, MUTE, 1.4, arrow=True))
        y += rh
        if i < len(rows) - 1:
            body.append(line(pad + c1 / 2, y + 3, pad + c1 / 2, y + 21, C['crimson'], 1.8,
                             arrow=True))
            y += 28
    svg = frame(y + 46, '\n'.join(body), title, aria, note=note)
    return svg, y + 46


# the chain is a plate by construction: three columns of prose per row


# ---------------------------------------------------------------- the room
def room(head, seats, result, title='', aria='', note=''):
    """Who was in the room, what each of them wanted, and what came out of it.

    head   the place, the date and the question, one sentence
    seats  [(who, what they wanted, what they would not give, tone)]
    result (heading, [line, ...], tone) what the room produced
    """
    pad = 40.0
    who_w, want_w = 250.0, 400.0
    xa = pad + 4
    xb = xa + who_w + 12
    xc = xb + want_w + 12
    got_w = W - pad - 40 - xc
    lines = wrap(head, 11.8, W - 120)
    top = 78.0
    qh = 22 + len(lines) * 17
    body = [rect(pad, top, W - 92, qh, TINT['gold'], C['gold'], 7, sw=1.2),
            text(pad + 14, top + 17, 'THE ROOM', 11, C['gold'], True)]
    for j, ln in enumerate(lines):
        body.append(text(pad + 14, top + 34 + j * 17, ln, 11.8, INK))
    y = top + qh + 26
    body.append(text(xa, y - 8, 'WHO SAT THERE', 11, MUTE, True))
    body.append(text(xb, y - 8, 'WHAT EACH WANTED', 11, MUTE, True))
    body.append(text(xc, y - 8, 'WHAT EACH WOULD NOT GIVE', 11, MUTE, True))
    for who, want, refuses, tone in seats:
        lw_ = wrap(want, 11.3, want_w - 22)
        lr = wrap(refuses, 11.3, got_w - 22)
        lw_who = wrap(who, 11.6, who_w - 20)
        rh = 20 + max(len(lw_), len(lr), len(lw_who)) * 15.4 + 10
        body.append(rect(xa, y, who_w, rh, TINT[tone], C[tone], 6, sw=1.2))
        for j, ln in enumerate(lw_who):
            body.append(text(xa + 10, y + 22 + j * 15.4, ln, 11.6, C[tone], True))
        body.append(rect(xb, y, want_w, rh, 'white', RULE, 6, sw=1.0))
        for j, ln in enumerate(lw_):
            body.append(text(xb + 11, y + 22 + j * 15.4, ln, 11.3, INK))
        body.append(rect(xc, y, got_w, rh, TINT['slate'], RULE, 6, sw=1.0))
        for j, ln in enumerate(lr):
            body.append(text(xc + 11, y + 22 + j * 15.4, ln, 11.3, MUTE))
        body.append(line(xa + who_w + 2, y + rh / 2, xb - 4, y + rh / 2, MUTE, 1.3, arrow=True))
        body.append(line(xb + want_w + 2, y + rh / 2, xc - 4, y + rh / 2, MUTE, 1.3, arrow=True))
        y += rh + 10
    body.append(line(W / 2, y + 4, W / 2, y + 26, C['green'], 1.8, arrow=True))
    y += 34
    lres = [wrap(s, 11.4, W - 150) for s in result[1]]
    rh = 34 + sum(len(w) for w in lres) * 15.6 + 14 * len(lres)
    body.append(rect(pad, y, W - 92, rh, TINT[result[2]], C[result[2]], 8, sw=1.3))
    body.append(text(pad + 14, y + 21, result[0], 11, C[result[2]], True))
    ly = y + 40
    for wl in lres:
        for j, ln in enumerate(wl):
            body.append(text(pad + 14, ly + j * 15.6, ln, 11.4, INK))
        ly += len(wl) * 15.6 + 14
    svg = frame(y + rh + 44, '\n'.join(body), title, aria, note=note)
    return svg, y + rh + 44


LAYOUTS.update({'switch': switch, 'chain': chain, 'room': room})


# ---------------------------------------------------------------- a scene
# Poster style: solid silhouettes in one tone, no faces, no shading. A scene is
# read at a glance and then read again in the caption, so the drawing states
# place, cast and action, and the three cells underneath state the facts.
ROLES = ('leader', 'soldier', 'woman', 'clerk', 'monk', 'seated')


def _sil(role, x, base, h, tone):
    """One silhouette. Height is the whole person, head included."""
    c = C[tone]
    r = h * 0.10
    hy = base - h + r
    o = [f'<circle cx="{x:.1f}" cy="{hy:.1f}" r="{r:.1f}" fill="{PAPER}" stroke="{c}" stroke-width="1.6"/>']
    if role == 'soldier':
        o.append(f'<path d="M{x - h*0.13:.1f} {base:.1f} L{x - h*0.13:.1f} {base - h*0.62:.1f} '
                 f'Q{x:.1f} {base - h*0.78:.1f} {x + h*0.13:.1f} {base - h*0.62:.1f} '
                 f'L{x + h*0.13:.1f} {base:.1f} Z" fill="{c}"/>')
        o.append(f'<rect x="{x - r*1.25:.1f}" y="{hy - r*1.55:.1f}" width="{r*2.5:.1f}" '
                 f'height="{r*0.8:.1f}" rx="{r*0.2:.1f}" fill="{c}"/>')
        o.append(f'<line x1="{x + h*0.09:.1f}" y1="{base - h*0.02:.1f}" x2="{x + h*0.16:.1f}" '
                 f'y2="{base - h*0.86:.1f}" stroke="{c}" stroke-width="2.4"/>')
    elif role == 'woman':
        o.append(f'<path d="M{x - h*0.10:.1f} {base - h*0.70:.1f} Q{x:.1f} {base - h*0.80:.1f} '
                 f'{x + h*0.10:.1f} {base - h*0.70:.1f} L{x + h*0.20:.1f} {base:.1f} '
                 f'L{x - h*0.20:.1f} {base:.1f} Z" fill="{c}"/>')
    elif role == 'clerk':
        o.append(f'<path d="M{x - h*0.11:.1f} {base - h*0.72:.1f} Q{x:.1f} {base - h*0.80:.1f} '
                 f'{x + h*0.11:.1f} {base - h*0.72:.1f} L{x + h*0.14:.1f} {base - h*0.02:.1f} '
                 f'L{x - h*0.14:.1f} {base - h*0.02:.1f} Z" fill="{c}"/>')
        o.append(f'<rect x="{x + h*0.05:.1f}" y="{base - h*0.44:.1f}" width="{h*0.13:.1f}" '
                 f'height="{h*0.09:.1f}" fill="{PAPER}" stroke="{c}" stroke-width="1"/>')
    elif role == 'monk':
        o.append(f'<path d="M{x - h*0.12:.1f} {base:.1f} L{x - h*0.09:.1f} {base - h*0.68:.1f} '
                 f'Q{x:.1f} {base - h*0.82:.1f} {x + h*0.09:.1f} {base - h*0.68:.1f} '
                 f'L{x + h*0.14:.1f} {base:.1f} Z" fill="{c}"/>')
    elif role == 'seated':
        o.append(f'<path d="M{x - h*0.13:.1f} {base:.1f} L{x - h*0.12:.1f} {base - h*0.50:.1f} '
                 f'Q{x:.1f} {base - h*0.68:.1f} {x + h*0.12:.1f} {base - h*0.50:.1f} '
                 f'L{x + h*0.13:.1f} {base:.1f} Z" fill="{c}"/>')
    else:  # leader
        o.append(f'<path d="M{x - h*0.12:.1f} {base - h*0.72:.1f} Q{x:.1f} {base - h*0.82:.1f} '
                 f'{x + h*0.12:.1f} {base - h*0.72:.1f} L{x + h*0.17:.1f} {base:.1f} '
                 f'L{x - h*0.17:.1f} {base:.1f} Z" fill="{c}"/>')
        o.append(f'<circle cx="{x:.1f}" cy="{base - h*0.30:.1f}" r="{r*0.28:.1f}" fill="{PAPER}" opacity="0.5"/>')
    return o


def _crowd(x, base, h, tone):
    r = h * 0.16
    return [f'<circle cx="{x:.1f}" cy="{base - h + r:.1f}" r="{r:.1f}" fill="{C[tone]}" opacity="0.55"/>',
            f'<path d="M{x - h*0.22:.1f} {base:.1f} Q{x:.1f} {base - h*0.72:.1f} '
            f'{x + h*0.22:.1f} {base:.1f} Z" fill="{C[tone]}" opacity="0.55"/>']


def _prop(kind, x, base, tone):
    c, ink = C[tone], C['slate']
    if kind == 'elephant':
        return [f'<ellipse cx="{x:.1f}" cy="{base - 52:.1f}" rx="62" ry="38" fill="{TINT["slate"]}" stroke="{ink}" stroke-width="2"/>',
                f'<circle cx="{x - 58:.1f}" cy="{base - 66:.1f}" r="26" fill="{TINT["slate"]}" stroke="{ink}" stroke-width="2"/>',
                f'<path d="M{x - 80:.1f} {base - 58:.1f} q-14 34 2 56 q8 -2 6 -18 q-4 -20 6 -32" fill="none" stroke="{ink}" stroke-width="3"/>',
                f'<path d="M{x - 70:.1f} {base - 30:.1f} l22 6" stroke="{PAPER}" stroke-width="4"/>',
                f'<rect x="{x - 26:.1f}" y="{base - 104:.1f}" width="56" height="26" rx="3" fill="{TINT["gold"]}" stroke="{C["gold"]}" stroke-width="2"/>',
                f'<line x1="{x - 34:.1f}" y1="{base - 16:.1f}" x2="{x - 34:.1f}" y2="{base:.1f}" stroke="{ink}" stroke-width="6"/>',
                f'<line x1="{x + 26:.1f}" y1="{base - 16:.1f}" x2="{x + 26:.1f}" y2="{base:.1f}" stroke="{ink}" stroke-width="6"/>']
    if kind == 'horse':
        return [f'<path d="M{x - 44:.1f} {base - 40:.1f} q10 -34 40 -38 l26 -16 l10 10 l-16 14 q14 10 12 30 '
                f'l-4 40 l-8 0 l-2 -30 q-24 10 -46 4 l-2 26 l-8 0 Z" fill="{TINT["slate"]}" stroke="{ink}" stroke-width="2"/>']
    if kind == 'cannon':
        return [f'<path d="M{x - 34:.1f} {base:.1f} L{x - 22:.1f} {base - 26:.1f} L{x + 26:.1f} {base - 26:.1f} '
                f'L{x + 36:.1f} {base:.1f} Z" fill="{TINT["amber"]}" stroke="{ink}" stroke-width="2"/>',
                f'<line x1="{x - 6:.1f}" y1="{base - 30:.1f}" x2="{x + 56:.1f}" y2="{base - 52:.1f}" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>',
                f'<circle cx="{x - 14:.1f}" cy="{base - 12:.1f}" r="11" fill="{PAPER}" stroke="{ink}" stroke-width="2"/>',
                f'<circle cx="{x + 22:.1f}" cy="{base - 12:.1f}" r="11" fill="{PAPER}" stroke="{ink}" stroke-width="2"/>']
    if kind == 'tent':
        return [f'<path d="M{x - 58:.1f} {base:.1f} L{x:.1f} {base - 78:.1f} L{x + 58:.1f} {base:.1f} Z" fill="{PAPER}" stroke="{ink}" stroke-width="2"/>',
                f'<line x1="{x:.1f}" y1="{base - 78:.1f}" x2="{x:.1f}" y2="{base:.1f}" stroke="{ink}" stroke-width="1.2"/>']
    if kind == 'table':
        return [f'<rect x="{x - 72:.1f}" y="{base - 40:.1f}" width="144" height="8" fill="{PAPER}" stroke="{ink}" stroke-width="2"/>',
                f'<line x1="{x - 58:.1f}" y1="{base - 32:.1f}" x2="{x - 58:.1f}" y2="{base:.1f}" stroke="{ink}" stroke-width="2"/>',
                f'<line x1="{x + 58:.1f}" y1="{base - 32:.1f}" x2="{x + 58:.1f}" y2="{base:.1f}" stroke="{ink}" stroke-width="2"/>']
    if kind == 'dais':
        return [f'<rect x="{x - 96:.1f}" y="{base - 26:.1f}" width="192" height="26" fill="{TINT["gold"]}" stroke="{C["gold"]}" stroke-width="2"/>']
    if kind == 'arch':
        return [f'<path d="M{x - 70:.1f} {base:.1f} L{x - 70:.1f} {base - 96:.1f} Q{x:.1f} {base - 150:.1f} '
                f'{x + 70:.1f} {base - 96:.1f} L{x + 70:.1f} {base:.1f}" fill="none" stroke="{ink}" stroke-width="2.4"/>']
    if kind == 'notice':
        return [f'<rect x="{x - 26:.1f}" y="{base - 104:.1f}" width="52" height="40" fill="{PAPER}" stroke="{ink}" stroke-width="2"/>',
                f'<line x1="{x - 18:.1f}" y1="{base - 92:.1f}" x2="{x + 18:.1f}" y2="{base - 92:.1f}" stroke="{ink}" stroke-width="1.6"/>',
                f'<line x1="{x - 18:.1f}" y1="{base - 84:.1f}" x2="{x + 6:.1f}" y2="{base - 84:.1f}" stroke="{ink}" stroke-width="1.6"/>']
    if kind == 'train':
        return [f'<rect x="{x - 110:.1f}" y="{base - 86:.1f}" width="200" height="60" rx="6" fill="{TINT["indigo"]}" stroke="{ink}" stroke-width="2"/>',
                f'<rect x="{x - 146:.1f}" y="{base - 66:.1f}" width="38" height="40" fill="{ink}" opacity="0.65"/>',
                f'<circle cx="{x - 70:.1f}" cy="{base - 16:.1f}" r="10" fill="{PAPER}" stroke="{ink}" stroke-width="2"/>',
                f'<circle cx="{x + 60:.1f}" cy="{base - 16:.1f}" r="10" fill="{PAPER}" stroke="{ink}" stroke-width="2"/>']
    if kind == 'bars':
        return [f'<line x1="{x - 48 + i * 24:.1f}" y1="{base:.1f}" x2="{x - 48 + i * 24:.1f}" y2="{base - 96:.1f}" '
                f'stroke="{ink}" stroke-width="3"/>' for i in range(5)]
    if kind == 'flag':
        return [f'<line x1="{x:.1f}" y1="{base:.1f}" x2="{x:.1f}" y2="{base - 130:.1f}" stroke="{ink}" stroke-width="3"/>',
                f'<path d="M{x:.1f} {base - 130:.1f} l52 16 l-52 16 Z" fill="{c}" opacity="0.9"/>']
    return []


def _ground(setting, x0, x1, top, base, tone):
    c, tint = C[tone], TINT[tone]
    o = [f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{base - top}" fill="{PAPER}"/>',
         f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="26" fill="{tint}"/>']
    if setting in ('parliament', 'assembly', 'press'):
        for i in range(7):
            cx = x0 + 60 + i * (x1 - x0 - 120) / 6
            o.append(f'<rect x="{cx - 16:.1f}" y="{top + 26:.1f}" width="32" height="{base - top - 120:.1f}" '
                     f'fill="{tint}" stroke="{RULE}" stroke-width="1"/>')
        o.append(f'<line x1="{x0 + 40}" y1="{base - 44}" x2="{x1 - 40}" y2="{base - 44}" stroke="{c}" stroke-width="1.4"/>')
    elif setting == 'court':
        o.append(f'<rect x="{x0 + 90}" y="{top + 30}" width="{x1 - x0 - 180}" height="{base - top - 130}" '
                 f'fill="{tint}" stroke="{RULE}" stroke-width="1.4"/>')
        o.append(f'<rect x="{(x0 + x1) / 2 - 180:.1f}" y="{top + 40:.1f}" width="360" height="56" '
                 f'fill="{PAPER}" stroke="{c}" stroke-width="1.6"/>')
    elif setting == 'durbar':
        for i in range(5):
            cx = x0 + 110 + i * (x1 - x0 - 220) / 4
            o.append(f'<rect x="{cx - 12:.1f}" y="{top + 30:.1f}" width="24" height="{base - top - 130:.1f}" '
                     f'fill="{tint}" stroke="{RULE}" stroke-width="1"/>')
        o.append(f'<path d="M{x0 + 70} {top + 34} Q{(x0 + x1) / 2} {top - 2} {x1 - 70} {top + 34}" '
                 f'fill="{tint}" stroke="{c}" stroke-width="1.6"/>')
    elif setting in ('field', 'maidan', 'river'):
        o.append(f'<path d="M{x0} {base - 60} Q{(x0 + x1) * 0.3} {base - 96} {(x0 + x1) / 2} {base - 66} '
                 f'T{x1} {base - 80} L{x1} {base} L{x0} {base} Z" fill="{tint}" stroke="none"/>')
        if setting == 'maidan':
            o.append(f'<rect x="{x0 + 50}" y="{top + 60}" width="{x1 - x0 - 100}" height="{base - top - 120}" '
                     f'fill="none" stroke="{c}" stroke-width="2.4"/>')
        if setting == 'river':
            o.append(f'<rect x="{x0}" y="{base - 96}" width="{x1 - x0}" height="26" fill="{tint}" stroke="none"/>')
    elif setting == 'street':
        for i in range(4):
            bx = x0 + 40 + i * (x1 - x0 - 80) / 4
            o.append(f'<rect x="{bx:.1f}" y="{top + 40}" width="{(x1 - x0 - 80) / 4 - 18:.1f}" '
                     f'height="{base - top - 120}" fill="{PAPER}" stroke="{RULE}" stroke-width="1.4"/>')
            o.append(f'<rect x="{bx + 14:.1f}" y="{top + 64}" width="{(x1 - x0 - 80) / 4 - 46:.1f}" '
                     f'height="{base - top - 180}" fill="{tint}" stroke="{c}" stroke-width="1"/>')
    elif setting == 'platform':
        o.append(f'<rect x="{x0}" y="{top + 20}" width="{x1 - x0}" height="{base - top - 150}" '
                 f'fill="{tint}" stroke="none"/>')
        o.append(f'<rect x="{x0}" y="{base - 50}" width="{x1 - x0}" height="14" fill="{PAPER}" stroke="{c}" stroke-width="1.6"/>')
    elif setting == 'prison':
        o.append(f'<rect x="{x0 + 60}" y="{top + 40}" width="{x1 - x0 - 120}" height="{base - top - 130}" '
                 f'fill="{tint}" stroke="{c}" stroke-width="2.4"/>')
    o.append(f'<line x1="{x0}" y1="{base:.1f}" x2="{x1}" y2="{base:.1f}" stroke="{c}" stroke-width="2.4"/>')
    return o


SETTINGS = ('parliament', 'assembly', 'court', 'durbar', 'field', 'street',
            'platform', 'prison', 'press', 'river', 'maidan')


def scene(setting, cast, facts, title='', aria='', note='', head='', tone='indigo',
          props=(), crowd=(), width=W):
    """One event, drawn as a poster plate.

    cast   [(role, x fraction, height, tone, name, post)] with a role from ROLES
    facts  (what happened, why, what followed)
    head   place and date, one line, above the drawing
    props  [(kind, x fraction)]
    crowd  [(x from, x to, count)] blocks of people in the middle distance
    """
    assert setting in SETTINGS, setting
    body = []
    lab_h = 46.0
    top = 78.0 if head else 58.0
    if head:
        body.append(rect(28, 58, width - 56, 28, TINT['gold'], C['gold'], 4, None, 0.9))
        body.append(text(42, 76, head, 11.4, INK))
    base = top + lab_h + 236.0
    body += _ground(setting, 28.0, width - 28.0, top + lab_h - 10, base, tone)
    for kind, frac in props:
        body += _prop(kind, 34 + frac * (width - 68), base, tone)
    for x0f, x1f, n in (crowd or ((0.0, 1.0, 20),)):
        span = (x1f - x0f) * (width - 88)
        for row, (hh, cnt) in enumerate(((34, n), (40, int(n * 0.75)), (46, int(n * 0.55)))):
            cnt = max(cnt, 3)
            for i in range(cnt):
                fx = 44 + x0f * (width - 88) + (i + (0.3 if row % 2 else 0.8)) * span / cnt
                body += _crowd(fx, base + 2, hh + (i % 3) * 4, tone)
    for role, frac, h, ftone, name, post in cast:
        x = 34 + frac * (width - 68)
        body += _sil(role, x, base, h, ftone)
        ly = top + 14 if (frac * 3) % 2 < 1 else top + 34
        wn = tw(name, 10.4, True)
        lx = min(max(x, wn / 2 + 36), width - 36 - wn / 2)
        body.append(line(x, base - h - 2, x, ly + 5, C[ftone], 0.8, '3 3'))
        body.append(text(lx, ly, name, 10.4, C[ftone], True, 'middle'))
        if post:
            body.append(text(lx, ly + 11.5, post, 9.2, MUTE, False, 'middle'))
    fy = base + 24
    cellw = (width - 56 - 24) / 3
    for i, (h_, txt) in enumerate(zip(('WHAT HAPPENED', 'WHY IT HAPPENED', 'WHAT FOLLOWED'), facts)):
        cx = 28 + i * (cellw + 12)
        lines = wrap(txt, 10.8, cellw - 22)
        hh = 30 + len(lines) * 14.4
        body.append(rect(cx, fy, cellw, hh, TINT['slate'] if i < 2 else TINT['green'], RULE, 4, None, 0.9))
        body.append(text(cx + 11, fy + 16, h_, 9.4,
                         C['gold'] if i == 0 else (C['amber'] if i == 1 else C['green']), True))
        for j, ln in enumerate(lines):
            body.append(text(cx + 11, fy + 32 + j * 14.4, ln, 10.8, INK))
    h_total = fy + 30 + 3 * 14.4 + 34
    return frame(h_total, '\n'.join(body), title, aria, note=note, plate=True), h_total


LAYOUTS.update({'scene': scene})


# ---------------------------------------------------------------- the canvas
def _extent(svg):
    """The widest x a drawing actually reaches, in its own units.

    A layout written against the column uses the column's width and needs no
    help. A drawing written by hand before the column existed carries absolute
    coordinates on an older grid, and when the canvas is narrowed under it the
    surplus is not re-flowed: it is clipped, and clipped text is a lost fact.
    This reads what the drawing reaches, so the canvas can be the canvas it needs
    instead of a canvas it overflows.
    """
    xs = []
    for m in re.finditer(r'<rect\b[^>]*\bx="([\d.]+)"[^>]*\bwidth="([\d.]+)"', svg):
        xs.append(float(m.group(1)) + float(m.group(2)))
    for m in re.finditer(r'<circle\b[^>]*\bcx="([\d.]+)"[^>]*\br="([\d.]+)"', svg):
        xs.append(float(m.group(1)) + float(m.group(2)))
    for m in re.finditer(r'<line\b[^>]*\bx1="([\d.]+)"[^>]*\bx2="([\d.]+)"', svg):
        xs.append(max(float(m.group(1)), float(m.group(2))))
    for m in re.finditer(r'<text\b([^>]*)>([^<]*)</text>', svg):
        attrs, body = m.group(1), m.group(2)
        x = re.search(r'\bx="([\d.]+)"', attrs)
        size = re.search(r'font-size="([\d.]+)"', attrs)
        if not x:
            continue
        px = float(x.group(1))
        size_v = float(size.group(1)) if size else 12.0
        width = len(body.strip()) * size_v * 0.565
        anchor = re.search(r'text-anchor="(\w+)"', attrs)
        anchor = anchor.group(1) if anchor else 'start'
        if anchor == 'end':
            xs.append(px)
        elif anchor == 'middle':
            xs.append(px + width / 2.0)
        else:
            xs.append(px + width)
    for m in re.finditer(r'<path\b[^>]*\bd="([^"]+)"', svg):
        nums = [float(v) for v in re.findall(r'-?\d+(?:\.\d+)?', m.group(1))]
        xs.extend(nums[0::2])
    return max(xs) if xs else 0.0


def frame_class(markup, base='fig'):
    """The figure class a drawing is shown in, from the width it declares.

    A drawing on a grid wider than the page column has two ways to be shown. It
    can be squeezed into the column, where its smallest label prints below the
    type floor and print clips its right edge, or it can be shown at its own
    width inside a frame that scrolls. `polity/assets/notes.css` is the frame
    (`figure.fig.page` scrolls, its `svg` has a minimum width, and print drops
    the minimum back to zero), so the only thing a page has to do is say which
    drawing is in it.

    The declared width is the signal and the viewBox is not: 980, 1029 and
    1038.8 are the emitters' own canvases, while the width a drawing declares in
    its style is what it is shown at. A drawing that declares nothing is shown
    at the column, which needs no frame.

    Idempotent by construction: a figure that already carries `page` keeps it.
    """
    head = re.search(r'<svg\b[^>]*>', markup)
    if not head:
        return base
    own = re.search(r'width:\s*([\d.]+)px', head.group(0))
    if not own or float(own.group(1)) <= WIDE:
        return base
    if 'page' in base.split():
        return base
    return base + ' page'


def fit_canvas(svg, floor=None):
    """Give the drawing the canvas it needs, never less than the page column.

    At the page column one unit is one rendered pixel, so a drawing that fits
    739 is drawn at native and needs nothing. A drawing that reaches past 739 was
    written on a wider grid: its canvas is widened to what it reaches, which
    keeps every word on the page and marks the drawing as not yet re-based, and
    `tools/plate-proof.py` prints it as one. Nothing is scaled, nothing is
    clipped, and no fact is dropped to make a plate fit.
    """
    floor = W if floor is None else floor
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
    if not m:
        return svg
    w, h = float(m.group(1)), float(m.group(2))
    reach = _extent(svg)
    if reach <= w + 2.0:
        return svg
    need = float(int(max(floor, reach + 4.0) + 0.999))
    svg = svg.replace('viewBox="0 0 %.0f %.0f"' % (w, h),
                      'viewBox="0 0 %.0f %.0f"' % (need, h), 1)
    svg = svg.replace('<rect x="0" y="0" width="%.0f" height="%.0f"' % (w, h),
                      '<rect x="0" y="0" width="%.0f" height="%.0f"' % (need, h), 1)
    return svg
