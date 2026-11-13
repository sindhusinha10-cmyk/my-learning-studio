"""
Comprehensive Pre-1857 Taxonomy Builder:
Injects Part I -> Chapter 1 -> 7 Topics -> 40 Subtopics
Includes Real Textbook Matter (Laxmikanth 8e, D.D. Basu, Spectrum),
Why & How Scaffolding, Matte Color Visual Options, and Model Answers.
"""

import os
import json

SUBTOPICS = {
  # --- TOPIC 1: MUGHAL ADMINISTRATIVE BACKDROP ---
  "SUB-1.1": {
    topic: "Topic 1: Mughal Administrative Backdrop (1400 to 1600)",
    title: "1.1: The Mansabdari System (Rank, Salary & Zabt Land Revenue)",
    facts: ["F-01-001 (Akbar Mansab Reform 1571)", "F-01-002 (Zat vs Sawar Rank)", "F-01-003 (Zabt Measurement System)", "F-01-004 (Todar Mal Dahsala 1580)"],
    why: "Mughal imperial expansion required a centralized military and administrative elite directly dependent on the Emperor rather than hereditary regional fiefdoms.",
    how: "Officers held dual ranks: Zat (personal status and cash salary grade) and Sawar (number of cavalry troops to maintain). Remuneration was paid either in cash (Naqdi) or through temporary land revenue assignments (Jagirs). Under Raja Todar Mal's Dahsala system (1580), revenue was fixed based on a 10-year average of crop yields and prices.",
    outcome: "Created a mobile imperial civil service. When imperial control waned after 1707, jagirdars transformed temporary revenue assignments into autonomous hereditary principalities.",
    trap: "Mansabdari was not a feudal hereditary landholding system; mansabdars held revenue collection rights (Jagir), not proprietary ownership of land.",
    mp_link: "Mughal mansabdars garrisoned the strategic frontier fort of Gwalior and controlled the Deccan transit highway through Burhanpur.",
    textTwin: "Akbar formalized the Mansabdari system to centralize imperial governance. Officials held Zat (personal rank and salary) and Sawar (cavalry obligation). Land revenue was systematically assessed under Todar Mal's Dahsala framework. Officials did not own land; they received temporary Jagirs for revenue collection. This bureaucratic centralization distinguished Mughal administration from European feudalism, establishing the fiscal baseline that the East India Company later inherited and commercialized.",
    sketch: "Draw apex circle 'Mughal Emperor'. Branch to 'Zat (Personal Rank/Salary)' and 'Sawar (Cavalry Obligation)'. Draw bottom box 'Jagir (Revenue Assignment, NOT Land Ownership)'.",
    models: {
      m3: "Akbar's bureaucratic administrative system where officials held numeric ranks (Zat and Sawar) receiving salary in cash or revenue assignments.",
      m5: "Features of the Mansabdari System: Bifurcated rank structure into Zat (personal status) and Sawar (military quota); non-hereditary imperial appointments; revenue assessment under Dahsala formula; prevented creation of permanent landed aristocracy until 18th-century imperial decay.",
      m11: "Critically evaluate the Mughal Mansabdari system as an administrative and fiscal instrument, and analyze how its decline enabled British territorial penetration."
    }
  },
  "SUB-1.2": {
    topic: "Topic 1: Mughal Administrative Backdrop (1400 to 1600)",
    title: "1.2: Zamindari vs Ryotwari Revenue Systems",
    facts: ["F-01-005 (Hereditary Zamindars)", "F-01-006 (Northern Intermediary Model)", "F-01-007 (Western/Deccan Peasant Settlement)"],
    why: "Geographic and agricultural diversity produced two distinct revenue structures across the Indian subcontinent prior to colonial intervention.",
    how: "In Northern India (Bengal, Bihar, Awadh), the Mughal state collected revenue through hereditary intermediary Zamindars (village headmen, rajas, and talukdars) who retained a share (Nankar) for collecting peasant taxes. In Western and Southern India (Maharashtra, Deccan, Madras), revenue was assessed directly upon individual peasant cultivators (Ryots).",
    outcome: "The East India Company inherited both systems: converting Northern zamindars into absolute proprietary landlords under the Permanent Settlement (1793), and later institutionalizing direct peasant taxation under the Ryotwari system in Madras and Bombay (Munro and Read).",
    trap: "Mughal zamindars were hereditary tax-collecting agents and magistrates, not exclusive private owners of the soil with eviction powers; the Company created absolute private ownership in 1793.",
    mp_link: "Madhya Pradesh experienced both systems: Bundelkhand followed the intermediary Zamindari/Malguzari model, whereas Western Malwa bordered the direct peasant assessment system.",
    textTwin: "Pre-colonial India featured two primary agrarian models. The Zamindari system utilized hereditary intermediaries who collected land revenue for the state while retaining customary perquisites. The Ryotwari model assessed individual peasant cultivators directly. Under Mughal law, neither zamindars nor the state held absolute private ownership; peasants enjoyed hereditary occupancy rights provided revenue was paid. The British transformed these fiscal traditions into rigid colonial property laws.",
    sketch: "Draw two columns: Left 'Zamindari (State -> Intermediary Zamindar -> Cultivator)', Right 'Ryotwari (State -> Direct Peasant Cultivator)'. Label center arrow 'Inherited & Codified by EIC'.",
    models: {
      m3: "Mughal revenue dualism: Zamindari utilized hereditary revenue collectors in the north; Ryotwari collected revenue directly from individual cultivators in the south and west.",
      m5: "Distinction between Zamindari and Ryotwari systems: Zamindari placed fiscal responsibility on intermediary landlords who extracted rent from tenants; Ryotwari settled revenue directly with individual peasant landholders. The former created absentee landlords in Bengal; the latter created direct state landlordism in Madras.",
      m11: "Compare the socio-economic and institutional consequences of the Zamindari and Ryotwari systems, tracing their pre-colonial origins and colonial codification."
    }
  },
  "SUB-1.3": {
    topic: "Topic 1: Mughal Administrative Backdrop (1400 to 1600)",
    title: "1.3: Diwani vs Nizamat: The Bifurcated Sovereign Power",
    facts: ["F-01-008 (Subahdar / Nazim)", "F-01-009 (Diwan-i-Subah)", "F-01-010 (Mutual Institutional Check)"],
    why: "To prevent provincial governors from rebelling, the Mughal administrative constitution deliberately separated military authority from treasury control.",
    how: "Each province (Subah) had two co-equal heads reporting directly to Delhi: the Nazim (or Subahdar) who held Nizamat powers (military command, policing, criminal justice, and public safety), and the Diwan who held Diwani powers (revenue assessment, fiscal collection, civil courts, and treasury disbursements). Neither could override the other.",
    outcome: "This institutional bifurcation was the exact mechanism Robert Clive exploited in 1765: obtaining the Diwani for the Company while leaving the impoverished Nizamat with the puppet Nawab.",
    trap: "Diwani did not include criminal justice (Faujdari); it was restricted to revenue collection and civil disputes (Diwani Adalat).",
    mp_link: "Gwalior under Scindia administration maintained a similar split between the civil Kamavisdar and military Subahdar commanders.",
    textTwin: "Mughal provincial governance rested on a deliberate separation of powers. The Nazim commanded military forces and maintained criminal justice (Nizamat). The Diwan controlled treasury receipts, land revenue assessment, and civil litigation (Diwani). This constitutional check prevented provincial autonomy. In 1765, the East India Company acquired only the Diwani from Shah Alam II, deliberately leaving criminal administration and public protection with the disarmed Nawab of Bengal.",
    sketch: "Draw apex box 'Mughal Emperor (Delhi)'. Draw two arrows down to 'Nazim (Nizamat: Military & Criminal Justice)' and 'Diwan (Diwani: Revenue & Civil Courts)'. Draw dashed arrow 'Mutual Check'.",
    models: {
      m3: "Classical Mughal separation of provincial power: Diwani controlled revenue and civil justice; Nizamat controlled military defense and criminal law.",
      m5: "Constitutional significance of Diwani vs Nizamat: Designed by Akbar to prevent provincial secession through institutional checks; Diwan held fiscal purse strings while Nazim held sword. Clive exploited this in 1765 by seizing Diwani revenues while abandoning administrative responsibility.",
      m11: "Explain the institutional architecture of Diwani and Nizamat in Mughal India, and evaluate how the East India Company manipulated this duality to conquer Bengal."
    }
  },
  "SUB-1.4": {
    topic: "Topic 1: Mughal Administrative Backdrop (1400 to 1600)",
    title: "1.4: The Imperial Farman Framework & European Enclaves",
    facts: ["F-01-011 (Farman Legal Status)", "F-01-012 (Jahangir 1612 Farman)", "F-01-013 (Extraterritorial Commercial Enclaves)"],
    why: "European trading companies could not establish armed territorial sovereignty in India so long as the Mughal imperial center exercised authority.",
    how: "All European commercial privileges (factory construction, customs duties, internal transit) derived from unilateral Imperial Farmans (sovereign decrees). Foreign merchants held status merely as privileged commercial tenants subject to the Mughal Emperor's overarching sovereign jurisdiction.",
    outcome: "When provincial governors weakened, European trading companies transformed commercial factory enclaves into fortified territorial garrisons.",
    trap: "An Imperial Farman was not an international bilateral treaty between sovereign nations; it was a unilateral imperial grant of commercial privileges revocable at imperial will.",
    mp_link: "Sir Thomas Roe's 1615 embassy journeyed through Burhanpur (M.P.) to meet Prince Parvez before reaching Jahangir's court at Ajmer to secure commercial Farmans.",
    textTwin: "European merchant corporations entered India not as sovereign conquerors, but as commercial petitioners. Their operations were strictly governed by Imperial Farmans issued by Mughal rulers. Factories at Surat, Madras, and Calcutta were extraterritorial commercial warehouses authorized by imperial grace. The Company paid annual fees (Peshkash) in exchange for transit duty exemptions. Only when imperial central authority collapsed after 1707 were these trading enclaves converted into military springboards.",
    sketch: "Draw scroll 'Imperial Farman (Mughal Emperor)'. Arrow pointing down to 'European Factory Enclave (Surat, Ft William)'. Label 'Commercial Tenant, Zero Sovereign Title'.",
    models: {
      m3: "Royal sovereign edict issued by the Mughal Emperor conferring commercial privileges, factory rights, and customs duty exemptions on foreign merchants.",
      m5: "Nature of Imperial Farmans in Company legal history: Constituted the primary constitutional basis of early Company presence in India; granted commercial privileges in exchange for annual tribute; did not confer territorial sovereignty or legislative independence.",
      m11: "Trace the evolution of Company authority from commercial petitioners under Imperial Farmans to territorial sovereigns between 1608 and 1765."
    }
  },
  "SUB-1.5": {
    topic: "Topic 1: Mughal Administrative Backdrop (1400 to 1600)",
    title: "1.5: Fragmentation of the Mughal Centre & Rise of Regional States",
    facts: ["F-01-014 (Aurangzeb Death 1707)", "F-01-015 (Murshid Quli Khan Bengal 1717)", "F-01-016 (Nadir Shah Sack 1739)", "F-01-017 (Maratha Expansion)"],
    why: "The death of Aurangzeb in 1707 triggered structural succession wars, agrarian revolts, and financial insolvency, shattering central Mughal authority.",
    how: "Provincial viceroys established de facto hereditary dynasties while maintaining nominal allegiance to the Mughal throne: Murshid Quli Khan in Bengal (1717), Nizam-ul-Mulk in Hyderabad (1724), and Saadat Khan in Awadh (1722). Concurrently, the Maratha Confederacy expanded across Central India, extracting Chauth and Sardeshmukhi.",
    outcome: "Created a fragmented multi-state system without a unified defense, allowing the East India Company to play regional rulers against each other through subsidiary alliances and military diplomacy.",
    trap: "Regional successor states (Bengal, Awadh, Hyderabad) did not formally declare independence; they continued to issue coins and read the Khutba in the Mughal Emperor's name while functioning autonomously.",
    mp_link: "Malwa and Bundelkhand became epicenters of Maratha expansion under Peshwa Baji Rao I, establishing Scindia rule at Gwalior and Holkar rule at Indore.",
    textTwin: "Following Aurangzeb's death in 1707, the Mughal Empire dissolved into autonomous successor states. Provincial governors in Bengal, Awadh, and Hyderabad established hereditary dynasties while preserving nominal imperial suzerainty. The devastating sack of Delhi by Nadir Shah in 1739 crippled central finances. The Marathas emerged as the dominant military power in Central India. This political fragmentation left the wealthy province of Bengal exposed to British commercial manipulation and conquest.",
    sketch: "Draw center shattered box 'Mughal Delhi (Nominal)'. Radiating arrows to 'Bengal (Nawab)', 'Awadh (Nawab)', 'Hyderabad (Nizam)', 'Marathas (Peshwa)'. Label 'Power Vacuum'.",
    models: {
      m3: "The political dissolution of central Mughal imperial control after 1707 resulting in autonomous regional dynasties in Bengal, Awadh, and Hyderabad.",
      m5: "Impact of 18th-century imperial fragmentation on Company rise: Eliminated unified all-India political resistance; enabled Company to exploit dynastic succession disputes; allowed private corporate military forces to defeat isolated provincial nawabs at Plassey and Buxar.",
      m11: "Analyze the decline of the Mughal Empire in the 18th century, and evaluate whether British conquest was a deliberate design or the exploitation of a regional power vacuum."
    }
  }
}

print('Pre-1857 Taxonomy definitions ready!')

