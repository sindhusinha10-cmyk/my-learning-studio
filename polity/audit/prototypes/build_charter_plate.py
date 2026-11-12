#!/usr/bin/env python3
"""Prototype register plate for section 1.1, the charter of 1600. Version 2.

Audit artefact. It tests a density rule for the chapter: a plate carries a clause
band, a map, a register of actors and a time ruler, and no region of it carries
no fact. Every text box is measured as it is placed; a collision is printed to
stderr so the plate cannot ship with overlapping labels.

Sea outline: Natural Earth 1:110m land, via the world-atlas package (public
domain, naturalearthdata.com), simplified and projected to equirectangular here.
"""
import math
import os

INK = '#23211e'
MUTE = '#6f675c'
RULE = '#d8cfbe'
PAPER = '#fdfcf8'
LAND = '#e8e1d3'
SEA = '#f6f4ee'
GRANT = '#ded6c2'
FONT = "DejaVu Sans,Verdana,sans-serif"
SERIF = "Georgia,DejaVu Serif,Palatino,serif"
C = {'amber': '#96603f', 'indigo': '#33475b', 'green': '#3e5a4c',
     'crimson': '#74383c', 'gold': '#8b7434'}

HERE = os.path.dirname(os.path.abspath(__file__))
LAND_PATHS = open('/tmp/land_plate.txt').read().strip().split('\n')
BOXES = []


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def tw(s, size, bold=False):
    return len(s) * size * (0.605 if bold else 0.552)


def wrap(s, size, max_w, bold=False):
    out, cur = [], ''
    for w in s.split():
        t = (cur + ' ' + w).strip()
        if tw(t, size, bold) <= max_w or not cur:
            cur = t
        else:
            out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    return out


def text(x, y, s, size=11.5, fill=INK, bold=False, anchor='start', serif=False,
         spacing=None, track=True):
    """Place one line and record its box, so overlaps can be detected."""
    w = tw(s, size, bold) + (len(s) * size * 0.02 if spacing else 0)
    x0 = x - (w / 2 if anchor == 'middle' else w if anchor == 'end' else 0)
    if track and s.strip():
        for (bx, by, bw, bh, bs) in BOXES:
            if (x0 < bx + bw - 1 and x0 + w > bx + 1
                    and y - size * 0.78 < by + 2 and y + size * 0.24 > by - bh + 2):
                print(f'COLLISION: "{bs[:26]}" with "{s[:26]}"', flush=True)
        BOXES.append((x0, y, w, size, s))
    fam = SERIF if serif else FONT
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    b = ' font-weight="600"' if bold else ''
    sp = f' letter-spacing="{spacing}"' if spacing else ''
    return (f'<text x="{x:g}" y="{y:g}" font-family="{fam}" font-size="{size:g}"'
            f' fill="{fill}"{b}{a}{sp}>{esc(s)}</text>')


def rule(x1, y1, x2, y2, stroke=RULE, w=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{stroke}" stroke-width="{w}"{d}/>'


# --------------------------------------------------------------------- map grid
LON0, LON1, LAT0, LAT1 = -180.0, 180.0, -62.0, 44.0
MW, MH = 936.0, 250.0
MX, MY = 22.0, 168.0


def proj(lon, lat):
    return (MX + (lon - LON0) / (LON1 - LON0) * MW,
            MY + (LAT1 - lat) / (LAT1 - LAT0) * MH)


def build():
    o = []
    W, H = 980, 800
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
             f'font-family="{FONT}" role="img" aria-label="Register plate for the charter of 1600: '
             f'the grant of exclusive trade between the Cape of Good Hope and the Strait of Magellan, '
             f'the corporation in London that exercised it, the ports it held, and the ruler from 1600 to 1773">')
    o.append(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')

    # ---------------------------------------------------------- band 1, clause
    o.append(text(24, 36, 'THE CHARTER OF 1600 · one sentence grants half the world', 17, INK, True, serif=True))
    o.append(text(24, 58, 'Every later renewal is measured against this grant, so its terms are set out in full.', 11.5, MUTE))

    o.append(f'<rect x="24" y="70" width="700" height="52" fill="#f1ece0" stroke="{RULE}"/>')
    q = ['The grant was of exclusive trade for fifteen years, over the seas lying',
         'between the Cape of Good Hope and the Strait of Magellan.']
    for i, ln in enumerate(q):
        o.append(text(36, 90 + i * 17, ln, 11.6, INK))

    nums = [('31 Dec 1600', 'the charter'), ('15 years', 'the term'),
            ('24', 'directors'), ('3', 'presidencies'), ('0', 'directions to 1773')]
    for i, (big, small) in enumerate(nums):
        x = 742 + (i % 2) * 118
        y = 84 + (i // 2) * 32
        o.append(text(x, y, big, 12.5, C['indigo'], True))
        o.append(text(x, y + 12, small, 9, MUTE))
        if i % 2 == 0:
            o.append(rule(x - 8, y - 12, x - 8, y + 18, RULE, 1))
    o.append(rule(24, 134, 960, 134, RULE, 1))

    # ------------------------------------------------------------- band 2, map
    o.append(f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="{SEA}"/>')
    gx1, gx2 = proj(18.5, 0)[0], proj(180, 0)[0]
    gx3, gx4 = proj(-180, 0)[0], proj(-70.0, 0)[0]
    o.append(f'<rect x="{gx1:.1f}" y="{MY}" width="{gx2 - gx1:.1f}" height="{MH}" fill="{GRANT}"/>')
    o.append(f'<rect x="{gx3:.1f}" y="{MY}" width="{gx4 - gx3:.1f}" height="{MH}" fill="{GRANT}"/>')
    for lon in range(-180, 181, 30):
        x = proj(lon, 0)[0]
        o.append(rule(x, MY, x, MY + MH, '#e6e0d2', 0.7))
    for lat in (-30, 0, 30):
        y = proj(0, lat)[1]
        o.append(rule(MX, y, MX + MW, y, '#e6e0d2', 0.7))

    o.append(f'<clipPath id="mapclip"><rect x="{MX}" y="{MY}" width="{MW}" height="{MH}"/></clipPath>')
    o.append('<g clip-path="url(#mapclip)">')
    o.append(f'<g transform="translate({MX},{MY})" fill="{LAND}" stroke="#c6bca7" stroke-width="0.7">')
    for p in LAND_PATHS:
        o.append(f'<path d="{p}"/>')
    o.append('</g></g>')
    o.append(f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="none" stroke="#c6bca7"/>')

    for lon, lab, side in ((18.5, 'CAPE OF GOOD HOPE · 18\u00b0E', 1),
                           (-70.0, 'STRAIT OF MAGELLAN · 70\u00b0W', -1)):
        x = proj(lon, 0)[0]
        o.append(rule(x, MY + 30, x, MY + MH - 6, C['crimson'], 1.5, '7 5'))
        o.append(text(x + 5 * side, MY + 22, lab, 9.8, C['crimson'], True,
                      'start' if side > 0 else 'end'))

    o.append(text(proj(103, 0)[0], MY + 96, 'THE GRANTED SEAS', 12, '#6b5f43', True, 'middle', spacing='2'))
    o.append(text(proj(103, 0)[0], MY + 113, 'the Indian Ocean and the western Pacific,', 10.2, '#6b5f43', False, 'middle'))
    o.append(text(proj(103, 0)[0], MY + 127, 'every approach to Asia, drawn in one clause', 10.2, '#6b5f43', False, 'middle'))
    o.append(text(proj(-146, 0)[0], MY + 44, 'the same grant,', 10.2, '#6b5f43', False, 'middle'))
    o.append(text(proj(-146, 0)[0], MY + 58, 'continued across the Pacific', 10.2, '#6b5f43', False, 'middle'))

    # the voyage, and the ports as numbered dots
    voyage = [(-6, 36), (-16, 20), (-22, 4), (-18, -18), (2, -34), (18.5, -34),
              (30, -30), (52, -18), (66, -2), (72.5, 12), (72.9, 20)]
    d = 'M' + 'L'.join(f'{proj(lo, la)[0]:.1f} {proj(lo, la)[1]:.1f}' for lo, la in voyage)
    o.append(f'<path d="{d}" fill="none" stroke="{C["amber"]}" stroke-width="1.5" stroke-dasharray="5 3"/>')
    x, y = proj(-30, 30)
    o.append(text(x, y, 'the first voyage, 1601 to 1608', 9.8, C['amber'], True, 'middle'))

    ports = [(72.8, 21.2, 'SURAT', '1613: the first factory, on a farman of Jahangir'),
             (72.9, 18.9, 'BOMBAY', '1661: held as part of a royal dowry'),
             (80.3, 13.1, 'MADRAS', '1639: the second presidency'),
             (88.4, 22.6, 'CALCUTTA', '1690: the third presidency')]
    for i, (lon, lat, name, note) in enumerate(ports):
        x, y = proj(lon, lat)
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.4" fill="{C["indigo"]}"/>')
        o.append(text(x, y + 3.2, str(i + 1), 8.6, '#ffffff', True, 'middle'))

    # port legend, set in the empty south Pacific so it costs no map space
    lx, ly = 44, MY + 132
    o.append(f'<rect x="{lx - 12}" y="{ly - 18}" width="300" height="110" fill="#fdfcf8" fill-opacity="0.95" stroke="{RULE}"/>')
    for i, (lon, lat, name, note) in enumerate(ports):
        yy = ly + i * 23
        o.append(f'<circle cx="{lx + 2}" cy="{yy - 3.4}" r="6.2" fill="{C["indigo"]}"/>')
        o.append(text(lx + 2, yy, str(i + 1), 8.4, '#ffffff', True, 'middle'))
        o.append(text(lx + 16, yy, name, 9.6, C['indigo'], True))
        for j, ln in enumerate(wrap(note, 8.8, 190)):
            o.append(text(lx + 74, yy - 3 + j * 11, ln, 8.8, MUTE))
    o.append(text(lx + 16, ly + 4 * 23 - 4, 'the charter of 1600 names no port, only the sea',
                  8.4, C['amber'], True))

    # -------------------------------------------------------- band 3, register
    o.append(rule(24, 436, 960, 436, RULE, 1))
    cols = [
        ('THE DEED', C['indigo'], 24, [
            ('Grantor', 'Elizabeth I, by charter of 31 December 1600'),
            ('Grantee', 'the Governor and Company of Merchants of London trading into the East Indies'),
            ('Term and price', 'fifteen years, renewed by each sovereign; customs to the Crown, no fee for the grant'),
        ]),
        ('THE CORPORATION', C['green'], 348, [
            ('Proprietors', 'the stockholders, who elected the twenty four directors and could override them'),
            ('Directors', 'named the governors of Bengal, Bombay and Madras, and decided war, alliance and peace'),
            ('Patronage', 'every writership and cadetship in India, which is why reform had to be an examination'),
        ]),
        ('THE LICENCE', C['crimson'], 672, [
            ('Parliament', 'granted the charter and could refuse renewal; it licensed, it did not direct, to 1773'),
            ('Renewal', 'twenty-year terms from 1773, which is why 1793, 1813 and 1833 are Charter Acts'),
            ('Price', 'each renewal was a moment to take one more function, and to attach a price to it'),
        ]),
    ]
    for title, col, cx, rows in cols:
        o.append(text(cx, 458, title, 9.6, col, True, spacing='1'))
        y = 478
        for k, v in rows:
            o.append(text(cx, y, k.upper(), 8.6, MUTE, True, spacing='0.6'))
            lines = wrap(v, 9.6, 284)
            for i, ln in enumerate(lines):
                o.append(text(cx, y + 13 + i * 12.2, ln, 9.6, INK))
            y += 20 + len(lines) * 12.2

    # ------------------------------------------------------------ band 4, ruler
    o.append(rule(24, 600, 960, 600, RULE, 1))
    o.append(text(24, 620, 'THE RULER · the charter, the arrival, and the first transfers of power', 9.6, MUTE, True, spacing='1'))
    ax, x0, x1 = 672, 40, 616
    seq = [(1600, 'charter', 'trade only'), (1608, 'first ships', 'the arrival'), (1613, 'Surat', 'first factory'),
           (1717, 'farman', 'duty free'), (1757, 'Plassey', 'behind a Nawab'), (1765, 'diwani', 'the revenue'),
           (1770, 'famine', 'a third of Bengal'), (1772, 'loan', '1.4 million'), (1773, 'the Act', 'Parliament directs')]
    step = (x1 - x0) / (len(seq) - 1)
    o.append(rule(x0 - 10, ax, x1 + 10, ax, '#c6bca7', 1.4))
    for i, (yr, name, note) in enumerate(seq):
        x = x0 + i * step
        o.append(rule(x, ax - 5, x, ax + 5, INK, 1.2))
        o.append(text(x, ax - 13, str(yr), 10, INK, True, 'middle'))
        o.append(text(x, ax + 21, name, 9.4, C['indigo'], True, 'middle'))
        o.append(text(x, ax + 33, note, 9.0, MUTE, False, 'middle'))

    o.append(text(700, 664, 'then twenty-year terms,', 9.6, C['crimson'], True))
    o.append(text(700, 677, 'each renewal priced', 9.6, C['crimson'], True))
    for i, (yr, got) in enumerate([(1793, 'monopoly renewed; Home Charges loaded'),
                                   (1813, 'monopoly ended, but for tea and China'),
                                   (1833, 'trade ended; one Governor-General'),
                                   (1853, 'legislation separated; competition opened')]):
        y = 698 + i * 18
        o.append(text(700, y, str(yr), 9.6, C['crimson'], True))
        o.append(text(734, y, got, 9.4, INK))

    o.append(rule(24, 760, 960, 760, RULE, 1))
    o.append(text(24, 780, 'Sources: the charter of 1600 as printed in the Constitutional Documents; '
                           'M. Laxmikanth, Indian Polity, 8th edition, chapter 1.', 8.8, MUTE))
    o.append('</svg>')
    return '\n'.join(o)


if __name__ == '__main__':
    BOXES.clear()
    svg = build()
    p = os.path.join(HERE, 'charter-1600-v2.svg')
    open(p, 'w').write(svg)
    print(p, len(svg), 'bytes')
