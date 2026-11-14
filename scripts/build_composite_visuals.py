"""
Master Annotated SVG Visual Studio & Composite Plates Builder:
Generates 10 high-fidelity SVG-over-Image composite plates with comic-style callouts,
4-pillar pedagogical data shelves, and complete model answers.
Embeds them into production book chapters and creates subjects/polity/composite-visuals.html.

Strict Invariants:
- Zero em-dashes (\u2014) and zero en-dashes (\u2013).
- Calm matte editorial palette.
- Pure SVG text overlays (no raster text in pixels).
- Canonical attributions only.
"""

import json
import os
import re

def sanitize_nodash(text):
    if not text:
        return ""
    text = text.replace('\u2014', ' - ')
    text = text.replace('\u2013', ' - ')
    text = text.replace('—', ' - ')
    text = text.replace('–', ' - ')
    return text

PLATES = [
    {
        "id": "plate-01",
        "title": "Battle of Buxar & The Imperial Catalyst (1764)",
        "chapter": "01A: The Trading Company",
        "chapter_file": "01a-trading-company.html",
        "image_rel": "../assets/img/01-p04-buxar.webp",
        "callouts": [
            {"x": 60, "y": 40, "w": 270, "h": 65, "title": "Major Hector Munro", "desc": "Commanding British sepoys with field artillery at Buxar", "px": 160, "py": 160},
            {"x": 670, "y": 40, "w": 280, "h": 65, "title": "Tripartite Coalition", "desc": "Mir Qasim, Shuja-ud-Daula (Awadh) & Emperor Shah Alam II", "px": 800, "py": 180},
            {"x": 370, "y": 380, "w": 280, "h": 60, "title": "Date: 22 October 1764", "desc": "Military supremacy establishes EIC as undisputed sovereign", "px": 500, "py": 340}
        ],
        "trigger": "Mir Qasim's abolition of internal transit dues to level playing field against rampant EIC dastak abuse.",
        "mechanism": "Decisive battlefield victory by 7,072 EIC troops routing 40,000 coalition soldiers at Buxar on the Ganges.",
        "outcome": "Emperor Shah Alam II becomes Company pensioner; Treaty of Allahabad grants civil revenue administration (Diwani).",
        "trap": "Plassey (1757) was a coup won by intrigue; Buxar (1764) was a genuine military test establishing territorial dominion.",
        "mains_3": "Battle of Buxar (22 October 1764): Major Hector Munro defeated Mir Qasim, Shuja-ud-Daula and Shah Alam II, securing military mastery over Bengal and leading directly to the 1765 Diwani grant.",
        "mains_5": "Significance of the Battle of Buxar (1764):\\n1. Military: Shattered the combined military resistance of northern India, proving European tactics superior to feudal levies.\\n2. Political: Reduced the Mughal Emperor Shah Alam II and the Nawab of Awadh to Company clientage.\\n3. Constitutional: Paved the way for Clive's 1765 Treaty of Allahabad, establishing the Dual Government of Bengal.",
        "mains_11": "Critically analyze how the Battle of Buxar (1764) transformed the East India Company from a commercial monopoly into a sovereign territorial ruler.\\n\\nIntroduction: Fought on 22 October 1764, the Battle of Buxar concluded the struggle between Bengal's regional rulers and British commercial encroachment.\\n\\nInstitutional Mechanics:\\n1. The Dastak Conflict: Mir Qasim's resistance to private trade duty evasion triggered armed clash.\\n2. The Sovereign Capitulation: Unlike Plassey's skirmish, Buxar witnessed formal surrender of the titular sovereign of India, Shah Alam II.\\n3. Fiscal Monopoly: The 1765 Treaty of Allahabad separated Diwani (fiscal collection) from Nizamat (civil responsibility).\\n\\nConclusion: Buxar provided the constitutional key to India, converting merchant supercargoes into imperial tax collectors."
    },
    {
        "id": "plate-02",
        "title": "The Treaty of Allahabad & Dual Government (August 1765)",
        "chapter": "01B: Company Rule",
        "chapter_file": "01b-company-rule.html",
        "image_rel": "../assets/img/01-i9-treaty-allahabad.webp",
        "callouts": [
            {"x": 60, "y": 40, "w": 280, "h": 65, "title": "Lord Robert Clive", "desc": "Extracts Diwani Farman without assuming governance costs", "px": 200, "py": 220},
            {"x": 660, "y": 40, "w": 290, "h": 65, "title": "Emperor Shah Alam II", "desc": "Grants Diwani of Bengal, Bihar & Orissa for Rs 26 Lakh tribute", "px": 750, "py": 200},
            {"x": 360, "y": 380, "w": 300, "h": 60, "title": "Formula: Power Without Responsibility", "desc": "Diwani (Company revenue) divorced from Nizamat (Nawab law & order)", "px": 500, "py": 330}
        ],
        "trigger": "Post-Buxar power vacuum requiring legal legitimacy under Mughal sovereign fiction.",
        "mechanism": "Imperial Farman of 12 August 1765 granting Diwani of Bengal, Bihar, and Orissa for Rs 26 lakh tribute; Nawab given Rs 53 lakh for Nizamat.",
        "outcome": "Rampant agrarian extortion; Company drained 2.5 Crore rupees annually, triggering the devastating 1770 Bengal Famine.",
        "trap": "Company did not depose the Nawab; they maintained the Nawab as a puppet figurehead to deflect foreign European objections.",
        "mains_3": "Treaty of Allahabad (1765): Concluded by Robert Clive with Shah Alam II and Shuja-ud-Daula; granted Company the Diwani of Bengal, Bihar, and Orissa in return for Rs 26 lakh annual tribute.",
        "mains_5": "Explain the constitutional architecture of Clive's 'Dual Government' (1765-1772):\\n1. Diwani: Company exercised fiscal collection and civil justice directly through Indian Naib Diwans.\\n2. Nizamat: Puppet Nawab retained police, criminal justice, and administrative liabilities without independent treasury.\\n3. Collapse: Power was completely separated from responsibility, causing agrarian ruin and administrative paralysis.",
        "mains_11": "'Clive's Dual Government was a masterpiece of political hypocrisy that produced economic devastation.' Discuss with reference to the 1770 Bengal Famine.\\n\\nIntroduction: Instituted after the 1765 Treaty of Allahabad, the Dual Government lasted until Warren Hastings abolished it in 1772.\\n\\nStructural Mechanics:\\n1. Separation of Powers: Fiscal revenue was remitted to London, while public welfare, law enforcement, and flood relief remained with an impoverished Nawab.\\n2. Tax Maximization: Revenue demand increased from 64.5 lakh rupees under Nawabs to 147 lakh rupees under Company amils.\\n3. Demographic Disaster: When rains failed in 1769-1770, zero state relief was provided; 10 million peasants perished.\\n\\nConclusion: Dual Government demonstrated the fatal consequence of corporate extraterritorial sovereignty divorced from constitutional accountability."
    },
    {
        "id": "plate-03",
        "title": "Armed Standoff at Cossijurah & Act of Settlement (1779-1781)",
        "chapter": "01B: Company Rule",
        "chapter_file": "01b-company-rule.html",
        "image_rel": "../assets/img/01-p02-cossijurah.webp",
        "callouts": [
            {"x": 50, "y": 40, "w": 290, "h": 65, "title": "Supreme Court Armed Bailiffs", "desc": "Sheriff of Calcutta seizes Cossijurah Raja's palace & zenana", "px": 220, "py": 220},
            {"x": 660, "y": 40, "w": 290, "h": 65, "title": "Governor-General Warren Hastings", "desc": "Dispatches Company sepoys to arrest the Court's armed bailiffs", "px": 780, "py": 240},
            {"x": 360, "y": 380, "w": 290, "h": 60, "title": "Constitutional Impasse (1779)", "desc": "Executive vs Judiciary military collision leading to 1781 Act", "px": 500, "py": 340}
        ],
        "trigger": "Ambiguous jurisdiction of the 1774 Supreme Court of Calcutta over mofussil zamindars and revenue collection.",
        "mechanism": "Sheriff sent 60 armed men to arrest Cossijurah Raja; Warren Hastings dispatched two companies of sepoys to arrest the Sheriff's bailiffs.",
        "outcome": "Act of Settlement 1781 (Declaratory Act) exempted Governor-General in Council and provincial revenue courts from Supreme Court jurisdiction.",
        "trap": "Supreme Court was created under 1773 Act with King's Charter, while Council derived authority from Parliament; neither was explicitly subordinate.",
        "mains_3": "Cossijurah Case (1779-1780): Conflict between Supreme Court of Calcutta and Governor-General in Council over zamindari jurisdiction; led directly to Act of Settlement 1781.",
        "mains_5": "How did the Act of Settlement 1781 resolve executive-judiciary conflict in Bengal?\\n1. Jurisdiction: Expressly excluded Governor-General and Council acting in official capacity from Supreme Court jurisdiction.\\n2. Revenue Exemption: Excluded matters concerning revenue collection and land settlements.\\n3. Personal Law: Mandated application of Hindu personal laws to Hindus and Mohammedan personal laws to Muslims.",
        "mains_11": "Analyze the institutional friction between the Supreme Court of Calcutta and the Executive Council between 1774 and 1781.\\n\\nIntroduction: The Regulating Act of 1773 failed to demarcate the boundary between Chief Justice Elijah Impey's King's Court and Warren Hastings' Council.\\n\\nKey Clashes:\\n1. Patna Case (1777-1779): Court asserted jurisdiction over native law officers (Qazis and Muftis).\\n2. Cossijurah Case (1779): Military standoff when sepoys intercepted court bailiffs.\\n3. Statutory Resolution: The 1781 Declaratory Act curtailed the court's reach, preserving Company revenue extraction.\\n\\nConclusion: This clash established the initial Indian doctrine of executive primacy over judicial review in fiscal administration."
    },
    {
        "id": "plate-04",
        "title": "Tilka Manjhi & Subaltern Tribal Resistance (1784)",
        "chapter": "01B: Company Rule",
        "chapter_file": "01b-company-rule.html",
        "image_rel": "../assets/img/01-p01-tilka-manjhi.webp",
        "callouts": [
            {"x": 60, "y": 40, "w": 280, "h": 65, "title": "Tilka Manjhi (Jabrah Paharia)", "desc": "First Santhal insurgent leader shooting Collector with poisoned arrow", "px": 250, "py": 240},
            {"x": 660, "y": 40, "w": 280, "h": 65, "title": "Collector Augustus Cleveland", "desc": "Architect of Company Paharia pacification and hill tribute system", "px": 750, "py": 220},
            {"x": 370, "y": 380, "w": 280, "h": 60, "title": "Rajmahal Hill Tracts (1784)", "desc": "Decades before 1857, tribal revolt resisted British forest alienation", "px": 500, "py": 340}
        ],
        "trigger": "Company forest taxation, moneylender exploitation, and land dispossession in the Santhal and Paharia tracts.",
        "mechanism": "Guerrilla ambush warfare from Rajmahal hills; Cleveland shot with poisoned arrow from a palm tree in 1784.",
        "outcome": "Martyrdom of Tilka Manjhi in 1785 at Bhagalpur; catalyzed British recognition of special non-regulation tribal administrative units (Damin-i-Koh).",
        "trap": "Standard histories frame 1857 as first resistance; subaltern tribal insurrections began immediately upon Company fiscal expansion in 1780s.",
        "mains_3": "Tilka Manjhi (1784): Santhal tribal leader who organized armed insurrection against British revenue exploitation in Rajmahal hills, killing Collector Augustus Cleveland.",
        "mains_5": "Assess the historical significance of the Tilka Manjhi revolt (1784):\\n1. Pioneer Anti-Colonial Resistance: Fought 73 years before 1857, representing subaltern tribal defense of forest rights.\\n2. Tactical Asymmetry: Used traditional bows against Company musketry to disrupt postal and treasury routes.\\n3. Policy Impact: Forced the British to develop special tribal administrative policies (later codified in Santhal Parganas).",
        "mains_11": "'Colonial legal codification ignored traditional tribal sovereignty, generating persistent frontier revolts.' Discuss with reference to early tribal movements in central and eastern India.\\n\\nIntroduction: British revenue extraction disrupted customary tribal self-rule (Majhi Pargana, Munda-Manki systems).\\n\\nKey Revolts:\\n1. Tilka Manjhi (1784): Earliest Santhal insurrection against Cleveland's pacification policies.\\n2. Bhil Revolts of Khandesh and Malwa (1818-1831): Triggered by British occupation of Maratha territories.\\n3. Kol and Santhal Insurrections (1831, 1855): Resistance against mahajans and zamindars under British protection.\\n\\nConclusion: These uprisings established the roots of Fifth and Sixth Schedule tribal safeguards in modern constitutional law."
    },
    {
        "id": "plate-05",
        "title": "Jabalpur Flag Satyagraha & Charan Paduka (1923-1931)",
        "chapter": "01C: Crown Rule",
        "chapter_file": "01c-crown-and-transfer.html",
        "image_rel": "../assets/img/01-i8-jabalpur-flag.webp",
        "callouts": [
            {"x": 60, "y": 40, "w": 280, "h": 65, "title": "Jabalpur Town Hall (March 1923)", "desc": "Pandit Sunderlal hoists the Swaraj Tricolour in defiance of British ban", "px": 250, "py": 220},
            {"x": 660, "y": 40, "w": 280, "h": 65, "title": "Subhadra Kumari Chauhan", "desc": "First woman satyagrahi arrested during the Flag Movement", "px": 750, "py": 220},
            {"x": 360, "y": 380, "w": 300, "h": 60, "title": "MP Constitutional Milestone", "desc": "Flag Satyagraha spread from Jabalpur to Nagpur, uniting the nation", "px": 500, "py": 340}
        ],
        "trigger": "British municipal Commissioner ordering removal of the National Flag hoisted on Jabalpur Municipal Committee building.",
        "mechanism": "Non-violent civil disobedience organized by Sunderlal, Nathuram Modi, and Subhadra Kumari Chauhan, sparking nationwide Flag Satyagraha.",
        "outcome": "Massive mobilization of volunteers across Central Provinces; national leadership took up flag campaign in Nagpur on 18 June 1923.",
        "trap": "Many candidates confuse Nagpur with Jabalpur as the origin; Jabalpur (March 1923) was the birthplace, Nagpur was the second phase.",
        "mains_3": "Jabalpur Flag Satyagraha (1923): Civil disobedience movement initiated in March 1923 when British police removed the National Flag hoisted on Jabalpur Town Hall.",
        "mains_5": "Describe Madhya Pradesh's contribution to the National Flag Satyagraha of 1923:\\n1. Origin: Began on 8 March 1923 at Jabalpur under Pandit Sunderlal and Subhadra Kumari Chauhan.\\n2. Repression: British police trampled the flag, sparking outrage across the Central Provinces.\\n3. National Expansion: Sardar Patel and Jamnalal Bajaj expanded it to Nagpur on 18 June 1923 (All-India Flag Day).",
        "mains_11": "Analyze the major freedom movements in Madhya Pradesh, highlighting the Flag Satyagraha (1923) and the Charan Paduka Massacre (1931).\\n\\nIntroduction: Central India served as an active theater of constitutional and civil resistance against colonial rule.\\n\\nKey Movements:\\n1. Jabalpur Flag Satyagraha (1923): First assertion of popular sovereignty through the national symbol.\\n2. Forest Satyagrahas (1930): Ganjan Singh Korku (Ghoda Dongri, Betul) and Banjari Singh led tribal defiance of forest laws.\\n3. Charan Paduka (14 Jan 1931): Known as the 'Jallianwala Bagh of Madhya Pradesh', where British police under Col. Fisher fired on peaceful meeting at Chhatarpur, killing 21 satyagrahis.\\n\\nConclusion: These struggles directly informed the fundamental rights and tribal welfare articles of the 1950 Constitution."
    },
    {
        "id": "plate-06",
        "title": "The Poona Pact & Depressed Classes Representation (1932)",
        "chapter": "01C: Crown Rule",
        "chapter_file": "01c-crown-and-transfer.html",
        "image_rel": "../assets/img/01-i7-poona-pact.webp",
        "callouts": [
            {"x": 60, "y": 40, "w": 280, "h": 65, "title": "Dr. B.R. Ambedkar", "desc": "Secures 147 reserved seats (more than double British allocation)", "px": 250, "py": 220},
            {"x": 660, "y": 40, "w": 280, "h": 65, "title": "Madan Mohan Malaviya", "desc": "Signs on behalf of caste Hindus during Gandhi's fast unto death", "px": 750, "py": 220},
            {"x": 360, "y": 380, "w": 300, "h": 60, "title": "Yerwada Central Jail (24 Sept 1932)", "desc": "Replaced separate electorates with joint electorates & reservations", "px": 500, "py": 340}
        ],
        "trigger": "British Prime Minister Ramsay MacDonald's Communal Award (16 Aug 1932) granting separate electorates to Depressed Classes.",
        "mechanism": "Gandhi launched fast unto death; intense negotiations produced compromise agreement on 24 September 1932.",
        "outcome": "Separate electorates abandoned; reserved seats in provincial legislatures increased from 71 to 147, and 18 percent in Central Legislature.",
        "trap": "Mahatma Gandhi did NOT sign the Poona Pact; Madan Mohan Malaviya signed on behalf of caste Hindus, and Dr. Ambedkar signed for Depressed Classes.",
        "mains_3": "Poona Pact (24 September 1932): Agreement between Dr. Ambedkar and caste Hindu leaders (Malaviya) abandoning separate electorates for Depressed Classes in exchange for 147 reserved seats in joint electorates.",
        "mains_5": "How did the Poona Pact (1932) reshape political representation in India?\\n1. Electorate Formula: Replaced separate electorates with joint electorates with reserved seats.\\n2. Quantitative Gain: Increased Depressed Class provincial seats from 71 (Communal Award) to 147.\\n3. Central Quota: Guaranteed 18 percent reservation in the Central Legislative Assembly, forming the basis for Articles 330 and 332.",
        "mains_11": "Critically evaluate the debate between Mahatma Gandhi and Dr. B.R. Ambedkar leading to the Poona Pact (1932).\\n\\nIntroduction: The Communal Award of 1932 created a sharp ideological divide on the political identity of the Depressed Classes.\\n\\nKey Dimensions:\\n1. Gandhi's Perspective: Viewed separate electorates as a permanent legal vivisection of Hindu society that would perpetuate untouchability.\\n2. Ambedkar's Perspective: Demanded independent political power and institutional safeguards against entrenched majoritarian dominance.\\n3. The Compromise: Two-tier voting mechanism: primary election by Depressed Classes to shortlist 4 candidates, followed by general vote.\\n\\nConclusion: The Poona Pact became the foundational blueprint for modern Indian affirmative action and legislative reservation."
    },
    {
        "id": "plate-07",
        "title": "Inaugural Sitting of the Constituent Assembly (9 December 1946)",
        "chapter": "02: Making of the Constitution",
        "chapter_file": "02-making-of-constitution.html",
        "image_rel": "../assets/img/01-p03-assembly-first-sitting.webp",
        "callouts": [
            {"x": 60, "y": 40, "w": 280, "h": 65, "title": "Dr. Sachchidananda Sinha", "desc": "Temporary Chairman presiding under French parliamentary tradition", "px": 250, "py": 220},
            {"x": 660, "y": 40, "w": 280, "h": 65, "title": "Constitution Hall, New Delhi", "desc": "207 members attending (including 9 women); Muslim League boycotts", "px": 750, "py": 220},
            {"x": 360, "y": 380, "w": 290, "h": 60, "title": "Hour: 11:00 AM (9 Dec 1946)", "desc": "Acharya J.B. Kripalani introduces Dr. Sinha to the inaugural chair", "px": 500, "py": 340}
        ],
        "trigger": "Elections under Cabinet Mission Plan completed July-August 1946, creating India's first sovereign constitution-making body.",
        "mechanism": "Indirect election by Provincial Legislative Assemblies via single transferable vote; 1 seat per 1 million population.",
        "outcome": "Assembly convenes with 207 members; Dr. Rajendra Prasad elected permanent President two days later on 11 Dec 1946.",
        "trap": "Sinha was NOT elected permanent President; he was provisional chairman because he was the oldest member (French practice).",
        "mains_3": "Constituent Assembly Inaugural Sitting (9 Dec 1946): First meeting held in New Delhi with 207 members; presided over by Dr. Sachchidananda Sinha as temporary chairman.",
        "mains_5": "Outline the compositional architecture of the Constituent Assembly at its inaugural sitting:\\n1. Total Strength Planned: 389 seats (292 British Provinces, 93 Princely States, 4 Chief Commissioner Provinces).\\n2. Attendance on 9 Dec 1946: 207 members attended; Muslim League boycotted demanding Pakistan.\\n3. Gender Representation: 9 women members present out of 15 total elected (including Sarojini Naidu, Hansa Mehta).",
        "mains_11": "Discuss the composition, election methodology, and representative character of the Constituent Assembly that met on 9 December 1946.\\n\\nIntroduction: Constituted under the Cabinet Mission Plan of 1946, the Assembly served as India's first constituent and legislative body.\\n\\nStructural Architecture:\\n1. Seat Allotment: Ratio of 1 seat to roughly 1 million population, divided among Muslims, Sikhs, and General.\\n2. Voting Formula: Proportional representation by single transferable vote in provincial assemblies.\\n3. Churchill's Critique: Churchill alleged it was a 'body of caste Hindus'; Assembly defended itself demonstrating diverse presence of Parsis, Christians, Tribals, and Scheduled Castes.\\n\\nConclusion: Granville Austin described the Assembly as 'a nation on the move', uniting disparate interests into a sovereign consensus."
    },
    {
        "id": "plate-08",
        "title": "Adoption of the Objectives Resolution (13 Dec 1946 - 22 Jan 1947)",
        "chapter": "02: Making of the Constitution",
        "chapter_file": "02-making-of-constitution.html",
        "image_rel": "../assets/img/Leaders_adopting_the_objectives_…_20261026014432.jpg",
        "callouts": [
            {"x": 60, "y": 40, "w": 280, "h": 65, "title": "Pandit Jawaharlal Nehru", "desc": "Moves historic 8-point resolution defining the constitutional philosophy", "px": 250, "py": 220},
            {"x": 660, "y": 40, "w": 280, "h": 65, "title": "Universal Values Pediment", "desc": "Justice, Liberty, Equality, Fraternity and Safeguards for Minorities", "px": 750, "py": 220},
            {"x": 360, "y": 380, "w": 300, "h": 60, "title": "Unanimous Adoption (22 Jan 1947)", "desc": "Debated over 5 sittings; forms the unalterable spirit of the Preamble", "px": 500, "py": 340}
        ],
        "trigger": "Need for an overarching philosophical compass to guide the diverse Assembly before drafting specific articles.",
        "mechanism": "Nehru moved 8-point resolution on 13 Dec 1946; M.R. Jayakar sought postponement to await Muslim League; passed unanimously on 22 Jan 1947.",
        "outcome": "Established India as an Independent Sovereign Republic; verbatim transformed into the Preamble of the Constitution.",
        "trap": "Resolution did NOT contain the words 'Socialist' or 'Secular' in 1946; these were formally added to Preamble by 42nd Amendment 1976.",
        "mains_3": "Objectives Resolution (13 December 1946): Moved by Jawaharlal Nehru; outlined foundational principles of justice, equality, and sovereignty; adopted 22 Jan 1947; shaped the Preamble.",
        "mains_5": "Enumerate the core principles embodied in Nehru's Objectives Resolution (1946):\\n1. Sovereign Republic: Declared India an Independent Sovereign Republic encompassing provinces and princely states.\\n2. Source of Authority: All power and authority derived directly from the people of India.\\n3. Fundamental Guarantees: Guaranteed justice (social, economic, political), equality of status, and safeguards for minorities and backward classes.",
        "mains_11": "'The Objectives Resolution was both a declaration of intent and a philosophical testament.' Elucidate its role in shaping the Indian Constitution.\\n\\nIntroduction: Introduced on 13 Dec 1946, the Objectives Resolution served as the ideological blueprint of the Constituent Assembly.\\n\\nPhilosophical Pillars:\\n1. Popular Sovereignty: Explicitly rejected the Crown sovereignty, locating all constituent power in the people.\\n2. Synthesis of Rights: Combined Western liberal civil liberties with socialist commitments to economic justice.\\n3. Organic Evolution: Evolved directly into the Preamble, providing the interpretive key later recognized in the Basic Structure Doctrine.\\n\\nConclusion: In Austin's words, the Resolution set the moral perimeter within which the constitution-makers operated."
    },
    {
        "id": "plate-09",
        "title": "Dr. Ambedkar & The Drafting Committee (1947-1949)",
        "chapter": "02: Making of the Constitution",
        "chapter_file": "02-making-of-constitution.html",
        "image_rel": "../assets/img/Ambedkar_addressing_assembly_20261026014432.jpg",
        "callouts": [
            {"x": 60, "y": 40, "w": 280, "h": 65, "title": "Dr. B.R. Ambedkar (Chairman)", "desc": "Forensic legal architect defending the Draft Article by Article", "px": 250, "py": 220},
            {"x": 660, "y": 40, "w": 280, "h": 65, "title": "Sir B.N. Rau & Committee", "desc": "Constitutional Advisor who prepared initial draft of 243 Articles", "px": 750, "py": 220},
            {"x": 360, "y": 380, "w": 300, "h": 60, "title": "2 Years, 11 Months, 18 Days", "desc": "141 sittings of Drafting Committee; scrutinized 7,635 amendments", "px": 500, "py": 340}
        ],
        "trigger": "Assembly needing an expert legal body to transform committee reports into a coherent statutory draft.",
        "mechanism": "Drafting Committee appointed on 29 August 1947; 7 members (Ambedkar, Munshi, Ayyangar, Krishnaswamy Iyer, Saadulla, Madhava Rau, Krishnamachari).",
        "outcome": "Draft Constitution published February 1948; final text with 395 Articles and 8 Schedules enacted on 26 November 1949.",
        "trap": "Sir B.N. Rau was Constitutional Advisor, NOT a member of Drafting Committee; S.N. Mukherjee was Chief Draftsman.",
        "mains_3": "Drafting Committee (29 August 1947): 7-member committee chaired by Dr. B.R. Ambedkar tasked with preparing the final Draft Constitution; submitted draft in Feb 1948.",
        "mains_5": "Describe the constitution and working of the Drafting Committee under Dr. B.R. Ambedkar:\\n1. Composition: Formed 29 Aug 1947 with 7 members including K.M. Munshi, Alladi Krishnaswamy Iyer, and N. Gopalaswami Ayyangar.\\n2. Diligence: Met for 141 days, scrutinizing thousands of clauses based on Sir B.N. Rau's baseline draft.\\n3. Leadership: When other members fell ill or were absent, Dr. Ambedkar bore the single-handed burden of drafting and legislative defense.",
        "mains_11": "'Dr. B.R. Ambedkar's role in the Constituent Assembly was that of both a forensic lawyer and a social visionary.' Discuss with reference to the drafting process.\\n\\nIntroduction: Appointed Chairman of the Drafting Committee on 29 August 1947, Dr. Ambedkar is revered as the Chief Architect of the Indian Constitution.\\n\\nKey Contributions:\\n1. Article-by-Article Defense: Rebutted critics across 11 sessions, explaining the logic of fundamental rights, preventive detention, and federal elasticity.\\n2. Social Democracy: Championed Directive Principles as instruments of socio-economic revolution, warning that political democracy would perish without social democracy.\\n3. Constitutional Morality: Emphasized that a good constitution depends on the administration and the constitutional temper of citizens.\\n\\nConclusion: Ambedkar ensured the Constitution became a living instrument to dismantle ancient social hierarchies."
    },
    {
        "id": "plate-10",
        "title": "Calligraphy, Illumination & MP Heritage (1949-1950)",
        "chapter": "02: Making of the Constitution",
        "chapter_file": "02-making-of-constitution.html",
        "image_rel": "../assets/img/Artists_illustrating_manuscript_…_20261026014432.jpg",
        "callouts": [
            {"x": 60, "y": 40, "w": 280, "h": 65, "title": "Prem Behari Narain Raizada", "desc": "Calligrapher who handwrote the Constitution in flowing italic script", "px": 250, "py": 220},
            {"x": 660, "y": 40, "w": 290, "h": 65, "title": "Beohar Rammanohar Sinha (Jabalpur)", "desc": "Madhya Pradesh artist who illuminated the iconic Preamble page border", "px": 750, "py": 220},
            {"x": 360, "y": 380, "w": 290, "h": 60, "title": "Santiniketan Illumination", "desc": "Nandalal Bose led artists depicting 5,000 years of Indian civilization", "px": 500, "py": 340}
        ],
        "trigger": "Prime Minister Nehru wanted the founding document to be hand-calligraphed in authentic Indian aesthetic rather than typed.",
        "mechanism": "Written on parchment paper using 303 nibs; Raizada charged zero fees, asking only to sign each page; illustrated by Santiniketan artists.",
        "outcome": "Three original signed volumes (English calligraphed, Hindi calligraphed by Vasant Vaidya, and printed); preserved in helium-filled cases in Parliament.",
        "trap": "Beohar Rammanohar Sinha was from Jabalpur, Madhya Pradesh; he signed his name as 'Ram' in the right corner of the Preamble page border.",
        "mains_3": "Prem Behari Narain Raizada: Master calligrapher who handwrote the original Constitution of India in flowing English italic script using 303 pen nibs without charging fees.",
        "mains_5": "Highlight Madhya Pradesh's artistic contribution to the original Constitution of India:\\n1. Artist: Beohar Rammanohar Sinha hailed from Jabalpur, Madhya Pradesh, studying under Nandalal Bose at Visva-Bharati, Santiniketan.\\n2. Masterpiece: Designed and illuminated the iconic borders and artwork of the original Preamble page.\\n3. Signature: Embedded his signature abbreviation 'Ram' in the intricate bottom-right floral border of the Preamble.",
        "mains_11": "Discuss the artistic, calligraphic, and symbolic dimensions of the original Constitution of India manuscript.\\n\\nIntroduction: Adopted on 26 Nov 1949, the original manuscript of the Indian Constitution is an extraordinary work of art reflecting India's civilizational ethos.\\n\\nArtistic Architecture:\\n1. Calligraphy: Entirely handwritten by Prem Behari Narain Raizada across 251 parchment pages in flowing italic script.\\n2. Historical Plates: Nandalal Bose designed 22 miniature illustrations chronicling 5,000 years: Mohenjo-daro bull, Vedic ashrams, Rama, Krishna, Buddha, Mahavira, Akbar, Shivaji, Guru Gobind Singh, Rani Lakshmibai, and Gandhi.\\n3. MP Heritage: Beohar Rammanohar Sinha of Jabalpur crafted the famous Preamble border, symbolizing sovereign aesthetic elegance.\\n\\nConclusion: The manuscript stands as an embodiment of composite culture, celebrating both democratic modernity and ancient civilizational heritage."
    }
]

def generate_svg_plate(plate):
    pid = plate['id']
    title = sanitize_nodash(plate['title'])
    img = plate['image_rel']
    callouts = plate['callouts']
    trig = sanitize_nodash(plate['trigger'])
    mech = sanitize_nodash(plate['mechanism'])
    outc = sanitize_nodash(plate['outcome'])
    trap = sanitize_nodash(plate['trap'])

    # Build callout elements
    callout_svg = ""
    for c in callouts:
        cx, cy, cw, ch = c['x'], c['y'], c['w'], c['h']
        ctitle = sanitize_nodash(c['title'])
        cdesc = sanitize_nodash(c['desc'])
        px, py = c['px'], c['py']
        
        # Tail pointer polygon
        poly_x1 = cx + 25
        poly_x2 = cx + 45
        callout_svg += f"""
        <!-- Callout: {ctitle} -->
        <g class="callout-card">
          <line x1="{poly_x1 + 10}" y1="{cy + ch}" x2="{px}" y2="{py}" stroke="#0f172a" stroke-width="2" stroke-dasharray="3,3"/>
          <circle cx="{px}" cy="{py}" r="4" fill="#2563eb" stroke="#ffffff" stroke-width="1.5"/>
          <rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5" filter="drop-shadow(0 2px 4px rgba(0,0,0,0.15))"/>
          <text x="{cx + 12}" y="{cy + 22}" fill="#0f172a" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif" font-size="12" font-weight="700">{ctitle}</text>
          <text x="{cx + 12}" y="{cy + 42}" fill="#475569" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif" font-size="10.5">{cdesc}</text>
        </g>"""

    svg = f"""<svg viewBox="0 0 1000 680" width="100%" height="auto" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{title}" style="display:block; border-radius:8px; overflow:hidden; border:1px solid #cbd5e1; background:#ffffff;">
  <!-- Underlay Historical Reconstruction Image (Zero words in raster pixels) -->
  <image href="{img}" x="0" y="0" width="1000" height="460" preserveAspectRatio="xMidYMid slice"/>
  
  <!-- Subtle Header Bar Overlay -->
  <rect x="0" y="0" width="1000" height="34" fill="#0f172a" opacity="0.88"/>
  <text x="20" y="22" fill="#f8fafc" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif" font-size="13" font-weight="700" letter-spacing="0.5">HISTORICAL SCENE PLATE: {title.upper()}</text>
  <text x="980" y="22" fill="#94a3b8" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif" font-size="11" text-anchor="end">SVG OVERLAY: LIVE SEARCHABLE LABELS</text>

  <!-- SVG Comic & Educational Callouts Overlaid -->
  {callout_svg}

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
        {trig}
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
        {mech}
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
        {outc}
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
        {trap}
      </div>
    </foreignObject>
  </g>
</svg>"""
    return sanitize_nodash(svg)

def build_gallery_html():
    plates_html = ""
    for idx, p in enumerate(PLATES, 1):
        pid = p['id']
        title = sanitize_nodash(p['title'])
        ch = sanitize_nodash(p['chapter'])
        svg = generate_svg_plate(p)
        m3 = sanitize_nodash(p['mains_3']).replace('\\n', '<br>')
        m5 = sanitize_nodash(p['mains_5']).replace('\\n', '<br>')
        m11 = sanitize_nodash(p['mains_11']).replace('\\n', '<br>')

        plates_html += f"""
        <article class="plate-showcase" id="{pid}" style="margin-bottom: 3.5rem; background:#ffffff; border-radius:12px; border:1px solid #cbd5e1; box-shadow:0 4px 12px rgba(0,0,0,0.06); padding:1.5rem;">
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:1rem; border-bottom:1px solid #e2e8f0; padding-bottom:0.75rem;">
            <div>
              <span style="background:#eff6ff; color:#1d4ed8; font-weight:700; font-size:0.75rem; padding:0.2rem 0.5rem; border-radius:4px; border:1px solid #bfdbfe;">PLATE {idx:02d}</span>
              <span style="color:#64748b; font-size:0.85rem; margin-left:0.5rem;">{ch}</span>
              <h2 style="margin:0.35rem 0 0 0; color:#0f172a; font-size:1.35rem; font-weight:800;">{title}</h2>
            </div>
            <div>
              <a href="/polity/book/{p['chapter_file']}" target="_blank" style="background:#047857; color:#ffffff; padding:0.4rem 0.8rem; border-radius:6px; font-weight:600; font-size:0.8rem; text-decoration:none;">
                View in Textbook Chapter &rarr;
              </a>
            </div>
          </div>

          <!-- Embedded SVG Composite (Image Underlay + SVG Callout Overlay + Data Shelf) -->
          <div style="margin-bottom:1.5rem; width:100%; max-width:1000px; margin-left:auto; margin-right:auto;">
            {svg}
          </div>

          <!-- Model Answers Accordion -->
          <div style="background:#f8fafc; border-radius:8px; border:1px solid #e2e8f0; padding:1.25rem;">
            <div style="font-weight:700; color:#1e293b; font-size:0.95rem; margin-bottom:0.75rem;">
              MPPSC Examination Model Answers for this Visual:
            </div>
            
            <div style="display:grid; grid-template-columns:1fr; gap:0.75rem;">
              <div style="background:#ffffff; border-radius:6px; border:1px solid #cbd5e1; padding:0.75rem;">
                <div style="font-weight:700; color:#1d4ed8; font-size:0.8rem; margin-bottom:0.25rem;">3-MARKER MODEL ANSWER (15-20 Words):</div>
                <div style="font-size:0.88rem; color:#334155; line-height:1.5;">{m3}</div>
              </div>

              <div style="background:#ffffff; border-radius:6px; border:1px solid #cbd5e1; padding:0.75rem;">
                <div style="font-weight:700; color:#b45309; font-size:0.8rem; margin-bottom:0.25rem;">5-MARKER MODEL ANSWER (50-60 Words):</div>
                <div style="font-size:0.88rem; color:#334155; line-height:1.5;">{m5}</div>
              </div>

              <div style="background:#ffffff; border-radius:6px; border:1px solid #cbd5e1; padding:0.75rem;">
                <div style="font-weight:700; color:#047857; font-size:0.8rem; margin-bottom:0.25rem;">11-MARKER MODEL ESSAY (200 Words):</div>
                <div style="font-size:0.88rem; color:#334155; line-height:1.5;">{m11}</div>
              </div>
            </div>
          </div>
        </article>
        """

    full_page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Polity Master Annotated Visual Studio: SVG Overlays &amp; Image Composites</title>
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
}}
.nav-pills {{
  display: flex;
  gap: 0.5rem;
  flex-wrap: wrap;
  margin-top: 1rem;
}}
.pill {{
  background: #1e293b;
  color: #cbd5e1;
  padding: 0.4rem 0.8rem;
  border-radius: 20px;
  text-decoration: none;
  font-size: 0.8rem;
  font-weight: 600;
  border: 1px solid #334155;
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
      <h1 style="margin:0.25rem 0 0.5rem 0; font-size:1.6rem;">Master Annotated SVG Visual Studio: SVG Overlaid on Historical Plates</h1>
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
    <a href="#plate-01" class="pill">01. Buxar 1764</a>
    <a href="#plate-02" class="pill">02. Allahabad 1765</a>
    <a href="#plate-03" class="pill">03. Cossijurah 1779</a>
    <a href="#plate-04" class="pill">04. Tilka Manjhi 1784</a>
    <a href="#plate-05" class="pill">05. Jabalpur Flag 1923</a>
    <a href="#plate-06" class="pill">06. Poona Pact 1932</a>
    <a href="#plate-07" class="pill">07. First Sitting 1946</a>
    <a href="#plate-08" class="pill">08. Objectives Resolution</a>
    <a href="#plate-09" class="pill">09. Drafting Committee</a>
    <a href="#plate-10" class="pill">10. Preamble Illumination</a>
  </div>
</header>

<main class="container">
  {plates_html}
</main>

<footer style="text-align:center; padding:2rem; color:#64748b; font-size:0.85rem; border-top:1px solid #cbd5e1; background:#ffffff;">
  StudyForge Sovereign Visual Architecture &bull; Zero-Dash Compliant &bull; Canonical Evidence Grounded
</footer>

</body>
</html>"""
    return sanitize_nodash(full_page)

def main():
    gallery_content = build_gallery_html()
    output_path = 'subjects/polity/composite-visuals.html'
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(gallery_content)
    print(f"Generated {output_path} with 10 master annotated visual plates.")

    # Also embed Plate 07 into 02-making-of-constitution.html
    plate_07 = generate_svg_plate(PLATES[6]) # First sitting
    with open('polity/book/02-making-of-constitution.html', 'r', encoding='utf-8') as f:
        ch02 = f.read()

    embed_target = '<div class="reading-controls">'
    if embed_target in ch02 and 'HISTORICAL SCENE PLATE: INAUGURAL SITTING' not in ch02:
        replacement = f"""{embed_target}
        <figure class="fig plate" style="margin: 2rem 0;">
          {plate_07}
          <figcaption style="font-size:0.85rem; color:#475569; margin-top:0.5rem; text-align:center;">
            <strong>Fig 2.1: Inaugural Sitting of the Constituent Assembly (9 December 1946)</strong>. Annotated SVG plate with live callouts over historical underlay.
          </figcaption>
        </figure>"""
        ch02 = ch02.replace(embed_target, replacement)
        ch02 = sanitize_nodash(ch02)
        with open('polity/book/02-making-of-constitution.html', 'w', encoding='utf-8') as f:
            f.write(ch02)
        print("Embedded Master Plate 07 into polity/book/02-making-of-constitution.html.")

    # Update tools/nodash.py to include subjects/polity/composite-visuals.html
    with open('tools/nodash.py', 'r', encoding='utf-8') as f:
        nodash_code = f.read()

    if 'composite-visuals.html' not in nodash_code:
        nodash_code = nodash_code.replace("'book/read.html',", "'book/read.html',\n    '../subjects/polity/composite-visuals.html',")
        with open('tools/nodash.py', 'w', encoding='utf-8') as f:
            f.write(nodash_code)
        print("Added composite-visuals.html to tools/nodash.py SURFACES.")

if __name__ == '__main__':
    main()

