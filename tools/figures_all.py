#!/usr/bin/env python3
"""Every figure in the course, generated from data, in one registry.

Chapter source files carry a token where a figure belongs:

    <!--FIG:ch01-machine-->     a diagram, drawn by figkit
    <!--SCENE:01-i1-->          a generated illustration, with its fact caption
    <!--STORY:ch01-transfer-->  a staged figure, revealed step by step

`build_polity.py` resolves the tokens, so the prose stays readable in `src/`
and no SVG is ever hand-maintained. Each figure is a small function returning
(title, svg, caption), the caption states the point, and the note inside the
SVG states what is happening.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import re  # noqa: E402
import figkit as F  # noqa: E402
import events_curated as E  # noqa: E402


def _tone(i):
    return ['amber', 'indigo', 'green', 'gold', 'crimson'][i % 5]


# ---------------------------------------------------------------- chapter 01
def ch01_machine():
    svg, _ = F.actors(
        ('London', [
            ('Court of Proprietors', 'the shareholders; they elect the directors', 'gold'),
            ('Court of Directors', '24 directors; trade, patronage, war and peace', 'indigo'),
            ('British Parliament', 'grants the charter; wants the revenue', 'crimson')]),
        ('India', [
            ('Bengal Presidency', 'a Governor and a council of two to eight', 'green'),
            ('Bombay Presidency', 'answers to London, not to Bengal', 'green'),
            ('Madras Presidency', 'answers to London, not to Bengal', 'green')]),
        [('company orders', 'amber', 'ltr'), ('reports, six to nine months', 'crimson', 'rtl')],
        'The machine the Regulating Act walked into, 1772',
        'Orders travel from the Court of Directors in London to three presidencies in India, '
        'and reports travel back; each one-way crossing took six to nine months, which is why '
        'the governors governed as they pleased.',
        note='This is the fact that makes 1773 intelligible. An order sent in January was '
             'answered in the autumn, so a Governor facing a war, a famine or a revenue '
             'default could not wait for permission. Parliament could not govern India from '
             'Westminster either. The only thing left was to make the man on the spot '
             'answerable to a body sitting in Calcutta, which is exactly what the Act did, '
             'and why it created a council rather than a phone line.')
    return ('The Company machine, 1772, and why distance was the problem', svg,
            'Three presidencies, each answerable only to London, six to nine months away. '
            'Every provision of 1773 follows from this single fact.')


def ch01_1773():
    svg, _ = F.flow(
        [('Governor-General of Bengal, Warren Hastings', 'indigo'),
         ('Council of four, decision by majority', 'crimson'),
         ('Supreme Court at Calcutta, 1774', 'green'),
         ('Servants barred from private trade', 'amber'),
         ('Directors must report to the Treasury', 'gold')],
        'What the Regulating Act 1773 built',
        'Five boxes run left to right: a Governor-General, a council of four that decided by '
        'majority, a Supreme Court at Calcutta, a ban on private trade, and a reporting duty '
        'to London; the arrow order is the order in which each later failure appeared.',
        note='Two of these five boxes contain the seed of the next Act. The Governor-General '
             'could be outvoted by his own council, so Warren Hastings spent his first years '
             'fighting his colleagues. And the Supreme Court had no line drawn to the '
             'Governor-General-in-Council, so the judges and the executive claimed the same '
             'authority over the same people. Hence the Amending Act of 1781, also called '
             'the Act of Settlement.')
    return ('1773: one office, one council, one court, and two collisions built in', svg,
            'The Act created a centre, but it created a divided one. The lines that are '
            'missing from this picture are the ones that produced the next two Acts.')


def ch01_charter():
    svg, _ = F.timeline(
        [(1793, 'Charter Act: the Governor-General gets power to overrule his council', 'green'),
         (1813, 'Charter Act: monopoly ends, except tea and China', 'amber'),
         (1833, 'Charter Act: Governor-General of India; all law-making in one hand', 'indigo'),
         (1853, 'Charter Act: open competition for the civil service', 'gold'),
         (1858, 'Crown rule: the Company is abolished', 'crimson')],
        'Five renewals, 1793 to 1858',
        'A timeline from 1793 to 1858 showing four Charter Acts and the Government of India '
        'Act 1858, each one taking a power away from the Company and giving it to the Crown.',
        note='A Charter Act renewed the Company’s monopoly for twenty years at a time, so each '
             'renewal was the moment Parliament could renegotiate. Read the sequence as one '
             'negotiation: 1793 fixes the Governor-General’s authority, 1813 sells the '
             'monopoly for a missionary and education clause, 1833 trades it for '
             'centralisation, 1853 opens the service, and 1858 ends the company altogether.')
    return ('The Charter Acts: one long negotiation, renewed every twenty years', svg,
            'Each renewal was a chance to take one more function away. The Company kept the '
            'patronage and lost the power.')


def ch01_dyarchy():
    svg, _ = F.tree(
        ('Province, 1919–1937\n(a Governor at the top)', 'indigo'),
        [('TRANSFERRED, ministers answerable to the council',
          ['education, public health', 'local self-government, agriculture', 'no control of the purse'],
          'green'),
         ('RESERVED, the Governor and his executive council',
          ['police, justice, prisons', 'land revenue, finance', 'not answerable to anyone in India'],
          'crimson')],
        'Dyarchy in a province: the fork that made it fail',
        'A province branches into two sets of subjects: transferred subjects run by ministers '
        'responsible to the legislative council, and reserved subjects run by the Governor and '
        'his executive council with no responsibility to it.',
        note='This is the whole of dyarchy in one picture, and the reason it failed is inside '
             'the left-hand branch: ministers held education and public health, but finance '
             'sat on the right. A minister could promise a school and could not pay for it. '
             'The Simon Commission reported in 1930 what every provincial minister already '
             'knew, that responsibility without money is not responsibility.')
    return ('Dyarchy: responsibility on one side of the fork, money on the other', svg,
            'The transferred list carried the credit and the reserved list carried the cash. '
            'That is why the experiment was abandoned, not the principle of responsibility.')


def ch01_1935():
    svg, _ = F.delta(
        ('1919, dyarchy', [
            ('Provincial subjects split in two', 'gold'),
            ('Ministers own education, not finance', 'gold'),
            ('Governor keeps reserved subjects', 'gold'),
            ('Bicameral centre; direct election begins', 'gold')]),
        ('1935, provincial autonomy', [
            ('Dyarchy abolished in the provinces', 'green'),
            ('The province gets one list of 54 subjects', 'green'),
            ('Ministers answerable to the legislature', 'green'),
            ('Dyarchy moves to the Centre, never used', 'green')]),
        ('Government of India Act', 1935, 'crimson'),
        '1919 against 1935: the same province, a different owner',
        'Two panels: on the left the province of 1919 with its subjects split between '
        'ministers and the Governor; on the right the province of 1935, autonomous, with a '
        'single list of 54 subjects and a ministry responsible to the legislature.',
        note='The direction of travel is the point. 1919 gave responsibility to the province '
             'and kept the money. 1935 gave the province the money and moved the experiment '
             'up to the Centre, where it was never allowed to start. A constitution that '
             'postpones its own test is telling you who is not ready to be tested.')
    return ('1919 to 1935: the provinces were trusted before the Centre was', svg,
            'What 1919 withheld, 1935 conceded, at the level where it could be withdrawn.')


def ch01_lists():
    svg, _ = F.tree(
        ('The three lists, 1935', 'indigo'),
        [('FEDERAL, 59 items',
          ['defence, foreign affairs, currency', '59 items \u2192 97 in the Union List'],
          'crimson'),
         ('PROVINCIAL, 54 items',
          ['police, education, public health', '54 items \u2192 66 in the State List'],
          'green'),
         ('CONCURRENT, 36 items',
          ['criminal law, marriage and divorce', '36 items \u2192 47 in the Concurrent List'],
          'amber')],
        'The three lists, and their afterlife',
        'One root box branches into the federal list of fifty-nine items, the provincial list '
        'of fifty-four and the concurrent list of thirty-six, each with examples; the three '
        'become Schedules Seven, Eight and Nine of the 1950 Constitution.',
        note='This is the single most consequential page in the chapter. The 1935 lists survive '
             'into the 1950 Constitution as the Seventh, Eighth and Ninth Schedules almost '
             'unchanged, and the same logic, a federal list, a state list, a shared list, and '
             'residuary power held at the centre, is Article 246 read with Article 248. The '
             'federation itself never happened, because the princely states stayed out.')
    return ('Three lists, 1935: 59 federal, 54 provincial, 36 concurrent', svg,
            'The federation failed; the lists did not. They are Schedules Seven, Eight and '
            'Nine today.')


def ch01_transfer():
    svg, _ = F.story(
        [('A trading company', 'a charter, a monopoly and a warehouse', 'amber'),
         ('Diwan of Bengal', 'revenue and civil justice, 1765', 'indigo'),
         ('Parliament regulates', 'the Regulating Act, 1773', 'green'),
         ('Crown takes policy', "Pitt's Act and the Board of Control, 1784", 'gold'),
         ('Crown takes the government', 'the Company abolished, 1858', 'crimson'),
         ('Indians enter', 'councils, portfolios and elections, 1861–1919', 'indigo')],
        'How power actually moved, 1765 to 1919',
        'Six numbered steps from a trading company to Indian participation, each taking one '
        'function from the Company and giving it either to the Crown or, later, to Indians.',
        note='No single Act transferred power. Each crisis moved one function and left the rest '
             'where it was, which is why the period has to be read as a sequence and not as a '
             'list. The sequence also explains 1947: by then the Crown held everything, so '
             'independence could be done with a single transfer rather than twenty.')
    return ('The transfer of power, one function at a time', svg,
            '1765 to 1919 in six moves. Read it as a staircase, not as a list of statutes.')


def ch01_services():
    svg, _ = F.ladder(
        [(1773, 'Patronage of the Directors', 'places in India are the Directors\u2019 gift; '
          'the Company\u2019s servants trade on their own account', 'crimson'),
         (1833, 'A promise, disowned', 'the Charter Act says Indians shall not be debarred '
          'and that competition should be tried; the Court of Directors defeats it', 'gold'),
         (1853, 'Competition at last', 'open examination; the Macaulay Committee reports in '
          '1854 and the first examination is held in 1855', 'amber'),
         (1926, 'A commission of its own', 'the Lee Commission of 1924 recommends a statutory '
          'body; the Central Public Service Commission opens on 1 October 1926', 'indigo'),
         (1950, 'Constitutional guarantee', 'Articles 315\u2013323 give the Union and every '
          'State a commission whose members can be removed only by the President on a '
          'Supreme Court finding', 'green')],
        'The civil service: from patronage to a constitutional body',
        'Five rungs from 1773 to 1950: patronage, the promise of 1833 that was disowned, open '
        'competition in 1853, a statutory commission in 1926, and Articles 315 to 323 in 1950.',
        note='Read this ladder as a test of who controls recruitment. While the Directors '
             'controlled it, a promise of open competition could be made in a statute and '
             'quietly undone; the 1833 clause is the proof. A service recruited by examination '
             'and removable only through a judicial finding is a service that can survive a '
             'change of government, which is precisely why the Assembly wrote Articles 315 to '
             '323 with the 1926 commission in view.')
    return ('The civil service, 1773 to 1950: patronage, promise, examination, statute', svg,
            'Every rung moves the power of appointment further from the executive. '
            'Article 311 is the last rung: a civil servant can be dismissed only after inquiry.')


def ch01_money():
    svg, _ = F.ladder(
        [(1861, 'A voice, no purse', 'members may be nominated to the council; the budget is '
          'the executive\u2019s, and the official majority decides it', 'crimson'),
         (1892, 'Discussion, not decision', 'the councils may discuss the budget and ask '
          'questions, with no vote at the end of either', 'gold'),
         (1909, 'Resolutions, still no vote', 'supplementary questions and budget resolutions '
          'become possible; the official majority at the Centre is retained', 'amber'),
         (1919, 'Provincial budgets separated', 'the province enacts its own budget and votes '
          'demands; finance stays reserved, and the Governor can certify', 'indigo'),
         (1935, 'The province owns its purse', 'provincial autonomy: the ministry answers to '
          'the legislature for the whole provincial budget, subject to safeguards', 'green'),
         (1950, 'The article of the purse', 'Articles 112\u2013117: no tax, no expenditure '
          'without a vote of the House; the Rajya Sabha cannot amend a Money Bill', 'green')],
        'The power of the purse, 1861 to 1950',
        'Six rungs from a council that could only speak to a House that must vote before a '
        'rupee is spent; each rung is a demand of the Congress conceded one Act late.',
        note='The classical test of a legislature is not how many members it has but whether '
             'the executive can spend without it. By that test 1861 and 1892 gave the councils '
             'nothing, 1909 gave them a platform, 1919 gave the provinces a budget, and 1935 '
             'gave them the purse. The 1950 text completes the move in Articles 112 to 117, '
             'which is why a Money Bill can be introduced only in the Lok Sabha.')
    return ('The power of the purse: six rungs, 1861 to 1950', svg,
            'A council that can talk is not a legislature. The rungs mark the point at which '
            'talking became voting.')


def ch01_emergency():
    svg, _ = F.tree(
        ('A crisis the ordinary government cannot meet', 'crimson'),
        [('War or external aggression \u2192 Art. 352',
          ['1935: s. 102, federal emergency',
           '1950: Proclamation; both Houses within a month'], 'crimson'),
         ('Constitutional breakdown \u2192 Art. 356',
          ['1935: s. 93, the Governor\u2019s rule in a province',
           '1950: Parliament\u2019s approval within two months'], 'amber'),
         ('Financial stability \u2192 Art. 360',
          ['1935: the financial safeguards of the Governor',
           '1950: Financial Emergency, never proclaimed'], 'gold')],
        'The emergency power: from a Governor\u2019s certificate to a Proclamation',
        'The 1935 Act let a Governor or Governor-General act on his own judgement; the 1950 '
        'text keeps the three crises and replaces the officer with a Proclamation that '
        'Parliament must approve.',
        note='This is the clearest case of the Constitution graft: the machinery is 1935 and '
             'the control is 1950. Section 93 of the 1935 Act let a Governor suspend the '
             'province\u2019s constitution on his own certificate; Article 356 keeps the '
             'suspension but makes it a Proclamation by the President, laid before Parliament, '
             'with a time limit. Same crisis, different author. When you are asked whether the '
             'Constitution is colonial, this figure is the answer: the power survived, the '
             'discretion did not.')
    return ('Emergency: three crises, one machinery, a new author', svg,
            'Sections 93 and 102 survive as Articles 356 and 352. What changed is who may '
            'pull the lever and who must ratify it.')


def ch01_mp():
    svg, _ = F.timeline(
        [(1861, 'Central Provinces created, with Nagpur as its capital', 'green'),
         (1903, 'Berar leased from the Nizam and united with the Central Provinces', 'amber'),
         (1923, 'Flag Satyagraha at Jabalpur; the movement spreads to Nagpur', 'indigo'),
         (1930, 'Jungle Satyagraha in Betul and Seoni against forest law', 'indigo'),
         (1931, 'Charan Paduka firing, Chhatarpur, the province\u2019s own Jallianwala', 'crimson'),
         (1936, 'Nagpur High Court established by Letters Patent', 'gold'),
         (1937, 'Congress ministry takes office under provincial autonomy', 'green'),
         (1950, 'The province is renamed Madhya Pradesh', 'gold'),
         (1956, 'States Reorganisation: Bhopal the capital, Jabalpur the High Court', 'crimson')],
        'Madhya Pradesh before it was Madhya Pradesh, 1861 to 1956',
        'Nine dated beats from the creation of the Central Provinces in 1861 to the state of '
        '1956, showing that the state\u2019s ancestry is both a British province and a group '
        'of princely states.',
        note='Two histories meet in this state. The Central Provinces were a British province '
             'of the 1935 scheme, with a Governor, a ministry from 1937 and a High Court from '
             '1936; Madhya Bharat, Vindhya Pradesh and Bhopal were princely India, which '
             'joined by Instrument of Accession after paramountcy lapsed in 1947. The States '
             'Reorganisation Act 1956 merged them under Article 3 and put the capital at '
             'Bhopal. That is why the state\u2019s formation day is a constitutional event and '
             'not merely an administrative one.')
    return ('Madhya Pradesh: a British province and a group of princely states, 1861 to 1956', svg,
            'The state has two ancestries, and both are constitutional: a province of 1935 and '
            'units that acceded in 1947\u201349.')


FIGS = {
    'ch01-machine': ch01_machine,
    'ch01-1773': ch01_1773,
    'ch01-charter': ch01_charter,
    'ch01-dyarchy': ch01_dyarchy,
    'ch01-1935': ch01_1935,
    'ch01-lists': ch01_lists,
    'ch01-transfer': ch01_transfer,
    'ch01-services': ch01_services,
    'ch01-money': ch01_money,
    'ch01-emergency': ch01_emergency,
    'ch01-mp': ch01_mp,
}


# ---------------------------------------------------------------- scenes
FACTS = {
    '01-I1': 'After Buxar the Company takes the diwani of Bengal, Bihar and Orissa '
             '(1765): revenue and civil justice pass to a trading corporation, and '
             'it becomes a government.',
    '01-I2': 'The Revolt of 1857 destroys the Company\u2019s claim to govern: a '
             'corporate body that cannot rely on its own army cannot be trusted '
             'with a country.',
    '01-I3': 'Jallianwala Bagh, 13 April 1919: the same year\u2019s reforms offered '
             'dyarchy, and the massacre emptied the offer of credit.',
    '01-I4': 'Three Round Table Conferences, 1930\u201332, follow the Simon report; '
             'their conclusions reach the 1935 Act only through a British White '
             'Paper and a Joint Select Committee.',
    '01-I5': 'The partition of Bengal in 1905 produced the Swadeshi and boycott '
             'movement, the first mass agitation, and the prelude to separate '
             'electorates in 1909.',
    '01-I6': 'The Simon Commission of 1927 had seven members and not one Indian; '
             'the boycott gave the national movement its first constitution-drafting '
             'exercise, the Nehru Report.',
    '01-I7': 'The Poona Pact, 1932: separate electorates for the Depressed Classes '
             'are replaced by reserved seats inside the Hindu joint electorate, '
             'the device Articles 330 and 332 still use.',
    '01-I11': 'The Cossijurah standoff, 1779: the Supreme Court issues writs against revenue '
              'collectors, and the Governor-General answers with sepoys. Parliament settles the '
              'conflict in 1781 by exempting official acts and revenue from the Court.',
    '01-I8': 'The Flag Satyagraha at Jabalpur, March 1923: the arrest of satyagrahis for '
             'hoisting the national flag over the Town Hall turned a municipal dispute into a '
             'provincial agitation that spread to Nagpur, Madhya Pradesh\u2019s own entry '
             'in the national movement.',
    '01-I9': 'The settlement of 1765 at Allahabad: the emperor grants the diwani of Bengal, '
             'Bihar and Orissa to the Company, which takes the revenue and leaves the '
             'responsibility for order with the Nawab, power without accountability.',
    '01-I10': 'The Simla deputation of 1906 asks the Viceroy for separate representation; the '
              'Act of 1909 concedes it, and representation by community enters Indian statute '
              'for the first time.',
    '08b-I1': 'The Constituent Assembly, 1946\u201349: 389 members at the start, '
              'one vote each, and the text drafted in eleven sessions.',
    '08b-I2': 'Article 15(4) and the queue: preferential treatment needs a '
              'reasonable classification, not a preference for one group as such.',
    '08b-I3': 'Article 21 in court: the claim, the State\u2019s objection, the '
              'textual answer, and the case that changes the position.',
    '08b-I4': 'Amendment and basic structure: Article 368 can change the text, '
              'not the identity of the Constitution.',
}


def scene_html(sid, number='', prefix='assets/'):
    """<figure> for a generated illustration, captioned with the fact it shows.

    `prefix` is the path to the assets folder from the page being built: the
    notes pages sit at the site root, the book pages sit one level down in
    book/, so the book passes '../assets/'.
    """
    imgdir = os.path.join(HERE, '..', 'polity', 'assets', 'img')
    files = sorted(os.listdir(imgdir)) if os.path.isdir(imgdir) else []
    hits = [f for f in files if f.lower().startswith(sid.lower())
            and f.endswith(('.webp', '.png'))]
    if not hits:
        return ''
    key = sid.split('-')[0]
    scenes = {x[0].upper(): x for x in E.SCENES.get(key, [])}
    title = scenes.get(sid.upper(), ('', sid, ''))[1]
    fact = FACTS.get(sid.upper(), '')
    num = f'<span class="fignum">{number}</span>' if number else ''
    return ('<figure class="fig scene">'
            f'<img src="{prefix}img/{hits[0]}" alt="{esc(title)}" loading="lazy">'
            f'<figcaption>{num}<b>{esc(title)}</b>'
            f'<span class="what">{fact}</span></figcaption></figure>')


def esc(t):
    return (t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def figure_html(name, number=''):
    fn = FIGS.get(name)
    if not fn:
        return f'<!-- missing figure {name} -->'
    title, svg, caption = fn()
    num = f'<span class="fignum">{number}</span>' if number else ''
    return ('<figure class="fig">' + svg +
            f'<figcaption>{num}<b>{title}</b>. {caption}</figcaption></figure>')


# ------------------------------------------------- chapter 01, the categories
def ch01_rungmap():
    """The staircase: which crisis lifted the country to which rung."""
    steps = [
        ('L0', '1765', 'Company rule'),
        ('L1', '1858', 'Crown rule'),
        ('L2', '1861', 'Presence'),
        ('L3', '1892', 'Voice'),
        ('L4', '1919', 'Dyarchy'),
        ('L5', '1937', 'Autonomy'),
        ('L6', '1947', 'Dominion'),
        ('L7', '1950', 'Republic'),
    ]
    risers = {0: '1857', 4: 'the war', 5: 'Simon', 6: 'the war'}
    x0, y0, sw, sh = 54, 96, (F.W - 108) / 8.0, 38
    body = []
    for i, (code, year, name) in enumerate(steps):
        x = x0 + i * sw
        y = y0 + 300 - i * 34
        tone = 'green' if i >= 6 else ('indigo' if i >= 4 else 'amber')
        body.append(F.rect(x + 2, y, sw - 4, sh, F.TINT[tone], F.C[tone], 5, sw=1.2))
        body.append(F.text(x + 9, y + 16, f'{code} · {year}', 11.4, F.C[tone], True))
        body.append(F.text(x + 9, y + 31, name, 11.0, F.INK))
        if i in risers:
            body.append(F.line(x + sw / 2, y - 2, x + sw / 2, y - 30,
                               F.MUTE, 1.4, arrow=True))
            body.append(F.text(x + sw / 2 + 5, y - 14, risers[i], 11.0, F.MUTE))
    body.append(F.line(x0, y0 + 358, F.W - 54, y0 + 358, F.MUTE, 1.5, arrow=True))
    body.append(F.text(F.W - 56, y0 + 376, 'time, 1765 to 1950', 11.2, F.MUTE,
                       True, 'end'))
    svg = F.frame(y0 + 392, '\n'.join(body),
                  'Each rung was climbed after a crisis, never before one',
                  'A staircase of eight rungs from Company rule in 1765 to the republic in '
                  '1950, with the crisis named on the risers that lifted the country from '
                  'one rung to the next.')
    return ('The ladder, and what stood under each rung', svg,
            'No Act moved the country two rungs at once, and no rung was climbed without a '
            'crisis underneath it. Read the risers rather than the steps: they are the '
            'causes, and they are what a mains answer is asking for.')


def ch01_pillarheat():
    """Which of the six pillars moved in which instrument, as a heat strip."""
    acts = ['1773', '1781', '1784', '1786', '1793', '1813', '1833', '1853',
            '1858', '1861', '1892', '1909', '1919', '1935', '1947']
    # 0 nothing, 1 modified, 2 created, 3 abolished  (read from the pillar tables)
    P = {
        'Trade':            [1, 0, 0, 0, 1, 1, 3, 0, 0, 0, 0, 0, 0, 0, 0],
        'London control':   [1, 0, 2, 0, 1, 0, 1, 1, 3, 0, 0, 1, 1, 1, 2],
        'Administration':   [2, 1, 1, 1, 1, 0, 1, 1, 2, 1, 0, 1, 1, 1, 1],
        'Central house':    [1, 1, 0, 1, 1, 0, 2, 1, 3, 1, 1, 1, 2, 1, 3],
        'Provincial house': [0, 0, 1, 0, 1, 0, 1, 0, 0, 2, 1, 1, 1, 1, 0],
        'Revenue, courts':  [1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1],
    }
    colr = {0: ('#eeeae0', '#c9c2b2'), 1: (F.C['amber'], F.C['amber']),
            2: (F.C['green'], F.C['green']), 3: (F.C['crimson'], F.C['crimson'])}
    left, top, cw, ch = 176, 118, (F.W - 176 - 60) / len(acts), 40
    body = []
    for j, act in enumerate(acts):
        if j % 2 == 0 or act in ('1935', '1947'):
            body.append(F.text(left + j * cw + cw / 2, top - 12, act, 11.2, F.MUTE,
                               True, 'middle'))
    for i, (name, row) in enumerate(P.items()):
        y = top + i * ch
        body.append(F.text(left - 14, y + 26, name, 12.0, F.INK, True, 'end'))
        for j, v in enumerate(row):
            fill, stroke = colr[v]
            body.append(F.rect(left + j * cw + 2, y + 4, cw - 4, ch - 8, fill, stroke,
                               3, sw=1.0))
    body.append(F.text(left, top + 6 * ch + 26,
                       'grey nothing · amber modified · green created · red abolished',
                       11.4, F.MUTE))
    body.append(F.line(left, top + 6 * ch + 40, F.W - 60, top + 6 * ch + 40,
                       F.MUTE, 1.4, arrow=True))
    body.append(F.text(F.W - 60, top + 6 * ch + 58, 'fifteen instruments, in order',
                       11.2, F.MUTE, True, 'end'))
    svg = F.frame(top + 6 * ch + 74, '\n'.join(body),
                  'Six categories, fifteen instruments, one glance',
                  'A grid of six categories of government against fifteen instruments from '
                  '1773 to 1947, each cell showing whether that category was left unchanged, '
                  'modified, created or abolished by that instrument.')
    return ('What moved, and what did not, in every instrument', svg,
            'The empty cells are the finding. Trade stops moving after 1833, the provincial '
            'house is created in 1861 and barely touched for seventy years, and the central '
            'house is rebuilt in 1833, 1858 and 1947.')


def ch01_legisize():
    """The size of the central legislature, and how much of it was elected."""
    rows = [('1773, the Governor-General\'s council', 5, 0),
            ('1853, the legislative council', 12, 0),
            ('1909, the Imperial Legislative Council', 60, 32),
            ('1919, Assembly and Council of State', 205, 108)]
    top, rw = 96, 48
    mx = 205
    left, right = 300, F.W - 130
    body = [F.line(left, top - 22, left, top + rw * len(rows) + 4, F.MUTE, 1.4)]
    for i, (label, total, elected) in enumerate(rows):
        y = top + i * rw
        body.append(F.text(left - 14, y + 24, label, 11.6, F.INK, False, 'end'))
        bw = (right - left) * total / mx
        body.append(F.rect(left + 2, y + 6, bw, 26, '#ddd7c8', F.RULE, 3, sw=1))
        if elected:
            ew = (right - left) * elected / mx
            body.append(F.rect(left + 2, y + 6, ew, 26, F.C['green'], F.C['green'], 3, sw=0))
        body.append(F.text(left + bw + 10, y + 25, f'{total:,}', 11.4, F.MUTE, True))
    body.append(F.line(left, top + rw * len(rows) + 22, right + 26,
                       top + rw * len(rows) + 22, F.MUTE, 1.4, arrow=True))
    body.append(F.text(right + 26, top + rw * len(rows) + 42, 'seats in the chamber',
                       11.0, F.MUTE, True, 'end'))
    body.append(F.rect(left + 2, top + rw * len(rows) + 56, 14, 10, F.C['green'],
                       F.C['green'], 2, sw=0))
    body.append(F.text(left + 24, top + rw * len(rows) + 66,
                       'elected, non-official, or Indian', 11.0, F.MUTE))
    svg = F.frame(top + rw * len(rows) + 86, '\n'.join(body),
                  'Bigger rooms, and who was allowed to fill them',
                  'Six bars showing the number of seats in the central legislature at six '
                  'dates from 1773 to 1935, with the elected or Indian share shaded, so that '
                  'the growth of the chamber can be compared with the growth of the vote.')
    return ('The room grew before the vote did', svg,
            'Between 1773 and 1919 the chamber went from five seats to two hundred and five, '
            'but the shaded share, the part that was elected or Indian, appears only after '
            '1909. Size is not power, which is why the sixty seats of 1909 matter more than '
            'they look.')


# the figures defined above, registered after their definitions
FIGS.update({'ch01-rungmap': ch01_rungmap,
             'ch01-pillarheat': ch01_pillarheat,
             'ch01-legisize': ch01_legisize})


def ch01_crowntrack():
    """When each category reached the state it held in 1950."""
    rows = [('Provincial legislature', 1937, 'autonomy in force'),
            ('Trade and revenue', 1935, 'RBI, provincial revenue'),
            ('Sovereignty', 1947, 'Independence Act'),
            ('Administration', 1947, 'Viceroy abolished'),
            ('Central legislature', 1947, 'sovereign Assembly'),
            ('Rights and courts', 1950, 'Part III, Supreme Court')]
    left, right = 300, F.W - 110
    top, rw = 96, 46
    y0, y1 = 1858, 1950

    def X(year):
        return left + (right - left) * (year - y0) / (y1 - y0)
    body = [F.line(left, top - 20, left, top + rw * len(rows), F.MUTE, 1.4)]
    for yr in (1858, 1885, 1909, 1919, 1935):
        x = X(yr)
        body.append(F.line(x, top - 20, x, top + rw * len(rows), F.RULE, 1.0, dash='3 4'))
        body.append(F.text(x, top - 26, str(yr), 11.0, F.MUTE, False, 'middle'))
    for i, (name, year, what) in enumerate(rows):
        y = top + i * rw
        body.append(F.text(left - 14, y + 22, name, 11.6, F.INK, True, 'end'))
        body.append(F.rect(left, y + 10, X(year) - left, 18, F.TINT['indigo'],
                           F.C['indigo'], 3, sw=1))
        body.append(f'<circle cx="{X(year):.1f}" cy="{y + 19}" r="6" fill="{F.C["green"]}" '
                    f'stroke="{F.PAPER}" stroke-width="2"/>')
        body.append(F.text(X(year) + 10, y + 23, str(year), 11.4, F.C['green'], True))
    body.append(F.line(left, top + rw * len(rows) + 16, right + 20,
                       top + rw * len(rows) + 16, F.MUTE, 1.4, arrow=True))
    body.append(F.text(right + 20, top + rw * len(rows) + 36,
                       'year the category reached its 1950 state', 11.0, F.MUTE,
                       True, 'end'))
    svg = F.frame(top + rw * len(rows) + 52, '\n'.join(body),
                  'Categories did not finish together',
                  'Six bars, one for each category of government, running from 1858 to the '
                  'year in which that category reached the state it held in 1950, showing '
                  'that provincial autonomy finished first and sovereignty last.')
    return ('Which category finished when, 1858 to 1950', svg,
            'Provincial government was settled by 1937, revenue and the currency by 1935, and '
            'sovereignty and the central legislature only in 1947. Rights arrived last of all, '
            'and not from the British statute book.')


FIGS.update({'ch01-crowntrack': ch01_crowntrack})


# ------------------------------------------------- events, as causes to laws
def ch01_1857():
    svg, _ = F.cascade([
        ('1600 to 1856', 'Doctrine of lapse and annexation',
         'Satara, Jhansi, Nagpur and Awadh taken in eight years; pensions cut and princes '
         'told they would be the last of their line.', 'amber'),
        ('Jan 1857', 'The cartridge and the rumour',
         'New Enfield cartridges, greased and to be bitten, and a rumour of forced conversion '
         'that runs through the Bengal army.', 'crimson'),
        ('10 May 1857', 'Meerut, then Delhi',
         'The garrison rises, marches to Delhi and proclaims the aged Mughal emperor; the '
         'revolt reaches Kanpur, Lucknow, Jhansi and the central Indian stations.', 'crimson'),
        ('1857 to 1858', 'Suppression, and a reckoning',
         'The Company retakes the cities, and the question in London stops being how to '
         'reform the Company and becomes whether it should exist.', 'indigo'),
        ('2 Aug 1858', 'The Government of India Act',
         'The Company is abolished, the Crown assumes sovereignty, a Secretary of State sits '
         'in the Cabinet, and the administration in India is left exactly as it was.',
         'green'),
    ], 'From a cartridge to a statute in eighteen months',
        'A five stage chain from the annexations of 1848 to 1856 through the cartridge of '
        'January 1857 and the rising at Meerut to the suppression and the Act of 1858, with '
        'the reason each stage followed marked on the arrow.',
        note='The Act of 1858 answered a question about sovereignty, not about government. '
             'That is why the machine in India did not change on the day the sovereign did.')
    return ('Why 1857 produced the Act of 1858, and not a better government', svg,
            'Every stage is dated and each arrow is a cause. The last card is the only one that '
            'is a law, and it is the smallest step in the picture.')


def ch01_congress():
    svg, _ = F.cascade([
        ('1885', 'Seventy two men at Bombay',
         'The Indian National Congress meets for the first time, asking for councils with '
         'elected members and the right to discuss the budget.', 'amber'),
        ('1885 to 1892', 'The same demand, seven times',
         'A resolution every year, a deputation every season, and a Government that answers '
         'by enlarging the councils without giving them power.', 'indigo'),
        ('1892', 'The Councils Act',
         'Additional members raised to sixteen, at least half non-official, questions and a '
         'budget discussion allowed, the word election carefully avoided.', 'green'),
        ('1892 to 1909', 'Voice without power',
         'The member can speak and cannot vote out a government; the gap becomes the '
         'grievance that produces the demand for swaraj.', 'crimson'),
    ], 'A demand, seven petitions, and the smallest possible answer',
        'A four stage chain from the first Congress session of 1885 through seven years of '
        'petitions to the Councils Act of 1892 and the grievance it left, showing that the '
        'Act answered the form of the demand and not its substance.')
    return ('What the Congress of 1885 actually produced', svg,
            'The 1892 Act is the first law in this chapter that exists because somebody asked '
            'for it. It gave the asking and withheld the power.')


def ch01_rowlatt():
    svg, _ = F.cascade([
        ('1919', 'The Rowlatt Act',
         'Detention without trial extended in peacetime, passed over the opposition of every '
         'elected Indian member of the Imperial Council.', 'crimson'),
        ('6 Apr 1919', 'The hartal',
         'Gandhi calls a general strike; Punjab answers, and the administration reads it as '
         'a conspiracy.', 'amber'),
        ('13 Apr 1919', 'Jallianwala Bagh',
         'Dyer fires on an unassembled crowd in a walled enclosure at Amritsar; the official '
         'figure is 379 dead.', 'crimson'),
        ('1920', 'Non-cooperation',
         'The Congress adopts non-violent non-cooperation; the Hunter Committee is boycotted '
         'and the moral case against the Raj becomes a mass programme.', 'indigo'),
        ('1921 to 1927', 'The Act works, the promise does not',
         'Dyarchy is set up; a commission is promised for 1929 and appointed in 1927, with no '
         'Indian on it.', 'green'),
    ], 'How a detention law produced a mass movement',
        'A five stage chain from the Rowlatt Act of 1919 through the hartal and the firing at '
        'Jallianwala Bagh to non-cooperation and the appointment of the Simon Commission, '
        'showing how an emergency statute created the politics that undid it.')
    return ('The shortest route from a statute to a movement', svg,
            'Rowlatt is the clearest case in the chapter of a law creating its own opposition. '
            'The Act survived, the argument for it did not.')


def ch01_quit():
    svg, _ = F.cascade([
        ('Mar 1942', 'Cripps arrives',
         'Dominion status after the war and a right for provinces to stay out; the Congress '
         'calls it a post-dated cheque, the League calls it a trap.', 'amber'),
        ('8 Aug 1942', 'Quit India',
         'The Congress demands immediate withdrawal; the leadership is jailed within a day '
         'and the movement runs without them.', 'crimson'),
        ('1943 to 1945', 'The war ends, the Raj cannot hold',
         'The Bengal famine, the INA trials and the mutinies of 1946 convince London that '
         'the Indian army can no longer be relied on.', 'indigo'),
        ('Mar 1946', 'The Cabinet Mission',
         'Three ministers arrive with a plan for a three tier union; the League accepts and '
         'then rejects, and the plan collapses into Direct Action.', 'indigo'),
        ('3 Jun 1947', 'The transfer of power',
         'Two dominions, a boundary commission, and a Constituent Assembly that becomes '
         'sovereign.', 'green'),
    ], 'From a mission that failed to a dominion in five years',
        'A five stage chain from the Cripps mission of 1942 through Quit India, the end of the '
        'war and the Cabinet Mission to the transfer of power in 1947, with the reason for '
        'each shift on the arrow.')
    return ('1942 to 1947: five stages, each one narrower than the last', svg,
            'The British did not concede in 1947 because the argument was won. They conceded '
            'because the instrument of coercion had stopped working.')


FIGS.update({'ch01-1857': ch01_1857, 'ch01-congress': ch01_congress,
             'ch01-rowlatt': ch01_rowlatt, 'ch01-quit': ch01_quit})


def ch01_lifespan():
    """How long each settlement lasted before the next Act replaced it."""
    svg, _ = F.bars(
        'How long each settlement lasted', 'years on the statute book before the next Act',
        [('Regulating Act 1773', 8, 'crimson'), ('Pitt\u2019s Act 1784', 9, 'crimson'),
         ('Charter Act 1793', 20, 'amber'),
         ('Councils Act 1861', 31, 'indigo'), ('Act of 1919', 16, 'indigo'),
         ('Act of 1935', 12, 'green'), ('Independence Act 1947', 3, 'green')],
        'years on the statute book before replacement, seven of the fourteen instruments',
        'A bar chart of seven colonial statutes showing the years each remained in force '
        'before the next Act replaced it: 1773 eight years, 1784 nine, 1793 twenty, 1861 '
        'thirty one, 1919 sixteen, 1935 twelve and 1947 three.',
        note='Two facts fall out of the shape. The settlements of the reforming era lasted '
             'about twenty years each, which is one charter renewal, so the Company legislated '
             'in rhythm with its own monopoly. And the last settlement lasted three years, '
             'because it was overtaken by a question it had not been written to answer.')
    return ('The rhythm of colonial legislation', svg,
            'Twenty years is one charter renewal, and the chart shows it. The Acts of the '
            'Company era were written to a commercial calendar, not a political one.')


def ch01_peasant():
    svg, _ = F.cascade([
        ('1859', 'Indigo, Bengal',
         'Ryots refuse to sow indigo on the best land at prices fixed by the planter; the '
         'refusal is organised village by village.', 'amber'),
        ('1860', 'The Commission, and the order',
         'The Indigo Commission reports, and a notification of November 1860 declares that '
         'no ryot can be compelled to grow indigo.', 'green'),
        ('1873', 'Pabna, East Bengal',
         'An agrarian league in Yusufshahi pargana answers illegal rent enhancement with a '
         'rent strike and a litigation fund.', 'indigo'),
        ('1875', 'The Deccan',
         'At Supa in Poona district the bonds and account books of the moneylender are burnt, '
         'and the Commission that follows reports on debt.', 'crimson'),
        ('1879 and 1885', 'Two statutes',
         'The Deccan Agriculturists\u2019 Relief Act 1879 restricts imprisonment for debt, '
         'and the Bengal Tenancy Act 1885 strengthens occupancy rights.', 'green'),
    ], 'Three village disputes, two statutes, and a habit of asking',
        'A five stage chain from the indigo refusal of 1859 through the Commission of 1860, '
        'the Pabna rent strike of 1873 and the Deccan riots of 1875 to the Deccan '
        'Agriculturists\u2019 Relief Act of 1879 and the Bengal Tenancy Act of 1885.')
    return ('The pressure that never reached Westminster', svg,
            'None of these movements asked for a constitution. Each asked for one clause, and '
            'each got it, which is why the Crown had to legislate for a countryside it never '
            'consulted.')


def ch01_movement():
    svg, _ = F.timeline([
        (1805, 'Regulation XII imposes a pilgrim tax at Puri; the Company collects at the '
               'temple gate', 'crimson'),
        (1840, 'Act X of 1840 abolishes the pilgrim tax at Puri, Gaya and Allahabad; '
               'collection stops on 3 May', 'green'),
        (1855, 'Santhal hool against zamindars and moneylenders in the Rajmahal hills',
         'crimson'),
        (1859, 'Indigo refusal in Bengal; the Indigo Commission follows in 1860', 'amber'),
        (1875, 'Deccan riots at Supa; the Relief Act follows in 1879', 'amber'),
        (1885, 'Bengal Tenancy Act answers the Pabna leagues of 1873', 'green'),
        (1924, 'Vaikom satyagraha opens the roads around a Travancore temple; the '
               'satyagraha ends in 1925', 'indigo'),
        (1936, 'Temple Entry Proclamation in Travancore, 12 November', 'green'),
    ], 'What the countryside and the temple gate asked for, 1805 to 1936',
        'A vertical timeline of eight agitations and the measures that followed them, from '
        'the pilgrim tax of 1805 and its abolition in 1840 through the Santhal, indigo and '
        'Deccan risings to the Vaikom satyagraha of 1924 and the Temple Entry Proclamation '
        'of 1936.',)
    return ('Eight demands the statutes had to answer', svg,
            'Read the dates in pairs: almost every measure arrives within five years of the '
            'disturbance it answers, and never in the same year.')


FIGS.update({'ch01-lifespan': ch01_lifespan, 'ch01-peasant': ch01_peasant,
             'ch01-movement': ch01_movement})
