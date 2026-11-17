#!/usr/bin/env python3
"""Build page-lag.svg: six pressures, the instrument each produced, and the lag.

Source: station 3.6, table 'Movements outside the councils, and the instrument each one
touched'. Every cell in this drawing is a fact from that table; nothing is added.

    python3 build_page_lag.py          # writes page-lag.svg beside this file
"""
import os

W, H = 1240, 1754
M = 36
INK = '#12161a'
MUTE = '#5b6570'
RULE = '#c9d0d6'
RED = '#8c1c13'
BLUE = '#123a5c'
PALE = '#f2f4f6'

ROWS = [
    # movement, years, what it produced, lag in years (None = nothing produced), tag
    ('Pilgrim tax agitation', '1805 to 1840', 'Act X of 1840', 35, 'indirect'),
    ('Indigo refusal, Bengal', '1859 to 1860', 'Indigo Commission; notification, November 1860', 1, 'indirect'),
    ('Pabna agrarian leagues', '1873', 'Bengal Tenancy Act 1885', 12, 'indirect'),
    ('Deccan riots', '1875', "Deccan Agriculturists' Relief Act 1879", 4, 'indirect'),
    ('Khilafat and non-cooperation', '1919 to 1922', 'No instrument. Withdrawn by its own leaders, 12 February 1922', None, 'direct'),
    ('Vaikom satyagraha', '1924 to 1925', 'Roads opened 1925 and 1928; Temple Entry Proclamation 1936', 12, 'indirect'),
]


def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def wrap(text, limit):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if len(t) <= limit:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
           f'viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Helvetica, Arial, sans-serif">']
    out.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')

    # header
    out.append(f'<rect x="{M}" y="{M}" width="{W - 2 * M}" height="96" fill="{PALE}"/>')
    out.append(f'<text x="{M + 18}" y="{M + 38}" font-size="25" font-weight="bold" fill="{INK}">'
               'Six pressures from outside the councils, and what each produced</text>')
    out.append(f'<text x="{M + 18}" y="{M + 66}" font-size="14" fill="{MUTE}">'
               'The lag is the finding. A movement rarely gets a statute in the year it acts.</text>')
    out.append(f'<text x="{M + 18}" y="{M + 86}" font-size="12" fill="{MUTE}">'
               'Station 3.6. Every cell from the chapter table. Years are the start of the movement to the instrument.</text>')

    # legend, printed once
    out.append(f'<text x="{M}" y="{M + 96 + 16}" font-size="11" fill="{MUTE}">'
               'dot: the movement acts   arrowhead: the instrument arrives   label: the lag in years</text>')

    top = M + 96 + 28
    row_h = 150
    for i, (name, years, produced, lag, tag) in enumerate(ROWS):
        y = top + i * row_h
        out.append(f'<rect x="{M}" y="{y}" width="{W - 2 * M}" height="{row_h - 12}" '
                   f'fill="none" stroke="{RULE}" stroke-width="1"/>')
        # left: name and years
        out.append(f'<text x="{M + 16}" y="{y + 34}" font-size="17" font-weight="bold" fill="{INK}">'
                   f'{esc(name)}</text>')
        out.append(f'<text x="{M + 16}" y="{y + 58}" font-size="13" fill="{MUTE}">{esc(years)}</text>')
        if tag == 'direct':
            out.append(f'<text x="{M + 16}" y="{y + 82}" font-size="11" fill="{RED}">'
                       'the only direct entry in the table</text>')

        # middle: the arrow carrying the lag
        ax0, ax1, ay = M + 330, M + 760, y + 46
        if lag is None:
            out.append(f'<path d="M {ax0} {ay} L {ax1} {ay}" stroke="{RED}" stroke-width="3" '
                       'stroke-dasharray="14 9"/>')
            out.append(f'<path d="M {ax1 - 16} {ay - 9} L {ax1} {ay} L {ax1 - 16} {ay + 9}" '
                       f'fill="none" stroke="{RED}" stroke-width="3"/>')
            out.append(f'<text x="{(ax0 + ax1) / 2}" y="{ay - 14}" font-size="14" font-weight="bold" '
                       f'text-anchor="middle" fill="{RED}">arrow cut</text>')
        else:
            out.append(f'<path d="M {ax0} {ay} L {ax1} {ay}" stroke="{BLUE}" stroke-width="3"/>')
            out.append(f'<path d="M {ax1 - 16} {ay - 9} L {ax1} {ay} L {ax1 - 16} {ay + 9}" '
                       f'fill="none" stroke="{BLUE}" stroke-width="3"/>')
            out.append(f'<circle cx="{ax0}" cy="{ay}" r="5" fill="{BLUE}"/>')
            out.append(f'<rect x="{(ax0 + ax1) / 2 - 44}" y="{ay - 40}" width="88" height="26" '
                       f'fill="#ffffff" stroke="{BLUE}" stroke-width="1"/>')
            unit = 'year' if lag == 1 else 'years'
            out.append(f'<text x="{(ax0 + ax1) / 2}" y="{ay - 22}" font-size="15" font-weight="bold" '
                       f'text-anchor="middle" fill="{BLUE}">{lag} {unit}</text>')
            pass

        # right: what it produced
        px = M + 790
        for j, line in enumerate(wrap(produced, 34)):
            colour = RED if lag is None else INK
            weight = 'bold' if j == 0 else 'normal'
            out.append(f'<text x="{px}" y="{y + 40 + j * 22}" font-size="15" font-weight="{weight}" '
                       f'fill="{colour}">{esc(line)}</text>')

    # organisations, one row each, so no label can collide with another
    ORGS = [('Sannyasi and Fakir resistance', 1763), ('Indian Association', 1876),
            ('Servants of India Society', 1905), ('Bhikaiji Cama at Stuttgart', 1907),
            ('Ghadar party', 1913), ('All India Hindu Sabha', 1915), ('Justice Party', 1916),
            ('All India Trade Union Congress', 1920), ('Communist Party of India', 1925),
            ('Kakori', 1925), ('Congress Socialist Party', 1934), ('Forward Bloc', 1939)]
    oy = top + 6 * row_h + 8
    band_h = 452
    out.append(f'<rect x="{M}" y="{oy}" width="{W - 2 * M}" height="{band_h}" fill="none" stroke="{RULE}"/>')
    out.append(f'<text x="{M + 18}" y="{oy + 32}" font-size="18" font-weight="bold" fill="{INK}">'
               'Twelve organisations, and the year each appears in the record</text>')
    out.append(f'<text x="{M + 18}" y="{oy + 54}" font-size="12" fill="{MUTE}">'
               'The movement register of 3.6, one row per entry, placed against the same scale.</text>')
    gx0, gx1 = M + 360, W - M - 120
    gy0 = oy + 78
    def sx(year):
        return gx0 + (year - 1760) * (gx1 - gx0) / (1945 - 1760)
    for dec in (1760, 1800, 1850, 1900, 1950):
        if dec > 1945:
            continue
        out.append(f'<path d="M {sx(dec)} {gy0 - 6} L {sx(dec)} {gy0 + len(ORGS) * 29}" stroke="{RULE}" stroke-width="1"/>')
        out.append(f'<text x="{sx(dec)}" y="{oy + band_h - 16}" font-size="11" fill="{MUTE}" '
                   f'text-anchor="middle">{dec}</text>')
    for i, (name, year) in enumerate(ORGS):
        ry = gy0 + 14 + i * 29
        out.append(f'<text x="{M + 18}" y="{ry + 4}" font-size="13" fill="{INK}">{esc(name)}</text>')
        out.append(f'<path d="M {gx0} {ry} L {sx(year)} {ry}" stroke="{RULE}" stroke-width="1"/>')
        out.append(f'<circle cx="{sx(year)}" cy="{ry}" r="4.5" fill="{BLUE}"/>')
        out.append(f'<text x="{sx(year) + 9}" y="{ry + 4}" font-size="12" font-weight="bold" fill="{BLUE}">{year}</text>')

    # the finding band
    by = oy + band_h + 12
    out.append(f'<rect x="{M}" y="{by}" width="{W - 2 * M}" height="180" fill="{PALE}"/>')
    out.append(f'<text x="{M + 18}" y="{by + 32}" font-size="18" font-weight="bold" fill="{INK}">'
               'The four numbers to carry out of this page</text>')
    findings = [
        '35 years from the pilgrim tax agitation to Act X of 1840, the longest lag in the chapter.',
        '4 years from the Deccan riots to relief in 1879, the shortest, because a rent case already existed.',
        '12 years twice: Pabna to the Tenancy Act of 1885, and Vaikom to temple entry in 1936.',
        'None, and only once: 1919 to 1922, withdrawn by its own leadership before anything was drafted.',
    ]
    for j, f in enumerate(findings):
        out.append(f'<text x="{M + 18}" y="{by + 62 + j * 22}" font-size="13" fill="{INK}">'
                   f'{esc(f)}</text>')

    # foot
    out.append(f'<text x="{M}" y="{H - 26}" font-size="11" fill="{MUTE}">'
               'Chapter 01, station 3.6. Drawn from the station table, no external figure.</text>')
    out.append('</svg>')

    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page-lag.svg')
    open(path, 'w', encoding='utf-8').write('\n'.join(out))
    print('written', path)


if __name__ == '__main__':
    main()
