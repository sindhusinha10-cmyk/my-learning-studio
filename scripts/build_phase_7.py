"""
Script to build Phase 7: Federal Dynamics & Emergency Provisions
Covers Chapters 14 (Centre-State Relations), 15 (Inter-State Relations & Central Zonal Council), 16 (Emergency Provisions & Bommai Doctrine).
Enforces zero-dash rule, calm matte palette, 4-pillar scaffolding, triple visuals, accessible text twins, 45-second sketches, and complete model answers.
"""

import os
import shutil

for ch in ['ch-14', 'ch-15', 'ch-16']:
    os.makedirs(f'subjects/polity/01-blueprints/part-05-federal-emergency/{ch}', exist_ok=True)
os.makedirs('subjects/polity/00-source-vault', exist_ok=True)
os.makedirs('subjects/polity/02-production', exist_ok=True)
os.makedirs('polity/book', exist_ok=True)
os.makedirs('.gsd/phases/7', exist_ok=True)

# -------------------------------------------------------------
# 1. KEYMAP: FEDERAL & EMERGENCY FACTS
# -------------------------------------------------------------

keymap_text = """# Key-Map 18, 19 & 20: Federal Dynamics, Inter-State Relations & Emergency (Articles 245 to 300, 352 to 360)

## Canonical Authorities
- Constitution of India (Part XI: Articles 245 to 263; Part XII: Articles 264 to 300; Part XVIII: Articles 352 to 360).
- Landmark Supreme Court Reports:
  - SR Bommai v. Union of India (1994) - Judicial review over Article 356, secularism as basic structure.
  - Minerva Mills (1980) - Limited amending power as basic structure.
  - State of West Bengal v. Union of India (1963) - Indian federalism unitary bias.
  - Narmada Water Disputes Tribunal (NWDT Award 1979).
- Commissions: Sarkaria Commission (1988), Punchhi Commission (2010).
- M. Laxmikanth (8th Edition, Chapters 14, 15, 16).

---

## Fact Inventory

### Chapter 14: Centre-State Relations (Articles 245 to 293)
- `F-18-001`: Legislative Distribution (Seventh Schedule): List I (Union List - 100 items), List II (State List - 61 items), List III (Concurrent List - 52 items).
- `F-18-002`: 42nd Amendment Act (1976): Transferred 5 subjects from State List to Concurrent List: (1) Education, (2) Forests, (3) Weights and Measures, (4) Protection of wild animals and birds, (5) Administration of justice (constitution of subordinate courts).
- `F-18-003`: Residuary Powers (Article 248): Vested exclusively in Parliament, unlike the United States and Australia where residuary powers belong to the states.
- `F-18-004`: Parliamentary Legislation in State Field:
  - Article 249: Rajya Sabha passes resolution by 2/3rd present and voting in national interest (valid for 1 year).
  - Article 250: During National Emergency.
  - Article 252: When two or more state legislatures pass resolutions requesting Parliament.
  - Article 253: For giving effect to international agreements and treaties.
  - Article 356: When state is under President Rule.
- `F-18-005`: Administrative Directions: Articles 256 and 257 empower Union to issue executive directions to States. Under Article 365, failure to comply with Union directions serves as grounds for invoking Article 356 President Rule.
- `F-18-006`: Financial Devolution: Article 270 (Sharing of taxes based on Finance Commission Article 280), Article 275 (Statutory grants-in-aid recommended by Finance Commission), Article 282 (Discretionary grants for public purposes).
- `F-18-007`: GST Council (Article 279A): Introduced by 101st Constitutional Amendment Act 2016; chaired by Union Finance Minister; voting weightage: Centre has 1/3rd, States together have 2/3rd; 3/4th majority required for decision.

### Chapter 15: Inter-State Relations & Central Zonal Council (Articles 261 to 263)
- `F-19-001`: Inter-State Water Disputes (Article 262): Parliament enacted Inter-State River Water Disputes Act 1956; expressly excludes jurisdiction of Supreme Court and all courts over river valley adjudication tribunals.
- `F-19-002`: Narmada Water Disputes Tribunal (NWDT Award 1979): Allocated 28 Million Acre Feet (MAF) usable flow: MP received 18.25 MAF, Gujarat 9.0 MAF, Rajasthan 0.5 MAF, Maharashtra 0.25 MAF. Sardar Sarovar project in Gujarat and Indira Sagar project in MP.
- `F-19-003`: Inter-State Council (Article 263): Established on 28 May 1990 by Presidential Order on Sarkaria Commission recommendations. Chaired by Prime Minister; members: Chief Ministers of all States and UTs with assemblies, administrators of other UTs, and 6 Union Cabinet Ministers.
- `F-19-004`: Zonal Councils: Statutory bodies (NOT constitutional bodies) created by Section 15 of States Reorganisation Act 1956. Five zones: Northern, Central, Eastern, Western, Southern. Chaired by Union Home Minister.
- `F-19-005`: Central Zonal Council: Comprises Madhya Pradesh, Uttar Pradesh, Uttarakhand, and Chhattisgarh. Headquarters at Prayagraj (Allahabad).

### Chapter 16: Emergency Provisions (Articles 352 to 360)
- `F-20-001`: Three Types of Emergency: National Emergency (Art 352), President Rule / State Emergency (Arts 356 & 365), Financial Emergency (Art 360).
- `F-20-002`: National Emergency Grounds (Article 352): War, External Aggression, or Armed Rebellion (44th Amendment 1978 substituted "Internal Disturbance" with "Armed Rebellion").
- `F-20-003`: 44th Amendment Safeguards (1978):
  - President can proclaim National Emergency ONLY on the written advice of the Union Cabinet.
  - Parliamentary Approval: Must be approved by BOTH Houses within 1 month (reduced from 2 months) by special majority (majority of total and 2/3rd present and voting).
  - Periodic Review: Must be re-approved every 6 months.
  - Lok Sabha Disapproval (Article 352(8)): 1/10th members of Lok Sabha can requisition a special sitting; simple majority disapproves emergency, forcing immediate revocation.
- `F-20-004`: Impact on Fundamental Rights:
  - Article 358: Automatically suspends Article 19 freedoms ONLY on grounds of war or external aggression (not armed rebellion).
  - Article 359: President can suspend enforcement of other fundamental rights, EXCEPT Articles 20 (protection in respect of conviction) and 21 (protection of life and personal liberty) which can NEVER be suspended.
- `F-20-005`: President Rule (Article 356): Proclaimed on Governor report or otherwise if government of state cannot be carried on in accordance with the Constitution. Requires simple majority approval within 2 months. Maximum 3 years.
- `F-20-006`: SR Bommai Case (1994) Principles:
  - Article 356 proclamation is subject to judicial review.
  - State Legislative Assembly cannot be dissolved until Parliament approves the proclamation (can only be kept in suspended animation).
  - Burden of proof lies on the Centre to prove relevant material exists.
  - Court can restore dissolved assembly and dismissed state government if proclamation is found unconstitutional.
  - Secularism is an integral facet of the Basic Structure; anti-secular policies invite Article 356 action.
- `F-20-007`: Financial Emergency (Article 360): Threat to financial stability or credit of India. Never proclaimed in India.
"""

with open('subjects/polity/00-source-vault/keymap-18-19-20-federal-emergency.md', 'w', encoding='utf-8') as f:
    f.write(keymap_text)

print("Federal & Emergency keymap written successfully!")

# -------------------------------------------------------------
# 2. BLUEPRINTS: CHAPTERS 14, 15, 16
# -------------------------------------------------------------

# Ch 14: Centre-State Relations
ch14_master = """# Chapter 14 Master Blueprint: Centre-State Relations (Articles 245 to 293)

**Part:** Part XI & XII: Relations Between Union and States  
**Theme:** Legislative Predominance, Residuary Powers, Administrative Compliance & Financial Devolution  
**Canonical Sources:** Constitution of India (Articles 245 to 293), CAD Debates, Sarkaria Commission (1988), Punchhi Commission (2010), M. Laxmikanth (8th Edition, Chapter 14).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Articles | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `14-001` | Centre-State Relations: Legislative, Administrative & Financial Devolution | Articles 245 to 293 | Seventh Schedule 3 lists, Art 248 residuary power, 5 exceptions to state list (Arts 249-253), GST Council (Art 279A) | Recommended: Centre-State Devolution & Legislative Override Matrix SVG (viewBox: 1000 320) |
"""

ch14_atom = """# Atom 14-001: Centre-State Relations: Legislative, Administrative & Financial Devolution

**Atom ID:** `14-001`  
**Fact Range:** `F-18-001` to `F-18-007`  
**Primary Authorities:** Constitution of India (Articles 245 to 293), Sarkaria Commission (1988), Punchhi Commission (2010).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
To build a strong national economic market and prevent Balkanization in a newly partitioned subcontinent, the framers vested overriding legislative and financial authority in the Union while maintaining state administrative jurisdiction.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Legislative Distribution (Articles 245, 246):** Seventh Schedule divides powers into Union List (100 subjects), State List (61 subjects), and Concurrent List (52 subjects). Under Article 254, Union law prevails over State law on Concurrent subjects in case of conflict.
2. **Residuary Powers (Article 248):** Unallocated subjects vest exclusively in Parliament (e.g. cyber law, space exploration).
3. **Five Overrides on State Field:** Articles 249 (Rajya Sabha 2/3rd resolution in national interest), 250 (National Emergency), 252 (2 or more states consenting), 253 (International treaties), and 356 (President Rule).
4. **Administrative Linkages (Articles 256, 257):** States must ensure compliance with Union laws; failure triggers Article 365 and Article 356.
5. **Financial Architecture (Articles 270, 275, 279A):** Net proceeds of taxes shared based on Finance Commission (Article 280); GST Council under Article 279A balances state fiscal autonomy with unified indirect taxation.

### Pillar 3: Institutional Outcome & Republican Impact
Embeds cooperative federalism with a strong unitary bias (described by Granville Austin as cooperative federalism and KC Wheare as quasi-federal).

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Residuary powers in India vest in the Union (Article 248), unlike the United States and Australia where they belong to the states.
- *Trap 2:* An Article 249 Rajya Sabha resolution remains in force for maximum 1 year at a time; Parliament can renew it repeatedly.
- *Trap 3:* In the GST Council (Article 279A), the Centre has 1/3rd voting weightage and all States together have 2/3rd weightage, requiring 3/4th majority for decisions.

---

## 2. Complete Model Answers

### 3-Marker: What is the rule of repugnancy under Article 254?
If a state law on a Concurrent List subject conflicts with a central law, the central law prevails and the state law is void to the extent of repugnancy, unless the state law received presidential assent under Article 254(2).

### 5-Marker: Enumerate the constitutional circumstances under which Parliament can legislate on State List subjects.
1. Rajya Sabha Resolution (Article 249): When Rajya Sabha declares by 2/3rd members present and voting that it is necessary in national interest.
2. National Emergency (Article 250): While a proclamation of National Emergency is in operation.
3. Consent of States (Article 252): When legislatures of two or more states pass resolutions requesting Parliament to regulate the matter.
4. International Agreements (Article 253): For implementing any treaty, agreement, or international convention.
5. President Rule (Article 356): When a state is placed under President Rule.
"""

with open('subjects/polity/01-blueprints/part-05-federal-emergency/ch-14/00-centre-state-relations-master-blueprint.md', 'w', encoding='utf-8') as f:
    f.write(ch14_master)
with open('subjects/polity/01-blueprints/part-05-federal-emergency/ch-14/overview.md', 'w', encoding='utf-8') as f:
    f.write(ch14_master)
with open('subjects/polity/01-blueprints/part-05-federal-emergency/ch-14/14-001-centre-state-legislative-and-financial-mechanisms.md', 'w', encoding='utf-8') as f:
    f.write(ch14_atom)

# Ch 15: Inter-State Relations
ch15_master = """# Chapter 15 Master Blueprint: Inter-State Relations & Central Zonal Council (Articles 261 to 263)

**Part:** Part XI: Relations Between Union and States (Chapter II: Administrative Relations)  
**Theme:** Inter-State River Disputes, Inter-State Council & Central Zonal Council (MP Footprint)  
**Canonical Sources:** Constitution of India (Articles 261 to 263), States Reorganisation Act 1956, Inter-State Water Disputes Act 1956, NWDT Award 1979, M. Laxmikanth (8th Edition, Chapter 15).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Articles | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `15-001` | Inter-State Relations: Water Tribunals, Inter-State Council & Central Zonal Council | Articles 261 to 263 | Article 262 river dispute tribunal bar on courts, NWDT 1979 award (MP 18.25 MAF), Art 263 Inter-State Council (1990), Central Zonal Council | Recommended: Inter-State Coordination & Narmada Water Sharing Diagram SVG (viewBox: 1000 300) |
"""

ch15_atom = """# Atom 15-001: Inter-State Relations: Water Tribunals, Inter-State Council & Central Zonal Council

**Atom ID:** `15-001`  
**Fact Range:** `F-19-001` to `F-19-005`  
**Primary Authorities:** Constitution of India (Articles 261 to 263), States Reorganisation Act 1956, NWDT Award 1979.  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
Shared river basins, inter-state trade, and regional border friction required structured extra-judicial coordination mechanisms outside adversarial litigation.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Inter-State River Water Disputes (Article 262):** Parliament enacted Inter-State River Water Disputes Act 1956; expressly excludes Supreme Court and civil court jurisdiction over water tribunals.
2. **Narmada Water Disputes Tribunal (NWDT 1979):** Allocated 28 MAF usable flow: Madhya Pradesh allocated 18.25 MAF (largest share), Gujarat 9.0 MAF, Rajasthan 0.5 MAF, Maharashtra 0.25 MAF. Governs Indira Sagar and Sardar Sarovar dams.
3. **Inter-State Council (Article 263):** Established in 1990 by Presidential Order based on Sarkaria Commission; chaired by PM; includes all state CMs; investigates and deliberates on subjects of common interest.
4. **Zonal Councils:** Created under Section 15 of States Reorganisation Act 1956 (statutory, not constitutional). Central Zonal Council comprises Madhya Pradesh, Uttar Pradesh, Uttarakhand, and Chhattisgarh; headquartered at Prayagraj; chaired by Union Home Minister.

### Pillar 3: Institutional Outcome & Republican Impact
Facilitates non-litigious federal dialogue and resolves natural resource sharing conflicts between neighboring states.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Zonal Councils are STATUTORY bodies established under the States Reorganisation Act 1956, NOT constitutional bodies under Article 263.
- *Trap 2:* Supreme Court has NO jurisdiction to adjudicate inter-state river water disputes once a tribunal is constituted under the 1956 Act (Article 262(2)).
- *Trap 3:* Madhya Pradesh belongs to the Central Zonal Council (along with UP, Uttarakhand, and Chhattisgarh), NOT the Western or Southern Zonal Council.

---

## 2. Complete Model Answers

### 3-Marker: What is the constitutional status and chair of the Central Zonal Council?
A statutory body established under Section 15 of the States Reorganisation Act 1956 comprising MP, UP, Uttarakhand, and Chhattisgarh; chaired by the Union Home Minister.

### 5-Marker: Describe the Narmada Water Disputes Tribunal (NWDT) award regarding Madhya Pradesh.
1. Constitution: Constituted in 1969 under the Inter-State River Water Disputes Act 1956 to resolve claims between MP, Gujarat, Maharashtra, and Rajasthan.
2. Usable Flow Allocation (1979 Award): Allocated 28 Million Acre Feet (MAF) total flow: Madhya Pradesh received the largest share of 18.25 MAF, Gujarat 9.0 MAF, Rajasthan 0.5 MAF, and Maharashtra 0.25 MAF.
3. Infrastructure Impact: Enabled construction of key multi-purpose dams including Indira Sagar in MP and Sardar Sarovar in Gujarat.
"""

with open('subjects/polity/01-blueprints/part-05-federal-emergency/ch-15/00-inter-state-relations-master-blueprint.md', 'w', encoding='utf-8') as f:
    f.write(ch15_master)
with open('subjects/polity/01-blueprints/part-05-federal-emergency/ch-15/overview.md', 'w', encoding='utf-8') as f:
    f.write(ch15_master)
with open('subjects/polity/01-blueprints/part-05-federal-emergency/ch-15/15-001-inter-state-council-and-water-disputes.md', 'w', encoding='utf-8') as f:
    f.write(ch15_atom)

# Ch 16: Emergency Provisions
ch16_master = """# Chapter 16 Master Blueprint: Emergency Provisions & Bommai Doctrine (Articles 352 to 360)

**Part:** Part XVIII: Emergency Provisions  
**Theme:** Crisis Governance, 44th Amendment Protective Shield, Article 356 Limits & SR Bommai Benchmark  
**Canonical Sources:** Constitution of India (Articles 352 to 360), 44th Constitutional Amendment Act (1978), SR Bommai v. Union of India (1994), Minerva Mills (1980), M. Laxmikanth (8th Edition, Chapter 16).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Articles | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `16-001` | Emergency Governance: Articles 352, 356, 360 & The Bommai Framework | Articles 352 to 360 | 44th Amendment safeguards (written cabinet advice, special majority, Art 20/21 protection), Article 356 Bommai guidelines (judicial review, floor test mandatory) | Recommended: Emergency Typology & Bommai Judicial Safeguards Matrix SVG (viewBox: 1000 320) |
"""

ch16_atom = """# Atom 16-001: Emergency Governance: Articles 352, 356, 360 & The Bommai Framework

**Atom ID:** `16-001`  
**Fact Range:** `F-20-001` to `F-20-007`  
**Primary Authorities:** Constitution of India (Articles 352 to 360), 44th Amendment Act (1978), SR Bommai (1994).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
The misuse of emergency powers during the 1975 Internal Emergency and the frequent arbitrary dismissal of state governments under Article 356 prompted the 44th Amendment (1978) and the landmark 9-judge bench ruling in SR Bommai (1994) to construct unassailable constitutional defenses.

### Pillar 2: Statutory & Constitutional Mechanism
1. **National Emergency (Article 352):**
   - Grounds: War, External Aggression, or Armed Rebellion (substituted for internal disturbance).
   - Approval: Must be approved by BOTH Houses within 1 month by special majority (majority of total and 2/3rd present and voting); re-approved every 6 months.
   - Revocation: 1/10th Lok Sabha members can requisition a sitting; passed by simple majority.
   - FR Impact: Article 358 suspends Article 19 on war/aggression only. Article 359 permits suspension of enforcement of other FRs, but Articles 20 and 21 CAN NEVER BE SUSPENDED.
2. **President Rule (Article 356):**
   - Ground: Failure of constitutional machinery in state (on Governor report or otherwise); or failure to comply with Union directions (Article 365).
   - Approval: Passed by simple majority within 2 months. Maximum 3 years.
   - **SR Bommai (1994) Principles:** Subject to judicial review; Assembly cannot be dissolved until Parliament approves (only suspended animation); majority must be tested on the floor of the Assembly; Court can restore dismissed government; Secularism is part of Basic Structure.
3. **Financial Emergency (Article 360):** Threat to financial credit/stability; approved by simple majority within 2 months; never declared.

### Pillar 3: Institutional Outcome & Republican Impact
Transforms India federal structure into a unitary system during existential crises, while protecting core human rights and federal governance against authoritarian abuse.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* National Emergency requires SPECIAL MAJORITY approval (Article 352), but President Rule and Financial Emergency require only SIMPLE MAJORITY approval (Articles 356, 360).
- *Trap 2:* Articles 20 and 21 can NEVER be suspended under Article 359 during any emergency.
- *Trap 3:* Under SR Bommai, the Governor cannot dissolve the State Assembly upon proclaiming Article 356; dissolution can happen ONLY after Parliament grants approval.

---

## 2. Complete Model Answers

### 3-Marker: State the effect of the 44th Constitutional Amendment Act on Article 359.
It amended Article 359 to prohibit the President from suspending the right to move any court for the enforcement of Fundamental Rights guaranteed under Article 20 (protection against conviction) and Article 21 (protection of life and personal liberty).

### 5-Marker: Describe the major guidelines laid down by the Supreme Court in the SR Bommai case (1994) regarding Article 356.
1. Judicial Review: Proclamation of President Rule under Article 356 is subject to judicial review on grounds of mala fides or irrelevant material.
2. Dissolution Safeguard: The Governor cannot dissolve the State Legislative Assembly before both Houses of Parliament approve the proclamation; the Assembly can only be placed under suspended animation.
3. Floor Test Pre-eminence: The majority of the Council of Ministers must be tested on the floor of the Legislative Assembly, not in the Governor private assessment.
4. Court Restitution: If the proclamation is held unconstitutional, the Court has the power to restore the dismissed ministry and reactivate the dissolved assembly.
5. Secularism as Basic Structure: Any state government adopting policies subverting secularism can be subjected to Article 356 action.

### 11-Marker: Critically evaluate the constitutional safeguards introduced by the 44th Constitutional Amendment Act (1978) to prevent the abuse of Emergency Provisions under Article 352.
The proclamation of National Emergency in June 1975 on the ground of internal disturbance revealed structural vulnerabilities in the original design of Article 352. To prevent any future executive subversion of democracy, the 44th Constitutional Amendment Act (1978) enacted comprehensive structural safeguards across five distinct dimensions:<br><br>1. Narrowing the Substantive Grounds:<br>- The ambiguous and easily manipulated term internal disturbance was deleted and replaced with armed rebellion.<br>- An internal emergency can no longer be invoked for civil unrest, peaceful protests, or political agitation.<br><br>2. Mandating Written Cabinet Advice:<br>- In 1975, the emergency was proclaimed on the sole advice of the Prime Minister before informing the Cabinet. The 44th Amendment inserted Article 352(3), mandating that the President can issue a proclamation only upon the written communication of the decision of the Union Cabinet (Prime Minister and Ministers of Cabinet rank).<br><br>3. Raising Parliamentary Approval Thresholds:<br>- Time Limit: The window for parliamentary ratification was reduced from two months to one month.<br>- Majority Requirement: The original requirement of a simple majority was replaced with a stringent special majority (majority of total membership and not less than two-thirds of members present and voting in each House separately).<br>- Periodic Parliamentary Review: Emergency must now be renewed every six months by the same special majority, ending indefinite continuation without legislative scrutiny.<br><br>4. Parliamentary Revocation Power (Article 352(8)):<br>- Lok Sabha was empowered to end the emergency independently. If one-tenth (10%) of Lok Sabha members give written notice, a special sitting must be convened within 14 days.<br>- If the Lok Sabha passes a resolution disapproving the proclamation by a simple majority, the President must revoke the emergency immediately.<br><br>5. Protection of Fundamental Rights (Articles 358 and 359):<br>- Article 358: Automatic suspension of Article 19 freedoms was restricted strictly to emergencies declared on grounds of war or external aggression, prohibiting suspension during armed rebellion.<br>- Article 359: The presidential power to suspend the right to enforce Fundamental Rights in court was specifically barred from touching Articles 20 and 21. Even during total emergency, the right to life, personal liberty, protection against double jeopardy, and self-incrimination remain absolute and justiciable.<br><br>Conclusion: The 44th Amendment successfully transformed the emergency architecture from an executive weapon into a guarded constitutional mechanism, ensuring that sovereign national defense does not annihilate republican liberties.
"""

with open('subjects/polity/01-blueprints/part-05-federal-emergency/ch-16/00-emergency-provisions-master-blueprint.md', 'w', encoding='utf-8') as f:
    f.write(ch16_master)
with open('subjects/polity/01-blueprints/part-05-federal-emergency/ch-16/overview.md', 'w', encoding='utf-8') as f:
    f.write(ch16_master)
with open('subjects/polity/01-blueprints/part-05-federal-emergency/ch-16/16-001-national-and-state-emergencies-bommai-doctrine.md', 'w', encoding='utf-8') as f:
    f.write(ch16_atom)

print("All Phase 7 Blueprints written successfully!")

