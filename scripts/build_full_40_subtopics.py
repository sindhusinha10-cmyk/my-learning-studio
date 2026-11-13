"""
Consolidates all 40 Subtopics for Chapter 1: The Pre-1857 Era (1400 to 1857).
Strict Zero-Dash rule enforced (no em-dashes or en-dashes).
Calm matte colors for all visual representations.
"""

import json
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUTPUT_JSON = os.path.join(BASE_DIR, 'subjects', 'polity', '01-blueprints', 'part-01', 'ch-01-full-taxonomy.json')

SUBTOPICS = {}

# TOPIC 1 (1.1 - 1.5)
SUBTOPICS["SUB-1.1"] = {
  "topic": "Topic 1: Mughal Administrative Backdrop (1400 to 1600)",
  "topicId": "TOPIC-1",
  "title": "1.1: Mansabdari System (Rank, Salary & Zabt Land Revenue)",
  "facts": ["F-01-001 (Akbar Mansab Reform 1571)", "F-01-002 (Zat vs Sawar Rank)", "F-01-003 (Zabt Measurement System)", "F-01-004 (Todar Mal Dahsala 1580)"],
  "why": "Mughal imperial expansion required a centralized military and administrative elite directly dependent on the Emperor rather than hereditary regional fiefdoms.",
  "how": "Officers held dual ranks: Zat (personal status and cash salary grade) and Sawar (number of cavalry troops to maintain). Remuneration was paid either in cash (Naqdi) or through temporary land revenue assignments (Jagirs). Under Raja Todar Mal Dahsala system (1580), revenue was fixed based on a 10-year average of crop yields and prices.",
  "outcome": "Created a mobile imperial civil service. When imperial control waned after 1707, jagirdars transformed temporary revenue assignments into autonomous hereditary principalities.",
  "trap": "Mansabdari was not a feudal hereditary landholding system; mansabdars held revenue collection rights (Jagir), not proprietary ownership of land.",
  "mp_link": "Mughal mansabdars garrisoned the strategic frontier fort of Gwalior and controlled the Deccan transit highway through Burhanpur.",
  "textTwin": "Akbar formalized the Mansabdari system to centralize imperial governance. Officials held Zat (personal rank and salary) and Sawar (cavalry obligation). Land revenue was systematically assessed under Todar Mal Dahsala framework. Officials did not own land; they received temporary Jagirs for revenue collection. This bureaucratic centralization distinguished Mughal administration from European feudalism, establishing the fiscal baseline that the East India Company later inherited and commercialized.",
  "sketch": "Draw apex circle 'Mughal Emperor'. Branch to 'Zat (Personal Rank/Salary)' and 'Sawar (Cavalry Obligation)'. Draw bottom box 'Jagir (Revenue Assignment, NOT Land Ownership)'.",
  "models": {
    "m3": "Akbar bureaucratic administrative system where officials held numeric ranks (Zat and Sawar) receiving salary in cash or revenue assignments.",
    "m5": "Features of the Mansabdari System: Bifurcated rank structure into Zat (personal status) and Sawar (military quota); non-hereditary imperial appointments; revenue assessment under Dahsala formula; prevented creation of permanent landed aristocracy until 18th-century imperial decay.",
    "m11": "Critically evaluate the Mughal Mansabdari system as an administrative and fiscal instrument, and analyze how its decline enabled British territorial penetration."
  }
}

SUBTOPICS["SUB-1.2"] = {
  "topic": "Topic 1: Mughal Administrative Backdrop (1400 to 1600)",
  "topicId": "TOPIC-1",
  "title": "1.2: Zamindari vs Ryotwari Revenue Systems",
  "facts": ["F-01-005 (Hereditary Zamindars)", "F-01-006 (Northern Intermediary Model)", "F-01-007 (Western/Deccan Peasant Settlement)"],
  "why": "Geographic and agricultural diversity produced two distinct revenue structures across the Indian subcontinent prior to colonial intervention.",
  "how": "In Northern India (Bengal, Bihar, Awadh), the Mughal state collected revenue through hereditary intermediary Zamindars who retained a share (Nankar) for collecting peasant taxes. In Western and Southern India, revenue was assessed directly upon individual peasant cultivators (Ryots).",
  "outcome": "The East India Company inherited both systems: converting Northern zamindars into absolute proprietary landlords under the Permanent Settlement (1793), and institutionalizing direct peasant taxation under the Ryotwari system in Madras and Bombay.",
  "trap": "Mughal zamindars were hereditary tax-collecting agents and magistrates, not exclusive private owners of the soil with eviction powers; the Company created absolute private ownership in 1793.",
  "mp_link": "Madhya Pradesh experienced both systems: Bundelkhand followed the intermediary Zamindari/Malguzari model, whereas Western Malwa bordered the direct peasant assessment system.",
  "textTwin": "Pre-colonial India featured two primary agrarian models. The Zamindari system utilized hereditary intermediaries who collected land revenue for the state while retaining customary perquisites. The Ryotwari model assessed individual peasant cultivators directly. Under Mughal law, neither zamindars nor the state held absolute private ownership; peasants enjoyed hereditary occupancy rights provided revenue was paid. The British transformed these fiscal traditions into rigid colonial property laws.",
  "sketch": "Draw two columns: Left 'Zamindari (State -> Intermediary Zamindar -> Cultivator)', Right 'Ryotwari (State -> Direct Peasant Cultivator)'. Label center arrow 'Inherited & Codified by EIC'.",
  "models": {
    "m3": "Mughal revenue dualism: Zamindari utilized hereditary revenue collectors in the north; Ryotwari collected revenue directly from individual cultivators in the south and west.",
    "m5": "Distinction between Zamindari and Ryotwari systems: Zamindari placed fiscal responsibility on intermediary landlords who extracted rent from tenants; Ryotwari settled revenue directly with individual peasant landholders. The former created absentee landlords in Bengal; the latter created direct state landlordism in Madras.",
    "m11": "Compare the socio-economic and institutional consequences of the Zamindari and Ryotwari systems, tracing their pre-colonial origins and colonial codification."
  }
}

SUBTOPICS["SUB-1.3"] = {
  "topic": "Topic 1: Mughal Administrative Backdrop (1400 to 1600)",
  "topicId": "TOPIC-1",
  "title": "1.3: Diwani vs Nizamat: The Bifurcated Sovereign Power",
  "facts": ["F-01-008 (Subahdar / Nazim)", "F-01-009 (Diwan-i-Subah)", "F-01-010 (Mutual Institutional Check)"],
  "why": "To prevent provincial governors from rebelling, the Mughal administrative constitution deliberately separated military authority from treasury control.",
  "how": "Each province (Subah) had two co-equal heads reporting directly to Delhi: the Nazim (or Subahdar) who held Nizamat powers (military command, policing, criminal justice, and public safety), and the Diwan who held Diwani powers (revenue assessment, fiscal collection, civil courts, and treasury disbursements). Neither could override the other.",
  "outcome": "This institutional bifurcation was the exact mechanism Robert Clive exploited in 1765: obtaining the Diwani for the Company while leaving the impoverished Nizamat with the puppet Nawab.",
  "trap": "Diwani did not include criminal justice (Faujdari); it was restricted to revenue collection and civil disputes (Diwani Adalat).",
  "mp_link": "Gwalior under Scindia administration maintained a similar split between the civil Kamavisdar and military Subahdar commanders.",
  "textTwin": "Mughal provincial governance rested on a deliberate separation of powers. The Nazim commanded military forces and maintained criminal justice (Nizamat). The Diwan controlled treasury receipts, land revenue assessment, and civil litigation (Diwani). This constitutional check prevented provincial autonomy. In 1765, the East India Company acquired only the Diwani from Shah Alam II, deliberately leaving criminal administration and public protection with the disarmed Nawab of Bengal.",
  "sketch": "Draw apex box 'Mughal Emperor (Delhi)'. Draw two arrows down to 'Nazim (Nizamat: Military & Criminal Justice)' and 'Diwan (Diwani: Revenue & Civil Courts)'. Draw dashed arrow 'Mutual Check'.",
  "models": {
    "m3": "Classical Mughal separation of provincial power: Diwani controlled revenue and civil justice; Nizamat controlled military defense and criminal law.",
    "m5": "Constitutional significance of Diwani vs Nizamat: Designed by Akbar to prevent provincial secession through institutional checks; Diwan held fiscal purse strings while Nazim held sword. Clive exploited this in 1765 by seizing Diwani revenues while abandoning administrative responsibility.",
    "m11": "Explain the institutional architecture of Diwani and Nizamat in Mughal India, and evaluate how the East India Company manipulated this duality to conquer Bengal."
  }
}

SUBTOPICS["SUB-1.4"] = {
  "topic": "Topic 1: Mughal Administrative Backdrop (1400 to 1600)",
  "topicId": "TOPIC-1",
  "title": "1.4: The Imperial Farman Framework & European Enclaves",
  "facts": ["F-01-011 (Farman Legal Status)", "F-01-012 (Jahangir 1612 Farman)", "F-01-013 (Extraterritorial Commercial Enclaves)"],
  "why": "European trading companies could not establish armed territorial sovereignty in India so long as the Mughal imperial center exercised authority.",
  "how": "All European commercial privileges (factory construction, customs duties, internal transit) derived from unilateral Imperial Farmans (sovereign decrees). Foreign merchants held status merely as privileged commercial tenants subject to the Mughal Emperor overarching sovereign jurisdiction.",
  "outcome": "When provincial governors weakened, European trading companies transformed commercial factory enclaves into fortified territorial garrisons.",
  "trap": "An Imperial Farman was not an international bilateral treaty between sovereign nations; it was a unilateral imperial grant of commercial privileges revocable at imperial will.",
  "mp_link": "Sir Thomas Roe 1615 embassy journeyed through Burhanpur (M.P.) to meet Prince Parvez before reaching Jahangir court at Ajmer to secure commercial Farmans.",
  "textTwin": "European merchant corporations entered India not as sovereign conquerors, but as commercial petitioners. Their operations were strictly governed by Imperial Farmans issued by Mughal rulers. Factories at Surat, Madras, and Calcutta were extraterritorial commercial warehouses authorized by imperial grace. The Company paid annual fees (Peshkash) in exchange for transit duty exemptions. Only when imperial central authority collapsed after 1707 were these trading enclaves converted into military springboards.",
  "sketch": "Draw scroll 'Imperial Farman (Mughal Emperor)'. Arrow pointing down to 'European Factory Enclave (Surat, Ft William)'. Label 'Commercial Tenant, Zero Sovereign Title'.",
  "models": {
    "m3": "Royal sovereign edict issued by the Mughal Emperor conferring commercial privileges, factory rights, and customs duty exemptions on foreign merchants.",
    "m5": "Nature of Imperial Farmans in Company legal history: Constituted the primary constitutional basis of early Company presence in India; granted commercial privileges in exchange for annual tribute; did not confer territorial sovereignty or legislative independence.",
    "m11": "Trace the evolution of Company authority from commercial petitioners under Imperial Farmans to territorial sovereigns between 1608 and 1765."
  }
}

SUBTOPICS["SUB-1.5"] = {
  "topic": "Topic 1: Mughal Administrative Backdrop (1400 to 1600)",
  "topicId": "TOPIC-1",
  "title": "1.5: Fragmentation of the Mughal Centre & Rise of Regional States",
  "facts": ["F-01-014 (Aurangzeb Death 1707)", "F-01-015 (Murshid Quli Khan Bengal 1717)", "F-01-016 (Nadir Shah Sack 1739)", "F-01-017 (Maratha Expansion)"],
  "why": "The death of Aurangzeb in 1707 triggered structural succession wars, agrarian revolts, and financial insolvency, shattering central Mughal authority.",
  "how": "Provincial viceroys established de facto hereditary dynasties while maintaining nominal allegiance to the Mughal throne: Murshid Quli Khan in Bengal (1717), Nizam-ul-Mulk in Hyderabad (1724), and Saadat Khan in Awadh (1722). Concurrently, the Maratha Confederacy expanded across Central India, extracting Chauth and Sardeshmukhi.",
  "outcome": "Created a fragmented multi-state system without a unified defense, allowing the East India Company to play regional rulers against each other through subsidiary alliances and military diplomacy.",
  "trap": "Regional successor states (Bengal, Awadh, Hyderabad) did not formally declare independence; they continued to issue coins and read the Khutba in the Mughal Emperor name while functioning autonomously.",
  "mp_link": "Malwa and Bundelkhand became epicenters of Maratha expansion under Peshwa Baji Rao I, establishing Scindia rule at Gwalior and Holkar rule at Indore.",
  "textTwin": "Following Aurangzeb death in 1707, the Mughal Empire dissolved into autonomous successor states. Provincial governors in Bengal, Awadh, and Hyderabad established hereditary dynasties while preserving nominal imperial suzerainty. The devastating sack of Delhi by Nadir Shah in 1739 crippled central finances. The Marathas emerged as the dominant military power in Central India. This political fragmentation left the wealthy province of Bengal exposed to British commercial manipulation and conquest.",
  "sketch": "Draw center shattered box 'Mughal Delhi (Nominal)'. Radiating arrows to 'Bengal (Nawab)', 'Awadh (Nawab)', 'Hyderabad (Nizam)', 'Marathas (Peshwa)'. Label 'Power Vacuum'.",
  "models": {
    "m3": "The political dissolution of central Mughal imperial control after 1707 resulting in autonomous regional dynasties in Bengal, Awadh, and Hyderabad.",
    "m5": "Impact of 18th-century imperial fragmentation on Company rise: Eliminated unified all-India political resistance; enabled Company to exploit dynastic succession disputes; allowed private corporate military forces to defeat isolated provincial nawabs at Plassey and Buxar.",
    "m11": "Analyze the decline of the Mughal Empire in the 18th century, and evaluate whether British conquest was a deliberate design or the exploitation of a regional power vacuum."
  }
}

# TOPIC 2 (2.1 - 2.5)
SUBTOPICS["SUB-2.1"] = {
  "topic": "Topic 2: Advent of Europeans & Commercial Charters (1600 to 1764)",
  "topicId": "TOPIC-2",
  "title": "2.1: The 1600 Royal Charter of Queen Elizabeth I (15-Year Monopoly)",
  "facts": ["F-01-018 (Charter 31 Dec 1600)", "F-01-019 (217 London Merchants)", "F-01-020 (Starting Capital 30,133 Pounds)", "F-01-021 (15-Year Exclusive Trade Monopoly)"],
  "why": "English merchants sought direct maritime access to the lucrative East Indies spice and textile trade to bypass Dutch and Venetian commercial dominance.",
  "how": "Queen Elizabeth I granted a royal charter incorporating 'The Governor and Company of Merchants of London Trading into the East-Indies'. Governance was vested in a Governor and 24 Court of Committees. The charter granted a 15-year exclusive trade monopoly east of the Cape of Good Hope, with power to make reasonable laws and ordinances for corporate discipline.",
  "outcome": "Conferred legal corporate status and a domestic trade monopoly, but granted zero territorial sovereignty or jurisdiction over Indian natives.",
  "trap": "The 1600 Charter was a domestic commercial grant by the English Crown; it conferred no legal rights on Indian soil without Mughal imperial permission.",
  "mp_link": "Burhanpur in Khandesh served as a vital cotton textile procurement and transit center for early East India Company trade missions.",
  "textTwin": "On 31 December 1600, Queen Elizabeth I granted a Royal Charter incorporating the East India Company for an initial period of 15 years. Comprising 217 London merchants with a modest capital of 30,133 Pounds, the Company was governed by a Governor and 24 Committees. While granting a commercial monopoly east of the Cape of Good Hope, the charter conferred only internal disciplinary powers over its servants, with no territorial or judicial authority over Indian territories.",
  "sketch": "Draw crown 'Queen Elizabeth I (1600 Charter)'. Arrow to 'Governor + 24 Committees'. Branch to '15-Year Trade Monopoly' and 'Zero Territorial Sovereignty in India'.",
  "models": {
    "m3": "Royal Charter issued on 31 December 1600 granting 15-year exclusive commercial trade monopoly in East Indies to 217 London merchants.",
    "m5": "Constitutional character of the 1600 Charter: Formed a private joint-stock commercial monopoly governed by 24 Committees; possessed legislative power limited to internal company bylaws; established corporate framework that eventually ruled India.",
    "m11": "Trace the legal and commercial origins of the East India Company under the Royal Charter of 1600, evaluating how a private mercantile entity acquired sovereign ambitions."
  }
}

SUBTOPICS["SUB-2.2"] = {
  "topic": "Topic 2: Advent of Europeans & Commercial Charters (1600 to 1764)",
  "topicId": "TOPIC-2",
  "title": "2.2: Expansion of English Settlements & Early Factories (Surat to Calcutta)",
  "facts": ["F-01-022 (Surat Factory 1612)", "F-01-023 (Fort St George Madras 1639)", "F-01-024 (Bombay Dowry 1668)", "F-01-025 (Fort William Calcutta 1696)"],
  "why": "Securing maritime trade required fortified coastal footholds with deep harbors, defensible ramparts, and reliable warehousing.",
  "how": "Captain Best defeated the Portuguese at Swally Hole (1612), securing Jahangir Farman for Surat factory. Francis Day acquired Madraspatnam (1639) constructing Fort St. George. King Charles II leased Bombay to the Company in 1668 for 10 Pounds annual rent. Job Charnock consolidated Sutanuti, Govindpur, and Kalikata into Fort William (1696).",
  "outcome": "Established the three autonomous administrative Presidencies (Bengal, Madras, Bombay), each headed by an independent Governor and Council reporting solely to London Directors.",
  "trap": "Presidency Governors before 1773 were completely independent and co-equal; Bengal held no seniority or supervisory authority over Madras or Bombay.",
  "mp_link": "Sir Thomas Roe negotiated transit and trade concessions through Malwa directly with Prince Khurram (Shah Jahan) at Mandu in 1617.",
  "textTwin": "During the 17th century, the East India Company established fortified coastal settlements across India. Beginning with the Surat factory under Jahangir Farman in 1612, the Company founded Fort St. George at Madras in 1639, acquired Bombay from King Charles II in 1668, and established Fort William at Calcutta in 1696. Each Presidency operated as an autonomous administrative and mercantile enclave under an independent Governor and Council.",
  "sketch": "Draw 3 coastal nodes: 'Madras (Fort St George 1639)', 'Bombay (1668 Dowry)', 'Calcutta (Fort William 1696)'. Label: 'Autonomous Presidencies, Zero Centralization'.",
  "models": {
    "m3": "The three independent colonial administrative and commercial headquarters established by the East India Company in Bengal, Madras, and Bombay.",
    "m5": "Administrative features of early Company Presidencies: Each headed by an independent President and Council deciding by majority; subordinate only to London Directors; maintained separate mercantile records, military garrisons, and factory jurisdictions.",
    "m11": "Analyze the geographical and administrative evolution of the three Company Presidencies, explaining why their decentralized autonomy necessitated parliamentary centralization in 1773."
  }
}

SUBTOPICS["SUB-2.3"] = {
  "topic": "Topic 2: Advent of Europeans & Commercial Charters (1600 to 1764)",
  "topicId": "TOPIC-2",
  "title": "2.3: Charter of 1726 & Mayor Courts (First Crown Judicial Courts)",
  "facts": ["F-01-026 (Charter 1726 King George I)", "F-01-027 (Mayor Courts Calcutta/Madras/Bombay)", "F-01-028 (Introduction of English Common Law)", "F-01-029 (Courts of Record)"],
  "why": "Growing European populations and commercial disputes in the Presidency towns necessitated formal, uniform judicial institutions deriving authority from the Crown rather than Company directors.",
  "how": "King George I issued letters patent creating Mayor Courts in Calcutta, Madras, and Bombay. Each court comprised a Mayor and 9 Aldermen functioning as a Court of Record. Appeals lay to the Governor in Council, and for disputes exceeding 1,000 Pagodas, to the King in Council (Privy Council) in London.",
  "outcome": "Formally introduced English common law and statute law into Presidency settlements, marking the Crown first direct judicial intervention in Indian governance.",
  "trap": "Mayor Courts held civil jurisdiction primarily over European British subjects and their voluntary commercial associates, not general territorial jurisdiction over native Indians in the hinterland.",
  "mp_link": "English common law doctrines introduced in 1726 became the bedrock of British Indian commercial jurisprudence later applied in the Central Provinces.",
  "textTwin": "The Charter of 1726 issued by King George I was a major judicial milestone. It established Mayor Courts in Calcutta, Madras, and Bombay, constituting them as royal Courts of Record. Comprising a Mayor and nine Aldermen, they administered English common law and statute law. Appeals lay to the Governor in Council and ultimately to the Privy Council in London, introducing Crown judicial authority into Company settlements.",
  "sketch": "Draw top box 'King George I (Charter 1726)'. Branch to 'Mayor Courts (Calcutta, Madras, Bombay)'. Arrow up to 'Governor in Council -> London Privy Council (Appeals > 1000 Pagodas)'.",
  "models": {
    "m3": "Royal courts established by the Charter of 1726 in Calcutta, Madras, and Bombay introducing English common law into India.",
    "m5": "Constitutional significance of Mayor Courts 1726: Derived judicial authority from the British Crown rather than Company; established Courts of Record; created appeal route to the Privy Council in London; introduced English statutory jurisprudence.",
    "m11": "Examine the Charter of 1726 as the formal genesis of the Anglo-Indian judicial system, evaluating its institutional structure and limitations."
  }
}

SUBTOPICS["SUB-2.4"] = {
  "topic": "Topic 2: Advent of Europeans & Commercial Charters (1600 to 1764)",
  "topicId": "TOPIC-2",
  "title": "2.4: Battle of Plassey (1757) & The 24 Parganas Grant",
  "facts": ["F-01-030 (Battle of Plassey 23 June 1757)", "F-01-031 (Mir Jafar Betrayal)", "F-01-032 (24 Parganas Zamindari Grant)", "F-01-033 (Clive Personal Jagir)"],
  "why": "Siraj-ud-Daulah resisted Company fortification of Calcutta and abuse of Dastak transit passes; Robert Clive conspired with court factions to install a compliant puppet ruler.",
  "how": "On 23 June 1757, Clive defeated Siraj-ud-Daulah through the pre-arranged defection of commander-in-chief Mir Jafar, financier Jagat Seth, and Rai Durlabh. The victorious Company extracted 2.2 Crore rupees in war compensation and secured the proprietary Zamindari of the 24 Parganas.",
  "outcome": "Transformed the Company from commercial merchants into political kingmakers and landed proprietors in Bengal, opening the door to systematic territorial plunder.",
  "trap": "Plassey was not a conclusive military conquest of India; it was a successful palace conspiracy and skirmish that established Company influence over the Nawab of Bengal.",
  "mp_link": "Repercussions of Plassey alerted the Maratha Confederacy at Gwalior and Indore to the rising threat of European corporate armies.",
  "textTwin": "On 23 June 1757, Robert Clive defeated Nawab Siraj-ud-Daulah at the Battle of Plassey through secret intrigue with Mir Jafar and Jagat Seth. In return for the puppet throne, Mir Jafar ceded the Zamindari of the 24 Parganas to the Company and paid massive cash indemnities. Plassey transformed the East India Company from commercial tenants into territorial lords, laying the fiscal foundation for British dominion in India.",
  "sketch": "Draw balance scale: Left 'Robert Clive + Mir Jafar Conspiracy', Right 'Defeat of Siraj-ud-Daulah (1757)'. Bottom prize: '24 Parganas Zamindari + 2.2 Cr Indemnity'.",
  "models": {
    "m3": "Decisive skirmish on 23 June 1757 where Robert Clive defeated Nawab Siraj-ud-Daulah, acquiring the Zamindari of 24 Parganas.",
    "m5": "Constitutional consequences of Plassey: Initiated Company territorial control in Bengal; established puppet nawab regime; financed Company private military armies with Bengal revenues; transformed merchants into territorial rulers.",
    "m11": "'The Battle of Plassey was a financial transaction and conspiracy rather than a decisive military victory.' Critically evaluate this statement and its constitutional legacy."
  }
}

SUBTOPICS["SUB-2.5"] = {
  "topic": "Topic 2: Advent of Europeans & Commercial Charters (1600 to 1764)",
  "topicId": "TOPIC-2",
  "title": "2.5: Battle of Buxar (1764) & Military Supremacy in Northern India",
  "facts": ["F-01-034 (Battle of Buxar 22 Oct 1764)", "F-01-035 (Major Hector Munro)", "F-01-036 (Tripartite Allied Defeat)", "F-01-037 (Mir Qasim, Shuja-ud-Daula, Shah Alam II)"],
  "why": "Mir Qasim attempted to assert genuine sovereign independence by abolishing internal duties for all merchants and reorganizing his army at Munger, provoking Company aggression.",
  "how": "On 22 October 1764, Major Hector Munro disciplined Company forces decisively defeated the combined armies of Nawab Mir Qasim of Bengal, Nawab Shuja-ud-Daula of Awadh, and titular Mughal Emperor Shah Alam II at Buxar in Bihar.",
  "outcome": "Unlike Plassey, Buxar was a pitched, decisive military confrontation that broke the military power of Northern India and placed the Mughal Emperor directly under British custody.",
  "trap": "Plassey established British influence through conspiracy, but Buxar established undisputed military supremacy across Bengal, Bihar, and Awadh.",
  "mp_link": "Defeat at Buxar forced Awadh and the Mughal Emperor into British subsidiary ties, directly opening Bundelkhand and Baghelkhand to British diplomatic encirclement.",
  "textTwin": "The Battle of Buxar on 22 October 1764 was the true military foundation of British rule in India. Major Hector Munro routed the combined forces of Mir Qasim, Shuja-ud-Daula of Awadh, and Mughal Emperor Shah Alam II. Unlike Plassey, Buxar was a direct test of military superiority. The victory placed the titular sovereign of India under British protection, directly precipitating the historic Treaty of Allahabad in 1765.",
  "sketch": "Draw battlefield collision: Left 'Hector Munro (Company Army)' vs Right 'Tripartite Alliance (Mir Qasim + Shuja-ud-Daula + Shah Alam II)'. Bottom output: 'Unconditional British Military Supremacy'.",
  "models": {
    "m3": "Decisive battle on 22 October 1764 where British forces defeated the combined armies of Bengal, Awadh, and Mughal Emperor Shah Alam II.",
    "m5": "Difference between Plassey (1757) and Buxar (1764): Plassey was won through conspiracy against an isolated nawab; Buxar was a decisive military victory over three combined sovereign armies that established British military paramountcy over Northern India.",
    "m11": "Critically analyze the Battle of Buxar (1764) as the true military and constitutional turning point for British territorial dominance in Northern India."
  }
}

# TOPIC 3 (3.1 - 3.5)
SUBTOPICS["SUB-3.1"] = {
  "topic": "Topic 3: Clive Dual Government & Agrarian Collapse (1765 to 1772)",
  "topicId": "TOPIC-3",
  "title": "3.1: Treaty of Allahabad (August 1765) & The Diwani Grant for 26 Lakh",
  "facts": ["F-01-038 (Treaty of Allahabad 12/16 Aug 1765)", "F-01-039 (Shah Alam II Diwani Farman)", "F-01-040 (26 Lakh Annual Tribute)", "F-01-041 (Kora and Allahabad Ceded)"],
  "why": "Following military triumph at Buxar, the Company required legitimate constitutional authority to extract provincial revenues without assuming direct civil liability.",
  "how": "Robert Clive negotiated two separate treaties: with Nawab Shuja-ud-Daula of Awadh (extracting 50 Lakh war indemnity and ceding Kora and Allahabad), and with fugitive Mughal Emperor Shah Alam II on 12 August 1765. In exchange for Kora, Allahabad, and a fixed annual tribute of 26 Lakh rupees, the Emperor issued an Imperial Farman conferring the Diwani (revenue collection and civil justice) of Bengal, Bihar, and Orissa in perpetuity upon the East India Company.",
  "outcome": "Legalized British financial dominance under the recognized constitutional sovereignty of the Mughal Emperor, yielding a net provincial revenue surplus exceeding 2.5 Crore rupees.",
  "trap": "The Company did not depose the Mughal Emperor or the Nawab of Bengal; it acquired the constitutional office of imperial Diwan within the Mughal legal system.",
  "mp_link": "Mughal Emperor Shah Alam II later sought refuge with the Marathas at Gwalior under Mahadji Scindia to escape British tutelage in 1771.",
  "textTwin": "Signed in August 1765 by Robert Clive and Emperor Shah Alam II, the Treaty of Allahabad granted the East India Company the Diwani of Bengal, Bihar, and Orissa in exchange for an annual tribute of 26 Lakh rupees. Shuja-ud-Daula surrendered Kora and Allahabad and paid 50 Lakh indemnity. The Diwani grant gave the Company legitimate fiscal sovereignty over the richest province of India while sheltering behind titular Mughal authority.",
  "sketch": "Draw scroll '1765 Treaty of Allahabad'. Branch to 'Shah Alam II (Gets 26L Tribute + Kora/Allahabad)' and 'EIC Clive (Gets Diwani of Bengal, Bihar, Orissa)'. Bottom box '2.5 Crore Revenue Surplus'.",
  "models": {
    "m3": "Treaty concluded in August 1765 granting the East India Company perpetual Diwani revenue rights over Bengal, Bihar, and Orissa for 26 Lakh rupees.",
    "m5": "Constitutional significance of the Diwani Grant 1765: Clothed British commercial conquest in legitimate Mughal legal form; gave Company sovereign control over provincial finances; allowed purchase of Indian export goods entirely from territorial revenues without importing bullion.",
    "m11": "'The Treaty of Allahabad in 1765 was the masterstroke of Robert Clive, legalizing corporate exploitation under imperial sanction.' Critically examine."
  }
}

SUBTOPICS["SUB-3.2"] = {
  "topic": "Topic 3: Clive Dual Government & Agrarian Collapse (1765 to 1772)",
  "topicId": "TOPIC-3",
  "title": "3.2: Architecture of Dual Government: Separation of Power & Duty",
  "facts": ["F-01-042 (Diwani held by EIC)", "F-01-043 (Nizamat held by Nawab)", "F-01-044 (Divorce of Power and Responsibility)", "F-01-045 (Deputy Diwans: Reza Khan & Shitab Rai)"],
  "why": "Clive sought all revenues while avoiding military expenditure, civil administration expenses, and foreign European diplomatic friction.",
  "how": "Governance was severed into two mutually exclusive spheres: Diwani (fiscal collection, treasury, and civil courts) held exclusively by the Company; and Nizamat (police, public safety, criminal courts, and municipal administration) retained by the Nawab. The Company collected revenue through native Naib Diwans (Mohammad Reza Khan for Bengal, Raja Shitab Rai for Bihar).",
  "outcome": "Produced administrative paralysis: the Nawab had total responsibility for public peace but zero funds; the Company held all revenues and military arms but zero duty to protect the population.",
  "trap": "Dual Government was not shared partnership; it was complete extraction without administrative accountability.",
  "mp_link": "The disastrous administrative collapse under Clive dual rule served as a cautionary case study analyzed by British residents at Indore and Gwalior.",
  "textTwin": "Robert Clive instituted the Dual Government in Bengal (1765 to 1772). Under this system, the East India Company controlled Diwani (revenue and armed force) without administrative liability. The puppet Nawab retained Nizamat (criminal justice and public welfare) but had his annual allowance slashed from 53 Lakh to 32 Lakh. This divorce of financial power from sovereign responsibility crippled provincial governance and devastated rural Bengal.",
  "sketch": "Draw two horizontal tracks: Upper Slate 'EIC: Diwani (Revenue, Army, Profit) -> Power without Responsibility'. Lower Warm Amber 'Nawab: Nizamat (Police, Justice, Welfare) -> Responsibility without Power'. Arrow: 'Systemic Governance Collapse'.",
  "models": {
    "m3": "System in Bengal (1765 to 1772) where Company held financial revenue and armed force while the Nawab held civil administration without funds.",
    "m5": "Defects of Clive Dual Government: Complete divorce of authority from responsibility; rampant corruption and private trade extortion by Company servants; paralysis of civil and criminal justice; bankruptcy of indigenous silk and weaving industries.",
    "m11": "Critically evaluate the administrative and economic structure of Clive Dual Government in Bengal, demonstrating how it caused systemic institutional collapse."
  }
}

SUBTOPICS["SUB-3.3"] = {
  "topic": "Topic 3: Clive Dual Government & Agrarian Collapse (1765 to 1772)",
  "topicId": "TOPIC-3",
  "title": "3.3: Impoverishment of Nizamat & Devastation of Law and Order",
  "facts": ["F-01-046 (Nawab Allowance Slashed 53L to 32L)", "F-01-047 (Disbanding of Native Police)", "F-01-048 (Rise of Dacoity & Lawlessness)"],
  "why": "The Company systematically cut civil administration allowances to maximize corporate profits remitted to London shareholders.",
  "how": "Upon Mir Jafar death, puppet Nawab Najm-ud-Daulah allowance was cut to 53 Lakh, and subsequently reduced to 32 Lakh under Saif-ud-Daulah. Native police stations (Thanas) were disbanded because the Nawab could not pay salaries. Company supervisors extorted local markets through unauthorized Dastaks.",
  "outcome": "Law and order broke down completely; dacoit gangs multiplied in the rural hinterland; the traditional rural magistracy collapsed.",
  "trap": "The Nawab was not deliberately malicious; he was financially starved into helplessness by treaty stipulations imposed by Clive.",
  "mp_link": "Disbanded soldiers from Bengal filtered into Central India, contributing to mercenary Pindari bands that later plagued the Malwa region.",
  "textTwin": "Under Dual Government, the Nawab administrative machinery was starved into obsolescence. His personal allowance was slashed from 53 Lakh to 32 Lakh. Unable to pay village constables and judicial officers, native policing dissolved, unleashing widespread rural dacoity. Company private merchants monopolized grain and salt, destroying indigenous commerce while rural Bengal degenerated into anarchy.",
  "sketch": "Draw purse leaking coins: 'Nawab Allowance (53L -> 32L)'. Arrow down to 'Disbanded Rural Police & Faujdari Courts'. Output box 'Breakdown of Public Order'.",
  "models": {
    "m3": "The financial strangulation of the Nawab of Bengal (allowance slashed to 32L) leading to the dissolution of rural police and criminal courts.",
    "m5": "Consequences of defunding the Nizamat: Disbanded native constabulary; rise of armed rural dacoity; judicial vacuum in criminal cases; absolute inability of local authorities to protect peasantry from private merchant extortion.",
    "m11": "Examine how the financial starvation of the Nizamat between 1765 and 1772 destroyed the traditional institutional framework of law and order in Bengal."
  }
}

SUBTOPICS["SUB-3.4"] = {
  "topic": "Topic 3: Clive Dual Government & Agrarian Collapse (1765 to 1772)",
  "topicId": "TOPIC-3",
  "title": "3.4: The Great Bengal Famine of 1770 (10 Million Peasant Deaths)",
  "facts": ["F-01-049 (Monsoon Failure 1769)", "F-01-050 (Ruthless Revenue Extraction)", "F-01-051 (10 Million Deaths / One-Third Population)", "F-01-052 (Revenue Increased Despite Famine)"],
  "why": "Severe drought in 1769 interacted with predatory revenue collection and grain hoarding by Company agents, turning a crop shortfall into a catastrophic genocide.",
  "how": "Despite failure of the monsoons, Company supervisors ruthlessly collected 100% of the land revenue, even using military force to extract tax from dying villages. Revenue collected in 1771 actually exceeded that of 1768. Company servants engaged in speculative hoarding of rice, selling at inflated prices.",
  "outcome": "Over 10 million peasants (approximately one-third of the population of Bengal) died of starvation and disease; one-third of cultivated lands reverted to jungle.",
  "trap": "The famine was not merely natural; it was exacerbated by rigid tax extraction and zero state relief, proving the moral bankruptcy of corporate rule.",
  "mp_link": "Famine vulnerability in Central India during the 19th century was later analyzed using Bengal 1770 as the classic warning of administrative indifference.",
  "textTwin": "The Great Bengal Famine of 1770 was one of the worst demographic disasters in recorded history. Caused by drought and multiplied by merciless Company extraction, it claimed 10 million lives, one-third of the provincial population. Even as corpses littered the roads, Company revenue collections in 1771 were higher than in 1768. This catastrophe exposed the moral and institutional failure of Clive Dual System to the British public and Parliament.",
  "sketch": "Draw crisis card: '1769 Monsoon Failure' + 'Zero Famine Relief' + '100% Tax Coercion'. Arrow to '10 Million Peasant Deaths (1/3rd of Bengal)'. Bottom tag 'Moral Indictment of EIC'.",
  "models": {
    "m3": "Catastrophic famine in 1770 causing 10 million deaths (one-third of Bengal) caused by drought and merciless East India Company tax extraction.",
    "m5": "Factors transforming 1769 crop shortfall into the 1770 famine disaster: Ruthless military revenue enforcement with zero remission; private grain hoarding by Company agents; complete absence of state grain reserves; total lack of administrative relief under Dual Government.",
    "m11": "Analyze the causes and structural consequences of the Great Bengal Famine of 1770, evaluating why it forced British parliamentary intervention."
  }
}

SUBTOPICS["SUB-3.5"] = {
  "topic": "Topic 3: Clive Dual Government & Agrarian Collapse (1765 to 1772)",
  "topicId": "TOPIC-3",
  "title": "3.5: Company Insolvency, Crown Bailout & Call for Regulation",
  "facts": ["F-01-053 (EIC Insolvency 1772)", "F-01-054 (1 Million Pound Crown Loan Request)", "F-01-055 (Burgoyne Select Committee)", "F-01-056 (Warren Hastings Appointed 1772)"],
  "why": "Despite extracting massive revenues from Bengal, corruption, military campaigns, and private merchant embezzlement drove the corporate Company into near-bankruptcy.",
  "how": "While Company directors declared inflated 12.5% dividends in London and individual servants ('Nabobs') returned with immense private fortunes, the corporate treasury was empty. In August 1772, the Company formally petitioned Lord North government for a 1 Million Pound bailout loan. Parliament instituted the Burgoyne and Secret Committees to investigate corporate corruption.",
  "outcome": "The bailout loan provided the Crown with the political leverage to impose the first statutory regulations on Company governance, culminating in the Regulating Act of 1773.",
  "trap": "The Company went bankrupt corporately while its individual officers grew fabulously wealthy from private trade and extortion.",
  "mp_link": "British parliamentary inquiry findings into Company insolvency alerted princely courts in Malwa to the precarious financial fragility of the British empire.",
  "textTwin": "By 1772, rampant corruption, private trade embezzlement, and military expenses bankrupted the East India Company. In August 1772, the Company shocked the British government by applying for a 1 Million Pound loan to avert insolvency. Parliament appointed investigative committees that uncovered shocking corporate abuses. Lord North granted the loan but attached stringent conditions, initiating statutory parliamentary supervision over British Indian administration.",
  "sketch": "Draw corporate balance sheet: 'Private Servants: Extreme Wealth (Nabobs)' vs 'Company Treasury: Insolvent Bankruptcy'. Arrow down to 'Lord North 1M Pound Bailout Loan' -> 'Regulating Act 1773'.",
  "models": {
    "m3": "The 1772 financial insolvency of the East India Company forcing it to request a 1 Million Pound emergency loan from the British Crown.",
    "m5": "How corporate insolvency triggered parliamentary control in 1773: Exposure of private enrichment amidst corporate bankruptcy; shock of 1770 famine; public outrage over 'Nabob' corruption; Prime Minister Lord North leveraged loan request to demand statutory oversight.",
    "m11": "'The bankruptcy of the East India Company in 1772 was the direct catalyst for the statutory birth of British Indian constitutional law.' Elucidate."
  }
}

# TOPIC 4 (4.1 - 4.5)
SUBTOPICS["SUB-4.1"] = {
  "topic": "Topic 4: Regulating Act & Supreme Court (1773 to 1781)",
  "topicId": "TOPIC-4",
  "title": "4.1: The Regulating Act of 1773: Statutory Genesis & Parliamentary Oversight",
  "facts": ["F-01-057 (13 Geo. III, c. 63)", "F-01-058 (First Statutory Regulation)", "F-01-059 (Court of Directors London Reporting)", "F-01-060 (Prohibition of Private Trade & Bribes)"],
  "why": "The British Parliament required permanent legal supervision over Company territorial acquisitions to safeguard imperial interests and protect domestic political integrity.",
  "how": "Enacted under Prime Minister Lord North as 13 Geo. III, c. 63. Required the Court of Directors to submit all civil and military correspondence to the Secretary of State, and revenue correspondence to the Treasury. Strictly forbade Company servants from engaging in private commercial trade or accepting gifts, presents, or bribes (Nazar) from native Indians.",
  "outcome": "Marked the historic transition of Company governance from private commercial charter rules to statutory constitutional control by the British Parliament.",
  "trap": "The 1773 Act did not abolish the East India Company or nationalize Indian territories; it introduced Crown supervisory control over the existing corporate machinery.",
  "mp_link": "Regulations prohibiting private trade and bribes set the statutory standard for political agents later stationed at Holkar and Scindia residencies.",
  "textTwin": "The Regulating Act of 1773 was the first statute passed by the British Parliament to regulate and supervise Company affairs in India. It required the Court of Directors to submit all Indian revenue, civil, and military correspondence to Crown ministers. To curb corruption, the Act strictly prohibited Company officials from engaging in private trade or accepting gifts and bribes from native inhabitants, establishing the foundations of modern statutory public administration.",
  "sketch": "Draw Westminster Parliament. Arrow down: '1773 Regulating Act'. Branch 1 'Directors submit revenue/military reports to Crown'. Branch 2 'Total Ban on Private Trade and Bribes'.",
  "models": {
    "m3": "First statutory enactment by British Parliament in 1773 to supervise East India Company administration and prohibit private trade.",
    "m5": "Key provisions of the Regulating Act of 1773: Mandated London Directors to lay Indian dispatches before Crown Treasury; prohibited Company officials from private trade and bribes; established Governor-General of Bengal; created Calcutta Supreme Court.",
    "m11": "Critically analyze the Regulating Act of 1773 as the foundational statutory document of the British constitutional framework in India."
  }
}

SUBTOPICS["SUB-4.2"] = {
  "topic": "Topic 4: Regulating Act & Supreme Court (1773 to 1781)",
  "topicId": "TOPIC-4",
  "title": "4.2: Governor-General of Bengal & 4-Member Executive Council",
  "facts": ["F-01-061 (Warren Hastings First Gov-Gen)", "F-01-062 (Council of 4: Francis, Clavering, Monson, Barwell)", "F-01-063 (Majority Voting Rule)", "F-01-064 (Casting Vote Only in Tie)"],
  "why": "Centralizing executive governance in Bengal while preventing autocratic one-man rule by the Governor-General.",
  "how": "Elevated the Governor of Bengal to Governor-General of Bengal (Warren Hastings). Created a 4-member Executive Council named directly in the statute: Philip Francis, General John Clavering, Colonel George Monson, and Richard Barwell. Decisions were taken by majority vote; the Governor-General held no veto and possessed only a casting vote in case of an exact tie.",
  "outcome": "Persistent institutional deadlock: Philip Francis, Clavering, and Monson formed a hostile majority that consistently outvoted Warren Hastings and Barwell (1774 to 1776), paralyzing executive policy.",
  "trap": "Warren Hastings did not possess veto power under the 1773 Act; he was routinely outvoted by his council until Monson died in 1776.",
  "mp_link": "The council majority paralysis prevented Hastings from deploying timely military interventions during early Maratha conflicts in Malwa.",
  "textTwin": "The 1773 Act elevated the Governor of Bengal to Governor-General of Bengal, appointing Warren Hastings. He was assisted by a four-member Executive Council deciding strictly by majority vote, with the Governor-General holding only a casting vote in ties. A hostile majority led by Philip Francis, Clavering, and Monson repeatedly outvoted Hastings, creating bitter executive deadlocks that demonstrated the fatal impracticality of collegiate executive governance without a veto.",
  "sketch": "Draw Council table: Left 'Hastings + Barwell (2 votes)' vs Right 'Francis + Clavering + Monson (3 votes)'. Red stamp 'Hastings Outvoted 3-2'. Label: 'No Veto Power'.",
  "models": {
    "m3": "Collegiate executive body created in 1773 comprising the Governor-General of Bengal and four councilors deciding by majority vote.",
    "m5": "Structural flaw of the Executive Council under 1773 Act: Deprived the Governor-General of veto power; named council members directly in statute who owed no loyalty to the Governor-General; hostile majority under Francis paralyzed policy for three years.",
    "m11": "Explain the constitutional architecture of the Governor-General in Council under the Regulating Act of 1773, analyzing how internal council deadlocks weakened governance."
  }
}

SUBTOPICS["SUB-4.3"] = {
  "topic": "Topic 4: Regulating Act & Supreme Court (1773 to 1781)",
  "topicId": "TOPIC-4",
  "title": "4.3: Subordination of Madras & Bombay Presidencies",
  "facts": ["F-01-065 (Subordination in War and Peace)", "F-01-066 (Exceptions: Imminent Necessity & Home Orders)", "F-01-067 (First Step to Centralized Administration)"],
  "why": "Independent military adventures and unauthorized treaties by Madras and Bombay risked dragging the entire British presence into disastrous wars with regional powers.",
  "how": "Section 9 subordinated the Governors of Madras and Bombay to the Governor-General and Council of Bengal in matters of declaring war or negotiating peace treaties with native Indian princes. However, vague escape clauses ('imminent necessity' or direct orders from London) enabled Bombay and Madras to act independently.",
  "outcome": "Initiated the administrative centralization of British India, though ambiguous wording led to the unauthorized Treaty of Surat (1775) by Bombay, sparking the First Anglo-Maratha War.",
  "trap": "Madras and Bombay were subordinated only regarding war and peace treaties, not in internal legislative, financial, or day-to-day civil administration.",
  "mp_link": "Bombay unauthorized Maratha treaties triggered the First Anglo-Maratha War, directly bringing British armies into contact with the Scindias and Holkars of M.P.",
  "textTwin": "The Regulating Act of 1773 took the first step toward administrative centralization by subordinating the Governors of Madras and Bombay to the Governor-General of Bengal in declaring war and concluding peace treaties. However, ambiguous exceptions allowing unilateral action in cases of imminent necessity caused severe friction, as when Bombay signed the unauthorized Treaty of Surat in 1775, precipitating war with the Maratha Confederacy.",
  "sketch": "Draw apex box 'Bengal (Gov-Gen in Council)'. Arrows down with conditional locks to 'Madras Presidency' and 'Bombay Presidency'. Label 'Subordinate in War & Peace Treaties Only'.",
  "models": {
    "m3": "The statutory subordinating of Madras and Bombay to Bengal in declaring war and concluding treaties under Section 9 of the 1773 Act.",
    "m5": "Significance and limitations of presidency subordination in 1773: First step toward unitary all-India administration; restricted strictly to foreign policy and treaties; loose exception clauses permitted Bombay to spark unauthorized Maratha wars.",
    "m11": "Evaluate the subordination of subordinate presidencies under the 1773 Act as the inaugural step toward administrative unification in India."
  }
}

SUBTOPICS["SUB-4.4"] = {
  "topic": "Topic 4: Regulating Act & Supreme Court (1773 to 1781)",
  "topicId": "TOPIC-4",
  "title": "4.4: Supreme Court of Judicature at Fort William (1774) & Elijah Impey",
  "facts": ["F-01-068 (1774 Royal Charter)", "F-01-069 (Chief Justice Sir Elijah Impey)", "F-01-070 (Court of Record & English Law)", "F-01-071 (Execution of Raja Nand Kumar 1775)"],
  "why": "Parliament intended to establish an independent royal judicial check over corrupt Company servants and executive officials in Bengal.",
  "how": "Established by Royal Letters Patent on 26 March 1774 pursuant to Section 13 of the 1773 Act. Consisted of a Chief Justice (Sir Elijah Impey) and three puisne judges (Robert Chambers, Stephen Le Maistre, John Hyde). Functioned as a Court of Record administering English common law, with civil, criminal, admiralty, and ecclesiastical jurisdiction over British subjects and Company employees.",
  "outcome": "Severe ambiguity over who constituted a 'Company servant' or 'British subject' caused bitter jurisdictional warfare with the Executive Council, exemplified by the judicial execution of Raja Nand Kumar for forgery in 1775.",
  "trap": "The 1774 Supreme Court was not a federal supreme court for all of India; its geographic jurisdiction was restricted to Calcutta and defined classes of British servants in Bengal.",
  "mp_link": "The controversy surrounding Nand Kumar execution was cited by regional rulers across Central India as proof of British judicial arbitrariness.",
  "textTwin": "Established at Fort William in 1774 under the 1773 Act, the Supreme Court of Judicature consisted of Chief Justice Sir Elijah Impey and three puisne judges. Operating as a royal Court of Record, it exercised English common law jurisdiction over British subjects and Company servants. Vague statutory definitions caused fierce conflict with Warren Hastings Council, culminating in the controversial 1775 trial and execution of Raja Nand Kumar for forgery.",
  "sketch": "Draw courtroom 'Supreme Court Calcutta (1774)'. Apex gavel 'Sir Elijah Impey'. Branch to 'Jurisdiction: British Subjects & EIC Servants'. Red warning 'Nand Kumar Case 1775 (Judicial Murder)'.",
  "models": {
    "m3": "Royal court of record established at Calcutta in 1774 with Sir Elijah Impey as Chief Justice administering English law over British subjects.",
    "m5": "Controversy surrounding the 1774 Supreme Court: Applied English statutory criminal laws (hanging for forgery) to Indians; claimed jurisdiction over provincial zamindars and revenue officers; clashed bitterly with Governor-General Executive Council.",
    "m11": "Critically analyze the institutional structure and jurisdictional overreach of the Supreme Court of Judicature at Calcutta between 1774 and 1781."
  }
}

SUBTOPICS["SUB-4.5"] = {
  "topic": "Topic 4: Regulating Act & Supreme Court (1773 to 1781)",
  "topicId": "TOPIC-4",
  "title": "4.5: Jurisdictional Deadlocks & The Act of Settlement 1781",
  "facts": ["F-01-072 (Cossijurah & Patna Causes)", "F-01-073 (21 Geo. III, c. 70)", "F-01-074 (Official Immunity for Council)", "F-01-075 (Revenue Matters Exempted)", "F-01-076 (Recognition of Hindu/Muslim Personal Laws)"],
  "why": "Clashes between the Supreme Court and Executive Council (Patna and Cossijurah cases) brought revenue collection to a halt and threatened the collapse of colonial rule.",
  "how": "Parliament enacted the Act of Settlement 1781 (21 Geo. III, c. 70). It expressly exempted the Governor-General and Council from Supreme Court jurisdiction for any act performed in their public capacity. It excluded all land revenue matters and revenue collection officers from judicial interference. It mandated the Court to respect indigenous personal laws, applying Hindu law to Hindus and Islamic law to Muslims.",
  "outcome": "Subordinated the judiciary to the executive in revenue governance, established executive immunity, and permanently enshrined the legal policy of non-interference in religious personal laws.",
  "trap": "The 1781 Act did not abolish the Supreme Court; it curbed its jurisdictional boundaries and immunized revenue collectors and executive officials.",
  "mp_link": "Preservation of Hindu personal laws by the 1781 Act protected customary dharmic inheritance systems across Central India under British treaties.",
  "textTwin": "The Act of Settlement 1781 resolved the explosive conflict between the Calcutta Supreme Court and the Executive Council. It granted the Governor-General and councilors immunity from Supreme Court jurisdiction for official acts, and strictly barred the court from interfering in land revenue collection. Furthermore, it mandated that personal laws of Hindus and Muslims be applied in inheritance and succession disputes, establishing a fundamental principle of Anglo-Indian jurisprudence.",
  "sketch": "Draw shield 'Act of Settlement 1781'. Left protection 'Gov-Gen in Council (Immunity for Official Acts)'. Right protection 'Land Revenue Collectors (No Court Interference)'. Bottom scroll 'Hindu & Muslim Personal Laws Preserved'.",
  "models": {
    "m3": "Amending statute of 1781 exempting the Governor-General in Council and land revenue collection from Calcutta Supreme Court jurisdiction.",
    "m5": "Significance of the Act of Settlement 1781: Resolved Council-Court warfare; provided statutory immunity to executive officials for public acts; insulated agrarian revenue machinery from judicial injunctions; formally protected indigenous personal laws.",
    "m11": "'The Act of Settlement of 1781 was an executive triumph over judicial overreach, establishing the template of colonial administrative immunity.' Discuss."
  }
}

# Load the previously saved Topics 5, 6, 7 from ch-01-full-taxonomy.json if present
if os.path.exists(OUTPUT_JSON):
    with open(OUTPUT_JSON, 'r', encoding='utf-8') as f:
        existing = json.load(f)
        for k, v in existing.items():
            if k.startswith(('SUB-5', 'SUB-6', 'SUB-7')):
                SUBTOPICS[k] = v

with open(OUTPUT_JSON, 'w', encoding='utf-8') as f:
    json.dump(SUBTOPICS, f, indent=2)

print(f"COMPLETE TAXONOMY SAVED: Total {len(SUBTOPICS)} subtopics in {OUTPUT_JSON}")

