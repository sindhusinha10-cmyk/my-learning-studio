#!/usr/bin/env python3
"""Spread 2 of 29: section 3.12, the Communal Award and the Poona Pact of 1932.

One portrait page of panels replacing the station's prose. Drawing helpers are imported
read only from the auditor's `build_page_revenue.py`, so two pages cannot disagree about
what a panel is. Nothing in `polity/audit/` is edited here.

Every fact on the page is a row of `polity/work/01/43-facts-p3-s12.csv`. The number gate
is run against the tree at 77f700e, never against the converted station.

    python3 tools/build_page_1932.py            write the SVG
    python3 tools/build_page_1932.py --embed    write it and put it back in the station
    python3 tools/build_page_1932.py --svg      print it, write nothing
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PROTO = os.path.join(ROOT, 'polity', 'audit', 'prototypes')
sys.path.insert(0, PROTO)

import build_page_revenue as R  # noqa: E402

W, H = R.W, R.H
M = R.M
INK, MUTE, RULE = R.INK, R.MUTE, R.RULE
PAPER = R.PAPER
RED, GREEN, BLUE, OCHRE = R.RED, R.GREEN, R.BLUE, R.OCHRE
SERIF, SANS = R.SERIF, R.SANS
panel, text, lines, box, arrow, cell, colx, wrap = (
    R.panel, R.text, R.lines, R.box, R.arrow, R.cell, R.colx, R.wrap)

DEST = os.path.join(ROOT, 'polity', 'pages', 'page-1932.svg')

# The denominator comes from polity/audit/CONVERSION-MANIFEST-01.md section 7, which reruns
# the allocation by fact density at 60 numbers a page: 27 narrative stations, 959 numbers,
# 29 pages. Section 1's 63 came from words; the 45 before both was never derived.
SPREADS = 29
THIS = 2

# the Pact as signed: eight provinces, and the total the station gives
PACT = [('Madras', 30), ('Bombay with Sind', 25), ('Bengal', 30), ('United Provinces', 20),
        ('Central Provinces', 20), ('Bihar and Orissa', 18), ('Punjab', 8), ('Assam', 7)]
PACT_TOTAL = 148

TILES = [
    ('71', 'reserved under the Award', 'separate electorate, double vote'),
    ('148', 'reserved under the Pact', 'out of the general electorate'),
    ('23', 'signatories at Poona', '24 September 1932'),
    ('18%', 'of central general seats', 'reserved, by the panel of four'),
    ('151', 'by 1935, under the Pact', 'a little over double the Award'),
    ('175 \u00b7 86', 'Punjab, and Muslim', '84 territorial, 2 women'),
]

DEVICES = [
    ('Who votes',
     'Only that community elects its members',
     'All general voters vote, a community candidate contests'),
    ('Who he answers',
     'His community alone',
     'The whole constituency, the majority included'),
    ('Political effect',
     'A permanent bloc with an interest in separateness',
     'A member with an interest in goodwill'),
    ('Indian example',
     '1909 Muslims; 1919 Sikhs, Christians, Anglo-Indians, Europeans',
     '1932 Depressed Classes, withdrawn; 330 and 332'),
    ('In 1950',
     'Forbidden: Article 325',
     'Kept: Articles 330 and 332'),
]

RULER = [
    ('1930', 'the Simon report; the first Round Table', MUTE),
    ('16 Aug 1932', 'MacDonald announces the Award: 71 reserved', RED),
    ('20 Sep 1932', 'the fast unto death begins at Yerawada', RED),
    ('24 Sep 1932', 'the Pact signed, 23 signatories', GREEN),
    ('26 Sep 1932', 'Gandhi ends the fast', GREEN),
    ('1935', 'the terms enter the Act; May: 151 reserved', BLUE),
    ('1937', 'the polls on the Pact\u2019s seats', BLUE),
]

TERMS = [
    ('separate electorate', 'only that community votes for its own members'),
    ('joint electorate', 'everyone votes, the seat is reserved'),
    ('reserved seat', 'a seat only a community candidate may contest'),
    ('weightage', 'seats above a community\u2019s share of the population'),
    ('double vote', 'a vote in one\u2019s own seat, and in the general one'),
    ('panel system', 'a college elects four, the electorate picks one'),
    ('Depressed Classes', 'the castes later listed as Scheduled Castes'),
    ('communal award', 'a decision the Government imposed on the communities'),
]

ANSWER = [
    ('opening', 'The Award separated the voter; the Pact only the seat', '30 words', '2'),
    ('instrument', 'Award 16 August, 71 seats, fast, Pact, 148, panel', '85 words', '4'),
    ('diagram', 'Seats rising, the wall gone', '45 s, sketch', '2'),
    ('argument', 'A separate seat answers nobody; a reserved one answers all', '105 words', '4'),
    ('close', 'Articles 330 and 332 keep it; Article 325 forbids the other', '30 words', '3'),
]

RAILS = [
    'The Award separated the voter and the Pact separated only the seat, and that is 1932.',
    'Both men could call the Pact a victory, and neither could call it a settlement.',
]


def build():
    """Return the page as an SVG string. Clears the shared buffer first."""
    R.out.clear()
    out = R.out
    out.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
               f'data-kind="page" role="img" aria-label="One page of panels on the Communal '
               f'Award of 16 August 1932 and the Poona Pact of 24 September 1932: the Pact as '
               f'signed drawn to scale by province, the numbers the question turns on, the '
               f'Award against the Pact with who gained what, the two ways of protecting a '
               f'minority compared, and the sequence from the fast to the 1937 polls.">')
    out.append(f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" '
               f'markerHeight="6" orient="auto"><path d="M 0 0 L 10 5 L 0 10 z" '
               f'fill="{MUTE}"/></marker></defs>')
    out.append(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')

    # ------------------------------------------------------------------ header
    text(M, 54, '3.12  The Communal Award and the Poona Pact: the seat kept, the wall removed',
         20, INK, True, family=SERIF)
    text(M, 78, '16 August 1932, then twenty four days that changed what a reserved seat means.',
         10.5, MUTE)
    text(W - M, 54, f'SPREAD {THIS} OF {SPREADS}', 9.5, OCHRE, True, 'end')
    text(W - M, 72, 'one page  \u00b7  section 3.12', 9.5, MUTE, False, 'end')
    out.append(f'<line x1="{M}" y1="94" x2="{W - M}" y2="94" stroke="{INK}" stroke-width="1.6"/>')

    # ------------------------------------------------------------------ A. the Pact, to scale
    ax, aw = colx(0, 7)
    ay, ah = 106, 410
    panel(ax, ay, aw, ah, 'The Pact as signed', 'green')
    text(ax + 16, ay + 44, 'PROVINCE, BY SIZE', 8.4, OCHRE, True)
    text(ax + aw - 96, ay + 44, 'SEATS', 8.4, OCHRE, True, 'end')
    out.append(f'<line x1="{ax + 12}" y1="{ay + 52}" x2="{ax + aw - 12}" y2="{ay + 52}" '
               f'stroke="{RULE}"/>')
    barx, barw = ax + 190, 330
    ry = ay + 72
    for name, seats in PACT:
        text(ax + 16, ry, name, 9.4, INK)
        length = barw * seats / 30.0
        out.append(f'<rect x="{barx}" y="{ry - 9}" width="{length:.1f}" height="11" '
                   f'fill="#d5e1cb" stroke="{GREEN}" stroke-width="1"/>')
        text(ax + aw - 96, ry, str(seats), 10.4, GREEN, True, 'end')
        ry += 26
    out.append(f'<line x1="{ax + 12}" y1="{ay + 292}" x2="{ax + aw - 12}" y2="{ay + 292}" '
               f'stroke="{INK}"/>')
    text(ax + 16, ay + 312, 'Total reserved out of the general electorate', 9.6, INK, True)
    text(ax + aw - 96, ay + 312, str(PACT_TOTAL), 13, GREEN, True, 'end')
    lines(ax + 16, ay + 336, [
        'Central Legislature: 18 per cent of the general seats, filled by a',
        'panel of four; the panel was to lapse after ten years.'],
        9.2, INK, 13)
    text(ax + 16, ay + ah - 12, 'Signed by Malaviya for caste Hindus, Ambedkar for the Depressed '
                                'Classes, and 23 in all.', 8.8, MUTE, italic=True)

    # ------------------------------------------------------------------ B. tile
    bx, bw = colx(7, 5)
    by, bh = 106, 410
    panel(bx, by, bw, bh, 'The numbers', 'ochre')
    ty = by + 66
    for big, label, note in TILES:
        text(bx + 16, ty, big, 18, INK, True, family=SERIF)
        text(bx + 146, ty - 2, label, 9.2, INK)
        text(bx + 146, ty + 11, note, 8.2, MUTE, italic=True)
        out.append(f'<line x1="{bx + 12}" y1="{ty + 22}" x2="{bx + bw - 12}" y2="{ty + 22}" '
                   f'stroke="{RULE}" stroke-width="0.7"/>')
        ty += 52
    text(bx + 16, by + bh - 44, 'Bengal\u2019s assembly of 250: Muslims 119, 117 territorial;',
         8.4, INK, True)
    text(bx + 16, by + bh - 30, 'Hindus 78, Depressed Classes 30.', 8.4, INK, True)
    text(bx + 16, by + bh - 16, 'Punjab\u2019s 175: Muslim 86, 84 territorial, 2 women; '
                                'Sikh 34 seats.', 8.4, INK, True)

    # ------------------------------------------------------------------ C. fork
    fx, fw = colx(0, 6)
    fy, fh = 528, 344
    panel(fx, fy, fw, fh, 'Award to Pact', 'red')
    hw = (fw - 52) / 2
    lx0, rx0 = fx + 14, fx + 38 + hw
    for x0, label, date, figure, tint, col in (
            (lx0, 'COMMUNAL AWARD', '16 August 1932', '71 reserved, a separate\nvote twice',
             'red', RED),
            (rx0, 'POONA PACT', '24 September 1932', '148 reserved, one\njoint electorate',
             'green', GREEN)):
        out.append(f'<rect x="{x0}" y="{fy + 34}" width="{hw}" height="86" rx="3" '
                   f'fill="{R.TINTS[tint]}" stroke="{col}" stroke-width="1.2"/>')
        text(x0 + hw / 2, fy + 56, label, 10, INK, True, 'middle')
        text(x0 + hw / 2, fy + 72, date, 8.6, MUTE, False, 'middle')
        for j, row in enumerate(figure.split('\n')):
            text(x0 + hw / 2, fy + 92 + j * 12, row, 9, col, True, 'middle')
    arrow(lx0 + hw + 4, fy + 77, rx0 - 4, fy + 77, RED)
    text(fx + fw / 2, fy + 140, 'the fast, 20 to 26 September', 8.8, RED, True, 'middle')
    lines(fx + 16, fy + 162, [
        'The Depressed Classes got more than double the seats and lost the',
        'separate constituency. The caste Hindu majority kept the constituency',
        'and conceded the seats. Neither could call that a settlement.'],
        9.2, INK, 13)
    out.append(f'<line x1="{fx + 14}" y1="{fy + 204}" x2="{fx + fw - 14}" y2="{fy + 204}" '
               f'stroke="{RULE}"/>')
    text(fx + 16, fy + 222, 'THREE PARTIES, ONE ABSENCE', 8.4, OCHRE, True)
    lines(fx + 16, fy + 240, [
        'Gandhi would not accept a separate political existence;',
        'Ambedkar would not give up a vote that could not be outvoted;',
        'and the device that reconciled them, a reserved seat in the',
        'joint electorate, was not on the table when the fast began.',
        'The Government made the Award, was not in the room, and',
        'legislated the settlement anyway.'],
        9.2, INK, 13)

    # ------------------------------------------------------------------ D. matrix
    gx, gw = colx(6, 6)
    gy, gh = 528, 344
    panel(gx, gy, gw, gh, 'Two ways to protect a minority', 'blue')
    c1, c2 = gx + 108, gx + 300
    text(c1, gy + 44, 'SEPARATE ELECTORATE', 8.2, RED, True)
    text(c2, gy + 44, 'RESERVED SEAT, JOINT ROLL', 8.2, GREEN, True)
    out.append(f'<line x1="{gx + 12}" y1="{gy + 52}" x2="{gx + gw - 12}" y2="{gy + 52}" '
               f'stroke="{RULE}"/>')
    ry2 = gy + 70
    for label, left_text, right_text in DEVICES:
        text(gx + 16, ry2, label, 8.8, OCHRE, True)
        for j, row in enumerate(wrap(left_text, 26)):
            text(c1, ry2 + j * 11, row, 8.8, INK)
        for j, row in enumerate(wrap(right_text, 26)):
            text(c2, ry2 + j * 11, row, 8.8, INK)
        ry2 += 54
        out.append(f'<line x1="{gx + 12}" y1="{ry2 - 30}" x2="{gx + gw - 12}" y2="{ry2 - 30}" '
                   f'stroke="{RULE}" stroke-width="0.7"/>')
    text(gx + 16, gy + gh - 12, 'The Constitution takes the right column, forbids the left, and '
                                'Article 334 ends both in ten years.',
         9.2, BLUE, True, family=SERIF)

    # ------------------------------------------------------------------ E. ruler
    rx, rw = colx(0, 12)
    ry3, rh3 = 884, 248
    panel(rx, ry3, rw, rh3, 'Twenty four days, and seven years', 'ochre')
    axis = ry3 + 128
    left, right = rx + 84, rx + rw - 84
    out.append(f'<line x1="{left}" y1="{axis}" x2="{right}" y2="{axis}" stroke="{INK}" '
               f'stroke-width="1.6"/>')
    step = (right - left) / (len(RULER) - 1)
    for i, (when, what, colour) in enumerate(RULER):
        x = left + i * step
        out.append(f'<line x1="{x}" y1="{axis - 7}" x2="{x}" y2="{axis + 7}" stroke="{colour}" '
                   f'stroke-width="1.6"/>')
        up = i % 2 == 0
        if up:
            text(x, axis - 34, when, 10.4, colour if colour != MUTE else INK, True, 'middle',
                 family=SERIF)
            rows = wrap(what, 22)
            for j, row in enumerate(rows):
                text(x, axis - 46 - (len(rows) - 1 - j) * 11, row, 8.2, MUTE, False, 'middle')
        else:
            text(x, axis + 30, when, 10.4, colour if colour != MUTE else INK, True, 'middle',
                 family=SERIF)
            rows = wrap(what, 22)
            for j, row in enumerate(rows):
                text(x, axis + 42 + j * 11, row, 8.2, MUTE, False, 'middle')
    text(rx + 16, ry3 + 216, 'The Award was made by a Prime Minister, answered by a fast, and '
                             'amended by a pact he had not signed.', 9.4, RED, True, family=SERIF)
    text(rx + 16, ry3 + 232, 'The seats of 1937 were the Pact\u2019s seats, which is why the '
                             'device, not the Award, reached 1950.', 9.2, MUTE, italic=True)

    # ------------------------------------------------------------------ F. rails
    sx, sw = colx(0, 12)
    sy = 1170
    out.append(f'<line x1="{sx}" y1="{sy - 16}" x2="{sx + sw}" y2="{sy - 16}" stroke="{RULE}"/>')
    for i, rail in enumerate(RAILS):
        text(sx, sy + i * 22, rail, 13, INK, False, family=SERIF)

    # ------------------------------------------------------------------ G. glossary
    hx, hw = colx(0, 7)
    hy, hh = 1236, 340
    panel(hx, hy, hw, hh, 'Terms to use', 'paper')
    ty2 = hy + 52
    for term, gloss in TERMS:
        text(hx + 16, ty2, term, 9.8, INK, True)
        text(hx + 168, ty2, f'({gloss})', 9.2, MUTE)
        ty2 += 29
    out.append(f'<line x1="{hx + 12}" y1="{hy + hh - 76}" x2="{hx + hw - 12}" '
               f'y2="{hy + hh - 76}" stroke="{RULE}"/>')
    lines(hx + 16, hy + hh - 56, [
        'Term, bracket, consequence: a reserved seat creates a claim on the whole',
        'electorate, a separate seat creates a bloc that answers only its own.'], 9.2, INK, 14)

    # ------------------------------------------------------------------ H. answer box
    ix, iw = colx(7, 5)
    iy, ih = 1236, 340
    out.append(f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" fill="{R.TINTS["ink"]}"/>')
    text(ix + 14, iy + 20, 'WRITE THIS: FIFTEEN MARKS', 11, '#f4ecd6', True)
    out.append(f'<line x1="{ix}" y1="{iy + 26}" x2="{ix + iw}" y2="{iy + 26}" '
               f'stroke="#6a655c"/>')
    text(ix + 16, iy + 46, '15 marks \u00b7 250 words \u00b7 one diagram', 8.8, '#e6dcc4')
    ry5 = iy + 74
    for part, content, words, marks in ANSWER:
        text(ix + 16, ry5, part, 8.4, '#c9bda4', True)
        text(ix + 92, ry5, words, 8.4, '#a89c84')
        for j, row in enumerate(wrap(content, 58)):
            text(ix + 16, ry5 + 13 + j * 11, row, 8.8, '#fdfcf8')
        text(ix + iw - 16, ry5 + 13, marks, 10, '#f4ecd6', True, 'end')
        ry5 += 50
    out.append(f'<line x1="{ix + 16}" y1="{iy + ih - 30}" x2="{ix + iw - 16}" '
               f'y2="{iy + ih - 30}" stroke="#6a655c"/>')
    text(ix + 16, iy + ih - 14, 'total', 8.4, '#c9bda4', True)
    text(ix + 92, iy + ih - 14, '250 words, one diagram', 8.4, '#a89c84')
    text(ix + iw - 16, iy + ih - 14, '15', 10, '#f4ecd6', True, 'end')

    # ------------------------------------------------------------------ I. source strip
    out.append(f'<line x1="{M}" y1="1642" x2="{W - M}" y2="1642" stroke="{RULE}"/>')
    text(M, 1662, 'Section 3.12. No generated lettering, no generated image.', 8.8, MUTE)
    text(M, 1678, '\u2021 marks a fact carried from outside the supplied papers, as in the '
                  'station.', 8.8, MUTE)
    text(W - M, 1662, 'ledger, tile, fork, matrix, ruler', 8.8, MUTE, False, 'end')
    text(W - M, 1678, 'read in a Z: the Pact, the numbers, the swap, the two devices, the dates',
         8.8, MUTE, False, 'end')

    out.append('</svg>')
    return '\n'.join(out)


CHAPTER = os.path.join(ROOT, 'polity', 'book', 'src', '01c-crown-and-transfer.html')
OPEN = '<figure class="fig page"'
CLOSE = '</figure>'


def embed(svg):
    """Put the finished page back into the station that shows it, and count the result."""
    src = open(CHAPTER, encoding='utf-8').read()
    i = src.index('<h2 id="p3-s12"')
    j = src.index(OPEN, i)
    k = src.index(CLOSE, j) + len(CLOSE)
    figure = (OPEN + ' data-plan="the Pact as signed · the numbers · award to pact · two ways '
              'to protect a minority · twenty four days">\n' + svg + '\n'
              + src[src.index('<figcaption>', j):k] + '\n')
    out = src[:j] + figure + src[k:]
    open(CHAPTER, 'w', encoding='utf-8').write(out)
    return out.count(OPEN)


def main(argv):
    svg = build()
    if '--svg' in argv:
        print(svg)
        return 0
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, 'w', encoding='utf-8') as fh:
        fh.write(svg)
    print(f'written {DEST}, {len(svg)} bytes, {svg.count("<text")} labels')
    if '--embed' in argv:
        print(f'embedded, {embed(svg)} page figure(s) in the chapter')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
