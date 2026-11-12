#!/usr/bin/env python3
"""Spread 7 of 29: the Charter Act of 1813, the monopoly sold for a clause.

Carriers by the shape of the fact: three arrows for the wait each pressure took to land,
eleven lines of clauses, three cards of six fields for the clauses that changed India, and
one numbered text block beside the answer box. The fact list is 42-facts-p2-s8.csv.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pagekit import Page, colx, reembed  # noqa: E402

TITLE = 'The Charter Act of 1813'
SUBTITLE = 'The monopoly sold for a mission clause and a lakh for schools'
TAG = 'ACT 6 OF 15 · COMPANY RULE'

PRESSURE_COLS = ['The pressure', 'What it did']
PRESSURE_W = [280, 868]
PRESSURE = [
    ("Napoleon's Continental System", '1806 to 1812, the ports of Europe closed to British manufactures'),
    ('The Industrial Revolution', 'more cloth produced by then than Britain could wear'),
    ('Manchester and Glasgow', 'merchants needing the one market the Company had reserved'),
]

WAITS = [
    ('Continental System', 1806, 1812, 'ports of Europe shut to British cloth', 6),
    ('Charter renewed', 1813, 1833, 'the monopoly ends, except tea and China', 20),
    ('Title to administration', 1813, 1858, 'Crown sovereignty asserted, then administered', 45),
]

CLAUSE_COLS = ['Clause', 'Before 1813', 'What the Act of 1813 did']
CLAUSE_W = [200, 268, 680]
CLAUSES = [
    ('1773', 'the first regulating statute', 'The series runs from 1773 to 1858, in six categories'),
    ('1793', 'the Act this one replaces', 'Replaced by the Charter Act of 1813'),
    ('1 · Trade', 'exclusive charter trade', 'Abolished, except for tea and for trade with China'),
    ('3 · Administration', 'Governor-General in Council', 'Unchanged, designation, council and command'),
    ('4 · Legislature', 'majority in council', 'Unchanged, no new chamber and no new procedure'),
    ('5 · Provincial', 'presidency regulations', 'Unchanged, the presidency councils keep their power'),
    ('6 · Revenue', 'one mixed account', 'Split into commercial and territorial accounts'),
    ('6 · Education', 'none', 'One lakh rupees a year set aside for education in India'),
    ('6 · Religion', 'missionaries kept out', 'Christian missionaries allowed in'),
    ('6 · Courts', 'Europeans exempt', 'Indian courts empowered to try European British subjects'),
    ('6 · Taxation', 'local governments without power', 'Local governments may tax persons and punish non payment'),
    ('1833', 'this Act', 'Replaced by the Charter Act of 1833'),
]

CLAUSES_CARDS = [
    ('The trade', 'opened in India', [
        ('OPEN', 'Indian trade is thrown open to every British merchant'),
        ('CLOTH', 'Machine woven cloth from Lancashire cost less than the Indian loom'),
        ('DACCA', 'The weaver of Dacca became a customer of Manchester'),
        ('PRICE', 'The handloom industry was destroyed by price, not intention'),
        ('AFTER', 'The Company kept the government and lost the shop'),
        ('TOWNS', 'The handloom towns of Bengal buy Lancashire cloth'),
    ]),
    ('The education clause', 'one lakh a year', [
        ('SUM', 'One lakh rupees a year, a trivial sum and a constitutional seed'),
        ('SEED', 'It financed the English education that produced clerks and lawyers'),
        ('1885', 'Those men founded the Congress in 1885'),
        ('USE', 'They used the grammar of British politics to demand British institutions'),
        ('IRONY', 'A legislature funds the education that reads its own constitution'),
        ('1835', 'The Anglicist and Orientalist quarrel follows in 1835'),
    ]),
    ('The sovereignty clause', 'asserted, not taken', [
        ('WHAT', 'Crown sovereignty over the territories, asserted in statute first'),
        ('NOT', 'Sovereignty is asserted, government is not'),
        ('GAP', 'Forty five years pass before the Crown takes the administration'),
        ('1857', "The Revolt of 1857 destroyed the Company's claim to govern"),
        ('1858', '1813 had already transferred its title'),
        ('VERDICT', '1858 is a legal change rather than a revolution'),
    ]),
]

REASONS = [
    'The renewal of 1813 was a bargain about access, not about government.',
    'The Company kept its political authority and surrendered its commercial exclusivity.',
    'The evangelical revival wanted access to Indian souls, the Utilitarians to Indian law.',
    'One clause asserted Crown sovereignty, the most consequential sentence in the Act.',
    'By 1813 the Company had given up the trade that justified its existence.',
    'It kept the government that did not concern its shareholders, and undertook to educate the governed.',
    'Every later Act tries to make that absurdity administrable.',
    'Two pressures converge on 1833, the tea monopoly and three sets of laws.',
    'A merchant at Agra and a merchant at Bombay are governed by different laws.',
]

BOX = [('opening', '25', '1'), ('instrument', '70', '3'), ('diagram', '45 s', '2'),
       ('argument', '80', '3'), ('close', '25', '1')]


def main():
    p = Page(TITLE, SUBTITLE, TAG)
    x, w = colx(0, 12)

    p.band(x, 112, w, 'The pressure and the price', 'bar length carries the years')
    p.arrows(x, 148, w, WAITS, unit='years', step=34)

    p.band(x, 300, w, 'Why the renewal happened at all', 'a war in Europe, a locked door in Asia')
    p.table(x, 334, w, PRESSURE_COLS, PRESSURE, PRESSURE_W, lead=30)

    p.band(x, 462, w, 'The clauses of 1813', 'three of them changed India, the rest stood still')
    p.table(x, 496, w, CLAUSE_COLS, CLAUSES, CLAUSE_W, lead=28)

    p.band(x, 856, w, 'The three clauses that changed India', 'trade, schooling and title')
    y = p.cards(x, 890, w, CLAUSES_CARDS, per_row=3, gap=14)

    p.band(x, y + 18, w, "A company that sold its shop", 'and kept the shopkeeper job')
    yt = y + 52
    bottom = p.textblock(x, yt, 720, 'Nine sentences on 1813', REASONS, size=10.2, lead=17)
    p.answerbox(756, yt, w - 720, bottom - yt, BOX, '200', '10')

    p.footer('Page 7 of 29 · the Charter Act of 1813 · every number from the station as '
             'it stood at commit 77f700e')
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       '..', 'polity', 'pages', 'page-1813.svg')
    p.save(out)
    if '--embed' in sys.argv:
        chapter = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               '..', 'polity', 'book', 'src', '01b-company-rule.html')
        n = reembed(chapter, 'p2-s8', 'p2-s9', out)
        print(f'inlined into p2-s8, {n} page figures in the chapter')
    return out


if __name__ == '__main__':
    main()
