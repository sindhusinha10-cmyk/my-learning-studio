#!/usr/bin/env python3
"""The events that must appear, chapter by chapter, with their consequence.

`events.py` finds every event-shaped sentence in the source. This file is the
editorial layer on top of it: the events a chapter is actually read for, each
with the one line that says what it changed, and the kind of visual that can
carry it.

    (year, what happened, what it changed, visual, part)

`visual` is one of:
    IMAGE      a scene — a battle, a crowd, a room. Generated, never carrying a fact.
    DIAGRAM    a relation — order, layers, a fork, a trade-off. SVG, from figkit.
    TIMELINE   a sequence of instruments on one axis. SVG.
    MAP        a place. SVG, hand-drawn from data.

A row here overrides the detector. An event in the source that is *not* here is
still printed in the visual plan, under "detected, not curated", so the choice
is visible rather than silent.
"""

CURATED = {
    '01': [
        (1757, 'Battle of Plassey',
         'The Company wins Bengal and stops being only a trading body',
         'IMAGE', 1),
        (1764, 'Battle of Buxar; the diwani of 1765',
         'Revenue and civil justice of Bengal, Bihar and Orissa pass to the Company — '
         'it becomes diwan, and therefore a government',
         'IMAGE', 1),
        (1772, 'The Company asks Parliament for a loan',
         'A private corporation that cannot pay its debts but rules a province — the '
         'fact that made the Regulating Act necessary',
         'DIAGRAM', 1),
        (1773, 'Regulating Act 1773',
         'First parliamentary control; Governor of Bengal becomes Governor-General; '
         'Council of four; Supreme Court at Calcutta',
         'DIAGRAM', 1),
        (1781, 'Amending Act (Act of Settlement)',
         'Ends the war between the Supreme Court and the Governor-General-in-Council',
         'DIAGRAM', 1),
        (1784, "Pitt's India Act",
         'A Board of Control in London; the Company keeps patronage, the Crown keeps '
         'policy — "double government"',
         'DIAGRAM', 2),
        (1813, 'Charter Act 1813',
         'Monopoly ends except in tea and China trade; Rs 1 lakh a year for education',
         'TIMELINE', 2),
        (1833, 'Charter Act 1833',
         'Final centralisation: Governor-General of India, all law-making vested in him, '
         'a Law Member, and Indians admitted to office',
         'DIAGRAM', 2),
        (1853, 'Charter Act 1853',
         'First open competition for the civil service (Macaulay Committee, 1854); '
         'legislation separated from administration',
         'DIAGRAM', 2),
        (1857, 'The Revolt',
         'Destroys the Company’s legitimacy: a trading body cannot be trusted with an army',
         'IMAGE', 3),
        (1858, 'Government of India Act 1858',
         'Crown rule: Secretary of State, Viceroy, and the end of double government',
         'DIAGRAM', 3),
        (1861, 'Indian Councils Act 1861',
         'Portfolio system; Indians nominated to the legislative council — the first '
         'Indian in a law-making body',
         'DIAGRAM', 3),
        (1892, 'Indian Councils Act 1892',
         'Indirect election in name; the right to discuss the budget',
         'DIAGRAM', 3),
        (1905, 'Partition of Bengal and the Swadeshi movement',
         'A local administrative decision becomes a national movement — the first mass '
         'agitation, and the reason for separate electorates four years later',
         'IMAGE', 3),
        (1909, 'Indian Councils Act 1909 (Morley-Minto)',
         'Separate electorates for Muslims — a communal answer to a nationalist problem',
         'DIAGRAM', 4),
        (1919, 'Government of India Act 1919',
         'Dyarchy in the provinces; bicameral centre; the first direct election',
         'DIAGRAM', 4),
        (1919, 'Rowlatt Act and Jallianwala Bagh',
         'Turns dyarchy from a concession into a grievance; the Non-Cooperation movement '
         'follows',
         'IMAGE', 4),
        (1928, 'Simon Commission and the Nehru Report',
         'No Indian member; boycott; the first Indian draft constitution answers it',
         'DIAGRAM', 4),
        (1932, 'Communal Award and the Poona Pact',
         'Separate electorates for Depressed Classes replaced by reserved seats — '
         'the origin of the reserved-constituency device',
         'IMAGE', 4),
        (1935, 'Government of India Act 1935',
         'Provincial autonomy; three lists; a federation that never came into being',
         'DIAGRAM', 4),
        (1947, 'Indian Independence Act 1947',
         'Dominion status, partition, and the lapse of paramountcy — the slate the '
         'Constituent Assembly inherited',
         'DIAGRAM', 4),
    ],
    '08b': [
        (1950, 'Articles 14 to 22 come into force',
         'Equality as a test rather than a sameness; the enabling clauses sit inside '
         'the right they qualify',
         'DIAGRAM', 1),
        (1951, '*Champakam Dorairajan* and the First Amendment',
         'A communal quota in Madras is struck down; Parliament answers with Article '
         '15(4) in the same year',
         'DIAGRAM', 2),
        (1952, '*Anwar Ali Sarkar*',
         'Classification must rest on an intelligible differentia with a rational '
         'nexus — the two-gate test is named',
         'DIAGRAM', 1),
        (1974, '*E.P. Royappa*',
         'Arbitrariness becomes a ground of its own, independent of classification',
         'DIAGRAM', 1),
        (1978, '*Maneka Gandhi*',
         'Procedure must be fair, just and reasonable; Article 21 stops being a '
         'shell',
         'DIAGRAM', 3),
        (1985, '*Olga Tellis*',
         'Livelihood is part of life; the pavement dweller has a claim against the '
         'municipality',
         'DIAGRAM', 3),
        (1992, '*Indra Sawhney*',
         'The 50 per cent ceiling, the creamy layer, and the end of reservation in '
         'promotions',
         'DIAGRAM', 2),
        (2005, '93rd Amendment and Article 15(5)',
         'Reservation in private aided institutions, after *P.A. Inamdar*',
         'DIAGRAM', 2),
        (2017, '*Puttaswamy*',
         'Privacy is read into Article 21; proportionality becomes the test for any '
         'State restriction',
         'DIAGRAM', 3),
        (2019, '103rd Amendment and Article 15(6)',
         'Ten per cent for economically weaker sections — a class defined by means, '
         'not by caste',
         'DIAGRAM', 2),
        (2021, '*Maratha* reservation and the 105th Amendment',
         'States get back the power to identify socially and educationally backward '
         'classes',
         'DIAGRAM', 2),
        (2022, '*Janhit Abhiyan*',
         'EWS reservation upheld; the 50 per cent ceiling is held not to be inflexible',
         'DIAGRAM', 2),
        (2024, '*Davinder Singh*',
         'Sub-classification within the Scheduled Castes is permitted — the benefit '
         'must reach the sub-group that never got it',
         'DIAGRAM', 2),
        (2025, '*Tanvi Behl*',
         'Domicile-based reservation in postgraduate medical admissions is struck down',
         'DIAGRAM', 2),
    ],
}

# the images each chapter needs, written as scenes rather than subjects
SCENES = {
    '01': [
        ('01-I1', 'Buxar, 1764',
         'A Mughal-era battlefield at dawn in the plains of Bihar: Company sepoys in '
         'red coats in loose formation, Mughal cavalry and matchlock men behind an '
         'earthwork, an elephant with a howdah in the middle distance, dust and low '
         'sun, no flags with symbols, no text', 1),
        ('01-I2', 'The Revolt, 1857',
         'A North Indian cantonment in 1857: sepoys breaking formation, a mounted '
         'officer trying to hold the line, a burning bungalow behind, families and '
         'camp followers in the middle distance, smoke, no text', 3),
        ('01-I3', 'Jallianwala Bagh, 1919',
         'A walled open ground in Amritsar seen from above, a dense crowd seated and '
         'standing, narrow entry lanes, one figure at the wall, dust, harsh afternoon '
         'light, restrained — no bodies, no blood, no text', 4),
        ('01-I4', 'Round Table, 1931',
         'A long table in a London room, three rows of Indian delegates in achkan and '
         'turban beside British ministers in dark suits, tall windows, papers and '
         'inkstands, no text', 4),
        ('01-I5', 'The Partition of Bengal, 1905',
         'A crowded bazaar street in Bengal in 1905: a notice pasted on a wall with a '
         'small crowd reading it, a boy holding up a handbill, a shopkeeper pulling '
         'down a shutter, bolts of mill cloth piled outside a shop, monsoon light, '
         'no legible writing on the notice, no text', 3),
        ('01-I6', 'The Simon Commission arrives, 1928',
         'A railway platform in an Indian city in 1928: a line of policemen holding '
         'back a large crowd, black flags raised above the crowd, a few men in '
         'western suits on the platform, steam from a stopped train, high contrast '
         'afternoon light, no legible slogans, no text', 4),
        ('01-I7', 'The Poona Pact, 1932',
         'An Indian prison courtyard in 1932 under a canvas awning: two groups seated '
         'across a plain table, one side in white caps and cotton shawls, the other '
         'in dark coats, a document and an inkpot between them, guards standing back, '
         'flat hot light, no text', 4),
        ('01-I8', 'The Flag Satyagraha, Jabalpur, 1923',
         'Satyagrahis climbing the Town Hall steps in Jabalpur to hoist a hand-spun tricolour, '
         'colonial police with lathis below, a dense crowd in the square, morning light, no '
         'lettering, no flags with modern party symbols', 6),
        ('01-I9', 'The Treaty of Allahabad, 1765',
         'A Mughal ceremonial pavilion at Allahabad: a Mughal emperor seated on a low throne '
         'handing a rolled farman to a British officer in eighteenth-century dress, Persian '
         'scribes, red-coated sepoys at the edge of the tent, dust and shafts of light, no '
         'lettering', 1),
        ('01-I11', 'Cossijurah, 1779',
         'A dusty Bengal village street at dusk in 1779: a group of armed Company sepoys with '
         'muskets standing across the road, facing three British court bailiffs in dark coats '
         'holding rolled writs, a mounted Indian landholder and villagers watching from a '
         'mud-walled compound, no lettering', 1),
        ('01-I10', 'The Simla Deputation, 1906',
         'A viceregal reception room in Simla: a delegation of thirty-odd men in sherwanis and '
         'turbans presenting a written address to a British viceroy seated at a table, tall '
         'windows with pine forest beyond, heavy drapes, gaslight, no lettering', 4),
        ('01-P01-TILKA-MANJHI', 'Tilka Manjhi, 1784',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P02-COSSIJURAH', 'Cossijurah, 1779',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P03-ASSEMBLY-FIRST-SITTING', 'The Constituent Assembly, 9 December 1946',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P04-BUXAR', 'Buxar, 1764',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P05-TROOPS-AND-VILLAGERS', 'The suppression of a rising',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P06-CHARAN-PADUKA', 'Charan Paduka, 14 January 1931',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P07-ASSEMBLY-ADOPTION', 'The Assembly, 26 November 1949',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P08-SIMLA-DEPUTATION', 'The Simla Deputation, 1906',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P09-SIMON-COMMISSION', 'The Simon Commission, 1928',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P10-ALLAHABAD-1765', 'The Treaty of Allahabad, 1765',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P11-HOARE-COMMITTEE', 'The Joint Select Committee, 1933',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P12-INDIAN-MEMBERS', 'The first Indian members',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P13-NANDAKUMAR', 'The trial of Nandakumar, 1775',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P14-KARACHI-1931', 'Karachi, 1931',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P15-CRIPPS', 'The Cripps Mission, 1942',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P16-CORNWALLIS', 'Cornwallis and the override, 1786',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P17-MACAULAY-PENAL-CODE', 'Macaulay and the Penal Code',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P18-BIRSA-MUNDA', 'Birsa Munda, 1899',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P19-SELECT-COMMITTEE', 'The Select Committee, 1772',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P20-SHANKAR-SHAH', 'Shankar Shah and Raghunath Shah, 1857',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P21-COMMUNAL-AWARD-TALKS', 'The talks of 1932',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P22-INDIGO', 'The indigo refusal, 1859',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P23-HOUSE-OF-LORDS', 'The Lords, December 1783',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P24-CABINET-MISSION', 'The Cabinet Mission, 1946',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P25-POONA-PACT', 'The Poona Pact, 1932',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P26-NORTH-1773', 'Lord North, 1773',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P27-ILBERT-BILL', 'The Ilbert Bill, 1883',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P28-FLAG-SATYAGRAHA', 'The Flag Satyagraha, 1923',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P29-BHAGNADIH', 'Bhagnadih, 30 June 1855',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P30-1935-BILL', 'The bill of 1935',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P31-JALLIANWALA', 'Jallianwala Bagh, 1919',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P32-REVENUE-AND-FAMINE', 'Revenue and famine, 1770',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
        ('01-P33-BETUL', 'The jungle satyagraha, 1930',
         'A reconstruction of the scene. The caption carries the names, the '
         'offices and the dates.', 1),
    ],
    '08b': [
        ('08b-I1', 'The Constituent Assembly, 1949',
         'A large hall with a curved seating bank, members in white and Gandhi caps, a '
         'raised table with the draft Constitution open, a single speaker at a '
         'microphone, afternoon light through high windows, no text', 1),
        ('08b-I2', 'The queue',
         'A plain government office verandah in a small Indian town: a queue of men and '
         'women of different ages and dress waiting at a counter, a clerk at a ledger, '
         'a ceiling fan, muted light — ordinary, not pitiful, no text', 3),
        ('08b-I3', 'The courtroom',
         'The interior of the Supreme Court of India: a high bench of five judges in '
         'robes seen from the well of the court, advocates in black gowns at two '
         'tables, a packed gallery behind, cool light from the colonnade, no text',
         3),
        ('08b-I4', 'The amendment',
         'The two houses of an Indian parliament in joint sitting, seen from the '
         'Speaker gallery: members rising, a marshalled aisle, the chair in the '
         'centre, warm lamplight under a high dome, no text, no legible banners', 2),
    ],
}
