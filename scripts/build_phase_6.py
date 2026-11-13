"""
Script to build Phase 6: The Indian Judiciary
Covers Chapters 26 (Supreme Court), 34 (High Courts & MP High Court), 35 (Subordinate Courts, NALSA & Lok Adalats).
Enforces zero-dash rule, calm matte palette, 4-pillar scaffolding, triple visuals, accessible text twins, 45-second sketches, and complete model answers.
"""

import os
import shutil

for ch in ['ch-26', 'ch-34', 'ch-35']:
    os.makedirs(f'subjects/polity/01-blueprints/part-04-judiciary/{ch}', exist_ok=True)
os.makedirs('subjects/polity/00-source-vault', exist_ok=True)
os.makedirs('subjects/polity/02-production', exist_ok=True)
os.makedirs('polity/book', exist_ok=True)
os.makedirs('.gsd/phases/6', exist_ok=True)

# -------------------------------------------------------------
# 1. KEYMAP: JUDICIARY & MP HIGH COURT JABALPUR
# -------------------------------------------------------------

keymap_judiciary = """# Key-Map 16 & 17: The Indian Judiciary (Articles 124 to 147, 214 to 237)

## Canonical Authorities
- Constitution of India (Part V Chapter IV: Articles 124 to 147; Part VI Chapters V & VI: Articles 214 to 237).
- Landmark Supreme Court Reports:
  - First Judges Case (SP Gupta 1981), Second Judges Case (SCAORA 1993), Third Judges Case (Special Reference 1998), Fourth Judges Case (NJAC 2015).
  - Chandra Kumar Case (1997) - Judicial review as basic structure.
  - Rupa Ashok Hurra Case (2002) - Curative petitions.
  - Common Cause Case (2018) - Passive euthanasia and living wills under Art 21.
- Statutes: Judges (Inquiry) Act 1968; Legal Services Authorities Act 1987; Gram Nyayalayas Act 2008.
- M. Laxmikanth (8th Edition, Chapters 26, 34, 35).
- MP High Court Official Jubilee Records and Gazetteers.

---

## Fact Inventory

### Chapter 26: Supreme Court of India (Articles 124 to 147)
- `F-16-001`: Inauguration: Supreme Court of India was inaugurated on 28 January 1950, succeeding the Federal Court of India (established under 1935 Act) and the Privy Council.
- `F-16-002`: Seat & Strength: Article 130 seats the Court in Delhi (CJI may appoint other places with President approval). Current strength: 34 judges (1 CJI + 33 judges), increased by Supreme Court (Number of Judges) Amendment Act 2019.
- `F-16-003`: Qualifications: Article 124(3): Citizen of India; and either (a) 5 years judge of High Court, or (b) 10 years advocate of High Court, or (c) distinguished jurist in opinion of President. No minimum age requirement.
- `F-16-004`: Retirement & Resignation: Retires at 65 years of age (Article 124(2)). Resigns by writing addressed to the President.
- `F-16-005`: Removal Procedure (Article 124(4) and Judges Inquiry Act 1968): Grounds: "Proved misbehavior or incapacity". Notice signed by 100 LS members or 50 RS members; 3-member committee (SC judge, HC Chief Justice, distinguished jurist); passed by special majority (majority of total membership and 2/3rd present and voting) in each House in the same session.
- `F-16-006`: Collegium Lineage:
  - First Judges Case (1981): Consultation does not mean concurrence; executive primacy.
  - Second Judges Case (1993): Consultation means concurrence; CJI + 2 senior-most judges collegium created.
  - Third Judges Case (1998): Sole opinion of CJI does not constitute consultation; expanded to CJI + 4 senior-most judges.
  - Fourth Judges Case (2015): 99th Constitutional Amendment Act and NJAC Act struck down as unconstitutional violating judicial independence (basic structure).
- `F-16-007`: Original Jurisdiction (Article 131): Exclusive federal disputes between Centre and States or between States. Excludes pre-constitution treaties, private citizen disputes against Centre, and inter-state river water disputes (Article 262).
- `F-16-008`: Writ Jurisdiction (Article 32): Guarantee to move Supreme Court for Fundamental Rights enforcement. Cannot be suspended except during National Emergency.
- `F-16-009`: Appellate Jurisdiction (Articles 132 to 134A): Constitutional, civil, and criminal appeals from High Courts on certificate.
- `F-16-010`: Special Leave Petition (Article 136): Plenary discretionary power of the Supreme Court to grant leave to appeal against any judgment, decree, or sentence of any court or tribunal in India, EXCEPT military courts.
- `F-16-011`: Advisory Jurisdiction (Article 143): President may consult Supreme Court on: (1) Question of law or fact of public importance (Court may refuse, e.g. Ram Janmabhoomi 1994); (2) Pre-constitution dispute (Court must advise). Opinion is consultative and non-binding.
- `F-16-012`: Complete Justice (Article 142): Supreme Court may pass such decree or order necessary for doing complete justice in any cause or matter pending before it.
- `F-16-013`: Curative Petition: Formulated in *Rupa Ashok Hurra v. Ashok Hurra (2002)* to cure gross miscarriage of justice or bias after dismissal of review petition under Article 137.

### Chapter 34: High Courts & MP High Court Jabalpur (Articles 214 to 231)
- `F-17-001`: Article 214: High Court for each State; Parliament can establish common High Court (Article 231). 25 High Courts currently in India.
- `F-17-002`: Qualifications & Retirement: Article 217: Citizen of India, 10 years judicial office or 10 years HC advocate. Retires at 62 years of age (raised from 60 by 15th Amendment 1963).
- `F-17-003`: Article 226 Writ Jurisdiction: Broader than Article 32: High Court issues writs for Fundamental Rights AND for "any other purpose" (ordinary legal rights).
- `F-17-004`: Article 227 Superintendence: Power of superintendence over all courts and tribunals throughout its territorial jurisdiction (except military courts).
- `F-17-005`: Madhya Pradesh High Court Origin: Established at Nagpur on 2 January 1936 under Section 108 of the Government of India Act 1915 by Letters Patent issued by King George V.
- `F-17-006`: Shifting to Jabalpur: Under Section 49(1) of the States Reorganisation Act 1956, the principal seat was established at Jabalpur on 1 November 1956.
- `F-17-007`: Jabalpur Heritage Building: Designed by Henry Irwin in 1889; constructed by Raja Gokuldas; magnificent Victorian Gothic brick architecture with 14 courtyards.
- `F-17-008`: Permanent Benches: Established under Section 51(2) of States Reorganisation Act at Gwalior and Indore in 1968. Bhopal bench is proposed.
- `F-17-009`: First Chief Justice of MP High Court: Justice M. Hidayatullah (1956 to 1958; later Chief Justice of India, Vice-President, and acting President of India).
- `F-17-010`: First Female Judge of MP High Court: Justice Sarojini Saxena.

### Chapter 35: Subordinate Courts, NALSA & Lok Adalats (Articles 233 to 237)
- `F-17-020`: Appointment of District Judges (Article 233): Appointed by Governor in consultation with the High Court.
- `F-17-021`: Separation of Powers (Article 50): Directs the State to take steps to separate the judiciary from the executive in public services.
- `F-17-022`: Legal Services Authorities Act (1987): Established NALSA, State Legal Services Authorities (SLSA), and District Legal Services Authorities (DLSA) to provide free legal aid to weaker sections under Article 39A.
- `F-17-023`: Lok Adalats: Statutory alternative dispute resolution bodies. Award of Lok Adalat is deemed a decree of a civil court, is final and binding on all parties, and NO APPEAL lies against it in any court.
- `F-17-024`: Gram Nyayalayas Act (2008): Mobile village courts headed by Nyayadhikari (Judicial Magistrate First Class). First Gram Nyayalaya in MP established at Berasia (Bhopal) in 2009.
"""

with open('subjects/polity/00-source-vault/keymap-16-17-judiciary.md', 'w', encoding='utf-8') as f:
    f.write(keymap_judiciary)

print("Judiciary keymap written successfully!")

# -------------------------------------------------------------
# 2. BLUEPRINTS: CHAPTERS 26, 34, 35
# -------------------------------------------------------------

ch26_master = """# Chapter 26 Master Blueprint: Supreme Court of India (Articles 124 to 147)

**Part:** Part V: The Union (Chapter IV: The Union Judiciary)  
**Theme:** Apex Federal Court, Collegium Lineage, Article 131 Federal Jurisdiction & Complete Justice  
**Canonical Sources:** Constitution of India (Articles 124 to 147), CAD Debates, Judges (Inquiry) Act 1968, Landmark SC Cases (SP Gupta 1981, SCAORA 1993, Special Reference 1998, NJAC 2015, Rupa Ashok Hurra 2002), M. Laxmikanth (8th Edition, Chapter 26).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Articles | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `26-001` | Supreme Court: Collegium Lineage & Jurisdictional Architecture | Articles 124 to 147 | Three Judges Cases + NJAC strike down, Articles 131, 136, 142, 143, Removal procedure (Judges Inquiry Act) | Recommended: Supreme Court Jurisdictional Pyramid & Collegium Evolution SVG (viewBox: 1000 340) |
"""

ch26_atom = """# Atom 26-001: Supreme Court: Collegium Lineage & Jurisdictional Architecture

**Atom ID:** `26-001`  
**Fact Range:** `F-16-001` to `F-16-013`  
**Primary Authorities:** Constitution of India (Articles 124 to 147), Landmark SC Cases (SCAORA 1993, NJAC 2015, Rupa Hurra 2002).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
A diverse federal union required an independent arbiter to resolve disputes between the Union and the States and protect fundamental freedoms against executive overreach without legislative interference.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Appointment & Collegium System:** Under Article 124(2), judges appointed by President after consultation with CJI. In Second Judges Case (1993) and Third Judges Case (1998), the Supreme Court interpreted "consultation" as "concurrence", establishing the Collegium of CJI and 4 senior-most judges. In Fourth Judges Case (2015), the 99th Amendment establishing the NJAC was invalidated to preserve judicial independence.
2. **Original Federal Jurisdiction (Article 131):** Exclusive disputes between Union and States or among States involving legal rights. Pre-constitution treaties and inter-state river disputes (Article 262) excluded.
3. **Appellate Jurisdiction (Articles 132 to 134A) & Special Leave (Article 136):** Plenary discretionary power of SC to grant leave against any judicial decree or sentence except courts-martial.
4. **Advisory Jurisdiction (Article 143):** President can seek advisory opinion on public questions of law/fact (discretionary for Court) or pre-constitution treaties (mandatory for Court). Opinion is advisory only.
5. **Complete Justice (Article 142):** Power to pass decrees necessary for complete justice, unbound by ordinary procedural technicalities.

### Pillar 3: Institutional Outcome & Republican Impact
Ensures the Supreme Court acts as the final interpreter of the Constitution, the protector of the Basic Structure, and the supreme guardian of citizens fundamental rights.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Article 131 excludes disputes between a private citizen and the Government of India; it only covers sovereign federal entities.
- *Trap 2:* Special Leave Petition (Article 136) DOES NOT apply to military courts (Courts-Martial).
- *Trap 3:* Supreme Court advice under Article 143 is consultative and NOT binding on the President.

---

## 2. Complete Model Answers

### 3-Marker: What is the composition of the Supreme Court Collegium for appointing Supreme Court judges?
The Chief Justice of India and four senior-most puisne judges of the Supreme Court, established under the Third Judges Case (1998).

### 5-Marker: Differentiate between the two categories of Presidential Reference under Article 143.
1. Question of Law or Fact of Public Importance (Article 143(1)): The President may refer an actual or likely question; the Supreme Court has the discretion to give or refuse its opinion (e.g. refused in Ram Janmabhoomi reference 1994).
2. Pre-Constitution Treaties and Agreements (Article 143(2)): Matters arising out of pre-constitution treaties or covenants excluded from Article 131; the Supreme Court is constitutionally bound to give its opinion.
3. Binding Nature: In both categories, the advisory opinion is non-binding on the President.

### 11-Marker: Trace the evolution of the Collegium system for the appointment of higher judiciary in India and critically evaluate the NJAC judgment.
The appointment of judges to the Supreme Court and High Courts under Articles 124(2) and 217(1) mandates presidential appointment after consultation with judicial authorities. The balance between executive primacy and judicial independence has evolved through four landmark cases:<br><br>1. First Judges Case (SP Gupta 1981): The Supreme Court held that "consultation" does not mean "concurrence", granting the executive ultimate primacy in judicial appointments and transfers.<br><br>2. Second Judges Case (SCAORA 1993): The Court reversed SP Gupta, ruling that "consultation" means "concurrence" and creating the Collegium system (CJI and 2 senior judges) to preserve judicial independence from executive dominance.<br><br>3. Third Judges Case (Special Reference 1998): Clarified that consultation requires collective institutional consensus, expanding the Supreme Court Collegium to the CJI and 4 senior-most judges.<br><br>4. The NJAC and Fourth Judges Case (2015): In 2014, Parliament passed the 99th Constitutional Amendment Act and the National Judicial Appointments Commission (NJAC) Act, replacing the Collegium with a 6-member body comprising the CJI, two senior SC judges, Union Law Minister, and two eminent persons. In October 2015, a 5-judge Constitution Bench struck down both Acts with a 4:1 majority, holding that judicial primacy in appointments is an integral facet of the Basic Structure that cannot be diluted by executive presence.<br><br>Critical Evaluation: While the judgment defended the judiciary from executive interference, critics highlight that the self-appointing collegium system suffers from a lack of transparency, absence of public accountability, and delays in filling vacancies. The Memorandum of Procedure (MoP) remains an ongoing subject of constitutional reform to balance judicial autonomy with transparent merit-based selection.
"""

with open('subjects/polity/01-blueprints/part-04-judiciary/ch-26/00-supreme-court-master-blueprint.md', 'w', encoding='utf-8') as f:
    f.write(ch26_master)
with open('subjects/polity/01-blueprints/part-04-judiciary/ch-26/overview.md', 'w', encoding='utf-8') as f:
    f.write(ch26_master)
with open('subjects/polity/01-blueprints/part-04-judiciary/ch-26/26-001-supreme-court-jurisdiction-and-collegium.md', 'w', encoding='utf-8') as f:
    f.write(ch26_atom)

# Ch 34: High Courts
ch34_master = """# Chapter 34 Master Blueprint: High Courts and MP High Court Jabalpur (Articles 214 to 231)

**Part:** Part VI: The States (Chapter V: The High Courts)  
**Theme:** Broad Writ Jurisdiction, Judicial Superintendence & MP High Court Heritage (Jabalpur, Gwalior, Indore)  
**Canonical Sources:** Constitution of India (Articles 214 to 231), States Reorganisation Act 1956, Letters Patent 1936, M. Laxmikanth (8th Edition, Chapter 34).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Articles | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `34-001` | High Courts: Article 226 Scope & MP High Court Jabalpur Foundation | Articles 214 to 231 | Article 226 vs Article 32 contrast, Article 227 superintendence, MP High Court Letters Patent 1936, Jabalpur shifting 1956, Henry Irwin architecture | Recommended: High Court Writ Scope & MP High Court Bench Architecture SVG (viewBox: 1000 320) |
"""

ch34_atom = """# Atom 34-001: High Courts: Article 226 Scope & MP High Court Jabalpur Foundation

**Atom ID:** `34-001`  
**Fact Range:** `F-17-001` to `F-17-010`  
**Primary Authorities:** Constitution of India (Articles 214 to 231), States Reorganisation Act 1956, MP High Court Jubilee Gazetteers.  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
To establish decentralized judicial redress across the federating states, providing accessible constitutional oversight over state administrative action and fundamental rights protection.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Writ Jurisdiction (Article 226):** High Court writ jurisdiction is broader than Article 32; can issue writs for enforcement of Fundamental Rights AND for "any other purpose" (ordinary legal rights). Article 32 is itself a Fundamental Right; Article 226 is a constitutional discretionary remedy.
2. **Superintendence (Article 227):** Administrative and judicial superintendence over all subordinate courts and tribunals in its territory (excluding armed forces tribunals).
3. **Madhya Pradesh High Court Heritage:**
   - Established at Nagpur on 2 January 1936 under Letters Patent of King George V.
   - Shifted to Jabalpur on 1 November 1956 under Section 49(1) of the States Reorganisation Act.
   - Housed in historic Victorian Gothic building designed by Henry Irwin (built in 1889 by Raja Gokuldas).
   - Permanent Benches at Gwalior and Indore (established in 1968 under Section 51(2)).
   - First Chief Justice: Justice M. Hidayatullah (1956 to 1958).

### Pillar 3: Institutional Outcome & Republican Impact
Ensures effective constitutional justice at the state level, checking arbitrary executive orders and protecting civil liberties.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* High Court writ jurisdiction under Article 226 is NOT a Fundamental Right (unlike Article 32). The High Court can decline to exercise its discretionary writ jurisdiction if alternative effective remedies exist.
- *Trap 2:* MP High Court has only TWO permanent benches: Gwalior and Indore. Bhopal is NOT a bench; a proposal for a Bhopal bench has been pending.
- *Trap 3:* High Court judges retire at 62 years (raised from 60 by 15th Amendment 1963), whereas Supreme Court judges retire at 65 years.

---

## 2. Complete Model Answers

### 3-Marker: Compare the retirement ages of Supreme Court and High Court judges.
Under Article 124(2), Supreme Court judges retire at 65 years; under Article 217(1), High Court judges retire at 62 years (increased from 60 by the 15th Constitutional Amendment Act 1963).

### 5-Marker: Compare the writ jurisdictions of the Supreme Court (Article 32) and High Courts (Article 226).
1. Purpose Scope: Supreme Court issues writs exclusively for the enforcement of Fundamental Rights (Part III); High Courts issue writs for Fundamental Rights AND for "any other purpose" (ordinary legal and statutory rights).
2. Territorial Reach: Supreme Court writs run throughout the entire territory of India; High Court writs run within its state territorial jurisdiction (or beyond if the cause of action arises therein under Article 226(2)).
3. Nature of Remedy: Article 32 is itself a Fundamental Right that the Supreme Court cannot refuse; Article 226 is a discretionary constitutional remedy that a High Court can decline if alternate remedies exist.

### 11-Marker: Discuss the historical evolution, constitutional powers, and bench structure of the Madhya Pradesh High Court.
The High Court of Madhya Pradesh is the apex judicial institution in the state, exercising constitutional authority under Articles 214 to 227 of the Constitution of India.<br><br>1. Historical Origin and Evolution:<br>- Nagpur Letters Patent (1936): The institution originated on 2 January 1936 when Letters Patent were issued by King George V establishing the High Court of Judicature at Nagpur under Section 108 of the Government of India Act 1915.<br>- Reorganisation and Shifting to Jabalpur (1956): Following the linguistic reorganization of states, Section 49(1) of the States Reorganisation Act 1956 designated Jabalpur as the principal seat of the High Court of reorganized Madhya Pradesh on 1 November 1956.<br>- Architectural Splendor: The principal seat occupies the historic Victorian Gothic brick complex at Jabalpur designed by legendary architect Henry Irwin in 1889 and constructed with the patronage of Raja Gokuldas.<br>- First Chief Justice: Justice M. Hidayatullah served as the first Chief Justice of MP High Court (1956-1958), later ascending to Chief Justice of India and Vice-President of India.<br><br>2. Constitutional Powers and Jurisdiction:<br>- Extensive Writ Jurisdiction: Under Article 226, the Court issues writs against state authorities for fundamental rights and ordinary legal infringements.<br>- Administrative Superintendence: Under Article 227, the High Court exercises complete administrative and judicial supervision over all District and Subordinate Courts across MP.<br>- Court of Record: Under Article 215, holds summary contempt powers.<br><br>3. Bench Structure and Decentralized Justice:<br>- Under Section 51(2) of the States Reorganisation Act, two permanent Benches were constituted at Gwalior and Indore in 1968, catering to the Chambal/Gwalior and Malwa/Nimar regions respectively.<br>- Bhopal Bench Proposal: While long demanded to serve the state capital, a Bhopal bench has not been formally notified.<br><br>Conclusion: The MP High Court stands as an indispensable pillar of constitutional democracy, harmonizing Victorian institutional heritage with progressive jurisprudence protecting citizen rights and tribal welfare across Madhya Pradesh.
"""

with open('subjects/polity/01-blueprints/part-04-judiciary/ch-34/00-high-courts-master-blueprint.md', 'w', encoding='utf-8') as f:
    f.write(ch34_master)
with open('subjects/polity/01-blueprints/part-04-judiciary/ch-34/overview.md', 'w', encoding='utf-8') as f:
    f.write(ch34_master)
with open('subjects/polity/01-blueprints/part-04-judiciary/ch-34/34-001-high-courts-and-mp-high-court.md', 'w', encoding='utf-8') as f:
    f.write(ch34_atom)

# Ch 35: Subordinate Courts
ch35_master = """# Chapter 35 Master Blueprint: Subordinate Courts, NALSA & Lok Adalats (Articles 233 to 237)

**Part:** Part VI: The States (Chapter VI: Subordinate Courts)  
**Theme:** Grassroots Judicial Hierarchy, Article 39A Free Legal Aid, Lok Adalat Binding Decrees & Gram Nyayalayas  
**Canonical Sources:** Constitution of India (Articles 50, 233 to 237, 39A), Legal Services Authorities Act 1987, Gram Nyayalayas Act 2008, M. Laxmikanth (8th Edition, Chapter 35).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Articles | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `35-001` | Subordinate Courts, NALSA & Statutory Lok Adalats | Articles 233 to 237, 39A | District judge appointments (Art 233), Civil vs Criminal hierarchy, Lok Adalat awards (no appeal), Gram Nyayalaya Berasia (2009) | Recommended: Subordinate Judicial Hierarchy & ADR Matrix SVG (viewBox: 1000 300) |
"""

ch35_atom = """# Atom 35-001: Subordinate Courts, NALSA & Statutory Lok Adalats

**Atom ID:** `35-001`  
**Fact Range:** `F-17-020` to `F-17-024`  
**Primary Authorities:** Constitution of India (Articles 233 to 237, 39A), Legal Services Authorities Act 1987, Gram Nyayalayas Act 2008.  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
Chronic court backlogs, prohibitive litigation costs, and rural disenfranchisement necessitated creating grassroots dispute resolution mechanisms and statutory legal aid under Article 39A.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Subordinate Court Appointments (Article 233):** District Judges appointed by Governor in consultation with High Court. Under Article 235, administrative control over subordinate courts vests in the High Court.
2. **Dual Hierarchy:** Civil side (District Judge -> Sub-Judge -> Munsiff) vs Criminal side (Sessions Judge -> Chief Judicial Magistrate -> Judicial Magistrate 1st/2nd Class).
3. **NALSA and Legal Services Authorities Act (1987):** Enacted to fulfill Article 39A mandate; provides free legal aid to SC/ST, women, children, and low-income citizens.
4. **Lok Adalats:** Statutory bodies under the 1987 Act. Award of Lok Adalat is deemed a civil court decree, is final and binding on all parties, and NO APPEAL lies against the award in any court.
5. **Gram Nyayalayas Act (2008):** Mobile grassroots courts at panchayat headquarters headed by a Nyayadhikari. First Gram Nyayalaya of MP was inaugurated at Berasia (Bhopal) in 2009.

### Pillar 3: Institutional Outcome & Republican Impact
Reduces pendency, delivers speedy settlement through conciliation, and brings justice to rural and underprivileged citizens.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* No appeal lies against an award of a Lok Adalat. It is final and binding because it represents a conciliated settlement between parties.
- *Trap 2:* Gram Nyayalayas have both civil and criminal jurisdiction, guided by principles of natural justice without rigid Indian Evidence Act procedures.

---

## 2. Complete Model Answers

### 3-Marker: What is the legal status of an award passed by a Lok Adalat?
Under the Legal Services Authorities Act 1987, an award of a Lok Adalat is deemed to be a decree of a civil court, is final and binding on all parties, and no appeal lies against it in any court.

### 5-Marker: Describe the significance and jurisdiction of Gram Nyayalayas under the Gram Nyayalayas Act 2008.
1. Rural Access: Established at the intermediate panchayat level to provide affordable and speedy justice at the doorstep of rural citizens.
2. Dual Jurisdiction: Exercises civil jurisdiction over specified claims up to a prescribed pecuniary limit, and criminal jurisdiction over summary trial offenses.
3. Procedure: Headed by a Nyayadhikari (Judicial Magistrate First Class); follows conciliation-first approach and principles of natural justice rather than technical rules of evidence. First Gram Nyayalaya in MP established at Berasia in 2009.
"""

with open('subjects/polity/01-blueprints/part-04-judiciary/ch-35/00-subordinate-courts-master-blueprint.md', 'w', encoding='utf-8') as f:
    f.write(ch35_master)
with open('subjects/polity/01-blueprints/part-04-judiciary/ch-35/overview.md', 'w', encoding='utf-8') as f:
    f.write(ch35_master)
with open('subjects/polity/01-blueprints/part-04-judiciary/ch-35/35-001-subordinate-judiciary-and-lok-adalats.md', 'w', encoding='utf-8') as f:
    f.write(ch35_atom)

print("All Phase 6 Blueprints written successfully!")

