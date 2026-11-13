"""The drawings for chapter 10, System of Government, and chapter 11, Union Executive.

The primitives are the ones built for chapters 22 and 23: the measured table,
the room frame, the flow, the ladder and the plate frame that tells the checker a
drawing is meant to be read. This module adds three local carriers the specs ask
for and figkit does not have: a tile board, a ruler and a two or three pronged
fork.
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import figkit as K
import figures_ch2223 as B

W, INK, MUTE, RULE, PAPER = B.W, B.INK, B.MUTE, B.RULE, B.PAPER
C, TINT = B.C, B.TINT
_cell, _table = B._cell, B._table
_room_frame, _chair, _door, _tray, _clock = (B._room_frame, B._chair, B._door, B._tray, B._clock)
_flow_steps, _ladder5, _circle = B._flow_steps, B._ladder5, B._circle
_LAYOUT = B._LAYOUT


def _PF(h, body, title, aria, note=''):
    if isinstance(body, (list, tuple)):
        body = '\n'.join(str(x) for x in body if x)
    return B._PF(h, body, title, aria, note=note)


# ---------------------------------------------------------------- local carriers
def _tiles(items, cols, x0=40.0, y0=100.0, cw=200.0, ch=104.0, gap=10.0,
           tone='indigo', head_size=11.2, body_size=10.6):
    """A board of cards. items = [(head, body)] and the grid is filled by row."""
    out = []
    for i, (head, body) in enumerate(items):
        r, c = divmod(i, cols)
        out.append(_cell(x0 + c * (cw + gap), y0 + r * (ch + gap), cw, ch,
                         head, body, tone, hs=head_size, bs=body_size))
    rows = (len(items) + cols - 1) // cols
    return '\n'.join(out), y0 + rows * (ch + gap)


def _ruler(marks, axis=170.0, left=96.0, right=None, tick=12.4, lab=10.6,
           caption='', caption_left='', caption_right='', tone='indigo'):
    """A ruler. marks = [(label, text)] spread evenly, never to scale."""
    right = right if right is not None else W - 96.0
    out = [K.line(left - 20, axis, right + 16, axis, MUTE, 1.8, arrow=True)]
    n = max(1, len(marks) - 1)
    step = (right - left) / n
    for i, (label, text) in enumerate(marks):
        x = left + i * step
        out.append(_circle(x, axis, 6.5, C[tone], PAPER, 2.0))
        out.append(K.text(x, axis - 12, str(label), tick, C[tone], True, 'middle'))
        if text:
            lab_w = min(step - 24, 240.0)
            lab_x = min(max(x - lab_w / 2, 30), W - 30 - lab_w)
            p, _ = K.para(lab_x, axis + 22, text, lab, lab_w, INK)
            out.append(p)
    if caption_left:
        out.append(K.text(left - 20, axis + (74 if caption else 52), caption_left, 10.2, MUTE))
    if caption_right:
        out.append(K.text(right + 16, axis + (74 if caption else 52), caption_right, 10.2,
                          MUTE, False, 'end'))
    if caption:
        out.append(K.text(left - 20, axis + 74, caption, 10.4, MUTE))
    return '\n'.join(out)


def _fork(hub, prongs, hub_w=150.0, row_h=98.0, y0=92.0):
    """A fork: one hub, and prongs to the right, each with a title, a body and a note.

    The row is measured, not assumed. A prong's two columns wrap their text at the
    width the drawing gives them, and the row is the taller of the two plus its
    padding, so a row drawn on a narrower canvas grows downward instead of writing
    past the bottom of the plate. `row_h` is the floor, not the answer.
    """
    n = len(prongs)
    route_w = 306.0
    # The right hand column starts at spine_x + 390, not at the page margin, so its
    # width is what is left from there. Taking it from the margin instead wrote a
    # hundred units past the canvas and the canvas was widened to hold the word.
    spine_x = 132.0 + 96
    decide_w = W - 40 - (spine_x + 390)
    line = K.fs(10.8) * 1.35
    heights = []
    for _title, body, why, _tone in prongs:
        nb = len(K.wrap(body, 10.8, route_w))
        nw = len(K.wrap(why, 10.8, decide_w))
        heights.append(max(row_h, 40 + (nb - 1) * line + 12,
                           22 + (nw - 1) * line + 12))
    hub_x, hub_y = 132.0, y0 + heights[0] / 2
    out = []
    out.append(K.rect(hub_x - 68, hub_y - 44, 136, 88, TINT['slate'], C['slate'], 8, sw=1.4))
    p, _ = K.para(hub_x - 58, hub_y - 20, hub, 11.4, 116, INK, bold=True)
    out.append(p)
    tops, y = [], y0
    for h in heights:
        tops.append(y)
        y += h + 10
    out.append(K.line(hub_x + 68, hub_y, spine_x, hub_y, C['slate'], 1.6))
    out.append(K.line(spine_x, tops[0] + heights[0] / 2, spine_x,
                      tops[-1] + heights[-1] / 2, C['slate'], 1.6))
    for i, (title, body, why, tone) in enumerate(prongs):
        y, rh = tops[i], heights[i]
        out.append(K.line(spine_x, y + rh / 2, spine_x + 30, y + rh / 2, C[tone], 1.6, arrow=True))
        out.append(K.rect(spine_x + 34, y, 330, rh, TINT[tone], C[tone], 7, sw=1.3))
        out.append(K.text(spine_x + 46, y + 22, title.upper(), 10.6, C[tone], True))
        p, _ = K.para(spine_x + 46, y + 40, body, 10.8, route_w, INK)
        out.append(p)
        out.append(K.rect(spine_x + 378, y, W - 40 - (spine_x + 378), rh, 'white', RULE, 7, sw=1.0))
        p2, _ = K.para(spine_x + 390, y + 22, why, 10.8, decide_w, INK)
        out.append(p2)
    out.append(K.text(spine_x + 34, y0 - 14, 'THE ROUTE', 10.2, MUTE, True))
    out.append(K.text(spine_x + 378, y0 - 14, 'WHAT IT DECIDES', 10.2, MUTE, True))
    return '\n'.join(out), tops[-1] + heights[-1] + 26


# ---------------------------------------------------------------- chapter 10
def ch10_fork():
    """s10-0. Fork: where the executive comes from, and four consequences."""
    _LAYOUT[:] = ['fork']
    prongs = [
        ('drawn from the House', 'Articles 74 and 75: the Council of Ministers comes out of the '
         'House of the People and answers to it',
         'tenure: no fixed term, the House can end it any day; accountability: continuous, by '
         'question and by vote; deadlock: none, the executive falls; head of state: a President '
         'who does not govern', 'indigo'),
        ('elected separately', 'the American answer since 1787: the President is chosen by the '
         'people and not by the Congress',
         'tenure: fixed and not removable by the legislature; accountability: at the next '
         'election only; deadlock: possible, and no constitutional answer; head of state: the '
         'same person who governs', 'amber'),
    ]
    body, end = _fork('Where does the executive come from?', prongs, row_h=118.0)
    note = ('The choice is not about the name of the system. It is about whether the legislature '
            'makes the executive, and tenure, accountability, deadlock and the head of state all '
            'follow from that one answer.')
    h = end + 22
    svg = _PF(h, body, 'One question, two answers, four consequences',
              'A fork with two prongs from a hub that asks where the executive comes from. The '
              'first prong is the executive drawn from the House under Articles 74 and 75, and the '
              'consequences are no fixed term, continuous accountability, no deadlock and a head of '
              'state who does not govern. The second prong is an executive elected separately, as '
              'in the United States since 1787, and the consequences are a fixed term, '
              'accountability only at the next election, a possible deadlock with no constitutional '
              'answer, and one person who is both head of state and head of government.',
              note=note)
    return ('One question, two answers, and the four things that follow', svg,
            'Where the executive comes from decides the tenure, the accountability, the deadlock '
            'and the head of state, and nothing else has to be decided separately.')


def ch10_models():
    """s10-1. Matrix: three models against four questions."""
    _LAYOUT[:] = ['matrix']
    head = ['', 'parliamentary', 'presidential', 'semi presidential']
    rows = [
        ['who elects the executive', 'the legislature, or the majority in it',
         'the people, separately', 'the people elect the President, who appoints a Prime Minister'],
        ['may a Minister sit in the House', 'he must, or must join within 6 months',
         'no: the separation is a rule of the design', 'yes: the Prime Minister sits in the House'],
        ['the fixed term', 'none: the House can end it any day', 'fixed, and the legislature cannot end it',
         'fixed for the President, not for the Prime Minister'],
        ['the deadlock device', 'the House can be dissolved, or the executive falls',
         'the courts and the calendar', 'the President may dissolve the House'],
    ]
    body, end = _table(40, 96, [184, 244, 232, 240], head, rows, fs=10.6)
    body += '\n' + K.notes(40, end + 18, ['the years the three were written: India 1950, the United States 1787, the French Fifth Republic 1958'], 10.4, MUTE)[0]
    body += '\n' + K.notes(40, end + 38, ['a fourth answer is sometimes asked: Switzerland elects a collegial executive of 7 members, with no prime minister at all'], 10.4, MUTE)[0]
    body, h = K.decides(body, end + 104,
                        'Read down the four rows, the presidential column is the only one that '
                        'fixes the executive and the legislature against each other on purpose, '
                        'and the parliamentary column is the only one that leaves the House a way '
                        'to end the executive any day. India chose the second.')
    svg = _PF(h, body, 'Three models, four questions, and the years they were written',
              'A matrix of three columns for the parliamentary, presidential and semi presidential '
              'forms and four rows: who elects the executive, whether a Minister may sit in the '
              'House, the fixed term and the deadlock device. Below the table are the years the '
              'three were written, India in 1950, the United States in 1787 and the French Fifth '
              'Republic in 1958, and a line on the Swiss collegial executive of seven members.',
              note='A country does not have to choose between the first two: the French Fifth '
                   'Republic of 1958 is the third, and Switzerland is the fourth.')
    return ('Three models, and the four questions that separate them', svg,
            'Parliamentary, presidential and semi presidential against the four questions, with the '
            'year each was written.')


def ch10_board():
    """s10-2. Tile board: the Assembly's three reasons, and the fourth card."""
    _LAYOUT[:] = ['board']
    body = [K.text(40, 92, 'THE THREE REASONS ON THE RECORD', 10.6, C['indigo'], True)]
    cards = [
        ('a rival centre of power', 'a directly elected President would be chosen by a nation wide '
         'campaign along lines of religion and region, and would stand beside the Prime Minister '
         'as a second centre of authority'),
        ('no answer to a split', 'the presidential form offers no constitutional answer when the '
         'President and the legislature belong to different parties, and the Assembly wanted an '
         'answer written down'),
        ('control that does not stop', 'the parliamentary form gives the House a continuous '
         'control, by question and by vote, which a fixed term removes at the moment it begins'),
    ]
    tiles, y = _tiles(cards, 3, x0=40, y0=102, cw=294, ch=150, gap=12, tone='indigo')
    body.append(tiles)
    y += 26
    body.append(K.rect(40, y, W - 92, 92, 'white', C['crimson'], 7, sw=1.2, dash='5 4'))
    body.append(K.text(56, y + 24, 'WHAT THE ASSEMBLY DID NOT CONSIDER', 10.6, C['crimson'], True))
    p, _ = K.para(56, y + 44,
                  'Prestige was not among the reasons: the members did not adopt the Westminster '
                  'form because it was British. The provinces had worked a ministry responsible to '
                  'an elected legislature since 1937 under the Government of India Act, 1935, so '
                  'the choice in 1948 had 11 years of Indian practice behind it.', 10.8,
                  W - 92 - 32, INK)
    body.append(p)
    end = y + 92
    body, h = K.decides(body, end + 30,
                        'Each of the three reasons is a way of answering a conflict, and the fourth '
                        'card is not a reason at all: it is a record that the Assembly had already '
                        'worked the model for eleven years, which is why a candidate who writes '
                        '"prestige" or "familiarity" as the reason has written the wrong answer.')
    svg = _PF(h, body, 'Three reasons, and the one that is not a reason',
              'A board of three cards, each carrying one of the Assembly reasons for the '
              'parliamentary form: a directly elected President would become a rival centre of '
              'power chosen along lines of religion and region, the presidential form gives no '
              'constitutional answer when President and legislature differ, and the parliamentary '
              'form gives the House a continuous control. Below them a fourth card is set apart, '
              'headed what the Assembly did not consider, and it records that prestige was not a '
              'reason and that eleven provinces had worked the model since 1937.',
              note='All three reasons are about conflict: how a conflict between the two organs is '
                   'to be answered, and who is to be able to end it.')
    return ('Three reasons on the record, and the one card that is not a reason', svg,
            'A rival centre of power, no answer to a split, and control that does not stop, with '
            'prestige named as the reason that was not used.')


def ch10_flow():
    """s10-3. Flow: five steps from the election to the control."""
    _LAYOUT[:] = ['flow']
    steps = [
        ('the House is elected', 'Article 85 keeps the sessions going, and the House is elected '
         'for 5 years', 'indigo'),
        ('the Prime Minister is appointed', 'Article 75(1): the President appoints, and the '
         'appointment follows the majority', 'indigo'),
        ('the Council is formed', 'Article 75(5): a Minister who is not a member must become one '
         'within 6 months', 'amber'),
        ('the Council is responsible', 'Article 75(3): collectively responsible to the House of '
         'the People', 'crimson'),
        ('the House can end it', 'Article 78 keeps the information flowing, and a vote of no '
         'confidence ends the government', 'crimson'),
    ]
    body, end = _flow_steps(steps, w=W, pad=40, gap=14)
    body += '\n' + K.text(40, end + 4,
                          'the six clauses that carry the system: 74(1), 75(1), 75(3), 75(5), 78 '
                          'and 85', 10.4, MUTE)
    h = end + 26
    svg = _PF(h, body, 'Five steps from the election to the control',
              'A flow of five boxes: the House is elected and kept in session by Article 85, the '
              'Prime Minister is appointed by the President under Article 75(1), the Council is '
              'formed with the six month rule of Article 75(5) for a Minister who is not a member, '
              'the Council is collectively responsible to the House of the People under Article '
              '75(3), and the House can end the government, with Article 78 keeping the information '
              'flowing.',
              note='No single article creates the system. Six clauses do, and the last of them is '
                   'the one that gives the House its power over the executive.')
    return ('Five steps, and the six clauses behind them', svg,
            'Election, appointment, composition, responsibility and control, with the article on '
            'each box.')


def ch10_britain():
    """s10-4. Matrix: India against Britain in six rows."""
    _LAYOUT[:] = ['matrix']
    head = ['the question', 'India', 'Britain']
    rows = [
        ['is there a written constitution', 'yes, with judicial review', 'no: an unwritten one'],
        ['who is the head of state', 'an elected President, Article 52', 'a hereditary monarch'],
        ['is power divided', 'yes: the States have their own executives, Articles 153 to 167',
         'no: a unitary state'],
        ['is there an anti defection rule', 'yes: the Tenth Schedule, 1985',
         'no: party discipline only'],
        ['can a court strike an amendment', 'yes, if it damages the basic structure',
         'no: Parliament is sovereign'],
        ['is the second chamber elected', 'yes: Article 80, elected by the legislatures',
         'no: the House of Lords'],
    ]
    body, end = _table(40, 96, [212, 356, 300], head, rows, fs=10.6)
    body += '\n' + K.notes(40, end + 18, ['the States are the same design in miniature: Articles 153 to 167 against Articles 52 to 78'], 10.4, MUTE)[0]
    body += '\n' + K.notes(40, end + 38, ['with three differences: the Governor has a discretion written into Article 163, no emergency power except the report under Article 356, and a reservation for the President under Article 200'], 10.4, MUTE)[0]
    body, h = K.decides(body, end + 60,
                        'All six rows differ, and they are not six of a kind: four are limits '
                        'written into a text, the constitution, the head of state, the division of '
                        'power and the second chamber, and two are remedies Britain does not have, '
                        'the anti defection rule and the review of an amendment.')
    svg = _PF(h, body, 'India against Britain, in six rows',
              'A matrix of six rows comparing India with Britain: a written constitution with '
              'judicial review against an unwritten one, an elected President against a hereditary '
              'monarch, a federal division under Articles 153 to 167 against a unitary state, the '
              'anti defection rule of the Tenth Schedule of 1985 against party discipline alone, a '
              'court that can strike an amendment that damages the basic structure against '
              'parliamentary sovereignty, and an elected second chamber under Article 80 against '
              'the House of Lords.',
              note='India is a parliamentary executive inside a federal constitution, and the '
                   'federal half is what Britain does not have at all.')
    return ('India against Britain, and the six rows that differ', svg,
            'Written constitution, elected head, federal division, anti defection, basic '
            'structure and an elected second chamber.')


def ch10_cost():
    """s10-5. Fork: the three costs and the three remedies."""
    _LAYOUT[:] = ['fork']
    prongs = [
        ('instability', 'governments that could not last: 1979, 1990, and the four elections '
         'between 1996 and 1999',
         'the remedy that was used is the floor test, and the one the Commission of 2002 proposed '
         'is a smaller Council', 'crimson'),
        ('weak legislative control', 'a government that holds the agenda and the whip controls the '
         'House it is supposed to answer to',
         'the remedy is the committee system, and the Commission of 2002 named it along with the '
         'size of the Council', 'amber'),
        ('the Governor route', 'a Union government acting in a State through a Governor, which is '
         'the federal cost of the model',
         'the remedy is the Governor discretion narrowed, and the Commission reported in 2002',
         'indigo'),
    ]
    body, end = _fork('The cost of the model', prongs, row_h=112.0)
    note = ('The National Commission to Review the Working of the Constitution was appointed in '
            '2000 under Justice M.N. Venkatachaliah and reported in 2002. It considered the '
            'presidential form and recommended that the parliamentary system be retained, with '
            'changes to the size of the Council, the anti defection law and the Governor '
            'discretion.')
    h = end + 22
    svg = _PF(h, body, 'Three costs, and the three remedies that answer them',
              'A fork with three prongs from a hub labelled the cost of the model. The first prong '
              'is instability, with the governments of 1979 and 1990 and the four elections between '
              '1996 and 1999, answered by the floor test. The second is weak legislative control, '
              'answered by the committee system. The third is the Governor route, a Union '
              'government acting in a State through a Governor, answered by narrowing the '
              'discretion.',
              note=note)
    return ('Three costs, and the remedies that answer each', svg,
            'Instability, weak legislative control and the Governor route, with the Indian evidence '
            'and the reform proposed for each.')


def ch10_tests():
    """s10-6. Matrix: six tests, and who wins each."""
    _LAYOUT[:] = ['matrix']
    head = ['the test', 'the answer in India', 'the article']
    rows = [
        ['who appoints the ministers', 'the President, on the advice of the Prime Minister', '75(1)'],
        ['who can dismiss them', 'the House of the People, by a vote', '75(3)'],
        ['must a Minister be a member', 'not at once: 6 months are allowed', '75(5)'],
        ['is the term fixed', 'no: the House can be dissolved', '85'],
        ['who controls the purse', 'the House of the People', '112 and 113'],
        ['who can dissolve the House', 'the President, on the advice of the Council', '85(2)'],
    ]
    body, end = _table(40, 96, [250, 420, 150], head, rows, fs=10.6,
                       tints={5: 'crimson'})
    body += '\n' + K.text(40, end + 22,
                          'the sixth row is the only test that runs to the executive, and it is '
                          'tinted for that reason', 10.4, C['crimson'], True)
    body += '\n' + K.notes(40, end + 42, ['S.R. Bommai held that a majority is decided on the floor of the House, and Kuldip Nayar held that the parliamentary'], 10.4, MUTE)[0]
    body += '\n' + K.text(40, end + 60,
                          'system is part of the basic structure', 10.4, MUTE)
    body, h = K.decides(body, end + 140,
                        'Four of the six answers run to the legislature, the purse runs to the '
                        'House of the People and the dissolution runs to the executive, and a '
                        'reader who can say which row is which has the whole test.')
    svg = _PF(h, body, 'Six tests, and the one that runs the other way',
              'A matrix of six tests with the Indian answer and the article against each: who '
              'appoints the ministers at Article 75(1), who can dismiss them at 75(3), whether a '
              'Minister must be a member at 75(5), whether the term is fixed at 85, who controls '
              'the purse at Articles 112 and 113, and who can dissolve the House at 85(2). The '
              'sixth row is boxed in red because it is the only test that runs to the executive.',
              note='India answers the first four tests in favour of the legislature, the fifth in '
                   'favour of the House of the People, and the sixth in favour of the executive, '
                   'which is why the system is parliamentary and not pure.')
    return ('Six tests, and the sixth one that runs to the executive', svg,
            'Who appoints, who dismisses, whether a Minister must sit, the term, the purse and the '
            'dissolution, with the article on each.')


def ch10_errors():
    """s10-7. Board: four wrong statements and their corrections."""
    _LAYOUT[:] = ['board']
    cards = [
        ('the President is the head of government', 'Article 74 makes him the head of state, '
         'bound by the advice of the Council of Ministers'),
        ('the Council is responsible to Parliament', 'Article 75(3) says the House of the People, '
         'and the Council of States cannot pass a vote that ends a government'),
        ('a Minister must be a member when appointed', 'Article 75(5) allows 6 months, and the '
         'seat must be in either House'),
        ('the size of the Council is fixed in the Constitution', 'the cap of 15 per cent is in '
         'Article 75(1A), inserted in 2003'),
    ]
    body = [K.text(40, 92, 'FOUR STATEMENTS THE EXAMINATION SETS, AND THE CORRECTION', 10.6,
                   C['crimson'], True)]
    y = 104.0
    for wrong, right in cards:
        body.append(K.rect(40, y, 392, 84, TINT['crimson'], C['crimson'], 7, sw=1.2))
        p, _ = K.para(54, y + 24, wrong, 11.0, 364, INK, bold=True)
        body.append(p)
        body.append(K.line(440, y + 42, 470, y + 42, C['green'], 2.0, arrow=True))
        body.append(K.rect(476, y, W - 40 - 476, 84, TINT['green'], C['green'], 7, sw=1.2))
        p2, _ = K.para(490, y + 26, right, 10.8, W - 40 - 476 - 28, INK)
        body.append(p2)
        y += 96
    h = y + 12
    svg = _PF(h, body, 'The four errors, and the clause that answers each',
              'A board of four rows. On the left of each row is a wrong statement, and on the '
              'right, after an arrow, the correction: that the President is the head of government '
              'is answered by Article 74 and the binding advice; that the Council is responsible to '
              'Parliament is answered by Article 75(3) and the House of the People; that a Minister '
              'must be a member when appointed is answered by the 6 months allowed under Article '
              '75(5); and that the size of the Council is fixed in the Constitution is answered by '
              'Article 75(1A) and the 15 per cent cap inserted in 2003.',
              note='All four statements are false in the same way: each replaces a clause with an '
                   'assumption, and the clause is on the right of the row.')
    return ('Four errors, and the clause that answers each', svg,
            'Head of government, responsibility to Parliament, membership at appointment, and the '
            'size of the Council, each with the article that settles it.')


def ch10_bhopal():
    """s10-8. Room: the floor test in the Madhya Pradesh Assembly, 19 March 2020."""
    _LAYOUT[:] = ['room']
    body = []
    room, _floor = _room_frame(40, 82, W - 92, 336, floor_y=402)
    body.append(room)
    body.append(K.text(60, 106, 'THE ORDER OF 19 MARCH 2020, FOR A TEST ON 20 MARCH', 11.2,
                       MUTE, True))
    body.append(_chair(64, 126, 208, 46, 'crimson', "the Speaker's chair",
                       'where the division is counted'))
    body.append(_chair(64, 210, 208, 46, 'indigo', '230 members', '116 is the majority'))
    body.append(_chair(64, 294, 208, 46, 'amber', "the observer's table",
                       'appointed by the Court'))
    body.append(K.rect(310, 126, 292, 118, 'white', C['amber'], 7, sw=1.2, dash='5 4'))
    body.append(K.text(324, 150, 'THE ORDER', 11.2, C['amber'], True))
    p, _ = K.para(324, 170,
                  'the test is held on a date the Court fixes, by show of hands, videographed, '
                  'with an observer appointed and the whole to be done by 5 p.m.', 11.0, 264, INK)
    body.append(p)
    body.append(K.rect(640, 126, 292, 168, TINT['green'], C['green'], 7, sw=1.3))
    body.append(K.text(654, 150, 'WHAT THE ORDER SETTLED', 11.2, C['green'], True))
    p2, _ = K.para(654, 170, 'that a majority must be proved on the floor of the House and cannot '
                   'be claimed in a letter to the Governor. The House was never counted: the Chief '
                   'Minister resigned on the morning the test was due.', 11.0, 264, INK)
    body.append(p2)
    body.append(K.line(606, 210, 634, 210, C['green'], 1.7, arrow=True))
    body.append(K.text(64, 392, 'the Court has ordered a floor test in State assemblies in 2016, '
                       '2017, 2019, 2020 and 2021', 11.2, MUTE))
    h = 448
    svg = _PF(h, body, 'The order for a floor test in Bhopal, 19 March 2020',
              'A room laid out as the Madhya Pradesh Assembly, with the order of 19 March 2020 '
              'posted in it. Three seats on the left: the Speaker chair where a division would be '
              'counted, the 230 members with 116 as the majority, and the observer table appointed '
              'by the order of the Court. The panel in the middle carries the order: a test on a '
              'date the Court fixes, by show of hands, videographed, an observer appointed, all by '
              '5 p.m. The panel on the right, reached by an arrow from it, states what the order '
              'settled, that a majority must be proved on the floor and cannot be claimed in a '
              'letter to the Governor, and that the House was never counted because the Chief '
              'Minister resigned on the morning the test was due.',
              note='The Court has ordered a floor test in State assemblies in 2016, 2017, 2019, '
                   '2020 and 2021, which makes the test the standard remedy and not an occasional '
                   'one.')
    return ('A majority is counted, not claimed', svg,
            'The Speaker chair, the 230 members and the 116 that make a majority, the observer '
            'table, and the order of 19 March 2020 that fixed a test for the next day which a '
            'resignation overtook.')


def ch10_windows():
    """s10-9. Chart: two bands, the form of government debate and the anti defection litigation."""
    _LAYOUT[:] = ['chart']
    body = [K.text(40, 96, 'TWO ARGUMENTS, AND WHERE EACH ONE STANDS', 10.4, MUTE, True)]
    bands = [('THE FORM OF GOVERNMENT', 112.0, 'indigo',
              [('the Commission of 2002 considered the presidential form and kept the '
                'parliamentary one', 'reported 2002'),
               ('no government has reopened the choice of the form since', 'settled')]),
             ('THE ANTI DEFECTION LAW', 244.0, 'crimson',
              [('the Speaker decides a defection case, and the question whether that decision is '
                'final', 'the Tenth Schedule, 1985'),
               ('the Maharashtra case of 2024: the decision is subject to judicial review and must '
                'be taken within a reasonable time', 'the Court, 2024'),
               ('the specific defection orders in that litigation', 'to verify')])]
    for title, y, tone, items in bands:
        body.append(K.rect(40, y, W - 92, 26, TINT[tone], C[tone], 5, sw=1.2))
        body.append(K.text(54, y + 18, title, 10.2, C[tone], True))
        yy = y + 50
        for what, src in items:
            body.append(_circle(66, yy - 4, 3.4, C[tone]))
            p, _ = K.para(82, yy, what, 10.6, 540, INK)
            body.append(p)
            body.append(K.text(W - 52, yy, src, 10.2, MUTE, False, 'end'))
            yy += 32
        if y == 244.0:
            end = yy
    body, h = K.decides(body, end + 22,
                        'The upper band closed in 2002 and the lower one did not: the form of '
                        'government has not been reopened, and the reach of the Speaker\'s decision '
                        'is still being decided, which is why only one of the two belongs in an '
                        'answer as settled.')
    svg = _PF(h, body, 'Two arguments, and the state of each',
              'A chart of two bands. The form of government band records that the Commission of '
              '2002 considered the presidential form and kept the parliamentary one, and that no '
              'government has reopened the choice since. The anti defection band records that the '
              'Speaker decides a defection case under the Tenth Schedule of 1985, that the '
              'Maharashtra case of 2024 held the decision subject to judicial review and required '
              'it within a reasonable time, and that the specific orders in that litigation are to '
              'verify.',
              note='One argument is settled and the other is not, and a page that treats the two '
                   'the same way is wrong about both.')
    return ('One argument settled, one live', svg,
            'The form of government, closed since 2002, against the anti defection litigation, '
            'which is live.')


FIGS = {
    'ch10-fork': ch10_fork,
    'ch10-models': ch10_models,
    'ch10-board': ch10_board,
    'ch10-flow': ch10_flow,
    'ch10-britain': ch10_britain,
    'ch10-cost': ch10_cost,
    'ch10-tests': ch10_tests,
    'ch10-errors': ch10_errors,
    'ch10-bhopal': ch10_bhopal,
    'ch10-windows': ch10_windows,
}


# ---------------------------------------------------------------- chapter 11
def ch11_offices():
    """s11-0. Tile board: five offices, their article ranges, and the 13 article bar."""
    _LAYOUT[:] = ['board']
    body = [K.text(40, 92, 'FIVE OFFICES, AND THE ARTICLES THAT MAKE THEM', 10.6, C['indigo'], True)]
    cards = [('President', 'Article 52\nArticles 54 and 55 for the election'),
             ('Vice President', 'Articles 63 to 71'),
             ('Prime Minister', 'Article 74, and 75(1) for the appointment'),
             ('Council of Ministers', 'Articles 74 and 75\nArticle 75(1A) for the size'),
             ('Attorney General', 'Article 76')]
    tiles, y = _tiles(cards, 5, x0=40, y0=102, cw=172, ch=112, gap=8, tone='indigo',
                      head_size=11.0, body_size=10.2)
    body.append(tiles)
    y += 24
    body.append(K.text(40, y, 'THE ARTICLE MAP: FIVE OFFICES, IN THE ORDER THE ARTICLES RUN',
                       10.4, C['amber'], True))
    y += 12
    spans = [('52', 48), ('54 to 55', 95), ('56 to 62', 115), ('63 to 71', 125),
             ('72', 48), ('74 and 75', 105), ('76', 52), ('78', 48)]
    # The bar is the article number line, so it carries the number line: an axis
    # above the spans, in the order the articles run, which is the order the five
    # offices were written into the Constitution.
    body.append(K.line(40, y - 6, 40 + sum(w + 6 for _l, w in spans) - 6, y - 6,
                       MUTE, 1.3, arrow=True))
    x = 40.0
    for label, w in spans:
        body.append(K.rect(x, y, w, 34, TINT['amber'], C['amber'], 5, sw=1.1))
        body.append(K.text(x + w / 2, y + 22, label, 10.4, INK, True, 'middle'))
        body.append(K.line(x + w / 2, y - 8, x + w / 2, y - 2, MUTE, 1.0))
        x += w + 6
    y += 34
    body.append(K.notes(40, y + 24, ['the Comptroller and Auditor General, appointed by the President by warrant under Article 148(1), with his tenure and duties in a statute, has his own map in chapter 22'], 10.4, MUTE)[0])
    h = y + 78
    svg = _PF(h, body, 'Five offices, their articles, and the order the articles run',
              'A board of five cards, one for each office of the Union executive: the President '
              'under Article 52 with Articles 54 and 55 for the election, the Vice President under '
              'Articles 63 to 71, the Prime Minister under Article 74 with Article 75(1), the '
              'Council of Ministers under Articles 74 and 75 with the size in Article 75(1A), and '
              'the Attorney General under Article 76. Below the board a bar sets the spans in the '
              'order the articles run: 52 for the President, 54 and 55 for the election, 56 to 62 '
              'for the term and the removal, 63 to 71 for the Vice President, 72 for the pardon, '
              '74 and 75 for the Council, 76 for the Attorney General and 78 for the Prime '
              'Minister duties.',
              note='Two of the five are elected, three are appointed, and the Comptroller and '
                   'Auditor General belongs to the other map because he is appointed by the '
                   'President by warrant under Article 148(1) and a statute governs his tenure and '
                   'his duties, not his appointment.')
    return ('Five offices, and the articles that make them', svg,
            'The President, the Vice President, the Prime Minister, the Council and the Attorney '
            'General, with the article range of each.')


def ch11_college():
    """s11-1. Flow: four doors into one box, two of them shut."""
    _LAYOUT[:] = ['flow']
    body = [K.text(40, 92, 'WHO WALKS IN, AND WHO IS LEFT OUTSIDE', 10.6, MUTE, True)]
    doors = [('elected MPs', 'the elected members of both Houses', 'open', 'indigo', 110.0),
             ('elected MLAs', 'the elected members of the Assemblies, and since 1992 of Delhi '
              'and Puducherry', 'open', 'indigo', 190.0),
             ('nominated members', 'of either House: they do not vote for the President',
              'shut', 'crimson', 272.0),
             ('Legislative Councils', 'every MLC, in every State that has a Council',
              'shut', 'crimson', 352.0)]
    for label, sub, state, tone, y in doors:
        body.append(K.rect(40, y, 300, 72, TINT[tone] if state == 'open' else 'white',
                           C[tone], 7, sw=1.4, dash=None if state == 'open' else '5 4'))
        body.append(K.text(54, y + 24, label, 11.2, C[tone], True))
        p, _ = K.para(54, y + 42, sub, 10.2, 274, INK)
        body.append(p)
        body.append(K.line(346, y + 36, 430, 240, C[tone], 1.8 if state == 'open' else 1.4,
                           dash=None if state == 'open' else '4 4',
                           arrow=state == 'open'))
        if state == 'shut':
            body.append(K.line(352, y + 28, 372, y + 44, C['crimson'], 2.2))
            body.append(K.line(372, y + 28, 352, y + 44, C['crimson'], 2.2))
    body.append(K.rect(436, 190, 300, 100, TINT['gold'], C['gold'], 8, sw=1.5))
    body.append(K.text(450, 214, 'THE ELECTORAL COLLEGE', 10.6, C['gold'], True))
    p, _ = K.para(450, 234, 'Article 54: the elected members of both Houses and the elected '
                  'members of the Assemblies of the States', 10.4, 272, INK)
    body.append(p)
    body.append(K.rect(752, 190, 180, 100, 'white', C['green'], 7, sw=1.2))
    body.append(K.text(766, 214, 'WHO DECIDES', 10.4, C['green'], True))
    p2, _ = K.para(766, 234, 'the Supreme Court, Article 71: exclusive, original and final',
                   10.2, 152, INK)
    body.append(p2)
    body.append(K.line(742, 240, 748, 240, C['green'], 1.6, arrow=True))
    body.append(K.notes(40, 448, ['the Seventieth Amendment, 1992: the elected members of the Assemblies of Delhi and Puducherry were added to the college'], 10.4, MUTE)[0])
    h = 496
    svg = _PF(h, body, 'The college as four doors, two of them shut',
              'Four doors into one box. Two are open: the elected members of both Houses and the '
              'elected members of the Assemblies, including since the Seventieth Amendment of 1992 '
              'those of Delhi and Puducherry. Two are shut and crossed: the nominated members of '
              'either House and every member of a Legislative Council. They lead into a box '
              'labelled the electoral college under Article 54, and a panel beside it records that '
              'a dispute about the election goes to the Supreme Court alone under Article 71.',
              note='Parliament does not elect the President and the legislatures together do not '
                   'either: the college is the elected members of both, and the two exclusions are '
                   'the point of the article.')
    return ('Who walks in, and who is left at the door', svg,
            'Elected MPs and elected MLAs inside; nominated members and every MLC outside; and the '
            'Supreme Court as the only forum for a dispute.')


def _ladderbody(rungs):
    """The ladder's rungs as body markup, so a caller can frame it once.

    figures_ch2223._ladder5 returns a finished <svg>; using that as the body of
    a second frame nests one SVG inside another and duplicates the arrow marker.
    rungs = [(name, holding)] and each box grows to hold its holding.
    """
    n = len(rungs)
    step_y, indent = 88.0, 34.0
    y0 = 84.0
    out, bottoms = [], []
    for i, (name, holding) in enumerate(rungs):
        tone = 'indigo' if i == 0 else 'amber'
        x = 48.0 + i * indent
        w = W - 48.0 - x
        y = y0 + i * step_y
        lines = K.wrap(holding, 11.2, w - 150)
        box_h = max(54.0, 30.0 + len(lines) * 15.0)
        out.append(K.rect(x, y, w, box_h, TINT[tone], C[tone], 7, sw=1.2))
        out.append(K.text(x + 14, y + 26, name, 12.6, C[tone], True))
        for k, ln in enumerate(lines):
            out.append(K.text(x + 134, y + 26 + k * 15, ln, 11.2, INK))
        if i < n - 1:
            nx = 48.0 + (i + 1) * indent
            out.append(K.line(x + 26, y + box_h, nx + 26, y + step_y, C[tone], 1.5, arrow=True))
        bottoms.append(y + box_h)
    return '\n'.join(out), max(bottoms) + 26


def ch11_values():
    """s11-2. Ladder: the two values, and the census that will not move."""
    _LAYOUT[:] = ['ladder']
    rungs = [('the MLA', 'the population of the State on the 1971 census, divided by the elected '
              'members of its Assembly, then divided by 1000'),
             ('the MP', 'the total value of all MLA votes in the country, divided by the total '
              'number of elected members of the House of the People')]
    body, end = _ladderbody(rungs)
    body += '\n' + K.rect(40, end, 430, 106, TINT['crimson'], C['crimson'], 7, sw=1.2)
    body += '\n' + K.text(54, end + 22, 'WHY THE NUMBER DOES NOT MOVE', 10.4, C['crimson'], True)
    p, _ = K.para(54, end + 40, 'the proviso to Article 55(2), inserted in 1976, freezes the '
                  'census at 1971, so the ratio of an MLA vote to an MP vote stays the same '
                  'across States', 10.4, 402, INK)
    body += '\n' + p
    p, _n = K.para(490, end + 24, 'the election itself: proportional representation by single '
                   'transferable vote, secret ballot', 10.4, K.W - 490 - 40, MUTE)
    body += '\n' + p
    p, _n = K.para(490, end + 24 + _n * K.fs(10.4) * 1.35 + 6, 'the 2022 election: 2,824 votes '
                   'of a college value of 10,86,431', 10.4, K.W - 490 - 40, MUTE)
    body += '\n' + p
    h = end + 150
    svg = _PF(h, body, 'Two values, and the census that decides both',
              'A ladder of two rungs. The lower rung is the MLA: the population of the State on '
              'the 1971 census divided by the elected members of its Assembly and then by 1000. The '
              'upper rung is the MP: the total value of all MLA votes divided by the total number '
              'of elected MPs. Beside the ladder, a panel records that the proviso to Article 55(2) '
              'freezes the census at 1971, so the ratio between the two values does not move, and '
              'two lines record the method of election and the 2022 result.',
              note='An MP vote is not worth a fixed number of MLA votes across States: the MLA '
                   'value is State specific, the MP value is national, and the asymmetry is what '
                   'the formula creates.')
    return ('The two values, and the census that will not move', svg,
            'The MLA formula and the MP formula, with the 1971 freeze that holds the ratio still.')


def ch11_term():
    """s11-3. Ruler: five years, three marks, and the impeachment gate."""
    _LAYOUT[:] = ['ruler']
    marks = [('the oath', 'Article 60: the oath is taken before entering the office, and it is '
              'to the Constitution'),
             ('5 years', 'Article 56: the term is five years from the date of entering the office'),
             ('a vacancy', 'Article 62(2): a vacancy by death, resignation or removal is filled '
              'within six months'),
             ('removal', 'Article 61: the gate below, and no President has ever been removed')]
    body = _ruler(marks, axis=150.0, tick=13.0, right=W - 120.0,
                  caption='the ruler is not to scale: the three ends of an office, drawn on one '
                          'line')
    # the impeachment gate
    gy = 268.0
    body += '\n' + K.rect(96, gy, 320, 104, TINT['crimson'], C['crimson'], 7, sw=1.3)
    body += '\n' + K.text(110, gy + 22, 'THE IMPEACHMENT GATE, ARTICLE 61', 10.4, C['crimson'], True)
    p, _ = K.para(110, gy + 40, 'a charge preferred by one House, 14 days notice signed by one '
                  'fourth of its members, and a resolution passed by two thirds of its total '
                  'membership', 10.2, 292, INK)
    body += '\n' + p
    body += '\n' + K.rect(444, gy, 240, 104, 'white', C['crimson'], 7, sw=1.2, dash='5 4')
    body += '\n' + K.text(458, gy + 22, 'THE SECOND KEY', 10.4, C['crimson'], True)
    p2, _ = K.para(458, gy + 40, 'the other House investigates the charge and passes the same '
                   'resolution by the same majority', 10.2, 212, INK)
    body += '\n' + p2
    body += '\n' + K.rect(712, gy, 220, 104, TINT['amber'], C['amber'], 7, sw=1.2)
    body += '\n' + K.text(726, gy + 22, 'WHAT IT IS NOT', 10.4, C['amber'], True)
    p3, _ = K.para(726, gy + 40, 'not a trial in a court: it is a proceeding in Parliament, and no '
                   'President has ever been impeached', 10.2, 192, INK)
    body += '\n' + p3
    p, _n = K.para(96, gy + 136, 'the salary is a charge on the Consolidated Fund under Article '
                   '112(3)(a) and cannot be reduced during the term, Article 59(3)',
                   10.4, K.W - 96 - 40, MUTE)
    body += '\n' + p
    h = gy + 212
    svg = _PF(h, body, 'Five years, three ways it can end, and one gate with two keys',
              'A ruler of the Presidential term with four marks: the ordinary five years under '
              'Article 56, a vacancy to be filled within six months under Article 62(2), the oath '
              'under Article 60, and removal under Article 61. Below the ruler the impeachment is '
              'drawn as a gate with two keys, a charge preferred by one House after 14 days notice '
              'signed by a fourth of its members and passed by two thirds of its total membership, '
              'and the same resolution in the other House. A third panel records that this is not a '
              'trial in a court, and a line records that the salary is charged on the Consolidated '
              'Fund and cannot be reduced during the term.',
              note='A President is removed by a resolution of both Houses and not by a court, and '
                   'the two thirds is of the total membership and not of those present.')
    return ('Five years, and the gate with two keys', svg,
            'Term, vacancy, oath and impeachment, with the two thirds of total membership on each '
            'key.')


def ch11_powers():
    """s11-4. Matrix: five kinds of power, and whether each is real or formal."""
    _LAYOUT[:] = ['matrix']
    head = ['the kind of power', 'the article', 'the actor who decides', 'real or formal']
    rows = [
        ['executive', '53, and 73 for its extent', 'the Council, on advice', 'formal in the President'],
        ['legislative', '85, 86, 111 and 123', 'the Council, and Parliament for the ordinance',
         'formal, with one return'],
        ['financial', '112, the annual budget', 'the Council and the House', 'formal'],
        ['judicial', '72 for mercy, 143 for a reference', 'the Council, on advice', 'formal, but reviewable'],
        ['emergency', '352, 356 and 360', 'the Council, approved by Parliament', 'formal in the President'],
    ]
    body, end = _table(40, 96, [176, 214, 250, 208], head, rows, fs=10.4, tints={4: 'crimson'})
    notes = ['Shamsher Singh: the President acts on advice in all matters except where the '
             'Constitution requires a discretion, and a requirement of his satisfaction does not '
             'require his personal satisfaction',
             'Ram Jawaya Kapur: the executive may act without a statute where Parliament may '
             'legislate, and never against a statute',
             'all three emergencies need approval within 1 month for a national emergency and 2 '
             'months for the other two']
    yy = end + 24
    for line in notes:
        p, nlines = K.para(40, yy, line, 10.4, 900, MUTE)
        body += '\n' + p
        yy += nlines * 10.4 * 1.35 + 5
    h = yy + 44
    svg = _PF(h, body, 'Five kinds of power, and the column that says who decides',
              'A matrix of five rows for the executive, legislative, financial, judicial and '
              'emergency powers, and three columns: the article, the actor who decides, and whether '
              'the power is real or formal for the President. The emergency row is tinted because '
              'all three proclamations are formally his and substantively the Council advice. Below '
              'the table, three lines: Shamsher Singh on advice and on the satisfaction of the '
              'formal head, Ram Jawaya Kapur on acting without a statute and never against one, and '
              'the approval periods for the three emergencies.',
              note='A formal power is not no power: it is a reserve that the Constitution keeps in '
                   'the office and lends to the Council.')
    return ('Five kinds of power, and who decides each', svg,
            'Executive, legislative, financial, judicial and emergency, with the article, the actor '
            'and whether the power is real or formal.')


def ch11_veto():
    """s11-5. Fork: three courses open, one pocket, and the box that is crossed out."""
    _LAYOUT[:] = ['fork']
    prongs = [
        ('assent', 'Article 111: the bill becomes an Act, and this is the ordinary course',
         'the President signs, and the Act commences on the date it says', 'green'),
        ('withhold assent', 'Article 111: the bill does not become an Act, and the House may '
         'begin again',
         'no President has withheld assent to a money bill, so this course has a text and no '
         'history', 'amber'),
        ('return for reconsideration', 'Article 111: the bill goes back once, and if it is passed '
         'again it must be assented to',
         'this is the whole of the Indian veto: it delays and does not decide', 'indigo'),
    ]
    body, end = _fork('A bill reaches the President', prongs, row_h=100.0)
    body += '\n' + K.line(360, end + 6, 440, end + 6, C['slate'], 1.4, dash='4 4')
    p4, _ = K.para(452, end + 12, 'the pocket veto: Article 111 sets no time limit, and a bill '
                   'was kept once, in 1986', 10.4, 250, MUTE)
    body += '\n' + p4
    body += '\n' + K.rect(360, end + 44, 250, 56, 'white', C['crimson'], 7, sw=1.4)
    body += '\n' + K.line(370, end + 56, 390, end + 78, C['crimson'], 2.4)
    body += '\n' + K.line(390, end + 56, 370, end + 78, C['crimson'], 2.4)
    body += '\n' + K.text(402, end + 64, 'the qualified veto', 10.8, C['crimson'], True)
    body += '\n' + K.text(402, end + 82, 'no such thing in India', 10.2, MUTE)
    h = end + 140
    svg = _PF(h, body, 'Three courses on a bill, and the box that does not exist',
              'A fork of three prongs from a bill that reaches the President under Article 111: '
              'assent, withholding assent, and a return for reconsideration once, after which the '
              'bill must be assented to if it is passed again. A dotted line marks the fourth '
              'course that is a consequence of silence rather than a power, the pocket veto, used '
              'once in 1986, and a box labelled the qualified veto is crossed out because India has '
              'no American override vote.',
              note='A bill returned and passed again must be assented to, and a money bill cannot '
                   'be returned at all.')
    return ('Three courses, a pocket, and no qualified veto', svg,
            'Assent, withhold and return once, with the pocket veto drawn as a consequence of '
            'silence and the American veto crossed out.')


def ch11_ordinance():
    """s11-6. Ruler: the ordinance against two clocks."""
    _LAYOUT[:] = ['ruler']
    body = _ruler([('promulgation', 'Article 123: both Houses are not in session, and immediate '
                    'action is necessary'),
                   ('reassembly', 'the ordinance must be laid before both Houses'),
                   ('6 weeks', 'it ceases to operate six weeks after the reassembly, unless both '
                    'Houses disapprove it earlier'),
                   ('the outer limit', '6 months and 6 weeks from the first day of the session, '
                    'which is the most an ordinance can live')],
                  axis=160.0, right=W - 150.0, tick=12.4)
    yy = 252.0
    for line in ['Krishna Kumar Singh, 2017: an ordinance is not a permanent source of law, and '
                 're-promulgation without laying it before the legislature is a fraud on the '
                 'Constitution',
                 'the Bihar ordinances of 1989 to 1992 were re-promulgated repeatedly, which is the '
                 'practice the Court stopped']:
        p, nlines = K.para(96, yy, line, 10.4, 830, MUTE)
        body += '\n' + p
        yy += nlines * 10.4 * 1.35 + 4
    yy += 12
    # the box is measured after its sentence is wrapped, not before it is written
    not_svg, not_n = K.para(110, yy + 42, 'it is not a permanent law and not a substitute for a '
                            'bill: it has the force of an Act while it lives, and it dies on '
                            'its clock', 10.6, 760, INK)
    box_h = max(58.0, 42.0 + (not_n - 1) * K.fs(10.6) * 1.35 + 16)
    body += '\n' + K.rect(96, yy, 788, box_h, TINT['amber'], C['amber'], 7, sw=1.2)
    body += '\n' + K.text(110, yy + 22, 'WHAT AN ORDINANCE IS NOT', 10.4, C['amber'], True)
    body += '\n' + not_svg
    h = yy + box_h + 38
    svg = _PF(h, body, 'The ordinance on a clock, and the case that stopped the practice',
              'A ruler of the ordinance with four marks: promulgation under Article 123 when both '
              'Houses are not in session and immediate action is necessary, the reassembly at which '
              'it must be laid before both Houses, the six weeks after the reassembly at which it '
              'ceases to operate unless both Houses disapprove it earlier, and the outer limit of '
              'six months and six weeks from the first day of the session. Two lines record '
              'Krishna Kumar Singh in 2017 and the Bihar ordinances of 1989 to 1992, and a panel '
              'states what an ordinance is not.',
              note='An ordinance is a law with an expiry date written into its own article, and '
                   'a second promulgation of the same text is the abuse the Court named.')
    return ('An ordinance, and the two clocks that end it', svg,
            'Promulgation, reassembly, six weeks and the six months and six weeks outer limit, with '
            'Krishna Kumar Singh.')


def ch11_pardon():
    """s11-7. Matrix: the two powers, and the four rows that separate them."""
    _LAYOUT[:] = ['matrix']
    head = ['the sentence', 'the President, Article 72', 'the Governor, Article 161']
    rows = [
        ['an ordinary offence under a State law', 'may', 'may'],
        ['an ordinary offence under a Union law', 'may', 'may not, in the Union field'],
        ['a sentence of death', 'may', 'may not'],
        ['a sentence by a court martial', 'may', 'may not'],
    ]
    body, end = _table(40, 96, [320, 260, 268], head, rows, fs=10.6,
                       tints={2: 'crimson', 3: 'crimson'})
    # one cursor down the column, so a line that wraps pushes the next one down
    yy = end + 22
    p, n = K.para(40, yy, 'the three that Article 72 alone reaches, and that Article 161 does '
                   'not: a death sentence, a court martial, and an offence against a Union law',
                  10.6, K.W - 80, C['crimson'], bold=True)
    body += '\n' + p
    yy += n * K.fs(10.6) * 1.35 + 8
    for sentence in ('Article 72 also covers a pardon, a reprieve, a respite and a remission, '
                     'and the power to suspend, remit or commute, and it is exercised on the '
                     'advice of the Council',
                     'Kehar Singh: the President may examine the record and take a different '
                     'view from the court, and the order is not a judicial order',
                     'Epuru Sudhakar: the order is still open to judicial review on limited '
                     'grounds, and the reasons must be relevant'):
        p, n = K.para(40, yy, sentence, 10.4, K.W - 80, MUTE)
        body += '\n' + p
        yy += n * K.fs(10.4) * 1.35 + 6
    h = yy + 30
    svg = _PF(h, body, 'The pardon in two columns, and the three rows that differ',
              'A matrix of two columns, the President under Article 72 and the Governor under '
              'Article 161, against four rows: an ordinary offence under a State law, which both '
              'may pardon; an ordinary offence under a Union law; a sentence of death; and a '
              'sentence by a court martial. The last three are tinted because Article 72 alone '
              'reaches them. Below the table, three lines on what Article 72 covers and on Kehar '
              'Singh and Epuru Sudhakar.',
              note='The two powers are not the same power in two hands: a death sentence, a court '
                   'martial and a Union law are the President alone.')
    return ('Two columns, and the three rows only one of them reaches', svg,
            'The President under Article 72 and the Governor under Article 161, against a State '
            'offence, a Union offence, a death sentence and a court martial.')


def ch11_vp():
    """s11-8. Room: the Council of States, and the smaller chair beside it."""
    _LAYOUT[:] = ['room']
    body = []
    room, _floor = _room_frame(40, 82, W - 92, 330, floor_y=384)
    body.append(room)
    body.append(K.text(60, 106, 'THE COUNCIL OF STATES, AND THE CHAIR BESIDE THE CHAIR', 10.6,
                       MUTE, True))
    body.append(_chair(70, 132, 240, 52, 'indigo', "the Chairman's chair",
                       'the Vice President, Article 64'))
    body.append(_chair(70, 240, 200, 40, 'amber', 'acting as President',
                       'six months at most, Article 65(1)'))
    # The office acts rather than succeeds, so the chair below is drawn fed by the
    # chair above, and the removal key is drawn reaching the chair it removes.
    body.append(K.line(190, 214, 190, 236, C['indigo'], 1.5, arrow=True))
    body.append(K.line(376, 176, 318, 160, C['crimson'], 1.4, arrow=True))
    body.append(K.rect(380, 132, 266, 150, 'white', C['crimson'], 7, sw=1.2, dash='5 4'))
    body.append(K.text(394, 156, 'THE REMOVAL KEY', 10.4, C['crimson'], True))
    p, _ = K.para(394, 176, 'Article 67(b): a resolution of the Council of States passed by a '
                  'majority of all its then members, agreed to by the House of the People',
                  10.4, 238, INK)
    body.append(p)
    body.append(K.rect(662, 132, 250, 150, TINT['green'], C['green'], 7, sw=1.3))
    body.append(K.text(676, 156, 'WHY THE OFFICE IS SMALLER', 10.4, C['green'], True))
    p2, _ = K.para(676, 176, 'he is elected by the members of both Houses and not by the States, '
                   'and no charge of a violation of the Constitution is needed to remove him',
                   10.4, 222, INK)
    body.append(p2)
    body.append(K.notes(60, 330, ['Article 66: elected by the members of both Houses by proportional representation with a single transferable vote, for 5 years'], 10.4, MUTE)[0])
    body.append(K.notes(60, 352, ['Article 65(1): he acts as President and does not become one, and he draws the salary of his own office'], 10.4, MUTE)[0])
    h = 470
    svg = _PF(h, body, 'The Vice President, drawn small',
              'A room laid out as the Council of States. The Chairman chair is the Vice President '
              'under Article 64. Beside it a smaller chair is labelled acting as President, six '
              'months at most under Article 65. A panel records the removal key: a resolution of '
              'the Council of States by a majority of all its then members, agreed to by the House '
              'of the People under Article 67(b). A second panel records why the office is '
              'smaller, that he is elected by the members of both Houses and not by the States, and '
              'that no charge of a violation of the Constitution is needed.',
              note='The Vice President is not elected by the States, and he is removed without a '
                   'charge and without the two thirds an impeachment needs.')
    return ('The Vice President, drawn small', svg,
            'The Chairman chair, the smaller chair of an acting President, and a removal key held '
            'by the Council of States.')


def ch11_pm():
    """s11-9. Flow: three duties from the Prime Minister to the President."""
    _LAYOUT[:] = ['flow']
    steps = [('communicate', 'Article 78(a): all decisions of the Council on administration and '
              'on proposals for legislation', 'indigo'),
             ('furnish', 'Article 78(b): such information as the President may call for', 'amber'),
             ('submit', 'Article 78(c): a matter decided by one Minister, which the President '
              'requires the Council to consider', 'crimson')]
    body, end = _flow_steps(steps, w=W, pad=40, gap=16)
    body += '\n' + K.rect(40, end + 4, W - 92, 86, TINT['slate'], C['slate'], 7, sw=1.2)
    body += '\n' + K.text(54, end + 26, 'THE TABLE BEHIND THE ARROWS', 10.4, C['slate'], True)
    p, _ = K.para(54, end + 46, 'the Council of Ministers, capped at 15 per cent of the strength of '
                  'the House of the People by Article 75(1A) inserted in 2003, and at 15 per cent '
                  'of a State Assembly with a floor of 12 by Article 164(1A)', 10.6, W - 92 - 28, INK)
    body += '\n' + p
    h = end + 118
    svg = _PF(h, body, 'Three duties, and the table behind them',
              'A flow of three boxes from the Prime Minister to the President, each carrying one '
              'duty under Article 78: to communicate all decisions of the Council relating to '
              'administration and to proposals for legislation, to furnish the information the '
              'President calls for, and to submit for the consideration of the Council a matter '
              'decided by a single Minister which the President requires the Council to consider. '
              'Below the flow a panel records the Council behind the arrows, capped at 15 per cent '
              'of the House by Article 75(1A) and at 15 per cent of a State Assembly with a floor '
              'of 12 Ministers by Article 164(1A).',
              note='Article 78 is what makes the President information real: he cannot summon the '
                   'files himself, and the Prime Minister is bound to put them before him.')
    return ('Three duties, and the table behind the arrows', svg,
            'Communicate, furnish and submit, under Article 78(a) to 78(c), with the size of the '
            'Council on the panel below.')


def ch11_moments():
    """s11-10. Ruler: five moments from 1979 to 2020."""
    _LAYOUT[:] = ['ruler']
    body = _ruler([(1979, 'Charan Singh resigned without facing the House'),
                   (1990, 'a minority government supported from outside'),
                   (1996, 'a government lasted 13 days'),
                   (1999, 'a government fell by one vote, and a caretaker ran the election'),
                   (2020, 'the floor test became the standard remedy, ordered by the Court')],
                  axis=150.0, right=W - 150.0, caption='')
    body += '\n' + K.notes(96, 262, ['the range an answer should quote: a government that lasted 13 days in 1996, and one that fell by a single vote in 1999'], 10.6, INK)[0]
    body += '\n' + K.notes(96, 284, ['the 2018 no confidence motion was defeated by a large margin, which is the other end of the range'], 10.6, INK)[0]
    body += '\n' + K.rect(96, 306, 780, 78, TINT['amber'], C['amber'], 7, sw=1.2)
    body += '\n' + K.text(110, 330, 'THE CARETAKER, WHICH IS A CONVENTION AND NOT AN OFFICE', 10.4,
                          C['amber'], True)
    p, _ = K.para(110, 350, 'the Constitution has no caretaker Prime Minister: a Council that has '
                  'lost its majority continues until it is replaced, because Article 75 does not '
                  'end its term with its majority', 10.4, 750, INK)
    body += '\n' + p
    h = 436
    svg = _PF(h, body, 'Five moments on one ruler, and the office that does not exist',
              'A ruler from 1979 to 2020 with five marks: 1979, when Charan Singh resigned without '
              'facing the House; 1990, when a minority government was supported from outside; 1996, '
              'when a government lasted 13 days; 1999, when a government fell by one vote and a '
              'caretaker ran the election; and 2020, when the floor test became the standard remedy '
              'ordered by the Court. Two lines give the range to quote, and a panel records that the '
              'caretaker is a convention and not an office, because Article 75 does not end the '
              'Council term with its majority.',
              note='Instability is neither a thing of the past nor of the present only: it is what '
                   'the arithmetic allows, and the remedy that settled it was judicial.')
    return ('Five moments, and the office that is only a convention', svg,
            '1979, 1990, 1996, 1999 and 2020, with the caretaker explained as a convention.')


def ch11_mpcollege():
    """s11-11. Tiles: 230 and 29 into the box, and the 11 outside it."""
    _LAYOUT[:] = ['board']
    body = [K.text(40, 92, 'THE COLLEGE FROM MADHYA PRADESH', 10.6, C['indigo'], True)]
    body.append(K.rect(40, 104, 250, 116, TINT['indigo'], C['indigo'], 8, sw=1.4))
    body.append(K.text(54, 130, '230 MLAs', 15.0, C['indigo'], True))
    p, _ = K.para(54, 152, 'elected members of the Assembly, each at the value the Article 55(2) '
                  'formula gives on the 1971 census', 10.4, 222, INK)
    body.append(p)
    body.append(K.rect(40, 236, 250, 116, TINT['amber'], C['amber'], 8, sw=1.4))
    body.append(K.text(54, 262, '29 MPs', 15.0, C['amber'], True))
    p2, _ = K.para(54, 284, 'elected members of the House of the People, each at the same value as '
                   'every other MP', 10.4, 222, INK)
    body.append(p2)
    body.append(K.line(292, 162, 372, 210, C['indigo'], 1.8, arrow=True))
    body.append(K.line(292, 294, 372, 246, C['amber'], 1.8, arrow=True))
    body.append(K.rect(376, 168, 210, 120, TINT['green'], C['green'], 8, sw=1.5))
    body.append(K.text(390, 196, 'THE BALLOT BOX', 10.6, C['green'], True))
    body.append(K.text(390, 226, '259 electors', 15.0, C['green'], True))
    p3, _ = K.para(390, 248, '230 plus 29, and the college from the State is exactly that',
                   10.4, 182, INK)
    body.append(p3)
    body.append(K.rect(608, 148, 324, 160, 'white', C['crimson'], 8, sw=1.3, dash='5 4'))
    body.append(K.text(622, 174, 'OUTSIDE THE BOX', 10.4, C['crimson'], True))
    p4, _ = K.para(622, 196, 'the 11 members of the Council of States from the State, and any '
                   'nominated member: they do not vote for the President', 10.4, 260, INK)
    body.append(p4)
    body.append(K.line(872, 268, 900, 296, C['crimson'], 2.6))
    body.append(K.line(900, 268, 872, 296, C['crimson'], 2.6))
    body.append(K.notes(40, 378, ['the MLA value is State specific and the MP value is national, which is the asymmetry Article 55(2) creates on purpose'], 10.4, MUTE)[0])
    body.append(K.notes(40, 398, ['the exact MLA value for the State and its share of the college are to verify against the Election Commission notification'], 10.4, MUTE)[0])
    h = 480
    svg = _PF(h, body, 'Two tiles into one box, and eleven names outside it',
              'A board of two tiles feeding a ballot box: 230 MLAs, each at the value the Article '
              '55(2) formula gives on the 1971 census, and 29 MPs, each at the same value as every '
              'other MP, into a box labelled 259 electors. A dashed panel to the right records what '
              'is outside the box, the 11 members of the Council of States from the State and any '
              'nominated member, crossed out. Two lines below record the asymmetry between the two '
              'values and leave the exact MLA value to verify against the Election Commission '
              'notification.',
              note='The State sends 259 electors and not 270: the members of the Council of States '
                   'do not vote for the President.')
    return ('Two tiles into one box, and eleven names outside it', svg,
            '230 MLAs and 29 MPs, 259 electors, and the 11 members of the Council of States left '
            'outside.')


def ch11_windows():
    """s11-12. Chart: two windows, the President and the Prime Minister."""
    _LAYOUT[:] = ['chart']
    body = [K.text(40, 96, 'TWO OFFICES, TWO CYCLES, AND ONE ARITHMETIC THAT DOES NOT MOVE',
                   10.4, MUTE, True)]
    bands = [('THE OFFICE OF THE PRESIDENT, AND THE VICE PRESIDENT ELECTED AFTER HIM', 'indigo',
              [('the college is frozen on the 1971 census, so its arithmetic does not change with '
                'the population', 'the proviso to Article 55(2)'),
               ('Droupadi Murmu took office as President on 25 July 2022',
                'to verify against the record'),
               ('C. P. Radhakrishnan was elected Vice President on 9 September 2025 and sworn in on '
                '12 September 2025, after Jagdeep Dhankhar resigned on 21 July 2025',
                'to verify against the record'),
               ('the term is 5 years, so the next election falls due in the ordinary course',
                'Article 56')]),
             ('THE OFFICE OF THE PRIME MINISTER, WHICH FOLLOWS THE HOUSE', 'amber',
              [('Narendra Modi took office in 2014 and was sworn in again in 2024',
                'to verify against the record'),
               ('the Council holds office during the pleasure of the President, which in practice '
                'means the confidence of the House', 'Article 75'),
               ('a general election can therefore end the office at any time, and a fixed date '
                'cannot be printed for it', 'the reason this band has no clock')])]
    # Two offices against one another is a comparison, and a comparison is read
    # down a scale: the axis at the left carries the two offices in order, with a
    # tick into the band each one occupies.
    y = 116.0
    _tops = []
    for title, tone, items in bands:
        _tops.append(y)
        body.append(K.rect(40, y, W - 92, 26, TINT[tone], C[tone], 5, sw=1.2))
        body.append(K.text(54, y + 18, title, 10.2, C[tone], True))
        yy = y + 52
        for what, src in items:
            body.append(_circle(66, yy - 4, 3.4, C[tone]))
            p, nlines = K.para(82, yy, what, 10.6, 520, INK)
            body.append(p)
            body.append(K.text(W - 68, yy, src, 10.0, MUTE, False, 'end'))
            yy += 20 + nlines * 10.6 * 1.35
        body.append(K.rect(40, y, W - 92, yy - y - 8, 'none', C[tone], 5, sw=1.1))
        y = yy + 12
    # the axis of the chart: two offices on one scale, read down
    body.append(K.line(26, _tops[0] + 12, 26, y - 26, MUTE, 1.5, arrow=True))
    for t in _tops:
        body.append(K.line(26, t + 12, 38, t + 12, MUTE, 1.2))
    h = y + 24
    svg = _PF(h, body, 'Two offices, two clocks, and a college that does not move',
              'A chart of two bands. The Presidential band records that the college is frozen on '
              'the 1971 census by the proviso to Article 55(2), that Droupadi Murmu took office on '
              '25 July 2022, that C. P. Radhakrishnan was elected Vice President on 9 September '
              '2025 and sworn in on 12 September 2025 after Jagdeep Dhankhar resigned on 21 July '
              '2025, and that the five year term fixes the ordinary date of the next election. The Prime '
              'Minister band records that Narendra Modi took office in 2014 and was sworn in again '
              'in 2024, that the Council holds office during the pleasure of the President, which '
              'in practice means the confidence of the House, and that no fixed date can be '
              'printed for the office.',
              note='The college arithmetic is frozen on 1971, so a President elected in 2027 will be '
                   'elected by the same values as the one elected in 2022.')
    return ('Two offices, two clocks, and a college that does not move', svg,
            'The Presidential cycle and the Prime Minister office, each item with its date or its '
            'verification.')


FIGS.update({
    'ch11-offices': ch11_offices,
    'ch11-college': ch11_college,
    'ch11-values': ch11_values,
    'ch11-term': ch11_term,
    'ch11-powers': ch11_powers,
    'ch11-veto': ch11_veto,
    'ch11-ordinance': ch11_ordinance,
    'ch11-pardon': ch11_pardon,
    'ch11-vp': ch11_vp,
    'ch11-pm': ch11_pm,
    'ch11-moments': ch11_moments,
    'ch11-mpcollege': ch11_mpcollege,
    'ch11-windows': ch11_windows,
})
