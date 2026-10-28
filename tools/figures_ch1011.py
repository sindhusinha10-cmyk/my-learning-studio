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
    """A fork: one hub, and prongs to the right, each with a title, a body and a note."""
    out = []
    hub_x, hub_y = 132.0, y0 + row_h
    out.append(K.rect(hub_x - 68, hub_y - 44, 136, 88, TINT['slate'], C['slate'], 8, sw=1.4))
    p, _ = K.para(hub_x - 58, hub_y - 20, hub, 11.4, 116, INK, bold=True)
    out.append(p)
    n = len(prongs)
    spine_x = hub_x + 96
    tops = [y0 + i * (row_h + 10) for i in range(n)]
    out.append(K.line(hub_x + 68, hub_y, spine_x, hub_y, C['slate'], 1.6))
    out.append(K.line(spine_x, tops[0] + row_h / 2, spine_x, tops[-1] + row_h / 2, C['slate'], 1.6))
    for i, (title, body, why, tone) in enumerate(prongs):
        y = tops[i]
        out.append(K.line(spine_x, y + row_h / 2, spine_x + 30, y + row_h / 2, C[tone], 1.6, arrow=True))
        out.append(K.rect(spine_x + 34, y, 330, row_h, TINT[tone], C[tone], 7, sw=1.3))
        out.append(K.text(spine_x + 46, y + 22, title.upper(), 10.6, C[tone], True))
        p, _ = K.para(spine_x + 46, y + 40, body, 10.8, 306, INK)
        out.append(p)
        out.append(K.rect(spine_x + 378, y, W - 40 - (spine_x + 378), row_h, 'white', RULE, 7, sw=1.0))
        p2, _ = K.para(spine_x + 390, y + 22, why, 10.8, W - 40 - (spine_x + 378) - 24, INK)
        out.append(p2)
    out.append(K.text(spine_x + 34, y0 - 14, 'THE ROUTE', 10.2, MUTE, True))
    out.append(K.text(spine_x + 378, y0 - 14, 'WHAT IT DECIDES', 10.2, MUTE, True))
    return '\n'.join(out), tops[-1] + row_h + 26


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
    body += '\n' + K.text(40, end + 18,
                          'the years the three were written: India 1950, the United States 1787, '
                          'the French Fifth Republic 1958', 10.4, MUTE)
    body += '\n' + K.text(40, end + 38,
                          'a fourth answer is sometimes asked: Switzerland elects a collegial '
                          'executive of 7 members, with no prime minister at all', 10.4, MUTE)
    h = end + 60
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
    h = end + 30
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
    body += '\n' + K.text(40, end + 18,
                          'the States are the same design in miniature: Articles 153 to 167 against '
                          'Articles 52 to 78', 10.4, MUTE)
    body += '\n' + K.text(40, end + 38,
                          'with three differences: the Governor has a discretion written into '
                          'Article 163, no emergency power except the report under Article 356, '
                          'and a reservation for the President under Article 200', 10.4, MUTE)
    h = end + 60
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
    body += '\n' + K.text(40, end + 42,
                          'S.R. Bommai held that a majority is decided on the floor of the House, '
                          'and Kuldip Nayar held that the parliamentary', 10.4, MUTE)
    body += '\n' + K.text(40, end + 60,
                          'system is part of the basic structure', 10.4, MUTE)
    h = end + 96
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
    body.append(K.text(60, 106, 'THE MADHYA PRADESH ASSEMBLY, 19 MARCH 2020', 10.6, MUTE, True))
    body.append(_chair(64, 126, 208, 46, 'crimson', "the Speaker's chair",
                       'where the division is counted'))
    body.append(_chair(64, 210, 208, 46, 'indigo', '230 members', '116 is the majority'))
    body.append(_chair(64, 294, 208, 46, 'amber', "the observer's table",
                       'appointed by the Court'))
    body.append(K.rect(310, 126, 292, 168, 'white', C['amber'], 7, sw=1.2, dash='5 4'))
    body.append(K.text(324, 150, 'ON THE NOTICE BOARD', 10.4, C['amber'], True))
    p, _ = K.para(324, 170,
                  'the order of the Court: the test is held on a date the Court fixes, the '
                  'proceedings are recorded, and an observer is appointed', 10.6, 264, INK)
    body.append(p)
    body.append(K.rect(640, 126, 292, 168, TINT['green'], C['green'], 7, sw=1.3))
    body.append(K.text(654, 150, 'WHAT THE COUNT PROVED', 10.4, C['green'], True))
    p2, _ = K.para(654, 170, 'that a majority is proved on the floor of the House, and not '
                   'claimed in a letter to the Governor', 10.8, 264, INK)
    body.append(p2)
    body.append(K.line(606, 210, 634, 210, C['green'], 1.7, arrow=True))
    body.append(K.text(64, 380, 'the Court has ordered a floor test in State assemblies in 2016, '
                       '2017, 2019, 2020 and 2021', 10.4, MUTE))
    h = 448
    svg = _PF(h, body, 'The floor test in Bhopal, 19 March 2020',
              'A room laid out as the Madhya Pradesh Assembly on 19 March 2020. Three seats on the '
              'left: the Speaker chair where the division is counted, the 230 members with 116 as '
              'the majority, and the observer table appointed by the order of the Court. The notice '
              'board in the middle carries that order: the test is held on a date the Court fixes, '
              'the proceedings are recorded and an observer is appointed. The panel on the right, '
              'reached by an arrow from the board, states what the count proved, that a majority is '
              'proved on the floor of the House and not claimed in a letter to the Governor.',
              note='The Court has ordered a floor test in State assemblies in 2016, 2017, 2019, '
                   '2020 and 2021, which makes the test the standard remedy and not an occasional '
                   'one.')
    return ('A majority is counted, not claimed', svg,
            'The Speaker chair, the 230 members and the 116 that make a majority, the observer '
            'table and the order on the notice board.')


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
    h = end + 22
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
