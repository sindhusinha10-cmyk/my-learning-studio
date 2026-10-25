#!/usr/bin/env python3
"""What the chapter does not say: a measured gap scan against a candidate universe.

The candidate universe below is not a wish list. It is the set of facts that a chapter with
this title, this date range and this syllabus is expected to be able to produce: the
instruments, the events, the institutions, the people, and the consequences. Each candidate
was chosen because an examiner can ask for it on its own, not because it is interesting.

Every candidate is searched for in both served pages. Three outcomes:

    absent    the page never says it
    thin      it appears once or twice, with no date, no place or no consequence attached
    present   it is carried

The scan reports counts, not opinions. A judgement about whether an absent fact belongs in
this chapter is made in the report, one line each, with the section it should go to.

    python3 tools/gap_scan.py               # write 31-gap-scan.md
    python3 tools/gap_scan.py --absent      # the list only
    python3 tools/gap_scan.py --group MP    # one group
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
OUT = os.path.join(ROOT, 'polity', 'work', '01', '31-gap-scan.md')

# Old section number to new, so a stale reference cannot survive the split. The report is
# read by whoever does the writing, and a "1A §1.6" that no longer exists costs more than
# the line it sits on.
NUM_MAP = {
    '1.0': '1.1', '1.1': '1.2', '1.2': '2.1', '1.3': '2.2', '1.4': '2.3', '1.5': '2.4',
    '1.6': '2.5', '1.7': '2.6', '1.8': '2.7', '1.9': '2.8', '1.9B': '3.1', '1.10': '3.2',
    '1.10B': '3.3', '1.11': '3.4', '1.12': '3.5', '1.12B': '3.6', '1.12C': '3.7',
    '1.12D': '3.8', '1.13': '3.9', '1.14': '3.10', '1.15': '3.11', '1.16': '3.12',
    '1.17': '3.13', '1.18': '3.14', '1.18B': '3.15', '1.18C': '3.16', '1.18D': '3.17',
    '1.19': '3.18', '1.19A': '3.19', '1.20': '3.20', '1.21': '4.1', '1.22': '4.2',
    '1.23': '4.3', '1.24': '4.4', '1.32': '4.5', '1.25': '4.6', '1.26': '4.7',
    '1.28': '4.8', '1.29': '4.9', '1.30': '4.10', '1.31': '4.11',
}


def modernise(home):
    """'1A §1.6' becomes 'part 2 §2.5', because 1A is two parts now."""
    def one(m):
        new = NUM_MAP.get(m.group(1))
        if not new:
            return m.group(0)
        part = '3' if new.startswith('4.') else new[0]
        return f'part {part} §{new}'
    return re.sub(r'1[AB]\s*§\s*(1\.\d+[A-Z]?)', one, home)


PAGES = [('1', 'polity/01a-trading-company.html'),
         ('2', 'polity/01b-company-rule.html'),
         ('3', 'polity/01c-crown-and-transfer.html')]

# (group, pattern, label, why it matters, where it belongs)
CANDIDATES = [
    # ---------------------------------------------------- the charter age, 1600 to 1772
    ('Charter age', r'Amboyna|Amboyna massacre',
     'The Amboyna massacre, 1623',
     'The first time the Company learned that a chartered monopoly is defended with force, and '
     'the reason it turned from the spice islands to India.',
     '1A §1.1, in the paragraph on the first voyages'),
    ('Charter age', r'Job Charnock',
     'Job Charnock and the founding of Calcutta, 1690',
     'The third presidency has a founder, a date and a river; the chapter gives the date and '
     'not the man.',
     '1A §1.1, the three presidencies'),
    ('Charter age', r'Francis Day|Madras, 1639|1639',
     'Francis Day and Madras, 1639',
     'The second presidency, bought as a strip of coast; only the date appears.',
     '1A §1.1'),
    ('Charter age', r'Bombay.{0,40}(dowry|1661|1668)|1668',
     'Bombay, the dowry of 1661 and the transfer of 1668',
     'A presidency that arrived as a marriage settlement, which is the clearest proof that '
     'charters and treaties, not conquest, built the first century.',
     '1A §1.1'),
    ('Charter age', r'1698|New Company|English Company|Godolphin|1702|1708',
     'The rival company of 1698 and the union of 1708',
     'Two East India Companies existed at once, and their merger in 1708 is why the charter of '
     '1600 is not the Company that ruled India.',
     '1A §1.1, before the farman'),
    ('Charter age', r'Siraj ud Daula|Siraj',
     'Siraj ud Daula and the treaty of Alinagar, 1757',
     'Plassey has a loser with a name and a treaty signed before the battle.',
     '1A §1.1 or the battle cards'),
    ('Charter age', r'Mir Jafar|Mir Qasim',
     'Mir Jafar and Mir Qasim, the two puppet Nawabs',
     'The Company changes the Nawab three times in ten years, which is the fact that makes '
     'Buxar a constitutional event rather than a battle.',
     '1A §1.1'),
    ('Charter age', r'Hyder Ali|Mysore',
     'The First Anglo-Mysore War, 1767 to 1769, and Hyder Ali',
     'A war fought by Madras with Bengal revenue, which is one of the four pressures of 1772.',
     '1A §1.1'),
    ('Charter age', r'white mutiny|officers.{0,30}mutin|1766',
     'The officers’ mutiny of 1766',
     'The Company’s own servants refused to serve, which shows that the authority of 1765 was '
     'not yet an authority at all.',
     '1A §1.1'),
    ('Charter age', r'Shah Alam',
     'Shah Alam II at Allahabad, 1765',
     'The emperor who granted the diwani and then became a pensioner of the grantee.',
     '1A §1.1'),

    # ---------------------------------------------------- 1773 and the court
    ('1773 and the court', r'Nandakumar|Nanda Kumar|Nand Kumar',
     'The trial and hanging of Nandakumar, 1775',
     'The first case in which the Supreme Court and the council collided, two years before '
     'Cossijurah; the chapter has Cossijurah and not this.',
     '1A §1.2 or §1.3'),
    ('1773 and the court', r'Chambers|Lemaistre|Lemaistre|Hyde',
     'The three puisne judges: Chambers, Lemaistre and Hyde',
     'The Supreme Court was four men, and the split among them is why the 1781 Act was drafted '
     'as it was.',
     '1A §1.2'),
    ('1773 and the court', r'letters patent|Letters Patent of 1774|26 March 1774',
     'The letters patent of 26 March 1774',
     'The instrument that actually created the Supreme Court; the Act only permitted it.',
     '1A §1.2'),
    ('1773 and the court', r'Charter of Justice|mayor.s court|Mayor',
     'The mayor’s courts that the Supreme Court replaced',
     'The Court of 1774 was not the first court in Calcutta; knowing what it replaced is the '
     'difference between a list and a history.',
     '1A §1.2'),
    ('1773 and the court', r'Province of Bengal|Presidency of Fort William|Fort William',
     'Fort William and the presidency of Bengal',
     'The Act’s own language: a Governor-General of the Presidency of Fort William, not of India.',
     '1A §1.2'),
    ('1773 and the court', r'pagoda|1,000 pagodas|appeal.{0,40}Privy Council',
     'The appeal to the Privy Council above 1,000 pagodas',
     'The number that survives as the first rung of the appellate ladder; the plate carries it '
     'and the prose does not.',
     '1A §1.2'),

    # ---------------------------------------------------- 1781 to 1793
    ('1781 to 1793', r'Fox.s India Bill|India Bill',
     'Fox’s India Bill, defeated December 1783',
     'The bill that failed is why the Act of 1784 looks the way it does; a refusal is half the '
     'story of every clause.',
     '1A §1.4'),
    ('1781 to 1793', r'impeach|Burke|1788',
     'The impeachment of Warren Hastings, 1788 to 1795',
     'Seven years of trial on the charge that a chartered company had governed badly; the '
     'constitutional argument of the decade was made in that room.',
     '1A §1.4 or §1.5'),
    ('1781 to 1793', r'Cornwallis Code|Cornwallis.{0,60}code|1793.{0,40}settlement|Permanent Settlement',
     'The Cornwallis Code and the Permanent Settlement, 1793',
     'The charter of 1793 is remembered for its revenue system, which is a bigger fact than '
     'the monopoly it renewed.',
     '1A §1.5'),
    ('1781 to 1793', r'subsidiary alliance|Wellesley|Tipu|1799',
     'The subsidiary alliance and the fall of Tipu, 1798 to 1799',
     'The Company becomes an Indian power with clients, and the Board of Control acquires an '
     'empire to direct.',
     '1A §1.5'),
    ('1781 to 1793', r'Board of Control.{0,60}president|Dundas|Lord Sydney',
     'The first President of the Board of Control',
     'The office that becomes the Secretary of State in 1858 has a first holder, and the '
     'chapter names no one.',
     '1A §1.4'),

    # ---------------------------------------------------- 1813 to 1853
    ('1813 to 1853', r'Vellore',
     'The Vellore mutiny, 10 July 1806',
     'The first sepoy mutiny, caused by a dress order, fifty years before 1857.',
     '1B §1.10, in the run-up to 1857'),
    ('1813 to 1853', r'lakh.{0,40}education|one lakh|education.{0,30}1813',
     'The one lakh of rupees for education, 1813',
     'The first public money for Indian education, and the beginning of the argument the '
     'chapter traces to Article 21A.',
     '1A §1.7'),
    ('1813 to 1853', r'Wood.s Despatch|Despatch of 1854|1854',
     'Wood’s Despatch, 1854',
     'Not a statute, and the reason the 1853 charter’s education clause became a system.',
     '1A §1.9'),
    ('1813 to 1853', r'sati|Regulation XVII|1829',
     'The abolition of sati, Regulation XVII of 1829',
     'The first social legislation by statute, and the precedent every later reform cites.',
     '1A §1.8'),
    ('1813 to 1853', r'Macaulay.{0,80}Minute|Minute on Education|1835',
     'Macaulay’s Minute and the resolution of 1835',
     'The decision that made English the language of the administration, two years after the '
     'charter that opened office to Indians.',
     '1A §1.8'),
    ('1813 to 1853', r'Lex Loci|Lex Loci Act|1850',
     'The Caste Disabilities Removal Act, 1850 (Lex Loci)',
     'The first statute that touched religious personal law, and the ancestor of Articles 25 '
     'to 28 in practice.',
     '1A §1.9'),
    ('1813 to 1853', r'Charter Act.{0,80}1853|competitive examination|open competition',
     'The open competition of 1853 and the first examination of 1855',
     'The chapter has the Act; the examination date is the fact candidates are asked for.',
     '1A §1.9'),
    ('1813 to 1853', r'doctrine of lapse|Dalhousie|Annexation|annexation of Awadh|Awadh',
     'The doctrine of lapse and the annexation of Awadh, 1848 to 1856',
     'The immediate cause of 1857 given in a clause, not in a paragraph about causes.',
     '1B §1.10, in the revolt subsection'),
    ('1813 to 1853', r'General Service|Enlistment Act|1856',
     'The General Service Enlistment Act, 1856',
     'The order that broke the Bengal army’s caste bargain, six months before Meerut.',
     '1B §1.10'),

    # ---------------------------------------------------- 1857 and 1858
    ('1857 and 1858', r'Bahadur Shah|Zafar',
     'Bahadur Shah Zafar, proclaimed emperor in Delhi on 11 May 1857',
     'The revolt’s political claim, and the trial that ended the Mughal dynasty.',
     '1B §1.10'),
    ('1857 and 1858', r'Nana Sahib|Kanpur|Cawnpore',
     'Nana Sahib and Kanpur, June 1857',
     'One of the four centres; the chapter names Jhansi, Gwalior, Lucknow and Sagar.',
     '1B §1.10'),
    ('1857 and 1858', r'Kunwar Singh|Kunwar|Jagdishpur',
     'Kunwar Singh of Jagdishpur, Bihar',
     'The revolt’s oldest commander, and the proof that it was not confined to the Ganga plain.',
     '1B §1.10'),
    ('1857 and 1858', r'Tatya Tope|Tantia Tope',
     'Tatya Tope and the Central India campaign, 1857 to 1859',
     'The campaign that carried the revolt into the Narmada valley, which is the chapter’s own '
     'region.',
     '1B §1.23, the MP register'),
    ('1857 and 1858', r'Bakht Khan|Bareilly|Khan Bahadur',
     'Bakht Khan and the Bareilly brigade',
     'The only professional soldier to command at Delhi, and the reason the siege lasted.',
     '1B §1.10'),
    ('1857 and 1858', r'Queen.s Proclamation|Proclamation of 1 November|1 November 1858',
     'The Queen’s Proclamation, 1 November 1858',
     'The promise of religious neutrality and equal admission to office, which is not a clause '
     'of the Act and is treated as one.',
     '1B §1.10'),
    ('1857 and 1858', r'Secretary of State.{0,60}(fifteen|council)|Council of India',
     'The Secretary of State in council of fifteen',
     'The composition of the office that governed India until 1935.',
     '1B §1.10'),
    ('1857 and 1858', r'Home Charges|Home Government|home charges',
     'The Home Charges',
     'The bill India paid for being governed from London, which is the answer to “who paid”.',
     '1B §1.10 or §1.10B'),
    ('1857 and 1858', r'army.{0,60}(ratio|proportion|European)|European troops|Indian troops',
     'The post-1857 army ratio',
     'The artillery was reserved to Europeans and the ratio fixed, which is the constitutional '
     'fact that follows a revolt.',
     '1B §1.10'),
    ('1857 and 1858', r'Allahabad Durbar|Durbar of 1858|Canning.{0,40}Durbar',
     'The Allahabad Durbar, 1 November 1858',
     'Where the Proclamation was read; the chapter has the heading and the reader may not '
     'have the scene.',
     '1B §1.10'),
    ('1857 and 1858', r'Rani Lakshmibai|Lakshmibai|Jhansi',
     'Rani Lakshmibai of Jhansi',
     'The revolt’s best known commander, and the first woman in ledger C.',
     '1B §1.10 and the MP register'),

    # ---------------------------------------------------- Crown rule, 1860 to 1909
    ('Crown rule', r'Indian Penal Code|IPC|Macaulay.{0,60}code',
     'The Indian Penal Code, 1860',
     'The code the Republic still used until 2023; the chapter names the decolonisation of the '
     'statute book and not the first code.',
     '1B §1.10B, or §1.20'),
    ('Crown rule', r'High Courts Act|1861.{0,40}High Court|Letters Patent of 1862|1862',
     'The High Courts Act, 1861, and the letters patent of 1862',
     'The court system of the Republic begins here, not in 1950.',
     '1B §1.11'),
    ('Crown rule', r'portfolio system|portfolio',
     'The portfolio system, 1859 to 1861',
     'Canning’s invention, which becomes the cabinet of Article 74 in miniature.',
     '1B §1.11'),
    ('Crown rule', r'Royal Titles Act|Empress of India|1876|1877',
     'The Royal Titles Act, 1876, and the Delhi Durbar of 1877',
     'The Crown takes a title in India by statute: sovereignty made visible, and a fact about '
     'who legislated for India.',
     '1B §1.11 or §1.12'),
    ('Crown rule', r'Vernacular Press Act|1878',
     'The Vernacular Press Act, 1878',
     'The first statutory control of the Indian press, repealed in 1882; the ancestor of every '
     'later press law.',
     '1B §1.12B'),
    ('Crown rule', r'Arms Act|1878.{0,40}arms',
     'The Indian Arms Act, 1878',
     'A disarmament statute, and one of the grievances the Congress listed in 1885.',
     '1B §1.12B'),
    ('Crown rule', r'Scheduled Districts Act|1874',
     'The Scheduled Districts Act, 1874',
     'The statute that created excluded areas before the Fifth and Sixth Schedules did.',
     '1B §1.12D'),
    ('Crown rule', r'Ilbert Bill|1883|1884',
     'The Ilbert Bill, 1883, and Act III of 1884',
     'The first time the Indian intelligentsia organised across provinces, and the first '
     'retreat of a Viceroy before a European lobby.',
     '1B §1.12B'),
    ('Crown rule', r'Hume|A. O. Hume|Allan Hume|founder',
     'A. O. Hume and the founding of the Congress, 1885',
     'The chapter has the Congress sessions and not the man who called the first one.',
     '1B §1.12B'),
    ('Crown rule', r'Bonnerjee|W. C. Bonnerjee|first president',
     'W. C. Bonnerjee, the first Congress president',
     'Named in ledger B and not in the chapter.',
     '1B §1.12B'),
    ('Crown rule', r'Dadabhai|Naoroji|drain',
     'Dadabhai Naoroji and the drain theory',
     'The economic argument that turns a revenue system into a constitutional grievance.',
     '1B §1.12B'),
    ('Crown rule', r'Bengal.{0,40}partition|partition of Bengal|1905',
     'The partition of Bengal, 1905, and its annulment, 1911',
     'The hinge between the councils and the movement; check that both dates are carried.',
     '1B §1.13'),
    ('Crown rule', r'capital.{0,40}Delhi|Delhi Durbar of 1911|1911',
     'The transfer of the capital to Delhi, 1911',
     'Announced with the annulment, and the reason the 1919 legislature sat where it did.',
     '1B §1.13'),
    ('Crown rule', r'Age of Consent|1891',
     'The Age of Consent Act, 1891',
     'A social statute passed against organised Indian opinion, and the pattern the chapter '
     'needs for the argument about reform from above.',
     '1B §1.12'),

    # ---------------------------------------------------- 1909 to 1919
    ('1909 to 1919', r'separate electorate',
     'Separate electorates, 1909',
     'The single most consequential clause before 1935, and the one Article 325 refuses.',
     '1B §1.13'),
    ('1909 to 1919', r'S. P. Sinha|Satyendra|Sinha',
     'Satyendra Prasad Sinha, the first Indian in the Viceroy’s council',
     'The office, the man and the date are a standard question.',
     '1B §1.13'),
    ('1909 to 1919', r'Defence of India Act|1915',
     'The Defence of India Act, 1915',
     'The wartime statute that made detention without trial normal, and the model Rowlatt '
     'copied in peacetime.',
     '1B §1.14'),
    ('1909 to 1919', r'Montagu.{0,60}(declaration|August)|20 August 1917|August 1917',
     'The Montagu declaration, 20 August 1917',
     'The first official statement of responsible government as the goal, and the date an '
     'answer should carry.',
     '1B §1.14'),
    ('1909 to 1919', r'Montagu.Chelmsford Report|Report of 1918|July 1918',
     'The Montagu-Chelmsford Report, 1918',
     'The report the Act implements; the chapter has the Act and may not have the report.',
     '1B §1.14'),
    ('1909 to 1919', r'Rowlatt',
     'The Rowlatt Act, 1919',
     'Check the date of passage and the two-year sunset, which is the fact that makes it '
     'different from the Defence of India Act.',
     '1B §1.14'),
    ('1909 to 1919', r'Jallianwala|Dyer',
     'Jallianwala Bagh, 13 April 1919',
     'Check the numbers: the official figure, the Congress figure, and the ammunition.',
     '1B §1.14'),
    ('1909 to 1919', r'Hunter Committee|Hunter',
     'The Hunter Committee, 1919 to 1920',
     'The inquiry whose split is the constitutional fact, not the firing alone.',
     '1B §1.14'),
    ('1909 to 1919', r'Public Service Commission|Lee Commission|1924|1926',
     'The Public Service Commission of 1926 and the Lee Commission',
     'Article 315 begins here, and the chapter’s service ladder should show it.',
     '1B §1.14'),
    ('1909 to 1919', r'High Commissioner for India|High Commissioner',
     'The High Commissioner for India, 1920',
     'The office that replaced the Company’s London agent; a fact about home government.',
     '1B §1.14'),
    ('1909 to 1919', r'Council of State',
     'The Council of State and the Legislative Assembly, 1919',
     'The first bicameral centre; the chapter has the two chambers and not their names.',
     '1B §1.14'),

    # ---------------------------------------------------- movements and conferences
    ('Movements', r'Chauri Chaura',
     'Chauri Chaura, 4 February 1922',
     'The event that stopped Non-Cooperation; check the numbers hanged and the date of '
     'withdrawal.',
     '1B §1.14 or the movement register'),
    ('Movements', r'Khilafat',
     'Khilafat, 1919 to 1924',
     'The alliance that made Non-Cooperation national, and its collapse in 1924.',
     '1B §1.14, a subsection'),
    ('Movements', r'Champaran',
     'Champaran, 1917',
     'Gandhi’s first Indian satyagraha, and the statute it produced.',
     '1B §1.14 or the movement register'),
    ('Movements', r'Kheda',
     'Kheda, 1918',
     'The no-revenue campaign that invented the method Bardoli repeated.',
     'the movement register'),
    ('Movements', r'Bardoli',
     'Bardoli, 1928',
     'The campaign that proved the method could win, and the one that made Patel.',
     'the movement register'),
    ('Movements', r'Moplah|Malabar',
     'The Moplah rising, 1921',
     'A peasant and religious rising in one, and the statute it produced.',
     'the movement register'),
    ('Movements', r'Eka|Eka movement',
     'The Eka movement, 1921',
     'The Awadh rent strike, and the limit of the Congress’s reach into it.',
     'the movement register'),
    ('Movements', r'santhal|Santhal hul|Bhognadih|1855',
     'The Santhal hul, 30 June 1855',
     'The first peasant rising against the revenue system, and a date a state paper asks for.',
     '1B §1.12B'),
    ('Movements', r'Birsa|Munda|Ulgulan',
     'Birsa Munda and the Ulgulan, 1899',
     'The rising that produced the Chotanagpur Tenancy Act and, later, the Fifth Schedule.',
     '1B §1.12B'),
    ('Movements', r'indigo|1859',
     'The indigo revolt, 1859',
     'The first campaign in which a rent strike with a lawyer behind it won.',
     '1B §1.12B'),
    ('Movements', r'Pabna',
     'Pabna, 1873',
     'The occupancy right won by litigation, and the Tenancy Act of 1885.',
     '1B §1.12B'),
    ('Movements', r'Deccan',
     'The Deccan riots, 1875',
     'The debt question becoming a statute in 1879.',
     '1B §1.12B'),
    ('Movements', r'Rampa|Alluri',
     'The Rampa rebellion, 1922 to 1924',
     'The tribal rising the Congress did not lead.',
     'the movement register'),
    ('Movements', r'Swadeshi',
     'Swadeshi, 1905 to 1908',
     'The method every later movement inherits.',
     '1B §1.13'),
    ('Movements', r'Home Rule',
     'Home Rule, 1916',
     'The demand that turns reform into self-government, and the internment that spread it.',
     '1B §1.14'),
    ('Movements', r'Simon',
     'The Simon Commission, 1927 to 1930',
     'The boycott, the report, and the three Round Tables it produced.',
     '1B §1.15'),
    ('Movements', r'Nehru Report|Motilal',
     'The Nehru Report, 1928',
     'The Indian counter-draft: the first Indian-written constitution, and the chapter may '
     'name it without carrying its contents.',
     '1B §1.15'),
    ('Movements', r'Fourteen Points|Jinnah.{0,40}Fourteen|1929.{0,30}Jinnah',
     'Jinnah’s Fourteen Points, 1929',
     'The League’s answer to the Nehru Report, and the end of the Lucknow Pact’s logic.',
     '1B §1.15'),
    ('Movements', r'Purna Swaraj|Lahore.{0,40}1929|26 January 1930',
     'The Lahore resolution and the first Independence Day, 26 January 1930',
     'The date the Republic later adopts, and the reason 26 January is a choice.',
     '1B §1.16'),
    ('Movements', r'salt|Dandi',
     'The salt march, March to April 1930',
     'Check the distance, the days, and the number at Dandi.',
     '1B §1.16'),
    ('Movements', r'Dharasana|Sarojini',
     'Dharasana, May 1930',
     'Where the satyagraha is beaten and the world reads about it.',
     '1B §1.16'),
    ('Movements', r'Gandhi.Irwin|Irwin.{0,30}pact|Delhi Pact|5 March 1931',
     'The Gandhi-Irwin Pact, 5 March 1931',
     'The only negotiated settlement of the period, and the reason the second Round Table was '
     'attended.',
     '1B §1.16'),
    ('Movements', r'Communal Award|1932',
     'The Communal Award, 16 August 1932',
     'The instrument the Poona Pact answers; check that both are dated.',
     '1B §1.16'),
    ('Movements', r'Cripps',
     'The Cripps Mission, March 1942',
     'The last offer, and the reason Quit India followed.',
     '1B §1.18'),
    ('Movements', r'Quit India|8 August 1942',
     'Quit India, 8 August 1942',
     'Check the resolution, the arrests of 9 August, and the deaths.',
     '1B §1.18'),
    ('Movements', r'INA|Indian National Army|Bose',
     'The INA trials, 1945',
     'The trials that turned a defeated army into a national argument.',
     '1B §1.18'),
    ('Movements', r'Royal Indian Navy|RIN mutiny',
     'The RIN mutiny, 18 February 1946',
     'The last armed refusal, and the one the British remembered.',
     '1B §1.18'),
    ('Movements', r'Direct Action|16 August 1946|Great Calcutta',
     'Direct Action Day, 16 August 1946',
     'The first of the partition killings, which no account of the transfer can leave out.',
     '1B §1.18'),
    ('Movements', r'Interim Government|2 September 1946',
     'The Interim Government, 2 September 1946',
     'The government the Assembly worked beside.',
     '1B §1.18'),
    ('Movements', r'Attlee|20 February 1947',
     'The Attlee declaration, 20 February 1947',
     'The date on which the decision to leave was announced.',
     '1B §1.18'),
    ('Movements', r'3 June|Mountbatten Plan|June Plan',
     'The 3 June Plan, 1947',
     'The plan the Act implements; the chapter has the Act.',
     '1B §1.18'),
    ('Movements', r'Radcliffe|boundary commission',
     'The Radcliffe boundary commission, 1947',
     'The boundary drawn by a statute’s schedule.',
     '1B §1.18'),
    ('Movements', r'Junagadh|Hyderabad|Kashmir|instrument of accession',
     'The accession of Junagadh, Hyderabad and Kashmir, 1947 to 1949',
     'The three states that did not accede quietly, and the reason Article 1 is written as it '
     'is.',
     '1B §1.18'),

    # ---------------------------------------------------- the graft
    ('The graft', r'Article 372',
     'Article 372, the continuance of existing laws',
     'The clause that carries every colonial statute into the Republic; the chapter mentions '
     'the idea and should give the number.',
     '1B §1.19 or §1.20'),
    ('The graft', r'Article 395',
     'Article 395, the repeal of the 1935 Act and the Independence Act',
     'The formal end of the statute this chapter is about.',
     '1B §1.19'),
    ('The graft', r'Article 246|Seventh Schedule',
     'Article 246 and the Seventh Schedule',
     'Check that the three lists and the article are on the same page.',
     '1B §1.17 or §1.20'),
    ('The graft', r'Article 356',
     'Article 356',
     'The conversion of section 93, with the approval clause added.',
     '1B §1.19'),
    ('The graft', r'Article 352|Article 360',
     'Articles 352 and 360',
     'The emergency articles that come from sections 102 and 93.',
     '1B §1.19'),
    ('The graft', r'Article 315',
     'Article 315, the Public Service Commissions',
     'The descendant of the commission of 1926.',
     '1B §1.19'),
    ('The graft', r'Article 148',
     'Article 148, the Comptroller and Auditor General',
     'The descendant of the audit promised in 1858 and created in 1860.',
     '1B §1.19'),
    ('The graft', r'Article 124|Federal Court',
     'The Federal Court, 1937, and Article 124',
     'The court that sat from 1 October 1937 is the ancestor of the Supreme Court.',
     '1B §1.17 or §1.19'),
    ('The graft', r'Reserve Bank|RBI',
     'The Reserve Bank, 1935',
     'A central bank created by the same Act.',
     '1B §1.17'),
    ('The graft', r'Article 325',
     'Article 325, one general electoral roll',
     'The refusal of the separate electorate, written into the text.',
     '1B §1.13 or §1.20'),
    ('The graft', r'Article 326',
     'Article 326, adult suffrage',
     'The 1935 Act’s franchise was about fourteen per cent; the Republic’s is every adult.',
     '1B §1.17 or §1.20'),
    ('The graft', r'Article 244|Fifth Schedule|Sixth Schedule',
     'Article 244 and the two Schedules',
     'The excluded and partially excluded areas of 1935 become the Schedules.',
     '1B §1.12D'),

    # ---------------------------------------------------- Madhya Pradesh
    ('Madhya Pradesh', r'1842|Bundela|Chanderi|Narwar',
     'The Bundela rebellion of 1842',
     'The province’s first dated resistance in the chapter’s period.',
     '1B §1.23'),
    ('Madhya Pradesh', r'Shankar Shah',
     'Shankar Shah and Raghunath Shah, executed 18 September 1857',
     'Check the date, the place and the manner.',
     '1B §1.23'),
    ('Madhya Pradesh', r'Bhima Nayak',
     'Bhima Nayak and Tatya Bhil in Nimar',
     'The Bhil resistance and the corps raised against it.',
     '1B §1.23'),
    ('Madhya Pradesh', r'Central Provinces|1861.{0,40}Nagpur',
     'The Central Provinces, created 1861 at Nagpur',
     'The province the chapter’s MP section is about; the date is a standard question.',
     '1B §1.23'),
    ('Madhya Pradesh', r'Berar|1903',
     'The Berar lease, 1903',
     'How the province acquired its second half.',
     '1B §1.23'),
    ('Madhya Pradesh', r'Tambe|1920.{0,60}minister|dyarchy ministry',
     'S. B. Tambe and the first dyarchy ministry, 1920',
     'The province’s own experience of the 1919 Act.',
     '1B §1.23'),
    ('Madhya Pradesh', r'Flag Satyagraha|Jabalpur.{0,40}flag|1923',
     'The Jabalpur Flag Satyagraha, 1923',
     'Check Sunderlal, Nathuram Modi and the spread to Nagpur.',
     '1B §1.23'),
    ('Madhya Pradesh', r'jungle satyagraha|Banjari|Turia|Betul|Seoni',
     'The jungle satyagraha, 1930',
     'Betul, Seoni and the firing at Turia.',
     '1B §1.23'),
    ('Madhya Pradesh', r'Charan Paduka|Singhpur|14 January 1931',
     'Charan Paduka, 14 January 1931',
     'Check the dead and the wounded.',
     '1B §1.23'),
    ('Madhya Pradesh', r'N. B. Khare|Khare|Shukla',
     'The ministries of Khare and Shukla, 1937 to 1939',
     'The province under provincial autonomy, and the resignation of 1939.',
     '1B §1.23'),
    ('Madhya Pradesh', r'Tripuri|1939.{0,40}Bose',
     'The Tripuri session, March 1939',
     'The Congress’s own constitutional crisis, held in the province.',
     '1B §1.23'),
    ('Madhya Pradesh', r'Mandleshwar|Ghoda Dongri|Sarafa Bazar',
     'The 1942 risings in the Central Provinces',
     'Mandleshwar, Betul and Indore, with the firing in Sarafa Bazar.',
     '1B §1.23'),
    ('Madhya Pradesh', r'States Reorganisation|1 November 1956|Bhopal.{0,40}capital',
     'The state of 1 November 1956',
     'Check Bhopal as capital, Jabalpur as the High Court seat, and the 2000 division.',
     '1B §1.23'),

    # ---------------------------------------------------- second wave, the institutional gaps
    ('The graft', r'Meston',
     'The Meston Award, 1919',
     'The finance settlement that paid the provinces a fixed share and left the governor with '
     'the purse, which is the arithmetic behind dyarchy’s failure.',
     '1B §1.14'),
    ('The graft', r'Statute of Westminster',
     'The Statute of Westminster, 1931',
     'The statute that defined dominion status, and therefore the thing the 1935 Act was '
     'refusing to concede at the centre.',
     '1B §1.17'),
    ('The graft', r'London Declaration|1949.{0,40}Commonwealth|Commonwealth.{0,40}1949',
     'The London Declaration, April 1949',
     'How a republic stayed in the Commonwealth, which is the last constitutional question '
     'before 26 January 1950.',
     '1B §1.18 or §1.19'),
    ('1857 and 1858', r'income tax|1860 budget|James Wilson',
     'The first budget and the income tax, 1860',
     'The first Indian income tax, introduced to pay for the army after 1857, which is the '
     '“who paid” column made literal.',
     '1B §1.10B'),

    # ---------------------------------------------------- women
    ('Women', r'Lakshmibai|Jhansi', 'Rani Lakshmibai', 'ledger C, row 1', '1B §1.10 and §1.23'),
    ('Women', r'Hazrat Mahal', 'Begum Hazrat Mahal', 'ledger C, row 2', '1B §1.10'),
    ('Women', r'Subhadra', 'Subhadra Kumari Chauhan', 'ledger C, row 3', '1B §1.23'),
    ('Women', r'Annie Besant', 'Annie Besant', 'ledger C, row 4', '1B §1.14'),
    ('Women', r'Sarojini', 'Sarojini Naidu', 'ledger C, row 5', '1B §1.16'),
    ('Women', r'Kasturba', 'Kasturba Gandhi', 'ledger C, row 6', '1B §1.16'),
    ('Women', r'Kamaladevi', 'Kamaladevi Chattopadhyay', 'ledger C, row 7', '1B §1.16'),
    ('Women', r'Amrit Kaur', 'Amrit Kaur', 'ledger C, row 8', '1B §1.20'),
    ('Women', r'Hansa Mehta', 'Hansa Mehta', 'ledger C, row 9', '1B §1.20'),
    ('Women', r'Sucheta', 'Sucheta Kripalani', 'ledger C, row 10', '1B §1.20'),
    ('Women', r'Durgabai', 'Durgabai Deshmukh', 'ledger C, row 11', '1B §1.20'),
]


def page_text(rel):
    raw = open(os.path.join(ROOT, rel), encoding='utf-8').read()
    # the text a reader sees, with tags removed and entities resolved
    t = re.sub(r'<(script|style)\b.*?</\1>', ' ', raw, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = (t.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
          .replace('&nbsp;', ' ').replace('&#8217;', '\u2019'))
    return re.sub(r'\s+', ' ', t)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--absent', action='store_true')
    ap.add_argument('--group')
    a = ap.parse_args(argv[1:])
    pages = {k: page_text(rel) for k, rel in PAGES}
    rows = []
    for group, pat, label, why, home in CANDIDATES:
        if a.group and a.group.lower() not in group.lower():
            continue
        rx = re.compile(pat, re.I)
        counts = {k: len(rx.findall(v)) for k, v in pages.items()}
        total = sum(counts.values())
        state = 'absent' if total == 0 else ('thin' if total <= 2 else 'present')
        rows.append({'group': group, 'label': label, 'why': why, 'home': home,
                     'counts': counts, 'total': total, 'state': state})
    if a.absent:
        for r in rows:
            if r['state'] != 'present':
                print(f"{r['state']:7s} {r['label']}")
        return 0
    groups = []
    for r in rows:
        if r['group'] not in groups:
            groups.append(r['group'])
    absent = [r for r in rows if r['state'] == 'absent']
    thin = [r for r in rows if r['state'] == 'thin']
    present = [r for r in rows if r['state'] == 'present']
    out = ['# What the chapter does not say: a gap scan', '',
           'Produced by `python3 tools/gap_scan.py`, which searches the two served pages for',
           'each candidate fact and counts what it finds. The candidate universe is the set of',
           'facts a chapter with this title, this date range and this syllabus is expected to',
           'be able to produce, not a list of curiosities.', '',
           f'**{len(rows)} candidates checked. Absent: {len(absent)}. Named once or twice and',
           f'nowhere explained: {len(thin)}. Carried: {len(present)}.**', '',
           '| group | checked | absent | thin | carried |', '|---|---:|---:|---:|---:|']
    for g in groups:
        sel = [r for r in rows if r['group'] == g]
        out.append(f"| {g} | {len(sel)} | {sum(1 for r in sel if r['state'] == 'absent')} | "
                   f"{sum(1 for r in sel if r['state'] == 'thin')} | "
                   f"{sum(1 for r in sel if r['state'] == 'present')} |")
    for g in groups:
        sel = [r for r in rows if r['group'] == g and r['state'] != 'present']
        if not sel:
            continue
        out += ['', f'## {g}', '', '| # | the fact | state | count part 1 / 2 / 3 | where it belongs |',
                '|---|---|---|---|---|']
        for i, r in enumerate(sel, 1):
            out.append(f"| {i} | **{r['label']}**. {r['why']} | {r['state']} | "
                       f"{r['counts']['1']} / {r['counts']['2']} / {r['counts']['3']} | {modernise(r['home'])} |")
        out.append('')
    out += ['', '## Carried, and not on this list', '',
            'These were found three times or more, which is not proof that they are explained,',
            'only that they are named. The ledger and the fact register are where the',
            'explanation is tested.', '']
    for g in groups:
        sel = [r for r in rows if r['group'] == g and r['state'] == 'present']
        if sel:
            out.append(f'- **{g}**: ' + '; '.join(r['label'] for r in sel) + '.')
    open(OUT, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print(f'wrote {os.path.relpath(OUT, ROOT)}')
    print(f'{len(rows)} checked, {len(absent)} absent, {len(thin)} thin, {len(present)} present')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
