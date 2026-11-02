"""The drawings for chapter 07, the fundamental rights.

Every plate here is drawn to a specification in section 11 of part 07 or part 08
of the research pack, and every number inside it is carried by a block. The block
ids are written into the drawing as a comment, so a reader who doubts a figure
can find the sentence it came from.

The carriers are the ones the blueprint allows: Room, Fork, Chart, Matrix and
Tile. The room frame, the tile and the measured table are the primitives built
for chapters 22 and 23 and reused here.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import figkit as K
import figures_ch2223 as B

W, INK, MUTE, RULE, PAPER = B.W, B.INK, B.MUTE, B.RULE, B.PAPER
C, TINT = B.C, B.TINT
_cell, _table = B._cell, B._table
_room_frame, _chair = B._room_frame, B._chair
_circle = B._circle
_LAYOUT = B._LAYOUT


def _PF(h, body, title, aria, note=''):
    if isinstance(body, (list, tuple)):
        body = '\n'.join(str(x) for x in body if x)
    return B._PF(h, body, title, aria, note=note)


def _id(tag):
    """The block ids a plate draws from, inside the drawing and machine readable.

    An XML comment cannot carry a double hyphen, and the book's dash rule forbids
    one in the served page, so the trace is a <desc> element: invisible in the
    rendered plate, greppable in the source.
    """
    return f'<desc>blocks {tag}</desc>'


def _shelf(x, y, w, h, head, tail, tone='indigo', dashed=False, head_size=10.6,
           tail_size=10.0):
    """One file on a shelf: a card with an article range and its subject."""
    out = [K.rect(x, y, w, h, 'white' if dashed else TINT[tone],
                  C[tone] if not dashed else C['crimson'], 6,
                  sw=1.2, dash='5 4' if dashed else None)]
    out.append(K.text(x + 9, y + 20, head, head_size, C[tone] if not dashed else
                      C['crimson'], True))
    if tail:
        p, _n = K.para(x + 9, y + 37, tail, tail_size, w - 18,
                       MUTE if dashed else INK)
        out.append(p)
    return '\n'.join(out)


# ---------------------------------------------------------------- s7a-0
def ch07_room():
    """s7a-0. Room: the four moving parts, and the empty seventh place."""
    _LAYOUT[:] = ['room']
    body = []
    room, _floor = _room_frame(40, 86, W - 88, 330, floor_y=382)
    body.append(_id('F-013'))
    body.append(room)

    body.append(K.text(60, 112, 'PART III, DRAWN AS A ROOM: WHO IS SUED, WHAT A BAD LAW MEETS, '
                       'WHAT IS PROTECTED, WHO OPENS THE DOOR', 10.2, MUTE, True))

    # the door
    body.append(K.rect(60, 128, 150, 74, TINT['indigo'], C['indigo'], 8, sw=1.4))
    body.append(K.text(72, 150, 'ARTICLE 12', 11.0, C['indigo'], True))
    body.append(K.text(72, 168, 'the door', 11.4, INK, True))
    p, _ = K.para(72, 186, 'who can be sued: 4 limbs', 9.8, 126, INK)
    body.append(p)

    # the desk on the left
    body.append(K.line(60, 232, 214, 232, C['amber'], 2.4))
    body.append(K.rect(60, 236, 154, 92, TINT['amber'], C['amber'], 8, sw=1.4))
    body.append(K.text(72, 258, 'ARTICLE 13', 11.0, C['amber'], True))
    body.append(K.text(72, 276, 'the desk on the left', 10.6, INK, True))
    p, _ = K.para(72, 294, 'what a bad law meets: void to the extent of the '
                  'inconsistency', 9.8, 130, INK)
    body.append(p)

    # the shelf of six files, and the empty seventh place
    body.append(K.text(252, 150, 'ARTICLES 14 TO 30: 6 FAMILIES ON THE SHELF', 10.2,
                       C['green'], True))
    files = [('14 to 18', 'equality', 'green'),
             ('19', 'the six freedoms', 'green'),
             ('20 to 22', 'life, liberty, arrest', 'green'),
             ('23 and 24', 'exploitation', 'green'),
             ('25 to 28', 'religion', 'green'),
             ('29 and 30', 'minorities', 'green')]
    for i, (head, tail, tone) in enumerate(files):
        col, row = i % 3, i // 3
        body.append(_shelf(252 + col * 152, 162 + row * 86, 142, 74, head, tail, tone))
    body.append(_shelf(708, 162, 142, 74, 'the seventh place', 'property, removed in 1979',
                       dashed=True))
    body.append(K.text(708 + 9, 250, 'no article stands here', 9.4, C['crimson']))

    # Four parts, in the order a claim travels: the door names the defendant, the
    # desk voids the law, the shelf holds the right that was broken, and the
    # cabinet is where the remedy is issued. The arrows are that order and nothing
    # else, so a reader who follows them reads the article sequence 12, 13, 14 to
    # 30, 32.
    body.append(K.line(135, 204, 135, 230, C['indigo'], 1.5, arrow=True))
    body.append(K.line(216, 282, 248, 282, C['amber'], 1.5, arrow=True))
    body.append(K.line(640, 336, 640, 306, C['green'], 1.5, arrow=True))

    # the key cabinet
    body.append(K.rect(560, 336, 290, 66, TINT['crimson'], C['crimson'], 8, sw=1.4))
    body.append(K.text(572, 358, 'ARTICLE 32', 11.0, C['crimson'], True))
    body.append(K.text(572, 376, 'the key cabinet at the back: 5 writs', 10.6, INK, True))
    body.append(K.text(572, 392, 'the remedy is itself a fundamental right', 9.8, MUTE))

    # the third shelf row is free, so the closing articles sit on the floor
    body.append(K.text(60, 360, 'ARTICLES 33, 34 and 35 wait at the sill: who may cut a right,',
                       9.8, MUTE))
    body.append(K.text(60, 376, 'who may indemnify an act done in martial law, and who alone may '
                       'legislate on it', 9.8, MUTE))
    h = 486
    svg = _PF(h, body, 'The four moving parts, and the place that is empty',
              'Part III drawn as a room. Article 12 is the door, because a right is a claim '
              'against the State and the claim needs a defendant. Article 13 is the desk on the '
              'left, because a bad law is void to the extent of its inconsistency. Six files on '
              'the shelf carry the six families of rights, Articles 14 to 18 for equality, 19 for '
              'the six freedoms, 20 to 22 for life and liberty, 23 and 24 for exploitation, 25 to '
              '28 for religion and 29 and 30 for minorities, and the seventh place is drawn empty '
              'and labelled property, removed in 1979. Article 32 is the key cabinet at the back, '
              'with the five writs. Articles 33, 34 and 35 sit at the sill.',
              note='Seven rights in 1950 and six families today. The shelf holds six files, and the '
                   'empty seventh place is the answer to the question that asks how many '
                   'fundamental rights the Constitution has now.')
    return ('Four moving parts, and one empty place', svg,
            'Part III as a room: the door that names the defendant, the desk that voids a law, the '
            'shelf of six families with property removed, and the cabinet that holds the writs.')


# ---------------------------------------------------------------- s7a-1
def ch07_fork():
    """s7a-1. Fork: four limbs, three tags on the fourth, and one detached prong."""
    _LAYOUT[:] = ['fork']
    body = [_id('F-001 F-002 F-003 F-004 V-001 J-021 J-022 P-004')]
    body.append(K.rect(40, 150, 150, 74, TINT['slate'], C['slate'], 8, sw=1.4))
    body.append(K.text(52, 172, 'ARTICLE 12', 11.0, C['slate'], True))
    p, _ = K.para(52, 190, 'who the rights bind: 4 limbs', 9.8, 126, INK)
    body.append(p)
    body.append(K.line(192, 187, 232, 187, C['slate'], 1.6))
    body.append(K.line(232, 104, 232, 424, C['slate'], 1.6))

    prongs = [('the Government and Parliament of India', 'the Union, and the statute it passes',
               'indigo', 96.0),
              ('the Government and legislature of each State', 'the State, its Assembly and its law',
               'green', 190.0),
              ('all local authorities', 'a panchayat, a municipality, a board that a statute makes',
               'gold', 284.0),
              ('other authorities', 'the fourth limb, and the one that litigates', 'crimson', 378.0)]
    for head, tail, tone, y in prongs:
        body.append(K.line(232, y + 28, 262, y + 28, C[tone], 1.6, arrow=True))
        body.append(K.rect(266, y, 320, 56, TINT[tone], C[tone], 7, sw=1.3))
        body.append(K.text(278, y + 22, head, 10.8, C[tone], True))
        body.append(K.text(278, y + 40, tail, 9.8, INK))

    # one spine carries the cases that hang on the fourth limb
    spine = 604.0
    body.append(K.line(586, 406, spine, 406, C['crimson'], 1.4))
    body.append(K.line(spine, 118, spine, 406, C['crimson'], 1.4))
    tags = [('Mohan Lal, 1967', 'created by a statute, with the power to make binding rules', 92.0),
            ('Ajay Hasia, 1981', '6 indicia, and a registered society can be the State', 160.0),
            ('Pradeep Kumar Biswas, 2002', 'control that is deep and pervasive, 7 judges', 228.0)]
    for head, tail, y in tags:
        body.append(K.line(spine, y + 26, spine + 14, y + 26, C['crimson'], 1.4, arrow=True))
        body.append(K.rect(622, y, 318, 56, 'white', C['crimson'], 6, sw=1.1, dash='4 4'))
        body.append(K.text(634, y + 20, head, 10.2, C['crimson'], True))
        p2, _ = K.para(634, y + 36, tail, 9.4, 292, INK)
        body.append(p2)

    # the body that falls between the two articles
    body.append(K.line(586, 406, spine, 406, C['slate'], 1.2, dash='4 4'))
    body.append(K.line(spine, 406, spine, 336, C['slate'], 1.2, dash='4 4'))
    body.append(K.line(spine, 336, spine + 14, 336, C['slate'], 1.2, dash='4 4'))
    body.append(K.rect(622, 292, 318, 78, 'white', C['slate'], 6, sw=1.1, dash='5 4'))
    body.append(K.text(634, 314, 'the cricket board, 2005', 10.2, C['slate'], True))
    p3, _ = K.para(634, 332, 'not a State under Article 12, because no statute creates it, and '
                   'still answerable to a writ under Article 226', 9.4, 292, INK)
    body.append(p3)

    body.append(K.text(40, 462, 'the fourth limb is where the litigation lives: 3 cases in 38 years '
                       'turned one phrase into a test', 10.0, MUTE))
    h = 520
    svg = _PF(h, body, 'Four limbs, three cases, and one body that falls between them',
              'A fork with four prongs from Article 12. The first prong is the Government and '
              'Parliament of India, the second the Government and legislature of each State, the '
              'third all local authorities, and the fourth other authorities. Three tags hang on '
              'the fourth prong: Mohan Lal in 1967 on a body created by a statute, Ajay Hasia in '
              '1981 on six indicia, and Pradeep Kumar Biswas in 2002 on control that is deep and '
              'pervasive. A detached prong in outline carries the cricket board, which is not a '
              'State under Article 12 but is answerable under Article 226.',
              note='The test is functional and not formal. A body created by a statute, or '
                   'financially and administratively dominated by the government, is the State '
                   'even when it is not a department.')
    return ('Four limbs, and the one that litigates', svg,
            'The definition of the State in four limbs, with the three cases that turned the '
            'fourth limb into a test, and the cricket board outside it.')


# ---------------------------------------------------------------- s7a-2
def ch07_eclipse():
    """s7a-2. Chart: three panels, and the law that comes back."""
    _LAYOUT[:] = ['chart']
    body = [_id('V-002 V-003 F-005 F-006 F-007 F-008 J-013 M-001')]
    panels = [(40.0, '1950', 'the law in full sun', 'a State transport law was on the statute '
               'book before the Constitution', 'gold'),
              (320.0, 'Article 13(1)', 'the same law under a shadow', 'inconsistent with a '
               'fundamental right, so void to the extent of the inconsistency', 'crimson'),
              (600.0, '1951', 'back in the sun', 'the First Amendment put reasonable restrictions '
               'into Article 19(6), and the inconsistency ended', 'green')]
    for x, head, sub, tail, tone in panels:
        body.append(K.rect(x, 100, 260, 132, TINT[tone], C[tone], 8, sw=1.4))
        body.append(K.text(x + 12, 124, head, 12.4, C[tone], True))
        body.append(K.text(x + 12, 144, sub, 10.6, INK, True))
        p, _ = K.para(x + 12, 164, tail, 9.8, 236, INK)
        body.append(p)
    body.append(K.line(302, 166, 318, 166, C['crimson'], 1.8, arrow=True))
    body.append(K.line(582, 166, 598, 166, C['green'], 1.8, arrow=True))
    body.append(K.text(40, 258, 'NOT DESTROYED, ONLY SHADOWED, AND THE CASE CAME FROM MADHYA '
                       'PRADESH: BHIKAJI NARAIN, 1955', 10.4, C['crimson'], True))

    body.append(K.rect(40, 272, 430, 104, 'white', RULE, 7, sw=1.1))
    body.append(K.text(54, 294, 'THE 7 THINGS THAT COUNT AS LAW, ARTICLE 13(3)', 10.2, MUTE, True))
    p, _ = K.para(54, 312, 'an Ordinance, an order, a bye-law, a rule, a regulation, a notification, '
                  'and custom or usage having the force of law: a rule can be struck down as '
                  'easily as an Act', 9.8, 400, INK)
    body.append(p)

    body.append(K.rect(486, 272, 454, 104, TINT['indigo'], C['indigo'], 7, sw=1.1))
    body.append(K.text(500, 294, 'SEVERABILITY: THE STATUTE SURVIVES WITH ONE LIMB MISSING', 10.2,
                       C['indigo'], True))
    p, _ = K.para(500, 312, 'Article 13(1) voids a law only to the extent of the inconsistency, so '
                  'the court strikes the offending section and leaves the rest standing', 9.8, 424,
                  INK)
    body.append(p)

    body.append(K.notes(40, 400, ['the same article reaches in two directions: clause (1) the statute book inherited in 1950, clause (2) the Act that Parliament passes tomorrow'], 10.0, MUTE)[0])
    h = 448
    svg = _PF(h, body, 'The eclipse: a bad law sleeps, and comes back',
              'A chart of three panels. In 1950 a State transport law stood in full sun. Under '
              'Article 13(1) the same law is drawn under a shadow, void to the extent of its '
              'inconsistency. In 1951 the First Amendment put reasonable restrictions into Article '
              '19(6), the inconsistency ended, and the law came back into the sun, which is the '
              'eclipse doctrine of Bhikaji Narain, decided in 1955 on a Madhya Pradesh law. Two '
              'panels record the seven things that count as law under Article 13(3) and the '
              'doctrine of severability.',
              note='A reader who writes that the law was repealed has the wrong doctrine. It was '
                   'shadowed, and it revived when the shadow lifted.')
    return ('The eclipse, drawn in three panels', svg,
            'A pre-1950 law before Article 13, under it, and back after the First Amendment, with '
            'the seven things that count as law and the doctrine of severability.')


# ---------------------------------------------------------------- s7a-4
def ch07_doors():
    """s7a-4. Matrix: Article 32 and Article 226 across five questions."""
    _LAYOUT[:] = ['matrix']
    head = ['the question', 'Article 32', 'Article 226']
    rows = [
        ['which court', 'the Supreme Court alone', 'a High Court'],
        ['which right', 'a Part III right, and nothing else', 'a Part III right, and any other '
                                                              'legal right'],
        ['against whom', 'the State as Article 12 defines it', 'any person or authority, '
                                                               'including a Government'],
        ['the territorial limit', 'none: any right, anywhere in India', 'within its territories, '
                                                                       'or a cause of action '
                                                                       'arising there'],
        ['may it be refused', 'no: the right to move is itself a fundamental right', 'yes: an '
                                                                                     'alternative '
                                                                                     'remedy is a '
                                                                                     'ground'],
    ]
    body, end = _table(40, 96, [196, 344, 400], head, rows, fs=10.2, tints={4: 'indigo'})
    body = _id('V-014 V-015 F-030 F-031 F-032 J-014 P-001') + '\n' + body
    body += '\n' + K.notes(40, end + 24, ['the 5 writs are the same in both articles: habeas corpus, mandamus, prohibition, certiorari and quo warranto'], 9.8, MUTE)[0]
    body += '\n' + K.notes(40, end + 44, ['Article 32(3): Parliament may empower another court, and it has never done so, so no district court issues writs; L. Chandra Kumar, 1997, is why a tribunal does not get the writ jurisdiction'], 9.8, MUTE)[0]
    body += '\n' + K.notes(40, end + 64, ['Article 32(4): the guarantee can be suspended only by an order under Article 359, and Article 359 cannot reach Articles 20 and 21 since 1978'], 9.8, MUTE)[0]
    h = end + 128
    svg = _PF(h, body, 'Two doors, and the five questions that separate them',
              'A matrix of two columns, Article 32 and Article 226, against five questions: which '
              'court, which right, against whom, the territorial limit, and whether the remedy may '
              'be refused. Article 32 gives the Supreme Court alone, a Part III right only, the '
              'State, no territorial limit and no refusal, because the right to move the Court is '
              'itself a fundamental right. Article 226 gives a High Court, a Part III right and any '
              'other legal right, any person or authority, its own territories, and a discretion to '
              'refuse where an alternative remedy exists. Below the table, three lines record the '
              'five writs, Article 32(3) and Article 32(4).',
              note='The difference a question tests is the second column of the second row: Article '
                   '32 reaches a fundamental right and stops, and Article 226 keeps going.')
    return ('Two doors, one set of writs', svg,
            'Article 32 against Article 226 on five questions, with the five writs and the '
            'suspension clause.')


# ---------------------------------------------------------------- s7a-13
def ch07_six():
    """s7a-13. Tile board: six families and one empty slot."""
    _LAYOUT[:] = ['board']
    body = [_id('F-012')]
    body.append(K.text(40, 92, 'SEVEN RIGHTS IN 1950, SIX FAMILIES TODAY, AND THE SLOT THAT IS '
                       'EMPTY', 10.4, MUTE, True))
    tiles = [('equality', 'Articles 14 to 18\nAnwar Ali Sarkar, 1952', 'indigo'),
             ('the freedoms', 'Article 19, six of them since 1979\nShreya Singhal, 2015', 'green'),
             ('life and liberty', 'Articles 20 to 22\nManeka Gandhi, 1978', 'amber'),
             ('exploitation', 'Articles 23 and 24\nPeople\u2019s Union for Democratic Rights, 1982',
              'crimson'),
             ('religion', 'Articles 25 to 28\nShirur Mutt, 1954', 'gold'),
             ('minorities', 'Articles 29 and 30\nthe Kerala Education Bill, 1958', 'slate')]
    for i, (head, tail, tone) in enumerate(tiles):
        col, row = i % 3, i // 3
        body.append(_cell(40 + col * 300, 104 + row * 116, 288, 104, head, tail, tone, hs=12.0,
                          bs=10.0))
    # The six tiles stand in article order, so the board carries the order: a rail
    # at the left, a stop into every tile, and the arrow running down the pages of
    # the article. The empty seventh is off the rail, because it has no article.
    for i in range(len(tiles)):
        row = i // 3
        body.append(K.line(26, 156 + row * 116, 38, 156 + row * 116, C['slate'], 1.2))
    body.append(K.line(26, 150, 26, 104 + 116 + 60, MUTE, 1.6, arrow=True))
    body.append(K.rect(40, 336, 288, 96, 'white', C['crimson'], 7, sw=1.2, dash='5 4'))
    body.append(K.text(52, 362, 'property', 12.0, C['crimson'], True))
    p, _ = K.para(52, 382, 'a fundamental right from 1950 to 1979, and Article 300A since 20 June '
                  '1979: a constitutional right, not a fundamental one', 9.8, 264, INK)
    body.append(p)
    body.append(K.text(352, 352, 'THE ARITHMETIC OF THE QUESTION', 10.2, C['crimson'], True))
    body.append(K.notes(352, 372, ['7 rights in the 1950 text, 6 families today, 1 removed in 1979'], 10.2, INK)[0])
    body.append(K.notes(352, 392, ['Part III itself runs from Article 12 to Article 35, which is 24 articles'], 10.2, INK)[0])
    body.append(K.notes(352, 412, ['and Articles 32, 33, 34 and 35 are the remedy and the power to restrict, not a right'], 10.2, INK)[0])
    h = 500
    svg = _PF(h, body, 'Six tiles, one empty slot, and the arithmetic behind them',
              'A board of seven tiles. Six are filled: equality at Articles 14 to 18 with Anwar '
              'Ali Sarkar in 1952, the six freedoms at Article 19 with Shreya Singhal in 2015, '
              'life and liberty at Articles 20 to 22 with Maneka Gandhi in 1978, exploitation at '
              'Articles 23 and 24 with the People\u2019s Union for Democratic Rights in 1982, religion '
              'at Articles 25 to 28 with Shirur Mutt in 1954, and minorities at Articles 29 and 30 '
              'with the Kerala Education Bill of 1958. The seventh is drawn empty and labelled '
              'property: a fundamental right from 1950 to 1979 and Article 300A since 20 June 1979. '
              'Beside the board, the arithmetic: seven rights then, six families now, and Part III '
              'itself twenty four articles long.',
              note='The question that asks how many fundamental rights there are and the question '
                   'that asks how long Part III is have different answers, 6 and 24.')
    return ('Six tiles, and the seventh place', svg,
            'The six families of fundamental rights with one case each, and the empty tile where '
            'property stood until 1979.')


FIGS = {
    'ch07-room': ch07_room,
    'ch07-fork': ch07_fork,
    'ch07-eclipse': ch07_eclipse,
    'ch07-doors': ch07_doors,
    'ch07-six': ch07_six,
}


# ---------------------------------------------------------------- s7b-1
def ch07b_funnel():
    """s7b-1. Flow: the law through the classification test, with the side exit."""
    _LAYOUT[:] = ['flow']
    body = [_id('F-014 F-015 F-016 V-005 J-005 J-006 J-007')]
    boxes = [(40.0, 'the law', 'any State action, and any statute', 'slate'),
             (240.0, 'the classification', 'a group is separated from the rest', 'indigo'),
             (440.0, 'is it intelligible', 'a differentia a reader can see, Anwar Ali Sarkar 1952',
              'green'),
             (640.0, 'does it have nexus', 'a rational connection with the object of the law', 'amber')]
    for x, head, tail, tone in boxes:
        body.append(K.rect(x, 104, 176, 96, TINT[tone], C[tone], 8, sw=1.3))
        body.append(K.text(x + 12, 128, head, 11.2, C[tone], True))
        p, _ = K.para(x + 12, 148, tail, 9.6, 152, INK)
        body.append(p)
        if x < 640:
            body.append(K.line(x + 178, 152, x + 196, 152, C[tone], 1.6, arrow=True))
    body.append(K.rect(640, 218, 176, 62, 'white', C['crimson'], 7, sw=1.4, dash='5 4'))
    body.append(K.line(640, 220, 628, 196, C['crimson'], 1.4))
    body.append(K.text(652, 242, 'manifest arbitrariness', 11.0, C['crimson'], True))
    body.append(K.text(652, 260, 'Royappa 1974, Shayara Bano 2017', 9.6, INK))
    body.append(K.text(40, 232, 'the side exit: a law can be struck on its face, without a',
                       9.8, MUTE))
    body.append(K.text(40, 250, 'classification to test against anything', 9.8, MUTE))
    body.append(K.text(40, 300, 'THE TWO LIMBS OF THE SENTENCE ITSELF', 10.2, C['indigo'], True))
    body.append(K.text(40, 320, 'equality before the law, the British negative idea: nobody is above '
                       'the law', 10.0, INK))
    body.append(K.text(40, 338, 'the equal protection of the laws, the American positive idea: like '
                       'cases are treated alike', 10.0, INK))
    body.append(K.text(40, 366, 'a law that fails either question is void, and the questions are '
                       'cumulative and not alternative', 9.8, MUTE))
    h = 414
    svg = _PF(h, body, 'The equality funnel, and the exit that bypasses it',
              'The law enters the classification test and has to answer two questions, whether the '
              'differentia is intelligible and whether it has a rational nexus with the object, and '
              'a law that fails either is void. A side exit is drawn in outline and labelled manifest '
              'arbitrariness, from Royappa in 1974 and used in Shayara Bano in 2017, because a law '
              'can be struck on its face without a classification to test. Two lines below record '
              'the two limbs of the sentence itself, equality before the law and the equal '
              'protection of the laws.',
              note='The funnel and the exit are not rivals: the classification test asks whether the '
                   'grouping is rational, and the arbitrariness test asks whether the law is '
                   'reasonable at all.')
    return ('The funnel, and the exit beside it', svg,
            'The classification test in two questions, with manifest arbitrariness as a side exit, '
            'and the two limbs of Article 14.')


# ---------------------------------------------------------------- s7b-5
def ch07b_newsroom():
    """s7b-5. Room: the eight grounds on the wall, and the copies that were struck."""
    _LAYOUT[:] = ['room']
    body = [_id('F-023 F-024 F-025 V-009 J-010 J-011 J-019 X-001')]
    room, _floor = _room_frame(40, 86, W - 88, 320, floor_y=372)
    body.append(room)
    body.append(K.text(60, 112, 'THE NEWSROOM, AND THE WALL OF EIGHT GROUNDS THAT CAN STOP A '
                       'SENTENCE', 10.2, MUTE, True))
    grounds = [('sovereignty and integrity', 1963), ('security of the State', 1950),
               ('friendly relations', 1951), ('public order', 1951),
               ('decency or morality', 1950), ('contempt of court', 1950),
               ('defamation', 1950), ('incitement to an offence', 1951)]
    for i, (name, year) in enumerate(grounds):
        col, row = i % 4, i // 4
        x, y = 60 + col * 190, 128 + row * 58
        body.append(K.rect(x, y, 178, 46, TINT['indigo'], C['indigo'], 5, sw=1.1))
        body.append(K.text(x + 9, y + 18, name, 9.8, INK, True))
        body.append(K.text(x + 9, y + 34, str(year), 9.4, C['indigo']))
    body.append(K.text(60, 262, '4 grounds in 1950, 3 added by the First Amendment in 1951, 1 by '
                       'the Sixteenth in 1963', 9.8, MUTE))

    # the desk and the press
    body.append(K.rect(60, 288, 296, 70, TINT['amber'], C['amber'], 7, sw=1.2))
    body.append(K.text(72, 310, "THE SUB EDITOR'S DESK", 10.2, C['amber'], True))
    body.append(K.text(72, 326, 'a restriction must have a proximate', 9.4, INK))
    body.append(K.text(72, 340, 'connection with the ground it claims', 9.4, INK))
    body.append(K.text(72, 356, 'Romesh Thappar, the first proximity test', 9.0, MUTE))
    body.append(K.rect(372, 288, 300, 70, 'white', RULE, 7, sw=1.1))
    body.append(K.text(384, 310, 'THE PRESS', 10.2, MUTE, True))
    body.append(K.text(384, 328, 'a shutdown order must be published and', 9.4, INK))
    body.append(K.text(384, 344, 'reviewable: Anuradha Bhasin, 2020', 9.4, INK))
    body.append(K.rect(688, 288, 212, 70, TINT['crimson'], C['crimson'], 7, sw=1.2))
    body.append(K.text(700, 310, 'THE OUTPUT TRAY', 10.2, C['crimson'], True))
    body.append(K.text(700, 328, 'section 66A struck down,', 9.4, INK))
    body.append(K.text(700, 344, 'Shreya Singhal, 2015', 9.4, INK))

    # A sentence travels the room in one direction: the wall of grounds stops it or
    # does not, the desk tests the proximity of the ground, the press prints it and
    # the tray holds what is left. Three arrows, in that order.
    body.append(K.line(208, 242, 208, 284, C['indigo'], 1.5, arrow=True))
    body.append(K.line(358, 323, 368, 323, C['amber'], 1.5, arrow=True))
    body.append(K.line(674, 323, 684, 323, C['slate'], 1.5, arrow=True))

    # the count, with the old value struck through
    body.append(K.text(60, 392, 'THE COUNT OF FREEDOMS:', 10.0, C['crimson'], True))
    body.append(K.text(240, 392, '7', 10.0, C['crimson'], True))
    body.append(K.line(237, 388, 247, 388, C['crimson'], 1.8))
    body.append(K.text(256, 392, 'in 1950, clause (f) on property repealed on 20 June 1979, 6 '
                       'today', 10.0, C['crimson'], True))
    h = 470
    svg = _PF(h, body, 'Eight grounds on one wall, and the freedoms they restrict',
              'A newsroom with a wall board carrying the eight grounds of Article 19(2), each with '
              'the year it was added: sovereignty and integrity in 1963, security of the State in '
              '1950, friendly relations and public order in 1951, decency or morality, contempt of '
              'court, defamation and incitement to an offence. Below the wall, the sub editor desk '
              'records the proximity test from Romesh Thappar, the press records Anuradha Bhasin in '
              '2020, and the output tray records section 66A struck down in Shreya Singhal in 2015. '
              'A line at the foot records the count of freedoms, seven in 1950 and six today, with '
              'the earlier figure struck through.',
              note='The grounds belong to speech. A restriction on movement or on a profession is '
                   'defended under its own clause, and this is the plate that stops an answer '
                   'generalising one clause to the whole article.')
    return ('Eight grounds, and six freedoms', svg,
            'The eight grounds of Article 19(2) with their years, the proximity test, the internet '
            'shutdown rule, section 66A, and the count of freedoms.')


# ---------------------------------------------------------------- s7b-7
def _rungs(items, y0=96.0, step=42.0):
    """A ladder of measured rungs: (year, case, what it added, tone, outline).

    The rung under the step is drawn at the same indent and not in a repeating
    one, two three, because a ladder that keeps stepping right runs out of canvas
    on its last rung. The step is 42 and the rung 38, so eight rungs fit.

    A ladder is a sequence in time, and it is drawn with the time line the
    sequence has: a spine at the left, a node on it for every rung, and an arrow
    from the last node to the foot of the canvas, so the direction of travel is
    shown and not only implied by the order the boxes are stacked in.
    """
    out = []
    spine = 26.0
    for i, (year, case, added, tone, outline) in enumerate(items):
        y = y0 + i * step
        x = 40.0 + (i % 2) * 8.0
        w = W - 80.0 - (i % 2) * 8.0
        out.append(K.rect(x, y, w, 34, 'white' if outline else TINT[tone], C[tone], 6,
                          sw=1.2, dash='5 4' if outline else None))
        out.append(K.text(x + 12, y + 15, str(year), 10.6, C[tone], True))
        out.append(K.text(x + 62, y + 15, case, 10.4, INK, True))
        out.append(K.text(x + 62, y + 29, added, 9.4, INK))
        out.append(K.line(spine, y + 17, x - 2, y + 17, C[tone], 1.2))
    out.append(K.line(spine, y0 + 17, spine, y0 + (len(items) - 1) * step + 34,
                      MUTE, 1.6, arrow=True))
    for i in range(len(items)):
        out.append('<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>'
                   % (spine, y0 + i * step + 17, C[items[i][3]]))
    return out, y0 + len(items) * step


def ch07b_ladder():
    """s7b-7. Ladder: eight rungs from Gopalan to the climate right."""
    _LAYOUT[:] = ['ladder']
    body = [_id('F-027 J-001 J-002 J-003 J-004 J-016 J-017 J-018 J-023 J-024 C-001 V-011 V-012')]
    rungs = [(1950, 'A.K. Gopalan', 'procedure means any procedure a valid law lays down: the '
              'fairness of the law is not tested', 'crimson', True),
             (1978, 'Maneka Gandhi', 'the procedure must be right, just and fair, and Articles 14, '
              '19 and 21 are read together', 'green', False),
             (1979, 'Hussainara Khatoon', 'a speedy trial is implicit in Article 21, and an '
              'undertrial held too long must be released', 'indigo', False),
             (1981, 'Khatri', 'free legal aid flows from Article 21, and poverty is no answer',
              'amber', False),
             (1985, 'Olga Tellis', 'the right to life includes the right to livelihood', 'gold',
              False),
             (1993, 'Unni Krishnan', 'education up to fourteen years, subject thereafter to the '
              "State's capacity", 'slate', False),
             (2017, 'K.S. Puttaswamy', 'privacy, held by nine judges, with legality, necessity and '
              'proportionality', 'green', True),
             (2024, 'M.K. Ranjitsinh', 'a right against the adverse effects of climate change',
              'crimson', True)]
    rows, end = _rungs(rungs)
    body += rows
    body.append(K.text(40, end + 22, 'Article 21 is 17 words in the text, and Article 21A, added in '
                       '2002, makes education a right for ages 6 to 14', 9.8, MUTE))
    body.append(K.text(40, end + 42, 'the rungs drawn in outline are the ones where the Court '
                       'overruled itself or where the reading has been questioned', 9.8, MUTE))
    h = end + 106
    svg = _PF(h, body, 'Eight rungs from Gopalan to the climate right',
              'A ladder of eight rungs. In 1950 A.K. Gopalan held that procedure meant any procedure '
              'a valid law laid down, drawn in outline because it was overruled. In 1978 Maneka '
              'Gandhi held that the procedure must be right, just and fair and read Articles 14, 19 '
              'and 21 together. In 1979 the Hussainara Khatoon series read in a speedy trial, in '
              '1981 Khatri read in free legal aid, in 1985 Olga Tellis read in the right to '
              'livelihood, in 1993 Unni Krishnan read in education up to fourteen years. In 2017 '
              'K.S. Puttaswamy held by nine judges that privacy is a fundamental right, and in 2024 '
              'M.K. Ranjitsinh named a right against the adverse effects of climate change.',
              note='Maneka Gandhi in 1978 is the hinge: everything after it is an application of the '
                   'fairness standard, and the 28 years before it are the reason a page may not say '
                   'that the Court has always read Article 21 widely.')
    return ('The ladder from Gopalan to privacy', svg,
            'Eight rungs of Article 21, each with the case, the year and the one thing it added.')


# ---------------------------------------------------------------- s7b-8
def ch07b_arrest():
    """s7b-8. Flow: four rooms from the street to the magistrate, with the clock."""
    _LAYOUT[:] = ['flow']
    body = [_id('F-028 F-029 V-013 J-017 J-018')]
    rooms = [(40.0, 'the street', 'the arrest, and the grounds are stated', 'crimson'),
             (280.0, 'the police station', 'the lawyer is called, and the detention is entered',
              'amber'),
             (520.0, 'the vehicle', 'the journey, and its time is excluded from the clock',
              'indigo'),
             (760.0, 'the magistrate', 'production, and the clock stops here', 'green')]
    for x, head, tail, tone in rooms:
        body.append(K.rect(x, 104, 200, 110, TINT[tone], C[tone], 8, sw=1.3))
        body.append(K.text(x + 12, 128, head, 11.2, C[tone], True))
        p, _ = K.para(x + 12, 148, tail, 9.6, 176, INK)
        body.append(p)
    for x in (240.0, 480.0, 720.0):
        body.append(K.line(x - 16, 159, x + 16, 159, MUTE, 1.8, arrow=True))
    body.append(K.line(60, 252, 740, 252, C['indigo'], 2.0))
    for x in (60.0, 740.0):
        body.append(K.line(x, 244, x, 260, C['indigo'], 2.0))
    body.append(K.text(400, 244, '24 HOURS, EXCLUDING THE JOURNEY', 10.6, C['indigo'], True,
                       'middle'))
    body.append(K.notes(40, 268, ['the clock starts at the arrest and stops at production: it does not run to the filing of a charge sheet'], 9.8, MUTE)[0])

    left, h1 = K.card(40, 288, 440, 'AN ORDINARY ARREST: 2 RIGHTS AND A COURT',
                      ['to be told the grounds, and to consult a lawyer, under clause (1)',
                       'to be produced within 24 hours, under clause (2)',
                       'and the journey to the court is excluded from the 24 hours'],
                      tone='indigo')
    right, h2 = K.card(500, 288, 440, 'PREVENTIVE DETENTION: 2 RIGHTS TAKEN AWAY',
                       ['clause (3) withdraws clauses (1) and (2) from a preventive detainee',
                        'beyond 3 months, an advisory board of persons qualified to be High Court '
                        'judges must report before the 3 months expire'],
                       tone='crimson')
    body.append(left)
    body.append(right)
    h = 288 + max(h1, h2) + 24
    svg = _PF(h, body, 'Four rooms, one clock, and the regime that has no clock',
              'A flow of four rooms from the street where the arrest happens, to the police station '
              'where the lawyer is called and the detention is entered, to the vehicle where the '
              'journey time runs, to the magistrate where production stops the clock. A bar under '
              'the rooms marks the twenty four hours excluding the journey. Two panels below set '
              'the ordinary arrest, with two rights and a court, against preventive detention, '
              'where clause (3) withdraws those rights and an advisory board of persons qualified '
              'to be High Court judges must report before three months.',
              note='The clock stops at production and not at the filing of the charge sheet, and '
                   'the journey is excluded, which is why the vehicle is drawn as a room.')
    return ('From the street to the magistrate', svg,
            'The four stages of an arrest with the twenty four hour clock, and the preventive '
            'detention regime on the other side.')


# ---------------------------------------------------------------- s7b-14
def ch07b_dissent():
    """s7b-14. Ladder: the same rungs, with the contested ones marked."""
    _LAYOUT[:] = ['ladder']
    body = [_id('J-001 J-002 J-003 J-024 C-001')]
    body.append(K.text(40, 96, 'THE SAME EIGHT RUNGS, DRAWN AS A STRIP, WITH THE THREE THAT ARE '
                       'CONTESTED IN OUTLINE', 10.2, MUTE, True))
    marks = [(1950, 'Gopalan', 'overruled', 'crimson'),
             (1978, 'Maneka', 'the hinge', 'green'),
             (1979, 'Hussainara', 'settled', 'indigo'),
             (1981, 'Khatri', 'settled', 'amber'),
             (1985, 'Olga Tellis', 'settled', 'gold'),
             (1993, 'Unni', 'overtaken 21A', 'slate'),
             (2017, 'Puttaswamy', 'a new ground', 'green'),
             (2024, 'Ranjitsinh', 'the newest', 'crimson')]
    for i, (year, case, note, tone) in enumerate(marks):
        x = 40.0 + i * 112.0
        contested = case in ('Gopalan', 'Unni', 'Puttaswamy', 'Ranjitsinh')
        body.append(K.rect(x, 116, 104, 62, 'white' if contested else TINT[tone], C[tone], 6,
                           sw=1.2, dash='5 4' if contested else None))
        body.append(K.text(x + 8, 138, str(year), 10.4, C[tone], True))
        body.append(K.text(x + 8, 154, case, 9.6, INK, True))
        body.append(K.text(x + 8, 170, note, 8.4, MUTE))
    # The eight stops are years, so the strip carries a time axis under it with a
    # tick from every stop: the order of the boxes is the argument, and an axis
    # says so in one mark.
    body.append(K.line(48, 194, 940, 194, MUTE, 1.6, arrow=True))
    for i in range(len(marks)):
        body.append(K.line(40.0 + i * 112.0 + 8, 182, 40.0 + i * 112.0 + 8, 192, MUTE, 1.0))
    body.append(K.notes(40, 214, ['4 of the 8 are drawn in outline, because the Court overruled itself or the reading has been questioned, and the first was the law for 28 years: 1950 to 1978'], 9.8, MUTE)[0])

    # Two measured panels. Each was drawn as three pre-split lines on a pitch of 18
    # units, and at the floor those lines are wider than the panel, so the canvas
    # was widened to keep the last words. A card measures its own text and the
    # panel grows downward instead.
    left_svg, lh = K.card(40, 232, 430, 'WHAT GOPALAN HELD, AND FOR HOW LONG',
                          ['procedure established by law meant a procedure laid down by a '
                           'valid law, and the Court would not test its fairness: 28 years, '
                           'and the emergency of 1975 was decided on that reading'],
                          'crimson', head_size=10.2, body_size=9.8)
    right_svg, rh = K.card(490, 232, 450, 'WHAT MANEKA GANDHI REPLACED IT WITH',
                           ['the procedure must be right, just and fair and not arbitrary, '
                            'fanciful or oppressive, and Articles 14, 19 and 21 are not '
                            'watertight compartments: every later expansion follows from '
                            'this'], 'green', head_size=10.2, body_size=9.8)
    body += [left_svg, right_svg]
    tail = 232 + max(lh, rh) + 22
    body.append(K.notes(40, tail, ['a candidate who writes that the Court has always read Article 21 widely is wrong by 28 years'], 9.8, C['crimson'])[0])
    h = tail + 44
    svg = _PF(h, body, 'The ladder again, with the dissents marked',
              'The eight rungs of Article 21 drawn as a strip, with four of them in outline because '
              'the Court was divided or because the reading has been questioned: Gopalan, which was '
              'overruled, Unni Krishnan, which was overtaken for ages six to fourteen by Article '
              '21A, Puttaswamy, which overruled earlier decisions, and Ranjitsinh, which is the '
              'newest rung. Two panels below set what Gopalan held for twenty eight years against '
              'what Maneka Gandhi replaced it with.',
              note='The ladder is not a smooth ascent. The direction of travel has repeatedly '
                   'followed the minority, and a mains answer that says so is stronger than one '
                   'that pretends the Court has been of one mind.')
    return ('The ladder again, with the dissents marked', svg,
            'The same eight rungs as a strip, with the contested ones in outline and Gopalan set '
            'against Maneka Gandhi.')


FIGS.update({
    'ch07b-funnel': ch07b_funnel,
    'ch07b-newsroom': ch07b_newsroom,
    'ch07b-ladder': ch07b_ladder,
    'ch07b-arrest': ch07b_arrest,
    'ch07b-dissent': ch07b_dissent,
})


# ---------------------------------------------------------------- s7c-0
def ch07c_design():
    """s7c-0. Fork: three prongs, the third drawn in outline."""
    _LAYOUT[:] = ['fork']
    body = [_id('F-021')]
    body.append(K.rect(40, 170, 150, 76, TINT['slate'], C['slate'], 8, sw=1.4))
    body.append(K.text(52, 192, 'CHAPTER 07C', 11.0, C['slate'], True))
    p, _ = K.para(52, 210, 'three subjects, and the exit one of them took', 9.6, 126, INK)
    body.append(p)
    body.append(K.line(192, 208, 236, 208, C['slate'], 1.6))
    body.append(K.line(236, 130, 236, 366, C['slate'], 1.6))

    prongs = [('exploitation', 'Articles 23 and 24 bind a private person, which the rest of Part '
               'III does not', 'crimson', 112.0, False),
              ('religion', 'Articles 25 to 28 bind the State, and give it a power to reform what it '
               'protects', 'green', 212.0, False),
              ('property', 'Articles 31A to 31C and Article 300A: it left Part III in 1979, and the '
               'prong is drawn in outline for that reason', 'indigo', 312.0, True)]
    for head, tail, tone, y, outline in prongs:
        body.append(K.line(236, y + 34, 266, y + 34, C[tone], 1.6, arrow=True))
        body.append(K.rect(270, y, 660, 68, 'white' if outline else TINT[tone], C[tone], 7, sw=1.3,
                           dash='5 4' if outline else None))
        body.append(K.text(284, y + 24, head, 11.4, C[tone], True))
        p2, _ = K.para(284, y + 42, tail, 9.8, 620, INK)
        body.append(p2)

    body.append(K.notes(40, 412, ['the design is the same in each file: who the right binds, what the limits are, what the remedy is, and what a reader must not confuse'], 9.8, MUTE)[0])
    h = 460
    svg = _PF(h, body, 'Three subjects, and the one that left the Part',
              'A fork with three prongs. The first is exploitation, Articles 23 and 24, which bind a '
              'private person. The second is religion, Articles 25 to 28, which bind the State and '
              'give it a power to reform. The third is property, Articles 31A to 31C and Article '
              '300A, drawn in outline because property left Part III on 20 June 1979.',
              note='The outline prong is the point of the plate: a page that draws property as a '
                   'fundamental right is drawing the 1950 Constitution and not this one.')
    return ('Three prongs, and the outline one', svg,
            'Exploitation, religion and property, with property drawn in outline because it is no '
            'longer a fundamental right.')


# ---------------------------------------------------------------- s7c-1
def ch07c_workplace():
    """s7c-1. Room: the contractor's site and the factory floor."""
    _LAYOUT[:] = ['room']
    body = [_id('F-001 F-002 F-003 F-004 V-001 V-002 J-001 J-002 J-003 P-004')]
    room, _floor = _room_frame(40, 86, W - 88, 300, floor_y=356)
    body.append(room)
    body.append(K.text(60, 112, "THE CONTRACTOR'S SITE, AND THE FACTORY FLOOR", 10.2, MUTE, True))

    # zone one
    body.append(K.rect(60, 124, 420, 200, TINT['crimson'], C['crimson'], 8, sw=1.2))
    body.append(K.text(72, 148, 'ZONE ONE: THE SITE, ARTICLE 23', 10.4, C['crimson'], True))
    body.append(K.text(72, 172, 'three things are forbidden', 10.4, INK, True))
    for i, line in enumerate(['traffic in human beings', 'begar, which is unpaid forced labour',
                              'other similar forms of forced labour']):
        body.append(_circle(80, 190 + i * 20, 3.0, C['crimson']))
        body.append(K.text(92, 194 + i * 20, line, 9.6, INK))
    body.append(K.rect(72, 252, 396, 58, 'white', C['crimson'], 6, sw=1.1, dash='4 4'))
    body.append(K.text(84, 272, 'THE WAGE SLIP: less than the minimum wage is forced labour',
                       9.8, C['crimson'], True))
    body.append(K.text(84, 290, 'Asiad workers case, 1982, and the article binds a private '
                       'contractor', 9.4, INK))
    body.append(K.text(84, 304, 'Bonded Labour System (Abolition) Act 1976, which is 26 years late',
                       9.4, MUTE))

    # zone two
    body.append(K.rect(500, 124, 424, 200, TINT['indigo'], C['indigo'], 8, sw=1.2))
    body.append(K.text(512, 148, 'ZONE TWO: THE FACTORY FLOOR, ARTICLE 24', 10.4, C['indigo'], True))
    body.append(K.text(512, 172, 'the height chart on the wall', 10.4, INK, True))
    # the chart
    body.append(K.line(524, 188, 524, 300, MUTE, 1.6))
    for y, label, tone in ((300, 'birth', 'slate'), (256, '14: no factory, no mine', 'crimson'),
                           (212, '18: no hazardous work', 'amber')):
        body.append(K.line(518, y, 530, y, C[tone], 1.8))
        body.append(K.text(538, y + 4, label, 9.6, C[tone]))
    body.append(K.rect(700, 188, 212, 100, 'white', RULE, 6, sw=1.1))
    body.append(K.text(712, 208, 'THE STATUTE', 9.8, MUTE, True))
    body.append(K.text(712, 226, 'the 1986 Act, as amended', 9.4, INK))
    body.append(K.text(712, 242, 'in 2016: no work below 14', 9.4, INK))
    body.append(K.text(712, 258, 'outside a family enterprise,', 9.4, INK))
    body.append(K.text(712, 274, 'and no hazardous work at 14', 9.4, INK))

    # One employer, two articles: the arrow runs from the site to the factory floor,
    # because Article 23 binds a private person and Article 24 binds the same person
    # at the same gate.
    body.append(K.line(484, 224, 497, 224, C['slate'], 1.6, arrow=True))
    body.append(K.text(60, 336, 'Article 23(2) permits compulsory service for public purposes, and '
                       'forbids discrimination in imposing it', 9.8, MUTE))
    h = 452
    svg = _PF(h, body, 'Two zones, three forbidden things, and a chart on the wall',
              'A room in two zones. The first is the contractor site under Article 23, with the '
              'three things the article forbids, traffic in human beings, begar and other similar '
              'forms of forced labour, and a wage slip recording that less than the minimum wage is '
              'forced labour, from the Asiad workers case of 1982, with the Bonded Labour System '
              'Act of 1976 arriving twenty six years after the right. The second zone is the factory '
              'floor under Article 24, with a height chart marked at fourteen for any factory, mine '
              'or hazardous employment and at eighteen for hazardous work, and the 1986 Act as '
              'amended in 2016 beside it.',
              note='These are the two articles a private employer has to obey. A contract that pays '
                   'less than the minimum wage is forced labour, and the employer is the defendant '
                   'and not the State.')
    return ('The site and the factory floor', svg,
            'Article 23 with its three forbidden things and the minimum wage slip, and Article 24 '
            'with the two lines at fourteen and eighteen.')


# ---------------------------------------------------------------- s7c-2
def ch07c_gate():
    """s7c-2. Gate: four openings, three locks, and a side door for reform."""
    _LAYOUT[:] = ['gate']
    body = [_id('F-005 F-006 V-003')]
    body.append(K.text(40, 96, 'ARTICLE 25(1): FOUR OPENINGS, AND THE LOCKS ON THE OUTSIDE', 10.2,
                       MUTE, True))
    openings = [('conscience', 40.0), ('profess', 216.0), ('practise', 392.0),
                ('propagate', 568.0)]
    for head, x in openings:
        body.append(K.rect(x, 112, 156, 84, TINT['green'], C['green'], 8, sw=1.4))
        body.append(K.arc if False else '')
        body.append(K.text(x + 12, 142, head, 12.0, C['green'], True))
        body.append(K.text(x + 12, 164, 'every person', 9.6, MUTE))
    for head, x in (('public order', 216.0), ('morality', 392.0), ('health', 568.0)):
        body.append(K.rect(x, 208, 156, 40, 'white', C['crimson'], 6, sw=1.2, dash='5 4'))
        body.append(K.text(x + 12, 233, head, 10.2, C['crimson'], True))
    body.append(K.text(40, 233, 'three locks', 10.2, C['crimson'], True))
    # The three locks stand outside the openings and are drawn shutting them: a short
    # arrow up from each lock to the opening it locks, and one from the label to the
    # three of them.
    for x in (216.0, 392.0, 568.0):
        body.append(K.line(x + 78, 206, x + 78, 200, C['crimson'], 1.4, arrow=True))
    body.append(K.line(120, 228, 210, 228, C['crimson'], 1.4, arrow=True))
    body.append(K.notes(40, 270, ['and the fourth lock is the whole of Part III: the article is subject to the other provisions of this Part'], 9.8, MUTE)[0])

    body.append(K.rect(40, 288, 420, 96, TINT['amber'], C['amber'], 7, sw=1.2))
    body.append(K.text(52, 310, 'THE SIDE DOOR, ARTICLE 25(2)(b)', 10.2, C['amber'], True))
    body.append(K.text(52, 330, 'social welfare and reform, and the throwing open of a Hindu', 9.6,
                       INK))
    body.append(K.text(52, 348, 'religious institution of a public character to all classes and', 9.6,
                       INK))
    body.append(K.text(52, 366, 'sections: the clause that carried temple entry', 9.6, INK))
    expl_svg, eh = K.card(480, 288, 440, 'THE TWO EXPLANATIONS',
                          ['the wearing and carrying of kirpans is part of the profession of '
                           'the Sikh religion, and a reference to Hindus includes the Sikh, '
                           'Jaina and Buddhist religion'], 'slate',
                          head_size=10.2, body_size=9.6, min_h=96.0)
    body.append(expl_svg)
    h = max(434, 288 + eh + 24)
    svg = _PF(h, body, 'Four openings, three locks, and a side door',
              'Article 25(1) drawn as a gate with four openings, conscience, profess, practise and '
              'propagate, and three locks outside them, public order, morality and health, with a '
              'fourth lock that is the whole of Part III. A side door labelled Article 25(2)(b) '
              'carries social welfare and reform and the throwing open of a Hindu religious '
              'institution of a public character, which is the clause that carried temple entry, '
              'and a panel records the two explanations in the article, the kirpan and the word '
              'Hindu.',
              note='The freedom and the reform are in the same article. A page that quotes only the '
                   'first half of Article 25 has the right and not the power that limits it.')
    return ('The gate, its locks, and the side door', svg,
            'The four freedoms of Article 25, the three locks on them, the reform clause, and the '
            'two explanations.')


# ---------------------------------------------------------------- s7c-4
def ch07c_property():
    """s7c-4. Ladder: six amendments, with the cut back drawn on the rung."""
    _LAYOUT[:] = ['ladder']
    body = [_id('F-008 F-009 F-013 F-014 F-015 F-016 F-017 F-018 F-019 V-005 V-008 V-009 V-010 '
                'V-011 V-012 J-014 J-015 J-016 J-017 J-018 C-002 P-002 P-003 X-001 X-003 X-004')]
    rungs = [(1950, 'Articles 19(1)(f) and 31', 'property is a fundamental right, and a challenge '
              'can go to Article 32', 'gold', False),
             (1951, 'the First Amendment', 'Article 31A saves an estate law, and Article 31B puts 13 '
              'Acts in the new Ninth Schedule', 'indigo', False),
             (1955, 'the Fourth Amendment', 'Article 31A is extended, and a ceiling law joins the '
              'saved class', 'green', False),
             (1964, 'the Seventeenth Amendment', 'Article 31A is extended again, and more State '
              'laws come inside the shield', 'amber', False),
             (1971, 'Article 31C, the Twenty-fifth', 'a law giving effect to Article 39(b) and 39(c) '
              'is protected from Articles 14 and 19', 'slate', False),
             (1976, 'the Forty-second, widening 31C', 'the protection is extended to every directive '
              'principle, and cut back in 1980', 'crimson', True),
             (1979, 'Articles 19(1)(f) and 31 repealed', 'property becomes Article 300A, a '
              'constitutional right enforced under Article 226', 'crimson', False)]
    rows, end = _rungs(rungs, y0=92.0, step=44.0)
    body += rows
    cut_y = 92.0 + 5 * 44.0
    body.append(K.line(60, cut_y - 6, 632, cut_y - 6, C['crimson'], 2.0, dash='6 4'))
    body.append(K.text(640, cut_y - 2, 'CUT BACK IN 1980: 39(b) AND 39(c) ONLY', 9.4,
                       C['crimson'], True))
    body.append(K.notes(40, end + 22, ['Kesavananda, 1973, struck the declaration clause; Coelho, 2007, opened a post-1973 addition to the Ninth Schedule to review'], 9.6, MUTE)[0])
    body.append(K.notes(40, end + 40, ['the seven sub-rights read out of Article 300A in 2024: public purpose, notice, hearing, reasons, restitution, compensation, and time'], 9.6, MUTE)[0])
    h = end + 96
    svg = _PF(h, body, 'Six amendments, and the rung that was cut back',
              'A ladder of seven rungs. In 1950 property was a fundamental right under Article '
              '19(1)(f) and Article 31. In 1951 the First Amendment added Article 31A for an estate '
              'law and Article 31B, which put 13 Acts in the Ninth Schedule. The Fourth Amendment in '
              '1955 and the Seventeenth in 1964 extended Article 31A. The Twenty-fifth in 1971 added '
              'Article 31C for Article 39(b) and 39(c). The Forty-second in 1976 widened it to every '
              'directive principle, and that widening is drawn in outline because Minerva Mills cut '
              'it back in 1980. In 1979 Articles 19(1)(f) and 31 were repealed and property became '
              'Article 300A.',
              note='Six amendments in twenty eight years, and the last of them did not delete the '
                   'right: it moved it out of Part III and changed the writ that enforces it.')
    return ('Six amendments, one exit', svg,
            'The property line from 1950 to 1979 as seven rungs, with the cut back marked and the '
            'two later judgments named.')


# ---------------------------------------------------------------- s7c-5
def ch07c_triangle():
    """s7c-5. Tile board: three corners, and the base they stand on."""
    _LAYOUT[:] = ['board']
    body = [_id('F-010 F-011 F-012 F-020 V-006 V-007 J-009 J-010 J-011 J-012 J-013 P-005 X-002')]
    body.append(K.text(40, 94, 'TWO ARTICLES, THREE CORNERS, AND A BASE OF TWO RULES', 10.2,
                       MUTE, True))
    corners = [(40.0, 'Article 29(1)', 'a culture: any section of citizens with a distinct '
                'language, script or culture may conserve it', 'indigo'),
               (356.0, 'Article 30(1)', 'an institution: all minorities may establish and '
                'administer institutions of their choice', 'green'),
               (672.0, 'Article 30(1A)', 'the money: on compulsory acquisition, the amount must '
                'not defeat the right', 'amber')]
    for x, head, tail, tone in corners:
        body.append(K.rect(x, 108, 268, 118, TINT[tone], C[tone], 8, sw=1.3))
        body.append(K.text(x + 12, 132, head, 11.4, C[tone], True))
        p, _ = K.para(x + 12, 152, tail, 9.6, 244, INK)
        body.append(p)
    # The base is what the three corners stand on, so each corner is drawn standing
    # on it: three arrows down into the band.
    for x in (40.0, 356.0, 672.0):
        body.append(K.line(x + 134, 228, x + 134, 254, C['slate'], 1.4, arrow=True))
    base_svg, bh = K.card(40, 256, 900,
                          'THE BASE: minority status is decided STATE WISE, D.A.V. College '
                          '1971, and Article 15(5) does not reach a minority institution, '
                          'P.A. Inamdar 2005',
                          ['a minority may administer, but not maladminister: T.M.A. Pai, '
                           'eleven judges, 2002'], 'slate',
                          head_size=9.8, body_size=9.6, head_lc=True, min_h=54.0)
    body.append(base_svg)
    y_lo = 256 + bh + 18
    not_svg, nh = K.card(40, y_lo, 440, 'WHAT ARTICLE 29 IS NOT',
                         ['clause (1) protects ANY section of citizens, which need not be a '
                          'minority, and clause (2) protects ANY citizen on 5 grounds'],
                         'crimson', head_size=10.2, body_size=9.6, min_h=84.0)
    does_svg, dh = K.card(500, y_lo, 440, 'WHAT ARTICLE 30 DOES THAT 29 DOES NOT',
                          ['it names minorities, and it protects the institution itself, its '
                           'establishment and its administration, against a reservation '
                           'policy'], 'green', head_size=10.2, body_size=9.6, min_h=84.0)
    body += [not_svg, does_svg]
    h = y_lo + max(nh, dh) + 24
    svg = _PF(h, body, 'Three corners, and the base that carries them',
              'A board of three corners. Article 29(1) protects a culture and is available to any '
              'section of citizens. Article 30(1) protects the establishment and administration of '
              'an institution and is available to a minority. Article 30(1A), inserted by the '
              'Forty-fourth Amendment in 1978, protects the money on a compulsory acquisition. '
              'Below them a base records two rules, that minority status is decided State wise from '
              'D.A.V. College in 1971 and that Article 15(5) does not reach a minority institution '
              'from P.A. Inamdar in 2005, with T.M.A. Pai in 2002 holding that a minority may '
              'administer but not maladminister. Two panels below state what Article 29 is not and '
              'what Article 30 does that Article 29 does not.',
              note='Article 29 is not the minority article. That is the one sentence this plate '
                   'exists to fix, because the two articles are taught as a pair.')
    return ('Two articles, three corners', svg,
            'Article 29, Article 30 and Article 30(1A) as three corners, on a base of two rules, '
            'with the difference between the two articles stated.')


# ---------------------------------------------------------------- s7c-6
def ch07c_bench():
    """s7c-6. Room: a bench, four questions on the board, an exhibit on the table."""
    _LAYOUT[:] = ['room']
    body = [_id('J-004 J-005 J-006 J-007 J-019 P-001')]
    room, _floor = _room_frame(40, 86, W - 88, 300, floor_y=356)
    body.append(room)
    body.append(K.text(60, 112, 'THE BENCH, THE FOUR QUESTIONS BEHIND IT, AND ONE EXHIBIT',
                       10.2, MUTE, True))
    # the board
    body.append(K.rect(60, 124, 520, 200, 'white', RULE, 6, sw=1.2))
    body.append(K.text(74, 146, 'ON THE BOARD, IN THE ORDER THE BENCH ASKS THEM', 9.8, MUTE, True))
    questions = ['1. is the practice essential to the religion',
                 '2. is it religious at all, or a secular activity',
                 "3. does the State's reform clause cover it",
                 '4. is the restriction proportionate']
    for i, q in enumerate(questions):
        body.append(K.text(78, 174 + i * 24, q, 10.2, INK))
    body.append(K.text(78, 292, 'the test is the Court\'s and not the community\'s: that is the '
                       'point of the plate', 9.6, C['crimson']))
    body.append(K.text(78, 310, 'Shirur Mutt 1954, Devaru 1958, Bijoe Emmanuel 1986, Sabarimala '
                       '2018', 9.6, MUTE))

    # the bench
    body.append(_chair(620, 140, 240, 52, 'indigo', 'the bench',
                       'five judges, or seven, or nine'))
    # The board asks, the exhibit is put in, and both arrive at the bench: two
    # arrows, because that is the direction the case runs.
    body.append(K.line(584, 168, 616, 164, C['indigo'], 1.5, arrow=True))
    body.append(K.line(740, 248, 740, 196, C['amber'], 1.5, arrow=True))

    # the exhibit
    body.append(K.rect(620, 250, 240, 74, TINT['amber'], C['amber'], 6, sw=1.2))
    body.append(K.text(632, 272, 'THE EXHIBIT: A TEMPLE DOOR', 9.8, C['amber'], True))
    body.append(K.text(632, 290, 'opened by Article 25(2)(b), which prevails', 9.4, INK))
    body.append(K.text(632, 306, 'over Article 26(b): Devaru, 1958', 9.4, INK))
    h = 452
    svg = _PF(h, body, 'The four questions, asked in order',
              'A room with a bench and a board. The board carries the four questions the Court asks '
              'in order: whether the practice is essential to the religion, whether it is religious '
              'at all or a secular activity the State may regulate, whether the reform clause covers '
              'it, and whether the restriction is proportionate. A line under the questions records '
              'that the test is the Court and not the community that applies it, with the four cases '
              'named by year. The bench sits to the right, and the exhibit on the table is a temple '
              'door, opened by Article 25(2)(b) prevailing over Article 26(b) in Devaru in 1958.',
              note='The order matters: a practice that is not religious never reaches the reform '
                   'clause, and one that passes every question still has to be proportionate.')
    return ('The bench, and the four questions', svg,
            'The essential practices test as four questions in order, with the bench, the four '
            'cases and the temple door exhibit.')


# ---------------------------------------------------------------- s7c-13
def ch07c_freedoms():
    """s7c-13. Matrix: one row per freedom, its own clause, and the one word."""
    _LAYOUT[:] = ['matrix']
    body = [_id('F-023 F-024 F-025 V-009 X-001')]
    head = ['the freedom, Article 19(1)', 'its own clause', 'the one word that limits it']
    rows = [
        ['(a) speech and expression', 'clause (2): 8 grounds, from 1950, 1951 and 1963',
         'reasonable'],
        ['(b) assemble peaceably and without arms', 'clause (3): sovereignty and integrity, public '
                                                    'order, morality', 'reasonable'],
        ['(c) form associations or unions', 'clause (3): the same three heads, shared with assembly',
         'reasonable'],
        ['(d) move freely throughout India', 'clause (4): the interests of the general public',
         'reasonable'],
        ['(e) reside and settle in any part of India', 'clause (5): the interests of the general '
                                                       'public, and a protected area', 'reasonable'],
        ['(g) practise a profession, trade or business', 'clause (6): the public interest, '
                                                         'professional qualification, and a State '
                                                         'monopoly', 'reasonable'],
    ]
    body_svg, end = _table(40, 96, [300, 430, 210], head, rows, fs=10.0)
    body.append(body_svg)
    # the struck through row
    body.append(K.rect(40, end + 6, 900, 34, 'white', C['crimson'], 5, sw=1.1, dash='5 4'))
    body.append(K.notes(48, end + 28, ['(f) acquire, hold and dispose of property'], 10.0, C['crimson'])[0])
    body.append(K.line(48, end + 24, 262, end + 24, C['crimson'], 1.6))
    body.append(K.text(352, end + 28, 'repealed on 20 June 1979, and the letters were never '
                       'renumbered', 9.8, MUTE))
    body.append(K.notes(40, end + 62, ['6 freedoms, 1 struck through, 5 restriction clauses, and 8 grounds in clause (2) alone: a restriction on movement cannot be defended with the grounds of clause (2)'], 9.6, MUTE)[0])
    h = end + 122
    svg = _PF(h, body, 'One freedom, one clause, and the word that limits it',
              'A matrix with one row per freedom in Article 19(1). Each row gives the freedom, its '
              'own restriction clause and the heads that clause carries, and the one word that '
              'limits every clause, which is reasonable. The row that would carry property is drawn '
              'under the table, struck through, because clause (1)(f) was repealed on 20 June 1979 '
              'and the remaining letters were never renumbered, so the article reads (a) to (e) and '
              '(g).',
              note='The eight grounds belong to speech. This is the plate that stops an answer '
                   'generalising a restriction on one freedom to another.')
    return ('Six freedoms, five clauses', svg,
            'Each freedom of Article 19 with its own restriction clause, the missing clause (f) '
            'struck through, and the count of grounds.')


FIGS.update({
    'ch07c-design': ch07c_design,
    'ch07c-workplace': ch07c_workplace,
    'ch07c-gate': ch07c_gate,
    'ch07c-property': ch07c_property,
    'ch07c-triangle': ch07c_triangle,
    'ch07c-bench': ch07c_bench,
    'ch07c-freedoms': ch07c_freedoms,
})
