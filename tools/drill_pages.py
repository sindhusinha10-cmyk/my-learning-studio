#!/usr/bin/env python3
"""The three drill pages, and the model answers that close each part.

The writing standard asks for two things at the end of every part: a drill page
that puts the twelve drawings of the bank in sequence in one view, and two
model answers, one at ten marks and one at fifteen, written to the skeleton and
not around it. Part 3 already carries its fifteen mark answer at 4.2, so this
tool adds the ten mark one there and points to the other.

Nothing here is a new station: each page is a closing section with no numbered
heading, so no station is renumbered and no cross reference moves.

    python3 tools/drill_pages.py            report
    python3 tools/drill_pages.py --write    insert
"""
import re
import sys

PARTS = {
    '01a': 'polity/book/src/01a-trading-company.html',
    '01b': 'polity/book/src/01b-company-rule.html',
    '01c': 'polity/book/src/01c-crown-and-transfer.html',
}

DRAWINGS = [
    ('ch01-bh-1793', 'Two masters, two arrows, one servant',
     'Double government, 1784.', 'Board and Directors above, one servant below.'),
    ('ch01-bh-ladder', 'The ladder, eight rungs',
     'How power was gained, 1861 to 1950.', 'One line up, eight ticks, arrow at the top.'),
    ('ch01-bh-graft', 'The graft rail, kept and cut',
     'Why 1950 is not a copy.', 'One rail, a kept branch and a cut branch.'),
    ('ch01-bh-356', 'The emergency switch, three arms',
     'Articles 352, 356 and 360.', 'One switch, three arms, one tick each.'),
    ('ch01-bh-1919', 'The dyarchy fork, purse on the reserved side',
     'Why 1919 failed.', 'A fork, the purse drawn on the left branch.'),
    ('ch01-bh-1935', 'The three lists as three columns',
     'The federal division.', 'Three columns, one box under them.'),
    ('ch01-bh-mp', 'Two arrows into one box',
     'The province\u2019s own line.', 'Two roads, 1948 and 1956, into one box.'),
    ('ch01-bh-spine', 'The spine, one vertical line',
     'The sequence, 1600 to 1950.', 'One line, four eras, four statutes.'),
    ('ch01-bh-1858', 'Cause, battle, act, article, in four boxes',
     'Why a battle becomes a statute.', 'Four boxes, arrows left to right.'),
    ('ch01-bh-ledger', 'The demand ledger, demand against answer',
     '1885 to 1947.', 'Two columns, one arrow per demand.'),
    (None, 'The pyramid of courts',
     'Jurisdiction, 1774 to 1950.', 'Three lines, widest at the bottom, labelled by court.'),
    ('ch01-bh-1765', 'The purse, four streams into one pipe',
     'The Company\u2019s income, and the Consolidated Fund.', 'Four lines into one pipe.'),
]

ANSWERS = {}

ANSWERS['01a-10'] = dict(
    marks='10 marks · 200 words · model answer, with the diagram to draw in the margin',
    question='Trace the steps by which a charter to trade of 1600 had become '
             'territorial power in Bengal by 1757.',
    fig='ch01-bh-spine',
    paras=[
        'The Company arrived as a licensee and it stayed as a revenue power. The '
        'two dates that mark the change are <b>1600</b>, when the charter was '
        'granted, and <b>1757</b>, when a battle decided what the charter had '
        'never mentioned.',

        '<b>1. The charter.</b> The East India Company was incorporated on '
        '<b>31 December 1600</b> by a charter of Elizabeth I, with a monopoly of '
        'English trade east of the Cape of Good Hope. It conferred a trade and '
        'no territory, and Parliament twice suspended it, in <b>1694</b> and by the '
        'Act of <b>1712</b>.',

        '<b>2. The factory.</b> Trade produced settlements, not sovereignty: '
        '<b>Surat</b> in 1613, <b>Madras</b> in 1639, <b>Bombay</b> in 1661 as '
        'part of a royal dowry, and <b>Calcutta</b> in 1690. Each was a warehouse '
        'with a wall around it, governed by permission.',

        '<b>3. The farman.</b> The document that changed the arithmetic was the '
        'farman of <b>1717</b>, by which Farrukhsiyar exempted the Company\u2019s '
        'Bengal trade from duty for a fixed annual payment. The Nawabs construed '
        'the farman narrowly and the Company construed it widely, and that '
        'argument is the one that produced <b>Plassey</b> in 1757 and '
        '<b>Buxar</b> in 1764.',

        '<b>Conclusion.</b> A duty-free trade is a claim about revenue, and a '
        'claim about revenue is a claim about government. The diwani of 1765 made '
        'the claim formal, and 1772 made it a question for Parliament.',
    ])

ANSWERS['01a-15'] = dict(
    marks='15 marks · 250 words · model answer, with the diagram to draw in the margin',
    question='Set out the Company\u2019s machine as it worked in 1757, and say '
             'which of its parts had failed by 1772.',
    fig='ch01-bh-categories',
    paras=[
        'A machine is understood in its working before it is understood in its '
        'failure. The Company\u2019s machine of 1757 was a charter, a factory and '
        'three governments, and by 1772 every one of the three had failed in a '
        'different way.',

        '<b>1. The charter.</b> The charter of <b>1600</b> was a licence to '
        'trade for a term. The first ships reached India in <b>1608</b>, and from '
        '<b>1773</b> the renewals ran in twenty year terms, which is why 1793, '
        '1813 and 1833 are Charter Acts.',

        '<b>2. The factory.</b> Surat, Madras, Bombay and Calcutta were '
        'warehouses with walls, held by permission of a local ruler. A factory '
        'could be defended; it could not be governed.',

        '<b>3. The three governments.</b> Bengal, Bombay and Madras were '
        'separate governments, each a governor with an advisory council of two '
        'to eight, and none of them answered to another in India. Madras could '
        'make war on Hyder Ali and send the bill to Bengal. An order from the '
        'Court of Directors took <b>six to nine months</b> to arrive.',

        '<b>4. What had failed by 1772.</b> The revenue of Bengal, held since '
        '1765, had no audit. The famine of <b>1769 and 1770</b> destroyed the base '
        'against which the Company had borrowed, and in 1772 the directors came '
        'to Parliament for a loan.',

        '<b>Conclusion.</b> The failure was not of one part but of the absence of '
        'a head. A council that could outvote its governor, and a treasury that '
        'no body in India controlled, is the problem the Regulating Act of 1773 '
        'was written to answer.',
    ])

ANSWERS['01b-10'] = dict(
    marks='10 marks · 200 words · model answer, with the diagram to draw in the margin',
    question='Why is 1772, and not 1765, the starting point of Company rule in India?',
    fig='ch01-bh-1765',
    paras=[
        '<b>1765</b> gave the Company the revenue. <b>1772</b> made it answer for '
        'the revenue, and the second date is the one that produces a statute.',

        '<b>1. What 1765 gave.</b> The diwani of <b>1765</b> transferred the '
        'revenue and civil justice of Bengal, Bihar and Orissa to the Company. It '
        'made a trading firm the landlord of a province without making it a '
        'government.',

        '<b>2. What 1772 added.</b> In <b>1772</b> the directors of the Company '
        'came to Parliament to ask for a loan. They held a revenue, commanded an '
        'army of some <b>sixty thousand</b> men, appointed the judges who tried '
        'the inhabitants of Calcutta, and made war and peace in Asia without '
        'consulting anyone.',

        '<b>3. Why the lordship failed.</b> The famine of <b>1769 and 1770</b> '
        'emptied the province and destroyed the revenue base at the moment the '
        'Company had borrowed against it. Three presidencies, Bengal, Bombay and '
        'Madras, answered to London and to nobody in India.',

        '<b>Conclusion.</b> A grant that is held and not governed leaves nobody '
        'responsible, and a loan makes Parliament the creditor of a sovereign. '
        'That is why the first statute of Company rule is <b>1773</b> and not '
        '1765.',
    ])

ANSWERS['01b-15'] = dict(
    marks='15 marks · 250 words · model answer, with the diagram to draw in the margin',
    question='What did Pitt\u2019s India Act of 1784 change, and why is the Act '
             'of 1786 treated with it rather than in a station of its own?',
    fig='ch01-bh-1793',
    paras=[
        'The Act of <b>1784</b> separated commerce from politics and gave the '
        'Crown a board. The Act of <b>1786</b> armed the Governor-General against '
        'his own council. The two are one settlement, which is why the chapter '
        'treats 1786 inside 2.5 and gives it no station of its own.',

        '<b>1. The defect 1784 answered.</b> The Company was at once a commercial '
        'corporation and a territorial sovereign, and each function corrupted the '
        'other: a body that decides how much revenue to take is deciding a '
        'question of government. The same body selling the district\u2019s '
        'goods is deciding a question of profit.',

        '<b>2. The instrument.</b> A <b>Board of Control of six commissioners</b> '
        'was set up, the Company kept the trade and lost the policy, and the '
        'arrangement is what the chapter calls double government. The council '
        'went from five voting members to four, so that a Governor-General with '
        'one ally holds a tie and carries it on his casting vote. The '
        'Commander-in-Chief was seated inside that council.',

        '<b>3. The Act of 1786.</b> It gave <b>Lord Cornwallis</b> the last word '
        'over his council, and the <b>Charter Act of 1793</b> extended the '
        'override to every Governor-General and to the Governors of the '
        'presidencies. What was an emergency power became part of the office.',

        '<b>Conclusion.</b> 1784 answered the political half of the defect and '
        '1786 answered the administrative half. The settlement lasted until 1858, '
        'and the office that 1786 armed is the office 1858 transfers to the '
        'Crown.',
    ])

ANSWERS['01c-10'] = dict(
    marks='10 marks · 200 words · model answer, with the diagram to draw in the margin',
    question='How did the budget of 1860 turn the purse into a lever of control?',
    fig='ch01-bh-1765',
    paras=[
        'The transfer of <b>1858</b> gave the Crown a government and a debt. The '
        'revolt had been fought on borrowed money, and the Company\u2019s accounts '
        'had never been kept in a form a cabinet could read. Into that gap the '
        'Crown sent a Finance Member.',

        '<b>1. The instrument.</b> <b>James Wilson</b>, the first Finance Member '
        'of the Viceroy\u2019s Council, set out his budget in <b>February 1860</b> '
        'on the English model. He proposed three new taxes: an income tax that '
        'exempted incomes below two hundred rupees a year, a licence tax on trades '
        'and professions, and a duty on home grown tobacco. The income tax bill '
        'received assent on <b>24 July 1860</b> as Act XXXII of 1860.',

        '<b>2. Why it is a lever.</b> The budget did three things the chapter has '
        'to notice. It made the Government publish a yearly statement of its own '
        'finances, the document the councils of <b>1892</b> and <b>1909</b> '
        'asked to discuss. It gave the Government a direct tax on income. And it '
        'made the purse a thing a legislature could debate, before it could '
        'control anything.',

        '<b>Conclusion.</b> The graft into 1950 is exact: <b>Article 112</b> '
        'requires an annual financial statement before both Houses, and '
        '<b>Article 265</b> forbids a tax except by authority of law.',
    ])

DRILL_TAIL = ('<p class="drill-note">Twelve shapes, six minutes, one pen, no notes. '
              'Draw them in the order printed, because the order is the argument: '
              'the spine first, then the ladder, then the graft. A sketch that '
              'takes more than forty five seconds is a sketch not yet known, and '
              'the answer is redrawn twice and left.</p>')


def drill_section(part):
    items = []
    for i, (fig, name, answers, order) in enumerate(DRAWINGS, 1):
        fig_html = f'<!--FIG:{fig}-->\n' if fig else ''
        items.append(f'<li>{fig_html}<b>{name}.</b> <i>Answers</i> {answers} '
                     f'<span class="mk">The order: {order}</span></li>')
    return (f'<section class="drillpage" id="drill-part{part[-1]}">\n'
            f'<h3>The drill: the twelve drawings in sequence</h3>\n'
            f'<p>These are the twelve shapes the chapter uses, in the order they are '
            f'learned. Every one is drawn with a pen in the margin in forty five '
            f'seconds, and every one carries two numbers at most.</p>\n'
            f'<ol class="drill">\n' + '\n'.join(items) + '\n</ol>\n'
            + DRILL_TAIL + '\n</section>\n\n')


def answer_block(key):
    a = ANSWERS[key]
    count = len(re.sub(r'<[^>]+>', ' ', ' '.join(a['paras'])).split())
    marks = re.match(r'\d+ marks', a['marks']).group(0)
    a['marks'] = (f'{marks} \u00b7 {count} words \u00b7 model answer, with the '
                  'diagram to draw in the margin')
    body = '\n\n'.join(f'<p>{p}</p>' for p in a['paras'])
    body = body.replace('<p>', f'<!--FIG:{a["fig"]}-->\n<p>', 1)
    return (f'<div class="answer" id="model-{key}">\n<div class="q"><span class="marks">{a["marks"]}'
            f'</span><br>\n<b>{a["question"]}</b></div>\n'
            f'<div class="body">\n{body}\n</div>\n</div>\n\n')


def insert(path, marker, html, probe):
    src = open(path, encoding='utf-8').read()
    if probe in src:
        return 'already there'
    at = src.find(marker)
    if at < 0:
        return f'marker not found: {marker}'
    src = src[:at] + html + src[at:]
    open(path, 'w', encoding='utf-8').write(src)
    return 'inserted'


def main(argv):
    write = '--write' in argv
    for part, path in PARTS.items():
        page = drill_section(part)
        print(f'{part}: drill page, {len(DRAWINGS)} drawings, '
              f'{len(re.findall(r"<li>", page))} rows')
        if write:
            if part == '01a':
                marker = '<!--PLATE:Plassey-->'
            elif part == '01b':
                marker = '<!--FIG:ch01-tl-part2-->'
            else:
                marker = '<h2 id="p3-s21"'
            print('   ', insert(path, marker, page, 'id="drill-part' + part[-1] + '"'))
    for key, part in (('01a-10', '01a'), ('01a-15', '01a'), ('01b-10', '01b'),
                      ('01b-15', '01b'), ('01c-10', '01c')):
        words = len(re.sub(r'<[^>]+>', ' ', ' '.join(ANSWERS[key]['paras'])).split())
        print(f'{key}: model answer, {words} words')
        if write:
            path = PARTS[part]
            marker = {'01a': '<!--PLATE:Plassey-->', '01b': '<!--FIG:ch01-tl-part2-->',
                      '01c': '<h2 id="p3-s21"'}[part]
            print('   ', insert(path, marker, answer_block(key), f'id="model-{key}"'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
