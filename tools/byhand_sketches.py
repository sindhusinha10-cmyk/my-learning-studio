#!/usr/bin/env python3
"""The seven margin sketches of the first BY HAND round.

Each one is a drawing a candidate makes in the margin of an answer book in forty
five seconds, from the bank of twelve in `ch01-writing-standard.md` section 4.
The rule the drawing obeys, and the one `tools/byhand_check.py` measures:

    at most eight words of label, at most two numbers

so the figure carries the relation and the note card carries the figures. A
sketch that needed the counts of the three lists would be a plate, not a note.
"""
from handdraw import (INK, PENCIL, RED, SLATE, GREEN, Pen, svg)

W = 640


# --------------------------------------------------------------------- 1919
def ch01_bh_1919():
    p = Pen(seed=11)
    b = []
    b.append(p.box(250, 16, 180, 40, 'Governor'))
    b.append(p.stroke([(340, 56), (340, 80)]))
    b.append(p.stroke([(180, 80), (500, 80)]))
    b.append(p.stroke([(180, 80), (180, 104)]))
    b.append(p.stroke([(500, 80), (500, 104)]))
    b.append(p.box(90, 104, 180, 48, 'reserved'))
    b.append(p.box(410, 104, 180, 48, 'transferred'))
    b.append(p.at(180, 176, 'police, finance', 13, PENCIL, 'middle'))
    b.append(p.at(500, 176, 'education, health', 13, PENCIL, 'middle'))
    b.append(p.box(16, 112, 56, 32, 'purse', 12, RED))
    b.append(p.arrow([(72, 128), (88, 128)], RED, 1.5))
    b.append(p.arrow([(96, 224), (556, 224)], PENCIL, 1.3))
    b.append(p.at(96, 244, '1921', 12, PENCIL))
    b.append(p.at(500, 244, '1935', 12, PENCIL, 'end'))
    return ('Margin sketch, 1919: the purse drawn on the reserved side',
            svg(W, 258, 'The governor of a province above a fork: the reserved '
                'subjects with the purse beside them, the transferred subjects '
                'with the schools, and the experiment running from 1921 to 1935.',
                b),
            'Two lists under one Governor, and the money on the side that held '
            'the police. A minister could propose a school and could not pay '
            'for it, and that is the whole failure of dyarchy in one drawing.')


# --------------------------------------------------------------------- 1935
def ch01_bh_1935():
    p = Pen(seed=23)
    b = []
    b.append(p.at(20, 32, '1935', 12, PENCIL))
    b.append(p.box(20, 44, 180, 54, 'Federal'))
    b.append(p.box(230, 44, 180, 54, 'Provincial'))
    b.append(p.box(440, 44, 180, 54, 'Concurrent'))
    b.append(p.arrow([(110, 98), (276, 150)]))
    b.append(p.arrow([(320, 98), (320, 150)]))
    b.append(p.arrow([(530, 98), (366, 150)]))
    b.append(p.box(150, 150, 300, 50, 'Seventh Schedule', 13, SLATE))
    b.append(p.at(462, 182, '1950', 12, PENCIL))
    return ('Margin sketch, 1935: three lists that became the Seventh Schedule',
            svg(W, 250, 'Three columns named Federal, Provincial and Concurrent '
                'run down into one box named the Seventh Schedule, showing that '
                'the division of 1935 is the division of 1950.',
                b),
            'The division drawn as the paper asks for it: three lists drafted '
            'in 1935 to divide power between a Viceroy and eleven provinces, '
            'kept by the Republic, which changed who holds the two ends.')


# --------------------------------------------------------------------- 1947
def ch01_bh_1947():
    p = Pen(seed=31)
    b = []
    b.append(p.box(20, 30, 170, 50, 'Act'))
    b.append(p.at(105, 98, '1947', 12, PENCIL, 'middle'))
    b.append(p.arrow([(190, 44), (326, 32)]))
    b.append(p.arrow([(190, 66), (326, 88)]))
    b.append(p.box(330, 10, 180, 44, 'India'))
    b.append(p.box(330, 66, 180, 44, 'Pakistan'))
    b.append(p.box(20, 156, 170, 46, 'Assembly'))
    b.append(p.arrow([(190, 179), (326, 179)]))
    b.append(p.box(330, 156, 210, 46, 'constitution', 13, SLATE, dash='6 5'))
    b.append(p.at(435, 228, 'still to write', 12, PENCIL, 'middle'))
    b.append(p.at(552, 184, '1950', 12, PENCIL))
    return ('Margin sketch, 1947: power transferred, the text still to come',
            svg(W, 250, 'One Act hands power to two dominions within weeks, and '
                'the Assembly is left writing a constitution that arrives only '
                'in 1950, drawn as a dashed box.',
                b),
            'The Act of 1947 divided the country and transferred sovereignty in '
            'six weeks. It did not write the constitution, and never claimed '
            'to, so the dashed box belongs to the Assembly and not to the '
            'statute.')


# --------------------------------------------------------------------- 1950
def ch01_bh_graft():
    p = Pen(seed=43)
    b = []
    b.append(p.box(30, 36, 190, 60, 'Act', 13))
    b.append(p.at(125, 114, '1935', 12, PENCIL, 'middle'))
    b.append(p.box(420, 36, 190, 60, '', 13))
    b.append(p.at(515, 72, '1950', 15, INK, 'middle'))
    b.append(p.arrow([(222, 60), (416, 60)]))
    b.append(p.at(318, 48, 'law kept', 12, GREEN, 'middle'))
    b.append(p.arrow([(418, 92), (224, 92)], RED, 1.5))
    b.append(p.at(318, 116, 'authority cut', 12, RED, 'middle'))
    return ('Margin sketch, 1950: what was kept and what was cut',
            svg(W, 150, 'Two boxes for the two constitutions joined by two '
                'arrows in opposite directions, one carrying the body of law '
                'forward and one striking the authority of the earlier statute.',
                b),
            'The graft in two arrows. Article 372 keeps every Act that was in '
            'force, and Article 395 repeals the statute that had made them. '
            'Nothing is copied and nothing is lost, so the body of law looks '
            'inherited while the authority that stands behind it does not.')


# --------------------------------------------------------------------- ladder
def ch01_bh_ladder():
    p = Pen(seed=57)
    b = []
    y, x, tread, rise = 216, 62, 62, 21
    for i in range(8):
        b.append(p.stroke([(x, y), (x, y - rise), (x + tread, y - rise)]))
        if i in (1, 3, 5, 7):
            name = {1: 'presence', 3: 'voice', 5: 'autonomy', 7: 'republic'}[i]
            b.append(p.at(x - 4, y - rise - 7, name, 12, INK, 'end'))
        y -= rise
        x += tread
    b.append(p.arrow([(40, 222), (40, 62)], SLATE, 1.4))
    b.append(p.stroke([(40, 216), (60, 216)], PENCIL, 1.2, dash='5 4'))
    b.append(p.at(20, 240, '1858', 12, PENCIL))
    b.append(p.at(600, 44, '1950', 12, PENCIL, 'end'))
    return ('Margin sketch, the ladder: eight rungs and the arrow up',
            svg(W, 262, 'A staircase of eight rungs rising from the left to the '
                'right, with four of them named, and an arrow pointing up the '
                'whole flight from 1858 to 1950.',
                b),
            'Four words carry the ladder, because the rungs between them are '
            'tested by the same movements. Eight rungs will place any Act on '
            'the scale, and placing an Act on the scale is what the question '
            'asks for.')


# --------------------------------------------------------------------- 356
def ch01_bh_emergency():
    p = Pen(seed=71)
    b = []
    b.append(p.box(30, 20, 210, 44, 's. 93'))
    b.append(p.box(400, 20, 210, 44, 'Article 356', 13, SLATE))
    for i, (name, y) in enumerate((('vote', 104), ('ceiling', 142),
                                   ('review', 180))):
        b.append(p.at(320, y, name, 13, PENCIL, 'middle'))
        b.append(p.tick(486, y - 6))
        b.append(p.cross(122, y - 18, RED, 10))
    b.append(p.arrow([(150, 210), (392, 210)], RED, 1.4))
    b.append(p.at(271, 202, 'check', 12, RED, 'middle'))
    return ('Margin sketch, the emergency clause: the same device, three checks added',
            svg(W, 240, 'Two columns for section 93 of 1935 and Article 356 of '
                '1950, with three rows for a vote, a ceiling and judicial '
                'review, ticked only in the 1950 column.',
                b),
            'Both clauses suspend a government; only one of them has to ask a '
            'legislature. The three ticks are the three additions of 1950, and '
            'the word review carries the judgment of 1994 that made the '
            'proclamation answerable to a court.')


# --------------------------------------------------------------------- spine
def ch01_bh_spine():
    p = Pen(seed=83)
    b = []
    b.append(p.arrow([(320, 40), (320, 222)], INK, 1.8))
    for name, y, side in (('Company', 62, 'r'), ('Crown', 112, 'l'),
                          ('dyarchy', 162, 'r'), ('republic', 206, 'l')):
        b.append(p.stroke([(290, y), (350, y)], INK, 1.4))
        if side == 'r':
            b.append(p.at(366, y + 5, name, 13, INK))
        else:
            b.append(p.at(274, y + 5, name, 13, INK, 'end'))
    b.append(p.stroke([(470, 62), (470, 206)], PENCIL, 1.1, dash='5 4'))
    b.append(p.stroke([(470, 62), (486, 62)], PENCIL, 1.1))
    b.append(p.stroke([(470, 206), (486, 206)], PENCIL, 1.1))
    b.append(p.at(494, 138, 'fifteen statutes', 12, PENCIL))
    b.append(p.at(320, 32, '1773', 12, PENCIL, 'middle'))
    b.append(p.at(320, 250, '1950', 12, PENCIL, 'middle'))
    return ('Margin sketch, four eras on one line',
            svg(W, 266, 'One vertical line from 1773 to 1950 with four marks on '
                'it, naming company rule, crown rule, the dyarchy years and '
                'the republic, and a bracket counting fifteen statutes along '
                'the line.',
                b),
            'The chapter on one line. Each era ends in a statute, so four words '
            'on the line recover the order of fifteen if the statutes have been '
            'learned as a chain and not as a list.')


# ------------------------------------------------------------------ round two
def ch01_bh_1793():
    p = Pen(seed=101)
    b = []
    b.append(p.box(60, 30, 200, 50, 'Directors'))
    b.append(p.box(380, 30, 200, 50, 'Board'))
    b.append(p.at(500, 104, '1784', 12, PENCIL))
    b.append(p.box(200, 150, 200, 50, 'Governor-General', 12))
    b.append(p.arrow([(160, 80), (270, 150)]))
    b.append(p.arrow([(480, 80), (370, 150)]))
    b.append(p.arrow([(404, 175), (456, 175)], RED, 1.5))
    b.append(p.at(466, 180, 'veto', 13, RED))
    b.append(p.at(300, 228, '1793', 12, PENCIL, 'middle'))
    return ('Margin sketch, 1793: two masters and one servant with a veto',
            svg(W, 250, 'The Court of Directors and the Board of Control above, '
                'both pointing down at one Governor-General, with the veto drawn '
                'beside him in red because 1793 made it permanent.',
                b),
            'Dual control made permanent, and the emergency power of 1786 written '
            'into the office. Two masters above and one servant below is the '
            'whole settlement of 1793, and the red word is the part that 1786 '
            'had lent to one man only.')


def ch01_bh_categories():
    p = Pen(seed=103)
    b = []
    b.append(p.arrow([(200, 44), (200, 230)], INK, 1.8))
    names = (('sovereignty', 54), ('trade', 84), ('administration', 114),
             ('legislature', 144), ('province', 174), ('courts', 204))
    for name, y in names:
        b.append(p.stroke([(170, y), (230, y)], INK, 1.4))
        b.append(p.at(246, y + 5, name, 13, INK))
    b.append(p.at(200, 34, '1773', 12, PENCIL, 'middle'))
    b.append(p.at(200, 258, '1858', 12, PENCIL, 'middle'))
    return ('Margin sketch, six categories on one line, 1773 to 1858',
            svg(W, 272, 'One vertical line from 1773 to 1858 with six marks on '
                'it, one for each category the chapter follows: sovereignty, '
                'trade, administration, the legislature, the province and the '
                'courts.',
                b),
            'The six categories in the order the chapter walks them, and the '
            'reason the summary table is read downwards and not across. Each '
            'mark is one category and one verdict, and the line is the span in '
            'which all six moved.')


def ch01_bh_1833():
    p = Pen(seed=107)
    b = []
    b.append(p.at(20, 22, '1833', 12, PENCIL))
    b.append(p.box(20, 34, 160, 46, 'Bombay'))
    b.append(p.box(240, 34, 160, 46, 'Madras'))
    b.append(p.box(460, 34, 160, 46, 'Bengal'))
    b.append(p.arrow([(110, 80), (270, 140)]))
    b.append(p.arrow([(320, 80), (320, 140)]))
    b.append(p.arrow([(530, 80), (370, 140)]))
    b.append(p.box(200, 140, 240, 50, 'one law-maker', 13))
    b.append(p.at(320, 216, 'Acts', 13, PENCIL, 'middle'))
    b.append(p.at(600, 216, '1860', 12, PENCIL, 'end'))
    return ('Margin sketch, 1833: three presidencies into one law-maker',
            svg(W, 232, 'Three boxes named Bombay, Madras and Bengal run down '
                'into a single box named one law-maker, and the output is Acts '
                'rather than Regulations.',
                b),
            'The furthest point of centralisation in the chapter, drawn: three '
            'presidencies legislating for themselves become one legislature for '
            'all British India, and its output changes from Regulations to Acts. '
            'The code itself arrives later, in the penal code of 1860, which is '
            'what the second date marks.')


def ch01_bh_1853():
    p = Pen(seed=109)
    b = []
    b.append(p.at(20, 22, '1853', 12, PENCIL))
    b.append(p.box(220, 26, 200, 46, 'council'))
    b.append(p.at(432, 54, '12', 13, PENCIL))
    b.append(p.arrow([(300, 72), (200, 132)]))
    b.append(p.arrow([(340, 72), (440, 132)]))
    b.append(p.box(70, 132, 200, 48, 'executive'))
    b.append(p.box(370, 132, 200, 48, 'legislature'))
    return ('Margin sketch, 1853: one room becomes two functions',
            svg(W, 210, 'One box named council splits downward into two boxes, '
                'executive and legislature, with the added members counted at '
                'twelve beside the first box.',
                b),
            'The invention of the Indian legislature in one drawing. Before '
            '1853 a single council governed and legislated; after it there were '
            'two bodies meeting separately, and only one of them existed to '
            'legislate.')


def ch01_bh_1858():
    p = Pen(seed=113)
    b = []
    b.append(p.box(20, 70, 140, 56, 'Revolt', 13))
    b.append(p.box(180, 70, 130, 56, 'Act', 13))
    b.append(p.box(330, 70, 150, 56, 'Crown', 13))
    b.append(p.box(500, 70, 120, 56, 'Viceroy', 13))
    b.append(p.arrow([(160, 98), (178, 98)]))
    b.append(p.arrow([(310, 98), (328, 98)]))
    b.append(p.arrow([(480, 98), (498, 98)]))
    b.append(p.at(90, 160, '1857', 12, PENCIL, 'middle'))
    b.append(p.at(245, 160, '1858', 12, PENCIL, 'middle'))
    return ('Margin sketch, 1858: the rising, the Act, and the Crown',
            svg(W, 190, 'Four boxes in a line, the revolt leading to the Act, '
                'the Act to the Crown and the Crown to a Viceroy, with the two '
                'dates written under the first two boxes.',
                b),
            'The chain the paper asks for: a mutiny, a statute, a transfer of '
            'sovereignty and an office. Nothing in the sequence was planned, '
            'and the Act answers the rising rather than the argument about the '
            'Company.')


def ch01_bh_1909():
    p = Pen(seed=127)
    b = []
    b.append(p.box(60, 50, 500, 66, '', 13))
    b.append(p.stroke([(293, 50), (293, 116)], INK, 1.6))
    b.append(p.at(176, 88, '28', 15, INK, 'middle'))
    b.append(p.at(426, 88, '32', 15, INK, 'middle'))
    b.append(p.at(176, 140, 'officials', 12, PENCIL, 'middle'))
    b.append(p.at(426, 140, 'non-officials', 12, PENCIL, 'middle'))
    for i in range(5):
        b.append(p.box(300 + i * 26, 166, 18, 18, '', 11, RED))
    b.append(p.arrow([(358, 162), (358, 122)], RED, 1.4))
    b.append(p.at(300, 204, 'Muslim seats', 12, RED))
    return ('Margin sketch, 1909: the sixty seats and the five',
            svg(W, 220, 'A bar of sixty seats divided into twenty eight '
                'officials and thirty two non-officials, with five small red '
                'squares below the second half for the Muslim seats.',
                b),
            'The arithmetic that carries the marks: an official block large '
            'enough to keep control, a non-official block large enough to be '
            'called a majority, and five seats elected on a franchise of one '
            'community.')



# ------------------------------------------------------- 1765, the four streams
def ch01_bh_1765():
    p = Pen(seed=107)
    b = []
    names = ('land', 'customs', 'salt', 'presents')
    for i, name in enumerate(names):
        y = 30 + i * 42
        b.append(p.box(30, y, 130, 34, name, 13))
        b.append(p.arrow([(160, y + 17), (248, 100)], INK, 1.2))
    b.append(p.box(250, 78, 160, 44, 'revenue', 13))
    b.append(p.arrow([(410, 100), (498, 100)], INK, 1.4))
    b.append(p.box(500, 82, 110, 36, 'London', 13))
    b.append(p.at(330, 150, '1765', 12, PENCIL, 'middle'))
    b.append(p.at(330, 176, 'famine 1770', 12, PENCIL, 'middle'))
    return ('Margin sketch, 1765: four streams and one pipe',
            svg(W, 200, 'Four sources of revenue, land, customs, salt and presents, '
                'running into one box marked revenue, which sends a single arrow '
                'to London.', b),
            'Four streams enter one pipe, and the pipe leaves the province. The '
            'drawing is the answer to why the Company wanted the diwani and not '
            'the government that came with it.')


# --------------------------------------------------- 1773, the chain and its fork
def ch01_bh_1773():
    p = Pen(seed=109)
    b = []
    b.append(p.box(30, 60, 140, 44, 'bills', 13))
    b.append(p.arrow([(170, 82), (238, 82)], INK, 1.4))
    b.append(p.box(240, 60, 150, 44, 'Parliament', 13))
    b.append(p.arrow([(390, 82), (438, 82)], INK, 1.4))
    b.append(p.box(440, 60, 150, 44, 'Act 1773', 13))
    b.append(p.stroke([(515, 104), (515, 126)], INK, 1.3))
    b.append(p.stroke([(340, 126), (545, 126)], INK, 1.3))
    b.append(p.arrow([(340, 126), (340, 152)], INK, 1.3))
    b.append(p.arrow([(545, 126), (545, 152)], INK, 1.3))
    b.append(p.box(250, 152, 180, 40, 'council of four', 12))
    b.append(p.box(470, 152, 140, 40, 'court 1774', 12))
    return ('Margin sketch, 1773: the chain and the fork',
            svg(W, 212, 'The Company bills run to Parliament, Parliament passes '
                'the Act of 1773, and the Act forks into a council of four and '
                'a court at Calcutta in 1774.', b),
            'The Act is one chain and one fork. The chain is the Company asking '
            'Parliament for money; the fork is what the money bought, a council '
            'that could outvote the Governor-General and a court whose '
            'jurisdiction nobody had settled.')


# ------------------------------------------------------ 1932, the seat without the wall
def ch01_bh_pact():
    p = Pen(seed=113)
    b = []
    b.append(p.box(30, 70, 180, 50, 'separate electorate', 12))
    b.append(p.arrow([(210, 95), (288, 95)], INK, 1.4))
    b.append(p.box(290, 70, 120, 50, 'fast', 13))
    b.append(p.arrow([(410, 95), (478, 95)], INK, 1.4))
    b.append(p.box(480, 70, 140, 50, 'reserved seats', 12))
    b.append(p.at(120, 146, '71', 13, PENCIL, 'middle'))
    b.append(p.at(550, 146, '148', 13, PENCIL, 'middle'))
    return ('Margin sketch, 1932: the seat kept, the wall removed',
            svg(W, 190, 'A separate electorate of seventy one seats, then the '
                'fast, then reserved seats of one hundred and forty eight '
                'inside a joint electorate, with the separate line struck out '
                'underneath.', b),
            'The Award gave seventy one seats behind a wall; the Pact gave one '
            'hundred and forty eight seats in the open electorate. The seats '
            'went up and the wall came down, which is why both men could call '
            'it a victory.')


# ------------------------------------------------------------- 1948 and 1956, one state
def ch01_bh_mp():
    p = Pen(seed=127)
    b = []
    b.append(p.box(30, 34, 140, 40, 'Gwalior', 13))
    b.append(p.box(30, 104, 140, 40, 'Indore', 13))
    b.append(p.arrow([(170, 54), (248, 88)], INK, 1.2))
    b.append(p.arrow([(170, 124), (248, 106)], INK, 1.2))
    b.append(p.box(250, 74, 150, 44, 'Madhya Bharat', 12))
    b.append(p.arrow([(400, 96), (468, 96)], INK, 1.4))
    b.append(p.box(470, 74, 140, 44, 'one state', 12))
    b.append(p.box(30, 176, 140, 40, 'Rewa', 13))
    b.append(p.stroke([(170, 196), (420, 196)], INK, 1.2))
    b.append(p.arrow([(420, 196), (505, 120)], INK, 1.2))
    b.append(p.at(325, 140, '1948', 12, PENCIL, 'middle'))
    b.append(p.at(540, 140, '1956', 12, PENCIL, 'middle'))
    return ('Margin sketch, 1948 and 1956: two roads into one state',
            svg(W, 226, 'Gwalior and Indore run into Madhya Bharat in 1948, '
                'Rewa, in Vindhya Pradesh, joins from below, and both reach one '
                'state in 1956.', b),
            'The state is assembled twice: the princely units combine in 1948 '
            'and the whole is reorganised in 1956. Rewa sits in Vindhya '
            'Pradesh, which is the unit the drawing leaves to the card. Two '
            'roads, two dates, one box.')



# ------------------------------------------------- 1805, the temple gate and the tax
def ch01_bh_gate():
    p = Pen(seed=131)
    b = []
    b.append(p.stroke([(60, 60), (60, 150)], INK, 1.6))
    b.append(p.stroke([(150, 60), (150, 150)], INK, 1.6))
    b.append(p.stroke([(50, 60), (160, 60)], INK, 1.6))
    b.append(p.at(105, 40, 'temple gate', 13, INK, 'middle'))
    b.append(p.box(190, 84, 120, 44, 'tax', 13))
    b.append(p.arrow([(160, 106), (188, 106)], INK, 1.4))
    b.append(p.arrow([(310, 106), (400, 106)], INK, 1.4))
    b.append(p.cross(388, 94, RED, 18))
    b.append(p.at(230, 160, '1805', 12, PENCIL, 'middle'))
    b.append(p.at(430, 150, '1840', 12, PENCIL, 'middle'))
    return ('Margin sketch, 1805 and 1840: the gate, the tax, the cross',
            svg(W, 200, 'A temple gate with a box marked tax beside it, an arrow '
                'through the box to a red cross, dated 1805 and 1840.', b),
            'The tax goes up at the gate in 1805 and is struck out in 1840. The '
            'two dates are the whole history of a revenue line that a statute '
            'created and another statute ended.')


# ----------------------------------------------------- three risings, one statute
def ch01_bh_risings():
    p = Pen(seed=137)
    b = []
    for i in range(3):
        y = 34 + i * 48
        b.append(p.box(60, y, 110, 32, '', 12))
        b.append(p.cross(104, y + 8, INK, 12))
    b.append(p.at(115, 186, 'three risings', 13, PENCIL, 'middle'))
    b.append(p.stroke([(170, 50), (200, 50)], INK, 1.2))
    b.append(p.stroke([(170, 146), (200, 146)], INK, 1.2))
    b.append(p.stroke([(200, 50), (200, 146)], INK, 1.2))
    b.append(p.arrow([(200, 98), (300, 98)], INK, 1.5))
    b.append(p.box(302, 74, 150, 48, 'one law', 13))
    b.append(p.at(250, 200, '1855', 12, PENCIL, 'middle'))
    b.append(p.at(377, 152, '1874', 12, PENCIL, 'middle'))
    return ('Margin sketch, three risings: one track into one law',
            svg(W, 230, 'Three boxes marked with crosses on a bracket, feeding '
                'through one arrow into a box marked one law, dated 1855 and '
                '1874.', b),
            'Three risings in the hills, and one statute at the end of them. The '
            'bracket is the point: separate risings, joined by a single '
            'administrative answer.')


# ------------------------------------------------------------ Lahore, 30 October 1928
def ch01_bh_lahore():
    p = Pen(seed=139)
    b = []
    b.append(p.box(20, 76, 150, 44, 'commission', 12))
    b.append(p.arrow([(170, 98), (238, 98)], INK, 1.4))
    b.append(p.box(240, 76, 150, 44, 'black flags', 12))
    b.append(p.arrow([(390, 98), (458, 98)], INK, 1.4))
    b.append(p.box(460, 76, 160, 44, 'Round Tables', 12))
    b.append(p.at(100, 148, '1928', 12, PENCIL, 'middle'))
    b.append(p.at(540, 148, '1930', 12, PENCIL, 'middle'))
    return ('Margin sketch, 1928 and 1930: commission to flags to conference',
            svg(W, 170, 'A box marked commission, an arrow to black flags, and a '
                'second arrow to Round Tables, dated 1928 and 1930.', b),
            'An all white commission, a procession in black flags, and a '
            'conference in London. The drawing is the route the question '
            'follows, from a refusal in the street to a table in Westminster.')


# ---------------------------------------------------------- eight firsts, two dates
def ch01_bh_firsts():
    p = Pen(seed=149)
    b = []
    b.append(p.stroke([(230, 30), (230, 196)], INK, 1.6))
    for i in range(8):
        y = 34 + i * 23
        b.append(p.stroke([(212, y), (248, y)], INK, 1.3))
    b.append(p.arrow([(248, 30), (330, 30)], INK, 1.2))
    b.append(p.arrow([(248, 196), (330, 196)], INK, 1.2))
    b.append(p.at(340, 34, 'first control', 13, INK))
    b.append(p.at(340, 200, 'first promise', 13, INK))
    b.append(p.at(230, 20, '1773', 12, PENCIL, 'middle'))
    b.append(p.at(230, 220, '1917', 12, PENCIL, 'middle'))
    return ('Margin sketch, eight firsts: one line, two ends',
            svg(W, 240, 'A vertical line with eight ticks, the first arrowed to '
                'first control at 1773 and the last to first promise at 1917.',
                b),
            'Eight firsts down one line, and only the two ends carry a date. '
            'The eight in between are the ones the examiner names without a '
            'date, and the line is what keeps them in order.')


# ------------------------------------------------------- 1861, strategies, ledger
def ch01_bh_1861():
    p = Pen(seed=157)
    b = []
    b.append(p.at(220, 30, 'council', 13, PENCIL, 'middle'))
    b.append(p.box(30, 40, 380, 90, ''))
    for i in range(5):
        b.append(p.box(46 + i * 72, 70, 52, 34, '', 12))
    b.append(p.box(470, 62, 60, 46, '', 12, RED))
    b.append(p.arrow([(440, 84), (462, 84)], RED, 1.4))
    b.append(p.at(500, 132, 'seat', 13, RED, 'middle'))
    b.append(p.at(30, 160, '1861', 12, PENCIL))
    b.append(p.at(470, 48, '1862', 12, PENCIL))
    return ('Margin sketch, 1861: one room, and a seat added',
            svg(W, 176, 'A council chamber drawn as five empty seats inside one '
                'box, and a sixth seat in red outside it, arrowed in, labelled '
                '1862 against a chamber of 1861.',
                b),
            'The Act of 1861 built the room and nominated its members; the '
            'Indian came in the next year, by nomination, and not as a right.')


def ch01_bh_strategies():
    p = Pen(seed=163)
    b = []
    for i, lab in enumerate(['petition', 'deputation', 'boycott',
                             'non-cooperation', 'refusal', 'drafting']):
        y = 26 + i * 26
        b.append(p.at(10, y + 4, lab, 13, INK))
        b.append(p.arrow([(128, y), (250, 100)], PENCIL, 1.1))
    b.append(p.box(250, 68, 96, 62, 'statute', 13, SLATE))
    b.append(p.at(250, 160, '1909', 12, PENCIL, 'middle'))
    return ('Margin sketch, six strategies: six roads into one door',
            svg(W, 176, 'Six labelled arrows, petition, deputation, boycott, '
                'non-cooperation, refusal and drafting, running into a single '
                'box marked statute, with the date 1909 under it.',
                b),
            'Every statute in this part was produced by more than one method, '
            'and the 1909 Act by two at once: the Swadeshi boycott and the '
            'Simla deputation.')


def ch01_bh_ledger():
    p = Pen(seed=167)
    b = []
    b.append(p.at(120, 26, 'asked', 13, INK, 'middle'))
    b.append(p.at(400, 26, 'back', 13, INK, 'middle'))
    for i in range(4):
        y = 60 + i * 34
        b.append(p.stroke([(60, y), (190, y)], PENCIL, 1.2))
        b.append(p.stroke([(340, y), (470, y)], SLATE, 1.2))
        b.append(p.arrow([(200, y), (330, y)], INK, 1.1))
    b.append(p.at(60, 216, '1885', 12, PENCIL))
    b.append(p.at(470, 216, '1947', 12, PENCIL, 'end'))
    return ('Margin sketch, the demand ledger: what was asked and what came back',
            svg(W, 232, 'Two columns of four lines, the left marked asked and '
                'the right marked back, with an arrow from each asked line to '
                'the answer beside it, dated 1885 at the left and 1947 at the '
                'right.',
                b),
            'Read every demand across the page and not down it: the answer is '
            'rarely the thing asked for, and the ledger is how the difference '
            'is shown to an examiner in one look.')


# ------------------------------------------------------------- the pyramid of courts
def ch01_bh_pyramid():
    p = Pen(seed=173)
    b = []
    b.append(p.box(84, 30, 120, 30, '', 12))
    b.append(p.box(44, 76, 200, 30, '', 12))
    b.append(p.box(16, 122, 256, 30, '', 12))
    b.append(p.arrow([(392, 148), (392, 40)], PENCIL, 1.5))
    b.append(p.at(402, 98, 'appeal', 13, INK))
    b.append(p.at(220, 50, 'one court', 13, INK))
    b.append(p.at(260, 96, 'High Courts', 13, INK))
    b.append(p.at(288, 142, 'trial courts', 13, INK))
    b.append(p.at(16, 176, '1774', 12, PENCIL))
    b.append(p.at(272, 176, '1937', 12, PENCIL))
    return ('Margin sketch, the pyramid of courts: three lines, widest at the bottom',
            svg(W, 192, 'Three stacked rectangles, narrowest on top, labelled '
                'one court, High Courts and trial courts, with one arrow rising '
                'past them marked appeal, and 1774 and 1937 beside the base.',
                b),
            'Jurisdiction is a shape before it is a section: one court at the '
            'top, the High Courts beneath it, and the trial courts at the base, '
            'and 1774 and 1937 are the two dates that make the shape.')


SKETCHES = {
    'ch01-bh-1919': ch01_bh_1919,
    'ch01-bh-1935': ch01_bh_1935,
    'ch01-bh-1947': ch01_bh_1947,
    'ch01-bh-graft': ch01_bh_graft,
    'ch01-bh-ladder': ch01_bh_ladder,
    'ch01-bh-356': ch01_bh_emergency,
    'ch01-bh-spine': ch01_bh_spine,
    'ch01-bh-1793': ch01_bh_1793,
    'ch01-bh-categories': ch01_bh_categories,
    'ch01-bh-1833': ch01_bh_1833,
    'ch01-bh-1853': ch01_bh_1853,
    'ch01-bh-1858': ch01_bh_1858,
    'ch01-bh-1909': ch01_bh_1909,
    'ch01-bh-1765': ch01_bh_1765,
    'ch01-bh-1773': ch01_bh_1773,
    'ch01-bh-pact': ch01_bh_pact,
    'ch01-bh-mp': ch01_bh_mp,
    'ch01-bh-gate': ch01_bh_gate,
    'ch01-bh-risings': ch01_bh_risings,
    'ch01-bh-lahore': ch01_bh_lahore,
    'ch01-bh-firsts': ch01_bh_firsts,
    'ch01-bh-1861': ch01_bh_1861,
    'ch01-bh-strategies': ch01_bh_strategies,
    'ch01-bh-ledger': ch01_bh_ledger,
    'ch01-bh-pyramid': ch01_bh_pyramid,
}


if __name__ == '__main__':
    import os
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/bh'
    os.makedirs(out, exist_ok=True)
    for name, fn in SKETCHES.items():
        title, svg_text, caption = fn()
        open(os.path.join(out, name + '.svg'), 'w', encoding='utf-8').write(svg_text)
        print(name, len(svg_text), 'bytes')
