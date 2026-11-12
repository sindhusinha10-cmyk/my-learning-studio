#!/usr/bin/env python3
"""Spread 6 of 29: the Charter Act of 1793.

Carriers by the shape of the fact: the charter clock in arrows, twelve lines across the
six pillars, three cards of five fields for who was paid, and one numbered text block for
the revenue court beside the answer box. The fact list is 42-facts-p2-s6.csv.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pagekit import Page, colx, reembed  # noqa: E402

TITLE = 'The Charter Act of 1793'
SUBTITLE = 'Twenty more years of trade, paid for with a permanent veto'
TAG = 'ACT 4 OF 15 · COMPANY RULE'

CLOCK = [
    ('The charter of 1793', 1773, 1793, 'the first renewal after a Board of Control', 20),
    ('The charter of 1813', 1793, 1813, 'the monopoly sold for a clause', 20),
    ('The charter of 1833', 1813, 1833, 'one government and one law-maker', 20),
    ('The charter of 1853', 1833, 1853, 'the last renewal before the Company goes', 20),
]

PILLAR_COLS = ['Pillar', 'In 1784', 'What the Act of 1793 did']
PILLAR_W = [210, 250, 688]
PILLARS = [
    ('1 · Monopoly', 'exclusive charter trade since 1600', 'Renewed for a further twenty years, the central fact of the Act'),
    ('1 · Title', 'territory held by the Company', 'Acquired on behalf of the Crown, not in their own right'),
    ('2 · Board', 'six commissioners', 'A President and two junior members, who need not be Privy Councillors'),
    ('2 · Cost', 'Board paid from London', 'Board and staff paid out of the Indian revenues, until 1919'),
    ('2 · Proprietors', 'could override the Directors', 'The veto of the Court of Proprietors is gone'),
    ('3 · Army', 'Commander-in-Chief in Council', 'He may attend, but not sit as of right'),
    ('3 · Appointments', 'chosen by the Directors', 'Governor-General, Governors and Commander need Crown approval'),
    ('4 · Veto', 'Cornwallis alone, special cases', 'Extended to every Governor-General and every Governor'),
    ('4 · Regulations', 'Governor-General in Council', "May be disallowed by the Directors, not repugnant to England's law"),
    ('5 · Provincial', 'presidency regulations', 'Provincial councils continue to legislate under supervision'),
    ('6 · Tribute', 'none', '500,000 pounds a year out of the Indian surplus, for the treasury'),
    ('6 · Courts', 'the Maal Adalat, a revenue court', 'Revenue separated from judicial, and the Maal Adalat disappears'),
    ('6 · Trade', 'private trade banned', 'Licensed country trade opens, the road to opium'),
]

PAID = [
    ('The shareholder', 'ten per cent', [
        ('DIVIDEND', 'Raised from five per cent to ten per cent'),
        ('OLD', 'Five per cent was the old figure'),
        ('PAID', 'Out of revenue raised in Bengal'),
        ('1813', 'By 1813 the Company could not pay it at all'),
        ('PRICE', 'Twenty more years of trade for a permanent veto'),
    ]),
    ('The Board', 'paid by India', [
        ('PAID', 'The Board and its staff are paid out of Indian revenues'),
        ('UNTIL', 'A charge that runs until 1919'),
        ('NAME', 'Indian nationalists later called it the Home Charges'),
        ('COST', 'The supervision of India was charged to India'),
        ('MEMBERS', "The Board's President and two members are paid by India"),
    ]),
    ('The licensed trader', 'country trade', [
        ('OPEN', 'The Company may license individuals and its own servants'),
        ('ROUTE', 'Malwa opium travels through Bombay under licence'),
        ('PATNA', "The Company's own Bengal opium is sold at Patna"),
        ('CHINA', 'That trade destroys the finances of China in 1839'),
        ('TODAY', 'Article 47 of the Constitution debates the same question'),
    ]),
]

REASONS = [
    'The Maal Adalat was the one court that could ask a collector to justify a demand.',
    'Its abolition left the demand an administrative act, reviewed only by his superiors.',
    'The hierarchy runs Amin, Tehsildar, Nayab Tehsildar, SDO, Collector, Divisional Commissioner.',
    'Five changes in row six are one act of accounting, and not a list.',
    'The Act creates no institution that belongs to Indians.',
    'An official who left India without permission was deemed to have resigned, after a voyage of six to nine months.',
    'The override is the first statutory override in Indian government, and the ancestor of Article 356 in form.',
]

DATES_COLS = ['The date', 'What it did']
DATES_W = [250, 898]
DATES = [
    ('17 December 1783', "Fox's India Bill passes the Commons, and is defeated in the Lords on 17 December, 95 to 76"),
    ('1786', 'Cornwallis accepts on two conditions, the override and the command'),
    ('1788 to 1795', 'the impeachment of Warren Hastings, and acquittal on every charge'),
    ('1799 to 1818', 'the wars after which the dividend could not be paid at all'),
    ('1858', 'the Crown takes the administration the Company had held'),
]

BOX = [('opening', '25', '1'), ('instrument', '70', '3'), ('diagram', '45 s', '2'),
       ('argument', '80', '3'), ('close', '25', '1')]


def main():
    p = Page(TITLE, SUBTITLE, TAG)
    x, w = colx(0, 12)

    p.band(x, 112, w, 'The charter clock', 'every renewal runs twenty years')
    p.arrows(x, 148, w, CLOCK, unit='years', step=34)

    p.band(x, 316, w, 'The dates that made 1793', 'a bill, a refusal and a trial')
    p.table(x, 350, w, DATES_COLS, DATES, DATES_W, lead=30)

    p.band(x, 556, w, 'The six pillars after 1793', 'the trade renewed, the veto made permanent')
    p.table(x, 590, w, PILLAR_COLS, PILLARS, PILLAR_W, lead=26)

    p.band(x, 990, w, 'Who was paid in 1793', 'the one party not at the table lives in India')
    y = p.cards(x, 1024, w, PAID, per_row=3, gap=14)

    p.band(x, y + 18, w, 'The revenue court and the collector', 'why an abolition is a constitutional fact')
    yt = y + 52
    bottom = p.textblock(x, yt, 720, 'Seven sentences on the Maal Adalat', REASONS, size=10.2, lead=17)
    p.answerbox(756, yt, w - 720, bottom - yt, BOX, '200', '10')

    p.footer('Page 6 of 29 · the Charter Act of 1793 · every number from the station as '
             'it stood at commit 77f700e')
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       '..', 'polity', 'pages', 'page-1793.svg')
    p.save(out)
    if '--embed' in sys.argv:
        chapter = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               '..', 'polity', 'book', 'src', '01b-company-rule.html')
        n = reembed(chapter, 'p2-s6', 'p2-s7', out)
        print(f'inlined into p2-s6, {n} page figures in the chapter')
    return out


if __name__ == '__main__':
    main()
