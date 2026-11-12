#!/usr/bin/env python3
"""Spread 4 of 29: the Amending Act of 1781, the Act of Settlement.

Carriers by the shape of the fact: a compact table for the inquiry and the war, an arrow
chart for the road from the gallows at Calcutta to the statute, eleven lines across the
six pillars, three cards of six fields for what each party kept, and one numbered text
block beside the answer box. The fact list is polity/work/01/42-facts-p2-s4.csv.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pagekit import Page, colx, reembed  # noqa: E402

TITLE = 'The Amending Act of 1781'
SUBTITLE = 'The Act of Settlement: the Court kept the town, not the treasury'
TAG = 'ACT 2 OF 15 · COMPANY RULE'

INQUIRY_COLS = ['The step', 'Year', 'What it found or did']
INQUIRY_W = [250, 120, 778]
INQUIRY = [
    ('Touchet Committee', '1780', 'a Commons select committee on the administration of justice in Bengal'),
    ('The finding', '1780', 'two authorities, each claiming supremacy, over one province'),
    ('The war', '1779', 'the Court refused to register the regulations of the Council'),
    ('The troops', '1779', 'the Council answered the writs with troops, and both governed Bengal'),
    ('The drawbacks', '1773', 'a powerless Governor-General, vague subordination and a court at war'),
    ('The conclusion', '1781', 'one of them had to yield, and in 1781 the Court did'),
]

ROAD = [
    ('Maharaja Nandakumar hanged', 1773, 1775, "murder by law, the Governor-General's friends said", 2),
    ('Cossijurah writs', 1773, 1779, 'writs against collectors at Cossijurah and Patna', 6),
    ('Petitions to the Commons', 1773, 1781, 'three petitions on 1 February 1781', 8),
    ('Pitt replaces it', 1781, 1784, "Pitt's India Act takes the ground", 3),
    ('Warren Hastings impeached', 1788, 1795, 'acquitted on every charge', 7),
]

PILLAR_COLS = ['Pillar', 'In 1773', 'What the Act of 1781 did']
PILLAR_W = [200, 260, 688]
PILLARS = [
    ('1 · Trade', 'exclusive charter trade', 'Not touched'),
    ('2 · Control in London', 'Directors must report', 'Not touched'),
    ('3 · Administration', 'Governor-General in Council', 'Superior to the Supreme Court for official acts'),
    ('3 · Exemption', 'servants suable for revenue', 'The Governor-General, the Council and official servants exempt'),
    ('4 · Legislature', 'majority law-making', 'May frame regulations for the provincial courts and councils'),
    ('4 · Seed', 'none', 'That regulation power is the seed of the Act of 1833'),
    ('4 · Appeals', 'to the Supreme Court', 'Appeals from the provincial courts go to the Council'),
    ('5 · Provincial', 'presidency regulations', 'Provincial courts and councils continue under central regulations'),
    ('6 · Revenue', 'Court claims revenue cases', "Revenue matters are outside the Court's jurisdiction"),
    ('6 · Collection', 'writs against collectors', 'So are matters arising in the collection of revenue'),
    ('6 · Calcutta', 'Court over the town', 'The Court keeps jurisdiction over the inhabitants of Calcutta'),
    ('6 · Personal law', 'English law applied', 'Hindu law for a Hindu, Mohammedan law for a Muslim'),
]

KEEPS = [
    ('The Court keeps', 'Calcutta', [
        ('WHAT', "From 1774 the King's court keeps Calcutta"),
        ('TRIES', 'Private persons, and suits between them'),
        ('LAW', "The personal law of the defendant, not the ruler's"),
        ('LOSES', 'Revenue, and matters arising in the collection of it'),
        ('WRITS', 'Its writs against the Governor-General and Council are gone'),
        ('AFTER', 'A court of the town, not a court of the state'),
    ]),
    ('The executive keeps', 'the revenue', [
        ('KEEPS', 'The revenue, and it cannot be sued for it'),
        ('ACTS', 'Official acts of the Governor-General and Council are exempt'),
        ('APPEALS', 'Appeals from the provincial courts come to the Council'),
        ('MAKES', 'It may make regulations for the provincial courts and councils'),
        ('PRICE', 'None: the Act moves the jurisdiction, not the seats'),
        ('COST', 'The subject may not call it to account in a revenue matter'),
    ]),
    ('The subject keeps', 'his own law', [
        ('KEEPS', 'The personal law of his own community, in statute'),
        ('HINDU', 'Hindu law for a Hindu defendant in Calcutta'),
        ('APPLIES', 'The Court must apply that law in every suit between inhabitants'),
        ('MEANING', 'The law of the ruler is not the law of the person'),
        ('LATER', 'Its descendant, the Act of 1935, is in force from 1937'),
        ('TODAY', 'Article 44 and its merely directory uniform civil code'),
    ]),
]

REASONS = [
    'Two supremacies stood over one province, one from a charter and one from a statute.',
    'One of them had to yield, and in 1781 the Court yielded.',
    'The settlement was in favour of administration, and it has not been undone.',
    'From 1781 the state may not be called to account in a revenue matter.',
    'Article 300, and the law of government liability, are its echo.',
    'The exemption of the state from its own courts survives to 1950.',
]

BOX = [('opening', '25', '1'), ('instrument', '70', '3'), ('diagram', '45 s', '2'),
       ('argument', '80', '3'), ('close', '25', '1')]


def main():
    p = Page(TITLE, SUBTITLE, TAG)
    x, w = colx(0, 12)

    p.band(x, 112, w, 'The inquiry and the war', 'a scandal with a committee attached to it')
    p.table(x, 146, w, INQUIRY_COLS, INQUIRY, INQUIRY_W, lead=30)

    p.band(x, 372, w, 'From the gallows to the statute', 'bar length carries the years')
    p.arrows(x, 408, w, ROAD, unit='years', step=34)

    p.band(x, 632, w, 'The six pillars after 1781', 'two rows untouched, four rewritten')
    p.table(x, 666, w, PILLAR_COLS, PILLARS, PILLAR_W, lead=27)

    p.band(x, 1009, w, 'The settlement, party by party', 'the Court keeps the town, the executive the treasury')
    y = p.cards(x, 1043, w, KEEPS, per_row=3, gap=14)

    p.band(x, y + 18, w, 'Why the Act of 1781 still matters', 'its echo is in the Constitution of 1950')
    yt = y + 52
    bottom = p.textblock(x, yt, 720, 'The settlement in six sentences', REASONS, size=10.6, lead=19)
    p.answerbox(756, yt, w - 720, bottom - yt, BOX, '200', '10')

    p.footer('Page 4 of 29 · the Amending Act of 1781 · every number from the station as '
             'it stood at commit 77f700e')
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       '..', 'polity', 'pages', 'page-1781.svg')
    p.save(out)
    if '--embed' in sys.argv:
        chapter = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               '..', 'polity', 'book', 'src', '01b-company-rule.html')
        n = reembed(chapter, 'p2-s4', 'p2-s5', out)
        print(f'inlined into p2-s4, {n} page figures in the chapter')
    return out


if __name__ == '__main__':
    main()
