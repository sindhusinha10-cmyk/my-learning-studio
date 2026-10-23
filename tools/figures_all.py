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
          ['defence, foreign affairs, currency', 'residuary powers sat with the Viceroy'],
          'crimson'),
         ('PROVINCIAL — 54 items',
          ['police, education, public health', 'land revenue, local government'],
          'green'),
         ('CONCURRENT — 36 items',
          ['criminal law, marriage and divorce', 'civil procedure, weights and measures'],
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


FIGS = {
    'ch01-machine': ch01_machine,
    'ch01-1773': ch01_1773,
    'ch01-charter': ch01_charter,
    'ch01-dyarchy': ch01_dyarchy,
    'ch01-1935': ch01_1935,
    'ch01-lists': ch01_lists,
    'ch01-transfer': ch01_transfer,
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
    '08b-I1': 'The Constituent Assembly, 1946\u201349: 389 members at the start, '
              'one vote each, and the text drafted in eleven sessions.',
    '08b-I2': 'Article 15(4) and the queue: preferential treatment needs a '
              'reasonable classification, not a preference for one group as such.',
    '08b-I3': 'Article 21 in court: the claim, the State\u2019s objection, the '
              'textual answer, and the case that changes the position.',
    '08b-I4': 'Amendment and basic structure: Article 368 can change the text, '
              'not the identity of the Constitution.',
}


def scene_html(sid, number=''):
    """<figure> for a generated illustration, captioned with the fact it shows."""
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
            f'<img src="assets/img/{hits[0]}" alt="{esc(title)}" loading="lazy">'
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
