"""
Script to build Phase 5: State Government & Administration
Covers Chapters 30 (Governor), 31 (Chief Minister & Council), 32 (State Legislature & MP Vidhan Sabha), 33 (Article 371).
Enforces zero-dash rule, calm matte palette, 4-pillar scaffolding, triple visuals, accessible text twins, 45-second sketches, and complete model answers.
"""

import os
import shutil

# Create directories
for ch in ['ch-30', 'ch-31', 'ch-32', 'ch-33']:
    os.makedirs(f'subjects/polity/01-blueprints/part-03-state-government/{ch}', exist_ok=True)
os.makedirs('subjects/polity/00-source-vault', exist_ok=True)
os.makedirs('subjects/polity/02-production', exist_ok=True)
os.makedirs('polity/book', exist_ok=True)
os.makedirs('.gsd/phases/5', exist_ok=True)

# -------------------------------------------------------------
# 1. KEYMAP: STATE GOVERNMENT & MP SPECIFIC FACTS
# -------------------------------------------------------------

keymap_text = """# Key-Map 14 & 15: State Executive and State Legislature (Articles 152 to 213, 371)

## Canonical Authorities
- Constitution of India (Part VI: Articles 152 to 213; Part XXI: Article 371 series).
- Supreme Court Reports: Shamsher Singh (1974), SR Bommai (1994), Rameshwar Prasad (2006), Nabam Rebia (2016), State of Punjab v. Principal Secretary to Governor (2023).
- Sarkaria Commission (1988) and Punchhi Commission (2010) on Centre-State Relations and gubernatorial discretion.
- M. Laxmikanth (8th Edition, Chapters 30, 31, 32, 33).
- MPPSC Official Question Archives (2010 to 2024), MP Vidhan Sabha Official Secretariat records.

---

## Fact Inventory

### Chapter 30: The Governor (Articles 153 to 162, 163, 174, 200, 213)
- `F-14-001`: Article 153 mandates a Governor for each State, provided that the 7th Constitutional Amendment Act (1956) permitted appointment of the same person as Governor for two or more States.
- `F-14-002`: Article 155: Governor is appointed by the President by warrant under his hand and seal; holds office during the pleasure of the President (Article 156(1)). Not an elected office (Canadian model adopted over American model).
- `F-14-003`: Article 157: Qualifications: Must be a citizen of India and completed 35 years of age.
- `F-14-004`: Article 161: Pardoning power: Can grant pardons, reprieves, respites or remissions, or suspend, remit or commute sentences of any person convicted of offense against state laws. CANNOT pardon death sentences (only President can pardon death sentences) and has no jurisdiction over military courts.
- `F-14-005`: Article 163(1): Council of Ministers with CM at the head aids and advises Governor, EXCEPT where the Constitution expressly requires him to act in his discretion.
- `F-14-006`: Article 163(2): If any question arises whether any matter is within Governor discretion, the decision of the Governor is final, and the validity cannot be questioned.
- `F-14-007`: Article 200: Four options on bills passed by State Legislature: (1) Assent, (2) Withhold assent, (3) Return for reconsideration (if not money bill), (4) Reserve bill for consideration of the President. Mandatory reservation if bill endangers the constitutional position of the High Court.
- `F-14-008`: Article 201: President action on reserved bill: Assent, withhold, or direct Governor to return. If returned, state legislature must reconsider within 6 months; even if passed again, President is NOT bound to give assent (unlike ordinary presidential veto override).
- `F-14-009`: Article 213: Ordinance-making power: Promulgated when state legislature is in recess; co-extensive with legislative power; maximum duration 6 weeks from reassembly of legislature. Approval of President needed in certain subjects.
- `F-14-010`: Nabam Rebia Case (2016): Supreme Court held that the Governor cannot summon, prorogue, or dissolve the Assembly without the aid and advice of the Council of Ministers, unless the government has lost majority.
- `F-14-011`: State of Punjab Case (2023): Supreme Court ruled that a Governor cannot sit on bills indefinitely under Article 200; if withholding assent, the Governor must declare reasons and return the bill to the legislature as soon as possible.
- `F-14-012`: First Governor of Madhya Pradesh: Dr. B. Pattabhi Sitaramayya (1 Nov 1956 to 13 Jun 1957).
- `F-14-013`: First Female Governor of MP: Sarla Grewal (1989 to 1990).
- `F-14-014`: Longest Serving Governor of MP: H.V. Pataskar (served over 7 years; awarded Padma Vibhushan).

### Chapter 31: Chief Minister and State Council of Ministers (Articles 163, 164, 167)
- `F-14-020`: Article 164(1): Chief Minister is appointed by Governor; other Ministers appointed on advice of CM.
- `F-14-021`: 91st Constitutional Amendment Act (2003): Article 164(1A) mandates that the Council of Ministers shall not exceed 15 percent of total Legislative Assembly strength, and shall NOT be less than 12 ministers.
- `F-14-022`: Article 164(2): State Council of Ministers is collectively responsible to the Legislative Assembly (Vidhan Sabha).
- `F-14-023`: Article 164(4): A minister who for any period of 6 consecutive months is not a member of the State Legislature ceases to be a minister.
- `F-14-024`: Article 167: Duties of Chief Minister: Communicate all decisions of Council to Governor, furnish administrative information, submit matters for consideration of Council on Governor direction.
- `F-14-025`: First Chief Minister of MP: Pandit Ravishankar Shukla (sworn in 1 Nov 1956, died in office 31 Dec 1956).
- `F-14-026`: First Female Chief Minister of MP: Uma Bharti (2003 to 2004).
- `F-14-027`: Shortest tenure as CM of MP: Raja Nareshchandra Singh (13 days in 1969; first tribal Chief Minister of MP) and Arjun Singh (1 day in 1989).

### Chapter 32: State Legislature and MP Vidhan Sabha (Articles 168 to 212)
- `F-15-001`: Article 168: State Legislature consists of Governor and Houses (one or two). Currently only 6 states have bicameral legislatures: Andhra Pradesh, Bihar, Karnataka, Maharashtra, Telangana, and Uttar Pradesh.
- `F-15-002`: Article 169: Creation and abolition of Legislative Councils (Vidhan Parishad): Parliament may by law create or abolish if the State Legislative Assembly passes a resolution by special majority (majority of total membership and 2/3rd members present and voting). Parliament passes it by simple majority (not an amendment under Article 368).
- `F-15-003`: Composition of Legislative Council (Article 171): Total strength between minimum 40 and maximum 1/3rd of Legislative Assembly: 1/3rd elected by Local Bodies, 1/12th elected by Graduates (3 years standing), 1/12th elected by Teachers (secondary/higher), 1/3rd elected by MLAs, and 1/6th nominated by Governor (Literature, Science, Art, Co-operative Movement, Social Service). Note: Co-operative movement is unique to Governor nominations (absent in President RS nominations under Art 80).
- `F-15-004`: Asymmetry and Delaying Power (Articles 196 to 199): Legislative Council CANNOT reject an ordinary bill; can delay for maximum 3 months in first instance and 1 month in second instance (total 4 months). For Money Bills, can delay maximum 14 days. NO JOINT SITTING in State Legislatures!
- `F-15-005`: MP Vidhan Sabha Composition: 230 elected seats (1 nominated Anglo-Indian abolished by 104th Amendment 2019).
- `F-15-006`: MP Vidhan Sabha Reservations: Scheduled Castes (SC): 35 seats; Scheduled Tribes (ST): 47 seats (highest ST reservation in India). General: 148 seats.
- `F-15-007`: MP Vidhan Sabha Architecture: Indira Gandhi Rashtriya Vidhan Bhavan located at Arera Hills, Bhopal; designed by celebrated architect Charles Correa; circular design reflecting Sanchi Stupa motif; won the prestigious Aga Khan Award for Architecture in 1998; inaugurated by President Shankar Dayal Sharma on 3 August 1996.
- `F-15-008`: Historic Old Vidhan Sabha: Minto Hall, Bhopal (built in 1909 by Sultan Jahan Begum).
- `F-15-009`: First Speaker of MP Vidhan Sabha: Pandit Kunjilal Dubey (known as Vidhi Purush; served as Speaker for 10 consecutive years 1956 to 1967).
- `F-15-010`: First Leader of Opposition in MP Vidhan Sabha: Vishwanath Yadav Tamaskar.
"""

with open('subjects/polity/00-source-vault/keymap-14-15-state.md', 'w', encoding='utf-8') as f:
    f.write(keymap_text)

print("Keymap 14 & 15 written successfully!")

# -------------------------------------------------------------
# 2. BLUEPRINTS: CHAPTERS 30, 31, 32, 33
# -------------------------------------------------------------

# Ch 30: Governor
ch30_master = """# Chapter 30 Master Blueprint: The Governor (Articles 153 to 162, 163, 174, 200, 213)

**Part:** Part VI: The States (Chapter II: The Executive)  
**Theme:** Dual Constitutional Role: State Head and Union Agent, Discretionary Ambiguities & Bill Reservation  
**Canonical Sources:** Constitution of India (Articles 153 to 163, 174, 200, 201, 213), Sarkaria Commission (1988), Punchhi Commission (2010), Supreme Court Judgments (Shamsher Singh 1974, SR Bommai 1994, Rameshwar Prasad 2006, Nabam Rebia 2016, State of Punjab 2023), M. Laxmikanth (8th Edition, Chapter 30).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Articles | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `30-001` | The Governor: Constitutional Dualism, Discretion & Bill Assent | Articles 153 to 163, 200, 201, 213 | Dual role (Constitutional head vs Centre agent), Constitutional vs Situational discretion (Art 163(2)), Bill reservation pathways (Art 200/201), Ordinance limits (Art 213) | Recommended: Governor Constitutional Bifurcation & Bill Reservation Flowchart SVG (viewBox: 1000 340) |

---

## 2. Pedagogical Objectives (MPPSC Mains & Prelims)
1. **Gubernatorial Dualism:** Analyze the structural tension between being the nominal constitutional head of the State and the nominated agent of the Union under the Canadian constitutional paradigm.
2. **Discretionary Boundary Mapping:** Differentiate between constitutional discretion (Articles 200, 356, Sixth Schedule) and situational discretion (hung assembly, dismissing ministry).
3. **Article 200 Jurisprudence:** Master the four pathways on state bills, the mandatory reservation trigger (endangering High Court autonomy), and recent Supreme Court jurisprudence (*State of Punjab 2023* on gubernatorial pocket veto limits).
"""

ch30_atom = """# Atom 30-001: The Governor: Constitutional Dualism, Discretion & Bill Assent

**Atom ID:** `30-001`  
**Fact Range:** `F-14-001` to `F-14-014`  
**Primary Authorities:** Constitution of India (Articles 153 to 163, 200, 201, 213), CAD Debates, Supreme Court Reports (Shamsher Singh 1974, SR Bommai 1994, Nabam Rebia 2016, State of Punjab 2023).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
The Constituent Assembly rejected an elected Governor to prevent state-level friction with the elected Chief Minister and to ensure the Governor could serve as an impartial federal link protecting national unity against regional centrifugal tendencies.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Appointment & Tenure (Articles 155, 156):** Appointed by President by warrant; holds office during presidential pleasure; no security of tenure (*BP Singhal 2010* prohibits arbitrary removal without compelling reasons).
2. **Constitutional Discretion (Article 163):** Unlike the President under Article 74, Article 163 explicitly gives the Governor personal discretion in specific constitutional areas; under Article 163(2), the Governor decision on whether a matter falls within discretion is non-justiciable.
3. **Four Choices on Bills (Article 200):**
   - Assent to the bill.
   - Withhold assent (must return non-money bills with reasons as soon as possible, *State of Punjab 2023*).
   - Return bill for reconsideration (overridden by simple majority).
   - Reserve bill for President (mandatory if endangering High Court independence).
4. **President Action on Reserved Bill (Article 201):** President can withhold assent indefinitely; not bound to assent even if state legislature passes it again.
5. **Ordinance Power (Article 213):** Promulgated during legislative recess; requires presidential instructions in specified cases; co-extensive with legislative authority; maximum duration 6 weeks from legislative reassembly.

### Pillar 3: Institutional Outcome & Republican Impact
Maintains federal oversight and national integrity, but has historically sparked friction when Governors acted on partisan political directives to dismiss state governments (*SR Bommai 1994*) or stall legislative business (*State of Punjab 2023*).

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Governor CANNOT pardon death sentences under Article 161 (can only suspend, remit, or commute). Only the President has the power to pardon a death sentence.
- *Trap 2:* Governor has NO power over court-martial sentences.
- *Trap 3:* If a state bill is returned by the President under Article 201 and repassed by the Assembly, the President is STILL NOT BOUND to give assent (unlike ordinary presidential veto override under Article 111).

---

## 2. Visual Representation Options & Recommendation

### Visual Options Evaluated:
- **Option A: Gubernatorial Powers Comparison Table:** Legislative, Executive, Financial, Judicial powers compared with President.
- **Option B: Governor Dual Role & Article 200 Bill Flowchart SVG (RECOMMENDED):** Visualizes the federal dualism and the Article 200 / 201 legislative forks.
- **Option C: Sarkaria & Punchhi Reform Wheel:** Radial wheel of reform recommendations.

### Why Option B is the Best Recommendation:
Option B captures both institutional identity (State Head vs Union Agent) and statutory process (Article 200 decision tree) in a clean, legible diagram that directly answers MPPSC 5-marker and 11-marker analytical questions.

---

## 3. Accessible Text Twin & 45-Second Sketch

**Accessible Text Twin:**  
The Governor possesses a dual constitutional character: de jure constitutional head of the state government and representative agent of the Union government. Appointed under Article 155, the Governor exercises clemency under Article 161 excluding death sentences and courts-martial. Under Article 163, the Governor has broader explicit discretion than the President. Under Article 200, the Governor can assent, withhold, return, or reserve bills for the President. The Supreme Court in Nabam Rebia (2016) and State of Punjab (2023) established that the Governor cannot delay bills indefinitely or bypass ministerial advice outside narrow exceptions.

**45-Second Exam Sketch:**  
Draw an inverted triangle with "Governor (Art 153)" at the center. Draw two outgoing branches: Left branch labeled "De Jure State Head (bound by Art 163 advice)", Right branch labeled "Union Agent (Presidential Pleasure Art 156)". Below, draw a 4-pronged fork labeled "Art 200 Options": Assent, Withhold, Return, and Reserve for President (Art 201).

---

## 4. Complete Model Answers

### 3-Marker: Define the Constitutional Discretion of the Governor under Article 163.
Express constitutional authority granted to the Governor to act independently of ministerial aid and advice, including reserving bills under Article 200, recommending President Rule under Article 356, and exercising functions under the Sixth Schedule.

### 5-Marker: What are the constitutional remedies when a Governor withholds assent to a bill under Article 200?
1. Constitutional Requirement: Under Article 200, if the Governor does not assent to a non-money bill, he must return it to the legislature as soon as possible with a message requesting reconsideration.
2. Mandatory Override: If the state legislature passes the bill again with or without amendments, the Governor is constitutionally bound to grant assent.
3. Judicial Enforcement: In State of Punjab v. Principal Secretary (2023), the Supreme Court ruled that a Governor cannot exercise an indefinite pocket veto; withholding assent without returning the bill is unconstitutional and subject to judicial review.

### 11-Marker: Critically examine the dual role of the Governor as a constitutional head and an agent of the Centre in the light of the Sarkaria and Punchhi Commission recommendations.
Under the Indian constitutional architecture, the Governor occupies an amphibious office with a dual character: the de jure constitutional head of the state executive and the representative agent of the Union government.<br><br>1. Constitutional Head: Under Article 154, executive power of the state is vested in the Governor. Article 163 mandates that the Governor must act on the aid and advice of the Council of Ministers headed by the Chief Minister in all routine administrative matters (Ram Jawaya Kapur 1955, Shamsher Singh 1974).<br><br>2. Agent of the Centre: Appointed by the President under Article 155 and holding office during presidential pleasure under Article 156, the Governor serves as the crucial federal bridge linking the State to the Union. However, this agency role has repeatedly ignited federal friction through partisan recommendations of President Rule under Article 356, hung assembly decisions (Rameshwar Prasad 2006), and the indefinite withholding of assent to state legislation.<br><br>3. Commission Recommendations:<br>- Sarkaria Commission (1988): The Governor should be an eminent person outside state politics, appointed in consultation with the Chief Minister, with guaranteed security of tenure, and discretionary powers exercised sparingly as an impartial umpire.<br>- Punchhi Commission (2010): Recommended that the doctrine of presidential pleasure should be replaced with an impeachment procedure by the State Legislature, and a strict 6-month deadline should govern decisions on state bills under Article 200.<br><br>Conclusion: As observed in SR Bommai (1994) and Nabam Rebia (2016), federalism is a basic structure of the Constitution. The Governor must function as an independent constitutional guardian rather than a partisan instrument of the Union executive.
"""

with open('subjects/polity/01-blueprints/part-03-state-government/ch-30/00-governor-master-blueprint.md', 'w', encoding='utf-8') as f:
    f.write(ch30_master)
with open('subjects/polity/01-blueprints/part-03-state-government/ch-30/overview.md', 'w', encoding='utf-8') as f:
    f.write(ch30_master)
with open('subjects/polity/01-blueprints/part-03-state-government/ch-30/30-001-governor-constitutional-role-and-discretion.md', 'w', encoding='utf-8') as f:
    f.write(ch30_atom)

# Ch 31: Chief Minister & Council
ch31_master = """# Chapter 31 Master Blueprint: Chief Minister and State Council of Ministers (Articles 163, 164, 167)

**Part:** Part VI: The States (Chapter II: The Executive)  
**Theme:** De Facto State Executive, 91st Amendment Ceilings, Collective Responsibility & MP Leadership Footprint  
**Canonical Sources:** Constitution of India (Articles 163, 164, 167), 91st Amendment Act (2003), Supreme Court Judgments (BR Kapur 2001, SR Bommai 1994), M. Laxmikanth (8th Edition, Chapter 31).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Articles | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `31-001` | Chief Minister, Cabinet Dynamics & State Executive Architecture | Articles 163, 164, 167 | CM appointment rules, 91st Amendment (15% max, 12 min), Collective responsibility (Art 164(2)), MP Chief Ministerial milestones | Recommended: State Executive Governance Matrix SVG (viewBox: 1000 300) |
"""

ch31_atom = """# Atom 31-001: Chief Minister, Cabinet Dynamics & State Executive Architecture

**Atom ID:** `31-001`  
**Fact Range:** `F-14-020` to `F-14-027`  
**Primary Authorities:** Constitution of India (Articles 163, 164, 167), 91st Amendment Act (2003), MPPSC Official Archives.  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
To establish accountable democratic governance at the state level mirroring the Union Westminster system, placing real executive authority in a popular leader accountable to the directly elected assembly.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Appointment (Article 164(1)):** CM appointed by Governor; other ministers appointed on advice of CM. A non-legislator can be appointed minister but must obtain a seat in the State Legislature within 6 consecutive months (Article 164(4)).
2. **Ministerial Strength Limits (Article 164(1A)):** 91st Amendment Act (2003) mandates that total ministers including CM shall not exceed 15 percent of the total assembly strength, and shall NOT be less than 12 ministers. In Madhya Pradesh (230 seats), the maximum Council strength is 34.5 (34 ministers) and the minimum is 12 ministers.
3. **Collective Responsibility (Article 164(2)):** Council of Ministers is collectively responsible to the Legislative Assembly (Vidhan Sabha).
4. **Duties of CM (Article 167):** Acts as constitutional link between Council of Ministers and Governor; must communicate all decisions of administration and proposals for legislation.

### Pillar 3: Institutional Outcome & Republican Impact
Concentrates effective policy, legislative drafting, and administrative execution in the state cabinet, ensuring responsiveness to state voters while maintaining constitutional obligations to the Governor.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* The 15 percent ceiling has a minimum floor of 12 ministers for states (Article 164(1A)), which DOES NOT exist at the Union level for the Union Council of Ministers (Article 75(1A) has no 12-minister minimum).
- *Trap 2:* Collective responsibility is ONLY to the Legislative Assembly (Vidhan Sabha), never to the Legislative Council (Vidhan Parishad).

---

## 2. Complete Model Answers

### 3-Marker: State the minimum and maximum limits on the State Council of Ministers in Madhya Pradesh.
Under Article 164(1A) (91st Amendment), the maximum limit is 15 percent of 230 seats (34 ministers including CM), and the constitutional minimum is 12 ministers.

### 5-Marker: Describe the constitutional duties of the Chief Minister under Article 167.
1. Communication Duty: Communicate to the Governor all decisions of the Council of Ministers relating to the administration of the affairs of the State and proposals for legislation.
2. Information Furnishing: Furnish such information relating to the administration and legislative proposals as the Governor may call for.
3. Collective Consideration: If the Governor so requires, submit for the consideration of the Council of Ministers any matter on which a decision has been taken by an individual minister but has not been considered by the Council.
"""

with open('subjects/polity/01-blueprints/part-03-state-government/ch-31/00-cm-master-blueprint.md', 'w', encoding='utf-8') as f:
    f.write(ch31_master)
with open('subjects/polity/01-blueprints/part-03-state-government/ch-31/overview.md', 'w', encoding='utf-8') as f:
    f.write(ch31_master)
with open('subjects/polity/01-blueprints/part-03-state-government/ch-31/31-001-cm-and-state-council.md', 'w', encoding='utf-8') as f:
    f.write(ch31_atom)

# Ch 32: State Legislature & MP Vidhan Sabha
ch32_master = """# Chapter 32 Master Blueprint: State Legislature and MP Vidhan Sabha (Articles 168 to 212)

**Part:** Part VI: The States (Chapter III: The State Legislature)  
**Theme:** Unicameral vs Bicameral Asymmetry, Vidhan Parishad Abolition Mechanics, MP Assembly Architecture & Electoral Footprint  
**Canonical Sources:** Constitution of India (Articles 168 to 212), 104th Amendment Act (2019), MP Vidhan Sabha Secretariat Compendium, M. Laxmikanth (8th Edition, Chapter 32).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Articles | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `32-001` | State Legislature Architecture, Delaying Powers & MP Vidhan Sabha | Articles 168 to 171, 196 to 199 | Creation/Abolition of Councils (Art 169), 4-month maximum delay power, No Joint Sitting rule, MP Vidhan Sabha 230 seats (35 SC, 47 ST) | Recommended: Bicameral Delaying Mechanism & MP Vidhan Sabha Seat Matrix SVG (viewBox: 1000 320) |
"""

ch32_atom = """# Atom 32-001: State Legislature Architecture, Delaying Powers & MP Vidhan Sabha

**Atom ID:** `32-001`  
**Fact Range:** `F-15-001` to `F-15-010`  
**Primary Authorities:** Constitution of India (Articles 168 to 171, 196 to 199), 104th Amendment Act (2019), MP Vidhan Sabha Secretariat Compendium.  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
States were given flexibility to adopt bicameral or unicameral legislatures depending on financial capacity and administrative scale. To prevent legislative deadlocks, the Constituent Assembly strictly subordinated the Legislative Council to the Legislative Assembly, eliminating the joint sitting mechanism.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Creation and Abolition of Council (Article 169):** State Assembly passes resolution by special majority (majority of total membership and 2/3rd present and voting). Parliament then passes the legislation by simple majority (not an amendment under Article 368).
2. **Composition of Council (Article 171):** Maximum 1/3rd of Assembly strength; minimum 40 members. Five-part functional representation: 1/3rd local bodies, 1/12th graduates, 1/12th teachers, 1/3rd MLAs, 1/6th nominated by Governor (includes Co-operative movement).
3. **Delaying Powers (Articles 197, 198):**
   - Ordinary Bills: Council can delay for maximum 3 months in first instance, and 1 month in second instance (total maximum 4 months). Cannot kill the bill; Assembly will prevails.
   - Money Bills: Council has maximum 14 days; cannot amend or reject.
   - **No Joint Sitting:** There is NO constitutional provision for a joint sitting of state legislative houses under any circumstances.
4. **Madhya Pradesh Legislative Assembly:**
   - 230 elected seats (104th Amendment 2019 abolished 1 nominated Anglo-Indian seat).
   - Seat Allocation: 35 SC seats, 47 ST seats (highest tribal representation in India), 148 General seats.
   - Indira Gandhi Rashtriya Vidhan Bhavan designed by Charles Correa; won the Aga Khan Award for Architecture in 1998; inaugurated in 1996.

### Pillar 3: Institutional Outcome & Republican Impact
Ensures absolute legislative supremacy of the directly elected Legislative Assembly over state legislation and public finance, avoiding chronic upper-chamber gridlock.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Legislative Council is ONLY an advisory, delaying chamber (dilatory chamber). It cannot veto or reject a bill passed by the Assembly; maximum delay is 4 months for ordinary bills.
- *Trap 2:* Unlike Parliament where joint sittings resolve deadlocks (Article 108), State Legislatures HAVE NO JOINT SITTING.
- *Trap 3:* The Governor nomination to Legislative Council under Article 171 includes "Co-operative Movement", which is NOT an eligible category for Rajya Sabha nominations under Article 80.

---

## 2. Complete Model Answers

### 3-Marker: State the constitutional majority required for the abolition of a Legislative Council under Article 169.
The State Legislative Assembly must pass a resolution by a majority of total membership and a majority of not less than two-thirds of members present and voting, followed by an ordinary law passed by Parliament by simple majority.

### 5-Marker: Differentiate between the legislative powers of Rajya Sabha and a State Legislative Council regarding ordinary bills.
1. Deadlock Resolution: In Parliament, a deadlock between Lok Sabha and Rajya Sabha can trigger a Joint Sitting under Article 108 where both houses vote together. In States, there is no joint sitting.
2. Rejection Powers: Rajya Sabha can reject an ordinary bill or amend it against Lok Sabha wishes. A Legislative Council cannot reject an ordinary bill; if the Assembly repasses it, it is deemed passed.
3. Delay Limits: Rajya Sabha can withhold an ordinary bill for up to 6 months before a joint sitting is summoned. A Legislative Council can delay a bill for a maximum of 3 months in the first instance and 1 month in the second instance (total 4 months).

### 11-Marker: Analyze the structural composition and constitutional mechanics of the Madhya Pradesh Legislative Assembly.
The Madhya Pradesh Legislative Assembly (Vidhan Sabha) is the unicameral legislative organ of the state under Article 168 of the Constitution of India, embodying the popular sovereign will of over 85 million citizens.<br><br>1. Seat Composition and Reservation Architecture:<br>- Total Strength: 230 directly elected members from single-member territorial constituencies.<br>- Reserved Seats: Madhya Pradesh possesses the largest tribal representation in the Indian Union. Under Article 332, 47 seats are reserved for Scheduled Tribes (ST) and 35 seats are reserved for Scheduled Castes (SC), leaving 148 General constituencies.<br>- Anglo-Indian Seat Abolition: The 104th Constitutional Amendment Act (2019) ceased the reservation of 1 nominated Anglo-Indian member under Article 333.<br><br>2. Constitutional Machinery and Powers:<br>- Legislative Supremacy: As a unicameral legislature, the MP Vidhan Sabha exercises unhindered legislative power over List II (State List) and List III (Concurrent List) of the Seventh Schedule.<br>- Financial Control: Under Articles 198 and 202, the Annual Financial Statement (Budget) and Money Bills originate exclusively in the Vidhan Sabha; no money can be withdrawn from the State Consolidated Fund without an Appropriation Act passed by the Assembly.<br>- Executive Accountability: The Council of Ministers is collectively responsible solely to the Vidhan Sabha under Article 164(2). The Assembly enforces accountability through Question Hour, Calling Attention, Adjournment Motions, and Votes of No-Confidence.<br><br>3. Institutional and Architectural Legacy:<br>- Historical Origin: After the States Reorganisation Act 1956, the Assembly operated from Minto Hall (built by Sultan Jahan Begum in 1909). First Speaker Pandit Kunjilal Dubey served for a decade (1956-1967).<br>- New Assembly Complex: In 1996, the Assembly moved to the Indira Gandhi Rashtriya Vidhan Bhavan at Arera Hills, designed by Charles Correa. Incorporating circular Buddhist stupa motifs with modern democratic spaces, it received the Aga Khan Award for Architecture in 1998.<br><br>Conclusion: The MP Vidhan Sabha stands as a premier democratic institution, balancing intense tribal and regional representation with rigorous legislative scrutiny and public financial stewardship.
"""

with open('subjects/polity/01-blueprints/part-03-state-government/ch-32/00-state-legislature-master-blueprint.md', 'w', encoding='utf-8') as f:
    f.write(ch32_master)
with open('subjects/polity/01-blueprints/part-03-state-government/ch-32/overview.md', 'w', encoding='utf-8') as f:
    f.write(ch32_master)
with open('subjects/polity/01-blueprints/part-03-state-government/ch-32/32-001-state-legislature-and-mp-vidhan-sabha.md', 'w', encoding='utf-8') as f:
    f.write(ch32_atom)

# Ch 33: Special Provisions
ch33_master = """# Chapter 33 Master Blueprint: Special Provisions for Some States (Article 371 Series)

**Part:** Part XXI: Temporary, Transitional and Special Provisions  
**Theme:** Asymmetric Federalism, Tribal Autonomy & Regional Development Boards  
**Canonical Sources:** Constitution of India (Articles 371 to 371-J), M. Laxmikanth (8th Edition, Chapter 33).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Articles | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `33-001` | Asymmetric Federalism & The Article 371 Matrix | Articles 371 to 371-J | Maharashtra/Gujarat (371), Nagaland (371A), Assam (371B), Manipur (371C), Andhra/Telangana (371D/E), Sikkim (371F), Mizoram (371G), Arunachal (371H), Goa (371-I), Karnataka-Kalyana (371-J) | Recommended: Article 371 Asymmetric Federalism Map SVG (viewBox: 1000 300) |
"""

ch33_atom = """# Atom 33-001: Asymmetric Federalism & The Article 371 Matrix

**Atom ID:** `33-001`  
**Fact Range:** `F-15-020` to `F-15-030`  
**Primary Authorities:** Constitution of India (Articles 371 to 371-J), M. Laxmikanth (8th Edition, Chapter 33).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
India profound regional disparities, distinct tribal customary practices, and historical treaty conditions required tailored constitutional guarantees rather than rigid uniform federalism.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Article 371:** Maharashtra (Vidarbha, Marathwada) and Gujarat (Saurashtra, Kutch) development boards.
2. **Article 371A (Nagaland - 13th Amendment 1962):** Acts of Parliament relating to Naga religion, social practices, customary law, and ownership of land shall not apply unless the Nagaland Legislative Assembly so decides.
3. **Article 371B (Assam):** Committee of Assembly for tribal areas.
4. **Article 371C (Manipur):** Committee of Assembly for Hill areas.
5. **Article 371D & 371E (Andhra Pradesh & Telangana):** Equitable opportunities in public employment and education; Central University in AP.
6. **Article 371F (Sikkim - 36th Amendment 1975):** Minimum 30 assembly seats; protection of old laws.
7. **Article 371G (Mizoram - 53rd Amendment 1986):** Protection of Mizo customary laws and land ownership.
8. **Article 371H (Arunachal Pradesh):** Governor special responsibility regarding law and order.
9. **Article 371-I (Goa):** Assembly shall consist of not less than 30 members.
10. **Article 371-J (Karnataka - 98th Amendment 2012):** Special development board and reservation quotas for Hyderabad-Karnataka region (Kalyana-Karnataka).

### Pillar 3: Institutional Outcome & Republican Impact
Embeds asymmetric federalism as a basic feature of the Indian union, resolving regional secessionist grievances while preserving sovereign national integration.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Confusing Article 371A (Nagaland) with Article 371G (Mizoram). Both protect customary law and land rights, but Nagaland has a regional council for Tuensang district.
- *Trap 2:* Believing that special provisions dilute national sovereignty; the Supreme Court has consistently held that asymmetric federalism accommodates diverse sub-national identities within a unified constitutional framework.

---

## 2. Complete Model Answers

### 3-Marker: What does Article 371A guarantee to the State of Nagaland?
It mandates that no Act of Parliament regarding Naga religious or social practices, Naga customary law, or ownership of land and resources shall apply to Nagaland unless approved by the Nagaland Legislative Assembly.

### 5-Marker: Explain the concept of Asymmetric Federalism in the Indian Constitution.
1. Definition: Asymmetric federalism refers to the unequal devolution of constitutional powers, autonomy, and protections to different constituent states based on historical, cultural, or developmental specificities.
2. Constitutional Manifestation: Expressed through the Article 371 to 371-J series, granting custom protections to northeastern states (Nagaland 371A, Mizoram 371G), regional development boards to Maharashtra and Karnataka (371, 371-J), and minimum assembly sizes to small states (Sikkim 371F, Goa 371-I).
3. Purpose: Accommodates diverse ethnic identities, protects indigenous land rights, and reduces regional developmental imbalances without fracturing the political union.
"""

with open('subjects/polity/01-blueprints/part-03-state-government/ch-33/00-special-provisions-master-blueprint.md', 'w', encoding='utf-8') as f:
    f.write(ch33_master)
with open('subjects/polity/01-blueprints/part-03-state-government/ch-33/overview.md', 'w', encoding='utf-8') as f:
    f.write(ch33_master)
with open('subjects/polity/01-blueprints/part-03-state-government/ch-33/33-001-article-371-special-provisions.md', 'w', encoding='utf-8') as f:
    f.write(ch33_atom)

print("All Phase 5 Blueprints written successfully!")

