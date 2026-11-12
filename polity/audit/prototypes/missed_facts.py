"""Missed fact scan for Chapter 01.

Every row is a fact that belongs somewhere in the chapter, with a probe that is
specific enough that a hit means the fact is really there. The scan reports what
is absent, what is present once or twice (thin), and what is worked.

Run:  python3 polity/audit/prototypes/missed_facts.py
Writes polity/work/01/29-missed-facts.csv and prints a markdown table.
"""
import csv
import os
import re
import sys

# The chapter is served as three split parts. The old combined file is a stub on
# the implementor branch, so a probe pointed at it measures nothing: that mistake
# was made once, on 26 October 2026, and is why the root is now an argument.
PARTS = ["polity/01a-trading-company.html", "polity/01b-company-rule.html",
         "polity/01c-crown-and-transfer.html"]
ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.getcwd()
FILES = [os.path.join(ROOT, f) for f in PARTS if os.path.exists(os.path.join(ROOT, f))]
if not FILES:  # the pre split layout, still served on the audit branch
    FILES = [os.path.join(ROOT, f) for f in
             ("polity/01-historical-background.html", "polity/01b-crown-rule.html")
             if os.path.exists(os.path.join(ROOT, f))]
if not FILES:
    raise SystemExit("no chapter parts under " + ROOT)

# group, fact, probe (regular expression, case insensitive), priority, home
ROWS = [
# A. the Company before the first statute
("A. Before 1773", "Charter of 31 December 1600, 218 named persons, trade east of the Cape", r"31 December 1600|Cape of Good Hope", 2, "s1-0"),
("A. Before 1773", "1609 charter made perpetual", r"1609|perpetual charter", 2, "s1-0"),
("A. Before 1773", "Surat factory, 1613", r"Surat", 2, "s1-0"),
("A. Before 1773", "Sir Thomas Roe embassy to Jahangir, 1615", r"\bRoe\b", 2, "s1-0"),
("A. Before 1773", "Fort St George, Madras, 1639", r"Madras in 1639|Fort St George", 2, "s1-0"),
("A. Before 1773", "Bombay to the Company in 1668 for ten pounds a year", r"1668|ten pounds", 2, "s1-0"),
("A. Before 1773", "1670 charter, right to coin money and command troops", r"coin money|mint money|1670", 1, "s1-0"),
("A. Before 1773", "Job Charnock, Calcutta, 1690", r"Charnock", 2, "s1-0"),
("A. Before 1773", "1694 Act, the interlopers' parallel trade", r"1694", 1, "s1-0"),
("A. Before 1773", "1698 New Company", r"1698", 2, "s1-0"),
("A. Before 1773", "Godolphin's award, the two companies united, 1708", r"Godolphin|1708", 2, "s1-0"),
("A. Before 1773", "1712 charter confirmed after the union with Scotland", r"1712", 1, "s1-0"),
("A. Before 1773", "Farrukhsiyar's firman, 1717, and the dastaks", r"Farrukhsiyar|1717|dastak", 1, "s1-0"),
("A. Before 1773", "Plassey, 1757, Mir Jafar and the twenty four parganas", r"Plassey", 1, "s1-1"),
("A. Before 1773", "Buxar, 1764, and Shah Alam's grant", r"Buxar", 1, "s1-1"),
("A. Before 1773", "Treaty of Allahabad, 1765, the diwani bought for 26 lakh", r"Allahabad|26 lakh", 1, "s1-1"),
("A. Before 1773", "dual government, the deputy diwan and the drain of wealth", r"dual government|deputy diwan", 1, "s1-1"),
("A. Before 1773", "famine of 1770 killed a third of Bengal", r"one third|one-third|third of", 1, "s1-1"),
("A. Before 1773", "1767 agreement, four lakh a year to Parliament", r"1767|four lakh", 2, "s1-1"),
("A. Before 1773", "1772 loan of 1.4 million pounds", r"1\.4 million", 1, "s1-2"),
("A. Before 1773", "Company servants' private trade and presents as the corruption", r"presents|bribes", 2, "s1-2"),
("A. Before 1773", "the French rivalry and Dupleix in the Carnatic, 1740s to 1760", r"Dupleix|French|Carnatic", 2, "s1-1"),
("A. Before 1773", "Siraj ud Daula and the sack of Calcutta, June 1756", r"Siraj", 2, "s1-1"),
("A. Before 1773", "the Black Hole story and how it was used", r"Black Hole", 3, "s1-1"),

# B. Regulating Act 1773
("B. 1773", "assent 10 June 1773", r"10 June 1773|June 1773", 2, "s1-2"),
("B. 1773", "the four councillors, Clavering, Monson, Barwell, Francis", r"Clavering|Monson|Barwell", 1, "s1-2"),
("B. 1773", "Governor-General barred from overruling the majority", r"could not overrule|cannot overrule|no veto|not a veto", 2, "s1-2"),
("B. 1773", "Supreme Court of 1774, Impey Chief Justice, three judges", r"Impey", 1, "s1-2"),
("B. 1773", "the other three judges, Chambers, Lemaistre, Hyde", r"Lemaistre|Chambers", 3, "s1-2"),
("B. 1773", "appeal to the Privy Council above 1,000 pagodas", r"pagoda", 1, "s1-2"),
("B. 1773", "four lakh a year to the Exchequer", r"Exchequer", 1, "s1-2"),
("B. 1773", "council deadlock and the failure of the Act", r"deadlock", 2, "s1-2"),
("B. 1773", "the Francis duel of 1779", r"duel", 3, "s1-2"),

# C. 1781 and the cases
("C. 1781", "Nandakumar hanged, 5 August 1775", r"Nandakumar|Nanda Kumar", 1, "s1-3"),
("C. 1781", "the Cossijurah case of 1779", r"Cossijurah", 1, "s1-3"),
("C. 1781", "provincial courts and the appeal to the Governor-General in Council", r"provincial court", 2, "s1-3"),
("C. 1781", "the Act indemnified Impey", r"indemnif", 2, "s1-3"),
("C. 1781", "the Governor-General in Council given power to frame regulations", r"frame regulations|power to make regulations|regulations for the", 2, "s1-3"),

# D. 1784 and 1786
("D. 1784 and 1786", "Board of Control of six commissioners", r"six commissioner", 1, "s1-4"),
("D. 1784 and 1786", "Secret Committee of three directors for secret orders", r"Secret Committee|secret committee", 1, "s1-4"),
("D. 1784 and 1786", "the distinction between political and commercial business", r"political business|political matter|commercial business|commercial matter", 2, "s1-4"),
("D. 1784 and 1786", "the Governor-General's council cut from four to three", r"four to three|reduced to three|cut to three", 2, "s1-4"),
("D. 1784 and 1786", "Act of 1786, Cornwallis refused the post without the power to override", r"1786", 1, "s1-4"),
("D. 1784 and 1786", "the commander in chief made a member of council, 1786", r"commander", 2, "s1-4"),
("D. 1784 and 1786", "Hastings impeached 1788, acquitted 1795", r"impeach", 1, "s1-4"),

# E. 1793
("E. 1793", "renewal for twenty years", r"twenty years|20 years", 1, "s1-5"),
("E. 1793", "the Governor-General given power to override his council", r"override", 1, "s1-5"),
("E. 1793", "separation of revenue and justice, the Cornwallis Code", r"Cornwallis Code|separation of revenue|Cornwallis", 1, "s1-5"),
("E. 1793", "salaries charged on the Indian revenues and the Board's control of expenditure", r"salar", 2, "s1-5"),
("E. 1793", "Indians excluded from the higher civil offices", r"excluded from|higher offices", 2, "s1-5"),
("E. 1793", "the Permanent Settlement of 1793", r"Permanent Settlement", 1, "s1-5"),
("E. 1793", "the zamindari and the ryotwari settlement", r"ryotwari|zamindari", 2, "s1-5"),

# F. 1813
("F. 1813", "monopoly ended except tea and the China trade", r"tea and china|China trade|tea trade", 1, "s1-7"),
("F. 1813", "one lakh a year for education", r"one lakh", 1, "s1-7"),
("F. 1813", "missions permitted, a bishop at Calcutta", r"missionar|bishop", 1, "s1-7"),
("F. 1813", "Crown sovereignty over the territories asserted", r"sovereignty", 2, "s1-7"),
("F. 1813", "the continental system and the loss of the European market", r"continental|Napoleon", 2, "s1-7"),
("F. 1813", "the Vellore mutiny of 1806 as the warning", r"Vellore", 2, "s1-7"),

# G. 1833
("G. 1833", "Bentinck, the first Governor-General of India", r"Bentinck", 1, "s1-8"),
("G. 1833", "Macaulay, the first Law Member", r"Macaulay", 1, "s1-8"),
("G. 1833", "the first Indian Law Commission, 1834", r"Law Commission", 1, "s1-8"),
("G. 1833", "section 87, no exclusion by religion, colour or descent", r"colour|color", 1, "s1-8"),
("G. 1833", "the monopoly ended entirely, tea included", r"tea trade|China trade", 1, "s1-8"),
("G. 1833", "slavery to be abolished, and the Act of 1843 that did it", r"slave|slavery", 2, "s1-8"),
("G. 1833", "the promise of section 87 not delivered, and the reason", r"section 87", 1, "s1-8"),

# H. 1853
("H. 1853", "six new legislative members", r"six new member|six additional|twelve member", 2, "s1-9"),
("H. 1853", "the Macaulay Committee of 1854 on the civil service", r"Macaulay Committee|committee of 1854", 1, "s1-9"),
("H. 1853", "the first competitive examination, London, 1855", r"1855", 1, "s1-9"),
("H. 1853", "the age band of eighteen to twenty three", r"eighteen|twenty three", 3, "s1-9"),
("H. 1853", "Satyendra Nath Tagore, the first Indian in the service, 1863", r"Tagore|1863", 1, "s1-9"),

# I. 1857
("I. 1857", "Mangal Pandey, Barrackpore, 29 March 1857", r"Mangal Pandey|Barrackpore", 1, "s1-10"),
("I. 1857", "Meerut, 10 May 1857", r"Meerut", 1, "s1-10"),
("I. 1857", "the greased cartridges and the Enfield rifle", r"cartridge|Enfield", 1, "s1-10"),
("I. 1857", "doctrine of lapse, Dalhousie, Satara, Nagpur, Jhansi", r"doctrine of lapse|Doctrine of Lapse|lapse", 1, "s1-10"),
("I. 1857", "Nana Sahib and the Kanpur siege", r"Nana Saheb|Nana Sahib", 1, "s1-10"),
("I. 1857", "Begum Hazrat Mahal, Lucknow", r"Hazrat Mahal", 1, "s1-10"),
("I. 1857", "Tantia Tope's campaign", r"Tantia|Tatya", 1, "s1-10"),
("I. 1857", "Kunwar Singh in Bihar", r"Kunwar Singh", 2, "s1-10"),
("I. 1857", "Bahadur Shah Zafar proclaimed, Delhi, 11 May", r"Bahadur Shah", 1, "s1-10"),
("I. 1857", "the siege of Delhi and John Nicholson", r"Nicholson|siege of Delhi", 2, "s1-10"),
("I. 1857", "the residency at Lucknow, Henry Lawrence, Colin Campbell", r"residency|Lawrence|Campbell", 2, "s1-10"),
("I. 1857", "Hugh Rose in Central India, Jhansi and Gwalior, 1858", r"Hugh Rose|Sir Hugh", 1, "s1-10"),
("I. 1857", "the Queen's Proclamation, 1 November 1858", r"1 November 1858|Proclamation of 1858|Queen.s Proclamation", 1, "s1-10"),
("I. 1857", "religious neutrality promised in the Proclamation", r"religious neutrality|neutrality", 1, "s1-10"),
("I. 1857", "the army reorganised, one European to two Indian, artillery kept", r"artillery", 1, "s1-10"),
("I. 1857", "the Peel Commission on the army, 1859", r"Peel", 2, "s1-10"),
("I. 1857", "the cost of the revolt and the debt it added", r"debt of|the debt|loan raised", 2, "s1-10"),

# J. 1858 Act
("J. 1858 Act", "Secretary of State in Council, fifteen members, eight and seven", r"fifteen member", 1, "s1-10"),
("J. 1858 Act", "the Council of India as a body corporate", r"corporation|body corporate", 3, "s1-10"),
("J. 1858 Act", "Company patronage ended, appointments by competition", r"patronage", 1, "s1-10"),
("J. 1858 Act", "the Viceroy's title, and the Act's two August date", r"Viceroy", 1, "s1-10"),
("J. 1858 Act", "the Act gave India no representation, and the omission is the finding", r"no Indian|not one Indian|no representation", 2, "s1-10"),

# K. codes and courts
("K. Codes", "the Indian Penal Code, 1860, from Macaulay's draft of 1837", r"Penal Code", 1, "s1-11"),
("K. Codes", "the Criminal Procedure Code", r"Criminal Procedure", 2, "s1-11"),
("K. Codes", "the High Courts Act of 1861 and the court at Calcutta, 1862", r"High Court", 1, "s1-11"),
("K. Codes", "the Sadr courts abolished", r"Sadr|Sudder", 3, "s1-11"),
("K. Codes", "the Indian Evidence Act, 1872", r"Evidence Act", 2, "s1-11"),
("K. Codes", "the Indian Contract Act, 1872", r"Contract Act", 2, "s1-11"),
("K. Codes", "the Transfer of Property Act, 1882", r"Transfer of Property", 3, "s1-11"),
("K. Codes", "the Specific Relief Act, 1877", r"Specific Relief", 3, "s1-11"),

# L. 1861
("L. 1861", "the portfolio system recognised", r"portfolio", 1, "s1-11"),
("L. 1861", "additional members, six to twelve, half non official", r"additional member", 1, "s1-11"),
("L. 1861", "legislative councils restored to Bombay and Madras", r"Bombay and Madras", 2, "s1-11"),
("L. 1861", "the ordinance power with a six month clock", r"ordinance", 1, "s1-11"),
("L. 1861", "the budget first presented, 1860, and the finance member", r"finance member|budget", 1, "s1-10B"),
("L. 1861", "the Council of India Act of 1869 reduced the council to ten", r"1869", 2, "s1-11"),

# M. 1870 to 1909
("M. 1870 to 1909", "the Act of 1870 and the nomination of Indians", r"1870", 2, "s1-12"),
("M. 1870 to 1909", "the Scheduled Districts Act, 1874", r"Scheduled Districts", 2, "s1-12D"),
("M. 1870 to 1909", "the Royal Titles Act, 1876, Queen Empress", r"Royal Titles|Empress", 2, "s1-12"),
("M. 1870 to 1909", "the Vernacular Press Act, 1878", r"Vernacular Press", 2, "s1-12B"),
("M. 1870 to 1909", "the Ilbert Bill and the white mutiny, 1883", r"Ilbert", 2, "s1-12B"),
("M. 1870 to 1909", "the Congress of 1885, Bombay, W.C. Bonnerjee, seventy two delegates", r"Bonnerjee|72 delegate|seventy two", 1, "s1-12B"),
("M. 1870 to 1909", "1892, the budget discussed and questions asked, no vote", r"budget", 1, "s1-12"),
("M. 1870 to 1909", "the partition of Bengal, 1905", r"partition of Bengal|1905", 1, "s1-12B"),
("M. 1870 to 1909", "the Simla deputation, 1906, and the Aga Khan", r"Aga Khan|Simla deputation", 1, "s1-13"),
("M. 1870 to 1909", "the Surat split, 1907", r"Surat", 1, "s1-13"),
("M. 1870 to 1909", "S.P. Sinha, the first Indian in the Viceroy's council, 1909", r"Sinha", 1, "s1-13"),
("M. 1870 to 1909", "the separate electorate as the answer of 1909", r"separate electorate", 1, "s1-13"),

# N. 1919
("N. 1919", "the Montagu declaration of 20 August 1917", r"20 August 1917|Montagu declaration|declaration of 1917", 1, "s1-14"),
("N. 1919", "the Montagu Chelmsford report of July 1918", r"Montagu", 1, "s1-14"),
("N. 1919", "the Rowlatt Act, March 1919", r"Rowlatt", 1, "s1-14"),
("N. 1919", "Jallianwala Bagh, 13 April 1919", r"Jallianwala", 1, "s1-14"),
("N. 1919", "dyarchy, reserved and transferred subjects", r"transferred", 1, "s1-14"),
("N. 1919", "bicameralism at the centre, council of state and assembly", r"Council of State", 1, "s1-14"),
("N. 1919", "the franchise, about three per cent of the population", r"three per cent|3 per cent", 2, "s1-14"),
("N. 1919", "the statutory commission after ten years, which became Simon", r"ten years", 2, "s1-15"),

# O. Simon to the Round Tables
("O. 1927 to 1932", "the Simon Commission, all British, 1927", r"Simon", 1, "s1-15"),
("O. 1927 to 1932", "the Nehru Report, 1928, Motilal Nehru", r"Nehru Report|Motilal", 1, "s1-15"),
("O. 1927 to 1932", "Lahore, 1929, complete independence and 26 January 1930", r"26 January 1930|Purna Swaraj|complete independence", 1, "s1-15"),
("O. 1927 to 1932", "Dandi, 12 March to 6 April 1930", r"Dandi", 1, "s1-15"),
("O. 1927 to 1932", "Dharasana, May 1930, and Sarojini Naidu", r"Dharasana", 1, "s1-15"),
("O. 1927 to 1932", "the first Round Table, November 1930", r"1930", 2, "s1-15"),
("O. 1927 to 1932", "the Gandhi Irwin Pact, March 1931", r"Gandhi.Irwin|Irwin", 1, "s1-15"),
("O. 1927 to 1932", "the Communal Award, 16 August 1932", r"Communal Award", 1, "s1-16"),
("O. 1927 to 1932", "the Poona Pact, 24 September 1932", r"Poona Pact", 1, "s1-16"),
("O. 1927 to 1932", "the White Paper of March 1933", r"White Paper", 1, "s1-17"),
("O. 1927 to 1932", "the Joint Select Committee, Linlithgow, 1933 to 1934", r"Linlithgow", 1, "s1-17"),

# P. 1935
("P. 1935", "eleven provinces and the federal scheme", r"eleven province|11 province", 1, "s1-17"),
("P. 1935", "the three lists and their counts", r"Federal List|Provincial List", 1, "s1-17"),
("P. 1935", "the safeguards and the Governor-General's discretion", r"safeguard", 1, "s1-17"),
("P. 1935", "the Federal Court, 1937", r"Federal Court", 1, "s1-17"),
("P. 1935", "the Reserve Bank of India Act, 1934, as part of the scheme", r"Reserve Bank", 3, "s1-17"),
("P. 1935", "the federation never formed because the princes did not accede", r"princes did not|princes never|accession of the princes|princes refused", 1, "s1-17"),
("P. 1935", "provincial autonomy and the 1937 elections", r"1937", 1, "s1-17"),
("P. 1935", "the Congress ministries resigning in 1939", r"1939", 1, "s1-17"),

# Q. 1940 to 1950
("Q. 1940 to 1950", "the Lahore resolution of the League, March 1940", r"Lahore Resolution|1940", 1, "s1-18"),
("Q. 1940 to 1950", "the August Offer, 1940", r"August Offer", 2, "s1-18"),
("Q. 1940 to 1950", "the Cripps Mission, 1942", r"Cripps", 1, "s1-18"),
("Q. 1940 to 1950", "Quit India, 8 August 1942", r"Quit India", 1, "s1-18"),
("Q. 1940 to 1950", "the Wavell plan and the Simla conference, 1945", r"Wavell|Simla Conference", 1, "s1-18"),
("Q. 1940 to 1950", "the INA trials at the Red Fort, 1945", r"INA trial|Red Fort", 1, "s1-18"),
("Q. 1940 to 1950", "the Royal Indian Navy mutiny, February 1946", r"Royal Indian Navy|RIN", 1, "s1-18"),
("Q. 1940 to 1950", "the Cabinet Mission plan, three tiers, 1946", r"Cabinet Mission", 1, "s1-18"),
("Q. 1940 to 1950", "Direct Action Day, 16 August 1946", r"Direct Action", 2, "s1-18"),
("Q. 1940 to 1950", "the interim government, September 1946", r"interim government", 1, "s1-18"),
("Q. 1940 to 1950", "Attlee's statement of 20 February 1947", r"Attlee", 1, "s1-18"),
("Q. 1940 to 1950", "the Mountbatten plan of 3 June 1947", r"3 June|Mountbatten", 1, "s1-18"),
("Q. 1940 to 1950", "the Radcliffe award and the Boundary Commission", r"Radcliffe|Boundary Commission", 1, "s1-18"),
("Q. 1940 to 1950", "the integration of the princely states, 1947 to 1949", r"integration|Instrument of Accession", 1, "s1-18"),
("Q. 1940 to 1950", "the Assembly first met 9 December 1946", r"9 December 1946", 2, "s1-18"),
("Q. 1940 to 1950", "the Objectives Resolution, 13 December 1946", r"Objectives Resolution", 2, "s1-19"),
("Q. 1940 to 1950", "the Constitution adopted 26 November 1949, in force 26 January 1950", r"26 November 1949|26 January 1950", 1, "s1-19"),

# R. the graft
("R. The graft", "Article 105 against the 1919 privileges", r"Article 105", 1, "s1-19"),
("R. The graft", "Article 194, the state legislature's privileges", r"Article 194", 1, "s1-19"),
("R. The graft", "Article 361, the President and Governors shielded", r"Article 361", 1, "s1-19"),
("R. The graft", "Article 143, the advisory jurisdiction, from the 1935 Federal Court", r"Article 143", 1, "s1-19"),
("R. The graft", "Article 246 and the three lists of 1950", r"Article 246", 1, "s1-19"),
("R. The graft", "Article 266, the Consolidated Fund, from the 1935 sections", r"Articles? 266", 1, "s1-19"),
("R. The graft", "Article 280, the Finance Commission, from the 1935 assignments", r"Article 280", 1, "s1-19"),
("R. The graft", "Article 148, the Comptroller and Auditor General, from the 1919 and 1935 Auditor General", r"Article 148", 1, "s1-19"),
("R. The graft", "Articles 352, 356, 360 from sections 93, 102 and 126 of 1935", r"Article 356", 1, "s1-19"),
("R. The graft", "Article 372 and Article 395, the continuance and the repeal", r"Article 372|Article 395", 1, "s1-20"),
("R. The graft", "Article 326, adult suffrage, against the 1935 franchise", r"Article 326", 1, "s1-19"),
("R. The graft", "the 80th Amendment of 2000 and the Fifteenth Finance Commission", r"80th Amendment|Fifteenth Finance", 1, "s1-19"),

# S. movements, organisations, women
("S. Movements", "the Khilafat movement, 1919 to 1924", r"Khilafat", 1, "s1-14"),
("S. Movements", "Non-Cooperation, 1920 to 1922", r"Non.Cooperation", 1, "s1-14"),
("S. Movements", "Chauri Chaura, 5 February 1922", r"Chauri Chaura", 1, "s1-14"),
("S. Movements", "the Swadeshi movement of 1905", r"Swadeshi", 1, "s1-12B"),
("S. Movements", "the Home Rule movement, 1916", r"Home Rule", 1, "s1-12B"),
("S. Movements", "Champaran, 1917", r"Champaran", 1, "s1-12B"),
("S. Movements", "Kheda, 1918", r"Kheda|Kaira", 1, "s1-12B"),
("S. Movements", "Bardoli, 1928", r"Bardoli", 1, "s1-12B"),
("S. Movements", "the Moplah rebellion, 1921", r"Moplah|Mappila", 1, "s1-12B"),
("S. Movements", "Eka or Eki, 1921", r"\bEka\b|\bEki\b", 1, "s1-12B"),
("S. Movements", "the indigo revolt, Bengal, 1859", r"indigo", 2, "s1-12B"),
("S. Movements", "Pabna, 1873", r"Pabna", 2, "s1-12B"),
("S. Movements", "the Deccan riots, 1875", r"Deccan riot", 2, "s1-12B"),
("S. Movements", "the Santhal hul, 1855", r"Santhal", 1, "s1-12B"),
("S. Movements", "the Munda Ulgulan, 1899", r"Ulgulan|Munda", 1, "s1-12B"),
("S. Movements", "the Rampa rebellion, 1922 to 1924", r"Rampa|Alluri", 2, "s1-12B"),
("S. Movements", "the Bhil risings of the 1880s", r"Bhil", 2, "s1-12B"),
("S. Movements", "the Sannyasi and Fakir resistance, 1760s", r"Sannyasi|Fakir", 3, "s1-1"),
("S. Movements", "the Ghadar party, 1913", r"Ghadar", 2, "s1-12B"),
("S. Movements", "the AITUC, 1920", r"AITUC|Trade Union", 2, "s1-12B"),
("S. Movements", "the Communist Party of India, 1925", r"Communist", 2, "s1-12B"),
("S. Movements", "the Hindustan Socialist Republican Association and Bhagat Singh", r"Bhagat Singh|HSRA", 2, "s1-12B"),
("S. Movements", "Kakori, 1925", r"Kakori", 3, "s1-12B"),
("S. Movements", "the Indian Association, 1876", r"(?<!Women's )Indian Association|Indian Association, 1876", 2, "s1-22"),
("S. Movements", "the Servants of India Society, 1905", r"Servants of India", 2, "s1-12B"),
("S. Movements", "the Justice Party, 1917", r"Justice Party", 3, "s1-12B"),
("S. Movements", "the Self Respect Movement", r"Self Respect|Periyar", 3, "s1-12B"),
("S. Movements", "the Hindu Mahasabha", r"Hindu Mahasabha", 3, "s1-12B"),
("S. Movements", "the Congress Socialist Party, 1934", r"Congress Socialist", 2, "s1-12B"),
("S. Movements", "the Forward Bloc, 1939", r"Forward Bloc", 2, "s1-12B"),
("S. Women", "Rani Lakshmibai of Jhansi", r"Lakshmibai|Lakshmi Bai", 1, "s1-10"),
("S. Women", "Begum Hazrat Mahal", r"Hazrat Mahal", 1, "s1-10"),
("S. Women", "Sarojini Naidu", r"Naidu", 1, "s1-15"),
("S. Women", "Annie Besant, Home Rule and the Congress presidency 1917", r"Besant", 1, "s1-12B"),
("S. Women", "Kasturba Gandhi", r"Kasturba", 2, "s1-12B"),
("S. Women", "Kamaladevi Chattopadhyay", r"Kamaladevi", 2, "s1-15"),
("S. Women", "Amrit Kaur", r"Amrit Kaur", 2, "s1-19"),
("S. Women", "Hansa Mehta", r"Hansa Mehta", 2, "s1-19"),
("S. Women", "Sucheta Kripalani", r"Sucheta", 2, "s1-18"),
("S. Women", "Durgabai Deshmukh", r"Durgabai", 2, "s1-18"),
("S. Women", "Subhadra Kumari Chauhan", r"Subhadra", 2, "s1-12B"),
("S. Women", "Aruna Asaf Ali and the 1942 underground", r"Aruna", 2, "s1-18"),
("S. Women", "Matangini Hazra, shot 1942", r"Matangini", 3, "s1-18"),
("S. Women", "Usha Mehta and the secret Congress radio", r"Usha Mehta", 3, "s1-18"),
("S. Women", "Bhikaiji Cama and the flag raised at Stuttgart, 1907", r"Cama", 3, "s1-12B"),

# T. Madhya Pradesh
("T. Madhya Pradesh", "the Sagar and Narmada territories, 1818", r"Sagar and Narmada|Narmada territor", 1, "s1-23"),
("T. Madhya Pradesh", "the Bhonsla house of Nagpur and Appa Sahib, 1817", r"Appa Sahib|Bhonsla|Bhonsle", 1, "s1-23"),
("T. Madhya Pradesh", "Jawahar Singh Bundela of Chanderi, 1842", r"Bundela|Chanderi", 1, "s1-23"),
("T. Madhya Pradesh", "Shankar Shah and Raghunath Shah, Jabalpur, 1857", r"Shankar Shah", 1, "s1-23"),
("T. Madhya Pradesh", "Bhima Nayak and Tantya Bhil in Nimar", r"Bhima Nayak|Tantya Bhil", 1, "s1-23"),
("T. Madhya Pradesh", "the Central Provinces created in 1861, Nagpur the capital", r"Central Provinces", 1, "s1-23"),
("T. Madhya Pradesh", "the Berar lease and Central Provinces and Berar, 1903", r"Berar", 1, "s1-23"),
("T. Madhya Pradesh", "S.B. Tambe and the first dyarchy ministry, 1920", r"Tambe", 1, "s1-23"),
("T. Madhya Pradesh", "the Nagpur session of the Congress, 1920", r"Nagpur", 1, "s1-23"),
("T. Madhya Pradesh", "the Jabalpur flag satyagraha, 1923", r"[Ff]lag [Ss]atyagraha|Jabalpur", 1, "s1-23"),
("T. Madhya Pradesh", "Sunderlal and Nathuram Modi", r"Sunderlal|Nathuram Modi", 1, "s1-23"),
("T. Madhya Pradesh", "the jungle satyagraha, 1930, Betul and Seoni", r"jungle satyagraha", 1, "s1-23"),
("T. Madhya Pradesh", "the firing at Turia and Ganjan Singh Korku", r"Turia|Ganjan", 1, "s1-23"),
("T. Madhya Pradesh", "Charan Paduka, Chhatarpur, 14 January 1931", r"Charan Paduka", 1, "s1-23"),
("T. Madhya Pradesh", "N.B. Khare and the 1937 ministry", r"Khare", 1, "s1-23"),
("T. Madhya Pradesh", "Ravi Shankar Shukla", r"Shukla", 2, "s1-23"),
("T. Madhya Pradesh", "the Tripuri session, 1939, Bose against Pattabhi Sitaramayya", r"Tripuri", 1, "s1-23"),
("T. Madhya Pradesh", "the Quit India underground in Malwa and Nimar, 1942", r"1942", 1, "s1-23"),
("T. Madhya Pradesh", "the accession of Bhopal, 1949", r"Bhopal", 1, "s1-23"),
("T. Madhya Pradesh", "the states of Madhya Bharat, Vindhya Pradesh and Bhopal", r"Madhya Bharat|Vindhya Pradesh", 1, "s1-23"),
("T. Madhya Pradesh", "the States Reorganisation Commission, 1955", r"States Reorganisation|Reorganisation Commission", 1, "s1-23"),
("T. Madhya Pradesh", "the state of 1 November 1956, Bhopal the capital, Jabalpur the High Court", r"1 November 1956", 1, "s1-23"),
]

def load():
    text = []
    for f in FILES:
        s = open(f, encoding="utf-8").read()
        s = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", s, flags=re.S)
        text.append(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)))
    return " ".join(text)

def main():
    body = load()
    out = []
    for group, fact, probe, pri, home in ROWS:
        n = len(re.findall(probe, body, re.I))
        status = "absent" if n == 0 else ("thin" if n <= 2 else "worked")
        out.append((group, fact, n, status, pri, home, probe))
    if len(sys.argv) > 1:
        dest = os.path.join("/tmp", "missed-" + os.path.basename(ROOT) + ".csv")
    else:
        dest = "polity/work/01/29-missed-facts.csv"
    with open(dest, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["group", "fact", "hits", "status", "priority", "home", "probe"])
        for r in out:
            w.writerow([r[0], r[1], r[2], r[3], r[4], r[5], r[6]])
    total = len(out)
    absent = [r for r in out if r[3] == "absent"]
    thin = [r for r in out if r[3] == "thin"]
    worked = [r for r in out if r[3] == "worked"]
    print(f"checked {total} facts: absent {len(absent)}, thin {len(thin)}, worked {len(worked)}")
    print()
    group = None
    for g, fact, n, st, pri, home, probe in out:
        if g != group:
            print(f"\n**{g}**\n")
            print("| Fact | Hits | State | Priority | Home |")
            print("|---|---|---|---|---|")
            group = g
        print(f"| {fact} | {n} | {st} | P{pri} | {home} |")
    miss = [r for r in absent + thin if r[5]]
    print(f"\nmissing or thin: {len(absent)+len(thin)} of {total}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
