#!/usr/bin/env python3
"""BY HAND blocks 24 to 35, the seventh round of the chapter.

Twelve stations, three artifacts each: a margin sketch of eight words and two
numbers, a note card of six bullets under sixty words, and a skeleton whose
marks add to the question. Every question is the station's own heading turned
into an ask, and every fact on the card is already in that station.

The Act of 1786 is behind the block at 2.5, because the chapter treats it there
and gives it no station of its own. That is the editor's decision of 26 October
2026 and it renumbers nothing.

    python3 tools/byhand_round6.py
"""
import re
import sys

sys.path.insert(0, "tools")
from byhand_blocks import block

B = {}

# ------------------------------------------------------------------ part one
B['p1-s1'] = block(
    'the ten mark answer on how the British arrived',
    'Trace the steps by which a charter to trade of 1600 had become territorial '
    'power in Bengal by 1757. (10)',
    10,
    'answers the four steps from charter to Plassey',
    'ch01-bh-spine',
    ['charter of 31 December 1600, monopoly east of the Cape',
     'factories: Surat 1613, Madras 1639, Bombay 1661, Calcutta 1690',
     'farman of 1717 exempts Bengal trade from duty',
     'the Nawabs read it narrowly, the Company widely',
     'Plassey 1757, and Buxar 1764',
     'a licence to trade becomes a power to tax'],
    [('opening', 'the Company arrived as a licensee and stayed as a revenue '
      'power, and the two dates that mark the change are 1600 and 1757', '25', 1),
     ('the instrument', 'charter of 1600, factories at Surat, Madras, Bombay '
      'and Calcutta, the farman of 1717 and the reading the Company gave it, '
      'Plassey in 1757 and Buxar in 1764', '70', 3),
     ('the diagram', 'four eras on one line, each ending in a statute', '45 s', 2),
     ('the argument', 'nothing in the charter contemplated territory, the '
      'duty-free farman turned trade into a revenue question, the Nawab and the '
      'Company read the same words differently, and a battle settled a reading '
      'that no court could', '80', 3),
     ('the close', 'the diwani of 1765 made the revenue formal, and 1772 made '
      'it a question for Parliament', '25', 1)],
    200, 's1')

B['p1-s2'] = block(
    'the fifteen mark answer on the machine of 1757',
    'Set out the Company\u2019s machine as it worked in 1757, and say which of '
    'its parts had failed by 1772. (15)',
    15,
    'answers what the machine was made of and what broke',
    'ch01-bh-categories',
    ['charter 1600; first ships reach India in 1608',
     'three governments: Bengal, Bombay, Madras',
     'each a governor with a council of two to eight',
     'no authority in India over the other two',
     'an order from London takes six to nine months',
     'from 1773 the renewals run in twenty year terms'],
    [('opening', 'the machine had a charter, a factory and three governments, '
      'and each part worked until 1772 asked it to answer for the whole', '30', 2),
     ('the instrument', 'the charter of 1600 and its renewals, the factories '
      'from 1608, the presidencies of Bengal, Bombay and Madras with councils '
      'of two to eight, and the twenty year renewal that begins in 1773', '85', 4),
     ('the diagram', 'six categories on one line, read downwards', '45 s', 2),
     ('the argument', 'the presidencies could not instruct one another, London '
      'was eighteen months from an answer, the council could outvote the '
      'governor, and the charter was the only constitution anyone had', '105', 4),
     ('the close', '1772 is the year the defect became a loan, and a loan is a '
      'question Parliament has to answer', '30', 3)],
    250, 's2')

# ------------------------------------------------------------------ part two
B['p2-s2'] = block(
    'the ten mark answer on 1772',
    'Why is 1772, and not 1765, the starting point of Company rule in India? (10)',
    10,
    'answers why the revenue needed a statute after it had a grant',
    'ch01-bh-1765',
    ['1765 diwani gives revenue and civil justice',
     '1772 the directors ask Parliament for a loan',
     'the Bengal famine of 1769 and 1770',
     'three presidencies with no single head',
     'an army of some sixty thousand men',
     'a revenue held without a duty to answer'],
    [('opening', '1765 gave the Company the revenue and 1772 made it answer for '
      'the revenue, and the second date is the one that produces a statute', '25', 1),
     ('the instrument', 'the diwani of 1765, the famine of 1769 and 1770, the '
      'loan of 1772, three presidencies and an army of sixty thousand, and the '
      'renewal that ran from 1773', '70', 3),
     ('the diagram', 'four streams into one pipe, and the pipe leaves the '
      'province', '45 s', 2),
     ('the argument', 'a grant that is held and not governed leaves nobody '
      'responsible, the famine destroyed the base against which the Company had '
      'borrowed, and a loan made Parliament the creditor of a sovereign', '80', 3),
     ('the close', '1772 is the year the Company\u2019s government becomes a '
      'question of English public law', '25', 1)],
    200, 's2')

B['p2-s5'] = block(
    'the fifteen mark answer on Pitt\u2019s India Act',
    'What did Pitt\u2019s India Act of 1784 change, and why is the Act of 1786 '
    'treated with it rather than in a station of its own? (15)',
    15,
    'answers double government, the council of four, and the override',
    'ch01-bh-1793',
    ['Board of Control of six commissioners',
     'the Company keeps the trade and loses the policy',
     'double government: Directors and Board together',
     'council of four, the Governor-General has the casting vote',
     'Act of 1786: Cornwallis may override his council',
     '1793 extends the override to every Governor-General'],
    [('opening', '1784 separated commerce from politics and gave the Crown a '
      'board, and 1786 armed the Governor-General against his own council', '30', 2),
     ('the instrument', 'a Board of Control of six commissioners, the Company '
      'kept the trade, a council of four with a casting vote, the Act of 1786 '
      'for Cornwallis, and 1793 extending it to every Governor-General', '85', 4),
     ('the diagram', 'two masters above, one servant below, the veto beside him',
      '45 s', 2),
     ('the argument', 'the defect was one body holding two offices, the board '
      'answered the political half, the override answered the deadlock of 1773, '
      'and 1793 made permanent what 1786 had granted to one man', '105', 4),
     ('the close', 'the settlement of 1784 lasts to 1858, and the office that '
      '1786 armed is the office 1858 transfers to the Crown', '30', 3)],
    250, 's5')

B['p2-s8'] = block(
    'the ten mark answer on the Charter Act of 1813',
    'Why did the renewal of 1813 end the Company\u2019s monopoly, and what did '
    'it put in its place? (10)',
    10,
    'answers the trade bargain and the clause that outlived it',
    'ch01-bh-categories',
    ['Continental System closes Europe, 1806 to 1812',
     'monopoly ends except tea and the China trade',
     'one lakh rupees a year set aside for education',
     'Crown sovereignty asserted in statute for the first time',
     'no new chamber, no new legislative procedure',
     'a commercial renewal becomes a constitutional one'],
    [('opening', '1813 was not a bargain about government, and it settled more '
      'about sovereignty than the commercial clause it is remembered for', '25', 1),
     ('the instrument', 'the Continental System, the end of the monopoly except '
      'tea and China, one lakh rupees a year for education, and the assertion of '
      'Crown sovereignty in statute', '70', 3),
     ('the diagram', 'six categories on one line, the ones 1813 changed marked',
      '45 s', 2),
     ('the argument', 'British manufacturers needed an open market more than the '
      'Company needed a monopoly, the clause on education was a price, and the '
      'assertion of sovereignty made every later renewal a constitutional '
      'question', '80', 3),
     ('the close', 'the trade went in 1813 and the territory went in 1833, and '
      'the sovereignty asserted in 1813 is the one transferred in 1858', '25', 1)],
    200, 's8')

# ---------------------------------------------------------------- part three
B['p3-s1'] = block(
    'the ten mark answer on the map of Crown rule',
    'Set out the map of Crown rule: the ladder, the line of statutes, and the '
    'numbers worth carrying into the hall. (10)',
    10,
    'answers the three aids with the dates that anchor each',
    'ch01-bh-ladder',
    ['1858 the Crown takes over; 1947 sovereignty ends',
     'ten statutes from 1858 to 1947 on one line',
     '1919 dyarchy; 1935 provincial autonomy',
     'the ladder rises rung by rung, never by grant',
     'each Act carries its own numbers on its station',
     'the Republic keeps the machinery and changes the purpose'],
    [('opening', 'part three is read with the same three aids as part one, and '
      'the line of statutes is the frame the rest hangs on', '25', 1),
     ('the instrument', 'the ladder of stages, the ten statutes from 1858 to '
      '1947, and the numbers that travel with them, which each station prints '
      'in its own place', '70', 3),
     ('the diagram', 'the ladder, eight rungs, the arrow upwards', '45 s', 2),
     ('the argument', 'each statute answers a demand and creates the next one, '
      'from 1858 to 1947, the ladder measures what was conceded rather than '
      'what was asked, and the numbers carry the arithmetic an examiner can '
      'check', '80', 3),
     ('the close', 'the map is the frame of every answer in this part, drawn '
      'before the first sentence', '25', 1)],
    200, 's1')

B['p3-s3'] = block(
    'the ten mark answer on the first budget',
    'How did the budget of 1860 turn the purse into a lever of control? (10)',
    10,
    'answers the deficit, the three taxes, and the statement that outlived them',
    'ch01-bh-1765',
    ['1858 gave the Crown a government and a debt',
     'Wilson\u2019s budget, February 1860, on the English model',
     'income tax, licence tax, tobacco duty',
     'assent 24 July 1860 as Act XXXII of 1860',
     'a yearly statement of the Government\u2019s finances',
     'Article 112 and Article 265 keep the two rules'],
    [('opening', 'the transfer of 1858 handed over a government and a debt, and '
      'the budget of 1860 is the instrument that made both visible', '25', 1),
     ('the instrument', 'the budget of February 1860, an income tax that lapsed '
      'and was renewed, a licence tax, a tobacco duty, the Act XXXII of 1860, '
      'and the paper currency put on a statutory footing', '70', 3),
     ('the diagram', 'four streams into one pipe, and the pipe leaves the '
      'province', '45 s', 2),
     ('the argument', 'a yearly statement is a control because it can be '
      'discussed, the councils of 1892 and 1909 asked for exactly that document, '
      'and the income tax returned in 1869 because the revenue needed it', '80', 3),
     ('the close', 'Article 112 and Article 265 are the same two ideas, a '
      'statement before the House and no tax without law', '25', 1)],
    200, 's3')

B['p3-s4'] = block(
    'the fifteen mark answer on the Councils Act of 1861',
    'What did the Indian Councils Act of 1861 add to the government of India, '
    'and what did it withhold? (15)',
    15,
    'answers the room, the nomination and the missing purse',
    'ch01-bh-1861',
    ['executive council of five with departments',
     'legislative council of 6 to 12 added members, nominated',
     '1862 Canning nominates three Indians',
     'Bombay and Madras get legislatures back; Bengal 1862',
     'no financial power: the budget is not discussed',
     'the portfolio system recognised, 1859 to 1861'],
    [('opening', '1861 built the room and nominated its members, and withheld '
      'the one power that would have made the room matter', '30', 2),
     ('the instrument', 'an executive council of five with departments, a '
      'legislative council of six to twelve added members nominated for two '
      'years, provincial legislatures restored, and three Indians nominated in '
      '1862', '85', 4),
     ('the diagram', 'one chamber, and a seat added the next year', '45 s', 2),
     ('the argument', 'the policy of association needed Indian cooperation after '
      '1857, nomination kept the choice with the Viceroy, the budget stayed '
      'outside the room, and the portfolio grew from practice into a convention',
      '105', 4),
     ('the close', 'the seats of 1861 become the electorates of 1892 and 1909, '
      'and the purse waits until 1921', '30', 3)],
    250, 's4')

B['p3-s7'] = block(
    'the ten mark answer on the six strategies',
    'The statutes of this part were produced by six strategies. Name them, and '
    'say what each one moved. (10)',
    10,
    'answers the six methods and the statute each one produced',
    'ch01-bh-strategies',
    ['petition: the Congress address of 1885',
     'deputation: Simla, 1 October 1906',
     'boycott: Swadeshi, answered in 1909',
     'non-cooperation, 1920 to 1922',
     'refusal: the princes withhold accession, 1935',
     'drafting: the Assembly writes the text, 1947'],
    [('opening', 'the pressure behind these statutes was six methods running at '
      'once, and a question that names one of them has answered half', '25', 1),
     ('the instrument', 'petition in 1885, the Simla deputation of 1906, the '
      'Swadeshi boycott, non-cooperation from 1920, the refusal of the princes '
      'in 1935, and the drafting table after 1947', '70', 3),
     ('the diagram', 'six roads into one door, dated at the door', '45 s', 2),
     ('the argument', 'each method moved a different part of the machine, the '
      '1909 Act answered two at once, the refusal of accession killed a '
      'federation that no boycott could have touched, and drafting differs '
      'because it asks for nothing', '80', 3),
     ('the close', 'the leaders disagreed about method more than about goal, and '
      'the same decade holds a ministry in office and a movement in the street',
      '25', 1)],
    200, 's7')

B['p3-s15'] = block(
    'the fifteen mark answer on the six categories for the Crown',
    'Take the six categories one by one for the Crown, 1858 to 1947, and give '
    'the verdict on each. (15)',
    15,
    'answers the six running accounts and the verdict on each',
    'ch01-bh-categories',
    ['sovereignty moves in 1858 and again in 1947',
     'the executive: Viceroy, then a constitutional head',
     'trade ends in 1858; currency to the Reserve Bank 1935',
     'legislature: nominated in 1861, elected by 1919',
     'province: abolished in 1833, autonomous in 1935',
     'courts: High Courts 1861, Federal Court 1937'],
    [('opening', 'the Crown half of the ledger is kept the way the Company half '
      'was, six categories and a verdict for each', '30', 2),
     ('the instrument', 'sovereignty in 1858 and 1947, the executive from Viceroy '
      'to constitutional head, trade ended in 1858 and currency to the Reserve '
      'Bank in 1935, the legislature from nominated to elected, the province '
      'from abolished to autonomous, and the courts from 1861 to 1937', '85', 4),
     ('the diagram', 'six categories on one line, read downwards', '45 s', 2),
     ('the argument', 'sovereignty moved twice and was never shared, the '
      'legislature gained seats before it gained powers, the province was given '
      'autonomy in the decade it was least able to use it, and the courts '
      'outlived the Raj that made them', '105', 4),
     ('the close', 'the six verdicts are what 3.18 then takes into the Republic '
      'one device at a time', '30', 3)],
    250, 's15')

B['p3-s16'] = block(
    'the fifteen mark answer on the demand ledger',
    'Take the demands made between 1885 and 1947, and say what each one came '
    'back as. (15)',
    15,
    'answers the ledger across the page, demand against answer',
    'ch01-bh-ledger',
    ['1885 elected members; 1892 seats and no powers',
     '1906 separate electorates; granted in 1909',
     '1916 Lucknow Pact; 1919 dyarchy',
     '1929 purna swaraj; 1935 provincial autonomy',
     '1942 Quit India; 1947 transfer of power',
     'seats were added and powers were not'],
    [('opening', 'the Crown phase answers a demand by diluting it, where the '
      'Company phase answered by refusing, and the ledger shows the difference',
      '30', 2),
     ('the instrument', 'the Congress demand of 1885, the Simla deputation of '
      '1906, the Lucknow Pact of 1916, purna swaraj in 1929, Quit India in 1942, '
      'and the transfer of 1947', '85', 4),
     ('the diagram', 'demand against answer, two columns and one arrow', '45 s', 2),
     ('the argument', 'each answer created the demand it answered, separate '
      'electorates spread from one community to five, the official majority was '
      'conceded in the provinces and kept at the centre until 1947, and '
      'independence came as a transfer and not as a grant', '105', 4),
     ('the close', 'the ledger is read across and not down, because the answer '
      'is rarely the thing asked for', '30', 3)],
    250, 's16')

B['p3-s19'] = block(
    'the ten mark answer on the lineage of a power',
    'Follow one power from the colonial statute that created it to the article '
    'that holds it now. (10)',
    10,
    'answers one chain of title, statute to section to article',
    'ch01-bh-graft',
    ['1861 s.48: ordinance power with a six month clock',
     '1935 s.102: emergency over the federal legislature',
     'Articles 123 and 213 keep the same clock',
     'list sizes 59, 54 and 36 in 1935; 97, 66 and 47 in 1950',
     'the 1861 portfolio is a convention, not Article 77',
     'a title deed, not an inventory, is the answer'],
    [('opening', 'an inventory says where a device came from, and a title deed '
      'follows one power to the article that now holds it', '25', 1),
     ('the instrument', 'section 48 of the Act of 1861 and its six month clock, '
      'section 102 of the Act of 1935, Articles 123 and 213, and the 1935 sizes '
      'of 59, 54 and 36 against 97, 66 and 47 in 1950', '70', 3),
     ('the diagram', 'the graft: what was kept and what was cut', '45 s', 2),
     ('the argument', 'the clock survived three constitutions because it answers '
      'a permanent problem, the emergency power came back with a written ground, '
      'and two corrections are needed, the portfolio is not Article 77 and 1781 '
      'is not the ancestor of Articles 25 and 26', '80', 3),
     ('the close', 'the power is older than the Republic, and the limits on it '
      'are what 1950 added', '25', 1)],
    200, 's19')

# ------------------------------------------------------------------- placement
PLACE = {
    'p1-s1': ('polity/book/src/01a-trading-company.html', 'p1-s2'),
    'p1-s2': ('polity/book/src/01a-trading-company.html', '<!--PLATE:Plassey-->'),
    'p2-s2': ('polity/book/src/01b-company-rule.html', 'p2-s3'),
    'p2-s5': ('polity/book/src/01b-company-rule.html', 'p2-s6'),
    'p2-s8': ('polity/book/src/01b-company-rule.html', 'p2-s9'),
    'p3-s1': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s2'),
    'p3-s3': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s4'),
    'p3-s4': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s5'),
    'p3-s7': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s8'),
    'p3-s15': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s16'),
    'p3-s16': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s17'),
    'p3-s19': ('polity/book/src/01c-crown-and-transfer.html', 'p3-s20'),
}


def place_at(src, marker):
    """The offset where the block goes: the next station's heading, or a marker."""
    if marker.startswith('<!--'):
        return src.find(marker)
    for m in re.finditer(r'<h2\b', src):
        if f'id="{marker}"' in src[m.start():m.start() + 400]:
            return src.rfind('\n', 0, m.start()) + 1
    return -1


def main():
    placed = 0
    for sid, (path, marker) in PLACE.items():
        src = open(path, encoding='utf-8').read()
        if f'id="byhand-{sid.split("-")[1]}"' in src:
            print(f'{sid} already holds a block, skipped', file=sys.stderr)
            continue
        at = place_at(src, marker)
        if at < 0:
            print(f'{sid}: no place found at {marker}', file=sys.stderr)
            continue
        src = src[:at] + B[sid] + '\n' + src[at:]
        open(path, 'w', encoding='utf-8').write(src)
        placed += 1
    print(f'{placed} block(s) placed')
    return 0


if __name__ == '__main__':
    sys.exit(main())
