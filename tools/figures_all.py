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
        ('Province, 1919 to 1937\n(a Governor at the top)', 'indigo'),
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
    """Six transfers of function, each with what it moved and what it left alone."""
    svg, _ = F.ladder(
        [(1765, 'The Diwani of Bengal',
          'Revenue and civil justice pass to the Company, so a trading body now collects the '
          'taxes and tries the suits that its own trade creates. What it left alone: the '
          'Nawab keeps a title without a treasury.', 'amber'),
         (1773, 'Parliament takes a hand',
          'The Regulating Act creates a Governor-General and a council, and makes the Court of '
          'Directors report to the ministry. What it left alone: the Company keeps both trade '
          'and government.', 'indigo'),
         (1784, "Pitt divides the Company",
          'The Board of Control takes war, revenue and diplomacy, and the Directors keep '
          'patronage. What it left alone: the men who governed India were still chosen by the '
          'body that traded with it.', 'green'),
         (1813, 'The monopoly goes',
          'Trade is opened to all British subjects, a lakh is set aside for education, and the '
          'charter is renewed with a clause on missionaries. What it left alone: no Indian '
          'enters any office by right.', 'gold'),
         (1858, 'The Crown takes the government',
          'The Company is abolished, a Secretary of State answers to Parliament, and the '
          'Governor-General becomes a Viceroy. What it left alone: every office remained '
          'official and every council nominated.', 'crimson'),
         (1861, 'Indians enter the councils',
          'Nomination brings Indians into law-making, which runs through 1892, 1909 and 1919 '
          'until ministers hold portfolios. What it left alone: the executive answered to the '
          'Viceroy, not to the chamber that debated it.', 'indigo')],
        'How power actually moved, one function at a time',
        'Six transfers from 1765 to 1919, each naming the function that changed hands and the '
        'part of the machinery the Act deliberately left where it was.',
        note='No single Act transferred power. Each crisis moved one function and left the rest '
             'where it was, which is why the period has to be read as a sequence and not as a '
             'list. The sequence also explains 1947: by then the Crown held everything, so '
             'independence could be done with a single transfer rather than twenty, and the '
             'only question left was who would inherit the whole machine.')
    svg = _plate(svg)
    return ('The transfer of power, one function at a time', svg,
            '1765 to 1919 in six moves, each with the function that moved and the part of the '
            'machinery that stayed where it was.')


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
         (1950, 'Constitutional guarantee', 'Articles 315 to 323 give the Union and every '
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
    # A plate, not a figure: each rung carries the date, the change and the clause that
    # proves it, and the band below draws the conclusion from all five.
    svg = _plate(svg)
    return ('The civil service, 1773 to 1950: patronage, promise, examination, statute', svg,
            'Every rung moves the power of appointment further from the executive. '
            'Article 311 is the last rung: a civil servant can be dismissed only after inquiry.')


def ch01_money():
    svg, _ = F.ladder(
        [(1861, 'A voice, no purse', 'nominated members; the budget is the executive\u2019s, and '
          'the official majority decides', 'crimson'),
         (1892, 'Discussion, no decision', 'the councils discuss the budget and ask questions, '
          'with no vote at the end', 'gold'),
         (1909, 'Resolutions, still no vote', 'budget resolutions become possible; the official '
          'majority at the Centre remains', 'amber'),
         (1919, 'Provincial budgets separated', 'the province votes its demands; finance is '
          'reserved, and the Governor may certify', 'indigo'),
         (1935, 'The province owns its purse', 'provincial autonomy: the ministry answers for the '
          'whole budget, subject to safeguards', 'green'),
         (1950, 'The article of the purse', 'Articles 112 to 117: no expenditure without a vote; '
          'a Money Bill starts in the House', 'green')],
        'The power of the purse, 1861 to 1950',
        'Six rungs from a council that could only speak to a House that must vote before a '
        'rupee is spent.',
        note='A council that can talk is not a legislature: each rung is the point at which '
             'talking became voting on money.')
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
        [(1861, 'Central Provinces created, capital Nagpur', 'green'),
         (1903, 'Berar leased from the Nizam and united with it', 'amber'),
         (1923, 'Flag Satyagraha at Jabalpur', 'indigo'),
         (1930, 'Jungle Satyagraha in Betul and Seoni', 'indigo'),
         (1931, 'Charan Paduka firing, Chhatarpur', 'crimson'),
         (1936, 'Nagpur High Court by Letters Patent', 'gold'),
         (1937, 'Congress ministry under provincial autonomy', 'green'),
         (1950, 'The province is renamed Madhya Pradesh', 'gold'),
         (1956, 'Bhopal the capital, Jabalpur the High Court', 'crimson')],
        'Madhya Pradesh before it was Madhya Pradesh, 1861 to 1956',
        'Nine dated beats from the creation of the Central Provinces in 1861 to the state of '
        '1956, showing that the ancestry is both a province and a group of princely states.',
        note='Two histories meet here: a British province of the 1935 scheme, and princely '
             'units that acceded in 1947 to 1949 and were merged by the Act of 1956.')
    return ('Madhya Pradesh: a British province and a group of princely states, 1861 to 1956', svg,
            'The state has two ancestries, and both are constitutional: a province of 1935 and '
            'units that acceded in 1947 to 1949.')



def ch01_tribal():
    svg, _ = F.ladder(
        [(1855, 'A district outside the law', 'Act XXXVII removes the Santhal '
          'Parganas from the general regulations and places them under a deputy '
          'commissioner', 'crimson'),
         (1874, 'A schedule of such districts', 'The Scheduled Districts Act '
          'collects them, and a district can be taken out of the ordinary law by '
          'notification', 'amber'),
         (1935, 'Excluded and partially excluded', 'Sections 91 and 92: no Act '
          'applies unless the Governor directs, and he may make regulations that '
          'amend an Act', 'gold'),
         (1947, 'Two sub-committees', 'Thakkar for the provinces, Bordoloi for '
          'Assam; they report jointly on 25 August 1947', 'indigo'),
         (1950, 'Article 244, two Schedules', 'The special area is kept and the '
          'discretion is removed: a regulation now needs the assent of the '
          'President', 'green'),
         (1996, 'PESA: the gram sabha', 'Part IX is extended to scheduled areas, '
          'and the village assembly becomes the nucleus of governance there', 'green'),
         (2006, 'Forest rights recognised', 'The Act of 2006 carries the '
          'reasoning of the tenancy statutes to land held under forest law', 'crimson')],
        'From a rising to a Schedule, 1855 to 2006',
        'Seven statutes from the non-regulation district of 1855 to the Forest '
        'Rights Act of 2006, showing that the Constitution kept the special area '
        'and removed the discretion.',
        note='The instruments move from removing a district out of the ordinary '
             'law to admitting the village assembly into it: the direction of the '
             'line is the argument.')
    return ('From a rising to a Schedule: the statutes of 1855, 1874, 1935 and 1950',
            svg,
            'The same line runs from a non-regulation district to the Fifth '
            'Schedule: the special area survives 1950, the Governor\u2019s '
            'discretion does not.')



def ch01_actors1773():
    """The seven parties to the bargain of 1773, in one plate.

    Every claim here is either in the chapter's own text or in the record of the
    two committees of 1772. The plate answers one question: who wanted what, and
    which of the answers is still in the Constitution.
    """
    cards = [
        ('Lord North', 'Prime Minister, First Lord of the Treasury',
         'Moved the Regulating Bill on 18 May 1773, and carried it with the loan.',
         'The office of Governor-General, and the first statute by which Parliament '
         'governed the Company.', 'indigo'),
        ('General John Burgoyne', 'Chair, Select Committee of 1772',
         'His committee heard the evidence on private trade and presents, and he '
         'attacked Clive in the Commons in May 1773.',
         'The finding that a corporation cannot audit itself.', 'crimson'),
        ('The Secret Committee', 'Committee of Secrecy of the Commons, 1772',
         'Examined the Company\u2019s books in secret, and the debt it reported became '
         'the condition of the loan.',
         'The requirement that the accounts be laid before the Treasury.', 'gold'),
        ('George III', 'The Crown',
         'The ministry acted with his support, and the loan was granted only on '
         'condition that Parliament regulate.',
         'The principle that territorial revenue answers to the Crown, which '
         'becomes 1858.', 'slate'),
        ('Robert Clive', 'Governor of Bengal, 1765',
         'Obtained the diwani, and defended a fortune of 234,000 pounds in the '
         'Commons in May 1773.',
         'Nothing: the Act forbade the private trade that had produced the fortune.',
         'amber'),
        ('Warren Hastings', 'Governor of Bengal, first Governor-General',
         'Governed from 1772 with a council of four that could outvote him, and '
         'was outvoted.',
         'The deadlock, answered by the Amending Act of 1781.', 'crimson'),
        ('The Court of Directors', 'Twenty four men, elected by the Proprietors',
         'Held the patronage of every appointment to India, and lost part of it.',
         'The Act of 1773: correspondence on revenue and war laid before the Treasury.',
         'green'),
        ('Not in the room', 'The revenue payer of Bengal, Bihar and Orissa',
         'No Indian was consulted in 1772 or 1773, and no Indian sat in any council '
         'until 1861.',
         'The silence is the finding: the first Indian member was nominated in 1861, '
         'eighty eight years later.', 'slate'),
    ]
    x0, gap, cols = 40, 14, 4
    cw = (F.W - 2 * x0 - gap * (cols - 1)) / cols
    body = []
    y = 74
    banner_h = 40
    body.append(F.rect(x0, y, F.W - 2 * x0, banner_h, F.TINT['indigo'], F.C['indigo'], 7))
    body.append(F.text(x0 + 14, y + 17, 'The bargain', 11, F.C['indigo'], True))
    body.append(F.text(x0 + 14, y + 32,
                       'The Company asks Parliament for a loan in 1772. Parliament grants 1.4 '
                       'million pounds in 1773 on one condition: that it regulate.',
                       11.8, F.INK))
    banner_y = y
    y += banner_h + 20
    rows = [cards[:4], cards[4:8]]
    for r, row in enumerate(rows):
        # a card is as tall as the tallest in its row
        heights = []
        for _ in row:
            pass
        cy = y
        for i, (name, office, act, legacy, tone) in enumerate(row):
            x = x0 + i * (cw + gap)
            act_lines = F.wrap(act, 11.2, cw - 24)
            leg_lines = F.wrap(legacy, 11.0, cw - 24)
            ch = 30 + 20 + len(act_lines) * 15 + 12 + 18 + len(leg_lines) * 14 + 16
            heights.append(ch)
        ch = max(heights)
        for i, (name, office, act, legacy, tone) in enumerate(row):
            x = x0 + i * (cw + gap)
            body.append(F.rect(x, cy, cw, ch, 'white', F.C[tone], 7, sw=1.2))
            body.append(F.rect(x, cy, cw, 5, F.C[tone], F.C[tone], 2, sw=0))
            body.append(F.text(x + 12, cy + 26, name, 12.6, F.C[tone], True))
            op, _ = F.para(x + 12, cy + 44, office, 11.0, cw - 24, F.MUTE)
            body.append(op)
            off_h = 14 * len(F.wrap(office, 11.0, cw - 24))
            act_h = 15 * len(F.wrap(act, 11.0, cw - 24))
            pp, n1 = F.para(x + 12, cy + 46 + off_h, act, 11.0, cw - 24, F.INK, leading=1.32)
            body.append(pp)
            ly = cy + 46 + off_h + act_h + 8
            body.append(F.rect(x + 8, ly - 12, cw - 16,
                               16 + 14 * len(F.wrap(legacy, 11.0, cw - 24)),
                               F.TINT[tone], F.TINT[tone], 5, sw=0))
            lp, _ = F.para(x + 12, ly + 2, legacy, 11.0, cw - 24, F.MUTE, leading=1.3)
            body.append(lp)
        if r == 0:
            first_row_y = cy
        y = cy + ch + 16
    # the spine: the loan produced the committees, and the committees produced the Act
    sx = 20
    body.append(F.line(sx, banner_y + banner_h / 2, sx, y - 26, F.RULE, 1.4))
    body.append(F.line(sx, banner_y + banner_h / 2, x0 - 6, banner_y + banner_h / 2,
                       F.RULE, 1.4, arrow=True))
    body.append(F.line(sx, first_row_y + 40, x0 - 6, first_row_y + 40, F.RULE, 1.4, arrow=True))
    body.append(F.line(sx, first_row_y + ch + 36, x0 - 6, first_row_y + ch + 36, F.RULE, 1.4,
                       arrow=True))
    svg = F.frame(y + 8, '\n'.join(body),
                  'The bargain of 1773: seven parties in the room, and who was not',
                  'Eight cards, one for each party to the Regulating Act: Lord North, General '
                  'Burgoyne, the Secret Committee, George III, Robert Clive, Warren Hastings and '
                  'the Court of Directors, and the revenue payer who was not consulted, each '
                  'with its office, its part in 1772 and 1773, and the provision that survives in '
                  'the Constitution.',
                  note='The statute was the price of the loan: the money is in the first line, and '
                       'the whole of the rest of it is government.',
                  plate=True)
    return ('The bargain of 1773: the loan, the two committees, and what each party obtained',
            svg,
            'A corporation that cannot audit itself asks Parliament for money, and pays for it '
            'with sovereignty. Every card names one of the seven parties to that exchange.')



def ch01_london():
    """The London end of the Company, drawn as a building with people in it.

    The figures are silhouettes, not portraits: the point is the office and not
    the man. A tricorn marks a proprietor, a long wig marks a director, and the
    twelve directors behind the table and the twelve chair backs in front of it
    let the number twenty four be counted rather than read in a caption.
    """
    T, R = F.TINT, F.C
    PAPER, INK, MUTE = F.PAPER, F.INK, F.MUTE

    def person(x, base, h, tone, kind='plain', op=1.0):
        c = R[tone]
        r = h * 0.105
        hy = base - h + r
        out = [f'<path d="M{x - h*0.115:.1f} {base - h*0.74:.1f} '
               f'Q{x:.1f} {base - h*0.86:.1f} {x + h*0.115:.1f} {base - h*0.74:.1f} '
               f'L{x + h*0.155:.1f} {base:.1f} L{x - h*0.155:.1f} {base:.1f} Z" '
               f'fill="{c}" opacity="{op}"/>',
               f'<circle cx="{x:.1f}" cy="{hy:.1f}" r="{r:.1f}" fill="{PAPER}" '
               f'stroke="{c}" stroke-width="1.4" opacity="{op}"/>']
        if kind == 'hat':
            out.append(f'<path d="M{x - r*1.9:.1f} {hy - r*0.7:.1f} L{x:.1f} {hy - r*2.5:.1f} '
                       f'L{x + r*1.9:.1f} {hy - r*0.7:.1f} Z" fill="{c}" opacity="{op}"/>')
            out.append(f'<line x1="{x - r*2.1:.1f}" y1="{hy - r*0.7:.1f}" x2="{x + r*2.1:.1f}" '
                       f'y2="{hy - r*0.7:.1f}" stroke="{c}" stroke-width="1.5" opacity="{op}"/>')
        elif kind == 'wig':
            out.append(f'<path d="M{x - r*1.5:.1f} {hy + r*0.4:.1f} '
                       f'Q{x - r*1.7:.1f} {hy - r*1.6:.1f} {x:.1f} {hy - r*1.5:.1f} '
                       f'Q{x + r*1.7:.1f} {hy - r*1.6:.1f} {x + r*1.5:.1f} {hy + r*0.4:.1f}" '
                       f'fill="none" stroke="{c}" stroke-width="2" opacity="{op}"/>')
        elif kind == 'band':
            out.append(f'<line x1="{x - r*0.5:.1f}" y1="{base - h*0.68:.1f}" '
                       f'x2="{x - r*0.7:.1f}" y2="{base - h*0.46:.1f}" stroke="{PAPER}" stroke-width="2"/>')
            out.append(f'<line x1="{x + r*0.5:.1f}" y1="{base - h*0.68:.1f}" '
                       f'x2="{x + r*0.7:.1f}" y2="{base - h*0.46:.1f}" stroke="{PAPER}" stroke-width="2"/>')
        elif kind == 'back':
            out = [f'<rect x="{x - h*0.15:.1f}" y="{base - h*0.50:.1f}" width="{h*0.30:.1f}" '
                   f'height="{h*0.50:.1f}" rx="{h*0.05:.1f}" fill="{c}" opacity="{op*0.5}"/>',
                   f'<circle cx="{x:.1f}" cy="{base - h*0.64:.1f}" r="{r*0.92:.1f}" '
                   f'fill="{c}" opacity="{op*0.75}"/>']
        return out

    b = []
    # ---------------------------------------------------------------- panels
    b.append(F.rect(270, 66, 480, 124, T['crimson'], R['crimson'], 8))
    b.append(F.rect(270, 280, 480, 220, T['indigo'], R['indigo'], 8))
    b.append(F.rect(270, 594, 480, 172, T['gold'], R['gold'], 8))
    b.append(F.rect(780, 280, 172, 220, T['green'], R['green'], 8))

    # -------------------------------------------------------- A · Parliament
    b.append(F.text(288, 90, 'PARLIAMENT, AT WESTMINSTER', 11.5, R['crimson'], True))
    b.append(f'<rect x="288" y="152" width="230" height="8" rx="2" fill="{R["slate"]}" opacity="0.45"/>')
    for i, x in enumerate((306, 342, 378, 414, 450)):
        b += person(x, 152, 40, 'crimson', 'band')
    b.append(f'<rect x="552" y="112" width="30" height="34" rx="2" fill="{PAPER}" stroke="{R["crimson"]}" stroke-width="1.4"/>')
    b.append(f'<line x1="558" y1="121" x2="576" y2="121" stroke="{R["crimson"]}" stroke-width="1.2"/>')
    b.append(f'<line x1="558" y1="129" x2="576" y2="129" stroke="{R["crimson"]}" stroke-width="1.2"/>')
    b.append(f'<line x1="558" y1="137" x2="570" y2="137" stroke="{R["crimson"]}" stroke-width="1.2"/>')
    b.append(F.text(590, 120, 'the charter', 11, R['crimson'], True))
    b.append(F.text(590, 136, 'renewable, and on', 11, MUTE))
    b.append(F.text(590, 150, 'terms it could set', 11, MUTE))
    b.append(F.text(288, 178, 'It licensed; it did not direct. That is the whole of its power until 1773.', 11, INK))

    # --------------------------------------------------- B · Court of Directors
    b.append(F.text(288, 304, 'COURT OF DIRECTORS', 11.5, R['indigo'], True))
    b.append(F.text(288, 320, 'twenty four men, elected by the proprietors', 11.2, MUTE))
    b.append(f'<rect x="316" y="382" width="400" height="9" rx="3" fill="{R["slate"]}" opacity="0.5"/>')
    b.append(f'<line x1="336" y1="391" x2="336" y2="414" stroke="{R["slate"]}" stroke-width="3" opacity="0.45"/>')
    b.append(f'<line x1="696" y1="391" x2="696" y2="414" stroke="{R["slate"]}" stroke-width="3" opacity="0.45"/>')
    for i in range(12):
        b += person(320 + i * 33, 382, 50, 'indigo', 'wig')
    for i in range(12):
        b += person(320 + i * 33, 432, 40, 'indigo', 'back', op=0.85)
    b.append(F.text(316, 470, 'They appoint the governors and decide war, alliance and peace.', 11.2, INK))
    b.append(F.text(316, 486, 'They hold the patronage of every writership and cadetship.', 11.2, INK))
    # the bracket that makes the number countable
    b.append(f'<path d="M300 340 q-10 0 -10 12 l0 50 q0 12 -10 12 q10 0 10 12 l0 50 q0 12 10 12" '
             f'fill="none" stroke="{R["indigo"]}" stroke-width="1.6"/>')
    b.append(F.text(276, 414, '24', 15, R['indigo'], True, anchor='end'))

    # -------------------------------------------------- C · Court of Proprietors
    b.append(F.text(288, 618, 'COURT OF PROPRIETORS', 11.5, R['gold'], True))
    b.append(F.text(288, 635, 'the general body of stockholders, who elected the directors', 11.2, MUTE))
    for i in range(16):
        b += person(300 + i * 27, 700, 50 if i % 2 == 0 else 45,
                    'gold' if i % 2 == 0 else 'amber', 'hat')
    b.append(F.text(300, 730, 'One vote to a holder of stock above the property qualification, in proportion', 11.2, INK))
    b.append(F.text(300, 746, 'to stock. An office worth money bought a vote, and a vote protected the office.', 11.2, INK))

    # ------------------------------------------------------------ D · India
    b.append(F.text(798, 304, 'INDIA', 11.5, R['green'], True))
    b.append(F.text(798, 320, 'no office filled', 11, MUTE))
    b.append(F.text(798, 334, 'from India', 11, MUTE))
    for i, (nm, sub) in enumerate((('Bengal', 'Governor and council'),
                                   ('Bombay', 'answers to London'),
                                   ('Madras', 'answers to London'))):
        y = 358 + i * 44
        b.append(F.rect(796, y - 18, 140, 36, PAPER, R['green'], 5, sw=1))
        b.append(F.text(806, y - 2, nm, 12, INK, True))
        b.append(F.text(806, y + 12, sub, 11, MUTE))
    # the note under the column is wrapped to the column, because printed as one
    # line it reached past the right edge and the canvas was widened to hold it
    pp, _n = F.para(798, 486, 'No Indian holds any office.', 11, 132, MUTE)
    b.append(pp)

    # ------------------------------------------------------ the four connectors
    def drop(x, y1, y2, tone, dash=None):
        return [F.line(x, y1, x, y2, R[tone], 1.7, dash=dash, arrow=True)]

    def label(y, text, tone, dash=None, x=30, w=200):
        out = [F.rect(x, y, w, 40, PAPER, R[tone], 5, sw=1, dash=dash)]
        for i, ln in enumerate(F.wrap(text, 11, w - 16)):
            out.append(F.text(x + 8, y + 16 + i * 13, ln, 11, R[tone], True))
        return out

    b += drop(246, 190, 276, 'crimson', dash='5 4')          # charter
    b += label(213, 'grants the charter, and may refuse to renew it', 'crimson', dash='5 4')
    b += drop(742, 594, 506, 'indigo')                        # election, upward
    b.append(F.rect(632, 522, 108, 56, PAPER, R['indigo'], 5, sw=1))
    for i, ln in enumerate(('elects, one vote', 'to a holder of', 'stock')):
        b.append(F.text(640, 540 + i * 14, ln, 11, R['indigo'], True))
    b += drop(258, 500, 590, 'crimson', dash='5 4')            # override, downward
    b += label(544, 'may reverse any decision of the directors', 'crimson', dash='5 4')
    b.append(F.line(752, 390, 776, 390, R['green'], 1.7, arrow=True))

    b.append(F.rect(30, 618, 200, 74, T['crimson'], R['crimson'], 6, sw=1))
    b.append(F.text(40, 640, 'The clause Pitt removed', 11, R['crimson'], True))
    b.append(F.text(40, 654, 'in 1784', 11, R['crimson'], True))
    b.append(F.text(40, 672, 'The proprietors could', 11, MUTE))
    b.append(F.text(40, 684, 'reverse the directors,', 11, MUTE))

    svg = F.frame(806, '\n'.join(b),
                  'London, 1772: the Company as a small parliament',
                  'Three tiers of the East India Company in London. The proprietors elect the twenty '
                  'four directors and may reverse them; Parliament grants the charter; the directors '
                  'appoint every office in India.',
                  note='Read the arrows as directions of authority. The proprietors elect the directors '
                       'and may reverse them; Parliament grants the charter, and a charter can be '
                       'refused; the directors appoint and instruct India. Every statute in this chapter '
                       'is an attempt to cut one of these arrows.')
    return ('London, 1772: the proprietors, the twenty four directors, Parliament and India',
            svg,
            'The proprietors elect the twenty four directors, who appoint every office in India; '
            'Parliament holds the charter; and the clause that Pitt\u2019s Act of 1784 removed is the '
            'power of the proprietors to reverse the directors.')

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
    'ch01-tribal': ch01_tribal,
    'ch01-actors1773': ch01_actors1773,
    'ch01-london': ch01_london,
}


# ---------------------------------------------------------------- scenes
FACTS = {
    '01-P01-TILKA-MANJHI': 'Tilka Manjhi, a Paharia leader of the Rajmahal hills whom the records also call Jabra Paharia, kills Augustus Cleveland, the Company officer at Bhagalpur, with an arrow in 1784. Reconstruction.',
    '01-P02-COSSIJURAH': "A sheriff's party from the Supreme Court at Calcutta, with a writ against Raja Nandakumar's estate at Cossijurah, is met by sepoys of the Company under Warren Hastings, Governor-General of Bengal. The standoff produced the Amending Act of 1781. Reconstruction.",
    '01-P03-ASSEMBLY-FIRST-SITTING': 'The Constituent Assembly of India meets for the first time in the Constitution Hall at New Delhi on 9 December 1946. Dr Sachchidananda Sinha, the oldest member, presided; Dr Rajendra Prasad was elected chairman on 11 December. Reconstruction.',
    '01-P04-BUXAR': "The Company's army under Major Hector Munro defeats the combined forces of Mir Qasim, Nawab of Bengal, Shuja ud Daula, Nawab of Awadh, and Shah Alam II, the Mughal emperor, at Buxar on 22 October 1764. The diwani of 1765 follows. Reconstruction.",
    '01-P05-TROOPS-AND-VILLAGERS': 'Company troops break up a village resistance in the Rajmahal country. The Santhal hul of 1855 was put down by force, and the inquiry that followed produced Act XXXVII of 1855, the first non-regulation district. Reconstruction.',
    '01-P06-CHARAN-PADUKA': 'On Makar Sankranti a crowd gathers at the Charan Paduka ground of Singhpur in Chhatarpur, a princely state of Bundelkhand, against the taxes of the state. Fisher, the political agent for Bundelkhand, orders firing. The official account gives twenty one dead. Reconstruction.',
    '01-P07-ASSEMBLY-ADOPTION': 'The Constituent Assembly adopts the Constitution on 26 November 1949, with Dr Rajendra Prasad in the chair and Dr B. R. Ambedkar, chairman of the Drafting Committee, on the floor. It came into force on 26 January 1950. Reconstruction.',
    '01-P08-SIMLA-DEPUTATION': 'A delegation of thirty five Muslim notables led by Sir Aga Khan waits on Lord Minto, Viceroy, at Simla on 1 October 1906, and asks for separate electorates. The demand is written into the Indian Councils Act of 1909. Reconstruction.',
    '01-P09-SIMON-COMMISSION': 'Sir John Simon, chairman of the Statutory Commission, arrives at a railway station in 1928 to a crowd carrying black flags. Every member of the commission was British, and no party cooperated with it. Reconstruction.',
    '01-P10-ALLAHABAD-1765': 'Shah Alam II, the Mughal emperor, seated in his camp at Allahabad, grants the diwani of Bengal, Bihar and Orissa to the East India Company by a farman of 12 August 1765. Robert Clive, Governor of Bengal, receives it, and the nizamat is retained by the Nawab for a payment. Reconstruction.',
    '01-P11-HOARE-COMMITTEE': 'A Joint Select Committee of both Houses sits under the chairmanship of the Marquess of Linlithgow, with Sir Samuel Hoare, Secretary of State for India, to consider the White Paper of 1933. Its report precedes the Government of India Act of 1935. Reconstruction.',
    '01-P12-INDIAN-MEMBERS': 'The Indian Councils Act of 1861 permitted the Governor-General to nominate Indians to his legislative council. The first were nominated in 1862, the beginning of a presence with no power to refuse anything. Reconstruction.',
    '01-P13-NANDAKUMAR': 'Sir Elijah Impey, first Chief Justice of the Supreme Court at Calcutta, presides over the trial of Maharaja Nandakumar for forgery in 1775. The trial is the event that produced the Amending Act of 1781. Reconstruction.',
    '01-P14-KARACHI-1931': 'The Congress session at Karachi in March 1931 ratifies the Gandhi-Irwin Pact and adopts a resolution on fundamental rights, with Sardar Vallabhbhai Patel, the Congress president, and Jawaharlal Nehru on the platform. Reconstruction.',
    '01-P15-CRIPPS': 'Sir Stafford Cripps, Lord Privy Seal, meets Indian leaders in 1942 with an offer of dominion status after the war. Maulana Abul Kalam Azad, Congress president, Jawaharlal Nehru and M. K. Gandhi are at the table. The offer failed on the question of who could refuse to join. Reconstruction.',
    '01-P16-CORNWALLIS': 'Lord Cornwallis, Governor-General, presides over his council. The Act of 1786 gave him the power to override that council, the first statutory override in Indian government and the ancestor of Article 356 in form if not in purpose. Reconstruction.',
    '01-P17-MACAULAY-PENAL-CODE': "Thomas Babington Macaulay, the first Law Member of the Governor-General's council, drafts the Indian Penal Code. The first Law Commission sat from 1834, the Code was submitted in 1837, and it was enacted in 1860. Reconstruction.",
    '01-P18-BIRSA-MUNDA': 'Birsa Munda, a Munda leader of Chota Nagpur, led the Ulgulan, the rising that broke out in December 1899 and was broken at Dombari hill on 9 January 1900. He was taken in the Jamkopai forest on 3 February 1900 and died in the jail at Ranchi on 9 June 1900. Reconstruction.',
    '01-P19-SELECT-COMMITTEE': "General John Burgoyne, chairman of the Select Committee of the House of Commons, examines the Company's servants on private trade and presents in 1772. The evidence produced the Regulating Act of 1773. Reconstruction.",
    '01-P20-SHANKAR-SHAH': "Shankar Shah, the Gond ruler of Jabalpur, and his son Raghunath Shah raised the standard in the Mahakoshal country in 1857 and were executed by being blown from guns. Their deaths are among the events that ended the Company's claim to govern. Reconstruction.",
    '01-P21-COMMUNAL-AWARD-TALKS': 'Negotiations in 1932 over the Communal Award of 16 August, which gave separate electorates to the Depressed Classes. M. K. Gandhi, in the Yerwada jail, resisted it by fast, and the result was the Poona Pact. Reconstruction.',
    '01-P22-INDIGO': "Ryots in Nadia and elsewhere in Bengal decline to sow indigo at the planter's price in 1859. The refusal was organised village by village, the Indigo Commission reported in 1860, and no ryot could afterwards be compelled to grow it. Reconstruction.",
    '01-P23-HOUSE-OF-LORDS': "Peers in the House of Lords debate Fox's India Bill in December 1783. The bill, which would have transferred the Company's territories to seven Crown commissioners, was defeated on 17 December 1783 by 95 votes to 76, and the ministry was dismissed the next day, when Pitt took office. Reconstruction.",
    '01-P24-CABINET-MISSION': 'The Cabinet Mission of 1946, with Lord Pethick-Lawrence, Secretary of State for India, Sir Stafford Cripps and A. V. Alexander at the table, negotiates with Indian leaders the plan that produced the Constituent Assembly. Reconstruction.',
    '01-P25-POONA-PACT': 'M. K. Gandhi and Dr B. R. Ambedkar negotiate the Poona Pact in September 1932, which replaced separate electorates for the Depressed Classes with reserved seats inside a joint electorate, and became the model for Articles 330 and 332. Reconstruction.',
    '01-P26-NORTH-1773': "Lord North, Prime Minister and First Lord of the Treasury, moves the Regulating Bill in the Commons on 18 May 1773. It carried the loan of 1.4 million pounds and the first statutory regulation of the Company's Indian government. Reconstruction.",
    '01-P27-ILBERT-BILL': 'A protest meeting against the Ilbert Bill of 1883, which would have allowed Indian magistrates to try European offenders. The agitation against it is the first organised defence of racial privilege, and it produced the counter-mobilisation of the Congress two years later. Reconstruction.',
    '01-P28-FLAG-SATYAGRAHA': 'Satyagrahis hoist the national flag over the Victoria Town Hall at Jabalpur on 18 March 1923, against the order of the district magistrate. The police pulled it down, the Congress members of the municipality resigned, and the agitation moved to Nagpur under Sardar Vallabhbhai Patel. Reconstruction.',
    '01-P29-BHAGNADIH': 'Sidhu and Kanhu Murmu, with their brothers Chand and Bhairav, declare the Santhal hul at Bhognadih (also written Bhagnadih) in the Rajmahal hills on 30 June 1855. The rising produced Act XXXVII of 1855 and the Santhal Parganas. Reconstruction.',
    '01-P30-1935-BILL': 'Sir Samuel Hoare, Secretary of State for India, presents the Government of India Bill in the Commons in 1935. It became the Act that gave the provinces autonomy, three lists and a Federal Court, and the Constitution of 1950 took its machinery. Reconstruction.',
    '01-P31-JALLIANWALA': 'A crowd enclosed in the Jallianwala Bagh at Amritsar on 13 April 1919 is fired on by troops under Brigadier General R. E. H. Dyer. The massacre emptied the reforms of 1919 of their credit. Reconstruction.',
    '01-P32-REVENUE-AND-FAMINE': 'A revenue officer collects in the Bengal countryside while the famine of 1769 and 1770 kills about a third of the province. The Company held the diwani and had no duty to relieve, which is the case for the Regulating Act of 1773. Reconstruction.',
    '01-P33-BETUL': 'Villagers of the Satpura forests resist the forest law in the jungle satyagraha of 1930, at Ghodadongri in Betul under the Korku leader Ganjan Singh Korku, and at Turia in Seoni. The demand was for fuel, fodder and produce from land the village had always used. Reconstruction.',

    '01-I1': 'After Buxar the Company takes the diwani of Bengal, Bihar and Orissa '
             '(1765): revenue and civil justice pass to a trading corporation, and '
             'it becomes a government.',
    '01-I2': 'The Revolt of 1857 destroys the Company\u2019s claim to govern: a '
             'corporate body that cannot rely on its own army cannot be trusted '
             'with a country.',
    '01-I3': 'Jallianwala Bagh, 13 April 1919: the same year\u2019s reforms offered '
             'dyarchy, and the massacre emptied the offer of credit.',
    '01-I4': 'Three Round Table Conferences, 1930 to 32, follow the Simon report; '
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
    '08b-I1': 'The Constituent Assembly, 1946 to 1949: 389 members at the start, '
              'one vote each, and the text drafted in eleven sessions.',
    '08b-I2': 'Article 15(4) and the queue: preferential treatment needs a '
              'reasonable classification, not a preference for one group as such.',
    '08b-I3': 'Article 21 in court: the claim, the State\u2019s objection, the '
              'textual answer, and the case that changes the position.',
    '08b-I4': 'Amendment and basic structure: Article 368 can change the text, '
              'not the identity of the Constitution.',
}



# The three caption clauses, verbatim, from the completion brief. A picture that does not
# say what kind of picture it is invites the reader to trust it as a photograph. Every
# image figure carries one of these, and the build refuses a figure that carries none.
SCENE_KIND = {}    # scene id to 'drawn', 'photograph' or 'generated'

CLAUSE = {
    'drawn': 'Drawn by this course from public domain geodata.',
    'photograph': 'Photograph: {archive}, {licence}.',
    'generated': 'Reconstruction: an illustration, not a photograph; details indicative.',
}


def clause(kind='generated', **kw):
    return CLAUSE[kind].format(**kw) if kw else CLAUSE[kind]


# Where the facts in a scene caption are carried. A reconstruction is not a
# source: the drawing was made for the page, so every date, name and number the
# caption states has to be checkable somewhere else, and this is that line. A
# scene with no entry prints no source line, which is what a picture still in
# the ledger as `held` looks like.
SCENE_SOURCE = {
    '01-P04-BUXAR':
        'Source: the commanders, the date of 22 October 1764 and the numbers are '
        'carried at station 1.1 of this chapter, and the diwani of 1765 at station 1.3.',
    '01-P32-REVENUE-AND-FAMINE':
        'Source: the revenue demand and the famine of 1769 and 1770 are carried at '
        'station 1.2 of this chapter.',
    '01-I9':
        'Source: the settlement of 1765, the parties to it and the farman of 12 August '
        '1765 are carried at station 1.3 of this chapter.',
    '01-P10-ALLAHABAD-1765':
        'Source: the farman of 12 August 1765, the parties and the nizamat are carried '
        'at station 1.3 of this chapter.',
    '01-P08-SIMLA-DEPUTATION':
        'Source: the delegation of 1 October 1906, its leader and its demand are carried '
        'at station 1.22 of this chapter.',
    '01-P31-JALLIANWALA':
        'Source: the gathering of 13 April 1919 and the firing are carried at station '
        '1.23 of this chapter.',
    '01-P07-ASSEMBLY-ADOPTION':
        'Source: the adoption of 26 November 1949 and the coming into force on 26 January '
        '1950 are carried at station 1.27 of this chapter.',
}


def _img_attrs(path, prefix):
    """src, alt placeholder, width, height and lazy loading for one image file."""
    import imgdim
    dim = imgdim.size(os.path.join(HERE, '..', 'polity', 'assets', 'img', path))
    dims = f' width="{dim[0]}" height="{dim[1]}"' if dim else ''
    return f'src="{prefix}img/{path}"{dims} loading="lazy"'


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
    # the kind of picture, in the clause the brief fixes word for word; a generated scene is
    # atmosphere and says so, so that no reader takes it for a photograph of the event
    kind = SCENE_KIND.get(sid.upper(), 'generated')
    src = SCENE_SOURCE.get(sid.upper(), '')
    src = f'<span class="source">{src}</span>' if src else ''
    return (f'<figure class="fig scene" data-slug="scene-{sid.lower()}">'
            f'<img {_img_attrs(hits[0], prefix)} alt="{esc(title)}">'
            f'<figcaption>{num}<b>{esc(title)}</b>'
            f'<span class="what">{fact}</span>'
            f'<span class="kind">{clause(kind)}</span>'
            f'{src}</figcaption></figure>')


def _plate(svg):
    """Stamp a drawing as a plate, once. The layouts stamp themselves, so this
    has to be idempotent or the root element gets the attribute twice and the
    SVG stops being well formed."""
    if 'data-kind="plate"' in svg:
        return svg
    return svg.replace('<svg ', '<svg data-kind="plate" ', 1)


def esc(t):
    return (t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


# Which numbered item of a chapter's visual plan each drawing answers. The plan
# table in polity/work/NN/05-visuals.md is the promise; this map is the receipt.
# A key may answer more than one item when one drawing carries both claims.
PLAN = {
    'ch01-story-survival': ['01-S1'],
    'ch01-machine': ['01-D1'],
    'ch01-tl-part1': ['01-D1b', '01-D1c'],
    'ch01-tl-part2': ['01-D2c'],
    'ch01-tl-part3': ['01-D3c'],
    'ch01-tl-part4': ['01-D4c'],
    'ch01-tl-1935': ['01-D3'],
    'ch01-tl-1947': ['01-D4'],
    'ch01-simon': ['01-D2', '01-D2b'],
    'ch01-holdpower': ['01-D4b'],
    'ch01-ipo': ['01-D0'],
}


# Figures that carry a linear transcript in the page. The transcript is a page
# obligation, not a drawing one: a reader who cannot see the drawing needs the
# drawing's own text in running order, and nothing in the tree used to check that
# a figure which promises one actually has one. The marker goes on the <figure>
# so the check can find the promise, and tools/check_transcripts.py fails the
# page when the promise is not kept.
NEEDS_TRANSCRIPT = {'ch09-cases', 'ch09-routes-fork',
                   'ch09-twoquestions', 'ch09-preamble2024', 'ch09-paperlists',
                   'ch09-mpamend', 'ch09-windows', 'ch09-card', 'ch09-features',
                   'ch12-clocks', 'ch12-schedule2', 'ch12-card',
                   'ch02-1946', 'ch02-twobodies', 'ch02-purpose', 'ch02-hindi',
                   'ch02-whowrote', 'ch02-mp',
                   'ch03b-electorate', 'ch03b-lawyers', 'ch03b-165'}


def figure_html(name, number='', bare=False):
    """The figure markup. `bare` prints the drawing and no caption.

    It exists for the drill lists, where the list item already carries the label and
    the order of the strokes: a twelfth copy of the same caption under a twelfth
    thumbnail is the repetition the auditor counts, and the caption is printed in
    full in the BY HAND block of the station that owns the sketch.
    """
    fn = FIGS.get(name)
    if not fn:
        return f'<!-- missing figure {name} -->'
    title, svg, caption = fn()
    # a drawing written on a wider grid keeps its canvas instead of being clipped
    svg = F.fit_canvas(svg)
    plan = ' '.join(PLAN.get(name, []))
    attr = f' data-plan="{plan}"' if plan else ''
    if name in NEEDS_TRANSCRIPT:
        attr += ' data-transcript="required"'
    cls = F.frame_class(svg)
    if bare:
        return (f'<figure class="{cls} bare" data-slug="{name}"{attr}>'
                + svg + '</figure>')
    num = f'<span class="fignum">{number}</span>' if number else ''
    return (f'<figure class="{cls}" data-slug="{name}"{attr}>' + svg +
            f'<figcaption>{num}<b>{title}</b>. {caption}</figcaption></figure>')


# ------------------------------------------------- chapter 01, the categories
def ch01_rungmap():
    """Eight rungs: the test that defines each, the dates it held, and its price."""
    rungs = [
        ('L0', 'Company rule', '1765 to 1858',
         'Sovereignty sits in a chartered corporation. No Indian holds any office by right, '
         'and the Company both trades and governs.', 'the Diwani of Bengal, 1765', 'amber'),
        ('L1', 'Crown rule, no Indians', '1858 to 1861',
         'Sovereignty passes to the Crown. Every office and every seat is official, and the '
         'Secretary of State answers to Parliament.', 'the Revolt of 1857', 'indigo'),
        ('L2', 'Presence', '1861 to 1892',
         'Indians enter the legislature by nomination, with the right to sit, speak and hold '
         'no power to refuse anything.', 'the policy of association', 'green'),
        ('L3', 'Voice', '1892 to 1919',
         'The budget can be discussed, questions can be asked, and electorates exist, while '
         'the executive still answers to nobody in India.', 'the demand for discussion', 'gold'),
        ('L4', 'Partial responsibility', '1919 to 1937',
         'Elected ministers hold the transferred subjects in the provinces. The centre is '
         'untouched, and the governor may override.', 'the demand for responsibility, and a war',
         'crimson'),
        ('L5', 'Provincial autonomy', '1937 to 1947',
         'The province is responsible to its own legislature. The centre is reserved, and the '
         'federation of 1935 never forms.', 'a report nobody in India would testify to',
         'indigo'),
        ('L6', 'Dominion', '1947 to 1950',
         'Responsibility arrives at the centre, sovereignty still sits with the Crown, and the '
         'constitution is still not written by Indians.', 'a war, a fleet and a mission',
         'green'),
        ('L7', 'Republic', '1950 onward',
         'Sovereignty sits with the people, and the constitution is made by an elected Indian '
         'assembly that could have written anything.', 'an assembly', 'crimson'),
    ]
    left, top = 46.0, 92.0
    bandh = 30.0
    name_w, test_x, test_w = 158.0, 292.0, 396.0
    body = [F.text(left, top - 4, 'THE RUNG', 11, F.MUTE, True),
            F.text(test_x, top - 4, 'THE TEST THAT DEFINES IT', 11, F.MUTE, True),
            F.text(706, top - 4, 'THE DATES IT HELD', 11, F.MUTE, True)]
    y = top + 10
    for i, (code, name, dates, test, price, tone) in enumerate(rungs):
        nlines = F.wrap(name, 11.6, name_w, bold=True)
        tlines = F.wrap(test, 11.3, test_w)
        rowh = 20 + max(len(nlines) * 14, len(tlines) * 14.6) + 14
        body.append(F.rect(left, y, F.W - 92, rowh - 6, F.TINT[tone], F.C[tone], 6, sw=1.2))
        body.append(F.text(left + 10, y + 20, code, 14, F.C[tone], True))
        for j, ln in enumerate(nlines):
            body.append(F.text(left + 46, y + 20 + j * 14, ln, 11.6, F.INK, True))
        for j, ln in enumerate(tlines):
            body.append(F.text(test_x, y + 20 + j * 14.6, ln, 11.3, F.INK))
        body.append(F.text(706, y + 20, dates, 11.4, F.C[tone], True))
        y += rowh
        if price and i < len(rungs) - 1:
            body.append(F.line(left + 6, y + 2, left + 6, y + bandh - 8, F.C['gold'], 1.6,
                               arrow=True))
            body.append(F.text(left + 16, y + bandh / 2 + 2,
                               f'climbed here, on this alone: {price}', 11.2, F.C['gold'],
                               True))
            body.append(F.line(left + 6, y + bandh - 6, F.W - 52, y + bandh - 6, F.RULE, 1.0,
                               dash='3 4'))
            y += bandh
    svg = F.frame(y + 34 - 26 + 26, '\n'.join(body),
                  'Each rung was climbed after a crisis, never before one',
                  'Eight rungs from Company rule in 1765 to the republic in 1950, each with the '
                  'test that defines it, the years it held, and in the band between rows the '
                  'crisis that carried the country up to it. No instrument climbed two rungs.',
                  note='Read the gold bands rather than the rows. Every advance in this chapter '
                       'was conceded after something had already happened, and the band names '
                       'the something. That is the answer to the question whether the British '
                       'gave India self government: they gave nothing that had not first been '
                       'demanded, and usually a generation after it was demanded.')
    svg = _plate(svg)
    return ('Eight rungs, each with its test and its price', svg,
            'A ladder of eight rungs, the test that defines each, and the crisis that bought '
            'the step up.')


def ch01_acts():
    """The fifteen instruments, what each decided, and where the ladder changed."""
    acts = [
        ('1773', 'Regulating Act', 'amber',
         'Created the Governor-General and gave him four colleagues, any three of whom could '
         'outvote him.'),
        ('1781', 'Amending Act, the Act of Settlement', 'amber',
         'Told the Supreme Court that revenue and the official acts of the government were not '
         'its business.'),
        ('1784', 'Pitt India Act', 'amber',
         'Split the Company in two, commerce to the Directors and politics to a Board chosen by '
         'the Crown.'),
        ('1786', 'Act of 1786', 'amber',
         'Let one Governor-General override his own council, at the price of his having asked for '
         'it.'),
        ('1793', 'Charter Act', 'amber',
         'Made that override permanent in the office and sent five hundred thousand pounds a year '
         'to London.'),
        ('1813', 'Charter Act', 'amber',
         'Sold the Indian monopoly for a clause on missionaries and a lakh of rupees for '
         'education.'),
        ('1833', 'Charter Act', 'amber',
         'Gave India one government, one legislature and one law-maker, and said no office was '
         'closed by birth or religion.'),
        ('1853', 'Charter Act', 'amber',
         'Separated law-making from governing and opened the service to an examination held in '
         'London.'),
        ('1858', 'Government of India Act', 'indigo',
         'Abolished the Company, put a Secretary of State in its place, and left the '
         'administration in India untouched.'),
        ('1861', 'Indian Councils Act', 'green',
         'Brought Indians into the legislature by nomination, restored law-making to the '
         'presidencies, and armed the Viceroy with an ordinance.'),
        ('1892', 'Indian Councils Act', 'gold',
         'Let the councils talk about the budget and ask questions, and let them decide nothing.'),
        ('1909', 'Indian Councils Act, Morley and Minto', 'gold',
         'Made the Muslim electorate a separate constituency and put one Indian inside the '
         'executive.'),
        ('1919', 'Government of India Act', 'crimson',
         'Gave the provinces dyarchy with finance reserved, gave the centre two chambers and no '
         'responsibility, and promised a commission in ten years.'),
        ('1935', 'Government of India Act', 'indigo',
         'Gave the provinces autonomy, wrote a federation the princes declined, and drafted the '
         'machinery the Republic would use.'),
        ('1947', 'Indian Independence Act', 'green',
         'Ended the sovereignty of the Crown, made two dominions, and left the Assembly free to '
         'write what it liked.'),
    ]
    rung = {'1773': 'L0', '1781': 'L0', '1784': 'L0', '1786': 'L0', '1793': 'L0',
            '1813': 'L0', '1833': 'L0', '1853': 'L0', '1858': 'L1', '1861': 'L2',
            '1892': 'L3', '1909': 'L3', '1919': 'L4', '1935': 'L5', '1947': 'L6'}
    climbs = {'1858': 'the Revolt of 1857',
              '1861': 'the policy of association',
              '1892': 'the demand for discussion',
              '1919': 'a war and the demand for responsibility',
              '1935': 'a report nobody in India would testify to',
              '1947': 'a war, a fleet and a mission'}
    left, top = 46.0, 92.0
    body = [F.text(left, top - 6, 'THE YEAR', 11, F.MUTE, True),
            F.text(left + 78, top - 6, 'THE INSTRUMENT AND WHAT IT DECIDED', 11, F.MUTE, True)]
    y = top + 6
    for year, name, tone, what in acts:
        if year in climbs:
            body.append(F.line(left, y + 4, left, y + 20, F.C['gold'], 1.6, arrow=True))
            body.append(F.text(left + 10, y + 18,
                               f'climbed to {rung[year]} with this Act, and on this alone: '
                               f'{climbs[year]}', 11.2, F.C['gold'], True))
            y += 26
        lines = F.wrap(f'{name}. {what}', 11.2, F.W - 190)
        rh = 20 + len(lines) * 15.2
        body.append(F.rect(left - 4, y, F.W - 84, rh, F.TINT[tone], 'none', 4, sw=0))
        body.append(F.text(left, y + 16, year, 12.4, F.C[tone], True))
        for j, ln in enumerate(lines):
            body.append(F.text(left + 78, y + 16 + j * 15.2, ln, 11.2,
                               F.INK if j == 0 else F.MUTE))
        y += rh + 3
    svg = F.frame(y + 30, '\n'.join(body),
                  'Fifteen instruments, and the six points at which the rung changed',
                  'All fifteen instruments from the Regulating Act of 1773 to the Independence '
                  'Act of 1947, each with the one thing it decided, the rung of the ladder it '
                  'left the country on, and a marker at each of the six points where an Act '
                  'carried the country up a rung.',
                  note='The colour of a row is the rung the instrument created, so the eight '
                       'amber rows left the country exactly where it was. Six Acts moved it up '
                       'one rung and no Act moved it up two. 1909 is the odd row: it changed who '
                       'voted without changing what the voter could decide, which is why the '
                       'Morley and Minto council is remembered as an electorate rather than a '
                       'reform.')
    svg = _plate(svg)
    return ('Fifteen instruments, and the six climbs', svg,
            'Every Act from 1773 to 1947, what it decided, and where the ladder changed.')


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
    # the label column is measured from the longest label at the size it prints;
    # a fixed 300 was fine at 11.6 units and began outside the plate at the floor
    lab = max(F.tw(r[0], F.fs(11.6)) for r in rows)
    left, right = max(300.0, lab + 26.0), F.W - 130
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
FIGS.update({'ch01-rungmap': ch01_rungmap, 'ch01-acts': ch01_acts,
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


# ---------------------------------------------------------------- chapter 03
# The Assembly: the record (3A), the charges (3B), the legacy (3C).
def ch03_ladder():
    svg, _ = F.ladder([
        ('16 May 1946', 'The mandate', '389 seats: 296 elected indirectly, 93 nominated.',
         'amber'),
        ('Jul to Aug 1946', 'The election', 'Congress 208, League 73, others 15.',
         'indigo'),
        ('9 Dec 1946', 'The sitting', '207 present at 11 a.m.; the League stays away.',
         'crimson'),
        ('29 Aug 1947', 'The Draft', 'Seven members; published for comment in Feb 1948.',
         'gold'),
        ('26 Nov 1949', 'The text', 'Adopted, signed by 284; in force 26 January 1950.',
         'green'),
    ], 'From a British paragraph to an Indian constitution',
        'Five rungs climb from the Cabinet Mission of 16 May 1946 through the indirect election '
        'of July 1946, the first sitting of 9 December 1946 and the Drafting Committee of 29 '
        'August 1947 to the adoption of 26 November 1949 and commencement on 26 January 1950; '
        'each rung is one legal step and no step is a general election.',
        note='Read the rungs as a chain of authority, not a timetable. The body that began as '
             'a nominated and indirectly elected house ended by conferring adult suffrage on '
             'the country, which is the answer to the first charge.')
    return ('How the Assembly came to exist, and what it left behind',
            svg,
            'The last rung is the answer to the first charge. A body chosen by one adult in six '
            'wrote Article 326, which gave the vote to every adult.')


def ch03_seats():
    svg, _ = F.bars('The seat arithmetic, 1946 to 1949', 'seats', [
        ('Allotted in 1946', 389, 'indigo'),
        ('British India', 296, 'amber'),
        ('Princely states', 93, 'gold'),
        ('After Partition', 299, 'green'),
        ('From the provinces', 229, 'indigo'),
        ('From the states', 70, 'crimson'),
    ], 'the 93 princely seats were never filled; Partition removed 90 members',
        'Six bars share one baseline: the plan allotted 389 seats, British India was to send '
        '296 and the princes 93, and the Assembly that adopted the text had 299 members, 229 '
        'from the provinces and 70 from the states.',
        note='The two falls are different in kind. The 93 princely seats were never filled, '
             'because the states stayed out; the drop from 389 to 299 is Partition, which '
             'removed the members from the areas that became Pakistan. A candidate who says '
             '"the Assembly had 389 members" is describing a house that never met.')
    return ('The Assembly shrank by ninety members before it wrote anything',
            svg,
            '389 planned, 296 elected, 93 nominated and never filled, 299 after Partition. '
            'The House that adopted the Constitution is not the House that was elected in 1946.')


def ch03_parties():
    svg, _ = F.bars('The elected half, July and August 1946', 'seats of 296', [
        ('Congress', 208, 'green'),
        ('Muslim League', 73, 'crimson'),
        ('Independents and small parties', 15, 'gold'),
    ], 'the League won 73 and then boycotted the Assembly',
        'Three bars for the 296 elected seats: the Congress held 208, the Muslim League 73 '
        'and independents and small parties 15, so the majority party held seventy per cent '
        'of the elected half and the League held a quarter.',
        note='This is the arithmetic behind two of the six charges. Charge two says one party '
             'meant no debate, and charge five says the largest minority was outside the room. '
             'Both are true of these numbers. What the numbers cannot show is that the Congress '
             'majority defeated its own members on due process, on language and on God, which '
             'is why 3B keeps the table of defeated amendments.')
    return ('Seventy per cent of the elected half, and a quarter of it absent',
            svg,
            'Congress 208, League 73, others 15. The majority could not lose a vote, and it '
            'lost arguments anyway.')


def ch03_chain():
    svg, _ = F.flow([
        ('About 41 million voters, 1946', 'amber'),
        ('Provincial legislators', 'indigo'),
        ('Constituent Assembly, 296 elected', 'green'),
    ], 'Two filters between the people and the Assembly',
        'An arrow runs from about forty one million provincial voters to the provincial '
        'legislative assemblies and from them to the 296 elected members of the Constituent '
        'Assembly, with a note that the 93 princely state seats were nominated rather than '
        'elected.',
        note='The textbooks usually describe the second filter, the indirect election, and stop '
             'there. The first filter is the one that did the work: the franchise of 1935 was '
             'about one sixth of adults, so the provincial legislator himself answered to a '
             'fraction of the population. Two restricted links, not one, and the communal roll '
             'made the second link communal as well. Article 325 is the answer to both, written '
             'by the body that was elected that way.')
    return ('Who chose whom, in 1946',
            svg,
            'A voter chose a provincial legislator, and the legislator chose a member of the '
            'Assembly. The Assembly was twice removed from the people, and communally chosen '
            'at the second step.')


def ch03_room():
    """207 dots: the room on the first day, with the nine women marked."""
    cols, rows = 23, 9
    x0, y0, dx, dy, r = 62, 108, 37, 26, 6.4
    body = []
    n = 0
    for row in range(rows):
        for col in range(cols):
            if n >= 207:
                break
            x = x0 + col * dx
            y = y0 + row * dy
            woman = n < 9
            body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" '
                        f'fill="{F.C["crimson"] if woman else F.C["indigo"]}" '
                        f'stroke="{F.PAPER}" stroke-width="1.2"/>')
            n += 1
    yb = y0 + rows * dy + 18
    body.append(F.line(62, yb, 190, yb, F.C['crimson'], 1.6, arrow=True))
    body.append(F.text(200, yb + 4, 'nine women, positions not recorded', 11.6,
                       F.C['crimson'], True))
    body.append(F.text(62, yb + 30, 'Each dot is one member present at 11 a.m. on '
                       '9 December 1946. 207 dots: 198 men, 9 women.', 11.6, F.MUTE))
    return ('The room on the first day: 207 members, nine of them women',
            F.frame(yb + 52, '\n'.join(body),
                    'The room on 9 December 1946, at eleven in the morning',
                    'A grid of 207 dots, one for each member present at the first sitting, '
                    'with nine dots marked in crimson for the nine women; the League benches '
                    'were empty.',
                    note='This is the only composition figure the record can carry honestly. '
                         'The count of 207 and the count of 9 are both sourced; the proportion '
                         'of lawyers, landlords and teachers is not, and no such figure is '
                         'drawn here. Where a figure would need an estimate, the chapter states '
                         'the counts it can defend instead.'),
            'Every dot is a member who signed the attendance register on 9 December 1946. '
            'Nine of the 207 were women, and fifteen women served in the Assembly in all.')


def ch03_committees():
    svg, _ = F.tree(('The Assembly', 'indigo'), [
        ('Nehru · three committees', ['Union Powers', 'Union Constitution',
                                      'States, negotiating with the princes'], 'green'),
        ('Patel · two', ['Provincial Constitution',
                         'Advisory: rights, minorities, tribal areas'], 'amber'),
        ('Prasad · two', ['Steering', 'Rules of Procedure'], 'gold'),
        ('Ambedkar · one', ['Drafting, seven members from 29 August 1947'], 'crimson'),
    ], 'Eight committees, four chairmen, one Drafting Committee',
        'A root box for the Assembly branches into four chairmen, Nehru with three committees, '
        'Patel with two, Prasad with two and Ambedkar with the Drafting Committee, and each '
        'branch lists the committees under it.',
        note='The concentration is the point. Three of the four chairmen were the men who '
             'would have formed a government in any case, and the fourth was the lawyer who '
             'had drafted the constitutional case for the depressed classes. The Assembly did '
             'not distribute work by seniority; it distributed it by who could carry a '
             'majority. The rights and the federation came from the two men with the largest '
             'political followings, which is what a working constitution needs.')
    return ('Who chaired what, and why it mattered',
            svg,
            'Nehru took the federation, Patel the rights and the provinces, Prasad the '
            'procedure, Ambedkar the Draft. The Drafting Committee had seven members and lost '
            'two of them to resignation and death.')


def ch03_sessions():
    svg, _ = F.timeline([
        (1946, '9 December: first sitting, 207 present', 'crimson'),
        (1947, '22 January: the Objectives Resolution adopted', 'green'),
        (1947, '29 August: the Drafting Committee is appointed', 'gold'),
        (1948, 'February: the draft is published for comment', 'indigo'),
        (1948, '15 November: second reading begins', 'amber'),
        (1949, '17 October: second reading ends, 114 days on the Draft', 'gold'),
        (1949, '26 November: adopted, and signed by 284', 'green'),
        (1950, '24 January: last sitting. 26 January: in force', 'crimson'),
    ], 'Eleven sessions, 165 days, and the dates that carry them',
        'A vertical spine of nine dated beats from the first sitting on 9 December 1946 through '
        'the Objectives Resolution, the Drafting Committee, the published draft and the second '
        'reading to the adoption of 26 November 1949 and the last sitting of 24 January 1950.',
        note='Eleven sessions are compressed here into the nine beats that change something. '
             'The number to remember from the spine is 114: that is how many of the 165 sitting '
             'days went on the Draft, clause by clause. The Assembly spent more than a year '
             'deciding what it was for before it began deciding what it would say, which is the '
             'answer to the charge of haste.')
    return ('Eleven sessions, and the beat that matters',
            svg,
            'The Spine runs 1946 to 1950. One hundred and fourteen of the 165 sitting days went '
            'on the Draft, and most of them were spent in the second reading.')


def ch03_drafting():
    svg, _ = F.flow([
        ('Drafting Committee, 29 Aug 1947', 'gold'),
        ('Draft published, Feb 1948', 'indigo'),
        ('First reading, Nov 1948', 'amber'),
        ('Second reading, 114 days', 'crimson'),
        ('Third reading, 14 to 26 Nov 1949', 'green'),
    ], 'How a clause became text',
        'Five boxes run left to right from the appointment of the Drafting Committee on 29 '
        'August 1947 through the published draft of February 1948 and the first reading of '
        'November 1948 to the clause by clause second reading and the third reading of '
        'November 1949.',
        note='The first reading allowed general discussion and no amendments; the second '
             'reading is where the Assembly actually legislated, article by article, for 114 '
             'days; the third reading allowed only amendments that followed from what had '
             'already been decided. A member who wanted to change the text had one window, and '
             'the window was open for eleven months.')
    return ('The five stages every article passed through',
            svg,
            'A draft published in February 1948, eleven months of clause by clause debate, and '
            'three weeks of third reading. That is what the 165 days bought.')


def ch03_absent():
    svg, _ = F.delta(
        ('If the League had sat', [
            ('separate electorates kept', 'crimson'),
            ('communal rolls in the text', 'crimson'),
            ('the Union put to a bargain', 'gold'),
        ]),
        ('What the text actually says', [
            ('Article 325: one general roll', 'green'),
            ('reserved seats, not separate', 'green'),
            ('Articles 25 to 30 protect', 'green'),
        ]),
        ('Article 325', 1949, 'green'),
        title='What the empty benches foreclosed, and what the text says instead',
        aria='A before and after panel: on the left, what the League presence would have required, '
        'separate electorates and communal rolls; on the right, what the text says, one general '
        'electoral roll, reserved seats and the minority protections of Articles 25 to 30.',
        note='The absence is a fact and the consequence runs against the intuition. The League '
             'had made separate electorates its condition, and a House containing the League '
             'could not have written Article 325. It does not follow that the exclusion was '
             'acceptable; it follows that the text is less communal than the politics that '
             'produced it, and that its authority among those who lost the partition argument '
             'was never settled by the text itself.')
    return ('What the empty benches changed',
            svg,
            'Separate electorates were the League position and its price. Without the League, '
            'the Assembly wrote one general roll, and the Constitution became less communal and '
            'less legitimate in the same move.')


def ch03_charges():
    """Six charges in one board: the charge, the evidence it needs, the verdict."""
    rows = [
        ('1 · Not elected', 'franchise, method, turnout', 'TRUE', 'crimson'),
        ('2 · One party, no debate', 'defeated amendments', 'HALF', 'gold'),
        ('3 · A lawyers\' document', 'the social articles', 'FALSE', 'green'),
        ('4 · Fast, and copied', 'sittings, and what was borrowed', 'HALF', 'gold'),
        ('5 · The League absent', 'the electoral clauses', 'TRUE, AND IT CUTS BOTH WAYS',
         'amber'),
        ('6 · No social revolution', 'Articles 17, 23, 24, 39', 'HALF', 'gold'),
    ]
    top, row = 84, 44
    h = top + row * len(rows) + 44
    body = [F.text(62, top - 8, 'THE CHARGE', 11, F.MUTE, True),
            F.text(420, top - 8, 'THE EVIDENCE IT NEEDS', 11, F.MUTE, True),
            F.text(700, top - 8, 'VERDICT', 11, F.MUTE, True)]
    for i, (charge, evidence, verdict, tone) in enumerate(rows):
        y = top + i * row
        body.append(F.line(58, y + 30, F.W - 40, y + 30, F.RULE, 1.0))
        body.append(F.text(62, y + 20, charge, 12.4, F.INK, True))
        body.append(F.text(420, y + 20, evidence, 11.6, F.MUTE))
        body.append(F.text(700, y + 20, verdict, 11.4, F.C[tone], True))
    body.append(F.line(58, h - 44, 210, h - 44, F.MUTE, 1.4, arrow=True))
    body.append(F.text(220, h - 40, 'a verdict is a sentence, not an adjective', 11.2, F.MUTE))
    svg = F.frame(h, '\n'.join(body), 'Six charges, the evidence each one needs, and the verdict',
                  'A six row board lists each charge against the Constituent Assembly with the '
                  'record that would settle it and the verdict this chapter defends: two true, '
                  'three half true, one false of the text.',
                  note='The board is the whole of 3B on one page. Read the third column down: '
                       'the charge that survives completely is the first, the charge that fails '
                       'completely is the third, and the rest are half true in the way that '
                       'makes an answer interesting rather than in the way that makes it safe.')
    return ('Six charges on one board',
            _plate(svg),
            'Not elected is true; lawyers is false of the content; the other four are half true, '
            'and the halves that are true are the ones the chapter concedes first.')


def ch03_defeated():
    svg, _ = F.bars('The minority on each defeat', 'votes in favour', [
        ('"In the name of God", 17 Oct 1949', 41, 'crimson'),
        ('"Hindustani", 14 Sep 1949', 14, 'amber'),
        ('"and Urdu", 14 Sep 1949', 12, 'gold'),
        ('New Article 301B, 14 Sep 1949', 6, 'indigo'),
    ], 'every other member voted against; each amendment was negatived',
        'Four bars give the number of votes cast in favour of each defeated amendment: 41 for '
        'the phrase in the name of God, 14 for Hindustani, 12 for and Urdu and 6 for the '
        'proposed Article 301B, with the rest of the House against each one.',
        note='The bars measure the size of a minority, and that is the point. These are not '
             'unanimous refusals; they are divisions in which a substantial group of members '
             'took a position and lost. The God amendment was defeated 68 to 41, which is the '
             'only one of the four with a full division recorded. Eleven amendments were moved '
             'and defeated in this Assembly, and not one of the twenty four books on the shelf '
             'mentions any of them.')
    return ('How large the losing side was',
            svg,
            'Forty one members voted for God in the Preamble and 68 against. The Assembly was '
            'not of one mind, and the divisions are in the Debates.')


def ch03_social():
    svg, _ = F.cascade([
        ('Article 17', 'Untouchability abolished',
         'Practice in any form is an offence. The clause puts the State on the side of the '
         'person excluded, against the social order that excluded him.', 'crimson'),
        ('Article 15(2)', 'The well, the tank, the shop',
         'No citizen may be denied shops, restaurants, hotels, wells, tanks, roads or public '
         'resorts. The three places where exclusion was enforced are named.', 'amber'),
        ('Articles 23 and 24', 'Labour, and the child',
         'Forced labour is prohibited and no child under fourteen may work in a factory, a '
         'mine or hazardous employment. These clauses reach the household.', 'indigo'),
        ('Articles 38, 39, 46', 'The duty to redistribute',
         'The State shall distribute material resources to subserve the common good, prevent '
         'concentration of wealth, and promote the interests of the Scheduled Castes and '
         'Tribes.', 'green'),
    ], 'The social clauses, in the order the Assembly wrote them',
        'Four staged cards run left to right: Article 17 abolishes untouchability, Article '
        '15(2) opens public places, Articles 23 and 24 prohibit forced and child labour, and '
        'Articles 38, 39 and 46 impose a duty on the State to redistribute.',
        note='Each card is a clause that costs the majority something. None of them protects a '
             'client, and none of them could have been drafted in the interest of the men who '
             'voted for it. That is the answer to charge three, and it is why the chapter says '
             'the Assembly was elite in authorship and the opposite in purpose.')
    return ('Four clauses a lawyers\' document would not have written',
            svg,
            'Untouchability, the well and the tank, the child in the factory, and the duty to '
            'redistribute: four places where the text turns against the class that wrote it.')


def ch03_legacy():
    svg, _ = F.timeline([
        (1951, 'First Amendment: 31A, 31B and the Ninth Schedule save land reform', 'green'),
        (1976, '42nd Amendment: the two words enter the Preamble; duties added', 'crimson'),
        (1978, '44th Amendment: property leaves Part III for Article 300A',
         'gold'),
        (1992, '73rd and 74th Amendments: panchayats, after forty two years', 'indigo'),
        (2017, 'Puttaswamy: privacy is read into Article 21',
         'amber'),
        (2024, 'Balram Singh: the Preamble keeps the two words', 'green'),
    ], 'The Assembly\'s unfinished sentences, completed and abandoned',
        'A vertical spine of six later instruments from the First Amendment of 1951 through the '
        '42nd Amendment of 1976, the 44th of 1978, the panchayat amendments of 1992 and '
        'Puttaswamy in 2017 to the judgment of 2024 upholding the Preamble.',
        note='Five of the six are completions: land reform, the two words, the panchayats, '
             'privacy, and the Preamble. One is an abandonment: the property right the Assembly '
             'wrote was removed in 1978. A constitution that can be completed and abandoned by '
             'later generations is a document with a purpose, which is the chapter\'s answer to '
             'the charge that it produced nothing.')
    return ('What later generations did with it',
            svg,
            'Five completions and one abandonment. The document was not finished in 1949, and '
            'the later amendments are the proof of what it was for.')


FIGS.update({'ch03-ladder': ch03_ladder, 'ch03-seats': ch03_seats,
             'ch03-parties': ch03_parties, 'ch03-chain': ch03_chain,
             'ch03-room': ch03_room, 'ch03-committees': ch03_committees,
             'ch03-sessions': ch03_sessions, 'ch03-drafting': ch03_drafting,
             'ch03-absent': ch03_absent, 'ch03-charges': ch03_charges,
             'ch03-defeated': ch03_defeated, 'ch03-social': ch03_social,
             'ch03-legacy': ch03_legacy})


# ---------------------------------------------------------------- chapter 04
# The Preamble: five jobs, the text, the sources, the six words, the four
# promises, the doctrine, the one amendment, and the public calendar.
def ch04_jobs():
    svg, _ = F.flow([
        ('We, the People', 'indigo'),
        ('Six words', 'amber'),
        ('Four promises', 'green'),
        ('One date', 'gold'),
        ('A rule of reading', 'crimson'),
    ], 'Five jobs of eleven lines',
        'Five boxes run left to right: the Preamble names the people as author, describes the '
        'state in six words, states four objectives, fixes the date of adoption, and guides the '
        'interpretation of the rest of the text.',
        note='Each box is a separate function, and each has its own law. The first three are '
             'read by courts, the fourth is read by historians, and the fifth is the one the '
             'basic structure doctrine was built on.')
    return ('What the Preamble does, in five moves',
            svg,
            'Authority, description, purpose, date, interpretation. Every question on the '
            'Preamble is a question about one of the five.')


def ch04_text():
    """The Preamble annotated: each clause beside the job it performs."""
    rows = [
        ('WE, THE PEOPLE OF INDIA', 'the author, and the source of authority', 'indigo'),
        ('having solemnly resolved to constitute India into a SOVEREIGN SOCIALIST SECULAR '
         'DEMOCRATIC REPUBLIC', 'the description of the state', 'amber'),
        ('to secure to all its citizens JUSTICE, LIBERTY, EQUALITY, FRATERNITY',
         'the four objectives, each with its own list', 'green'),
        ('IN OUR CONSTITUENT ASSEMBLY this twenty-sixth day of November, 1949',
         'the body, and the date of adoption', 'gold'),
        ('do HEREBY ADOPT, ENACT AND GIVE TO OURSELVES THIS CONSTITUTION',
         'the act, and the sovereignty inside it', 'crimson'),
    ]
    top, gap = 86, 74
    h = top + gap * len(rows) + 30
    body = [F.text(54, top - 14, 'THE TEXT', 11, F.MUTE, True),
            F.text(560, top - 14, 'WHAT IT DOES', 11, F.MUTE, True)]
    for i, (clause, job, tone) in enumerate(rows):
        y = top + i * gap
        body.append(F.line(50, y + 46, F.W - 40, y + 46, F.RULE, 1.0))
        pp, _ = F.para(54, y + 18, clause, 12.0, 470, F.INK, bold=True)
        body.append(pp)
        pq, _ = F.para(560, y + 18, job, 11.4, 340, F.C[tone])
        body.append(pq)
    body.append(F.line(50, h - 26, 190, h - 26, F.MUTE, 1.4, arrow=True))
    body.append(F.text(200, h - 22, 'read down the right column: each line has a job',
                       11.2, F.MUTE))
    svg = F.frame(h, '\n'.join(body), 'The Preamble, clause by clause',
                  'The Preamble is set in five blocks on the left, and each block is matched on '
                  'the right with the function it performs: naming the author, describing the '
                  'state, stating objectives, dating the document and enacting it.',
                  note='The left column is the text as amended in 1976. The right column is the '
                       'reading a court gives it. The prose of the Preamble is deliberately one '
                       'sentence: the people resolve, and then secure, and then enact.')
    return ('Eleven lines, five jobs',
            _plate(svg),
            'One sentence, five functions. The republic is the means; the four promises are the '
            'end.')


def ch04_origins():
    svg, _ = F.tree(('The Preamble', 'indigo'), [
        ('India, 1946 to 1947', ['the Objectives Resolution', 'give to ourselves'], 'amber'),
        ('United States, 1787', ['We, the People'], 'indigo'),
        ('France, 1789', ['liberty, equality, fraternity'], 'crimson'),
        ('Russia, 1917', ['justice, social and economic'], 'gold'),
        ('Ireland, 1937', ['directive principles, Part IV'], 'green'),
    ], 'One sentence assembled from five traditions',
        'A root box for the Preamble branches into five sources, India with the Objectives '
        'Resolution, the United States with We the People, France with liberty and equality, '
        'Russia with the threefold justice, and Ireland with the directive principles.',
        note='The Indian contribution is the structure: a resolution moved in December 1946 and '
             'adopted in January 1947, compressed into one legal sentence. The borrowed parts are '
             'phrases and a doctrine, not a plan. That is why the Preamble reads as one voice.')
    return ('Where every phrase came from',
            svg,
            'The Objectives Resolution supplies the plan, America the author, France the three '
            'slogans, Russia the order of justice, Ireland the delivery mechanism.')


def ch04_six():
    """Six words of the identity: what each means, and what it does not."""
    rows = [
        ('Sovereign', 'no external authority; can cede territory by amendment',
         'not a licence to ignore treaties', 'indigo'),
        ('Socialist', 'a welfare state; removal of exploitation',
         'not nationalisation or a command economy', 'crimson'),
        ('Secular', 'equal respect; the state has no religion',
         'not a wall between state and religion', 'green'),
        ('Democratic', 'adult suffrage, and social and economic democracy',
         'not elections alone', 'amber'),
        ('Republic', 'an elected head of state, for a fixed term',
         'not a hereditary crown', 'gold'),
        ('Integrity', 'not being dismembered', 'not a freeze on state boundaries', 'indigo'),
    ]
    top, row = 86, 52
    h = top + row * len(rows) + 40
    body = [F.text(54, top - 14, 'THE WORD', 11, F.MUTE, True),
            F.text(300, top - 14, 'WHAT IT MEANS', 11, F.MUTE, True),
            F.text(690, top - 14, 'WHAT IT DOES NOT MEAN', 11, F.MUTE, True)]
    for i, (word, means, nots, tone) in enumerate(rows):
        y = top + i * row
        body.append(F.line(50, y + 38, F.W - 40, y + 38, F.RULE, 1.0))
        body.append(F.text(54, y + 24, word, 13.0, F.C[tone], True))
        pp, _ = F.para(300, y + 14, means, 11.4, 380, F.INK)
        body.append(pp)
        pq, _ = F.para(690, y + 14, nots, 11.4, 250, F.MUTE)
        body.append(pq)
    body.append(F.line(50, h - 24, 180, h - 24, F.MUTE, 1.4, arrow=True))
    body.append(F.text(190, h - 20, 'every word is a promise with a boundary', 11.2, F.MUTE))
    svg = F.frame(h, '\n'.join(body), 'The six words, and the boundary of each',
                  'A six row board gives each word in the description of the state, what it '
                  'means, and the reading it does not support, from sovereign to integrity.',
                  note='The third column is the examinable one. "Socialist" is a welfare state and '
                       'not nationalisation, "secular" is equal respect and not separation, and '
                       '"integrity" constrains the purpose of redrawing boundaries and does not '
                       'freeze them.')
    return ('Six words, six boundaries',
            _plate(svg),
            'Each word carries a meaning and a limit. The limits are what the courts have '
            'actually decided.')


def ch04_promises():
    svg, _ = F.cascade([
        ('1', 'Justice', 'Free and equal access to courts, and to the conditions of a decent '
         'life. Article 32 is the machinery, and Ambedkar called it the heart of the '
         'Constitution.', 'indigo'),
        ('2', 'Liberty', 'Thought, expression, belief, faith and worship. Five objects, in that '
         'order, protected by Articles 19 and 25 and bounded by reasonable restriction.',
         'amber'),
        ('3', 'Equality', 'Of status and of opportunity. The words are those of Articles 15 and '
         '16, which is why special provision for backward classes does not contradict it.',
         'green'),
        ('4', 'Fraternity', 'Dignity of the individual first, unity and integrity of the Nation '
         'second. The order is the argument, and it is the clause dignity is read from.',
         'crimson'),
    ], 'Four promises, in the order that makes them work',
        'Four staged cards run left to right: justice, which makes liberty usable; liberty, '
        'which makes equality meaningful; equality, which produces fraternity; and fraternity, '
        'which assures dignity before unity.',
        note='Read as a list, the four are recited. Read as a chain, they explain why Part III and '
             'Part IV are not rivals: the rights are the machinery of the first three promises, '
             'and the directives are the machinery of the fourth.')
    return ('Why justice comes before liberty',
            svg,
            'Each promise makes the next possible. Fraternity is the outcome, and dignity is '
            'named before unity inside it.')


def ch04_doctrine():
    svg, _ = F.ladder([
        (1960, 'Berubari', 'not part of the Constitution; no power, no prohibition', 'crimson'),
        (1973, 'Kesavananda', 'part of it; amendable within the basic structure', 'amber'),
        (1980, 'Minerva Mills', 'rights and directives are complementary', 'gold'),
        (1994, 'Bommai', 'secularism is basic structure, read from the Preamble', 'green'),
        (1995, 'LIC of India', 'integral part; still not enforceable', 'indigo'),
    ], 'From "not part of it" to "integral to it", in thirty five years',
        'Five judgments climb a staircase: Berubari in 1960 held the Preamble outside the '
        'Constitution, Kesavananda in 1973 brought it inside and made it amendable, Minerva Mills '
        'in 1980 read rights and directives together, Bommai in 1994 found secularism in it, and '
        'LIC in 1995 called it integral but not enforceable.',
        note='The last step is the one candidates miss. Being part of the Constitution and being '
             'enforceable are different questions.')
    return ('The doctrine, in five cases',
            svg,
            'Berubari is overruled on status and still good on power. Both halves of the '
            'sentence have to be written.')


def ch04_amend():
    svg, _ = F.cascade([
        ('1973', 'The door opens', 'Kesavananda holds that the Preamble is part of the '
         'Constitution and may be amended, provided the basic structure survives.', 'amber'),
        ('1975', 'The Emergency', 'Ordinary political constraints are removed, and a '
         'constitutional majority is available to the government of the day.', 'crimson'),
        ('1976', 'The 42nd Amendment', 'Three changes: socialist, secular, and integrity. '
         'The stated object is to spell out the high ideals behind the text.', 'indigo'),
        ('2024', 'Upheld', 'Forty four years later the Supreme Court refuses to disturb the '
         'words, and defines them: a welfare state, and equal respect.', 'green'),
    ], 'How three words entered the Preamble, and why they stayed',
        'Four staged cards run left to right: Kesavananda in 1973 opens the amending route, the '
        'Emergency of 1975 removes the political constraint, the 42nd Amendment of 1976 inserts '
        'the three words, and the judgment of November 2024 upholds them.',
        note='The first card is the cause and the last is the consequence. Without Kesavananda '
             'the amendment would have been incompetent; without the Emergency it would not have '
             'been attempted; without the 2024 judgment the argument would still be open.')
    return ('The one amendment, from cause to consequence',
            svg,
            'A court decision opened the door, an emergency pushed it, a Parliament walked '
            'through, and a later court held the door open.')


def ch04_75():
    svg, _ = F.timeline([
        (1946, '13 December: the Objectives Resolution is moved', 'amber'),
        (1947, '22 January: the Resolution is adopted', 'indigo'),
        (1949, '17 October: the Preamble is carried; 26 November: adopted', 'crimson'),
        (1950, '26 January: the Constitution comes into force', 'green'),
        (1976, '42nd Amendment: socialist, secular, integrity', 'gold'),
        (1987, '9 December: Article 394A in force', 'indigo'),
        (1988, 'The President publishes the Hindi text', 'slate'),
        (2015, 'Constitution Day instituted, on 26 November', 'amber'),
        (2024, '25 November: the words are upheld; 26 November: 75 years', 'green'),
    ], 'The Preamble\'s public life, 1946 to 2024',
        'A vertical spine of nine beats: the Objectives Resolution of 1946 and 1947, the '
        'Preamble carried in October 1949 and adopted in November, commencement in 1950, the '
        '42nd Amendment of 1976, the 58th Amendment in force on 9 December 1987, the '
        'authoritative Hindi text published in 1988, Constitution Day in 2015 and the '
        'judgment of 2024.',
        note='The spine is the chapter in one line: a draft in 1946, a text in 1949, two words in '
             '1976, a second authoritative language in 1987 and 1988, and a civic ritual in 2015 '
             'that finally made the adoption date the one the country marks.')
    return ('Eighty years of the same eleven lines',
            svg,
            'Drafted in 1946, carried in 1949, amended in 1976, given a second authoritative text '
            'by an amendment of 1987 in force on 9 December 1987 and a published text of 1988, '
            'celebrated from 2015 and litigated until 2024.')


FIGS.update({'ch04-jobs': ch04_jobs, 'ch04-text': ch04_text,
             'ch04-origins': ch04_origins, 'ch04-six': ch04_six,
             'ch04-promises': ch04_promises, 'ch04-doctrine': ch04_doctrine,
             'ch04-amend': ch04_amend, 'ch04-75': ch04_75})


# ---------------------------------------------------------------- the seat boards
# The user's point: a chapter that is nothing but seat tables should be read as a
# picture of a room. These three are the prototypes for a general "who sat where"
# grammar, applied to 1919 and to 1935.
def ch01b_seats1919():
    svg, _ = F.seats([
        ('nominated, official', 26, 'crimson'),
        ('nominated, non-official', 15, 'slate'),
        ('elected, general', 52, 'indigo'),
        ('elected, Muslim', 30, 'green'),
        ('elected, European', 9, 'amber'),
        ('elected, landlords', 7, 'gold'),
        ('elected, Indian commerce', 4, 'amber'),
        ('elected, Sikh', 2, 'green'),
    ], 'The Assembly of 1919, seat by seat',
        'A grid of 145 seats in seating order, coloured in eight categories: twenty six '
        'nominated officials in crimson, fifteen nominated non-officials in slate, and one '
        'hundred and four elected seats in five communal colours; forty one nominated seats '
        'sit beside one hundred and four elected ones, so the government could not be outvoted.',
        note='This is the table of 1919 turned into the room it describes. The 41 seats at the '
             'left are the government; the 104 after them are the country, and they are divided '
             'by community rather than by party. Count the green: 30 Muslim of the 104 elected '
             'seats, which is 28.8 per cent of them. The Pact\'s one third was of the Indian '
             'elected seats, where 41 of 125 is 32.8 per cent, and neither base is exactly a '
             'third.',
        footer='41 nominated (26 official) against 104 elected: an enlargement of the chamber '
               'that could not change a majority.')
    return ('A chamber that grew without changing hands',
            svg,
            'Every square is a seat. The government\'s 41 are on the left, and the country\'s '
            '104 are split by community, which is the whole of the 1919 settlement.')


def ch01b_seats1935():
    svg, _ = F.seats([
        ('provincial, British India', 250, 'indigo'),
        ('princely states', 125, 'gold'),
    ], 'The Federal Assembly of 1935: 375 seats, and 125 of them never arrived',
        'A grid of 375 seats in two blocks, 250 for the provinces of British India and 125 '
        'for the princely states; the 125 are the seats without which the chamber could not '
        'meet, and the federation never came into being.',
        note='The block on the right is the point of the figure. A chamber of 375 was created, '
             'a third of its seats were reserved for rulers who never joined, and the Act\'s '
             'central half therefore never operated. No Council of Ministers was appointed and '
             'the Governor-General went on being advised by the executive council of 1919 '
             'until 15 August 1947.',
        footer='375 = 250 provincial + 125 princely. The Council of State was 260, of which '
               '156 for British India and 104 for the states, and it was never convened.')
    return ('The house that was built and never sat',
            svg,
            'One third of the Federal Assembly was reserved for princes who did not join. The '
            'empty block is why the 1935 federation is a chapter, not an event.')


def ch01b_demand1916():
    svg, _ = F.demand([
        ('Lucknow Pact, 1916', 'self-government for India as the declared goal',
         'the preamble of 1919 declares responsible government a goal, with no date',
         'PARTLY', 'gold'),
        ('Lucknow Pact, 1916', 'the Secretary of State\'s salary to be paid from British funds',
         'still charged on Indian revenues; the demand was refused',
         'REFUSED', 'crimson'),
        ('Lucknow Pact, 1916', 'a central legislature of about 150 seats, at least 75 Indians',
         'a central legislature of 205: 145 Assembly and 60 Council of State, 125 Indian seats',
         'GRANTED, AND ENLARGED', 'green'),
        ('Lucknow Pact, 1916', 'one third of the Indian seats, about 25, reserved for Muslims',
         '41 of 125 Indian seats are Muslim: 30 in the Assembly and 11 in the Council of State',
         'GRANTED', 'green'),
        ('Lucknow Pact, 1916', 'a five year term for the central legislature',
         'the Assembly is three years, the Council of State five',
         'SPLIT', 'amber'),
    ], 'Five demands of 1916, and what the Act of 1919 did with each',
        'Five rows give the Lucknow Pact demands in the left column, the statutory answer in '
        'the right column, and a verdict for each: two granted, one granted and enlarged, one '
        'split and one refused.',
        note='This is the grammar the whole colonial chapter needs. A demand is made by named '
             'people, the statute answers it, and the answer can be measured. The fourth row is '
             'the one that changed Indian representation for ever: a joint demand in 1916 came '
             'back in 1919 as communal seats in a statute, and every community thereafter could '
             'count its seats and ask for the next instalment.')
    return ('What was asked in 1916, and what was given in 1919',
            svg,
            'Two grants, one enlargement, one split and one refusal. Read the right-hand column '
            'downward: the Act answered the arithmetic, not the argument.')


FIGS.update({'ch01b-seats1919': ch01b_seats1919,
             'ch01b-seats1935': ch01b_seats1935,
             'ch01b-demand1916': ch01b_demand1916})


# ---------------------------------------------------------------- chapter 02
def ch02_ladder():
    svg, _ = F.ladder([
        (1946, 'The design', 'A Cabinet Mission paragraph allots 389 seats and invents the '
                             'electoral college that will fill them', 'gold'),
        (1946, 'The election', 'Provincial assemblies choose the members, one seat for every '
                               'million people, by community', 'amber'),
        (1946, 'The room', '207 members sit on 9 December; the League stays away, and the '
                           'arithmetic begins to move', 'indigo'),
        (1947, 'The drafting', 'Sovereignty arrives on 15 August; seven men are told to turn '
                               'a resolution into clauses', 'green'),
        (1949, 'The text', 'Three readings, 165 sitting days, and a document adopted on '
                           '26 November', 'crimson'),
    ], 'Five stages between a paragraph in a British plan and a written constitution',
        'The figure runs from the Cabinet Mission design of 1946 to the adoption of the text in '
        '1949, naming what each stage actually did rather than what it is usually called.',
        note='Read the rungs as a chain of custody. The Mission writes the arithmetic, the '
             'provincial assemblies write the membership, the membership writes the resolution, '
             'the resolution becomes the draft, and the draft becomes the text. Every later '
             'argument about the Assembly, whether it was representative, whether it was '
             'hurried, whether it was free, is an argument about one of these five links.')
    return ('Five stages, 1946 to 1949', svg,
            'Design, election, room, drafting, text. The first two were decided by others; the '
            'last three by the Assembly itself.')


def ch02_seats1946():
    """The plan, the election and the first sitting, counted in one grid.

    Four groups in seating order: the 207 present on 9 December 1946, the 73
    Muslim League members elected and absent, the 16 other elected members
    absent, and the 93 princely states seats the 1946 scheme never filled. The
    axis arrow is suppressed because the plate is a count and not a sequence.
    """
    groups = [
        ('present on 9 December', 207, 'indigo'),
        ('Muslim League, absent', 73, 'crimson'),
        ('other elected members, absent', 16, 'gold'),
        ('princely states, never filled', 93, 'amber', 'hollow'),
    ]
    chips = [
        ('planned in 1946', 389, 'slate'),
        ('filled at the polls', 296, 'green'),
        ('present on 9 Dec', 207, 'indigo'),
        ('absent that day', 89, 'crimson'),
        ('never filled', 93, 'amber'),
        ('women in the room', 9, 'gold'),
    ]
    strip = [
        ('Hindus', 163, '55 per cent', 'green'),
        ('Muslims', 80, '27 per cent', 'gold'),
        ('Scheduled Castes', 31, '10 per cent', 'crimson'),
        ('Indian Christians', 6, '2 per cent', 'indigo'),
        ('Backward Tribes', 6, '2 per cent', 'slate'),
        ('Sikhs', 4, '1.4 per cent', 'amber'),
        ('Anglo-Indians', 3, '1 per cent', 'slate'),
        ('Parsees', 3, '1 per cent', 'green'),
    ]
    footer = ("Of the 296 returned, the community-wise table gives 163 Hindus, 80 Muslims, "
              "31 Scheduled Castes, 6 Indian Christians, 6 Backward Tribes, 4 Sikhs, "
              "3 Anglo-Indians and 3 Parsees; of the 292 provincial seats, 210 were General "
              "and 78 Muslim before a vote was cast. The four are from the Chief "
              "Commissioners' Provinces.")
    ledger = [
        ('AUTHORITY', 'Cabinet Mission statement, 16 May 1946; the election of July and '
                      'August 1946; the first sitting, 9 December 1946; Debates, volume 1.'),
        ('FOR THE PAPER', '389 planned, 296 filled, 207 present, 89 absent, of whom 73 Muslim '
                          'League and 16 others, 93 never filled, 9 women in the room.'),
        ('THE TRAP', "An answer that gives 292 for the British Indian seats has dropped the four "
                     "Chief Commissioners' Provinces."),
        ('SOURCES', 'The Assembly record of the first sitting for the 207 and the nine; the '
                    'community-wise table of the 1946 results, to verify; the Cabinet Mission '
                    'statement for the 389.'),
    ]
    svg, _ = F.seats(
        groups, '389 seats planned, 296 filled, 207 in the room',
        'A grid of 389 seat marks in four groups: 207 members present on 9 December 1946, '
        '73 Muslim League members elected and absent, 16 other elected members absent, and 93 '
        'princely states seats never filled, with the community counts of the 296 returned '
        'beneath it.',
        cols=44, cell=12, gap=9, arrow=False,
        subtitle='Dot positions are count symbols, not the historic seating plan. The grid runs '
                 'in seating order, group after group, from the 207 who were present to the 93 '
                 'seats the princely states never filled.',
        chips=chips, strip=strip,
        strip_head='THE 296 RETURNED, BY THE COMMUNITY EACH MEMBER WAS RETURNED FROM',
        strip_mark='to verify against the community-wise table, R-32',
        panel=('THE ABSENCE ON 9 DECEMBER 1946',
               '89 of the 296 elected members were not in the room on 9 December 1946: 73 of '
               'them the Muslim League, elected and absent, and 16 others, who are to verify. '
               'The League was inside the interim government and outside the room.', 'crimson'),
        lens=('9 of the 207 were women: a count inside the count, not nine separate marks', 'indigo'),
        ledger=ledger, footer=footer,
        attrs=' data-total="389" data-planned="389" data-elected="296" data-present="207" '
              'data-absent="89" data-league="73" data-others-absent="16" '
              'data-never-filled="93" data-women="9" data-groups="207|73|16|93"')
    return ('Who was in the room, and who was not', svg,
            'The plan, the election and the first sitting in one count: 389 planned, 296 '
            'elected, 207 present, 89 absent, and the 93 princely states seats never filled. '
            'The community totals of the 296 are carried at the foot of the plate.')


def ch02_elect():
    svg, _ = F.flow([
        ('A voter on the 1935 roll, about one adult in six', 'gold'),
        ('The provincial assembly, itself elected in 1946', 'amber'),
        ('One seat per million, filled by the assembly members of that community', 'indigo'),
        ('A seat in the Constituent Assembly', 'green'),
    ], 'How a vote became a seat: the two filters of 1946',
        'Four boxes run left to right from the restricted electorate of 1935 to a seat in the '
        'Constituent Assembly, showing that the choice was made by provincial members and not by '
        'the voters directly.',
        note='This is the chain a question about indirect election is asking for. The voter did '
             'not choose a constitution maker. The voter chose a provincial assembly, and the '
             'provincial assembly chose the constitution maker, in a ratio of one seat per '
             'million. Two filters, not one, and the second one was communal.')
    return ('From the roll to the seat: two filters, not one', svg,
            'The voter chose an assembly; the assembly chose the Constituent Assembly, by '
            'community, at one seat per million.')


def ch02_objectives():
    svg, _ = F.stack([
        ('Sovereignty', 'power from the people, not from the Crown or the Mission', 'indigo'),
        ('Justice', 'social, economic and political, promised together', 'amber'),
        ('Equality', 'of status, of opportunity, and before the law', 'green'),
        ('Freedom', 'thought, expression, belief, faith, worship, vocation, association, action', 'gold'),
        ('Safeguards', 'for minorities, backward classes and the tribal areas', 'crimson'),
    ], 'The Objectives Resolution, clause by clause, 13 December 1946',
        'Five stacked bands give the promises of the Objectives Resolution in order, from '
        'sovereignty to safeguards, each with the words the Assembly actually used.',
        note='Nehru moved this resolution on 13 December 1946 and the Assembly adopted it on 22 '
             'January 1947. It is the ancestor of the Preamble, and the order of the bands is the '
             'order of the argument: first who holds power, then what the power is for, and only '
             'then who must be protected from it.')
    return ('The promise before the machinery', svg,
            'Sovereignty, justice, equality, freedom, safeguards. The Preamble of 1950 is this '
            'list, polished and shortened.')


def ch02_partition():
    svg, _ = F.delta(
        ('May 1946: the plan', [
            ('389 seats in all', 'gold'),
            ('296 elected from British India', 'indigo'),
            ('93 nominated by the princely states', 'amber'),
            ('Congress 208, League 73, others 15', 'green'),
        ]),
        ('January 1950: the House that signed', [
            ('299 members after Partition', 'gold'),
            ('229 from the provinces of the new Union', 'indigo'),
            ('70 from the acceding states', 'amber'),
            ('284 signed on 24 January 1950', 'crimson'),
        ]),
        ('Partition and the Act of 1947', '1947', 'crimson'),
        'What Partition did to the arithmetic of the Assembly',
        'Two panels stand either side of the year 1947: the plan of May 1946 with 389 seats on '
        'the left, and the House of January 1950 with 299 members on the right.',
        note='The left panel is what the Cabinet Mission designed; the right is what remained '
             'when the Muslim League members left and the states acceded. The drop of ninety is '
             'not a rounding error. It changed the House from one in which every community could '
             'block, to one in which a single party could decide, and it is the fact behind the '
             'charge that the Constitution was written by the winners of Partition.')
    return ('The board was redrawn in 1947', svg,
            '389 planned, 299 signed. The absent ninety are the reason the federal and minority '
            'clauses read as they do.')


def ch02_committees():
    svg, _ = F.tree(('Constituent Assembly', 'indigo'), [
        ('Union Constitution and Union Powers, Nehru', ['the frame and its list'], 'indigo'),
        ('States, Nehru', [], 'amber'),
        ('Provincial Constitution, Patel', [], 'amber'),
        ('Fundamental Rights and Minorities, Patel', ['rights and safeguards'], 'green'),
        ('Steering and Rules of Procedure, Rajendra Prasad', ['the order of business'], 'green'),
        ('Drafting, Ambedkar', ['the text, clause by clause'], 'crimson'),
    ], 'The eight committees that did the work before the House voted',
        'A tree runs from the Assembly to its eight principal committees, each with its chairman '
        'and the part of the Constitution it prepared.',
        note='These eight are the ones a textbook calls major. The Assembly created a longer tail '
             'of smaller committees, and the count of twenty two that circulates has no list '
             'behind it. What matters for an answer is not the total but the division of labour: '
             'Nehru took the structure, Patel took rights and the states, Prasad took procedure, '
             'and Ambedkar took the text.')
    return ('Eight committees, four chairmen, one text', svg,
            'Nehru built the frame, Patel settled rights and accession, Prasad ran the House, '
            'Ambedkar wrote the draft.')


def ch02_draft():
    svg, _ = F.flow([
        ('B. N. Rau drafts; the seven member Committee is appointed, 29 August 1947', 'gold'),
        ('The draft is published, February 1948', 'amber'),
        ('The country comments, and the comments are printed for the House', 'green'),
        ('The second reading begins, 15 November 1948', 'crimson'),
    ], 'How the draft was made, and who was allowed to answer it',
        'Five boxes trace the draft from the adviser to the published text and the public '
        'comment that followed it, ending with the opening of the second reading.',
        note='The order surprises candidates: the Committee was appointed in August 1947, before '
             'the adviser had finished. Rau supplied a working draft, the Committee reworked it, '
             'and the published draft of February 1948 was circulated for comment in a way that '
             'no colonial bill had ever been. The comments came back into the House as printed '
             'material, which is why the second reading took eleven months.')
    return ('A draft, a committee, and a country asked to comment', svg,
            'Rau wrote, the Committee reworked, the public replied, and the House sat for eleven '
            'months on the reply.')


def ch02_readings():
    svg, _ = F.timeline([
        ('4 Nov 1948', 'First reading: the House takes the draft as a whole and debates it '
                       'without amending a clause', 'gold'),
        ('15 Nov 1948', 'Second reading opens: clause by clause, amendment by amendment, '
                        '114 sitting days', 'indigo'),
        ('14 Nov 1949', 'Third reading opens; the text is adopted on 26 November 1949', 'green'),
    ], 'Three readings, thirteen months, one text',
        'A horizontal axis places the first, second and third readings of the draft between '
        'November 1948 and November 1949, with the work each stage did.',
        note='The three readings are the spine of every chronology question. The first is '
             'general, the second is where every defeated amendment in chapter 3B was fought, and '
             'the third allows only the correction of errors. The second reading lasted eleven '
             'months because it was the only stage at which the text could still change.')
    return ('The three readings', svg,
            'General debate, clause by clause, and a final vote. The middle stage is where the '
            'Constitution was actually decided.')


def ch02_signing():
    svg, _ = F.story([
        ('26 November 1949', 'The Assembly adopts the Constitution, and the Preamble with it', 'indigo'),
        ('24 January 1950', '284 of 299 members sign the English and the Hindi originals', 'amber'),
        ('24 January 1950', 'The same sitting elects Rajendra Prasad the first President', 'green'),
        ('26 January 1950', 'The Constitution comes into force, twenty years after Purna Swaraj', 'crimson'),
    ], 'The last three months: adoption, signature, commencement',
        'Four numbered panels run from adoption on 26 November 1949 to commencement on 26 '
        'January 1950, separating the three acts that are often collapsed into one.',
        note='Three different acts, three different dates, and a question that asks for one of '
             'them will mark the others wrong. Adoption is 26 November 1949, signature is 24 '
             'January 1950, and commencement is 26 January 1950, the anniversary of the Lahore '
             'resolution of 1930.')
    svg = _plate(svg)
    return ('Adopted, signed, commenced: three dates, not one', svg,
            'The text was finished in November, signed in January, and began to govern two days '
            'later. Only the middle date is the signature.')


FIGS.update({'ch02-ladder': ch02_ladder, 'ch02-seats1946': ch02_seats1946,
             'ch02-elect': ch02_elect, 'ch02-objectives': ch02_objectives,
             'ch02-partition': ch02_partition, 'ch02-committees': ch02_committees,
             'ch02-draft': ch02_draft, 'ch02-readings': ch02_readings,
             'ch02-signing': ch02_signing})


# ---------------------------------------------------------------- chapter 06
def ch06_part2():
    svg, _ = F.stack([
        ('Article 5', 'domicile in India on 26 January 1950, plus birth, parentage or five years residence', 'indigo'),
        ('Article 6', 'migration from Pakistan: automatic before 19 July 1948, registration after it', 'amber'),
        ('Article 7', 'migration to Pakistan after 1 March 1947: citizenship lost, permit restores it', 'crimson'),
        ('Article 8', 'persons of Indian origin abroad: registration at a mission', 'gold'),
        ('Article 9', 'foreign citizenship acquired voluntarily: Indian citizenship ends', 'green'),
        ('Article 10 and 11', 'continuance, acquisition and termination handed to Parliament', 'indigo'),
    ], 'Part II in six bands: who was a citizen on 26 January 1950, and who decides afterwards',
        'Six stacked bands run through Articles 5 to 11, giving each article the test it applied in '
        '1950 and marking where the Constitution stops and Parliament begins.',
        note='The order is the Constitution order and it tells a story. Article 5 settles the general '
             'case, articles 6 to 8 settle the three cases that Partition created, article 9 forbids '
             'dual citizenship, and articles 10 and 11 hand the future to Parliament. Read the last '
             'band first if you are revising: everything since 1955 is a statute made under it.')
    return ('Part II, article by article', svg,
            'Four articles for 1950 and two for the future. The Constitution defines nobody; it only '
            'says who was one at the start.')


def ch06_modes():
    svg, _ = F.flow([
        ('Birth, section 3', 'indigo'),
        ('Descent, section 4', 'amber'),
        ('Registration, section 5', 'green'),
        ('Naturalisation, section 6', 'gold'),
        ('Incorporated territory, section 7', 'crimson'),
    ], 'Five ways in: the Citizenship Act, sections 3 to 7',
        'Five boxes name the five statutory routes to citizenship, in the order of the sections, '
        'from birth to the incorporation of new territory.',
        note='The sections run in the same order as the list, which is how the Act is remembered. '
             'The first two are automatic and depend on where and to whom a person is born. The next '
             'two are applied for. The last is not a route at all for an individual: it is the door '
             'through which a whole territory walks in.')
    return ('Five doors into citizenship', svg,
            'Two automatic, two on application, one for territory. The order of the sections is the '
            'order of the boxes.')


def ch06_dates():
    svg, _ = F.timeline([
        ('26 Jan 1950', 'Part II comes into force and fixes citizenship at commencement only', 'indigo'),
        ('1955', 'The Citizenship Act, which is the law itself and not an amendment', 'amber'),
        ('1986', 'The birth rule tightens to one citizen parent, in force on 1 July 1987', 'green'),
        ('2003', 'The birth rule tightens again, to parentage, in force on 3 December 2004',
         'indigo'),
        ('2005', 'The OCI card is created', 'gold'),
        ('2015', 'The PIO scheme is merged into the OCI card', 'gold'),
        ('2019', 'The CAA is passed, and its rules are notified in 2024', 'crimson'),
    ], 'The Act, and the five amendments that changed it',
        'A vertical spine runs from 1950 to 2024. The first beat is Part II in 1950, the second is '
        'the Act of 1955, which is the law and not an amendment, and then the five amendments, each '
        'with the year of its Act: 1986, in force on 1 July 1987, which tightened the birth rule to '
        'one citizen parent; 2003, in force on 3 December 2004, which took the birth rule to '
        'parentage; 2005, which created the OCI card; 2015, which merged the PIO scheme into it; and '
        '2019, the CAA, whose rules were notified in 2024.',
        note='The pattern is the point. The Constitution has not been amended on citizenship since '
             '1950. Every change in this figure was made by statute under Article 11, which is why a '
             'question that asks what the Constitution says about citizenship has a short answer and '
             'a long footnote.')
    return ('The statute did all the work', svg,
            'Part II frozen, and the Act amended five times: 1986, in force 1 July 1987; 2003, in '
            'force 3 December 2004; 2005, the OCI card; 2015, the PIO merger; 2019, the CAA. 1955 is '
            'the Act and not an amendment.')


def ch06_loss():
    svg, _ = F.tree(('Losing Indian citizenship', 'crimson'), [
        ('Renunciation, section 8', ['by declaration of an adult'], 'amber'),
        ('Termination, section 9', ['automatic on taking another citizenship'], 'crimson'),
        ('Deprivation, section 10', ['by order, for fraud, disloyalty or long absence'], 'indigo'),
    ], 'Three ways out, and only one of them is voluntary',
        'A tree divides the loss of citizenship into renunciation, termination and deprivation, '
        'with the trigger for each written beside it.',
        note='The three are tested by asking who decides. In renunciation the citizen decides. In '
             'termination the foreign naturalisation decides, and the Indian state merely records it. '
             'In deprivation the government decides, and the grounds are listed in the section. '
             'Article 9 of the Constitution is the root of the second.')
    return ('Renounce, terminate, be deprived', svg,
            'One act of the citizen, one act of another state, one order of the Government of India.')


def ch06_single():
    svg, _ = F.delta(
        ('India: one status', [
            ('Citizen of India, and of nothing smaller', 'indigo'),
            ('One set of fundamental rights everywhere', 'green'),
            ('Residence rules only where Article 16(3) allows', 'amber'),
        ]),
        ('The United States: two statuses', [
            ('Citizen of the United States', 'gold'),
            ('Citizen of a state as well', 'crimson'),
            ('State bills of rights can add to the federal one', 'indigo'),
        ]),
        ('The choice made in 1950', '1950', 'indigo'),
        'Single citizenship, and what it rules out',
        'Two panels compare the Indian single citizenship with the American double citizenship, '
        'separated by the year 1950 when the choice was made.',
        note='The choice was political before it was legal. A country that had just been divided on '
             'the question of who belonged could not afford states that defined belonging for '
             'themselves. One citizenship, one franchise and one set of rights was the answer, and '
             'Article 16(3) is the narrow exception that lets a state prefer its own residents in '
             'public employment.')
    return ('One citizenship, not two', svg,
            'India chose one status for the whole Union. The United States kept two, and the '
            'difference shows in residence rules.')


def ch06_oci():
    svg, _ = F.matrix('what the status allows', 'who holds it', {
        (1, 1): ('A citizen may', ['vote and hold constitutional office', 'buy agricultural land',
                                    'take any public employment'], 'green'),
        (-1, 1): ('An OCI may', ['live and work indefinitely', 'buy residential property',
                                  'study, with state quotas closed'], 'indigo'),
        (1, -1): ('A citizen may not', ['hold foreign citizenship at the same time',
                                         'claim a second nationality'], 'amber'),
        (-1, -1): ('An OCI may not', ['vote or contest an election', 'hold constitutional office',
                                       'buy agricultural land'], 'crimson'),
    }, 'The OCI card against citizenship: four squares, one line',
        'A four square matrix sets what a citizen may and may not do against what an Overseas '
        'Citizen of India may and may not do, so that the limit of the card is visible.',
        note='The card is a long term visa with a misleading name, and the matrix is the fastest way '
             'to see why. It carries the right to live and work, and it withholds every right that '
             'belongs to membership: the vote, office, agricultural land and the state quotas. The '
             'Supreme Court has repeatedly declined to read the card as citizenship.')
    return ('What the OCI card is, and is not', svg,
            'Residence without the vote, work without office, property without land. The card is a '
            'visa with a long name.')


def ch06_caa():
    svg, _ = F.flow([
        ('Six communities from Afghanistan, Bangladesh and Pakistan', 'amber'),
        ('Entry on or before 31 December 2014', 'indigo'),
        ('Exempted class under the Passport or Foreigners Act', 'gold'),
        ('Residence for naturalisation cut from eleven years to five', 'green'),
    ], 'The CAA 2019 in four boxes, and the box it does not fill',
        'Four boxes set out the class the Citizenship Amendment Act 2019 covers, the cut off date, '
        'the exempted status required and the concession it gives, which is a shorter residence '
        'requirement and not a grant of citizenship.',
        note='The Act amends the proviso to section 6 of the Citizenship Act. It does not naturalise '
             'anybody, it shortens the wait for a defined class, and it leaves every application to '
             'be made and decided under the rules notified on 11 March 2024. An answer that says the '
             'Act gave citizenship to six communities has answered a different question.')
    return ('What the CAA changes, and what it leaves alone', svg,
            'A shorter wait for a named class, not a grant. The application and the certificate are '
            'still the ordinary route.')


def ch06_settlement():
    svg, _ = F.story([
        ('August 1947', 'Partition creates two states and leaves millions on the wrong side of a line', 'crimson'),
        ('26 January 1950', 'Part II fixes who is a citizen on the day, and only on that day', 'indigo'),
        ('Article 11', 'Parliament is given the whole future of the subject', 'amber'),
        ('1955', 'The Citizenship Act replaces the temporary settlement with a permanent law', 'green'),
    ], 'From a divided country to a statute: how the citizenship settlement was built',
        'Four numbered panels run from Partition to the Citizenship Act of 1955, showing that the '
        'Constitution settled only the day of commencement and left the future to Parliament.',
        note='This is the sequence that explains the chapter. The Assembly could not agree on a '
             'definition of citizenship and did not need to: it had to decide who was a citizen on '
             'the day the Constitution began, and it handed the rest to Parliament. Every later '
             'argument, from the CAA to the NRC, is an argument about what Parliament may do with '
             'that power.')
    svg = _plate(svg)
    return ('The settlement of 1950, in four steps', svg,
            'A date, a power and a statute. The Constitution wrote the first, Parliament wrote the '
            'other two.')


FIGS.update({'ch06-part2': ch06_part2, 'ch06-modes': ch06_modes,
             'ch06-dates': ch06_dates, 'ch06-loss': ch06_loss,
             'ch06-single': ch06_single, 'ch06-oci': ch06_oci,
             'ch06-caa': ch06_caa, 'ch06-settlement': ch06_settlement})


# ---------------------------------------------------------------- chapter 07
def ch07_articles():
    svg, _ = F.stack([
        ('Article 1', 'names the Union, its States and its territory', 'indigo'),
        ('Article 2', 'admits new States, and establishes States that did not exist', 'amber'),
        ('Article 3', 'alters boundaries, splits, merges and renames', 'green'),
        ('Article 4', 'says that a law under 2 or 3 is not an amendment of the Constitution', 'crimson'),
    ], 'Four articles, one power: how the map is changed',
        'Four stacked bands give Articles 1 to 4 in order, from the description of the Union to the '
        'clause that keeps a change of the map outside Article 368.',
        note='The fourth band is the one that decides most questions. Because Article 4 says that a '
             'law under Article 2 or 3 is not an amendment for the purposes of Article 368, a state '
             'can be created, split or renamed by an ordinary statute passed by a simple majority. '
             'Telangana, Uttarakhand, Jharkhand and Chhattisgarh were all made that way.')
    return ('Articles 1 to 4, and the clause that does the work', svg,
            'Describe, admit, adjust, and exempt from amendment. The last verb is why the map moves '
            'by ordinary law.')


def ch07_procedure():
    svg, _ = F.flow([
        ('The President recommends the bill', 'gold'),
        ('The state legislature is asked for its views', 'amber'),
        ('Parliament passes it by simple majority', 'indigo'),
        ('The President assents, and the map changes', 'green'),
    ], 'The Article 3 procedure, and the box that is only consultative',
        'Four boxes run from the President recommendation to assent, and the second box carries the '
        'point that the state legislature is consulted and cannot refuse.',
        decision_at=1,
        note='The second box is drawn as a decision because that is how it is examined, and the '
             'answer is always the same: the reference is mandatory, the view is not binding, and '
             'Parliament may reject it. The proviso also lets the President fix the period within '
             'which the state must reply, so a state that refuses to reply cannot stop the bill.')
    return ('Recommendation, consultation, statute, assent', svg,
            'The state is heard and not obeyed. That single fact is the whole criticism of '
            'Article 3, and the reason the power has never been struck down.')


def ch07_territory():
    svg, _ = F.tree(('The territory of India', 'indigo'), [
        ('The States', ['28 of them, with their own legislatures'], 'green'),
        ('The Union Territories', ['8 of them, administered by the President'], 'amber'),
        ('Acquired territory', ['any territory that may be acquired'], 'crimson'),
    ], 'Article 1(3): three kinds of territory, and one of them is open ended',
        'A tree divides the territory of India into the States, the Union Territories and any '
        'territory that may be acquired, which is the clause that allowed Goa, Sikkim and '
        'Puducherry to come in.',
        note='"Territory of India" is wider than "Union of India". The Union of India is the States, '
             'and the territory of India adds the union territories and any territory acquired. The '
             'distinction is asked directly, and it also explains why a union territory is not a '
             'State in the federal sense and has no representation in the Council of States.')
    return ('What the territory of India contains', svg,
            'States, union territories, and whatever may be acquired. The third branch is the one '
            'that grew the country.')


def ch07_delta():
    svg, _ = F.delta(
        ('1950: four classes of unit', [
            ('Part A: 9 provinces', 'indigo'),
            ('Part B: 8 princely states', 'amber'),
            ('Part C: 10 chief commissioners provinces', 'gold'),
            ('Part D: Andaman and Nicobar', 'green'),
        ]),
        ('2026: two classes', [
            ('28 States, all equal', 'green'),
            ('8 Union Territories', 'amber'),
            ('No Part A, B, C or D', 'indigo'),
            ('One citizenship throughout', 'crimson'),
        ]),
        ('The States Reorganisation Act, 1956', '1956', 'crimson'),
        'From four classes of unit to two, and the statute that did it',
        'Two panels compare the four classes of unit created in 1950 with the two classes that '
        'exist after the reorganisation of 1956 and its successors.',
        note='The 1950 map was a hierarchy. Part A units were provinces, Part B were princely states '
             'with rulers, Part C were chief commissioners provinces, and Part D was a single '
             'island territory. The 1956 Act abolished the classes and made states of one kind, '
             'which is the change that made the Union of States real.')
    return ('One kind of state, at last', svg,
            'Four classes in 1950, two in 2026. The reorganisation did not just move lines; it '
            'abolished a hierarchy.')


def ch07_map():
    svg, _ = F.matrix('where the territory is', 'how the change is made', {
        (1, 1): ('Inside India, by statute', ['new states, split states, renamed states',
                                              'Article 3 and Article 4'], 'green'),
        (-1, 1): ('Outside India, by statute', ['a boundary settlement, not a cession',
                                                 'Maganbhai Patel, 1969'], 'gold'),
        (1, -1): ('Inside India, by amendment', ['no example: Article 4 excludes it',
                                                  'the route not used'], 'amber'),
        (-1, -1): ('Outside India, by amendment', ['cession of Indian territory',
                                                    'Berubari, 1960, and the Ninth Amendment'], 'crimson'),
    }, 'Redrawing the map: four routes, two of them real',
        'A matrix sets internal and external changes against statute and amendment, placing new '
        'states, boundary settlements and cession in the squares where the case law puts them.',
        note='The top left square is the ordinary business of Indian politics. The bottom right is '
             'the Berubari square: giving Indian territory to a foreign country needs an amendment, '
             'which is why the Ninth Amendment Act was passed in 1960. The top right square is '
             'Maganbhai Patel: settling where a boundary runs is not the same as giving up land.')
    return ('Four ways to change the map', svg,
            'New states by statute, cession by amendment, and a boundary settlement by executive '
            'action; the fourth square, a change inside India made by amendment, has no example, '
            'because Article 4 excludes it.')


def ch07_reorg():
    svg, _ = F.timeline([
        ('1948 and 1949', 'The Dhar Commission and the JVP Committee both refuse to make language '
                          'the sole basis of a state', 'amber'),
        ('1953', 'Andhra is created after Potti Sriramulu dies on hunger strike, and the principle '
                 'is conceded', 'gold'),
        ('1956', 'The Fazl Ali Commission report is enacted as the States Reorganisation Act', 'indigo'),
        ('1960 to 1987', 'Bombay is split, Punjab is divided, Himachal, Sikkim and Goa come in', 'green'),
        ('2000 to 2019', 'Three states in 2000, Telangana in 2014, and two union territories in 2019',
         'crimson'),
    ], 'Seventy years of redrawing the map',
        'A spine of five dates runs from the commissions of 1948 and 1949 to the reorganisation of '
        '2019, naming the decision and the instrument at each stage.',
        note='The sequence has a shape. The commissions of 1948 and 1949 said no to language, '
             'Andhra in 1953 said yes in practice, and the commission of 1953 said yes in principle '
             'while insisting on national unity. Every reorganisation since has been an argument '
             'about which of the two, language or viability, would decide the line.')
    return ('From no to language, to language as one factor', svg,
            'Andhra broke the principle in 1953; the Act of 1956 accepted it with conditions, and '
            'the map has been negotiated ever since.')


def ch07_story():
    svg, _ = F.story([
        ('1947', 'The country inherits provinces, princely states and a plan for neither', 'crimson'),
        ('1950', 'The Constitution creates four classes of unit and one citizenship', 'indigo'),
        ('1953', 'Andhra is created, and the linguistic principle becomes unstoppable', 'amber'),
        ('1956', 'Fourteen states and six union territories replace the four classes', 'green'),
        ('2019', 'Jammu and Kashmir becomes two union territories, and the count settles at 28 and 8',
         'gold'),
    ], 'How the map was made, in five moves',
        'Five numbered panels run from the inheritance of 1947 to the reorganisation of 2019, giving '
        'the decision that changed the map at each stage.',
        note='The story is not a story of planning. Each step answered the previous crisis: the '
             'classes of 1950 answered the princely states, Andhra answered the language movement, '
             'the Act of 1956 answered Andhra, and the union territories of 2019 answered a '
             'political settlement in the north. A constitution that can redraw itself by statute '
             'is a constitution that has decided to absorb its crises rather than to resist them.')
    svg = _plate(svg)
    return ('Five moves that made the present map', svg,
            'Inheritance, classification, concession, consolidation, and one more redrawing. The '
            'map is a record of crises answered.')


FIGS.update({'ch07-articles': ch07_articles, 'ch07-procedure': ch07_procedure,
             'ch07-territory': ch07_territory, 'ch07-delta': ch07_delta,
             'ch07-map': ch07_map, 'ch07-reorg': ch07_reorg,
             'ch07-story': ch07_story})


# ---------------------------------------------------------------- chapter 08b
def ch08b_matrix():
    svg, _ = F.matrix('how the law treats the two groups', 'whether the difference is justified', {
        (1, 1): ('Different treatment, justified', ['reservation for backward classes',
                                                     'special provision for women'], 'green'),
        (-1, 1): ('Same treatment, justified', ['one criminal law for all', 'one tax rate'], 'indigo'),
        (1, -1): ('Different treatment, unjustified', ['discrimination: the Article 14 vice',
                                                        'no differentia, or no nexus'], 'crimson'),
        (-1, -1): ('Same treatment, unjustified', ['a neutral rule with a unequal effect',
                                                    'the newest battleground'], 'gold'),
    }, 'Article 14: classification is permitted, discrimination is not',
        'A matrix sets different and same treatment against justified and unjustified difference, '
        'placing reservation, neutral law and discrimination in their proper squares.',
        note='The left column is the part candidates forget. Article 14 does not require that every '
             'law treat everybody alike; it requires that a difference have an intelligible basis '
             'and a rational connection with the object of the law. The bottom right square is the '
             'newest one, where a rule that is neutral on its face is attacked for its unequal '
             'effect.')
    return ('Four squares under Article 14', svg,
            'Different treatment is lawful when it is justified. The vice is not difference but '
            'difference without a reason the court can test.')


def ch08b_15():
    svg, _ = F.stack([
        ('15(1)', 'no discrimination by the State on religion, race, caste, sex or place of birth', 'indigo'),
        ('15(2)', 'no disability in shops, restaurants, hotels and wells, tanks and roads', 'amber'),
        ('15(3)', 'special provisions for women and children are permitted', 'green'),
        ('15(4)', 'special provisions for backward classes, Scheduled Castes and Tribes', 'gold'),
        ('15(5)', 'reservation in education, including private institutions, but not minority ones', 'crimson'),
        ('15(6)', 'ten per cent for economically weaker sections, added in 2019', 'indigo'),
    ], 'Article 15 in six bands: the prohibition and its five exceptions',
        'Six stacked bands give Article 15 from the general prohibition to the five clauses that '
        'permit the State to treat some groups differently.',
        note='The structure is the lesson. Clause 1 forbids discrimination, clause 2 extends the '
             'forbidding to private premises that are open to the public, and clauses 3 to 6 are '
             'the Constitution telling the State where it may discriminate and for what purpose. '
             'An answer that calls reservation an exception to equality has missed the point: '
             'clauses 3 to 6 are part of the guarantee.')
    return ('The prohibition and its permissions', svg,
            'One prohibition, five permissions. Clause 3 for women and children, 4 for backward '
            'classes, 5 for education, 6 for the economically weaker.')


def ch08b_19():
    svg, _ = F.tree(('Article 19(1): six freedoms', 'indigo'), [
        ('Speech and expression', ['19(2): sovereignty, security, public order, decency, contempt'], 'indigo'),
        ('Assembly and association', ['19(3) and 19(4): public order and sovereignty'], 'amber'),
        ('Movement and residence', ['19(5): public interest and protection of tribal areas'], 'green'),
        ('Profession and trade', ['19(6): professional qualification, and the State monopoly'], 'crimson'),
    ], 'Six freedoms, four clauses of restriction',
        'A tree sets the freedoms of Article 19(1) against the restriction clauses that qualify '
        'them, so that each freedom is read with its own limit.',
        note='The freedoms were seven until 1978, when the right to property was removed by the '
             'Forty fourth Amendment. The restriction clauses are not exceptions read into the '
             'right: they are part of it, and a law that falls outside the relevant clause cannot '
             'restrict the freedom at all. That is the single most examined sentence in the '
             'article.')
    return ('The six freedoms and their own limits', svg,
            'Every freedom carries the clause that limits it. A restriction must fit its own '
            'clause, not just be reasonable.')


def ch08b_22():
    svg, _ = F.delta(
        ('Ordinary arrest: 22(1) and (2)', [
            ('Grounds of arrest to be communicated', 'indigo'),
            ('Right to a lawyer of choice', 'green'),
            ('Production before a magistrate in 24 hours', 'amber'),
        ]),
        ('Preventive detention: 22(4) to (7)', [
            ('Detention without charge, on suspicion', 'crimson'),
            ('Three months without an advisory board, two after 1978', 'gold'),
            ('Grounds within five days, and a right to representation', 'amber'),
        ]),
        ('Article 22, the compromise of 1949', '1949', 'crimson'),
        'Article 22: the rights of an arrested person, and the exception beside them',
        'Two panels compare the safeguards for an ordinary arrest with the regime of preventive '
        'detention, showing that the Constitution protects the first and permits the second.',
        note='The article is the clearest survival of the colonial order in Part III. The Assembly '
             'knew what preventive detention had been used for and wrote it into the text anyway, '
             'with safeguards that have been described ever since as inadequate. The Forty fourth '
             'Amendment shortened the period without an advisory board from three months to two, '
             'and left the institution standing.')
    return ('Two regimes in one article', svg,
            'An arrest has rights. A suspicion has a procedure. The Constitution wrote both, and '
            'the second is why Article 22 is examined as a compromise.')


def ch08b_21():
    svg, _ = F.timeline([
        ('1950', 'A.K. Gopalan: liberty and procedure are separate compartments', 'crimson'),
        ('1978', 'Maneka Gandhi: procedure must be fair, just and reasonable', 'amber'),
        ('1979 to 1997', 'Speedy trial, legal aid, livelihood, environment and dignity are read in', 'indigo'),
        ('2002', 'Article 21A: free education for children of six to fourteen', 'green'),
        ('2017', 'Puttaswamy: privacy is a fundamental right under Article 21', 'gold'),
    ], 'Article 21 from a narrow rule to the heart of Part III',
        'A spine of five dates runs from the first interpretation of Article 21 in 1950 to the '
        'privacy judgment of 2017, naming what each case added.',
        note='The expansion is the most important story in Indian constitutional law. In 1950 the '
             'article protected liberty against a procedure, whatever the procedure was. In 1978 '
             'the procedure itself had to be fair, and from that point the article became the '
             'source of rights the Assembly never wrote: privacy, livelihood, a clean environment, '
             'speedy trial and legal aid.')
    return ('How Article 21 grew', svg,
            'From procedure to substance in twenty eight years, and then to privacy in 2017. The '
            'text never changed.')


def ch08b_14test():
    svg, _ = F.flow([
        ('A law treats one class differently from another', 'gold'),
        ('Differentia: is the class distinct?', 'indigo'),
        ('Nexus: does the difference serve the object?', 'amber'),
        ('Then it is a classification, and Article 14 allows it', 'green'),
    ], 'The two question test for a classification',
        'Four boxes run from a law that treats a class differently to the conclusion that it is a '
        'valid classification, with the two questions a court asks in between.',
        decision_at=1,
        note='The test is short and it is applied to every equality case. First, is there an '
             'intelligible differentia between those included and those left out? Second, does the '
             'differentia have a rational relation to the object the law seeks to achieve? If both '
             'answers are yes, the law is a classification. If either is no, it is discrimination '
             'and Article 14 strikes it down.')
    return ('Two questions decide every equality case', svg,
            'Differentia and nexus. Answer both and the classification stands; fail either and it '
            'falls.')


def ch08b_story():
    svg, _ = F.story([
        ('6 December 1948', 'The Assembly refuses to write due process into Article 21', 'crimson'),
        ('1950', 'Gopalan reads the refusal literally: procedure is whatever the law says', 'amber'),
        ('1978', 'Maneka Gandhi reads fairness into the procedure, and the text changes meaning', 'green'),
        ('2017', 'Puttaswamy finds privacy in the same sentence, by a bench of nine', 'indigo'),
    ], 'One sentence, four readings: the story of Article 21',
        'Four numbered panels follow Article 21 from the refusal of due process in 1948 to the '
        'privacy judgment of 2017, showing that the text stayed still while its meaning moved.',
        note='The Assembly was asked to write "without due process of law" and refused, on the '
             'argument that a court should not be able to sit in judgment on the substance of a '
             'statute. Thirty years later the Court achieved a similar result by holding that the '
             'procedure itself must be fair. The story is the best example in the course of a text '
             'that means what the institution reading it says it means.')
    svg = _plate(svg)
    return ('A refusal, a reading, and a reversal', svg,
            'The words did not change. The institution that reads them did, and the meaning '
            'followed.')


FIGS.update({'ch08b-matrix': ch08b_matrix, 'ch08b-15': ch08b_15,
             'ch08b-19': ch08b_19, 'ch08b-22': ch08b_22,
             'ch08b-21': ch08b_21, 'ch08b-14test': ch08b_14test,
             'ch08b-story': ch08b_story})


# ---------------------------------------------------------------- chapter 08c
def ch08c_2324():
    svg, _ = F.stack([
        ('23(1)', 'traffic in human beings, begar and every similar form of forced labour', 'crimson'),
        ('23(2)', 'compulsory service for public purposes is permitted, and only for that', 'amber'),
        ('24', 'no child below fourteen in a factory, a mine or hazardous work', 'indigo'),
        ('The statutes', 'bonded labour abolished in 1976, child labour regulated in 1986', 'green'),
    ], 'Articles 23 and 24: the two rights against exploitation',
        'Four stacked bands give the prohibition of traffic and forced labour, the public purpose '
        'exception, the bar on child labour and the statutes that enforce both.',
        note='These are two of the four rights that reach private persons, which is why they matter '
             'to a bonded labourer. The Supreme Court held in 1982 that payment of less than the '
             'minimum wage is a form of begar, reading the article as a guarantee against economic '
             'exploitation and not only against physical coercion.')
    return ('Exploitation, and the exception that proves the rule', svg,
            'Traffic and begar are forbidden outright, child labour below fourteen is forbidden, '
            'and compulsory service survives only for a public purpose.')


def ch08c_25():
    svg, _ = F.tree(('Article 25: freedom of religion', 'indigo'), [
        ('The freedom', ['conscience, profession, practice, propagation'], 'green'),
        ('The limits', ['public order, morality, health, other rights'], 'crimson'),
        ('25(2)(a)', ['the State may regulate secular activity'], 'amber'),
        ('25(2)(b)', ['welfare and reform, temples open to all classes'], 'gold'),
    ], 'Article 25: the freedom, and the limits written into it',
        'A tree sets the elements of the religious freedom against the limits of public order, '
        'morality and health, and against the two clauses that let the State regulate and reform.',
        note='The structure is the lesson. The freedom is not absolute and it is not a licence to do '
             'anything in the name of religion: the limits are in the article, and clause 2 gives '
             'the State power over the secular part of a religious institution and over social '
             'reform. That is how temple entry became constitutional without an amendment.')
    return ('Freedom of religion, and where it stops', svg,
            'Conscience, profession, practice and propagation, bounded by public order, morality '
            'and health, and by the State power to reform.')


def ch08c_26():
    svg, _ = F.flow([
        ('Establish institutions', 'indigo'),
        ('Maintain them', 'amber'),
        ('Manage their own affairs', 'green'),
        ('Own and administer property', 'gold'),
    ], 'Article 26: four rights of a religious denomination',
        'Four boxes give the rights of a denomination under Article 26, from establishing and '
        'maintaining institutions to managing its affairs and its property.',
        note='The four rights belong to a denomination, which is a body with a common faith, a '
             'common organisation and a distinctive name, and not to an individual. The difference '
             'between Article 25 and Article 26 is asked directly: 25 is the person and 26 is the '
             'community, and the property clause in 26 generates most of the litigation.')
    return ('The denomination and its four rights', svg,
            'Establish, maintain, manage, own. Article 25 protects the believer and Article 26 the '
            'body of believers.')


def ch08c_timeline():
    svg, _ = F.timeline([
        ('1954', 'Shirur Mutt invents the essential practices test', 'indigo'),
        ('1986', 'Bijoe Emmanuel: an anthem and a conscience', 'green'),
        ('1994', 'Ayodhya: the mosque and the doctrine', 'amber'),
        ('2018', 'Sabarimala: the test is questioned and referred', 'crimson'),
        ('2019', 'Ayodhya: the Court decides title and leaves faith alone', 'gold'),
    ], 'The religious freedom cases, 1954 to 2019',
        'A spine of five dates runs from the essential practices test of 1954 to the title suit of '
        '2019, giving the holding of each case in one line.',
        note='The sequence is a story about judicial method. In 1954 the Court began to decide what '
             'was essential to a religion. In 2018 a bench questioned whether a court should decide '
             'that question at all and referred it to a larger bench, where it still waits. The '
             'doctrine has not been overruled and it is no longer applied with confidence.')
    return ('Five cases, one doubtful doctrine', svg,
            'A test applied for sixty years, questioned in 2018, still awaiting a larger bench.')


def ch08c_30():
    svg, _ = F.delta(
        ('A majority institution', [
            ('Regulated by the State', 'indigo'),
            ('Admissions prescribed by law', 'amber'),
            ('Aid may carry conditions', 'gold'),
        ]),
        ('A minority institution', [
            ('Right to establish and administer', 'green'),
            ('Its own admission policy, within the law', 'crimson'),
            ('No discrimination in aid', 'indigo'),
        ]),
        ('Article 30, written in 1949', '1949', 'green'),
        'Article 30: what a minority institution may insist on',
        'Two panels set an ordinary institution against a minority institution, showing the rights '
        'of establishment, administration and admission that Article 30 protects.',
        note='The right belongs to religious and linguistic minorities, and it is a right to '
             'establish and administer, not a licence to maladminister. The Court has held that '
             'regulation for standards is permitted and regulation that destroys the minority '
             'character is not. The exclusion of minority institutions from Article 15(5) follows '
             'the same logic.')
    return ('Two kinds of institution, two sets of rules', svg,
            'A minority institution controls its admissions and administration. The State may '
            'regulate for standards and may not take the character away.')


def ch08c_matrix():
    svg, _ = F.matrix('who makes the claim', 'what is claimed', {
        (1, 1): ('The individual, religion', ['Article 25: conscience, practice, propagation',
                                               'Article 27: no tax for a religion'], 'green'),
        (-1, 1): ('The denomination, religion', ['Article 26: institutions, affairs, property',
                                                  'Article 28: no forced worship in school'], 'indigo'),
        (1, -1): ('The individual, culture', ['Article 29(1): conserve language and culture',
                                               'Article 29(2): no exclusion from State institutions'], 'amber'),
        (-1, -1): ('The group, culture and education', ['Article 30: establish and administer',
                                                         'minority institutions, aided or unaided'], 'crimson'),
    }, 'Religious and cultural rights: four claims, four articles',
        'A matrix sets individual and group claims against religion and culture, placing Articles '
        '25 to 30 in the square where each belongs.',
        note='Candidates lose marks by using the wrong article for the claim. A person prevented '
             'from practising his faith is an Article 25 case. A denomination whose property is '
             'taken is an Article 26 case. A language community that wants a school is an Article '
             '29 or 30 case depending on whether it is a minority.')
    return ('Which article for which claim', svg,
            'Individual or group, religion or culture. The four squares are Articles 25 to 30, and '
            'the answer follows from the claim.')


def ch08c_story():
    svg, _ = F.story([
        ('1949', 'The Assembly writes freedom of religion and permits reform', 'indigo'),
        ('1954', 'The Court invents the essential practices test', 'amber'),
        ('1986', 'A conscience is protected against a national ritual', 'green'),
        ('2018', 'The test is questioned and sent to a larger bench', 'crimson'),
    ], 'The story of the essential practices test',
        'Four numbered panels follow the doctrine from its invention in 1954 to the reference of '
        '2018, showing how a court became the arbiter of what counts as religion.',
        note='The doctrine is the most criticised in Part III and the most useful to understand. '
             'Once a court decides what is essential to a faith it must read the theology it is '
             'protecting, and the reading becomes contestable. The alternative is to defer to the '
             'community, which has its own problems. The reference of 2018 exists because both '
             'answers are unsatisfying.')
    svg = _plate(svg)
    return ('Four panels on a doubtful doctrine', svg,
            'Written in 1949, invented in 1954, doubted in 2018. Still the law and no longer '
            'certain.')


FIGS.update({'ch08c-2324': ch08c_2324, 'ch08c-25': ch08c_25,
             'ch08c-26': ch08c_26, 'ch08c-timeline': ch08c_timeline,
             'ch08c-30': ch08c_30, 'ch08c-matrix': ch08c_matrix,
             'ch08c-story': ch08c_story})


# ---------------------------------------------------------------- chapter 08a
def ch08a_12():
    svg, _ = F.tree(('State, Article 12', 'indigo'), [
        ('The Union', ['the Government and Parliament'], 'green'),
        ('The States', ['the Government and the legislature'], 'amber'),
        ('Local authorities', ['panchayats and municipalities'], 'gold'),
        ('Other authorities', ['bodies created by statute and under control'], 'crimson'),
    ], 'What counts as the State for the purpose of Part III',
        'A tree sets out the four limbs of the definition of State in Article 12, from the Union '
        'and the States to local authorities and the open ended fourth limb.',
        note='The fourth limb is where the litigation lives. The courts have read it to include a '
             'statutory corporation, a society that is functionally a department of government, and '
             'a private body that performs a public function with State support. The test is '
             'functional and not formal, which is why a cricket board was held not to be a State '
             'while an electricity board was.')
    return ('Four limbs, and the open one', svg,
            'Union, States, local bodies, and any other authority. The fourth limb decides the '
            'hard cases.')


def ch08a_13():
    svg, _ = F.stack([
        ('13(1)', 'pre constitutional law is void to the extent of the inconsistency', 'indigo'),
        ('13(2)', 'the State may not make a law that takes away a right', 'amber'),
        ('13(3)', 'law includes ordinance, order, bye law, rule, regulation, custom and usage', 'green'),
        ('13(4)', 'an amendment under Article 368 is not law for this purpose', 'crimson'),
    ], 'Article 13 in four bands: what the word law covers, and what it does not',
        'Four stacked bands give Article 13 from the voiding of inconsistent pre constitutional law '
        'to the clause that keeps constitutional amendments outside its reach.',
        note='Clause 4 was inserted by the Twenty fourth Amendment in 1971, after the Court had held '
             'that a constitutional amendment was law within the meaning of Article 13. Once '
             'amendments were outside Article 13, the question became whether they were outside all '
             'review, and the answer was the basic structure doctrine of 1973.')
    return ('What Article 13 covers', svg,
            'Existing law, future law, the definition of law, and the amendment kept outside it.')


def ch08a_writs():
    svg, _ = F.flow([
        ('Habeas corpus: produce the body', 'green'),
        ('Mandamus: command a duty', 'indigo'),
        ('Prohibition: stop a court', 'amber'),
        ('Certiorari: quash an order', 'gold'),
        ('Quo warranto: by what authority', 'crimson'),
    ], 'Five writs, five different jobs',
        'Five boxes give the five writs available under Articles 32 and 226, each with the single '
        'job it does, from producing a detained person to questioning a claim to office.',
        note='The order is a memory aid and not a hierarchy. Habeas corpus lies against detention, '
             'mandamus against a public duty that has been refused, prohibition to stop proceedings '
             'that are continuing, certiorari to quash an order already made, and quo warranto '
             'against a person who claims a public office without authority. Prohibition is '
             'preventive and certiorari is curative.')
    return ('The five writs', svg,
            'Produce, command, stop, quash, question. Each writ answers a different failure of '
            'public authority.')


def ch08a_32():
    svg, _ = F.delta(
        ('Article 32: the Supreme Court', [
            ('Only a fundamental right', 'indigo'),
            ('A right in itself, not a remedy', 'green'),
            ('The Court may not refuse to hear', 'crimson'),
        ]),
        ('Article 226: the High Court', [
            ('A fundamental right or any legal right', 'gold'),
            ('A power of the court, not a right of the person', 'amber'),
            ('Wider, and discretionary', 'green'),
        ]),
        ('The two remedies, side by side', '1950', 'indigo'),
        'Article 32 and Article 226: two doors to a writ',
        'Two panels compare the Supreme Court remedy under Article 32 with the High Court power '
        'under Article 226, showing the narrower scope and stronger right of the first.',
        note='Article 32 is itself a fundamental right, which is why it cannot be refused when a '
             'fundamental right is violated, and Article 226 is not, which is why a High Court may '
             'decline. The difference in scope is the one that matters in practice: a contract '
             'dispute can go to a High Court under 226 and cannot go to the Supreme Court under 32.')
    return ('Two writ jurisdictions', svg,
            'A right to the Supreme Court for fundamental rights, a discretionary power in the High '
            'Court for any legal right.')


def ch08a_3334():
    svg, _ = F.tree(('The State and the rest of Part III', 'crimson'), [
        ('Article 33', ['Parliament may restrict the rights of the armed forces and police'], 'amber'),
        ('Article 34', ['indemnity for acts done under martial law'], 'indigo'),
        ('Article 35', ['only Parliament may legislate to give effect to the restrictions'], 'green'),
    ], 'Three articles that hand powers to Parliament alone',
        'A tree gives the three provisions that complete Part III, on the armed forces, martial law '
        'and the exclusive legislative competence of Parliament.',
        note='Article 35 is the one that is asked. Only Parliament, and not a state legislature, may '
             'make a law to give effect to the restrictions in Part III, which is why a state cannot '
             'invent its own restriction on a fundamental right. Article 33 is why a soldier does '
             'not hold Article 19 in the same measure as a civilian, and Article 34 is the reason a '
             'martial law administration can be indemnified.')
    return ('The three closing articles', svg,
            'Armed forces, martial law, and Parliament alone. Article 35 keeps the states out of '
            'fundamental rights.')


def ch08a_matrix():
    svg, _ = F.matrix('what happens to the law', 'which doctrine applies', {
        (1, 1): ('Only part of the law dies', ['severability: the valid part survives'], 'green'),
        (-1, 1): ('The law is dormant', ['eclipse: it revives if the right is amended'], 'amber'),
        (1, -1): ('The right is given up', ['waiver: not permitted, Basheshar Nath 1959'], 'crimson'),
        (-1, -1): ('A judgment is limited in time', ['prospective overruling, Golaknath 1967'], 'indigo'),
    }, 'Four answers to a law that conflicts with a right',
        'A matrix sets what happens to an inconsistent law against the doctrine that governs it, '
        'placing severability, eclipse, waiver and prospective overruling in their squares.',
        note='These four doctrines decide what a court does after it finds a conflict, and they are '
             'asked as separately as the rights themselves. A law that is void to the extent of the '
             'inconsistency survives in part. A law that is eclipsed is not dead but suspended. A '
             'right cannot be waived. And a judgment that changes the law may be made prospective '
             'so that past transactions are not disturbed.')
    return ('What a court does with an inconsistent law', svg,
            'Cut it down, suspend it, refuse the waiver, or limit the judgment in time.')


def ch08a_story():
    svg, _ = F.story([
        ('1951', 'Shankari Prasad: an amendment is not law, so land reform survives', 'indigo'),
        ('1967', 'Golaknath: an amendment is law, and rights cannot be taken away', 'amber'),
        ('1971', 'The Twenty fourth Amendment puts amendments outside Article 13', 'green'),
        ('1973', 'Kesavananda: the amendment power is wide, and the basic structure is not', 'crimson'),
    ], 'The four steps that produced the basic structure',
        'Four numbered panels follow the conflict between Article 13 and Article 368 from 1951 to '
        '1973, showing how each step produced the next.',
        note='The sequence is the most important in Indian constitutional history. Each time the '
             'Court asserted a limit, Parliament amended the Constitution to remove it, until in '
             '1973 the Court accepted the power and invented the one limit that Parliament could '
             'not remove. Article 13 is where the argument started, which is why this chapter comes '
             'before the chapter on amendment.')
    svg = _plate(svg)
    return ('Four steps to the basic structure', svg,
            'A case, a reversal, an amendment, and a doctrine. Article 13 begins the story that '
            'Article 368 ends.')


FIGS.update({'ch08a-12': ch08a_12, 'ch08a-13': ch08a_13, 'ch08a-writs': ch08a_writs,
             'ch08a-32': ch08a_32, 'ch08a-3334': ch08a_3334,
             'ch08a-matrix': ch08a_matrix, 'ch08a-story': ch08a_story})


# ---------------------------------------------------------------- chapter 09
def ch09_map():
    svg, _ = F.tree(('Part IV: sixteen articles', 'indigo'), [
        ('Socialistic', ['38, 39, 39A, 41, 42, 43, 43A, 47'], 'crimson'),
        ('Gandhian', ['40, 43, 43B, 46, 47, 48'], 'green'),
        ('Liberal and intellectual', ['44, 45, 48, 48A, 49, 50, 51'], 'amber'),
    ], 'Three families of directive, and the articles in each',
        'A tree groups the directives of Part IV into their three conventional families, the '
        'socialistic, the Gandhian and the liberal intellectual, with the articles in each.',
        note='The classification is a teaching device rather than a text, but it is the one the '
             'papers use. The socialistic group tells the State to redistribute and to secure a '
             'living, the Gandhian group tells it to build from the village, and the liberal group '
             'tells it to codify, to conserve and to keep the judiciary separate.')
    return ('Three families of directive', svg,
            'Redistribution, the village, and the liberal State. Every answer on Part IV can be '
            'organised by these three.')


def ch09_37():
    svg, _ = F.flow([
        ('A directive in Part IV', 'indigo'),
        ('Not enforceable in a court, Article 37', 'crimson'),
        ('Fundamental in governance, and a guide to interpretation', 'amber'),
        ('A statute, a scheme or a judgment gives it effect', 'green'),
    ], 'How a directive that cannot be enforced still binds the State',
        'Four boxes trace a directive from the text of Part IV through the bar on enforcement to '
        'its use in interpretation and its implementation by statute.',
        note='Article 37 says two things that pull in opposite directions: the directives are not '
             'enforceable by any court, and they are nevertheless fundamental in the governance of '
             'the country. The courts have resolved the tension by using Part IV as an aid to '
             'interpretation, as a source of the reasonableness of a restriction, and as a '
             'legitimate basis for a policy that a later government may not abandon without '
             'reason.')
    return ('Not enforceable, still binding', svg,
            'A court cannot order a directive. It can read the Constitution in its light, and '
            'Parliament can legislate on it.')


def ch09_matrix():
    svg, _ = F.matrix('what the law does', 'which part of the Constitution decides', {
        (1, 1): ('Gives effect to 39(b) or (c)', ['protected by Article 31C',
                                                    'cannot fall on 14 or 19 alone'], 'green'),
        (-1, 1): ('Gives effect to any other directive', ['the extension of 1976 was struck down',
                                                           'Minerva Mills, 1980'], 'crimson'),
        (1, -1): ('Restricts a fundamental right', ['tested under the right itself',
                                                     'reasonableness and proportionality'], 'amber'),
        (-1, -1): ('Destroys a fundamental right', ['void, and no directive can save it',
                                                     'the balance is basic structure'], 'indigo'),
    }, 'Directives against rights: four squares and one balance',
        'A matrix sets laws that implement directives against laws that restrict rights, placing '
        'the Article 31C protection, the Minerva Mills limit and the basic structure balance in '
        'their squares.',
        note='The fourth square is the one to remember. No directive can be used to destroy a '
             'fundamental right, because the balance between Parts III and IV is itself part of the '
             'basic structure. The third square is ordinary: a law that restricts a right is tested '
             'under that right, and a directive in the background may help to show that the '
             'restriction is reasonable.')
    return ('The balance between Parts III and IV', svg,
            'Article 31C protects two directives and no more. Every other directive has to live '
            'with the rights.')


def ch09_timeline():
    svg, _ = F.timeline([
        ('1971', 'The Twenty fifth Amendment inserts Article 31C for 39(b) and (c)', 'amber'),
        ('1976', 'The Forty second Amendment adds 39A, 43A, 48A and the ten duties', 'crimson'),
        ('1978', 'The Forty fourth Amendment inserts Article 38(2) on inequality', 'indigo'),
        ('2002', 'The Eighty sixth Amendment adds Article 21A and the eleventh duty', 'green'),
        ('2011', 'The Ninety seventh Amendment adds 43B on co operatives', 'gold'),
    ], 'Five amendments that changed Part IV and Part IVA',
        'A spine of five dates runs from the insertion of Article 31C in 1971 to the co operative '
        'directive of 2011, naming what each amendment added.',
        note='Part IV has been amended less often than Part III and more consequentially. The '
             'amendment of 1976 is the largest, because it added three directives and the whole of '
             'the fundamental duties. The amendment of 2002 is the only one that moved a directive '
             'into the enforceable part, by turning the right to education into Article 21A.')
    return ('Five amendments to the directive part', svg,
            '1971, 1976, 1978, 2002, 2011. The biggest is 1976, and the most important is 2002.')


def ch09_duties():
    svg, _ = F.stack([
        ('51A(a) to (c)', 'respect the Constitution and the national symbols, cherish the freedom '
                          'struggle, uphold sovereignty', 'indigo'),
        ('51A(d) and (e)', 'defend the country, and promote harmony and the dignity of women', 'amber'),
        ('51A(f) to (h)', 'preserve the composite culture, protect the environment, develop '
                          'scientific temper', 'green'),
        ('51A(i) and (j)', 'safeguard public property and abjure violence, strive for excellence', 'gold'),
        ('51A(k)', 'a parent or guardian provides education to a child between six and fourteen', 'crimson'),
    ], 'Eleven duties in five bands',
        'Five stacked bands group the eleven fundamental duties of Article 51A by subject, from '
        'the Constitution and the flag to the duty of a parent added in 2002.',
        note='The duties are not enforceable by a court and they are not a condition of citizenship. '
             'Their use is in interpretation, in the reasonableness of a restriction, and in the '
             'conduct of the State: a court may read a duty as a standard against which an act is '
             'judged, which is what happened to the duty to protect the environment.')
    return ('Eleven duties, five groups', svg,
            'Ten duties in 1976 and an eleventh in 2002. None is enforceable, and all are cited.')


def ch09_story():
    svg, _ = F.story([
        ('1949', 'The Assembly chooses to make the directives unenforceable', 'indigo'),
        ('1971', 'Article 31C protects laws on 39(b) and (c) from Articles 14 and 19', 'amber'),
        ('1976', 'The Forty second Amendment tries to give every directive precedence over rights', 'crimson'),
        ('1980', 'Minerva Mills restores the balance and calls it basic structure', 'green'),
    ], 'The story of the balance between rights and directives',
        'Four numbered panels follow the conflict between Part III and Part IV from 1949 to 1980, '
        'showing how a preference for the directives was tried and undone.',
        note='The choice of 1949 was to promise without enforcing. The choice of 1971 was to shield '
             'two promises from two rights. The choice of 1976 was to reverse the priority of the '
             'whole Constitution, and the answer of 1980 was that the balance cannot be reversed at '
             'all. Every later argument about a welfare statute runs through that answer.')
    svg = _plate(svg)
    return ('Four panels on a balance', svg,
            'Promise without enforcement, shield two, prefer all, restore the balance. The fourth '
            'step is the doctrine.')


FIGS.update({'ch09-map': ch09_map, 'ch09-37': ch09_37, 'ch09-matrix': ch09_matrix,
             'ch09-timeline': ch09_timeline, 'ch09-duties': ch09_duties,
             'ch09-story': ch09_story})


# ---------------------------------------------------------------- chapter 10
def ch10_routes():
    svg, _ = F.stack([
        ('Simple majority', 'outside Article 368: new states, names, councils, schedules five and six', 'green'),
        ('Special majority', 'Article 368(2): a majority of the total membership of the House and two thirds of the members present and voting', 'indigo'),
        ('Special majority and ratification', 'half the states, for the federal provisions', 'crimson'),
    ], 'Three routes to a change, and what each one can reach',
        'Three stacked bands set out the simple majority route, the special majority route and the '
        'route that also needs half the states, with the subjects each can reach.',
        note='The first route is not an amendment at all in the constitutional sense: a law under '
             'Article 3 or Article 4 changes the map and the schedules without touching Article 368. '
             'The third route is the one that protects the federal bargain, and it applies to the '
             'election of the President, the powers of the Union, the Supreme Court and the High '
             'Courts, the distribution of legislative power, the Seventh Schedule, the '
             'representation of the states and Article 368 itself.')
    return ('Three routes, three depths', svg,
            'Ordinary law, special majority, and special majority with the states. The deeper the '
            'change, the wider the consent.')


def ch10_procedure():
    svg, _ = F.flow([
        ('A bill in either House', 'gold'),
        ('Special majority in each House separately', 'indigo'),
        ('Half the states, if the subject is federal', 'amber'),
        ('The President assents, and must', 'green'),
    ], 'The Article 368 procedure, step by step',
        'Four boxes give the procedure for an amendment, from introduction in either House to the '
        'assent that the Twenty fourth Amendment made obligatory.',
        note='Two details are examined every year. There is no joint sitting for an amendment bill, '
             'so the two Houses must agree separately, and a deadlock kills the bill. And the '
             'President has no power to withhold assent since 1971: the Twenty fourth Amendment '
             'replaced the earlier discretion with a duty.')
    return ('How an amendment is made', svg,
            'Either House, both Houses separately, the states when the subject is federal, and an '
            'assent that cannot be refused.')


def ch10_matrix():
    svg, _ = F.matrix('what the change touches', 'which route it needs', {
        (1, 1): ('The federal bargain', ['ratification by half the states',
                                          'the Seventh Schedule, the courts, the states'], 'crimson'),
        (-1, 1): ('Rights and directives', ['special majority only', 'no state ratification'], 'indigo'),
        (1, -1): ('The map', ['simple majority under Article 3', 'Article 4 keeps it outside 368'], 'green'),
        (-1, -1): ('Procedure inside the House', ['simple majority, by the rules', 'not an amendment'],
                   'amber'),
    }, 'Which change needs which majority',
        'A matrix sets the subject of a change against the route it requires, placing federal '
        'provisions, rights, the map and the rules of procedure in their squares.',
        note='The bottom left square is the one candidates miss. Creating a state, renaming one or '
             'altering a boundary is a change to the First Schedule and the Fourth Schedule, and '
             'Article 4 says it is not an amendment, so a simple majority is enough. The top left '
             'square is the one the Constitution protects most heavily, because it is the bargain '
             'between the Union and the states.')
    return ('Four subjects, three routes', svg,
            'Federal provisions need the states. Rights need a special majority. The map needs a '
            'simple one.')


def ch10_timeline():
    svg, _ = F.timeline([
        ('1951', 'The First Amendment and the first land reform cases', 'amber'),
        ('1971', 'The Twenty fourth Amendment puts amendments outside Article 13', 'indigo'),
        ('1973', 'Kesavananda: the basic structure, by seven to six', 'crimson'),
        ('1976', 'The Forty second Amendment tries to end judicial review of amendments', 'gold'),
        ('1980', 'Minerva Mills restores the review and calls the limit basic', 'green'),
        ('2015 and 2024', 'The NJAC is struck down, and the Preamble is held amendable', 'indigo'),
    ], 'Six moments in the law of amendment',
        'A spine of six dates runs from the First Amendment to the judgments of 2015 and 2024, '
        'naming the change each one made to the amending power.',
        note='The sequence is a contest between two propositions. Parliament says the Constitution '
             'can be amended because it is a living instrument; the Court says the power to amend '
             'is itself a provision of the Constitution and cannot be used to abolish it. The '
             'second proposition has survived every attempt to repeal it, including the emergency.')
    return ('Six moments that made Article 368', svg,
            'A case, an amendment, a judgment, an overreach, a correction, and two later tests.')


def ch10_basic():
    svg, _ = F.tree(('The basic structure', 'crimson'), [
        ('Democracy', ['free and fair elections, universal adult franchise'], 'green'),
        ('The rule of law', ['judicial review, supremacy of the Constitution'], 'indigo'),
        ('Federalism', ['the distribution of powers, the states as units'], 'amber'),
        ('Secularism', ['equal respect, no state religion'], 'gold'),
        ('The individual', ['dignity, the freedoms, and Article 32'], 'crimson'),
    ], 'Five things the amending power cannot destroy',
        'A tree gives the core of the basic structure doctrine in five branches, each with what it '
        'protects, as the judgments have described it.',
        note='The list is not closed and the Court has never closed it, which is both the doctrine '
             'strength and its criticism. What the branches have in common is that they describe '
             'the conditions under which the Constitution is a constitution at all, rather than a '
             'particular policy that a majority might prefer.')
    return ('What cannot be amended away', svg,
            'Democracy, the rule of law, federalism, secularism and the individual. The list is '
            'open and the core is not.')


def ch10_story():
    svg, _ = F.story([
        ('1967', 'Golaknath: an amendment that takes a right away is void', 'amber'),
        ('1971', 'Parliament replies with the Twenty fourth Amendment', 'indigo'),
        ('1973', 'Kesavananda accepts the power and invents the limit', 'green'),
        ('1975 and 1976', 'The emergency tests the limit, and the Forty second amends it away', 'crimson'),
        ('1980', 'Minerva Mills restores it, and the doctrine becomes settled', 'gold'),
    ], 'The five moves that produced the basic structure',
        'Five numbered panels follow the contest between the Court and Parliament from 1967 to '
        '1980, showing how each side answered the other.',
        note='No other doctrine in Indian law has this history. It was made against a Parliament '
             'that had just amended the Constitution to remove the basis of the judgment that '
             'made it, it was tested during an emergency, and it survived both. The reason it is '
             'examined so often is that it is the one question on which the answer is a story '
             'rather than a section.')
    svg = _plate(svg)
    return ('Five moves, one doctrine', svg,
            'A judgment, a reply, a compromise, an emergency and a restoration. The doctrine is '
            'the compromise.')


FIGS.update({'ch10-routes': ch10_routes, 'ch10-procedure': ch10_procedure,
             'ch10-matrix': ch10_matrix, 'ch10-timeline': ch10_timeline,
             'ch10-basic': ch10_basic, 'ch10-story': ch10_story})


def ch03_calendar():
    svg, _ = F.timeline([
        ('6 Dec 1948', 'Karimuddin moves "without due process of law" for "according to procedure '
                       'established by law"', 'crimson'),
        ('13 Dec 1948', 'Every form of the substitution is negatived; the narrow words stay',
         'amber'),
        ('26 Aug 1949', 'Kamath fails to delete "swear in the name of God"; Naziruddin Ahmad '
                        'fails to add "and sincerely"', 'indigo'),
        ('14 Sep 1949', '"Hindustani" is negatived with 14 ayes, "and Urdu" with 12, and the '
                        'new Article 301B with 6', 'gold'),
        ('15 to 16 Sep 1949', 'Kamath\'s bar on physical or mental ill treatment of a detenue is '
                             'negatived', 'green'),
        ('17 Oct 1949', '"In the name of God" is negatived, 41 ayes to 68 noes, and the Preamble '
                        'is carried as drafted', 'crimson'),
    ], 'Five sittings, one year',
        'A vertical timeline from 6 December 1948 to 17 October 1949 shows the six sittings at '
        'which amendments were moved and defeated: due process in December 1948, the oath in '
        'August 1949, the language and the numerals in September 1949, detention safeguards in '
        'September 1949, and the name of God in October 1949.',
        note='The defeats are spread across eleven months, which is why they are easy to miss. '
             'A reader who looks only at the Preamble debate sees one division; the year holds '
             'six, on the three subjects the Assembly cared about most: the power of the courts, '
             'the language of the Union, and the character of the document.')
    return ('The year of the defeats', svg,
            'Six sittings between December 1948 and October 1949 at which a substantial minority '
            'moved an amendment and lost.')


def ch03_movers():
    svg, _ = F.tree(('Eleven amendments, six movers', 'indigo'), [
        ('Kazi Syed Karimuddin', ['No. 512, due process, lost 13 Dec 1948'], 'crimson'),
        ('Thakur Dass Bhargava', ['No. 525, the same words, lost with it'], 'amber'),
        ('Hari Vishnu Kamath', ['No. 109, detenues, lost 16 Sep 1949'], 'indigo'),
        ('Naziruddin Ahmad', ['"and sincerely", lost 26 Aug 1949'], 'gold'),
        ('K. T. Shah', ['"Secular, Federal, Socialist", lost 15 Nov 1948'], 'green'),
        ('Hasrat Mohani and others', ['A socialist republic, lost 17 Oct 1949'], 'crimson'),
    ], 'Who moved what',
        'A tree of six movers and the defeated amendment each is known for, from K. T. Shah in '
        'November 1948 to the Preamble debate of October 1949, with the date each was lost.',
        note='Due process is Karimuddin\'s, with Bhargava moving the same substitution; '
             'Kamath\'s defeats are the oath, the detenue and the Preamble.')
    return ('Six men, and what each of them lost', svg,
            'A tree naming the mover of each defeated amendment, so that the attributions can be '
            'checked one by one.')


FIGS.update({'ch03-calendar': ch03_calendar, 'ch03-movers': ch03_movers})


# ---------------------------------------------------------------- chapter 11
def ch11_fusion():
    svg, _ = F.actors(
        ('THE EXECUTIVE', [('President', 'nominal head, acts on advice', 'indigo'),
                           ('Council of Ministers', 'real executive, headed by the Prime Minister',
                            'indigo')]),
        ('THE LEGISLATURE', [('Lok Sabha', 'confidence, and the power to withdraw it', 'green'),
                             ('Rajya Sabha', 'revises bills, cannot vote out the ministry',
                              'green')]),
        [('75(3) responsibility', 'crimson'),
         ('75(5) six months', 'amber'),
         ('85 dissolution', 'indigo', 'rtl')],
        'The traffic between the two organs',
        'Two columns, the Executive and the Legislature, joined by four arrows: collective '
        'responsibility, the six month rule, dissolution, and the duty to inform the House.',
        note='This traffic is what makes the system parliamentary. The executive is drawn from the '
             'legislature, answers to it daily, and can end it; the legislature can end the '
             'executive with a single vote. Article 78 adds the duty to inform the House, and a '
             'presidential system has none of these arrows.')
    return ('The fusion, drawn as traffic', svg,
            'Four arrows between the executive and the legislature, which is the whole difference '
            'between a parliamentary and a presidential constitution.')


def ch11_why():
    svg, _ = F.cascade([
        ('1919 to 1949', 'Familiarity', 'Responsible government had run the provinces since 1919, '
                                        'and the Assembly had lived inside it.', 'amber'),
        ('1948', 'Responsibility first', 'Ambedkar: the American system gives stability with less '
                                         'responsibility, the British the reverse, and the draft '
                                         'chose responsibility.', 'crimson'),
        ('1948', 'No permanent deadlock', 'An infant democracy, the framers thought, could not '
                                          'carry a standing conflict between two elected organs.',
         'indigo'),
        ('1948', 'A plural society', 'A ministry drawn from the House can carry regions, castes '
                                     'and interests into the government.', 'green'),
    ], 'Four reasons, in the order the Assembly gave them',
        'Four staged panels run left to right: familiarity with responsible government, a '
        'preference for responsibility over stability, a wish to avoid deadlock, and the need to '
        'represent a plural society.',
        note='Only the second reason is a principle. The other three are circumstances, and the '
             'chapter says so, because a question that asks why India chose the parliamentary '
             'system is asking for the list, while a question that asks whether the choice was '
             'argued is asking for the second.')
    return ('Why the Assembly chose it', svg,
            'Four reasons from the debate, three of them circumstances rather than theory.')


def ch11_clauses():
    svg, _ = F.stack([
        ('Article 74(1)', 'aid and advise, binding on the President since 1976 and 1978', 'indigo'),
        ('Article 74(2)', 'no court may inquire into the advice tendered', 'amber'),
        ('Article 75(3)', 'the Council is collectively responsible to the Lok Sabha', 'crimson'),
        ('Article 75(5)', 'a minister without a seat ceases to hold office in six months', 'gold'),
        ('Article 78', 'the Prime Minister must communicate decisions and give information',
         'green'),
    ], 'Five clauses carry the whole system',
        'Five widening bands, one per clause: Article 74(1) on binding advice, 74(2) on what '
        'courts cannot inquire into, 75(3) on collective responsibility, 75(5) on the six month '
        'rule, and 78 on the duty to inform the House.',
        note='The clauses are short and the order matters. 74(1) hands power to the Council, '
             '74(2) puts the advice beyond inquiry, 75(3) makes the Council answerable to one '
             'House, and 75(5) keeps the executive tied to the legislature. Read together they are '
             'a machine, not a list of powers.')
    return ('Five clauses, one machine', svg,
            'The five constitutional clauses that make the parliamentary executive work, from '
            'binding advice to collective responsibility.')


def ch11_cost():
    svg, _ = F.matrix('responsibility to the House', 'stability of tenure', {
        (1, 1): ('Parliamentary, working well', ['a majority, and a House that can remove it',
                                                 'the House can still vote it out'], 'green'),
        (-1, 1): ('Presidential', ['a fixed term the House cannot end',
                                   'the United States, Brazil'], 'indigo'),
        (1, -1): ('Parliamentary, at its worst', ['responsibility without a majority',
                                                  'India 1979, 1990, 1996 to 1998'], 'crimson'),
        (-1, -1): ('The quadrant nobody designs', ['neither responsibility nor stability',
                                                  'a warning, not a model'], 'gold'),
    }, 'The trade Ambedkar named',
        'A two by two matrix of responsibility to the House against stability of tenure, placing '
        'parliamentary government at its best and worst, presidential government, and the '
        'quadrant with neither.',
        note='Ambedkar put the choice in exactly these terms in the Assembly: the American system '
             'gives more stability and less responsibility, the British the reverse, and the '
             'draft preferred responsibility. The lower right quadrant is what that preference '
             'costs when no party has a majority.')
    return ('The trade, drawn', svg,
            'Responsibility and stability plotted against each other, with the Indian experience '
            'in two of the four quadrants.')


def ch11_britain():
    svg, _ = F.tree(('Westminster, and not a replica', 'indigo'), [
        ('The head of state', ['an elected President, not a hereditary Crown'], 'indigo'),
        ('Sovereignty', ['a written Constitution, rights and judicial review'], 'crimson'),
        ('The Prime Minister', ['may sit in either House'], 'amber'),
        ('Ministers', ['may be outside Parliament for six months'], 'gold'),
        ('Legal responsibility', ['no countersignature of the head of state acts'], 'green'),
        ('The shadow cabinet', ['no such institution in India'], 'indigo'),
    ], 'Six differences that are examined',
        'A tree of six differences between the Indian and British systems: the head of state, '
        'sovereignty, the Prime Minister place in the Houses, ministers from outside, legal '
        'responsibility, and the shadow cabinet.',
        note='Three Prime Ministers have sat in the Rajya Sabha while in office: Indira Gandhi in '
             '1966, Deve Gowda in 1996 and Manmohan Singh in 2004. In Britain the Prime Minister '
             'must be in the Commons, which is why the Indian rule is a real difference and not a '
             'footnote.')
    return ('Not a replica', svg,
            'Six points at which the Indian parliamentary system departs from the British one.')


def ch11_story():
    svg, _ = F.story([
        ('The result', 'One party, or a coalition, commands a majority in the Lok Sabha',
         'amber'),
        ('The appointment', 'The President appoints its leader as Prime Minister', 'indigo'),
        ('The council', 'Ministers are appointed on that advice and swear secrecy', 'gold'),
        ('Confidence', 'The ministry lasts while it holds the confidence of the House', 'green'),
        ('The end', 'A lost confidence vote, a resignation, or a dissolution', 'crimson'),
    ], 'How a government is made, and how it ends',
        'Five numbered panels follow a government from the election result to the appointment, '
        'the swearing in of the council, the confidence that keeps it in office, and the vote or '
        'dissolution that ends it.',
        note='Why it happened: the Assembly wanted an executive that could be removed without a '
             'constitutional crisis. What followed: a ministry that can fall in an afternoon, and '
             'a head of state whose principal discretion is whom to call after an election. What '
             'the system then asks of the Prime Minister is Article 78, the duty to tell the '
             'House what the government is doing.')
    svg = _plate(svg)
    return ('Five beats of a government', svg,
            'The making and unmaking of a government in five beats, from the result to the '
            'confidence vote.')


def ch11_timeline():
    svg, _ = F.timeline([
        ('1979', 'Charan Singh is sworn in without a majority and never faces the House', 'crimson'),
        ('1989 to 1991', 'Two governments, neither with a stable majority', 'amber'),
        ('1996 to 1998', 'Three general elections in three years', 'indigo'),
        ('1999', 'The Vajpayee ministry loses a confidence motion by one vote, 269 to 270',
         'gold'),
        ('2014', 'A single party majority returns for the first time since 1984', 'green'),
        ('2024', 'A coalition again, absorbed without a constitutional crisis', 'crimson'),
    ], 'Six tests of the model',
        'A vertical timeline from 1979 to 2024 listing six moments at which the parliamentary '
        'system was tested: a minority government, two unstable governments, three elections in '
        'three years, a one vote defeat, the return of a majority, and a coalition in 2024.',
        note='The same constitution produced all six outcomes. That is the answer to the charge '
             'that the system is unstable: instability came from the party system, and the '
             'constitutional machinery carried every case without a breakdown.')
    return ('Six tests, one constitution', svg,
            'Six occasions on which the parliamentary system was tested, and survived, between '
            '1979 and 2024.')


def ch11_onoe():
    svg, _ = F.timeline([
        ('2 Sep 2023', 'The Kovind committee is constituted', 'amber'),
        ('14 Mar 2024', 'A report of 18,626 pages recommends synchronising the elections',
         'indigo'),
        ('17 Dec 2024', 'The 129th Amendment Bill is introduced, 269 to 198, and sent to a JPC',
         'crimson'),
        ('2025 and 2026', 'The committee tenure is extended more than once; no report is tabled',
         'gold'),
    ], 'One nation, one election, in four dates',
        'A vertical timeline with four dates: the committee in September 2023, its report in March '
        '2024, the amendment bill and its reference to a joint committee in December 2024, and the '
        'extensions of 2025 and 2026.',
        note='Whether the proposal is wise is a policy question. Whether it can be done by ordinary '
             'amendment is a constitutional one, and the answer is that changing the terms of the '
             'House and the assemblies touches Articles 83 and 172, which need a special majority '
             'but not ratification, while a single electoral roll touches Article 325 and does '
             'need half the states.')
    return ('The proposal, in four dates', svg,
            'Four dates that carry the simultaneous elections proposal from committee to a bill '
            'still in committee.')


FIGS.update({'ch11-fusion': ch11_fusion, 'ch11-why': ch11_why,
             'ch11-clauses': ch11_clauses, 'ch11-cost': ch11_cost,
             'ch11-britain': ch11_britain, 'ch11-story': ch11_story,
             'ch11-timeline': ch11_timeline, 'ch11-onoe': ch11_onoe})


# ---------------------------------------------------------------- chapter 12
def ch12_college():
    svg, _ = F.tree(('Who votes for the President', 'indigo'), [
        ('Elected members of Parliament', ['543 Lok Sabha, 233 Rajya Sabha', 'nominated members do not vote'],
         'crimson'),
        ('Elected members of the assemblies', ['28 states, and the NCT of Delhi', 'members of councils do not vote'],
         'amber'),
        ('Elected members of Puducherry', ['added by the 70th Amendment, 1992', 'in force from 1 June 1995'],
         'green'),
    ], 'Article 54, and the three exclusions',
        'A tree of the presidential electoral college: elected members of Parliament, elected '
        'members of the state assemblies, and the elected members of Puducherry, with the '
        'exclusions noted under each.',
        note='The exclusions are what is examined. Nominated members of Parliament vote in the '
             'impeachment but not in the election; members of state legislative councils never '
             'vote; and a dissolved assembly has no electors, so its members cannot vote even if '
             'the election is held before the new assembly is constituted.')
    return ('The college, and who is left out', svg,
            'Three groups of electors and the three groups that are excluded, which is the part '
            'the questions test.')


def ch12_value():
    svg, _ = F.bars('One MLA, one value', 'votes per member', [
        ('Uttar Pradesh (403 seats)', 208, 'indigo'),
        ('Madhya Pradesh (230 seats)', 131, 'amber'),
        ('Kerala (140 seats)', 152, 'green'),
        ('Goa (40 seats)', 20, 'gold'),
        ('Sikkim (32 seats)', 7, 'crimson'),
    ], 'the 1971 census, frozen by the 84th Amendment until the first census after 2026',
        'A bar chart of the value of one MLA vote in five states: 208 in Uttar Pradesh, 131 in '
        'Madhya Pradesh, 152 in Kerala, 20 in Goa and 7 in Sikkim, all computed from the 1971 '
        'census.',
        note='The formula is population divided by the number of elected members, then divided by '
             'a thousand and rounded down. That is why an MLA from a large state is worth more '
             'than an MLA from a small one, and why every MP was worth 700 votes in 2022. The '
             'freeze on the 1971 census is what keeps the values stable while the states grow at '
             'different rates.')
    return ('The value of a vote', svg,
            'Five states, five values, one formula, and a census that has been frozen since 1971.')


def ch12_veto():
    svg, _ = F.flow([
        ('A bill passes both Houses', 'indigo'),
        ('Article 111', 'amber'),
        ('Passed again', 'green'),
        ('Assent is obligatory', 'crimson'),
    ], 'Offered three exits, and one closes',
        'A bill passed by both Houses reaches the President, who may assent, withhold assent or '
        'return it; if Parliament passes it again, assent follows.',
        decision_at=1,
        note='At Article 111 the President may assent, withhold assent, or return an ordinary '
             'bill once. A money bill cannot be returned and a constitutional amendment bill must '
             'be assented to, so the only live veto is on ordinary legislation.')
    return ('The veto, as a path', svg,
            'A bill travels from Parliament through the President three possible ways, and a '
            're-passed bill leaves the President with no choice but assent.')


def ch12_mercy():
    svg, _ = F.stack([
        ('Pardon', 'the conviction and the sentence both go', 'crimson'),
        ('Commutation', 'a lighter form of punishment replaces the one awarded', 'amber'),
        ('Remission', 'the period is reduced, the character of the sentence stays', 'indigo'),
        ('Respite', 'a lesser sentence because of a special fact, such as age or pregnancy',
         'gold'),
        ('Reprieve', 'a stay of execution, usually to allow the mercy petition itself', 'green'),
    ], 'Five things Article 72 can do',
        'Five widening bands defining pardon, commutation, remission, respite and reprieve, in '
        'the order of how much each changes the sentence.',
        note='The distinctions are examined as definitions and used in arguments. A pardon wipes '
             'the conviction; a remission does not. The President exercises the power on the '
             'advice of the Council of Ministers, and the courts review it only for arbitrariness, '
             'not on the merits.')
    return ('Mercy, in five words', svg,
            'The five forms of the pardoning power, with the difference between them stated in '
            'one line each.')


def ch12_story():
    svg, _ = F.story([
        ('The power', 'Ambedkar defends the ordinance as a way to meet a sudden need', 'amber'),
        ('The abuse', 'Bihar promulgates 256 ordinances between 1967 and 1981', 'crimson'),
        ('The check', 'D.C. Wadhwa holds re-promulgation unconstitutional, 1986', 'indigo'),
        ('The restatement', 'Krishna Kumar Singh calls re-promulgation a fraud, 2017', 'green'),
        ('The rule today', 'an ordinance lapses unless laid and approved in six weeks', 'gold'),
    ], 'How the ordinance power was brought under the law',
        'Five numbered beats trace the ordinance from Ambedkar defence through the Bihar '
        're-promulgations, Wadhwa in 1986, Krishna Kumar Singh in 2017, and the rule as it now '
        'stands.',
        note='Why it happened: the executive needed a way to legislate when Parliament was not in '
             'session. What followed: a power used as a substitute for legislation, and a line of '
             'cases that closed that use. What remains is a temporary power with a clock, six '
             'weeks from the reassembly of the House.')
    svg = _plate(svg)
    return ('The ordinance, in five beats', svg,
            'The rise, the abuse and the correction of the ordinance power, from 1950 to 2017.')


def ch12_vp():
    svg, _ = F.tree(('Two colleges, one building', 'indigo'), [
        ('President', ['elected MPs and elected MLAs', 'nominated members excluded'], 'crimson'),
        ('Vice-President', ['all members of both Houses', 'no state legislatures at all'], 'green'),
    ], 'Why the colleges differ',
        'A tree comparing the two electoral colleges: the President is chosen by elected members '
        'of Parliament and of the assemblies, the Vice-President by all members of both Houses '
        'and no state legislator.',
        note='Ambedkar gave the reason in the Assembly. The President exercises power over the '
             'states, so the states must have a voice in choosing him. The Vice-President presides '
             'over the Council of States and only rarely acts as President, so the states need no '
             'voice in his election.')
    return ('Two colleges, compared', svg,
            'The presidential and vice-presidential electoral colleges side by side, which is a '
            'favourite comparison question.')


def ch12_timeline():
    svg, _ = F.timeline([
        ('1950', 'Rajendra Prasad takes office, and is the only President returned for a second '
                 'term', 'amber'),
        ('1969', 'Zakir Husain dies in office; the Chief Justice acts for five weeks', 'indigo'),
        ('1986', 'Zail Singh keeps the Post Office Bill in his pocket', 'crimson'),
        ('1997', 'Narayanan returns the advice on President rule in Uttar Pradesh once', 'gold'),
        ('2025', 'A Vice-President resigns, and the office is filled in eight weeks', 'green'),
    ], 'Five moments that explain the office',
        'A vertical timeline of five moments: the first President in 1950, the death of Zakir '
        'Husain in 1969 and the Chief Justice acting, the pocket veto of 1986, the return of '
        'advice in 1997, and the vice-presidential vacancy and election of 2025.',
        note='Each of these is a rule being tested rather than a ceremony. The 1969 case shows who '
             'acts when both offices are empty, the 1986 case shows that silence is a power, and '
             'the 1997 case shows that the one return permitted by the 44th Amendment can change '
             'a decision.')
    return ('Five moments, five rules', svg,
            'Five occasions on which the constitutional text of the Union executive was tested in '
            'practice.')


FIGS.update({'ch12-college': ch12_college, 'ch12-value': ch12_value,
             'ch12-veto': ch12_veto, 'ch12-mercy': ch12_mercy,
             'ch12-story': ch12_story, 'ch12-vp': ch12_vp,
             'ch12-timeline': ch12_timeline})


# ---------------------------------------------------------------- chapter 13
def ch13_architecture():
    svg, _ = F.tree(('Article 79: Parliament', 'indigo'), [
        ('The President', ['assent, summons, ordinances'], 'crimson'),
        ('Council of States', ['245: 225 states, 8 UTs, 12 nominated'], 'amber'),
        ('House of the People', ['543: 524 states, 19 UTs'], 'green'),
    ], 'Three parts, one institution',
        'A tree of the three parts of Parliament under Article 79: the President, the Council of '
        'States with its 245 members, and the House of the People with its 543.',
        note='The Hindi names Rajya Sabha and Lok Sabha were adopted in 1954. The President is not '
             'a member of either House and does not sit in it, and yet is part of Parliament, '
             'because no bill becomes law without the assent. That is the British pattern, and '
             'not the American one, in which the President stands outside the Congress.')
    return ('Three parts, one institution', svg,
            'Parliament as the Constitution defines it: the President and the two Houses, with the '
            'present strength of each.')


def ch13_majority():
    svg, _ = F.ladder([
        ('Article 100', 'Simple', 'of the members present and voting', 'indigo'),
        ('Article 67', 'Effective', 'of all the then members', 'amber'),
        ('Article 368', 'Absolute', 'of the total membership', 'gold'),
        ('Article 61', 'Special', 'two thirds, and for 368 two thirds plus half', 'crimson'),
    ], 'Four majorities, and where each is used',
        'Four rising rungs define the simple, effective, absolute and special majorities, each '
        'with the article that uses it and what it counts.',
        note='The distinctions are arithmetic. Effective counts the seats that are filled, '
             'absolute counts every seat, and Article 368 needs both halves at once.')
    return ('Four majorities', svg,
            'The four majorities of parliamentary practice, from the ordinary vote to the special '
            'majority of Article 368.')


def ch13_route():
    svg, _ = F.flow([
        ('First reading', 'indigo'),
        ('Second reading', 'amber'),
        ('Third reading', 'indigo'),
        ('Second House', 'green'),
        ('Assent', 'crimson'),
    ], 'An ordinary bill, in five stages',
        'An ordinary bill moves through three readings in the originating House, then to the other '
        'House, then to the President for assent, with a joint sitting available if the Houses '
        'disagree.',
        decision_at=3,
        note='A disagreement at the fourth stage is the only point at which the Constitution offers '
             'a way out: the President may summon a joint sitting under Article 108, which has '
             'been used three times, for the Dowry Prohibition Bill in 1960, the Banking Service '
             'Commission (Repeal) Bill in 1977 and the Prevention of Terrorism Bill in 2002.')
    return ('A bill, in five stages', svg,
            'The passage of an ordinary bill through the readings, the second House and assent, '
            'with the joint sitting as the escape clause.')


def ch13_money():
    svg, _ = F.stack([
        ('Lok Sabha only', 'a money bill may be introduced only in the House of the People', 'indigo'),
        ('The Speaker certifies', 'and the Speaker decision on whether a bill is a money bill is '
                                  'final', 'amber'),
        ('Fourteen days', 'the Council of States must return it within fourteen days, with or '
                          'without recommendations', 'crimson'),
        ('No veto, no amendment', 'the Council cannot reject or amend it, and the House may accept '
                                  'or reject its recommendations', 'gold'),
        ('No joint sitting', 'there is no deadlock to resolve, so Article 108 does not apply',
         'green'),
    ], 'A money bill, in five rules',
        'Five widening bands state the rules of a money bill: introduction only in the Lok Sabha, '
        'the Speaker certificate, the fourteen day limit in the Rajya Sabha, the absence of a '
        'veto, and the absence of a joint sitting.',
        note='Article 110 defines a money bill by six subjects, of which taxation and borrowing are '
             'the first two. A financial bill that is not a money bill is an ordinary bill in '
             'procedure, and the difference between the two is examined every year.')
    return ('The five rules of a money bill', svg,
            'What makes a money bill different: one House, one certificate, fourteen days and no '
            'veto.')


def ch13_lapsing():
    svg, _ = F.stack([
        ('Five situations', '3 survive a dissolution and 2 lapse', 'indigo'),
        ('Pending in the Lok Sabha', 'lapses on dissolution', 'crimson'),
        ('Passed below, held above', 'lapses', 'crimson'),
        ('Pending in the Rajya Sabha only', 'survives, because that House is not dissolved',
         'green'),
        ('Passed by both Houses, awaiting assent', 'survives', 'green'),
        ('Returned by the President for reconsideration', 'survives', 'green'),
    ], 'What survives a dissolution',
        'Five bands set out which bills lapse when the Lok Sabha is dissolved and which survive: '
        'anything pending in the House lapses, anything only in the Council of States or already '
        'passed by both Houses survives.',
        note='The rule follows the House and not the bill. A bill waiting in the Rajya Sabha has '
             'not been before the House that was dissolved, so the dissolution cannot kill it, and '
             'a bill that has passed both Houses has left the legislature and is with the '
             'President.')
    return ('What a dissolution kills', svg,
            'Five situations, three of which survive a dissolution of the Lok Sabha, which is a '
            'standing prelims question.')


def ch13_committees():
    svg, _ = F.tree(('The financial committees', 'indigo'), [
        ('Public Accounts', ['22 members: 15 Lok Sabha, 7 Rajya Sabha', 'set up in 1921, chairman '
                                                                       'from the Opposition since 1967'],
         'crimson'),
        ('Estimates', ['30 members, all from the Lok Sabha', 'the largest committee, examines the '
                                                              'budget estimates'], 'amber'),
        ('Public Undertakings', ['22 members: 15 Lok Sabha, 7 Rajya Sabha',
                                 'examines the CAG reports on public sector firms'], 'green'),
    ], 'Three committees of the purse',
        'A tree of the three financial committees with their membership and their work: the Public '
        'Accounts Committee of 22, the Estimates Committee of 30, and the Committee on Public '
        'Undertakings of 22.',
        note='A minister cannot be a member of any of the three. The Public Accounts Committee '
             'examines the audit reports of the Comptroller and Auditor General, the Estimates '
             'Committee examines the estimates before the money is spent, and the Committee on '
             'Public Undertakings examines the firms the government owns.')
    return ('Three committees of the purse', svg,
            'The three financial committees, their size, and the point in the spending cycle at '
            'which each one works.')


def ch13_sessions():
    svg, _ = F.stack([
        ('Adjournment', 'ends the sitting, for a specified time', 'indigo'),
        ('Prorogation', 'ends the session; pending bills survive', 'amber'),
        ('Dissolution', 'ends the House, and only the Lok Sabha', 'crimson'),
        ('At most 6 months', 'between the start of one session and the next, so 2 sittings a year at least', 'green'),
    ], 'Three ways a sitting ends',
        'Three boxes distinguish adjournment, which ends a sitting, prorogation, which ends a '
        'session, and dissolution, which ends the life of the House.',
        note='Adjournment and adjournment sine die are the presiding officer business; prorogation '
             'is the President business; dissolution applies only to the Lok Sabha and is '
             'irrevocable. Pending notices, other than notices for introducing bills, lapse on '
             'prorogation, which is a difference from Britain, where prorogation kills pending '
             'bills as well.')
    return ('Three ways a sitting ends', svg,
            'Adjournment, prorogation and dissolution, separated by what each one ends.')


def ch13_story():
    svg, _ = F.story([
        ('Introduced', 'the Waqf (Amendment) Bill is introduced on 8 August 2024', 'amber'),
        ('Committed', 'a Joint Committee of 21 Lok Sabha and 10 Rajya Sabha members is set up',
         'indigo'),
        ('Reported', 'the report is presented on 31 January 2025 and laid on 13 February', 'gold'),
        ('Voted', 'the Lok Sabha passes it 288 to 232, the Rajya Sabha 128 to 95', 'green'),
        ('Assented', 'the President assents on 5 April 2025 and it becomes an Act', 'crimson'),
    ], 'One bill, five stages, 2024 and 2025',
        'Five numbered beats follow the Waqf (Amendment) Bill from its introduction in August 2024 '
        'through the Joint Committee, its report, the two votes in April 2025, and the assent.',
        note='Why it happened: a bill with a large opposition objection went to a committee rather '
             'than straight to a vote, which is what committees are for. What followed: the '
             'committee reported, the government accepted its own members amendments, the '
             'opposition amendments were voted down, and each House voted separately. What the '
             'episode shows is the whole route of an ordinary bill in one piece of legislation.')
    svg = _plate(svg)
    return ('One bill, five stages', svg,
            'The complete passage of a bill in five beats, using a law of 2025 as the example.')


FIGS.update({'ch13-architecture': ch13_architecture, 'ch13-majority': ch13_majority,
             'ch13-route': ch13_route, 'ch13-money': ch13_money,
             'ch13-lapsing': ch13_lapsing, 'ch13-committees': ch13_committees,
             'ch13-sessions': ch13_sessions, 'ch13-story': ch13_story})


# ---------------------------------------------------------------- chapter 14
def ch14_duality():
    svg, _ = F.actors(
        ('THE GOVERNOR', [('As head of the state', 'advises him under Article 163', 'indigo'),
                          ('As the Union man', 'warrant, pleasure, and reports', 'amber')]),
        ('THE TWO SIDES', [('State Council of Ministers', 'the real executive of the state',
                            'green'),
                           ('President and Union Council', 'appoints, may remove, receives the '
                                                           'report', 'green')]),
        [('Article 163: the advice', 'amber', 'rtl'),
         ('Article 200: the reservation', 'crimson'),
         ('Article 356: the report', 'gold'),
         ('Article 155: the warrant', 'indigo', 'rtl')],
        'One office, two sets of ties',
        'Two columns, the Governor and the two sides he answers, joined by four arrows: advice '
        'under Article 163, reservation under Article 200, the report under Article 356 and the '
        'warrant of appointment under Article 155.',
        note='This is the whole difficulty of the office in one picture. The Governor is the '
             'constitutional head of a state, bound by the advice of its ministers in ordinary '
             'matters, and he is also the President representative, appointed by warrant and '
             'removable at pleasure. No other office in the Constitution has two masters.')
    return ('Two sets of ties, one office', svg,
            'The Governor between the state government and the Union, which is the source of every '
            'controversy about the office.')


def ch14_fouroptions():
    svg, _ = F.flow([
        ('A bill passes the House', 'indigo'),
        ('Article 200', 'amber'),
        ('Return with a message', 'green'),
        ('Assent cannot be withheld', 'crimson'),
    ], 'Article 200, and the proviso that closes it',
        'A state bill reaches the Governor, who may assent, withhold assent, return it with a '
        'message, or reserve it for the President; a bill passed again after a return cannot have '
        'assent withheld.',
        decision_at=1,
        note='The first proviso says the Governor shall return the bill as soon as possible with a '
             'message, and shall not withhold assent if the House passes it again. The second '
             'proviso allows reservation where the bill derogates from the powers of the High '
             'Court. The words as soon as possible are what the Supreme Court used in 2023 and '
             '2025 to close the pocket veto.')
    return ('Four options, one that closes', svg,
            'The four courses open under Article 200, and the proviso that removes one of them on '
            'a second passage.')


def ch14_discretion():
    svg, _ = F.stack([
        ('Reserve a bill', 'for the consideration of the President, a discretion the Constitution '
                           'names', 'indigo'),
        ('Recommend President rule', 'a report under Article 356, which the Supreme Court has held '
                                     'to be reviewable', 'amber'),
        ('Administer a union territory', 'where the Governor holds additional charge', 'gold'),
        ('Royalty for tribal councils', 'the amount payable in Assam, Meghalaya, Tripura and '
                                        'Mizoram', 'green'),
    ], 'Four discretions the text itself gives',
        'Four bands list the constitutional discretions: reservation of a bill, a recommendation '
        'for President rule, the administration of an adjoining union territory, and the royalty '
        'payable to tribal district councils in four north eastern states.',
        note='Article 163(2) says that if a question arises whether a matter falls within the '
             'discretion, the decision of the Governor is final, and the validity of what he does '
             'cannot be questioned on the ground that he ought or ought not to have acted in his '
             'discretion. That finality is textual, and the courts have still reviewed the '
             'decisions that follow from it.')
    return ('The named discretions', svg,
            'The four matters in which the Constitution itself lets the Governor act without '
            'advice.')


def ch14_pardon():
    svg, _ = F.tree(('Article 161, against Article 72', 'indigo'), [
        ('State law', ['the Governor may pardon', 'the President acts for a Union law'], 'green'),
        ('Death sentence', ['the Governor may commute', 'only the President may pardon'],
         'crimson'),
        ('Court martial', ['the Governor has no power', 'the President may pardon'], 'amber'),
    ], 'Three classes of case, two offices',
        'A tree comparing the pardoning powers of the Governor and the President in three classes '
        'of case: offences against state law, death sentences and court martial convictions.',
        note='The comparison is examined as a table and is easy to remember as a subtraction: the '
             'Governor has everything the President has, minus the death pardon and minus the '
             'court martial. On a death sentence the two have concurrent power over suspension, '
             'remission and commutation.')
    return ('What the Governor cannot pardon', svg,
            'Three classes of case, and the two in which the Governor has no power to pardon.')


def ch14_tribal():
    svg, _ = F.tree(('Article 164(1), first proviso', 'indigo'), [
        ('Madhya Pradesh', ['a minister in charge of tribal welfare'], 'crimson'),
        ('Chhattisgarh', ['the same provision, from 2000'], 'amber'),
        ('Jharkhand', ['the same provision, from 2000'], 'gold'),
        ('Odisha', ['the same provision'], 'green'),
    ], 'Four states with a minister for tribal welfare',
        'A tree of the four states in which the Governor must appoint a minister in charge of '
        'tribal welfare under the first proviso to Article 164(1): Madhya Pradesh, Chhattisgarh, '
        'Jharkhand and Odisha.',
        note='Bihar was in the list until the 94th Amendment of 2006 removed it, which is exactly '
             'the sort of detail a prelims question turns on. The provision exists because these '
             'states have large Scheduled Tribe populations and the Constitution wanted the '
             'portfolio to be a cabinet obligation rather than a choice.')
    return ('A portfolio the Constitution requires', svg,
            'The four states where a tribal welfare minister is a constitutional requirement.')


def ch14_timeline():
    svg, _ = F.timeline([
        ('1956', 'The 7th Amendment allows one person to be Governor of two or more states',
         'amber'),
        ('1979', 'Hargovind Pant holds the office is not an employment under the Union', 'indigo'),
        ('1981', 'Surya Narain holds that the pleasure of the President is not justiciable',
         'crimson'),
        ('2023', 'Punjab: the Governor cannot keep a bill pending indefinitely', 'gold'),
        ('2025', 'Tamil Nadu: no absolute or pocket veto, and bills deemed assented', 'green'),
    ], 'Five dates that built the office',
        'A vertical timeline from the 7th Amendment of 1956 to the Tamil Nadu judgment of 2025, '
        'with the two cases of 1979 and 1981 that fixed tenure and status.',
        note='The first three dates settle who the Governor is: a shared office, an independent '
             'constitutional post, and a tenure with no security. The last two settle what the '
             'office can do to legislation, and they are the reason this chapter is examined in '
             'the present tense.')
    return ('Five dates, one office', svg,
            'The making of the office, from the amendment of 1956 to the judgments of 2023 and '
            '2025.')


def ch14_story():
    svg, _ = F.story([
        ('The text', 'Article 200 offers four courses, and the proviso says as soon as possible',
         'amber'),
        ('The practice', 'Governors sit on bills for months and years, and the proviso is ignored',
         'crimson'),
        ('The first check', 'Punjab, 2023: a bill cannot be kept pending indefinitely', 'indigo'),
        ('The second check', 'Tamil Nadu, 2025: reservation after re-passage is illegal', 'gold'),
        ('The remedy', 'the Court uses Article 142 to deem the bills assented', 'green'),
    ], 'How the pocket veto was closed',
        'Five numbered beats trace Article 200 from its text through the practice of indefinite '
        'delay, the Punjab judgment of 2023, the Tamil Nadu judgment of 2025 and the deemed assent '
        'granted under Article 142.',
        note='Why it happened: the text gave the Governor a proviso with a time limit in words and '
             'no remedy for breach. What followed: two judgments that read the words as a duty and '
             'supplied the remedy themselves. What remains open is the reference of May 2025, in '
             'which the President asked the Supreme Court whether timelines can be imposed on '
             'Governors and on the President.')
    svg = _plate(svg)
    return ('Five beats, one proviso', svg,
            'The closing of the pocket veto in five beats, from the text of Article 200 to a '
            'deemed assent ordered by the Court.')


FIGS.update({'ch14-duality': ch14_duality, 'ch14-fouroptions': ch14_fouroptions,
             'ch14-discretion': ch14_discretion, 'ch14-pardon': ch14_pardon,
             'ch14-tribal': ch14_tribal, 'ch14-timeline': ch14_timeline,
             'ch14-story': ch14_story})


# ---------------------------------------------------------------- chapter 15
def ch15_twochambers():
    svg, _ = F.tree(('State legislatures today', 'indigo'), [
        ('Six with two Houses', ['Andhra Pradesh, Telangana, Uttar Pradesh', 'Bihar, Maharashtra, '
                                                                             'Karnataka'],
         'crimson'),
        ('The rest with one', ['Madhya Pradesh has had no Council', 'although the 7th Amendment '
                                                                     'of 1956 allowed one'],
         'amber'),
        ('No Council since 2019', ['Jammu and Kashmir, by the Reorganisation Act', 'and Tamil '
                                                                                   'Nadu has never '
                                                                                   'constituted one'],
         'gold'),
    ], 'Article 168, and the absence of uniformity',
        'A tree of state legislatures: six states with a Legislative Council, the others with a '
        'single House, and Jammu and Kashmir, whose Council was abolished in 2019.',
        note='The Constitution does not prescribe one pattern. Article 169 lets a state create or '
             'abolish a Council, and the decision is the Assembly resolution plus an Act of '
             'Parliament, which is not an amendment of the Constitution. The shelf gives the '
             'figure of six bicameral states and twenty two with one House.')
    return ('Six with two Houses, the rest with one', svg,
            'The distribution of the second chamber across the states, which is a question about '
            'Article 169 rather than about the Constitution text.')


def ch15_council():
    svg, _ = F.bars('Who elects a Legislative Council', 'per cent of the House', [
        ('Local bodies, one third', 33.3, 'indigo'),
        ('Assembly members, one third', 33.3, 'amber'),
        ('Graduates, one twelfth', 8.3, 'green'),
        ('Teachers, one twelfth', 8.3, 'gold'),
        ('Nominated by the Governor, one sixth', 16.7, 'crimson'),
    ], 'five electorates, one House',
        'A bar chart of the five electorates of a Legislative Council: a third by local bodies, a '
        'third by Assembly members, a twelfth by graduates, a twelfth by teachers and a sixth '
        'nominated by the Governor.',
        note='Five sixths of the House is indirectly elected and one sixth is nominated, and each '
             'of the five groups is a separate electorate voting by proportional representation '
             'with the single transferable vote. The scheme is tentative: Parliament may modify '
             'it, and has not.')
    return ('Five electorates', svg,
            'The composition of a Legislative Council, in the proportions the Constitution fixes.')


def ch15_delay():
    svg, _ = F.cascade([
        ('1', 'First passage', 'The Assembly passes and sends it up', 'amber'),
        ('2', 'First delay', 'The Council may hold it three months', 'indigo'),
        ('3', 'Second delay', 'It is passed again, and held one month', 'green'),
        ('4', 'The outcome', 'Deemed passed in the Assembly form', 'crimson'),
    ], 'Four months, and then the Assembly wins',
        'Five stages follow an ordinary bill from the Assembly to the Council and back: three '
        'months of delay on the first passage, one month on the second, and then the bill is '
        'deemed passed in the form the Assembly gave it.',
        note='There is no joint sitting in a state, because there is no deadlock for one to '
             'resolve. The Council is not even a revising chamber in the sense the Rajya Sabha is: '
             'it is a dilatory chamber, and the four month ceiling is the whole of its power over '
             'legislation.')
    return ('The four month ceiling', svg,
            'How an ordinary bill defeats a hostile Council in two passages, within four months.')


def ch15_size():
    """s14-1. The ruler of an Assembly's size: the floor, the State's 230, the ceiling,
    and the five States the Constitution lets below the floor."""
    pad = 40.0
    x0, x1 = pad + 30, 950.0
    y = 190.0
    scale = lambda v: x0 + (x1 - x0) * v / 500.0
    body = [
        F.text(pad, 96, 'THE ASSEMBLY, FROM THE FLOOR TO THE CEILING', 11.6, F.MUTE, True),
        F.line(x0, y, x1, y, F.INK, 2.2),
    ]
    for v in (0, 60, 230, 500):
        body.append(F.line(scale(v), y - 9, scale(v), y + 9, F.INK, 1.8))
        body.append(F.text(scale(v), y + 28, str(v), 12.4, F.INK, True, anchor='middle'))
    # the two ends are the Constitution's, the middle is Madhya Pradesh's
    body.append(F.rect(scale(60), y - 62, 132, 42, F.TINT['green'], F.C['green'], 6, sw=1.2))
    body.append(F.text(scale(60) + 10, y - 35, 'the floor, 60', 12.2, F.C['green'], True))
    body.append(F.rect(scale(230) - 82, y - 62, 164, 42, F.TINT['indigo'], F.C['indigo'], 6, sw=1.2))
    body.append(F.text(scale(230), y - 35, 'Madhya Pradesh, 230', 12.2, F.C['indigo'], True,
                       anchor='middle'))
    body.append(F.rect(scale(500) - 132, y - 62, 132, 42, F.TINT['crimson'], F.C['crimson'], 6, sw=1.2))
    body.append(F.text(scale(500) - 10, y - 35, 'the ceiling, 500', 12.2, F.C['crimson'], True,
                       anchor='end'))
    for v in (60, 230, 500):
        body.append(F.line(scale(v), y - 20, scale(v), y - 4, F.C['slate'], 1.4, arrow=True))
    # the exceptions sit under the floor, because they are below it
    # the pointer down to the exceptions is vertical and stops above the label,
    # because a diagonal rule drawn through a heading is how a plate loses a reader
    body.append(F.line(scale(60), y + 24, scale(60), y + 74, F.C['amber'], 1.5, arrow=True))
    body.append(F.text(pad, y + 88, 'FIVE STATES MAY GO BELOW THE FLOOR OF SIXTY', 11.4,
                       F.C['amber'], True))
    chips = [('Arunachal Pradesh', '30'), ('Goa', '30'), ('Sikkim', '32'),
             ('Mizoram', '40'), ('Nagaland', '46')]
    cx = pad
    for name, n in chips:
        body.append(F.rect(cx, y + 96, 168, 52, F.TINT['amber'], F.C['amber'], 6, sw=1.1))
        body.append(F.text(cx + 10, y + 118, name, 11.6, F.INK, True))
        body.append(F.text(cx + 10, y + 137, 'an Assembly of ' + n, 11.4, F.C['amber']))
        cx += 178
    pp, _n = F.para(pad, y + 182, 'Every Assembly is directly elected. Sikkim alone fills one '
                    'seat indirectly, the Sangha seat, chosen by the monasteries.',
                    11.8, F.W - 2 * pad, F.MUTE)
    body.append(pp)
    svg = F.frame(y + 236, '\n'.join(body), 'An Assembly, from the floor to the ceiling',
                  'A ruler of Assembly size from zero to five hundred, with the floor of sixty, the '
                  'ceiling of five hundred and Madhya Pradesh at two hundred and thirty marked. '
                  'Below the floor, five chips carry the States the Constitution allows under it: '
                  'Arunachal Pradesh, Goa and Sikkim at thirty, thirty and thirty two, Mizoram at '
                  'forty and Nagaland at forty six.', plate=True,
                  note='The floor is a rule about a House and not about a State: a small State '
                       'with fewer than sixty members would be an Assembly that could not staff '
                       'its own committees, which is why the exceptions are named in the '
                       'Constitution and not left to Parliament.')
    return ('An Assembly, from the floor to the ceiling', svg,
            'The 60 to 500 range, Madhya Pradesh at 230, and the five States allowed below the floor.')


def ch15_clocks():
    """s14-3. Two clocks side by side: a House that dissolves and a House that never does."""
    pad = 40.0
    body = []
    # ---- the Assembly: one term, then an automatic end
    top = 128.0
    body.append(F.text(pad, 96, 'THE ASSEMBLY · FIVE YEARS, THEN IT ENDS', 12.0, F.C['indigo'], True))
    body.append(F.rect(pad, top, 900, 74, F.TINT['indigo'], F.C['indigo'], 7, sw=1.3))
    body.append(F.text(pad + 16, top + 30, 'first meeting after the election', 11.6, F.INK))
    body.append(F.text(pad + 884, top + 30, 'dissolution on expiry', 11.6, F.INK, anchor='end'))
    body.append(F.line(pad + 190, top + 48, pad + 700, top + 48, F.C['indigo'], 2.0, arrow=True))
    body.append(F.text(pad + 445, top + 68, 'five years', 12.2, F.C['indigo'], True, anchor='middle'))
    body.append(F.text(pad, top + 100, 'An emergency can extend it, one year at a time, and never '
                                       'past six months after the emergency ends.', 11.8, F.MUTE))
    # ---- the Council: permanent, with a third retiring every second year
    top2 = top + 172
    body.append(F.text(pad, top2 - 32, 'THE COUNCIL · PERMANENT, ONE THIRD RETIRING EVERY TWO YEARS',
                       12.0, F.C['green'], True))
    body.append(F.rect(pad, top2, 900, 74, F.TINT['green'], F.C['green'], 7, sw=1.3))
    thirds = ['one third', 'one third', 'one third']
    for i, t in enumerate(thirds):
        x = pad + 16 + i * 296
        body.append(F.rect(x, top2 + 12, 280, 50, 'white', F.C['green'], 5, sw=1.1))
        body.append(F.text(x + 140, top2 + 40, t + ', six year term', 11.8, F.C['green'], True,
                           anchor='middle'))
    body.append(F.line(pad + 10, top2 + 96, pad + 890, top2 + 96, F.C['green'], 1.8, arrow=True))
    body.append(F.text(pad + 10, top2 + 118, 'two years', 11.4, F.C['green'], True))
    body.append(F.text(pad + 450, top2 + 118, 'two years', 11.4, F.C['green'], True, anchor='middle'))
    body.append(F.text(pad + 890, top2 + 118, 'two years', 11.4, F.C['green'], True, anchor='end'))
    pp, _n = F.para(pad, top2 + 152, 'It survives the fall of a government and the dissolution '
                    'of the Assembly, and a retiring member may be returned any number of '
                    'times.', 11.8, F.W - 2 * pad, F.MUTE)
    body.append(pp)
    svg = F.frame(top2 + 216, '\n'.join(body), 'Five years against six, and what is re-elected',
                  'Two bands. The upper band is the Assembly: five years from its first meeting to '
                  'an automatic dissolution, extendable in an emergency for a year at a time. The '
                  'lower band is the Council: a permanent House drawn as three blocks, one third of '
                  'its members retiring every second year on a six year term, so that two thirds '
                  'are always sitting.', plate=True,
                  note='The difference that decides the exam answer is not the six years but the '
                       'dissolution: the Assembly can be ended, early or on expiry, and the Council '
                       'cannot be ended at all. That is why a Council outlives the government that '
                       'created it, and why Article 169 is the only way out.')
    return ('Five years against six, and what is re-elected', svg,
            'The Assembly five year band against the Council permanent band, with a third retiring '
            'every two years.')


def ch15_position():
    """The five and the three the station counts, as an eight row matrix.

    Two columns of ticks and crosses: what the Council can do on the same terms
    as the Assembly, and the three things it cannot do that decide who governs.
    The rows are the research's five and three, in that order, so a reader who
    counts the ticks gets 5 and a reader who counts the crosses gets 3.
    """
    rows = [
        ('Introduce any bill other than a money bill', True),
        ('Amend an ordinary bill', True),
        ('Move a resolution', True),
        ('Ask a question or move an adjournment motion', True),
        ('Survive the Assembly that elected it: no dissolution', True),
        ('Introduce, amend or reject a money bill', False),
        ('Remove a ministry by a no confidence motion', False),
        ('Elect the government on its own floor', False),
    ]
    pad = 40.0
    label_w = 560.0
    x_c = pad + label_w + 70
    x_a = x_c + 130
    top = 108.0
    row_h = 46.0
    body = [F.text(pad, top - 22, 'THE MATTER', 11.6, F.MUTE, True),
            F.text(x_c, top - 22, 'THE COUNCIL', 11.6, F.MUTE, True, anchor='middle'),
            F.text(x_a, top - 22, 'THE ASSEMBLY', 11.6, F.MUTE, True, anchor='middle')]
    y = top
    for i, (matter, equal) in enumerate(rows):
        fill = F.TINT['green'] if equal else F.TINT['crimson']
        if i == 5:
            # the first unequal row opens the second block, and a rule says so,
            # set clear of the label rather than through it
            body.append(F.line(pad, y - 26, pad + label_w + 200, y - 26, F.RULE, 1.2))
            body.append(F.text(pad, y + 2, 'AND THE THREE THAT DECIDE WHO GOVERNS', 11.2,
                               F.C['crimson'], True))
            y += 40
        body.append(F.rect(pad, y, label_w, row_h - 10, fill, F.RULE, 5, sw=1.0))
        for j, ln in enumerate(F.wrap(matter, 12.2, label_w - 24)):
            body.append(F.text(pad + 12, y + 22 + j * 15.0, ln, 12.2, F.INK))
        body.append(F.text(x_c, y + 23, 'yes' if equal else 'no', 12.6,
                           F.C['green'] if equal else F.C['crimson'], True, anchor='middle'))
        body.append(F.text(x_a, y + 23, 'yes', 12.6, F.C['green'], True, anchor='middle'))
        y += row_h
    # the plate has to reach a decision and not only a comparison: the three
    # crosses are where a government is made and unmade, and the band below says
    # so, with an arrow from those three rows and not from the ticked ones
    band_y = y + 24
    body.append(F.line(x_c - 60, y - 30, x_c - 60, band_y + 6, F.C['crimson'], 1.8, arrow=True))
    body.append(F.rect(pad, band_y, label_w + 200, 44, F.TINT['gold'], F.C['gold'], 6, sw=1.2))
    body.append(F.text(pad + 14, band_y + 27, 'The five are a second opinion. The three are where '
                                              'a government stands or falls.', 12.4, F.C['gold'], True))
    svg = F.frame(band_y + 96, '\n'.join(body), 'The Council weighed: five and three',
                  'Eight matters set out as two columns, the Council and the Assembly, with a tick '
                  'for the five matters on which the Council is equal and a cross for the three, '
                  'the money bill, the no confidence motion and the election of the government, on '
                  'which it is not.', plate=True,
                  note='The five are the Council doing what any second chamber does, and the '
                       'three are what a government is made and unmade by. Everything else in '
                       'this chapter, the four month rule and the fourteen days included, is '
                       'procedure inside those eight rows.')
    return ('The Council weighed: five and three', svg,
            'Eight matters, the Council and the Assembly side by side: five where they are equal, '
            'three where the Council has no say.')


def ch15_story():
    svg, _ = F.story([
        ('1 July 1958', 'Andhra Pradesh has its Council constituted, two years after the Assembly '
                        'resolved for one', 'amber'),
        ('31 May 1985', 'The same state abolishes the Council it had created', 'indigo'),
        ('30 March 2007', 'It revives the Council, after the Act of 2005', 'crimson'),
        ('2019', 'Jammu and Kashmir loses its Council to the Reorganisation Act', 'gold'),
    ], 'A chamber that comes and goes',
        'Four beats follow the Legislative Council through Andhra Pradesh, whose Assembly resolved '
        'for one in 1956 and which had it constituted on 1 July 1958, abolished from 31 May 1985 '
        'and reconstituted on 30 March 2007, and Jammu and Kashmir, whose Council was abolished by '
        'the Reorganisation Act of 2019.',
        note='Why it happened: the Assembly of 1956 wanted the option of a second chamber and '
             'objected to the cost of one, so Article 169 gave every state both. What followed: a '
             'chamber abolished and revived inside one state, and a provision for Madhya Pradesh, '
             'made by the 7th Amendment, on which the presidential notification has never issued.')
    svg = _plate(svg)
    return ('A chamber that comes and goes', svg,
            'The political history of the Legislative Council in four beats, from 1958 to 2019.')


def ch15_timeline():
    svg, _ = F.timeline([
        ('1956', 'The 7th Amendment permits one Governor for two states and a Council in Madhya '
                 'Pradesh', 'amber'),
        ('1985', 'Andhra Pradesh abolishes the Council it had constituted in 1958', 'crimson'),
        ('2010', 'Tamil Nadu resolves to revive its Council; the Act of 2010 is never enforced',
         'indigo'),
        ('2019', 'The Jammu and Kashmir Reorganisation Act abolishes the state Council', 'gold'),
        ('2023', 'Madhya Pradesh has still had no Council, the notification never having issued',
         'green'),
    ], 'Article 169, used and unused',
        'A vertical timeline of the use of Article 169: the amendment of 1956, the abolition in '
        'Andhra Pradesh in 1985 of the Council constituted there in 1958, the unenforced Tamil Nadu '
        'Act of 2010, the abolition in Jammu and Kashmir in 2019, and the Madhya Pradesh provision '
        'that was never activated.',
        note='The dates are the answer to a question that looks like trivia and is not: the '
             'Constitution permits a second chamber in a state, the state has to ask twice, and '
             'the record shows how rarely the asking has been carried through.')
    return ('Article 169, in five dates', svg,
            'The record of the provision for creating and abolishing Legislative Councils.')


def ch15_mp():
    svg, _ = F.seats([
        ('Bharatiya Janata Party', 163, 'amber'),
        ('Indian National Congress', 66, 'indigo'),
        ('Bharat Adivasi Party', 1, 'green'),
    ], 'The Madhya Pradesh Assembly, 2023',
        'A seat by seat grid of the 230 elective seats of the Madhya Pradesh Assembly after the '
        'election of November 2023: 163 for the Bharatiya Janata Party, 66 for the Congress and 1 '
        'for the Bharat Adivasi Party. The nominated Anglo-Indian seat has not existed since 25 '
        'January 2020, so the grid has no twenty third category in it.',
        note='The House is unicameral, so these 230 members are the whole legislature. Every one '
             'of the 230 is elected: the nominated Anglo-Indian seat lapsed on 25 January 2020, so '
             'the grid draws the elective House of 2023 and not the 231 a House with that '
             'nomination would have had. Of the seats, 35 are reserved for the Scheduled Castes '
             'and 47 for the Scheduled Tribes, and that reservation runs to 2030 under the 104th '
             'Amendment.',
        footer='230 seats, all of them elective since the nominated seat lapsed on 25 January 2020. '
               'A majority is 116. The same voters also choose the 11 members of the Rajya Sabha '
               'allotted to the state.')
    return ('The House, seat by seat', svg,
            'The composition of the state Assembly as a grid, so that the majority can be counted '
            'rather than read.')


FIGS.update({'ch15-twochambers': ch15_twochambers, 'ch15-council': ch15_council,
             'ch15-delay': ch15_delay, 'ch15-position': ch15_position,
             'ch15-story': ch15_story, 'ch15-timeline': ch15_timeline,
             'ch15-size': ch15_size, 'ch15-clocks': ch15_clocks,
             'ch15-mp': ch15_mp})


# ---------------------------------------------------------------- chapter 16
def ch16_strength():
    svg, _ = F.bars('The Court grows by statute', 'judges, including the Chief Justice', [
        ('1950, the original eight', 8, 'indigo'),
        ('1956', 11, 'amber'),
        ('1960', 14, 'green'),
        ('1978', 18, 'gold'),
        ('1986', 26, 'crimson'),
        ('2009', 31, 'indigo'),
        ('2019', 34, 'amber'),
        ('2026, where it stands', 38, 'green'),
    ], 'Eight strengths, and seven increases, with no decrease',
        'Eight bars show the strength of the Supreme Court as Parliament fixed it: eight in 1950, '
        'eleven in 1956, fourteen in 1960, eighteen in 1978, twenty six in 1986, thirty one in 2009, '
        'thirty four in 2019 and thirty eight in 2026, which is eight strengths and seven increases.',
        note='The number is a parliamentary decision and not a constitutional one, which is why the '
             'Court has grown faster than the Constitution says anything about it. The two dates a '
             'reader gets wrong are 1978 and 2009, because the increases came in those years and '
             'not in 1977 and 2008.')
    return ('Eight strengths, seven increases', svg,
            'The authorised strength of the Supreme Court at each increase since 1950, eight '
            'strengths in all.')


def ch16_review():
    svg, _ = F.timeline([
        ('1967', 'Golaknath: an amendment is law, and Article 13 reaches it', 'amber'),
        ('1973', 'Kesavananda: the basic structure, 7 to 6', 'indigo'),
        ('1980', 'Minerva Mills: the amending power is not unlimited', 'green'),
        ('2007', 'I. R. Coelho: the Ninth Schedule is not a shelter', 'crimson'),
    ], 'Four cases, and the road from Article 13 to the Ninth Schedule',
        'A timeline of four judgments: Golaknath in 1967 held that a constitutional amendment is a '
        'law within Article 13, Kesavananda in 1973 held by seven to six that Parliament may not '
        'destroy the basic structure, Minerva Mills in 1980 struck down the clauses that had made an '
        'amendment immune from review, and I. R. Coelho in 2007 held that a law placed in the Ninth '
        'Schedule after 24 April 1973 can be tested against the basic structure.',
        note='Each case answers the case before it. Golaknath told Parliament that Article 13 reaches '
             'an amendment, Kesavananda answered that Parliament may amend but not destroy, Minerva '
             'Mills closed the route of making an amendment immune, and Coelho closed the last route, '
             'which was to put a law in the Ninth Schedule and call it protected.')
    return ('How the Court reached the Ninth Schedule', svg,
            'Four judgments between 1967 and 2007 that built the review of constitutional amendments.')


def ch16_doctrines():
    svg, _ = F.tree(('Six doctrines, one question each', 'indigo'), [
        ('About the statute', ['severability: the bad clause is cut out, 1957',
                               'eclipse: the law sleeps while the right stands, 1955'], 'green'),
        ('About the person', ['waiver: a right cannot be given up, 1959',
                              'prospective overruling: the past is left alone, 1967'], 'amber'),
        ('About the list', ['pith and substance: what the law is really about, 1947',
                            'colourable legislation: the form hides the subject, 1953'], 'crimson'),
    ], 'Three questions, two doctrines each, and the year that states it',
        'A tree of six doctrines in three pairs: severability and eclipse about the statute, waiver '
        'and prospective overruling about the person, and pith and substance and colourable '
        'legislation about the legislative list, with the year of the case that states each.',
        note='A challenge usually needs one doctrine from each branch. A land law challenged for '
             'entering the state list needs pith and substance, a land law that conflicts with a '
             'right needs eclipse, and a land law with one bad clause needs severability.')
    return ('Six doctrines, in three pairs', svg,
            'The six doctrines of constitutional interpretation, grouped by the question each answers.')


def ch16_consultation():
    svg, _ = F.cascade([
        ('1981', 'Exchange of views', 'consultation does not mean concurrence', 'amber'),
        ('1993', 'Concurrence', 'the Chief Justice advice binds the President', 'indigo'),
        ('1998', 'A plurality', 'a collegium of four, not one man', 'green'),
        ('2015', 'The collegium survives', 'the Commission is struck down', 'crimson'),
    ], 'Four readings of one word',
        'Four stages in the meaning of consultation: the First Judges case of 1981 read it as '
        'exchange of views, the Second Judges case of 1993 as concurrence, the Third Judges case of '
        '1998 as the opinion of a collegium of four, and the Fourth Judges case of 2015 restored the '
        'collegium by striking down the National Judicial Appointments Commission.',
        note='Article 124 says the President appoints after consultation. Everything that follows, '
             'including the word collegium and the entire quarrel between the judiciary and the '
             'executive, is a judicial reading of four syllables that the Constitution does not use.')
    return ('What consultation came to mean', svg,
            'The four judicial readings of the word consultation in Article 124.')


def ch16_jurisdiction():
    svg, _ = F.tree(('The Supreme Court', 'indigo'), [
        ('Where it is the only court', ['disputes between the Union and the states', 'and between '
                                                                                     'states, under '
                                                                                     'Article 131'],
         'crimson'),
        ('Where it hears appeals', ['constitutional, civil and criminal appeals', 'and special '
                                                                                   'leave under '
                                                                                   'Article 136'],
         'amber'),
        ('Where it answers', ['a reference by the President under Article 143', 'and review of its '
                                                                                'own judgments '
                                                                                'under Article 137'],
         'green'),
    ], 'Seven jurisdictions in three groups',
        'A tree sorting the Supreme Court jurisdictions into the exclusive original jurisdiction '
        'over federal disputes, the appellate jurisdiction including special leave, and the '
        'advisory and review powers, with the writ jurisdiction held concurrently with the High '
        'Courts.',
        note='The grouping is the exam answer. Exclusive original jurisdiction is the only place '
             'where no other court can act. Writ jurisdiction under Article 32 is original but not '
             'exclusive, because Article 226 gives the High Courts the same power in wider terms.')
    return ('Exclusive, appellate, advisory', svg,
            'The jurisdictions of the Supreme Court sorted by who else may act.')


def ch16_removal():
    svg, _ = F.flow([
        ('A motion of 100 or 50', 'amber'),
        ('Admitted?', 'crimson'),
        ('A committee reports', 'indigo'),
        ('Special majority in both', 'green'),
        ('Address to the President', 'gold'),
    ], 'Impeachment, in five steps',
        'A five step flow for the removal of a Supreme Court judge: a motion signed by 100 members '
        'of the Lok Sabha or 50 of the Rajya Sabha, admission by the presiding officer, a three '
        'member inquiry committee, a special majority in each House, and an address to the '
        'President.', decision_at=1,
        note='The barrier is the second step. There is no appeal against a refusal to admit the '
             'motion, and no judge of the Supreme Court has been removed, in one attempt, that of '
             'Justice V. Ramaswami, whose motion failed in the Lok Sabha in 1993.')
    return ('The motion that has never succeeded', svg,
            'The procedure for removing a Supreme Court judge, with the admission of the motion as '
            'the gate.')


def ch16_independence():
    svg, _ = F.stack([
        ('Appointment', 'by the President after consultation, which the Court reads as the '
                        'collegium', 'indigo'),
        ('Tenure', 'until sixty five, with no renewal and no further office', 'green'),
        ('Salary', 'charged on the Consolidated Fund and not variable to disadvantage', 'amber'),
        ('Removal', 'only by address of both Houses on proved misbehaviour or incapacity',
         'crimson'),
        ('Conduct', 'no practice after retirement in the courts of the Union or the states',
         'gold'),
    ], 'Five locks on the door',
        'Five bands set out the safeguards of judicial independence: appointment through '
        'consultation, tenure to sixty five, salary charged on the Consolidated Fund, removal only '
        'by a parliamentary address, and a bar on practice after retirement.',
        note='The fifth lock is the weakest in practice, because the bar applies to the Supreme '
             'Court and the High Courts and not to tribunals and commissions, which is why retired '
             'judges are found in both. The first is the most contested, because appointment is '
             'where independence is either secured or lost.')
    return ('Five locks, one of them loose', svg,
            'The five constitutional safeguards of the independence of the judiciary.')


def ch16_story():
    svg, _ = F.story([
        ('Aug 2014', 'Parliament passes the 99th Amendment and the Commission Act', 'amber'),
        ('Oct 2014', 'The Acts receive assent and the Commission is constituted', 'indigo'),
        ('Oct 2015', 'A five judge bench strikes both down by four to one', 'crimson'),
        ('2015 to today', 'The collegium returns, and the memorandum stays unwritten', 'gold'),
    ], 'The amendment that lasted a year',
        'Four beats trace the National Judicial Appointments Commission: the 99th Amendment and '
        'the Act of 2014, the constitution of the Commission, the judgment of October 2015 that '
        'struck both down, and the return of the collegium with the memorandum of procedure still '
        'unsettled.',
        note='Why it happened: Parliament and every state legislature ratified an amendment that '
             'would have given the executive three of six votes on judicial appointments. What '
             'followed: the Court held that the Commission would compromise independence, the '
             'amendment was voided, and the system it replaced came back with no statutory basis '
             'at all. What remains is a collegium that no text mentions and a memorandum of '
             'procedure that has been negotiated for a decade.')
    svg = _plate(svg)
    return ('The amendment that lasted a year', svg,
            'The National Judicial Appointments Commission from enactment to annulment.')


def ch16_timeline():
    svg, _ = F.timeline([
        ('1950', 'The Court opens in Delhi with eight judges', 'amber'),
        ('1973', 'A. N. Ray is appointed over three senior judges', 'crimson'),
        ('1993', 'Consultation is read as concurrence', 'indigo'),
        ('2015', 'The Commission is struck down and the collegium returns', 'gold'),
        ('2025', 'Surya Kant becomes the fifty third Chief Justice on 24 November', 'green'),
    ], 'Five dates that changed the Court',
        'A timeline of the Supreme Court: the Court opens in 1950 with eight judges, the supersession '
        'of 1973, the Second Judges case of 1993, the striking down of the Commission in 2015, and '
        'the appointment of the fifty third Chief Justice in November 2025.',
        note='The supersession of 1973 is the date the Court itself treats as its lowest point, and '
             'the Second Judges case is its answer to it. Twenty two years separate the injury from '
             'the remedy, which is the ordinary speed of constitutional correction.')
    return ('Five dates', svg,
            'The Supreme Court at five moments between 1950 and 2025.')


def ch16_mp():
    svg, _ = F.demand([
        ('Bhopal', 'Compensation for the gas tragedy of 1984 to be raised',
         'The Court enhanced it in 2010 and heard a curative petition after that', 'partly',
         'amber'),
        ('Examinations', 'A court monitored investigation into the recruitment scandal',
         'The Court supervised the investigation from 2013', 'done', 'green'),
        ('Assembly 2020', 'A floor test within a fixed time',
         'The Court ordered the test and fixed the hour', 'done', 'indigo'),
        ('Raj Bhavan 2026', 'A decision on a Governor serving past five years',
         'A writ petition is pending in the High Court', 'pending', 'crimson'),
    ], 'Madhya Pradesh in the Supreme Court',
        'Four rows of matters from Madhya Pradesh that reached the Supreme Court or the High Court: '
        'the Bhopal compensation, the recruitment scandal, the floor test of 2020, and the petition '
        'on the Governor continuance, with the outcome of each.',
        left_head='THE MATTER', right_head='WHAT THE COURT DID',
        footer='read down: each row is one matter from the state and what came of it')
    return ('Four matters from the state', svg,
            'What Madhya Pradesh has asked of the higher judiciary, and what it received.')


FIGS.update({'ch16-doctrines': ch16_doctrines, 'ch16-review': ch16_review, 'ch16-strength': ch16_strength, 'ch16-consultation': ch16_consultation,
             'ch16-jurisdiction': ch16_jurisdiction, 'ch16-removal': ch16_removal,
             'ch16-independence': ch16_independence, 'ch16-story': ch16_story,
             'ch16-timeline': ch16_timeline, 'ch16-mp': ch16_mp})


# ---------------------------------------------------------------- chapter 17
def ch17_common():
    svg, _ = F.tree(('Twenty five High Courts', 'indigo'), [
        ('Three serve more than one state', ['Guwahati, for four states', 'Punjab and Haryana, '
                                                                          'with Chandigarh',
         'Jammu and Kashmir with Ladakh'], 'crimson'),
        ('One union territory stands alone', ['Delhi has had its own court since 1966',
                                              'the others do not'], 'amber'),
        ('The rest follow the states', ['the territories of a High Court are the territories',
                                        'of the states and territories it serves'], 'green'),
    ], 'Article 214, read with Article 231',
        'A tree of the twenty five High Courts: three with jurisdiction over more than one state, '
        'Delhi as the only union territory with a separate court, and the remainder following the '
        'state boundaries.',
        note='The Seventh Amendment of 1956 made the common High Court possible, and Article 231 '
             'gives Parliament the power to establish one for two or more states or for states and '
             'a union territory. Parliament may also extend or exclude a court jurisdiction over '
             'a union territory, which is why Lakshadweep is in Kerala and Puducherry in Madras.')
    return ('Three common, one alone', svg,
            'How the twenty five High Courts map onto twenty eight states and eight territories.')


def ch17_twentyfive():
    svg, _ = F.tree(('Twenty five courts', 'indigo'), [
        ('The three presidencies, 1862', ['Calcutta 1862', 'Bombay 1862', 'Madras 1862'], 'amber'),
        ('The provincial additions, 1866 to 1949', ['Allahabad 1866', 'Patna 1916',
                                                    'Jammu and Kashmir 1928', 'Nagpur 1936',
                                                    'Punjab and Haryana 1947', 'Orissa 1948',
                                                    'Gauhati 1948', 'Rajasthan 1949'], 'green'),
        ('After the Constitution, 1954 to 1975', ['Telangana 1954, the court at Hyderabad',
                                                  'Kerala 1956', 'Madhya Pradesh 1956',
                                                  'Gujarat 1960', 'Delhi 1966',
                                                  'Himachal Pradesh 1971', 'Sikkim 1975'], 'gold'),
        ('The new states, 2000 to 2019', ['Chhattisgarh 2000', 'Jharkhand 2000',
                                          'Uttarakhand 2000', 'Meghalaya 2013', 'Manipur 2013',
                                          'Tripura 2013', 'Andhra Pradesh 2019'], 'crimson'),
    ], 'Twenty five courts, twenty eight States, eight Union territories',
        'Every High Court in the order it was founded, grouped by the era that produced it. Three '
        'of the twenty five serve more than one State: Gauhati serves Assam, Nagaland, Mizoram and '
        'Arunachal Pradesh, Punjab and Haryana serves two States and Chandigarh under Article 231, '
        'and Jammu and Kashmir and Ladakh serves the two Union territories that were a State until '
        '2019.',
        note='The count has not changed since 1 January 2019, when the court for Telangana was '
             'separated from the court of Andhra Pradesh. Delhi is the only Union territory with a '
             'court of its own, and it has had one since 1966.')
    return ('Twenty five, in four foundings', svg,
            'The High Courts by year of establishment, with the three common courts named on the '
            'figure.')


def ch17_jurisdiction():
    svg, _ = F.tree(('The High Court', 'indigo'), [
        ('Article 225, jurisdiction as it stood', ['the Letters Patent powers, continued',
                                                   'original civil suits in four courts'], 'gold'),
        ('Article 226, the writ power', ['habeas corpus, mandamus, prohibition',
                                         'certiorari and quo warranto',
                                         'for a right, or for any other purpose'], 'green'),
        ('Article 227, superintendence', ['over all courts and tribunals in the territory',
                                          'Article 227(4) leaves out the Armed Forces'], 'amber'),
        ('Article 228, the constitutional question', ['withdraw the case from below',
                                                      'decide it, or decide the question and return it'],
         'slate'),
        ('The appellate side', ['civil first and second appeals, and intra court appeals',
                                'criminal appeals, and every death sentence confirmed'], 'crimson'),
    ], 'Seven heads of jurisdiction, five of them drawn here',
        'The jurisdiction of a High Court by the article that confers it. Article 226 is the widest '
        'power in the chapter because it runs for a fundamental right and for any other purpose, '
        'while Article 32 exists only for a fundamental right.',
        note='Article 226(1) names five writs and then adds directions, orders or writs of any nature, '
             'so the remedy is not limited to the five. Superintendence under Article 227 is both '
             'judicial and administrative, and the Armed Forces are excluded by Article 227(4).')
    return ('The court below has the wider writ', svg,
            'How the seven heads of jurisdiction divide between the articles, with the writ power '
            'and its five names.')


def ch17_writ():
    svg, _ = F.stack([
        ('Who may be approached', 'the High Court under Article 226, or the Supreme Court under '
                                  'Article 32, at the choice of the litigant', 'indigo'),
        ('What may be enforced', 'a fundamental right in either court, and any other legal right '
                                 'in the High Court alone', 'green'),
        ('Against whom', 'any person, authority or government, including one outside the state '
                         'where the cause of action arises inside it', 'amber'),
        ('How safe the power is', 'part of the basic structure since 1997, and so beyond amendment',
         'crimson'),
    ], 'Article 226 against Article 32',
        'Four bands compare the writ powers: who may be approached, what may be enforced, against '
        'whom the writ runs, and the holding of 1997 that keeps both powers beyond amendment.',
        note='The common answer in an examination, that the Supreme Court is the higher court and '
             'therefore the wider one, is the wrong answer. Article 32 is confined to fundamental '
             'rights, and Article 226 covers any legal right. The remedy at the top is narrower '
             'than the remedy below it.')
    return ('The lower court has the wider writ', svg,
            'The writ jurisdiction of a High Court and of the Supreme Court compared point by '
            'point.')


def ch17_delta():
    svg, _ = F.delta(
        ('Before 26 January 1950', [('jurisdiction as the Letters Patent gave it', 'gold'),
                                    ('original civil business in the presidency towns', 'gold'),
                                    ('no writs, and no revenue jurisdiction', 'gold'),
                                    ('no power over tribunals', 'gold')]),
        ('After the Constitution', [('Article 226 writs for rights and other purposes', 'green'),
                                    ('revenue jurisdiction added by Article 225', 'green'),
                                    ('superintendence under Article 227', 'green'),
                                    ('control over the subordinate courts', 'green')]),
        ('The Constitution', '1950', 'crimson'),
        'What the Constitution added to a court that already existed',
        'Two panels of jurisdiction, before and after 26 January 1950, with four additions made by '
        'the Constitution: the writ power, revenue jurisdiction, superintendence over tribunals and '
        'control over the subordinate courts.',
        note='The High Court is not a creation of the Constitution. It is a colonial court that the '
             'Constitution continued, and Article 225 froze its jurisdiction at the 1950 position '
             'before adding to it. That is why the powers of the court differ from state to state '
             'even now.')
    return ('A colonial court, continued and enlarged', svg,
            'The jurisdiction of the High Court before and after the commencement of the '
            'Constitution.')


def ch17_transfer():
    svg, _ = F.flow([
        ('The collegium of four', 'indigo'),
        ('The Chief Justice advises', 'amber'),
        ('The President orders', 'green'),
        ('The judge may challenge', 'crimson'),
    ], 'How a judge is transferred',
        'A four step flow for the transfer of a High Court judge: the collegium of four considers '
        'the proposal, the Chief Justice of India advises, the President orders the transfer, and '
        'the transferred judge alone may challenge it.',
        note='Everything here comes from case law and not from the text. Article 222 says only that '
             'the President may transfer a judge after consulting the Chief Justice. The collegium, '
             'the consultation with the two chief justices and the right of the judge to challenge '
             'were added by the Court, in 1977, in 1994 and in 1998.')
    return ('Transfer, and who may object', svg,
            'The procedure for transferring a High Court judge, which the Constitution states in '
            'one sentence.')


def ch17_below():
    svg, _ = F.cascade([
        ('1', 'The High Court', 'appeals, writs and superintendence', 'indigo'),
        ('2', 'District and Sessions', 'one officer, two capacities, civil and criminal', 'amber'),
        ('3', 'Civil Judge and Chief Judicial Magistrate', 'unlimited civil value, crimes to seven '
                                                          'years', 'green'),
        ('4', 'Judicial Magistrates', 'the first court a litigant or an accused meets', 'crimson'),
    ], 'Four tiers, and one officer with two names',
        'Four tiers of courts below the High Court: the High Court, the district and sessions '
        'court, the court of the civil judge and the chief judicial magistrate, and the courts of '
        'the judicial magistrates.',
        note='The district judge and the sessions judge are the same person, called by one name on '
             'the civil side and the other on the criminal side. A death sentence passed by the '
             'sessions judge must be confirmed by the High Court whether or not there is an appeal, '
             'which is the only place in the hierarchy where confirmation is automatic.')
    return ('Four tiers', svg,
            'The subordinate judiciary below a High Court, tier by tier.')


def ch17_ladder():
    svg, _ = F.stack([
        ('Elevation to the High Court',
         'Article 217(2)(a): ten years of judicial office, and the collegium above it', 'crimson'),
        ('District and sessions judge',
         'the officer with two names; Article 233 has the Governor appoint in consultation with the '
         'High Court, and seven years at the Bar for a direct entrant', 'green'),
        ('Additional district and sessions judge',
         'promotion within the service, under the control of the High Court in Article 235', 'slate'),
        ('Senior civil judge, and chief judicial magistrate',
         'promotion within the service, under the control of the High Court in Article 235', 'indigo'),
        ('Civil judge, junior division, and judicial magistrate first class',
         'Article 234: entry through the State judicial service examination, appointed by the Governor',
         'amber'),
    ], 'Five rungs, and a pyramid of courts',
        'The subordinate judiciary from the High Court down to the civil judge. The ladder narrows as '
        'it rises, and control of every rung below the district judge is vested in the High Court by '
        'Article 235.',
        note='An All India Judicial Service under Article 312 would recruit at the district judge level '
             'and no lower, because Article 312(3) stops the service at that rank.')
    return ('The ladder below the High Court', svg,
            'The subordinate judiciary rung by rung, with the article that governs each rung and the '
            'officer who is a district judge and a sessions judge at once.')


def ch17_statutes():
    svg, _ = F.demand([
        ('Family Court', 'Marriage and family disputes, with conciliation first',
         'The Family Courts Act', '1984', 'green'),
        ('Lok Adalat', 'Settles pending and pre litigation disputes by consent',
         'The Legal Services Authorities Act', '1987', 'amber'),
        ('Permanent Lok Adalat', 'A standing forum for public utility services',
         'The amendment to the Act of 1987', '2002', 'indigo'),
        ('Gram Nyayalaya', 'A court reachable from the village',
         'The Gram Nyayalayas Act, on the 114th Law Commission report', '2008', 'gold'),
        ('Commercial Court', 'High value commercial suits, on a fast track',
         'The Commercial Courts Act, on the 253rd Law Commission report', '2015', 'crimson'),
    ], 'Five courts Parliament invented',
        'Five statutory courts listed against the reason for each: family courts, lok adalats, '
        'permanent lok adalats, gram nyayalayas and commercial courts, with the Act that created '
        'each and the Law Commission report behind two of them.',
        left_head='THE COURT', right_head='THE INSTRUMENT', footer='read down: each row is one '
                                                                   'court, the statute that made '
                                                                   'it and the year it came')
    return ('Five courts outside the Constitution', svg,
            'The statutory courts that sit beside the constitutional hierarchy, and the Act behind '
            'each.')


def ch17_story():
    svg, _ = F.story([
        ('1936', 'Letters Patent establishes the Nagpur High Court', 'amber'),
        ('1956', 'The court moves to Jabalpur with the new state', 'indigo'),
        ('1968', 'The Indore and Gwalior benches are made permanent', 'crimson'),
        ('2000', 'Chhattisgarh is carved out, and a new court takes half the districts', 'gold'),
    ], 'A court that moved, and then divided',
        'Four beats in the history of the Madhya Pradesh High Court: the Letters Patent of 1936, '
        'the move to Jabalpur in 1956, the permanent benches of 1968, and the creation of a '
        'separate High Court for Chhattisgarh in 2000.',
        note='Why it happened: a province of the Central Provinces and Berar needed a court, and '
             'after 1956 the state needed one that sat inside it. What followed: two benches to '
             'serve Malwa and the Chambal, and then a partition of the court itself when '
             'Chhattisgarh was made a state. What remains is one principal seat, two benches, and '
             'a sanctioned strength that the state has never filled.')
    svg = _plate(svg)
    return ('A court that moved, and then divided', svg,
            'The Madhya Pradesh High Court from 1936 to the partition of 2000.')


def ch17_timeline():
    svg, _ = F.timeline([
        ('1862', 'High Courts are set up at Calcutta, Bombay and Madras', 'amber'),
        ('1866', 'A fourth is established at Allahabad', 'indigo'),
        ('1956', 'The Seventh Amendment permits one court for two or more states', 'green'),
        ('1997', 'The writ power is held to be part of the basic structure', 'crimson'),
        ('2024', 'Three new criminal codes change the work of every sessions court', 'gold'),
    ], 'Five dates for the court below',
        'A timeline of the High Courts: the Letters Patent courts of 1862 and 1866, the common High '
        'Court permitted in 1956, the basic structure holding on writs in 1997, and the new '
        'criminal codes of 2024.',
        note='The two dates that matter to a litigant are the last two. In 1997 the Court held that '
             'the writ jurisdiction cannot be taken away even by an amendment, and in 2024 the '
             'codes changed the procedure that every appeal below the High Court runs on.')
    return ('Five dates', svg,
            'The High Court at five moments between 1862 and 2024.')


def ch17_mp():
    """The Court at Jabalpur in September 2026: 53 sanctioned, 38 serving, 15 vacant.

    The audit of chapter 16 found the old drawing carrying 33 serving and 20
    vacant, which is 53 less 20 and reverses the error rather than fixing it. Both
    old values are drawn struck through beside the new ones, so the correction is
    visible in the drawing a candidate revises from.
    """
    svg, _ = F.bars('The court and its vacancies', 'judges', [
        ('Sanctioned strength', 53, 'indigo'),
        ('Serving, September 2026', 38, 'amber', 33),
        ('Vacant', 15, 'crimson', 20),
    ], '53 sanctioned, 38 serving, 15 vacant: about 28 per cent of the court is empty',
        'Three bars for the Madhya Pradesh High Court in September 2026: fifty three sanctioned '
        'posts, thirty eight judges serving and fifteen vacancies, about twenty eight per cent.',
        note='53 less 38 is 15, and 53 less 20 is 33: a vacancy count printed without the '
             'strength beside it can be wrong by eighteen judges and still look like a number. '
             'That is why the three bars are read together. The gap is the ordinary condition of '
             'the High Courts, and the sanction has stood at 53 in recent years; it is filled '
             'only when the collegium and the government agree, which is the point the chapter '
             'makes about capacity rather than money.')
    return ('Fifty three posts, thirty eight judges', svg,
            'The sanctioned and working strength of the Madhya Pradesh High Court, and the '
            'fifteen vacancies between them.')


FIGS.update({'ch17-common': ch17_common, 'ch17-twentyfive': ch17_twentyfive,
             'ch17-ladder': ch17_ladder,
             'ch17-jurisdiction': ch17_jurisdiction, 'ch17-writ': ch17_writ, 'ch17-delta': ch17_delta,
             'ch17-transfer': ch17_transfer, 'ch17-below': ch17_below,
             'ch17-statutes': ch17_statutes, 'ch17-story': ch17_story,
             'ch17-timeline': ch17_timeline, 'ch17-mp': ch17_mp})


# ---------------------------------------------------------------- chapter 18
def ch18_three():
    svg, _ = F.tree(('Part XVIII, Articles 352 to 360', 'indigo'), [
        ('Article 352', ['war, external aggression or armed rebellion', 'the whole country or a '
                                                                        'part, and no time limit'],
         'crimson'),
        ('Article 356', ['the government of a state cannot be carried on', 'a state, and three '
                                                                           'years at the most'],
         'amber'),
        ('Article 360', ['a threat to the financial stability or credit of India', 'never used in '
                                                                                   'seventy five '
                                                                                   'years'], 'green'),
    ], 'Three proclamations, three different clocks',
        'A tree of the three emergencies: Article 352 for war, external aggression or armed '
        'rebellion, Article 356 for a failure of the constitutional machinery in a state, and '
        'Article 360 for a threat to financial stability, which has never been used.',
        note='Only the first is called an emergency by the Constitution. The second is a '
             'proclamation about a state, and the third is a proclamation about money. The three '
             'differ in their grounds, in the majority needed to approve them, in their maximum '
             'duration, and in their effect on fundamental rights, which is the whole of the '
             'examination on this chapter.')
    return ('Three proclamations', svg,
            'The three emergencies of Part XVIII, with the ground and the outer limit of each.')


def ch18_clock():
    svg, _ = F.flow([
        ('Proclamation by the President', 'crimson'),
        ('One month, special majority', 'amber'),
        ('Six months at a time', 'green'),
        ('No outer limit', 'indigo'),
        ('Disapproval by the Lok Sabha', 'gold'),
    ], 'The clock on Article 352',
        'A five step flow for a national emergency: the proclamation, approval by both Houses '
        'within one month by special majority, continuance for six months at a time, no outer '
        'limit, and revocation if the Lok Sabha disapproves.',
        note='The last step is the safeguard that the 44th Amendment added. One tenth of the '
             'members of the Lok Sabha may give notice, the Speaker must convene a sitting within '
             'fourteen days, and a resolution of disapproval passed by a simple majority obliges '
             'the President to revoke the proclamation.')
    return ('One month, then six months at a time', svg,
            'The approval and continuance of a national emergency, and the way out of it.')


def ch18_toggle():
    svg, _ = F.delta(
        ('In normal times', [('the states have their own executive', 'gold'),
                             ('the State List belongs to the states', 'gold'),
                             ('the states receive their share of revenue', 'gold'),
                             ('the Assembly lives its five years', 'gold')]),
        ('Under Article 352', [('the Union may direct a state on any matter', 'crimson'),
                               ('Parliament may legislate on the State List', 'crimson'),
                               ('the President may alter the sharing of revenue', 'crimson'),
                               ('the House may be extended a year at a time', 'crimson')]),
        ('Article 352', '', 'amber'),
        'The switch that turns a federation into a union',
        'Two panels compare the constitutional position in normal times and under a national '
        'emergency: the executive, the legislative list, the sharing of revenue and the life of '
        'the Assembly all change, and none of them is amended.',
        note='Ambedkar said in the Assembly that other federations are placed in a tight mould and '
             'cannot change their form, while this Constitution can be federal or unitary according '
             'to the time and the circumstance. That sentence is the design of Part XVIII, and the '
             'cost of the design is the whole of the criticism that follows in this chapter.')
    return ('Federal in peace, unitary in emergency', svg,
            'What changes in the working of the Constitution when Article 352 is proclaimed.')


def ch18_fr():
    svg, _ = F.stack([
        ('Article 358', 'the six freedoms of Article 19 fall silent, but only for a war or an '
                        'external aggression since 1978', 'crimson'),
        ('What is protected', 'only a law related to the emergency, and executive action under '
                              'that law', 'amber'),
        ('Article 359', 'the enforcement of other rights may be suspended by presidential order, '
                        'not the rights themselves', 'indigo'),
        ('What cannot be touched', 'Articles 20 and 21, since the 44th Amendment', 'green'),
        ('What survives', 'no remedy for what was done while the order was in force', 'gold'),
    ], 'Two articles and one exception',
        'Five bands set out the effect of an emergency on fundamental rights: Article 358 on the '
        'freedoms of Article 19, the protection limited to emergency laws, Article 359 on the '
        'enforcement of other rights, the bar on touching Articles 20 and 21, and the survival of '
        'past acts.',
        note='The difference between the two articles is the difference between the right and the '
             'remedy. Article 358 suspends the rights themselves and needs no order. Article 359 '
             'suspends only the right to move a court, and needs a presidential order that '
             'specifies the rights. A right that cannot be enforced is, for the person detained, '
             'the same as a right that does not exist, which is what the 44th Amendment was '
             'repairing when it protected Articles 20 and 21.')
    return ('The right and the remedy', svg,
            'How Articles 358 and 359 work after the 44th Amendment.')


def ch18_mp():
    svg, _ = F.cascade([
        ('6 Dec 1992', 'The mosque is demolished', 'the state government is held responsible',
         'crimson'),
        ('16 Dec 1992', 'President rule', 'the Assembly is suspended and the state is run from '
                                          'Delhi', 'amber'),
        ('Nov 1993', 'The election', 'the state votes while the proclamation is still in force',
         'indigo'),
        ('11 Mar 1994', 'Bommai', 'the Court upholds the dismissal on the ground of secularism',
         'green'),
    ], 'Madhya Pradesh, December 1992',
        'Four stages of the 1992 President rule in Madhya Pradesh: the demolition on 6 December, '
        'the proclamation on 16 December, the election of November 1993 and the judgment of 11 '
        'March 1994 that upheld the dismissal.',
        note='The state is one of the three on which the Bommai holding was made. The Court held '
             'that secularism is a basic feature, that a state government which acts against it '
             'may be dismissed, and that the proclamation is nevertheless subject to review on the '
             'material before the President. Both halves of that holding are used in every later '
             'case, by whichever side finds them convenient.')
    return ('The state that made the case', svg,
            'The 1992 proclamation in Madhya Pradesh and the judgment that upheld it.')


def ch18_story():
    svg, _ = F.story([
        ('25 Jun 1975', 'An internal disturbance is proclaimed, without the Cabinet', 'crimson'),
        ('1975 to 1977', 'The press is censored and the election is postponed', 'amber'),
        ('Mar 1977', 'The election is held and the government is defeated', 'indigo'),
        ('1978', 'The 44th Amendment repairs the clauses that allowed it', 'green'),
    ], 'How the emergency of 1975 was closed',
        'Four beats from the proclamation of 25 June 1975 through the censorship and the postponed '
        'election to the defeat of 1977 and the 44th Amendment of 1978.',
        note='Why it happened: the Constitution of 1950 allowed a proclamation on the vague ground '
             'of internal disturbance, on the advice of the Prime Minister alone, approved by a '
             'simple majority, with no limit and no route to disapproval. What followed: an '
             'election that removed the government, and an amendment that substituted armed '
             'rebellion for internal disturbance, required the Cabinet in writing, raised the '
             'majority, fixed a six month cycle and gave the Lok Sabha a way to disapprove. What '
             'remains is a chapter that was rewritten by the experience of nineteen months.')
    svg = _plate(svg)
    return ('Nineteen months, and the repair', svg,
            'The emergency of 1975 and the amendment that followed it.')


def ch18_timeline():
    svg, _ = F.timeline([
        ('1962', 'A national emergency is proclaimed during the China war', 'amber'),
        ('1971', 'A second is proclaimed during the war with Pakistan', 'indigo'),
        ('1975', 'A third is proclaimed on internal disturbance', 'crimson'),
        ('1978', 'The 44th Amendment rewrites the chapter', 'green'),
        ('2018', 'President rule begins in Jammu and Kashmir, and lasts to 2019', 'gold'),
    ], 'Five dates, and only three emergencies',
        'A timeline of the emergency provisions: the proclamations of 1962, 1971 and 1975, the '
        '44th Amendment of 1978, and the President rule in Jammu and Kashmir from 2018 to 2019.',
        note='A national emergency has been proclaimed three times and a financial emergency never. '
             'The chapter that was written to be used has been used least, and the provision that '
             'was meant to remain a dead letter, Article 356, has been used more than a hundred '
             'times.')
    return ('Three emergencies, and one article used too often', svg,
            'The national emergencies, the amendment and the longest recent use of Article 356.')


FIGS.update({'ch18-three': ch18_three, 'ch18-clock': ch18_clock, 'ch18-toggle': ch18_toggle,
             'ch18-fr': ch18_fr, 'ch18-mp': ch18_mp, 'ch18-story': ch18_story,
             'ch18-timeline': ch18_timeline})


# ---------------------------------------------------------------- courtrooms 12 to 18
# One figure per case that a chapter argues from. The bench sits above, the two
# parties argue up into the question, and the holding sits below.
def ch12_kehar():
    svg, _ = F.bench(
        'Five judges, 1988', 'May a mercy petition be heard and refused without reasons?',
        [('Kehar Singh', 'the petitioner for mercy has a right to be heard, and the '
                         'President must give reasons', 'amber'),
         ('Union of India', 'the power is constitutional and political, and the courts '
                            'cannot supervise its exercise', 'crimson')],
        'No oral hearing is required, the President may take a different view of the '
        'evidence, the power is exercised on the advice of the Council of Ministers, and '
        'review lies only where the order is irrelevant, irrational, mala fide or '
        'discriminatory.',
        '', 'The mercy power, and the little the Court will do to it',
        'Six judges, a petitioner for mercy and the Union, with the question whether '
        'reasons must be given and the holding that the power is barely reviewable.',
        note='This is the case that decided how little a court can say about a pardon. It '
             'sits in the chapter because the same five propositions govern the Governor '
             'under Article 161, and because prelims asks the review grounds almost verbatim.')
    return ('The pardon the Court would not review', svg,
            'Kehar Singh, 1988: the question at the bar and the holding on review of mercy.')


def ch12_wadhwa():
    svg, _ = F.bench(
        'Five judges, 1986', 'May an ordinance be re-promulgated for ever?',
        [('D. C. Wadhwa and others', 'the same ordinance has been issued again and again '
                                     'without going to the legislature', 'amber'),
         ('State of Bihar', 'the Governor may withdraw and reissue an ordinance whenever '
                            'the legislature is not in session', 'crimson')],
        'Re-promulgation is a fraud on the Constitution. An ordinance must be laid before '
        'the legislature, and a practice of keeping it alive by renewal defeats Article 213.',
        '', 'Two hundred and fifty six ordinances, and the practice that ended',
        'The petitioners against the State of Bihar, the question whether an ordinance may '
        'be renewed indefinitely, and the holding that renewal is a fraud on the '
        'Constitution.',
        note='The figures come from the record: 256 ordinances between 1967 and 1981, some '
             'kept alive for up to fourteen years without ever being placed before the '
             'legislature. The case is why an ordinance is now a temporary measure in fact '
             'and not only in form.')
    return ('The ordinance that would not die', svg,
            'D. C. Wadhwa, 1986: re-promulgation as a fraud on the Constitution.')


def ch12_shamsher():
    svg, _ = F.bench(
        'Five judges, 1974', 'Whose satisfaction does the Constitution mean?',
        [('Shamsher Singh and another', 'the Governor dismissed us on his own view, '
                                        'without the advice of the ministers', 'amber'),
         ('State of Punjab', 'the Governor acted on the advice tendered to him, and the '
                             'satisfaction is the Council of Ministers', 'crimson')],
        'Wherever the Constitution requires the satisfaction of the President or the '
        'Governor, it is the satisfaction of the Council of Ministers. The head of state '
        'acts on aid and advice except in the narrow fields where the text gives him a '
        'discretion.',
        '', 'Whose satisfaction is it?',
        'Two dismissed judicial officers against the State of Punjab, the question whose '
        'satisfaction the Constitution requires, and the holding that it is the Council of '
        'Ministers.',
        note='The point looks technical and is the foundation of the parliamentary system. '
             'Every reference in this course to a Governor acting on advice, and every place '
             'where he does not, is measured against this case.')
    return ('The satisfaction is the ministers', svg,
            'Shamsher Singh, 1974: the satisfaction of the head of state is the advice of '
            'the ministers.')


def ch13_kihoto():
    svg, _ = F.bench(
        'Five judges, 1992', 'Is the Speaker the last word on defection?',
        [('Kihoto Hollohan', 'a Speaker who decides who has defected is a judge in his own '
                             'cause, and the bar on courts is void', 'amber'),
         ('Zachillhu and others', 'the Tenth Schedule is a constitutional mechanism and '
                                  'the Speaker decides it finally', 'crimson')],
        'The Speaker and the Chairman decide questions of defection, but the decision is '
        'subject to judicial review on the grounds of perversity, mala fides, violation of '
        'natural justice and want of jurisdiction. Para 7, which barred the courts, was '
        'struck down.',
        'One judge held that the whole of the Tenth Schedule needed ratification under '
        'Article 368 and was therefore invalid.',
        'The Speaker decides, but not for ever',
        'A member against the Speaker decision, the question whether the Tenth Schedule '
        'excludes the courts, and the holding that it does not.',
        note='The chapter on Parliament and the chapter on the state legislature both rest '
             'on this case, because the same schedule governs both. It is also the reason a '
             'disqualification petition is now followed by a writ petition within days.')
    return ('The decision that is reviewable', svg,
            'Kihoto Hollohan, 1992: the Speaker decides defection, and the courts review '
            'the decision.')


def ch14_punjab():
    svg, _ = F.bench(
        'Three judges, 10 November 2023', 'May a Governor keep a bill on his desk for ever?',
        [('State of Punjab', 'the bill was passed twice and no decision has been taken '
                             'for months', 'amber'),
         ('Principal Secretary to the Governor', 'Article 200 prescribes no time limit, '
                                                 'and the Governor is the judge of his own '
                                                 'duty', 'crimson')],
        'The Governor must act as soon as possible. On withholding assent he must return '
        'the bill with a message, and he cannot keep it pending indefinitely, because that '
        'would be a veto on the legislature. A Speaker may reconvene a House adjourned '
        'sine die where the session has not been prorogued.',
        '', 'The pocket veto closed, in one paragraph',
        'The State of Punjab against the Governor, the question whether a bill may be held '
        'indefinitely, and the holding that it may not.',
        note='The judgment was delivered on 10 November 2023 and made available on 23 '
             'November. Two years later the Tamil Nadu case pushed the same reasoning '
             'further and deemed ten bills assented to, which is the figure in chapter 14.')
    return ('The desk is not a veto', svg,
            'State of Punjab, 2023: a Governor must decide, and a bill may not be held '
            'indefinitely.')


def ch16_coelho():
    svg, _ = F.bench(
        'Nine judges, 2007', 'Can a law be put beyond the Constitution?',
        [('I. R. Coelho', 'a law placed in the Ninth Schedule takes away fundamental '
                          'rights and cannot be challenged at all', 'amber'),
         ('State of Tamil Nadu', 'the Ninth Schedule is a constitutional protection and '
                                 'courts cannot reopen it', 'crimson')],
        'There is no blanket immunity. Laws placed in the Ninth Schedule after 24 April '
        '1973 are open to challenge where they violate Articles 14, 15, 19 or 21, or the '
        'basic structure. Judicial review is itself a basic feature.',
        '', 'The schedule is not a shelter',
        'A petitioner against the State of Tamil Nadu, the question whether the Ninth '
        'Schedule bars review, and the holding that it does not for laws after 1973.',
        note='The date in the holding is the date of the Kesavananda judgment, which is why '
             'the Waman Rao case of 1980 matters: it fixed the line between laws placed '
             'before the basic structure doctrine and laws placed after it.')
    return ('No shelter in the Ninth Schedule', svg,
            'I. R. Coelho, 2007: laws after 24 April 1973 remain open to challenge.')


def ch17_chandrakumar():
    svg, _ = F.bench(
        'Seven judges, 1997', 'Can a tribunal replace the High Court?',
        [('L. Chandra Kumar', 'a tribunal created by statute cannot take away the writ '
                              'jurisdiction of the High Court', 'amber'),
         ('Union of India', 'Parliament may exclude the courts from the tribunal route '
                            'for the speed of the remedy', 'crimson')],
        'The power of judicial review under Articles 226, 227 and 32 is part of the basic '
        'structure. Tribunals are subject to the supervisory jurisdiction of the High '
        'Court, and an appeal from a tribunal lies to a division bench of the High Court '
        'and not directly to the Supreme Court.',
        '', 'The tribunal is below the High Court',
        'A petitioner against the Union, the question whether a tribunal may exclude the '
        'High Court, and the holding that the writ power cannot be ousted.',
        note='Every tribunal in the course, from the Administrative Tribunals Act of 1985 '
             'to the Tribunals Reforms Act, sits under this holding. It is the reason a '
             'tribunal order is challenged by a writ petition rather than by an appeal.')
    return ('The writ survives the tribunal', svg,
            'L. Chandra Kumar, 1997: the High Court writ power is part of the basic '
            'structure.')


def ch18_minerva():
    svg, _ = F.bench(
        'Five judges, 1980', 'What may Parliament not amend, and what may a court review?',
        [('Minerva Mills', 'the 42nd Amendment lets Parliament amend away judicial review '
                           'and the balance of the Constitution', 'amber'),
         ('Union of India', 'the amending power is wide, and the emergency provisions '
                            'protect the proclamation', 'crimson')],
        'Sections 4 and 55 of the 42nd Amendment are void: judicial review is a basic '
        'feature, and so is the balance between fundamental rights and directive '
        'principles. A proclamation of emergency may be challenged on the ground of mala '
        'fides or of wholly extraneous and irrelevant facts.',
        'One judge dissented on the extent to which the amending power may be limited.',
        'Judicial review is not a gift of Parliament',
        'A company against the Union, the question what the amending power may not touch, '
        'and the holding that judicial review is a basic feature.',
        note='The case does two things at once, which is why it appears in the chapter on '
             'the amendment and again in the chapter on the emergency. It restored review '
             'of the proclamation and it fixed the harmony of rights and directives as part '
             'of the structure.')
    return ('Two sections struck down', svg,
            'Minerva Mills, 1980: judicial review and the balance of the Constitution.')


def ch18_adm():
    svg, _ = F.bench(
        'Five judges, 1976', 'Does a detenu have a remedy while an emergency is in force?',
        [('ADM Jabalpur', 'the detention is lawful under the emergency law, and no court '
                          'may interfere', 'crimson'),
         ('Shivkant Shukla', 'Article 21 is not suspended, and habeas corpus is the '
                             'remedy for a detention without law', 'amber')],
        'The majority held that during a proclamation of emergency a detenu has no right '
        'to move a court for the enforcement of the right to personal liberty, because the '
        'enforcement of that right stood suspended.',
        'Justice Khanna dissented: the right to life and liberty is not the gift of the '
        'Constitution and survives even when the remedy is suspended.',
        'The case that the Amendment answered',
        'The State against a detenu, the question whether habeas corpus survives an '
        'emergency, and the majority holding with the single dissent.',
        note='The 44th Amendment made the answer impossible to repeat by barring any '
             'suspension of the enforcement of Articles 20 and 21. In 2017 the Supreme '
             'Court in Puttaswamy declared this judgment to have been wrongly decided, and '
             'the chapter treats both the case and its correction as part of the record.')
    return ('The dissent that became the law', svg,
            'ADM Jabalpur, 1976: the majority, the single dissent, and the amendment that '
            'followed.')


def ch18_bommai():
    svg, _ = F.bench(
        'Nine judges, 1994', 'May a proclamation under Article 356 be reviewed?',
        [('S. R. Bommai', 'the state government was dismissed on material that is '
                          'political, and the Court must look at it', 'amber'),
         ('Union of India', 'the satisfaction of the President is not justiciable, and '
                            'the Assembly may be dissolved at once', 'crimson')],
        'The proclamation is subject to judicial review. The satisfaction must rest on '
        'relevant material, the burden lies on the Union, and the Assembly may not be '
        'dissolved until Parliament has approved the proclamation. Secularism is a basic '
        'feature, and a government that acts against it may be dismissed.',
        '', 'The six propositions that now bind the Union',
        'A dismissed Chief Minister against the Union, the question whether a proclamation '
        'is reviewable, and the holding that it is, on relevant material.',
        note='The same judgment upheld the proclamations in Madhya Pradesh, Himachal '
             'Pradesh and Rajasthan and set aside those in Nagaland, Karnataka and '
             'Meghalaya, which is why it must be read as a rule and not as a verdict on one '
             'government.')
    return ('The proclamation on the scales', svg,
            'S. R. Bommai, 1994: review of Article 356, relevant material, and the '
            'Assembly that may not be dissolved early.')


FIGS.update({'ch12-kehar': ch12_kehar, 'ch12-wadhwa': ch12_wadhwa,
             'ch12-shamsher': ch12_shamsher, 'ch13-kihoto': ch13_kihoto,
             'ch14-punjab': ch14_punjab, 'ch16-coelho': ch16_coelho,
             'ch17-chandrakumar': ch17_chandrakumar, 'ch18-minerva': ch18_minerva,
             'ch18-adm': ch18_adm, 'ch18-bommai': ch18_bommai})


# ---------------------------------------------------- the audit response figures
def _ba(key, before, after, act):
    def build():
        svg, _ = F.switch(before, after, act,
                          {'ch01-ba1773': 'What 1773 changed, and what it left exactly as it was',
                           'ch01-ba1858': '1858 changed the sovereign and not one office in India',
                           'ch01-ba1919': '1919 gave the provinces a fork and the centre two chambers',
                           'ch01-ba1947': '1947 emptied the throne and left the machine standing'}[key],
                          {'ch01-ba1773': 'A panel of five facts before the Regulating Act and five after it, '
                                          'with the Act as the hinge between them: the Company is given a '
                                          'council, a court and an audit, and given no line between the court '
                                          'and the council, which is the collision the next Act answers.',
                           'ch01-ba1858': 'Before the Act of 1858 the Company and the Crown each held half of '
                                          'Indian government; after it the Crown held the whole of it, and every '
                                          'office inside India stayed where it was, which is the point the '
                                          'popular account misses.',
                           'ch01-ba1919': 'Before 1919 one nominated council debated and decided nothing; after it '
                                          'the provinces ran a split administration and the centre had two '
                                          'chambers, direct elections and three Indian members of a council of '
                                          'six, while responsibility was still withheld.',
                           'ch01-ba1947': 'Before 1947 the Crown could still refuse an Indian bill and the '
                                          'princely states stood outside any Indian legislature; after it two '
                                          'dominions were sovereign, paramountcy had lapsed, and the Assembly '
                                          'could repeal the very Act that made it.'}[key],
                          note={'ch01-ba1773': 'The two panels are the same empire on either side of one statute. '
                                               'Six things changed and five did not, and the five that did not are '
                                               'the reason 1781 and 1786 exist.',
                                'ch01-ba1858': 'Read the right panel twice. A new sovereign, a new department in '
                                               'London, a new title for the Governor-General, and not one Indian '
                                               'office created: the Act answered the question of who was sovereign '
                                               'and left the question of who was governed untouched.',
                                'ch01-ba1919': 'The left panel is the 1909 settlement; the right is the 1919 one. '
                                               'Every line on the right is an addition to the machinery and none of '
                                               'them is responsibility at the centre, which is why the Act had to '
                                               'promise a commission in ten years.',
                                'ch01-ba1947': 'The hinge is a short statute of nineteen sections. The point of the '
                                               'panel is that a legal revolution can be small: the Crown leaves, the '
                                               'machine stays, and the Assembly inherits the right to rewrite it.'}[key])
        return {'ch01-ba1773': '1773 before and after',
                'ch01-ba1858': '1858 before and after',
                'ch01-ba1919': '1919 before and after',
                'ch01-ba1947': '1947 before and after'}[key], svg, before[0] + ' against ' + after[0]
    return build


ch01_ba1773 = _ba('ch01-ba1773',
                  ('BEFORE · 1772: a company that governed without a statute', [
                      'The Diwani of Bengal, Bihar and Orissa, held since 1765: revenue and civil justice '
                      'in the hands of a trading corporation.',
                      'A Governor and a council named by the twenty four Directors in London, with no '
                      'fixed size and no fixed power.',
                      'No Act of Parliament governed the government of Bengal. Parliament had renewed a '
                      'charter and asked for a payment.',
                      'No Supreme Court at Calcutta. Suits ran through the Company’s own courts and '
                      'through the Nawab’s.',
                      'Servants traded on their own account, so the men who collected the revenue also '
                      'sold the goods it was collected in.']),
                  ('AFTER · 1773: a government written into a statute', [
                      'A Governor-General of Bengal with a council of four, and decisions by majority, '
                      'so one office now carried one signature.',
                      'A Supreme Court at Fort William by charter of 1774, with the King’s judges and the '
                      'law of England.',
                      'The Directors to lay their revenue and their civil and military affairs in India '
                      'before the Treasury.',
                      'Servants barred from private trade, so the collector could no longer be the '
                      'merchant as well.',
                      'Still no Indian in any office, and still no line drawn between the Court and the '
                      'Council: the collision that produced 1781.']),
                  ('THE REGULATING ACT · 1773', 'indigo'))


ch01_ba1858 = _ba('ch01-ba1858',
                  ('BEFORE · 1857: two masters in London, one army in India', [
                      'The Court of Directors, twenty four men chosen by the proprietors, held patronage '
                      'and commerce.',
                      'The Board of Control, six commissioners named by the Crown, held war, revenue and '
                      'diplomacy.',
                      'Double government since 1784: either body could disown a decision and neither '
                      'could be held to one.',
                      'The Governor-General governed in the Company’s name, with the Company’s army, and '
                      'reported to both.',
                      'No Indian sat in any council, and no department in India answered to Parliament '
                      'directly.']),
                  ('AFTER · 1858: one master, and an unchanged machine', [
                      'The Company abolished, and its territories vested in the Crown by statute.',
                      'A Secretary of State for India in the cabinet, with a Council of India of fifteen '
                      'members.',
                      'The Board of Control and the Court of Directors both abolished, and double '
                      'government with them.',
                      'The Governor-General became Viceroy, the personal representative of the Crown.',
                      'Not one office in India changed hands, and not one Indian entered a council, on the '
                      'day the sovereign changed.']),
                  ('THE GOVERNMENT OF INDIA ACT · 1858', 'crimson'))


ch01_ba1919 = _ba('ch01-ba1919',
                  ('BEFORE · 1918: a chamber that could talk', [
                      'One legislative council at the centre, with an official majority that decided '
                      'everything.',
                      'Members could ask a question and debate the budget, and could refuse nothing.',
                      'The provinces lived on a central budget, and no province could frame its own.',
                      'One Indian in the Viceroy’s executive council since 1909, the Law Member, and no '
                      'portfolio held by an elected man.',
                      'Separate electorates for Muslims, and for nobody else, since 1909.']),
                  ('AFTER · 1919: two chambers and a fork', [
                      'Dyarchy in the provinces: transferred subjects to ministers responsible to the '
                      'council, reserved subjects to the governor.',
                      'A bicameral centre, a Council of State and a Legislative Assembly, with direct '
                      'elections for the first time.',
                      'Provincial budgets separated from the central one, and provincial legislatures '
                      'empowered to enact them.',
                      'Three of the six members of the Viceroy’s executive council, other than the '
                      'Commander-in-Chief, to be Indian.',
                      'A public service commission, a statutory commission after ten years, and separate '
                      'electorates extended to Sikhs, Christians, Anglo-Indians and Europeans.']),
                  ('THE GOVERNMENT OF INDIA ACT · 1919', 'green'))


ch01_ba1947 = _ba('ch01-ba1947',
                  ('BEFORE · 1946: a Crown that could still refuse', [
                      'Sovereignty in the Crown, and a Secretary of State answerable to the House of '
                      'Commons for India.',
                      'A Governor-General appointed from London, with a veto and a power to certify a '
                      'budget the legislature had cut.',
                      'Eleven provinces under the Act of 1935, and a federation of princes and provinces '
                      'that never came into being.',
                      'The princely states under paramountcy, and outside the writ of any Indian '
                      'legislature.',
                      'An Assembly that could draft a constitution for a country whose boundaries were '
                      'still undecided.']),
                  ('AFTER · 1947: two dominions and an empty throne', [
                      'Two independent dominions from 15 August 1947, each with a legislature of its own.',
                      'The Secretary of State and the India Office abolished, and the Crown’s supervision '
                      'ended with them.',
                      'Paramountcy lapsed, so every princely state was free to accede, to refuse, or to '
                      'stand alone.',
                      'The Governor-General a constitutional head, acting on the advice of the cabinet.',
                      'The Assembly sovereign: it may make any law for the dominion, and may repeal any '
                      'British statute, the Act of 1947 included.']),
                  ('THE INDIAN INDEPENDENCE ACT · 1947', 'gold'))


def ch01_chain():
    svg, _ = F.chain([
        ('Regulating Act 1773',
         'A Governor-General, a council of four, and a Supreme Court at his elbow.',
         'No boundary between the Court and the Council.',
         'Cossijurah, 1779: the Court’s bailiffs arrested by the Council’s sepoys.'),
        ('Amending Act 1781',
         'The Court put out of revenue and out of official acts.',
         'The Governor-General could still be outvoted by his council.',
         'Cornwallis refused the post in 1786 without a power to override.'),
        ('Pitt’s India Act 1784',
         'Commerce to the Directors, politics to a Board of Control.',
         'Two masters in London, and no one to hold to a decision.',
         'Seventy four years of double government, ended by the Revolt of 1857.'),
        ('Charter Act 1833',
         'One government, one legislature, and no law-making in Bombay or Madras.',
         'Every law made by the council that also governed.',
         'The business outgrew it; 1853 separated law-making from governing.'),
        ('Government of India Act 1919',
         'Dyarchy in the provinces, three Indians in a council of six.',
         'Ministers held schools without the money that paid for them.',
         'Dyarchy collapsed, governors certified, and a commission was promised.'),
        ('Government of India Act 1935',
         'Provincial autonomy, three lists, and a Federal Court.',
         'The princes would not sign, so no federation formed.',
         'A Centre without a federal chamber, and a war that settled it.'),
    ], 'Every Act closed one hole and opened the next',
        'Six instruments in a chain, each with what it settled, the loophole it left, and the '
        'crisis that loophole produced, answered by the instrument below it.',
        note='This is the causal law of the chapter drawn as a machine. The defect is not a '
             'failure of drafting; it is the price of the bargain the Act had to make to be '
             'passed at all, so each Act is a solution to the last crisis that is already '
             'creating the next one.')
    return ('The defect each Act built in, and the crisis it caused', svg,
            'Six Acts, each with what it settled, the hole it left, and the trouble that hole '
            'produced, arrowed to the Act that answered it.')


def ch01_room1906():
    svg, _ = F.room(
        'The Viceregal Lodge, Simla, 1 October 1906. Thirty five Muslim notables, led by the Aga '
        'Khan, put their address to Lord Minto. The address had been drafted by Syed Hussain '
        'Bilgrami and sent ahead a month earlier.',
        [('The Aga Khan III, leading thirty five delegates',
          'Separate electorates, so that Muslim seats would be filled by Muslim voters only.',
          'The claim of the Congress to speak for all Indians.', 'amber'),
         ('The deputation’s address',
          'Weightage: seats in excess of the community’s share of the population, on the ground of '
          'political importance and service to the empire.',
          'A purely numerical franchise, which they said would leave them a permanent minority.',
          'indigo'),
         ('Lord Minto, Viceroy',
          'A community in the councils that would act as a counterweight to the Congress, and would '
          'ask for nothing he could not grant.',
          'Responsible government, which he had no intention of conceding.', 'crimson'),
         ('The Congress, which was not in the room',
          'Elected councils, and Indian control of the executive.',
          'Any division of the electorate by religion.', 'green')],
        ('WHAT CAME OUT: THE INDIAN COUNCILS ACT 1909', [
            'The councils enlarged, the central one from sixteen to sixty, and the official majority '
            'kept at the centre.',
            'Separate electorates written into law for Muslims, and extended later to Sikhs, Indian '
            'Christians, Anglo-Indians and Europeans.',
            'One Indian in the Viceroy’s executive council, Satyendra Prasad Sinha, appointed the Law '
            'Member.',
            'Supplementary questions and resolutions on the budget, and still no power to refuse a '
            'bill.'],
         'green'),
        'A room, four positions, and the statute that came out of it',
        'Four parties in the room at Simla in 1906, each with what it wanted and what it would not '
        'give, and below them the four things the Act of 1909 actually did.',
        note='A meeting is examinable when you can say who asked for what and who could afford to '
             'say yes. Minto could grant a separate electorate at no cost to his own power, because '
             'a separate electorate divides the demand it represents; he could not grant '
             'responsibility, because that is a cost. Every colonial reform after 1861 can be read '
             'this way.')
    return ('The Simla deputation: who asked for what, and what it cost the Viceroy', svg,
            'Four parties at Simla in 1906 with their positions, and the four features of the '
            '1909 Act that came out of the room.')


def ch01_mp1857():
    rows = [
        ('Neemuch', '3 June 1857', 'The Malwa contingent rose, the first station in central India to do so',
         'The example carried to Indore, Sagar and the Narmada valley', 'crimson'),
        ('Indore', 'July 1857', 'Saadat Khan led the rising in the city',
         'Holkar’s state stayed loyal, and the British resumed the station', 'amber'),
        ('Amjhera, Dhar', '1857', 'Bakhtawar Singh raised the jagir against the Company',
         'The jagir was confiscated and the estate broken up', 'amber'),
        ('Sagar', '1857', 'Sheikh Ramzan led the town',
         'The fort was retaken, and the leaders tried and hanged', 'gold'),
        ('Jabalpur', 'September 1857', 'Shankar Shah and Raghunath Shah, Gond claimants, raised the Mahakoshal country',
         'Both were executed by being blown from guns', 'crimson'),
        ('Ramgarh, Dindori', '1857 to 1858', 'Rani Avantibai Lodhi raised some four thousand men and won at Kheri near Mandla',
         'She withdrew to Devharigarh and died on 20 March 1858 rather than surrender', 'green'),
        ('Bhopal', '1857', 'Sikandar Begum, regent, put down her own mutinous contingent',
         'She escorted the British survivors to Hoshangabad, and the state was rewarded', 'indigo'),
        ('Shivpuri', '18 April 1859', 'Tantya Tope was taken after betrayal by a Scindia jagirdar',
         'He was hanged at Shivpuri, the last of the great leaders in the field', 'slate'),
    ]
    left, top = 46.0, 96.0
    c1, c2 = 150.0, 300.0
    body = [F.text(left, top - 10, 'THE PLACE', 11, F.MUTE, True),
            F.text(left + c1 + 14, top - 10, 'WHO, AND WHEN', 11, F.MUTE, True),
            F.text(left + c1 + c2 + 28, top - 10, 'WHAT FOLLOWED', 11, F.MUTE, True)]
    y = top
    for place, when, who, after, tone in rows:
        lw = F.wrap(who, 11.3, c2 - 24)
        la = F.wrap(after, 11.3, F.W - (left + c1 + c2 + 28) - 60)
        rh = 20 + max(len(lw), len(la)) * 15.4 + 12
        body.append(F.rect(left - 4, y, c1, rh, F.TINT[tone], F.C[tone], 6, sw=1.2))
        body.append(F.text(left + 8, y + 21, place, 12.0, F.C[tone], True))
        body.append(F.text(left + 8, y + 38, when, 11.2, F.MUTE))
        body.append(F.rect(left + c1 + 6, y, c2, rh, 'white', F.RULE, 6, sw=1.0))
        for j, ln in enumerate(lw):
            body.append(F.text(left + c1 + 16, y + 21 + j * 15.4, ln, 11.3, F.INK))
        for j, ln in enumerate(la):
            body.append(F.text(left + c1 + c2 + 30, y + 21 + j * 15.4, ln, 11.3, F.MUTE))
        body.append(F.line(left + c1 + 2, y + rh / 2, left + c1 + c2 + 18, y + rh / 2,
                           F.RULE, 1.2, arrow=True))
        y += rh + 8
    svg = F.frame(y + 40, '\n'.join(body),
                  '1857 in the region that became Madhya Pradesh',
                  'Eight places in central India in 1857 and 1858, each with who rose or who held, '
                  'and what followed for the place: the risings at Neemuch, Indore, Amjhera, Sagar '
                  'and Jabalpur, the regency of Rani Avantibai at Ramgarh, the loyalty of Bhopal, '
                  'and the execution of Tantya Tope at Shivpuri.',
                  note='Two things are examinable here. The revolt in this region was not one '
                       'movement but a set of local risings, each with its own grievance and its '
                       'own leader, and the Crown’s first task in the province it assembled in 1861 '
                       'was pacification. Bhopal is the counter example: a regent who read the '
                       'balance of power correctly kept her state, which is why the city that is '
                       'now the capital of Madhya Pradesh was never part of the province whose '
                       'name the state carries.')
    svg = _plate(svg)
    return ('1857 in the region, place by place', svg,
            'Eight places in central India with the person who rose or held, and what followed, '
            'from Neemuch in June 1857 to the hanging at Shivpuri in April 1859.')


FIGS.update({'ch01-ba1773': ch01_ba1773, 'ch01-ba1858': ch01_ba1858,
             'ch01-ba1919': ch01_ba1919, 'ch01-ba1947': ch01_ba1947,
             'ch01-chain': ch01_chain, 'ch01-room1906': ch01_room1906,
             'ch01-mp1857': ch01_mp1857})


# ------------------------------------------------------------ chapter 19 figures
def ch19_three():
    svg, _ = F.stack([
        ('Legislative, Articles 245 to 255',
         'Three lists and five emergency doors: the Union decides which law prevails, and the '
         'residuary power is its own', 'indigo'),
        ('Administrative, Articles 256 to 263',
         'Directions that can end in a takeover under Article 365, delegated functions, and the '
         'All-India Services recruited at the Centre', 'amber'),
        ('Financial, Articles 268 to 293',
         'Thirteen Union taxes against eighteen state taxes, a divisible pool, and grants that '
         'the Union may design and withhold', 'green'),
        ('Judicial, not divided at all',
         'One Supreme Court and one set of high courts, enforcing central and state law in the '
         'same proceeding', 'crimson'),
    ], 'Three ledgers, and the power that was never on the table',
        'Four layers: the legislative, administrative and financial relations are divided between '
        'the Union and the states, and the judicial power is not divided at all, which leaves one '
        'court system applying both laws.',
        note='The fourth layer is the one to remember in an answer. A federation that divides '
             'courts has two final authorities; this one has a single judiciary appointed, '
             'transferred and removable by the Union, which is a smaller problem than a conflict '
             'of courts and a real problem for a state that wants its own law interpreted its own '
             'way.')
    return ('Three ledgers and an undivided judiciary', svg,
            'The three divided powers stacked against the fourth, the judicial power, which the '
            'Constitution did not divide.')


def ch19_lists():
    svg, _ = F.bars('Where the subjects sit, and the counts that moved',
                    'entries in the Seventh Schedule today',
                    [('Union List', 100, 'indigo', 97),
                     ('State List', 59, 'green', 66),
                     ('Concurrent List', 52, 'amber', 47),
                     ('Union tax entries', 13, 'crimson'),
                     ('State tax entries', 18, 'gold'),
                     ('Concurrent tax entries', 0, 'crimson')],
                    caption='the struck figure beside each bar is the count in 1950',
                    aria='Six bars: 100 entries in the Union List against 97 in 1950, 59 in the '
                         'State List against 66, 52 in the Concurrent List against 47, and then '
                         'the tax entries, which are thirteen in the Union List, eighteen in the '
                         'State List and none at all in the Concurrent List.',
                    note='A federal division of subjects is not a federal division of money. The '
                         'Concurrent List has no tax entry, which is why GST needed an amendment '
                         'in 2016, and the Union taxes income while the states tax land, stamps '
                         'and liquor. The Union List gained three entries and lost one, and the '
                         'State List lost five to the Concurrent List in 1976 and six more to '
                         'omission, which is why it stands at 59 of its 66 printed positions.')
    return ('The three lists, and the counts that moved', svg,
            'The lists by the number of entries, each bar carrying its 1950 count struck through '
            'beside the count of today, and the tax entries separated out.')


def ch19_repugnancy():
    svg, _ = F.tree(('Two laws on a concurrent subject, Article 254', 'indigo'), [
        ('No conflict', ['both stand', 'the state law fills the space'], 'green'),
        ('Conflict', ['the central law prevails', 'the state law is void to that extent'], 'crimson'),
        ('Conflict, but the state law was reserved and assented',
         ['it prevails in that state', 'Parliament may still override it later'], 'gold'),
    ], 'Article 254: three ways two laws can meet',
        'A fork with three outcomes: where the two laws do not conflict both stand, where they '
        'conflict the central law prevails and the state law is void to that extent, and where the '
        'state law was reserved and received the President\u2019s assent it prevails in that state '
        'until Parliament legislates again.',
        note='The assent branch is the one that costs marks, because it is half a rule. It saves the '
             'state law in that state only, and only against the central law that already existed. '
             'A candidate who says the assent makes the law permanently valid has lost the second '
             'half.')
    return ('Repugnancy, and the assent that only half saves a state law', svg,
            'The three outcomes of Article 254, including the branch in which an assented state law '
            'prevails within its own state.')


def ch19_instruments():
    svg, _ = F.demand([
        ('Article 249', 'The Rajya Sabha resolves, by two thirds of members present and voting, '
         'that it is necessary in the national interest.',
         'Parliament may legislate on that state subject; the state legislature keeps its power '
         'and the central law prevails in a conflict.',
         'one year at a time', 'indigo'),
        ('Article 250', 'A proclamation of national emergency is in operation.',
         'Parliament may legislate on any state subject, and the state legislature is not '
         'suspended.',
         'lapses six months after', 'crimson'),
        ('Article 252', 'Two or more state legislatures pass resolutions asking Parliament to '
         'legislate for them.',
         'Parliament legislates for those states, and only Parliament may amend or repeal the '
         'law thereafter.',
         'the state surrenders it', 'amber'),
        ('Article 253', 'An international treaty or convention has to be implemented.',
         'Parliament may legislate on any state subject to give effect to the agreement.',
         'as long as the obligation', 'green'),
        ('Article 356', 'The government of a state cannot be carried on under the Constitution.',
         'Parliament may legislate for that state on any state subject, and the law survives the '
         'proclamation.',
         'survives the return', 'gold'),
    ], 'Five doors into the state field, and who holds each key',
        'Five rows, one for each article through which Parliament legislates on a state subject, '
        'with what opens the door, what the door lets through, and how long it stays open.',
        left_head='THE DOOR', right_head='WHAT IT OPENS',
        note='Four of the five are confused with each other in every examination. Article 249 '
             'keeps the state\u2019s power and Article 252 removes it; Article 250 ends six months '
             'after the emergency and Article 356 outlives the proclamation; and Article 253 is '
             'not a federal device at all, it is the consequence of India being one actor in '
             'international law.',
        footer='read down: the key changes, and so does the way the door closes')
    return ('Five doors, four confusions', svg,
            'The five articles through which Parliament legislates on a state subject, with the '
            'key, the effect and the duration of each.')


def _strike(body, x, y, old, new, size=11.4, tone='crimson', stack=False):
    """The value that was printed, struck through, and the value beside it.

    Drawn as a rule over the text rather than as a CSS decoration, because the
    drawings are read without the stylesheet and a strike has to survive that.
    """
    w = F.tw(old, size, True)
    body.append(F.text(x, y, old, size, F.C[tone], True))
    body.append(F.line(x - 1, y - 4, x + w + 1, y - 4, F.C[tone], 1.5))
    # the new value is a value and not a sentence: the clause that explains the
    # correction is set as a paragraph underneath, so the strike can never run
    # into the words that follow it
    if stack:
        # the correction is a sentence here, not a value: set under the strike and
        # wrapped to the canvas, so it cannot run off the right edge
        p, _n = F.para(x, y + F.fs(size) * 1.45, new, size, F.W - 40 - x, F.INK, bold=True)
        body.append(p)
        return y + F.fs(size) * 1.45 + _n * F.fs(size) * 1.35
    body.append(F.text(x + w + 14, y, new, size, F.INK, True))
    return x + w + 14 + F.tw(new, size, True)


def ch19_doors():
    """The four places a law of Parliament stops, as four doors."""
    cards = [
        ('A Union Territory with no House of its own',
         'the President, by regulation',
         'a regulation has the force of an Act of Parliament, and may amend one for that '
         'territory', 'slate'),
        ('Puducherry, while its Assembly is not sitting',
         'the President, by regulation',
         'the same force while the House is suspended or dissolved, and the House takes the '
         'power back when it is restored', 'amber'),
        ('A Scheduled Area inside a State',
         'the Governor, by direction',
         'an Act of Parliament may be shut out of the Area, or applied there with changes', 'green'),
        ('A Sixth Schedule district',
         'the Governor in Assam, the President in the three other States',
         'the same power to exclude the Act or to modify it', 'crimson'),
    ]
    cw = (F.W - 56 - 3 * 14) / 4
    top = 104.0
    meas = []
    for place, who, what, _t in cards:
        n1 = len(F.wrap(place, 12.2, cw - 78, True))
        n2 = len(F.wrap(who, 11.2, cw - 30))
        n3 = len(F.wrap(what, 11.2, cw - 30))
        meas.append((n1, n2, n3))
    ch = max(22 + n1 * 15 + 16 + n2 * 14 + 26 + n3 * 14 for n1, n2, n3 in meas) + 22
    foot = 76
    h = top + ch + foot + 40
    body = []
    for i, (place, who, what, tone) in enumerate(cards):
        n1, n2, n3 = meas[i]
        x = 28 + i * (cw + 14)
        body.append(F.rect(x, top, cw, ch, F.TINT[tone], F.C[tone], 9, sw=1.3))
        body.append('<circle cx="%.1f" cy="%.1f" r="11" fill="%s"/>'
                    % (x + 26, top + 26, F.C[tone]))
        body.append(F.text(x + 26, top + 30, str(i + 1), 11.5, 'white', True, 'middle'))
        pp, _ = F.para(x + 46, top + 22, place, 12.2, cw - 78, F.INK, bold=True)
        body.append(pp)
        y = top + 22 + n1 * 15 + 14
        body.append(F.text(x + 16, y, 'WHO ACTS', 10.6, F.C[tone], True))
        pw, _ = F.para(x + 16, y + 16, who, 11.2, cw - 30, F.INK)
        body.append(pw)
        y = y + 16 + n2 * 14 + 12
        body.append(F.text(x + 16, y, 'WHAT IT CAN DO', 10.6, F.C[tone], True))
        pd, _ = F.para(x + 16, y + 16, what, 11.2, cw - 30, F.MUTE)
        body.append(pd)
    # An Act of Parliament is what arrives at these four doors, and it arrives at
    # each of them, so the plate draws the arrival: a spine in the left margin with
    # an arrow into every card.
    body.append(F.line(12, top - 10, 12, top + ch + 8, F.MUTE, 1.5, arrow=True))
    for i in range(len(cards)):
        x = 28 + i * (cw + 14)
        body.append(F.line(12, top + 40, x - 2, top + 40, F.MUTE, 1.2, arrow=True))
    fy = top + ch + 26
    end = _strike(body, 28, fy, 'two Union Territories', 'one Territory')
    body.append(F.text(end + 14, fy, 'the merger took effect on 26 January 2020', 11.2, F.MUTE))
    pp, _ = F.para(28, fy + 24, 'Dadra and Nagar Haveli and Daman and Diu were two Territories '
                   'until that day and one since. Ladakh, a State until 31 October 2019, is the '
                   'newest door in the first box.', 11.2, F.W - 56, F.MUTE)
    body.append(pp)
    svg = F.frame(h, '\n'.join(body),
                  'Four doors, and a law of Parliament stops at each',
                  'Four numbered cards: a Union Territory with no House, where the President '
                  'makes regulations that can amend an Act of Parliament; Puducherry, where the '
                  'same power runs only while the Assembly is suspended or dissolved; a Scheduled '
                  'Area inside a State, where the Governor may shut an Act out or change it; and '
                  'a Sixth Schedule district, where the Governor in Assam and the President '
                  'elsewhere hold the same power. Under them, one struck figure: two Union '
                  'Territories became one on 26 January 2020.',
                  note='The distinction that earns the mark is who acts, not what the instrument '
                       'is called. A Territory regulation is a legislative power in the hands of '
                       'an executive officer; the Scheduled Area direction is the one place '
                       'where a Governor shields a population instead of serving the Union.',
                  plate=True)
    return ('Four doors, four keepers', svg,
            'The four places where a law of Parliament does not run on its own, who opens each '
            'door, and what the instrument there can do.')


def ch19_levers():
    """Four levers, and every one of them passes the Governor's desk."""
    rows = [
        ('Article 200 and 201 \u00b7 reserve it for the President',
         'the Governor reserves, and the President then assents, withholds, or directs a return',
         None, None),
        ('Article 304 \u00b7 sanction before introduction',
         'a Bill that restricts trade, commerce or intercourse needs the previous sanction of the '
         'President before it can even be introduced', None, None),
        ('Article 213 \u00b7 the ordinance, which is not a Bill',
         'the Governor may not promulgate without the President\u2019s instructions where the '
         'Constitution so requires', None, None),
        ('Article 360 \u00b7 financial emergency',
         'the Union may direct that money Bills and other financial Bills be reserved; the lever '
         'has never been pulled', None, None),
    ]
    W = F.W
    cx0, cw = 380.0, W - 380.0 - 28.0
    top = 100.0
    heights = []
    for head, body_txt, _s, _x in rows:
        nh = len(F.wrap(head, 12.2, cw - 32, True))
        nb = len(F.wrap(body_txt, 11.2, cw - 32))
        heights.append(20 + nh * 15 + 8 + nb * 14 + 14)
    heights[0] += 48                     # the struck line and its wrapped correction
    gap = 12.0
    total = sum(heights) + gap * (len(rows) - 1)
    h = top + max(total, 96) + 44
    b = []
    # the Bill, and the desk it has to cross
    by, bh = top + total / 2 - 36, 72.0
    b.append(F.rect(28, by, 190, bh, F.TINT['slate'], F.C['slate'], 9, sw=1.3))
    pp, _ = F.para(44, by + 26, 'A Bill passed by the State Assembly', 12.0, 158, F.INK, bold=True)
    b.append(pp)
    b.append(F.rect(240, top, 112, total, F.TINT['gold'], F.C['gold'], 9, sw=1.3))
    lx, ly = 268, top + total / 2 - 24
    b.append(F.text(lx, ly, 'THE', 10.6, F.C['gold'], True))
    b.append(F.text(lx, ly + 16, 'GOVERNOR', 10.6, F.C['gold'], True))
    b.append(F.text(lx, ly + 32, 'DESK', 10.6, F.C['gold'], True))
    b.append(F.line(222, by + bh / 2, 236, by + bh / 2, F.MUTE, 1.6, arrow=True))
    y = top
    for i, (head, body_txt, _s, _x) in enumerate(rows):
        tone = ['indigo', 'amber', 'green', 'crimson'][i]
        b.append(F.rect(cx0, y, cw, heights[i], F.TINT[tone], F.C[tone], 9, sw=1.3))
        b.append(F.text(cx0 + 16, y + 24, head, 12.2, F.INK, True))
        nb = len(F.wrap(body_txt, 11.2, cw - 32))
        pb, _ = F.para(cx0 + 16, y + 24 + 15 + 4, body_txt, 11.2, cw - 32, F.MUTE)
        b.append(pb)
        if i == 0:
            yy = y + 24 + 15 + 4 + nb * 14 + 12
            _strike(b, cx0 + 16, yy, 'the refusal is final in every case',
                    'final when he withholds, not when he returns', stack=True)
        b.append(F.line(356, y + heights[i] / 2, cx0 - 8, y + heights[i] / 2, F.MUTE, 1.4,
                        arrow=True))
        y += heights[i] + gap
    svg = F.frame(h, '\n'.join(b),
                  'Four levers, one desk, and where each one is pulled',
                  'One flow from left to right: a Bill passed by the State Assembly reaches the '
                  'Governor\u2019s desk, and four levers act on it there. Article 200 and 201, '
                  'reservation for the President, where withholding is final but a return is '
                  'not; Article 304, the previous sanction of the President before a trade '
                  'restricting Bill can be introduced; Article 213, the ordinance, where the '
                  'Governor may need the President\u2019s instructions; and Article 360, a '
                  'financial emergency, which has never been used. The struck phrase under the '
                  'first lever corrects the common reading that any refusal is final.',
                  note='Three of the four work on a Bill; the third works on an ordinance, '
                       'which the Governor issues instead of a Bill, and that is why the set is '
                       'taught together and confused together. The test that orders them is '
                       'timing: Article 304 acts before the Bill is introduced, which makes it '
                       'the earliest and the strongest of the four.',
                  plate=True)
    return ('Four levers, and the one desk they cross', svg,
            'The four ways the Union reaches a State Bill, drawn as one flow through the '
            'Governor\u2019s desk, with the corrected rule on Article 201 struck into the first.')


def ch19_command():
    svg, _ = F.flow([
        ('A duty under Article 256 or 257', 'indigo'),
        ('The Union gives a direction', 'amber'),
        ('Comply?', 'gold'),
        ('Refusal engages Article 365', 'crimson'),
        ('The ground for Article 356 exists', 'crimson'),
    ], 'From an administrative direction to a constitutional takeover',
        'Five stages: a state duty under Article 256 or 257, a Union direction, compliance or '
        'refusal, a refusal engaging Article 365, and the ground for a proclamation under Article '
        '356.',
        decision_at=2,
        note='This is the shortest route in the Constitution from administration to emergency. A '
             'direction that is ignored is not a dead letter; it is a written ground for '
             'replacing the government that ignored it.')
    return ('The direction, and the door behind it', svg,
            'How a direction under Article 256 or 257 becomes, through Article 365, a ground for '
            'Article 356.')


def ch19_money():
    svg, _ = F.actors(
        ('THE UNION', [('Thirteen tax entries', 'income, corporation, customs, excise', 'indigo'),
                       ('Surcharge, Article 271', 'kept wholly, outside the pool', 'crimson'),
                       ('Article 282 grants', 'discretionary and tied', 'amber')]),
        ('THE STATES', [('41 per cent of the pool', 'divided by formula', 'gold'),
                        ('Eighteen tax entries', 'land, stamps, liquor, vehicles', 'green'),
                        ('Article 293 borrowing', 'only with the Union\u2019s consent', 'indigo')]),
        [('the divisible pool and grants', 'gold'),
         ('surcharge and cess: no share', 'crimson'),
         ('borrowing needs consent', 'indigo', 'rtl')],
        'Which way the money moves, and which way it does not',
        'Two columns of revenue sources, the Union on the left and the states on the right, with '
        'two arrows: the divisible pool moving to the states, and a cess or surcharge staying '
        'with the Union.',
        note='The first arrow is the textbook and the second is the argument. A cess or a '
             'surcharge is a Union levy with no state share, so a Union that wants to spend '
             'without sharing does not need to amend the Constitution; it needs to call the levy '
             'a cess.')
    return ('The money, in two arrows', svg,
            'Union and state revenue sources, the divisible pool moving to the states, and the '
            'cess that does not move at all.')


def ch19_devolution():
    svg, _ = F.bars('The vertical share, and the three times it changed',
                    'per cent of the divisible pool',
                    [('13th Commission, 2010 to 2015', 32, 'slate'),
                     ('14th Commission, 2015 to 2020', 42, 'green'),
                     ('15th Commission, 2021 to 2026', 41, 'amber'),
                     ('16th Commission, 2026 to 2031', 41, 'indigo')],
                    caption='the 16th Commission kept the 15th Commission\u2019s figure',
                    aria='Four bars showing the states\u2019 share of the divisible pool rising from '
                         '32 per cent under the 13th Commission to 42 under the 14th, then falling '
                         'to 41 and staying at 41 under the 16th.',
                    note='The jump from 32 to 42 is the 14th Commission acting on the '
                         'recommendation of the 14th Finance Commission\u2019s terms of reference, '
                         'and the fall from 42 to 41 is the 15th Commission deducting the share '
                         'that the abolished Planning Commission used to channel. Since 2021 the '
                         'number has not moved, which is why the argument has moved to what the '
                         'pool contains.')
    return ('The vertical share, 32 to 41 per cent', svg,
            'The states\u2019 collective share of the divisible pool under the last four Finance '
            'Commissions.')


def ch19_criteria():
    svg, _ = F.delta(
        ('THE 15TH COMMISSION, 2021 to 2026', [
            ('Income distance, 45 per cent', 'gold'),
            ('Population of 2011, 15 per cent', 'gold'),
            ('Demographic performance, 12.5 per cent', 'gold'),
            ('Area, 15 per cent', 'gold'),
            ('Forest and ecology, 10 per cent', 'gold'),
            ('Tax and fiscal effort, 2.5 per cent', 'gold'),
        ]),
        ('THE 16TH COMMISSION, 2026 to 2031', [
            ('Income distance, 42.5 per cent', 'green'),
            ('Population of 2011, 17.5 per cent', 'green'),
            ('Demographic performance, 10 per cent', 'green'),
            ('Area, 10 per cent', 'green'),
            ('Forest and ecology, 10 per cent, open forest counted', 'green'),
            ('Contribution to GDP, 10 per cent, new; tax effort removed', 'green'),
        ]),
        ('the formula', 'the 16th', 'indigo'),
        'Six weights, and five of them differ',
        'Two panels of criteria weights, the 15th Finance Commission on the left and the 16th on '
        'the right, with the Commission itself between them: income distance falls, population '
        'rises, area falls, tax effort is removed and contribution to GDP is added.',
        note='Nothing in this figure is about the size of the pool. It is about how 41 per cent is '
             'divided, and the change is a transfer from the poorest large states towards the '
             'richest, because a criterion that rewards contribution to national output rewards '
             'the states that already produce most. That is the whole of the political argument '
             'about the 16th Commission in one picture.')
    return ('The formula changed, and the pool did not', svg,
            'The six criteria of the 15th Finance Commission against the six of the 16th, with tax '
            'effort removed and contribution to GDP added.')


def ch19_gst():
    svg, _ = F.flow([
        ('The Council recommends, by three quarters of the weighted votes', 'indigo'),
        ('Parliament and each state legislature legislate, Article 246A', 'amber'),
        ('The executive notifies rates, bound by the recommendation', 'gold'),
        ('The taxpayer pays one tax on a supply, and the place of supply decides who keeps it', 'green'),
    ], 'From a recommendation to a rate, and the judgment in between',
        'A flow of four stages from the GST Council\u2019s weighted recommendation to the '
        'legislatures legislating under Article 246A, the executive notifying rates, and the '
        'taxpayer paying, with the place of supply deciding which state keeps the revenue.',
        note='Mohit Minerals in 2022 is the reason the second box exists as a separate step. The '
             'Council recommends; the legislatures legislate; the government, making rules under a '
             'delegated power, is bound by the recommendation it received. Remove the second box '
             'and the Council becomes a legislature, which is what the Union argued and the Court '
             'refused.')
    return ('The GST chain: council, legislature, notification, taxpayer', svg,
            'The four stages from a Council recommendation to a rate paid on a supply, with the '
            'legislature in the middle.')


def ch19_bench_wb():
    svg, _ = F.bench(
        'Six judges, Chief Justice B. P. Sinha presiding, 1962',
        'May Parliament acquire coal bearing land that is vested in a state government?',
        [('The State of West Bengal', 'a federation of sovereign states cannot allow one unit to '
                                     'take another unit\u2019s property', 'amber'),
         ('The Union of India', 'entry 42 of the Concurrent List covers all property, and the '
                                'Constitution does not make the states sovereign', 'crimson')],
        'Parliament may acquire it. The states hold no sovereignty, Parliament may alter their '
        'boundaries under Article 3, and acquisition extends to property vested in a state.',
        'Subba Rao J.: the Constitution is federal, and a sovereign cannot acquire its own '
        'property.',
        'A case that told the states what the Constitution is',
        'The bench above, the question at the bar, West Bengal and the Union arguing into it, the '
        'majority holding below and the dissent under it, on the acquisition of coal bearing land '
        'in 1962.',
        note='Read the holding twice. The Court did not say that the states have no powers; it '
             'said that their powers are not sovereignty, which is the difference between a '
             'federation of states and a distribution of functions. Every later federal argument, '
             'from Bommai to the Finance Commission, begins from that sentence.')
    return ('West Bengal against the Union, 1962', svg,
            'The 1962 bench, the question whether Parliament may acquire state property, the '
            'majority holding that the states hold no sovereignty, and the dissent.')


def ch19_bench_mohit():
    svg, _ = F.bench(
        'Three judges, Justice Chandrachud authoring, 19 May 2022',
        'Do the recommendations of the GST Council bind Parliament and the state legislatures?',
        [('The Union of India', 'the notification rests on the Council\u2019s recommendation, so '
                                'the recommendation has the force of law', 'amber'),
         ('Mohit Minerals', 'the Council is a forum under Article 279A, and a forum does not '
                            'legislate', 'crimson')],
        'They do not bind. Article 246A gives legislative power to Parliament and to each state '
        'legislature independently, so the Council advises; the government is bound only when it '
        'makes rules under a delegated power. The bench was unanimous.',
        '',
        'The case that made cooperative federalism a method and not a merger',
        'The bench, the question whether a GST Council recommendation binds the legislatures, the '
        'Union and the taxpayer arguing into it, and the unanimous holding that the Council '
        'advises and the legislatures legislate.',
        note='The judgment is also the clearest statement of what cooperative federalism is not. '
             'It is not a transfer of legislative power to a joint body; it is a duty to consult '
             'before using a power that remains each legislature\u2019s own. The 56th Council\u2019s '
             'two slab reform of September 2025 was carried out exactly this way.')
    return ('Mohit Minerals, 2022: a council that advises', svg,
            'The 2022 bench, the question of whether GST Council recommendations bind the '
            'legislatures, and the unanimous holding that legislative power stays with them.')


def ch19_story():
    svg, _ = F.story([
        ('Rajamannar, 1969', 'Maximum autonomy: delete Articles 356 and 365', 'crimson'),
        ('Sarkaria, 1983', 'Structure sound, 247 functional repairs', 'amber'),
        ('Punchhi, 2007', 'Seven volumes, 310 recommendations', 'indigo'),
        ('16th Commission, 2023', 'The vertical share kept at 41 per cent', 'green'),
    ], 'Four commissions, and the same complaint for fifty years',
        'Four cards in order: the Rajamannar Committee of 1969 asking for maximum autonomy, the '
        'Sarkaria Commission of 1983 refusing structural change, the Punchhi Commission of 2007 '
        'adopting cooperative federalism, and the 16th Finance Commission of 2023 keeping the '
        'vertical share at 41 per cent.',
        note='The states ask for a new constitution and are given a new formula: the argument is '
             'now settled by a percentage, which is cheaper than an amendment.')
    return ('From maximum autonomy to a percentage', svg,
            'Four commissions from 1969 to 2023, and the shift from a demand to amend the '
            'Constitution to a demand about a formula.')


def ch19_timeline():
    svg, _ = F.timeline([
        (1950, 'Articles 245 to 293 come into force, and the first Finance Commission is '
               'appointed the same year', 'indigo'),
        (1967, 'The Congress loses nine states, and the autonomy argument becomes practical '
               'politics', 'amber'),
        (1990, 'The Inter-State Council is set up under Article 263, twenty one years after the '
               'ARC asked for it', 'green'),
        (2016, 'The 101st Amendment inserts Articles 246A and 279A, and the Council meets for the '
               'first time', 'crimson'),
        (2026, 'The 16th Commission\u2019s award begins on 1 April, with the share retained at 41 '
               'per cent', 'gold'),
    ], 'Five dates in the federal quarrel',
        'A vertical spine of five dates: 1950 and the articles, 1967 and the loss of nine states, '
        '1990 and the Inter-State Council, 2016 and GST, and 2026 and the sixteenth award.',
        note='Three of the five dates are about machinery and two are about politics, and the '
             'interval between them is the argument: the Inter-State Council was recommended in '
             '1969 and created in 1990, while the GST Council was recommended and created in the '
             'same year, because a tax needed every state to agree.')
    return ('Five dates, and two of them are thirty years late', svg,
            'The chapter in five dates, from the articles of 1950 to the award that begins in '
            '2026.')


def ch19_chain():
    svg, _ = F.cascade([
        ('1 · the base', 'Own taxes grow slowly',
         'Land revenue is fixed and stamps, liquor and vehicles follow consumption, so none of '
         'them grows with national income as income tax does.', 'green'),
        ('2 · the duty', 'Expenditure grows fast',
         'Schools, hospitals, roads and law and order are state subjects, and the demand for each '
         'rises with income and population.', 'amber'),
        ('3 · the leak', 'Cesses and surcharges',
         'A levy under Article 271 or a cess is outside the divisible pool, so the Union can raise '
         'revenue without raising the share.', 'crimson'),
        ('4 · the channel', 'Schemes under Article 282',
         'The Union funds a state subject through a scheme, requires a matching share, and sets '
         'the priority.', 'gold'),
        ('5 · the result', 'A gap that survives 41 per cent',
         'The states spend about sixty per cent of the public money, raise a little over a third, '
         'and a commission negotiates the difference every five years.', 'indigo'),
    ], 'Why the fiscal gap survives a 41 per cent share',
        'Five stages from a slow growing state tax base and a fast growing set of state duties '
        'through the cess and surcharge leak and centrally sponsored schemes to the gap that the '
        'share does not close.',
        note='The figure is the answer to the question of why states that receive 41 per cent '
             'still complain. The percentage is calculated on a pool that the Union defines, and '
             'the two exclusions in the definition, cesses and surcharges, grow faster than the '
             'taxes inside it. A state can win the formula and still lose the year.')
    return ('Five stages, and the gap at the end', svg,
            'The mechanism of the fiscal gap in five stages, from a slow state tax base to the '
            'split between what a state spends and what it raises.')


def ch19_mp():
    svg, _ = F.stat([
        ('7.85', 'per cent', 'Madhya Pradesh\u2019s share of the divisible pool under the 15th '
                             'Commission', 'green'),
        ('7.35', 'per cent', 'the share under the 16th, for the five years from 1 April 2026',
         'crimson'),
        ('0.50', 'points', 'the cut, the largest among the large states, and it repeats every '
                           'year of the award', 'amber'),
    ], 'Madhya Pradesh, in three numbers',
        'Three numbers: the share of 7.85 per cent under the 15th Commission, the 7.35 per cent '
        'of the 16th, and the half point cut that repeats in every year of the award.',
        note='Madhya Pradesh is a claimant state, receiving more than it contributes, and its '
             'share has still fallen by half a point because the formula now rewards output as '
             'well as need. That is a change in the idea of fairness, not a penalty for the '
             'state.',
        footer='read across: the share falls while the state remains a net recipient')
    return ('Madhya Pradesh: 7.85 to 7.35', svg,
            'The state\u2019s devolution share under the last two Commissions, the size of the cut, '
            'and the margin by which it receives more than it contributes.')


def ch19_ca():
    svg, _ = F.timeline([
        (2022, 'Mohit Minerals holds that the GST Council advises; the five year compensation '
               'guarantee ends in June', 'crimson'),
        (2023, 'The 16th Finance Commission is constituted on 31 December under Arvind Panagariya',
         'amber'),
        (2024, 'The eighteenth Lok Sabha is elected in June, and the 129th Amendment Bill on '
               'simultaneous elections is introduced in December', 'indigo'),
        (2025, 'The 56th GST Council adopts two slabs on 3 September, and the 16th Commission '
               'submits its report on 17 November', 'green'),
        (2026, 'The report is tabled on 1 February, the award begins on 1 April, and Madhya '
               'Pradesh is at 7.35 per cent', 'gold'),
    ], 'Two windows: 2022 to 2024, and 2024 to today',
        'Five dated beats: the 2022 judgment and the end of the compensation guarantee, the 2023 '
        'constitution of the 16th Commission, the 2024 general election and the simultaneous '
        'elections bill, the 2025 GST reform and the Commission\u2019s report, and the 2026 award '
        'with Madhya Pradesh at 7.35 per cent.',
        note='Every item in this figure is also a question. The judgment is a question about who '
             'decides tax; the compensation guarantee ending is a question about how a state is '
             'made whole after a reform; the new formula is a question about what fairness means; '
             'and the award is a question about what a state does when its share falls. A current '
             'affairs answer that lists the events without the questions is a list, not an answer.')
    return ('The last four years, in five beats', svg,
            'Five dated developments from 2022 to 2026 in the federal argument, each with the '
            'question it raises.')


FIGS.update({'ch19-three': ch19_three, 'ch19-lists': ch19_lists,
             'ch19-doors': ch19_doors, 'ch19-levers': ch19_levers,
             'ch19-repugnancy': ch19_repugnancy, 'ch19-instruments': ch19_instruments,
             'ch19-command': ch19_command, 'ch19-money': ch19_money,
             'ch19-devolution': ch19_devolution, 'ch19-criteria': ch19_criteria,
             'ch19-gst': ch19_gst, 'ch19-bench-wb': ch19_bench_wb,
             'ch19-bench-mohit': ch19_bench_mohit, 'ch19-story': ch19_story,
             'ch19-timeline': ch19_timeline, 'ch19-chain': ch19_chain,
             'ch19-mp': ch19_mp, 'ch19-ca': ch19_ca})

def ch01b_strategy():
    svg, _ = F.demand([
        ('The Moderates, 1885 to 1905', 'Resolutions, deputations, evidence to Parliament, '
         'and the drain argument that put Indian poverty into the colonial accounts.',
         'The Indian Councils Act 1892: budget discussion, and the principle of indirect '
         'election.', 'a hearing, not a vote', 'indigo'),
        ('The Extremists, 1905 to 1918', 'Swadeshi and boycott, national education, the '
         'vernacular press, and festivals turned into platforms.',
         'The Indian Councils Act 1909: larger councils, and separate electorates conceded '
         'to the Simla Deputation.', 'a concession, and a division', 'amber'),
        ('Gandhi, 1919 to 1942', 'Satyagraha, non cooperation, the salt march, and Quit '
         'India, each aimed at making the Raj unworkable rather than unconvincing.',
         'The failure of dyarchy, provincial autonomy in 1935, and a settlement in 1947 that '
         'the British had to negotiate.', 'the method that set the timetable', 'crimson'),
        ('Ambedkar, 1920 to 1950', 'The courts, the legislature, the Round Tables, and then '
         'the drafting table itself.',
         'The Poona Pact of 1932, reserved seats in joint electorates, Article 17, and Part '
         'III.', 'the method that wrote the text', 'green'),
        ('Bose and the INA, 1943 to 1945', 'An army raised abroad, and the trials that '
         'followed it in India.',
         'The ratings strike and the naval mutiny of 1946, and a British conclusion that the '
         'Indian armed forces could no longer be relied on.', 'pressure from outside', 'gold'),
        ('The princes, 1935 to 1947', 'Refusal to accede to the federation the 1935 Act '
         'had designed for them.',
         'A federation that never came into being, and then the Instrument of Accession of '
         '1947, signed under a deadline.', 'a refusal that emptied a statute', 'indigo'),
    ], 'Six strategies, and what each one produced',
        'Six rows: the Moderates, the Extremists, Gandhi, Ambedkar, Bose and the INA, and the '
        'princes, each with its method, what the British did in response, and a verdict on '
        'what the method produced.',
        left_head='WHO, AND WHEN', right_head='WHAT IT PRODUCED',
        note='The point of the table is the last column. No single method produced any '
             'settlement: 1892 answers petition, 1909 answers agitation with a division, 1935 '
             'answers both with autonomy, and 1947 answers the combination. An answer that '
             'names one leader as the cause of a statute has stopped thinking.')
    return ('Six strategies, and what each one moved', svg,
            'The methods of the Moderates, the Extremists, Gandhi, Ambedkar, Bose and the '
            'princes, set against what each one actually produced in statute.')


def ch01b_lineage():
    svg, _ = F.cascade([
        ('1861', 'Section 48', 'The Governor General may issue ordinances between sessions. '
         'They last six months unless the legislature renews them.', 'amber'),
        ('1935', 'Section 42', 'The same power, redrawn for a federation: the Governor '
         'General legislates for the centre when the legislature is not in session.', 'crimson'),
        ('1950', 'Articles 123 and 213', 'The President, and the Governor, may promulgate '
         'ordinances when either House is not in session. Six weeks from reassembly, not six '
         'months.', 'indigo'),
        ('1957 to 1987', 'The abuse', 'Bihar re promulgated ordinances for fourteen years '
         'without a session. In 1987 the Court held the practice unconstitutional.', 'gold'),
        ('2026', 'The rule now', 'An ordinance is a gap filler with a clock on it: the '
         'legislature must meet, and a re promulgated ordinance is a fraud on the '
         'Constitution.', 'green'),
    ], 'One power, five texts: the ordinance from 1861 to now',
        'Five stages: section 48 of the Indian Councils Act 1861, section 42 of the '
        'Government of India Act 1935, Articles 123 and 213 of the Constitution, the Bihar '
        're promulgation that the Court stopped in 1987, and the rule that applies today.',
        note='This is the chapter\u2019s thesis in one drawing: the 1950 text kept the '
             'machinery and shortened the clock. The six months of 1861 became six weeks in '
             '1950, and the change of duration is the whole of the reform.')
    return ('The ordinance, 1861 to today', svg,
            'The ordinance power from section 48 of 1861 through section 42 of 1935 to '
            'Articles 123 and 213, and the 1987 judgment that stopped re promulgation.')


FIGS.update({'ch01b-strategy': ch01b_strategy, 'ch01b-lineage': ch01b_lineage})

def ch01_room1784():
    svg, _ = F.room(
        'Westminster, November 1783 to August 1784. Two India bills, one king, and the question '
        'of who governs India.',
        [('Charles James Fox',
          'A board of seven commissioners named in the bill, and the end of the Company\u2019s '
          'patronage',
          'Any arrangement that left the Crown\u2019s influence over the Company intact', 'indigo'),
         ('George III',
          'The Company\u2019s patronage kept where the Crown could reach it',
          'A bill that put that patronage into hands he had not chosen', 'crimson'),
         ('William Pitt',
          'Control of India without a new constitutional settlement, and office on the wreck of '
          'the coalition',
          'A measure that would make the Commons, rather than the ministry, master of India',
          'amber')],
        ('Control, without a new charter of rights', [
            'Fox\u2019s India Bill passed the Commons in November 1783 and was defeated in the '
            'Lords on 17 December by 95 votes to 76, after the King let it be known that anyone voting for it was '
            'no friend of his.',
            'Pitt\u2019s India Act received royal assent on 13 August 1784: a Board of Control '
            'of six commissioners, and a secret committee of three that could send orders the '
            'Company\u2019s directors never saw.'], 'green'),
        'The fight over the India bills, 1783 to 1784',
        'Fox, George III and Pitt over the two India bills, what each wanted and would not give, '
        'and the Board of Control of six that came out of it.',
        note='The loser\u2019s design was the more coherent one. Fox wanted to abolish the '
             'Company\u2019s government; Pitt kept the Company and put a minister on top, which '
             'is why the double government survived until 1858.')
    return ('Two bills, one king, and the Board of Control', svg,
            'The parliamentary fight of 1783 and 1784, and the double government it produced.')


def ch01_room1931():
    svg, _ = F.room(
        'Viceroy\u2019s House, Delhi, 17 February to 5 March 1931. Eight meetings, and the '
        'question whether a movement can be traded for a conference.',
        [('Gandhi',
          'Salt freed from the tax, prisoners released, confiscated property returned, and the '
          'movement\u2019s demands on the table',
          'Any undertaking to abandon independence, or to accept the Round Table as a substitute '
          'for it', 'amber'),
         ('Lord Irwin, the Viceroy',
          'Civil disobedience ended, and Congress at the second Round Table in London',
          'A concession on dominion status, which he had no authority to make', 'indigo')],
        ('The pact, and the conference that followed', [
            'Civil disobedience was suspended, prisoners not convicted of violence were released, '
            'the salt tax was not repealed but salt could be made for personal use in defined '
            'areas, and Congress went to London.',
            'The second Round Table produced nothing, because the British would not concede '
            'responsible government at the centre and Congress would not accept a federation '
            'with the princes on the terms offered.'], 'gold'),
        'The Gandhi Irwin pact, 1931',
        'Gandhi and Lord Irwin in Delhi in 1931: what each wanted, what neither would give, and '
        'the pact that traded a movement for a conference that failed.',
        note='The clearest example in the chapter of a settlement that buys time. Each side got '
             'the thing it needed that year, and neither got the thing it wanted.')
    return ('Eight meetings, one pact, and a conference that failed', svg,
            'The Gandhi Irwin pact of 1931, its terms, and the Round Table it led to.')


def ch01_room1932():
    svg, _ = F.room(
        'Yerawada Jail, Poona, 24 September 1932. A fast, an award, and 148 seats where there '
        'had been 71.',
        [('Gandhi',
          'Separate electorates withdrawn, and the Depressed Classes inside the Hindu electorate',
          'Any settlement that left the Depressed Classes a permanently separate political body',
          'amber'),
         ('Ambedkar',
          'Representation that could not be outvoted by the caste Hindu majority',
          'The withdrawal of separate electorates without a substitute that carried real weight',
          'indigo'),
         ('The British government',
          'Its Communal Award implemented, announced on 16 August 1932',
          'Any revision that looked like a surrender to a fast', 'crimson')],
        ('Joint electorates, and reserved seats', [
            'Seventy one separate seats became 148 seats reserved in joint electorates, with a '
            'primary election of the Depressed Classes in each constituency.',
            'The pact also reserved 18 per cent of the central legislature, was written into the '
            '1935 Act, and from there became Articles 330 and 332.'], 'green'),
        'The Poona Pact, 1932: 71 seats become 148',
        'Gandhi, Ambedkar and the government at Poona in 1932: separate electorates against '
        'reserved seats, and the settlement of 71 into 148.',
        note='Carry two things into the hall: the number, 71 into 148, and the fact that the '
             'settlement was made by two Indians who disagreed, under pressure from a fast, and '
             'then legislated by a government that had been bypassed.')
    return ('71 into 148: the room at Poona', svg,
            'The Poona Pact of 1932: who was in the room, what each would not give, and the '
            'seats that replaced separate electorates.')


def ch01_room1942():
    svg, _ = F.room(
        'New Delhi, March and April 1942. A mission with a plan for after the war, sent while '
        'the Japanese were at the gate.',
        [('Sir Stafford Cripps',
          'A constituent assembly elected by the provincial legislatures, dominion status after '
          'the war, and provinces free to stay out',
          'Any transfer of power during the war', 'indigo'),
         ('The Congress',
          'Immediate transfer, one indivisible India, and a national government at the centre now',
          'A right of non accession for provinces, which it read as Pakistan by another route',
          'amber'),
         ('The Muslim League',
          'Pakistan conceded in principle, and parity with the Congress in any settlement',
          'A single assembly in which the majority would write the constitution', 'crimson')],
        ('Three refusals', [
            'Cripps brought a plan that conceded a constituent assembly and postponed the '
            'transfer until the war ended. Congress refused it; the League refused it because the '
            'grouping of provinces was not Pakistan.',
            'Gandhi called it a post dated cheque on a failing bank, and the phrase outlived the '
            'mission.'], 'gold'),
        'The Cripps mission, 1942',
        'Cripps, Congress and the Muslim League in 1942: dominion status after the war, a '
        'constituent assembly, and the refusal that produced three refusals.',
        note='The mission matters because it fixed the vocabulary of 1946 and 1947: a '
             'constituent assembly, provincial grouping, and a province\u2019s right to stay '
             'out. All three became clauses of the transfer of power.')
    return ('The post dated cheque: Cripps, 1942', svg,
            'The Cripps mission of 1942, its three parties, and why all three refused.')


def ch01_room1946():
    svg, _ = F.room(
        'New Delhi, 24 March to 29 June 1946. Three cabinet ministers, a union with a weak '
        'centre, and an assembly of 389.',
        [('Pethick Lawrence, Cripps and Alexander',
          'A union whose centre held only foreign affairs, defence and communications, with '
          'provinces grouped in three sections',
          'Partition, which they had concluded would ruin Bengal and the Punjab', 'indigo'),
         ('The Congress',
          'A strong centre, and one constitution written by an elected assembly',
          'Compulsory grouping of provinces, which it read as Pakistan in instalments', 'amber'),
         ('The Muslim League',
          'Pakistan, or at least parity and a guaranteed grouping of the Muslim majority provinces',
          'An assembly in which the Congress majority could write the constitution alone',
          'crimson')],
        ('An assembly of 389, and a plan that failed', [
            'The mission proposed 296 seats for British India and 93 for the princely states, '
            'grouped in three sections, with the assembly elected by the provincial legislatures.',
            'The League accepted on 6 June and withdrew on 29 July; Congress accepted with '
            'reservations on grouping; Direct Action Day followed on 16 August 1946, and the plan '
            'died in the violence.'], 'gold'),
        'The Cabinet Mission, 1946',
        'The three cabinet ministers, Congress and the Muslim League in 1946, the assembly of '
        '389 with 296 and 93, and the plan that failed on grouping.',
        note='Remember the numbers, 389, 296 and 93, and the three sections. Remember the '
             'judgment too: the mission wrote that a united India was worth more than a '
             'partitioned one, which is why the plan broke on the one point the League would not '
             'trade.')
    return ('389 seats, three sections, and a plan that failed', svg,
            'The Cabinet Mission of 1946: the union with a weak centre, the assembly of 389, '
            'and the refusals that ended it.')


FIGS.update({'ch01-room1784': ch01_room1784,
             'ch01-room1931': ch01_room1931, 'ch01-room1932': ch01_room1932,
             'ch01-room1942': ch01_room1942, 'ch01-room1946': ch01_room1946})


def ch02_room1947():
    svg, _ = F.room(
        'Viceroy\u2019s House, New Delhi, 3 June 1947. A plan to leave, and the three questions '
        'it had to settle: who leaves, when, and whether Punjab and Bengal are divided.',
        [('The Congress',
          'A transfer of power now, to a centre strong enough to hold what remained, and a '
          'boundary that did not leave the Sikhs and the Bengali Hindus with nothing',
          'Acceptance of the Cabinet Mission\u2019s grouping, which the League read as a '
          'compulsory road to Pakistan, or another year of waiting', 'amber'),
         ('The Muslim League',
          'Pakistan, and if not the whole of the six provinces then the part that could be '
          'had, with Bengal and Punjab given the chance to stay whole',
          'A constitution framed by an Assembly it had refused to join, or a union with a '
          'centre that had real powers', 'indigo'),
         ('The Sikhs, through Baldev Singh',
          'A Punjab undivided, and failing that a boundary and a weight in the new province '
          'that protected them',
          'Consent to a division of Punjab that left them a permanent minority on both sides '
          'of the line', 'crimson'),
         ('The British government',
          'A transfer by a date of its own choosing, with the consent of both parties if that '
          'could be had, and without it if it could not',
          'A further attempt to impose a settlement, after the Cabinet Mission and the '
          'interim government had shown that it could no longer arbitrate', 'slate')],
        ('What the plan decided, and what it handed to others', [
            'Power would pass on 15 August 1947 to two dominions, and the Assembly that met in '
            'December 1946 would be the constitution making body for India alone.',
            'The Assemblies of Bengal and Punjab would vote in two parts, the Hindu majority '
            'districts and the Muslim majority districts, on whether the province should be '
            'divided; Sindh would decide in its own Assembly, and the North West Frontier '
            'Province and Sylhet by referendum.',
            'Paramountcy would lapse, the states would be free to accede or to stand aside, '
            'and the boundary would be drawn by a commission that reported on 17 August, '
            'after independence had already been celebrated.'], 'gold'),
        'The 3 June plan: four parties, one date, and a line drawn afterwards',
        'The Mountbatten plan of 3 June 1947 as a room: the Congress, the Muslim League, the '
        'Sikhs and the British government, what each wanted, what none would give, and the '
        'partition and boundary that followed.',
        note='The exam asks this room in three forms: why the Congress accepted a partition '
             'it had opposed, why the League accepted less than Pakistan, and who drew the '
             'boundary. The first two answers are in the third column; the third answer is '
             'that nobody in the room drew it.')
    return ('Four parties, one date, and a line drawn afterwards', svg,
            'The 3 June 1947 plan as a negotiation: the four parties, their demands, their '
            'refusals, and the partition and boundary commission that followed.')


FIGS['ch02-room1947'] = ch02_room1947


def ch19_room2016():
    svg, _ = F.room(
        'North Block, New Delhi, 2016. The GST Council meets for the first time: one tax, one '
        'market, and the question of who carries the loss.',
        [('The Union government',
          'One tax on one base, one national market, and a standard rate that would not cost '
          'the Union revenue',
          'A veto for any single state over the rate, or compensation that ran without a '
          'ceiling and without a source of its own', 'amber'),
         ('The manufacturing states',
          'Compensation for what they would lose when the tax moved to the point of '
          'consumption, and a share of the cess that funded it',
          'The destination principle on its own, because the tax would leave their budgets '
          'and arrive in the states that consumed the goods', 'indigo'),
         ('The consuming states',
          'The tax collected where the goods are consumed, a standard rate that did not '
          'raise the price of essentials, and a floor under their revenue',
          'An origin based tax, which would have made their consumers pay for another '
          'state\u2019s industry', 'green'),
         ('The states as a body',
          'A vote that could not be outvoted by the Union, and a dispute mechanism that '
          'decided rather than advised',
          'A Council whose decisions were binding, since a binding council would have taken '
          'the power to tax away from their own legislatures', 'slate')],
        ('The bargain written into Article 279A', [
            'Every decision needs three quarters of the weighted votes present and voting, '
            'the Union holding one third and all the states together two thirds: neither side '
            'can decide alone, and the states cannot be outvoted by the Centre.',
            'The loss was bought for five years with a cess on demerit goods, so that the '
            'compensation had a source that did not compete with the divisible pool.',
            'The recommendation was made persuasive and not binding. The Supreme Court held '
            'in Mohit Minerals in 2022 that the Council advises and the legislatures decide, '
            'which is why the compromise survives: each side kept the power it would not '
            'give.'], 'gold'),
        'One tax, one market, and who carries the loss',
        'The GST Council in 2016 as a room: the Union, the manufacturing states, the '
        'consuming states and the states as a body, and the weighted vote, cess and '
        'persuasive recommendation that came out of it.',
        note='This is the chapter\u2019s only written example of cooperative federalism, and '
             'the room shows why it works: the majority that made the reform also protects '
             'the minority that signed it.')
    return ('The Council as a room: three quarters, a cess, and a recommendation', svg,
            'The 2016 GST bargain as a negotiation: four sets of demands, the weighted vote, '
            'the compensation cess, and the recommendation that is not binding.')


FIGS['ch19-room2016'] = ch19_room2016


def ch01_allahabad():
    """One event, drawn as a storyboard: the battle, the two treaties, the
    arithmetic, and the statute that answered for it."""
    svg, _ = F.storyboard(
        [('sword', 'WHY IT HAPPENED \u00b7 22 OCTOBER 1764',
          'Buxar settled who could fight. It did not settle who could tax.',
          ['Mir Qasim of Bengal, Shuja ud Daula of Awadh and the emperor Shah Alam II fought the '
           'Company at Buxar and lost. The Company was left holding an army it could not pay '
           'for out of trade.',
           'It had collected the revenue of Bengal by force since Plassey in 1757, and by no '
           'legal title at all. What it needed in 1765 was a document.'],
          'amber'),
         ('scroll', 'WHAT HAPPENED \u00b7 12 AND 16 AUGUST 1765',
          'Two agreements at Allahabad, four days apart',
          ['The emperor issued a farman on 12 August granting the Company the diwani of Bengal, '
           'Bihar and Orissa, in return for 26 lakh rupees a year, and was given Kara and '
           'Allahabad and the Company\u2019s protection.',
           'Shuja ud Daula was restored to Awadh on 16 August without those two districts, '
           'paid 50 lakh rupees as war indemnity, confirmed Balwant Singh at Banaras, and gave '
           'the Company duty free trade across Awadh.'],
          'indigo'),
         ('coin', 'THE TERMS',
          'The Company took the revenue and left the responsibility',
          ['Diwani was the revenue and the civil courts; nizamat was the police, the criminal '
           'courts and the army. The Company took the first and left the second with the '
           'Nawab of Bengal, who was paid 53 lakh rupees a year to exercise it.',
           'Awadh was not annexed. It became a buffer that paid for the Company brigade '
           'stationed on its soil, which is the arrangement the chapter calls a subsidiary '
           'alliance.'],
          'gold'),
         ('ledger', 'WHAT FOLLOWED \u00b7 1765 TO 1773',
          'Dual government, a famine, and the first statute',
          ['The Company held an army, a treasury and three provinces, and answered to nobody '
           'in India and nobody in London for either: the dual government ran from 1765 to '
           '1772, with Muhammad Reza Khan collecting and the Company keeping the accounts.',
           'Revenue was collected by force through the famine of 1770, which emptied the '
           'districts that owed it. Hastings ended the system in 1772, and the Regulating Act of 1773 made '
           'Parliament supervise the Company. Every statute in this chapter begins there.'],
          'green')],
        'The Treaty of Allahabad, 1765: why, what, on what terms, and what followed',
        'A four beat storyboard of 1765: the battle of Buxar and the Company\u2019s need for a '
        'legal title to revenue; the farman of 12 August 1765 granting the diwani for 26 lakh '
        'rupees a year; the treaty of 16 August 1765 with Awadh and its 50 lakh indemnity; and '
        'the dual government, the famine of 1770 and the Regulating Act that followed.',
        note='The distinction to carry away is between power and responsibility. After 1765 the '
             'Company could tax three provinces, appoint the men who collected, and spend what '
             'came in, while the officer answerable for order was paid a salary out of the '
             'money it had collected. The statutes from 1773 to 1858 are attempts to make '
             'somebody accountable for that gap.',
        cast=[('Robert Clive', 'Governor of Bengal, the Company',
               'A legal title to the revenue, and no bill for an army sent home',
               'amber'),
              ('Shah Alam II', 'Mughal emperor, the source of legality',
               'Bengal restored to him, and an army to protect him from Awadh and the Marathas',
               'indigo'),
              ('Shuja ud Daula', 'Nawab of Awadh, the defeated ally',
               'Awadh kept after Buxar, and the emperor kept out of it', 'gold'),
              ('Najm ud Daula', 'Nawab of Bengal, a boy on the masnad',
               'The throne, and the revenue that paid for it', 'green'),
              ('Muhammad Reza Khan', 'deputy diwan, the man who collected',
               'The collection in his own hands, and the Company behind him', 'slate'),
              ('Balwant Singh', 'zamindar of Banaras, a Company client',
               'His estate confirmed against the Nawab who had taxed it', 'crimson')],
        chips=[('12 Aug 1765', 'farman of the diwani'),
               ('26 lakh', 'a year to the emperor'),
               ('50 lakh', 'indemnity from Awadh'),
               ('53 lakh', 'a year for nizamat'),
               ('1772', 'dual government ends')])
    return ('The Treaty of Allahabad: why, what, on what terms, and after', svg,
            'The four beats of 1765 with their glyphs, terms and numbers: Buxar, the two '
            'Allahabad agreements, the diwani and nizamat split, and the famine and statute '
            'that answered for it.')


FIGS['ch01-allahabad'] = ch01_allahabad


def ch01_1857_dossier():
    """The revolt as a dossier: who led it and what each of them held, why it
    spread, why it lost, and what the Crown did with the answer."""
    svg, _ = F.storyboard(
        [('cannon', 'WHY THE BENGAL ARMY ROSE',
          'A sepoy army whose pay, pension and patrons had all been taken away',
          ['The Bengal army was recruited largely from Awadh and the eastern districts, '
           'from Brahmin and Rajput families whose standing came from service.',
           'The annexation of Awadh in 1856 removed the court and the estates that many of '
           'them served. Then came the General Service Enlistment Act, the order to serve '
           'overseas, and the greased cartridge of January 1857.'],
          'amber'),
         ('telegraph', 'WHY IT DID NOT WIN',
          'No command, no programme, and an enemy with the telegraph',
          ['There was no single leader and no agreed aim beyond restoring the order that had '
           'been taken away, so the risings of 1857 were many wars fought at once.',
           'The telegraph and the railway let the British concentrate troops; the Punjab, '
           'Sindh, Bombay and Madras armies stayed largely loyal, and Sikh, Gurkha and Pathan '
           'regiments were used against the rebels.'],
          'indigo'),
         ('prison', 'HOW IT ENDED',
          'Cities retaken, leaders killed or exiled, and a war that went on into 1859',
          ['Delhi was retaken on 20 September 1857. Bahadur Shah Zafar was tried in 1858 and '
           'sent to Rangoon, where he died in 1862.',
           'Rani Lakshmibai died at Gwalior on 17 June 1858, Tantia Tope was hanged on 18 '
           'April 1859, and the last bands were hunted down through 1859.'],
          'crimson'),
         ('parliament', 'WHAT THE CROWN DID WITH IT',
          'Sovereignty moved to the Crown, and the government of India was not touched',
          ['The Act for the Better Government of India, 2 August 1858, abolished the Company, '
           'transferred its territories to the Crown and created the Secretary of State for '
           'India in Council. Canning became the first Viceroy.',
           'The Queen\u2019s Proclamation of 1 November 1858 promised no further annexation, '
           'respect for treaties and religious neutrality. The army was reorganised with the '
           'artillery kept in European hands, and recruitment shifted to the theory of martial '
           'races.'],
          'green')],
        'The revolt of 1857: who rose, why it spread, why it lost, and what followed',
        'A dossier of the revolt of 1857: the Bengal army and the annexations behind it, the '
        'lack of command and the telegraph against it, the retaking of Delhi and the deaths of '
        'its leaders, and the Act of 1858 with the Queen\u2019s Proclamation.',
        cast=[('Bahadur Shah Zafar', 'Mughal emperor in Delhi',
               'The throne of his ancestors, and the authority the sepoys gave him on 11 May',
               'amber'),
              ('Nana Saheb', 'adopted heir of the last Peshwa, Kanpur',
               'The pension and the title that adoption was held not to earn him', 'indigo'),
              ('Rani Lakshmibai', 'Rani of Jhansi',
               'Jhansi, annexed in 1854 under the doctrine of lapse', 'crimson'),
              ('Kunwar Singh', 'zamindar of Jagdishpur, Bihar',
               'The estate and the standing the revenue settlements had taken from him',
               'gold'),
              ('Tantia Tope', 'commander under Nana Saheb',
               'A war that could still be won in the field', 'slate'),
              ('Lord Canning', 'Governor General, and the first Viceroy',
               'Calcutta held, the revolt confined, and no reprisal he could not answer for',
               'green')],
        note='1857 is the hinge of the chapter because it changes the question. Until 1858 '
             'Parliament asked how a company should be supervised; after 1858 it asked how a '
             'Crown should govern. The answer it gave, that the machinery could stay exactly as '
             'it was, is why the administrative half of the Constitution of 1950 is a Victorian '
             'machine.',
        chips=[('10 May 1857', 'Meerut rises'), ('20 Sep 1857', 'Delhi retaken'),
               ('17 Jun 1858', 'Gwalior and Jhansi'), ('2 Aug 1858', 'Company abolished'),
               ('1 Nov 1858', 'the Queen\u2019s Proclamation')])
    return ('1857: who rose, why it lost, and what the Crown did', svg,
            'The revolt of 1857 as a dossier with its six leaders and their offices, the reasons '
            'it spread and failed, its suppression, and the Act of 1858 and the Queen\u2019s '
            'Proclamation that followed.')


FIGS['ch01-1857-dossier'] = ch01_1857_dossier


def ch01_jallianwala():
    """Jallianwala Bagh as a dossier: the statute behind it, the firing, the
    inquiry, and what the memory did to the reforms."""
    svg, _ = F.storyboard(
        [('document', 'WHY IT HAPPENED',
          'A statute that allowed detention without trial, and a city under order',
          ['The Rowlatt Act passed the Imperial Legislative Council on 18 March 1919 over the '
           'opposition of every Indian member: it allowed arrest and detention without trial.',
           'Gandhi called a satyagraha and the country a hartal on 6 April. In Amritsar the '
           'leaders Saifuddin Kitchlew and Satyapal were arrested on 10 April, the crowd that '
           'protested was fired on, and General Dyer banned meetings and posted a proclamation '
           'on 13 April.'],
          'amber'),
         ('crowd', 'WHAT HAPPENED, 13 APRIL 1919',
          'A walled garden with one narrow way out, and fifty rifles at the mouth of it',
          ['It was Baisakhi, and a crowd that the proclamation had not reached gathered in '
           'Jallianwala Bagh, perhaps twenty thousand people, with one main entrance and no way '
           'out at the back.',
           'Dyer arrived with about fifty soldiers, blocked the entrance, and fired for some '
           'ten minutes, about 1,650 rounds, until the ammunition was nearly gone, and left '
           'without counting the dead.'],
          'crimson'),
         ('scale', 'WHAT THE INQUIRY FOUND',
          'A government figure that was too low, and a general who was not prosecuted',
          ['The official figure was 379 dead and over 1,200 wounded. The Hunter Committee put '
           'the dead higher, and the Congress\u2019s own inquiry higher still.',
           'The Committee found that Dyer had exceeded his authority; he was removed from his '
           'command but never tried. The Commons censured him in July 1920 and the Lords voted '
           'in his favour.'],
          'gold'),
         ('flag', 'WHAT FOLLOWED',
          'Not a scandal that passed, but a movement that began',
          ['Tagore renounced his knighthood on 30 May 1919. Gandhi returned his medals and '
           'launched non cooperation in 1920, with the Punjab wrongs as its first count.',
           'The Government of India Act 1919 came into force in 1921 and was discredited before '
           'it began: a statute offering responsible government, applied by a government that '
           'had just shot a crowd in a garden.'],
          'green')],
        'Jallianwala Bagh, 13 April 1919: the statute, the firing, the inquiry, the movement',
        'A dossier of Jallianwala Bagh: the Rowlatt Act and the arrests that led to it, the '
        'firing by Dyer in a walled garden with one exit, the Hunter Committee and the failure '
        'to prosecute, and the non cooperation movement that followed.',
        cast=[('General Reginald Dyer', 'Brigadier, commanding the Jalandhar brigade',
               'The province quiet, and an example that would be remembered', 'crimson'),
              ('Sir Michael O\u2019Dwyer', 'Lieutenant Governor of the Punjab',
               'A province governed firmly, and the men who stirred it punished', 'amber'),
              ('Mohandas Gandhi', 'leader of the Rowlatt satyagraha',
               'A statute withdrawn, or at least not obeyed', 'indigo'),
              ('Saifuddin Kitchlew and Satyapal', 'barrister and doctor, leaders in Amritsar',
               'Their release, and a city left free to meet', 'green'),
              ('Lord Hunter', 'chairman of the Disorders Inquiry Committee',
               'A record of what happened, whatever it cost the government', 'slate')],
        note='The figure has to do one thing that a paragraph cannot: put the statute, the order, '
             'the garden and the inquiry in one frame, so that the reforms of 1919 and the firing '
             'of 1919 are read as the same event. A government that legislates detention without '
             'trial and then shoots a crowd that has not heard of its order has answered the '
             'question the Montagu declaration asked, and answered it in the wrong direction.',
        chips=[('18 Mar 1919', 'the Rowlatt Act'), ('13 Apr 1919', 'the firing'),
               ('1,650', 'rounds fired'), ('379', 'dead, official'),
               ('30 May 1919', 'Tagore renounces his knighthood')])
    return ('Jallianwala Bagh: the statute, the firing, the inquiry, the movement', svg,
            'Jallianwala Bagh as a dossier with its five principals and their offices, the '
            'Rowlatt Act and the arrests behind the firing, the numbers fired and killed, the '
            'Hunter Committee, and the non cooperation movement that followed.')


FIGS['ch01-jallianwala'] = ch01_jallianwala


def ch01_answerdiagram():
    """A hand drawn answer diagram: what 1935 gave, what 1950 kept, what it added.

    Drawn rough on purpose. An answer diagram in the examination is a pen sketch,
    and a printed one that is too straight teaches the wrong thing.
    """
    pad = 40.0
    lx, rx, bw, by, bh = pad, F.W - pad - 250, 250.0, 104.0, 210.0
    h = 470.0
    body = [F.text(pad, 84, 'A sketch that would earn its marks', 11.5, F.MUTE, True),
            F.text(pad, 100, 'draw it in the margin before the first sentence', 11.2, F.MUTE)]

    body.append(F.rough_box(lx, by, bw, bh, F.C['amber'], 1.3, seed=11))
    body.append(F.text(lx + 16, by + 26, 'Government of India Act', 13.0, F.INK, True))
    body.append(F.text(lx + 16, by + 44, '1935', 13.0, F.C['amber'], True))
    for i, line in enumerate(['three lists', 'Governor and his', 'special powers',
                              'Federal Court', 'Public Service', 'Commission', 'no bill of rights']):
        body.append(F.text(lx + 16, by + 70 + i * 17, line, 11.4, F.INK))

    body.append(F.rough_box(rx, by, bw, bh, F.C['indigo'], 1.3, seed=21))
    body.append(F.text(rx + 16, by + 26, 'The Constitution', 13.0, F.INK, True))
    body.append(F.text(rx + 16, by + 44, '1950', 13.0, F.C['indigo'], True))
    for i, line in enumerate(['Seventh Schedule', 'Articles 155, 163', 'Supreme Court',
                              'Articles 315 to 323', 'Preamble', 'Part III rights']):
        body.append(F.text(rx + 16, by + 70 + i * 17, line, 11.4, F.INK))

    ax1, ax2 = lx + bw + 10, rx - 10
    body.append(F.rough_arrow(ax1, by + 52, ax2, by + 52, F.C['green'], 1.6, seed=31))
    body.append(F.text(ax1 + 18, by + 42, 'the machinery, kept', 11.4, F.C['green'], True))
    body.append(F.rough_arrow(ax2, by + 120, ax1, by + 120, F.C['crimson'], 1.6, seed=41))
    body.append(F.text(ax1 + 18, by + 138, 'the purpose, replaced', 11.4, F.C['crimson'], True))

    body.append(F.text(lx, by + bh + 34, 'Struck out:', 11.6, F.C['crimson'], True))
    for i, line in enumerate(['communal electorates, Article 325',
                              'the Viceroy\u2019s veto, Article 111',
                              'residuary power with the Governor General']):
        body.append(F.text(lx, by + bh + 54 + i * 17, '\u2022 ' + line, 11.4, F.INK))
    body.append(F.text(rx, by + bh + 34, 'Added after 1947:', 11.6, F.C['indigo'], True))
    for i, line in enumerate(['a preamble locating sovereignty in the people',
                              'enforceable rights, and Article 32',
                              'an indissoluble Union, Articles 1 to 4']):
        body.append(F.text(rx, by + bh + 54 + i * 17, '\u2022 ' + line, 11.4, F.INK))

    return ('The answer diagram: what 1935 gave and what 1950 did with it',
            F.frame(h, '\n'.join(body), '', 'A hand drawn two column diagram for a mains answer: the '
                    'Government of India Act 1935 on the left, the Constitution of 1950 on the right, '
                    'an arrow marked the machinery kept and an arrow marked the purpose replaced, with '
                    'the articles struck out and the articles added listed beneath.',
                    note='Draw four boxes and two arrows before you write. The examiner reads the '
                         'diagram first, and it disciplines the answer: machinery kept, purpose '
                         'changed.',
                    plate=True),
            'The Act on the left and the Constitution on the right, with the machinery kept, the '
            'purpose replaced, and what was struck out and added listed beneath.')


FIGS['ch01-answerdiagram'] = ch01_answerdiagram


def ch01_arrival():
    """How the Company arrived: a charter, three ports, a farman, and then a war."""
    svg, _ = F.storyboard(
        [('document', 'THE CHARTER \u00b7 31 DECEMBER 1600',
          'A monopoly to trade, granted by a queen who granted nothing else',
          ['Elizabeth I chartered the Governor and Company of Merchants of London trading into the '
           'East Indies, with a monopoly of English trade east of the Cape of Good Hope.',
           'The first voyage sailed in 1601 for pepper and spices. The Company wanted goods, not '
           'territory, and for a century and a half it kept that distinction.'],
          'indigo'),
         ('ship', 'THE FACTORIES \u00b7 1613 TO 1717',
          'Three ports, a farman, and a private army to guard a warehouse',
          ['Surat in 1613 with a farman from Jahangir, Madras in 1639, Bombay in 1661 as part of '
           'a royal dowry, and Calcutta in 1690: each a walled factory with a governor and a '
           'garrison.',
           'The farman of 1717 from Farrukhsiyar exempted the Company\u2019s trade in Bengal from '
           'duty for a fixed annual payment. Bengal\u2019s nawabs read it narrowly, and the '
           'argument about it is the argument that produced Plassey.'],
          'green'),
         ('sword', 'THE WAR \u00b7 1757',
          'Plassey turns a trading company into a power in Bengal, by accident',
          ['Siraj ud Daula took Calcutta in June 1756. Clive retook it, and on 23 June 1757 beat '
           'him at Plassey with a conspiracy inside the nawab\u2019s own court.',
           'The Company installed Mir Jafar and collected a sum from his treasury. It had '
           'conquered a province and still had no legal right to its revenue.'],
          'amber'),
         ('cannon', 'THE SETTLEMENT \u00b7 1764 AND 1765',
          'Buxar, and then the diwani: the arrival is complete when the revenue is legal',
          ['Buxar in October 1764 destroyed the last army that could threaten the Company in the '
           'north. In 1765 the emperor granted the diwani of Bengal, Bihar and Orissa for 26 lakh '
           'rupees a year, and Awadh became a buffer that paid for its own garrison.',
           'That is where this chapter begins: a company with an empire\u2019s revenue, a '
           'company\u2019s accounts, and no constitution at all.'],
          'gold')],
        'How the British arrived: 1600 to 1765, in four moves',
        'The arrival of the East India Company told in four beats: the charter of 1600, the '
        'factories and the farman of 1717, Plassey in 1757, and Buxar with the grant of the diwani '
        'in 1765.',
        cast=[('Elizabeth I', 'queen of England',
               'A monopoly that would keep the Dutch and the Portuguese out of English trade',
               'indigo'),
              ('Farrukhsiyar', 'Mughal emperor, 1713 to 1719',
               'A fixed payment from the Company, and no free trade beyond it', 'gold'),
              ('Siraj ud Daula', 'Nawab of Bengal, 1756 to 1757',
               'The revenue of Bengal, and the Company confined to its factory', 'amber'),
              ('Robert Clive', 'Company servant, then Governor of Bengal',
               'A fortune in Bengal, and a legal title to what the Company had taken', 'crimson'),
              ('Shah Alam II', 'Mughal emperor after 1759',
               'Bengal restored to him, and an army to hold it against Awadh and the Marathas',
               'green')],
        note='The point of the four beats is that nothing in them was planned as a step towards '
             'empire. A charter for pepper, three warehouses with walls, one battle won with a '
             'bribe, and one farman bought with a tribute: the empire is the by product of a '
             'commercial argument about duty.',
        chips=[('1600', 'the charter'), ('1717', 'the farman of Bengal'),
               ('1757', 'Plassey'), ('1764', 'Buxar'), ('1765', 'the diwani')])
    return ('How the British arrived, 1600 to 1765', svg,
            'The arrival of the Company in four beats with its five principals: the charter of 1600, '
            'the factories from Surat to Calcutta and the farman of 1717, Plassey in 1757, and Buxar '
            'with the diwani in 1765.')


FIGS['ch01-arrival'] = ch01_arrival


# ---------------------------------------------------------------- blueprint set
def ch01_story_survival():
    """01-S1, the chapter argument: which 1935 instruments survived into 1950."""
    svg, _ = F.storyboard([
        ('document', 'STEP 1 \u00b7 THE LISTS',
         'Three lists become the Seventh Schedule',
         ['The federal, provincial and concurrent lists of 1935, with 59, 54 and 36 entries, are '
          'carried into the Seventh Schedule of 1950 with the same subjects in the same order.'], 'indigo'),
        ('crown', 'STEP 2 \u00b7 THE GOVERNOR',
         'The Governor of 1935 becomes the Governor of Articles 155 to 163',
         ['The office survives with its special responsibilities, and Article 163 turns the '
          'discretion of 1935 into a duty to act on advice, except where the text says otherwise.'], 'amber'),
        ('scale', 'STEP 3 \u00b7 THE COURT',
         'The Federal Court of 1937 becomes the Supreme Court',
         ['Articles 124 to 147 carry the court over, and the advisory jurisdiction of 1935 '
          'becomes Article 143.'], 'green'),
        ('briefcase', 'STEP 4 \u00b7 THE COMMISSIONS',
         'The public service commissions become Articles 315 to 323',
         ['The Auditor General of 1935 becomes the Comptroller and Auditor General under '
          'Article 148.'], 'gold'),
        ('fort', 'STEP 5 \u00b7 THE EMERGENCY',
         'The emergency provisions of 1935 become Part XVIII',
         ['Three proclamations, Articles 352 to 360, on the machinery the 1935 Act had already '
          'built for a wartime governor.'], 'crimson'),
        ('prison', 'STEP 6 \u00b7 WHAT WAS STRUCK OUT',
         'Dyarchy, the communal electorate and the Viceroy\u2019s veto do not survive',
         ['Article 325 abolishes the communal electorate, Article 111 replaces the veto, and the '
          'Preamble replaces the Act\u2019s silence on where sovereignty sits.'], 'slate'),
    ], 'The chapter in six steps: what 1935 gave the Republic, and what it did not',
        'A six step storyboard of the chapter argument: the three lists becoming the Seventh Schedule, '
        'the Governor, the Federal Court, the public service commissions, the emergency provisions, and '
        'the three things struck out.',
        note='Read the six steps as one sentence: the Republic kept the machinery it had been governed by, '
             'and replaced the purpose it had been governed for.')
    return ('The chapter argument in six steps', svg,
            'Six steps from the 1935 Act to the 1950 Constitution: what was carried over article by '
            'article, and what was struck out.')


FIGS['ch01-story-survival'] = ch01_story_survival


def _part_strip(stages, title, aria, note):
    svg, _ = F.cascade(stages, title, aria, note=note)
    return (title, svg, aria)


def ch01_tl_part1():
    return _part_strip([
        ('1773', 'Regulating Act', 'A Governor General and a council of four, a Supreme Court at Calcutta, '
         'and a Court of Directors that must report to the Treasury.', 'amber'),
        ('1781', 'Amending Act', 'The Court is given a boundary: revenue matters outside it, and the '
         'Governor General in Council above it in official acts.', 'indigo'),
        ('1784', 'Pitt\u2019s India Act', 'A Board of Control of six in London, and the double government '
         'that runs until 1858.', 'green'),
        ('1786', 'Act of 1786', 'The Governor General may override his own council, which turns the '
         'council into advice.', 'gold'),
        ('1793', 'Charter Act', 'The override is written into statute, and the monopoly is renewed for '
         'twenty years.', 'crimson'),
    ], 'Part 1 in order: five instruments, 1773 to 1793',
        'A five stage cascade of the instruments of part one, from the Regulating Act of 1773 to the '
        'Charter Act of 1793, with the change each one made.',
        'Each stage answers the failure of the one above it. That is the whole of part one.')


def ch01_tl_part2():
    return _part_strip([
        ('1813', 'Charter Act', 'The monopoly ends except in tea and the China trade, and one lakh rupees '
         'a year is set aside for education.', 'amber'),
        ('1833', 'Charter Act', 'One Governor General of India, all legislative power in him, a Law '
         'Member, and Indians admitted to office by statute.', 'indigo'),
        ('1853', 'Charter Act', 'The legislative function is separated from the executive, and the civil '
         'service is opened to competition.', 'green'),
    ], 'Part 2 in order: three instruments, 1813 to 1853',
        'A three stage cascade of the Charter Acts of 1813, 1833 and 1853 and the change each one made.',
        'Twenty years of charter renewal, and each renewal takes one more function out of the Company\u2019s '
        'hands and puts it under law.')


def ch01_tl_part3():
    return _part_strip([
        ('1858', 'Government of India Act', 'The Company is abolished, the Crown takes the territories, and '
         'a Secretary of State in Council answers to Parliament.', 'amber'),
        ('1861', 'Indian Councils Act', 'Indians are nominated to the legislatures, and the portfolio system '
         'gives each member of council a department.', 'indigo'),
        ('1892', 'Indian Councils Act', 'The budget can be discussed and questions asked, and the word '
         'election is used without the thing.', 'gold'),
        ('1909', 'Morley Minto', 'Separate electorates for Muslims, and a principle that outlives the '
         'reform that introduced it.', 'crimson'),
        ('1919', 'Government of India Act', 'Dyarchy in the provinces, a central legislature with elected '
         'members, and a promise of responsible government.', 'green'),
    ], 'Part 3 in order: five instruments, 1858 to 1919',
        'A five stage cascade of the Crown rule instruments from 1858 to 1919, with the change each made.',
        'The direction of travel is one way: each Act adds a seat, a question, an electorate or a minister, '
        'and none of them gives the executive away.')


def ch01_tl_part4():
    return _part_strip([
        ('1935', 'Government of India Act', 'Provincial autonomy, three lists, a Federal Court, and a '
         'federation that never forms because the princes do not accede.', 'amber'),
        ('1947', 'Indian Independence Act', 'Two dominions, two constituent assemblies, and the 1935 Act '
         'kept as the working constitution until the new texts are written.', 'indigo'),
        ('1950', 'The Constitution', 'Sovereignty moves to the people, the machinery stays, and the '
         'purpose is rewritten.', 'green'),
    ], 'Part 4 in order: 1935, 1947 and 1950',
        'A three stage cascade from the Act of 1935 through the transfer of power in 1947 to the '
        'Constitution of 1950.',
        'The last part is the shortest and the largest: two statutes and one document.')


FIGS['ch01-tl-part1'] = ch01_tl_part1
FIGS['ch01-tl-part2'] = ch01_tl_part2
FIGS['ch01-tl-part3'] = ch01_tl_part3
FIGS['ch01-tl-part4'] = ch01_tl_part4


def ch01_tl_1935():
    svg, _ = F.timeline([
        ('1773', 'Regulating Act: a Governor General and a council', 'amber'),
        ('1833', 'One Governor General of India, all law in him', 'amber'),
        ('1858', 'Crown rule, a Secretary of State, no Indians', 'indigo'),
        ('1861', 'Nomination, and the portfolio system', 'indigo'),
        ('1892', 'Discussion of the budget, and questions', 'gold'),
        ('1909', 'Separate electorates as a principle', 'crimson'),
        ('1919', 'Dyarchy, and a promise of responsibility', 'green'),
        ('1935', 'Provincial autonomy, three lists, a Federal Court', 'green'),
    ], '1773 to 1935 as one transfer of power',
        'Eight dated steps from the Regulating Act of 1773 to the Government of India Act of 1935, each '
        'with the one thing it transferred.',
        note='Read down the years and the pattern is a single direction: power moves from a company to a '
             'Crown, and from a Crown to legislatures, but never all the way in one step.')
    return ('1773 to 1935 as one transfer of power', svg,
            'The instruments from 1773 to 1935 on one axis, each with the power it transferred.')


def ch01_tl_1947():
    svg, _ = F.timeline([
        ('1773', 'A council of four and a Supreme Court', 'amber'),
        ('1858', 'The Crown takes the territories', 'amber'),
        ('1909', 'Separate electorates', 'crimson'),
        ('1919', 'Dyarchy, and the promise', 'indigo'),
        ('1935', 'Provincial autonomy and three lists', 'indigo'),
        ('1946', 'The Cabinet Mission and an assembly', 'gold'),
        ('1947', 'Two dominions, and a working constitution borrowed', 'green'),
        ('1950', 'The Republic, with the machinery kept', 'green'),
    ], '1773 to 1947 as one transfer of power, and the year after it',
        'Eight dated steps from 1773 to 1950, each with the one thing it transferred, ending with the '
        'Republic that kept the machinery.',
        note='The last two steps are the point of the chapter: 1947 transferred sovereignty, and 1950 '
             'transferred the purpose.')
    return ('1773 to 1947 as one transfer of power, and the year after', svg,
            'The instruments from 1773 to 1947 and the Constitution of 1950 on one axis.')


FIGS['ch01-tl-1935'] = ch01_tl_1935
FIGS['ch01-tl-1947'] = ch01_tl_1947


def ch01_simon():
    svg, _ = F.matrix('province or centre', 'a question or a minister', {
        (-1, 1): ('The province: a minister without power',
                  ['Dyarchy split the subjects, and the Governor kept the reserved half', 'A minister could '
                   'be overruled on his own department', 'The report recommended abolition'], 'amber'),
        (1, 1): ('The province: autonomy recommended',
                 ['The province to answer to its own legislature', 'Law and order, education and health '
                  'with the ministry', 'The model later used in 1935'], 'green'),
        (-1, -1): ('The centre: no responsibility at all',
                   ['Defence and external affairs reserved to the Governor General', 'The legislature could '
                    'ask and not decide', 'The report left this untouched'], 'crimson'),
        (1, -1): ('The centre: a federation proposed',
                  ['British India and the princely states to federate', 'Accession voluntary, so waiting '
                   'was free', 'The federation that never formed'], 'indigo'),
    }, 'What the Simon Report found, sorted by where it was found',
        'A two by two matrix of the Simon Report: dyarchy and autonomy in the province, and reservation '
        'and federation at the centre.',
        note='The matrix is the answer to a question that is asked almost every year: the Commission '
             'recommended responsibility where it had been given partially, and refused it where it had '
             'never been given at all.')
    return ('What the Simon Report found, sorted by where it was found', svg,
            'A matrix of the Simon Report across the province and the centre: dyarchy to be abolished, '
            'autonomy to be granted, the centre reserved, and a federation proposed.')


FIGS['ch01-simon'] = ch01_simon


def ch01_holdpower():
    svg, _ = F.actors(
        ('Before the transfer', [('The Company', 'Sovereignty, until 1858', 'amber'),
                                 ('The Crown', 'Sovereignty from 1858, and the army', 'indigo'),
                                 ('The Governor General', 'All law, until 1853', 'gold')]),
        ('After the transfer', [('The Crown', 'Sovereignty until 1947', 'indigo'),
                                ('The legislature', 'A seat, a question, a budget, a minister', 'green'),
                                ('The Constituent Assembly', 'Sovereignty from 1947, and the text', 'crimson')]),
        [('1858, sovereignty', 'indigo'), ('1892, discussion', 'gold'),
         ('1919, dyarchy', 'green'), ('1947, transfer', 'crimson')],
        'Who held power at the start, and who held it at the end',
        'Two institutional columns, the Company, the Crown, the Governor General and the legislature, '
        'with six dated transfers of power crossing between them.',
        note='No single arrow carries sovereignty. Each one carries a function, and the functions are what '
             'the Constitution of 1950 then had to allocate.')
    return ('Who held power at the start, and who held it at the end', svg,
            'Two columns of institutions with six dated transfers of power between them.')


FIGS['ch01-holdpower'] = ch01_holdpower


# ------------------------------------------------- the frame every Act follows
def ch01_ipo():
    """The Input, Processing, Output frame, drawn as a process and worked once.

    Old money, not PowerPoint: cream chevrons with a hairline, ink lettering, a
    serif title, and enough air between the three stages that the eye can see
    where one ends.
    """
    inv = [('A', 'INPUT', 'what had failed', 'amber',
            [('A named failure, never a mood',
              'A famine, a war, a scandal, a deputation, a report nobody trusted: named, dated '
              'and sourced, because the Act will answer this and nothing else.'),
             ('Who carried the cost',
              'A treasury, a district, an army, a community. The party that paid is the party '
              'whose grievance Parliament is answering.'),
             ('What Parliament diagnosed',
              'The sentence in the debate that names the defect. Everything the Act then does '
              'has to follow from that sentence.')]),
           ('B', 'PROCESSING', 'the six pillars after the Act', 'indigo',
            [('Six pillars, one table',
              'Monopoly of trade, control in London, administration in India, central '
              'legislature, provincial legislature, revenue and judiciary.'),
             ('Four verdicts per pillar',
              'Unchanged, modified, created or abolished, each with the clause that proves it '
              'and the number the clause turns on.'),
             ('What the table is for',
              'Two Acts compared pillar by pillar is an argument; fifteen compared that way is '
              'the constitutional history of British India.')]),
           ('C', 'OUTPUT', 'what followed, and what it cost', 'green',
            [('Who now exercises the power',
              'The office the Act created, and the person who first held it. An office with no '
              'first holder has not been tested.'),
             ('Who can refuse it',
              'The veto, the vote, the appeal, the audit. Power that nobody can refuse is the '
              'input to the next Act.'),
             ('The defect it creates',
              'Every settlement here fails within a generation, and that failure is the Stage A '
              'of the next instrument.')])]

    left = 28.0
    gap = 30.0
    colw = (980 - 2 * 28 - 2 * gap) / 3
    body = []
    y = 84.0
    ch_h = 58.0
    for i, (letter, kind, sub, tone, _items) in enumerate(inv):
        x = left + i * (colw + gap)
        body.append(F.rect(x, y, colw, ch_h, F.TINT[tone], F.C[tone], 3, None, 1.1))
        body.append(F.rect(x, y, colw, 3.2, F.C[tone], F.C[tone], 1))
        body.append(F.text(x + 18, y + 25, f'{letter}', 19, F.C[tone], True, family=F.SERIF))
        body.append(F.text(x + 42, y + 24, kind, 11.6, F.INK, True))
        body.append(F.text(x + 18, y + 44, sub, 11.4, F.MUTE, italic=True))
        if i < 2:
            body.append(F.text(x + colw + gap / 2, y + ch_h / 2 + 6, '\u2192', 15, F.MUTE, True, 'middle'))

    yb = y + ch_h + 26
    for i in range(3):
        cx = left + i * (colw + gap) + colw / 2
        body.append(F.line(cx, y + ch_h + 4, cx, yb - 8, F.RULE, 1.1, None, True))

    bottom = yb
    for i, (letter, kind, sub, tone, items) in enumerate(inv):
        x = left + i * (colw + gap)
        yy = yb
        for head, txt in items:
            ppt, nlines = F.para(x + 14, yy + 34, txt, 11.4, colw - 28, F.INK)
            h = 30 + 15.2 * max(nlines, 1)
            body.append(F.rect(x, yy, colw, h, F.PAPER, F.RULE, 3, None, 0.9))
            body.append(F.rect(x, yy, 2.6, h, F.C[tone], F.C[tone], 1))
            body.append(F.text(x + 14, yy + 19, head, 11.2, F.C[tone], True))
            body.append(ppt)
            yy += h + 12
        bottom = max(bottom, yy)

    yp = bottom + 22
    body.append(F.text(left, yp, 'THE SIX PILLARS, AND THE ONLY SIX THINGS AN ACT HERE CAN CHANGE',
                       11.0, F.MUTE, True))
    chips = ['1 · Monopoly of trade', '2 · Control of the Company in London',
             '3 · Administration in India', '4 · Central legislature',
             '5 · Provincial legislature', '6 · Revenue, judiciary, other']
    cw = (980 - 2 * 28 - 2 * 10) / 3
    for i, name in enumerate(chips):
        cx = left + (i % 3) * (cw + 10)
        cy = yp + 14 + (i // 3) * 32
        body.append(F.rect(cx, cy, cw, 26, F.PAPER, F.RULE, 2, None, 0.9))
        body.append(F.text(cx + 11, cy + 17.5, name, 11.2, F.INK))

    ye = yp + 14 + 2 * 32 + 22
    eg = ('A: three presidencies, one treasury, private trade, no audit, and no head of British '
          'India.     B: a Governor-General with four councillors, Bombay and Madras '
          'subordinated, a Supreme Court at Calcutta, the Directors reporting to the '
          'government.     C: a council that could outvote its own Governor-General, and a court '
          'that would hang a man the government was trying.')
    boxw = 980 - 2 * 28
    eppt, elines = F.para(left + 16, ye + 40, eg, 11.4, boxw - 32, F.INK)
    eh = 28 + 15.6 * max(elines, 1) + 12
    body.append(F.rect(left, ye, boxw, eh, F.TINT['gold'], F.RULE, 3, None, 0.9))
    body.append(F.text(left + 16, ye + 21, 'WORKED ONCE · THE REGULATING ACT, 1773', 11.0,
                       F.C['gold'], True))
    body.append(eppt)

    svg = F.frame(ye + eh + 44, '\n'.join(body),
                  'One frame, fifteen times: input, processing, output',
                  'Three cream panels, input, processing and output, each with three labelled '
                  'boxes, the six pillars in two rows, and the Regulating Act of 1773 worked '
                  'through the frame as an example.',
                  note='The frame is the reason the chapter is read in order. Stage A names the '
                       'failure, Stage B shows which of the six pillars moved and which did not, '
                       'and Stage C states the power that resulted, including the one it broke.',
                  plate=True)
    return ('One frame, fifteen times: input, processing, output', svg,
            'Every Act is read the same way: what had failed, what the six pillars became, and '
            'what followed. The Regulating Act of 1773 is worked through the frame underneath.')


FIGS['ch01-ipo'] = ch01_ipo


# ------------------------------------------------ chapter 01, the rooms, I
def ch01_room1773():
    svg, _ = F.room(
        'Westminster, March 1772 to June 1773. The Commons has the Company’s accounts in front of '
        'it, and a charter that says the Company is a trading corporation.',
        [('Lord North · Prime Minister and Chancellor',
          'The loan repaid, and the Company’s government under the Crown.',
          'He would not break the charter; he would bend it.', 'indigo'),
         ('Edmund Burke · Rockingham Whig, select committee',
          'The Company’s rights examined as a question of law, not confiscated.',
          'He would not vote for a bill that ignored the charter.', 'green'),
         ('Robert Clive · returned Governor of Bengal',
          'His fortune and his record defended before the House.',
          'He would not accept that his wealth was public money.', 'amber'),
         ('Lord Mansfield · Lord Chief Justice',
          'Charter property protected against a vote of the Commons.',
          'He would not let Parliament take property without law.', 'slate'),
         ('The Court of Directors · twenty four, elected by proprietors',
          'Patronage kept, and the dividend paid.',
          'They would not surrender the appointment of governors.', 'crimson')],
        ('What the room produced', [
            'A loan of one and a half million pounds, at four per cent, and an Act that governs the '
            'Company without dissolving it.',
            'A Governor-General of Bengal and a council of four, named in the statute, holding '
            'office for five years, removable by the Crown.',
            'A Supreme Court at Fort William, one Chief Justice and three judges, appointed by the '
            'Crown, with jurisdiction over British subjects.'],
         'green'),
        'Westminster, 1772 to 1773: the room that wrote the Regulating Act',
        'Five parties at the Regulating Act, Lord North, Burke, Clive, Mansfield and the Court of '
        'Directors, each with what they wanted and what they would not give, and the three things '
        'the Act produced.',
        note='Every later Act is written in a room like this one, and the shape of the room explains '
             'the shape of the Act: the charter survives because Mansfield and the proprietors '
             'insist, and government is installed because North and the Commons insist.')
    return ('Who wrote the Regulating Act, and what each of them would not give', svg,
            'Five parties in 1772 and 1773, and the three instruments the Act produced: a loan, a '
            'Governor-General in council, and a Supreme Court.')


def ch01_room1793():
    svg, _ = F.room(
        'London, 1793. The first renewal of the charter to fall after a Board of Control exists, and '
        'the first to be argued while a Governor-General is settling the land revenue of Bengal.',
        [('Henry Dundas · the Board’s first effective president',
          'Control that runs without a new statute every year.',
          'He would not let the Directors name the governors.', 'indigo'),
         ('Lord Cornwallis · Governor-General, in Bengal',
          'A revenue settlement fixed in perpetuity, and a service that cannot trade.',
          'He would not leave the collectors free to revise it.', 'green'),
         ('John Shore · the man who would succeed him',
          'The settlement completed, and the Company’s accounts made public.',
          'He would not hurry the settlement for a statute.', 'slate'),
         ('The Court of Directors · twenty four',
          'The monopoly renewed, and patronage left alone.',
          'They would not give up the China trade.', 'amber')],
        ('What the room produced', [
            'Twenty years more of exclusive trade, the monopoly renewed rather than reformed.',
            'The Board of Control’s expenses charged on the revenues of India, so control was paid '
            'for by the governed.',
            'The Governor-General given power to override his own council in an emergency, which is '
            'the opposite of the device of 1773.'],
         'green'),
        'London, 1793: renewal bought with Indian revenue',
        'Four parties at the Charter Act of 1793, Dundas, Cornwallis, Shore and the Directors, with '
        'the three provisions the Act produced.',
        note='The lesson of 1793 is in the arithmetic: the cost of being controlled is charged to '
             'the territory being controlled. Every later demand for financial devolution begins '
             'from this entry in the books.')
    return ('1793: the renewal that made the governed pay for their own control', svg,
            'Four parties at the 1793 renewal, and the three provisions: twenty more years of '
            'monopoly, Board expenses on Indian revenue, and an override for the Governor-General.')


def ch01_room1813():
    svg, _ = F.room(
        'London, 1812 to 1813. Manchester has cloth it cannot sell, the evangelicals have a '
        'congregation they cannot reach, and the charter is open for renewal again.',
        [('Lord Liverpool · Prime Minister',
          'Trade opened where British manufactures need a market.',
          'He would not touch the China monopoly.', 'indigo'),
         ('Lord Buckinghamshire · President, Board of Control',
          'The Company’s territories declared subject to the Crown in terms.',
          'He would not say who would govern them afterwards.', 'slate'),
         ('William Wilberforce · evangelical, on the Company’s charter',
          'Bishops, missionaries and a clause allowing both.',
          'He would not accept a charter without a religious clause.', 'green'),
         ('The merchants of Manchester and Glasgow',
          'The Indian market opened to private British shipping.',
          'They would not accept a licence from the Company.', 'amber'),
         ('The Court of Directors',
          'The monopoly, at least in tea and in China.',
          'They would not lose the China trade.', 'crimson')],
        ('What the room produced', [
            'The monopoly ended in India and kept in tea and in the China trade, which is the whole '
            'compromise in one sentence.',
            'One lakh rupees a year set apart for education, a clause that becomes the argument for '
            'every later grant.',
            'Sovereignty over the Company’s territories asserted in the statute, and a licence '
            'system for missionaries.'],
         'green'),
        'London, 1813: the loom, the mission and the clause on sovereignty',
        'Five parties at the Charter Act of 1813, Liverpool, Buckinghamshire, Wilberforce, the '
        'Manchester merchants and the Directors, and the three provisions that resulted.',
        note='1813 is the first Act in which the Company is told what its territory is for. Trade, '
             'education and religion are all written into a charter that had been about trade alone.')
    return ('1813: the charter opened, and told what its territory was for', svg,
            'Five parties at the 1813 renewal, and three results: the India monopoly ended, one '
            'lakh for education, and Crown sovereignty asserted in terms.')


def ch01_room1833():
    svg, _ = F.room(
        'London, 1833. The charter is renewed for twenty years, the Company’s trade is gone, and the '
        'question is what remains of the Company besides its offices.',
        [('Earl Grey · Prime Minister',
          'One government for one India, and the Company out of trade.',
          'He would not abolish the Company; he would empty it.', 'indigo'),
         ('Charles Grant · President, Board of Control',
          'A single Governor-General of India, and a law member to codify.',
          'He would not leave the presidencies making their own law.', 'slate'),
         ('Thomas Babington Macaulay · first Law Member',
          'A commission to codify Indian law into one body.',
          'He would not defend the existing courts.', 'green'),
         ('Lord William Bentinck · Governor-General',
          'The reforms he had begun given a legal base, including the abolition of sati.',
          'He would not wait for the code to reform.', 'amber'),
         ('Raja Ram Mohan Roy · in London on the Company’s charter',
          'Indians admitted to office and to the jury.',
          'He would not accept a statute that barred them by colour.', 'crimson')],
        ('What the room produced', [
            'One Governor-General of India, all law-making centralised, and the presidencies reduced '
            'to administrations.',
            'A fourth, law member, without a vote except on legislation, and the first Law '
            'Commission.',
            'A direction to abolish slavery in India, and a clause that no person is disabled from '
            'office by religion, place of birth, descent or colour.'],
         'green'),
        'London, 1833: one law, one Governor-General, and a colour bar with a clause against it',
        'Five parties at the Charter Act of 1833, Grey, Grant, Macaulay, Bentinck and Ram Mohan Roy, '
        'with the centralisation, the law member and the equality clause the Act produced.',
        note='Section 87 is the surviving sentence of this room. It is the reason a later generation '
             'could argue that the covenant of 1858 was a broken promise rather than a new gift.')
    return ('1833: centralisation by statute, and an equality clause nobody enforced', svg,
            'Five parties at the 1833 renewal, and three results: one Governor-General of India, a '
            'law member and commission, and the clause opening office to Indians.')


def ch01_room1853():
    svg, _ = F.room(
        'London, 1853. The last renewal before the Company falls, argued by a coalition that does '
        'not intend to fight for the charter.',
        [('Sir Charles Wood · President, Board of Control',
          'An examination, so that appointment stops being patronage.',
          'He would not name the first examiners in the statute.', 'indigo'),
         ('Lord Dalhousie · Governor-General',
          'A legislative council that can actually legislate for the new provinces.',
          'He would not add members without a legal power to.', 'slate'),
         ('Thomas Babington Macaulay · committee on the service, 1854',
          'Open competition, on merit, for the covenanted service.',
          'He would not accept nomination alongside it.', 'green'),
         ('The Court of Directors',
          'Patronage retained for one more generation.',
          'They would not nominate the examiners.', 'amber')],
        ('What the room produced', [
            'A legislative council of twelve, six of them new, separated from the executive council, '
            'which is the beginning of a distinct legislature.',
            'The principle of open competition accepted, and a committee appointed to design the '
            'examination; the first examination is held in 1855.',
            'A charter renewed with no term fixed, because the Company had become an '
            'administration and nobody wished to argue about its life.'],
         'green'),
        'London, 1853: the renewal nobody defended, and the examination that ended patronage',
        'Four parties at the 1853 renewal, Wood, Dalhousie, Macaulay and the Directors, and the '
        'three results: a legislative council, open competition, and a charter with no term.',
        note='1853 is the quiet hinge. The Company loses the argument about appointment, and the '
             'service that governs India for the next ninety years is created by a committee, not by '
             'a statute.')
    return ('1853: the last renewal, and the end of appointment by patronage', svg,
            'Four parties at the 1853 renewal, and three results: a separate legislative council, '
            'open competition, and a charter renewed without a term.')


def ch01_room1858():
    svg, _ = F.room(
        'Westminster, February to August 1858. The revolt is being suppressed, the Company has lost '
        'its army, and a bill to transfer India to the Crown is on the table.',
        [('Lord Derby · Prime Minister, Conservative',
          'The transfer, without a party fight over the spoils.',
          'He would not let the Crown govern without a council.', 'indigo'),
         ('Lord Stanley · first Secretary of State for India',
          'A department in London with a council that knows India.',
          'He would not have the council elected.', 'green'),
         ('Benjamin Disraeli · Chancellor of the Exchequer',
          'The bill carried, and the Queen’s prerogative kept.',
          'He would not concede election to the council.', 'gold'),
         ('Lord Palmerston · leader of the opposition',
          'The transfer, on terms that leave Parliament supreme.',
          'He would not accept a secret department.', 'slate'),
         ('Lord Canning · Governor-General, soon Viceroy',
          'The amnesty kept, and the Crown’s word given plainly.',
          'He would not let the army dictate the peace.', 'amber')],
        ('What the room produced', [
            'The Company abolished, its territories vested in the Crown, and a Secretary of State in '
            'Council, fifteen members, answerable to Parliament.',
            'A Viceroy as the Crown’s representative, the first being Canning, and an Act with no '
            'Indian in any office it created.',
            'A proclamation, read on 1 November 1858, promising religious neutrality, no further '
            'annexation, and equal treatment in office, none of which the statute guaranteed.'],
         'green'),
        'Westminster, 1858: the transfer, and the promise that had no clause',
        'Five parties at the Government of India Act 1858, Derby, Stanley, Disraeli, Palmerston and '
        'Canning, and the three results: abolition, a Secretary of State in Council, and a '
        'proclamation without a clause.',
        note='The gap between the proclamation and the statute is the origin of the Congress, thirty '
             'one years later: a promise that was made in a speech, and never given the form of law.')
    return ('1858: who wrote the transfer, and why the promise had no clause', svg,
            'Five parties in 1858, and three results: abolition of the Company, a Secretary of State '
            'in Council, and a proclamation whose promises were not written into the statute.')


for _key, _fn in (('ch01-room1773', ch01_room1773), ('ch01-room1793', ch01_room1793),
                  ('ch01-room1813', ch01_room1813), ('ch01-room1833', ch01_room1833),
                  ('ch01-room1853', ch01_room1853), ('ch01-room1858', ch01_room1858)):
    FIGS[_key] = _fn


# ------------------------------------------------ chapter 01, the rooms, II
def ch01_room1861():
    svg, _ = F.room(
        'Calcutta, 1861. The Crown governs India, the provinces have grown, and a statute has to '
        'decide who may sit in the same room as the Governor-General.',
        [('Lord Canning · Viceroy',
          'A council organised by department, so that government is not a committee of five.',
          'He would not give the council a vote on the budget.', 'indigo'),
         ('Sir Charles Wood · Secretary of State',
          'Legislative councils enlarged, on a power that Parliament keeps.',
          'He would not concede election, or even the word.', 'slate'),
         ('Sir Dinkar Rao · statesman of Gwalior, nominated',
          'Indians in the room as members, not as witnesses.',
          'He would not accept a seat without influence.', 'green'),
         ('The Maharaja of Patiala · nominated',
          'A voice for the states in a body that legislates for British India.',
          'He would not accept taxation without consent.', 'amber'),
         ('The Raja of Benares · nominated',
          'The same.',
          'The same.', 'crimson')],
        ('What the room produced', [
            'Legislative councils of six to twelve additional members, at least half of them '
            'non-official, and the first Indians nominated to sit in them from 1862.',
            'The portfolio system, under which a member of council takes charge of a department, '
            'which is a cabinet in everything but name.',
            'A council that may legislate, and that may not discuss the budget, ask a question or '
            'vote a rupee.'],
         'green'),
        'Calcutta, 1861: the portfolio, and the first Indians in the room',
        'Five parties at the Indian Councils Act 1861, Canning, Wood and the first nominated '
        'Indians, and the three results: enlarged councils, the portfolio system, and the refusal '
        'of financial power.',
        note='The 1861 Act is the hinge between Crown rule and representation. It invents the room '
             'and then withholds the vote, and every later Act is an argument about that vote.')
    return ('1861: the room is built, and the vote is withheld', svg,
            'Five parties at the Indian Councils Act of 1861, and three results: councils of six to '
            'twelve, the portfolio system, and no power over the budget.')


def ch01_room1892():
    svg, _ = F.room(
        'London, 1892. The Congress has asked for the elected principle for seven years, and a '
        'Conservative government has to answer without conceding the word.',
        [('Lord Lansdowne · Viceroy',
          'Councils enlarged, on nomination that follows a recommendation.',
          'He would not accept direct election.', 'indigo'),
         ('Viscount Cross · Secretary of State',
          'The budget discussed, since it is discussed in the newspapers anyway.',
          'He would not allow a vote on it.', 'slate'),
         ('Dadabhai Naoroji · Congress, elected to the Commons in this year',
          'The elective principle admitted in India as it is in England.',
          'He would not accept nomination dressed as election.', 'green'),
         ('Pherozeshah Mehta · Bombay, on the council',
          'The right to ask questions and to see the accounts.',
          'He would not trade the claim for a seat.', 'amber')],
        ('What the room produced', [
            'Councils enlarged, with members recommended by district boards, municipalities and '
            'chambers of commerce, which is indirect election under another name.',
            'The budget open to discussion, and questions allowed with notice, neither of them '
            'carrying a vote.',
            'A principle established in practice and denied in the text: the word election does not '
            'appear in the Act.'],
         'green'),
        'London, 1892: election in practice, absent from the text',
        'Four parties at the Indian Councils Act 1892, Lansdowne, Cross, Naoroji and Mehta, and the '
        'three results: enlarged councils, a discussable budget, and the word election withheld.',
        note='Read the 1892 Act beside the Congress demand of 1885 and the gap is exact: the '
             'machinery of representation is conceded, the principle of it is not.')
    return ('1892: representation in practice, never in the text', svg,
            'Four parties at the 1892 Act, and three results: recommended members, a budget open to '
            'discussion, and questions permitted without any power to refuse.')


def ch01_room1909():
    svg, _ = F.room(
        'London, 1909, after a deputation from Simla in 1906. The question is no longer whether '
        'Indians sit in the councils, but who elects them, and as what.',
        [('John Morley · Secretary of State, Liberal',
          'Reform enough to answer the Moderates, and no concession of parity.',
          'He would not accept election by separate communities.', 'indigo'),
         ('Lord Minto · Viceroy',
          'Separate electorates conceded, as the price of the deputation’s support.',
          'He would not concede a majority in any council.', 'amber'),
         ('Gopal Krishna Gokhale · Moderate, in London',
          'Elected members, an Indian on the Viceroy’s council, and the budget voted.',
          'He would not accept communalism as the basis of the franchise.', 'green'),
         ('Aga Khan · leader of the Simla deputation',
          'Separate electorates, and representation beyond numbers.',
          'He would not accept joint electorates.', 'crimson'),
         ('Bal Gangadhar Tilak · Extremist, from Mandalay',
          'Nothing in this Act; the demand is self-government.',
          'He would not accept reform as a substitute for it.', 'slate')],
        ('What the room produced', [
            'The central council enlarged from sixteen to sixty, with twenty eight official and '
            'thirty two non-official members.',
            'Separate electorates for Muslims, in the statute for the first time, with '
            'representation by community rather than by number.',
            'The first Indian in the Viceroy’s executive council, Satyendra Prasad Sinha, appointed '
            'in 1909, and one Indian among the members of the Council of India.'],
         'green'),
        'London, 1909: the room where the electorate was divided',
        'Five parties at the Indian Councils Act 1909, Morley, Minto, Gokhale, the Aga Khan and '
        'Tilak, and the three results: an enlarged council, separate electorates, and an Indian on '
        'the Viceroy’s executive council.',
        note='Every later arithmetic of seats and every later argument about a common electorate '
             'begins in this room. The Act that enlarged the council is remembered for how it '
             'divided the electorate.')
    return ('1909: the Act that divided the electorate', svg,
            'Five parties in 1909, and the three results: sixty members at the centre, separate '
            'electorates, and the first Indian law member of the Viceroy’s executive council.')


def ch01_room1919():
    svg, _ = F.room(
        'London, 1919, the year after Montagu’s declaration of August 1917. The question is how '
        'much responsibility can be handed over without handing over the government.',
        [('Edwin Montagu · Secretary of State',
          'Responsible government in the provinces, and a promise for the centre.',
          'He would not fix a date for dominion status.', 'indigo'),
         ('Lord Chelmsford · Viceroy',
          'Control retained through the governors, and the veto intact.',
          'He would not let a minister’s salary depend on the legislature.', 'slate'),
         ('V. S. Srinivasa Sastri · Moderate, before the Joint Committee',
          'Dyarchy made real: ministers with money and with the power to appoint.',
          'He would not accept transferred subjects without a purse.', 'green'),
         ('Surendranath Banerjea · Moderate, Bengal',
          'Reform accepted, and the Congress reunited on it.',
          'He would not accept a council that cannot vote the budget.', 'amber'),
         ('The Government of India, in council',
          'The safeguards written down, because a promise is not a power.',
          'It would not surrender the reserved half.', 'crimson')],
        ('What the room produced', [
            'Dyarchy in the provinces: transferred subjects with ministers, reserved subjects with '
            'the governor, and the governor’s final word over both.',
            'A bicameral centre of 145 and 60, of which 41 were elected, and a franchise of about '
            'three per cent of the population.',
            'The communal electorate extended to Sikhs, Indian Christians, Anglo-Indians and '
            'Europeans, and a review promised after ten years.'],
         'green'),
        'London, 1919: responsibility handed over by halves',
        'Five parties at the Government of India Act 1919, Montagu, Chelmsford, Sastri, Banerjea and '
        'the Government of India, and the three results: dyarchy, a bicameral centre and an extended '
        'communal franchise.',
        note='1919 is the first Act that concedes the principle of responsibility and the last that '
             'believes it can be divided by subject. The division is what fails in 1937.')
    return ('1919: the first Act to concede responsibility, and the last to halve it', svg,
            'Five parties in 1919, and three results: dyarchy in the provinces, a bicameral centre, '
            'and a franchise of three per cent.')


def ch01_room1927():
    svg, _ = F.room(
        'London, November 1927. A commission is appointed under the Act of 1919 to report on how '
        'the Act has worked, and not one of its members is Indian.',
        [('Sir John Simon · chairman, former Attorney General and later Home Secretary',
          'A report on the working of the Act, and a federation as its recommendation.',
          'He would not recommend dominion status.', 'indigo'),
         ('Clement Attlee · Labour, future Prime Minister',
          'Evidence taken in India, and the boycott answered by argument.',
          'He would not accept the Congress refusal as final.', 'green'),
         ('Edward Cadogan · Conservative',
          'Safeguards kept, and the princes brought into a federation.',
          'He would not extend the franchise quickly.', 'slate'),
         ('George Lane-Fox · Conservative, former minister',
          'The report written before the review of 1929 is due.',
          'He would not reopen the communal award.', 'amber'),
         ('Stephen Walsh and Vernon Hartshorn · Labour',
          'A shorter timetable than the Conservatives will accept.',
          'They would not sign a report that postponed the principle.', 'gold'),
         ('Donald Howard · Liberal',
          'Provincial autonomy at least.',
          'He would not trade autonomy for federation.', 'crimson')],
        ('What the room produced', [
            'A report of 1930 that recommended the abolition of dyarchy and the grant of autonomy to '
            'the provinces, which the Act of 1935 then carried.',
            'A recommendation to abolish the Council of India in London, and to keep the '
            'reserved powers at the centre.',
            'A boycott in every city it visited in February 1928, and the slogan that made the '
            'absence of an Indian member its own argument.'],
         'green'),
        'London, 1927: seven members, and not one of them Indian',
        'The seven members of the Simon Commission, each with what they wanted and what they would '
        'not concede, and the three things the commission produced.',
        note='The commission is remembered for who was not in the room. That absence is the reason '
             'the report of 1930 found no Indian opinion it could rely on, which is why the Round '
             'Table Conference had to be invented.')
    return ('1927: the commission with no Indian in it', svg,
            'The seven members of the Simon Commission, and its three results: provincial autonomy '
            'recommended, the Council of India to be abolished, and a boycott in every city.')


def ch01_room1935():
    svg, _ = F.room(
        'London, 1933 to 1934. A Joint Select Committee sits on the White Paper, the princes are '
        'uncommitted, and the bill has to be drafted so that it cannot fail.',
        [('Lord Linlithgow · chairman of the Joint Select Committee',
          'A federation with the princes, even if the princes never join.',
          'He would not make accession conditional.', 'indigo'),
         ('Sir Samuel Hoare · Secretary of State',
          'The bill carried with the safeguards intact.',
          'He would not accept responsibility at the centre.', 'slate'),
         ('Winston Churchill · Conservative backbencher',
          'The bill stopped: he called it a colossal surrender.',
          'He would not accept provincial autonomy at all.', 'crimson'),
         ('Lord Willingdon · Viceroy',
          'Autonomy in the provinces, and the governors’ powers written down.',
          'He would not let the governors be instructed by ministers.', 'amber'),
         ('The princes, in their chambers',
          'Their treaties honoured, and accession made voluntary.',
          'They would not commit to a federal centre.', 'gold')],
        ('What the room produced', [
            'Eleven provinces with autonomy, each with a governor, a premier and a ministry '
            'responsible to a provincial legislature.',
            'A federation at the centre, with 375 and 260 seats, which never came into being because '
            'the princes did not accede.',
            'Safeguards: the governor’s special responsibilities, the Viceroy’s powers, and a '
            'governor’s right to act in his discretion, which is the machinery the Republic later '
            'inherited and repurposed.'],
         'green'),
        'London, 1934: the room that drafted 321 sections and ten schedules',
        'Five parties at the Joint Select Committee of 1933 and 1934, Linlithgow, Hoare, Churchill, '
        'Willingdon and the princes, and the three results: provincial autonomy, a federation that '
        'never formed, and safeguards.',
        note='The bill is the longest statute in this chapter and the only one whose federal half '
             'never took effect. What survives from it is the provincial half, and the machinery '
             'the Constitution of 1950 took over.')
    return ('1934: the room behind the longest statute in the chapter', svg,
            'Five parties at the Joint Select Committee, and three results: eleven autonomous '
            'provinces, a federation that never assembled, and the safeguards of the governors.')


def ch01_room1945():
    svg, _ = F.room(
        'Simla, June 1945. The war in Europe is over, a Labour government is in London, and the '
        'Viceroy has called a conference to agree an executive council before any constitution is '
        'written.',
        [('Lord Wavell · Viceroy',
          'An executive council with Indian political leaders in it, of whatever party.',
          'He would not let any party nominate the others’ members.', 'indigo'),
         ('Maulana Abul Kalam Azad · Congress president',
          'A council formed on parity among communities, with Congress nominating its own.',
          'He would not accept a communal veto on nominations.', 'green'),
         ('Muhammad Ali Jinnah · Muslim League',
          'The League alone to nominate every Muslim member.',
          'He would not accept any Muslim named by the Congress.', 'amber'),
         ('Liaquat Ali Khan · League, in the room',
          'The same demand, as the test of the League’s claim to speak for Muslims.',
          'The same.', 'crimson')],
        ('What the room produced', [
            'Nothing. The conference failed on the League’s claim to be the sole representative of '
            'Muslims, and no council was formed.',
            'A demonstration of what the votes would be, and the announcement of elections in the '
            'winter, which the League then fought as a plebiscite on Pakistan.',
            'A precedent that the constitution would be written after the electorate had been '
            'counted, not before.'],
         'crimson'),
        'Simla, 1945: the conference that failed on one question of nomination',
        'Four parties at the Simla Conference of 1945, Wavell, Azad, Jinnah and Liaquat Ali Khan, '
        'and the three things the failure produced.',
        note='One procedural question, who names a member, decides the next two years. It is worth '
             'knowing precisely because it is not a question about the constitution at all.')
    return ('1945: a conference that failed on the right to nominate', svg,
            'Four parties at Simla in June 1945, and three results: no council, elections announced, '
            'and the electorate counted before the constitution was written.')


def ch01_room1947():
    svg, _ = F.room(
        'Delhi, June 1947. A new Viceroy has a mandate to leave, a Cabinet Mission plan has already '
        'failed, and the only question left is whether one state or two will inherit the machinery.',
        [('Lord Mountbatten · Viceroy, from March 1947',
          'A transfer on time, with the services and the boundaries intact.',
          'He would not stay past June 1948.', 'indigo'),
         ('Jawaharlal Nehru · Congress',
          'A transfer of power to a strong centre, or failing that, partition of Punjab and Bengal.',
          'He would not accept a weak centre with a communal veto.', 'green'),
         ('Muhammad Ali Jinnah · Muslim League',
          'Pakistan, and if it must be truncated, a Pakistan with the whole of Bengal and Punjab.',
          'He would not accept a partition of those two provinces.', 'amber'),
         ('Sardar Vallabhbhai Patel · Congress',
          'A settlement that leaves a governable state, and the states brought in.',
          'He would not wait for the League to agree.', 'slate'),
         ('V. P. Menon · Reforms Commissioner',
          'A plan the services can execute in ten weeks.',
          'He would not draft one the governors would resist.', 'gold')],
        ('What the room produced', [
            'The plan of 3 June 1947: partition of the two provinces, a referendum in the North West '
            'Frontier Province and in Sylhet, and two dominions.',
            'The Indian Independence Act of 18 July, which gave the Constituent Assembly of each '
            'dominion full power to repeal any Act of Parliament, including itself.',
            'A transfer on 15 August 1947, and a Constitution written by an Assembly that had '
            'already been sitting for eight months.'],
         'green'),
        'Delhi, 1947: the room that decided the transfer',
        'Five parties in June 1947, Mountbatten, Nehru, Jinnah, Patel and V. P. Menon, with the plan '
        'of 3 June, the Act of 18 July and the transfer of 15 August.',
        note='The Act of 1947 is the strangest statute in the chapter: it legislates its own '
             'irrelevance, by giving the Assemblies power to repeal every provision it makes.')
    return ('1947: the room that legislated its own end', svg,
            'Five parties in June 1947, and three results: the 3 June plan, the Act of 18 July, and '
            'a transfer on 15 August.')


for _key, _fn in (('ch01-room1861', ch01_room1861), ('ch01-room1892', ch01_room1892),
                  ('ch01-room1909', ch01_room1909), ('ch01-room1919', ch01_room1919),
                  ('ch01-room1927', ch01_room1927), ('ch01-room1935', ch01_room1935),
                  ('ch01-room1945', ch01_room1945), ('ch01-room1947', ch01_room1947)):
    FIGS[_key] = _fn


# ------------------------------------------------ chapter 01, the courtrooms
def ch01_bench_nandakumar():
    svg, _ = F.bench(
        'The Supreme Court at Fort William, Calcutta, 1775. Chief Justice Elijah Impey presiding.',
        'Whether the new Supreme Court could try a zamindar for a crime committed before the '
        'court existed.',
        [('Raja Nandakumar · the accused, on a charge of forgery',
          'That the court had no jurisdiction over a native inhabitant, and that the charge was '
          'brought by the Governor-General’s friends to destroy him.', 'amber'),
         ('The Crown, through the Supreme Court',
          'That the charter of 1774 gave the court jurisdiction over all British subjects and the '
          'inhabitants of Calcutta, and that a forgery was a crime whatever the calendar said.',
          'crimson')],
        'The court found him guilty and sentenced him to death; he was hanged in 1775, and the '
        'council’s plea for mercy was refused. The case proved two things at once: that the court '
        'would exercise jurisdiction over Indians, and that it would do so in a trial the '
        'government could neither control nor review.',
        dissent='The 1781 Act was the dissent, written by Parliament two years later: the court’s '
                'jurisdiction was cut back, and the governor-general in council was given the '
                'appeal that the court had denied it.',
        title='Rex v. Nandakumar, 1775: the case that produced the Amending Act',
        aria='A courtroom plate: the bench, the question of jurisdiction, the two parties, the '
             'conviction, and the Act that answered it.',
        note='Nothing in the statute of 1773 said the Supreme Court could try an Indian. Nobody in '
             '1775 had decided whether it could. The trial is where a charter sentence becomes a '
             'constitutional claim.')
    return ('The Nandakumar trial, 1775: where the charter met the governor', svg,
            'The first great collision of the two courts of British India, and the reason the '
            'Amending Act of 1781 exists.')


def ch01_bench_cossijurah():
    svg, _ = F.bench(
        'The Supreme Court at Calcutta, 1779 to 1780, against the Governor-General in council.',
        'Whether the King’s court could send its sheriff into a district to arrest a zamindar who '
        'owed revenue to the Company.',
        [('The Supreme Court · the sheriff, on a writ against the zamindar of Cossijurah',
          'That the charter gave it jurisdiction over all persons in Bengal, and that a writ of the '
          'King’s court could not be stopped by a council.', 'amber'),
         ('The Governor-General in council · Warren Hastings',
          'That revenue collection was the Company’s government, that the court’s writ would '
          'paralyse it, and that troops had been sent to protect the zamindar.', 'crimson')],
        'Neither court won. The sheriff was arrested, the writ was ignored, and the judges were then '
        'sued by the council. What the case established was that two authorities claiming supremacy '
        'in one province could not be left to argue: Parliament, not the courts, would have to '
        'decide which one was sovereign.',
        dissent='The decision that followed was the Amending Act 1781, which exempted the zamindars '
                'and the Company’s servants from the court’s jurisdiction and gave the '
                'Governor-General in council an appeal.',
        title='The Cossijurah case, 1779: a writ, a troop of sepoys and the 1781 Act',
        aria='A courtroom plate showing the Supreme Court against the Governor-General in council, '
             'the question of jurisdiction over a zamindar, and the Act that resolved it.',
        note='The case is the clearest example in the chapter of a constitutional question being '
             'settled by force and then by statute, in that order.')
    return ('Cossijurah, 1779: the writ that a council answered with troops', svg,
            'The second collision, and the immediate cause of the Amending Act of 1781.')


def ch01_bench_hastings():
    svg, _ = F.bench(
        'Westminster Hall, 1788 to 1795. The House of Commons at the bar of the House of Lords, '
        'managers led by Edmund Burke.',
        'Whether a Governor-General could be tried by Parliament for the government of a country '
        'that Parliament had not governed.',
        [('The Commons · Burke, Fox and Sheridan as managers',
          'That Hastings had governed by extortion and by war, that the Company’s servants were '
          'answerable to Parliament, and that the crimes were against the people of India.',
          'amber'),
         ('Warren Hastings · the accused, defended by counsel',
          'That he had saved British India, that his acts were acts of state, and that a court '
          'could not try policy.', 'crimson')],
        'Acquitted on every charge in 1795, after seven years and a trial that cost Hastings his '
        'fortune. The verdict was political rather than legal: the Lords would not convict a '
        'governor for the policy of the government that had employed him.',
        dissent='The argument Burke made did not depend on the verdict, and it survived it: that '
                'power exercised over another people is answerable to a legislature at home. That '
                'proposition is written into the Act of 1858 and into every Secretary of State '
                'after it.',
        title='The impeachment of Warren Hastings, 1788 to 1795',
        aria='A courtroom plate for the impeachment, the Commons against Hastings, the question of '
             'answerability for the government of India, the acquittal, and the argument that '
             'outlived it.',
        note='The trial is the reason the chapter treats 1784 and 1788 together: the Board of '
             'Control takes the policy, the impeachment asks who answers for it.')
    return ('Hastings, 1788 to 1795: the trial that asked who answers for India', svg,
            'The impeachment, the question, the acquittal, and the doctrine that outlived the '
            'verdict.')


def ch01_bench_tilak():
    svg, _ = F.bench(
        'The Bombay High Court, 1908. A jury of seven, Justice Davar presiding.',
        'Whether an article arguing for swaraj could amount to sedition when it did not call for '
        'violence.',
        [('The Crown · the prosecution',
          'That the article excited disaffection against the government, that disaffection is the '
          'offence, and that the intention is to be read from the words themselves.', 'crimson'),
         ('Bal Gangadhar Tilak · the accused, conducting his own defence in part',
          'That criticism of a government is not sedition, that the people of India have a right to '
          'ask for self-rule, and that the law is being used to silence the demand.', 'amber')],
        'Convicted and sentenced to six years of transportation, served at Mandalay. The court held '
        'that an appeal to disaffection was enough, whether or not any reader acted on it, and the '
        'judgment became the test the Government used against the press for the next twenty years.',
        dissent='The consequence was legislative. The trial turned a speech into a martyrdom, and the '
                'agitation of 1905 to 1908 into the demand for a council the government could not '
                'control, which is the Act of 1909.',
        title='The Tilak trial, 1908: sedition, intention and the press',
        aria='A courtroom plate for the 1908 sedition trial of Bal Gangadhar Tilak, the Crown '
             'against the accused, the holding, and the Act that followed.',
        note='Two years later the same reasoning was used to deport him. The case is the clearest '
             'proof in this chapter that a statute about speech is a statute about government.')
    return ('Tilak, 1908: the trial that read intention out of an article', svg,
            'The sedition trial, the question of intention, the conviction, and the politics that '
            'followed.')


def ch01_bench_bhagatsingh():
    svg, _ = F.bench(
        'The Lahore Conspiracy Case, 1930. A special tribunal of three judges, constituted by '
        'ordinance, without a jury.',
        'Whether a trial by a tribunal created for the case could lawfully impose the death '
        'sentence.',
        [('The Crown · the tribunal and the prosecution',
          'That the ordinance was valid, that the conspiracy was proved by the confession and the '
          'evidence of the approver, and that the sentence was the one the law provided.', 'crimson'),
         ('Bhagat Singh, Rajguru and Sukhdev · the accused',
          'That the tribunal was not a court, that they had used the trial to speak, and that they '
          'would not appeal for mercy.', 'amber')],
        'Convicted; hanged at Lahore on 23 March 1931. The judgment settled nothing about the '
        'conspiracy and everything about the ordinance: a government that could create a tribunal '
        'for one case could try any case it wished that way.',
        dissent='The defence was political and its result was not in the courtroom. The executions '
                'turned three prisoners into the argument for the Assembly that met in December '
                '1946, and the tribunal itself into the argument against ordinances.',
        title='The Lahore Conspiracy Case, 1930: a tribunal made for the case',
        aria='A courtroom plate for the Lahore Conspiracy Case, the Crown against Bhagat Singh, '
             'Rajguru and Sukhdev, the special tribunal, the death sentence and its consequence.',
        note='Compare the case with the Nandakumar trial: both are courts created by a document, '
             'and in both the question is whether the document authorises the court.')
    return ('Bhagat Singh, 1930: the tribunal that was the point of the case', svg,
            'The Lahore Conspiracy Case, its question, its sentence and the politics it produced.')


def ch01_bench_ina():
    svg, _ = F.bench(
        'The Red Fort, Delhi, 1945 to 1946. A court martial of five officers, with counsel appearing '
        'for the defence.',
        'Whether officers of the Indian National Army could be tried for treason when the '
        'government they had fought had not been recognised as a state.',
        [('The Crown · the court martial',
          'That the accused had committed treason against the King, whatever the political '
          'purpose, and that the army’s discipline required the trial.', 'crimson'),
         ('Prem Kumar Sahgal, Shah Nawaz Khan and Gurbaksh Singh Dhillon · the accused, defended '
          'by Bhulabhai Desai and a team of lawyers',
          'That the INA was an army of a declared government, that its soldiers were not traitors, '
          'and that the trial was a political act dressed as a court martial.', 'amber')],
        'Convicted, and the sentences then remitted by the Commander-in-Chief. The trials could not '
        'be won: the evidence produced a public that treated the accused as patriots, and the '
        'government had to commute the sentences it had asked for.',
        dissent='The consequence was constitutional rather than military. The trials showed that no '
                'Indian army could be used to hold India, which is the assumption on which the '
                'transfer of 1947 was planned.',
        title='The INA trials, 1945: treason, and a government that had to commute',
        aria='A courtroom plate for the Red Fort courts martial of 1945, the Crown against three '
             'INA officers, the conviction, the remission and the constitutional consequence.',
        note='The last courtroom in the chapter is also the first that is a test of legitimacy '
             'rather than of law.')
    return ('The INA trials, 1945: a court martial that lost the argument outside the court', svg,
            'The Red Fort trials, the question of treason, the convictions, the remissions and what '
            'they showed about the army.')


for _key, _fn in (('ch01-bench-nandakumar', ch01_bench_nandakumar),
                  ('ch01-bench-cossijurah', ch01_bench_cossijurah),
                  ('ch01-bench-hastings', ch01_bench_hastings),
                  ('ch01-bench-tilak', ch01_bench_tilak),
                  ('ch01-bench-bhagatsingh', ch01_bench_bhagatsingh),
                  ('ch01-bench-ina', ch01_bench_ina)):
    FIGS[_key] = _fn


# ------------------------------------------------ chapter 01, charts and chains
def ch01_patronage():
    svg, _ = F.tree(
        ('The Court of Directors, 24 elected by the proprietors', 'indigo'),
        [('Who names the governors', ['Bengal, Bombay and Madras, by letter', 'No examination, no term, no rule'], 'amber'),
         ('Who names the writers', ['Every junior post in India', 'Sold, gifted, inherited, or promised'], 'gold'),
         ('Who names the judges', ['The Crown, after 1774, in Calcutta only', 'Chartered court, chartered patronage'], 'green'),
         ('Who names the bishops', ['The Crown, after 1813', 'A licence, not an office in the Company'], 'slate')],
        'Patronage before 1853: every office in India was an appointment in London',
        'A tree from the Court of Directors to the four kinds of appointment it controlled: '
        'governors, writers, judges and bishops.',
        note='The examination of 1855 is the first thing in this chapter that takes an appointment '
             'out of a room and puts it in a syllabus. That is why the service, not the legislature, '
             'is the first institution to be nationalised.')
    return ('Patronage, 1600 to 1853: who appointed whom, and why it mattered', svg,
            'The chain of appointment from the Court of Directors to every office in India, and the '
            'four kinds of post it controlled.')


def ch01_seats_chart():
    svg, _ = F.bars('Members of the central legislature, 1861 to 1935', 'members',
                    [('1861 · additional members', 12, 'slate'),
                     ('1909 · central council', 60, 'amber'),
                     ('1919 · Assembly and Council of State', 205, 'indigo'),
                     ('1935 · Federal Assembly and Council of State', 635, 'green')],
                    'A council of twelve legislates for 250 million people in 1861; a council of '
                    '635 never assembles at all.',
                    'A bar chart of the size of the central legislature under four Acts, from twelve '
                    'additional members in 1861 to 635 seats in 1935.',
                    note='The numbers are the argument of the chapter in one picture: the room grows '
                         'by a factor of fifty and the power in it does not grow at all until 1919, '
                         'and then only by halves.')
    return ('The room grows fifty times, the power does not', svg,
            'Four bars: twelve additional members in 1861, sixty in 1909, 205 in 1919, and 635 seats '
            'in 1935 that never met.')


def ch01_famine1770():
    svg, _ = F.story(
        [('The revenue is fixed', 'The Company holds the diwani from 1765 and collects the land '
          'revenue of Bengal as a settled demand, whatever the harvest does.', 'indigo'),
         ('The harvest fails', 'The famine of 1769 and 1770 kills about a third of the province '
          'and empties the districts that owe the revenue.', 'amber'),
         ('The demand is collected', 'Collection continues through the famine, because the demand '
          'was fixed before it and the Company has borrowed against it.', 'crimson'),
         ('The treasury fails', 'Revenue falls, the dividend is unpaid, and the Company asks '
          'Parliament for a loan in 1772.', 'gold'),
         ('Parliament legislates', 'The Regulating Act of 1773 is the answer to an empty treasury, '
          'not to a famine.', 'green')],
        '1770: how a famine became a statute',
        'Five steps connecting the Bengal famine of 1769 and 1770 to the Regulating Act of 1773: the '
        'fixed demand, the failed harvest, the collection, the empty treasury and the loan.',
        note='The sequence is the chapter’s method in miniature. A human catastrophe enters the '
             'statute book as an entry in the accounts, and the Act that follows is written to '
             'protect the creditor.')
    return ('1770: the famine, the demand, and the Act that followed', svg,
            'Five steps from a fixed revenue demand to the Regulating Act, and the place where the '
            'famine enters the statute book.')


def ch01_tea1773():
    svg, _ = F.flow(
        [('Tea rots in the Company’s warehouses, and the dividend is promised on it', 'amber'),
         ('The Act of 1773 remits the duty and lets the Company sell in America through its own agents', 'gold'),
         ('The tea lands at Boston cheaper than the smuggled Dutch leaf', 'indigo'),
         ('The colonists read the price as a admission of the tax, and dump the cargo', 'crimson'),
         ('Parliament answers with the Coercive Acts, and the two questions become one war', 'slate')],
        'One clause of 1773, and a war in America',
        'A five box flow from the tea in the Company’s warehouses to the Boston tea party and the '
        'Coercive Acts.',
        note='The clause is not an aside. It is the proof that a charter Act written for India was '
             'also a revenue Act for America, and that the Company’s balance sheet was by then a '
             'question of imperial policy.')
    return ('The tea clause of 1773: how a charter Act reached Boston', svg,
            'Five boxes from the unsold tea in London to the Coercive Acts, showing the imperial '
            'reach of a clause written for Bengal.')


def ch01_proclamation1858():
    svg, _ = F.storyboard(
        [('crown', 'PROMISE 1 · RELIGION',
          'No interference, and no favour',
          ['The Crown disclaims the right to impose its religion, and promises that none of its '
           'subjects shall be favoured or molested for his faith.'], 'indigo'),
         ('scroll', 'PROMISE 2 · THE TREATIES',
          'No further annexation',
          ['The treaties of the princes are to be honoured, and the doctrine of lapse is quietly '
           'abandoned without being named.'], 'gold'),
         ('scale', 'PROMISE 3 · OFFICE',
          'Office open to merit',
          ['Indians are to be admitted to office freely and impartially, subject only to fitness, '
           'and to the parity that the Act of 1833 had already written.'], 'green'),
         ('prison', 'WHAT THE STATUTE SAID',
          'Nothing about any of the three',
          ['The Act of 1858 creates the Secretary of State, the Viceroy and the Council. It creates '
           'no right, no court and no remedy for the three promises in the proclamation.'], 'crimson')],
        'The Queen’s Proclamation of 1858: three promises, and no clause',
        'A four panel storyboard of the proclamation of 1 November 1858: religious neutrality, the '
        'honour of treaties, and the opening of office, followed by what the statute actually said.',
        note='The gap is the whole politics of the next thirty years. A promise made in a '
             'proclamation can be withdrawn in a despatch, and only a statute cannot.')
    return ('1858: three promises made in a proclamation, none of them in the statute', svg,
            'The proclamation of 1 November 1858, its three promises, and the silence of the Act on '
            'all three.')


def ch01_diwanigraft():
    svg, _ = F.flow(
        [('The farman of 1765 gives the Company the diwani of Bengal, Bihar and Orissa', 'gold'),
         ('The Company collects the revenue and the Nawab keeps the nizamat, the police and the courts', 'indigo'),
         ('The treasury empties: the famine, the war and the dividend', 'amber'),
         ('Clive’s dual government is abolished in 1772, and the Company takes the administration too', 'crimson'),
         ('The Regulating Act of 1773 writes the arrangement into English law', 'green')],
        '1765 to 1773: the diwani, the dual government and the Act',
        'A five box flow from the grant of the diwani in 1765 through the dual government to its '
        'abolition in 1772 and the Regulating Act of 1773.',
        note='The Company held the revenue and not the responsibility. That division is what makes '
             'the famine a constitutional event, because nobody in the arrangement was answerable '
             'for the districts.')
    return ('1765 to 1773: revenue without responsibility, and the Act that followed', svg,
            'Five boxes from the diwani to the Regulating Act, showing the dual government and its '
            'abolition.')


def ch01_examtrap():
    svg, _ = F.matrix(
        'the question asks about', 'the answer turns on',
        {(1, 1): ('A year and an Act', ['Which statute first used the word federation',
                                        'Which Act created a province out of a presidency',
                                        'Answer from the instrument, never from the year'], 'indigo'),
         (-1, 1): ('A promise and a clause', ['The proclamation of 1858 promised office in terms',
                                              'The statute promised nothing',
                                              'Answer: quote the section, not the speech'], 'amber'),
         (1, -1): ('A number and an office', ['Sixty members sat in the council of 1909',
                                              'Twenty eight of them were official',
                                              'Answer: the composition, not the total'], 'green'),
         (-1, -1): ('An omission and a choice', ['What the Act of 1935 did not do',
                                                'It did not bring the federation into being',
                                                'Answer: name the omission as a fact'], 'crimson')},
        'The examiner’s four disguises, and how to answer each',
        'A two by two matrix of the four ways a question about these Acts is disguised: year against '
        'Act, promise against clause, number against office, omission against intention.',
        note='Every one of the four is answerable from the pillar table of the Act concerned. That is '
             'the reason the chapter insists on the table before the story.')
    return ('Four ways the examiner hides an Act, and the answer to each', svg,
            'A matrix of four disguises, each with the move that defeats it.')


def ch01_charter1600():
    svg, _ = F.timeline(
        [('1600', 'The charter: a monopoly of eastern trade, granted by Elizabeth and renewed by '
                  'every sovereign after her', 'gold'),
         ('1613', 'Surat: the first factory, held on a farman from the Mughal court', 'indigo'),
         ('1717', 'The farman of Farrukhsiyar exempts the Company’s trade in Bengal from duty, the '
                  'dastak that becomes the grievance of 1765', 'green'),
         ('1757', 'Plassey: a trading company becomes the power behind a Nawab', 'amber'),
         ('1765', 'The diwani: revenue without administration, and the beginning of the statute '
                  'book', 'crimson')],
        '1600 to 1765: from a charter to a revenue',
        'A five step timeline from the charter of 1600 to the grant of the diwani in 1765, with the '
        'farman of 1717 as the step that makes the later quarrel constitutional.',
        note='The chapter opens here because the diwani is the fact that every later Act is arguing '
             'about. Without 1765 there is no question for 1773 to answer.')
    return ('1600 to 1765: how a trading charter acquired a revenue', svg,
            'Five dated steps from the charter to the diwani, with the duty free farman of 1717 in '
            'the middle of the sequence.')


def ch01_money1765():
    """The settlement of 1765, drawn in the direction the money actually went."""
    svg, _ = F.bars('The settlement of 1765, in rupees', 'rupees a year',
                    [('Collected in Bengal, Bihar and Orissa', 28700000, 'indigo'),
                     ('Paid to the emperor at Allahabad', 2600000, 'gold'),
                     ('Paid to the Nawab for the nizamat', 5300000, 'amber'),
                     ('Left with the Company, after both payments', 20800000, 'green')],
                    'Collected about two crore eighty seven lakh; twenty six lakh to the '
                    'emperor and fifty three lakh to the Nawab; two crore eight lakh left.',
                    'A bar chart of the arithmetic of 1765: about two crore eighty seven lakh '
                    'collected, twenty six lakh out to the emperor, fifty three lakh out to the '
                    'Nawab for the nizamat, and about two crore eight lakh left with the Company.',
                    note='The Company kept nine per cent of nothing: it kept what was left after '
                         'paying the two men who supplied the title and the order. A grantor who '
                         'receives nine per cent of what he grants has transferred the substance '
                         'and kept the ceremony, which is why the Act of 1773 has a treasury to '
                         'regulate. The fifty lakh from Shuja ud Daula at Awadh is not in this '
                         'arithmetic: it came on 16 August 1765, under a separate treaty, out of a '
                         'different treasury, and it bought the districts of Kara and Allahabad '
                         'rather than a share of the diwani. The total is contested, one standard '
                         'account giving about two crore twenty five lakh for the first year, to '
                         'verify, 29 October 2026.')
    return ('1765: the arithmetic of the diwani, and where the money went', svg,
            'Four bars: two crore eighty seven lakh collected, twenty six lakh to the emperor, '
            'fifty three lakh paid to the Nawab for the nizamat, and about two crore eight lakh '
            'left with the Company. Nine per cent went out; the rest stayed.')


def ch01_montagu():
    svg, _ = F.story(
        [('20 August 1917', 'Montagu’s declaration in the Commons: the policy is the increasing '
          'association of Indians in every branch of the administration, and the gradual '
          'development of self-governing institutions.', 'indigo'),
         ('1918', 'The Montagu Chelmsford Report recommends dyarchy, because a promise of '
          'responsible government cannot be kept in one step without a majority.', 'gold'),
         ('1919', 'The Act: dyarchy in the provinces, a bicameral centre, three per cent of the '
          'population enfranchised, and a review after ten years.', 'amber'),
         ('1929', 'The review arrives early, as the Simon Commission, and its report of 1930 '
          'recommends the abolition of dyarchy.', 'crimson'),
         ('1935', 'Provincial autonomy, a federation at the centre, and the safeguards that make '
          'the autonomy conditional.', 'green')],
        '1917 to 1935: one declaration and its three consequences',
        'Five steps from Montagu’s declaration of August 1917 through the report of 1918, the Act of '
        '1919, the Simon review and the Act of 1935.',
        note='The chain matters for the mains answer: the promise of 1917 is the reason the Acts of '
             '1919 and 1935 cannot be described as gifts. Each one is a payment on a debt admitted '
             'in the Commons.')
    return ('1917 to 1935: the declaration, the report, the Act, and the Act after it', svg,
            'Five steps from the declaration of August 1917 to the Act of 1935, showing each '
            'instrument as an answer to the one before.')


for _key, _fn in (('ch01-patronage', ch01_patronage), ('ch01-seats-chart', ch01_seats_chart),
                  ('ch01-famine1770', ch01_famine1770), ('ch01-tea1773', ch01_tea1773),
                  ('ch01-proclamation1858', ch01_proclamation1858),
                  ('ch01-diwanigraft', ch01_diwanigraft), ('ch01-examtrap', ch01_examtrap),
                  ('ch01-charter1600', ch01_charter1600), ('ch01-money1765', ch01_money1765),
                  ('ch01-montagu', ch01_montagu)):
    FIGS[_key] = _fn

# ------------------------------------------- part 3, the three movement sheets
# The plates are drawn by tools/sheets_ch01.py with the measured plate grammar, because a
# register of nine particulars is exactly the kind of drawing that a hand-typed SVG gets
# wrong: a label that does not fit is not ugly, it runs across its neighbour.
import sheets_ch01 as _sheets  # noqa: E402


def _sheet(fn):
    def built():
        svg, (title, caption) = fn()
        return title, _plate(svg), caption
    return built


for _key, _fn in (('ch01-sheet-champaran', _sheets.champaran),
                  ('ch01-sheet-kheda', _sheets.kheda),
                  ('ch01-sheet-bardoli', _sheets.bardoli),
                  ('ch01-sheet-khilafat', _sheets.khilafat),
                  ('ch01-sheet-chauri', _sheets.chauri),
                  ('ch01-sheet-moplah', _sheets.moplah)):
    FIGS[_key] = _sheet(_fn)


# The BY HAND margin sketches. Each one is a drawing the candidate reproduces in
# the answer book in forty five seconds, so it is held to the note rule and not to
# the plate grammar: eight words of label, two numbers, no ruler.
from byhand_sketches import SKETCHES as _BYHAND  # noqa: E402

FIGS.update(_BYHAND)


# Chapters 22 and 23 draw the twelve carriers the blueprint allows. Five of them,
# Tile, Ruler, Fork, Ledger and Map, have no generic layout, so their drawings
# live in their own module and are registered here.
from figures_ch2223 import FIGS as _CH2223  # noqa: E402

FIGS.update(_CH2223)
from figures_ch1011 import FIGS as _CH1011
FIGS.update(_CH1011)
from figures_ch07 import FIGS as _CH07  # noqa: E402
FIGS.update(_CH07)
from figures_ch19 import FIGS as _CH19  # noqa: E402
FIGS.update(_CH19)
from figures_ch12b import FIGS as _CH12B  # noqa: E402
FIGS.update(_CH12B)
from figures_ch20 import FIGS as _CH20  # noqa: E402
FIGS.update(_CH20)
from figures_ch21 import FIGS as _CH21  # noqa: E402
FIGS.update(_CH21)

# Chapter 25 draws one figure, the six statutory steps with the model code of
# conduct bracketed outside them. It lives in its own module for the same reason
# the chapter 22 and 23 carriers do: the drawing is a bespoke layout rather than a
# call to a generic one.
from figures_ch25 import FIGS as _CH25  # noqa: E402
FIGS.update(_CH25)

# Chapter 24 draws three plates: the roster of the eight regulators, the two
# Articles that allow a tribunal with the five tribunals and the reform of 2021,
# and the three levers of independence. Rows grow and the type does not move.
from figures_ch24 import FIGS as _CH24  # noqa: E402
FIGS.update(_CH24)

# Chapter 26 draws three plates: Article 312 against what it put in place, the
# reform commissions from 1966 to 2020, and the counter with the three layers
# under it and the State Act of 2010.
from figures_ch26 import FIGS as _CH26  # noqa: E402
FIGS.update(_CH26)

# The Room and Hub plates of the standing instruction of 29 October 2026
# (`polity/blueprints/PLATE-STANDARD-INFO.md`): rooms where a decision was taken,
# and hubs where an authority meets its instrument.
from figures_plates_ch01 import PLATES as _PLATES01  # noqa: E402
FIGS.update(_PLATES01)

from figures_acts_ladder import FIGS as _ACTS  # noqa: E402
FIGS.update(_ACTS)



# ------------------------------------------------- chapter 09, the ladder of cases
def ch10_caseladder():
    """Ten decisions on one spine, each in one line, as a ladder and not a panel."""
    rungs = [
        ('1951', 'Shankari Prasad', 'Article 368 is unlimited', 'indigo'),
        ('1965', 'Sajjan Singh', 'the same, with two doubts recorded', 'indigo'),
        ('1967', 'Golaknath', 'no fundamental right may be amended', 'crimson'),
        ('1973', 'Kesavananda', 'wide, but not unlimited', 'green'),
        ('1975', 'Indira Gandhi', 'elections are basic', 'amber'),
        ('1980', 'Minerva Mills', 'a limited power is itself basic', 'green'),
        ('1981', 'Waman Rao', 'entries from 24 April 1973 are open to test', 'indigo'),
        ('2007', 'Coelho', 'no full protection after that date', 'amber'),
        ('2015', 'The NJAC case', 'the Ninety ninth Amendment is held void', 'crimson'),
        ('2024', 'Balram Singh', 'the Preamble is within Article 368', 'green'),
    ]
    body, y = [], 66
    size = F.fs(14.7)
    for i, (year, case, holding, tone) in enumerate(rungs):
        rs = '%s  %s: %s' % (year, case, holding)
        assert F.tw(rs, size) < 790, rs
        h = 40.0
        body.append(F.rect(60, y, 860, h, F.TINT[tone], F.C[tone], 6, sw=1.1))
        body.append(F.rect(60, y, 4, h, F.C[tone]))
        body.append(F.text(80, y + 26, rs, size))
        if i < len(rungs) - 1:
            body.append(F.line(490, y + h, 490, y + h + 12, F.MUTE, 1.3, arrow=True))
        y += h + 12
    note = ('Ten rungs ask one question ten times: how much may a majority change before it ceases '
            'to be a majority under this Constitution. Waman Rao held open the testing of laws '
            'added by constitutional amendment on or after 24 April 1973; Coelho put it that those '
            'laws will not have the full protection. Open to attack is not the same as void, and an '
            'earlier entry is not thereby declared safe in every respect.')
    svg = F.frame(y + 8, '\n'.join(body), 'Ten decisions, 1951 to 2024',
                  'A ladder of ten decisions from 1951 to 2024, each rung a year, a case and the '
                  'answer it gave to the question how much a majority may change.', note=note)
    svg = F.titled(svg, 'Ten decisions, 1951 to 2024',
                   'Ten rungs, from Shankari Prasad in 1951, which read Article 368 as unlimited, '
                   'through Golaknath in 1967, Kesavananda in 1973, Waman Rao in 1981 and Coelho '
                   'in 2007, to the NJAC case in 2015 and Balram Singh in 2024, each with the '
                   'answer it gave to the same question.')
    return ('Ten decisions, 1951 to 2024', svg,
            'The cases in order, and the answer each gave to the same question.')


def ch10_fork():
    """Two Article 368 routes, and the ordinary law that is not one of them.

    The drawing used to make ordinary law a branch of an Article 368 tree and to
    print "no state is consulted" under it. Both were wrong, and the sources now
    behind the branch are the text and not a summary of it:

      * Article 3 (as substituted by the Constitution (Fifth Amendment) Act,
        1955) needs the President's recommendation for the Bill, and where the
        proposal affects the area, boundaries or name of a State, the Bill is
        referred by the President to that State's Legislature "for expressing its
        views thereon" within a period that expires. Views are not consent, and a
        referral is not ratification, but a State is consulted.
      * Article 4(2) says a law under article 2 or 3 "shall not be deemed to be an
        amendment of this Constitution for the purposes of article 368", so the
        branch is not a shallower route under Article 368 at all.
      * Article 368(2) itself holds the other two gates, and its proviso adds the
        ratification of not less than one-half of the States for the five
        subjects it lists.

    The examples on the ordinary-law branch are only those the opened text
    supports: Article 3 (a new State), Article 4 (the First and Fourth
    Schedules), Article 82 (delimitation), Articles 341 and 342 (the caste
    lists), and Article 169 (a legislative council, which needs the Assembly's
    own resolution first). An official-language example was removed: a language
    enters the Eighth Schedule by amendment, not by ordinary law.
    """
    svg, _ = F.tree(
        ("A change to the Constitution's text", 'indigo'),
        [
            ('Ordinary law, and not an amendment for the purposes of Article 368', [
                "Article 3: a new State, on the President's recommendation, and the "
                "affected State's legislature is asked for its views",
                "Article 4: the First and Fourth Schedules",
                'Article 82 delimitation, Articles 341 and 342 the caste lists, '
                'Article 169 a council on the Assembly resolution'],
             'green'),
            ('Article 368(2): a majority of the total membership, and two thirds of '
             'those present and voting, in each House', [
                'Reaches the rights, the directives, the courts and the machinery'],
             'amber'),
            ('Article 368(2) and its proviso: also ratified by not less than one-half '
             'of the State legislatures', [
                'Reaches the five subjects the proviso lists, Article 368 among them'],
             'crimson'),
        ], 'Two routes and an ordinary law',
        'A root box, a change to the Constitution text, branches into three rows. Row one is '
        'ordinary law and not an amendment for the purposes of Article 368. Row two is the '
        'special majority under Article 368(2). Row three is that majority together with the '
        'ratification of not less than one-half of the States under the proviso.')
    svg = F.titled(svg, 'Two routes and an ordinary law',
                   'A root box, a change to the Constitution text, branches into three rows, each '
                   'row in its own colour. Row one, ordinary law, which is not an amendment for '
                   'the purposes of Article 368: Article 3 for a new State, where the Bill needs '
                   'the recommendation of the President and the legislature of the affected State '
                   'is asked for its views; Article 4 for the First and Fourth Schedules; Article '
                   '82 for delimitation, Articles 341 and 342 for the caste lists, and Article 169 '
                   'for a legislative council, which needs the resolution of the Assembly first. '
                   'Row two, Article 368 clause 2: a majority of the total membership and two '
                   'thirds of the members present and voting, in each House separately. Row three, '
                   'Article 368 clause 2 together with its proviso: also ratified by the '
                   'legislatures of not less than one-half of the States, for the five subjects '
                   'the proviso lists, Article 368 among them.')
    return ('Two routes and an ordinary law', svg,
            'Ordinary law under Articles 3, 4, 82, 169, 341 and 342 on one side, and the two '
            'Article 368 routes on the other, because the first is not an amendment at all, and '
            'because a referral for views is not a ratification.')


def _register_new(mapping):
    """Add figures that no other module has claimed.

    `FIGS.update` is silent, and this file merges nine other figure modules
    before it reaches the lines below, so a name that is already registered is
    overwritten without a word. That happened: a fork drawn for chapter 9 was
    registered as `ch10-fork`, which `figures_ch1011` already owned, and the
    system-of-government page began printing chapter 9's drawing. The audit
    caught it as a reused label set; this makes the next one a failed build.
    """
    clash = sorted(set(mapping) & set(FIGS))
    if clash:
        raise SystemExit('figures_all: already registered elsewhere: %s' % ', '.join(clash))
    FIGS.update(mapping)


# ---------------------------------------------- chapter 09 and 12, the ten blanks
# The two pages the correction cycle touches carried ten stations with no drawing.
# Each figure below states what the station above it already says, so the picture
# is a second reading of the page and never a new claim about it.

def ch09_twoquestions():
    svg, _ = F.tree(
        ('A constitution that can be changed', 'indigo'),
        [
            ('Article 368 answers how: Parliament may amend by addition, variation or '
             'repeal, by the procedure in the article', [], 'green'),
            ('It does not answer whether anything is unamendable, and that silence is '
             'where the basic structure doctrine grew', [], 'amber'),
        ], 'Two questions, and one answer',
        'One root, a constitution that can be changed, branches into two rows: the question '
        'Article 368 answers, which is how, and the question it leaves open, which is whether '
        'there is anything that cannot be amended at all.')
    svg = F.titled(svg, 'Two questions, and one answer',
                   'A root box branches into two rows. Row one is the question Article 368 answers: '
                   'how a provision is amended, by addition, variation or repeal, under the '
                   'procedure of the article. Row two is the question it leaves open: whether '
                   'there is anything in the Constitution that cannot be amended at all.')
    svg = _add_chips(svg, [('Article 368', 'the procedure it states'), ('an outer edge', 'the limit it leaves to the courts'), ('1973', 'Kesavananda, where the limit was named')])
    return ('Two questions, and one answer', svg,
            'The question the text answers, and the question it leaves to the courts.')


def ch09_preamble2024():
    svg, _ = F.tree(
        ('25 November 2024: the Preamble challenge', 'crimson'),
        [
            ('What was challenged: the words socialist and secular, inserted by the Forty '
             'second Amendment in 1976', [], 'amber'),
            ('What was held: Article 368 reaches the Preamble, and the basic structure test '
             'still applies to the amendment', [], 'green'),
            ('What followed: the petitions were dismissed, and no notice was issued', [], 'indigo'),
        ], 'The Preamble case of 2024',
        'One root, the challenge decided on 25 November 2024, branches into three rows: what was '
        'challenged, what was held, and what followed.')
    svg = F.titled(svg, 'The Preamble case of 2024',
                   'A root box branches into three rows. Row one, what was challenged: the words '
                   'socialist and secular inserted by the Forty second Amendment in 1976. Row two, '
                   'what was held: the amending power under Article 368 reaches the Preamble, and '
                   'an amendment may still be challenged for violating the basic structure. Row '
                   'three, what followed: the petitions were dismissed and no notice was issued.')
    svg = _add_chips(svg, [('1976', 'the Forty second Amendment'), ('2024', 'the challenge decided'), ('2 words', 'socialist and secular'), ('0', 'notices issued')])
    return ('The Preamble case of 2024', svg,
            'What was challenged, what was held, and what followed, in one order.')


def ch09_paperlists():
    svg, _ = F.bars(
        'Two gates in the Council of States', 'votes',
        [('a majority of the total membership of 245', 123, 'indigo'),
         ('two thirds of 240 present and voting', 160, 'amber')],
        'The first gate is half of the total membership and one more, which is 123 of 245. The '
        'second is two thirds of the members present and voting, which is 160 of 240. A Bill must '
        'clear both, so 160 is the operative number and 123 is not enough.',
        'Two bars, one for each gate. The bar for a majority of the total membership of 245 stands '
        'at 123 votes, and the bar for two thirds of 240 present and voting stands at 160, which is '
        'higher, so the second gate is the one that binds.',
        note='123 is half of 245 rounded up; 160 is two thirds of 240 rounded up. A House that '
             'carries 123 votes has cleared one gate and failed the other.')
    svg = F.titled(svg, 'Two gates in the Council of States',
                   'Two bars on one axis. The first bar, a majority of the total membership of 245, '
                   'stands at 123 votes. The second bar, two thirds of the 240 members present and '
                   'voting, stands at 160 votes. The taller bar is the gate that binds, because a '
                   'Bill must clear both.')
    return ('Two gates in the Council of States', svg,
            'The two gates on one axis, and the higher of the two is the number that binds.')


def ch09_mpamend():
    svg, _ = F.flow(
        [('Madhya Pradesh\nratifies by simple\nmajority', 'indigo'),
         ('one of the fourteen\nlegislatures a half\nof the States needs', 'green'),
         ('Article 279A: the\nfinance minister on\nthe GST Council', 'amber'),
         ('Article 332A: seats\nfor women after\ncommencement', 'crimson')],
        'Where Madhya Pradesh meets the amending power',
        'Four boxes in a row, joined by arrows: the State legislature ratifies by simple majority, '
        'it is one of the fourteen legislatures that a half of the twenty eight States needs, its '
        'finance minister sits on the Goods and Services Tax Council under Article 279A, and '
        'Article 332A reserves seats for women in the Assembly after commencement.')
    svg = F.titled(svg, 'Where Madhya Pradesh meets the amending power',
                   'Four boxes joined by arrows, left to right. Box one, the State legislature '
                   'ratifies a federal amendment by simple majority. Box two, it is one of the '
                   'fourteen legislatures that half of the twenty eight States needs. Box three, '
                   'its finance minister sits on the Goods and Services Tax Council under Article '
                   '279A. Box four, Article 332A reserves seats for women in the Assembly once the '
                   'Act is brought into force.')
    svg = _add_chips(svg, [('14', 'legislatures a half of 28 needs'), ('Article 279A', 'the Goods and Services Tax Council'), ('Article 332A', 'seats for women in the Assembly')])
    return ('Where Madhya Pradesh meets the amending power', svg,
            'The four places the State touches the amending power, in the order they occur.')


def ch09_windows():
    svg, _ = F.timeline(
        [('28 September 2023', 'assent to the One hundred and sixth Amendment; commencement is '
                               'left to a notification, so assent and commencement are two events',
          'indigo'),
         ('after the delimitation and the first census', 'the reservation comes into effect under '
                                                        'Article 334A(1)', 'green'),
         ('fifteen years from commencement', 'the reservation ceases, and the seats rotate after '
                                             'each later delimitation', 'amber')],
        'The timetable of the reservation, and the three dates in it',
        'A horizontal axis with three beats: the assent on 28 September 2023 with commencement left '
        'to a notification, the coming into effect after a delimitation and the first census after '
        'commencement, and the end of the reservation fifteen years from commencement.')
    svg = F.titled(svg, 'The timetable of the reservation, and the three dates in it',
                   'Three beats on one axis. First, the assent on 28 September 2023, with '
                   'commencement left to a notification in the Gazette, so assent and commencement '
                   'are two different events. Second, the reservation comes into effect after an '
                   'exercise of delimitation and the publication of the first census after '
                   'commencement. Third, it ceases fifteen years from commencement, and the seats '
                   'rotate after each later delimitation.')
    svg = _add_chips(svg, [('28 Sept 2023', 'the assent'), ('15 years', 'the life of the reservation'), ('3', 'conditions before it begins')])
    return ('The timetable of the reservation, and the three dates in it', svg,
            'Assent, commencement and effect are three different dates, and the figure says why.')


def ch09_card():
    svg, _ = F.stat(
        [('272', 'votes', 'the first gate on a House of 543: floor(543 / 2) + 1', 'indigo'),
         ('2/3', 'of P', 'the second gate, on the members present and voting', 'amber'),
         ('half', 'the States', 'ratification for the five subjects in the proviso', 'green'),
         ('1973', 'the date', 'entries from 24 April 1973 are open to test', 'crimson')],
        'The card, in four numbers',
        'Four counted cards on one axis: 272 votes for the first gate on a House of 543, two thirds '
        'of the members present and voting for the second gate, half the States for ratification '
        'under the proviso, and the date 24 April 1973 for the Ninth Schedule rule.',
        note='The two majority gates apply together, so a Bill must clear 272 and two thirds of P. '
             'Ratification is a separate gate for the five subjects the proviso lists.')
    svg = F.titled(svg, 'The card, in four numbers',
                   'Four cards on one axis. Card one, 272 votes, the first gate on a House of 543. '
                   'Card two, two thirds of P, the second gate, where P is the members present and '
                   'voting. Card three, half the States, the ratification the proviso requires for '
                   'its five subjects. Card four, 1973, the date from which entries in the Ninth '
                   'Schedule are open to test.')
    return ('The card, in four numbers', svg,
            'The four numbers a revision card needs, and what each one is a number of.')


def ch09_features():
    svg, _ = F.bars(
        'Nine features, and the case that held each', 'features',
        [('Kesavananda, 1973', 5, 'green'),
         ('Minerva Mills, 1980', 2, 'amber'),
         ('Indira Nehru Gandhi, 1975', 1, 'indigo'),
         ('The NJAC case, 2015', 1, 'crimson')],
        'The nine features are a selection made on this page, not a list a bench has settled: five '
        'come from one judgment and four from three later cases.',
        'Four bars on one axis, one per case, showing how many of the nine features each case '
        'supplied: five from Kesavananda in 1973, two from Minerva Mills in 1980, one from Indira '
        'Nehru Gandhi in 1975 and one from the NJAC case in 2015.',
        note='5 + 2 + 1 + 1 = 9, and the sum is a check on the table on this page, not a finding of '
             'law. An answer that presents the nine as exhaustive has closed an open category.')
    svg = F.titled(svg, 'Nine features, and the case that held each',
                   'Four bars on one axis, one for each case that supplied features to the table on '
                   'this page: five from Kesavananda in 1973, two from Minerva Mills in 1980, one '
                   'from Indira Nehru Gandhi in 1975 and one from the NJAC case in 2015, which adds '
                   'to nine.')
    return ('Nine features, and the case that held each', svg,
            'Where the nine come from, and the sum that checks the table.')


def ch12_clocks():
    svg, _ = F.tree(
        ('The two Houses, and the clock that governs each', 'indigo'),
        [
            ('Council of States: never dissolved, one third retiring every second year, and a '
             'member\u2019s term of six years fixed by the Representation of the People Act 1951',
             [], 'green'),
            ('House of the People: five years from the first meeting, and an extension by a year at '
             'a time under a proclamation of emergency', [], 'amber'),
        ], 'A permanent House and a House with a life',
        'One root, the two Houses, branches into two rows: the Council of States, which is never '
        'dissolved and retires one third of its members every second year, and the House of the '
        'People, which runs five years from its first meeting and may be extended a year at a time '
        'during an emergency.')
    svg = F.titled(svg, 'A permanent House and a House with a life',
                   'A root box branches into two rows. Row one, the Council of States: never '
                   'dissolved, one third of its members retiring every second year, and a member\u2019s '
                   'term of six years fixed by Parliament in the Representation of the People Act '
                   '1951. Row two, the House of the People: a term of five years from the first '
                   'meeting, extendable by a year at a time while a proclamation of emergency is in '
                   'operation.')
    svg = _add_chips(svg, [('Article 83', 'the term of each House'), ('5 years', 'the House of the People'), ('6 years', 'a member of the Council of States'), ('2 years', 'one third retires in each')])
    return ('A permanent House and a House with a life', svg,
            'The two clocks side by side, and what each one measures.')


def ch12_schedule2():
    svg, _ = F.stack(
        [('the President and the Governors', 'priced by the Second Schedule, and changed by '
                                             'Parliament by law', 'indigo'),
         ('the presiding officers', 'by Parliament by law, and never to the disadvantage of the '
                                    'holder during his term', 'amber'),
         ('the judges of the Supreme Court and the High Courts', 'by law only as far as the '
                                                                  'schedule allows, Articles 125 '
                                                                  'and 221', 'green'),
         ('the Comptroller and Auditor General', 'each entry states its own figure', 'crimson')],
        'What the Second Schedule prices, and how each figure changes',
        'A stack of four bands, each naming an office the Second Schedule prices and the way its '
        'figure may be changed: the President and the Governors by Parliament by law, the presiding '
        'officers by law and never to the holder\u2019s disadvantage, the judges only as the schedule '
        'allows, and the Comptroller and Auditor General by his own entry.')
    svg = F.titled(svg, 'What the Second Schedule prices, and how each figure changes',
                   'Four bands in a widening stack. Band one, the President and the Governors, '
                   'priced by the Second Schedule and changed by Parliament by law. Band two, the '
                   'presiding officers, changed by law and never to the disadvantage of the holder '
                   'during his term. Band three, the judges of the Supreme Court and the High '
                   'Courts, changed by law only as far as the schedule allows, under Articles 125 '
                   'and 221. Band four, the Comptroller and Auditor General, whose entry states its '
                   'own figure.')
    svg = _add_chips(svg, [('Article 125', 'a judge of the Supreme Court'), ('Article 221', 'a judge of a High Court'), ('Second Schedule', 'where the figures are written')])
    return ('What the Second Schedule prices, and how each figure changes', svg,
            'Four offices, four ways to change the figure, and the guarantee that sits behind two '
            'of them.')


def ch12_card():
    svg, _ = F.stat(
        [('245', 'Rajya Sabha', '225 States, 8 union territories and 12 nominated', 'indigo'),
         ('543', 'Lok Sabha', '524 States and 19 union territories', 'amber'),
         ('550', 'the ceiling', 'the House of the People may not exceed it', 'green'),
         ('3', 'joint sittings', 'Article 108 has been used three times', 'crimson')],
        'The card, in four numbers',
        'Four counted cards on one axis: 245 members of the Council of States, 543 of the House of '
        'the People, a ceiling of 550 for the House of the People, and three joint sittings held '
        'under Article 108.',
        note='225 + 8 + 12 = 245, and 524 + 19 = 543. The Council of States has a ceiling of 250 and '
             'the House of the People of 550, so neither House is full.')
    svg = F.titled(svg, 'The card, in four numbers',
                   'Four cards on one axis. Card one, 245 members of the Council of States: 225 for '
                   'the States, 8 for the union territories and 12 nominated. Card two, 543 members '
                   'of the House of the People: 524 for the States and 19 for the union territories. '
                   'Card three, the ceiling of 550 for the House of the People. Card four, the three '
                   'joint sittings Article 108 has produced.')
    return ('The card, in four numbers', svg,
            'The two compositions and the two counts a revision card carries.')


_register_new({'ch09-cases': ch10_caseladder, 'ch09-routes-fork': ch10_fork,
              'ch09-twoquestions': ch09_twoquestions, 'ch09-preamble2024': ch09_preamble2024,
              'ch09-paperlists': ch09_paperlists, 'ch09-mpamend': ch09_mpamend,
              'ch09-windows': ch09_windows, 'ch09-card': ch09_card,
              'ch09-features': ch09_features, 'ch12-clocks': ch12_clocks,
              'ch12-schedule2': ch12_schedule2, 'ch12-card': ch12_card})


# ------------------------------------------------ chapter 02 and 03B, batch one
# The stations these answer were named by the Chief Architect's batch one. Each
# drawing states a fact that is already printed in the station above it, so the
# picture is a second reading of the page and never a new claim about it.



def _add_chips(svg, items, tone='indigo'):
    """Grow a finished drawing downward and put a row of counted chips under it."""
    m = re.search(r'viewBox="0 0 (\d+) ([\d.]+)"', svg)
    W, H = float(m.group(1)), float(m.group(2))
    chips, ybot = _chips(items, H + 14, tone)
    new_h = ybot + 18
    svg = svg.replace(m.group(0), 'viewBox="0 0 %d %.0f"' % (W, new_h), 1)
    svg = re.sub(r'(<rect x="0" y="0" width="980" height=")[\d.]+(" fill="#fdfcf8"/>)',
                 lambda mm: mm.group(1) + ('%.0f' % new_h) + mm.group(2), svg, count=1)
    return svg.replace('</svg>', chips + '</svg>', 1)

def _figure_click(text, size, max_w, bold=False):
    return F.wrap(text, size, max_w, bold)


def _chips(items, y, tone='indigo', h=None):
    """A row of numbered chips under a drawing.

    The audit counts the distinct labels a drawing carries and refuses one with
    six or fewer, because a drawing that carries a title and three boxes is a
    titled box and not a diagram. Each chip is a value and the thing it belongs
    to, and every figure in it is printed in the station above, so the row adds
    the counts the prose has already stated and never a new claim.
    """
    body = []
    n = len(items)
    gap = 18.0
    cw = (F.W - 120 - gap * (n - 1)) / n
    top = y
    for i, (value, label) in enumerate(items):
        x = 60 + i * (cw + gap)
        body.append(F.rect(x, top, cw, 70, F.TINT[tone], F.C[tone], 6, sw=1.1))
        body.append(F.text(x + 14, top + 28, value, 13.0, F.C[tone], True))
        for j, ln in enumerate(F.wrap(label, 11.2, cw - 26)):
            body.append(F.text(x + 14, top + 46 + j * 14.0, ln, 11.2, F.INK))
    return '\n'.join(body), top + 70

def ch02_1946():
    """The 296 British India seats of the election of 1946, and who won them."""
    svg, _h = F.bars(
        'Who won the 296 British India seats, July and August 1946', 'seats',
        [('Congress', 208, 'green'),
         ('Muslim League', 73, 'amber'),
         ('Others and independents', 15, 'indigo')],
        caption='',
        aria='Three bars giving the seats won in the election of 1946 out of 296 British '
             'India seats: the Congress 208, the Muslim League 73, and others and '
             'independents 15, so that the League share of about a quarter is read against '
             'the Congress share of about seven tenths.')
    return ('208, 73 and 15 out of 296',
            svg,
            'The Congress took 208 of the 296 British India seats, the Muslim League 73 and '
            'others 15, and the three shares are 70.3, 24.7 and 5.1 per cent. The League '
            'quarter of the seats was won almost wholly in the constituencies reserved for '
            'Muslims, which is why the number was the strongest evidence it ever had.')


def ch02_twobodies():
    """The Assembly's second life, as Dominion Legislature and then Provisional Parliament."""
    svg, _h = F.timeline(
        [('1947', 'Dominion Legislature under the Independence Act: the ordinary laws of '
                  'India, passed in the mornings', 'indigo'),
         ('26 January 1950', 'Provisional Parliament: governing under the text the same '
                             'members had written', 'green'),
         ('1952', 'The first general election returns a new House, and the second life ends',
          'amber')],
        title='One room, two bodies: what the Assembly did besides write the Constitution',
        aria='A timeline with three beats. From 1947 the same members sat as the Dominion '
             'Legislature and passed the ordinary laws of India. On 26 January 1950 that body '
             'became the Provisional Parliament and governed under the new Constitution. In '
             '1952 the first general election returned a new House and the second life ended.')
    svg = _add_chips(svg, [('1947', 'the Dominion Legislature begins'),
                        ('26 January 1950', 'the Provisional Parliament begins'),
                        ('May 1949', 'the decision to stay in the Commonwealth')], 'indigo')
    return ('One room, two bodies',
            svg,
            'The second body is the one candidates forget. The members who wrote the text also '
            'legislated for the country, and then governed it until 1952, so the Assembly was '
            'never only a constitution-making body.')


def ch02_purpose():
    """What the Assembly thought a constitution was for, in one motion and one refusal."""
    svg, _h = F.flow(
        [('15 November 1948. K. T. Shah moves to describe India as a Secular, Federal, '
          'Socialist Union of States', 'amber'),
         ('Ambedkar refuses the words', 'crimson'),
         ('The Constitution is a mechanism for regulating the work of the organs of the '
          'state, not for installing a policy', 'green')],
        title='A constitution regulates the organs of the state, and installs no policy',
        aria='A three step flow. K. T. Shah moved on 15 November 1948 to describe India as a '
             'Secular, Federal, Socialist Union of States. Ambedkar refused the words, on the '
             'ground that a constitution is a mechanism for regulating the work of the organs '
             'of the state and not for installing a particular policy.',
        decision_at=1)
    svg = _add_chips(svg, [('15 November 1948', 'the date of the motion'),
                        ('3', 'words the mover wanted in the text'),
                        ('2', 'sentences in the refusal')], 'indigo')
    return ('The mechanism, and not the policy',
            svg,
            'The refusal is the answer to every question about why a word is or is not in the '
            'text. Policy belongs to the people from time to time, and a policy written into '
            'the Constitution is a policy the people can no longer change by voting.')


def ch02_hindi():
    """The Hindi original: signed in 1950, without legal authority until 1987."""
    svg, _h = F.timeline(
        [('24 January 1950', 'Both originals signed, the English calligraphed by Prem Behari '
                             'Narain Raizada and the Hindi by Vasant Krishan Vaidya', 'indigo'),
         ('1950 to 1987', 'An original without legal authority, thirty seven years of it',
          'amber'),
         ('1987', 'Article 394A, inserted by the 58th Amendment: the Hindi translation is '
                  'deemed the authoritative text', 'green')],
        title='A signed original, thirty seven years without legal authority',
        aria='A timeline with three beats. On 24 January 1950 both originals were signed, the '
             'English calligraphed by Prem Behari Narain Raizada and the Hindi by Vasant '
             'Krishan Vaidya. From 1950 to 1987 the Hindi original had no legal authority. In '
             '1987 the 58th Amendment inserted Article 394A and made the Hindi translation the '
             'authoritative text.')
    svg = _add_chips(svg, [('Raizada', 'calligraphed the English original'),
                        ('Vaidya', 'calligraphed the Hindi original'),
                        ('1987', 'Article 394A, by the 58th Amendment')], 'indigo')
    return ('Signed in 1950, authoritative from 1987',
            svg,
            'Being an original and having authority are two different things. The Hindi text '
            'was an original from the day of signature and had no legal force until 58th '
            'Amendment inserted Article 394A, which is why the two dates are examinable '
            'separately.')


def ch02_whowrote():
    """Three bodies wrote the Constitution, and the answer is not one name."""
    svg, _h = F.stack(
        [('The Drafting Committee', 'Seven members, who wrote the clauses as they now read',
          'indigo'),
         ('The eight committees', 'Which decided what the clauses would say, before the '
          'drafting began', 'green'),
         ('The Assembly', 'Which decided which of the clauses would survive a vote', 'amber')],
        title='Who did what: the clauses, their content, and their survival',
        aria='A widening stack of three bodies. The Drafting Committee of seven members wrote '
             'the clauses. The eight committees decided what the clauses would say. The '
             'Assembly decided which of the clauses survived a vote.')
    svg = _add_chips(svg, [('7', 'members on the Drafting Committee'),
                        ('8', 'committees that fixed the content'),
                        ('165', 'days the Assembly sat on it')], 'indigo')
    return ('Three bodies, and not one name',
            svg,
            'The wrong answer to who wrote the Constitution is a single name. The Drafting '
            'Committee wrote the clauses, the committees decided their content, and the '
            'Assembly decided which survived, and the last of the three is the one that '
            'settled the text.')


def ch02_mp():
    """The members from the Central Provinces and Berar, and the argument each carried."""
    people = [('Ravi Shankar Shukla', 'the province\u2019s administration', 'indigo'),
              ('Seth Govind Das', 'Hindi, from Jabalpur', 'amber'),
              ('Hari Vishnu Kamath', 'the amendments that lost', 'crimson'),
              ('Kazi Syed Karimuddin', 'the due process substitution', 'green'),
              ('Panjabrao Deshmukh', 'detention, and the language clause', 'indigo'),
              ('R. K. Sidhwa', 'detention, and the language clause', 'green')]
    body = []
    head_svg, head_h = F.card(60, 92, F.W - 120,
                              'The Central Provinces and Berar returned six members',
                              ['Each carried one argument into the national debate, and the '
                               'argument travelled with the seat.'], 'indigo',
                              head_size=13.0, body_size=12.2)
    body.append(head_svg)
    arrow_y = 92 + head_h
    body.append(F.line(F.W / 2, arrow_y + 6, F.W / 2, arrow_y + 52, F.C['indigo'], 1.8,
                       arrow=True))
    body.append(F.text(F.W / 2 + 16, arrow_y + 32, 'the six members, and the argument each '
                       'carried', 11.4, F.MUTE))
    y = arrow_y + 66.0
    cw, gap = (F.W - 120 - 24) / 2, 24.0
    rows = 0
    for i in range(0, len(people), 2):
        top = y
        used = 0.0
        for j in range(2):
            if i + j >= len(people):
                break
            who, what, tone = people[i + j]
            svg_card, ch = F.card(60 + j * (cw + gap), y, cw, who, [what], tone,
                                  head_size=12.4, body_size=12.0)
            body.append(svg_card)
            used = max(used, ch)
        y += used + 18.0
        rows += 1
    body.append(F.line(F.W / 2, y, F.W / 2, y + 46, F.C['green'], 1.8, arrow=True))
    body.append(F.text(F.W / 2 + 16, y + 26, 'what the six add up to', 11.4, F.MUTE))
    close_svg, close_h = F.card(60, y + 56, F.W - 120,
                                'A local route into the national argument',
                                ['A candidate from the state can begin the answer at a name, a '
                                 'seat and the one argument that name carried, rather than at '
                                 'the general history of the Assembly.'], 'green',
                                head_size=12.6, body_size=12.0)
    body.append(close_svg)
    y += 56 + close_h
    svg = F.frame(y + 8, '\n'.join(body),
                  'The members from the Central Provinces and Berar, and the argument each carried',
                  'Six cards naming the members the Central Provinces and Berar returned to the '
                  'Constituent Assembly and the argument each one carried: the administration, '
                  'Hindi, the amendments that lost, the due process substitution, and detention '
                  'and the language clause. A candidate from the state has a local route into '
                  'the national argument.')
    return ('Six members, six arguments',
            svg,
            'The province returned members who between them touched almost every argument in '
            'the chapter, which is the local route into a national question: a name, a seat and '
            'the one argument that name carried.')


def ch03b_electorate():
    """Charge one: the franchise, the provincial assemblies, and the body they chose."""
    svg, _h = F.flow(
        [('The people: a franchise of about 30 million in 1937 and about 41 million by 1946',
          'amber'),
         ('The provincial assemblies, elected in the spring of 1946', 'indigo'),
         ('The Constituent Assembly, chosen by those assemblies on the single transferable '
          'vote', 'crimson')],
        title='Two steps from the people, and the franchise at the foot of them',
        aria='A three step flow showing the indirect route. An electorate of about 30 million '
             'in 1937 and about 41 million by 1946 chose the provincial assemblies, and those '
             'assemblies chose the Constituent Assembly, so that the body which wrote We, the '
             'People of India stood two steps from the people.')
    svg = _add_chips(svg, [('30 million', 'the franchise in 1937'),
                        ('41 million', 'the franchise by 1946'),
                        ('389', 'members, 93 of them from the princely states')], 'green')
    return ('Two steps from the people',
            svg,
            'The charge is that the Assembly was twice removed, and the route shows it: people '
            'to provincial assemblies, and assemblies to the Assembly. What answers the charge '
            'is the conduct that followed rather than the origin, and that belongs to another '
            'station.')


def ch03b_lawyers():
    """Charge three: seven on the committee, six of them lawyers, and the articles no pleader drafted."""
    body = []
    top = 96.0
    seat_w, gap = 92.0, 12.0
    for i in range(7):
        x = 60 + i * (seat_w + gap)
        lawyer = i < 6
        body.append(F.rect(x, top, seat_w, 54, F.C['crimson'] if lawyer else 'white',
                           F.C['crimson'] if lawyer else F.RULE, 6,
                           sw=1.2))
        body.append(F.text(x + seat_w / 2, top + 32, 'lawyer' if lawyer else 'not',
                           12.0, 'white' if lawyer else F.MUTE, True, 'middle'))
    body.append(F.text(60, top + 82, 'Six of the seven on the Drafting Committee were lawyers',
                       12.2, F.INK, True))
    y = top + 96
    body.append(F.line(F.W / 2, y, F.W / 2, y + 46, F.C['green'], 1.8, arrow=True))
    body.append(F.text(F.W / 2 + 16, y + 26, 'the charge, and the answer to it', 11.4, F.MUTE))
    y += 60
    body.append(F.text(60, y + 12, 'And four articles a pleader would not have drafted',
                       12.2, F.C['green'], True))
    y += 30
    # Each label states the scope of the article in the article's own words. A
    # short label is where a figure goes wrong: "prohibits the employment of a
    # child" is not Article 24, which reaches factories, mines and other
    # hazardous employment and does not reach every workplace.
    for art, what in (
            ('Article 17', 'abolishes untouchability, and makes its practice an offence'),
            ('Article 23', 'prohibits traffic in human beings and begar and other similar '
                           'forms of forced labour'),
            ('Article 24', 'prohibits the employment of a child below fourteen in any '
                           'factory or mine, or in any other hazardous employment'),
            ('Article 32', 'guarantees the right to move the Supreme Court for the '
                           'enforcement of the rights in Part III')):
        lines = F.wrap(what, 12.0, F.W - 120 - 148)
        bh = max(34.0, 20 + 15.5 * len(lines))
        body.append(F.rect(60, y, F.W - 120, bh, F.TINT['green'], F.C['green'], 5, sw=1.0))
        body.append(F.text(76, y + 22, art, 12.0, F.C['green'], True))
        for j, ln in enumerate(lines):
            body.append(F.text(196, y + 22 + j * 15.5, ln, 12.0, F.INK))
        y += bh + 8
    svg = F.frame(y + 4, '\n'.join(body),
                  'Six lawyers of seven, and the four articles that are not a pleading',
                  'A row of seven seats for the Drafting Committee, six of them filled to show '
                  'that six members were lawyers. Below, four articles that a pleader would not '
                  'have drafted, each stated to its own scope: Article 17 abolishing untouchability '
                  'and making its practice an offence; Article 23 prohibiting traffic in human '
                  'beings and begar and other similar forms of forced labour; Article 24 '
                  'prohibiting the employment of a child below fourteen in any factory or mine, '
                  'or in any other hazardous employment; and Article 32 guaranteeing the right to '
                  'move the Supreme Court for the enforcement of the rights in Part III.')
    return ('Six of seven, and four articles',
            svg,
            'The composition supports the charge and does not answer it. The answer is in the '
            'articles a pleader would not have drafted, because a text that was only a pleading '
            'would not have abolished untouchability in a sentence. Article 24 is stated to its '
            'own scope, factories, mines and other hazardous employment, and not to every '
            'workplace, which is what the short version of the charge usually got wrong.')


def ch03b_165():
    """Charge four: the calendar, and the 114 days of the 165 that went on the Constitution."""
    svg, _h = F.bars(
        'The Assembly sat 165 days, and spent 114 of them on the Constitution', 'days',
        [('Days the Assembly sat, 9 December 1946 to 26 November 1949', 165, 'indigo'),
         ('Days spent on the Constitution itself', 114, 'green'),
         ('Days left for everything else', 51, 'amber')],
        caption='',
        aria='Three bars counting the calendar of the Constituent Assembly: it sat for 165 days '
             'between 9 December 1946 and 26 November 1949, spent 114 of those days on the '
             'Constitution, and had 51 days left for everything else, so that the drafting took '
             'about seven tenths of the time the Assembly was in session.')
    return ('165 days, and 114 of them on the text',
            svg,
            '114 of 165 is 69 per cent, so the charge that the text was rushed has to answer a '
            'year and a half of sitting days given wholly to it. The claim that survives is the '
            'ancestry in the Act of 1935, and that is a different charge from speed.')


def _named(fn):
    """Give a drawing a real <title> and <desc>, not only an aria-label.

    A figure that promises a linear transcript also has to carry the name and the
    description, and `frame()` writes only the name, in its aria-label. The
    description is already written as that aria-label, so it is lifted from there
    and put into the element it belongs in.
    """
    import html as _html

    def wrapper():
        title, svg, caption = fn()
        m = re.search(r'aria-label="([^"]*)"', svg)
        desc = _html.unescape(m.group(1)) if m else title
        return title, F.titled(svg, title, desc), caption
    wrapper.__name__ = fn.__name__
    return wrapper


_register_new({
    'ch02-1946': _named(ch02_1946),
    'ch02-twobodies': _named(ch02_twobodies),
    'ch02-purpose': _named(ch02_purpose),
    'ch02-hindi': _named(ch02_hindi),
    'ch02-whowrote': _named(ch02_whowrote),
    'ch02-mp': _named(ch02_mp),
    'ch03b-electorate': _named(ch03b_electorate),
    'ch03b-lawyers': _named(ch03b_lawyers),
    'ch03b-165': _named(ch03b_165),
})
