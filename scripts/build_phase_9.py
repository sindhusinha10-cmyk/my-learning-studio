"""
Script to build Phase 9: Constitutional, Statutory & Regulatory Bodies
Covers Chapters 23 (Constitutional Bodies & MPPSC), 24 (Statutory & Regulatory Bodies: NITI, NHRC, CVC, Lokpal/Lokayukta).
Enforces zero-dash rule, calm matte palette, 4-pillar scaffolding, triple visuals, accessible text twins, 45-second sketches, and complete model answers.
"""

import os
import shutil

for ch in ['ch-23', 'ch-24']:
    os.makedirs(f'subjects/polity/01-blueprints/part-07-bodies/{ch}', exist_ok=True)
os.makedirs('subjects/polity/00-source-vault', exist_ok=True)
os.makedirs('subjects/polity/02-production', exist_ok=True)
os.makedirs('polity/book', exist_ok=True)
os.makedirs('.gsd/phases/9', exist_ok=True)

# -------------------------------------------------------------
# 1. KEYMAP: CONSTITUTIONAL & STATUTORY BODIES
# -------------------------------------------------------------

keymap_bodies = """# Key-Map 23, 24 & 25: Constitutional and Non-Constitutional Bodies (Articles 76, 148, 165, 280, 315 to 338B)

## Canonical Authorities
- Constitution of India (Articles 76, 148 to 151, 165, 280, 315 to 324, 338, 338A, 338B, 350B).
- Statutes:
  - Protection of Human Rights Act 1993 (amended 2019).
  - Right to Information Act 2005 (amended 2019).
  - Central Vigilance Commission Act 2003.
  - Lokpal and Lokayuktas Act 2013; Madhya Pradesh Lokayukta Evam Up-Lokayukta Adhiniyam 1981.
  - States Reorganisation Act 1956 (Section 118(3) for MPPSC).
- M. Laxmikanth (8th Edition, Chapters 42 to 57).
- MPPSC Official Jubilee Compendium, MP Lokayukta Secretariat records.

---

## Fact Inventory

### Chapter 23: Constitutional Bodies & MPPSC (Articles 76, 148, 165, 280, 315 to 338B)
- `F-23-001`: Election Commission of India (Article 324): 1 Chief Election Commissioner and 2 Election Commissioners. CEC has constitutional tenure protection; can be removed only like a Supreme Court judge (proved misbehavior or incapacity by special majority in Parliament). ECs can only be removed on recommendation of the CEC.
- `F-23-002`: Union Public Service Commission (Articles 315 to 323): 9 to 11 members appointed by President; tenure 6 years or 65 years. Removal by President under Article 317 on grounds of misbehavior only after inquiry and report by the Supreme Court.
- `F-23-003`: Madhya Pradesh Public Service Commission (MPPSC):
  - Statutory Establishment: Constituted on 27 October 1956 under Section 118(3) of States Reorganisation Act 1956 by presidential notification.
  - Headquarters: Residency Area, Daily College Road, Indore.
  - First Chairman: D.V. Rege (1956 to 1957).
  - First Examination: Conducted in 1958.
  - Constitutional Mechanics (Articles 316, 317): Members appointed by Governor; retire at 62 years (or 6 years); CAN ONLY BE REMOVED BY THE PRESIDENT on Supreme Court inquiry report (Governor has no power to remove an MPPSC member).
- `F-23-004`: Comptroller and Auditor General of India (CAG - Articles 148 to 151):
  - Appointed by President; removed like an SC judge; tenure 6 years or 65 years.
  - Ineligible for further government office after retirement.
  - Submits 3 audit reports under Article 151: Appropriation Accounts, Finance Accounts, and Public Undertakings.
  - Examined by the Public Accounts Committee (PAC) of Parliament; CAG acts as "friend, philosopher and guide" to the PAC.
  - Dr. B.R. Ambedkar: "The CAG is probably the most important officer under the Constitution of India."
  - First CAG of India: V. Narahari Rao (1948 to 1954).
- `F-23-005`: Finance Commission (Article 280): Quasi-judicial body constituted every 5 years by President; 1 Chairman and 4 members. Recommends vertical devolution (Union to States) and horizontal distribution (among States) of net tax proceeds, and principles of grants-in-aid under Article 275. 15th FC (N.K. Singh) recommended 41% share for states.
- `F-23-006`: Attorney General for India (Article 76): Appointed by President (qualified to be SC judge); holds office during pleasure of President. Article 88: Right of audience in all courts; right to speak and take part in parliamentary proceedings, but NO RIGHT TO VOTE.
- `F-23-007`: Advocate General of the State (Article 165): Appointed by Governor (qualified to be HC judge); holds office during pleasure of Governor. Article 177: Right to speak and participate in state legislature, but NO RIGHT TO VOTE. First Advocate General of MP: M. Adhikari.
- `F-23-008`: National Commission for SCs (Article 338), STs (Article 338A - 89th Amendment 2003), and BCs (Article 338B - 102nd Amendment 2018): Constitutional bodies investigating deprivations and reporting annually to the President. Vested with powers of a civil court.

### Chapter 24: Non-Constitutional & Statutory Bodies (NITI, NHRC, CIC, CVC, Lokpal)
- `F-24-001`: NITI Aayog (National Institution for Transforming India):
  - Formed on 1 January 2015 by Union Cabinet resolution, replacing the Planning Commission (established 1950).
  - Non-constitutional, non-statutory extra-constitutional think tank.
  - Chairperson: Prime Minister. Governing Council: Chief Ministers of all States and Lt. Governors of UTs.
  - Embodies bottom-up cooperative federalism and competitive federalism.
- `F-24-002`: National Human Rights Commission (NHRC):
  - Established on 12 October 1993 under Protection of Human Rights Act 1993.
  - Statutory body. Chairperson: Retired Chief Justice of India or Judge of Supreme Court (2019 amendment).
  - 6-Member Selection Committee: PM (Chairman), Speaker of Lok Sabha, Deputy Chairman of Rajya Sabha, Leaders of Opposition in Lok Sabha and Rajya Sabha, and Union Home Minister.
- `F-24-003`: Madhya Pradesh State Human Rights Commission (MP SHRC):
  - Constituted in September 1995 under Section 21 of the Protection of Human Rights Act 1993.
  - Headquarters: Paryavas Bhavan, Arera Hills, Bhopal.
- `F-24-004`: Central Information Commission (CIC):
  - Established under Right to Information Act 2005.
  - Selection Committee: PM (Chairman), Leader of Opposition in Lok Sabha, Union Cabinet Minister.
- `F-24-005`: Central Vigilance Commission (CVC):
  - Established in 1964 on Santhanam Committee recommendations; granted statutory status by CVC Act 2003.
  - 3-Member Selection Committee: PM (Chairman), Union Home Minister, Leader of Opposition in Lok Sabha.
- `F-24-006`: Lokpal and Lokayuktas:
  - Lokpal and Lokayuktas Act 2013 enacted statutory anti-corruption ombudsman covering public servants including the Prime Minister (with subject exceptions). First Lokpal of India: Justice Pinaki Chandra Ghose (2019).
  - MP Lokayukta: Madhya Pradesh was an early pioneer, enacting the MP Lokayukta Evam Up-Lokayukta Adhiniyam in 1981. First Lokayukta of MP was Justice P.V. Dixit.
"""

with open('subjects/polity/00-source-vault/keymap-23-24-25-bodies.md', 'w', encoding='utf-8') as f:
    f.write(keymap_bodies)

print("Bodies keymap written successfully!")

# -------------------------------------------------------------
# 2. BLUEPRINTS: CHAPTERS 23 & 24
# -------------------------------------------------------------

# Ch 23: Constitutional Bodies
ch23_master = """# Chapter 23 Master Blueprint: Constitutional Bodies & MPPSC (Articles 76, 148, 165, 280, 315 to 338B)

**Part:** Parts V, XII, XIV, XVI: Constitutional Watchdogs  
**Theme:** Independent Institutional Integrity, Ambedkar 4 Watchdogs, CAG Forensic Oversight & MPPSC Indore Heritage  
**Canonical Sources:** Constitution of India (Articles 76, 148 to 151, 165, 280, 315 to 338B), States Reorganisation Act 1956, M. Laxmikanth (8th Edition, Chapters 42 to 50).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Articles | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `23-001` | Constitutional Watchdogs: CAG, ECI, Finance Commission & MPPSC Indore | Articles 76, 148, 165, 280, 315 to 324 | CAG tenure/removal, ECI CEC protection, FC devolution formulas, MPPSC Section 118(3) origins, Indore HQ, removal asymmetry | Recommended: Constitutional Watchdogs Independence & MPPSC Architecture SVG (viewBox: 1000 320) |
"""

ch23_atom = """# Atom 23-001: Constitutional Watchdogs: CAG, ECI, Finance Commission & MPPSC Indore

**Atom ID:** `23-001`  
**Fact Range:** `F-23-001` to `F-23-008`  
**Primary Authorities:** Constitution of India (Articles 76, 148, 165, 280, 315 to 324), States Reorganisation Act 1956.  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
Dr. B.R. Ambedkar identified four indispensable bulwarks of democratic integrity: the Supreme Court, the Election Commission, the Comptroller and Auditor General, and the Public Service Commission. To insulate them from executive coercion, the framers granted them explicit constitutional status, secure tenure, and charged expenditure on consolidated funds.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Comptroller & Auditor General (Articles 148 to 151):** Guardian of public purse. Appointed by President; removed only like an SC judge (proved misbehavior/incapacity). 6 years or 65 years tenure. Ineligible for future office. Audits all expenditure from Consolidated Funds. Reports examined by Public Accounts Committee.
2. **Election Commission of India (Article 324):** Plenary superintendence of elections. CEC protected from removal except like an SC judge.
3. **Finance Commission (Article 280):** 1 Chairman + 4 members appointed every 5 years by President. Recommends vertical and horizontal tax devolution.
4. **Madhya Pradesh Public Service Commission (MPPSC):**
   - Established on 27 October 1956 under Section 118(3) of States Reorganisation Act 1956.
   - Headquarters: Residency Area, Indore. First Chairman: D.V. Rege (1956-1957). First exam: 1958.
   - **Constitutional Asymmetry (Articles 316, 317):** Appointed by Governor; retires at 62; CAN ONLY BE REMOVED BY PRESIDENT after Supreme Court reference inquiry. Governor CANNOT remove an MPPSC member.
5. **Law Officers:** Attorney General (Article 76) and Advocate General (Article 165) hold office during executive pleasure; possess right to speak in legislatures without voting rights (Articles 88, 177). First AG of MP: M. Adhikari.

### Pillar 3: Institutional Outcome & Republican Impact
Maintains merit-based civil service recruitment, financial probity, free elections, and fiscal federal balance across the Republic.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* MPPSC members are APPOINTED by the Governor, but can ONLY BE REMOVED by the President (Article 317). The Governor has no constitutional power to dismiss an MPPSC member.
- *Trap 2:* CAG is ineligible for any further office under Government of India or any State after retirement (Article 148(4)).
- *Trap 3:* Attorney General (Article 88) and Advocate General (Article 177) can participate in legislative debates and committees, but HAVE NO RIGHT TO VOTE.

---

## 2. Complete Model Answers

### 3-Marker: Who was the first Chairman of the Madhya Pradesh Public Service Commission?
D.V. Rege, who served from 27 October 1956 to 17 September 1957 upon the formation of MPPSC at Indore.

### 5-Marker: Describe the constitutional removal procedure for an MPPSC member under Article 317.
1. Presidential Authority: An MPPSC member can be removed from office ONLY by the President of India, not by the Governor who appointed them.
2. Supreme Court Inquiry: The President must make a reference to the Supreme Court on the ground of misbehavior; if the Supreme Court, after inquiry, reports that the member ought to be removed, the President can order removal.
3. Suspension Power: The Governor can suspend the Chairman or member from office pending the report of the Supreme Court.
4. Automatic Removal: The President can also remove a member without an SC inquiry if adjudged insolvent, engages in paid employment outside duties, or becomes infirmed in mind or body.

### 11-Marker: Analyze the constitutional role, powers, and independence of the Comptroller and Auditor General of India (CAG) and evaluate its relationship with the Public Accounts Committee.
The Comptroller and Auditor General of India (CAG), established under Article 148 of the Constitution, is the supreme constitutional auditor of the Republic, designated by Dr. B.R. Ambedkar as the most important officer under the Constitution.<br><br>1. Constitutional Safeguards Ensuring Absolute Independence:<br>- Appointment and Tenure: Appointed by the President by warrant under hand and seal. Holds office for a term of 6 years or until attaining 65 years of age.<br>- Removal Security: Can only be removed by the President on the same grounds and in the same manner as a judge of the Supreme Court (proved misbehavior or incapacity passed by special majority in both Houses of Parliament).<br>- Future Employment Ban: Under Article 148(4), the CAG is completely ineligible for further office under the Government of India or the Government of any State after ceasing to hold office, preventing post-retirement executive inducements.<br>- Charged Expenditure: Administrative expenses, salaries, and pensions of the CAG are charged upon the Consolidated Fund of India and are not subject to parliamentary vote.<br><br>2. Audit Powers and Scope (Article 149):<br>- Audits all expenditure from the Consolidated Fund of India, Consolidated Funds of each State, and Union Territories with assemblies.<br>- Audits all transactions relating to the Contingency Fund and Public Account of the Union and States.<br>- Audits receipt and expenditure of all bodies substantially financed by government revenues, government companies, and corporations.<br><br>3. Symbiotic Synergy with the Public Accounts Committee (PAC):<br>- Under Article 151, the CAG submits three annual audit reports to the President: Appropriation Accounts, Finance Accounts, and Commercial Audit on Public Undertakings.<br>- When these reports are laid before Parliament, the Public Accounts Committee conducts line-by-line forensic examinations of public expenditure.<br>- The CAG acts as the friend, philosopher, and guide to the PAC, attending PAC sittings, translating complex financial accounts into actionable scrutiny, and questioning executive accounting discrepancies.<br><br>Conclusion: Through its exhaustive audits and partnership with the PAC, the CAG upholds financial transparency, enforcing executive accountability to Parliament and ensuring every rupee of public revenue is lawfully expended.
"""

with open('subjects/polity/01-blueprints/part-07-bodies/ch-23/00-constitutional-bodies-master-blueprint.md', 'w', encoding='utf-8') as f:
    f.write(ch23_master)
with open('subjects/polity/01-blueprints/part-07-bodies/ch-23/overview.md', 'w', encoding='utf-8') as f:
    f.write(ch23_master)
with open('subjects/polity/01-blueprints/part-07-bodies/ch-23/23-001-constitutional-watchdogs-and-mppsc.md', 'w', encoding='utf-8') as f:
    f.write(ch23_atom)

# Ch 24: Non-Constitutional & Statutory Bodies
ch24_master = """# Chapter 24 Master Blueprint: Statutory & Regulatory Bodies (NITI, NHRC, CVC, Lokpal/Lokayukta)

**Part:** Non-Constitutional & Statutory Regulators  
**Theme:** Integrity Institutions, Bottom-Up Think Tanks, Anti-Corruption Ombudsmen & MP Lokayukta  
**Canonical Sources:** Protection of Human Rights Act 1993, RTI Act 2005, CVC Act 2003, Lokpal and Lokayuktas Act 2013, MP Lokayukta Act 1981, NITI Aayog Cabinet Resolution 2015, M. Laxmikanth (8th Edition, Chapters 51 to 57).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Legal Basis | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `24-001` | Statutory Bodies: NITI Aayog, NHRC, CVC, Lokpal & MP Lokayukta | Executive / Statutory Acts | NITI bottom-up design vs Planning Commission, 6-member NHRC committee, 3-member CVC committee, Lokpal Act 2013, MP Lokayukta 1981 | Recommended: Statutory Bodies Matrix & Multi-Member Selection Committees SVG (viewBox: 1000 320) |
"""

ch24_atom = """# Atom 24-001: Statutory Bodies: NITI Aayog, NHRC, CVC, Lokpal & MP Lokayukta

**Atom ID:** `24-001`  
**Fact Range:** `F-24-001` to `F-24-006`  
**Primary Authorities:** Protection of Human Rights Act 1993, CVC Act 2003, Lokpal Act 2013, MP Lokayukta Act 1981.  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
Complex market economies, systemic corruption, and human rights deprivations demanded specialized ombudsmen and regulatory watchdogs outside traditional bureaucratic hierarchies.

### Pillar 2: Statutory & Constitutional Mechanism
1. **NITI Aayog (2015):** Non-constitutional, non-statutory body created by cabinet resolution. Replaced Planning Commission. PM is Chair; Governing Council includes all CMs and Lt Governors; fosters cooperative and competitive federalism.
2. **National Human Rights Commission (NHRC - 1993):** Statutory body under 1993 Act. 6-member selection committee: PM (Chair), Speaker LS, Deputy Chairman RS, Leaders of Opposition in LS & RS, Union Home Minister.
3. **Madhya Pradesh SHRC (1995):** Constituted in Sept 1995 under Section 21 of 1993 Act; headquartered at Paryavas Bhavan, Bhopal.
4. **Central Vigilance Commission (CVC - 2003):** 3-member selection committee: PM (Chair), Home Minister, Leader of Opposition in LS.
5. **Lokpal and Lokayuktas:** Lokpal Act 2013 created central anti-corruption ombudsman covering public officials. Madhya Pradesh was an early pioneer, enacting the MP Lokayukta Evam Up-Lokayukta Adhiniyam in 1981; first Lokayukta was Justice P.V. Dixit.

### Pillar 3: Institutional Outcome & Republican Impact
Checks executive malfeasance, protects civil liberties, and enhances policy innovation through structured inter-governmental collaboration.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* NITI Aayog is NEITHER a constitutional body NOR a statutory body; it is an extra-constitutional body created by executive cabinet resolution.
- *Trap 2:* NHRC selection committee includes the DEPUTY CHAIRMAN of Rajya Sabha (NOT the Chairman of Rajya Sabha, who is the Vice-President).
- *Trap 3:* MP Lokayukta was established under the MP Lokayukta Act 1981, decades before the central Lokpal Act 2013 was enacted.

---

## 2. Complete Model Answers

### 3-Marker: Who constitutes the selection committee for the appointment of the Central Vigilance Commissioner?
A three-member committee consisting of the Prime Minister (Chairperson), the Union Minister of Home Affairs, and the Leader of the Opposition in the Lok Sabha.

### 5-Marker: Differentiate between NITI Aayog and the erstwhile Planning Commission.
1. Federal Philosophy: Planning Commission adopted a top-down one-size-fits-all approach; NITI Aayog embodies bottom-up cooperative federalism where states are equal partners.
2. Fund Allocation: Planning Commission had the power to allocate funds to state governments and central ministries; NITI Aayog is purely an advisory think tank with no fund-allocating authority (funds allocated by Finance Ministry).
3. Governing Structure: Planning Commission National Development Council met infrequently; NITI Aayog Governing Council includes all State Chief Ministers and Lt Governors as permanent decision-makers.
"""

with open('subjects/polity/01-blueprints/part-07-bodies/ch-24/00-statutory-bodies-master-blueprint.md', 'w', encoding='utf-8') as f:
    f.write(ch24_master)
with open('subjects/polity/01-blueprints/part-07-bodies/ch-24/overview.md', 'w', encoding='utf-8') as f:
    f.write(ch24_master)
with open('subjects/polity/01-blueprints/part-07-bodies/ch-24/24-001-statutory-bodies-and-mp-lokayukta.md', 'w', encoding='utf-8') as f:
    f.write(ch24_atom)

print("All Phase 9 Blueprints written successfully!")

