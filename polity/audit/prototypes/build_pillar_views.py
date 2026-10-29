#!/usr/bin/env python3
"""Two chapter-scale views of the six pillars.

pillar-arcs.svg   one strip per pillar, 1773 to 1950, marking every statute that
                  moves that pillar. This is the "svg representation of each
                  pillar" the editor asked for: a pillar is a line, not a label.
pillar-matrix.svg fifteen statutes by six pillars, each cell carrying the status
                  and the number, so a reader sees what changed from the act
                  before in the same column.

Statuses, and only these five:
  ADDED      the pillar did not exist, or had no value, and now has one
  TIGHTENED  the value moved against the Company or the executive
  RELAXED    the value moved in favour of the Indian side
  UNTOUCHED  the act left the pillar exactly as it found it
  CLOSED     the pillar ceased to exist as an instrument
"""
import os

INK = '#23211e'
MUTE = '#6f675c'
RULE = '#d8cfbe'
PAPER = '#fdfcf8'
FONT = "DejaVu Sans,Verdana,sans-serif"
SERIF = "Georgia,DejaVu Serif,Palatino,serif"
C = {'added': '#3e5a4c', 'tightened': '#33475b', 'relaxed': '#8b7434',
     'untouched': '#b4ab99', 'closed': '#74383c'}
TINT = {'added': '#e9eee9', 'tightened': '#eceef1', 'relaxed': '#f2eddd',
        'untouched': '#f6f3ec', 'closed': '#f1e5e5'}
BOXES = []


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def tw(s, size, bold=False):
    return len(s) * size * (0.612 if bold else 0.556)


def text(x, y, s, size=9.6, fill=INK, bold=False, anchor='start', serif=False, spacing=None, track=True):
    w = tw(s, size, bold) + (len(s) * size * 0.02 if spacing else 0)
    x0 = x - (w / 2 if anchor == 'middle' else w if anchor == 'end' else 0)
    if track and s.strip():
        for (bx, by, bw, bh, bs) in BOXES:
            if (x0 < bx + bw - 1.5 and x0 + w > bx + 1.5
                    and y - size * 0.76 < by + 1.5 and y + size * 0.22 > by - bh + 1.5):
                print(f'COLLISION: "{bs[:26]}" with "{s[:26]}"', flush=True)
        BOXES.append((x0, y, w, size, s))
    fam = SERIF if serif else FONT
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    b = ' font-weight="600"' if bold else ''
    sp = f' letter-spacing="{spacing}"' if spacing else ''
    return (f'<text x="{x:g}" y="{y:g}" font-family="{fam}" font-size="{size:g}" fill="{fill}"{b}{a}{sp}>{esc(s)}</text>')


def rule(x1, y1, x2, y2, stroke=RULE, w=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{stroke}" stroke-width="{w}"{d}/>'


YEARS = [1600, 1717, 1773, 1781, 1784, 1786, 1793, 1813, 1833, 1853, 1858, 1861,
         1892, 1909, 1919, 1935, 1947, 1950]

PILLARS = [
    ('P1', 'Trade and commerce', 'the monopoly and the open door', 'Article 19(1)(g), and Article 301',
     [(1600, 'added', 'charter'), (1717, 'relaxed', 'farman'), (1773, 'tightened', 'private trade'),
      (1813, 'relaxed', 'tea only'), (1833, 'closed', 'trade ends'), (1858, 'closed', 'Company gone')]),
    ('P2', 'Home government', 'who in London directs', 'Article 53, and the executive in Article 77',
     [(1773, 'added', 'reports'), (1784, 'added', 'Board'), (1833, 'tightened', 'patronage cut'),
      (1853, 'tightened', 'open door'), (1858, 'added', 'Secretary of State'), (1919, 'relaxed', 'control narrows'),
      (1935, 'tightened', 'to the Viceroy'), (1947, 'closed', 'office ends')]),
    ('P3', 'Executive council', 'the arithmetic of the room', 'Articles 74, 75 and 78',
     [(1773, 'added', 'council of 4'), (1786, 'tightened', 'override'), (1793, 'tightened', 'GG + 3'),
      (1833, 'added', 'Law Member'), (1853, 'tightened', 'legislature split'), (1858, 'tightened', 'Viceroy + 5'),
      (1909, 'relaxed', 'first Indian'), (1919, 'relaxed', '3 Indians'), (1935, 'tightened', 'council of 3')]),
    ('P4', 'Legislature and franchise', 'the room and the vote', 'Articles 79, 168 and 326',
     [(1773, 'untouched', 'none'), (1853, 'added', 'legislative council'), (1861, 'added', 'nominated Indians'),
      (1892, 'added', 'indirect election'), (1909, 'added', 'separate electorates'), (1919, 'added', 'two houses'),
      (1935, 'added', 'autonomy and lists'), (1950, 'added', 'adult franchise')]),
    ('P5', 'Revenue and audit', 'the purse and who counts it', 'Articles 148, 266 and 280',
     [(1765, 'added', 'diwani'), (1773, 'tightened', 'dividend 6%'), (1781, 'tightened', 'revenue exempt'),
      (1784, 'added', 'Board sees books'), (1793, 'tightened', 'Home Charges'), (1858, 'added', 'audit under Secretary'),
      (1861, 'tightened', 'first budget'), (1919, 'relaxed', 'provincial budgets'), (1935, 'added', 'federal finance'),
      (1950, 'added', 'CAG')]),
    ('P6', 'Judicature', 'the courts and the codes', 'Articles 124, 214 and 372',
     [(1773, 'added', 'Supreme Court'), (1781, 'tightened', 'revenue exempt'), (1793, 'added', 'Cornwallis code'),
      (1833, 'added', 'Law Commission'), (1861, 'added', 'High Courts'), (1935, 'added', 'Federal Court'),
      (1949, 'relaxed', 'Privy Council ends'), (1950, 'added', 'Article 124')]),
]

MATRIX = [
    ('1773', [('tightened', 'private trade banned'), ('added', 'reports to Parliament'), ('added', '4 + 1'),
              ('untouched', 'none'), ('tightened', 'dividend 6%'), ('added', 'royal judges 4')]),
    ('1781', [('untouched', 'none'), ('untouched', 'none'), ('untouched', '4 + 1'),
              ('untouched', 'none'), ('tightened', 'revenue exempt'), ('tightened', 'revenue exempt')]),
    ('1784', [('tightened', 'Board sees trade'), ('added', 'Board of Control'), ('untouched', '4 + 1'),
              ('untouched', 'none'), ('added', 'Board sees books'), ('untouched', 'no change')]),
    ('1786', [('untouched', 'none'), ('untouched', 'none'), ('tightened', 'override'), ('untouched', 'none'),
              ('untouched', 'no change'), ('untouched', 'no change')]),
    ('1793', [('added', 'renewed 20 years'), ('untouched', 'no change'), ('tightened', 'GG + 3'),
              ('untouched', 'none'), ('tightened', 'Home Charges'), ('added', 'code of 1793')]),
    ('1813', [('relaxed', 'tea and China only'), ('untouched', 'no change'), ('untouched', 'GG + 3'),
              ('untouched', 'none'), ('untouched', 'no change'), ('untouched', 'no change')]),
    ('1833', [('closed', 'trade ends'), ('tightened', 'patronage cut'), ('added', 'Law Member'),
              ('untouched', 'none'), ('tightened', 'one law-maker'), ('added', 'Law Commission')]),
    ('1853', [('closed', 'Company winds down'), ('tightened', 'open competition'), ('tightened', 'legislature split'),
              ('added', '12 legislative'), ('untouched', 'no change'), ('untouched', 'no change')]),
    ('1858', [('closed', 'Company dissolved'), ('added', 'Secretary of State'), ('tightened', 'Viceroy + 5'),
              ('untouched', 'nominated only'), ('added', 'audit under Secretary'), ('untouched', 'no change')]),
    ('1861', [('closed', 'closed'), ('untouched', 'no change'), ('untouched', 'Viceroy + 5'),
              ('added', 'nominated Indians'), ('tightened', 'first budget'), ('added', 'High Courts')]),
    ('1892', [('closed', 'closed'), ('untouched', 'no change'), ('untouched', 'no change'),
              ('added', 'indirect election'), ('tightened', 'discuss, not vote'), ('untouched', 'no change')]),
    ('1909', [('closed', 'closed'), ('untouched', 'no change'), ('relaxed', 'first Indian'),
              ('added', 'separate electorates'), ('tightened', 'resolutions'), ('untouched', 'no change')]),
    ('1919', [('closed', 'closed'), ('relaxed', 'control narrows'), ('relaxed', '3 Indians'),
              ('added', 'two houses'), ('relaxed', 'provincial budgets'), ('untouched', 'no change')]),
    ('1935', [('closed', 'closed'), ('tightened', 'to the Viceroy'), ('tightened', 'council of 3'),
              ('added', 'autonomy and lists'), ('added', 'federal finance'), ('added', 'Federal Court')]),
    ('1947', [('closed', 'closed'), ('closed', 'office ends'), ('untouched', 'no change'),
              ('untouched', 'sovereign Assembly'), ('untouched', 'no change'), ('relaxed', 'Privy Council ends')]),
]


def pillar_arcs():
    """One strip per pillar. Dots are statutes; labels sit in two lanes below the
    line so that neighbouring years cannot print on top of each other."""
    BOXES.clear()
    W = 980
    row_h = 74
    H = 58 + len(PILLARS) * row_h + 26
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}" '
         f'role="img" aria-label="Six strips, one per pillar, marking every statute from 1773 to 1950 that moves that pillar">',
         f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']
    o.append(text(20, 30, 'The six pillars as six lines · every act that moves each one, 1773 to 1950', 14, INK, True, serif=True))
    x0, x1 = 250, 940

    def xof(year):
        return x0 + (year - 1773) / (1950 - 1773) * (x1 - x0)

    for yr in (1773, 1800, 1850, 1900, 1950):
        o.append(text(xof(yr), 46, str(yr), 8.2, MUTE, False, 'middle'))

    for i, (tag, name, sub, art, marks) in enumerate(PILLARS):
        top = 60 + i * row_h
        base = top + 16
        o.append(text(20, base - 2, f'{tag} · {name}', 10.2, INK, True))
        o.append(text(20, base + 10, sub, 8.4, MUTE))
        o.append(text(20, base + 20, art, 8.0, C['tightened']))
        o.append(rule(x0 - 8, base, x1 + 6, base, '#c6bca7', 1.2))
        lanes = [[], [], []]
        prev_x = None
        stagger = 0
        for yr, status, label in sorted(marks):
            if yr < 1773:
                continue
            x = xof(yr)
            o.append(f'<circle cx="{x:.1f}" cy="{base}" r="3.7" fill="{C[status]}"/>')
            # the year above the dot, staggered when two statutes fall close together
            stagger = (stagger + 1) % 2 if (prev_x is not None and x - prev_x < 17) else 0
            o.append(text(x, base - 6 - stagger * 9, str(yr)[2:], 7.6, C[status], True, 'middle', track=False))
            prev_x = x
            # the label below, right anchored at the end of the strip, in two lanes
            full = f'{yr} · {label}'
            w = tw(full, 7.9)
            if x + w + 6 > x1:
                lx, anc = x + 4, 'end'
                box = (x + 4 - w, x + 4)
            else:
                lx, anc = x - 4, 'start'
                box = (x - 4, x - 4 + w)
            for li in (0, 1, 2):
                lane = lanes[li]
                clash = any(not (box[1] + 5 < a or box[0] > b + 5) for a, b in lane)
                if not clash:
                    lane.append(box)
                    o.append(text(lx, base + 14 + li * 12, full, 7.9, MUTE, False, anc, track=False))
                    o.append(rule(x, base + 3 + li * 12, x, base + 8 + li * 12, '#cfc5b1', 0.8))
                    break
        o.append(rule(20, top + row_h - 6, W - 20, top + row_h - 6, '#eee8db', 0.8))

    o.append(rule(20, H - 22, W - 20, H - 22, RULE, 1))
    o.append(text(20, H - 8, 'A dot is a statute that moves the pillar, with its year above. Labels sit in two lanes, '
                             'so a crowded decade still reads. Grey dots are acts that leave the pillar untouched.',
                 8.0, MUTE))
    o.append('</svg>')
    return '\n'.join(o)


def pillar_matrix():
    BOXES.clear()
    W = 980
    col_w = 128
    lab_w = 150
    row_h = 30
    top0 = 146
    H = top0 + len(MATRIX) * row_h + 46
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}" '
         f'role="img" aria-label="Fifteen statutes by six pillars: each cell gives the status and the number that moved">',
         f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']
    o.append(text(20, 30, 'Fifteen statutes by six pillars · what each act did to each pillar, and the number in the cell', 14, INK, True, serif=True))
    o.append(text(20, 46, 'Read a column downwards to see one pillar change over two centuries. '
                          'Read a row across to see one act whole. Every cell is a status and a value.', 9.6, MUTE))
    lx = 20
    for idx, (k, lab) in enumerate((('added', 'ADDED'), ('tightened', 'TIGHTENED'), ('relaxed', 'IN FAVOUR OF INDIA'),
                                    ('untouched', 'UNTOUCHED'), ('closed', 'CLOSED'))):
        o.append(f'<rect x="{lx}" y="60" width="9" height="9" fill="{C[k]}"/>')
        o.append(text(lx + 13, 68, lab, 8.2, MUTE, True, track=False))
        lx += 13 + tw(lab, 8.2, True) + 26
    # headers
    for j, (tag, name, sub, art, marks) in enumerate(PILLARS):
        x = lab_w + 14 + j * col_w
        o.append(text(x, top0 - 56, tag, 8.4, C['tightened'], True, track=False))
        for k, ln in enumerate(wrap_words(name, 8.4, col_w - 12)):
            o.append(text(x, top0 - 44 + k * 10, ln, 8.4, INK, True, track=False))
    for i, (act, cells) in enumerate(MATRIX):
        top = top0 + i * row_h
        if i % 2:
            o.append(f'<rect x="20" y="{top - 16}" width="{W - 40}" height="{row_h}" fill="#faf8f2"/>')
        o.append(text(24, top + 2, act, 10.4, INK, True))
        for j, (status, val) in enumerate(cells):
            x = lab_w + 14 + j * col_w
            o.append(f'<rect x="{x - 6}" y="{top - 13}" width="{col_w - 10}" height="22" rx="2" '
                     f'fill="{TINT[status]}" stroke="{C[status]}" stroke-width="0.8"/>')
            o.append(text(x, top + 1, val[:26], 8.0, C[status], False))
        o.append(rule(20, top + 14, W - 20, top + 14, '#eee8db', 0.8))
    o.append(rule(20, H - 26, W - 20, H - 26, RULE, 1))
    o.append(text(20, H - 12, 'Every cell to be verified against the statute as printed before it is drawn into the chapter. '
                              'The status vocabulary is fixed, so the same six words are used for all fifteen acts.',
                  8.0, MUTE))
    o.append('</svg>')
    return '\n'.join(o)


def wrap_words(s, size, max_w):
    out, cur = [], ''
    for w in s.split():
        t = (cur + ' ' + w).strip()
        if tw(t, size) <= max_w or not cur:
            cur = t
        else:
            out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    return out


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    for name, fn in (('pillar-arcs.svg', pillar_arcs), ('pillar-matrix.svg', pillar_matrix)):
        BOXES.clear()
        svg = fn()
        open(os.path.join(here, name), 'w').write(svg)
        print(name, len(svg), 'bytes')
