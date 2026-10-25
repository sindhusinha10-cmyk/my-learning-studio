#!/usr/bin/env python3
"""The 1773 plate: six pillars, before and after, with every number that moved.

Audit prototype. This is the answer to the complaint that the figure detail is
bad. The old board showed two columns of prose under the words "before" and
"after". This plate shows, pillar by pillar, the value that stood in 1772 with a
line struck through it, the value that replaced it, whether the pillar was added
to, tightened, left alone or taken away, and the year in which that pillar moves
next.

Every label is measured as it is placed; a collision prints to stderr and the
plate is not to be used until it is cleared.
"""
import os

INK = '#23211e'
MUTE = '#6f675c'
RULE = '#d8cfbe'
PAPER = '#fdfcf8'
BAND = '#f4efe3'
FONT = "DejaVu Sans,Verdana,sans-serif"
SERIF = "Georgia,DejaVu Serif,Palatino,serif"
C = {'added': '#3e5a4c', 'tight': '#33475b', 'same': '#6f675c', 'gone': '#74383c',
     'gold': '#8b7434', 'amber': '#96603f'}
TINT = {'added': '#e9eee9', 'tight': '#eceef1', 'same': '#edebe6', 'gone': '#f1e5e5'}

HERE = os.path.dirname(os.path.abspath(__file__))
BOXES = []


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def tw(s, size, bold=False):
    return len(s) * size * (0.612 if bold else 0.556)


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


def text(x, y, s, size=9.6, fill=INK, bold=False, anchor='start', serif=False,
         spacing=None, track=True):
    w = tw(s, size, bold) + (len(s) * size * 0.02 if spacing else 0)
    x0 = x - (w / 2 if anchor == 'middle' else w if anchor == 'end' else 0)
    if track and s.strip():
        for (bx, by, bw, bh, bs) in BOXES:
            if (x0 < bx + bw - 1.5 and x0 + w > bx + 1.5
                    and y - size * 0.76 < by + 1.5 and y + size * 0.22 > by - bh + 1.5):
                print(f'COLLISION: "{bs[:30]}" with "{s[:30]}"', flush=True)
        BOXES.append((x0, y, w, size, s))
    fam = SERIF if serif else FONT
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    b = ' font-weight="600"' if bold else ''
    sp = f' letter-spacing="{spacing}"' if spacing else ''
    return (f'<text x="{x:g}" y="{y:g}" font-family="{fam}" font-size="{size:g}"'
            f' fill="{fill}"{b}{a}{sp}>{esc(s)}</text>')


def rule(x1, y1, x2, y2, stroke=RULE, w=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" '
            f'stroke="{stroke}" stroke-width="{w}"{d}/>')


def chip(x, y, label, kind, struck=False, size=8.8):
    """A small tag. Struck through when it is the value that was taken away."""
    w = tw(label, size, True) + 16
    h = 15.0
    o = [f'<rect x="{x:g}" y="{y - h + 3.6:g}" width="{w:.1f}" height="{h:g}" rx="2" '
         f'fill="{TINT[kind]}" stroke="{C[kind]}" stroke-width="0.9"/>']
    o.append(text(x + 8, y - 0.4, label, size, C[kind], True, track=False))
    if struck:
        o.append(rule(x + 6, y - 3.0, x + 8 + tw(label, size, True), y - 3.0, C['gone'], 1.4))
    return ''.join(o), w


# --------------------------------------------------------------------- the data
ROWS = [
    dict(tag='P1', name='Trade and commerce', sub='the monopoly',
         before=['A monopoly of eastern trade, renewed', 'by charter. Private trade by the', "Company's own servants tolerated."],
         old='private trade: allowed',
         after=['Servants barred from private trade,', 'from gifts, and from agency.'],
         new='private trade: banned',
         status='TIGHTENED',
         nxt=['1813 the monopoly ends, except', 'tea and the China trade']),
    dict(tag='P2', name='Home government', sub='who directs',
         before=['Parliament licensed the charter.', 'It did not direct the Company.'],
         old='reports to Parliament: none',
         after=['Directors report revenue, civil and', 'military affairs to the Treasury.', 'The Crown approves the Governor-General.'],
         new='reports: annual',
         status='ADDED',
         nxt=['1784 the Board of Control', '1858 the Secretary of State']),
    dict(tag='P3', name='Executive council', sub='the arithmetic',
         before=['A Governor at Fort William.', 'Three presidencies answer to London,', 'not to each other.'],
         old='council seats: 0',
         after=['Governor-General with a council of', 'four. The majority decides; he has', 'a casting vote, not a veto.'],
         new='council seats: 4 + 1',
         status='ADDED',
         nxt=['1786 the override', '1833 the Law Member']),
    dict(tag='P4', name='Legislature and franchise', sub='the room and the vote',
         before=['Three presidencies legislate for', 'themselves. No Indian sits in any', 'chamber. There is no electorate.'],
         old='electorate: none',
         after=['Bombay and Madras made subordinate', 'to Bengal for war and treaty. The', 'room and the vote are untouched.'],
         new='electorate: none',
         status='UNTOUCHED',
         nxt=['1861 nominated Indians', '1892 indirect election', '1909 separate electorates']),
    dict(tag='P5', name='Revenue and audit', sub='the purse',
         before=['Diwani revenue collected with no', 'outside audit, and a dividend paid', 'on a treasury nobody examined.'],
         old='dividend cap: none',
         after=['Loan of 1.4 million pounds at 4 per', 'cent. Dividend capped at 6 per cent', 'until the loan is repaid.'],
         new='dividend cap: 6%',
         status='TIGHTENED',
         nxt=['1793 Home Charges loaded', "1858 audit under the Secretary of State"]),
    dict(tag='P6', name='Judicature', sub='the law',
         before=["The Company's own courts only.", "No King's court in Bengal."],
         old='royal judges: 0',
         after=['Supreme Court at Calcutta, 1774: one', 'Chief Justice and three judges, with', 'appeal above 1,000 pagodas.'],
         new='royal judges: 4',
         status='ADDED',
         nxt=['1781 revenue exempted', '1861 High Courts', '1937 Federal Court']),
]

COLS = [(24, 146, 'THE PILLAR'), (182, 300, '1772 · WHAT STOOD BEFORE THE ACT'),
        (494, 46, ''), (548, 232, '1773 · WHAT THE ACT PUT IN ITS PLACE'),
        (792, 164, 'WHEN THIS PILLAR MOVES NEXT')]
ROW_H = 100


def build():
    o = []
    W, H = 980, 872
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}" '
             f'role="img" aria-label="The Regulating Act 1773 shown pillar by pillar: the value that stood in 1772 '
             f'struck through, the value the Act put in its place, the status of each pillar, and the year each pillar '
             f'moves next">')
    o.append(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')

    # ------------------------------------------------------------------ header
    o.append(text(24, 36, 'The Regulating Act, 1773 · six pillars, and the number that moved in each', 16.5, INK, True, serif=True))
    o.append(text(24, 58, 'Read one row across: what stood in 1772, struck through, and what the Act put in its place.', 10.4, MUTE))
    o.append(text(24, 73, 'Royal assent 10 June 1773. The court this Act creates opens the year after, in 1774.', 10.4, MUTE))

    # legend
    for idx, (kind, label) in enumerate((('added', 'ADDED'), ('tight', 'TIGHTENED'),
                                         ('same', 'UNTOUCHED'), ('gone', 'TAKEN AWAY OR REMOVED'))):
        lx = 706 + (idx % 2) * 126
        ly = 54 + (idx // 2) * 15
        o.append(f'<rect x="{lx}" y="{ly - 8}" width="9" height="9" fill="{C[kind]}"/>')
        o.append(text(lx + 13, ly, label, 8.4, MUTE, True, track=False))
    o.append(rule(24, 84, 956, 84, RULE, 1))

    # ---------------------------------------------------------- column headers
    for x, w, label in COLS:
        if label:
            o.append(text(x, 100, label, 8.4, MUTE, True, spacing='0.6'))
    o.append(rule(24, 108, 956, 108, RULE, 1))

    # -------------------------------------------------------------- the rows
    y0 = 116
    for i, r in enumerate(ROWS):
        top = y0 + i * ROW_H
        if i % 2:
            o.append(f'<rect x="24" y="{top}" width="932" height="{ROW_H}" fill="#faf8f2"/>')
        o.append(rule(24, top + ROW_H, 956, top + ROW_H, RULE, 0.8))

        # pillar cell
        o.append(text(24, top + 20, r['tag'], 8.6, C['amber'], True, spacing='0.6'))
        name_lines = wrap(r['name'], 11, 140, True)
        for j, ln in enumerate(name_lines):
            o.append(text(24, top + 34 + j * 13, ln, 11, INK, True))
        o.append(text(24, top + 34 + len(name_lines) * 13 + 2, r['sub'], 8.8, MUTE))

        # before cell
        for j, ln in enumerate(r['before']):
            o.append(text(182, top + 20 + j * 12.2, ln, 9.4, '#4a463e'))
        changed = r['old'] != r['new']
        old_svg, _ = chip(182, top + 74, r['old'], 'gone' if changed else 'same', struck=changed)
        o.append(old_svg)

        # arrow
        ax = 462
        st = r['status']
        key = {'ADDED': 'added', 'TIGHTENED': 'tight', 'UNTOUCHED': 'same', 'TAKEN AWAY': 'gone'}[st]
        o.append(f'<path d="M{ax} {top + 40} L{ax + 26} {top + 40}" stroke="{C[key]}" stroke-width="1.6" marker-end="url(#ar)"/>')
        if i == 0:
            o.append('<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
                     f'<path d="M0 0 L10 5 L0 10 z" fill="{C["tight"]}"/></marker></defs>')
        o.append(f'<rect x="{ax - 14}" y="{top + 50}" width="62" height="15" rx="2" fill="{TINT[key]}" stroke="{C[key]}" stroke-width="0.9"/>')
        o.append(text(ax + 17, top + 61, st, 7.6, C[key], True, 'middle', track=False))

        # after cell
        for j, ln in enumerate(r['after']):
            o.append(text(548, top + 20 + j * 12.2, ln, 9.4, INK, j == 2 and False))
        new_svg, _ = chip(548, top + 74, r['new'], key)
        o.append(new_svg)

        # next cell
        for j, ln in enumerate([x for chunk in r['nxt'] for x in wrap(chunk, 8.8, 156)]):
            o.append(text(792, top + 22 + j * 11.6, ln, 8.8, MUTE))
        if r['status'] == 'UNTOUCHED':
            o.append(text(792, top + 78, 'no change of any kind', 8.4, C['same'], True))

    # ------------------------------------------------------- the removed bands
    band = y0 + 6 * ROW_H + 8
    o.append(f'<rect x="24" y="{band}" width="932" height="46" fill="{TINT["gone"]}" stroke="{C["gone"]}"/>')
    o.append(text(36, band + 18, 'TAKEN AWAY OUTRIGHT', 8.8, C['gone'], True, spacing='0.7'))
    o.append(text(36, band + 33, 'The right of Bombay and Madras to make war or treaty on their own. That is the whole of the removal. '
                                 'The Company kept the diwani, the trade and the patronage.', 9.6, INK))

    band2 = band + 54
    o.append(f'<rect x="24" y="{band2}" width="932" height="46" fill="{TINT["added"]}" stroke="{C["added"]}"/>')
    o.append(text(36, band2 + 18, 'ADDED, AND NOBODY IN THE DEBATE ASKED FOR IT', 8.8, C['added'], True, spacing='0.7'))
    o.append(text(36, band2 + 33, 'The tea clause: the Company may ship its tea to America free of the British duty, which is the clause that reaches Boston '
                                 'in December and returns as the Coercive Acts.', 9.6, INK))

    o.append(rule(24, 852, 956, 852, RULE, 1))
    o.append(text(24, 866, 'Sources: 13 Geo. III c. 63 as printed; the letters patent of 26 March 1774; M. Laxmikanth, Indian Polity, 8th edition, chapter 1.', 8.2, MUTE))
    o.append('</svg>')
    return '\n'.join(o)


if __name__ == '__main__':
    BOXES.clear()
    svg = build()
    p = os.path.join(HERE, 'delta-1773.svg')
    open(p, 'w').write(svg)
    print(p, len(svg), 'bytes')
