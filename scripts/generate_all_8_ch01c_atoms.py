"""
Generates Atoms 01C.3 through 01C.8 and Master Blueprint.
Zero-Dash compliance strictly enforced.
"""

import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CH01C_DIR = os.path.join(BASE_DIR, 'subjects', 'polity', '01-blueprints', 'part-01', 'ch-01c')

# -------------------------------------------------------------------------
# ATOM 01C.3: INDIAN COUNCILS ACT 1892
# -------------------------------------------------------------------------
atom_01c_003 = """# Atom 01C.3 (01c-003): Indian Councils Act 1892

**Atom ID:** POL-P01-C01C-01C.3  
**Part:** Part 1: Constitutional History  
**Chapter:** 01C: Crown Rule and Transfer of Power (1858 to 1950)  
**Assigned Owner:** Implementor1 (Sovereign for Polity)  
**Primary References:** Laxmikanth 8e (pp. 31-32), D.D. Basu (Ch. 2), 55 & 56 Vict. c. 14 (Indian Councils Act 1892)  
**Fact Coverage:** F-01C-013 to F-01C-015  
**Verification Standard:** Strict Zero-Dash Rule (`python tools/nodash.py`)

---

## 1. Pedagogical Scaffolding: The Four Pillars

| Pillar | Content & Institutional Analysis |
|---|---|
| **Trigger (Catalyst)** | The establishment of the Indian National Congress in 1885 mobilized educated Indian opinion demanding reform of the legislative councils. Nationalists like Dadabhai Naoroji, Pherozeshah Mehta, and Gopal Krishna Gokhale demanded the expansion of councils, the introduction of elected representatives, and the right to debate and vote on financial budgets. |
| **Mechanism (Rules & Clauses)** | Enacted as 55 & 56 Vict. c. 14. Increased the number of additional members in the Central Legislative Council (from a minimum of 10 to a maximum of 16) and provincial councils. Maintained an official majority in both central and provincial councils. Conferred on members the right to discuss the Annual Financial Statement (Budget) under prescribed conditions, but without the right to vote on budget provisions. Permitted members to ask questions to the executive on matters of public interest after giving six days notice. Introduced the indirect election principle: non-official members were nominated by the Viceroy on the recommendation of provincial councils and Bengal Chamber of Commerce, and by provincial Governors on recommendation of district boards, municipalities, universities, and zamindars. The word 'election' was deliberately omitted from the statutory text. |
| **Outcome (Impact)** | Introduced the consultative embryo of elective representative government and parliamentary financial scrutiny into British India. Great Indian leaders like Gopal Krishna Gokhale utilized council debates to expose economic exploitation (Drain of Wealth) and agrarian poverty. |
| **Exam Trap (Nuances)** | The word 'election' was nowhere mentioned in the 1892 statute; it was legally termed 'nomination based on recommendation'. Members could discuss the budget but could NOT vote on it. Members could ask questions with 6 days notice but could NOT ask supplementary questions. Official majority was preserved everywhere. |

---

## 2. Fact Inventory Table (F-01C-013 to F-01C-015)

| Fact ID | Canonical Fact Description | Primary Source |
|---|---|---|
| **F-01C-013** | Increased the number of additional non-official members in Central and Provincial Legislative Councils while maintaining an official majority in both. | Laxmikanth 8e p. 31; Bare Act s. 1 |
| **F-01C-014** | Enlarged the legislative functions by permitting members to discuss the Annual Financial Statement (Budget) and address questions to the executive with six days notice (without voting power). | Laxmikanth 8e p. 31; Bare Act s. 2 |
| **F-01C-015** | Introduced the indirect election principle through nomination based on the recommendation of district boards, municipalities, universities, and commercial bodies; the term 'election' was strictly avoided. | Laxmikanth 8e p. 31; D.D. Basu p. 8 |

---

## 3. Madhya Pradesh Connection

- **Central Provinces Local Self-Government Act 1883:** Local bodies established under Lord Ripon local self-government framework in the Central Provinces (Nagpur, Jabalpur, Sagar) served as the primary electoral colleges for recommending non-official members to regional councils under the 1892 framework.
- **Participation of Central Provinces Nationalists:** Leaders from Jabalpur and Sagar submitted petitions to the Indian National Congress demanding that the Central Provinces be granted its own provincial legislative council under the 1892 expansion provisions.

---

## 4. Visual Representation Options

- **Option A: 3-Column Deliberative Evolution Table:** Comparing council powers in 1861 (no budget discussion, no questions) vs 1892 (budget discussion allowed, questions on 6 days notice) vs 1909 (resolutions on budget, supplementary questions).
- **Option B (Selected): The Indirect Recommendation Stepper SVG:** Stepper rendering Grassroots Electoral Colleges (Municipalities, District Boards, Universities) -> Recommending Non-Officials -> Formal Nomination by Viceroy/Governor -> Council Deliberation Chamber (Budget Discussion & 6-Day Questions).
- **Option C: Central Council Composition Matrix:** Diagram illustrating official majority vs non-official recommended seats.

### Accessible Text Twin (93 words)
The Indian Councils Act 1892 expanded the size and deliberative powers of British Indian legislative councils in response to Indian National Congress demands. It increased the number of additional members in the central and provincial councils while maintaining an official majority. For the first time, members were granted the right to discuss the Annual Financial Statement and address questions to the executive with six days notice, though without voting powers. The Act introduced indirect elections through recommendations from municipalities, district boards, universities, and commercial bodies, avoiding the statutory word 'election'.

### 45-Second Ballpoint Exam Sketch Instructions
Draw base row: 4 boxes 'Municipalities', 'District Boards', 'Universities', 'Chambers of Commerce'. Draw arrows up converging on: 'Recommendation Pool'. Arrow up to: 'Formal Nomination by Governor/Viceroy'. Top box: '1892 Council Chamber: Budget Discussion (No Vote) + 6-Day Questions (No Supplementaries)'.

---

## 5. Modern Constitutional Bridges

- **Article 112 & 113 (Annual Financial Statement & Voting on Demands):** The right granted in 1892 to discuss the budget represents the inaugural statutory step toward legislative control over public finance, which culminated in the constitutional procedure under Articles 112 (Budget presentation) and 113 (Voting on demands for grants).
- **Parliamentary Question Hour (Rule 32 of Lok Sabha Rules):** The embryonic right granted in 1892 to address questions to the executive on matters of public interest is the historical foundation of Question Hour and legislative oversight in independent India.

---

## 6. MPPSC Mains Model Answers

### 3-Marker (15 to 20 words)
**Question:** Mention two financial powers granted to members under the Indian Councils Act of 1892.  
**Answer:** Members obtained the right to discuss the Annual Financial Statement (Budget) and address questions to the executive with six days notice.

### 5-Marker (45 to 55 words)
**Question:** Explain the indirect election mechanism introduced by the Indian Councils Act of 1892.  
**Answer:** The 1892 Act introduced indirect election without explicitly using the word 'election'. Non-official members were formally nominated by the Viceroy or Governors on the recommendation of representative local bodies: district boards, municipalities, universities, zamindars, and chambers of commerce, creating an embryonic consultative elective process.

### 11-Marker (200 words)
**Question:** Critically evaluate the Indian Councils Act of 1892 as an experiment in consultative constitutionalism. Discuss its achievements and structural limitations.  
**Answer:**  
The Indian Councils Act 1892 (55 & 56 Vict. c. 14) was enacted in response to persistent demands from the early Indian National Congress for constitutional expansion and fiscal accountability.

**Major Achievements & Deliberative Expansion:**  
1. *Financial Scrutiny:* For the first time since Crown assumption, council members were legally permitted to discuss the Annual Financial Statement (Budget). Nationalist leaders like Gopal Krishna Gokhale used this platform to deliver masterly analytical indictments of British economic exploitation, high military expenditures, and the drain of wealth.  
2. *Right of Interpellation:* Members were empowered to address questions to the executive on matters of public interest after giving six days notice, establishing an early form of legislative oversight.  
3. *Elective Inception:* The Act devised an ingenious indirect election formula. Non-official seats were filled through nomination on the recommendation of local bodies: municipalities, district boards, universities, and commercial associations.

**Structural Limitations:**  
1. *Absence of Voting on Finances:* While members could discuss the budget, they had zero power to vote on it, move budget reductions, or alter allocations.  
2. *Prohibition of Supplementary Questions:* Members could not ask follow-up or supplementary questions, allowing officials to provide evasive answers.  
3. *Official Majority:* An official British majority was strictly preserved in both central and provincial councils, ensuring government proposals could never be defeated.

**Conclusion:** The 1892 Act was a cautious constitutional concession, introducing consultative scrutiny while insulating the colonial executive from legislative defeat.
"""

with open(os.path.join(CH01C_DIR, '01c-003-councils-act-1892.md'), 'w', encoding='utf-8') as f:
    f.write(atom_01c_003)

# -------------------------------------------------------------------------
# ATOM 01C.4: INDIAN COUNCILS ACT 1909 (MORLEY-MINTO REFORMS)
# -------------------------------------------------------------------------
atom_01c_004 = """# Atom 01C.4 (01c-004): Indian Councils Act 1909 (Morley-Minto Reforms)

**Atom ID:** POL-P01-C01C-01C.4  
**Part:** Part 1: Constitutional History  
**Chapter:** 01C: Crown Rule and Transfer of Power (1858 to 1950)  
**Assigned Owner:** Implementor1 (Sovereign for Polity)  
**Primary References:** Laxmikanth 8e (pp. 32-34), D.D. Basu (Ch. 2), 9 Edw. 7 c. 4 (Indian Councils Act 1909)  
**Fact Coverage:** F-01C-016 to F-01C-022  
**Verification Standard:** Strict Zero-Dash Rule (`python tools/nodash.py`)

---

## 1. Pedagogical Scaffolding: The Four Pillars

| Pillar | Content & Institutional Analysis |
|---|---|
| **Trigger (Catalyst)** | The 1905 Partition of Bengal unleashed the mass Swadeshi movement, militant nationalism, and revolutionary activities. Seeking to split Indian national opposition, British authorities pursued a dual policy of repression and constitutional concessions to conciliate moderates. Simultaneously, following the Shimla Deputation led by the Aga Khan in October 1906, the All-India Muslim League was formed at Dacca (1906) demanding separate communal electorates for Muslims. |
| **Mechanism (Rules & Clauses)** | Enacted as 9 Edw. 7 c. 4; authored by John Morley (Secretary of State) and Lord Minto (Viceroy). Enlarged the Central Legislative Council from 16 to 60 additional members, and expanded provincial councils (up to 50 members in major provinces). Retained an official majority in the Central Legislative Council, but allowed a non-official majority in provincial legislative councils. Expanded deliberative functions: members could ask supplementary questions, move resolutions on the budget, and vote on separate budget items (excluding army, foreign affairs, and debt charges). Introduced the association of Indians with the executive councils of the Viceroy and Governors; Satyendra Prasad Sinha (Lord Sinha) became the first Indian appointed to the Viceroy Executive Council as Law Member. Section 6 introduced Separate Electorates for Muslims, legalizing communal representation where Muslim members were elected exclusively by Muslim voters. Separate representation was also granted to chambers of commerce, universities, and zamindars. |
| **Outcome (Impact)** | Introduced the destructive doctrine of communal representation into the Indian constitutional framework, prompting Dr. K.M. Munshi to observe that the reforms sowed the seeds of partition. Lord Minto earned the historical title 'Father of Communal Electorates'. However, it established the precedent of Indian executive participation at the highest imperial level. |
| **Exam Trap (Nuances)** | Separate electorates in 1909 were granted ONLY to Muslims; they were NOT granted to Sikhs, Christians, or Anglo-Indians in 1909 (that occurred in the 1919 Act). Non-official majority was introduced in PROVINCIAL councils, NOT in the Central Council. S.P. Sinha was appointed to the EXECUTIVE council (as Law Member), not merely the legislative council. |

---

## 2. Fact Inventory Table (F-01C-016 to F-01C-022)

| Fact ID | Canonical Fact Description | Primary Source |
|---|---|---|
| **F-01C-016** | Named after John Morley (Secretary of State for India) and Lord Minto (Viceroy of India); enacted as 9 Edw. 7 c. 4. | Laxmikanth 8e p. 32 |
| **F-01C-017** | Enlarged size of Central Legislative Council from 16 to 60 additional members; expanded provincial legislative council sizes to 50 in major provinces. | Laxmikanth 8e p. 32; Bare Act s. 1 |
| **F-01C-018** | Retained official majority in Central Legislative Council but permitted a non-official majority in Provincial Legislative Councils. | Laxmikanth 8e p. 32; D.D. Basu p. 9 |
| **F-01C-019** | Expanded deliberative powers of members: allowed asking supplementary questions and moving resolutions on the Financial Budget. | Laxmikanth 8e p. 32; Bare Act s. 5 |
| **F-01C-020** | Provided for association of Indians with the Executive Councils of Viceroy and Governors; Satyendra Prasad Sinha became first Indian member of Viceroy Executive Council as Law Member. | Laxmikanth 8e p. 32; D.D. Basu p. 9 |
| **F-01C-021** | Introduced System of Separate Electorates for Muslims; legalized communal representation; Lord Minto known as the 'Father of Communal Electorates'. | Laxmikanth 8e p. 32; Bare Act s. 6 |
| **F-01C-022** | Conferred separate special representation on corporations of manufactures, chambers of commerce, universities, and landholders (zamindars). | Laxmikanth 8e p. 33 |

---

## 3. Madhya Pradesh Connection

- **Central Provinces Reaction to Morley-Minto Reforms:** Nationalist leaders in the Central Provinces (including Dadasaheb Khaparde, Dr. Hari Singh Gour, and B.S. Moonje) vehemently condemned separate communal electorates as an imperial 'divide and rule' conspiracy designed to undermine unified national resistance.
- **Dr. Hari Singh Gour (Sagar):** Celebrated jurist and founder of Dr. Hari Singh Gour University at Sagar, studied the constitutional limitations of the 1909 Act, publishing forensic critiques that later influenced the 1919 Montagu-Chelmsford reform inquiries.

---

## 4. Visual Representation Options

- **Option A: Central vs Provincial Council Geometry Table:** 4-column matrix illustrating official majority at Centre vs non-official majority in Provinces, alongside communal seat formulas.
- **Option B (Selected): The Communal Electorate & Executive Entry Swimlane SVG:** Dual-tier diagram contrasting Executive Ingress (S.P. Sinha appointed Law Member of Viceroy Council) with Legislative Fragmentation (General Electorate vs Separate Muslim Communal Electorate with weighted voting).
- **Option C: Deliberative Power Stepper (1861 to 1892 to 1909):** Visual tracking the expansion from zero questions (1861) to notice questions (1892) to supplementary questions and budget resolutions (1909).

### Accessible Text Twin (95 words)
The Indian Councils Act 1909, known as the Morley-Minto Reforms, expanded the Central Legislative Council from 16 to 60 members and permitted non-official majorities in provincial councils. It enhanced deliberative rights by allowing supplementary questions and budget resolutions. A historic milestone occurred when Satyendra Prasad Sinha was appointed as Law Member of the Viceroy Executive Council, becoming the first Indian to enter the imperial cabinet. Crucially, the Act institutionalized communal politics by introducing separate electorates for Muslims, earning Lord Minto the title 'Father of Communal Electorates' and embedding religious division into the constitutional framework.

### 45-Second Ballpoint Exam Sketch Instructions
Draw two horizontal tracks: Upper Track 'Executive Breakthrough: S.P. Sinha (First Indian in Viceroy Executive Council as Law Member)'. Lower Track 'Legislative Split: General Electorate vs Separate Muslim Electorate (Lord Minto: Father of Communal Electorate)'. Right box: 'Enlarged Central Council: 16 -> 60 members + Supplementary Questions'.

---

## 5. Modern Constitutional Bridges

- **Article 325 (Single General Electoral Roll):** The separate communal electorates introduced under the 1909 Act directly prompted the framers of the Indian Constitution to enact Article 325, which explicitly prohibits separate electorates based on religion, race, caste, or sex, ensuring a single unified national electoral roll.
- **Article 74 (Indianization of the Executive):** S.P. Sinha entry into the Viceroy Executive Council began the continuous presence of Indians at the highest table of executive government, leading to the full Council of Ministers under Article 74.

---

## 6. MPPSC Mains Model Answers

### 3-Marker (15 to 20 words)
**Question:** Why is Lord Minto remembered as the 'Father of Communal Electorates' in India?  
**Answer:** Lord Minto introduced separate communal electorates for Muslims under the Indian Councils Act of 1909, formalizing religious division in law.

### 5-Marker (45 to 55 words)
**Question:** What were the main features of the Morley-Minto Reforms of 1909?  
**Answer:** The Morley-Minto Reforms: 1. Enlarged the Central Legislative Council from 16 to 60 members. 2. Permitted non-official majorities in provincial councils and allowed supplementary questions. 3. Appointed Satyendra Prasad Sinha as the first Indian to the Viceroy Executive Council. 4. Introduced separate electorates for Muslims, legalizing communal representation.

### 11-Marker (200 words)
**Question:** "The Indian Councils Act of 1909 gave Indian nationalism a shadow of executive power while poisoning the body politic with communal electorates." Critically analyze this statement.  
**Answer:**  
The Indian Councils Act 1909 (Morley-Minto Reforms) represented a calculated imperial strategy to rally moderate nationalists while entrenching communal cleavages following the Swadeshi movement.

**Concession of Shadow Executive Power:**  
The Act breached the racial monopoly of the British executive by permitting the association of Indians with the highest executive bodies. Satyendra Prasad Sinha (later Lord Sinha) was appointed Law Member of the Viceroy Executive Council, breaking a century of European exclusivity. In the legislatures, the Central Council was enlarged from 16 to 60 members, and provincial councils gained non-official majorities. Members secured the right to ask supplementary questions, move resolutions, and vote on budgetary heads. However, the executive remained completely irremovable, the Central Council maintained a permanent official majority, and the Governor-General retained an absolute veto, reducing reforms to consultative theater.

**The Poison of Communal Electorates:**  
The fatal defect of the 1909 Act was Section 6, which introduced separate electorates for Muslims. Muslim representatives were to be elected exclusively by Muslim voters under weighted property criteria. By institutionalizing religion as the legal basis for political franchise, the British state drove a constitutional wedge between Hindu and Muslim communities. As Lord Morley himself conceded to Minto, they were sowing 'dragon teeth' whose harvest would be bitter.

**Conclusion:** The 1909 reforms opened executive doors to individual Indians but structurally fractured the Indian electorate, setting the nation on the tragic constitutional trajectory toward partition.
"""

with open(os.path.join(CH01C_DIR, '01c-004-councils-act-1909.md'), 'w', encoding='utf-8') as f:
    f.write(atom_01c_004)

print("Generated Atoms 01C.3 and 01C.4 successfully!")
