#!/usr/bin/env python3
"""BY HAND blocks 8 to 19: blocks 8 to 13, then 14 to 19.

Two rounds in one file, each with its own placement map, because the stations
overlap between them: 23 and 24 carry a block in round five and are also named
in the first pass. Three rules are enforced by `byhand_blocks.block` when the
block is written, and re-measured on the built page by `byhand_check`.

A station that already holds a block is left alone, so this file can be run
twice without duplicating a section.

    python3 tools/byhand_round45.py --round 4    blocks 8 to 13
    python3 tools/byhand_round45.py --round 5    blocks 14 to 19
"""
import re
import sys

import sys
sys.path.insert(0, "tools")
from byhand_blocks import block

B = {}

# ---------------------------------------------------------------- round four
B['p2-s7'] = block(
    'the fifteen mark answer on the six categories',
    'Take the six categories of Company rule one by one, and say where each '
    'stood at the end of it. (15)',
    15,
    'answers the six pillars in order, with the instrument that moved each',
    'ch01-bh-categories',
    ['sovereignty: charter first, Crown from 1813 in words',
     'trade: monopoly cut in 1813, ended in 1833',
     'administration: one executive, veto from 1786',
     'legislature: a separate body from 1853',
     'province: abolished in 1833, restored in 1861',
     'courts: created in 1774, then exempted'],
    [('opening', 'the six categories are read in the order the table keeps, '
      'because the examiner asks for one and marks the rest as context', '30', 2),
     ('the instrument', 'sovereignty from the charter of 1600 to the Crown in '
      '1858, trade from 1600 to 1833, administration from 1773, the legislature '
      'from 1773 to 1853, the province from 1773 to 1861, the courts from 1773',
      '85', 4),
     ('the diagram', 'six marks on one line, dated at the ends', '45 s', 2),
     ('the argument', 'each category moved at its own date and on its own '
      'instrument, trade went before sovereignty and the province came back '
      'after it, and the courts were given jurisdiction over revenue persons '
      'and then denied it', '105', 4),
     ('the close', 'the six verdicts of 1858 are what the next part takes up '
      'one at a time', '30', 3)],
    250, 's7')

B['p2-s9'] = block(
    'the ten mark answer on the Act of 1833',
    'Why is the Charter Act of 1833 called the Saint Helena Act, and what did it '
    'settle about trade, law and office? (10)',
    10,
    'answers the name, the trade, the law and the promise about office',
    'ch01-bh-1833',
    ['monopoly ended, the Company became administrative',
     'Governor-General of India, Bentinck the first holder',
     'a Law Member, Macaulay, added to the council',
     'exclusive legislative power, Acts instead of Regulations',
     'Bombay and Madras lose their law-making',
     'Saint Helena to the Crown; office opened in words only'],
    [('opening', 'the Act ends the trade, centralises the law and takes the '
      'island, and its promise about office is not kept', '25', 1),
     ('the instrument', 'Act of 1833, the China monopoly abolished, '
      'Governor-General of India, a Law Member without a vote at first, '
      'exclusive legislative power, the presidency law-making abolished, Saint '
      'Helena transferred', '70', 3),
     ('the diagram', 'three presidencies running into one law-maker', '45 s', 2),
     ('the argument', 'the promise about office was negated by the Directors, '
      'the code came in 1860, and the centralisation of 1833 is undone by 1861',
      '80', 3),
     ('the close', 'the Company keeps the administration alone, which is what '
      'the next statute found it could not be trusted with', '25', 1)],
    200, 's9')

B['p2-s10'] = block(
    'the ten mark answer on the Act of 1853',
    'Why is a council of twelve men in a room a constitutional event? (10)',
    10,
    'answers what was separated in 1853 and why the separation outlived the room',
    'ch01-bh-1853',
    ['the twenty year term dropped, held at pleasure',
     'Directors cut from twenty four to eighteen',
     'legislative work separated from executive work',
     'twelve members, six executive and six added',
     'open competition, and a committee under Macaulay',
     'procedure borrowed from the House of Commons'],
    [('opening', 'because the room held the first body in India that existed to '
      'legislate and to do nothing else, and every later chamber descends from '
      'it', '25', 1),
     ('the instrument', 'Act of 1853, six legislative councillors added to six '
      'executives, the Chief Justice and a Supreme Court judge among them, four '
      'provincial representatives, competition introduced, the term omitted',
      '70', 3),
     ('the diagram', 'one council splitting into executive and legislature',
      '45 s', 2),
     ('the argument', 'legislation became a function with its own room and its '
      'own procedure, recruitment left patronage for examination, and a body '
      'held at pleasure is in law already a department', '80', 3),
     ('the close', 'the Company kept the administration and lost its tenure, and '
      'was abolished five years later', '25', 1)],
    200, 's10')

B['p3-s2'] = block(
    'the fifteen mark answer on the Act of 1858',
    'What did the Act of 1858 settle, and what did the Durbar of 1 November '
    '1858 add to it? (15)',
    15,
    'answers who governs after the revolt, and what the proclamation promised',
    'ch01-bh-1858',
    ['the Company abolished, double government with it',
     'a Secretary of State in Council of fifteen',
     'Governor-General becomes Viceroy, Canning first',
     'the legislative council of 1853 left untouched',
     'the Durbar of 1 November 1858 reads the proclamation',
     'lapse ended, no further annexation, no interference'],
    [('opening', 'the Act answers the revolt by moving sovereignty to the Crown, '
      'and the Durbar answers it by promising that the practice has ended',
      '30', 2),
     ('the instrument', 'Act of 1858, the Company abolished, a Secretary of '
      'State for India in Council of fifteen, the Viceroy, territories and '
      'revenues to the Crown, the council of 1853 unchanged', '85', 4),
     ('the diagram', 'revolt to Act to Crown to Viceroy, in four boxes',
      '45 s', 2),
     ('the argument', 'the Act changes who is answered to and not how India is '
      'legislated for, the proclamation ends the doctrine of lapse, and the '
      'system of government is left as it stood', '105', 4),
     ('the close', 'the Crown governs directly, and the Indian in the chamber is '
      'left to 1861', '30', 3)],
    250, 's2')

B['p3-s9'] = block(
    'the ten mark answer on the sixty seats of 1909',
    'Read the seat arithmetic of 1909 three ways. (10)',
    10,
    'answers the same sixty seats three times, for control, for election and '
    'for community',
    'ch01-bh-1909',
    ['council from sixteen to sixty, 28 officials, 32 non-officials',
     '27 of the 60 elected, the first in a central chamber',
     'five Muslim seats on a Muslim-only franchise',
     'separate electorates legalised communal representation',
     'Sinha the first Indian in the executive council',
     'the provinces get non-official majorities'],
    [('opening', 'one set of figures, three conclusions: the government cannot '
      'be outvoted, election arrives, and representation becomes communal',
      '25', 1),
     ('the instrument', 'Central Legislative Council of 60, 28 nominated '
      'officials and 32 non-officials, 27 elected, 5 Muslim seats on a separate '
      'electorate, the provincial councils enlarged', '70', 3),
     ('the diagram', 'the bar of sixty, divided at twenty eight, five seats '
      'below', '45 s', 2),
     ('the argument', 'officials and nominated non-officials together hold 33 '
      'against 27 elected, so enlargement is not transfer, and the separate '
      'electorate changes the theory of representation', '80', 3),
     ('the close', 'the arithmetic of 1909 is the arithmetic of 1919 and 1932, '
      'and it ends in the reserved seats of 1950', '25', 1)],
    200, 's9')

# ---------------------------------------------------------------- round five


# ------------------------------------------------------------------- placement
PLACE = {
    4: {
        'p2-s7': ('polity/book/src/01b-company-rule.html', 'p2-s8'),
        'p2-s9': ('polity/book/src/01b-company-rule.html', 'p2-s10'),
        'p2-s10': ('polity/book/src/01b-company-rule.html', None),
        'p3-s2': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s3'),
        'p3-s9': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s10'),
    },
    5: {
        'p3-s6': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s7'),
        'p3-s8': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s9'),
        'p3-s11': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s12'),
        'p3-s21': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s22'),
        'p3-s23': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s24'),
        'p3-s24': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s25'),
    },
}
# the last station of part 2 ends at the timeline figure, not at a heading
END_OF_PART = '<!--FIG:ch01-tl-part2-->'


def place_before(src, next_sid, sid):
    """Where the block goes: before the heading of the next station.

    The heading may have an anchor, a figure or a plate marker in front of it,
    and the block belongs before all of them, so the index is taken from the
    comment or anchor that stands in front of the heading when there is one.
    """
    if next_sid is None:
        return src.index(END_OF_PART) if END_OF_PART in src else -1
    for m in re.finditer(r'<h2\b', src):
        if f'id="{next_sid}"' in src[m.start():m.start() + 400]:
            line_start = src.rfind('\n', 0, m.start()) + 1
            return line_start
    return -1


def main(argv):
    rnd = int(argv[argv.index('--round') + 1]) if '--round' in argv else 0
    rounds = [rnd] if rnd else [4, 5]
    for one in rounds:
        placed = 0
        for sid, (path, nxt) in PLACE[one].items():
            src = open(path, encoding='utf-8').read()
            if f'id="byhand-{sid.split("-")[1]}"' in src:
                print(f'{sid} already holds a block, skipped', file=sys.stderr)
                continue
            at = place_before(src, nxt, sid)
            if at < 0:
                print(f'{sid}: no place found before {nxt}', file=sys.stderr)
                continue
            src = src[:at] + B[sid] + '\n' + src[at:]
            open(path, 'w', encoding='utf-8').write(src)
            placed += 1
        print(f'round {one}: {placed} block(s) placed')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
