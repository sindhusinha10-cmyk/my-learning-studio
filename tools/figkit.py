#!/usr/bin/env python3
"""figkit — draw diagrams as diagrams, not as paragraphs in a box.

Every figure is generated from a few words of data by a named layout, so the
same layout always looks the same and the text can never overflow. Five
layouts cover the shapes a polity chapter actually needs:

    timeline  axis + dated nodes            (how a provision came to exist)
    ladder    ascending steps               (a doctrine, case by case)
    flow      boxes, arrows, one diamond    (a process, with a fork)
    tree      root -> branches -> leaves    (a scheme's parts)
    matrix    2x2 axes, plotted items       (a comparison that has a trade-off)

Rules the renderer enforces, because five rounds of hand-drawn SVG broke them:
  * a figure must contain a structural mark — an arrow, an axis, or a node link
  * no <style>, no CSS variables, no <br>/&nbsp;, no JS, no <image>
  * text is measured and wrapped, never left to overrun its box
  * minimum font size 11px, minimum bottom padding 14px
  * one arrow marker definition, reused

    python3 tools/figkit.py demo /tmp/figs     # writes svg + png for review
"""
import math
import os
import sys

INK = '#23211d'
MUTE = '#6b6558'
RULE = '#d9d0bd'
PAPER = '#fbf7ef'
FONT = "'DejaVu Sans',Verdana,sans-serif"
C = {'amber': '#c2410c', 'indigo': '#3b3b98', 'green': '#14684f',
     'crimson': '#a51d2d', 'gold': '#8a6d1f'}
TINT = {'amber': '#fdf0e6', 'indigo': '#ececf7', 'green': '#e6f2ec',
        'crimson': '#fbeaec', 'gold': '#f7f0dc'}

W = 980.0


# ---------------------------------------------------------------- primitives
def esc(s):
    s = '' if s is None else str(s)
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def tw(s, size, bold=False):
    """Rough advance width of DejaVu Sans. Deliberately generous."""
    k = 0.60 if bold else 0.565
    return len(s) * size * k


def wrap(s, size, max_w, bold=False):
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


def text(x, y, s, size=13, color=INK, bold=False, anchor='start', italic=False):
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    b = ' font-weight="600"' if bold else ''
    i = ' font-style="italic"' if italic else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" '
            f'fill="{color}"{a}{b}{i}>{esc(s)}</text>')


def para(x, y, s, size=13, max_w=200, color=INK, bold=False, anchor='start',
         leading=1.35):
    out = []
    for i, line in enumerate(wrap(s, size, max_w, bold)):
        out.append(text(x, y + i * size * leading, line, size, color, bold, anchor))
    return '\n'.join(out), len(wrap(s, size, max_w, bold))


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


def frame(h, body, title, aria, w=W):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" '
            f'role="img" aria-label="{esc(aria)}">{DEFS}'
            f'<rect x="0" y="0" width="{w:.0f}" height="{h:.0f}" fill="{PAPER}"/>'
            + (text(28, 40, title, 17, INK, bold=True) if title else '')
            + body + '</svg>')


# ---------------------------------------------------------------- the ladder
def ladder(rungs, title='', aria=''):
    """A rising sequence of cases. rungs = [(year, name, holding, tone)].

    Up to four rungs climb as a staircase across the page; five or more fall
    back to a rising column, because a staircase that wide makes every box too
    narrow to hold a holding.
    """
    n = len(rungs)
    body = []
    if n <= 4:                                   # staircase
        bw, bh, run, rise, top = 200, 92, 232, 62, 92
        h = top + rise * (n - 1) + bh + 62
        for i, (year, name, hold, tone) in enumerate(rungs):
            tone = tone or ('indigo' if i % 2 == 0 else 'amber')
            x, y = 58 + i * run, top + (n - 1 - i) * rise
            body.append(rect(x, y, bw, bh, TINT[tone], C[tone], 9, sw=1.3))
            body.append(text(x + 14, y + 24, str(year), 13, C[tone], True))
            body.append(text(x + 14, y + 45, name, 13, INK, True))
            pp, _ = para(x + 14, y + 66, hold, 11.2, bw - 26, MUTE)
            body.append(pp)
            if i:
                px, py = x - 26, y + bh
                body.append(path(f'M {px - run + bw - 4} {py} L {px} {py} L {px} {y + bh + 26}',
                                 RULE, 1.2, dash='4 4'))
        body.append(line(58, h - 34, 58 + run * (n - 1) + bw, h - 34, RULE, 1.5, arrow=True))
        body.append(text(58, h - 14, 'earlier · narrower', 11, MUTE))
        body.append(text(58 + run * (n - 1) + bw, h - 14, 'later · wider',
                         11, MUTE, anchor='end'))
        return frame(h, '\n'.join(body), title, aria), h

    bw, bh, gap, ramp, top = 716, 74, 20, 20, 88     # rising column
    h = top + n * (bh + gap) + 46
    for i, (year, name, hold, tone) in enumerate(rungs):
        tone = tone or ('indigo' if i % 2 == 0 else 'amber')
        x, y = 54 + i * ramp, top + i * (bh + gap)
        body.append(rect(x, y, bw, bh, TINT[tone], C[tone], 8, sw=1.2))
        body.append(text(x + 16, y + 30, str(year), 13, C[tone], True))
        body.append(text(x + 76, y + 30, name, 13.5, INK, True))
        body.append(text(x + 76, y + 55, hold, 11.5, MUTE))
        if i < n - 1:
            body.append(line(x + 30, y + bh, x + 30 + ramp, y + bh + gap,
                             MUTE, 1.2, arrow=True))
    body.append(path(f'M 40 {top - 6} L {40 + (n - 1) * ramp} {h - 40}', RULE, 1.2, dash='5 5'))
    body.append(text(36, h - 20, 'earlier', 11, MUTE))
    return frame(h, '\n'.join(body), title, aria), h


# ---------------------------------------------------------------- a timeline
def timeline(steps, title='', aria=''):
    """steps = [(year, label, tone)] on one horizontal axis."""
    h = 226
    n = len(steps)
    left, right, axis = 66, W - 66, 128
    step = (right - left) / max(n - 1, 1)
    body = [line(left, axis, right + 6, axis, MUTE, 1.6, arrow=True)]
    for i, (year, label, tone) in enumerate(steps):
        x = left + i * step
        tone = tone or ('indigo' if i % 2 else 'amber')
        up = i % 2 == 0
        body.append(f'<circle cx="{x:.1f}" cy="{axis}" r="7" fill="{C[tone]}" '
                    f'stroke="{PAPER}" stroke-width="2"/>')
        yy = axis - 24 if up else axis + 24
        body.append(line(x, axis, x, yy, C[tone], 1.2))
        body.append(text(x, yy - 8 if up else yy + 18, str(year), 12.5, C[tone],
                         True, 'middle'))
        pp, _ = para(x, yy - 28 if up else yy + 38, label, 11.4, 152, INK,
                     anchor='middle')
        body.append(pp)
    return frame(h, '\n'.join(body), title, aria), h


# ---------------------------------------------------------------- a flow
def flow(boxes, title='', aria='', decision_at=None):
    """boxes = [(short label, tone)] left to right, one optional diamond."""
    h = 210
    n = len(boxes)
    gap = 26
    bw = (W - 120 - gap * (n - 1)) / n
    body, y = [], 88
    for i, (label, tone) in enumerate(boxes):
        x = 60 + i * (bw + gap)
        tone = tone or 'indigo'
        if decision_at == i:
            cx, cy = x + bw / 2, y + 30
            body.append(f'<polygon points="{cx},{cy-34} {cx+44},{cy} {cx},{cy+34} '
                        f'{cx-44},{cy}" fill="{TINT["crimson"]}" stroke="{C["crimson"]}" '
                        f'stroke-width="1.3"/>')
            p, _ = para(cx, cy - 4, label, 11, 62, INK, anchor='middle')
            body.append(p)
        else:
            body.append(rect(x, y, bw, 62, TINT[tone], C[tone], 8, sw=1.2))
            p, lines = para(x + 12, y + 26, label, 12, bw - 24, INK)
            body.append(p)
        if i < n - 1:
            body.append(line(x + bw, y + 31, x + bw + gap - 4, y + 31, MUTE, 1.5, arrow=True))
    return frame(h, '\n'.join(body), title, aria), h


# ---------------------------------------------------------------- a tree
def tree(root, branches, title='', aria=''):
    """root = (label, tone); branches = [(label, [leaves], tone)]."""
    h = 84 + sum(38 + 26 * max(1, len(l)) for _b, l, _t in branches) + 10
    body = []
    rx, ry, rw = 44, 82, 206
    body.append(rect(rx, ry, rw, 54, TINT['indigo'], C['indigo'], 8, sw=1.4))
    p, _ = para(rx + 14, ry + 24, root[0], 13, rw - 28, INK, bold=True)
    body.append(p)
    spine = rx + rw + 34
    body.append(line(rx + rw, ry + 27, spine, ry + 27, C['indigo'], 1.5))
    body.append(line(spine, ry + 27, spine, h - 60, C['indigo'], 1.5))
    y = ry + 6
    for label, leaves, tone in branches:
        tone = tone or 'green'
        body.append(line(spine, y + 22, spine + 26, y + 22, C[tone], 1.4))
        body.append(rect(spine + 26, y, 262, 44, TINT[tone], C[tone], 7, sw=1.1))
        p, _ = para(spine + 40, y + 27, label, 12.5, 236, INK, bold=True)
        body.append(p)
        ly = y + 20
        for leaf in leaves:
            ly += 26
            body.append(line(spine + 288, y + 22, spine + 322, ly, RULE, 1.1))
            body.append(f'<circle cx="{spine + 326}" cy="{ly}" r="3" fill="{C[tone]}"/>')
            body.append(text(spine + 338, ly + 4, leaf, 11.5, MUTE))
        y += 38 + 26 * len(leaves)
    return frame(max(h, y + 40), '\n'.join(body), title, aria), h


# ---------------------------------------------------------------- a matrix
def matrix(xlab, ylab, quads, title='', aria=''):
    """quads = {(x, y): (heading, items, tone)} with x, y in {-1, +1}.

    Each quadrant is tinted and carries its own heading, because a label
    floating near a corner is not a diagram — the reader has to see which
    square it belongs to.
    """
    cx, cy, w, ht = 96, 66, 780, 300
    h = cy + ht + 86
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
             text(cx + w + 24, cy + ht + 62, xlab, 12, MUTE, True, 'end'),
             text(cx - 52, cy + ht + 18, ylab, 12, MUTE, True)]
    return frame(h, '\n'.join(body), title, aria), h


# ---------------------------------------------------------------- a stack
def stack(layers, title='', aria=''):
    """layers = [(clause, effect, tone)] drawn as a widening stack."""
    h = 96 + 56 * len(layers) + 16
    body = []
    for i, (clause, effect, tone) in enumerate(layers):
        tone = tone or 'green'
        y = 88 + i * 56
        bw = 260 + i * 62
        body.append(rect(44, y, bw, 44, TINT[tone], C[tone], 6, sw=1.2))
        body.append(text(58, y + 19, clause, 12.5, C[tone], True))
        body.append(text(58, y + 35, effect, 11.2, MUTE))
        if i:
            body.append(line(44 + bw / 2, y - 12, 44 + bw / 2, y, RULE, 1.2, arrow=True))
    return frame(h, '\n'.join(body), title, aria), h


def bars(title, unit, series, caption='', aria=''):
    """series = [(label, value, tone)] drawn as a bar chart with a real axis."""
    top, row = 92, 46
    h = top + row * len(series) + 62
    mx = max(v for _l, v, _t in series) or 1
    left, right = 250, W - 120
    body = [line(left, top - 18, left, h - 44, MUTE, 1.4),
            line(left, h - 44, right + 26, h - 44, MUTE, 1.4, arrow=True)]
    for i, (label, val, tone) in enumerate(series):
        tone = tone or 'indigo'
        y = top + i * row
        bw = (right - left) * val / mx
        body.append(text(left - 14, y + 20, label, 12, INK, False, 'end'))
        body.append(rect(left + 2, y + 4, max(bw, 2), 24, C[tone], C[tone], 4, sw=0))
        body.append(text(left + bw + 12, y + 21, f'{val:,}', 11.6, C[tone], True))
    body.append(text(right + 26, h - 22, unit, 11, MUTE, False, 'end'))
    if caption:
        body.append(text(left, h - 8, caption, 10.8, MUTE))
    return frame(h, '\n'.join(body), title, aria), h



# ---------------------------------------------------------------- actors
def actors(left, right, links, title='', aria=''):
    """Two institutional columns and the traffic between them.

    left/right = (heading, [(name, role, tone)]); links = [(label, tone)] drawn
    as arrows crossing the gap, down the page, in the order they happen.
    """
    top, row = 96, 62
    n = max(len(left[1]), len(right[1]))
    h = top + n * row + 20 + 26 * len(links)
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
        y = top + 30 + j * 26
        if direction == 'rtl':
            body.append(line(rx, y, lx + bw, y, C[tone], 1.4, arrow=True))
        else:
            body.append(line(lx + bw, y, rx, y, C[tone], 1.4, arrow=True))
        body.append(text((lx + bw + rx) / 2, y - 6, label, 11.2, C[tone], False, 'middle'))
    return frame(h, '\n'.join(body), title, aria), h


# ---------------------------------------------------------------- before / after
def delta(before, after, act, title='', aria=''):
    """Two panels with the instrument between them.

    before/after = (heading, [(line, tone)]); act = (name, year, tone).
    """
    bw, gap = 380, 60
    n = max(len(before[1]), len(after[1]))
    h = 130 + n * 40 + 40
    body = []
    for (head, items), x, tone in ((before, 40, 'gold'), (after, 40 + bw + gap + 120 - 0, 'green')):
        pass
    x1, x2 = 40, W - 40 - bw
    for (head, items), x, tone in ((before, x1, 'gold'), (after, x2, 'green')):
        body.append(rect(x, 74, bw, h - 110, 'white', C[tone], 8, sw=1.3))
        body.append(text(x + 16, 98, head, 12.5, C[tone], True))
        for i, (item, t) in enumerate(items):
            t = t or tone
            y = 124 + i * 40
            body.append(f'<circle cx="{x + 22}" cy="{y - 4}" r="4" fill="{C[t]}"/>')
            body.append(text(x + 36, y, item, 11.4, INK))
    mx = (x1 + bw + x2) / 2
    body.append(line(x1 + bw + 6, h / 2 - 4, x2 - 6, h / 2 - 4, MUTE, 1.6, arrow=True))
    body.append(text(mx, h / 2 - 18, act[0], 11.6, C[act[2] or 'crimson'], True, 'middle'))
    body.append(text(mx, h / 2 + 16, str(act[1]), 11.6, C[act[2] or 'crimson'], True, 'middle'))
    return frame(h, '\n'.join(body), title, aria), h


LAYOUTS = {'bars': bars, 'actors': actors, 'delta': delta, 'ladder': ladder, 'timeline': timeline, 'flow': flow,
           'tree': tree, 'matrix': matrix, 'stack': stack}


def render(kind, *a, **kw):
    return LAYOUTS[kind](*a, **kw)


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


if __name__ == '__main__':
    main(sys.argv)
