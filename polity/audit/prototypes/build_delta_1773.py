#!/usr/bin/env python3
"""The 1773 plate, version 3: six pillars, and in each one what stood, what was
proposed, what was accepted, and what was refused.

Audit prototype. Two complaints drove this version:

  * the plate showed a change but not the argument, so a reader could not see
    that a proposal had been made and refused;
  * the plate carried an MP slot in an act that did nothing to the province.

So each row now has: the 1772 value struck through, the proposal made in the
bill or the debate, the value the Act accepted, the status of the pillar, the
year it moves next, and where the record says so, the proposal that was refused.

Every label is measured as it is placed; a collision prints to stderr.
"""
import os

INK = '#23211e'
MUTE = '#6f675c'
RULE = '#d8cfbe'
PAPER = '#fdfcf8'
FONT = "DejaVu Sans,Verdana,sans-serif"
SERIF = "Georgia,DejaVu Serif,Palatino,serif"
C = {'added': '#3e5a4c', 'tightened': '#33475b', 'relaxed': '#8b7434',
     'untouched': '#8a8272', 'closed': '#74383c'}
TINT = {'added': '#e9eee9', 'tightened': '#eceef1', 'relaxed': '#f2eddd',
        'untouched': '#f4f1e9', 'closed': '#f1e5e5'}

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


def text(x, y, s, size=9.4, fill=INK, bold=False, anchor='start', serif=False,
         spacing=None, track=True, italic=False):
    w = tw(s, size, bold) + (len(s) * size * 0.02 if spacing else 0)
    x0 = x - (w / 2 if anchor == 'middle' else w if anchor == 'end' else 0)
    if track and s.strip():
        for (bx, by, bw, bh, bs) in BOXES:
            if (x0 < bx + bw - 1.5 and x0 + w > bx + 1.5
                    and y - size * 0.76 < by + 1.5 and y + size * 0.22 > by - bh + 1.5):
                print(f'COLLISION: "{bs[:28]}" with "{s[:28]}"', flush=True)
        BOXES.append((x0, y, w, size, s))
    fam = SERIF if serif else FONT
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    b = ' font-weight="600"' if bold else ''
    sp = f' letter-spacing="{spacing}"' if spacing else ''
    it = ' font-style="italic"' if italic else ''
    return (f'<text x="{x:g}" y="{y:g}" font-family="{fam}" font-size="{size:g}"'
            f' fill="{fill}"{b}{a}{sp}{it}>{esc(s)}</text>')


def rule(x1, y1, x2, y2, stroke=RULE, w=1, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" '
            f'stroke="{stroke}" stroke-width="{w}"{d}/>')


def chip(x, y, label, key, struck=False, size=8.6):
    w = tw(label, size, True) + 15
    o = [f'<rect x="{x:g}" y="{y - 12:g}" width="{w:.1f}" height="14.4" rx="2" '
         f'fill="{TINT[key]}" stroke="{C[key]}" stroke-width="0.9"/>',
         text(x + 7.5, y - 1.4, label, size, C[key], True, track=False)]
    if struck:
        o.append(rule(x + 6, y - 4.6, x + 8 + tw(label, size, True), y - 4.6, C['closed'], 1.4))
    return ''.join(o)


ROWS = [
    dict(tag='P1', name='Trade and commerce', sub='the monopoly',
         before=['Monopoly of eastern trade by charter.', 'Private trade by Company servants', 'tolerated, and the source of fortunes.'],
         old='private trade: allowed',
         proposed=['The servants asked that private trade', 'continue. A minority in the House asked', 'for the monopoly itself to be abolished.'],
         after=['Servants barred from private trade, from', 'gifts, and from agency. The monopoly', 'and the China trade kept.'],
         new='private trade: banned', status='TIGHTENED', key='tightened',
         refused='Refused: ending the monopoly. That waits for 1813 and 1833.',
         nxt=['1813 tea and China only', '1833 trade ends']),

    dict(tag='P2', name='Home government', sub='who in London directs',
         before=['Parliament licensed the charter and', 'could refuse renewal. It did not', 'direct the Company.'],
         old='reports to Parliament: none',
         proposed=['North proposed that the Crown appoint', 'the Governor-General, and that the', 'Company surrender its correspondence.'],
         after=['Directors report revenue, civil and', 'military affairs to the Treasury and', 'to the Secretary of State, annually.'],
         new='reports: annual', status='ADDED', key='added',
         refused='Refused: a Crown veto on treaties and on war, which comes in 1784 and 1858.',
         nxt=['1784 Board of Control', '1858 Secretary of State']),

    dict(tag='P3', name='Executive council', sub='the arithmetic of the room',
         before=['A Governor at Fort William, and', 'three presidencies answering to', 'London rather than to each other.'],
         old='council seats: 0',
         proposed=['Hastings asked for sole authority.', 'The House proposed a council to bound', 'him, with the members named in the Act.'],
         after=['Governor-General with four councillors,', 'deciding by majority. He holds a casting', 'vote in a tie, not a veto.'],
         new='council seats: 4 + 1', status='ADDED', key='added',
         refused='Refused: the sole authority Hastings asked for, and any veto over the majority.',
         nxt=['1786 the override', '1833 the Law Member']),

    dict(tag='P4', name='Legislature and franchise', sub='the room and the vote',
         before=['Three presidencies legislate for', 'themselves. No Indian sits in any', 'chamber. There is no electorate.'],
         old='electorate: none',
         proposed=['A proposal to let Parliament legislate', 'for India directly, without the Company,', 'was put and dropped.'],
         after=['Bombay and Madras subordinated to', 'Bengal in war and treaty. The room and', 'the vote are untouched.'],
         new='electorate: none', status='UNTOUCHED', key='untouched',
         refused='Refused: direct legislation by Parliament, which waits for 1833 and 1858.',
         nxt=['1853 legislative council', '1861 nominated Indians']),

    dict(tag='P5', name='Revenue and audit', sub='the purse and who counts it',
         before=['Diwani revenue collected with no', 'outside audit, against a dividend', 'already paid out of it.'],
         old='dividend cap: none',
         proposed=['The House proposed a loan on terms,', 'a cap on the dividend, and a fixed', 'annual payment to the Treasury.'],
         after=['Loan of 1.4 million pounds at 4 per cent,', 'dividend capped at 6 per cent, and', '400,000 pounds a year to the Treasury.'],
         new='dividend cap: 6%', status='TIGHTENED', key='tightened',
         refused='Refused: a parliamentary audit of the accounts, which arrives only in 1858.',
         nxt=['1793 Home Charges', '1858 audit']),

    dict(tag='P6', name='Judicature', sub='the courts and the codes',
         before=["The Company's own courts only.", "No King's court sits in Bengal, and", 'no lawyer drafts a code.'],
         old='royal judges: 0',
         proposed=['A Supreme Court for Calcutta was', 'proposed, with a jurisdiction over', 'every inhabitant of the province.'],
         after=['One Chief Justice and three judges', 'from 1774, appeals to the Privy Council', 'above 1,000 pagodas.'],
         new='royal judges: 4', status='ADDED', key='added',
         refused='Refused: jurisdiction over revenue and over the zamindars, the question 1779 settles the other way.',
         nxt=['1781 revenue exempt', '1861 High Courts', '1937 Federal Court']),
]

ROW_H = 128


def build():
    BOXES.clear()
    o = []
    W, H = 980, 128 + 6 * ROW_H + 150
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}" '
             f'role="img" aria-label="The Regulating Act 1773 pillar by pillar: the value in 1772 struck through, '
             f'the proposal made in the bill or the debate, the value the Act accepted, the status of the pillar, the '
             f'proposal that was refused, and the year the pillar moves next">')
    o.append(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')

    o.append(text(24, 34, 'The Regulating Act, 1773 · what stood, what was proposed, what was accepted', 16, INK, True, serif=True))
    o.append(text(24, 55, 'Each row: the value in 1772 struck through, the proposal in the bill, and the value the Act accepted.', 9.8, MUTE))
    o.append(text(24, 69, 'The line beneath each row is the proposal that was refused, which shows what the Act would not do.', 9.8, MUTE))
    o.append(text(24, 84, 'Royal assent 10 June 1773. The Supreme Court opens on 26 March 1774.', 9.8, MUTE))

    for idx, (k, lab) in enumerate((('added', 'ADDED'), ('tightened', 'TIGHTENED'), ('relaxed', 'IN FAVOUR OF INDIA'),
                                    ('untouched', 'UNTOUCHED'), ('closed', 'CLOSED OR REFUSED'))):
        lx = 620 + (idx % 2) * 172
        ly = 52 + (idx // 2) * 15
        o.append(f'<rect x="{lx}" y="{ly - 8}" width="9" height="9" fill="{C[k]}"/>')
        o.append(text(lx + 13, ly, lab, 8.3, MUTE, True, track=False))
    o.append(rule(24, 100, 956, 100, RULE, 1))

    for x, label in ((24, 'THE PILLAR'), (176, '1772 · WHAT STOOD'),
                     (410, 'PROPOSED IN THE BILL OR ON THE FLOOR'),
                     (672, '1773 · WHAT THE ACT ACCEPTED'),
                     (864, 'MOVES NEXT')):
        o.append(text(x, 115, label, 8.1, MUTE, True, spacing='0.6'))
    o.append(rule(24, 122, 956, 122, RULE, 1))

    y0 = 130
    for i, r in enumerate(ROWS):
        top = y0 + i * ROW_H
        if i % 2:
            o.append(f'<rect x="24" y="{top}" width="932" height="{ROW_H}" fill="#faf8f2"/>')
        o.append(rule(24, top + ROW_H, 956, top + ROW_H, RULE, 0.8))

        o.append(text(24, top + 19, r['tag'], 8.5, '#96603f', True, spacing='0.6'))
        nl = wrap(r['name'], 10.6, 140, True)
        for j, ln in enumerate(nl):
            o.append(text(24, top + 33 + j * 12.4, ln, 10.6, INK, True))
        o.append(text(24, top + 33 + len(nl) * 12.4 + 1, r['sub'], 8.5, MUTE))

        for j, ln in enumerate(wrap(' '.join(r['before']), 9.0, 218)):
            o.append(text(176, top + 18 + j * 11.6, ln, 9.0, '#4a463e'))
        o.append(chip(176, top + 80, r['old'], 'closed' if r['old'] != r['new'] else 'untouched',
                      struck=r['old'] != r['new']))

        for j, ln in enumerate(wrap(' '.join(r['proposed']), 8.9, 244)):
            o.append(text(410, top + 18 + j * 11.6, ln, 8.9, '#3d3a33', italic=True))

        for j, ln in enumerate(wrap(' '.join(r['after']), 8.5, 184)):
            o.append(text(672, top + 18 + j * 11.6, ln, 8.5, INK))
        o.append(chip(672, top + 80, r['new'], r['key']))

        for j, ln in enumerate([x for c in r['nxt'] for x in wrap(c, 8.3, 96)]):
            o.append(text(864, top + 18 + j * 11, ln, 8.3, MUTE))

        # the refusal, and the status, on one line under the row
        o.append(rule(176, top + 90, 956, top + 90, '#e6dfd0', 0.8))
        o.append(text(176, top + 103, r['refused'], 8.8, C['closed'], False))
        o.append(text(176, top + 118, 'STATUS · ' + r['status'], 8.4, C[r['key']], True, spacing='0.5'))
        o.append(text(410, top + 118, 'MP slot: none. This Act did nothing to the Central Provinces, so the slot is left out, not left blank.'
                     if i == 0 else '', 8.2, MUTE, track=(i == 0)))

    band = y0 + 6 * ROW_H + 6
    o.append(f'<rect x="24" y="{band}" width="932" height="44" fill="{TINT["closed"]}" stroke="{C["closed"]}"/>')
    o.append(text(36, band + 17, 'TAKEN AWAY OUTRIGHT', 8.6, C['closed'], True, spacing='0.7'))
    o.append(text(36, band + 32, 'The right of Bombay and Madras to make war or treaty on their own. That is the whole of the removal. '
                                 'The Company kept the diwani, the trade and the patronage.', 9.2, INK))

    band2 = band + 52
    o.append(f'<rect x="24" y="{band2}" width="932" height="44" fill="{TINT["added"]}" stroke="{C["added"]}"/>')
    o.append(text(36, band2 + 17, 'ADDED, AND NOBODY IN THE DEBATE ASKED FOR IT', 8.6, C['added'], True, spacing='0.7'))
    o.append(text(36, band2 + 32, 'The tea clause: the Company may ship its tea to America free of the British duty, the clause that reaches '
                                  'Boston in December and returns as the Coercive Acts.', 9.2, INK))

    o.append(rule(24, H - 22, 956, H - 22, RULE, 1))
    o.append(text(24, H - 8, 'Sources: 13 Geo. III c. 63 as printed; the letters patent of 26 March 1774; M. Laxmikanth, Indian Polity, '
                             '8th edition, chapter 1. Every proposal line to be checked against the parliamentary record before it is printed.',
                  8.0, MUTE))
    o.append('</svg>')
    return '\n'.join(o)


if __name__ == '__main__':
    svg = build()
    p = os.path.join(HERE, 'delta-1773.svg')
    open(p, 'w').write(svg)
    print(p, len(svg), 'bytes')
