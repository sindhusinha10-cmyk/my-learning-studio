#!/usr/bin/env python3
"""The first conversion page: section 3.13, the Government of India Act of 1935.

One portrait page of panels that replaces the station's prose. The grammar is the
one in `polity/prompts/ch01-page-system.md`, and the drawing helpers are imported,
read only, from the auditor's `build_page_revenue.py` so that two pages can never
disagree about what a panel is. Nothing in `polity/audit/` is edited here.

Every fact on the page is a row of `polity/work/01/42-facts-p3-s13.csv`, and the
CSV is the instrument: a fact with no panel is a fact this page has lost, and the
one cell the station does not settle is printed `to verify` rather than guessed.

    python3 tools/build_page_1935.py          write the SVG
    python3 tools/build_page_1935.py --svg    print it, write nothing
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
panel, text, lines, box, arrow, cell, colx, esc, wrap = (
    R.panel, R.text, R.lines, R.box, R.arrow, R.cell, R.colx, R.esc, R.wrap)

DEST = os.path.join(ROOT, 'polity', 'pages', 'page-1935.svg')

# The denominator is not a guess. polity/audit/CONVERSION-MANIFEST-01.md section 7 reruns
# the allocation by fact density at 60 numbers a page: 27 narrative stations, 959 distinct
# numbers, 29 pages. Section 1's 63 came from words and was retired as the wrong instrument,
# and the 45 that preceded both was never derived at all.
SPREADS = 29

# one fact per cell, twelve words at most, no semicolon: the station's pillar table
MATRIX = [
    ('1 \u00b7 Control in London', 'Secretary of State + Council', 'Council of India, 15 members, abolished, advisers instead', 'modified'),
    ('', '', 'Secretary of State for India and Burma\u2021', ''),
    ('', '', 'Last trace of 1858', ''),
    ('2 \u00b7 Administration in India', 'Viceroy with 3 of 6 Indians', 'Viceroy and council continue', 'unchanged'),
    ('', '', 'Residuary powers and safeguards enlarged', ''),
    ('3 \u00b7 Central legislature', 'Council of State 60 + Assembly 145', 'Federation of provinces and states', 'reconstituted'),
    ('', '', 'Assembly 375: 250 provincial, 125 princely', ''),
    ('', '', 'Council 260: 156 provincial, 104 princely', ''),
    ('', '', 'Lists: 59 federal, 54 provincial', ''),
    ('', '', '36 concurrent', ''),
    ('', '', 'Residuary power to the Viceroy', ''),
    ('', '', 'Dyarchy at the Centre never operated', ''),
    ('4 \u00b7 Provincial legislature', 'Dyarchy since 1921', 'Dyarchy abolished, ministers responsible', 'autonomy'),
    ('', '', 'In force 1937, discontinued 1939', ''),
    ('', '', 'Bicameral in six of eleven', ''),
    ('', '', 'Bengal, Bombay, Madras, Bihar', ''),
    ('', '', 'Assam and the United Provinces', ''),
    ('5 \u00b7 Revenue and franchise', 'About 17,000 central voters', 'Franchise to about 14 per cent', 'widened'),
    ('', '', 'Reserve Bank for currency and credit', ''),
    ('', '', 'A Federal Railway Authority', ''),
    ('', '', 'Auditor-General for both levels', ''),
    ('6 \u00b7 Assessment, other', 'None', 'Federal Court, 1937', 'note'),
    ('', '', 'Three classes of Public Service Commission', ''),
    ('', '', 'Seats reserved for Depressed Classes', ''),
    ('', '', 'Special representation for women and labour', ''),
    ('', '', 'Burma separated', ''),
    ('', '', 'Orissa and Sind created', ''),
    ('', '', 'North-West Frontier Province, December 1931\u2021', ''),
    ('', '', 'eleven provinces in all', ''),
    ('', '', 'Safeguards for minorities', ''),
    ('', '', 'Communal Award seats, 1909 and 1932 kept', ''),
]

TILES = [
    ('321', 'sections and 10 schedules\u2021', 'the longest of its day'),
    ('375', 'Federal Assembly', '250 provincial, 125 princely'),
    ('260', 'Council of State', '156 provincial, 104 princely'),
    ('14%', 'of the population may vote', 'franchise, 1935'),
    ('1,585', 'provincial assembly seats', 'across the eleven provinces'),
    ('3 crore', 'voters at the 1937 polls', 'the Congress won most provinces'),
]

RULER = [
    ('1919', 'dyarchy begins in the provinces', 'the first experiment', OCHRE),
    ('1930', 'the Simon report: abolish dyarchy, federate', 'the commission was boycotted', MUTE),
    ('1935', 'royal assent to this Act', 'the instrument itself', RED),
    ('1937', 'autonomy in force, the first polls', 'Congress ministries in most provinces', GREEN),
    ('1939', 'the ministries resign', 'the Viceroy takes India to war', RED),
    ('1942', 'Quit India', 'the war decides the argument', MUTE),
    ('1946', 'Cabinet Mission, naval mutiny in February', 'transfer becomes the subject', MUTE),
    ('1950', 'repealed by Article 395', '26 January 1950, the Republic', BLUE),
]

LEDGER = [
    ('No bill of rights', 'Part III, Articles 12 to 35'),
    ('No independence', 'the transfer of power, 1947'),
    ('Viceroy: veto, certify supply', 'Articles 352 to 360, emergency'),
    ('Residual power with the Viceroy', 'Article 248, residuary with the Union'),
    ('Bicameral province', 'Article 169, State Legislative Council'),
    ('Reserved seats', 'Articles 330 and 332'),
    ('Franchise', 'Article 326'),
    ('Public Service Commissions', 'Articles 315 to 323'),
    ('Federal Court, 1937', 'the Supreme Court, Articles 124 to 147'),
    ('Auditor-General', 'Comptroller and Auditor-General, 148 to 151'),
    ('Letters Patent High Courts', 'Articles 214 to 216'),
    ('Court of record, contempt', 'Article 215'),
    ('Superintendence below it', 'Article 227'),
    ('Instrument of Instructions', 'the Directive Principles'),
    ('Section 93, governor\u2019s rule', 'Article 356'),
]

TERMS = [
    ('provincial autonomy', 'the province run by ministers answerable to its legislature'),
    ('dyarchy', 'rule by two lists, one with ministers'),
    ('federation', 'a division of powers, centre and units'),
    ('residuary powers', 'whatever the lists leave out'),
    ('accession', 'a prince\u2019s instrument joining his state'),
    ('franchise', 'who is entitled to vote'),
]

ANSWER = [
    ('opening', 'Autonomy granted, federation declined', '30 words', '2'),
    ('instrument', 'Lists, 375, 260, Federal Court', '85 words', '4'),
    ('diagram', 'Dyarchy up, split kept', '45 s, sketch', '2'),
    ('argument', 'Boycott, no consent, princes waited', '105 words', '4'),
    ('close', 'Machinery kept, purposes reversed', '30 words', '3'),
]

RAILS = [
    'The Act gave the provinces autonomy and kept the centre in a Viceroy\u2019s hand.',
    'The federation needed the princes to consent, and consent was never in their interest.',
]


def build():
    """Return the page as an SVG string. Clears the shared buffer first."""
    R.out.clear()
    out = R.out
    out.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
               f'data-kind="page" role="img" aria-label="One page of panels on the '
               f'Government of India Act of 1935: the six pillars against their 1919 baselines, the '
               f'numbers the question turns on, the federation that never met, dyarchy moving up to '
               f'the centre, eight dates from 1919 to 1950, what the Act left out and where each part '
               f'lives in 1950, the terms to use, and the fifteen mark skeleton.">')
    out.append(f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" '
               f'markerHeight="6" orient="auto"><path d="M 0 0 L 10 5 L 0 10 z" '
               f'fill="{MUTE}"/></marker></defs>')
    out.append(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')

    # ------------------------------------------------------------------ header
    text(M, 54, '3.13  The Government of India Act, 1935: the constitution India nearly had',
         20, INK, True, family=SERIF)
    text(M, 78, 'Act 14 of 15, in a sequence that begins at 1773 with the Regulating Act. '
                'Autonomy in the provinces, a federation nobody joined.', 10.5, MUTE)
    text(W - M, 54, f'SPREAD 1 OF {SPREADS}', 9.5, OCHRE, True, 'end')
    text(W - M, 72, 'one page  \u00b7  section 3.13', 9.5, MUTE, False, 'end')
    out.append(f'<line x1="{M}" y1="94" x2="{W - M}" y2="94" stroke="{INK}" stroke-width="1.6"/>')

    # ------------------------------------------------------------------ A. matrix
    ax, aw = colx(0, 8)
    ay, ah = 106, 596
    panel(ax, ay, aw, ah, 'Six pillars, 1935', 'flat')
    cx = [ax + 14, ax + 176, ax + 344, ax + aw - 96]
    for i, heading in enumerate(['PILLAR', '1919 BASELINE', 'WHAT THE ACT DID', 'STATUS']):
        text(cx[i], ay + 44, heading, 8.6, OCHRE, True)
    out.append(f'<line x1="{ax + 10}" y1="{ay + 54}" x2="{ax + aw - 10}" y2="{ay + 54}" '
               f'stroke="{RULE}"/>')
    ry = ay + 72
    for pillar, baseline, did, status in MATRIX:
        if pillar:
            out.append(f'<line x1="{ax + 10}" y1="{ry - 14}" x2="{ax + aw - 10}" '
                       f'y2="{ry - 14}" stroke="{RULE}" stroke-width="0.7"/>')
            text(cx[0], ry, pillar, 9.4, INK, True)
        if baseline:
            text(cx[1], ry, baseline, 8.8, MUTE)
        if did:
            text(cx[2], ry, did, 8.9, INK)
        if status:
            colour = {'modified': OCHRE, 'autonomy': GREEN, 'widened': GREEN,
                      'reconstituted': BLUE, 'unchanged': MUTE, 'note': RED}[status]
            text(cx[3], ry, status, 8.4, colour, True)
        ry += 15
    out.append(f'<line x1="{ax + 10}" y1="{ay + ah - 46}" x2="{ax + aw - 10}" '
               f'y2="{ay + ah - 46}" stroke="{RULE}"/>')
    text(ax + 14, ay + ah - 30, 'Simon report 1930, three Round Tables, White Paper 1933,',
         8.8, OCHRE, True)
    text(ax + 14, ay + ah - 16, 'Joint Select Committee 1934, no Indian body voting.',
         8.8, RED, True)

    # ------------------------------------------------------------------ B. tile
    bx, bw = colx(8, 4)
    by, bh = 106, 580
    panel(bx, by, bw, bh, 'The numbers', 'ochre')
    ty = by + 76
    for big, label, note in TILES:
        text(bx + 16, ty, big, 19, INK, True, family=SERIF)
        text(bx + 150, ty - 2, label, 9.2, INK)
        text(bx + 150, ty + 12, note, 8.4, MUTE, italic=True)
        out.append(f'<line x1="{bx + 12}" y1="{ty + 24}" x2="{bx + bw - 12}" y2="{ty + 24}" '
                   f'stroke="{RULE}" stroke-width="0.7"/>')
        ty += 78
    out.append(f'<line x1="{bx + 12}" y1="{by + bh - 56}" x2="{bx + bw - 12}" '
               f'y2="{by + bh - 56}" stroke="{RULE}"/>')
    text(bx + 16, by + bh - 34, '151 seats reserved for Depressed Classes',
         9.2, INK, True)
    text(bx + 16, by + bh - 18, 'under the Poona Pact, 1932.', 8.6, MUTE)

    # ------------------------------------------------------------------ C. fork
    fx, fw = colx(0, 6)
    fy, fh = 712, 300
    panel(fx, fy, fw, fh, 'The federation that never met', 'blue')
    box(fx + 14, fy + 36, fw - 28, 32, 'ALL INDIA FEDERATION', None, 'paper', INK, 9.5)
    text(fx + fw / 2, fy + 80, 'half the seats in states had to accede', 8.8, MUTE,
         False, 'middle')
    arrow(fx + fw / 2, fy + 86, fx + fw / 2, fy + 100)
    out.append(f'<line x1="{fx + fw * 0.27}" y1="{fy + 100}" x2="{fx + fw * 0.73}" '
               f'y2="{fy + 100}" stroke="{MUTE}"/>')
    arrow(fx + fw * 0.27, fy + 100, fx + fw * 0.27, fy + 114)
    arrow(fx + fw * 0.73, fy + 100, fx + fw * 0.73, fy + 114)
    box(fx + 14, fy + 114, fw * 0.44, 44, 'PROVINCES', 'asked, and named in 1950', 'green')
    box(fx + fw * 0.52, fy + 114, fw * 0.44, 44, 'PRINCELY STATES', 'accession, and consent', 'red')
    lines(fx + 16, fy + 178, [
        'A prince weighed autonomy at home against staying out with his',
        'sovereignty whole, at no cost. All could wait, none had to refuse.'],
        9.2, INK, 13)
    text(fx + 16, fy + 222, 'due to be inaugurated:', 9.2, MUTE)
    text(fx + 134, fy + 222, 'to verify', 9.6, RED, True)
    text(fx + 16, fy + 238, 'no date is given.',
         8.8, MUTE, italic=True)
    out.append(f'<line x1="{fx + 14}" y1="{fy + 248}" x2="{fx + fw - 14}" y2="{fy + 248}" '
               f'stroke="{RULE}"/>')
    lines(fx + 16, fy + 258, [
        '1950 named the states in the First Schedule, asking nobody;',
        'Article 3: Parliament changes a state by law.'],
        9.2, BLUE, 14)
    text(fx + 16, fy + fh - 12, 'Federation by consent against a Union by accession.',
         9.2, BLUE, True, family=SERIF)

    # ------------------------------------------------------------------ D. ladder
    lx, lw = colx(6, 6)
    ly, lh = 712, 300
    panel(lx, ly, lw, lh, 'Dyarchy moves up', 'green')
    lines(lx + 16, ly + 44, [
        'In 1919 the province held responsibility without the purse; in 1935 it',
        'held both, and the centre took the split that had failed one level down.',
        'Never tried; it could not have worked.'],
        9.2, INK, 13)
    arrow(lx + lw / 2, ly + 206, lx + lw / 2, ly + 186, MUTE)
    rungs = [
        ('1935', 'CENTRE', 'reserved and transferred', 'never operated', RED),
        ('1937', 'PROVINCE', 'autonomy, with the money', 'ministers responsible', GREEN),
        ('1919', 'PROVINCE', 'responsibility without money', 'the first milestone', OCHRE),
    ]
    ry2 = ly + 262
    for year, where, what, note, colour in rungs:
        out.append(f'<rect x="{lx + 14}" y="{ry2 - 34}" width="{lw - 28}" height="46" '
                   f'fill="{R.TINTS["paper"]}" stroke="{colour}" stroke-width="1.2"/>')
        text(lx + 26, ry2 - 12, year, 13, colour, True, family=SERIF)
        text(lx + 84, ry2 - 16, where, 8.6, MUTE, True)
        text(lx + 84, ry2 - 3, what, 9.4, INK)
        text(lx + lw - 24, ry2 + 8, note, 8.4, colour, False, 'end')
        ry2 -= 66
    text(lx + 16, ly + lh - 10, 'A second milestone towards responsible government.',
         9.2, GREEN, True, family=SERIF)

    # ------------------------------------------------------------------ E. ruler
    rx, rw = colx(0, 6)
    ry3, rh3 = 1022, 300
    panel(rx, ry3, rw, rh3, 'Eight dates, 1919 to 1950', 'ochre')
    axis = rx + 62
    out.append(f'<line x1="{axis}" y1="{ry3 + 36}" x2="{axis}" y2="{ry3 + 226}" '
               f'stroke="{INK}" stroke-width="1.6"/>')
    row = ry3 + 48
    for year, what, note, colour in RULER:
        out.append(f'<line x1="{axis - 7}" y1="{row - 4}" x2="{axis + 7}" y2="{row - 4}" '
                   f'stroke="{colour}" stroke-width="1.6"/>')
        text(axis - 14, row, year, 11, colour if colour != MUTE else INK, True, 'end',
             family=SERIF)
        text(axis + 16, row - 1, what, 9.2, INK)
        text(axis + 16, row + 11, note, 8.4, colour if colour != MUTE else MUTE, italic=True)
        row += 24
    text(rx + 16, ry3 + 252, 'Responsible government below and none above: a contradiction',
         9.4, RED, True, family=SERIF)
    text(rx + 16, ry3 + 268, 'the ministries resigned when the Viceroy took India to war.',
         9.4, RED, True, family=SERIF)

    # ------------------------------------------------------------------ F. ledger
    gx, gw = colx(6, 6)
    gy, gh = 1022, 300
    panel(gx, gy, gw, gh, 'Contained, and not', 'red')
    text(gx + 16, gy + 44, 'WHAT THE ACT LEFT OUT', 8.4, OCHRE, True)
    text(gx + 268, gy + 44, 'WHERE IT LIVES IN 1950', 8.4, OCHRE, True)
    out.append(f'<line x1="{gx + 12}" y1="{gy + 52}" x2="{gx + gw - 12}" y2="{gy + 52}" '
               f'stroke="{RULE}"/>')
    ry4 = gy + 68
    for left_text, right_text in LEDGER:
        cell(gx + 16, ry4, 236, left_text, 8.6, 10, RED)
        arrow(gx + 256, ry4 - 4, gx + 266, ry4 - 4, RULE)
        cell(gx + 272, ry4, 268, right_text, 8.6, 10)
        ry4 += 15
    text(gx + 16, gy + gh - 8, 'Both absences supplied by the Constituent Assembly.',
         9, RED, True, family=SERIF)

    # ------------------------------------------------------------------ G. rails
    sx, sw = colx(0, 12)
    sy = 1334
    out.append(f'<line x1="{sx}" y1="{sy - 14}" x2="{sx + sw}" y2="{sy - 14}" stroke="{RULE}"/>')
    for i, rail in enumerate(RAILS):
        text(sx, sy + i * 22, rail, 13, INK, False, family=SERIF)

    # ------------------------------------------------------------------ H. glossary
    hx, hw = colx(0, 7)
    hy, hh = 1372, 248
    panel(hx, hy, hw, hh, 'Terms to use', 'paper')
    ty2 = hy + 52
    for term, gloss in TERMS:
        text(hx + 16, ty2, term, 9.8, INK, True)
        text(hx + 168, ty2, f'({gloss})', 9.2, MUTE)
        ty2 += 28
    out.append(f'<line x1="{hx + 12}" y1="{hy + hh - 52}" x2="{hx + hw - 12}" '
               f'y2="{hy + hh - 52}" stroke="{RULE}"/>')
    text(hx + 16, hy + hh - 20, 'Term, bracket, consequence: the sentence in the hall.',
         9.2, INK, True, family=SERIF)

    # ------------------------------------------------------------------ I. answer box
    ix, iw = colx(7, 5)
    iy, ih = 1372, 248
    out.append(f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" fill="{R.TINTS["ink"]}"/>')
    text(ix + 14, iy + 20, 'WRITE THIS: FIFTEEN MARKS', 11, '#f4ecd6', True)
    out.append(f'<line x1="{ix}" y1="{iy + 26}" x2="{ix + iw}" y2="{iy + 26}" '
               f'stroke="#6a655c"/>')
    text(ix + 16, iy + 46, '15 marks \u00b7 250 words \u00b7 one diagram', 8.8, '#e6dcc4')
    ry5 = iy + 68
    for part, content, words, marks in ANSWER:
        text(ix + 16, ry5, part, 8.4, '#c9bda4', True)
        text(ix + 92, ry5, words, 8.4, '#a89c84')
        text(ix + 16, ry5 + 14, content, 9.2, '#fdfcf8')
        text(ix + iw - 16, ry5 + 14, marks, 10, '#f4ecd6', True, 'end')
        out.append(f'<line x1="{ix + 16}" y1="{ry5 + 22}" x2="{ix + iw - 16}" y2="{ry5 + 22}" '
                   f'stroke="#57534c" stroke-width="0.8"/>')
        ry5 += 30
    text(ix + 16, iy + ih - 28, 'total', 8.4, '#c9bda4', True)
    text(ix + 92, iy + ih - 28, '250 words, one diagram', 8.4, '#a89c84')
    text(ix + iw - 16, iy + ih - 28, '15', 10, '#f4ecd6', True, 'end')

    # ------------------------------------------------------------------ J. source strip
    out.append(f'<line x1="{M}" y1="1642" x2="{W - M}" y2="1642" stroke="{RULE}"/>')
    text(M, 1662, 'Section 3.13. No generated lettering here.', 8.8, MUTE)
    text(M, 1678, '\u2021 outside the supplied papers. One cell to verify.',
         8.8, MUTE)
    text(W - M, 1662, 'matrix, tile, fork, ladder, ruler, ledger', 8.8, MUTE, False, 'end')
    text(W - M, 1678, 'read in a Z: pillars, numbers, federation, dyarchy, dates, ledger',
         8.8, MUTE, False, 'end')

    out.append('</svg>')
    return '\n'.join(out)


CHAPTER = os.path.join(ROOT, 'polity', 'book', 'src', '01c-crown-and-transfer.html')
OPEN = '<figure class="fig page"'
CLOSE = '</figure>'


def embed(svg):
    """Put the finished drawing back into the station that will show it.

    The station holds the page as an inline figure, so the file and the chapter can
    drift apart if the drawing is rebuilt and the chapter is not. This rebuilds the
    figure in place, and refuses to run if the station has no page figure.
    """
    src = open(CHAPTER, encoding='utf-8').read()
    i = src.index('<h2 id="p3-s13"')
    j = src.index(OPEN, i)
    k = src.index(CLOSE, j) + len(CLOSE)
    figure = (OPEN + ' data-plan="six pillars · the numbers · the federation that never met · '
              'dyarchy moves up · eight dates · contained and not · terms to use · the answer">\n'
              + svg + '\n'
              + src[src.index('<figcaption>', j):k] + '\n')
    out = src[:j] + figure + src[k:]
    open(CHAPTER, 'w', encoding='utf-8').write(out)
    return out.count(OPEN + ' data-plan="six pillars')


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
        print(f'embedded in the station, {embed(svg)} page figure(s)')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
