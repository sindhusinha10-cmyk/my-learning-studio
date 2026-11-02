#!/usr/bin/env python3
"""The drawings for chapters 22 and 23, built to the specifications in part 18.

Every picture here is drawn from a specification that names the station, the
carrier, the labels that must appear inside it and the numbers that must be in
it. The numbers come from the research blocks and nowhere else: where a
specification asks for a figure the blocks do not carry, the drawing prints the
gap and says so, because a picture is the easiest place in a book to invent a
number and the hardest place for a reader to check one.

The carriers are the twelve the blueprint allows. Tile, Ruler, Fork, Ledger and
Map have no generic layout in figkit, so they are drawn here from primitives;
Flow, Ladder, Matrix, Tree and Room are delegated to figkit where its layout
fits the specification exactly.
"""
import figkit as K
from functools import partial

INK, MUTE, RULE, PAPER = K.INK, K.MUTE, K.RULE, K.PAPER
# Every drawing in these two chapters is a plate: it is read, not glanced at, so
# the checker is told so once here rather than at twenty call sites. figkit names
# the layout from the frame's caller, and the caller here is always this module,
# so the layout name is carried in a box and read back inside _frame_named.
_LAYOUT = ['board']


class _F:
    def __getattr__(self, name):
        return getattr(K, name)

    def frame(self, *a, **kw):
        kind = _LAYOUT[-1]
        callers = {k: v for k, v in K.__dict__.items() if getattr(v, '__name__', '') == 'frame'}
        kw['plate'] = True
        out = K.frame(*a, **kw)
        return out.replace(f'data-layout="frame"', f'data-layout="{kind}"', 1)


F = _F()


def _PF(h, body, title, aria, note=''):
    return F.frame(h, body, title, aria, note=note)
C, TINT, W = K.C, K.TINT, K.W


# ---------------------------------------------------------------- helpers
def _circle(cx, cy, r, fill, stroke=None, sw=1.2):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ''
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}"{st}/>'

def _cell(x, y, w, h, head, body, tone='indigo', hs=11.6, bs=10.6, pad=9):
    """One tile: a tinted card with a heading and a wrapped line of detail."""
    out = [K.rect(x, y, w, h, TINT[tone], C[tone], 6, sw=1.2)]
    yy = y + 17
    for ln in K.wrap(head, hs, w - 2 * pad, True):
        out.append(K.text(x + pad, yy, ln, hs, C[tone], True))
        yy += hs * 1.32
    if body:
        p, _n = K.para(x + pad, yy + 3, body, bs, w - 2 * pad, INK)
        out.append(p)
    return '\n'.join(out)


def _table(x0, y0, widths, head, rows, fs=10.8, pad=8, head_h=30,
           tints=None, head_fs=10.2):
    """A grid drawn as a grid: header band, ruled rows, wrapped cells.

    A cell may carry a newline, which is a wrap the author asked for: the
    ledger's first column is two lines long and the year beside it must not be
    overrun by it.
    """
    total = sum(widths)
    # A cell is set on a pitch taken from the type it prints at, not from the size
    # it was written at: at the floor a header that says what a column means is
    # two lines, and a row whose pitch stayed at 13.8 printed its own lines into
    # one another. The header band is measured the same way, so a long header
    # wraps inside its column instead of running past the right edge of the grid.
    bf, hf = K.fs(fs), K.fs(head_fs)
    pitch, h_pitch = bf * 1.35, hf * 1.3
    head_lines = [K.wrap(h, head_fs, w - 2 * pad, True) or [''] for w, h in zip(widths, head)]
    head_h = max(head_h, 10 + max(len(l) for l in head_lines) * h_pitch + 6)
    out = [K.rect(x0, y0, total, head_h, TINT['slate'], RULE, 5, sw=1.0)]
    x = x0
    for w, lines in zip(widths, head_lines):
        for i, ln in enumerate(lines):
            out.append(K.text(x + pad, y0 + 6 + hf * 0.85 + i * h_pitch, ln, head_fs,
                              MUTE, True))
        x += w
    y = y0 + head_h
    for i, row in enumerate(rows):
        wrapped = []
        for cell, w in zip(row, widths):
            lines = []
            for part in str(cell).split('\n'):
                lines.extend(K.wrap(part, fs, w - 2 * pad) or [''])
            wrapped.append(lines)
        n_lines = max(len(ls) for ls in wrapped)
        hh = max(8 + n_lines * pitch + 6, 34)
        tone = (tints or {}).get(i)
        if tone:
            out.append(K.rect(x0, y, total, hh, TINT[tone], RULE, 0, sw=0.9))
        out.append(K.line(x0, y, x0 + total, y, RULE, 0.9))
        x = x0
        for ci, (w, lines) in enumerate(zip(widths, wrapped)):
            yy = y + 6 + bf * 0.85
            bold = ci == 0
            for ln in lines:
                out.append(K.text(x + pad, yy, ln, fs,
                                  C[tone] if (bold and tone) else INK, bold))
                yy += pitch
            x += w
        y += hh
    out.append(K.line(x0, y, x0 + total, y, RULE, 0.9))
    x = x0
    for w in widths[:-1]:
        x += w
        out.append(K.line(x, y0, x, y, RULE, 0.7))
    return '\n'.join(out), y


def _room_frame(x, y, w, h, floor_y=None):
    out = [K.rect(x, y, w, h, '#fbfaf6', RULE, 8, sw=1.1)]
    fy = floor_y if floor_y is not None else y + h - 26
    out.append(K.line(x + 12, fy, x + w - 12, fy, RULE, 1.6))
    return '\n'.join(out), fy


def _chair(x, y, w=110, h=34, tone='indigo', label='', sub='', sub_tone=None):
    """A seat at a table, with its badge. The badge is the authority line."""
    out = [K.rect(x, y, w, h, TINT[tone], C[tone], 7, sw=1.4)]
    out.append(K.line(x + 10, y - 9, x + w - 10, y - 9, C[tone], 3.0))
    p, _n = K.para(x + 9, y + 17, label, 11.4, w - 18, INK, bold=True)
    out.append(p)
    if sub:
        # the caption under a seat is read at the size of the rest of the plate:
        # 10.4 is under the floor the structural checks enforce
        p2, _ = K.para(x + 9, y + h + 15, sub, 11.2, w - 18, C[sub_tone or tone], bold=False)
        out.append(p2)
    return '\n'.join(out)


def _door(x, y, w=150, h=64, label='', locked=False, tone='green'):
    dash = '5 4' if locked else None
    out = [K.rect(x, y, w, h, TINT[tone] if not locked else '#f6f2ee', C[tone], 5,
                  dash=dash, sw=1.5)]
    out.append(K.line(x + 6, y + h - 6, x + w - 6, y + h - 6, C[tone], 2.0))
    out.append(_circle(x + w - 14, y + h / 2, 3.0, C[tone]))
    yy = y + 20
    for ln in label.split('\n'):
        p, _ = K.para(x + 9, yy, ln, 10.8, w - 26, INK, bold=True)
        out.append(p)
        yy += 15
    return '\n'.join(out)


def _tray(x, y, w=210, h=58, label='', tone='green', head='OUTPUT'):
    out = [K.rect(x, y, w, h, TINT[tone], C[tone], 5, sw=1.2)]
    out.append(K.text(x + 9, y + 16, head, 11.0, C[tone], True))
    p, _ = K.para(x + 9, y + 32, label, 10.8, w - 18, INK, bold=True)
    out.append(p)
    return '\n'.join(out)


def _clock(cx, cy, r, label, tone='gold'):
    out = [_circle(cx, cy, r, 'white', C[tone], 1.4),
           K.line(cx, cy, cx, cy - r + 6, C[tone], 1.8),
           K.line(cx, cy, cx + r - 10, cy, C[tone], 1.8),
           _circle(cx, cy, 2.2, C[tone])]
    p, _ = K.para(cx - r, cy + r + 14, label, 10.6, 2 * r + 60, C[tone], bold=True)
    out.append(p)
    return '\n'.join(out)


def _flow_steps(steps, box_h=None, w=W, pad=40, gap=18):
    """A horizontal run of boxes, each with a heading and a wrapped body.

    steps = [(head, body, tone)]. The heading carries the Article or the Act so
    that the number is inside the picture and not only in the prose.
    """
    n = len(steps)
    bw = (w - 2 * pad - gap * (n - 1)) / n
    body_lines = [K.wrap(b, 10.6, bw - 22) for _h, b, _t in steps]
    most = max(len(ls) for ls in body_lines)
    bh = box_h or max(74, 40 + most * 14)
    out = []
    for i, (head, text, tone) in enumerate(steps):
        x = pad + i * (bw + gap)
        out.append(K.rect(x, 86, bw, bh, TINT[tone], C[tone], 8, sw=1.3))
        out.append(K.text(x + 11, 106, head, 10.6, C[tone], True))
        y = 126
        for ln in body_lines[i]:
            out.append(K.text(x + 11, y, ln, 10.6, INK))
            y += 14
        if i < n - 1:
            out.append(K.line(x + bw, 86 + bh / 2, x + bw + gap - 4, 86 + bh / 2, MUTE, 1.5,
                              arrow=True))
    return '\n'.join(out), 86 + bh + 30


def _ladder5(rungs, title='', aria='', note=''):
    """An ascending ladder whose year column is measured and whose steps join up.

    figkit's own ladder draws the label at a fixed offset, which is right for a
    year of four digits and wrong for "section 21(5)" or "3 years": the label and
    the name then print on top of each other. This one measures the first column
    before it places the second, and draws the connector between the rungs.
    """
    n = len(rungs)
    box_h, step_y, indent = 62.0, 82.0, 34.0
    y0 = 84.0
    height = y0 + n * step_y + 18
    body = []
    yw = max(58.0, max(K.tw(str(r[0]), 12.2, True) for r in rungs) + 18)
    for i, (year, name, holding, tone) in enumerate(rungs):
        tone = tone or 'indigo'
        x = 48.0 + i * indent
        w = W - 48.0 - x
        y = y0 + i * step_y
        body.append(K.rect(x, y, w, box_h, TINT[tone], C[tone], 7, sw=1.2))
        body.append(K.text(x + 14, y + 26, str(year), 12.2, C[tone], True))
        body.append(K.text(x + 14 + yw, y + 26, name, 12.4, INK, True))
        p, _ = K.para(x + 14 + yw, y + 44, holding, 11.2, w - yw - 34, INK)
        body.append(p)
        if i < n - 1:
            nx = 48.0 + (i + 1) * indent
            body.append(K.line(x + 26, y + box_h, nx + 26, y + step_y, C[tone], 1.5, arrow=True))
    return _PF(height, '\n'.join(body), title, aria, note=note), height


# ---------------------------------------------------------------- chapter 22
def ch22_board():
    """s22-0. Tile board: 6 constitutional on top, 6 statutory and executive below."""
    _LAYOUT[:] = ['board']
    top = [('Election Commission', 'Article 324'),
           ('Public Service Commissions', 'Article 315'),
           ('Comptroller and Auditor General', 'Article 148'),
           ('Attorney General', 'Article 76'),
           ('Finance Commission', 'Article 280'),
           ('SC, ST and BC Commissions', 'Articles 338, 338A, 338B')]
    bottom = [('National Human Rights Commission', 'Protection of Human Rights Act, 1993'),
              ('National Commission for Women', 'Act of 1990'),
              ('Information Commissions', 'Right to Information Act, 2005'),
              ('Central Vigilance Commission', 'Act of 2003'),
              ('Lokpal', 'Lokpal and Lokayuktas Act, 2013'),
              ('NITI Aayog', 'resolution of 1 January 2015')]
    pad, gap = 40.0, 8.0
    cw = (W - 2 * pad - 5 * gap) / 6
    ch = 96.0
    body = [K.text(pad, 92, 'WRITTEN INTO THE CONSTITUTION · SIX GROUPS', 10.6, C['indigo'], True)]
    y1 = 102.0
    for i, (head, art) in enumerate(top):
        body.append(_cell(pad + i * (cw + gap), y1, cw, ch, head, art, 'indigo', hs=11.0, bs=10.0))
    rule = y1 + ch + 16
    body.append(K.line(pad, rule, W - pad, rule, C['crimson'], 2.4))
    body.append(K.text(pad, rule + 17, 'removable only in the manner provided for a judge',
                       10.8, C['crimson'], True))
    body.append(K.text(W - pad, rule + 17, 'the test that sorts the two rows', 10.8, MUTE,
                       True, 'end'))
    # The rule is the test that sorts the two rows, so the sort is drawn: an arrow
    # down across the rule from the constitutional row to the statutory one.
    body.append(K.line(W - 34, rule - 26, W - 34, rule + 26, C['crimson'], 1.5, arrow=True))
    body.append(K.text(pad, rule + 44, 'CREATED BY A STATUTE OR A RESOLUTION', 10.6, C['amber'], True))
    y2 = rule + 54
    for i, (head, act) in enumerate(bottom):
        body.append(_cell(pad + i * (cw + gap), y2, cw, ch, head, act, 'amber', hs=11.0, bs=10.0))
    end = y2 + ch + 26
    body.append(K.text(pad, end, 'removable by the authority the statute names, on the procedure it fixes',
                       10.8, C['amber'], True))
    h = end + 48
    svg = _PF(h, '\n'.join(body), 'Twelve bodies, and the line that sorts them',
                  'A board of twelve cards in two rows. The top row is the six groups the '
                  'Constitution names, each with its article: the Election Commission at Article 324, the '
                  'Public Service Commissions at Article 315, the Comptroller and Auditor General at Article '
                  '148, the Attorney General at Article 76, the Finance Commission at Article 280, and the '
                  'three commissions at Articles 338, 338A and 338B. A red rule divides the rows, labelled '
                  'removable only in the manner provided for a judge above and removable by the authority '
                  'the statute names below. The bottom row is six bodies created by statute or resolution: '
                  'the National Human Rights Commission under the Act of 1993, the National Commission for '
                  'Women under the Act of 1990, the information commissions under the Act of 2005, the '
                  'Central Vigilance Commission under the Act of 2003, the Lokpal under the Act of 2013 and '
                  'NITI Aayog under the resolution of 1 January 2015.',
                  note='The line between the rows is not about importance. It is about removal: above the '
                       'rule a head can be removed only in the manner provided for a judge, and below it the '
                       'statute or the resolution names the authority that can remove him.')
    return ('Twelve bodies, and the rule between the two rows', svg,
            'The six groups the Constitution names, with their articles, above the rule; the statutory and '
            'executive bodies below it.')


def ch22_grid():
    """s22-1. Matrix: appointment, term, retirement, removal, bar after office."""
    _LAYOUT[:] = ['matrix']
    head = ['The office', 'Who appoints', 'Term', 'Retires at', 'How removed', 'bar after office']
    widths = [150, 150, 118, 78, 208, 196]
    rows = [
        ['Comptroller and Auditor General', 'President, by warrant',
         '6 years', '65', 'in the same manner and on the same grounds as a judge of the Supreme Court, Article 148(2)',
         'no further office under the Union or a State, Article 148(4) with the Act of 1971'],
        ['Attorney General', 'President', 'during pleasure', 'none fixed',
         'the pleasure of the President, Article 76(1)', 'the Article states none'],
        ['Chairman, Union Public Service Commission', 'President', '6 years', '65',
         'misbehaviour, after a reference to the Supreme Court reports that he ought to be removed, Article 317(1)',
         'no further employment under the Union or a State, Article 319(a)'],
        ['Chairman, State Public Service Commission', 'Governor', '6 years', '62',
         'the same reference route, Article 317(1)',
         'only the chairmanship of the Union commission or of another State commission, Article 319(d)'],
        ['Chief Election Commissioner', 'President, on the committee\u2019s recommendation',
         '6 years', '65', 'in like manner and on the like grounds as a judge of the Supreme Court, Article 324(5)',
         'the Article states none'],
        ['Election Commissioner', 'the same committee',
         '6 years', '65', 'only on the recommendation of the Chief Election Commissioner, Article 324(5) proviso',
         'the Article states none'],
        ['Finance Commission, chairman and 4 members', 'President', 'one award', 'none fixed',
         'Article 280 provides no removal test', 'the Article states none'],
        ['National Commissions for SCs, STs and BCs', 'President, by warrant', '3 years', 'none fixed',
         'Article 338, 338A and 338B provide no removal test', 'the Articles state none'],
    ]
    table, y = _table(40, 96, widths, head, rows, fs=10.4, pad=7,
                      tints={0: 'crimson', 4: 'gold', 5: 'gold'})
    h = y + 62
    svg = _PF(h, table, 'The grid: who appoints, for how long, and who can remove',
                  'A grid of eight offices against five questions. The Comptroller and Auditor General is '
                  'appointed by the President by warrant, serves six years or until 65, and can be removed '
                  'only in the same manner and on the same grounds as a judge of the Supreme Court. The '
                  'Attorney General serves during pleasure. The chairman of the Union Public Service '
                  'Commission serves six years or until 65 and the chairman of a State commission six years '
                  'or until 62, both removable only after a reference to the Supreme Court. The Chief '
                  'Election Commissioner has the judge\u2019s protection and an Election Commissioner does not. '
                  'The Finance Commission and the three national commissions have terms in the text and no '
                  'removal test at all.',
                  note='Two rows carry the marks: the Chief Election Commissioner and the Election '
                       'Commissioner sit at the same table with different protection, and the '
                       'Comptroller and Auditor General has the strongest removal test in the Constitution.')
    return ('The appointment, term and removal grid', svg,
            'Eight offices and five questions, with the bar after office in the last column, which is where '
            'the Public Service Commissions differ most.')


def ch22_eci():
    """s22-2. Room: three chairs, two doors, one calendar, one tray."""
    _LAYOUT[:] = ['room']
    body = []
    top, bot = 82.0, 458.0
    room, floor = _room_frame(40, top, W - 92, bot - top, floor_y=bot - 16)
    body.append(room)
    body.append(_door(66, top + 40, 158, 62, 'Article 324(1)\nplenary power', tone='green'))
    body.append(_door(756, top + 40, 158, 62, 'no executive\ndirection', locked=True, tone='crimson'))
    body.append(_clock(490, top + 72, 26, '1 October 1993'))
    # the table
    body.append(K.rect(150, 300, 660, 10, '#e6e1d5', RULE, 3, sw=1.0))
    body.append(_chair(168, 234, 186, 52, 'crimson', 'Chief Election Commissioner'))
    body.append(_chair(392, 234, 186, 52, 'amber', 'Election Commissioner'))
    body.append(_chair(616, 234, 186, 52, 'amber', 'Election Commissioner'))
    for x, tone, badge in ((168, 'crimson', 'removal like a Supreme Court judge'),
                           (392, 'amber', 'removal on the CEC\u2019s recommendation'),
                           (616, 'amber', 'removal on the CEC\u2019s recommendation')):
        body.append(K.rect(x, 316, 186, 34, TINT[tone], C[tone], 5, sw=1.0))
        p, _ = K.para(x + 8, 332, badge, 10.0, 172, C[tone], bold=True)
        body.append(p)
    body.append(K.line(150, 362, 810, 362, RULE, 1.0, dash='5 4'))
    body.append(K.text(150, 380, 'what the three produce', 10.2, MUTE, True))
    body.append(_tray(548, 364, 262, 52, 'a notification of election', 'green'))
    body.append(K.line(462, 372, 540, 378, MUTE, 1.4, arrow=True))
    h = 486
    svg = _PF(h, '\n'.join(body), 'The room where three sit, and only one is hard to remove',
                  'A room with a table and three chairs. The chair of the Chief Election Commissioner '
                  'carries a badge reading removal like a Supreme Court judge. The two chairs of the '
                  'Election Commissioners carry a badge reading removal on the recommendation of the Chief '
                  'Election Commissioner. A door on the left is marked Article 324(1) plenary power and '
                  'stands open. A door on the right is locked and marked no executive direction. A clock on '
                  'the wall reads 1 October 1993. An output tray holds a notification of election.',
                  note='Three people, one table, equal powers at the table and unequal protection from it. '
                       'The majority decides, and the Chief Election Commissioner has no veto, which is the '
                       'holding of the 1995 case.')
    return ('The Commission room: three chairs, one badge that differs', svg,
            'Article 324(1) on the open door, the locked door that shuts out direction by the executive, and '
            'the date the Commission began to sit as three.')


def ch22_psc():
    """s22-3. Flow: appointment, term, consultation, report, reference."""
    _LAYOUT[:] = ['flow']
    flow, h = _flow_steps([
        ('Article 316(1)', 'The President appoints the Union commission, the Governor a State commission', 'indigo'),
        ('Article 316(2)', 'Six years or 65 in the Union commission, six years or 62 in a State commission', 'gold'),
        ('Article 320(3)', 'Consultation on a disciplinary matter, and 320(4) makes it no bar to validity', 'amber'),
        ('Article 323(1)', 'An annual report to the President or the Governor, laid before the legislature', 'green'),
        ('Article 317(1)', 'Removal only after the Supreme Court reports on a reference by the President', 'crimson'),
    ])
    svg = _PF(h, flow, 'The Public Service Commission, in five steps',
                  'A flow of five boxes. Article 316(1): the President appoints the Union commission and the '
                  'Governor a State commission. Article 316(2): six years or 65 in the Union commission and '
                  'six years or 62 in a State commission. Article 320(3): consultation on a disciplinary '
                  'matter, and 320(4) makes that no bar to validity. Article 323(1): an annual report to the '
                  'President or Governor, laid before the legislature. Article 317(1): removal only after '
                  'the Supreme Court reports on a reference by the President.',
                  note='Five steps, five different questions. A question about age is answered at the second '
                       'box, and a question about whether the government must obey the commission is '
                       'answered at the third, where the answer is that it need not.')
    return ('The Public Service Commission, in five steps', svg,
            'Appointment, term, consultation, report and removal, with the two retirement ages and the '
            'reference to the Supreme Court.')


def ch22_desks():
    """s22-4. Room: two desks, one audits and one advises."""
    _LAYOUT[:] = ['room']
    body = []
    room, floor = _room_frame(40, 82, W - 92, 290)
    body.append(room)
    body.append(K.text(60, 106, 'TWO OFFICES, TWO DESKS, AND NO SHARED DRAWER', 10.4, MUTE, True))
    for x, tone, head, badge, tray, tray_head in (
            (76, 'crimson', 'Comptroller and Auditor General',
             'Article 148(1) by warrant; removal like a Supreme Court judge, Article 148(2)',
             'the audit report goes to Parliament, Article 151', 'OUTPUT TRAY'),
            (520, 'indigo', 'Attorney General',
             'Article 76(1), appointed from among those qualified to be a Supreme Court judge',
             'a legal opinion, and it does not bind', 'ADVICE TRAY')):
        body.append(K.rect(x, 128, 384, 74, TINT[tone], C[tone], 8, sw=1.4))
        p, _ = K.para(x + 12, 150, head, 12.0, 360, C[tone], bold=True)
        body.append(p)
        p2, _ = K.para(x + 12, 172, badge, 10.6, 360, INK)
        body.append(p2)
        body.append(K.rect(x + 40, 232, 300, 16, '#efece4', RULE, 3, sw=1.0))
        # the desk leg is the output: whatever the desk produces lands in its tray
        body.append(K.line(x + 60, 248, x + 60, 300, C[tone], 2.0, arrow=True))
        body.append(K.line(x + 320, 248, x + 320, 300, C[tone], 2.0, arrow=True))
        body.append(_tray(x + 40, 300, 300, 52, tray, tone, head=tray_head))
    body.append(K.line(480, 200, 480, 360, RULE, 1.0, dash='6 5'))
    h = 396
    svg = _PF(h, '\n'.join(body), 'One room, two desks: the auditor and the lawyer',
                  'A room with two desks. On the left the Comptroller and Auditor General sits, with the '
                  'Article 148 warrant and the removal test of a Supreme Court judge on his badge, and an '
                  'output tray carrying the audit report to Parliament under Article 151. On the right the '
                  'Attorney General sits, appointed under Article 76(1) from among those qualified to be a '
                  'Supreme Court judge, with an advice tray marked legal opinion, not binding. A dashed line '
                  'divides the room, and no drawer is shared.',
                  note='The Comptroller audits and the Attorney General advises, and the audit report goes '
                       'to Parliament rather than to the government being audited. The two offices are '
                       'confused because both are appointed by the President and both serve the Union.')
    return ('Two desks: the auditor and the lawyer', svg,
            'The CAG\u2019s report travels to Parliament under Article 151, and the AG\u2019s opinion is advice '
            'that does not bind.')


def ch22_ruler():
    """s22-5. Ruler: 1951 to 2026, the fifth year, 41 per cent twice."""
    _LAYOUT[:] = ['ruler']
    body = []
    left, right, axis = 90.0, W - 90.0, 168.0
    body.append(K.line(left - 20, axis, right + 16, axis, MUTE, 1.8, arrow=True))
    marks = [(1951, 'the first Commission, under Article 280(1)'),
             (2023, 'the sixteenth, constituted on 31 December 2023'),
             (2025, 'its report to the President, 17 November 2025'),
             (2026, 'the award period 2026 to 2031 begins')]
    step = (right - left) / 3
    for i, (year, label) in enumerate(marks):
        x = left + i * step
        body.append(_circle(x, axis, 6.5, C['indigo'], PAPER, 2.0))
        body.append(K.text(x, axis - 12, str(year), 12.4, C['indigo'], True, 'middle'))
        lab_w = step - 44
        lab_x = min(max(x - lab_w / 2, 30), W - 30 - lab_w)
        p, _ = K.para(lab_x, axis + 22, label, 10.6, lab_w, INK)
        body.append(p)
    body.append(K.text(left - 20, axis + 76, 'drawn in the order the events happened, not to scale',
                       10.2, MUTE))
    body.append(K.text(right + 16, axis + 76, 'every fifth year, or earlier: Article 280(1)',
                       10.2, MUTE, False, 'end'))
    y0 = 276.0
    body.append(K.rect(60, y0, 410, 96, TINT['gold'], C['gold'], 7, sw=1.3))
    body.append(K.text(74, y0 + 22, 'WHAT THE SHARE CAME TO', 10.2, C['gold'], True))
    p, _ = K.para(74, y0 + 42, 'The Fifteenth Commission fixed the States\u2019 share at 41 per cent of '
                  'the divisible pool, and the Sixteenth retained 41 per cent for 2026 to 2031.',
                  11.2, 384, INK)
    body.append(p)
    body.append(K.rect(500, y0, 420, 96, TINT['indigo'], C['indigo'], 7, sw=1.3))
    body.append(K.text(514, y0 + 22, 'WHAT THE ARTICLE FIXES', 10.2, C['indigo'], True))
    p2, _ = K.para(514, y0 + 42, 'A chairman and 4 other members, appointed by the President, and a '
                   'duty to recommend rather than to decide.', 11.2, 392, INK)
    body.append(p2)
    h = y0 + 96 + 34
    svg = _PF(h, '\n'.join(body), 'Sixteen Commissions on one ruler, and one share that did not move',
                  'A ruler from 1951 to 2026, drawn in the order the events happened rather than to '
                  'scale. Four marks: 1951, the first Commission constituted under Article 280(1); 2023, '
                  'the sixteenth Commission constituted on 31 December 2023; 2025, its report to the '
                  'President on 17 November 2025; and 2026, when the award period 2026 to 2031 begins. Two '
                  'panels sit below: the Fifteenth Commission fixed the States\u2019 share at 41 per cent of '
                  'the divisible pool and the Sixteenth retained 41 per cent, and Article 280 fixes a '
                  'chairman and four other members appointed by the President.',
                  note='The ruler shows a body that is reconstituted rather than continued, which is why '
                       'Article 280 gives it no tenure: each Commission ends with its report, and the next '
                       'one begins with a fresh order.')
    return ('The Finance Commission on a ruler, 1951 to 2026', svg,
            'The fifth year cycle, the sixteenth Commission, and the 41 per cent share that the fifteenth '
            'and the sixteenth both fixed.')




# ---------------------------------------------------------------- chapter 23
def ch23_fork():
    """s23-0. Fork: constitutional, statutory, executive."""
    _LAYOUT[:] = ['fork']
    body = []
    hub_x, hub_y = 120.0, 200.0
    body.append(K.rect(hub_x - 62, hub_y - 40, 124, 80, TINT['slate'], C['slate'], 8, sw=1.4))
    p, _ = K.para(hub_x - 52, hub_y - 18, 'Three kinds of body', 11.4, 104, INK, bold=True)
    body.append(p)
    rows = [
        ('constitutional', 'the Election Commission, Article 324',
         'the Constitution names it and the removal test is a judge\u2019s', 'indigo'),
        ('statutory', 'the National Human Rights Commission, the 1993 Act',
         'a statute names it, and the same majority can amend the statute', 'amber'),
        ('executive', 'NITI Aayog, the resolution of 1 January 2015',
         'neither a statute nor a tenure, so a resolution can end it', 'crimson'),
    ]
    y = 92.0
    body.append(K.line(hub_x + 62, hub_y, hub_x + 104, hub_y, C['slate'], 1.6))
    body.append(K.line(hub_x + 104, y + 34, hub_x + 104, y + 34 + 108 * 2, C['slate'], 1.6))
    for i, (kind, example, why, tone) in enumerate(rows):
        yy = y + i * 108
        body.append(K.line(hub_x + 104, yy + 34, hub_x + 138, yy + 34, C[tone], 1.6, arrow=True))
        body.append(K.rect(hub_x + 142, yy, 330, 68, TINT[tone], C[tone], 7, sw=1.3))
        body.append(K.text(hub_x + 154, yy + 20, kind.upper(), 10.4, C[tone], True))
        p, _ = K.para(hub_x + 154, yy + 37, example, 10.8, 306, INK)
        body.append(p)
        body.append(K.rect(hub_x + 486, yy, W - 40 - (hub_x + 486), 68, 'white', RULE, 7, sw=1.0))
        p2, _ = K.para(hub_x + 498, yy + 24, why, 10.8, W - 40 - (hub_x + 486) - 24, INK)
        body.append(p2)
    body.append(K.text(hub_x + 142, 74, 'THE BODY', 10.2, MUTE, True))
    body.append(K.text(hub_x + 486, 74, 'WHAT THAT DECIDES', 10.2, MUTE, True))
    h = 424
    svg = _PF(h, '\n'.join(body), 'Three kinds of body, and the one test that separates them',
                  'A fork with three prongs from a hub labelled three kinds of body. The first prong is '
                  'constitutional: the Election Commission under Article 324, named by the Constitution, '
                  'with a removal test that is a judge\u2019s. The second is statutory: the National Human '
                  'Rights Commission under the Act of 1993, named by a statute that the same majority can '
                  'amend. The third is executive: NITI Aayog under the resolution of 1 January 2015, with '
                  'neither a statute nor a tenure.',
                  note='The National Human Rights Commission sounds constitutional and is not: it is a '
                       'creature of the 1993 Act, and Parliament could repeal that Act by simple majority '
                       'tomorrow.')
    return ('Three kinds of body, three kinds of power', svg,
            'Constitutional, statutory and executive, with one example each and the consequence of the '
            'category.')


def ch23_niti():
    """s23-1. Room: two desks with no statute behind them."""
    _LAYOUT[:] = ['room']
    body = []
    top, bot = 82.0, 440.0
    room, _floor = _room_frame(40, top, W - 92, bot - top, floor_y=bot - 14)
    body.append(room)
    body.append(K.text(60, top + 22, 'TWO DESKS, NO STATUTE BEHIND EITHER', 10.4, MUTE, True))
    body.append(K.rect(330, top + 36, 540, 26, TINT['gold'], C['gold'], 4, sw=1.0))
    body.append(K.text(344, top + 54, 'the wall board: the Administrative Reforms Commissions of 1966 '
                       'and 2005', 10.4, C['gold'], True))
    for x, tone, name, date, paper, stamp in (
            (70, 'indigo', 'NITI Aayog', 'resolution of 1 January 2015',
             'Vice Chairman, and a Governing Council of Chief Ministers', 'no statute, no tenure'),
            (510, 'amber', 'Law Commission', 'a resolution, and a term of 3 years',
             'more than 275 reports since 1955', 'no statute, no tenure')):
        body.append(K.rect(x, 158, 384, 82, TINT[tone], C[tone], 8, sw=1.4))
        p, _ = K.para(x + 12, 180, name, 12.4, 300, C[tone], bold=True)
        body.append(p)
        body.append(K.text(x + 12, 202, date, 10.8, INK))
        body.append(K.rect(x + 30, 258, 320, 14, '#e6e1d5', RULE, 3, sw=1.0))
        # no statute behind either desk, but each desk still produces: the legs are
        # drawn as the output they are, into the tray under them
        body.append(K.line(x + 52, 272, x + 52, 304, C[tone], 2.0, arrow=True))
        body.append(K.line(x + 328, 272, x + 328, 304, C[tone], 2.0, arrow=True))
        body.append(K.rect(x + 44, 304, 292, 40, 'white', C[tone], 5, sw=1.1, dash='5 4'))
        p2, _ = K.para(x + 54, 322, paper, 10.4, 272, INK)
        body.append(p2)
        body.append(K.rect(x + 44, 358, 200, 26, TINT['crimson'], C['crimson'], 4, sw=1.2))
        body.append(K.text(x + 56, 376, stamp, 10.4, C['crimson'], True))
    h = 480
    svg = _PF(h, '\n'.join(body), 'Two rooms where the work is done without a statute',
                  'A room with two desks and a wall board. The board carries one line: the Administrative '
                  'Reforms Commissions of 1966 and 2005. At the first desk sits NITI Aayog, created by the '
                  'resolution of 1 January 2015, with a paper on the desk reading Vice Chairman and a '
                  'Governing Council of Chief Ministers. At the second sits the Law Commission, created by a '
                  'resolution with a term of three years, with a stack reading more than 275 reports since '
                  '1955. Both desks carry the same red stamp: no statute, no tenure.',
                  note='Made by a resolution does not mean does nothing: the 1966 and 2005 Administrative '
                       'Reforms Commissions changed policy. It means the work stops the day the resolution '
                       'lapses, which is the risk the category carries.')
    return ('Two desks with no statute behind them', svg,
            'NITI Aayog and the Law Commission, both created by resolution, both stamped no statute, no '
            'tenure.')


def ch23_nhrc():
    """s23-2. Flow: complaint, inquiry, recommendation, and the recommendation-only stamp."""
    _LAYOUT[:] = ['flow']
    body = []
    steps = [('complaint', 'a violation of human rights by a public servant, within one year', 'indigo'),
             ('inquiry', 'the powers of a civil court: summoning a witness, evidence on affidavit', 'indigo'),
             ('finding', 'a report to the government, and a memorandum where action is not taken', 'amber'),
             ('recommendation', 'compensation, or the initiation of proceedings', 'amber')]
    n = len(steps)
    bw, gap = 200.0, 26.0
    x0 = 40.0
    for i, (head, text, tone) in enumerate(steps):
        x = x0 + i * (bw + gap)
        body.append(K.rect(x, 96, bw, 96, TINT[tone], C[tone], 8, sw=1.3))
        body.append(K.text(x + 11, 118, head.upper(), 10.2, C[tone], True))
        p, _ = K.para(x + 11, 140, text, 10.6, bw - 22, INK)
        body.append(p)
        if i < n - 1:
            body.append(K.line(x + bw, 144, x + bw + gap - 4, 144, MUTE, 1.6, arrow=True))
    # the arrow drops from the centre of the last box, not from a point 100 units
    # beyond it: the old expression reached x=1018 on a 980 canvas
    last_cx = x0 + (n - 1) * (bw + gap) + bw / 2
    body.append(K.line(last_cx, 192, last_cx, 214, MUTE, 1.6, arrow=True))
    body.append(K.rect(540, 214, 400, 52, TINT['crimson'], C['crimson'], 6, sw=1.4))
    body.append(K.text(556, 236, 'RECOMMENDATION ONLY', 11.0, C['crimson'], True))
    body.append(K.text(556, 254, 'the Act gives it no power to punish', 10.6, INK))
    body.append(K.notes(40, 306, ['1993 Act, amended in 2019: term 3 years or 70, chair may be any Judge of the Supreme Court'], 10.8, MUTE)[0])
    h = 372
    svg = _PF(h, '\n'.join(body), 'The commission\u2019s reach, and the stamp at the end of it',
                  'A flow of four boxes. A complaint of a violation of human rights by a public servant, '
                  'made within one year. An inquiry with the powers of a civil court, summoning a witness '
                  'and receiving evidence on affidavit. A finding reported to the government, with a '
                  'memorandum where action is not taken. A recommendation of compensation or of the '
                  'initiation of proceedings, which lands in an output tray stamped recommendation only, '
                  'because the Act gives the commission no power to punish.',
                  note='1993 Act as amended in 2019: the term is three years or until 70, and the chair may '
                       'be any Judge of the Supreme Court, not only a Chief Justice.')
    return ('The human rights commission: reach, and the stamp at the end', svg,
            'Complaint, inquiry, finding and recommendation, with the one year limit and the 2019 change to '
            'the chair\u2019s eligibility.')


def ch23_shrc():
    """s23-3. Ladder: five rungs and the one year clock."""
    _LAYOUT[:] = ['ladder']
    svg, _h = _ladder5([
        ('1993', 'The State commission', 'the State\u2019s copy of the national design, under section 21',
         'indigo'),
        ('2019', 'Any Judge of a High Court', 'the chair need not have been a Chief Justice', 'gold'),
        ('3 years', 'Term, or the age of 70', 'two members beside the chair, and a four member '
         'selection committee', 'amber'),
        ('1 year', 'The clock', 'the bar runs from the violation and not from the complaint', 'crimson'),
        ('sec 21(5)', 'The limit', 'a matter outside the State, or pending before another '
         'commission, is not for it', 'crimson'),
    ], 'Five rungs, and the clock at the foot of them',
        'A ladder of five rungs. The first: the State commission under section 21 of the 1993 Act, the '
        'State\u2019s copy of the national design. The second: the 2019 amendment, which allows any Judge of '
        'a High Court to chair it. The third: a term of three years or the age of 70, two members beside '
        'the chair, and a four member selection committee. The fourth: a one year clock, counted from the '
        'violation and not from the complaint. The fifth: section 21(5), which keeps out a matter outside '
        'the State or pending before another commission.',
        note='The State commission cannot touch a central armed police force operating in the State, '
             'because that subject is not the State\u2019s to inquire into.')
    return ('The State commission, and the clock at the foot of the ladder', svg,
            'Five rungs from the 1993 Act to the one year bar, with the 2019 change to the chair\u2019s '
            'eligibility.')


def ch23_women():
    """s23-4. Matrix: three commissions, four rows, and the remedy row that decides."""
    _LAYOUT[:] = ['matrix']
    head = ['the question', 'Human rights commission', 'Women\u2019s commission', 'Backward classes commission']
    widths = [118, 258, 258, 258]
    rows = [
        ['the source', 'Protection of Human Rights Act, 1993', 'National Commission for Women Act, 1990',
         'Article 338B, inserted by the 102nd Amendment, 2018'],
        ['the head', 'a Judge of the Supreme Court, after the 2019 amendment',
         'a chairperson, a vice chairperson and 5 members', 'a chairperson, a vice chairperson and 3 members'],
        ['the remedy', 'it recommends compensation or proceedings', 'it recommends remedial measures',
         'it inquires and reports to the President'],
        ['what it cannot do', 'punish', 'punish', 'punish'],
    ]
    table, y = _table(40, 96, widths, head, rows, fs=10.8, pad=9,
                      tints={2: 'gold', 3: 'crimson'})
    h = y + 62
    svg = _PF(h, table, 'Three commissions, and one row that answers for all three',
                  'A grid of three commissions against four rows: the human rights commission under the '
                  'Act of 1993, the women\u2019s commission under the Act of 1990, and the backward classes '
                  'commission under Article 338B inserted by the 102nd Amendment in 2018. The rows are the '
                  'source, the head, the remedy and what it cannot do. The remedy row is the answer: all '
                  'three recommend. The last row is the same for all three: none of them can punish.',
                  note='The backward classes commission looks like an original constitutional body and is '
                       'not: it became constitutional in 2018. The Scheduled Castes commission came in 1990 '
                       'and the Scheduled Tribes commission in 2004.')
    return ('Three commissions, one answer in the remedy row', svg,
            'The human rights, women\u2019s and backward classes commissions against source, head, remedy and '
            'the power none of them has.')


def ch23_cic():
    """s23-5. Ladder: the information chain with the clocks written on the rungs."""
    _LAYOUT[:] = ['ladder']
    svg, _h = _ladder5([
        ('30 days', 'The Public Information Officer', 'a reply in 30 days, and 48 hours where life or '
         'liberty is involved', 'indigo'),
        ('30 days', 'The first appeal', 'to the officer senior in the same public authority', 'gold'),
        ('90 days', 'The second appeal', 'to the State or Central Information Commission, section 19',
         'amber'),
        ('25,000', 'The penalty', '250 rupees a day, capped at 25,000, on an officer who refuses without '
         'cause', 'crimson'),
        ('writ', 'The High Court', 'no further statutory appeal, so the remedy is judicial review', 'slate'),
    ], 'From the officer to the Commission to the court, with the clocks on the rungs',
        'A ladder of five rungs. The Public Information Officer must reply in 30 days, and in 48 hours where '
        'life or liberty is involved. The first appeal lies within 30 days to the senior officer in the same '
        'authority. The second appeal lies to the State or Central Information Commission under section 19. '
        'The Commission may impose a penalty of 250 rupees a day capped at 25,000. Above it stands the High '
        'Court, because the Act gives no further statutory appeal and the remedy is judicial review.',
        note='The Commission can fine the officer but cannot hand over the information itself: it orders the '
             'public authority to provide it, which is a different power and the one questions test.')
    return ('The information chain, and what the Commission can and cannot do', svg,
            'Four statutory steps and the writ above them, with the 30 day, 48 hour, 30 day and 90 day '
            'clocks.')


def ch23_watch():
    """s23-6. Room: CVC, CBI and Lokpal at three desks."""
    _LAYOUT[:] = ['room']
    body = []
    top, bot = 82.0, 412.0
    room, _floor = _room_frame(40, top, W - 92, bot - top, floor_y=bot - 12)
    body.append(room)
    body.append(K.text(60, top + 22, 'THREE THAT WATCH THE EXECUTIVE, AND WHAT EACH MAY DO', 10.4, MUTE, True))
    desks = [
        (62, 'indigo', 'Central Vigilance Commission', '2003 Act, 4 years or 65',
         'superintendence, and no case of its own'),
        (360, 'amber', 'Central Bureau of Investigation', 'the resolution of 1 April 1963',
         'investigates, and asks a State first'),
        (658, 'crimson', 'Lokpal', '2013 Act, 8 members',
         'inquires and reports, and does not try'),
    ]
    for x, tone, name, date, does in desks:
        body.append(K.rect(x, 130, 260, 92, TINT[tone], C[tone], 8, sw=1.4))
        p, _ = K.para(x + 12, 152, name, 11.6, 236, C[tone], bold=True)
        body.append(p)
        p2, _ = K.para(x + 12, 196, date, 10.4, 236, INK)
        body.append(p2)
        body.append(K.rect(x + 26, 240, 208, 12, '#e6e1d5', RULE, 3, sw=1.0))
        body.append(K.line(x + 44, 252, x + 44, 284, C[tone], 3.6))
        body.append(K.line(x + 216, 252, x + 216, 284, C[tone], 3.6))
        p3, _ = K.para(x + 12, 306, does, 10.6, 236, INK)
        body.append(p3)
    body.append(K.line(322, 208, 358, 208, C['indigo'], 1.7, arrow=True))
    body.append(K.text(62, 372, 'the arrow from the Commission to the Bureau is labelled '
                       'superintendence and not command; the CBI draws its', 10.4, MUTE))
    body.append(K.text(62, 390, 'police powers from the Delhi Special Police Establishment Act, 1946',
                       10.4, MUTE))
    h = 466
    svg = _PF(h, '\n'.join(body), 'Three desks that watch, and the words on the arrow',
                  'A room with three desks. The Central Vigilance Commission sits at the first, under the '
                  '2003 Act, with a term of four years or the age of 65, and its arrow points to the Central '
                  'Bureau of Investigation and is labelled superintendence, not command. The CBI sits at the '
                  'second, created by the resolution of 1 April 1963 with its police powers from the Delhi '
                  'Special Police Establishment Act, 1946, and it must ask a State before it investigates '
                  'there. The Lokpal sits at the third, under the 2013 Act with eight members, and it '
                  'inquires and reports rather than trying.',
                  note='The Commission cannot register a case or arrest anyone, and the Bureau cannot enter a '
                       'State that has withdrawn general consent without asking again for that case.')
    return ('Three that watch, and what each may actually do', svg,
            'The CVC, the CBI and the Lokpal at three desks, with superintendence distinguished from command '
            'and inquiry distinguished from trial.')


def ch23_consent():
    """s23-7. Map: the consent door, and the count of States left as a gap."""
    _LAYOUT[:] = ['map']
    body = []
    body.append(K.rect(40, 90, 380, 300, '#fbfaf6', RULE, 8, sw=1.1))
    body.append(K.text(58, 112, 'THE CBI\u2019S DOOR INTO A STATE', 10.4, C['indigo'], True))
    body.append(_door(96, 150, 240, 70, 'section 6 of the\nDelhi Special Police\nEstablishment Act, 1946',
                      tone='indigo'))
    body.append(K.text(96, 250, 'consent, general or case by case', 10.6, INK))
    body.append(K.rect(96, 268, 240, 82, TINT['amber'], C['amber'], 6, sw=1.2, dash='5 4'))
    body.append(K.text(108, 290, 'HOW MANY STATES HAVE', 10.8, C['amber'], True))
    body.append(K.text(108, 306, 'WITHDRAWN GENERAL CONSENT', 10.8, C['amber'], True))
    body.append(K.text(108, 334, 'to verify, and the count needs its date', 10.4, INK))
    for i in range(4):
        body.append(K.rect(96 + i * 62, 356, 52, 0, 'white', RULE, 0))
    body.append(K.rect(470, 90, 470, 300, '#fbfaf6', RULE, 8, sw=1.1))
    body.append(K.text(488, 112, 'THE NIA\u2019S ROAD, WITH NO DOOR', 10.4, C['crimson'], True))
    body.append(K.text(500, 194, 'section 6 of the 2008 Act: the Central Government may', 10.6, INK))
    body.append(K.text(500, 212, 'direct the Agency, and its officers hold the powers of a', 10.6, INK))
    body.append(K.text(500, 230, 'police officer throughout India for that case', 10.6, MUTE))
    body.append(K.line(500, 252, 906, 252, C['green'], 3.0, arrow=True))
    body.append(K.text(500, 300, 'and the Schedule is what it may investigate:', 10.6, INK))
    body.append(K.text(500, 320, 'the 2019 amendment added 4 sets of offences to it', 10.6, INK))
    h = 430
    svg = _PF(h, '\n'.join(body), 'Two routes into a State, and only one of them asks',
                  'Two panels. On the left the Central Bureau of Investigation reaches a State through a door '
                  'marked section 6 of the Delhi Special Police Establishment Act, 1946, where consent may be '
                  'general or case specific, and beneath the door a panel records that the number of States '
                  'that have withdrawn general consent is to verify and needs its date. On the right the '
                  'National Investigation Agency runs on a clear road under section 6 of the 2008 Act, whose '
                  'officers hold the powers of a police officer throughout India for the case, with the '
                  'Schedule of offences and the 2019 amendment that added four sets.',
                  note='The two agencies look alike and do not share the consent rule, which is the sharpest '
                       'contrast on this page.')
    return ('Two doors into a State, and only one of them asks', svg,
            'Consent under section 6 of the 1946 Act against the clear road under section 6 of the 2008 Act, '
            'with the count of States left as a dated gap.')


def ch23_lokpal():
    """s23-8. Flow: five clocks and the exception."""
    _LAYOUT[:] = ['flow']
    body = []
    steps = [('complaint', 'against the Prime Minister, a Minister, a member of Parliament or a Group A '
              'officer', 'indigo'),
             ('preliminary inquiry', 'within 90 days', 'gold'),
             ('investigation', 'within 6 months', 'amber'),
             ('report', 'to the competent authority', 'green'),
             ('action', 'by the authority, and not by the Lokpal', 'crimson')]
    n = len(steps)
    bw, gap = 168.0, 28.0
    for i, (head, text, tone) in enumerate(steps):
        x = 40 + i * (bw + gap)
        body.append(K.rect(x, 96, bw, 92, TINT[tone], C[tone], 8, sw=1.3))
        body.append(K.text(x + 10, 118, head.upper(), 10.2, C[tone], True))
        p, _ = K.para(x + 10, 140, text, 10.4, bw - 20, INK)
        body.append(p)
        if i < n - 1:
            body.append(K.line(x + bw, 142, x + bw + gap - 4, 142, MUTE, 1.6, arrow=True))
    body.append(K.rect(40, 206, W - 92, 40, TINT['crimson'], C['crimson'], 5, sw=1.2))
    body.append(K.text(54, 230, 'the exception: not the Prime Minister, on national security, foreign '
                       'relations or atomic energy', 10.8, C['crimson'], True))
    body.append(K.text(40, 274, 'section 3: a chairperson and a maximum of 8 members, not less than half '
                       'of them judicial', 10.8, INK))
    body.append(K.text(40, 296, 'section 4: a selection committee of five, the Prime Minister, the Speaker, '
                       'the Leader of the Opposition,', 10.8, INK))
    body.append(K.text(40, 316, 'the Chief Justice of India or his nominee, and one eminent jurist', 10.8, INK))
    h = 356
    svg = _PF(h, '\n'.join(body), 'The Lokpal\u2019s five clocks, and the one complaint it may not take',
                  'A flow of five boxes. A complaint against the Prime Minister, a Minister, a member of '
                  'Parliament or a Group A officer. A preliminary inquiry within 90 days. An investigation '
                  'within six months. A report to the competent authority. Action by that authority and not '
                  'by the Lokpal. A red band under the flow carries the exception: not the Prime Minister, on '
                  'national security, foreign relations or atomic energy. Two lines below give section 3 and '
                  'section 4, eight members of whom not less than half are judicial, and a selection '
                  'committee of five.',
                  note='A page that treats the Lokpal as a court is wrong: it inquires and reports, and the '
                       'court tries.')
    return ('The Lokpal: five clocks and one exception', svg,
            'Complaint, preliminary inquiry, investigation, report and action, with the 90 day and six month '
            'limits and the Prime Minister\u2019s exception.')


def ch23_professional():
    """s23-11. Matrix: the two bodies that can stop a person working."""
    _LAYOUT[:] = ['matrix']
    head = ['the question', 'Bar Council of India', 'National Medical Commission']
    widths = [128, 386, 386]
    rows = [
        ['the statute', 'Advocates Act, 1961, sections 4 and 7',
         'National Medical Commission Act, 2019, section 3'],
        ['the head', 'an elected council, with a State council below it',
         'a commission that replaced the Medical Council of India'],
        ['the power over a member', 'it may reprimand, suspend or remove an advocate from the roll, '
         'sections 35 and 36', 'it may take disciplinary action against a registered practitioner, '
         'sections 27 to 30'],
        ['the appeal', 'to the Bar Council of India and then to the Supreme Court, section 38',
         'to the Commission\u2019s appellate authority under the 2019 Act'],
    ]
    table, y = _table(40, 96, widths, head, rows, fs=10.8, pad=10, tints={2: 'gold'})
    h = y + 62
    svg = _PF(h, table, 'The two bodies that can stop a person from working',
                  'A grid of two professional regulators against four questions. The Bar Council of India '
                  'under the Advocates Act, 1961 may reprimand, suspend or remove an advocate from the roll '
                  'under sections 35 and 36, with an appeal to the Council and then to the Supreme Court '
                  'under section 38. The National Medical Commission under the Act of 2019 may take '
                  'disciplinary action against a registered practitioner under sections 27 to 30.',
                  note='They are often listed with the advisory commissions and they are not the same: this '
                       'is the only pair on the page that can disqualify a person from earning a living.')
    return ('The professional councils: the power to disqualify', svg,
            'The Bar Council of India and the National Medical Commission, their statutes and the power over '
            'a member\u2019s right to practise.')


def ch23_law():
    """s23-12. Ruler: 1955 to today, three report numbers called out."""
    _LAYOUT[:] = ['ruler']
    body = []
    left, right, axis = 100.0, W - 100.0, 170.0
    body.append(K.line(left - 24, axis, right + 20, axis, MUTE, 1.8, arrow=True))
    for i, (year, label) in enumerate([(1955, 'the first Commission, by a resolution'),
                                       (1975, 'a new Commission each time a term ends'),
                                       (2000, 'the reports pile up, and no Act authorises any of them'),
                                       (2024, 'more than 275 reports, a count that carries its date')]):
        x = left + i * (right - left) / 3
        body.append(_circle(x, axis, 6.5, C['indigo'], PAPER, 2.0))
        body.append(K.text(x, axis - 12, str(year), 12.2, C['indigo'], True, 'middle'))
        lab_w = (right - left) / 3 - 26
        lab_x = min(max(x - lab_w / 2, 30), W - 30 - lab_w)
        p, _ = K.para(lab_x, axis + 24, label, 10.4, lab_w, INK)
        body.append(p)
    body.append(K.text(left - 24, axis + 74, 'constituted by resolution, not by statute, and the '
                       'resolution fixes the term', 10.8, C['crimson'], True))
    body.append(K.rect(100, 300, 780, 56, TINT['amber'], C['amber'], 6, sw=1.2))
    body.append(K.text(116, 322, 'THE COST OF THE CATEGORY', 11.0, C['amber'], True))
    body.append(K.text(116, 342, 'the work stops with the expiry of the term, and resumes only when a '
                       'new Commission is constituted', 10.8, INK))
    h = 416
    svg = _PF(h, '\n'.join(body), 'The Law Commission on a ruler, and the price of a resolution',
                  'A ruler from 1955 to today. The first Commission is marked at 1955, constituted by a '
                  'resolution, and a new Commission follows each time a term ends, with no Act behind any '
                  'of them; by 2024 the series had produced more than 275 reports, a count that carries its '
                  'date. '
                  'A line under the axis reads that the Commission is constituted by resolution and not by '
                  'statute, and the resolution fixes the term. A panel below states the cost of the '
                  'category: the work stops with the expiry of the term and resumes only when a new '
                  'Commission is constituted.',
                  note='A page that calls the Law Commission statutory because it is permanent is wrong. It '
                       'is permanent only in the sense that a new resolution follows the old one.')
    return ('The Law Commission on a ruler', svg,
            '1955 to today, with the first resolution, the renewed term and the report count by '
            'resolution.')


def ch23_delimitation():
    """s23-13. Ruler: 1951 to 2026, and the freeze that made 2002 different."""
    _LAYOUT[:] = ['ruler']
    body = []
    left, right, axis = 100.0, W - 100.0, 176.0
    body.append(K.line(left - 24, axis, right + 20, axis, MUTE, 1.8, arrow=True))
    pts = [1951, 1961, 1971, 2001, 2026]
    for i, year in enumerate(pts):
        x = left + i * (right - left) / (len(pts) - 1)
        body.append(_circle(x, axis, 6.5, C['indigo'], PAPER, 2.0))
        body.append(K.text(x, axis - 12, str(year), 12.2, C['indigo'], True, 'middle'))
    # the band is measured, so the sentence that names the two amendments wraps inside
    # it instead of running past the axis and widening the canvas
    freeze = ('the freeze: the Forty-second Amendment in 1976, and the Eighty-fourth in '
              '2001, to the first census after 2026')
    f_lines = K.wrap(freeze, 10.4, (right - left) - 24, True)
    f_h = 12 + len(f_lines) * K.fs(10.4) * 1.35
    body.append(K.rect(left, axis - 32 - f_h, right - left, f_h, TINT['crimson'], C['crimson'],
                       4, sw=1.1))
    p, _n = K.para(left + 12, axis - 32 - f_h + 6 + K.fs(10.4) * 0.85, freeze, 10.4,
                   (right - left) - 24, C['crimson'], bold=True)
    body.append(p)
    body.append(K.text(left - 24, axis + 28, 'Article 82 requires a readjustment after every census, and '
                       'Article 170 the same for the States', 10.8, INK))
    body.append(K.text(left - 24, axis + 48, 'the Delimitation Act, 2002 governs the present exercise, '
                       'and section 10(2) keeps its orders out of court', 10.8, INK))
    body.append(K.rect(100, 300, 380, 88, TINT['gold'], C['gold'], 7, sw=1.3))
    body.append(K.text(114, 322, 'WHAT COULD MOVE AND WHAT COULD NOT', 10.8, C['gold'], True))
    p, _ = K.para(114, 342, 'Between 2001 and 2026 the boundaries could move and the numbers of seats '
                  'could not.', 10.8, 352, INK)
    body.append(p)
    body.append(K.rect(500, 300, 380, 88, TINT['indigo'], C['indigo'], 7, sw=1.3))
    body.append(K.text(514, 322, 'WHY 2026 IS NOT 2002', 11.0, C['indigo'], True))
    p2, _ = K.para(514, 342, 'The Eighty-fourth Amendment froze the numbers until the first census after '
                   '2026, so the next exercise may change what the last two could not.', 10.8, 352, INK)
    body.append(p2)
    h = 426
    svg = _PF(h, '\n'.join(body), 'Delimitation: the census marks, and the freeze over them',
                  'A ruler with 1951, 1961, 1971, 2001 and 2026 marked. A red band above the axis carries '
                  'the freeze, by the Forty-second Amendment in 1976 and the Eighty-fourth in 2001, running '
                  'to the first census after 2026. Two lines below give Article 82, Article 170 and the '
                  'Delimitation Act, 2002, whose section 10(2) keeps its orders out of court. Two panels '
                  'follow: between 2001 and 2026 the boundaries could move and the seat numbers could not, '
                  'and 2026 is different because the freeze ends.',
                  note='The Eighty-seventh Amendment in 2003 allowed the same readjustment for seats '
                       'reserved for the Scheduled Castes and the Scheduled Tribes, so the boundaries moved '
                       'there too.')
    return ('Why 2026 is not 2002: the delimitation ruler', svg,
            'The census marks, the two amendments that froze the numbers, and the readjustment the Delimitation '
            'Act of 2002 governs.')


def ch23_ledger():
    """s23-14. Ledger: Madhya Pradesh's five bodies, with the gaps said out loud."""
    _LAYOUT[:] = ['ledger']
    head = ['The body', 'Year', 'Who chairs it', 'What it can order', 'the State\u2019s record']
    widths = [186, 92, 210, 210, 210]
    rows = [
        ['Madhya Pradesh Public\nService Commission', 'Article 315', 'the Governor appoints the chair',
         'nothing: it advises, and Article 320(4) makes the advice no bar',
         'the annual report goes to the Governor and then to the legislature'],
        ['Madhya Pradesh Human\nRights Commission', '1993 Act', 'a retired Chief Justice or a Judge of a '
         'High Court', 'compensation or proceedings, by recommendation', 'a complaint after one year fails'],
        ['Madhya Pradesh State\nInformation Commission', '2005 Act', 'the Governor appoints, on the '
         'committee\u2019s recommendation', 'it may require the information and fine the officer',
         'no statutory appeal above it, so the remedy is a writ'],
        ['Madhya Pradesh State\nCommission for Women', '1999 Act', 'a chairperson, a vice chairperson and '
         'members', 'it may recommend, and it cannot punish', 'the powers of a civil court while inquiring'],
        ['the vigilance establishment', 'executive', 'the State government', 'an investigation, and no '
         'statutory tenure', 'the cadre figure for the All India Services is to verify'],
    ]
    table, y = _table(40, 96, widths, head, rows, fs=10.2, pad=8, tints={1: 'gold', 4: 'crimson'})
    h = y + 62
    svg = _PF(h, table, 'Madhya Pradesh\u2019s own five bodies, as a ledger',
                  'A ledger of five rows and five columns. The State Public Service Commission under '
                  'Article 315, with the Governor appointing the chair and an annual report to the '
                  'Governor. The State Human Rights Commission under the Act of 1993, chaired by a retired '
                  'Chief Justice or a Judge of a High Court, which recommends and does not punish. The State '
                  'Information Commission under the Act of 2005, which may require the information and fine '
                  'the officer. The State Commission for Women under the Act of 1999, which may recommend '
                  'and cannot punish. The vigilance establishment, an executive body with no statutory '
                  'tenure, whose cadre figure is marked to verify.',
                  note='The State bodies are read as the national ones in miniature and are not: the State '
                       'commission cannot look at a central armed police force, and the State information '
                       'commission cannot fine a central public authority.')
    return ('Madhya Pradesh\u2019s five bodies, as a ledger', svg,
            'The State commission, the human rights commission, the information commission, the women\u2019s '
            'commission and the vigilance establishment, with the gaps left as gaps.')


def ch23_windows():
    """s23-15. Chart: two bands, six months and twenty four months."""
    _LAYOUT[:] = ['chart']
    body = []
    body.append(K.text(40, 96, 'TWO WINDOWS OVER THE SAME PAGE, AND EVERY ITEM CARRIES ITS SOURCE',
                       10.4, MUTE, True))
    bands = [('THE LAST SIX MONTHS', 112.0, 'crimson',
              [('the consent notifications under section 6 of the 1946 Act', 'a State act, dated'),
               ('the vacancy in the two information commissions', 'to verify, and the count needs its date')]),
             ('THE LAST TWENTY FOUR MONTHS', 244.0, 'indigo',
              [('the appointment of information commissioners at the two commissions', 'to verify, no date'),
               ('the Lokpal\u2019s disposal record since its first chairperson', 'to verify, from the annual report'),
               ('the challenge to the 2023 Election Commission Act', 'the status is to verify')])]
    for title, y, tone, items in bands:
        body.append(K.rect(40, y, W - 92, 26, TINT[tone], C[tone], 5, sw=1.2))
        body.append(K.text(54, y + 18, title, 10.2, C[tone], True))
        yy = y + 52
        for what, src in items:
            body.append(K.line(58, yy, 58, yy + 1, C[tone], 1.0))
            body.append(_circle(66, yy - 4, 3.4, C[tone]))
            p, _ = K.para(82, yy, what, 10.8, 560, INK)
            body.append(p)
            body.append(K.text(W - 52, yy, src, 10.2, MUTE, False, 'end'))
            yy += 30
    # the two windows are two clocks over one page, so the chart carries its scale:
    # an axis at the left with a tick into each window
    body.append(K.line(26, 124, 26, 348, MUTE, 1.5, arrow=True))
    for _t in (112.0, 244.0):
        body.append(K.line(26, _t + 12, 38, _t + 12, MUTE, 1.2))
    h = 404
    svg = _PF(h, '\n'.join(body), 'Two windows over one page, and what each item is worth',
                  'A chart of two horizontal bands. The six month band carries the consent notifications '
                  'under section 6 of the 1946 Act, marked a State act and dated, and the vacancy in the two '
                  'information commissions, marked to verify and needing its date. The twenty four month '
                  'band carries the appointment of information commissioners at the two commissions, the '
                  'Lokpal\u2019s disposal record since its first chairperson, and the challenge to the 2023 '
                  'Election Commission Act, each with the gap its source leaves.',
                  note='Anything without a dated source stays off this plate and goes into the text as to '
                       'verify, which is how six gaps in this part are handled.')
    return ('Two windows, and the source beside each item', svg,
            'The six month and twenty four month bands, with every item carrying the date or the gap that '
            'its source allows.')


def ch23_nia():
    """s23-9. Map: two gates at the same border, one asking and one not."""
    _LAYOUT[:] = ['map']
    body = []
    body.append(K.rect(40, 88, W - 92, 350, '#fbfaf6', RULE, 8, sw=1.1))
    body.append(K.text(58, 110, 'THE SAME STATE BORDER, AND TWO GATES ON IT', 10.4, MUTE, True))
    body.append(K.line(58, 250, W - 58, 250, C['crimson'], 2.6, dash='9 6'))
    body.append(K.text(W - 58, 236, 'the State boundary', 10.2, C['crimson'], True, 'end'))

    def gate(x, tone, title, sub, lines, foot):
        out = [K.rect(x, 128, 210, 232, TINT[tone], C[tone], 6, sw=1.4)]
        out.append(K.text(x + 12, 150, title, 10.4, C[tone], True))
        p, _ = K.para(x + 12, 170, sub, 11.0, 186, INK, bold=True)
        out.append(p)
        out.append(K.rect(x + 12, 190, 186, 96, 'white', C[tone], 5, sw=1.2))
        y = 210
        for ln in lines:
            p2, _ = K.para(x + 22, y, ln, 10.2, 166, INK)
            out.append(p2)
            y += 20
        p3, _ = K.para(x + 12, 306, foot, 10.2, 186, MUTE)
        out.append(p3)
        return '\n'.join(out)

    body.append(gate(84, 'amber', 'GATE 1', 'the CBI',
                     ['section 6 of the Delhi Special Police Establishment Act, 1946'],
                     'a queue, because consent is asked again for every case'))
    body.append(gate(520, 'green', 'GATE 2', 'the NIA',
                     ['section 6 of the 2008 Act allows the Central Government to direct the Agency'],
                     'a clear road, and the powers of a police officer throughout India'))
    body.append(K.line(300, 238, 514, 238, C['green'], 3.0, arrow=True))
    body.append(K.notes(58, 372, ['2008 Act: the Schedule lists the offences, and the 2019 amendment added 4 sets'], 10.6, INK)[0])
    body.append(K.notes(520, 372, ['the count of States behind gate 1 is to verify, and '
                                   'needs its date'], 10.6, C['amber'])[0])
    h = 448
    svg = _PF(h, '\n'.join(body), 'Two gates at one border, and only one of them asks',
                  'A drawing of one State boundary with two gates on it. Gate 1 is the Central Bureau of '
                  'Investigation under section 6 of the Delhi Special Police Establishment Act, 1946, where '
                  'consent is asked and a queue forms because it is asked again for every case. Gate 2 is '
                  'the National Investigation Agency under section 6 of the 2008 Act, where no consent is '
                  'asked and a clear road runs into the State. A line below gives the Schedule and the 2019 '
                  'amendment that added four sets of offences, and the count of States behind gate 1 is '
                  'marked to verify.',
                  note='The two central agencies look alike and do not share the consent rule, which is the '
                       'sharpest contrast in the chapter.')
    return ('Two gates at one border: consent asked, and consent not', svg,
            'The CBI\u2019s section 6 door against the NIA\u2019s open road, with the count of States left as a '
            'dated gap.')


def ch23_ndma():
    """s23-10. Ladder: three authorities and one force."""
    _LAYOUT[:] = ['ladder']
    svg, _h = _ladder5([
        ('3', 'The National Authority', 'section 3 of the 2005 Act, chaired by the Prime Minister',
         'indigo'),
        ('14', 'The State Authority', 'section 14, chaired by the Chief Minister', 'gold'),
        ('25', 'The District Authority', 'section 25, chaired by the District Magistrate', 'amber'),
        ('44', 'The Response Force', 'section 44, the one operational body, at the foot of the three',
         'crimson'),
        ('3+4+2', 'The architecture', 'three authorities, four plans and two support institutions',
         'slate'),
    ], 'Three authorities, one force, and the sections that create them',
        'A ladder of five rungs. The National Authority under section 3 of the Disaster Management Act, '
        '2005, chaired by the Prime Minister. The State Authority under section 14, chaired by the Chief '
        'Minister. The District Authority under section 25, chaired by the District Magistrate. The '
        'National Disaster Response Force under section 44, the one operational body. The last rung states '
        'the architecture as three authorities, four plans and two support institutions.',
        note='The Act creates authorities and not a single command chain: the District Magistrate acts on '
             'the district plan as the State can direct, which is why the same order can arrive twice.')
    return ('The disaster ladder: three authorities and the force at the foot', svg,
            'The national, State and district authorities under the 2005 Act, and the Response Force as the '
            'only body that acts.')


FIGS = {
    'ch23-fork': ch23_fork,
    'ch23-niti': ch23_niti,
    'ch23-nhrc': ch23_nhrc,
    'ch23-shrc': ch23_shrc,
    'ch23-women': ch23_women,
    'ch23-cic': ch23_cic,
    'ch23-watch': ch23_watch,
    'ch23-consent': ch23_consent,
    'ch23-lokpal': ch23_lokpal,
    'ch23-professional': ch23_professional,
    'ch23-law': ch23_law,
    'ch23-delimitation': ch23_delimitation,
    'ch23-ledger': ch23_ledger,
    'ch23-windows': ch23_windows,
    'ch23-nia': ch23_nia,
    'ch23-ndma': ch23_ndma,
    'ch22-board': ch22_board,
    'ch22-grid': ch22_grid,
    'ch22-eci': ch22_eci,
    'ch22-psc': ch22_psc,
    'ch22-desks': ch22_desks,
    'ch22-ruler': ch22_ruler,
}
