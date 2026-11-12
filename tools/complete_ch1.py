#!/usr/bin/env python3
"""SPENT, 26 October 2026. the card patcher was written against the pre-split section ids
(s1-2, s1-3 and so on) and has already been applied. The chapter was recut into three parts
and those ids are now aliases, so this script is kept as a record of what it did and not as
a tool. The old to new map is polity/work/01/36-section-map.csv.
"""
"""Write the revision cards and the category tables into chapter 1.

Run once. It inserts:
  * one card after each Act section, in both halves;
  * a revision set of the six categories at the close of 1A;
  * the Crown phase category section, 1.18B, with its revision table.

Idempotent: a card carries data-card="<section id>" and is never written twice.
"""
import os
import re
import sys

if not os.path.exists('polity/book/src/01b-company-rule.html'):
    sys.exit('run this from the repository root, and note that it is spent: see the header')

BASE = 'polity/book/src/'
A = BASE + '01a-historical-background.html'
B = BASE + '01b-crown-rule.html'

# ----------------------------------------------------------------- the cards
CARDS = {
    's1-2': dict(
        name='Regulating Act, 1773',
        why='The famine of 1770, a Company asking Parliament for a loan, and a body of '
            'merchants holding the revenue of Bengal.',
        moved='Sovereignty, administration, the central legislature and the courts. Trade was '
              'left alone, which is the green tick of the Act.',
        math='Five voters: the Governor-General and four councillors. A majority is three, so '
             'he needs two of the four with him.',
        gain='Parliament, which now receives reports; and the Governor-General, who exists at '
             'all because of this Act.',
        loss='The Court of Directors, whose correspondence is now read in Westminster; and the '
             'Governor of Bengal, who becomes a subordinate office.',
        open='The council can outvote him on any question, and the Supreme Court can cite him '
             'for acts done in his official capacity.',
        verdict='Created the office and gave it four colleagues, any three of whom could '
                'outvote him.',
        exam='The council of four, the Supreme Court of 1774, and the fact that the '
             'Governor-General had no veto until 1786.'),
    's1-3': dict(
        name='Amending Act, 1781, the Act of Settlement',
        why='The Supreme Court issued writs against the Governor-General and Council, and the '
            'Nandakumar trial convinced the Company that the court would break the '
            'administration.',
        moved='The courts, revenue and the definition of sovereignty. Nothing else.',
        math='None. The Act moves jurisdiction, not seats.',
        gain='The executive, which is now shielded in its revenue and its official acts.',
        loss='The Supreme Court, whose jurisdiction is pushed back to Calcutta and to private '
             'persons.',
        open='The personal law of the defendant is applied, which is the first legal '
             'recognition of a plural society, and the exemption of the state from its own '
             'courts survives to 1950.',
        verdict='Told the Supreme Court that revenue and the government’s official acts were '
                'not its business.',
        exam='Three petitions of 1 February 1781, the exclusion of revenue and official acts, '
             'appeals to the Governor-General in Council, and the defendant’s personal law.'),
    's1-4': dict(
        name='Pitt’s India Act, 1784',
        why='Fox’s India Bill had been defeated, and Parliament wanted political control '
            'without taking on the administration of India.',
        moved='Control in London and the size of the Governor-General’s council. The '
              'legislature and the trade stand still.',
        math='The council goes from four to three. With four voters, one ally produces a tie, '
             'and the casting vote carries it. The number he must persuade falls from two to '
             'one.',
        gain='The Crown, through a Board of Control that directs political affairs.',
        loss='The Court of Proprietors, which loses its power to override the Directors.',
        open='The Board has no say in appointments, so a Governor-General can still be chosen '
             'by the Directors, and the Board and the Directors can disagree for seventy four '
             'years.',
        verdict='Split the Company in two, commerce to the Directors and politics to a Board '
                'chosen by the Crown.',
        exam='Board of Control of six, the loss of the Proprietors’ veto, and the arithmetic '
             'that made a majority of four easier than a majority of five.'),
    's1-5': dict(
        name='Act of 1786, and the Charter Act of 1793',
        why='Cornwallis refused the office unless he could override his council and command the '
            'army, and the charter fell due for renewal in 1793.',
        moved='Administration, the central legislature, control in London and revenue. The '
              'trade is renewed, not changed.',
        math='The dividend is fixed at ten per cent, the Board is paid from Indian revenues, '
             'and five hundred thousand pounds a year leaves for London out of the surplus.',
        gain='The Governor-General, who now has a permanent veto; and the British Treasury, '
             'which receives the tribute.',
        loss='The Governor-General’s council, which becomes advisory in practice; and the '
             'Company’s servants, whose private trade is further restricted while licensed '
             'country trade opens.',
        open='The veto is now part of an office that nobody in India can remove, and the home '
             'charges begin here.',
        verdict='Let one Governor-General override his own council, and made that override '
                'permanent in the office.',
        exam='Cornwallis’s two conditions, the ten per cent dividend, the half million pounds, '
             'and the Board paid out of India.'),
    's1-7': dict(
        name='Charter Act, 1813',
        why='The charter fell due, Napoleon had closed Europe to British trade, and the '
            'evangelical and utilitarian lobbies wanted a clause of their own.',
        moved='Trade, revenue, education and religion. The administration, the legislature and '
              'the courts are untouched.',
        math='One lakh rupees a year for Indian education, and the monopoly retained only for '
             'tea and for trade with China.',
        gain='British merchants outside the Company, and the missionaries.',
        loss='The Company, which loses its Indian monopoly, and Indian producers, who now face '
             'every British trader.',
        open='Crown sovereignty is asserted in words for the first time, and nothing is done '
             'about it for forty five years. The education clause produces the Anglicist and '
             'Orientalist quarrel of 1835.',
        verdict='Sold the Indian monopoly for a clause on missionaries and a lakh of rupees for '
                'education.',
        exam='1813 ends the monopoly in India but keeps tea and China, asserts sovereignty, and '
             'gives one lakh rupees. Statement questions on all three are common.'),
    's1-8': dict(
        name='Charter Act, 1833',
        why='Four presidencies legislated separately, the courts applied four bodies of law, '
            'and the charter fell due again.',
        moved='The central legislature, administration, trade and law. The provinces are '
              'damaged, not reformed: they lose the power to legislate.',
        math='One legislature for all British India, one Law Member added as a fourth member '
             'of council, and the Company’s commercial functions ended.',
        gain='The Governor-General of India, who now has all civil and military power, and '
             'Indians in law, through section 87.',
        loss='Bombay and Madras, which lose the power to make law; and the Company, which '
             'ceases to trade.',
        open='The Law Member sits without a vote except on legislation, and section 87 gives a '
             'right with no appointment behind it until 1863.',
        verdict='Gave India one government, one legislature and one law-maker, and said no '
                'office was closed by birth or religion.',
        exam='Bentinck the first Governor-General of India, Macaulay the first Law Member, '
             'section 87, and the abolition of provincial law-making.'),
    's1-9': dict(
        name='Charter Act, 1853',
        why='The charter fell due for the last time, the service was still recruited by '
            'patronage, and legislation was still a by-product of the executive.',
        moved='The central legislature and the service. Everything else is left as it stood.',
        math='Six legislative members are added to six executives, giving a council of twelve. '
             'The first examination is held in 1855, and the first Indian passes in 1863.',
        gain='The legislature, which now exists in its own right, and the meritorious '
             'candidate, in theory.',
        loss='The Directors, cut from twenty four to eighteen, with six named by the Crown.',
        open='The examination is held only in London, which makes it useless to most Indians '
             'and becomes a Congress demand in 1885. The Company’s twenty year term is dropped '
             'altogether.',
        verdict='Separated law-making from governing and opened the service to an examination '
                'held in London.',
        exam='The council of twelve, the separation of functions, the Directors cut to '
             'eighteen, and the examination of 1855 held in London.'),
    's1-10': dict(
        name='Government of India Act, 1858',
        why='The revolt of 1857 destroyed the Company’s moral authority, and Parliament had '
            'already decided that a corporation could not govern an empire.',
        moved='Sovereignty and control in London, completely. The administration in India is '
              'left standing, which is the most important fact about the Act.',
        math='One Secretary of State in the Cabinet, with a Council of India of fifteen. The '
             'Board of Control and the Court of Directors both disappear.',
        gain='The Crown, which now governs directly, and the Secretary of State, who is '
             'answerable to Parliament.',
        loss='The Company, which is dissolved after two hundred and fifty eight years.',
        open='The Governor-General becomes a Viceroy without any change of powers, and the '
             'Indian is still absent from every office. The Queen’s Proclamation promises '
             'equality of treatment, which becomes the standing grievance of the next fifty '
             'years.',
        verdict='Abolished the Company, put a Secretary of State in its place, and left the '
                'administration in India untouched.',
        exam='Secretary of State with a Council of fifteen, Lord Canning as first Viceroy, and '
             'the point that no office in India changed.'),
    's1-11': dict(
        name='Indian Councils Act, 1861',
        why='After 1857 the government needed Indian cooperation, and finance could not be '
            'managed without some local voice.',
        moved='The central legislature, the provincial legislature and administration. The '
              'trade, the courts and the service stand still.',
        math='Six to twelve additional members for legislation, at least half of them '
             'non-official, nominated for two years. The executive gains a fifth portfolio, '
             'and a sixth for public works in 1874.',
        gain='The Viceroy, who receives the ordinance power, and the provinces, which recover '
             'the right to make law.',
        loss='The central legislature, which is no longer the only law-maker in India, and any '
             'hope of a uniform code.',
        open='Nomination is not representation, and the ordinance allows six months of '
             'legislation without a chamber.',
        verdict='Brought Indians into the legislature by nomination, restored law-making to the '
                'presidencies, and armed the Viceroy with an ordinance.',
        exam='Six to twelve additional members, at least half non-official, the portfolio '
             'system, and the ordinance power of six months.'),
    's1-12': dict(
        name='Indian Councils Act, 1892',
        why='The Congress had asked since 1885 for the right to discuss the budget and to ask '
            'questions, and the councils had neither.',
        moved='The central and provincial legislatures. Nothing else moves.',
        math='Additional members raised from ten to sixteen, at least half non-official, with '
             'five nominated on the recommendation of bodies that could claim to represent '
             'opinion.',
        gain='The non-official member, who may now speak on the budget and put questions.',
        loss='The official majority, which is deliberately preserved at both levels.',
        open='The word election is avoided, and the member still cannot vote the executive out '
             'of office. The gap between voice and power is the politics of the next twenty '
             'years.',
        verdict='Let the councils talk about the budget and ask questions, and let them decide '
                'nothing.',
        exam='1892 gives discussion and questions, keeps the official majority, and introduces '
             'election without the word.'),
    's1-13': dict(
        name='Indian Councils Act, 1909',
        why='The Muslim demand for separate representation in 1906, and the Morley and Minto '
            'reforms designed to widen the councils without conceding responsibility.',
        moved='The legislatures, the executive and the electorate. This is the Act that '
              'changes the political arithmetic permanently.',
        math='The central council goes from sixteen to sixty, with twenty eight officials and '
             'thirty two non-officials, of whom five are Muslims elected on a separate '
             'electorate.',
        gain='The Muslim electorate, which is now a legal constituency, and one Indian, '
             'Satyendra Prasad Sinha, inside the Viceroy’s executive.',
        loss='The principle of a single electorate, and with it the possibility of a national '
             'constituency.',
        open='Separate electorates will be extended in 1919, to the provinces in 1932 and into '
             'the Constitution’s scheme of reserved seats. Communal representation begins here.',
        verdict='Made the Muslim electorate a separate constituency and put one Indian inside '
                'the executive.',
        exam='Sixty seats, twenty eight and thirty two, five Muslim seats, and Sinha as the '
             'first Indian in the executive council.'),
    's1-14': dict(
        name='Government of India Act, 1919',
        why='The Montagu declaration of 1917 promised responsible government, and the war had '
            'made both the promise and its delay untenable.',
        moved='The provincial legislature, the central legislature, the electorate and the '
              'executive. Administration is split, not transferred.',
        math='A bicameral centre: an Assembly of 145 and a Council of State of 60, 205 seats in '
             'all. Of the 145, 41 are elected and 104 nominated. In the provinces, 137 elected '
             'members, of whom 125 are Indian, and 41 Muslim, one third of the elected seats.',
        gain='The elected member, who now sits in a majority of elected seats in the provinces, '
             'and the minister, who holds transferred subjects.',
        loss='The official majority in the provinces, and the unity of the provincial budget, '
             'which is now split between reserved and transferred heads.',
        open='Finance is reserved, so a minister cannot raise the money for his own department. '
             'The centre is untouched, and the statutory commission promised after ten years '
             'arrives in eight.',
        verdict='Gave the provinces dyarchy with finance reserved, gave the centre two chambers '
                'and no responsibility, and promised a commission in ten years.',
        exam='Dyarchy, the two lists of subjects, the Assembly of 145 and the Council of 60, '
             'and the statutory commission clause.'),
    's1-17': dict(
        name='Government of India Act, 1935',
        why='The Simon report of 1930, three Round Tables, a White Paper of 1933 and a Joint '
            'Select Committee, with no Indian body voting on any of it.',
        moved='Every category except trade, which no longer existed. It is the largest single '
              'instrument of the period.',
        math='A Federal Assembly of 375 and a Council of State of 260; 321 sections and 10 '
             'schedules; three lists of 59, 54 and 36; eleven provinces and 1,585 provincial '
             'assembly seats; bicameral houses in six provinces.',
        gain='The province, which becomes autonomous with a ministry responsible to its own '
             'legislature; the reserved seats of the Depressed Classes, 151 under the Pact; and '
             'the Federal Court.',
        loss='Dyarchy in the provinces, which is abolished, and residuary power, which passes '
             'to the Governor-General.',
        open='The federation needs the accession of states holding half the seats, and the '
             'princes refuse. The centre keeps its reserved powers, and section 93 survives as '
             'Article 356.',
        verdict='Gave the provinces autonomy, wrote a federation the princes declined, and '
                'drafted the machinery the Republic would use.',
        exam='The three lists with their counts, the Federal Court, the Reserve Bank, the '
             'abolition of provincial dyarchy, and the reason the federation failed.'),
    's1-18': dict(
        name='Indian Independence Act, 1947',
        why='A war that exhausted Britain, a Labour government, the INA trials, the mutinies of '
            '1946 and a Viceroy with a deadline.',
        moved='Sovereignty, the central legislature and the administration all at once. Nothing '
              'is left standing except the machinery.',
        math='Two dominions. A Constituent Assembly of 389 under the Cabinet Mission plan, 296 '
             'from British India and 93 from the states, which met on 9 December 1946 and '
             'adopted the Objectives Resolution on 22 January 1947.',
        gain='The Assembly, which becomes sovereign and can make any constitution it likes, '
             'including one with no ties to the Crown.',
        loss='The princely states, whose paramountcy lapses, and the Muslim League, which gets '
             'a state but not the whole of its claim.',
        open='Partition leaves the Assembly drafting for a divided country, and the Act leaves '
             'the princely states free to accede or not, which produces the war in Kashmir '
             'within months.',
        verdict='Ended the Crown’s sovereignty, made two dominions, and left the Assembly free '
                'to write what it liked.',
        exam='Two dominions, the lapse of paramountcy, the Assembly of 389, the Objectives '
             'Resolution, and the date on which each of these happened.'),
}

# ------------------------------------------------------- the categories, 1A
COMPANY_ROWS = [
    ('1 · Sovereignty and control in London',
     'Charter, reporting duty, Board of Control, the Board reduced and paid, patronage, the '
     'end of the Company',
     '1773, 1784, 1793, 1853, 1858',
     'In the Crown, through a Secretary of State and a Council of fifteen'),
    ('2 · Trade, revenue and money',
     'Monopoly in India, tea and China, dividend, tribute, charges, accounts, revenue '
     'authority, salt and opium',
     '1784, 1793, 1813, 1833',
     'Trade gone, revenue intact, accounts separated for the first time in 1813'),
    ('3 · Administration in India',
     'Office, council, veto, territory, title, composition, appointment, service',
     '1773, 1784, 1786, 1793, 1833, 1853',
     'One executive with a permanent veto and an examination service, no Indian in it'),
    ('4 · The central legislature',
     'Existence, jurisdiction, output, separation, who sits',
     '1773, 1781, 1833, 1853',
     'Exists, separate from the executive, closed to Indians'),
    ('5 · Provincial and local government',
     'Presidency regulations, council size, provincial veto, abolition, restoration, local '
     'bodies',
     '1773, 1784, 1793, 1833, 1861',
     'Abolished in 1833, restored in 1861 with nominated non-officials'),
    ('6 · Rights, courts and the Indian',
     'Supreme Court, jurisdiction, private trade, law reform, office, education',
     '1773, 1774, 1781, 1793, 1833, 1835',
     'A Supreme Court that cannot touch revenue, and a statute that admits Indians to office'),
]

# ------------------------------------------------------- the categories, 1B
CROWN_CATS = [
    ('1 · Sovereignty and control of the Government of India', [
        ('1.1 The Company abolished', '1858',
         'Board of Control and Court of Directors replaced by a Secretary of State in the '
         'Cabinet with a Council of India of fifteen', 'replaced'),
        ('1.2 The executive in India', '1858',
         'Governor-General becomes Viceroy, direct representative of the Crown, with no '
         'change of powers', 'modified'),
        ('1.3 The royal title', '1876',
         'Queen proclaimed Empress of India, an assertion of sovereignty with no legal '
         'content', 'created'),
        ('1.4 The Indian in the executive', '1909',
         'Satyendra Prasad Sinha appointed law member of the Viceroy’s executive council',
         'created'),
        ('1.5 Three Indian members', '1919',
         'Three of the six members of the Viceroy’s executive council, other than the '
         'Commander in Chief, to be Indian', 'modified'),
        ('1.6 Responsibility at the centre', '1947',
         'The Crown’s sovereignty ends; the Governor-General becomes a constitutional head '
         'acting on ministerial advice', 'replaced'),
    ], 'Sovereignty moved twice in ninety years, in 1858 and in 1947, and on neither occasion '
       'was it shared. What changed between them was who sat in the room, not who held the '
       'last word.'),
    ('2 · Trade, revenue, currency and money', [
        ('2.1 The Company’s commerce', '1858',
         'Ends with the Company; the government of India is forbidden to trade', 'abolished'),
        ('2.2 Home charges', '1858 to 1919',
         'The cost of the India Office, the army and the debt paid from Indian revenues, '
         'audited by the Secretary of State', 'modified'),
        ('2.3 Provincial revenue', '1870 and 1919',
         'Provincial settlements and then the division of revenues between centre and '
         'provinces; the provinces remain short of money they can raise themselves',
         'modified'),
        ('2.4 The currency', '1921 and 1935',
         'Gold exchange standard from 1927; the Reserve Bank created in 1935 to hold the '
         'currency and credit', 'created'),
        ('2.5 Railway finance', 'from 1860s',
         'Separate railway budget and guaranteed returns to private companies, the largest '
         'single charge on Indian revenue', 'created'),
        ('2.6 The audit', '1860 and 1919',
         'Auditor General of India; the Auditor General made an officer of the Crown under '
         'the Act of 1919', 'created'),
        ('2.7 Federal finance', '1935',
         'Federal, provincial and concurrent taxation heads with a Finance Commission '
         'equivalent in the Governor-General’s discretion', 'created'),
    ], 'Money is the category in which the British conceded least and the Indians counted '
       'most. The home charges and the reserved finance of 1919 are the two facts that turn '
       'a constitutional history into a nationalist argument.'),
    ('3 · Administration in India', [
        ('3.1 The Viceroy', '1858',
         'The Governor-General becomes the Viceroy, first Lord Canning, direct representative '
         'of the Crown', 'created'),
        ('3.2 The portfolio council', '1861',
         'Council turned into a miniature cabinet, each member holding a department; a sixth '
         'member for public works added in 1874', 'modified'),
        ('3.3 The civil service', '1858 to 1922',
         'Haileybury closed in 1858; examinations in London from 1855; the first Indian, '
         'Satyendranath Tagore, in 1863; an examination in India at Allahabad from 1922',
         'modified'),
        ('3.4 The army', '1858',
         'The Company’s army becomes the Indian army, recruited on the theory of martial races '
         'after 1857', 'replaced'),
        ('3.5 The districts', '1858 to 1900',
         'The collector and district magistrate becomes the unit of government, with police, '
         'revenue and magistracy in one officer', 'unchanged'),
        ('3.6 Public service commissions', '1926 and 1935',
         'Central commission from 1926; provincial commissions and a Federal commission '
         'provided by the Act of 1935', 'created'),
    ], 'The administration is where the Raj entrenched itself most deeply, and where the '
       'Republic inherited the most. The collector, the district magistrate and the all India '
       'service are 1858 institutions with 1950 names.'),
    ('4 · The central legislature', [
        ('4.1 Additional members', '1861',
         'Six to twelve additional members for legislation, at least half non-official, '
         'nominated for two years', 'created'),
        ('4.2 Discussion and questions', '1892',
         'Right to discuss the budget and to put questions; additional members raised from '
         'ten to sixteen', 'modified'),
        ('4.3 Separate electorates', '1909',
         'Central council from sixteen to sixty, thirty two non-official, five Muslim seats '
         'elected separately', 'modified'),
        ('4.4 Bicameralism and direct election', '1919',
         'Assembly of 145 and Council of State of 60; direct election for the first time; '
         '41 of the 145 elected', 'created'),
        ('4.5 Fiscal control', '1921 and 1923',
         'Standing Finance Committee, then a public accounts committee; the Assembly may '
         'reject a budget but not remove the executive', 'modified'),
        ('4.6 The federal chamber', '1935',
         'Federal Assembly of 375 and Council of State of 260, with 296 of the 375 from '
         'British India, and communal seats', 'modified'),
        ('4.7 Sovereignty', '1947',
         'The Constituent Assembly becomes the sovereign legislature, and in 1950 the '
         'Parliament of India under Articles 79 to 122', 'replaced'),
    ], 'Every Act from 1861 to 1935 added a room to the same building without ever giving the '
       'occupants the keys. The chamber grew from twelve members in 1853 to 635 seats in 1935 '
       'and could not dismiss a single officer.'),
    ('5 · Provincial and local government', [
        ('5.1 Restoration', '1861',
         'Law-making restored to Madras and Bombay, with councils enlarged by nominated '
         'non-officials', 'created'),
        ('5.2 Enlargement', '1892 and 1909',
         'Provincial councils enlarged; non-official majorities in the larger provinces from '
         '1909', 'modified'),
        ('5.3 Dyarchy', '1919',
         'Subjects divided into transferred and reserved; ministers responsible to the '
         'council for the transferred half, the governor for the reserved half', 'created'),
        ('5.4 The governor’s powers', '1919 and 1935',
         'Special responsibilities, overriding powers and certification of grants; retained '
         'in 1935 as section 93 and the governor’s discretion', 'modified'),
        ('5.5 Autonomy', '1935',
         'The province becomes a unit of the federation with a ministry responsible to its '
         'legislature, in force from 1 April 1937', 'created'),
        ('5.6 Ministries', '1937 to 1939',
         'Congress ministries in eight provinces, resigning in 1939 over the war; governor’s '
         'rule under section 93 until 1946', 'created'),
        ('5.7 Local bodies', '1882 to 1935',
         'Municipal and district boards from Ripon’s resolution of 1882; the village '
         'panchayat left to provincial legislation, and constitutionalised only in 1992',
         'modified'),
    ], 'The province is the success story of the period and the trap of the period at once. It '
       'received responsibility in 1919 and full autonomy in 1937, and the governor could '
       'suspend the whole of it in a morning.'),
    ('6 · Rights, courts and the place of the Indian', [
        ('6.1 The codes', '1860 to 1882',
         'Penal Code, Criminal Procedure, Evidence, Contract, Transfer of Property, all '
         'drafted by the Law Commission of 1833', 'created'),
        ('6.2 The high courts', '1861 and 1862',
         'High Courts at Calcutta, Bombay and Madras by Letters Patent, merging the Supreme '
         'Court and the Sudder courts', 'created'),
        ('6.3 The Federal Court', '1935 and 1937',
         'A Federal Court to hear disputes between units and appeals from high courts, '
         'sitting from 1 October 1937', 'created'),
        ('6.4 Personal law', '1860s onward',
         'Hindu and Muslim personal law left outside the codes, the pluralism recognised in '
         '1781 and never resolved', 'unchanged'),
        ('6.5 Civil liberties', '1919 to 1935',
         'Emergency powers, preventive detention and the press acts; no bill of rights in any '
         'Act of this period', 'none'),
        ('6.6 The Indian in the services', '1863 to 1919',
         'First Indian in the covenanted service in 1863; 78 of 1,255 officers Indian by '
         '1919; Indianisation promised and delayed', 'modified'),
        ('6.7 Separate electorates', '1909 to 1935',
         'Muslims in 1909, Sikhs, Christians, Anglo-Indians and Europeans in 1919, the '
         'Depressed Classes in 1932 and their replacement by reserved seats after the Poona '
         'Pact', 'modified'),
    ], 'Rights are the category the British never supplied. Courts were built, codes were '
       'drafted, and every Act of this period omitted a bill of rights. Part III of the '
       'Constitution is the one part of 1950 that has no ancestor in the statute book.'),
]


def card_html(sid, c):
    return f'''
<div class="box card" data-card="{sid}"><span class="tag">The card · {c['name']}</span>
<p><b>Why it was needed.</b> {c['why']}</p>
<p><b>What moved.</b> {c['moved']}</p>
<p><b>The arithmetic.</b> {c['math']}</p>
<p><b>Who gained, who lost.</b> {c['gain']} {c['loss']}</p>
<p><b>What it left open.</b> {c['open']}</p>
<p><b>Verdict.</b> {c['verdict']}</p>
<p><b>For the paper.</b> {c['exam']}</p>
</div>
'''


def insert_cards(path):
    s = open(path, encoding='utf-8').read()
    added = 0
    for sid, c in CARDS.items():
        if f'data-card="{sid}"' in s:
            continue
        m = re.search(r'<h2 id="%s"' % sid, s)
        if not m:
            print('  no section', sid)
            continue
        nxt = s.find('<h2 id="s1-', m.end())
        if nxt < 0:
            continue
        s = s[:nxt] + card_html(sid, c) + s[nxt:]
        added += 1
    open(path, 'w', encoding='utf-8').write(s)
    return added


def revision_table_1a():
    rows = '\n'.join(
        f'<tr><td><b>{cat}</b></td><td>{subs}</td><td>{dates}</td><td>{state}</td></tr>'
        for cat, subs, dates, state in COMPANY_ROWS)
    return f'''
<h3>The revision set: six categories, one table</h3>

<p>The bullets above, compressed. Use this on the second pass, and use the bullets only when a
point has slipped.</p>

<div class="gridwrap">
<table class="pillar trail">
<caption>Company rule, 1773 to 1858, by category</caption>
<thead><tr><th>Category</th><th>Sub-categories that moved</th><th>Instruments</th><th>Where it stood in 1858</th></tr></thead>
<tbody>
{rows}
</tbody>
</table>
</div>
'''


def crown_section():
    parts = []
    for name, subs, verdict in CROWN_CATS:
        lis = '\n'.join(
            f'<li><b>{sub}</b> · {mech} · <em>{date}</em> · status: <b>{status}</b>.</li>'
            for sub, date, mech, status in subs)
        parts.append(f'''<p><b>{name}.</b></p>
<ul>
{lis}
</ul>
<p class="statusline"><b>Verdict.</b> {verdict}</p>''')
    rows = '\n'.join(
        f'<tr><td><b>{name.split(" · ")[0]}</b> {name.split(" · ", 1)[1]}</td>'
        f'<td>{len(subs)}</td>'
        f'<td>{subs[-1][1]}</td>'
        f'<td>{subs[-1][3]}</td></tr>'
        for name, subs, _v in CROWN_CATS)
    return f'''<h2 id="s1-18b" data-num="1.18B" data-nav="Categories, 1858 to 1950"><span class="n">1.18B</span>Category by category: ninety two years, six ledgers</h2>

<p>The Company half of this chapter ends with six categories and a verdict for each. This is
the same ledger for the Crown, kept the same way: the sub-category, the date it changed, the
mechanism, and the status it carried afterwards. Read down a category to see a single
institution grow, and read across the verdicts to see which categories the Raj ever
surrendered.</p>

<!--FIG:ch01-crowntrack-->

{''.join(parts)}

<h3>The revision set: six categories, 1858 to 1950</h3>

<div class="tbl-wrap">
<table class="tbl">
<caption>Crown rule, by category, with the last change in each</caption>
<thead><tr><th>Category</th><th>Sub-categories traced</th><th>Last change</th><th>Final status</th></tr></thead>
<tbody>
{rows}
</tbody>
</table>
</div>

<p><b>The one-line summary for an answer.</b> Between 1858 and 1950 five of the six categories
were reformed and one was refused. Sovereignty, administration, both legislatures and
provincial government all received a new mechanism in some Act or other. Rights did not, and
the absence of a bill of rights in every statute from 1858 to 1947 is the single sharpest
contrast between the colonial constitution and the one that replaced it.</p>

'''


def main():
    n = insert_cards(A) + insert_cards(B)
    print('cards added:', n)

    a = open(A, encoding='utf-8').read()
    if 'The revision set: six categories, one table' not in a:
        anchor = '<p><b>How to use this in an answer.</b>'
        assert anchor in a
        a = a.replace(anchor, revision_table_1a().strip() + '\n\n' + anchor, 1)
        open(A, 'w', encoding='utf-8').write(a)
        print('1A revision table added')

    b = open(B, encoding='utf-8').read()
    if 'id="s1-18b"' not in b:
        anchor = '<h2 id="s1-19"'
        assert anchor in b
        b = b.replace(anchor, crown_section() + anchor, 1)
        open(B, 'w', encoding='utf-8').write(b)
        print('1B category section added')
    else:
        print('1B category section already present')


if __name__ == '__main__':
    main()
