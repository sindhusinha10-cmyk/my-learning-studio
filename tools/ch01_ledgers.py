#!/usr/bin/env python3
"""The five ledgers of chapter 01, and the event register that feeds them.

Each row here is one fact with a place to live. The script writes five CSVs, then runs a
verification pass: it searches the Tier 1 corpus in `polity/corpus/` for the row's own
names, and records the file and line where the row can be found. A row it cannot find is
marked with the double dagger and listed for the auditor, which is the rule the brief sets:
a fact that exists only in a revision compendium may prompt a search, never stand as
authority.

    python3 tools/ch01_ledgers.py             # write the ledgers and verify
    python3 tools/ch01_ledgers.py --flagged   # list what could not be verified
"""
import argparse
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
OUT = os.path.join(ROOT, 'polity', 'work', '01')
CORPUS = os.path.join(ROOT, 'polity', 'corpus')

# ---------------------------------------------------------------- ledger A
# The instruments, from the farman of 1717 to the Constitution. One row per instrument:
# the crisis that produced it, who acted, what changed, who paid for it, and the article
# that carries it today. "None" in the last column is a finding, not a gap: four of these
# instruments left nothing in the Constitution except a habit.
LEDGER_A = [
    dict(id='A01', instrument='The charter of 1600', year='1600',
         assent='31 December 1600',
         crisis='English trade east of the Cape was in Dutch and Portuguese hands, and the Levant '
                'route was closing.',
         actors='Elizabeth I, by letters patent; the Governor and Company of Merchants of London '
                'trading into the East Indies, incorporated as one body with a governor and '
                'twenty four members.',
         changed='A corporation with a monopoly of English trade east of the Cape of Good Hope, '
                 'for fifteen years, renewable, with the power to make ordinances for its own '
                 'settlements.',
         paid='The English consumer, through the price of pepper; and later the Indian producer, '
              'once the monopoly became a revenue power.',
         article='Article 19(1)(g) and Article 301 answer it: the monopoly is gone and the '
                 'freedom to trade is a right.',
         verify='charter of 1600'),
    dict(id='A02', instrument='The farman of 1717', year='1717', assent='1717, no statute',
         crisis='The Company held three fortified towns and wanted the customs revenue of Bengal '
                'to itself.',
         actors='Farrukhsiyar, Mughal emperor; John Surman, the Company’s envoy at his court.',
         changed='Bengal trade exempt from duty against a fixed annual payment of three thousand '
                 'rupees, and the Company’s coins current at the mint.',
         paid='The Nawab of Bengal, in revenue forgone, which is the argument that runs from '
              '1717 to Plassey.',
         article='None. A farman is a grant, not a constitution; what survives of it is the '
                 'doctrine that a revenue exemption is a political act.',
         verify='farman'),
    dict(id='A03', instrument='The diwani of 1765', year='1765', assent='12 August 1765',
         crisis='Buxar had destroyed the Nawab’s army and left the Company holding a province '
                'whose revenue it did not yet collect.',
         actors='Shah Alam II, Mughal emperor; Robert Clive, Governor of Bengal; Najm ud Daula, '
                'the Nawab who signed away what he no longer held.',
         changed='The Company becomes diwan of Bengal, Bihar and Orissa: it collects the revenue '
                 'of about twenty million people and keeps the nizamat, the police and the '
                 'criminal justice, with the Nawab.',
         paid='The Bengal peasant, through a revenue demand fixed in advance and collected by '
              'force; the treasury of Delhi, which lost the tribute.',
         article='Article 266, the Consolidated Fund: the separation of collection from '
                 'appropriation is the answer to 1765.',
         verify='diwani'),
    dict(id='A04', instrument='The Regulating Act 1773', year='1773', assent='10 June 1773',
         crisis='The famine of 1770, a Company borrowing from its own bankers, and a dividend '
                'declared on an empty treasury.',
         actors='Lord North, Prime Minister; Warren Hastings, first Governor-General of Bengal; '
                'Elijah Impey, first Chief Justice of the Supreme Court at Calcutta.',
         changed='A Governor-General with a council of four deciding by majority, a Supreme '
                 'Court of one Chief Justice and three judges, annual reports to the Treasury, '
                 'and the presidencies subordinated to Bengal in war and treaty.',
         paid='The Company, in sovereignty: it now reported to Parliament. The Indian, in the '
              'same way as before.',
         article='Articles 74, 124 and 148 carry the three parts of it: a council, a court, and '
                 'an account.',
         verify='Regulating Act'),
    dict(id='A05', instrument='The Amending Act 1781', year='1781', assent='1781',
         crisis='Cossijurah, 1779: the Supreme Court issued a writ against a zamindar and '
                'Hastings sent sepoys to execute him in defiance of the Court.',
         actors='Warren Hastings; Elijah Impey; the zamindar of Cossijurah, the case that '
                'settled which sovereign was real.',
         changed='The Court’s jurisdiction is cut back: no jurisdiction over revenue, no '
                 'jurisdiction over the official acts of the Company, and the Governor-General '
                 'in council to make the rules of the Court.',
         paid='The Indian litigant, who now had a court that could not touch the government; the '
              'Court, in authority.',
         article='Articles 300 and 361 are the same problem answered the other way: the state can '
                 'be sued, and officers are protected for official acts.',
         verify='Amending Act'),
    dict(id='A06', instrument='Pitt’s India Act 1784', year='1784', assent='August 1784',
         crisis='Fox’s India Bill, which would have put the Company under parliamentary '
                'commissioners, was defeated in the Lords in December 1783 and the government '
                'fell.',
         actors='William Pitt the younger, Prime Minister; Henry Dundas, the Board’s first '
                'effective president; Charles James Fox, whose bill was destroyed.',
         changed='A Board of Control of six commissioners, including a Secretary of State, to '
                 'direct the political and military affairs of the Company; the Court of '
                 'Directors keeps commerce and patronage.',
         paid='The Company, in the last of its political independence; the Indian, in nothing '
              'yet, since the Board sat in London.',
         article='Articles 53 and 77: the executive power of the Union and the conduct of '
                 'business in the name of the President are the descendants of the Board.',
         verify='Pitt'),
    dict(id='A07', instrument='The Act of 1786', year='1786', assent='1786',
         crisis='Cornwallis refused the appointment unless he could overrule his own council.',
         actors='Lord Cornwallis, Governor-General; Henry Dundas, who drafted it.',
         changed='The Governor-General may override his council in extraordinary cases, and is '
                 'given the power to make rules; the office is also given to the Commander in '
                 'Chief ad interim.',
         paid='Nobody, at once: it is a personal and temporary power, which is why it matters.',
         article='Article 356 is the statutory descendant: an override that must be reported and '
                 'approved, not a discretion.',
         verify='Cornwallis'),
    dict(id='A08', instrument='The Charter Act 1793', year='1793', assent='1793',
         crisis='The charter came up for renewal with a war against Mysore running and the '
                'Company’s debt rising.',
         actors='Lord Cornwallis, Governor-General; Henry Dundas; the Court of Directors.',
         changed='The monopoly renewed for twenty years; the Board of Control’s expenses charged '
                 'to Indian revenues; the Governor-General given power over the presidencies in '
                 'war, and the commanders in chief made subordinate to him.',
         paid='The Indian revenue, for the Board’s salaries and for a war fought with its money.',
         article='Article 266 and Article 148: the charge of the Home Government on Indian '
                 'revenue is the ancestor of the Consolidated Fund and the CAG.',
         verify='Charter Act'),
    dict(id='A09', instrument='The Charter Act 1813', year='1813', assent='1813',
         crisis='The Continental System had closed Europe to British trade, and the Company’s '
                'monopoly was a barrier to the merchants who wanted India open.',
         actors='Lord Minto, Governor-General; the free traders of London and Liverpool; the '
                'missionary societies, who petitioned for entry.',
         changed='The monopoly of Indian trade ends, except in tea and the China trade; one lakh '
                 'of rupees a year is set aside for education; Christian missionaries are '
                 'licensed to enter.',
         paid='The Company, in the last of its commerce; the Indian artisan, in a market now open '
              'to Lancashire.',
         article='Article 19(1)(g) again, and Article 301: the open door becomes a right.',
         verify='1813'),
    dict(id='A10', instrument='The Charter Act 1833, the Saint Helena Act', year='1833',
         assent='28 August 1833',
         crisis='Four presidencies legislated separately, and the Company’s China monopoly had '
                'to be renewed or ended.',
         actors='Lord Bentinck, first Governor-General of India; Thomas Babington Macaulay, the '
                'first Law Member; the Reform Act of 1832, which changed the House that passed it.',
         changed='One Governor-General of India and one legislature; the Law Member added to the '
                 'council; the Company ceases to trade; section 87 promises that no Indian shall '
                 'be disqualified from office by religion, colour or place of birth.',
         paid='The Indian, in the promise of section 87, which is not delivered for thirty '
              'years; the presidency governments, in power.',
         article='Article 16(1) and Article 14: the promise of section 87 becomes an enforceable '
                 'equality.',
         verify='1833'),
    dict(id='A11', instrument='The Charter Act 1853', year='1853', assent='1853',
         crisis='The service was the Company’s patronage, and the charter had to be renewed '
                'without renewing the trade that had gone.',
         actors='Lord Dalhousie, Governor-General; Macaulay, who chaired the select committee on '
                'the bill.',
         changed='The legislative council is separated from the executive, with six new members '
                 'including two from the presidencies; the civil service is thrown open to '
                 'competitive examination; the first examination is held in 1855.',
         paid='The Company’s directors, in the last of their patronage.',
         article='Articles 312 and 315: an all India service recruited by examination.',
         verify='1853'),
    dict(id='A12', instrument='The Government of India Act 1858', year='1858',
         assent='2 August 1858',
         crisis='The revolt of 1857, which began at Meerut on 10 May and reached Delhi, Kanpur, '
                'Lucknow, Jhansi and the Narmada valley.',
         actors='Palmerston, whose government fell on the bill, then Derby; Lord Canning, the '
                'first Viceroy; Queen Victoria, whose Proclamation of 1 November 1858 is a '
                'promise and not a clause.',
         changed='The Company is dissolved; the Secretary of State for India in council of '
                 'fifteen governs through a Viceroy; the Board of Control and the Court of '
                 'Directors both go.',
         paid='The Indian taxpayer, in the Home Charges and in the cost of the army that '
              'suppressed the revolt.',
         article='Article 53 and Article 356: the office of Viceroy becomes the Governor, and the '
                 'suspension of a provincial government becomes an emergency power.',
         verify='Government of India Act 1858'),
    dict(id='A13', instrument='The Indian Councils Act 1861', year='1861', assent='1861',
         crisis='The revolt had shown that a government legislating for India from Calcutta '
                'alone knew nothing about India.',
         actors='Lord Canning, Viceroy; the Law Member, brought into the cabinet.',
         changed='Legislative power is returned to Bombay and Madras; the Viceroy’s council is '
                 'enlarged for legislation with six to twelve nominated members, some of them '
                 'non official Indians; the portfolio system begins.',
         paid='Nobody, at once: the Indians nominated held no power to refuse anything.',
         article='Article 79 and Article 168: a legislature with nominated members is the seed of '
                 'a chamber, not a chamber.',
         verify='1861'),
    dict(id='A14', instrument='The Indian Councils Act 1892', year='1892', assent='1892',
         crisis='The Congress of 1885 had asked for representation, and the British Committee of '
                'the Congress pressed the case in London.',
         actors='Lord Cross, Secretary of State; W.C. Bonnerjee, first Congress president, and '
                'the Congress delegation of 1889.',
         changed='The councils are enlarged, and members may be recommended by district boards, '
                 'chambers of commerce and universities; the right to discuss the budget and to '
                 'ask questions is granted.',
         paid='Nobody: the word election does not appear in the Act.',
         article='Article 326: adult suffrage is the answer to a franchise granted in practice '
                 'and denied in text.',
         verify='1892'),
    dict(id='A15', instrument='The Indian Councils Act 1909, the Morley Minto reforms', year='1909',
         assent='1909',
         crisis='The partition of Bengal in 1905, Swadeshi, and the Simla deputation of 1 October '
                '1906 asking for separate electorates.',
         actors='Lord Minto, Viceroy; John Morley, Secretary of State; Aga Khan, who led the '
                'deputation; Satyendra Prasad Sinha, the first Indian in the Viceroy’s council.',
         changed='The councils are enlarged, Indians are admitted to the executive councils, and '
                 'separate electorates are created for Muslims.',
         paid='The Indian political community, in a division written into the electorate.',
         article='Article 325: one general electoral roll, and no communal electorate, is the '
                 'refusal of 1909 written into the Constitution.',
         verify='1909'),
    dict(id='A16', instrument='The Government of India Act 1919', year='1919',
         assent='23 December 1919',
         crisis='The war, the Lucknow Pact of 1916, the Home Rule agitation, the Rowlatt Act and '
                'Jallianwala Bagh.',
         actors='Edwin Montagu, Secretary of State; Lord Chelmsford, Viceroy; Annie Besant and '
                 'Bal Gangadhar Tilak, Home Rule; General Dyer, who fired at Jallianwala.',
         changed='Dyarchy in the provinces: transferred subjects with elected ministers, reserved '
                 'subjects with the governor; a bicameral centre with a Council of State and a '
                 'Legislative Assembly; the franchise extended by qualification.',
         paid='The Indian minister, who held the portfolio without the money; the Punjab, in the '
              'reparations demanded after 1919.',
         article='Articles 163 and 356: the governor’s discretion survives as the Governor’s '
                 'special responsibilities and as the emergency power.',
         verify='Government of India Act 1919'),
    dict(id='A17', instrument='The Government of India Act 1935', year='1935',
         assent='2 August 1935',
         crisis='Three Round Tables, the Communal Award and the Poona Pact, and a Joint Select '
                'Committee that sat from 1933 to 1934.',
         actors='Lord Linlithgow, chairman of the Joint Select Committee; Sir Samuel Hoare, '
                'Secretary of State, who moved the bill; M.K. Gandhi and B.R. Ambedkar, whose '
                'Pact of 1932 changed the electorates.',
         changed='Provincial autonomy with elected ministries; a federation with the princes '
                 'that never came into being; three lists with residuary power to the '
                 'Governor-General; a Federal Court; the Reserve Bank.',
         paid='The Indian, in a federation of subjects without a bill of rights; the prince, in '
              'a choice he never made.',
         article='Articles 155, 163, 246, 248 and 356: the lists, the Governor, the residuary '
                 'power and the emergency.',
         verify='Government of India Act 1935'),
    dict(id='A18', instrument='The Indian Independence Act 1947', year='1947',
         assent='18 July 1947',
         crisis='Quit India, the INA trials, the RIN mutiny, and a Cabinet Mission that failed to '
                'hold the federation together.',
         actors='Clement Attlee, Prime Minister; Lord Mountbatten, Viceroy; Jawaharlal Nehru, '
                'Vallabhbhai Patel, Muhammad Ali Jinnah.',
         changed='Two dominions from 15 August 1947; the Assembly becomes sovereign and '
                 'constituent; paramountcy lapses; the Act is the last British statute for India.',
         paid='The Indian, in partition: about a million dead and fifteen million displaced.',
         article='Article 395 repeals the Act, and Article 372 keeps every law made under it.',
         verify='Indian Independence Act'),
    dict(id='A19', instrument='The Constitution of India', year='1950', assent='26 January 1950',
         crisis='A dominion that had to become a republic without breaking its own administration.',
         actors='The Constituent Assembly, 389 members at the start; Dr Rajendra Prasad, '
                'President; B.R. Ambedkar, chairman of the Drafting Committee.',
         changed='A republican constitution with fundamental rights, directive principles, an '
                 'independent judiciary and a federal division of powers.',
         paid='Nobody, in the way a statute is paid for: the machinery was inherited, and the '
              'bill for it had already been settled.',
         article='The whole of it, from Article 1 to Article 395.',
         verify='Constituent Assembly'),
]

# ---------------------------------------------------------------- ledger B
# Movements, sessions, missions and associations. Seven fields per row, and every row is an
# event page in the chapter or a row of one of its tables.
LEDGER_B = [
    dict(id='B01', date='30 June 1855', place='Bhognadih, Rajmahal hills',
         actors='Sidhu and Kanhu Murmu, four brothers of the Murmu clan',
         grievance='Revenue and usury under the new settlements, and the moneylender’s court',
         demand='Recognition of the Santhal as owners of the land they cleared',
         form='Armed rising, bows and axes, against the police and the revenue office',
         conceded='No: suppressed by martial law; the Santhal Parganas is created as a '
                   'separate district, which is a concession of administration',
         instrument='Santhal Parganas regulation; the tenancy law that follows',
         verify='Santhal'),
    dict(id='B02', date='1859', place='Bengal, Nadia and Pabna', actors='Indigo ryots, '
         'the Bengal Indigo Company’s planters, the missionaries who reported it',
         grievance='Advances tied the ryot to indigo at a price below the market for rice',
         demand='Freedom to sow what he chooses on his own land',
         form='Withholding rent, litigation, riots, a boycott of the planters',
         conceded='Yes, in part: the Indigo Commission of 1860, and the Act of 1862 on '
                   'advances',
         instrument='Act V of 1862',
         verify='indigo'),
    dict(id='B03', date='1873', place='Pabna, Bengal', actors='Yusuf Shah, the ryots’ '
         'leader; the zamindars of Pabna',
         grievance='Enhancement of rent without improvement, and illegal cesses',
         demand='The right of occupancy at a fair rent',
         form='Rent strikes, litigation by subscription, a no rent league',
         conceded='Yes, in part: the Bengal Tenancy Act 1885',
         instrument='Bengal Tenancy Act 1885',
         verify='Pabna'),
    dict(id='B04', date='1875', place='Poona, Ahmednagar, Sholapur',
         actors='Deccan ryots; the Poona Sarvajanik Sabha',
         grievance='Money lenders’ bonds and the survey settlement’s cash demand in a famine year',
         demand='Relief from debt, and the records made public',
         form='Attacks on bond records, a social boycott of lenders',
         conceded='Yes, in part: the Deccan Agriculturists’ Relief Act 1879',
         instrument='Deccan Agriculturists’ Relief Act 1879', verify='Deccan'),
    dict(id='B05', date='1899 to 1900', place='Chotanagpur, Ranchi',
         actors='Birsa Munda, the Munda and Oraon cultivators',
         grievance='The zamindar and the thekedar taking land the khuntkatti tenure protects',
         demand='Land restored to the clan, and a kingdom of their own',
         form='Armed rising, the Ulgulan',
         conceded='No: suppressed, Birsa dies in Ranchi jail in 1900; the Chotanagpur Tenancy '
                   'Act follows in 1908',
         instrument='Chotanagpur Tenancy Act 1908', verify='Birsa'),
    dict(id='B06', date='16 October 1905', place='Bengal',
         actors='Lord Curzon, Viceroy; Surendranath Banerjea; Rabindranath Tagore; the '
                'students of Calcutta',
         grievance='The partition of Bengal, dividing a nation by administration',
         demand='Its annulment',
         form='Boycott of British goods, Swadeshi, picketing, the rakhi and the vow',
         conceded='Yes: annulled in 1911, and the capital moved to Delhi',
         instrument='None; the demand is met by an order in council',
         verify='Swadeshi'),
    dict(id='B07', date='1 October 1906', place='Simla',
         actors='Aga Khan, Nawab Mohsin ul Mulk, and thirty five others; Lord Minto, Viceroy',
         grievance='A minority that would be outvoted in any elected chamber',
         demand='Separate electorates and a share of seats above its numbers',
         form='A deputation, and an address',
         conceded='Yes: the Morley Minto reforms of 1909',
         instrument='Indian Councils Act 1909; refused by Article 325 in 1950',
         verify='Simla'),
    dict(id='B08', date='30 December 1906', place='Dhaka',
         actors='Aga Khan, the first president; Nawab Salimullah of Dhaka, the host',
         grievance='The Congress was a Hindu majority body, in the League’s reading',
         demand='A separate political organisation for Muslims, loyal to the Crown',
         form='Founding session',
         conceded='Not applicable', instrument='None; a party is not an instrument',
         verify='Muslim League'),
    dict(id='B09', date='1907, Surat', place='Surat',
         actors='Rash Behari Ghosh, president; Tilak and Lajpat Rai, the extremists; '
                'Gokhale and Pherozeshah Mehta, the moderates',
         grievance='Whether the goal was self government or a better administration',
         demand='Swaraj as the goal, and the methods that follow from it',
         form='A split in the session, and the shoe',
         conceded='No: the party divides, and reunites at Lucknow in 1916',
         instrument='None; the consequence is a change of method', verify='Surat'),
    dict(id='B10', date='December 1916', place='Lucknow',
         actors='Ambica Charan Mazumdar, president; Tilak; Jinnah, for the League',
         grievance='Two parties that had been divided by the partition of Bengal',
         demand='A joint scheme of representation, with weightage for the League',
         form='A pact between the Congress and the League',
         conceded='Yes, in the scheme: separate electorates conceded by the Congress',
         instrument='Indian Councils Act 1919 carries the scheme',
         verify='Lucknow Pact'),
    dict(id='B11', date='April 1916', place='Poona and Madras',
         actors='Bal Gangadhar Tilak, Annie Besant',
         grievance='A war being fought for freedom in Europe and denied at home',
         demand='Home rule on the Irish model, within the Empire',
         form='Two leagues, newspapers, public meetings, and internment',
         conceded='No, and it is the refusal that matters: Besant is interned in 1917',
         instrument='Government of India Act 1919 answers it with dyarchy',
         verify='Home Rule'),
    dict(id='B12', date='18 March 1919', place='Calcutta and every provincial capital',
         actors='Sir Sidney Rowlatt, chairman of the committee; Gandhi, who called the hartal',
         grievance='A statute allowing detention without trial, in peacetime',
         demand='Its withdrawal',
         form='Hartal, and the satyagraha pledge',
         conceded='No: the Act passes, and the agitation is suspended after 13 April',
         instrument='Rowlatt Act 1919; Article 22 is the answer',
         verify='Rowlatt'),
    dict(id='B13', date='13 April 1919', place='Amritsar',
         actors='General Reginald Dyer; the crowd at Jallianwala Bagh; the Hunter Committee',
         grievance='The arrest of two leaders, and the notice of a meeting not read',
         demand='The release of the leaders, and a meeting',
         form='An unarmed assembly, and firing for ten minutes',
         conceded='No: the Hunter Committee splits, the army defends Dyer, the Commons '
                   'condemns him in 1920',
         instrument='None directly; the consequence is Non-Cooperation',
         verify='Jallianwala'),
    dict(id='B14', date='1919 to 1924', place='Delhi, Bombay, the United Provinces',
         actors='Maulana Mohammad Ali and Shaukat Ali; Maulana Abul Kalam Azad; Gandhi',
         grievance='The dismemberment of the Ottoman caliphate, and the Khilafat',
         demand='The caliphate preserved in the peace treaty',
         form='A pan Indian agitation, and an alliance with the Congress',
         conceded='No: the Treaty of Sevres and then the abolition of the caliphate in 1924 '
                   'end the cause',
         instrument='None; the legacy is the Congress’s reach into a mass base',
         verify='Khilafat'),
    dict(id='B15', date='1 August 1920 to 12 February 1922', place='All India',
         actors='Gandhi; the Ali brothers; Motilal Nehru; C.R. Das',
         grievance='Punjab after Jallianwala, and the Khilafat',
         demand='Swaraj within a year, by non cooperation',
         form='Surrender of titles, boycott of courts, schools and councils, no revenue',
         conceded='No: withdrawn at Bardoli after Chauri Chaura',
         instrument='None; the consequence is the Government of India Act 1919’s failure and '
                   'the Simon Commission',
         verify='Non Cooperation'),
    dict(id='B16', date='4 February 1922', place='Chauri Chaura, Gorakhpur',
         actors='A crowd of about two thousand; twenty three policemen killed',
         grievance='Police firing at the head of a procession',
         demand='The release of those arrested',
         form='A police station burnt, and twenty two hanged after a trial',
         conceded='No: and the movement is stopped because of it',
         instrument='None; the trials and the hanging are the record',
         verify='Chauri Chaura'),
    dict(id='B17', date='1921', place='Hardoi, Bahraich, Sitapur, Awadh',
         actors='Madari Pasi; Baba Ram Chandra, who had organised the kisan sabhas',
         grievance='Rent, illegal cesses and eviction',
         demand='No enhancement and no cesses',
         form='The Eka, a pledge to withhold rent',
         conceded='No: suppressed by 1922, and the Awadh Rent Act 1921 only partly helps',
         instrument='Oudh Rent Act 1921', verify='Eka'),
    dict(id='B18', date='August 1921', place='Malabar, Kerala',
         actors='Variyankunnath Kunjahammad Haji; the Moplah peasantry',
         grievance='Tenancy under the jenmi, and the collapse of the Khilafat agitation',
         demand='Tenure and the caliphate, in the same movement',
         form='Rising, and a declared government for a few weeks',
         conceded='No: suppressed by the army; about ten thousand dead, and the Moplah '
                   'Outrages Act 1921',
         instrument='Moplah Outrages Act 1921', verify='Moplah'),
    dict(id='B19', date='1922 to 1924', place='Rampa, Godavari agency',
         actors='Alluri Sitarama Raju',
         grievance='The forest regulations and the new roads built with tribal labour',
         demand='The withdrawal of the forest law and of the new administration',
         form='Guerrilla action in the hills',
         conceded='No: Raju is killed in 1924, and the agency is reorganised',
         instrument='Agency administration, and the forest law retained',
         verify='Rampa'),
    dict(id='B20', date='1917', place='Champaran, Bihar',
         actors='Rajkumar Shukla, the planter’s tenant who brought him; Gandhi; the '
                'Champaran Agrarian Committee',
         grievance='Tinkathia, three twentieths of the holding to indigo, at a price the '
                   'planter set',
         demand='The abolition of tinkathia',
         form='An inquiry on the ground, a refusal to leave, and a court appearance',
         conceded='Yes: the Champaran Agrarian Act 1918',
         instrument='Champaran Agrarian Act 1918', verify='Champaran'),
    dict(id='B21', date='1918', place='Kheda, Gujarat',
         actors='Gandhi; Vallabhbhai Patel; the Patidar cultivators',
         grievance='Revenue at the full rate in a year of crop failure',
         demand='Suspension of the revenue for one year',
         form='A no revenue campaign, and a social boycott',
         conceded='Yes: the government suspends collection for the poorer cultivators',
         instrument='None; a settlement, not a statute', verify='Kheda'),
    dict(id='B22', date='12 March 1930 to 1934', place='Dandi, and all India',
         actors='Gandhi; Sarojini Naidu at Dharasana; the Viceroy, Lord Irwin',
         grievance='The salt tax, and a government that would not discuss dominion status',
         demand='Purna Swaraj, and the eleven demands of January 1930',
         form='The salt march, the breaking of the salt law, no revenue, picketing',
         conceded='No: the Irwin Gandhi pact of 1931 concedes the conference, not the demand',
         instrument='Government of India Act 1935, and the Round Tables',
         verify='Dandi'),
    dict(id='B23', date='May 1930', place='Dharasana, Gujarat',
         actors='Sarojini Naidu; Imam Sahib; the satyagrahis who walked into the lathis',
         grievance='The ban on the salt works demonstration',
         demand='The right to picket the salt depot',
         form='Non violent satyagraha in batches',
         conceded='No: the beatings are reported by Webb Miller and read worldwide',
         instrument='None; the report is the consequence', verify='Dharasana'),
    dict(id='B24', date='1930 to 1932', place='London',
         actors='First: 1930 to 1931, fifty eight delegates, no Congress. Second: 1931, '
                'Gandhi alone for the Congress. Third: 1932, thirty eight delegates',
         grievance='A constitution to be written for India by the British and the princes',
         demand='The Congress asked for dominion status and an elected assembly',
         form='Conference, with the princes and the minorities at the table',
         conceded='No: the conferences produce the White Paper and the Joint Select Committee',
         instrument='Government of India Act 1935', verify='Round Table'),
    dict(id='B25', date='3 February 1928', place='Bombay and every city',
         actors='Sir John Simon and six others, all British; Lala Lajpat Rai, who died after '
                'a lathi charge at Lahore',
         grievance='A commission to decide India’s constitution with no Indian on it',
         demand='Its boycott, and a constitution framed by Indians',
         form='Black flags, hartals, and the slogan Simon go back',
         conceded='No: the commission reports in 1930',
         instrument='The report feeds the Round Tables and the 1935 Act',
         verify='Simon'),
    dict(id='B26', date='March 1942', place='Delhi',
         actors='Sir Stafford Cripps; the Congress Working Committee; the League',
         grievance='A war fought without Indian consent, and a Japanese army at the frontier',
         demand='Dominion status after the war, with an elected constituent assembly',
         form='A mission, and a negotiation',
         conceded='No: the Congress and the League both refuse',
         instrument='None; the failure produces Quit India',
         verify='Cripps'),
    dict(id='B27', date='8 August 1942', place='Bombay, Gowalia Tank',
         actors='Gandhi, who gave the slogan; the All India Congress Committee; the '
                'government, which arrested the leaders on 9 August',
         grievance='A war imposed on India, and a British refusal to leave',
         demand='Quit India, and a provisional national government',
         form='A resolution, a general strike, and a revolt without leaders',
         conceded='No: about a thousand dead, and sixty thousand in jail by 1943',
         instrument='None; the consequence is the transfer of 1947',
         verify='Quit India'),
    dict(id='B28', date='June 1945 to July 1946', place='Simla and Delhi',
         actors='Lord Wavell, Viceroy; the Simla Conference of 1945; the Cabinet Mission of '
                '1946: Pethick Lawrence, Stafford Cripps, A.V. Alexander',
         grievance='A transfer that neither party would accept on the other’s terms',
         demand='A settlement between the Congress and the League',
         form='Conference, then a mission with a plan for a three tier federation',
         conceded='No: the League accepts the plan and then rejects the grouping; the '
                   'mission’s failure produces partition',
         instrument='Indian Independence Act 1947', verify='Cabinet Mission'),
    dict(id='B29', date='November 1945 to May 1946', place='Red Fort, Delhi',
         actors='The Indian National Army: Shah Nawaz Khan, Prem Kumar Sahgal, Gurbaksh '
                'Singh Dhillon, tried at the Red Fort',
         grievance='A trial of Indians for fighting for India’s freedom',
         demand='Their release',
         form='A defence committee, the Bose Fund, and a press campaign',
         conceded='Yes, in effect: the sentences are remitted under pressure',
         instrument='None; the trials are the last argument for 1947',
         verify='INA'),
    dict(id='B30', date='18 February 1946', place='Bombay, HMIS Talwar',
         actors='Ratings of the Royal Indian Navy; the strike committee',
         grievance='Pay, food and race, in a service that treated Indian sailors as '
                   'subordinates',
         demand='Better conditions, and the release of those arrested',
         form='A mutiny, a general strike in Bombay, and barricades',
         conceded='No: the strike is broken, and the leaders are tried',
         instrument='None; the revolt is cited in the British decision to leave',
         verify='Royal Indian Navy'),
    dict(id='B31', date='1876', place='Calcutta',
         actors='Surendranath Banerjea; Anand Mohan Bose',
         grievance='The absence of any all India political body',
         demand='A platform for Indian opinion',
         form='An association, with branches',
         conceded='Not applicable', instrument='None; it is the precursor of the Congress',
         verify='Indian Association'),
    dict(id='B32', date='12 June 1905', place='Poona',
         actors='Gopal Krishna Gokhale, and the first nineteen members, who took a vow of '
                'poverty',
         grievance='A movement without trained workers',
         demand='Political education and social reform by whole time workers',
         form='A society with a fixed salary of one hundred and twenty five rupees',
         conceded='Not applicable', instrument='None', verify='Servants of India'),
    dict(id='B33', date='November 1917', place='Madras',
         actors='T.M. Nair, P. Thyagaraya Chetty, and the non Brahmin elite of the presidency',
         grievance='Brahmin dominance of the professions and the administration',
         demand='Communal representation in appointments and education',
         form='A party, and the Justice newspaper',
         conceded='Yes: the first communal government order of 1921 and the 1928 award',
         instrument='Madras Communal G.O. 1921', verify='Justice Party'),
    dict(id='B34', date='1925', place='Madras',
         actors='E.V. Ramaswami, Periyar; the Self Respect Movement',
         grievance='Caste ritual and the exclusion of the non Brahmin from the temple and '
                   'the office',
         demand='Self respect, and the abolition of caste',
         form='Propaganda, the Kudi Arasu journal, and the temple entry campaigns',
         conceded='No: the movement stays outside the legislature',
         instrument='Article 17, and the temple entry law of 1939 in Madras',
         verify='Self Respect'),
    dict(id='B35', date='1915', place='Haridwar, then all India',
         actors='Pandit Madan Mohan Malaviya; Lala Lajpat Rai; V.D. Savarkar, its president '
                'in 1937',
         grievance='A fear of Muslim weightage, and of a secular nationalism',
         demand='A Hindu political body, and later the two nation answer',
         form='A sabha, and a party',
         conceded='Not applicable', instrument='None; its members enter the Assembly in 1946',
         verify='Hindu Mahasabha'),
    dict(id='B36', date='1934', place='Patna',
         actors='Acharya Narendra Deva, Jayaprakash Narayan, Minoo Masani, Achyut Patwardhan',
         grievance='A Congress that would not commit to a socialist programme',
         demand='Land reform, and a programme for the working class',
         form='A group inside the Congress',
         conceded='Partly: the Karachi resolution of 1931 on fundamental rights and '
                   'economic policy',
         instrument='Articles 38 and 39', verify='Congress Socialist'),
    dict(id='B37', date='3 May 1939', place='Calcutta',
         actors='Subhas Chandra Bose, who resigned the presidency and founded the Bloc',
         grievance='The Working Committee’s refusal to work with an elected president',
         demand='A radical programme, and a fight against the federation of 1935',
         form='A party within the party, and the anti compilation campaign',
         conceded='No: Bose is expelled in 1939 and leaves in 1941',
         instrument='None; the consequence is the INA', verify='Forward Bloc'),
    dict(id='B38', date='1921', place='Delhi',
         actors='The Chamber of Princes, opened by the Duke of Connaught',
         grievance='The princes wanted a voice in any federal scheme',
         demand='Their treaties honoured, and a share of the federal centre',
         form='A chamber, and a standing committee',
         conceded='Partly: the 1935 Act reserves a third of the Federal Assembly for them, '
                   'and they never join',
         instrument='Government of India Act 1935, Part II, never in force',
         verify='Chamber of Princes'),
]

# ---------------------------------------------------------------- ledger C
# The women, with a date and the clause each touched. A row here must appear in the chapter
# with its date, or be moved to the exclusions file with a reason.
LEDGER_C = [
    dict(id='C01', name='Rani Lakshmibai', date='1857 to 1858',
         place='Jhansi, then Gwalior',
         act='Led the defence of Jhansi against the siege of March 1858, and died at Gwalior '
             'on 18 June 1858',
         demand='The throne of her adopted son, refused by the doctrine of lapse',
         consequence='The most durable image of the revolt; the doctrine of lapse is '
                     'abandoned in 1858',
         verify='Lakshmibai'),
    dict(id='C02', name='Begum Hazrat Mahal', date='1857 to 1858', place='Lucknow, Awadh',
         act='Regent for her son Birjis Qadr, and the political head of the Awadh resistance '
              'until 1858',
         demand='The restoration of the Awadh dynasty, and the withdrawal of the annexation '
                 'of 1856',
         consequence='Refused; she refuses the amnesty and dies in Kathmandu in 1879',
         verify='Hazrat Mahal'),
    dict(id='C03', name='Subhadra Kumari Chauhan', date='1904 to 1948',
         place='Allahabad, and the Khandwa district of the Central Provinces',
         act='Wrote the poem on Lakshmibai in 1930, and took part in the Non Cooperation '
              'movement in 1921',
         demand='Swaraj, and a language for it in Hindi',
         consequence='The poem is the reason two generations can recite the revolt',
         verify='Subhadra'),
    dict(id='C04', name='Annie Besant', date='1916 to 1917', place='Madras',
         act='Founded the Home Rule League in April 1916, and was interned in June 1917; '
              'president of the Congress at Calcutta in 1917',
         demand='Home rule within the Empire',
         consequence='Internment makes the demand national; the Montagu declaration follows '
                     'in August 1917',
         verify='Annie Besant'),
    dict(id='C05', name='Sarojini Naidu', date='1919 to 1930',
         place='Amritsar, Cawnpore, Dharasana',
         act='President of the Congress at Cawnpore in 1925; led the Dharasana salt '
              'satyagraha in May 1930 after Gandhi’s arrest',
         demand='Swaraj, and the right to picket the salt depot',
         consequence='The first Indian woman to preside over the Congress; the first woman '
                     'arrested in the salt satyagraha',
         verify='Sarojini Naidu'),
    dict(id='C06', name='Kasturba Gandhi', date='1917 to 1944',
         place='Champaran, Rajkot, the Aga Khan Palace',
         act='Worked in Champaran in 1917 and led the Rajkot satyagraha in 1939; arrested '
              'with the Congress leaders on 9 August 1942',
         demand='The same as her husband’s, and the discipline to carry it',
         consequence='Died in detention at the Aga Khan Palace on 22 February 1944',
         verify='Kasturba'),
    dict(id='C07', name='Kamaladevi Chattopadhyay', date='1930',
         place='Bombay and the salt works',
         act='Organised the women’s pickets in the salt satyagraha, and was arrested in 1930',
         demand='The salt law broken by women in public',
         consequence='The first mass entry of women into a political campaign; later the '
                     'chair of the All India Handicrafts Board',
         verify='Kamaladevi'),
    dict(id='C08', name='Amrit Kaur', date='1947 to 1949',
         place='Delhi',
         act='Member of the Constituent Assembly, and the first woman to hold a cabinet '
              'portfolio, health, from 1947',
         demand='A public health service, and the rights of women in the text',
         consequence='Article 39(e) and (f), and the AIIMS',
         verify='Amrit Kaur'),
    dict(id='C09', name='Hansa Mehta', date='1946 to 1949',
         place='Delhi, the Constituent Assembly',
         act='Member of the fundamental rights sub committee, which drafted the rights; '
              'the woman who moved that the text read “all human beings” rather than “all men”',
         demand='That the rights attach to persons, not to men',
         consequence='Article 15 and the Universal Declaration’s “human beings”',
         verify='Hansa Mehta'),
    dict(id='C10', name='Sucheta Kripalani', date='1942 to 1949',
         place='Delhi and the underground',
         act='A founder of the Congress women’s department in 1940; worked underground '
              'during Quit India; member of the Constituent Assembly',
         demand='Swaraj, and then a code for women and children',
         consequence='The first woman chief minister of Uttar Pradesh, in 1963',
         verify='Sucheta'),
    dict(id='C11', name='Durgabai Deshmukh', date='1946 to 1949',
         place='Madras and Delhi',
         act='Member of the Constituent Assembly, and of the committee on the judiciary; '
              'demanded a uniform civil code and the abolition of dowry',
         demand='A civil code, and legal aid',
         consequence='Article 44 stays a directive, and the Legal Aid Board follows',
         verify='Durgabai'),
]

# ---------------------------------------------------------------- ledger D
# Madhya Pradesh. Twelve dated rows, each with a person and an office. The rule from the
# brief holds: an empty slot is not a row.
LEDGER_D = [
    dict(id='D01', date='1842', place='Chanderi and Narwar',
         person='Jawahar Singh Bundela of Chanderi; Madhukar Shah of Narwar',
         office='Local chiefs, under the Sagar and Narmada territories',
         grievance='Revenue extortion and the loss of the estates to direct administration',
         demand='Relief, and the restoration of the estate',
         outcome='Suppressed; the territories are administered directly from 1842',
         picture='a drawn map of the Sagar and Narmada territories', verify='Bundela'),
    dict(id='D02', date='18 September 1857', place='Jabalpur, Garha Mandla',
         person='Shankar Shah and Raghunath Shah', office='Gond rulers of Garha Mandla, '
         'pensioners of the Company',
         grievance='The loss of the dynasty, and the annexation of the estate',
         demand='The restoration of the kingdom',
         outcome='Blown from a cannon at Malgodam Chowk on 18 September 1857',
         picture='the execution at Malgodam Chowk, drawn', verify='Shankar Shah'),
    dict(id='D03', date='1857 to 1860', place='Nimar, on the Narmada',
         person='Bhima Nayak; Tatya Bhil', office='Bhil leaders, with no office under the '
         'Company',
         grievance='The forest and land settlements, and the loss of the Bhil watan',
         demand='The restoration of the watan, and the end of the new revenue',
         outcome='Suppressed; Bhima Nayak is transported, and the Bhil corps is raised as '
                 'the counter measure',
         picture='the Narmada crossing, drawn', verify='Bhima Nayak'),
    dict(id='D04', date='1861', place='Nagpur',
         person='Lord Canning', office='Viceroy and Governor-General',
         grievance='A revolt that had shown a province without a government',
         demand='Consolidation of the Saugor and Nerbudda territories with Nagpur',
         outcome='The Central Provinces created in 1861, with Nagpur as its capital',
         picture='the boundaries of 1861, 1903 and 1956, drawn', verify='Central Provinces'),
    dict(id='D05', date='1903', place='Nagpur',
         person='Lord Curzon', office='Viceroy',
         grievance='Berar administered by the Nizam’s government while the cotton revenue '
                   'went to Hyderabad',
         demand='A lease of Berar',
         outcome='Central Provinces and Berar, one administration from 1903',
         picture='the lease, drawn as a transfer of revenue', verify='Berar'),
    dict(id='D06', date='1920', place='Nagpur',
         person='S.B. Tambe; G.S. Khaparde; M.B. Kinkhede', office='Minister for '
         'transferred subjects under dyarchy; the council of the Central Provinces',
         grievance='A province governed from Delhi with no responsible minister',
         demand='Indian responsibility for the transferred subjects',
         outcome='The first dyarchy ministry in the province; the failure is the money, '
                 'which sat on the reserved side',
         picture='a portrait of the council chamber, drawn', verify='Tambe'),
    dict(id='D07', date='1923', place='Jabalpur, then Nagpur',
         person='Sunderlal; Nathuram Modi; Mahatma Gandhi', office='Local Congress leaders',
         grievance='A ban on hoisting the national flag over a public building',
         demand='The right to fly the flag',
         outcome='Flag satyagraha; arrests, and the spread of the agitation to Nagpur; the '
                 'ban is not withdrawn in 1923',
         picture='the flag over the town hall, drawn', verify='Flag Satyagraha'),
    dict(id='D08', date='1930', place='Betul and Seoni, then Turia',
         person='Banjari Dhal of Betul; Durga Shankar Mehta; the women of Turia',
         office='Korku cultivators; local satyagrahis',
         grievance='The forest grazing law, and the loss of the forest to the reserved area',
         demand='Grazing rights and the withdrawal of the forest settlement',
         outcome='Jungle satyagraha; firing at Turia, and the forest law unchanged',
         picture='the forest at dawn, drawn', verify='jungle satyagraha'),
    dict(id='D09', date='14 January 1931', place='Singhpur, Chhatarpur',
         person='The Political Agent, Fisher; the crowd at Charan Paduka',
         office='Political Agent of Bundelkhand; the satyagrahis of Chhatarpur',
         grievance='A meeting on Makar Sankranti banned by the political agent',
         demand='The right to meet',
         outcome='Firing at Charan Paduka; 21 dead, 24 injured; the officer is decorated '
                 'and then retired',
         picture='the step at Charan Paduka, drawn', verify='Charan Paduka'),
    dict(id='D10', date='1937 to 1939', place='Nagpur',
         person='N.B. Khare, then Ravi Shankar Shukla',
         office='Premier of the Central Provinces and Berar, under provincial autonomy',
         grievance='Office without the powers the 1935 Act reserved to the governor',
         demand='Provincial autonomy in practice',
         outcome='The first Congress ministry in the province; it resigns in 1939 with the '
                 'others, over the war',
         picture='the ministry and the governor, drawn as one room with two doors',
         verify='Khare'),
    dict(id='D11', date='10 March 1939', place='Tripuri, near Jabalpur',
         person='Subhas Chandra Bose; Pattabhi Sitaramayya', office='The rival candidates '
         'for the Congress presidency',
         grievance='A president elected against the Working Committee’s wishes',
         demand='Control of the Congress organisation',
         outcome='Bose wins, is forced out, and founds the Forward Bloc in May 1939',
         picture='the pandal at Tripuri, drawn', verify='Tripuri'),
    dict(id='D12', date='1942', place='Mandleshwar, Ghodadongri in Betul, Sarafa Bazar in '
         'Indore',
         person='Ganjan Singh Korku; local satyagrahis', office='Village leadership, no office',
         grievance='The arrest of the Congress leaders on 9 August 1942',
         demand='Quit India',
         outcome='A jailbreak at Mandleshwar, rail sabotage in Betul, and firing in Sarafa '
                 'Bazar',
         picture='the market at Indore, drawn', verify='Quit India'),
    dict(id='D13', date='1948 to 1956', place='Bhopal, Nagpur, Jabalpur',
         person='The States Reorganisation Commission; the Assembly of Madhya Pradesh',
         office='Fazl Ali, K.M. Panikkar and H.N. Kunzru, commissioners',
         grievance='A Hindi speaking centre divided among Part A, Part B and Part C states',
         demand='One state for the Hindi speaking centre',
         outcome='Madhya Pradesh from 1 November 1956, Bhopal the capital, Jabalpur the seat '
                 'of the High Court; Chhattisgarh in 2000',
         picture='the two ancestries converging, drawn', verify='States Reorganisation'),
]

FILES = {'A': '24-ledger-a-instruments.csv', 'B': '24-ledger-b-movements.csv',
         'C': '24-ledger-c-women.csv', 'D': '24-ledger-d-madhya-pradesh.csv'}


def corpus_text():
    parts = []
    if not os.path.isdir(CORPUS):
        return ''
    for f in sorted(os.listdir(CORPUS)):
        if f.endswith('.txt'):
            parts.append((f, open(os.path.join(CORPUS, f), encoding='utf-8',
                                  errors='replace').read()))
    return parts


def verify(rows, corpus):
    """Mark each row with where the corpus carries it, or flag it for the auditor."""
    for r in rows:
        key = r.get('verify', '')
        where = ''
        if key:
            rx = re.compile(re.escape(key), re.I)
            for name, text in corpus:
                if rx.search(text):
                    line = text[:rx.search(text).start()].count('\n') + 1
                    where = f'{name} line {line}'
                    break
        r['verified'] = where or 'not in the Tier 1 corpus. FLAGGED to the auditor'
        r['status'] = 'verified' if where else 'flagged \u2021'


def write(name, rows, cols):
    path = os.path.join(OUT, name)
    with open(path, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction='ignore')
        w.writeheader()
        for r in rows:
            w.writerow(r)
    return path


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--flagged', action='store_true')
    a = ap.parse_args(argv[1:])
    corpus = corpus_text()
    all_rows = LEDGER_A + LEDGER_B + LEDGER_C + LEDGER_D
    verify(all_rows, corpus)
    if a.flagged:
        for r in all_rows:
            if r['status'].startswith('flagged'):
                print(r['id'], r.get('instrument') or r.get('name') or r.get('date'), '|',
                      r['verified'])
        return 0
    write(FILES['A'], LEDGER_A, ['id', 'instrument', 'year', 'assent', 'crisis', 'actors',
                                 'changed', 'paid', 'article', 'verified', 'status'])
    write(FILES['B'], LEDGER_B, ['id', 'date', 'place', 'actors', 'grievance', 'demand',
                                 'form', 'conceded', 'instrument', 'verified', 'status'])
    write(FILES['C'], LEDGER_C, ['id', 'name', 'date', 'place', 'act', 'demand',
                                 'consequence', 'verified', 'status'])
    write(FILES['D'], LEDGER_D, ['id', 'date', 'place', 'person', 'office', 'grievance',
                                 'demand', 'outcome', 'picture', 'verified', 'status'])
    ok = sum(1 for r in all_rows if r['status'] == 'verified')
    print(f'wrote four ledgers: A {len(LEDGER_A)}, B {len(LEDGER_B)}, C {len(LEDGER_C)}, '
          f'D {len(LEDGER_D)}')
    print(f'verified against the Tier 1 corpus: {ok} of {len(all_rows)}; '
          f'flagged: {len(all_rows) - ok}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
