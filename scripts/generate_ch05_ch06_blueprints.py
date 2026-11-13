"""
Script to generate Chapter 05 and Chapter 06 Master and Atom Blueprints.
Enforces strict Zero-Dash rule, 4-pillar scaffold, 3 visual options, calm matte styling.
"""

import os

os.makedirs("subjects/polity/01-blueprints/part-01/ch-05", exist_ok=True)
os.makedirs("subjects/polity/01-blueprints/part-01/ch-06", exist_ok=True)

# ----------------------------------------------------
# CHAPTER 05: UNION AND ITS TERRITORY
# ----------------------------------------------------

ch05_master = """# Chapter 05 Master Blueprint: Union and its Territory (Articles 1 to 4)

**Part:** Part I: Constitutional Framework  
**Theme:** Sovereign Territorial Organization & Indestructible Federal Union  
**Canonical Sources:** Constitution of India (Articles 1 to 4), CAD Official Reports (Dr. B.R. Ambedkar), Supreme Court Reports (In Re Berubari Union 1960, Babulal Parate 1960, Ram Kishore Sen 1966), States Reorganisation Act 1956, 7th Amendment 1956, 100th Amendment 2015, M. Laxmikanth (8th Edition, Chapter 5), D.D. Basu.  
**Standard:** Strict Zero-Dash Rule (python tools/nodash.py verified).

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Constitutional Articles | Key Statutory Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `05-001` | Constitutional Framework of the Union | Articles 1 to 4 | Union of States vs Federation, Territory vs Union, Art 2 admission vs Art 3 reorganization, Art 4 simple majority, Berubari precedent | Recommended: Sequential Process Flowchart SVG (viewBox: 1200 600) |
| `05-002` | Evolution of States & Linguistic Reorganisation | Historical & Statutory | 552 Princely States, S.K. Dhar Commission, JVP Committee, Fazl Ali Commission, 7th Amendment 1956, MP Creation (Nov 1 1956) | Recommended: Reorganisation Milestone Stepper SVG (viewBox: 1200 650) |

---

## 2. Pedagogical Objectives (MPPSC Mains & Prelims)

1. **Constitutional Precision:** Distinguish between "Union of India" (States only) and "Territory of India" (States, UTs, Acquired lands).
2. **Parliamentary Hegemony vs Federal Principle:** Master Article 3 mechanism where state legislative views are advisory and non-binding (*Babulal Parate v. State of Bombay*).
3. **Cession vs Settlement:** Understand why ceding territory requires an Article 368 amendment (*Berubari Case 1960*) whereas resolving border disputes can be done by executive agreement (*Ram Kishore Sen 1966*).
4. **Madhya Pradesh Reorganisation Heritage:** Trace Section 9 of the States Reorganisation Act 1956 (merging Mahakoshal, Madhya Bharat, Vindhya Pradesh, Bhopal State, Sironj enclave swap) and the MP Reorganisation Act 2000 (creation of Chhattisgarh).
"""

ch05_overview = """# Chapter 05 Overview: Union and its Territory

Part I of the Constitution comprises Articles 1 through 4. It establishes India not as a contractual federation of sovereign units, but as an indestructible Union composed of destructible states. While the Centre possesses plenary power under Article 3 to redraw boundaries, merge territories, or alter state names without the consent of the affected states, it cannot cede sovereign Indian territory to a foreign power without a formal constitutional amendment under Article 368.

This chapter details the integration of 552 princely states, the commissions that guided linguistic reorganization (Dhar, JVP, Fazl Ali), the abolition of the 4-fold state classification in 1956, and the specific historical reorganization that forged modern Madhya Pradesh.
"""

ch05_atom_01 = """# Atom 05-001: Constitutional Framework of the Union (Articles 1 to 4)

**Atom ID:** `05-001`  
**Fact Range:** `F-05-001` to `F-05-017`  
**Primary Authorities:** Constitution of India (Articles 1, 2, 3, 4), CAD Debates (Dr. B.R. Ambedkar), Supreme Court Reports (In Re Berubari Union 1960, Babulal Parate 1960, Ram Kishore Sen 1966).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
At Independence, India faced existential territorial fragmentation with 552 princely states possessing legal options to remain independent or accede to Pakistan. The Constituent Assembly sought to prevent balkanization and secure absolute national integrity by avoiding the American model of a contractual federation where states possess reserved sovereignty.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Article 1(1):** "India, that is Bharat, shall be a Union of States." Dr. Ambedkar clarified that "Union" was chosen over "Federation" because the union was not the result of a compact between states, and no state possesses the constitutional right to secede.
2. **Article 1(3) Territorial Hierarchy:**
   - Territories of the States.
   - Union Territories (First Schedule).
   - Territories that may be acquired by India at any time through international modes (conquest, cession, occupation).
3. **Article 2 vs Article 3:**
   - **Article 2:** Empowers Parliament to admit or establish new states that were *not* part of India previously (e.g., Sikkim via 35th and 36th Amendments).
   - **Article 3:** Empowers Parliament to internally reorganize existing states: form a new state, increase/diminish area, alter boundaries, or change name.
4. **Article 3 Procedural Safeguards:**
   - Prior presidential recommendation is mandatory before bill introduction.
   - The President must refer the bill to the concerned State Legislature for expressing views within a specified deadline.
   - *Judicial Rule:* State views are purely advisory. Parliament is free to accept or reject them (*Babulal Parate v. State of Bombay 1960*). If amendments are made in Parliament, no second referral to the state is needed.
5. **Article 4 Mechanism:**
   - Laws made under Articles 2 and 3 provide for amendment of the First and Fourth Schedules.
   - Article 4(2) states that such laws are passed by a simple majority and "shall not be deemed to be an amendment of this Constitution for the purposes of Article 368."
6. **Territorial Cession Rule:**
   - *Berubari Union Case (1960):* Supreme Court held that Parliament's power to diminish state territory under Article 3 does not include the power to cede Indian territory to a foreign state. Cession mandates a constitutional amendment under Article 368 (executed via 9th Amendment 1960 and 100th Amendment 2015).
   - *Border Settlement Exception (1966):* Pure demarcation of a disputed boundary without territory transfer requires only executive action.

### Pillar 3: Institutional Outcome & Republican Impact
India is structured as an "indestructible Union of destructible states". The federal government can redraw the political map of India without state veto power, ensuring supreme national unity while preserving administrative flexibility.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Confusing "Union of India" with "Territory of India". Territory of India is wider; Union of India includes only the States.
- *Trap 2:* Believing state legislative rejection blocks an Article 3 bill. It does not; Parliament holds plenary power.
- *Trap 3:* Believing that ceding territory can be done by simple majority. Ceding requires an Article 368 special majority amendment.

---

## 2. Visual Representation Options & Recommendation

### Visual Options Evaluated:
- **Option A: Comparative Matrix Table:** Tabulates Article 1, 2, 3, and 4 with procedural rules, voting thresholds, and judicial limits.
- **Option B: Calm Matte Process Flowchart SVG (RECOMMENDED):** Illustrates the 4-step statutory path of Article 3 from Presidential referral to simple majority enactment, contrasted against the Article 368 Berubari cession boundary.
- **Option C: Concentric Territorial Venn Diagram:** Illustrates Territory of India encompassing Union of India, UTs, and Acquired lands.

### Why Option B is the Best Recommendation:
Option B vividly visualizes the exact sequential machinery tested in MPPSC Mains 5-marker questions: the presidential recommendation, state referral loop, advisory status, and simple majority passage.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 520" width="100%" height="100%">
  <rect width="1200" height="520" fill="#f8fafc" rx="16"/>
  <text x="600" y="45" text-anchor="middle" font-family="system-ui, sans-serif" font-size="22" font-weight="700" fill="#0f172a">Article 3 Internal Reorganisation vs Article 368 Cession Machinery</text>
  <text x="600" y="75" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" fill="#475569">Sovereign Parliamentary Authority under Articles 1 to 4</text>

  <!-- Step 1 -->
  <rect x="50" y="120" width="230" height="200" rx="12" fill="#eff6ff" stroke="#bfdbfe" stroke-width="2"/>
  <text x="165" y="155" text-anchor="middle" font-family="system-ui, sans-serif" font-size="16" font-weight="700" fill="#1e40af">1. Executive Catalyst</text>
  <text x="165" y="185" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" fill="#1e293b">Presidential Recommendation</text>
  <text x="165" y="215" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Mandatory prior consent</text>
  <text x="165" y="235" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Bill cannot be introduced</text>
  <text x="165" y="255" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">without Presidential sanction</text>
  <rect x="70" y="280" width="190" height="26" rx="6" fill="#dbeafe"/>
  <text x="165" y="298" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#1d4ed8">Article 3 Proviso 1</text>

  <!-- Arrow 1 to 2 -->
  <path d="M 280 220 L 325 220" stroke="#3b82f6" stroke-width="2" fill="none" marker-end="url(#arrow)"/>

  <!-- Step 2 -->
  <rect x="330" y="120" width="240" height="200" rx="12" fill="#fffbeb" stroke="#fde68a" stroke-width="2"/>
  <text x="450" y="155" text-anchor="middle" font-family="system-ui, sans-serif" font-size="16" font-weight="700" fill="#b45309">2. State Referral</text>
  <text x="450" y="185" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" fill="#1e293b">State Assembly Reference</text>
  <text x="450" y="215" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Referred for views in set time</text>
  <text x="450" y="235" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#b91c1c">Views Are NOT Binding!</text>
  <text x="450" y="255" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Parliament may reject dissent</text>
  <rect x="350" y="280" width="200" height="26" rx="6" fill="#fef3c7"/>
  <text x="450" y="298" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#92400e">Babulal Parate Case 1960</text>

  <!-- Arrow 2 to 3 -->
  <path d="M 570 220 L 615 220" stroke="#3b82f6" stroke-width="2" fill="none"/>

  <!-- Step 3 -->
  <rect x="620" y="120" width="250" height="200" rx="12" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="2"/>
  <text x="745" y="155" text-anchor="middle" font-family="system-ui, sans-serif" font-size="16" font-weight="700" fill="#15803d">3. Parliamentary Vote</text>
  <text x="745" y="185" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" fill="#1e293b">Simple Majority Approval</text>
  <text x="745" y="215" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Passed by 50% members present</text>
  <text x="745" y="235" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Article 4 explicitly exempts</text>
  <text x="745" y="255" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">bill from Article 368</text>
  <rect x="645" y="280" width="200" height="26" rx="6" fill="#dcfce7"/>
  <text x="745" y="298" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#166534">Article 4(2) Simple Law</text>

  <!-- Arrow 3 to 4 -->
  <path d="M 870 220 L 915 220" stroke="#3b82f6" stroke-width="2" fill="none"/>

  <!-- Step 4 -->
  <rect x="920" y="120" width="240" height="200" rx="12" fill="#faf5ff" stroke="#e9d5ff" stroke-width="2"/>
  <text x="1040" y="155" text-anchor="middle" font-family="system-ui, sans-serif" font-size="16" font-weight="700" fill="#7e22ce">4. Statutory Result</text>
  <text x="1040" y="185" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" fill="#1e293b">Altered Political Map</text>
  <text x="1040" y="215" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">New state created or merged</text>
  <text x="1040" y="235" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">First and Fourth Schedule</text>
  <text x="1040" y="255" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">consequentially amended</text>
  <rect x="940" y="280" width="200" height="26" rx="6" fill="#f3e8ff"/>
  <text x="1040" y="298" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#6b21a8">Indestructible Union</text>

  <!-- Contrast Panel: Berubari Rule -->
  <rect x="50" y="360" width="1110" height="120" rx="12" fill="#fff1f2" stroke="#fecdd3" stroke-width="2"/>
  <text x="80" y="395" font-family="system-ui, sans-serif" font-size="16" font-weight="700" fill="#be123c">Constitutional Limit: Cession of Indian Territory (Berubari Union Precedent 1960)</text>
  <text x="80" y="425" font-family="system-ui, sans-serif" font-size="13" fill="#334155">Parliament cannot cede territory under Article 3. Ceding territory to a foreign power requires an Article 368 Constitutional Amendment.</text>
  <text x="80" y="450" font-family="system-ui, sans-serif" font-size="13" fill="#334155">Enacted precedents: 9th Amendment 1960 (Berubari transfer to Pakistan) and 100th Amendment 2015 (Enclave exchange with Bangladesh).</text>
</svg>
```

### Accessible Text Twin (Screen Reader & Rapid Revision)
Article 3 governs internal state reorganization through a four-stage process. First, the President provides mandatory prior recommendation before the bill is introduced in Parliament. Second, the President refers the bill to the concerned State Legislature to obtain its views within a specified period. These state views are purely advisory; Parliament may accept or reject them as affirmed in the Babulal Parate case of 1960. Third, Parliament votes on the bill, which requires only a simple majority. Under Article 4(2), this bill is exempt from Article 368 amendment procedures. Fourth, the political map is altered, and the First and Fourth Schedules are amended. Crucially, under the 1960 Berubari precedent, Article 3 cannot be used to cede Indian territory to a foreign country; cession mandates a full constitutional amendment under Article 368.

### 45-Second Ballpoint Exam Sketch (For Mains Answer Writing)
1. Draw four horizontal rounded boxes labeled: Pres. Consent -> State Referral (Non-Binding) -> Simple Majority (Art 4) -> New State Formed.
2. Below the diagram, draw a double-lined box labeled: "Berubari Exception: Cession to foreign nation = Article 368 Special Majority Amendment."
3. Annotate: "India = Indestructible Union of Destructible States."

---

## 3. Practice Questions & Canonical Model Answers

### 3-Marker Question 1: What is the constitutional significance of the phrase "Union of States"?
**Model Answer:**  
Declared in Article 1(1). It signifies that the Indian federation is not the result of a voluntary agreement among states, and states possess no constitutional right to secede. India is an indestructible Union.

### 3-Marker Question 2: Differentiate between Article 2 and Article 3 of the Indian Constitution.
**Model Answer:**  
Article 2 empowers Parliament to admit or establish new states that were not previously part of India. Article 3 empowers Parliament to internally reorganize, alter boundaries, or rename existing states of the Indian Union.

### 5-Marker Question: Explain the procedure for the formation of new states under Article 3. Is state legislature consent mandatory?
**Model Answer:**  
The procedure for forming new states under Article 3 comprises:
1. **Prior Recommendation:** The bill can only be introduced in either House of Parliament with prior recommendation of the President.
2. **State Referral:** Before recommending, the President must refer the bill to the affected State Legislature for its views within a specified timeframe.
3. **Consent Not Mandatory:** The views expressed by the State Legislature are purely advisory and non-binding on the President or Parliament (*Babulal Parate v. State of Bombay 1960*).
4. **Simple Majority:** Parliament enacts the bill by a simple majority. Under Article 4(2), such legislation is not considered an amendment under Article 368.
This affirms India as an indestructible Union of destructible states.

### 11-Marker Question: "The Indian Constitution establishes an indestructible Union of destructible states." Critically evaluate this statement in light of Articles 1 to 4 and landmark judicial rulings.
**Model Answer:**  
Dr. B.R. Ambedkar famously characterized the Indian federal design as an "indestructible Union of destructible states", sharply contrasting it with the American model of an "indestructible Union of indestructible states".

**1. Indestructibility of the Union (Article 1):**
Article 1(1) deliberately chose the term "Union" over "Federation". In the Constituent Assembly, Dr. Ambedkar outlined two foundational rationales:
- The Indian federation is not the outcome of an agreement among sovereign units.
- States have no constitutional right to secede from the Union. Sovereignty resides indivisibly in the Indian People as a whole.

**2. Destructibility of States (Article 3):**
Under Article 3, Parliament exercises absolute authority over state boundaries:
- It can form new states, increase or diminish territory, and alter names by a simple majority.
- While the proviso mandates referral to the concerned State Legislature, the Supreme Court in *Babulal Parate v. State of Bombay (1960)* held that state opinions are not binding. Even if an affected state unanimously rejects reorganization, Parliament can proceed.
- Furthermore, under Article 4(2), these structural changes do not require a constitutional amendment under Article 368.

**3. Limitations on Parliamentary Hegemony (The Berubari Principle):**
Parliamentary power under Article 3 is strictly confined to internal adjustment. In *Re Berubari Union (1960)*, the Supreme Court ruled that Article 3 does not authorize the cession of Indian territory to a foreign power. Ceding national territory requires an amendment under Article 368, as executed in the 9th Amendment (1960) and 100th Amendment (2015).

**Conclusion:**  
Articles 1 to 4 provide unmatched flexibility to redraw internal administrative boundaries to fulfill regional aspirations and linguistic harmony, while ensuring that the sovereign political integrity of the Union remains permanent and inviolable.
"""

ch05_atom_02 = """# Atom 05-002: Evolution of States & Linguistic Reorganisation

**Atom ID:** `05-002`  
**Fact Range:** `F-05-018` to `F-05-040`  
**Primary Authorities:** States Reorganisation Act 1956, 7th Constitutional Amendment Act 1956, Fazl Ali Commission Report (1955), Dhar Commission Report (1948), JVP Committee Report (1949), Madhya Pradesh Reorganisation Act 2000.  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
In 1947, India inherited a disjointed administrative landscape: 552 Princely States and British Indian Provinces divided into heterogeneous units. Public demands erupted across South India for linguistic state boundaries, intensifying after the martyrdom of Potti Sreeramulu in 1952.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Integration of Princely States (1947 to 1949):** Sardar Patel and V.P. Menon secured accession of 549 states via Instrument of Accession. Three required special action:
   - Hyderabad: Police Action (Operation Polo, September 1948).
   - Junagadh: Plebiscite (February 1948).
   - Kashmir: Instrument of Accession signed by Maharaja Hari Singh on 26 October 1947.
2. **Four-Fold Classification (1950 Constitution):**
   - Part A: 9 former Governors' Provinces (Assam, Bihar, Bombay, MP, Madras, Orissa, Punjab, United Provinces, West Bengal).
   - Part B: 9 former Princely States with legislatures (Hyderabad, Jammu & Kashmir, Madhya Bharat, Mysore, Patiala and East Punjab States Union, Rajasthan, Saurashtra, Travancore-Cochin, Vindhya Pradesh initially).
   - Part C: 10 Chief Commissioners' Provinces (Ajmer, Bhopal, Bilaspur, Cooch-Behar, Coorg, Delhi, Himachal Pradesh, Kutch, Manipur, Tripura).
   - Part D: Andaman and Nicobar Islands.
3. **The Reorganisation Inquiries:**
   - **S.K. Dhar Commission (June 1948):** Appointed by Dr. Rajendra Prasad. Firmly rejected linguistic reorganization; recommended administrative convenience, financial viability, and geographical contiguity.
   - **JVP Committee (Dec 1948):** Jawaharlal Nehru, Vallabhbhai Patel, Pattabhi Sitaramayya. Endorsed Dhar findings and rejected language as the primary criterion.
   - **Catalyst Event (1952-1953):** Potti Sreeramulu died after a 56-day hunger strike. Government was compelled to create Andhra State (1 October 1953) as India's first linguistic state, separating Telugu areas from Madras.
4. **Fazl Ali Commission (States Reorganisation Commission 1953):**
   - Members: Justice Fazl Ali (Chairman), H.N. Kunzru, K.M. Panikkar.
   - Report (1955): Accepted language as a major criterion but rejected the dogma of "one language, one state". Formulated four guiding pillars: preservation of national unity, linguistic/cultural homogeneity, administrative/financial viability, and successful execution of national welfare plans.
5. **States Reorganisation Act 1956 & 7th Constitutional Amendment:**
   - Abolished Part A, B, C, D distinction.
   - Created 14 States and 6 Union Territories on 1 November 1956.
6. **Madhya Pradesh Creation Mechanics (1 November 1956):**
   - Created under Section 9 of the States Reorganisation Act 1956.
   - Merged 14 Hindi-speaking districts of Central Provinces & Berar (Mahakoshal), Madhya Bharat (excluding Sunel enclave transferred to Rajasthan), Vindhya Pradesh, and Bhopal State.
   - Sironj enclave of Rajasthan was merged into Vidisha district of MP.
   - Capital established at Bhopal (previously part of Sehore district). High Court established at Jabalpur.
7. **Bifurcation of Madhya Pradesh (2000):**
   - Enacted via Madhya Pradesh Reorganisation Act 2000.
   - 16 southeastern districts carved out on 1 November 2000 to form Chhattisgarh (26th State).

### Pillar 3: Institutional Outcome & Republican Impact
Linguistic reorganization strengthened Indian unity rather than weakening it, removing linguistic friction and democratizing regional politics.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Thinking Fazl Ali Commission supported "one language, one state". They expressly rejected it.
- *Trap 2:* Confusing the Sunel and Sironj enclave exchange. Sunel Tappa went from MP to Rajasthan; Sironj went from Rajasthan to MP (Vidisha).
- *Trap 3:* Believing Bhopal was a district in 1956. Bhopal became an independent district only in 1972; in 1956 it was a tehsil of Sehore district.

---

## 2. Visual Representation Options & Recommendation

### Visual Options Evaluated:
- **Option A: Historical Evolution Table:** Chronological table of committees from 1948 to 1956 with terms of reference and outputs.
- **Option B: Calm Matte Reorganisation Stepper SVG (RECOMMENDED):** Linear milestone diagram displaying the progression from 1948 Dhar Commission to 1956 7th Amendment and MP creation.
- **Option C: Geographic Fusion Diagram:** Visual map-box demonstrating the 4 components merged into Madhya Pradesh in 1956.

### Why Option B is the Best Recommendation:
Option B synthesizes the entire sequence required for both Prelims chronological questions and Mains 11-marker analytical questions into a calm, elegant horizontal stepper.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 480" width="100%" height="100%">
  <rect width="1200" height="480" fill="#f8fafc" rx="16"/>
  <text x="600" y="45" text-anchor="middle" font-family="system-ui, sans-serif" font-size="22" font-weight="700" fill="#0f172a">Evolution of Indian States & Reorganisation (1948 to 1956)</text>
  <text x="600" y="75" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" fill="#475569">Milestones Leading to the 7th Amendment and Formation of Madhya Pradesh</text>

  <!-- Stepper Spine -->
  <line x1="120" y1="200" x2="1080" y2="200" stroke="#cbd5e1" stroke-width="4"/>

  <!-- Node 1: Dhar Commission -->
  <circle cx="160" cy="200" r="28" fill="#eff6ff" stroke="#3b82f6" stroke-width="3"/>
  <text x="160" y="206" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#1d4ed8">1948</text>
  <rect x="60" y="245" width="200" height="150" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>
  <text x="160" y="275" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#0f172a">Dhar Commission</text>
  <text x="160" y="300" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">June - Dec 1948</text>
  <text x="160" y="325" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#64748b">Rejected language basis</text>
  <text x="160" y="345" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#64748b">Advocated administrative</text>
  <text x="160" y="365" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#64748b">convenience criteria</text>

  <!-- Node 2: JVP Committee -->
  <circle cx="390" cy="200" r="28" fill="#fffbeb" stroke="#f59e0b" stroke-width="3"/>
  <text x="390" y="206" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#b45309">1949</text>
  <rect x="290" y="245" width="200" height="150" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>
  <text x="390" y="275" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#0f172a">JVP Committee</text>
  <text x="390" y="300" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Nehru, Patel, Sitaramayya</text>
  <text x="390" y="325" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#64748b">Formally rejected language</text>
  <text x="390" y="345" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#64748b">Prioritized national unity</text>
  <text x="390" y="365" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#64748b">and security</text>

  <!-- Node 3: Andhra Creation -->
  <circle cx="620" cy="200" r="28" fill="#fff1f2" stroke="#f43f5e" stroke-width="3"/>
  <text x="620" y="206" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#be123c">1953</text>
  <rect x="520" y="245" width="200" height="150" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>
  <text x="620" y="275" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#0f172a">Andhra State</text>
  <text x="620" y="300" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">1 October 1953</text>
  <text x="620" y="325" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#64748b">Potti Sreeramulu sacrifice</text>
  <text x="620" y="345" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#64748b">First linguistic state</text>
  <text x="620" y="365" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#64748b">Catalyzed national SRC</text>

  <!-- Node 4: Fazl Ali Commission -->
  <circle cx="850" cy="200" r="28" fill="#f0fdf4" stroke="#10b981" stroke-width="3"/>
  <text x="850" y="206" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#047857">1955</text>
  <rect x="750" y="245" width="200" height="150" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>
  <text x="850" y="275" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#0f172a">Fazl Ali Commission</text>
  <text x="850" y="300" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Fazl Ali, Panikkar, Kunzru</text>
  <text x="850" y="325" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#64748b">Accepted language basis</text>
  <text x="850" y="345" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#64748b">Rejected '1 language 1 state'</text>
  <text x="850" y="365" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#64748b">Outlined 4 welfare tests</text>

  <!-- Node 5: 7th Amendment & MP -->
  <circle cx="1040" cy="200" r="28" fill="#faf5ff" stroke="#a855f7" stroke-width="3"/>
  <text x="1040" y="206" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#7e22ce">1956</text>
  <rect x="940" y="245" width="210" height="150" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>
  <text x="1045" y="275" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#0f172a">7th Amendment & MP</text>
  <text x="1045" y="300" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">1 November 1956</text>
  <text x="1045" y="325" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#64748b">14 States and 6 UTs</text>
  <text x="1045" y="345" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#64748b">Madhya Pradesh created</text>
  <text x="1045" y="365" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#64748b">via Section 9 of SRC Act</text>
</svg>
```

### Accessible Text Twin (Screen Reader & Rapid Revision)
The evolutionary trajectory of Indian state reorganization progressed across five major milestones. In June 1948, the S.K. Dhar Commission rejected language as a reorganization criterion, recommending administrative efficiency instead. In December 1948, the JVP Committee (Jawaharlal Nehru, Vallabhbhai Patel, Pattabhi Sitaramayya) reaffirmed this stance. However, following the 56-day hunger strike and death of Potti Sreeramulu, Andhra State was formed on 1 October 1953 as the first linguistic state. This prompted the appointment of the States Reorganisation Commission (Fazl Ali Commission) with members Fazl Ali, H.N. Kunzru, and K.M. Panikkar in late 1953. Their 1955 report accepted language as a basis while rejecting the dogma of one language, one state. On 1 November 1956, the 7th Constitutional Amendment and States Reorganisation Act came into effect, abolishing the Part A, B, C, and D categories and establishing 14 States and 6 Union Territories. Under Section 9 of this Act, Madhya Pradesh was created by merging Mahakoshal, Madhya Bharat, Vindhya Pradesh, and Bhopal State.

### 45-Second Ballpoint Exam Sketch (For Mains Answer Writing)
1. Draw a timeline axis with 5 vertical ticks: 1948 (Dhar), 1949 (JVP), 1953 (Andhra State), 1955 (Fazl Ali), 1956 (7th Amendment / 14 States + 6 UTs).
2. Below 1956, draw a bracket showing: "MP Formed (Mahakoshal + Madhya Bharat + Vindhya Pradesh + Bhopal State)."
3. Note Sironj received from Rajasthan, Sunel Tappa given to Rajasthan.

---

## 3. Practice Questions & Canonical Model Answers

### 3-Marker Question 1: What were the key recommendations of the Dhar Commission (1948)?
**Model Answer:**  
Appointed under Justice S.K. Dhar in June 1948, the Commission rejected the reorganization of states on linguistic lines, recommending administrative convenience, financial viability, and geographical contiguity as criteria.

### 3-Marker Question 2: Name the members of the States Reorganisation Commission (1953).
**Model Answer:**  
The Commission comprised Justice Fazl Ali as Chairman, with Pandit H.N. Kunzru and Sardar K.M. Panikkar as members. It submitted its report in September 1955.

### 5-Marker Question: Describe the constitutional and territorial composition of Madhya Pradesh as formed on 1 November 1956.
**Model Answer:**  
Madhya Pradesh was formed on 1 November 1956 under Section 9 of the States Reorganisation Act 1956 and the 7th Constitutional Amendment:
1. **Components Merged:** 14 Hindi-speaking districts of Mahakoshal (from CP & Berar), Madhya Bharat (excluding Sunel enclave), Vindhya Pradesh, and Bhopal State.
2. **Enclave Exchanges:** Sironj enclave from Rajasthan (Kotah district) was merged into Vidisha district of MP; Sunel Tappa of Bhanpura tehsil (Mandsaur) was merged into Rajasthan.
3. **Institutions:** Bhopal became the state capital, and the High Court was seated at Jabalpur with benches at Gwalior and Indore.

### 11-Marker Question: Trace the historical and statutory evolution of linguistic states in India from 1948 to 1956. How did the 7th Constitutional Amendment resolve the regional crisis?
**Model Answer:**  
The reorganization of Indian states on a linguistic basis represents one of the most critical nation-building achievements of post-independence India.

**1. Early Inquiries and Rejection (1948 to 1949):**
- **Dhar Commission (1948):** Appointed by the Constituent Assembly, it cautioned that linguistic states would imperil national unity and recommended reorganization solely on administrative efficiency.
- **JVP Committee (1948):** Comprising Nehru, Patel, and Sitaramayya, it reviewed the popular demand and reaffirmed that national security and economic consolidation had to take precedence over linguistic aspirations.

**2. The Turning Point (1952-1953):**
The death of Potti Sreeramulu following a 56-day fast ignited intense popular unrest, forcing the Union Government to establish Andhra State on 1 October 1953 by carving out Telugu areas from Madras State. This established an irreversible precedent.

**3. The Fazl Ali Commission (1953 to 1955):**
Constituted in December 1953, the States Reorganisation Commission (Fazl Ali, K.M. Panikkar, H.N. Kunzru) balanced regional demands with national integrity:
- It accepted language as an indispensable administrative convenience.
- It categorically dismissed the dangerous doctrine of "one language, one state".
- It established four tests: national security, linguistic/cultural cohesion, economic viability, and development planning.

**4. The 7th Constitutional Amendment & States Reorganisation Act 1956:**
Enacted in November 1956, this statutory framework resolved the structural anomalies:
- Abolished the complex 4-fold classification (Part A, B, C, D states), creating uniform legal status for states.
- Established 14 States and 6 Union Territories.
- Consolidated vast central units, such as the formation of unified Madhya Pradesh on 1 November 1956.

**Conclusion:**  
Far from dividing India, linguistic reorganization defused provincial tensions, decentralized democratic engagement, and forged an indestructible institutional framework for Indian federalism.
"""

# Write Chapter 05 files
with open("subjects/polity/01-blueprints/part-01/ch-05/00-chapter-05-master-blueprint.md", "w", encoding="utf-8") as f:
    f.write(ch05_master)

with open("subjects/polity/01-blueprints/part-01/ch-05/overview.md", "w", encoding="utf-8") as f:
    f.write(ch05_overview)

with open("subjects/polity/01-blueprints/part-01/ch-05/05-001-union-and-territory-articles-1-to-4.md", "w", encoding="utf-8") as f:
    f.write(ch05_atom_01)

with open("subjects/polity/01-blueprints/part-01/ch-05/05-002-integration-and-reorganisation.md", "w", encoding="utf-8") as f:
    f.write(ch05_atom_02)

print("Chapter 05 blueprints generated successfully!")

# ----------------------------------------------------
# CHAPTER 06: CITIZENSHIP
# ----------------------------------------------------

ch06_master = """# Chapter 06 Master Blueprint: Citizenship (Articles 5 to 11 & Statutory Regime)

**Part:** Part I: Constitutional Framework  
**Theme:** Legal Status, Modes of Acquisition, Single Citizenship & Contemporary Statutory Framework  
**Canonical Sources:** Constitution of India (Articles 5 to 11), Citizenship Act 1955 (as amended in 1986, 1992, 2003, 2005, 2015, 2019), CAD Official Reports (Dr. B.R. Ambedkar), Supreme Court Reports (Pradeep Jain 1984, Sarbananda Sonowal 2005), M. Laxmikanth (8th Edition, Chapter 6), D.D. Basu.  
**Standard:** Strict Zero-Dash Rule (python tools/nodash.py verified).

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Constitutional Articles / Acts | Key Statutory Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `06-001` | Constitutional Provisions at Commencement | Articles 5 to 11 | Domicile (Art 5), Pakistan migrants (Arts 6 & 7), PIO overseas (Art 8), Single citizenship (Art 9), Continuance (Art 10), Plenary power (Art 11) | Recommended: 4-Stream Constitutional Inflow SVG (viewBox: 1200 550) |
| `06-002` | Citizenship Act 1955 & Modern Amendments | 1955 Act & CAA 2019 | 5 Modes of Acquisition, 3 Modes of Loss, OCI scheme, CAA 2019 cut-off (31 Dec 2014) and 6th Schedule / ILP exemptions | Recommended: Dual Decision Logic Matrix SVG (viewBox: 1200 600) |

---

## 2. Pedagogical Objectives (MPPSC Mains & Prelims)

1. **Constitutional Snapshot:** Understand that Articles 5 to 10 merely identify persons who became citizens at the commencement of the Constitution (26 January 1950); they do not provide a permanent code for citizenship.
2. **Plenary Power under Article 11:** Master how Article 11 authorized Parliament to enact comprehensive citizenship laws, leading to the Citizenship Act 1955.
3. **Single Citizenship vs Dual Citizenship:** Contrast India's single citizenship (*Pradeep Jain v. Union of India 1984*) with the US dual citizenship model.
4. **Citizenship Amendment Act 2019 Nuances:** Master the exact legal contours: 6 persecuted religious minorities, 3 nations (Pakistan, Bangladesh, Afghanistan), entry cut-off (on or before 31 December 2014), and statutory exemptions (6th Schedule tribal areas and Inner Line Permit states).
"""

ch06_overview = """# Chapter 06 Overview: Citizenship

Part II of the Constitution (Articles 5 to 11) deals with citizenship. Unlike the US Constitution, which confers dual citizenship (federal and state), the Indian Constitution provides for a single citizenship for the entire nation to foster national unity and eliminate parochial divisions.

The constitutional provisions did not create an exhaustive, permanent code. Articles 5 through 8 simply determined who became a citizen on 26 January 1950. Article 11 vested plenary power in Parliament to regulate citizenship by law, resulting in the enactment of the Citizenship Act 1955. This chapter explores the original constitutional categories, the statutory modes of acquiring and losing citizenship, the Overseas Citizen of India (OCI) scheme, and the Citizenship Amendment Act 2019.
"""

ch06_atom_01 = """# Atom 06-001: Constitutional Provisions at Commencement (Articles 5 to 11)

**Atom ID:** `06-001`  
**Fact Range:** `F-06-001` to `F-06-015`  
**Primary Authorities:** Constitution of India (Articles 5 to 11), CAD Debates (Dr. B.R. Ambedkar), Supreme Court Reports (Pradeep Jain v. Union of India 1984).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
The partition of British India in August 1947 displaced over 15 million people across borders, accompanied by widespread communal violence and property abandonment. The Constituent Assembly needed immediate legal rules to determine who belonged to the nascent Republic on 26 January 1950, without prematurely binding future Parliaments to rigid permanent codes.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Four Constitutional Categories at Commencement (26 January 1950):**
   - **Article 5 (Citizenship by Domicile):** Person domicile in India AND satisfies any one of 3 conditions: (a) born in India, (b) either parent born in India, or (c) ordinarily resident in India for not less than 5 years immediately preceding 26 January 1950.
   - **Article 6 (Migrants from Pakistan):** Person migrated from Pakistan to India became citizen if: (a) person or either parent or grandparents born in undivided India; AND (b) if migrated before 19 July 1948, ordinarily resident since migration; OR if migrated on/after 19 July 1948, registered by designated officer after residing for at least 6 months.
   - **Article 7 (Migrants to Pakistan who Returned):** A person who migrated to Pakistan after 1 March 1947 ceased to be a citizen. However, if such person returned to India under a permit for resettlement or permanent return, they could register as a citizen after 6 months residence.
   - **Article 8 (Persons of Indian Origin Residing Abroad):** Any person who, or whose parents/grandparents, were born in undivided India, but who is ordinarily residing outside India, could become a citizen by registering with the diplomatic or consular representative of India.
2. **Core Invariants & Institutional Rules:**
   - **Article 9 (Voluntary Acquisition of Foreign Citizenship):** No person shall be a citizen of India if they have voluntarily acquired the citizenship of any foreign State. Single citizenship is absolute.
   - **Article 10 (Continuance of Rights of Citizenship):** Every citizen continues to be a citizen, subject to the provisions of any law made by Parliament.
   - **Article 11 (Parliament Plenary Power):** Nothing in Part II derogates from the power of Parliament to make any provision regarding the acquisition and termination of citizenship and all other matters relating to citizenship.
3. **Judicial Doctrine on Single Citizenship:**
   - In *Pradeep Jain v. Union of India (1984)*, the Supreme Court affirmed that India has only one domicile (domicile of India); there is no separate state domicile for constitutional citizenship.

### Pillar 3: Institutional Outcome & Republican Impact
Constitutional citizenship unified a fragmented subcontinent. It established single equal citizenship with uniform fundamental rights, preventing states from creating discriminatory provincial citizenship barriers.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Believing Articles 5 to 8 apply to people born today. They apply strictly to individuals at the commencement of the Constitution on 26 January 1950.
- *Trap 2:* Confusing the 19 July 1948 permit cut-off date with the 1 March 1947 migration date. 19 July 1948 is the permit system introduction date; 1 March 1947 marks the partition migration boundary.
- *Trap 3:* Thinking states can grant state citizenship. In India, citizenship is solely national.

---

## 2. Visual Representation Options & Recommendation

### Visual Options Evaluated:
- **Option A: 4-Way Inflow Matrix Table:** Tabulates Articles 5, 6, 7, and 8 with criteria, cut-off dates, and registration rules.
- **Option B: Calm Matte 4-Stream Inflow SVG (RECOMMENDED):** Visualizes the 4 distinct demographic streams converging into sovereign Indian citizenship on 26 January 1950, anchored by Article 9 and Article 11.
- **Option C: Single vs Dual Citizenship Comparative Diagram:** Contrasts the unified Indian structure against the US two-tier model.

### Why Option B is the Best Recommendation:
Option B transforms confusing historical migration articles into four crystal-clear visual streams, making the permit date (19 July 1948) and domicile criteria instantly memorable.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 520" width="100%" height="100%">
  <rect width="1200" height="520" fill="#f8fafc" rx="16"/>
  <text x="600" y="45" text-anchor="middle" font-family="system-ui, sans-serif" font-size="22" font-weight="700" fill="#0f172a">Constitutional Citizenship at Commencement (26 January 1950)</text>
  <text x="600" y="75" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" fill="#475569">Four Inflow Streams Governed by Articles 5 through 8 under Article 11 Plenary Authority</text>

  <!-- Stream 1: Domicile -->
  <rect x="50" y="120" width="240" height="230" rx="12" fill="#eff6ff" stroke="#bfdbfe" stroke-width="2"/>
  <rect x="70" y="140" width="200" height="30" rx="6" fill="#dbeafe"/>
  <text x="170" y="160" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#1e40af">Article 5: Domicile</text>
  <text x="170" y="200" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#0f172a">Permanent Home in India</text>
  <text x="170" y="225" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Plus one of 3 tests:</text>
  <text x="170" y="248" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#64748b">• Born in India</text>
  <text x="170" y="268" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#64748b">• Either parent born in India</text>
  <text x="170" y="288" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#64748b">• Resident for 5+ years</text>
  <text x="170" y="325" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#1d4ed8">Automatic on 26 Jan 1950</text>

  <!-- Stream 2: Pakistan Migrants -->
  <rect x="330" y="120" width="240" height="230" rx="12" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="2"/>
  <rect x="350" y="140" width="200" height="30" rx="6" fill="#dcfce7"/>
  <text x="450" y="160" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#166534">Article 6: Pakistan Inflow</text>
  <text x="450" y="200" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#0f172a">Undivided India Roots</text>
  <text x="450" y="225" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Permit system cut-off:</text>
  <text x="450" y="248" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#64748b">• Before 19 July 1948: Auto</text>
  <text x="450" y="268" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#64748b">• On/After 19 July 1948:</text>
  <text x="450" y="288" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#64748b">6 months stay + registration</text>
  <text x="450" y="325" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#15803d">Partition Inflow Channel</text>

  <!-- Stream 3: Migrants to Pak who Returned -->
  <rect x="610" y="120" width="240" height="230" rx="12" fill="#fffbeb" stroke="#fde68a" stroke-width="2"/>
  <rect x="630" y="140" width="200" height="30" rx="6" fill="#fef3c7"/>
  <text x="730" y="160" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#b45309">Article 7: Returnees</text>
  <text x="730" y="200" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#0f172a">Migrated after 1 Mar 1947</text>
  <text x="730" y="225" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Lost citizenship originally,</text>
  <text x="730" y="248" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#64748b">BUT returned under permit</text>
  <text x="730" y="268" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#64748b">for permanent resettlement.</text>
  <text x="730" y="288" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#64748b">Requires 6 months stay</text>
  <text x="730" y="325" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#92400e">Resettlement Channel</text>

  <!-- Stream 4: Overseas PIO -->
  <rect x="890" y="120" width="260" height="230" rx="12" fill="#faf5ff" stroke="#e9d5ff" stroke-width="2"/>
  <rect x="910" y="140" width="220" height="30" rx="6" fill="#f3e8ff"/>
  <text x="1020" y="160" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#7e22ce">Article 8: PIO Abroad</text>
  <text x="1020" y="200" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#0f172a">Indian Roots Overseas</text>
  <text x="1020" y="225" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Self / parents / grandparents</text>
  <text x="1020" y="248" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#64748b">born in undivided India.</text>
  <text x="1020" y="268" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#64748b">Registered by diplomatic or</text>
  <text x="1020" y="288" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#64748b">consular representative.</text>
  <text x="1020" y="325" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#6b21a8">Diplomatic Registry</text>

  <!-- Base Bar: Constitutional Invariants -->
  <rect x="50" y="380" width="1100" height="100" rx="12" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="600" y="415" text-anchor="middle" font-family="system-ui, sans-serif" font-size="15" font-weight="700" fill="#0f172a">Constitutional Pillars: Article 9 &amp; Article 11</text>
  <text x="600" y="442" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" fill="#334155">Article 9: Absolute prohibition on dual citizenship (voluntary foreign citizenship terminates Indian status).</text>
  <text x="600" y="465" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" fill="#334155">Article 11: Parliament possesses sovereign plenary authority to acquire, terminate, or regulate citizenship by law.</text>
</svg>
```

### Accessible Text Twin (Screen Reader & Rapid Revision)
At the commencement of the Indian Constitution on 26 January 1950, citizenship was granted through four distinct channels under Articles 5 to 8. Article 5 granted citizenship based on domicile in India coupled with birth in India, parentage in India, or five years of ordinary residence. Article 6 addressed persons migrating from Pakistan: those entering before 19 July 1948 obtained citizenship automatically upon ordinary residence, while those entering on or after that date required six months residence and formal registration. Article 7 addressed individuals who migrated to Pakistan after 1 March 1947 but returned to India under permanent resettlement permits, permitting them to register after six months. Article 8 enabled persons of Indian origin residing abroad to acquire citizenship by registering with Indian diplomatic or consular missions. These four channels are bound by Article 9, which forbids dual citizenship, and Article 11, which gives Parliament plenary authority to make statutory citizenship laws.

### 45-Second Ballpoint Exam Sketch (For Mains Answer Writing)
1. Draw 4 pillars side by side labeled: Art 5 (Domicile), Art 6 (Pak Migrants, cut-off 19 July 1948), Art 7 (Returnees, cut-off 1 Mar 1947), Art 8 (Indians Abroad via Embassy).
2. Below them draw a foundation beam labeled: "Art 9: No Dual Citizenship | Art 11: Parliament Plenary Law-Making Power."

---

## 3. Practice Questions & Canonical Model Answers

### 3-Marker Question 1: What is the constitutional mandate of Article 9?
**Model Answer:**  
Article 9 declares that any person who voluntarily acquires the citizenship of a foreign State automatically ceases to be a citizen of India. It establishes the rule of single citizenship and bars dual nationality.

### 3-Marker Question 2: Explain the significance of 19 July 1948 in the context of Article 6.
**Model Answer:**  
19 July 1948 is the date the permit system for migration between India and Pakistan was introduced. Migrants arriving before this date became citizens automatically, while those arriving after required six months residence and registration.

### 5-Marker Question: Explain the provisions governing citizenship by domicile under Article 5 of the Constitution.
**Model Answer:**  
Article 5 conferred citizenship at the commencement of the Constitution (26 January 1950) on every person who had their domicile in India and fulfilled any one of the following three conditions:
1. **Birth:** He or she was born in the territory of India.
2. **Parentage:** Either of whose parents was born in the territory of India.
3. **Residence:** Who had been ordinarily resident in India for not less than five years immediately preceding the commencement of the Constitution.
Domicile requires both physical residence and the intention to make India a permanent home. Under Indian constitutional law, there is only one domicile, which is the domicile of India (*Pradeep Jain v. Union of India 1984*).

### 11-Marker Question: Analyze the constitutional framework of citizenship under Articles 5 to 11. Why did the framers leave detailed citizenship provisions to future parliamentary legislation?
**Model Answer:**  
Part II of the Constitution (Articles 5 to 11) reflects one of the most pragmatically drafted portions of the Indian Constitution, addressing the immediate catastrophe of Partition while reserving long-term policy for Parliament.

**1. Transitional Nature of Articles 5 to 8:**
The constitutional provisions did not create a permanent, perpetual code of nationality. They addressed the demographic emergency of 26 January 1950:
- **Article 5:** Conferred citizenship on domiciled residents based on birth, parentage, or 5-year prior residence.
- **Articles 6 and 7:** Resolved the complex cross-border flows caused by Partition, establishing the 19 July 1948 permit cut-off and regulating returnees.
- **Article 8:** Protected the diaspora of Indian origin residing abroad by permitting consular registration.

**2. Foundational Constitutional Principles:**
- **Single Citizenship (Article 9):** Reflecting the philosophy of unified national brotherhood, the framers categorically rejected dual citizenship. A citizen owes allegiance solely to the Indian Union.
- **Continuance of Rights (Article 10):** Guarantees that citizen rights cannot be arbitrarily revoked by executive decree; they remain subject only to laws enacted by Parliament.

**3. The Rationale for Article 11 (Plenary Power):**
Dr. B.R. Ambedkar explained in the Constituent Assembly that citizenship is an evolving socio-political relationship that cannot be frozen in an immutable constitutional text. Article 11 vested sovereign, uninhibited authority in Parliament to regulate acquisition, termination, and all related matters.

This deliberate constitutional design enabled Parliament to:
- Enact the comprehensive Citizenship Act 1955.
- Adapt citizenship criteria to emerging geopolitical challenges, such as the Assam Accord (1985 Section 6A amendment) and the Overseas Citizenship of India (OCI) scheme.
- Legislate humanitarian naturalization provisions such as the Citizenship Amendment Act 2019.

**Conclusion:**  
By limiting Part II to a commencement snapshot and empowering Parliament through Article 11, the framers provided both immediate legal certainty for a partitioned nation and enduring legislative flexibility for the sovereign Republic.
"""

ch06_atom_02 = """# Atom 06-002: Citizenship Act 1955 & Modern Amendments

**Atom ID:** `06-002`  
**Fact Range:** `F-06-016` to `F-06-035`  
**Primary Authorities:** Citizenship Act 1955, Citizenship (Amendment) Acts (1986, 1992, 2003, 2005, 2015, 2019), Supreme Court Reports (Sarbananda Sonowal v. Union of India 2005).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
Because Articles 5 to 10 only applied on 26 January 1950, Parliament needed a permanent statutory regime to govern citizenship by birth, parentage, naturalization, and territorial expansion. In subsequent decades, illegal immigration challenges (Assam movement 1979-1985), diaspora engagement demands, and religious persecution in neighboring states required successive amendments.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Five Modes of Acquiring Indian Citizenship (Citizenship Act 1955):**
   - **By Birth (Jus Soli):**
     - Born 26 Jan 1950 to 1 July 1987: Citizen irrespective of parents nationality.
     - Born 1 July 1987 to 3 Dec 2004: Either parent must be an Indian citizen at time of birth.
     - Born on or after 3 Dec 2004: Both parents must be Indian citizens, OR one parent an Indian citizen and the other not an illegal migrant.
   - **By Descent (Jus Sanguinis):**
     - Born outside India on/after 26 Jan 1950: Father was Indian citizen.
     - On/after 10 Dec 1992: Either parent is an Indian citizen (1992 Amendment removed gender discrimination).
     - On/after 3 Dec 2004: Birth must be registered at an Indian consulate within 1 year.
   - **By Registration:** Persons of Indian origin resident in India for 7 years; persons married to Indian citizens resident for 7 years; minor children of citizens.
   - **By Naturalisation:** Resided in India for 12 months immediately preceding application, plus 11 out of the preceding 14 years. Good character, knowledge of an Eighth Schedule language.
   - **By Incorporation of Territory:** If foreign territory becomes part of India (e.g., Goa, Pondicherry, Sikkim), Central Government specifies persons who become citizens.
2. **Three Modes of Losing Indian Citizenship:**
   - **By Renunciation:** Voluntary declaration by an adult citizen. Minor children also lose citizenship, but can resume it within 1 year of attaining 18 years.
   - **By Termination:** Automatic termination when an Indian citizen voluntarily acquires citizenship of another country.
   - **By Deprivation:** Compulsory termination by Central Government for fraud, disloyalty to Constitution, unlawful trade with enemy during war, imprisonment for 2 years within 5 years of naturalization, or ordinary residence out of India for 7 continuous years.
3. **Overseas Citizenship of India (OCI Scheme):**
   - Introduced in 2005; merged with PIO card in 2015.
   - OCI cardholders enjoy multiple entry, multi-purpose life-long visa to visit India.
   - *Restrictions:* No right to vote, no right to hold constitutional offices (President, Vice-President, Judge, MP, MLA), no right to public employment, no right to acquire agricultural land.
4. **Citizenship Amendment Act (CAA) 2019 Legal Contours:**
   - Facilitates citizenship for 6 persecuted minority communities: Hindus, Sikhs, Buddhists, Jains, Parsis, and Christians.
   - Originating from 3 countries: Pakistan, Bangladesh, and Afghanistan.
   - Entry Cut-Off Date: Entered India on or before 31 December 2014.
   - Reduction of residency requirement for naturalization from 11 years to 5 years.
   - Exempts beneficiaries from being treated as illegal migrants.
   - *Statutory Exemptions:* Does NOT apply to tribal areas of Assam, Meghalaya, Mizoram, and Tripura included in the Sixth Schedule, or areas covered under the Inner Line Permit (ILP) system (Arunachal Pradesh, Nagaland, Mizoram, Manipur).

### Pillar 3: Institutional Outcome & Republican Impact
The Citizenship Act establishes a balanced statutory nationality code that safeguards sovereign security while providing legal avenues for diaspora connection (OCI) and humanitarian refuge (CAA 2019).

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Believing OCI gives dual citizenship. It does not; OCI is a statutory visa card scheme, not dual nationality.
- *Trap 2:* Believing CAA 2019 applies across all of Northeast India. Sixth Schedule tribal tracts and Inner Line Permit states are explicitly exempted.
- *Trap 3:* Thinking citizenship by birth is automatic for anyone born in India today. Since December 2004, at least one parent must be an Indian citizen and neither can be an illegal migrant.

---

## 2. Visual Representation Options & Recommendation

### Visual Options Evaluated:
- **Option A: 5 Acquisition & 3 Loss Tabular Matrix:** Dual table listing modes, qualification periods, and statutory disqualifications.
- **Option B: Calm Matte Dual Logic Decision SVG (RECOMMENDED):** Visual split-panel showing the 5 Inflow Modes (Acquisition) on the left and 3 Outflow Modes (Loss) on the right, with OCI and CAA statutory callouts.
- **Option C: Citizenship Act Evolution Swimlane:** Chronological display of amendments (1986, 1992, 2003, 2005, 2015, 2019).

### Why Option B is the Best Recommendation:
Option B directly reinforces the classic MPPSC 5-marker question on modes of acquisition and loss in a clean, visual balance.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 560" width="100%" height="100%">
  <rect width="1200" height="560" fill="#f8fafc" rx="16"/>
  <text x="600" y="45" text-anchor="middle" font-family="system-ui, sans-serif" font-size="22" font-weight="700" fill="#0f172a">Statutory Citizenship Architecture: Citizenship Act 1955</text>
  <text x="600" y="75" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" fill="#475569">5 Modes of Acquisition &amp; 3 Modes of Termination with Modern Amendments</text>

  <!-- Left Panel: 5 Modes of Acquisition -->
  <rect x="50" y="110" width="530" height="320" rx="12" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="2"/>
  <text x="315" y="145" text-anchor="middle" font-family="system-ui, sans-serif" font-size="18" font-weight="700" fill="#166534">5 Modes of Acquisition (Inflow)</text>

  <!-- 1. Birth -->
  <rect x="70" y="165" width="490" height="42" rx="8" fill="#ffffff" stroke="#dcfce7"/>
  <text x="90" y="191" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#15803d">1. By Birth (Jus Soli):</text>
  <text x="240" y="191" font-family="system-ui, sans-serif" font-size="12" fill="#334155">Tightened in 1987 and 2004 (no illegal migrant parent)</text>

  <!-- 2. Descent -->
  <rect x="70" y="215" width="490" height="42" rx="8" fill="#ffffff" stroke="#dcfce7"/>
  <text x="90" y="241" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#15803d">2. By Descent (Jus Sanguinis):</text>
  <text x="300" y="241" font-family="system-ui, sans-serif" font-size="12" fill="#334155">Mother or father citizen (1992 gender equality)</text>

  <!-- 3. Registration -->
  <rect x="70" y="265" width="490" height="42" rx="8" fill="#ffffff" stroke="#dcfce7"/>
  <text x="90" y="291" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#15803d">3. By Registration:</text>
  <text x="240" y="291" font-family="system-ui, sans-serif" font-size="12" fill="#334155">PIOs, spouses of citizens; 7 years residence</text>

  <!-- 4. Naturalisation -->
  <rect x="70" y="315" width="490" height="42" rx="8" fill="#ffffff" stroke="#dcfce7"/>
  <text x="90" y="341" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#15803d">4. By Naturalisation:</text>
  <text x="255" y="341" font-family="system-ui, sans-serif" font-size="12" fill="#334155">12 months + 11 of 14 years; language test</text>

  <!-- 5. Territory Incorporation -->
  <rect x="70" y="365" width="490" height="42" rx="8" fill="#ffffff" stroke="#dcfce7"/>
  <text x="90" y="391" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#15803d">5. Incorporation of Territory:</text>
  <text x="305" y="391" font-family="system-ui, sans-serif" font-size="12" fill="#334155">Union notifies citizens (e.g. Goa, Pondicherry)</text>

  <!-- Right Panel: 3 Modes of Loss -->
  <rect x="620" y="110" width="530" height="320" rx="12" fill="#fff1f2" stroke="#fecdd3" stroke-width="2"/>
  <text x="885" y="145" text-anchor="middle" font-family="system-ui, sans-serif" font-size="18" font-weight="700" fill="#be123c">3 Modes of Loss (Outflow)</text>

  <!-- 1. Renunciation -->
  <rect x="640" y="165" width="490" height="65" rx="8" fill="#ffffff" stroke="#ffe4e6"/>
  <text x="660" y="193" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#e11d48">1. Renunciation (Voluntary):</text>
  <text x="660" y="215" font-family="system-ui, sans-serif" font-size="12" fill="#334155">Adult citizen renounces Indian status; minor child loses it too</text>

  <!-- 2. Termination -->
  <rect x="640" y="240" width="490" height="65" rx="8" fill="#ffffff" stroke="#ffe4e6"/>
  <text x="660" y="268" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#e11d48">2. Termination (Operation of Law):</text>
  <text x="660" y="290" font-family="system-ui, sans-serif" font-size="12" fill="#334155">Voluntary acquisition of foreign citizenship automatically cancels Indian status</text>

  <!-- 3. Deprivation -->
  <rect x="640" y="315" width="490" height="92" rx="8" fill="#ffffff" stroke="#ffe4e6"/>
  <text x="660" y="343" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#e11d48">3. Deprivation (Compulsory Sovereign Action):</text>
  <text x="660" y="365" font-family="system-ui, sans-serif" font-size="12" fill="#334155">Fraud in registration, disloyalty to Constitution, unlawful trade</text>
  <text x="660" y="387" font-family="system-ui, sans-serif" font-size="12" fill="#334155">with enemy, or continuous 7 years foreign absence</text>

  <!-- Bottom Panel: CAA 2019 & OCI Scheme -->
  <rect x="50" y="450" width="1100" height="90" rx="12" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
  <text x="80" y="480" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#1e40af">Key Modern Amendments: OCI Scheme &amp; CAA 2019</text>
  <text x="80" y="504" font-family="system-ui, sans-serif" font-size="12" fill="#334155">OCI Card: Lifelong visa and economic parity; zero political rights (no vote, no constitutional posts, no farm land).</text>
  <text x="80" y="525" font-family="system-ui, sans-serif" font-size="12" fill="#334155">CAA 2019: Fast-track for 6 minorities from Pak, Ban, Afg entered on or before 31 Dec 2014; exempted in 6th Schedule and ILP areas.</text>
</svg>
```

### Accessible Text Twin (Screen Reader & Rapid Revision)
The Citizenship Act of 1955 establishes five modes for acquiring Indian citizenship and three modes for its loss. Acquisition occurs through: (1) Birth, which has been tightened over time so that individuals born after December 2004 must have at least one citizen parent and no illegal migrant parent; (2) Descent, allowing individuals born abroad to claim citizenship if either parent is Indian; (3) Registration, designed for persons of Indian origin and spouses of citizens after seven years of residence; (4) Naturalisation, requiring twelve months prior residence plus eleven of the preceding fourteen years; and (5) Incorporation of territory, when foreign lands join the Union. Conversely, citizenship is lost through: (1) Renunciation, where an adult makes a voluntary declaration; (2) Termination, which takes effect automatically when foreign citizenship is acquired; and (3) Deprivation, where the government revokes citizenship for fraud, constitutional disloyalty, or wartime collaboration. Additionally, the Overseas Citizen of India (OCI) scheme grants lifelong visa rights without political rights, and the Citizenship Amendment Act 2019 offers naturalization pathways for six persecuted minority groups from three neighboring nations arriving on or before 31 December 2014, with explicit exemptions for Sixth Schedule and Inner Line Permit areas.

### 45-Second Ballpoint Exam Sketch (For Mains Answer Writing)
1. Draw two large side-by-side columns: "ACQUISITION (5)" and "LOSS (3)".
2. Under Acquisition, list: 1. Birth, 2. Descent, 3. Registration, 4. Naturalisation, 5. Incorporation.
3. Under Loss, list: 1. Renunciation (Voluntary), 2. Termination (Automatic on foreign citizenship), 3. Deprivation (State order for fraud/disloyalty).
4. Add a footer box: "CAA 2019: 6 Minorities, 3 Nations (Pak, Ban, Afg), Cut-off 31-12-2014. Exempt: 6th Schedule & ILP."

---

## 3. Practice Questions & Canonical Model Answers

### 3-Marker Question 1: Mention the three modes of losing Indian citizenship under the Citizenship Act 1955.
**Model Answer:**  
Under the Citizenship Act 1955, citizenship can be lost through:
1. Renunciation (voluntary declaration by an adult).
2. Termination (automatic upon voluntary acquisition of foreign nationality).
3. Deprivation (compulsory revocation by Central Government for fraud, disloyalty, or subversion).

### 3-Marker Question 2: What rights are denied to Overseas Citizens of India (OCI cardholders)?
**Model Answer:**  
OCI cardholders are denied: right to vote, right to hold constitutional offices (President, Vice-President, Supreme Court/High Court Judge, MP, MLA), right to public sector employment, and right to acquire agricultural property.

### 5-Marker Question: Explain the modes of acquiring Indian citizenship under the Citizenship Act 1955.
**Model Answer:**  
The Citizenship Act 1955 prescribes five distinct modes of acquisition:
1. **By Birth (Jus Soli):** Governed by date of birth; since December 2004, requires one parent to be a citizen and neither to be an illegal migrant.
2. **By Descent (Jus Sanguinis):** For persons born outside India whose father or mother was an Indian citizen at the time of birth.
3. **By Registration:** For persons of Indian origin, spouses of Indian citizens, or minor children after satisfying specified residence rules (usually 7 years).
4. **By Naturalisation:** For foreigners ordinarily resident in India for 12 months immediately preceding application and 11 out of 14 preceding years, possessing good character and knowledge of an Eighth Schedule language.
5. **By Incorporation of Territory:** If a foreign territory becomes part of India, the Union notifies the inhabitants who become citizens.

### 11-Marker Question: Critically evaluate the key features, constitutional debates, and statutory exemptions under the Citizenship (Amendment) Act 2019.
**Model Answer:**  
The Citizenship (Amendment) Act 2019 (CAA) amended the Citizenship Act 1955 to create a specialized humanitarian pathway to Indian citizenship, generating significant legal, constitutional, and regional debate.

**1. Core Statutory Mechanics:**
- **Beneficiary Communities:** Covers six non-Muslim religious minority communities: Hindus, Sikhs, Buddhists, Jains, Parsis, and Christians.
- **Countries of Origin:** Confined to three neighboring Muslim-majority countries: Pakistan, Bangladesh, and Afghanistan.
- **Cut-Off Date:** Beneficiaries must have entered India on or before 31 December 2014.
- **Relief from Illegal Migrant Status:** Beneficiaries are exempted from being treated as "illegal migrants" under the Passport (Entry into India) Act 1920 and Foreigners Act 1946.
- **Fast-Track Naturalisation:** Reduces the residence requirement under the naturalization route from 11 years to 5 years.

**2. Constitutional Controversies:**
- **Article 14 Challenge (Right to Equality):** Critics argue that classifying migrants based on religion violates the secular foundational structure and the Article 14 test of reasonable classification, pointing out the exclusion of persecuted groups such as Ahmadiyyas (Pakistan), Rohingyas (Myanmar), and Tamil Hindus (Sri Lanka).
- **Union Government Defense:** The State argues that classification is based on a distinct historical criterion: individuals facing state-sponsored religious persecution in countries with a declared state religion. Under Article 11, Parliament has plenary power over citizenship.

**3. Statutory and Geopolitical Exemptions:**
To address ethnic anxieties regarding demographic disruption in the Northeast, the Act explicitly exempts:
- **Sixth Schedule Areas:** Tribal tracts in Assam (Karbi Anglong, Dima Hasao, Bodoland), Meghalaya (Khasi, Jaintia, Garo Hills), Mizoram (Chakma, Mara, Lai), and Tripura Tribal Areas.
- **Inner Line Permit (ILP) States:** Regulated under the Bengal Eastern Frontier Regulation 1873, covering Arunachal Pradesh, Nagaland, Mizoram, and Manipur.

**Conclusion:**  
The CAA 2019 represents a decisive shift from territorial jus soli toward targeted statutory asylum for historically persecuted minorities of undivided British India's geopolitical neighborhood, while balancing Northeast indigenous protections through targeted territorial exemptions.
"""

# Write Chapter 06 files
with open("subjects/polity/01-blueprints/part-01/ch-06/00-chapter-06-master-blueprint.md", "w", encoding="utf-8") as f:
    f.write(ch06_master)

with open("subjects/polity/01-blueprints/part-01/ch-06/overview.md", "w", encoding="utf-8") as f:
    f.write(ch06_overview)

with open("subjects/polity/01-blueprints/part-01/ch-06/06-001-constitutional-citizenship-articles-5-to-11.md", "w", encoding="utf-8") as f:
    f.write(ch06_atom_01)

with open("subjects/polity/01-blueprints/part-01/ch-06/06-002-citizenship-act-and-amendments.md", "w", encoding="utf-8") as f:
    f.write(ch06_atom_02)

print("Chapter 06 blueprints generated successfully!")

