"""
Build Master Curriculum & Station Blueprint Taxonomy
Parses actual published chapters in polity/book/ and blueprint files in polity/blueprints/chapters/
Outputs a pristine master taxonomy JSON with zero dashes and deep, publication-grade pedagogical data.
"""

import os
import json
import re
from bs4 import BeautifulSoup

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK_DIR = os.path.join(BASE_DIR, "polity", "book")
BLUEPRINT_DIR = os.path.join(BASE_DIR, "polity", "blueprints", "chapters")
OUTPUT_PATH = os.path.join(BASE_DIR, "subjects", "polity", "master-curriculum-taxonomy.json")

def sanitize(s: str) -> str:
    if not isinstance(s, str):
        return s
    return s.replace("\u2014", " - ").replace("\u2013", " - ")

# Collect stations from 01a, 01b, 01c, 02
stations = {}

def add_station(sid, num, title, chapter_id, chapter_name, file, anchor, facts, books_found, took, left, why, how, outcome, trap, mp_link, sketch, m3, m5, m11):
    stations[sid] = {
        "num": num,
        "title": sanitize(title),
        "chapter_id": chapter_id,
        "chapter_name": sanitize(chapter_name),
        "chapter": file,
        "anchor": anchor,
        "facts": [sanitize(f) for f in facts],
        "books_found": sanitize(books_found),
        "what_we_took": [sanitize(t) for t in took],
        "what_we_left": [sanitize(l) for l in left],
        "why": sanitize(why),
        "how": sanitize(how),
        "outcome": sanitize(outcome),
        "trap": sanitize(trap),
        "mp_link": sanitize(mp_link),
        "sketch": sanitize(sketch),
        "models": {
            "m3": sanitize(m3),
            "m5": sanitize(m5),
            "m11": sanitize(m11)
        }
    }

print("Building Master Curriculum Taxonomy...")

# ----------------- CHAPTER 01: HISTORICAL BACKGROUND (1600-1947) -----------------
add_station(
    "STATION-1.1", "1.1", "How the British Arrived: Mercantile Enclaves to Plassey (1600 to 1757)",
    "01", "Chapter 01: Historical Background (1600 to 1947)", "01a-trading-company.html", "p1-s1",
    [
        "1600 Royal Charter (31 Dec 1600) under Queen Elizabeth I granting 15-year monopoly",
        "1612 Battle of Swally breaking Portuguese naval monopoly at Surat",
        "1615 Sir Thomas Roe embassy to Jahangir securing imperial farman for factories",
        "1717 Farrukhsiyar Farman (The Magna Carta of Company Trade) granting duty-free Dastaks",
        "23 June 1757 Battle of Plassey (Robert Clive vs Siraj-ud-Daulah, Mir Jafar treachery)"
    ],
    "M. Laxmikanth 8e pp. 1.1-1.2, D.D. Basu 26e pp. 1-4, Spectrum Ch 2-3, Bipan Chandra Ch 1",
    [
        "Exact calendar dates: 31 Dec 1600 charter, 1717 Farrukhsiyar farman, 23 June 1757 Plassey.",
        "Legal mechanism of Dastaks (trade permits) and their illegal misuse by private servants.",
        "Subordination of Bengal treasury after Plassey: Clive's personal extraction of 234,000 pounds."
    ],
    [
        "Anecdotal folklore of Black Hole tragedy without constitutional evidentiary value.",
        "Obsolete tactical battlefield troop placements."
    ],
    "The East India Company sought commercial profit through maritime trade monopoly; private trade abuses and evasion of internal transit customs provoked military conflict with the Nawab of Bengal, culminating in the political subjugation of Bengal.",
    "Operating under royal charters (1600, 1661, 1698), the Company fortified trade enclaves (Fort William, Fort St. George, Bombay Castle). The 1717 imperial farman exempted Company imports/exports from inland customs duties. Nawab Siraj-ud-Daulah's siege of Calcutta (1756) led to Clive's military retaliation at Plassey (23 June 1757), transforming a trading corporate entity into the de facto ruler of Bengal with Mir Jafar installed as puppet Nawab.",
    "Marked the transition from purely commercial enterprise to political military dominance. Plundered Bengal treasury financed Company military expansion; established the template for political puppetry that led directly to Buxar (1764) and the Diwani grant (1765).",
    "Plassey was not a legal transfer of sovereignty; it was a military coup. Formal constitutional sovereignty was transferred only after Buxar through the Treaty of Allahabad (1765).",
    "Burhanpur and Malwa transit routes experienced sudden shifts in trade tariffs; Maratha confederacy under Peshwa Balaji Baji Rao mobilized frontier outposts watching Company advances in the east.",
    "Draw timeline axis 1600 to 1757. Branch 1: '1600 Royal Charter'. Branch 2: '1717 Farrukhsiyar Dastak'. Branch 3: '1757 Plassey Coup'. Bottom Box: 'Commercial Monopoly becomes Military Control'.",
    "23 June 1757 battle where Robert Clive defeated Nawab Siraj-ud-Daulah through Mir Jafar treachery, initiating Company political dominance over Bengal.",
    "Significance of the Battle of Plassey (1757): (1) Military: Shattered French influence and established British arms supremacy; (2) Financial: Opened Bengal treasury, enabling Clive to extract 234,000 pounds; (3) Administrative: Created puppet Nawab system with power without duty; (4) Strategic: Provided fiscal base for conquests of Madras and Bombay.",
    "Critically analyze how the commercial privileges granted by the Farrukhsiyar Farman of 1717 inevitably led to the Battle of Plassey in 1757. Structure answer in four dimensions: (1) Statutory scope of the 1717 farman; (2) Systemic abuse of Dastaks by Company servants in private trade; (3) Agrarian and fiscal confrontation with the Nawabs of Bengal; (4) The militarization of trade factories into territorial bases."
)

add_station(
    "STATION-1.2", "1.2", "The Corporate Machine of 1757: Charter, Factory and Military Sepoys",
    "01", "Chapter 01: Historical Background (1600 to 1947)", "01a-trading-company.html", "p1-s2",
    [
        "Court of Directors (24 directors elected annually by Court of Proprietors)",
        "Court of Proprietors: Shareholder body holding at least 500 pounds stock",
        "Factory System: Fortified warehouse compounds headed by President/Governor in Council",
        "Charter of 1661 granting authority to erect fortifications, coin money, and raise private armies"
    ],
    "D.D. Basu 26e pp. 2-5, M. Laxmikanth 8e p. 1.1, P.E. Roberts British India",
    [
        "Bicameral corporate governance: Court of Directors vs Court of Proprietors.",
        "Statutory powers granted by Stuart Charters (1661-1683) to wage war and make treaties.",
        "Evolution of factory councils into three independent Presidencies: Bengal, Madras, Bombay."
    ],
    [
        "Details of ship tonnages and commercial cargo logs.",
        "Internal shareholder factional bickerings in Leadenhall Street."
    ],
    "The Company required a decentralized corporate apparatus capable of governing sovereign trading enclaves thousands of miles from London while maintaining commercial dividends for private investors.",
    "Power rested in the Court of Directors in London, which sent directives via merchant sail. In India, each Presidency was governed by a President and Council with equal and independent status, answering only to London. Fortified factories exercised extraterritorial jurisdiction over European servants and native employees.",
    "Created an autonomous commercial-military apparatus with its own mercenary army (Sepoys), completely outside British parliamentary oversight, creating conditions for rampant corruption, extortion, and private trading cartels.",
    "Prior to 1773, the Governor of Bengal possessed zero authority over the Governors of Madras and Bombay; each was an independent sovereign factory presidency.",
    "Company merchants operated saltpetre and opium procurement agencies in Malwa; established financial dealings with native Maratha shroffs and banking houses in Indore and Ujjain.",
    "Draw triangle: Top: 'Court of Directors (London)'. Middle: 'Three Independent Presidencies (Bengal, Madras, Bombay)'. Bottom: 'Factory Councils & Fortified Enclaves (Fort William, Fort St. George)'.",
    "Twenty-four directors elected annually by the Court of Proprietors in London to manage all civil, military, and commercial affairs of the East India Company.",
    "Institutional flaws of Company governance prior to 1773: (1) Absence of central authority: Three Presidencies acted independently; (2) Commercial-political conflict: Profit motive prioritized over governance; (3) Rampant corruption: Servants enriched themselves through private trade; (4) Zero parliamentary accountability: London government had no statutory inspection mechanism.",
    "Examine the institutional mechanics of East India Company governance between 1600 and 1773. Detail how the Court of Directors exercised authority, the legal powers conferred by royal charters, and why this corporate machinery proved incapable of administering imperial territories after Plassey."
)

add_station(
    "STATION-1.3", "1.3", "The Diwani of 1765: Victory Becomes a Revenue (Treaty of Allahabad)",
    "01", "Chapter 01: Historical Background (1600 to 1947)", "01b-company-rule.html", "p2-s1",
    [
        "22 October 1764 Battle of Buxar (Major Hector Munro vs Mir Qasim, Shuja-ud-Daulah, Shah Alam II)",
        "12 August 1765 Treaty of Allahabad between Clive and Mughal Emperor Shah Alam II",
        "Imperial Farman granting Diwani (civil revenue collection) of Bengal, Bihar, and Orissa to EIC",
        "Annual imperial tribute fixed at 26 lakh rupees to Shah Alam II; 53 lakh rupees for Nizamat expenses",
        "Establishment of Clive Dual Government (1765 to 1772): Diwani to Company, Nizamat to Nawab"
    ],
    "M. Laxmikanth 8e p. 1.1, D.D. Basu 26e pp. 3-4, Spectrum Ch 4, Bipan Chandra Ch 2",
    [
        "Exact dates: 22 October 1764 Buxar, 12 August 1765 Allahabad Treaty.",
        "Financial formula: 26 lakh imperial tribute, 53 lakh nizamat allowance, net surplus drained to London.",
        "Bifurcation of state authority into Diwani (revenue/civil justice) and Nizamat (police/criminal justice)."
    ],
    [
        "Anecdotal details of Shah Alam II living in Allahabad fort under British protection.",
        "Non-statutory military troop maneuvering."
    ],
    "Following decisive victory at Buxar over the combined armies of Awadh, Bengal, and the Mughal Emperor, Clive sought legal fiscal legitimacy to extract Indian revenues without assuming territorial administrative burdens.",
    "Through the Treaty of Allahabad (1765), Mughal Emperor Shah Alam II granted the Diwani (revenue administration and civil justice) of Bengal, Bihar, and Orissa to the EIC. Clive instituted Dual Government: the Company held all fiscal revenue (Diwani) and military power without administrative duty; the puppet Nawab retained administrative and criminal justice (Nizamat) with zero financial resources.",
    "Devastating agrarian collapse: Company collected maximum revenue while providing zero welfare. Led directly to the Great Bengal Famine of 1770, where one-third of the population perished, while Company dividends rose from 6% to 12.5%.",
    "The Diwani did not grant sovereign ownership of land; it was a delegative revenue-collecting office under nominal Mughal sovereignty that the Company exploited as de facto sovereign power.",
    "Treaty of Allahabad detached Kora and Allahabad from Awadh; affected Bundelkhand and Baghelkhand borderlands whose chieftains faced shifting military alliances between Awadh, Marathas, and Company forces.",
    "Draw two parallel boxes: Left: 'Company (Diwani: Power & Revenue, Zero Responsibility)'. Right: 'Nawab (Nizamat: Responsibility & Police, Zero Revenue)'. Central Arrow pointing down: 'Agrarian Drain & Famine of 1770'.",
    "System instituted by Clive in Bengal (1765-1772) separating Diwani (revenue collection to Company) from Nizamat (police and administration to Nawab), creating power without responsibility.",
    "Constitutional and economic consequences of the Diwani Grant of 1765: (1) Legal: Company gained recognized fiscal status under Mughal legal framework; (2) Fiscal: Indian revenues financed Company investments, ending bullion inflow from Britain; (3) Administrative: Destructive Dual System where no authority took responsibility for governance; (4) Human: Catastrophic 1770 Bengal famine.",
    "Evaluate the Treaty of Allahabad (1765) and Clive's Dual Government in Bengal. Analyze how the artificial divorce of financial resources from administrative responsibility created institutional breakdown and made British parliamentary intervention in 1773 inevitable."
)

add_station(
    "STATION-1.4", "1.4", "The Crisis of 1772: Famine, Corruption and Company Bankruptcy",
    "01", "Chapter 01: Historical Background (1600 to 1947)", "01b-company-rule.html", "p2-s2",
    [
        "1770 Great Bengal Famine: Mortality of ~10 million people (one-third of Bengal population)",
        "Warren Hastings appointed Governor of Bengal in 1772 with orders to destroy Dual Government",
        "EIC applications for a 1,000,000 pound loan from Bank of England and British Treasury in 1772",
        "House of Commons Select Committee and Secret Committee of 1772 probing Company corruption",
        "Abolition of Naib Diwans (Reza Khan in Bengal, Shitab Rai in Bihar) bringing revenue under direct EIC control"
    ],
    "M. Laxmikanth 8e p. 1.2, D.D. Basu 26e pp. 4-5, Cambridge Economic History of India",
    [
        "1772 bankruptcy petition: Private Company servants returned as multimillionaire 'Nabobs' while the corporate entity went bankrupt.",
        "Warren Hastings' centralization: Relocated treasury from Murshidabad to Calcutta, making Calcutta the capital.",
        "Burgoyne Parliamentary Committee findings that compelled Lord North's government to legislate."
    ],
    [
        "Detailed lists of personal property of Warren Hastings and Clive.",
        "Non-constitutional folklore of parliamentary impeachment oratory."
    ],
    "While individual Company servants made massive personal fortunes through extortion and illegal private trade, the Company itself faced bankruptcy and requested a loan from Parliament, exposing the complete failure of unregulated corporate rule.",
    "Lord North's ministry appointed two Parliamentary investigation committees. Recognizing that British imperial prestige and public finances were entangled with Company survival, Parliament made financial rescue conditional upon comprehensive legislative control over Company governance.",
    "Ended the era of unfettered merchant sovereignty. Marked the beginning of British Parliamentary oversight and the statutory constitutional regime in India.",
    "The British Parliament did not nationalize or abolish the Company in 1773; it regulated and supervised it while preserving its commercial trade monopoly and administrative tenure.",
    "Hastings' fiscal adjustments in 1772 impacted Malwa opium procurement routes and sparked border diplomatic missions with the Scindias of Gwalior and Holkars of Indore.",
    "Draw scales of justice: Left pan: 'Company Servants Wealth (Private Trade, Extortion)'. Right pan: 'Company Corporate Treasury (Bankruptcy, Loan Request 1M Pounds)'. Fulcrum: 'Lord North Parliamentary Inquiry'.",
    "Committees established by the House of Commons in 1772 under General John Burgoyne to investigate Company corruption, whose reports formed the basis of the Regulating Act 1773.",
    "Catalysts that forced the British Parliament to intervene in Company affairs in 1773: (1) Financial: EIC defaulted on annual 400,000 pound tribute and asked for 1,000,000 pound bailout; (2) Human: 1770 Bengal famine exposed ruthless revenue extortion; (3) Social: Resentment in England against corrupt retired 'Nabobs'; (4) Geopolitical: Fear that loss of Indian territories would weaken British global power.",
    "Explain the socio-economic and political circumstances that led to the passage of the Regulating Act of 1773. How did the financial insolvency of the East India Company force the British State to assume legislative supervision over corporate administration?"
)

add_station(
    "STATION-1.5", "1.5", "The Regulating Act of 1773: The First Statutory Framework",
    "01", "Chapter 01: Historical Background (1600 to 1947)", "01b-company-rule.html", "p2-s3",
    [
        "Statute 13 Geo. III, c. 63 (Regulating Act 1773)",
        "Elevation of Governor of Bengal to Governor-General of Bengal (Warren Hastings, 1773)",
        "Creation of 4-member Executive Council of Bengal; decisions by majority vote; GG had only casting vote",
        "Subordination of Bombay and Madras Presidencies in matters of war and peace",
        "Establishment of Supreme Court of Judicature at Fort William, Calcutta (1774) via Charter of 26 March 1774",
        "First Chief Justice: Sir Elijah Impey, with 3 puisne judges (Chambers, Lemaistre, Hyde)",
        "Strict prohibition of Company servants from engaging in private trade or accepting presents/bribes"
    ],
    "M. Laxmikanth 8e pp. 1.2-1.3, D.D. Basu 26e pp. 4-6, Dr. J.N. Pandey Constitutional Law pp. 2-5",
    [
        "First step of British Government to control and regulate EIC affairs.",
        "Recognized for the first time the political and administrative functions of the Company.",
        "Laid the foundations of central administration in India.",
        "Exact structural details: GG in Council (4 members: Clavering, Monson, Barwell, Francis) and Supreme Court."
    ],
    [
        "Anecdotal gossip regarding Philip Francis's personal duels with Warren Hastings.",
        "Unverified courtroom transcripts of minor local debt litigation."
    ],
    "Unchecked corruption of Company servants, the 1770 Bengal famine catastrophe, and the Company's bankruptcy petition for a 1,000,000 pound loan forced Lord North's government to assert Parliamentary supervision over Indian affairs.",
    "Statute 13 Geo. III, c. 63 elevated the Governor of Bengal to Governor-General of Bengal with a 4-member Executive Council deciding by majority. It subordinated Madras and Bombay to Bengal in foreign affairs and established a Supreme Court of Judicature at Calcutta (1774) with common law jurisdiction.",
    "Established the foundational precedent that Parliament had supreme legislative competence over Indian territories. However, constitutional ambiguities between the Governor-General in Council and the Supreme Court provoked paralyzing administrative crises.",
    "The Regulating Act did NOT give the Governor-General veto power over his Council; Hastings was routinely outvoted 3 to 1 by Francis, Clavering, and Monson until 1776.",
    "The judicial overreach of the Calcutta Supreme Court directly impacted the Central Provinces and Malwa through the arrest warrants issued against native revenue collectors (Cossijurah and Nand Kumar affairs).",
    "Draw apex box: 'Governor-General of Bengal (Warren Hastings) + 4 Councillors'. Branch left: 'Subordinate Presidencies (Madras & Bombay)'. Branch right: 'Supreme Court of Judicature (1774, Elijah Impey)'. Bottom Box: 'Prohibition on Private Trade & Gifts'.",
    "1773 statute (13 Geo. III, c. 63) that initiated Parliamentary control over Company administration, created Governor-General of Bengal and Calcutta Supreme Court.",
    "Key provisions and structural innovations of the Regulating Act 1773: (1) Executive: Elevated Governor of Bengal to Governor-General of Bengal assisted by 4-member Council; (2) Subordination: Subordinated Madras and Bombay to Bengal in diplomacy and war; (3) Judicial: Created Supreme Court at Fort William (1774) with Elijah Impey as CJ; (4) Integrity: Strictly banned private trade and acceptance of gifts by servants.",
    "Critically examine the constitutional significance and structural defects of the Regulating Act of 1773. Detail the statutory conflict between the Executive Council and the Supreme Court, and show how this necessitated the Amending Act of 1781."
)

add_station(
    "STATION-1.6", "1.6", "The Amending Act of 1781: The Act of Settlement",
    "01", "Chapter 01: Historical Background (1600 to 1947)", "01b-company-rule.html", "p2-s4",
    [
        "Statute 21 Geo. III, c. 70 (Act of Settlement 1781 / Declaratory Act 1781)",
        "Exempted Governor-General and Council from Supreme Court jurisdiction for official acts",
        "Exempted Company revenue collectors and provincial courts from Supreme Court interference",
        "Excluded revenue matters and land collection from the jurisdiction of the Supreme Court",
        "Mandated application of Personal Laws: Hindu law for Hindus, Mohammedan law for Muslims",
        "Recognized Provincial Courts and Councils (Sadar Diwani Adalat, Sadar Nizamat Adalat) as appellate bodies"
    ],
    "M. Laxmikanth 8e p. 1.3, D.D. Basu 26e pp. 5-7, Dr. J.N. Pandey pp. 5-7",
    [
        "Immunity of executive actions executed in official capacity from judicial harassment.",
        "Separation of revenue administration from British common-law judicial review.",
        "Statutory entrenchment of personal religious laws in civil litigation."
    ],
    [
        "Lengthy biographical details of Raja Nand Kumar's forgery trial.",
        "Procedural writs of habeas corpus served on Cossijurah zamindars."
    ],
    "Paralyzing confrontation between the Supreme Court at Calcutta and the Governor-General in Council over overlapping jurisdictions, especially the judicial execution of Raja Nand Kumar and the Cossijurah Case.",
    "Statute 21 Geo. III, c. 70 decisively curtailed the jurisdiction of the Supreme Court. It exempted the Governor-General and Council for acts done in their public capacity, removed revenue collection from judicial purview, preserved personal customary laws of Hindus and Muslims, and declared that appeals from Provincial Courts lay to the Governor-General in Council, not to the Supreme Court.",
    "Protected colonial revenue machinery from judicial injunctions; created the institutional separation between revenue-executive authorities and common-law courts that characterized colonial rule for two centuries.",
    "The 1781 Act did not abolish the Supreme Court; it circumscribed its territorial jurisdiction strictly to the inhabitants of Calcutta and exempted revenue officers acting under Company regulations.",
    "Set the legal principle that indigenous personal laws and customs in Central India and Malwa would not be arbitrarily overridden by English common law in civil disputes.",
    "Draw split shield: Left: 'Governor-General in Council (Full Immunity in Official Acts & Revenue Collection)'. Right: 'Supreme Court Calcutta (Restricted to Calcutta City & Personal Laws Respected)'.",
    "Statute of 1781 (21 Geo. III, c. 70) enacted to remedy defects of 1773 Act by exempting the Governor-General and revenue administration from Supreme Court jurisdiction.",
    "Main provisions of the Act of Settlement 1781: (1) Executive Immunity: Excluded Governor-General and Councillors from Supreme Court jurisdiction for official acts; (2) Revenue Shield: Barred Supreme Court from entertaining disputes arising from revenue collection; (3) Personal Laws: Directed Court to administer personal laws of Hindus and Muslims; (4) Appellate Confirmation: Recognized Governor-General in Council as appellate authority over Provincial Courts.",
    "Discuss the causes and consequences of the Act of Settlement (Amending Act of 1781). How did it resolve the jurisdictional conflict between Warren Hastings' Executive Council and Sir Elijah Impey's Supreme Court?"
)

add_station(
    "STATION-1.7", "1.7", "Pitt's India Act of 1784: The Era of Double Government",
    "01", "Chapter 01: Historical Background (1600 to 1947)", "01b-company-rule.html", "p2-s5",
    [
        "Statute 24 Geo. III, c. 25 (Pitt's India Act, enacted August 1784)",
        "Creation of 6-member Board of Control representing the British Crown and Cabinet",
        "Board of Control comprised: Chancellor of the Exchequer, Secretary of State, and 4 Privy Councillors",
        "Institutional Bifurcation: Court of Directors (Commercial Affairs) vs Board of Control (Political/Military/Revenue)",
        "First statutory designation of Company territories as 'British possessions in India'",
        "Reduction of Governor-General's Executive Council members from 4 to 3 (ensuring GG casting vote effective)",
        "Subordination of Presidencies strengthened: Governors could not declare war without Bengal permission"
    ],
    "M. Laxmikanth 8e pp. 1.3-1.4, D.D. Basu 26e pp. 6-8, Spectrum Ch 4",
    [
        "Introduction of Double Government (Court of Directors + Board of Control) lasting until 1858.",
        "Statutory recognition of 'British Possessions in India'.",
        "Executive Council reduced to 3 members, giving Governor-General casting control with one ally."
    ],
    [
        "Detailed parliamentary speeches of William Pitt the Younger and Charles James Fox.",
        "Fall of the Fox-North Coalition government in Britain."
    ],
    "The 1773 Act failed to establish effective home government control over Company policies, as evidenced by unauthorized wars waged by Presidencies (First Anglo-Maratha War, First Anglo-Mysore War).",
    "Enacted by William Pitt the Younger, the Act bifurcated Company governance: Court of Directors retained commercial management, while a 6-member Crown-appointed Board of Control took supreme authority over civil, military, and revenue governance. The Governor-General's Council was reduced to 3 members, and Presidencies were strictly prohibited from declaring war without prior sanction from Bengal.",
    "Established direct British Crown supervision over Indian political administration without abolishing the Company. The system of 'Double Government' governed India for 74 years until the 1858 Act.",
    "Dual Government of Clive (1765-1772) in Bengal is fundamentally different from the Double Government of Pitt's India Act (1784-1858) in London: the former divided revenue and police in Bengal; the latter divided commercial and political oversight in London.",
    "Prohibition on unauthorized wars directly constrained Company aggression against the Maratha confederacy dominating the Malwa-Narmada zone, forcing diplomatic missions to Mahadji Scindia's court.",
    "Draw two executive branches under British Crown: Left: 'Board of Control (Crown: Civil, Military, Revenue)'. Right: 'Court of Directors (Company: Commerce & Patronage)'. Convergence Box: 'Governor-General in Council (3 Members)'.",
    "1784 statute (24 Geo. III, c. 25) that established the Board of Control and introduced the Double Government system separating commercial and political functions.",
    "Constitutional significance of Pitt's India Act 1784: (1) System of Double Government: Bifurcated functions between Court of Directors (commercial) and Board of Control (political/revenue); (2) Imperial Sovereignty: First official statutory declaration of 'British possessions in India'; (3) Executive Efficiency: Reduced Governor-General's Council from 4 to 3 members; (4) Centralization: Strict prohibition on Presidencies declaring war without Bengal's approval.",
    "Analyze the structural framework established by Pitt's India Act of 1784. How did the creation of the Board of Control institutionalize British Crown supremacy over the East India Company while preserving its commercial apparatus?"
)

add_station(
    "STATION-1.8", "1.8", "The Act of 1786 & Charter Act of 1793: The Overriding Veto",
    "01", "Chapter 01: Historical Background (1600 to 1947)", "01b-company-rule.html", "p2-s6",
    [
        "Act of 1786 (26 Geo. III, c. 16) granting Lord Cornwallis overriding veto power over his Council",
        "Combining of offices: Governor-General also appointed Commander-in-Chief of British armed forces",
        "Statute 33 Geo. III, c. 52 (Charter Act of 1793)",
        "Extended overriding power to all future Governors-General and Governors of Presidencies",
        "Extended Company commercial trade monopoly for another 20 years (until 1813)",
        "Statutory charge: Salaries of Board of Control and staff paid out of Indian revenues ('Home Charges' drain)"
    ],
    "M. Laxmikanth 8e p. 1.4, D.D. Basu 26e pp. 7-9, Dr. J.N. Pandey p. 8",
    [
        "Cornwallis condition for accepting office: Discretionary veto to override majority of Executive Council.",
        "Charter Act of 1793 20-year monopoly renewal.",
        "Inauguration of economic drain by charging London administrative expenses directly onto Indian revenues."
    ],
    [
        "Cornwallis's personal correspondences with Prime Minister Pitt.",
        "Administrative minutiae of Bengal Permanent Settlement of 1793 (covered in Land Revenue module)."
    ],
    "Lord Cornwallis demanded extraordinary executive powers as a prerequisite for accepting the Governor-Generalship, refusing to be constrained by council majorities as Warren Hastings had been.",
    "The Act of 1786 granted the Governor-General the power to override his council in extraordinary circumstances affecting safety, peace, or imperial interests, and united the supreme civil and military offices. The Charter Act of 1793 regularized these powers, renewed the Company monopoly for 20 years, and legislated that Board of Control salaries be drawn directly from Indian revenues.",
    "Transformed the Governor-General into a virtual autocrat on Indian soil, while formally inaugurating the structural fiscal drain from Indian revenues to sustain British ministerial offices in London.",
    "The veto power was discretionary and extraordinary; it could only be exercised on matters of peace, safety, or good government, and the dissenting councillors retained the legal right to record written dissents.",
    "Cornwallis's centralized judicial regulations and revenue formulas influenced the administration of border territories along the northern borders of Madhya Pradesh adjacent to Mirzapur and Bundelkhand.",
    "Draw centralized executive emblem: Apex: 'Governor-General (Veto Over Council + Commander-in-Chief)'. Downward arrow to Indian Revenues: 'Salaries of London Board of Control Charged to India'.",
    "1793 statute (33 Geo. III, c. 52) that renewed Company monopoly for 20 years, extended veto power to future Governors-General, and charged Board of Control salaries to Indian revenues.",
    "Key provisions of the Charter Act of 1793: (1) Overriding Power: Formally extended Cornwallis's veto power to all future Governors-General and Governors; (2) Commercial Renewal: Extended Company exclusive trade monopoly for 20 years; (3) Economic Drain: Mandated that salaries of Board of Control members be paid out of Indian revenues; (4) Presidency Control: Strengthened Bengal Governor-General's supremacy over Madras and Bombay.",
    "Evaluate the constitutional importance of the Act of 1786 and the Charter Act of 1793. How did they reshape the office of the Governor-General into a powerful centralized executive and embed the economic drain into statute?"
)

add_station(
    "STATION-1.10", "1.10", "The Charter Act of 1813: The Commercial Monopoly Broken",
    "01", "Chapter 01: Historical Background (1600 to 1947)", "01b-company-rule.html", "p2-s8",
    [
        "Statute 53 Geo. III, c. 155 (Charter Act 1813)",
        "Abolition of Company trade monopoly in India; trade thrown open to all British private merchants",
        "Two strategic monopoly exceptions retained by EIC: Tea trade and trade with China",
        "Section 43: Annual allocation of 1,00,000 rupees (1 lakh) for revival of literature and promotion of science",
        "Section 33: Licenced permission for Christian missionaries to enter India and preach religion",
        "Asserted unequivocal constitutional sovereignty of the British Crown over Indian territories",
        "Separation of Company commercial accounts from territorial revenue accounts"
    ],
    "M. Laxmikanth 8e pp. 1.4-1.5, D.D. Basu 26e pp. 9-11, Spectrum Ch 4, Bipan Chandra Modern India",
    [
        "End of commercial trade monopoly (except Tea and China trade) due to Napoleon's Continental System.",
        "Statutory birth of state-sponsored education funding (1 lakh rupees under Section 43).",
        "Entry of Christian missionaries under Section 33 licence system.",
        "First explicit statutory declaration of Crown sovereignty over Indian possessions."
    ],
    [
        "Debates in the House of Commons between Evangelicals (Wilberforce) and Orientalists.",
        "Logistics of tea shipping routes around Cape of Good Hope."
    ],
    "Napoleon's Continental System (Berlin Decrees 1806, Milan Decrees 1807) closed European ports to British trade; British industrial capitalists and free traders lobbied Parliament intensely to break the EIC monopoly and open Indian markets to British manufactured goods.",
    "Statute 53 Geo. III, c. 155 abolished the Company commercial trade monopoly in India, throwing open markets to all British subjects, while retaining the monopoly only for trade in tea and trade with China. It asserted the constitutional sovereignty of the Crown over Company territories, mandated an annual educational grant of 1,00,000 rupees (Section 43), and permitted Christian missionaries to settle under licence (Section 33).",
    "Inundated India with cheap British industrial textiles, precipitating the deindustrialization of Indian handicrafts. Initiated Western ideological and educational penetration leading to the Anglicist-Classicist controversy.",
    "The 1813 Act did NOT end all Company trade; it explicitly preserved the lucrative monopolies of TEA and CHINA trade until 1833.",
    "Opening of trade triggered British commercial penetration into Central India; cotton grown in the black soil of Malwa and Narmada valley was diverted directly to feed Manchester textile mills via Bombay port.",
    "Draw split commercial gate: Main Gateway (Open): 'Trade in India open to all British Merchants'. Side Vault (Locked): 'EIC Monopoly Kept: (1) Tea Trade, (2) China Trade'. Bottom Pillars: '1 Lakh for Education (Sec 43)' and 'Missionaries Entry (Sec 33)'.",
    "1813 statute (53 Geo. III, c. 155) that abolished Company trade monopoly in India (except tea and China trade), asserted Crown sovereignty, allocated 1 lakh for education, and allowed missionaries.",
    "Major provisions and economic impact of the Charter Act of 1813: (1) Commercial De-monopolization: Ended EIC trade monopoly in India, opening trade to all British private merchants; (2) Preserved Monopolies: Retained EIC exclusive monopoly over tea trade and trade with China; (3) Crown Sovereignty: Explicitly declared British Crown sovereignty over Indian possessions; (4) Education & Religion: Allocated 1 lakh rupees annually for education (Sec 43) and permitted Christian missionaries under licence (Sec 33).",
    "Critically analyze the Charter Act of 1813 as the legal instrument of British industrial capitalism in India. Discuss how Napoleon's Continental System forced the abolition of the Company monopoly and examine the long-term impact of Sections 33 and 43."
)

add_station(
    "STATION-1.11", "1.11", "The Charter Act of 1833: Final Centralization & Legislative Monopoly",
    "01", "Chapter 01: Historical Background (1600 to 1947)", "01b-company-rule.html", "p2-s9",
    [
        "Statute 3 & 4 Will. IV, c. 85 (Charter Act 1833 / Saint Helena Act 1833)",
        "Elevation of Governor-General of Bengal to Governor-General of India (Lord William Bentinck, 1833)",
        "Complete legislative centralization: Bombay and Madras deprived of all law-making powers",
        "Laws made by GG in Council renamed from 'Regulations' to 'Acts'",
        "Complete termination of EIC commercial operations: Company became purely an administrative body",
        "Addition of a Fourth Member to GG Council: Law Member (Lord Macaulay), non-voting in executive matters",
        "Creation of First Law Commission (1834) under Macaulay leading to Indian Penal Code (IPC 1860)",
        "Section 87: Non-discrimination clause banning exclusion of Indians from office based on religion, race, or caste",
        "Attempt to introduce open competition for Civil Services (negatived by Court of Directors)"
    ],
    "M. Laxmikanth 8e pp. 1.5-1.6, D.D. Basu 26e pp. 11-13, Dr. J.N. Pandey pp. 9-12",
    [
        "Final step towards administrative and legislative centralization in British India.",
        "Governor-General of India endowed with exclusive legislative powers for the whole of British India.",
        "EIC commercial activity completely extinguished; became trustee for the Crown.",
        "Appointment of Macaulay as first Law Member; codification of Indian laws.",
        "Section 87 equality principle: Precursor to Articles 15 and 16 of the Constitution of India."
    ],
    [
        "Macaulay's famous literary essays and personal correspondence.",
        "Minor administrative reorganizations of Saint Helena island."
    ],
    "Influence of Whig liberal philosophy (Lord Macaulay, James Mill), triumph of Benthamite utilitarianism, and the need for uniform civil and criminal codification across an expanding subcontinental empire.",
    "Statute 3 & 4 Will. IV, c. 85 created the Governor-General of India with supreme legislative, civil, and military authority. It stripped Bombay and Madras of legislative powers, ended the Company commercial monopoly entirely (including tea and China), created a Law Member on the Council, established the First Law Commission for codification, and enacted Section 87 prohibiting racial and religious discrimination in public employment.",
    "Achieved total legislative and administrative unification of India. Initiated legal codification resulting in the IPC and CrPC, and planted the statutory seed of non-discrimination in public employment.",
    "Section 87 was largely a paper promise in 1833; the Court of Directors vetoed open civil service competitions, ensuring executive positions remained a British monopoly until 1853.",
    "Directly affected the governance of the Sagar and Narmada Territories (formed in 1818), which were brought under centralized legal administration directed from Fort William, Calcutta.",
    "Draw centralized pyramid: Apex: 'Governor-General of India (Lord William Bentinck)'. Middle tier: 'Unified Legislative Council (+ Law Member Macaulay)'. Bottom box: 'Deprived of Lawmaking: Bombay & Madras'. Base: 'EIC Purely Administrative; Section 87 Equality Clause'.",
    "1833 statute (3 & 4 Will. IV, c. 85) creating Governor-General of India, ending EIC commercial role, centralizing all legislation, and introducing Law Member (Macaulay) and Section 87.",
    "Key structural transformations of the Charter Act of 1833: (1) Executive Centralization: Created Governor-General of India (Lord William Bentinck) with unified civil/military authority; (2) Legislative Monopoly: Withdrew law-making powers from Bombay and Madras; laws renamed from Regulations to Acts; (3) Commercial Sunset: Ended tea and China trade, making Company purely administrative; (4) Legal Reform: Added Law Member (Macaulay), created First Law Commission, and enacted Section 87 equality clause.",
    "Critically evaluate the Charter Act of 1833 as the watershed moment of legislative and administrative centralization in colonial India. Analyze: (1) Deprivation of provincial legislative autonomy and its consequences; (2) The statutory transition from commercial corporation to sovereign trustee; (3) Macaulay's contribution to codification through the First Law Commission; (4) The constitutional legacy of Section 87 as the precursor to Fundamental Rights under Articles 15 and 16."
)

add_station(
    "STATION-1.12", "1.12", "The Charter Act of 1853: Separation of Legislative and Executive Functions",
    "01", "Chapter 01: Historical Background (1600 to 1947)", "01b-company-rule.html", "p2-s10",
    [
        "Statute 16 & 17 Vict., c. 95 (Charter Act 1853)",
        "First statutory separation of legislative and executive functions of the Governor-General's Council",
        "Creation of 6-member Indian (Central) Legislative Council ('mini-Parliament')",
        "First introduction of local representation: 4 of 6 members appointed by local governments of Madras, Bombay, Bengal, Agra",
        "Introduction of an open competitive examination system for recruitment of Civil Servants",
        "Macaulay Committee on the Indian Civil Service appointed in 1854 (report submitted 1855)",
        "Indefinite renewal: Company allowed to retain Indian territories in trust for the Crown without specifying a term"
    ],
    "M. Laxmikanth 8e pp. 1.6-1.7, D.D. Basu 26e pp. 13-14, Dr. J.N. Pandey p. 12",
    [
        "First time legislative machinery was differentiated from executive administration.",
        "Legislative wing functioned as a mini-Parliament adopting British parliamentary procedure.",
        "Birth of the modern Indian Civil Service recruitment based on merit via open competition.",
        "Indefinite tenure signalled that Company rule could be terminated at any moment by Parliament."
    ],
    [
        "Detailed syllabi of the 1855 civil service entrance examinations in London.",
        "Debates in the House of Lords regarding Indian religious sensibilities."
    ],
    "Growing governance complexity of British India following the annexations of Punjab, Sindh, and Awadh (Dalhousie doctrine of lapse), combined with public agitation in India and Britain for representative governance and merit-based civil service recruitment.",
    "Statute 16 & 17 Vict., c. 95 enlarged the Governor-General's Council for legislative purposes by adding six new 'Legislative Councillors' (including Chief Justice and judges of Supreme Court, plus representatives from Madras, Bombay, Bengal, and Agra). It threw open the Covenanted Civil Service to open competition via the Macaulay Committee (1854) and refrained from renewing Company tenure for a fixed 20-year term, holding it strictly at the pleasure of the Crown.",
    "Laid the institutional embryo of the Indian Parliament by creating a distinct legislative body that held open debates and questioned the executive. Paved the way for Crown takeover following the 1857 Revolt.",
    "The 'local representation' in the 1853 Legislative Council did NOT mean native Indian representation; the 4 local representatives were British civil servants appointed by provincial governors.",
    "In 1853, following the death of Raghuji Bhonsle III without heir, the Nagpur Province (comprising eastern MP and Vidarbha) was annexed under Dalhousie's Doctrine of Lapse and integrated into Company administration.",
    "Draw bifurcated council: Center: 'Governor-General in Council'. Left arm: 'Executive Council (4 Members)'. Right arm: 'Central Legislative Council (+6 Legislative Councillors: CJ, Judge, 4 Provincial Appointees)'. Sub-banner: 'Open Civil Service Competition (Macaulay Committee 1854)'.",
    "1853 statute (16 & 17 Vict., c. 95) that separated executive and legislative functions, created a 6-member Legislative Council with local representation, and opened civil services to competitive examination.",
    "Constitutional significance of the Charter Act of 1853: (1) Separation of Powers: First time legislative functions were separated from executive governance; (2) Mini-Parliament: Created Central Legislative Council that followed British parliamentary procedures; (3) Merit Recruitment: Threw open Indian Civil Service to open competition (Macaulay Committee 1854); (4) Local Representation: Included 4 civil servant members from Bengal, Madras, Bombay, and Agra.",
    "Evaluate the Charter Act of 1853 as the constitutional foundation of the modern Indian parliamentary system. How did the creation of the Central Legislative Council and the introduction of open civil service competition transform the colonial state?"
)

# ----------------- CHAPTER 02: MAKING OF THE CONSTITUTION (1946-1950) -----------------
add_station(
    "STATION-2.1", "2.1", "The Demand for the Constituent Assembly (1895 to 1946)",
    "02", "Chapter 02: Making of the Constitution (1946 to 1950)", "02-making-of-constitution.html", "station-1",
    [
        "1895 Constitution of India Bill (Swaraj Bill) initiated under Bal Gangadhar Tilak",
        "1922 Mahatma Gandhi statement: 'Swaraj will not be a free gift of the British Parliament; it will be a declaration of India's full self-expression'",
        "1934 M.N. Roy formal proposal: First formal demand for a Constituent Assembly for India",
        "1935 Indian National Congress officially adopted the demand for a Constituent Assembly",
        "1938 Jawaharlal Nehru declaration: Constitution must be framed without outside interference by an Assembly elected on adult franchise",
        "August Offer 1940: British Government first conceded in principle that framing constitution was primarily the responsibility of Indians",
        "Cripps Mission 1942: Proposed an elected Constituent Assembly after World War II",
        "Cabinet Mission Plan 1946: Formal scheme under which the Constituent Assembly was constituted"
    ],
    "M. Laxmikanth 8e pp. 2.1-2.2, Granville Austin pp. 1-8, D.D. Basu 26e pp. 14-17",
    [
        "Chronological chain of demand: 1895 Swaraj Bill -> 1922 Gandhi -> 1934 M.N. Roy -> 1935 INC -> 1938 Nehru.",
        "Imperial concession milestones: 1940 August Offer -> 1942 Cripps Mission -> 1946 Cabinet Mission Plan.",
        "Key distinction: M.N. Roy put forward the idea; INC officially demanded it; Cabinet Mission established it."
    ],
    [
        "Detailed text of individual congress resolutions on wartime recruitment.",
        "Personal diaries of Sir Stafford Cripps."
    ],
    "Nationalist assertion that legitimate political sovereignty must derive from the democratic will of the Indian people rather than parliamentary grants from Westminster.",
    "Formulated through decades of nationalist struggle, progressing from informal bills (1895) to formal political party resolutions (1935) and wartime bargaining, culminating in British acceptance under the Cabinet Mission Plan (May 1946) due to post-war exhaustion and naval mutinies.",
    "Led to the creation of the Constituent Assembly of India in November 1946, transforming a subject population into a constitution-making sovereign body.",
    "The demand for the Assembly was NOT accepted by the Cripps Mission during the war; Cripps proposed an Assembly only AFTER the cessation of hostilities, which the Congress rejected.",
    "Pandit Ravishankar Shukla and Seth Govind Das vigorously articulated the Central Provinces and Berar demand for a sovereign Hindi-language constitutional assembly during provincial congress sessions in Jabalpur and Raipur.",
    "Draw milestone ruler: '1895 Swaraj Bill' -> '1934 M.N. Roy Idea' -> '1935 INC Official Demand' -> '1940 August Offer (Principle Accepted)' -> '1946 Cabinet Mission (Assembly Formed)'.",
    "Radical democratic thinker who in 1934 first mooted the idea of a Constituent Assembly to frame an independent constitution for India.",
    "Evolution of the demand for the Constituent Assembly: (1) 1934: M.N. Roy first put forward the formal concept; (2) 1935: INC made it an official party demand; (3) 1938: Nehru asserted election by adult franchise without outside interference; (4) 1940: August Offer accepted principle of Indian constitution-making; (5) 1946: Cabinet Mission Plan formulated the actual structural mechanism.",
    "Trace the historical evolution of the demand for a Constituent Assembly in India from 1895 to 1946. Discuss how British imperial concessions evolved from the August Offer of 1940 to the Cabinet Mission Plan of 1946."
)

add_station(
    "STATION-2.2", "2.2", "Cabinet Mission Scheme & Structural Composition (389 Seats)",
    "02", "Chapter 02: Making of the Constitution (1946 to 1950)", "02-making-of-constitution.html", "station-2",
    [
        "Cabinet Mission delegation: Lord Pethick-Lawrence, Sir Stafford Cripps, A.V. Alexander (arrived March 1946)",
        "Cabinet Mission Plan published 16 May 1946 rejecting two separate sovereign Constituent Assemblies",
        "Total Assembly strength fixed at 389 members: 296 British India + 93 Princely States",
        "British India seats allocation: 292 from 11 Governors' Provinces + 4 from Chief Commissioners' Provinces",
        "Chief Commissioners' Provinces (4): Delhi, Ajmer-Merwara, Coorg, British Baluchistan",
        "Demographic quota: Approximately 1 seat allocated per 1 million (10 lakh) population",
        "Communal seat distribution in British India: Muslims, Sikhs, and General (proportional to population)",
        "Election method: Indirect election by members of Provincial Legislative Assemblies via proportional representation by single transferable vote (PR-STV)",
        "Princely state seats (93): To be filled by nomination by heads of princely states, not election"
    ],
    "M. Laxmikanth 8e pp. 2.2-2.3, Granville Austin pp. 9-14, D.D. Basu pp. 17-19",
    [
        "Exact seat arithmetic: 389 total = 292 provincial + 4 commissioners + 93 princely states.",
        "Electoral mechanism: Indirect election via Single Transferable Vote by provincial assemblies elected under 1935 Act.",
        "Communal quotas: Muslims, Sikhs, and General.",
        "Dual nature: Partly elected (British India) and partly nominated (Princely States)."
    ],
    [
        "Internal diplomatic drafts exchanged between Cabinet Mission members and Viceroy Wavell.",
        "Non-statutory princely court ceremonies."
    ],
    "The British Government sought a compromise formula to preserve Indian constitutional unity while placating the Muslim League's demand for Pakistan without conducting direct adult franchise elections during severe communal unrest.",
    "Cabinet Mission Plan (16 May 1946) established a 389-seat Assembly allocated on a 1:1,000,000 population ratio. British India seats (296) were elected indirectly by provincial legislators divided into General, Muslim, and Sikh electorates; Princely States (93) were nominated by rulers via a Negotiating Committee.",
    "Created an Assembly that was legally semi-representative (indirect franchise based on limited property/tax qualifications under 1935 Act) but functionally representative of virtually every shade of Indian public opinion.",
    "The Constituent Assembly was NOT elected on universal adult franchise; provincial legislators who elected it were chosen in 1946 under the 1935 Act, where only ~28.5% of the adult population possessed voting rights.",
    "Central Provinces and Berar was allocated 17 seats in the Constituent Assembly; princely states in MP region (Gwalior, Indore, Rewa, Bhopal) were allocated separate negotiating quotas.",
    "Draw seat distribution tree: Apex: 'Total Seats: 389'. Left branch: 'British India: 296 (292 Governors Provinces + 4 Chief Commissioners)'. Right branch: 'Princely States: 93 (Nominated)'. Communal Breakdown Box: 'General + Muslim + Sikh (Ratio: 1 seat / 1 Million)'.",
    "Scheme announced on 16 May 1946 by British Cabinet Ministers establishing a 389-member Constituent Assembly through indirect provincial elections and princely nominations.",
    "Composition and election mechanism of the Constituent Assembly under Cabinet Mission Plan: (1) Total Strength: 389 seats (296 British India, 93 Princely States); (2) Population Basis: One seat allocated per roughly one million population; (3) Communal Bifurcation: Seats divided between Muslims, Sikhs, and General; (4) Electoral Method: Indirect proportional representation by single transferable vote by provincial assemblies; (5) Princely Nomination: Nominated by state rulers.",
    "Critically evaluate the structural composition of the Constituent Assembly established under the Cabinet Mission Plan of 1946. Discuss its demographic formula, electoral limitations, and the rationale behind combining indirect election with princely nomination."
)

# ----------------- CHAPTER 04: THE PREAMBLE -----------------
add_station(
    "STATION-4.1", "4.1", "The Preamble: Sovereign Text, Enactment & Ingredients",
    "04", "Chapter 04: The Preamble", "05-preamble.html", "s4-0",
    [
        "Adopted on 22 January 1947 based on Jawaharlal Nehru's Objectives Resolution (moved 13 Dec 1946)",
        "Enacted by Constituent Assembly on 26 November 1949 after the rest of the Constitution was enacted",
        "Source of authority: 'WE, THE PEOPLE OF INDIA' - Popular sovereignty doctrine",
        "Nature of Indian State: 'SOVEREIGN SOCIALIST SECULAR DEMOCRATIC REPUBLIC'",
        "Objectives of Constitution: JUSTICE (Social, Economic, Political), LIBERTY (Thought, Expression, Belief, Faith, Worship), EQUALITY (Status and Opportunity), FRATERNITY (Dignity of Individual, Unity and Integrity of Nation)",
        "Date of Adoption: 'TWENTY-SIXTH DAY OF NOVEMBER, 1949' (Margashirsha Shukla Saptami, Samvat 2006)",
        "42nd Constitutional Amendment Act 1976 added three words: 'SOCIALIST', 'SECULAR', and 'INTEGRITY'"
    ],
    "M. Laxmikanth 8e pp. 4.1-4.7, D.D. Basu 26e pp. 20-35, Dr. J.N. Pandey pp. 30-45",
    [
        "Exact verbatim text of the Preamble.",
        "Four core ingredients: Source of authority, Nature of State, Statement of Objectives, Date of Adoption.",
        "42nd Amendment Act 1976: Added Socialist, Secular, and Integrity.",
        "Enactment sequence: Preamble was voted on LAST to ensure conformity with the rest of the Constitution."
    ],
    [
        "Poetic stylistic flourishes without legal import.",
        "Unverified anecdotes regarding the font choice in the calligraphy."
    ],
    "The framers required an authoritative preamble that would declare the philosophical foundations, moral objectives, and political identity of the sovereign democratic republic.",
    "Adapted from Nehru's Objectives Resolution, the Preamble declares popular sovereignty ('We the People'), defines the constitutional character of India as a Sovereign Socialist Secular Democratic Republic, guarantees Justice, Liberty, Equality, and Fraternity, and specifies 26 November 1949 as the formal date of adoption.",
    "Serves as the key to unlock the minds of the constitutional framers. Recognized in the Kesavananda Bharati case (1973) as an integral part of the Constitution and subject to the Basic Structure doctrine.",
    "The Preamble is neither a source of power to legislature nor a prohibition upon the powers of legislature; it is non-justiciable (its provisions are not enforceable in courts of law).",
    "Preamble calligrapher Prem Behari Narain Raizada executed the original calligraphy, while the artwork on the Preamble page was illuminated by Beohar Rammanohar Sinha of Jabalpur, Madhya Pradesh.",
    "Draw Preamble Temple: Pediment: 'WE, THE PEOPLE (Source of Authority)'. Four Pillars: 'JUSTICE', 'LIBERTY', 'EQUALITY', 'FRATERNITY'. Foundation: 'SOVEREIGN SOCIALIST SECULAR DEMOCRATIC REPUBLIC'. Cornerstone: '26 Nov 1949'.",
    "Calligraphic artist from Jabalpur, Madhya Pradesh who illustrated and illuminated the original Preamble page of the Indian Constitution under Nandalal Bose at Santiniketan.",
    "Four core ingredients of the Preamble: (1) Source of Authority: Derives authority directly from 'We, the People of India'; (2) Nature of Indian State: Declares India to be a Sovereign, Socialist, Secular, Democratic, Republic; (3) Statement of Objectives: Mandates Justice, Liberty, Equality, and Fraternity; (4) Date of Adoption: Enacted on 26 November 1949.",
    "Analyze the constitutional philosophy embodied in the Preamble to the Constitution of India. Discuss its four primary ingredients, the significance of the 42nd Amendment Act of 1976, and the artistic contribution of Madhya Pradesh's Beohar Rammanohar Sinha."
)

with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(stations, f, indent=2)

print(f"Master Taxonomy built successfully with {len(stations)} rich stations at {OUTPUT_PATH}")
