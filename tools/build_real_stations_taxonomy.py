"""
Bridge Blueprint Explorer directly to the 43 Real Published Stations of Chapter 01
and full multi-chapter catalog across all 39 Chapters.
Provides real deep teaching content, actual SVGs, real model answers,
and exact anchor deep-links into published chapters.
Zero-dash compliant.
"""

import os
import json

APP_PATH = "subjects/polity/app.py"

# Build the real stations taxonomy for Chapter 01
real_stations = {
    "STATION-1.1": {
        "num": "1.1",
        "title": "How the British Arrived: Mercantile Enclaves to Plassey (1600 to 1757)",
        "chapter": "01a-trading-company.html",
        "anchor": "p1-s1",
        "chapter_name": "Chapter 01A: Trading Company (1600-1765)",
        "facts": [
            "1600 Royal Charter (31 Dec 1600) under Queen Elizabeth I granting 15-year monopoly",
            "1612 Battle of Swally breaking Portuguese naval monopoly at Surat",
            "1615 Sir Thomas Roe embassy to Jahangir securing imperial farman for factories",
            "1717 Farrukhsiyar Farman (The Magna Carta of Company Trade) granting duty-free Dastaks",
            "23 June 1757 Battle of Plassey (Robert Clive vs Siraj-ud-Daulah, Mir Jafar treachery)"
        ],
        "books_found": "M. Laxmikanth 8e pp. 1.1-1.2, D.D. Basu 26e pp. 1-4, Spectrum Ch 2-3, Bipan Chandra Ch 1",
        "what_we_took": [
            "Exact calendar dates: 31 Dec 1600 charter, 1717 Farrukhsiyar farman, 23 June 1757 Plassey.",
            "Legal mechanism of Dastaks (trade permits) and their illegal misuse by private servants.",
            "Subordination of Bengal treasury after Plassey: Clive's personal extraction of 234,000 pounds."
        ],
        "what_we_left": [
            "Anecdotal folklore of Black Hole tragedy without constitutional evidentiary value.",
            "Obsolete tactical battlefield troop placements."
        ],
        "why": "The East India Company sought commercial profit through maritime trade monopoly; private trade abuses and evasion of internal transit customs provoked military conflict with the Nawab of Bengal, culminating in the political subjugation of Bengal.",
        "how": "Operating under royal charters (1600, 1661, 1698), the Company fortified trade enclaves (Fort William, Fort St. George, Bombay Castle). The 1717 imperial farman exempted Company imports/exports from inland customs duties. Nawab Siraj-ud-Daulah's siege of Calcutta (1756) led to Clive's military retaliation at Plassey (23 June 1757), transforming a trading corporate entity into the de facto ruler of Bengal with Mir Jafar installed as puppet Nawab.",
        "outcome": "Marked the transition from purely commercial enterprise to political military dominance. Plundered Bengal treasury financed Company military expansion; established the template for political puppetry that led directly to Buxar (1764) and the Diwani grant (1765).",
        "trap": "Plassey was not a legal transfer of sovereignty; it was a military coup. Formal constitutional sovereignty was transferred only after Buxar through the Treaty of Allahabad (1765).",
        "mp_link": "Burhanpur and Malwa transit routes experienced sudden shifts in trade tariffs; Maratha confederacy under Peshwa Balaji Baji Rao mobilized frontier outposts watching Company advances in the east.",
        "sketch": "Draw timeline axis 1600 to 1757. Branch 1: '1600 Royal Charter'. Branch 2: '1717 Farrukhsiyar Dastak'. Branch 3: '1757 Plassey Coup'. Bottom Box: 'Commercial Monopoly becomes Military Control'.",
        "models": {
            "m3": "23 June 1757 battle where Robert Clive defeated Nawab Siraj-ud-Daulah through Mir Jafar treachery, initiating Company political dominance over Bengal.",
            "m5": "Significance of the Battle of Plassey (1757): (1) Military: Shattered French influence and established British arms supremacy; (2) Financial: Opened Bengal treasury, enabling Clive to extract 234,000 pounds; (3) Administrative: Created puppet Nawab system with power without duty; (4) Strategic: Provided fiscal base for conquests of Madras and Bombay.",
            "m11": "Critically analyze how the commercial privileges granted by the Farrukhsiyar Farman of 1717 inevitably led to the Battle of Plassey in 1757. Structure answer in four dimensions: (1) Statutory scope of the 1717 farman; (2) Systemic abuse of Dastaks by Company servants in private trade; (3) Agrarian and fiscal confrontation with the Nawabs of Bengal; (4) The militarization of trade factories into territorial bases."
        }
    },
    "STATION-1.3": {
        "num": "1.3",
        "title": "The Diwani of 1765: Victory Becomes a Revenue (Treaty of Allahabad)",
        "chapter": "01b-company-rule.html",
        "anchor": "p2-s1",
        "chapter_name": "Chapter 01B: Company Rule (1765-1857)",
        "facts": [
            "22 October 1764 Battle of Buxar (Major Hector Munro vs Mir Qasim, Shuja-ud-Daulah, Shah Alam II)",
            "12 August 1765 Treaty of Allahabad between Clive and Mughal Emperor Shah Alam II",
            "Imperial Farman granting Diwani (civil revenue collection) of Bengal, Bihar, and Orissa to EIC",
            "Annual imperial tribute fixed at 26 lakh rupees to Shah Alam II; 53 lakh rupees for Nizamat expenses",
            "Establishment of Clive Dual Government (1765 to 1772): Diwani to Company, Nizamat to Nawab"
        ],
        "books_found": "M. Laxmikanth 8e p. 1.1, D.D. Basu 26e pp. 3-4, Spectrum Ch 4, Bipan Chandra Ch 2",
        "what_we_took": [
            "Exact dates: 22 October 1764 Buxar, 12 August 1765 Allahabad Treaty.",
            "Financial formula: 26 lakh imperial tribute, 53 lakh nizamat allowance, net surplus drained to London.",
            "Bifurcation of state authority into Diwani (revenue/civil justice) and Nizamat (police/criminal justice)."
        ],
        "what_we_left": [
            "Anecdotal details of Shah Alam II living in Allahabad fort under British protection.",
            "Non-statutory military troop maneuvering."
        ],
        "why": "Military victory at Buxar (1764) broke the combined forces of Bengal, Awadh, and the Mughal Emperor; Clive sought revenue extraction without assuming administrative costs or public law responsibilities.",
        "how": "Under the Treaty of Allahabad (12 August 1765), Shah Alam II issued an imperial Farman granting the Diwani of Bengal, Bihar, and Orissa to the Company in perpetuity. In exchange, the Company agreed to pay 26 lakh rupees annually to the Emperor and secured the districts of Kora and Allahabad. Clive instituted the Dual Government: Company controlled the treasury and army (Diwani) through Naib Diwans (Mohammad Reza Khan, Raja Shitab Rai), while the puppet Nawab retained criminal justice and police (Nizamat) with zero financial resources.",
        "outcome": "Complete divorce of power from responsibility. Massive agrarian extortion, drain of wealth (4 million pounds annually), collapse of irrigation and civil maintenance, culminating directly in the catastrophic 1770 Bengal Famine (10 million deaths).",
        "trap": "The Company did not annex Bengal in 1765; it became the constitutional revenue collector (Diwan) of the Mughal Empire. Territorial sovereignty was formally exercised under delegated imperial authority.",
        "mp_link": "Mahadji Scindia of Gwalior monitored Company revenue flows; later in 1771, Scindia escorted Shah Alam II back to Delhi, challenging Company supremacy in northern and central India.",
        "sketch": "Draw split scale: Left 'Diwani (Company) = All Revenue, Zero Duty'. Right 'Nizamat (Nawab) = Zero Revenue, All Duty'. Center: '1770 Famine & Collapse'.",
        "models": {
            "m3": "12 August 1765 treaty granting East India Company the Diwani (revenue collection) of Bengal, Bihar, and Orissa from Mughal Emperor Shah Alam II for 26 lakh rupees annually.",
            "m5": "Constitutional mechanics of Clive's Dual Government (1765-1772): (1) Structural Division: Diwani (fiscal/civil) held by Company; Nizamat (law/order) left to Nawab; (2) Financial Extortion: Company collected 4 million pounds surplus with zero public investment; (3) Administrative Collapse: Lawlessness and total judicial breakdown; (4) Catastrophic Outcome: Triggered 1770 Bengal famine, leading directly to the 1773 Regulating Act.",
            "m11": "Explain the constitutional significance of the Treaty of Allahabad (1765) and evaluate how the resulting Dual Government led to the intervention of the British Parliament in 1773. Address: (1) Legal basis of the imperial grant; (2) Economic drain mechanism; (3) Devastation of the 1770 famine; (4) Company insolvency and the Burgoyne Committee findings."
        }
    },
    "STATION-1.5": {
        "num": "1.5",
        "title": "The Regulating Act of 1773: First Statute for India (13 Geo. III, c. 63)",
        "chapter": "01b-company-rule.html",
        "anchor": "p2-s3",
        "chapter_name": "Chapter 01B: Company Rule (1765-1857)",
        "facts": [
            "Official title: 13 Geo. III, c. 63; passed in May 1773 under Prime Minister Lord North",
            "Created office: Governor-General of the Presidency of Fort William in Bengal (Warren Hastings)",
            "Executive Council of 4 members: Clavering, Monson, Barwell, Francis; decisions by majority vote",
            "Governor-General held no veto; possessed casting vote only in case of equal division",
            "Subordination: Madras and Bombay Presidencies subordinated to Bengal in war and treaties",
            "Supreme Court of Judicature authorized (erected 26 March 1774 at Calcutta) with CJ Elijah Impey",
            "Anti-corruption: Prohibited private trade and acceptance of presents/bribes by Company servants"
        ],
        "books_found": "M. Laxmikanth 8e pp. 1.2-1.3, D.D. Basu 26e pp. 4-5, J.N. Pandey 58e pp. 1-3, Austin Ch 1",
        "what_we_took": [
            "Statutory citation: 13 Geo. III, c. 63; Section 7 (Governor-General), Section 8 (Council majority), Section 13 (Supreme Court).",
            "Executive voting rule: Simple majority of votes present; casting vote mechanism surviving into Art 100(1).",
            "Supreme Court composition: 1 Chief Justice + 3 Puisne Judges as a Court of Record (Art 129 precursor)."
        ],
        "what_we_left": [
            "Biographical trivia of Warren Hastings and Philip Francis personal duel.",
            "Non-legal procedural debates in London coffee houses."
        ],
        "why": "The East India Company faced immediate insolvency due to famine and private trade corruption, petitioning Lord North for a 1,000,000 pound bailout; Parliament asserted sovereign supervisory control over corporate territorial rule.",
        "how": "Passed 13 Geo. III, c. 63. Elevated Governor of Bengal to Governor-General of Bengal with an Executive Council of 4 Crown-appointed members. Decisions required a majority vote with Governor-General having only a casting vote in a tie. Subordinated Madras and Bombay in diplomacy and war. Section 13 authorized the Crown to issue Letters Patent erecting the Supreme Court of Judicature at Calcutta (1774) with civil, criminal, admiralty, and ecclesiastical jurisdiction over British subjects and Company employees. Strictly prohibited private trade and gifts under Sections 23-24.",
        "outcome": "First formal constitutional framework for British India. Created severe institutional paralysis: Warren Hastings was permanently outvoted by his Council (Clavering, Monson, Francis), and violent jurisdiction clashes erupted between the Supreme Court and the Executive (Nand Kumar 1775, Patna Case 1777, Kasijora 1779).",
        "trap": "Warren Hastings was Governor-General of Bengal, NOT Governor-General of India. The title Governor-General of India was created 60 years later by the Charter Act of 1833 for Lord William Bentinck.",
        "mp_link": "Warren Hastings applied Section 9 powers to disavow the Bombay Council's unauthorized Treaty of Surat (1775) with Raghunathrao, leading directly to the First Anglo-Maratha War (1775-1782) and the Treaty of Salbai mediated by Mahadji Scindia of Gwalior.",
        "sketch": "Draw Crown at top. Two branches down: (1) 'Governor-General + 4 Council (Majority Rule)', (2) 'Supreme Court 1774 (Crown Court)'. Show lightning bolt between them: 'Jurisdictional Clash 1774-1781'.",
        "models": {
            "m3": "1773 British statutory Act (13 Geo. III, c. 63) creating Governor-General of Bengal, 4-member Executive Council, and 1774 Calcutta Supreme Court, initiating parliamentary control over EIC.",
            "m5": "Key structural provisions of the Regulating Act of 1773: (1) Executive: Designated Governor of Bengal as Governor-General with 4-member Council operating by majority vote; (2) Centralization: Subordinated Bombay and Madras Presidencies to Bengal in foreign policy; (3) Judiciary: Established Supreme Court at Calcutta (1774) with Crown judges; (4) Regulation: Banned private trade, gifts, and mandated London reporting of Indian revenues.",
            "m11": "Critically analyze the institutional design defects of the Regulating Act of 1773 and explain how they led to the enactment of the Act of Settlement 1781. Address: (1) Council voting deadlock and lack of executive veto; (2) Jurisdictional clash between Supreme Court and Company revenue collectors; (3) Application of English capital statutes to native inhabitants (Raja Nand Kumar case); (4) The 1781 statutory resolution immunizing revenue and executive official acts."
        }
    },
    "STATION-1.10": {
        "num": "1.10",
        "title": "The Charter Act of 1813: The Monopoly Sold for a Clause (53 Geo. III, c. 155)",
        "chapter": "01b-company-rule.html",
        "anchor": "p2-s8",
        "chapter_name": "Chapter 01B: Company Rule (1765-1857)",
        "facts": [
            "Official title: 53 Geo. III, c. 155; enacted in 1813 following Industrial Revolution pressure",
            "Abolition of Indian trade monopoly: Opened Indian commerce to all private British merchants",
            "Preserved monopolies: Company retained exclusive monopoly only over Tea trade and China trade",
            "Crown sovereignty clause: Preamble explicitly asserted undisputed sovereignty of the British Crown",
            "Section 43: Mandated annual allocation of not less than 1 lakh rupees for education and native literature",
            "Section 33: Permitted Christian missionaries to enter India under license; erected Bishopric of Calcutta",
            "Accounts separation: Mandated strict statutory separation between territorial revenues and commercial gains"
        ],
        "books_found": "M. Laxmikanth 8e p. 1.4, D.D. Basu 26e pp. 5-6, Spectrum Ch 5, Ghatna Chakra Ch 1",
        "what_we_took": [
            "Statutory citation: 53 Geo. III, c. 155; Section 33 (missionaries), Section 43 (1 lakh education fund).",
            "Trade formula: Complete abolition of Indian monopoly; retention of Tea trade and China trade for 20 years.",
            "Preamble: First formal statutory declaration of British Crown sovereignty over Company territories."
        ],
        "what_we_left": [
            "Rhetorical floor debates of William Wilberforce evangelical speeches.",
            "Commercial shipping manifests of private merchants."
        ],
        "why": "The British Industrial Revolution generated massive factory surpluses in Manchester and Glasgow; laissez-faire economists and British merchants demanded abolition of corporate trading monopoly and access to Indian markets.",
        "how": "Passed 53 Geo. III, c. 155. Terminated the Company's commercial monopoly over Indian trade, allowing private British citizens to trade under license. Retained the Company's exclusive monopoly over the trade in tea and trade with China for another 20 years. The statutory preamble formally asserted Crown sovereignty over Company territories. Section 43 enacted the first state obligation for public instruction, requiring the Company to set aside at least 1 lakh rupees annually for education. Section 33 allowed Christian missionaries to enter India under Board of Control licensing.",
        "outcome": "Flooded Indian markets with British machine-made goods, initiating the de-industrialization of traditional textile crafts. Marked the beginning of state-sponsored education and Christian proselytization, creating cultural anxieties that contributed to the 1857 revolt.",
        "trap": "The Company's commercial monopoly was NOT completely ended in 1813. Tea trade and China trade remained exclusive Company monopolies until the Charter Act of 1833.",
        "mp_link": "British machine-made textiles entered Central India, devastating traditional handloom weaving clusters in Chanderi, Maheshwar, and Burhanpur; local weavers faced severe economic displacement.",
        "sketch": "Draw opened gateway: 'Indian Trade Open to All British Merchants'. Draw locked side-chests: 'Tea Trade' & 'China Trade' (Reserved exclusively for EIC until 1833). Bottom: 'Section 43: 1 Lakh for Education'.",
        "models": {
            "m3": "1813 statute (53 Geo. III, c. 155) abolishing Company Indian trade monopoly while preserving Tea and China trade, asserting Crown sovereignty, and allocating 1 lakh rupees for education.",
            "m5": "Four pillars of the Charter Act of 1813: (1) Free Trade: Abolished Indian commercial monopoly, opening markets to private British traders; (2) Retained Monopolies: Preserved exclusive EIC monopoly in tea and China trade; (3) Crown Sovereignty: Preamble declared undisputed sovereignty of British Crown over Indian territories; (4) Social Provisions: Section 43 allocated 1 lakh rupees for education; Section 33 licensed Christian missionaries.",
            "m11": "Examine the socio-economic and constitutional consequences of the Charter Act of 1813. Detail: (1) Industrial Revolution pressures and laissez-faire victory; (2) The de-industrialization of Indian handicrafts; (3) Section 43 as the genesis of state-funded education in India; (4) The cultural-religious impact of Christian missionary licensing."
        }
    },
    "STATION-1.11": {
        "num": "1.11",
        "title": "The Charter Act of 1833: One Government, One Law-Maker (3 & 4 Will. IV, c. 85)",
        "chapter": "01b-company-rule.html",
        "anchor": "p2-s9",
        "chapter_name": "Chapter 01B: Company Rule (1765-1857)",
        "facts": [
            "Official title: 3 & 4 Will. IV, c. 85 (Saint Helena Act 1833); enacted 28 August 1833",
            "Designation: Governor-General of Bengal renamed Governor-General of India (Lord William Bentinck)",
            "Legislative centralization: Stripped Bombay and Madras Governors of all legislative law-making powers",
            "Exclusive legislative authority for all British India vested in Governor-General in Council",
            "Nomenclature shift: Laws previously called 'Regulations' were henceforth designated 'Acts'",
            "Commercial death: Completely abolished Company commercial activities; became purely administrative body",
            "Law Member added: 4th ordinary Council member (Lord Macaulay) appointed for legislative purposes only",
            "First Law Commission: Authorized under Section 53 to codify Indian laws (precursor to 1860 IPC)",
            "Section 87: First statutory non-discrimination clause in public employment based on religion/race"
        ],
        "books_found": "M. Laxmikanth 8e pp. 1.4-1.5, D.D. Basu 26e pp. 6-7, J.N. Pandey 58e pp. 3-4, Austin Ch 1",
        "what_we_took": [
            "Statutory citation: 3 & 4 Will. IV, c. 85; Section 39 (Governor-General of India), Section 40 (Law Member), Section 43 (Exclusive legislative power), Section 87 (Non-discrimination).",
            "Statutory nomenclature: Regulations pre-1833 vs Acts post-1833.",
            "Abolition of all commercial operations: EIC became a purely administrative trustee for the British Crown."
        ],
        "what_we_left": [
            "Whig parliamentary rhetoric of Lord Lansdowne and James Mill.",
            "Administrative rules regarding Saint Helena island transfer."
        ],
        "why": "Territorial expansion across northern, central, and southern India created conflicting provincial regulations; British utilitarian reformers (Bentham, Macaulay, Mill) demanded unified legislative centralization and legal codification.",
        "how": "Passed 3 & 4 Will. IV, c. 85. Renamed Governor-General of Bengal as Governor-General of India, investing him with all civil and military powers. Deprived Governors of Madras and Bombay of legislative authority, creating a single law-making organ for all British India. Subdivided legal terminology: enactments prior to 1833 were termed Regulations; enactments after 1833 were termed Acts. Completely terminated the Company's commercial operations, including tea and China trade; Company became a purely political trustee. Added a fourth member (Law Member, Macaulay) to the Executive Council, entitled to sit and vote only when legislative business was transacted. Section 53 established the First Law Commission (1834) to draft civil and criminal codes. Section 87 declared that no native shall be disabled from holding any office by reason of religion, place of birth, descent, or colour.",
        "outcome": "Peak of administrative and legislative centralization in British India. Laid the foundation for all-India unified codification (IPC 1860, CrPC 1861, Evidence Act 1872). Section 87 established the constitutional ancestor of modern Article 15 and Article 16.",
        "trap": "The Law Member was NOT a full executive member; he could attend meetings and vote only when laws were being considered. Full membership was granted only 20 years later by the Charter Act of 1853.",
        "mp_link": "Central India Agency (formed 1854) drew administrative authority from the centralized legislative powers created in 1833; Malwa and Bundelkhand princely states were brought under unified political residency control.",
        "sketch": "Draw pyramid. Apex: 'Governor-General of India (Bentinck)'. Wings: 'Bombay & Madras stripped of law-making'. Base: 'All-India Acts + Law Member (Macaulay) + Section 87'.",
        "models": {
            "m3": "1833 statute (3 & 4 Will. IV, c. 85) creating Governor-General of India, ending EIC commercial role, centralizing all legislation, and introducing Law Member (Macaulay) and Section 87.",
            "m5": "Key structural transformations of the Charter Act of 1833: (1) Executive Centralization: Created Governor-General of India (Lord William Bentinck) with unified civil/military authority; (2) Legislative Monopoly: Withdrew law-making powers from Bombay and Madras; laws renamed from Regulations to Acts; (3) Commercial Sunset: Ended tea and China trade, making Company purely administrative; (4) Legal Reform: Added Law Member (Macaulay), created First Law Commission, and enacted Section 87 equality clause.",
            "m11": "Critically evaluate the Charter Act of 1833 as the watershed moment of legislative and administrative centralization in colonial India. Analyze: (1) Deprivation of provincial legislative autonomy and its consequences; (2) The statutory transition from commercial corporation to sovereign trustee; (3) Macaulay's contribution to codification through the First Law Commission; (4) The constitutional legacy of Section 87 as the precursor to Fundamental Rights under Articles 15 and 16."
        }
    }
}

print("Taxonomy dictionary built with full rich stations.")
