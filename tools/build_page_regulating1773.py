#!/usr/bin/env python3
"""Spread 3 of 29: the Regulating Act of 1773, as a mixed carrier page.

Carriers by the shape of the fact: a compact table for the route into the statute, an
arrow chart for the four waits the Act left open (length carries the years), a ten line
table of pillars for what changed and what stood still, six field cards for the three
defects, and one numbered text block for the reason the statute is remembered. The fact
list is polity/work/01/42-facts-p2-s3.csv.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pagekit import Page, colx, reembed  # noqa: E402

TITLE = 'The Regulating Act of 1773'
SUBTITLE = 'First statute for India: a centre created with four votes against it'
TAG = 'ACT 1 OF 15 · COMPANY RULE'

ROUTE_COLS = ['The step', 'Year', 'What came of it']
ROUTE_W = [230, 90, 818]
ROUTE = [
    ('Burgoyne committee', '1772', '1772, a Commons select committee under General John Burgoyne'),
    ('The reports', '1772', "the reports turned the servants' private fortunes into a public record"),
    ('The request', '1772', 'the Company could not meet its bills and asked for a loan'),
    ('The money', '1772', 'the ministry granted 1.4 million pounds, with conditions attached'),
    ('The bill', '1773', 'the bill went through the Commons on 18 May 1773'),
    ('The minister', '1773', 'Lord North, Prime Minister and Chancellor of the Exchequer, directed it'),
    ('The sequel', '1781', 'replaced by the Amending Act, after the Nandakumar affair'),
]

WAITS = [
    ('The famine to the Act', 1770, 1773, 'starving Bengal pays for a statute', 3),
    ('Hastings by casting vote', 1773, 1775, 'deadlocked council, vote and letter', 2),
    ('No veto for the Governor-General', 1773, 1786, 'armed by the Act of 1786', 13),
    ('Subordination undefined', 1773, 1784, 'undefined until Pitt, 1784', 11),
    ('Two supremacies together', 1773, 1781, 'contested by two courts at once', 8),
]

PILLAR_COLS = ['Pillar', 'In 1772', 'What the Act did']
PILLAR_W = [190, 296, 662]
PILLARS = [
    ("1 · Trade", 'exclusive charter trade', 'Monopoly untouched, and the Commons said so repeatedly'),
    ("2 · Directors", '24, answerable to the Proprietors', 'Stays at 24 and must report to the British government'),
    ("2 · Audit", 'accounts after the fact', 'The first audit, with no power to act on it'),
    ("3 · Bengal", 'a Governor in council', 'Governor-General of Bengal, Warren Hastings, and an Executive Council of four'),
    ("3 · Presidencies", 'three, coordinate', 'Bombay and Madras made subordinate to Bengal'),
    ("3 · Nawab", 'dual administration', 'Dual administration abolished, the Nawab became a pensioner'),
    ("4 · Legislature", 'none for British India', 'Law by the Governor-General in council, by majority'),
    ("4 · Votes", 'one of five', 'He needed two of his four councillors with him'),
    ("4 · Centre", 'none', 'The foundations of central administration were laid'),
    ("5 · Provincial", 'regulations by each presidency', 'Kept, they lost independence and not competence'),
    ("6 · Revenue", 'diwani, salt, no court', 'Revenue from trade, territory and the salt tax'),
    ("6 · Court", 'no royal court in India', 'Supreme Court at Fort William, Calcutta, 1774'),
    ("6 · Judges", 'none in India', 'One Chief Justice, Elijah Impey, and three judges'),
    ("6 · Servants", 'private trade, presents', 'Private trade, presents and bribes prohibited'),
]

DEFECTS = [
    ('Defect 1 · outvoted', '1773 to 1786', [
        ('WHAT', 'One of five votes, and no veto over his own council'),
        ('MAJORITY', 'The Governor-General plus two councillors is 3 of 5'),
        ('MINORITY', 'The Governor-General plus one is 2 of 5'),
        ('ALLIES', 'He needed two allies out of four and rarely had two'),
        ('ENEMIES', 'At one point two of his councillors were open political enemies'),
        ('COST', 'A single office was created with powers it did not possess'),
    ]),
    ('Defect 2 · vague', '1773 to 1784', [
        ('WHAT', 'Bombay and Madras were told they were subordinate, and nothing more'),
        ('LETTERS', 'Nothing was said about direct correspondence with London'),
        ('ARMIES', 'Nothing was said about who controlled the presidency armies'),
        ('ORDERS', 'Nothing was said about whose orders prevailed in a dispute'),
        ('READING', 'Each governor read the silence as permission and acted alone'),
        ('EFFECT', 'Vague subordination is worse than none, because it is tested'),
    ]),
    ('Defect 3 · two supremacies', '1773 to 1781', [
        ('WHAT', 'A Court by charter and a Council by statute, over one province'),
        ('CLAIM', 'The Court claimed jurisdiction over acts done in revenue collection'),
        ('REFUSAL', 'The Court refused to register the regulations of the Council'),
        ('1775', 'The Court hanged Maharaja Nandakumar for forgery, in 1775'),
        ('1779', 'Writs against collectors and zamindars at Cossijurah and Patna'),
        ('SEPOYS', "Hastings answered the writs with the Company's own armed sepoys"),
    ]),
]

REASONS = [
    "It was the first step by the British government to control and regulate the Company's affairs in India.",
    'It recognised the political and administrative functions of the Company, conceding in statute what had been true since 1765.',
    'It laid the foundations of central administration in India, and the centre it built was a divided one.',
    'The report it required arrived without a power to act on it, so 1781 and 1784 had to finish what 1773 began.',
    'No veto, no defined subordination and no settled court: the same three gaps return in every later statute.',
]

BOX = [('opening', '30', '2'), ('instrument', '85', '4'), ('diagram', '45 s', '2'),
       ('argument', '105', '4'), ('close', '30', '3')]


def main():
    p = Page(TITLE, SUBTITLE, TAG)
    x, w = colx(0, 12)

    p.band(x, 112, w, 'The route to the statute', 'not a theory of empire, a company that could not pay')
    p.table(x, 146, w, ROUTE_COLS, ROUTE, ROUTE_W, lead=30)

    p.band(x, 400, w, 'Five waits the Act opened', 'bar length carries the years')
    p.arrows(x, 436, w, WAITS, unit='years', step=30)

    p.band(x, 636, w, 'The six pillars after 1773', 'the trade row is the one the Act left alone')
    p.table(x, 670, w, PILLAR_COLS, PILLARS, PILLAR_W, lead=22)

    p.band(x, 994, w, 'The three defects, built into the attempt', 'each one needed another statute')
    y = p.cards(x, 1028, w, DEFECTS, per_row=3, gap=14)

    p.band(x, y + 18, w, 'Why the statute is remembered', 'the source gives the reasons in this order')
    yt = y + 52
    bottom = p.textblock(x, yt, 720, 'The Act in five sentences', REASONS, size=10.8, lead=21)
    p.answerbox(756, yt, w - 720, bottom - yt, BOX, '250', '15')

    p.footer('Page 3 of 29 · the Regulating Act of 1773 · every number from the station as '
             'it stood at commit 77f700e')
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       '..', 'polity', 'pages', 'page-1773.svg')
    p.save(out)
    if '--embed' in sys.argv:
        chapter = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               '..', 'polity', 'book', 'src', '01b-company-rule.html')
        n = reembed(chapter, 'p2-s3', 'p2-s4', out)
        print(f'inlined into p2-s3, {n} page figures in the chapter')
    return out


if __name__ == '__main__':
    main()
