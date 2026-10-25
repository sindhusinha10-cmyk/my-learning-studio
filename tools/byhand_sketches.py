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


SKETCHES = {
    'ch01-bh-1919': ch01_bh_1919,
    'ch01-bh-1935': ch01_bh_1935,
    'ch01-bh-1947': ch01_bh_1947,
    'ch01-bh-graft': ch01_bh_graft,
    'ch01-bh-ladder': ch01_bh_ladder,
    'ch01-bh-356': ch01_bh_emergency,
    'ch01-bh-spine': ch01_bh_spine,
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
