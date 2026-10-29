#!/usr/bin/env python3
"""BY HAND blocks 14 to 19, round three of the exam-weight queue.

Same three artifacts as the first two rounds. The block goes at the end of its
station, immediately before the heading of the next one, so the sketch sits
beside the prose it answers.

    python3 tools/byhand_round3.py          insert, once
"""
import re
import sys

from byhand_blocks import block

B = {}

B['p2-s1'] = block(
    'the ten mark answer on the diwani',
    'The Company took the revenue of Bengal in 1765 and refused the government '
    'that produced it. Explain what it gained, what it left undone, and what '
    'the famine of 1770 exposed. (10)',
    10,
    'answers what the diwani bought and what it cost',
    'ch01-bh-1765',
    ['diwani of Bengal, Bihar and Orissa, 12 August 1765',
     '26 lakh rupees a year to the emperor for it',
     '53 lakh to the Nawab, who kept order and courts',
     'four streams: land revenue, customs, salt, presents',
     'famine of 1770, and the revenue collected through it',
     'dual administration abolished by the Act of 1773'],
    [('opening', 'the diwani gave the Company a revenue and left it without '
      'the duty that made the revenue lawful', '25', 1),
     ('the instrument', 'farman of 12 August 1765, diwani of Bengal, Bihar and '
      'Orissa, 26 lakh rupees a year to the emperor, 53 lakh to the Nawab for '
      'order, the nizamat left in his hands', '70', 3),
     ('the diagram', 'four streams into one pipe, and the pipe leaves for London',
      '45 s', 2),
     ('the argument', 'the Company could tax and appoint collectors but not '
      'answer for order or famine, the Nawab answered with no money, and the '
      'audit of 1772 found both', '80', 3),
     ('the close', 'the arrangement was abolished in 1773 and the revenue stayed',
      '25', 1)],
    200, 's1')

B['p2-s3'] = block(
    'the fifteen mark answer on the Regulating Act',
    '“The Regulating Act of 1773 was Parliament’s first attempt to govern the '
    'Company, and its three defects were built into the attempt.” Examine. (15)',
    15,
    'answers what the Act did and where it failed',
    'ch01-bh-1773',
    ['Burgoyne committee, 1772, published the servants’ fortunes',
     'a loan of 1.4 million pounds, with conditions attached',
     'Governor-General of Bengal, with a council of four',
     'Supreme Court at Calcutta, royal charter, 1774',
     'Directors must send their revenue papers to the ministry',
     'no veto, so the council outvoted Hastings to 1786'],
    [('opening', 'the Act is a bargain, money for the Company and a measure of '
      'control for Parliament, and none of its three instruments was finished',
      '30', 2),
     ('the instrument', 'Act of 1773, loan of 1.4 million pounds, '
      'Governor-General of Bengal with a council of four, Supreme Court at '
      'Calcutta by charter in 1774, Directors to lay revenue correspondence '
      'before the ministry, servants barred from private trade', '85', 4),
     ('the diagram', 'the chain from bills to Parliament to Act, and the fork '
      'below it', '45 s', 2),
     ('the argument', 'the council of four could outvote the Governor-General '
      'and did, the court’s jurisdiction over the Company’s courts was left '
      'unsettled, and the patronage that caused the corruption was untouched',
      '105', 4),
     ('the close', 'the defects are answered by 1784 and 1786, and the direction '
      'of travel, statute by statute, is set', '30', 3)],
    250, 's3')

B['p3-s5'] = block(
    'the ten mark answer on the councils of 1861 and 1892',
    '“The Indian Councils Acts of 1861 and 1892 gave Indians the power to talk '
    'and withheld the power to decide.” Examine. (10)',
    10,
    'answers what each council Act gave and what it kept',
    'ch01-bh-ladder',
    ['1861: portfolios, nominated Indians, law-making for provinces',
     'the Governor-General assents, so every law stays his',
     '1892: budget discussed, questions asked, no vote given',
     'election arrives unnamed, indirect and by nomination',
     'Congress founded 1885, and the demand turns to seats',
     'each Act widens the room and keeps the purse shut'],
    [('opening', 'both Acts enlarge the room in which Indians speak and neither '
      'transfers a decision', '25', 1),
     ('the instrument', 'Indian Councils Act 1861, portfolios, nominated '
      'non-officials, legislative devolution, assent reserved; Indian Councils '
      'Act 1892, budget discussion, questions, indirect election, official '
      'majority kept', '70', 3),
     ('the diagram', 'the ladder, with 1861 and 1892 as the second and third '
      'rungs', '45 s', 2),
     ('the argument', 'the nominated member owes his seat to the government, a '
      'discussion is not a vote, and the official majority is the decision',
      '80', 3),
     ('the close', 'the demand therefore moves from a hearing to a share, which '
      'is 1909', '25', 1)],
    200, 's5')

B['p3-s12'] = block(
    'the fifteen mark answer on the Award and the Pact',
    '“The Poona Pact kept the seat and removed the separation.” Examine the '
    'Award of 1932, the fast, and the device the Constitution adopted. (15)',
    15,
    'answers what changed between the Award and the Pact',
    'ch01-bh-pact',
    ['Award, 16 August 1932: separate electorates, 71 seats',
     'fast begun at Yerwada on 20 September 1932',
     'Pact signed at Poona, 24 September, 23 signatories',
     '148 seats, joint electorate, a primary of four',
     'Gandhi ended the fast on 26 September 1932',
     '1935 took the Pact; Articles 330 and 332 keep it'],
    [('opening', 'the Award separated the voter and the Pact separated only the '
      'seat, and that difference is the whole content of 1932', '30', 2),
     ('the instrument', 'Communal Award of 16 August 1932, 71 seats with a '
      'separate electorate and a double vote, a fast from 20 September, and the '
      'Poona Pact of 24 September with 148 seats out of the general electorate, '
      'a primary of four and 23 signatories', '85', 4),
     ('the diagram', 'three boxes, the seats rising and the wall gone',
      '45 s', 2),
     ('the argument', 'a separate electorate creates a constituency that no '
      'other community can address, a reserved seat inside a joint electorate '
      'creates a claim only, the numbers went up and the political weight came '
      'down, and both leaders could claim it as a victory', '105', 4),
     ('the close', 'the Constitution adopts the Pact’s device in Articles 330 '
      'and 332 and forbids the Award’s in Article 325', '30', 3)],
    250, 's12')

B['p3-s23'] = block(
    'the ten mark answer on the making of Madhya Pradesh',
    'Trace how Madhya Pradesh was assembled between 1947 and 1956, and name the '
    'statute that completed it. (10)',
    10,
    'answers the two halves of the state and the dates that join them',
    'ch01-bh-mp',
    ['the British districts assembled in three stages',
     'Nagpur the capital of the Central Provinces',
     'Nagpur High Court, letters patent, 2 January 1936',
     'Madhya Bharat in 1948, Gwalior and Indore joined',
     'Vindhya Pradesh from Rewa, Bhopal separate, then 1956',
     'one state on 1 November 1956, capital Bhopal'],
    [('opening', 'the state is a British province, a group of princely unions '
      'and a reorganisation, in that order', '25', 1),
     ('the instrument', 'Central Provinces and Berar under 1935, Nagpur High '
      'Court by letters patent in 1936, Madhya Bharat in 1948, Vindhya Pradesh '
      'from Rewa, Bhopal separate, States Reorganisation Act 1956', '70', 3),
     ('the diagram', 'two roads into one box, dated 1948 and 1956',
      '45 s', 2),
     ('the argument', 'the princely units were joined by covenant and not by '
      'conquest, the Act of 1956 moved Nagpur out of the state and left Bhopal '
      'as the capital, and the High Court sat at Jabalpur with benches later',
      '80', 3),
     ('the close', 'the state is a product of the same statutes this chapter '
      'reads, which is what the Commission asks', '25', 1)],
    200, 's23')

B['p3-s24'] = block(
    'the fifteen mark answer on Article 372 and the codes',
    '“A colonial statute can outlive the Raj.” Explain how Article 372 kept the '
    'old codes alive, and what ended them. (15)',
    15,
    'answers the continuity of 1950 and the repeal of 2023 and 2024',
    'ch01-bh-graft',
    ['Article 372 continues the law in force before 1950',
     'the Penal Code of 1860 outlived the Raj by a century',
     'repeal is a political act, not a judicial one',
     'the Criminal Tribes Act went in 1949, denotified 1952',
     'Penal Code, Procedure and Evidence replaced, 1 July 2024',
     'Bharatiya Nyaya Sanhita and its two companions, 2023'],
    [('opening', 'the Constitution inherited a statute book and kept it, and '
      'the repeal of that inheritance is a political decision taken seventy '
      'years later', '30', 2),
     ('the instrument', 'Article 372, which continues the law in force before '
      '26 January 1950, the Penal Code of 1860, the Code of Criminal Procedure '
      'of 1898 and the Evidence Act of 1872, and the Criminal Tribes Act '
      'repealed in August 1949, with the communities denotified in 1952', '85', 4),
     ('the diagram', 'the rail, what is kept on one side and what replaced it '
      'on the other', '45 s', 2),
     ('the argument', 'continuity was necessary because no state can begin '
      'without a law of crimes and contract, repeal needs a majority and a '
      'draft, and Article 15 made the old classifications untenable before any '
      'repeal came', '105', 4),
     ('the close', 'the sequence is 1950 kept, 1949 and 1952 for the one Act, '
      'and 2024 for the three codes', '30', 3)],
    250, 's24')

# station -> (file, the station that follows it)
PLACE = {
    'p2-s1': ('polity/book/src/01b-company-rule.html', 'p2-s2'),
    'p2-s3': ('polity/book/src/01b-company-rule.html', 'p2-s4'),
    'p3-s5': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s6'),
    'p3-s12': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s13'),
    'p3-s23': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s24'),
    'p3-s24': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s25'),
}


def heading_before(src, next_sid):
    """The index of the <h2 ...> tag that opens the named station."""
    for m in re.finditer(r'<h2\b', src):
        window = src[m.start():m.start() + 400]
        if f'id="{next_sid}"' in window:
            return m.start()
    return -1


def main():
    done = 0
    for sid, (path, next_sid) in PLACE.items():
        src = open(path, encoding='utf-8').read()
        anchor_name = 'byhand-' + sid.split('-')[1]
        if f'id="{anchor_name}"' in src:
            print(f'{sid} already has a block', file=sys.stderr)
            continue
        at = heading_before(src, next_sid)
        if at < 0:
            print(f'{sid}: no heading found for {next_sid}', file=sys.stderr)
            continue
        src = src[:at] + B[sid] + '\n' + src[at:]
        open(path, 'w', encoding='utf-8').write(src)
        done += 1
    print('inserted', done, 'blocks')
    return 0


if __name__ == '__main__':
    sys.exit(main())
