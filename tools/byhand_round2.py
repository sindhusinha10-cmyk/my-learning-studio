#!/usr/bin/env python3
"""BY HAND blocks 8 to 13, round two of the exam-weight queue.

Same three artifacts as round one: a margin sketch from the bank of twelve, a
note card of six bullets under sixty words, and an answer skeleton whose marks
add to the question. The question is taken from the station's own heading.

    python3 tools/byhand_round2.py           insert, once
"""
import sys

from byhand_blocks import block

B = {}

B['p2-s6'] = block(
    'the ten mark answer on the Act of 1793',
    'What did the Charter Act of 1793 make permanent, and what did it renew in '
    'order to get it? (10)',
    10,
    'answers what 1793 made permanent and what it paid with',
    'ch01-bh-1793',
    ['1786 override granted to Cornwallis alone',
     '1793 extended it to every Governor-General',
     'the monopoly renewed for twenty years',
     'Board of Control permanent, paid from Indian revenues',
     'territory held for the Crown, not the Company',
     'Commander-in-Chief no longer sits in council by right'],
    [('opening', '1793 paid for a renewed monopoly with permanent control, and '
      'made an emergency veto part of the office', '25', 1),
     ('the instrument', 'Act of 1793, twenty year renewal, Board of Control '
      'permanent and paid from Indian revenues, override extended to every '
      'Governor-General and to the Governors', '70', 3),
     ('the diagram', 'two masters above, one servant below, the veto beside him',
      '45 s', 2),
     ('the argument', 'the veto was personal in 1786 and permanent after 1793, '
      'the Board supervised but did not appoint, and territory was held for the '
      'Crown', '80', 3),
     ('the close', 'the office that 1784 had checked, 1793 armed, and 1858 '
      'abolished the body behind it', '25', 1)],
    200, 's6')

B['p2-s7'] = block(
    'the fifteen mark answer on the six categories',
    'Category by category, where did each of the six stand at the end of Company '
    'rule, and when did it move? (15)',
    15,
    'answers the six categories in order, with the instrument that moved each',
    'ch01-bh-categories',
    ['sovereignty in the Company by charter, then the Crown',
     'trade gone by 1833, revenue intact, accounts split 1813',
     'one executive, permanent veto, service by examination',
     'central legislature exists, separate, closed to Indians',
     'province abolished 1833, restored 1861',
     'courts built, then exempted from revenue and official acts'],
    [('opening', 'the six categories are walked in order, and each gets the '
      'instrument that moved it and the one it left alone', '30', 2),
     ('the instrument', 'sovereignty 1773 to 1858, trade 1784 to 1833, '
      'administration 1773 to 1853, legislature 1773 to 1853, province 1773 to '
      '1861, courts 1773 to 1835', '85', 4),
     ('the diagram', 'six marks on one line, 1773 to 1858', '45 s', 2),
     ('the argument', 'each moved at its own date, the province was abolished '
      'and restored, the courts were created and then exempted, and the '
      'legislature stayed closed to Indians', '105', 4),
     ('the close', 'the six verdicts of 1858 are what the next part takes up, '
      'one at a time', '30', 3)],
    250, 's7')

B['p2-s9'] = block(
    'the ten mark answer on the Act of 1833',
    'Why is the Charter Act of 1833 called the Saint Helena Act, and what did it '
    'settle about trade, law and office? (10)',
    10,
    'answers the name, the trade, the law and the promise about office',
    'ch01-bh-1833',
    ['monopoly ended entirely, the Company became administrative',
     'Governor-General of India, Bentinck the first',
     'Law Member added, Macaulay, council of four',
     'exclusive legislative power, Acts instead of Regulations',
     'Bombay and Madras lost their law-making',
     'Saint Helena to the Crown, office opened in words only'],
    [('opening', 'the Act ends the trade, centralises the law and hands the '
      'island to the Crown, and its promise about office is not kept', '25', 1),
     ('the instrument', 'Act of 1833, the monopoly abolished, Governor-General '
      'of India, Law Member, exclusive legislative power, presidency '
      'legislatures abolished, Saint Helena transferred', '70', 3),
     ('the diagram', 'three presidencies running into one law-maker', '45 s', 2),
     ('the argument', 'the promise about office was negated by the Directors, '
      'the code came in 1860, and the centralisation is undone in 1861', '80', 3),
     ('the close', 'the Company keeps the administration alone, which is the '
      'matter the next twenty five years showed it could not be trusted with',
      '25', 1)],
    200, 's9')

B['p2-s10'] = block(
    'the ten mark answer on the Act of 1853',
    'Why is a council of twelve men in a room a constitutional event? (10)',
    10,
    'answers what was separated in 1853 and why the separation outlived the room',
    'ch01-bh-1853',
    ['twenty year term dropped, held at pleasure',
     'Directors cut from twenty four to eighteen',
     'legislative work separated from executive work',
     'twelve members, six executives and six added',
     'open competition, Macaulay Committee 1854',
     'procedure borrowed from the House of Commons'],
    [('opening', 'because the room held the first body in India that existed '
      'only to legislate, and every later legislature descends from it', '25', 1),
     ('the instrument', 'Act of 1853, six legislative councillors added to six '
      'executives, Chief Justice and a Supreme Court judge, four provincial '
      'representatives, competition introduced, the term omitted', '70', 3),
     ('the diagram', 'one council splitting into executive and legislature',
      '45 s', 2),
     ('the argument', 'legislation became a function with its own room and '
      'procedure, recruitment left patronage for examination, and a body held '
      'at pleasure is in law already a department', '80', 3),
     ('the close', 'the Company kept the administration and lost its security '
      'of tenure, and was abolished five years later', '25', 1)],
    200, 's10')

B['p3-s2'] = block(
    'the fifteen mark answer on the Act of 1858',
    'What did the Act of 1858 settle, and what did the Durbar of 1 November 1858 '
    'add to it? (15)',
    15,
    'answers who governs after the revolt, and what the proclamation promised',
    'ch01-bh-1858',
    ['Meerut, 10 May 1857, and the revolt spreads',
     'Company abolished, double government ended',
     'Secretary of State in Council, fifteen members',
     'Governor-General becomes Viceroy, Canning first',
     'the 1853 legislative machinery left untouched',
     'proclamation ended lapse and promised no annexation'],
    [('opening', 'the Act answers the revolt by moving sovereignty to the Crown '
      'and the proclamation answers it by promising that the Company practice '
      'has ended', '30', 2),
     ('the instrument', 'Act of 1858, Company abolished, Secretary of State for '
      'India in Council of fifteen, Viceroy, territories and revenues to the '
      'Crown, the legislative council of 1853 unchanged', '85', 4),
     ('the diagram', 'revolt to Act to Crown to Viceroy, in four boxes',
      '45 s', 2),
     ('the argument', 'the Act changes who is answered to and not how India is '
      'legislated for, the proclamation ends the doctrine of lapse, and the '
      'system of government is left as it stood', '105', 4),
     ('the close', 'the Crown governs directly, and the Indian in the chamber '
      'is left to 1861', '30', 3)],
    250, 's2')

B['p3-s9'] = block(
    'the ten mark answer on the sixty seats of 1909',
    'Read the seat arithmetic of 1909 three ways. (10)',
    10,
    'answers the same sixty seats three times, for control, for election and '
    'for community',
    'ch01-bh-1909',
    ['council from sixteen to sixty, 28 officials and 32 non-officials',
     '27 of the 60 elected, the first in a central chamber',
     'five Muslim seats on a Muslim-only franchise',
     'separate electorates legalised communalism',
     'Sinha the first Indian in the executive council',
     'provinces get non-official majorities'],
    [('opening', 'one set of figures, three conclusions: the government cannot '
      'be outvoted, election arrives, and representation becomes communal',
      '25', 1),
     ('the instrument', 'Central Legislative Council of 60, 28 nominated '
      'officials and 32 non-officials, 27 elected, 5 Muslim seats on a separate '
      'electorate, provincial councils enlarged', '70', 3),
     ('the diagram', 'the bar of sixty, divided at twenty eight, five seats below',
      '45 s', 2),
     ('the argument', 'officials and nominated non-officials together hold 33 '
      'against 27 elected, so enlargement is not transfer, and the separate '
      'electorate changes the theory of representation', '80', 3),
     ('the close', 'the arithmetic of 1909 is the arithmetic of 1919 and 1932, '
      'and it ends in the reserved seats of 1950', '25', 1)],
    200, 's9')

# station -> (file, the token that follows the station's last element)
PLACE = {
    'p2-s6': ('polity/book/src/01b-company-rule.html', '<a id="s1-6"></a>'),
    'p2-s7': ('polity/book/src/01b-company-rule.html', '<a id="s1-7"></a>'),
    'p2-s9': ('polity/book/src/01b-company-rule.html', '<a id="s1-9"></a>'),
    'p2-s10': ('polity/book/src/01b-company-rule.html', '<!--FIG:ch01-tl-part2-->'),
    'p3-s2': ('polity/book/src/01c-crown-and-transfer.html', '<a id="s1-10b"></a>'),
    'p3-s9': ('polity/book/src/01c-crown-and-transfer.html', '<a id="s1-14"></a>'),
}


def main():
    files = {}
    for sid, (path, anchor) in PLACE.items():
        files.setdefault(path, []).append((sid, anchor))
    for path, items in files.items():
        s = open(path, encoding='utf-8').read()
        for sid, anchor in items:
            if f'id="byhand-{sid.split("-")[1]}"' in s:
                print(f'{sid} already has a block', file=sys.stderr)
                continue
            assert s.count(anchor) == 1, (sid, anchor, s.count(anchor))
            s = s.replace(anchor, B[sid] + '\n' + anchor, 1)
        open(path, 'w', encoding='utf-8').write(s)
    print('inserted', len(B), 'blocks')
    return 0


if __name__ == '__main__':
    sys.exit(main())
