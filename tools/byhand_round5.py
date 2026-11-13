#!/usr/bin/env python3
"""BY HAND blocks 14 to 19, the sixth round of the chapter.

Every block is three artifacts and nothing else: a margin sketch of six marks
and two numbers, a note card of six bullets under sixty words, and an answer
skeleton whose marks add to the question. The question is the station's own.

    python3 tools/byhand_round5.py
"""
import re
import sys

import sys
sys.path.insert(0, "tools")
from byhand_blocks import block

B = {}

# ---------------------------------------------------------------- round four
B['p2-s11'] = block(
    'the ten mark answer on the Act of 1786',
    'What did the Act of 1786 change in the office of the Governor-General, and '
    'why was the change made? (10)',
    10,
    'answers what the override was and why one man was given it',
    'ch01-bh-1793',
    ['1786: the Governor-General may override his council',
     'granted to Cornwallis alone, for the time being',
     'the revenue was separated from the judiciary',
     'a Law Member is still to come, and not yet',
     '1793 extends the override to every Governor-General',
     'Pitt, 1784, separates commerce from politics'],
    [('opening', '1786 gave one Governor-General the last word over his council, '
      'because a council that could outvote him had been the defect since 1773',
      '25', 1),
     ('the instrument', 'Act of 1786, an override for Cornwallis alone, revenue '
      'separated from judicial functions, and the office left otherwise as Pitt '
      'had settled it in 1784', '70', 3),
     ('the diagram', 'two masters above, one servant below, the veto beside him',
      '45 s', 2),
     ('the argument', 'a council of four had deadlocked the government of Bengal '
      'from 1774, the override answered the deadlock and not the patronage, and '
      '1793 made it permanent because the Crown had found it useful', '80', 3),
     ('the close', 'the office that 1773 had checked, 1786 armed, and 1793 armed '
      'for good', '25', 1)],
    200, 's11')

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



# ---------------------------------------------------------------- round five
B['p3-s6'] = block(
    'the ten mark answer on the temple gate',
    'A revenue line at a temple gate became a scandal. Explain what the pilgrim '
    'tax was, why it was abolished in 1840, and what the episode shows about '
    'Company rule. (10)',
    10,
    'answers the tax, the repeal and the pattern the repeal set',
    'ch01-bh-gate',
    ['Regulation XII, 5 September 1805, a pilgrim tax',
     'a Collector of Pilgrim Tax at Puri, two to ten rupees',
     'Act X of 1840, passed on 20 April, abolishes it',
     'collection stops at Puri on 3 May 1840',
     'yield before repeal about nine lakh rupees a year',
     'the Charter Act of 1813 had promised neutrality'],
    [('opening', 'the tax was revenue and not religion, and it was ended when '
      'another statute had made it embarrassing', '25', 1),
     ('the instrument', 'Regulation XII of 5 September 1805, a Collector at '
      'Puri, a scale from two to ten rupees, Act X of 1840 passed on 20 April '
      'and collection stopped on 3 May, a yield of about nine lakh rupees a '
      'year', '70', 3),
     ('the diagram', 'the gate, the box, and the cross beside the later date',
      '45 s', 2),
     ('the argument', 'the Company taxed a temple it administered and paid the '
      'Raja of Khurda for the management, the Charter Act of 1813 had opened '
      'India to missionaries and required a lakh a year for education, and a '
      'Government neutral in religion could not tax one', '80', 3),
     ('the close', 'the pattern is that a statute is undone by the moral '
      'position another statute forced', '25', 1)],
    200, 's6')

B['p3-s8'] = block(
    'the ten mark answer on the three risings',
    'Three risings produced one body of law. Name the risings, the interval '
    'between them, and the statute that came out of the second. (10)',
    10,
    'answers the risings in order and the statute the inquiry produced',
    'ch01-bh-risings',
    ['Tilka Manjhi, 1784, at Bhagalpur, hanged in 1785',
     'the Santhal hul of 30 June 1855',
     'Sidhu and Kanhu Murmu, with Chand and Bhairav',
     'Ashley Eden conducted the inquiry',
     'Birsa Munda, the Ulgulan, from December 1899',
     'the Scheduled Districts Act of 1874'],
    [('opening', 'three risings in the hills, in 1784, 1855 and 1899, and the '
      'statute that answered them came from the middle one', '25', 1),
     ('the instrument', 'Tilka Manjhi at Bhagalpur in 1784 and hanged in 1785, '
      'the Santhal hul at Bhognadih on 30 June 1855 under Sidhu and Kanhu '
      'Murmu, the inquiry by Ashley Eden, and the Ulgulan of Birsa Munda from '
      'December 1899', '70', 3),
     ('the diagram', 'three crosses on a bracket, one arrow, one statute',
      '45 s', 2),
     ('the argument', 'the first produced a policy and no statute because the '
      'Company had no legislature competent to make one, the second produced a '
      'statute because an inquiry had been held, and the third produced '
      'settlement rather than law', '80', 3),
     ('the close', 'the line ends in Article 244 and the Fifth and Sixth '
      'Schedules, which keep the area and remove the discretion', '25', 1)],
    200, 's8')

B['p3-s11'] = block(
    'the ten mark answer on Lahore, 30 October 1928',
    'What happened at Lahore on 30 October 1928, and why did it change the '
    'argument for constitutional advance? (10)',
    10,
    'answers the procession, the death, and the discrediting of the procedural '
    'route',
    'ch01-bh-lahore',
    ['the commission reached Lahore on 30 October 1928',
     'a procession met it with black flags',
     'Lala Lajpat Rai led, and had moved the Assembly resolution',
     'the police charged under James Scott; he died 17 November 1928',
     'Saunders shot dead in December 1928',
     'the all white commission discredited the procedural route'],
    [('opening', 'a procession, a charge and a death in November, after which a '
      'generation stopped believing that the route to a constitution ran '
      'through a British commission', '25', 1),
     ('the instrument', 'the commission at Lahore on 30 October 1928, the black '
      'flags, Lajpat Rai struck on the chest and dead on 17 November 1928, and '
      'Saunders shot in December by Bhagat Singh, Sukhdev and Rajguru', '70', 3),
     ('the diagram', 'commission, flags, conference, in three boxes', '45 s', 2),
     ('the argument', 'the commission had no Indian member, the death made '
      'patience indefensible, and the trial that followed put the revolutionary '
      'wing rather than the constitutional wing before the public', '80', 3),
     ('the close', 'what followed was a conference in London and a settlement '
      'signed in Delhi, neither of which could restore the route', '25', 1)],
    200, 's11')

B['p3-s21'] = block(
    'the ten mark answer on the eight firsts',
    'Eight firsts, one line: state each with its instrument, and say which of '
    'them the examiner asks for most often. (10)',
    10,
    'answers the eight firsts in order and names the ones that carry a date',
    'ch01-bh-firsts',
    ['first control: Regulating Act 1773',
     'first British possessions in India: Pitt, 1784',
     'first Crown sovereignty asserted: Charter Act 1813',
     'first Governor-General of India: Bentinck, 1833',
     'first separation of legislative and executive: 1853',
     'first Indian in the executive council: Sinha, 1909'],
    [('opening', 'eight firsts answered in one line each, because the marks are '
      'for the instrument and not for the sentence around it', '25', 1),
     ('the instrument', '1773 for control, 1784 for the phrase British '
      'possessions, 1813 for Crown sovereignty, 1833 for the Governor-General '
      'of India, 1853 for the separation of functions, 1861 for the first '
      'nomination, 1909 for Sinha, and 1917 for the declaration', '70', 3),
     ('the diagram', 'one line, eight ticks, the two dates at the ends',
      '45 s', 2),
     ('the argument', 'a first is worth a mark only when it names the '
      'instrument, three of the eight are asked in pairs, and 1917 is the only '
      'one that is a promise rather than an office', '80', 3),
     ('the close', 'the line from 1773 to 1917 is the chapter in eight lines of '
      'one word each', '25', 1)],
    200, 's21')

B['p3-s23'] = block(
    'the ten mark answer on the making of Madhya Pradesh',
    'Trace how Madhya Pradesh was assembled between 1947 and 1956, and name the '
    'statute that completed it. (10)',
    10,
    'answers the two halves of the state and the dates that join them',
    'ch01-bh-mp',
    ['the British districts assembled in three stages',
     'Nagpur the capital of the Central Provinces',
     'Nagpur High Court by letters patent, 1936',
     'Madhya Bharat in 1948, from Gwalior and Indore',
     'Vindhya Pradesh from Rewa, and Bhopal separate',
     'one state on 1 November 1956'],
    [('opening', 'the state is a British province, a group of princely unions '
      'and a reorganisation, in that order', '25', 1),
     ('the instrument', 'the Central Provinces and Berar under the Act of 1935, '
      'a High Court at Nagpur by letters patent, Madhya Bharat in 1948 from '
      'Gwalior and Indore, Vindhya Pradesh from the Bundelkhand states, and the '
      'States Reorganisation Act of 1956', '70', 3),
     ('the diagram', 'two roads into one box, dated 1948 and 1956', '45 s', 2),
     ('the argument', 'the princely units were joined by covenant and not by '
      'conquest, the Act of 1956 moved Nagpur out of the state and left Bhopal '
      'as the capital, and the High Court sat at Jabalpur after 1956', '80', 3),
     ('the close', 'the state is a product of the same statutes this chapter '
      'reads, which is what the Commission asks for', '25', 1)],
    200, 's23')

B['p3-s24'] = block(
    'the fifteen mark answer on Article 372 and the codes',
    'A statute that outlived the Raj by five years: explain how Article 372 kept '
    'the old codes alive, and what ended them. (15)',
    15,
    'answers the continuity of 1950 and the replacement of 2023 and 2024',
    'ch01-bh-graft',
    ['Article 372 continues the law in force before 1950',
     'the Penal Code of 1860 outlived the Raj by a century',
     'the Criminal Tribes Act repealed in August 1949',
     'the communities denotified on 31 August 1952',
     'the codes replaced on 1 July 2024',
     'Bharatiya Nyaya Sanhita and two companions, 2023'],
    [('opening', 'the Constitution inherited a statute book and kept it, and the '
      'repeal of that inheritance is a political decision taken seventy years '
      'later', '30', 2),
     ('the instrument', 'Article 372, the law in force before 26 January 1950, '
      'the Penal Code of 1860, the Code of Criminal Procedure of 1898 and the '
      'Evidence Act of 1872, the Criminal Tribes Act repealed in August 1949, '
      'and the three Sanhitas of 2023 in force from 1 July 2024', '85', 4),
     ('the diagram', 'the rail, what is kept and what replaced it', '45 s', 2),
     ('the argument', 'continuity was necessary because no state can begin '
      'without a law of crimes, repeal needs a majority and a draft, and '
      'Article 15 made the old classifications untenable before any repeal came',
      '105', 4),
     ('the close', 'the sequence is 1950 kept, 1949 and 1952 for the one Act, '
      'and 2024 for the three codes', '30', 3)],
    250, 's24')

# ------------------------------------------------------------------- placement
PLACE = {
    'p3-s6': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s7'),
    'p3-s8': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s9'),
    'p3-s11': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s12'),
    'p3-s21': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s22'),
    'p3-s23': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s24'),
    'p3-s24': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s25'),
}


def place_before(src, next_sid):
    """Where the block goes: the line that opens the next station's heading."""
    for m in re.finditer(r'<h2\b', src):
        if f'id="{next_sid}"' in src[m.start():m.start() + 400]:
            return src.rfind('\n', 0, m.start()) + 1
    return -1


def main(argv):
    placed = 0
    for sid, (path, nxt) in PLACE.items():
        src = open(path, encoding='utf-8').read()
        if f'id="byhand-{sid.split("-")[1]}"' in src:
            print(f'{sid} already holds a block, skipped', file=sys.stderr)
            continue
        at = place_before(src, nxt)
        if at < 0:
            print(f'{sid}: no place found before {nxt}', file=sys.stderr)
            continue
        src = src[:at] + B[sid] + '\n' + src[at:]
        open(path, 'w', encoding='utf-8').write(src)
        placed += 1
    print(f'{placed} block(s) placed')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
