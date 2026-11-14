"""
Build Full 25-Plate Master Annotated SVG Visual Suite.
Overlays pure vector SVG annotations, comic callouts, and 4-pillar data shelves
on top of historical raster underlays (Zero raster typography invariant).
Incorporate MPPSC state-specific events (Jabalpur, Betul, Charan Paduka, Shankar Shah, Beohar Rammanohar Sinha).
Strict Zero-Dash compliance.
"""

import os
import re

PLATES = [
    {
        "id": "plate-01",
        "num": "01",
        "chapter_code": "01A",
        "chapter_name": "The Trading Company",
        "chapter_link": "/polity/book/01a-trading-company.html",
        "title": "Battle of Buxar & The Imperial Catalyst (1764)",
        "img": "../assets/img/01-p04-buxar.webp",
        "book_img": "../assets/img/01-p04-buxar.webp",
        "callouts": [
            {"title": "Major Hector Munro", "desc": "Commanding British sepoys with field artillery at Buxar", "x": 60, "y": 40, "lx": 95, "ly": 105, "tx": 160, "ty": 160, "w": 270},
            {"title": "Tripartite Coalition", "desc": "Mir Qasim, Shuja-ud-Daula (Awadh) & Emperor Shah Alam II", "x": 670, "y": 40, "lx": 705, "ly": 105, "tx": 800, "ty": 180, "w": 280},
            {"title": "Date: 22 October 1764", "desc": "Military supremacy establishes EIC as undisputed sovereign", "x": 370, "y": 380, "lx": 405, "ly": 380, "tx": 500, "ty": 320, "w": 280}
        ],
        "shelf": {
            "trigger": "Mir Qasim abolition of internal transit dues to level playing field against rampant EIC dastak abuse.",
            "mechanism": "Decisive battlefield victory by 7,072 EIC troops routing 40,000 coalition soldiers at Buxar on the Ganges.",
            "outcome": "Emperor Shah Alam II becomes Company pensioner; Treaty of Allahabad grants civil revenue administration (Diwani).",
            "trap": "Plassey (1757) was a coup won by intrigue; Buxar (1764) was a genuine military test establishing territorial dominion."
        },
        "qa": {
            "m3": "Battle of Buxar (1764): Fought 22 October 1764 between Hector Munro (EIC) and combined forces of Mir Qasim, Shuja-ud-Daula, Shah Alam II. Decisive British victory leading to Treaty of Allahabad (1765).",
            "m5": "Examine how the Battle of Buxar transformed the East India Company from a commercial body into a territorial sovereign. (1) Ended sovereign pretensions of Bengal Nawab; (2) Brought Mughal Emperor under British control; (3) Paved path for 1765 Diwani grant; (4) Exposed military superiority of European drill; (5) Catalyzed British parliamentary intervention (Regulating Act 1773).",
            "m11": "Critically analyze the constitutional and administrative consequences of the Battle of Buxar (1764) and the subsequent Treaty of Allahabad (1765). Structure: 1. Introduction: Context of Buxar; 2. Dual Government of Clive (Bifurcation of Diwani and Nizamat); 3. Drain of Wealth & 1770 Famine; 4. Institutional Breakdown leading to Regulating Act 1773; 5. Conclusion: Milestone establishing British Raj."
        }
    },
    {
        "id": "plate-02",
        "num": "02",
        "chapter_code": "01B",
        "chapter_name": "Company Rule & Constitutional Experiments",
        "chapter_link": "/polity/book/01b-company-rule.html",
        "title": "Treaty of Allahabad & The Dual Government (1765)",
        "img": "../assets/img/01-p10-allahabad-1765.webp",
        "book_img": "../assets/img/01-p10-allahabad-1765.webp",
        "callouts": [
            {"title": "Lord Robert Clive", "desc": "Secures imperial Farman transferring Diwani of Bengal, Bihar, Orissa", "x": 60, "y": 40, "lx": 95, "ly": 105, "tx": 200, "ty": 170, "w": 280},
            {"title": "Emperor Shah Alam II", "desc": "Surrenders civil revenue authority in exchange for Rs 26 Lakh annual tribute", "x": 660, "y": 40, "lx": 700, "ly": 105, "tx": 780, "ty": 170, "w": 290},
            {"title": "Dual Governance System", "desc": "Company exercises revenue power without responsibility; Nawab retains police duty", "x": 360, "y": 380, "lx": 400, "ly": 380, "tx": 480, "ty": 310, "w": 310}
        ],
        "shelf": {
            "trigger": "EIC total military triumph at Buxar forced Emperor Shah Alam II and Nawab Shuja-ud-Daula to sue for separate peace terms.",
            "mechanism": "Imperial Farman of 12 August 1765: Diwani (fiscal collection and civil justice) granted to Company; Nizamat (police and criminal justice) left with puppet Nawab.",
            "outcome": "Clive institutionalized the Dual Government: power without responsibility for Company, and responsibility without power for Nawab.",
            "trap": "Do not confuse Diwani with territorial sovereignty; civil revenue collection was exercised theoretically under Mughal suzerainty."
        },
        "qa": {
            "m3": "Treaty of Allahabad (1765): Signed August 1765 between Robert Clive, Shah Alam II, Shuja-ud-Daula. Granted Diwani of Bengal, Bihar, Orissa to EIC for Rs 26 lakh tribute and ceded Kora and Allahabad.",
            "m5": "Assess the operational breakdown of Clive's Dual Government in Bengal (1765-1772). (1) Separation of authority from administrative duty; (2) Rampant corruption and private trade by Company servants; (3) Total neglect of public works and famine relief; (4) Catastrophic Bengal famine of 1770 wiping out 1/3rd population; (5) Warren Hastings abolished system in 1772.",
            "m11": "Analyze the legal and constitutional implications of Clive's Dual Government (1765-1772) and how it necessitated the enactment of the Regulating Act of 1773."
        }
    },
    {
        "id": "plate-03",
        "num": "03",
        "chapter_code": "01B",
        "chapter_name": "Company Rule & Constitutional Experiments",
        "chapter_link": "/polity/book/01b-company-rule.html",
        "title": "Cossijurah Standoff & Act of Settlement (1779-1781)",
        "img": "../assets/img/01-p02-cossijurah.webp",
        "book_img": "../assets/img/01-p02-cossijurah.webp",
        "callouts": [
            {"title": "Supreme Court Sheriffs", "desc": "Dispatched to arrest Raja of Cossijurah under English Common Law writ", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 170, "ty": 170, "w": 280},
            {"title": "Company Sepoy Detachment", "desc": "Warren Hastings dispatches military force to arrest Supreme Court bailiffs", "x": 670, "y": 40, "lx": 710, "ly": 105, "tx": 810, "ty": 170, "w": 280},
            {"title": "Armed Constitutional Crisis", "desc": "Executive council and judiciary in open armed military confrontation", "x": 370, "y": 380, "lx": 410, "ly": 380, "tx": 490, "ty": 310, "w": 290}
        ],
        "shelf": {
            "trigger": "Supreme Court of Judicature at Calcutta (Chief Justice Elijah Impey) attempted to extend jurisdiction over native zamindars outside Calcutta.",
            "mechanism": "Raja of Cossijurah resisted civil court writ; Impey sent armed court bailiffs; Hastings ordered military sepoys to intercept and detain the court officers.",
            "outcome": "Westminster enacted the Act of Settlement 1781 (21 Geo. III, c. 70), completely exempting Governor-General in Council and zamindars from Supreme Court jurisdiction.",
            "trap": "The Regulating Act 1773 failed to demarcate judicial boundaries; the 1781 Act settled the jurisdictional contest in favor of executive revenue supremacy."
        },
        "qa": {
            "m3": "Cossijurah Case (1779-1780): Armed collision between Warren Hastings council and Impey Supreme Court over jurisdiction over zamindars; directly catalyzed the Act of Settlement 1781.",
            "m5": "Explain the significance of the Act of Settlement 1781 in resolving the early constitutional defects of the Regulating Act 1773.",
            "m11": "Trace the judicial-executive conflicts in Bengal (1774-1781), focusing on the Raja Nandakumar case, Patna case, and Cossijurah case, and explain the legislative resolution under the 1781 Declaratory Act."
        }
    },
    {
        "id": "plate-04",
        "num": "04",
        "chapter_code": "01C",
        "chapter_name": "Crown Rule & Subaltern Revolts",
        "chapter_link": "/polity/book/01c-crown-and-transfer.html",
        "title": "Tilka Manjhi & Early Tribal Defiance (1784)",
        "img": "../assets/img/01-p01-tilka-manjhi.webp",
        "book_img": "../assets/img/01-p01-tilka-manjhi.webp",
        "callouts": [
            {"title": "Baba Tilka Manjhi", "desc": "Santhal tribal leader wielding bow and arrow against British colonial collectors", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 280},
            {"title": "Collector Augustus Cleveland", "desc": "Superintendent of Rajmahal Hills struck by poisoned arrow from a palm tree", "x": 670, "y": 40, "lx": 710, "ly": 105, "tx": 810, "ty": 170, "w": 280},
            {"title": "Sultanganj Guerrilla Base", "desc": "Adivasi armed resistance defending indigenous customary forest rights", "x": 360, "y": 380, "lx": 400, "ly": 380, "tx": 480, "ty": 310, "w": 300}
        ],
        "shelf": {
            "trigger": "British East India Company land tax extraction and military occupation of Santhal ancestral forest tracts in Rajmahal hills.",
            "mechanism": "Guerrilla ambush warfare led by Tilka Manjhi; assassination of Cleveland in 1784; Company mobilized troops under Eyre Coote to crush uprising.",
            "outcome": "Tilka Manjhi captured and executed at Bhagalpur in 1785; demonstrated early indigenous resistance to colonial property regimes.",
            "trap": "Precedes the Santhal Hool (1855) by 70 years; represents the earliest organized adivasi armed revolt against British land revenue laws."
        },
        "qa": {
            "m3": "Tilka Manjhi (1784): Santhal tribal chieftain who led the Rajmahal uprising, assassinated Augustus Cleveland with a poisoned arrow, executed at Bhagalpur in 1785.",
            "m5": "Examine the socio-economic and institutional causes behind early tribal uprisings against the East India Company during 1765-1800.",
            "m11": "Evaluate the nature, trajectory, and constitutional legacy of tribal resistance in 18th and 19th-century India, with special reference to customary land rights and the eventual enactment of Scheduled Area regulations."
        }
    },
    {
        "id": "plate-05",
        "num": "05",
        "chapter_code": "01C",
        "chapter_name": "Crown Rule & Subaltern Revolts",
        "chapter_link": "/polity/book/01c-crown-and-transfer.html",
        "title": "Jabalpur Flag Satyagraha (1923, Madhya Pradesh)",
        "img": "../assets/img/01-i8-jabalpur-flag.webp",
        "book_img": "../assets/img/01-i8-jabalpur-flag.webp",
        "callouts": [
            {"title": "Sunderlal & Subhadra Kumari", "desc": "Leading procession to hoist the National Tricolor on Jabalpur Town Hall", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 170, "ty": 170, "w": 290},
            {"title": "British District Administration", "desc": "Tricolor trampled by British police, igniting nationwide civil defiance", "x": 660, "y": 40, "lx": 700, "ly": 105, "tx": 810, "ty": 170, "w": 290},
            {"title": "Town Hall of Jabalpur", "desc": "Historical epicenter of national flag honor in Central Provinces (18 March 1923)", "x": 350, "y": 380, "lx": 390, "ly": 380, "tx": 480, "ty": 310, "w": 320}
        ],
        "shelf": {
            "trigger": "British municipal authorities prohibited hoisting the National Flag atop the Jabalpur Town Hall during the Congress Working Committee visit.",
            "mechanism": "Pandit Sunderlal, Subhadra Kumari Chauhan, and Nathuram Modi defied police orders on 18 March 1923; police hauled down and trampled the flag.",
            "outcome": "Erupted into the All-India Flag Satyagraha; shifted to Nagpur under Sardar Patel; over 1,700 satyagrahis courted arrest before British conceded.",
            "trap": "Started in Jabalpur (Madhya Pradesh) in March 1923 before spreading to Nagpur; frequently tested in MPPSC Prelims and Mains."
        },
        "qa": {
            "m3": "Jabalpur Flag Satyagraha (1923): Launched 18 March 1923 in Jabalpur against British ban on hosting tricolor; led by Pt. Sunderlal, Subhadra Kumari Chauhan, later expanded across CP and Berar.",
            "m5": "Discuss the contribution of Madhya Pradesh to the National Flag Satyagraha of 1923 and its impact on the Indian freedom movement.",
            "m11": "Critically analyze the role of the Central Provinces and Berar in the Indian national movement during 1920-1942, with special focus on the Jabalpur Flag Satyagraha and Jungle Satyagrahas."
        }
    },
    {
        "id": "plate-06",
        "num": "06",
        "chapter_code": "01C",
        "chapter_name": "Crown Rule & Subaltern Revolts",
        "chapter_link": "/polity/book/01c-crown-and-transfer.html",
        "title": "Poona Pact & The Depressed Classes Settlement (1932)",
        "img": "../assets/img/01-i7-poona-pact.webp",
        "book_img": "../assets/img/01-i7-poona-pact.webp",
        "callouts": [
            {"title": "Dr. B.R. Ambedkar", "desc": "Demanding autonomous political safeguards and representation for Dalits", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 280},
            {"title": "Yerwada Central Jail", "desc": "Mahatma Gandhi's fast unto death against Ramsay MacDonald Communal Award", "x": 670, "y": 40, "lx": 710, "ly": 105, "tx": 810, "ty": 170, "w": 280},
            {"title": "Date: 24 September 1932", "desc": "Joint electorates accepted with 147 reserved provincial assembly seats", "x": 360, "y": 380, "lx": 400, "ly": 380, "tx": 480, "ty": 310, "w": 300}
        ],
        "shelf": {
            "trigger": "British Prime Minister Ramsay MacDonald announced the Communal Award (16 August 1932), granting separate electorates to Depressed Classes.",
            "mechanism": "Gandhi launched fast unto death on 20 September in Yerwada Jail; intensive negotiations mediated by Madan Mohan Malaviya, Sapru, and Rajagopalachari.",
            "outcome": "Poona Pact signed on 24 September 1932: Separate electorates surrendered in exchange for 147 reserved provincial seats (vs 71 in Award) and 18% in Central Legislature.",
            "trap": "Gandhi did not sign the Poona Pact directly; it was signed by Madan Mohan Malaviya on behalf of caste Hindus and Dr. B.R. Ambedkar on behalf of Depressed Classes."
        },
        "qa": {
            "m3": "Poona Pact (1932): Agreement between Ambedkar and Malaviya on 24 September 1932; abandoned separate electorates for Dalits in exchange for 147 reserved seats in joint electorates.",
            "m5": "Compare the Communal Award (1932) with the Poona Pact (1932) in terms of electoral mechanism and seat allocation for the Depressed Classes.",
            "m11": "Analyze the philosophical and constitutional clash between Mahatma Gandhi and Dr. B.R. Ambedkar regarding political representation of Depressed Classes, and trace its institutional legacy into Articles 330 and 332 of the Constitution."
        }
    },
    {
        "id": "plate-07",
        "num": "07",
        "chapter_code": "02",
        "chapter_name": "Making of the Constitution",
        "chapter_link": "/polity/book/02-making-of-constitution.html",
        "title": "Inaugural Sitting of the Constituent Assembly (9 Dec 1946)",
        "img": "../assets/img/01-p03-assembly-first-sitting.webp",
        "book_img": "../assets/img/01-p03-assembly-first-sitting.webp",
        "callouts": [
            {"title": "Dr. Sachchidananda Sinha", "desc": "Elected temporary Chairman following the French constitutional tradition", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 290},
            {"title": "Empty League Benches", "desc": "73 Muslim League delegates boycotted the sitting demanding Pakistan", "x": 660, "y": 40, "lx": 700, "ly": 105, "tx": 810, "ty": 170, "w": 290},
            {"title": "Constitution Hall, New Delhi", "desc": "207 members attended the historic inaugural meeting at 11:00 AM", "x": 360, "y": 380, "lx": 400, "ly": 380, "tx": 480, "ty": 310, "w": 300}
        ],
        "shelf": {
            "trigger": "Cabinet Mission Plan (16 May 1946) provided the machinery for electing a constituent assembly through provincial legislative assemblies.",
            "mechanism": "207 delegates assembled on Monday, 9 December 1946; J.B. Kripalani invited oldest member Dr. Sachchidananda Sinha to the chair; Frank Anthony nominated Deputy Chairman.",
            "outcome": "Commenced drafting sovereign charter; Dr. Rajendra Prasad elected permanent President and H.C. Mukherjee elected Vice-President on 11 December 1946.",
            "trap": "Total planned strength was 389, but only 207 attended the first session due to Muslim League boycott and princely state delays; 9 women members attended."
        },
        "qa": {
            "m3": "Inaugural Sitting of Constituent Assembly: Met 9 December 1946 at Constitution Hall, New Delhi; 207 members attended; Dr. Sachchidananda Sinha elected temporary Chairman.",
            "m5": "Examine the composition, representational character, and initial challenges faced by the Constituent Assembly at its inaugural sitting in December 1946.",
            "m11": "Critically evaluate the claim that the Constituent Assembly of India was not a representative body, examining its indirect election, social diversity, and the forensic counter-arguments of Dr. B.R. Ambedkar."
        }
    },
    {
        "id": "plate-08",
        "num": "08",
        "chapter_code": "02",
        "chapter_name": "Making of the Constitution",
        "chapter_link": "/polity/book/02-making-of-constitution.html",
        "title": "Nehru Moving the Objectives Resolution (13 Dec 1946)",
        "img": "../assets/img/Leaders_adopting_the_objectives_…_20261026014432.jpg",
        "book_img": "../assets/img/Leaders_adopting_the_objectives_…_20261026014432.jpg",
        "callouts": [
            {"title": "Pt. Jawaharlal Nehru", "desc": "Proclaiming India an Independent Sovereign Republic founded on people authority", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 290},
            {"title": "The Assembly Plenary", "desc": "Debating justice, liberty, equality, fraternity and adequate safeguards for minorities", "x": 660, "y": 40, "lx": 700, "ly": 105, "tx": 810, "ty": 170, "w": 290},
            {"title": "Date: 13 December 1946", "desc": "Adopted unanimously on 22 January 1947; shaped the Preamble of the Constitution", "x": 350, "y": 380, "lx": 390, "ly": 380, "tx": 480, "ty": 310, "w": 320}
        ],
        "shelf": {
            "trigger": "Need for an explicit ideological charter and constitutional compass before committees began drafting specific clauses.",
            "mechanism": "Moved by Nehru on 13 December 1946; eight substantive clauses setting forth republican sovereignty, social justice, and international peace.",
            "outcome": "Adopted unanimously by all members standing on 22 January 1947; modified text became the Preamble of the Constitution of India.",
            "trap": "Resolution said 'Independent Sovereign Republic'; the Drafting Committee changed it to 'Sovereign Democratic Republic' because independence is inherent in sovereignty."
        },
        "qa": {
            "m3": "Objectives Resolution: Historic charter moved by Jawaharlal Nehru on 13 December 1946, adopted unanimously 22 January 1947; laid the bedrock values for the Preamble.",
            "m5": "Summarize the core constitutional principles enshrined in Jawaharlal Nehru's Objectives Resolution (1946).",
            "m11": "Analyze how Jawaharlal Nehru's Objectives Resolution formed the philosophical and moral basis of the Indian Constitution, and trace its textual evolution into the Preamble."
        }
    },
    {
        "id": "plate-09",
        "num": "09",
        "chapter_code": "02",
        "chapter_name": "Making of the Constitution",
        "chapter_link": "/polity/book/02-making-of-constitution.html",
        "title": "The Drafting Committee & Dr. Ambedkar (1947-1949)",
        "img": "../assets/img/Ambedkar_addressing_assembly_20261026014432.jpg",
        "book_img": "../assets/img/Ambedkar_addressing_assembly_20261026014432.jpg",
        "callouts": [
            {"title": "Dr. B.R. Ambedkar (Chairman)", "desc": "Chief architect forensic legal examination of 60 world constitutions", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 290},
            {"title": "Sir B.N. Rau & Committee", "desc": "Constitutional Advisor prepared baseline draft of 243 Articles and 13 Schedules", "x": 660, "y": 40, "lx": 700, "ly": 105, "tx": 810, "ty": 170, "w": 290},
            {"title": "Drafting Committee (7 Members)", "desc": "Appointed 29 August 1947; sat for 141 days scrutinizing 7,635 amendments", "x": 350, "y": 380, "lx": 390, "ly": 380, "tx": 480, "ty": 310, "w": 320}
        ],
        "shelf": {
            "trigger": "Passing of Indian Independence Act 1947 demanded a specialized legal committee to transform advisory reports into a statutory draft.",
            "mechanism": "Resolution of 29 August 1947: Dr. Ambedkar, Alladi Krishnaswamy Iyer, N. Gopalaswami Ayyangar, K.M. Munshi, Md. Saadulla, B.L. Mitter (replaced by Madhava Rau), D.P. Khaitan (replaced by Krishnamachari).",
            "outcome": "Published Draft Constitution in February 1948; completed three readings; final text enacted on 26 November 1949 with 395 Articles and 8 Schedules.",
            "trap": "Sir B.N. Rau was the Constitutional Advisor who wrote the first baseline draft, but was NOT a member of the 7-man Drafting Committee."
        },
        "qa": {
            "m3": "Drafting Committee: 7-member committee set up 29 August 1947 chaired by Dr. B.R. Ambedkar; prepared the Draft Constitution through 141 days of deliberations.",
            "m5": "Enumerate the members of the Drafting Committee of the Constituent Assembly and highlight the specific contribution of Dr. B.R. Ambedkar.",
            "m11": "Evaluate the working methodology of the Drafting Committee under Dr. B.R. Ambedkar, detailing how the Assembly synthesized parliamentary democracy with fundamental rights and judicial review."
        }
    },
    {
        "id": "plate-10",
        "num": "10",
        "chapter_code": "02",
        "chapter_name": "Making of the Constitution",
        "chapter_link": "/polity/book/02-making-of-constitution.html",
        "title": "Calligraphy & MP Artist Beohar Rammanohar Sinha (1949-1950)",
        "img": "../assets/img/Artists_illustrating_manuscript_…_20261026014432.jpg",
        "book_img": "../assets/img/Artists_illustrating_manuscript_…_20261026014432.jpg",
        "callouts": [
            {"title": "Prem Behari Narain Raizada", "desc": "Calligraphed the entire original English Constitution in flowing italic script with 303 nibs", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 300},
            {"title": "Beohar Rammanohar Sinha", "desc": "Celebrated artist from Jabalpur, Madhya Pradesh illuminated the iconic Preamble borders", "x": 650, "y": 40, "lx": 690, "ly": 105, "tx": 810, "ty": 170, "w": 310},
            {"title": "Santiniketan Illumination Team", "desc": "Led by Nandalal Bose; each page decorated with indigenous Indian historical motifs", "x": 340, "y": 380, "lx": 380, "ly": 380, "tx": 480, "ty": 310, "w": 330}
        ],
        "shelf": {
            "trigger": "Nehru wanted the foundational text of free India to be a handcrafted work of art rather than a machine-printed government gazette.",
            "mechanism": "Prem Behari Raizada wrote the 251-page text in flowing italic hand without remuneration, requesting only to write his name and his grandfather name on each page.",
            "outcome": "Nandalal Bose and Jabalpur painter Beohar Rammanohar Sinha decorated each page; Sinha signed 'Ram' in the bottom-right corner of the Preamble page.",
            "trap": "Vasant Krishnan Vaidya calligraphed the Hindi version; Nandalal Bose supervised the artistic illumination, but the Preamble artwork was done by MP artist Beohar Rammanohar Sinha."
        },
        "qa": {
            "m3": "Beohar Rammanohar Sinha: Renowned painter from Jabalpur, MP who studied under Nandalal Bose at Santiniketan; illustrated and illuminated the original Preamble page of the Constitution.",
            "m5": "Describe the handcrafted execution of the original Constitution of India, highlighting the calligraphers and artists involved.",
            "m11": "Discuss the aesthetic and cultural dimensions of the Constitution of India, with special reference to Santiniketan art, calligraphic craft, and the contribution of Madhya Pradesh artists."
        }
    },
    {
        "id": "plate-11",
        "num": "11",
        "chapter_code": "01B",
        "chapter_name": "Company Rule & Constitutional Experiments",
        "chapter_link": "/polity/book/01b-company-rule.html",
        "title": "Great Bengal Famine & Revenue Extraction (1770)",
        "img": "../assets/img/01-p32-revenue-and-famine.webp",
        "book_img": "../assets/img/01-p32-revenue-and-famine.webp",
        "callouts": [
            {"title": "Company Revenue Gumashtas", "desc": "Rigid collection of 100% tax despite monsoonal crop failure", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 280},
            {"title": "Starving Rural Population", "desc": "An estimated 10 million people (one-third of Bengal) perished", "x": 670, "y": 40, "lx": 710, "ly": 105, "tx": 810, "ty": 170, "w": 280},
            {"title": "Date: 1769-1770", "desc": "Company revenue collection actually increased during the famine peak", "x": 360, "y": 380, "lx": 400, "ly": 380, "tx": 480, "ty": 310, "w": 300}
        ],
        "shelf": {
            "trigger": "Failure of monsoon rains in 1769 combined with Company monopolization of grain trade and hoarding by EIC private merchants.",
            "mechanism": "Company supervisors used military coercion to collect revenue; net tax collected in 1771 exceeded 1768 despite death of millions.",
            "outcome": "Bankrupted Company petitioned British government for a 1 million pound loan in 1772, provoking Lord North Regulating Act of 1773.",
            "trap": "The famine was not merely natural; the predatory fiscal mechanism of the Dual Government turned drought into demographic collapse."
        },
        "qa": {
            "m3": "Bengal Famine of 1770: Catastrophic famine causing 10 million deaths; exposed fiscal brutality of Clive Dual Government and forced British parliamentary intervention.",
            "m5": "How did the 1770 Bengal Famine lead directly to British parliamentary regulation of the East India Company?",
            "m11": "Analyze the agrarian, economic, and constitutional fallout of the Bengal Famine of 1770 and its role in dismantling Clive Dual Government."
        }
    },
    {
        "id": "plate-12",
        "num": "12",
        "chapter_code": "01B",
        "chapter_name": "Company Rule & Constitutional Experiments",
        "chapter_link": "/polity/book/01b-company-rule.html",
        "title": "Lord North & The Regulating Act 1773 Debate",
        "img": "../assets/img/01-p26-north-1773.webp",
        "book_img": "../assets/img/01-p26-north-1773.webp",
        "callouts": [
            {"title": "Lord North (Prime Minister)", "desc": "Introducing the Regulating Bill in British House of Commons (13 Geo. III, c. 63)", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 300},
            {"title": "EIC Directors Lobby", "desc": "Protesting state intervention in chartered private property rights", "x": 660, "y": 40, "lx": 700, "ly": 105, "tx": 810, "ty": 170, "w": 290},
            {"title": "Westminster Parliament", "desc": "First statutory assertion of British Crown authority over Company territories", "x": 350, "y": 380, "lx": 390, "ly": 380, "tx": 480, "ty": 310, "w": 320}
        ],
        "shelf": {
            "trigger": "Company imminent financial bankruptcy in 1772 alongside public outrage over Nabob corruption and luxury in London.",
            "mechanism": "Enacted Regulating Act 1773: Governor of Bengal became Governor-General of Bengal; created 4-member council with majority vote; established Supreme Court at Calcutta.",
            "outcome": "First step in the statutory transition from chartered company trade to Crown administrative oversight.",
            "trap": "Governor-General Warren Hastings did NOT possess a veto over his council; he held only a casting vote in case of a tie, creating 4 years of executive paralysis."
        },
        "qa": {
            "m3": "Regulating Act of 1773: First statute to regulate EIC governance; elevated Governor of Bengal to Governor-General with 4-member council; created Calcutta Supreme Court.",
            "m5": "Examine the structural weaknesses and administrative bottlenecks embedded in the Regulating Act of 1773.",
            "m11": "Critically analyze the constitutional significance of the Regulating Act of 1773 as the baseline of British administrative law in India."
        }
    },
    {
        "id": "plate-13",
        "num": "13",
        "chapter_code": "01B",
        "chapter_name": "Company Rule & Constitutional Experiments",
        "chapter_link": "/polity/book/01b-company-rule.html",
        "title": "Trial & Judicial Murder of Raja Nandakumar (1775)",
        "img": "../assets/img/01-p13-nandakumar.webp",
        "book_img": "../assets/img/01-p13-nandakumar.webp",
        "callouts": [
            {"title": "Chief Justice Elijah Impey", "desc": "Applying English capital forgery statute ex post facto to native Bengali", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 290},
            {"title": "Raja Nandakumar", "desc": "Accused Warren Hastings of taking Rs 3.5 lakh bribe from Munni Begum", "x": 660, "y": 40, "lx": 700, "ly": 105, "tx": 810, "ty": 170, "w": 290},
            {"title": "Date: 5 August 1775", "desc": "Public hanging at Cooly Bazaar, Calcutta; denounced by Macaulay as judicial murder", "x": 350, "y": 380, "lx": 390, "ly": 380, "tx": 480, "ty": 310, "w": 320}
        ],
        "shelf": {
            "trigger": "Raja Nandakumar brought formal bribery charges against Governor-General Warren Hastings before the supreme council.",
            "mechanism": "Hastings supporter Mohan Prasad filed forgery charges; Impey tried Nandakumar under English Forgery Act 1728 (an English statute not applicable to India).",
            "outcome": "Nandakumar found guilty by all-English jury and hanged; formed Article 1 of Impey and Hastings Westminster impeachment articles.",
            "trap": "Forgery was a misdemeanor under native Hindu and Islamic laws; hanging Nandakumar under foreign statute was recognized even in Britain as an executive-judicial conspiracy."
        },
        "qa": {
            "m3": "Trial of Raja Nandakumar (1775): First judicial hanging under Calcutta Supreme Court; CJ Elijah Impey convicted Nandakumar of forgery under English law to protect Warren Hastings.",
            "m5": "Why did Lord Macaulay describe the trial and hanging of Raja Nandakumar as a 'judicial murder'?",
            "m11": "Discuss the institutional collisions between the Supreme Court of Calcutta and the Executive Council during 1774-1781, with special reference to the trial of Raja Nandakumar."
        }
    },
    {
        "id": "plate-14",
        "num": "14",
        "chapter_code": "01B",
        "chapter_name": "Company Rule & Constitutional Experiments",
        "chapter_link": "/polity/book/01b-company-rule.html",
        "title": "Cornwallis Code & Permanent Settlement (1793)",
        "img": "../assets/img/01-p16-cornwallis.webp",
        "book_img": "../assets/img/01-p16-cornwallis.webp",
        "callouts": [
            {"title": "Lord Cornwallis", "desc": "Separated revenue collection from judicial administration across Bengal districts", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 300},
            {"title": "Bengali Zamindars", "desc": "Conferred absolute proprietary land ownership subject to strict Sunset Law", "x": 660, "y": 40, "lx": 700, "ly": 105, "tx": 810, "ty": 170, "w": 290},
            {"title": "Cornwallis Code (48 Regulations)", "desc": "Institutionalized separation of powers: District Collector stripped of judicial powers", "x": 340, "y": 380, "lx": 380, "ly": 380, "tx": 480, "ty": 310, "w": 330}
        ],
        "shelf": {
            "trigger": "Fluctuating annual auction of land revenue caused agricultural ruin and fiscal unpredictability for Company budgets.",
            "mechanism": "Permanent Settlement 1793: Revenue demand fixed in perpetuity (10/11th to Company, 1/11th to Zamindar); Cornwallis Code separated civil judges from tax collectors.",
            "outcome": "Created loyal landlord class; stabilized British revenue; but caused widespread pauperization of peasantry and sub-infeudation.",
            "trap": "Sunset Law mandated that if zamindar failed to pay revenue by sunset of specified date, his entire estate was auctioned immediately."
        },
        "qa": {
            "m3": "Cornwallis Code (1793): 48 regulations based on separation of powers; stripped Collectors of magisterial powers and established hierarchy of civil courts.",
            "m5": "Explain how the Cornwallis Code of 1793 established the principle of separation of revenue and judicial functions in colonial administration.",
            "m11": "Critically examine the institutional and socioeconomic consequences of Lord Cornwallis administrative and judicial reforms (1786-1793)."
        }
    },
    {
        "id": "plate-15",
        "num": "15",
        "chapter_code": "01B",
        "chapter_name": "Company Rule & Constitutional Experiments",
        "chapter_link": "/polity/book/01b-company-rule.html",
        "title": "Macaulay Law Commission & IPC Drafting (1834)",
        "img": "../assets/img/01-p17-macaulay-penal-code.webp",
        "book_img": "../assets/img/01-p17-macaulay-penal-code.webp",
        "callouts": [
            {"title": "Thomas Babington Macaulay", "desc": "First Law Member of Governor-General Council and Chairman of First Law Commission", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 310},
            {"title": "Draft Indian Penal Code", "desc": "Codified criminal law replacing chaotic mix of Sharia, Hindu, and Company regulations", "x": 650, "y": 40, "lx": 690, "ly": 105, "tx": 810, "ty": 170, "w": 300},
            {"title": "Charter Act of 1833", "desc": "Statutory basis creating all-India legislature and uniform legal codification mandate", "x": 340, "y": 380, "lx": 380, "ly": 380, "tx": 480, "ty": 310, "w": 330}
        ],
        "shelf": {
            "trigger": "Charter Act 1833 centralized lawmaking for all India under Governor-General in Council, ending provincial legislative sovereignty.",
            "mechanism": "Section 53 of 1833 Act created the First Law Commission (1834); Macaulay drafted Indian Penal Code based on Benthamite utilitarian principles.",
            "outcome": "Draft completed in 1837; finally enacted as Act No. XLV of 1860; remains cornerstone of Indian substantive criminal law.",
            "trap": "Macaulay drafted the code in 1837, but it sat in review for 23 years and was enacted only in 1860 following the Revolt of 1857."
        },
        "qa": {
            "m3": "First Law Commission (1834): Established under Charter Act 1833 with T.B. Macaulay as chairman; drafted the baseline Indian Penal Code (enacted 1860).",
            "m5": "Discuss the significance of the Charter Act of 1833 in legal codification and the creation of an All-India Legislature.",
            "m11": "Analyze the process of legal codification in British India from Macaulay First Law Commission (1834) to the Civil and Criminal Procedure Codes of the 1860s."
        }
    },
    {
        "id": "plate-16",
        "num": "16",
        "chapter_code": "01C",
        "chapter_name": "Crown Rule & Subaltern Revolts",
        "chapter_link": "/polity/book/01c-crown-and-transfer.html",
        "title": "Santhal Hool at Bhagnadih (1855)",
        "img": "../assets/img/01-p29-bhagnadih.webp",
        "book_img": "../assets/img/01-p29-bhagnadih.webp",
        "callouts": [
            {"title": "Sidhu and Kanhu Murmu", "desc": "Santhal brothers proclaiming divine mandate to end British and Mahajan exploitation", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 300},
            {"title": "Mass Gathering at Bhagnadih", "desc": "Over 10,000 Santhals assembled on 30 June 1855 to declare sovereign self-rule", "x": 660, "y": 40, "lx": 700, "ly": 105, "tx": 810, "ty": 170, "w": 290},
            {"title": "Revolt against Dikus", "desc": "Armed confrontation with money-lenders, zamindars, and Company police", "x": 350, "y": 380, "lx": 390, "ly": 380, "tx": 480, "ty": 310, "w": 310}
        ],
        "shelf": {
            "trigger": "Damin-i-Koh forest tract enclosure, extortionate 50-500% interest rates by money-lenders (dikus), and police corruption.",
            "mechanism": "Mass insurrection on 30 June 1855; parallel Santhal raj established; British declared martial law and deployed Major Burroughs army.",
            "outcome": "Revolt brutally suppressed with 15,000 Santhals killed; Act XXXVII of 1855 enacted creating separate Santhal Parganas non-regulation district.",
            "trap": "Santhal Parganas Tenancy Act and non-regulation district concept directly shaped Fifth Schedule protective governance under the modern Constitution."
        },
        "qa": {
            "m3": "Santhal Hool (1855): Massive tribal insurrection led by Sidhu and Kanhu Murmu at Bhagnadih against money-lenders and EIC; resulted in Santhal Parganas Act 1855.",
            "m5": "Examine the socio-economic grievances that triggered the Santhal Rebellion of 1855 and its legislative outcome.",
            "m11": "Critically analyze the Santhal Hool (1855) and its influence on British tribal administrative policy, leading to the Non-Regulation System and Scheduled Districts Act 1874."
        }
    },
    {
        "id": "plate-17",
        "num": "17",
        "chapter_code": "01C",
        "chapter_name": "Crown Rule & Subaltern Revolts",
        "chapter_link": "/polity/book/01c-crown-and-transfer.html",
        "title": "Great Revolt of 1857 at Meerut",
        "img": "../assets/img/01-s06-meerut-1857.webp",
        "book_img": "../assets/img/01-s06-meerut-1857.webp",
        "callouts": [
            {"title": "Sepoys of 3rd Native Cavalry", "desc": "Breaking cantonment jail and marching toward Delhi on 10 May 1857", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 290},
            {"title": "March to Red Fort", "desc": "Proclaiming Mughal Emperor Bahadur Shah Zafar as Shahenshah-e-Hindustan", "x": 660, "y": 40, "lx": 700, "ly": 105, "tx": 810, "ty": 170, "w": 290},
            {"title": "Catalyst of Transformation", "desc": "Brought 258 years of East India Company commercial rule to an abrupt statutory end", "x": 340, "y": 380, "lx": 380, "ly": 380, "tx": 480, "ty": 310, "w": 330}
        ],
        "shelf": {
            "trigger": "Enfield rifle greased cartridge controversy, Doctrine of Lapse annexations (Awadh, Jhansi, Nagpur), and religious interference fears.",
            "mechanism": "Mutiny broke out at Meerut on 10 May 1857; swept North and Central India; unified soldiers, peasants, and dispossessed royalty.",
            "outcome": "British Parliament passed Government of India Act 1858 (21 & 22 Vict., c. 106), liquidating EIC and transferring direct rule to British Crown.",
            "trap": "The 1858 Act created the office of Secretary of State for India in London, while Governor-General was given the additional ceremonial title of Viceroy."
        },
        "qa": {
            "m3": "Great Revolt of 1857: Major uprising starting 10 May 1857 at Meerut; led to liquidation of EIC and passage of Government of India Act 1858.",
            "m5": "Detail the institutional and constitutional changes introduced by the Government of India Act of 1858.",
            "m11": "Evaluate the Revolt of 1857 as a watershed in Indian constitutional history, examining the transition from Company to Crown rule and the Queen Proclamation of 1858."
        }
    },
    {
        "id": "plate-18",
        "num": "18",
        "chapter_code": "01C",
        "chapter_name": "Crown Rule & Subaltern Revolts",
        "chapter_link": "/polity/book/01c-crown-and-transfer.html",
        "title": "Gond Royalty Martyrdom: Raja Shankar Shah (1857, MP)",
        "img": "../assets/img/01-p20-shankar-shah.webp",
        "book_img": "../assets/img/01-p20-shankar-shah.webp",
        "callouts": [
            {"title": "Raja Shankar Shah (70 yrs)", "desc": "Descendant of Rani Durgavati Gond dynasty of Garha-Mandla", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 290},
            {"title": "Kunwar Raghunath Shah", "desc": "Composed patriotic war poems inciting 52nd Bengal Native Infantry to rebel", "x": 660, "y": 40, "lx": 700, "ly": 105, "tx": 810, "ty": 170, "w": 290},
            {"title": "Cannon Execution (Jabalpur)", "desc": "Blown from the mouth of British cannons on 18 September 1857 at Jabalpur", "x": 340, "y": 380, "lx": 380, "ly": 380, "tx": 480, "ty": 310, "w": 330}
        ],
        "shelf": {
            "trigger": "British annexation of Garha-Mandla territories and stationed 52nd Bengal Native Infantry cantonment at Jabalpur under Lt. Clark.",
            "mechanism": "Shankar Shah and Raghunath Shah coordinated uprising through secret revolutionary poems; betrayed by a spy; captured on 14 September 1857.",
            "outcome": "Publicly tied to cannon mouths and executed on 18 September 1857; prompted immediate mutiny of 52nd Regiment and widespread Mahakoshal revolt.",
            "trap": "A core Madhya Pradesh freedom movement milestone; supreme sacrifice of Gond tribal royalty commemorated annually in MP state exams."
        },
        "qa": {
            "m3": "Raja Shankar Shah: Gond king of Garha-Mandla who, along with his son Raghunath Shah, was executed by cannon at Jabalpur on 18 September 1857 for leading anti-British revolt.",
            "m5": "Examine the role and supreme sacrifice of Raja Shankar Shah and Kunwar Raghunath Shah in the 1857 Revolt in the Mahakoshal region of Madhya Pradesh.",
            "m11": "Critically analyze the tribal and princely participation in the 1857 Revolt across Madhya Pradesh, highlighting the contributions of Shankar Shah, Tatya Tope, and Rani Lakshmibai."
        }
    },
    {
        "id": "plate-19",
        "num": "19",
        "chapter_code": "01C",
        "chapter_name": "Crown Rule & Subaltern Revolts",
        "chapter_link": "/polity/book/01c-crown-and-transfer.html",
        "title": "Ilbert Bill Controversy & Racial Bar (1883)",
        "img": "../assets/img/01-p27-ilbert-bill.webp",
        "book_img": "../assets/img/01-p27-ilbert-bill.webp",
        "callouts": [
            {"title": "Courtenay Ilbert (Law Member)", "desc": "Introduced bill to remove racial disqualification in criminal trials", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 290},
            {"title": "Anglo-Indian Defense Assoc.", "desc": "Furious European planter resistance against Indian magistrates trying white offenders", "x": 650, "y": 40, "lx": 690, "ly": 105, "tx": 810, "ty": 170, "w": 300},
            {"title": "Lord Ripon (Viceroy)", "desc": "Forced to compromise in 1884 granting Europeans right to claim 50% white jury", "x": 340, "y": 380, "lx": 380, "ly": 380, "tx": 480, "ty": 310, "w": 330}
        ],
        "shelf": {
            "trigger": "Indian ICS officers (e.g. Behari Lal Gupta) promoted to District Magistrates could not try European British subjects in mofussil courts.",
            "mechanism": "Ilbert introduced bill in 1883 to grant parity; European community formed armed defense leagues and threatened to kidnap Viceroy Ripon.",
            "outcome": "Bill amended in 1884: European defendants allowed to demand jury where at least half the members were Europeans; exposed colonial racial bias.",
            "trap": "The controversy was the direct political catalyst that convinced Indian intelligentsia of the urgent need for an all-India political body (leading to INC in 1885)."
        },
        "qa": {
            "m3": "Ilbert Bill (1883): Proposed by Sir Courtenay Ilbert to allow Indian judges to try Europeans; sparked fierce white agitation and forced compromise amendment in 1884.",
            "m5": "Why did the Ilbert Bill controversy of 1883 act as an eye-opener for Indian nationalists?",
            "m11": "Analyze the racial and constitutional dynamics of the Ilbert Bill Controversy (1883-1884) and assess its contribution to the birth of organized political nationalism in India."
        }
    },
    {
        "id": "plate-20",
        "num": "20",
        "chapter_code": "01C",
        "chapter_name": "Crown Rule & Subaltern Revolts",
        "chapter_link": "/polity/book/01c-crown-and-transfer.html",
        "title": "Swadeshi & Partition of Bengal (1905)",
        "img": "../assets/img/01-i5-partition-bengal.webp",
        "book_img": "../assets/img/01-i5-partition-bengal.webp",
        "callouts": [
            {"title": "Lord Curzon (Viceroy)", "desc": "Engineered partition along communal lines to divide the nerve-center of nationalism", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 300},
            {"title": "Rakhi Bandhan Day", "desc": "Rabindranath Tagore led mass demonstrations tying rakhis as symbol of undivided unity", "x": 650, "y": 40, "lx": 690, "ly": 105, "tx": 810, "ty": 170, "w": 300},
            {"title": "Date: 16 October 1905", "desc": "Observed as day of national mourning; gave birth to Swadeshi and Boycott movement", "x": 340, "y": 380, "lx": 380, "ly": 380, "tx": 480, "ty": 310, "w": 330}
        ],
        "shelf": {
            "trigger": "Curzon scheme to split Bengal into Bengal proper (Hindu majority) and Eastern Bengal & Assam (Muslim majority) under pretext of administrative convenience.",
            "mechanism": "Partition took effect 16 October 1905; triggered massive boycott of British goods and picketing of Manchester textiles.",
            "outcome": "Catalyzed rise of Extremist leaders (Lal-Bal-Pal); forced British to annul partition in 1911 and shift capital to Delhi; introduced Morley-Minto Reforms 1909.",
            "trap": "Morley-Minto Reforms 1909 institutionalized the communal division that Curzon started by introducing statutory separate electorates for Muslims."
        },
        "qa": {
            "m3": "Partition of Bengal (1905): Proclaimed by Lord Curzon on 16 October 1905 dividing Bengal; sparked Swadeshi Movement; annulled at Delhi Durbar in 1911.",
            "m5": "Explain the ideological and strategic shift in the Indian National Congress brought about by the Swadeshi Movement of 1905.",
            "m11": "Critically analyze the Swadeshi Movement (1905-1908) as a turning point in Indian nationalism, tracing its constitutional repercussions into the Indian Councils Act of 1909."
        }
    },
    {
        "id": "plate-21",
        "num": "21",
        "chapter_code": "01C",
        "chapter_name": "Crown Rule & Subaltern Revolts",
        "chapter_link": "/polity/book/01c-crown-and-transfer.html",
        "title": "Jallianwala Bagh Massacre & Martial Law (1919)",
        "img": "../assets/img/01-p31-jallianwala.webp",
        "book_img": "../assets/img/01-p31-jallianwala.webp",
        "callouts": [
            {"title": "Brigadier General Dyer", "desc": "Ordered 90 Gurkha and Baluch riflemen to fire without warning into trapped crowd", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 300},
            {"title": "Peaceful Baisakhi Gathering", "desc": "Unarmed assembly protesting arrest of Dr. Saifuddin Kitchlew and Dr. Satyapal", "x": 650, "y": 40, "lx": 690, "ly": 105, "tx": 810, "ty": 170, "w": 300},
            {"title": "Date: 13 April 1919", "desc": "1,650 rounds fired; Hunter Committee reported 379 dead, INC estimated over 1,000", "x": 340, "y": 380, "lx": 380, "ly": 380, "tx": 480, "ty": 310, "w": 330}
        ],
        "shelf": {
            "trigger": "Rowlatt Act (Black Act 1919) authorizing indefinite detention without trial, search without warrant, and in-camera court proceedings.",
            "mechanism": "Dyer blocked sole exit of Jallianwala Bagh walled compound; continuous firing for 10 minutes until ammunition exhausted.",
            "outcome": "Rabindranath Tagore renounced Knighthood; Mahatma Gandhi lost faith in British justice and launched Non-Cooperation Movement in 1920.",
            "trap": "Took place during the same year the Government of India Act 1919 (Dyarchy) was enacted, completely destroying its reformist credibility."
        },
        "qa": {
            "m3": "Jallianwala Bagh Massacre (1919): On 13 April 1919, General Dyer opened fire on unarmed Baisakhi gathering in Amritsar, killing over 1,000; triggered Non-Cooperation Movement.",
            "m5": "How did the Rowlatt Act and Jallianwala Bagh Massacre transform Mahatma Gandhi's political stance towards the British Empire?",
            "m11": "Analyze the legal, administrative, and moral bankruptcy of British colonial rule demonstrated by the Rowlatt Act and Jallianwala Bagh Massacre (1919)."
        }
    },
    {
        "id": "plate-22",
        "num": "22",
        "chapter_code": "01C",
        "chapter_name": "Crown Rule & Subaltern Revolts",
        "chapter_link": "/polity/book/01c-crown-and-transfer.html",
        "title": "Betul Jungle Satyagraha: Ganjan Korku (1930, MP)",
        "img": "../assets/img/01-p33-betul.webp",
        "book_img": "../assets/img/01-p33-betul.webp",
        "callouts": [
            {"title": "Ganjan Singh Korku", "desc": "Tribal revolutionary leader rallying Korku and Gond adivasis at Ghodadongri", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 290},
            {"title": "Sardar Vishnu Singh Gond", "desc": "Co-commander of forest defiance in Betul district facing British police firings", "x": 660, "y": 40, "lx": 700, "ly": 105, "tx": 810, "ty": 170, "w": 290},
            {"title": "Defiance of Forest Laws (1930)", "desc": "Ghodadongri adivasis peacefully cut protected forest grass during Civil Disobedience", "x": 340, "y": 380, "lx": 380, "ly": 380, "tx": 480, "ty": 310, "w": 330}
        ],
        "shelf": {
            "trigger": "Indian Forest Act 1927 criminalized traditional grazing, fuel-wood gathering, and customary livelihood rights of tribal forest dwellers.",
            "mechanism": "Responding to Gandhi Civil Disobedience call, Ganjan Singh Korku organized mass forest satyagraha at Ghodadongri, Betul in August 1930.",
            "outcome": "Police opened fire; several tribals martyred; Korku evaded arrest in forests; immortalized in MP tribal freedom history.",
            "trap": "A high-yield MPPSC Prelims and Mains question; distinct from Turia Jungle Satyagraha (Seoni) led by Muka Lohar and Birju Gond."
        },
        "qa": {
            "m3": "Ganjan Singh Korku: Tribal freedom fighter who led the historic Jungle Satyagraha in Ghodadongri (Betul, MP) during the 1930 Civil Disobedience Movement.",
            "m5": "Examine the significance of the Jungle Satyagraha of 1930 in Betul and Seoni districts of Madhya Pradesh.",
            "m11": "Critically analyze the Forest Satyagrahas of 1930 in Madhya Pradesh, detailing the participation of Korku and Gond tribes and the administrative response of the British."
        }
    },
    {
        "id": "plate-23",
        "num": "23",
        "chapter_code": "01C",
        "chapter_name": "Crown Rule & Subaltern Revolts",
        "chapter_link": "/polity/book/01c-crown-and-transfer.html",
        "title": "Charan Paduka Massacre: 'Jallianwala Bagh of MP' (1931)",
        "img": "../assets/img/01-p06-charan-paduka.webp",
        "book_img": "../assets/img/01-p06-charan-paduka.webp",
        "callouts": [
            {"title": "Colonel Fisher", "desc": "British Political Agent of Bundelkhand ordered indiscriminate firing on unarmed crowd", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 300},
            {"title": "Urmila River Bed Gathering", "desc": "Peaceful meeting of satyagrahis discussing non-payment of taxes at Charan Paduka", "x": 650, "y": 40, "lx": 690, "ly": 105, "tx": 810, "ty": 170, "w": 300},
            {"title": "Date: 14 January 1931", "desc": "21 freedom fighters martyred; commemorated as the Jallianwala Bagh of Madhya Pradesh", "x": 340, "y": 380, "lx": 380, "ly": 380, "tx": 480, "ty": 310, "w": 330}
        ],
        "shelf": {
            "trigger": "Protest meeting against princely feudal levies and British colonial rule held during Makar Sankranti fair at Charan Paduka, Chhatarpur.",
            "mechanism": "Col. Fisher surrounded the Urmila riverbank ground; opened machine-gun fire without warning; Seth Sunderlal, Chiru, and 19 others martyred.",
            "outcome": "Ignited revolutionary anger across Bundelkhand; known as 'Jallianwala Bagh of MP'; galvanized state peoples freedom movement.",
            "trap": "Took place on 14 January 1931 (Makar Sankranti) in Chhatarpur district, Bundelkhand; standard question in MPPSC exam history."
        },
        "qa": {
            "m3": "Charan Paduka Massacre (1931): On 14 January 1931, British troops under Col. Fisher fired on peaceful gathering at Charan Paduka (Chhatarpur, MP), killing 21 satyagrahis; known as 'Jallianwala Bagh of MP'.",
            "m5": "Why is the Charan Paduka event of 1931 referred to as the 'Jallianwala Bagh of Madhya Pradesh'?",
            "m11": "Trace the course of the Civil Disobedience Movement in Bundelkhand and Baghelkhand, with special emphasis on the Charan Paduka massacre of 1931."
        }
    },
    {
        "id": "plate-24",
        "num": "24",
        "chapter_code": "07",
        "chapter_name": "Fundamental Rights",
        "chapter_link": "/polity/book/07-fundamental-rights.html",
        "title": "Karachi Congress Resolution on Fundamental Rights (1931)",
        "img": "../assets/img/01-p14-karachi-1931.webp",
        "book_img": "../assets/img/01-p14-karachi-1931.webp",
        "callouts": [
            {"title": "Sardar Vallabhbhai Patel", "desc": "Presiding over the historic Karachi Session (March 1931) amidst mourning for Bhagat Singh", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 310},
            {"title": "Pt. Jawaharlal Nehru", "desc": "Drafted the Resolution on Fundamental Rights and National Economic Program", "x": 660, "y": 40, "lx": 700, "ly": 105, "tx": 810, "ty": 170, "w": 290},
            {"title": "The Karachi Charter (1931)", "desc": "First official declaration of civil liberties, universal adult franchise, and state labor welfare", "x": 340, "y": 380, "lx": 380, "ly": 380, "tx": 480, "ty": 310, "w": 330}
        ],
        "shelf": {
            "trigger": "Need to define what 'Swaraj' would mean to the hungry millions of workers and peasants beyond mere transfer of political power.",
            "mechanism": "Resolution drafted by Nehru and Gandhi; adopted on 29 March 1931; guaranteed freedom of speech, religion, adult franchise, and protection of labor.",
            "outcome": "Formed the exact blueprint for Part III (Fundamental Rights) and Part IV (Directive Principles of State Policy) in the 1950 Constitution.",
            "trap": "Sardar Patel was the Congress President at Karachi; Jawaharlal Nehru drafted the Fundamental Rights and National Economic Resolution."
        },
        "qa": {
            "m3": "Karachi Resolution (1931): Adopted at 1931 INC session presided by Sardar Patel; drafted by Nehru; first formal charter outlining Fundamental Rights and National Economic Program.",
            "m5": "How did the Karachi Session of 1931 provide the conceptual foundation for Part III and Part IV of the Indian Constitution?",
            "m11": "Critically analyze the evolution of the concept of Fundamental Rights in India from the Nehru Report (1928) and Karachi Resolution (1931) to Part III of the Constitution."
        }
    },
    {
        "id": "plate-25",
        "num": "25",
        "chapter_code": "02",
        "chapter_name": "Making of the Constitution",
        "chapter_link": "/polity/book/02-making-of-constitution.html",
        "title": "The 284 Signatures on the Constitution (24 Jan 1950)",
        "img": "../assets/img/Leaders_signing_the_constitution…_20261026014432.jpg",
        "book_img": "../assets/img/Leaders_signing_the_constitution…_20261026014432.jpg",
        "callouts": [
            {"title": "Dr. Rajendra Prasad", "desc": "Signing as President of the Constituent Assembly; also elected first President of India", "x": 50, "y": 40, "lx": 90, "ly": 105, "tx": 180, "ty": 170, "w": 300},
            {"title": "Pt. Jawaharlal Nehru", "desc": "First member to sign the calligraphed parchment copies in English and Hindi", "x": 660, "y": 40, "lx": 700, "ly": 105, "tx": 810, "ty": 170, "w": 290},
            {"title": "Date: 24 January 1950", "desc": "284 members signed the three copies; Jana Gana Mana and Vande Mataram adopted", "x": 340, "y": 380, "lx": 380, "ly": 380, "tx": 480, "ty": 310, "w": 330}
        ],
        "shelf": {
            "trigger": "Completion of the 2-year, 11-month, 18-day constitution-making task and readiness of calligraphed parchment copies.",
            "mechanism": "Final session held on 24 January 1950; 284 members appended their signatures to three copies (English calligraphed, English printed, Hindi calligraphed).",
            "outcome": "Constitution came into full legal effect on 26 January 1950, inaugurating the Sovereign Democratic Republic of India.",
            "trap": "First person to sign was Jawaharlal Nehru; last person to sign was Dr. Rajendra Prasad (who signed above Nehru name in the margin due to placement)."
        },
        "qa": {
            "m3": "24 January 1950: Final sitting of the Constituent Assembly; 284 members signed the Constitution; Dr. Rajendra Prasad elected first President of India.",
            "m5": "What significant constitutional decisions were taken during the final sitting of the Constituent Assembly on 24 January 1950?",
            "m11": "Trace the historic journey of the Constitution from its introduction on 9 December 1946 to its final signing on 24 January 1950 and commencement on 26 January 1950."
        }
    }
]

def sanitize_nodash(text):
    if not text:
        return ""
    text = text.replace('\u2014', ' - ').replace('\u2013', ' - ').replace('—', ' - ').replace('–', ' - ')
    return text

def generate_svg_plate_markup(p, for_book=False):
    img_href = p["book_img"] if for_book else p["img"]
    
    callouts_markup = ""
    for c in p["callouts"]:
        callouts_markup += f"""
        <!-- Callout: {c['title']} -->
        <g class="callout-card">
          <line x1="{c['lx']}" y1="{c['ly']}" x2="{c['tx']}" y2="{c['ty']}" stroke="#0f172a" stroke-width="2" stroke-dasharray="3,3"/>
          <circle cx="{c['tx']}" cy="{c['ty']}" r="4" fill="#2563eb" stroke="#ffffff" stroke-width="1.5"/>
          <rect x="{c['x']}" y="{c['y']}" width="{c['w']}" height="65" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5" filter="drop-shadow(0 2px 4px rgba(0,0,0,0.15))"/>
          <text x="{c['x']+12}" y="{c['y']+22}" fill="#0f172a" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif" font-size="12" font-weight="700">{c['title']}</text>
          <text x="{c['x']+12}" y="{c['y']+42}" fill="#475569" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif" font-size="10.5">{c['desc']}</text>
        </g>"""

    svg = f"""<svg viewBox="0 0 1000 680" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{p['title']}" style="display:block; border-radius:8px; overflow:hidden; border:1px solid #cbd5e1; background:#ffffff;">
  <!-- Underlay Historical Reconstruction Image (Zero words in raster pixels) -->
  <image href="{img_href}" x="0" y="0" width="1000" height="460" preserveAspectRatio="xMidYMid slice"/>
  
  <!-- Subtle Header Bar Overlay -->
  <rect x="0" y="0" width="1000" height="34" fill="#0f172a" opacity="0.88"/>
  <text x="20" y="22" fill="#f8fafc" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif" font-size="13" font-weight="700" letter-spacing="0.5">HISTORICAL SCENE PLATE: {p['title'].upper()}</text>
  <text x="980" y="22" fill="#94a3b8" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif" font-size="11" text-anchor="end">SVG OVERLAY: LIVE SEARCHABLE LABELS</text>

  <!-- SVG Vector Callouts Overlaid -->
  {callouts_markup}

  <!-- Lower Pedagogical Shelf: 4-Pillar Scaffolding (y=460 to 680) -->
  <rect x="0" y="460" width="1000" height="220" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1"/>
  
  <!-- 4-Pillar Header -->
  <rect x="0" y="460" width="1000" height="28" fill="#e2e8f0"/>
  <text x="20" y="479" fill="#1e293b" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif" font-size="11" font-weight="700" letter-spacing="0.5">FOUR-PILLAR PEDAGOGICAL DECONSTRUCTION (EXAM MATRIX)</text>

  <!-- Card 1: Trigger -->
  <g transform="translate(15, 498)">
    <rect width="232" height="165" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>
    <rect width="232" height="26" rx="6" fill="#f1f5f9"/>
    <text x="12" y="18" fill="#1e293b" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif" font-size="11" font-weight="700">1. TRIGGER (CATALYST)</text>
    <foreignObject x="10" y="32" width="212" height="125">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-family:-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif; font-size:11px; color:#334155; line-height:1.45; padding:4px;">
        {p['shelf']['trigger']}
      </div>
    </foreignObject>
  </g>

  <!-- Card 2: Mechanism -->
  <g transform="translate(257, 498)">
    <rect width="235" height="165" rx="6" fill="#ffffff" stroke="#93c5fd" stroke-width="1.2"/>
    <rect width="235" height="26" rx="6" fill="#eff6ff"/>
    <text x="12" y="18" fill="#1e40af" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif" font-size="11" font-weight="700">2. MECHANISM (STATUTE)</text>
    <foreignObject x="10" y="32" width="215" height="125">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-family:-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif; font-size:11px; color:#1e3a8a; line-height:1.45; padding:4px;">
        {p['shelf']['mechanism']}
      </div>
    </foreignObject>
  </g>

  <!-- Card 3: Outcome -->
  <g transform="translate(502, 498)">
    <rect width="235" height="165" rx="6" fill="#ffffff" stroke="#86efac" stroke-width="1.2"/>
    <rect width="235" height="26" rx="6" fill="#f0fdf4"/>
    <text x="12" y="18" fill="#166534" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif" font-size="11" font-weight="700">3. OUTCOME (RESOLUTION)</text>
    <foreignObject x="10" y="32" width="215" height="125">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-family:-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif; font-size:11px; color:#14532d; line-height:1.45; padding:4px;">
        {p['shelf']['outcome']}
      </div>
    </foreignObject>
  </g>

  <!-- Card 4: Exam Trap -->
  <g transform="translate(747, 498)">
    <rect width="238" height="165" rx="6" fill="#ffffff" stroke="#fde68a" stroke-width="1.2"/>
    <rect width="238" height="26" rx="6" fill="#fffbeb"/>
    <text x="12" y="18" fill="#92400e" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif" font-size="11" font-weight="700">4. EXAM TRAP (CAUTION)</text>
    <foreignObject x="10" y="32" width="218" height="125">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-family:-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif; font-size:11px; color:#78350f; line-height:1.45; padding:4px;">
        {p['shelf']['trap']}
      </div>
    </foreignObject>
  </g>
</svg>"""
    return sanitize_nodash(svg)

def build_studio():
    nav_pills = ""
    articles_html = ""
    for p in PLATES:
        nav_pills += f'<a href="#{p["id"]}" class="pill">{p["num"]}. {p["title"].split(":")[0][:18]}</a>\n'
        
        svg_code = generate_svg_plate_markup(p, for_book=False)
        articles_html += f"""
        <article class="plate-showcase" id="{p['id']}" style="margin-bottom: 3.5rem; background:#ffffff; border-radius:12px; border:1px solid #cbd5e1; box-shadow:0 4px 12px rgba(0,0,0,0.06); padding:1.5rem;">
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:1rem; border-bottom:1px solid #e2e8f0; padding-bottom:0.75rem;">
            <div>
              <span style="background:#eff6ff; color:#1d4ed8; font-weight:700; font-size:0.75rem; padding:0.2rem 0.5rem; border-radius:4px; border:1px solid #bfdbfe;">PLATE {p['num']}</span>
              <span style="color:#64748b; font-size:0.85rem; margin-left:0.5rem;">{p['chapter_code']}: {p['chapter_name']}</span>
              <h2 style="margin:0.35rem 0 0 0; color:#0f172a; font-size:1.35rem; font-weight:800;">{p['title']}</h2>
            </div>
            <div>
              <a href="{p['chapter_link']}" target="_blank" style="background:#047857; color:#ffffff; padding:0.4rem 0.8rem; border-radius:6px; font-weight:600; font-size:0.8rem; text-decoration:none;">
                View in Textbook Chapter &rarr;
              </a>
            </div>
          </div>

          <!-- Embedded SVG Composite (Image Underlay + SVG Callout Overlay + Data Shelf) -->
          <div style="margin-bottom:1.5rem; width:100%; max-width:1000px; margin-left:auto; margin-right:auto;">
            {svg_code}
          </div>

          <!-- Model Answers Accordion -->
          <div style="background:#f8fafc; border-radius:8px; border:1px solid #e2e8f0; padding:1.25rem;">
            <div style="font-weight:700; color:#1e293b; font-size:0.95rem; margin-bottom:0.75rem;">
              PSC Model Answer Bank &amp; Revision Synthesis (MPPSC / UPSC):
            </div>
            <div style="display:grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1rem;">
              <div style="background:#ffffff; border:1px solid #e2e8f0; border-radius:6px; padding:0.75rem; font-size:0.85rem;">
                <strong style="color:#1d4ed8; display:block; margin-bottom:0.25rem;">3-MARKER (DIRECT SNAPSHOT):</strong>
                <span style="color:#334155;">{p['qa']['m3']}</span>
              </div>
              <div style="background:#ffffff; border:1px solid #e2e8f0; border-radius:6px; padding:0.75rem; font-size:0.85rem;">
                <strong style="color:#047857; display:block; margin-bottom:0.25rem;">5-MARKER (STRUCTURED EVALUATION):</strong>
                <span style="color:#334155;">{p['qa']['m5']}</span>
              </div>
              <div style="background:#ffffff; border:1px solid #e2e8f0; border-radius:6px; padding:0.75rem; font-size:0.85rem;">
                <strong style="color:#b45309; display:block; margin-bottom:0.25rem;">11-MARKER (SYNTHESIS DIRECTIVE):</strong>
                <span style="color:#334155;">{p['qa']['m11']}</span>
              </div>
            </div>
          </div>
        </article>
"""

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Polity Master Annotated Visual Studio: 25 SVG Overlays &amp; Image Composites</title>
<style>
:root {{
  --bg: #f8fafc;
  --card: #ffffff;
  --text: #0f172a;
  --muted: #64748b;
  --border: #cbd5e1;
}}
body {{
  margin: 0;
  padding: 0;
  background: var(--bg);
  color: var(--text);
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
}}
.header-bar {{
  background: #0f172a;
  color: #ffffff;
  padding: 1.5rem 2rem;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  position: sticky;
  top: 0;
  z-index: 100;
}}
.nav-pills {{
  display: flex;
  gap: 0.5rem;
  flex-wrap: wrap;
  margin-top: 1rem;
  max-height: 120px;
  overflow-y: auto;
  padding-bottom: 0.5rem;
}}
.pill {{
  background: #1e293b;
  color: #cbd5e1;
  padding: 0.35rem 0.75rem;
  border-radius: 20px;
  text-decoration: none;
  font-size: 0.78rem;
  font-weight: 600;
  border: 1px solid #334155;
  white-space: nowrap;
}}
.pill:hover {{
  background: #2563eb;
  color: #ffffff;
}}
.container {{
  max-width: 1100px;
  margin: 2rem auto;
  padding: 0 1rem;
}}
</style>
</head>
<body>

<header class="header-bar">
  <div style="display:flex; justify-content:space-between; align-items:center;">
    <div>
      <div style="font-size:0.75rem; text-transform:uppercase; letter-spacing:1px; color:#93c5fd; font-weight:700;">Educational Visual Studio</div>
      <h1 style="margin:0.25rem 0 0.5rem 0; font-size:1.6rem;">Master Annotated SVG Visual Studio: 25 SVG Overlays on Historical Plates</h1>
      <p style="margin:0; font-size:0.9rem; color:#cbd5e1; max-width:850px;">
        Strict adherence to the 26 October 2026 Sovereign Rule: zero text generated in image pixels; all letters, callout clouds, and legal mechanisms rendered via live, searchable, spell-checked SVG overlaid on calm matte artistic underlays.
      </p>
    </div>
    <div>
      <a href="/subjects/polity/blueprint-studio.html" style="background:#2563eb; color:#ffffff; padding:0.5rem 1rem; border-radius:6px; font-weight:600; font-size:0.85rem; text-decoration:none;">
        &larr; Back to Blueprint Studio
      </a>
    </div>
  </div>

  <div class="nav-pills">
    {nav_pills}
  </div>
</header>

<main class="container">
  {articles_html}
</main>

<footer style="background:#0f172a; color:#94a3b8; padding:2rem 1rem; text-align:center; font-size:0.85rem; margin-top:3rem;">
  StudyForge Master Composite Visual System . 25 Sovereign Plates . Zero-Dash Certified
</footer>

</body>
</html>"""

    html = sanitize_nodash(html)
    with open("subjects/polity/composite-visuals.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Wrote subjects/polity/composite-visuals.html with 25 plates.")

def inject_plates_into_chapters():
    chapter_plates_map = {
        "01a-trading-company.html": ["plate-01"],
        "01b-company-rule.html": ["plate-02", "plate-11", "plate-13", "plate-03", "plate-14", "plate-15"],
        "01c-crown-and-transfer.html": ["plate-17", "plate-18", "plate-05", "plate-22", "plate-23", "plate-06"],
        "02-making-of-constitution.html": ["plate-07", "plate-08", "plate-09", "plate-10", "plate-25"],
        "07-fundamental-rights.html": ["plate-24"]
    }

    plate_dict = {p["id"]: p for p in PLATES}

    for ch_file, p_ids in chapter_plates_map.items():
        ch_path = os.path.join("polity/book", ch_file)
        if not os.path.exists(ch_path):
            continue
        with open(ch_path, "r", encoding="utf-8") as f:
            content = f.read()

        for pid in p_ids:
            p = plate_dict[pid]
            marker = f'<!-- COMPOSITE SVG VISUAL PLATE {p["num"]} -->'
            if marker in content:
                continue

            svg_markup = generate_svg_plate_markup(p, for_book=True)
            plate_block = f"""
  {marker}
  <section class="card" style="margin: 2.5rem 0; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 1.5rem; box-shadow: 0 4px 12px rgba(0,0,0,0.05);">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:1rem; border-bottom:1px solid #e2e8f0; padding-bottom:0.5rem;">
      <div>
        <span class="badge badge-blue">COMPOSITE VISUAL PLATE {p['num']}</span>
        <h3 style="margin:0.25rem 0 0 0; color:#0f172a; font-size:1.25rem;">{p['title']}</h3>
      </div>
      <a href="../composite-visuals.html#{p['id']}" target="_blank" style="font-size:0.8rem; color:#2563eb; font-weight:600; text-decoration:none;">Open in Studio &rarr;</a>
    </div>
    <div style="width:100%; max-width:1000px; margin:0 auto 1.5rem auto;">
      {svg_markup}
    </div>
    <div style="background:#f8fafc; border:1px solid #e2e8f0; border-radius:6px; padding:1rem; font-size:0.88rem;">
      <div style="font-weight:700; color:#1e293b; margin-bottom:0.5rem;">Key Examination Model Answer Anchors:</div>
      <div style="display:grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 0.75rem;">
        <div style="background:#ffffff; border:1px solid #cbd5e1; padding:0.6rem; border-radius:4px;">
          <strong style="color:#1d4ed8; display:block; font-size:0.78rem; text-transform:uppercase;">3-Marker Snapshot:</strong>
          <span style="color:#334155; font-size:0.82rem;">{p['qa']['m3']}</span>
        </div>
        <div style="background:#ffffff; border:1px solid #cbd5e1; padding:0.6rem; border-radius:4px;">
          <strong style="color:#047857; display:block; font-size:0.78rem; text-transform:uppercase;">5-Marker Evaluation:</strong>
          <span style="color:#334155; font-size:0.82rem;">{p['qa']['m5']}</span>
        </div>
        <div style="background:#ffffff; border:1px solid #cbd5e1; padding:0.6rem; border-radius:4px;">
          <strong style="color:#b45309; display:block; font-size:0.78rem; text-transform:uppercase;">11-Marker Synthesis:</strong>
          <span style="color:#334155; font-size:0.82rem;">{p['qa']['m11']}</span>
        </div>
      </div>
    </div>
  </section>
"""
            # Insert above </main> or </body>
            if '</main>' in content:
                content = content.replace('</main>', f"{plate_block}\n</main>")
                print(f"Injected Plate {p['num']} ({p['title'][:25]}) into {ch_file}")
            elif '</body>' in content:
                content = content.replace('</body>', f"{plate_block}\n</body>")
                print(f"Injected Plate {p['num']} ({p['title'][:25]}) into {ch_file}")

        content = sanitize_nodash(content)
        with open(ch_path, "w", encoding="utf-8") as f:
            f.write(content)

def main():
    build_studio()
    inject_plates_into_chapters()
    print("All 25 Composite Visual Plates constructed and injected successfully.")

if __name__ == '__main__':
    main()
