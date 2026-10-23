#!/usr/bin/env python3
"""Every figure in the course, generated from data, in one registry.

Chapter source files carry a token where a figure belongs:

    <!--FIG:ch01-machine-->     a diagram, drawn by figkit
    <!--SCENE:01-i1-->          a generated illustration, with its fact caption
    <!--STORY:ch01-transfer-->  a staged figure, revealed step by step

`build_polity.py` resolves the tokens, so the prose stays readable in `src/`
and no SVG is ever hand-maintained. Each figure is a small function returning
(title, svg, caption) — the caption states the point, and the note inside the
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
             'answerable to a body sitting in Calcutta — which is exactly what the Act did, '
             'and why it created a council rather than a phone line.')
    return ('The Company machine, 1772 — and why distance was the problem', svg,
            'Three presidencies, each answerable only to London, six to nine months away. '
            'Every provision of 1773 follows from this single fact.')


def ch01_1773():
    svg, _ = F.flow(
        [('Governor-General of Bengal — Warren Hastings', 'indigo'),
         ('Council of four — decision by majority', 'crimson'),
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
    return ('1773: one office, one council, one court — and two collisions built in', svg,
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
        [('TRANSFERRED — ministers answerable to the council',
          ['education, public health', 'local self-government, agriculture', 'no control of the purse'],
          'green'),
         ('RESERVED — the Governor and his executive council',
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
             'knew — that responsibility without money is not responsibility.')
    return ('Dyarchy: responsibility on one side of the fork, money on the other', svg,
            'The transferred list carried the credit and the reserved list carried the cash. '
            'That is why the experiment was abandoned, not the principle of responsibility.')


def ch01_1935():
    svg, _ = F.delta(
        ('1919 — dyarchy', [
            ('Provincial subjects split in two', 'gold'),
            ('Ministers own education, not finance', 'gold'),
            ('Governor keeps reserved subjects', 'gold'),
            ('Bicameral centre; direct election begins', 'gold')]),
        ('1935 — provincial autonomy', [
            ('Dyarchy abolished in the provinces', 'green'),
            ('The province gets one list of 54 subjects', 'green'),
            ('Ministers answerable to the legislature', 'green'),
            ('Dyarchy moves to the Centre — never used', 'green')]),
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
            'What 1919 withheld, 1935 conceded — at the level where it could be withdrawn.')


def ch01_lists():
    svg, _ = F.tree(
        ('The three lists, 1935', 'indigo'),
        [('FEDERAL — 59 items',
          ['defence, foreign affairs, currency', '59 items \u2192 97 in the Union List'],
          'crimson'),
         ('PROVINCIAL — 54 items',
          ['police, education, public health', '54 items \u2192 66 in the State List'],
          'green'),
         ('CONCURRENT — 36 items',
          ['criminal law, marriage and divorce', '36 items \u2192 47 in the Concurrent List'],
          'amber')],
        'The three lists, and their afterlife',
        'One root box branches into the federal list of fifty-nine items, the provincial list '
        'of fifty-four and the concurrent list of thirty-six, each with examples; the three '
        'become Schedules Seven, Eight and Nine of the 1950 Constitution.',
        note='This is the single most consequential page in the chapter. The 1935 lists survive '
             'into the 1950 Constitution as the Seventh, Eighth and Ninth Schedules almost '
             'unchanged, and the same logic — a federal list, a state list, a shared list, and '
             'residuary power held at the centre — is Article 246 read with Article 248. The '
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
          'questions \u2014 with no vote at the end of either', 'gold'),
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
           '1950: Financial Emergency \u2014 never proclaimed'], 'gold')],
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
         (1931, 'Charan Paduka firing, Chhatarpur \u2014 the province\u2019s own Jallianwala', 'crimson'),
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
             'movement \u2014 the first mass agitation, and the prelude to separate '
             'electorates in 1909.',
    '01-I6': 'The Simon Commission of 1927 had seven members and not one Indian; '
             'the boycott gave the national movement its first constitution-drafting '
             'exercise, the Nehru Report.',
    '01-I7': 'The Poona Pact, 1932: separate electorates for the Depressed Classes '
             'are replaced by reserved seats inside the Hindu joint electorate \u2014 '
             'the device Articles 330 and 332 still use.',
    '01-I11': 'The Cossijurah standoff, 1779: the Supreme Court issues writs against revenue '
              'collectors, and the Governor-General answers with sepoys. Parliament settles the '
              'conflict in 1781 by exempting official acts and revenue from the Court.',
    '01-I8': 'The Flag Satyagraha at Jabalpur, March 1923: the arrest of satyagrahis for '
             'hoisting the national flag over the Town Hall turned a municipal dispute into a '
             'provincial agitation that spread to Nagpur \u2014 Madhya Pradesh\u2019s own entry '
             'in the national movement.',
    '01-I9': 'The settlement of 1765 at Allahabad: the emperor grants the diwani of Bengal, '
             'Bihar and Orissa to the Company, which takes the revenue and leaves the '
             'responsibility for order with the Nawab \u2014 power without accountability.',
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
            f'<figcaption>{num}<b>{title}</b> — {caption}</figcaption></figure>')
