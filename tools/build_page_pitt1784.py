#!/usr/bin/env python3
"""Spread 5 of 29: Pitt's India Act, 1784.

Carriers by the shape of the fact: an arrow chart for the road from Fox's bill to the
Charter Act, a table of thirteen lines across the six pillars, three cards of six fields
for the parties the Act separated, a second table for what it left running, and one
numbered text block beside the answer box. The fact list is 42-facts-p2-s5.csv.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pagekit import Page, colx, reembed  # noqa: E402

TITLE = "Pitt's India Act of 1784"
SUBTITLE = 'Commerce to the Directors, politics to a Board chosen by the Crown'
TAG = 'ACT 3 OF 15 · COMPANY RULE'

ROAD = [
    ('Fox and North fall', 1782, 1783, "Fox's India Bill is defeated in the Lords on 17 December 1783", 1),
    ('Pitt the Younger takes office', 1783, 1784, 'the King dismisses the ministry, Pitt is Prime Minister', 1),
    ('The Act of 1784', 1784, 1786, 'Cornwallis is armed by the Act of 1786', 2),
    ('Override made general', 1786, 1793, 'Charter Act extends it to every Governor-General', 7),
]

PILLAR_COLS = ['Pillar', 'In 1781', 'What the Act of 1784 did']
PILLAR_W = [200, 260, 688]
PILLARS = [
    ('1 · Trade', 'exclusive charter trade, since 1600', 'Untouched, and deliberately so'),
    ('2 · Control', '24 Directors, reporting only', 'A Board of Control of six commissioners is created'),
    ('2 · Board', 'none', 'Six: the Secretary of State, the Chancellor, four Privy Councillors'),
    ('2 · Reach', 'war and diplomacy only', 'All Indian affairs, civil, military and revenue'),
    ('2 · Mail', 'Directors write to India', 'The Indian correspondence passes through the Board'),
    ('2 · Proprietors', 'could override the Directors', 'The Court of Proprietors loses its veto'),
    ('3 · Council', 'Governor-General and four', 'The Executive Council is cut to three, and he breaks ties'),
    ('3 · Army', 'commander outside the Council', 'Appointed by the Crown, in the Council, second in command'),
    ('3 · Name', 'the Company territories', 'Called British possessions in India, in statute'),
    ('4 · Legislature', 'Governor-General in Council', 'No new machinery, law stays an executive by-product'),
    ('5 · Provincial', 'presidency regulations', 'Untouched, no provincial legislature anywhere'),
    ('5 · Revenue', 'executive exempt in revenue', "The Board's reach now includes revenue, war and diplomacy"),
    ('6 · Carried', 'monopoly, salt, private trade', 'Carried forward, unchanged'),
]

PARTIES = [
    ('The Board', 'six commissioners', [
        ('WHAT', 'Six commissioners: the Secretary of State and the Chancellor of the Exchequer'),
        ('FOUR', 'Four Privy Councillors, appointed by the Crown'),
        ('REACH', 'Every Indian affair, civil, military and revenue'),
        ('POWER', 'It directs, and the Directors must obey its orders'),
        ('LIMIT', 'It cannot appoint a single servant'),
        ('WHY', 'Control without a visible author of policy'),
    ]),
    ('The Directors', 'trade and patronage', [
        ('KEEPS', 'The trade, the patronage and every appointment in India'),
        ('VETO', 'The Court of Proprietors can no longer override them'),
        ('APPOINT', 'Every appointment in India belongs to the Directors'),
        ('OVERRULED', 'They can be overruled on any question by the Board'),
        ('DESPATCH', 'A direction arrives with two signatures and no answerable author'),
        ('BLAME', 'They execute what the Board orders, and carry the blame'),
    ]),
    ('The Governor-General', 'one ally enough', [
        ('COUNCIL', 'The Executive Council is cut from four members to three'),
        ('ALLY', 'One ally now produces a tie, and the casting vote carries it'),
        ('ARMY', 'The Commander-in-Chief is a Crown appointment inside the cabinet'),
        ('SEAT', 'The Commander-in-Chief is second in command, inside the room'),
        ('NAME', 'The Act calls the territories British possessions in India'),
        ('OPEN', 'The Board has no say in who governs'),
    ]),
]

AFTER_COLS = ['What 1784 left running', 'How long it ran']
AFTER_W = [270, 878]
AFTER = [
    ('Political control', 'Permanent, and it becomes the India Office in 1858'),
    ('Patronage', 'Inside the state, by nomination until the Charter Act of 1853'),
    ('Sovereignty', "Named, so the Company's extinction is a matter of time"),
]

REASONS = [
    'Two offices in one body: since 1765 a commercial corporation and a territorial sovereign.',
    'The revenue decision is a decision of state, because a tax is the first mark of sovereignty.',
    'The trading decision is a decision of profit, made by the body that also sets the tax.',
    'The remedy is separation: government in London, commerce in the Company.',
    'The defects of 1773 were administrative and the court was settled in 1781, so 1784 took the older question.',
    'The phrase to keep is blurred accountability under divided authority.',
]

BOX = [('opening', '30', '2'), ('instrument', '85', '4'), ('diagram', '45 s', '2'),
       ('argument', '105', '4'), ('close', '30', '3')]


def main():
    p = Page(TITLE, SUBTITLE, TAG)
    x, w = colx(0, 12)

    p.band(x, 112, w, "The road from Fox's bill", 'bar length carries the years')
    p.arrows(x, 148, w, ROAD, unit='years', step=38)

    p.band(x, 330, w, 'The six pillars after 1784', 'one pillar untouched, five rewritten')
    p.table(x, 364, w, PILLAR_COLS, PILLARS, PILLAR_W, lead=26)

    p.band(x, 762, w, 'The parties the Act separated', 'policy in one place, patronage in another')
    y = p.cards(x, 796, w, PARTIES, per_row=3, gap=14)

    p.band(x, y + 18, w, 'What 1784 left running', 'it outlived the Company it was made for')
    y = p.table(x, y + 52, w, AFTER_COLS, AFTER, AFTER_W, lead=30)

    p.band(x, y + 22, w, 'The arithmetic of the Act', 'one place of work, one answer')
    yt = y + 56
    bottom = p.textblock(x, yt, 720, 'Why four became three', REASONS, size=10.6, lead=19)
    p.answerbox(756, yt, w - 720, bottom - yt, BOX, '250', '15')

    p.footer("Page 5 of 29 · Pitt's India Act, 1784 · every number from the station as "
             'it stood at commit 77f700e')
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       '..', 'polity', 'pages', 'page-1784.svg')
    p.save(out)
    if '--embed' in sys.argv:
        chapter = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               '..', 'polity', 'book', 'src', '01b-company-rule.html')
        n = reembed(chapter, 'p2-s5', 'p2-s6', out)
        print(f'inlined into p2-s5, {n} page figures in the chapter')
    return out


if __name__ == '__main__':
    main()
