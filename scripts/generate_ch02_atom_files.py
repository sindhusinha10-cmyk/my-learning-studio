import os

out_dir = 'subjects/polity/01-blueprints/part-01/ch-02'
os.makedirs(out_dir, exist_ok=True)

# 2. Atom 02-002
atom_02_002 = """# Atom 02-002: Cabinet Mission Plan and Structural Seat Allocation (1946)

**Atom ID:** POL-P01-C02-002  
**Part:** Part I: Constitutional Framework  
**Chapter:** 02: Making of the Constitution  
**Assigned Owner:** Implementor1  
**Primary References:** Laxmikanth 8e (pp. 39-40), D.D. Basu (Ch. 2), Command Paper 6821 (16 May 1946)  
**Fact Coverage:** F-02-008 through F-02-018

---

## 1. Executive Summary & Core Learning Objective
Analyze the Cabinet Mission Plan of 16 May 1946, evaluating why the demand for two separate states was rejected, dissecting the mathematical formula behind the 389-seat allocation (1 seat per million population ratio), and detailing the tripartite communal division (General, Muslim, Sikh) across British Indian provinces and princely states.

---

## 2. Narrative Arc & Four-Pillar Pedagogical Scaffolding

### 2.1 Trigger (Why It Happened)
Following the collapse of the 1945 Shimla Conference and the British general election of 1945, Prime Minister Clement Attlee dispatched a high-powered Cabinet delegation to India to negotiate the machinery of constitutional transfer and prevent civil war.

### 2.2 Mechanism (How It Worked)
- **Delegation:** Lord Pethick-Lawrence (Secretary of State), Sir Stafford Cripps (Board of Trade), and A.V. Alexander (Admiralty) arrived in March 1946.
- **Rejection of Partition:** On 16 May 1946, the Mission rejected Pakistan, proposing a single Union dealing with Foreign Affairs, Defense, and Communications, with provinces grouped into three sections (A, B, C).
- **Seat Allocation (389 Total):** Fixed at roughly 1 seat per 1 million population.
  - **British India (296 Seats):** 292 from 11 Governors' Provinces + 4 from Chief Commissioners' Provinces (Delhi, Ajmer-Merwara, Coorg, British Baluchistan).
  - **Princely States (93 Seats):** Nominated by princely rulers through negotiation with the Assembly.
- **Communal Quotas:** British Indian seats were divided among three categories: Muslims, Sikhs (Punjab only), and General (all others).

### 2.3 Outcome (Constitutional Impact)
Established the formal legal blueprint and institutional chassis for the Constituent Assembly, enabling provincial assemblies to conduct elections in July and August 1946.

### 2.4 Exam Trap & Forensic Nuance
- **Trap 1:** Total proposed strength was 389, but actual working strength after partition became 299.
- **Trap 2:** The Assembly was partly elected (British India) and partly nominated (Princely States).
- **Trap 3:** "General" did not mean Hindu; it included Hindus, Parsis, Christians, Scheduled Castes, and tribal communities.

---

## 3. Fact Inventory Covered

| Fact ID | Canonical Fact Description | Primary Source Locator |
|---|---|---|
| F-02-008 | March 1946: Cabinet Mission arrives (Pethick-Lawrence, Cripps, Alexander) | Command Paper 6821 |
| F-02-009 | 16 May 1946: Cabinet Mission Plan rejects two separate assemblies | Laxmikanth 8e p. 39 |
| F-02-010 | Total membership fixed at 389 seats | Command Paper 6821 |
| F-02-011 | 296 seats for British India; 93 seats for Princely States | Laxmikanth 8e p. 39 |
| F-02-012 | 292 seats from 11 Governors' Provinces; 4 from Chief Commissioners | Command Paper 6821 |
| F-02-013 | Allocation ratio: roughly 1 seat per 1 million population | CAD Vol. 1 |
| F-02-014 | British India divided into 3 communal quotas: General, Muslim, Sikh | Laxmikanth 8e p. 39 |
| F-02-017 | Princely state representatives nominated by rulers, not elected | CAD Vol. 1 |
| F-02-018 | Assembly was partly elected and partly nominated | Laxmikanth 8e p. 40 |

---

## 4. Contemporary Constitutional Bridge
- **Article 81 (House of the People Composition):** The 1-seat-per-million population ratio established by the Cabinet Mission in 1946 became the demographic precedent for Lok Sabha delimitation based on census decennial figures.
- **Seventh Schedule (Union, State, Concurrent Lists):** The Cabinet Mission's three-tier jurisdictional concept directly evolved into the 3 legislative lists of the 1950 Constitution.

---

## 5. Visual Blueprint Specification (Matte Editorial SVG)

### Option B (Selected): Cabinet Mission 389-Seat Allocation Matrix SVG
```xml
<svg viewBox="0 0 950 360" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
  <rect x="5" y="5" width="940" height="350" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>

  <!-- HEADER BAND -->
  <rect x="25" y="20" width="900" height="40" rx="6" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.5"/>
  <text x="475" y="45" fill="#1e40af" font-size="14" font-weight="800" text-anchor="middle">TOTAL STRENGTH : 389 SEATS (RATIO: 1 SEAT PER 1 MILLION POPULATION)</text>

  <!-- LEFT TRACK: BRITISH INDIA (296 SEATS) -->
  <rect x="25" y="75" width="580" height="185" rx="6" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="25" y="75" width="580" height="28" rx="6" fill="#e2e8f0"/>
  <text x="40" y="94" fill="#1e293b" font-size="11" font-weight="800">BRITISH INDIA : 296 SEATS (INDIRECTLY ELECTED BY PROVINCIAL ASSEMBLIES)</text>
  
  <!-- 292 PROVINCES BOX -->
  <rect x="40" y="115" width="260" height="130" rx="4" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="50" y="135" fill="#0f172a" font-size="12" font-weight="700">11 Governors' Provinces (292)</text>
  <text x="50" y="155" fill="#475569" font-size="10.5">• Madras (49), Bombay (21), Bengal (60)</text>
  <text x="50" y="173" fill="#475569" font-size="10.5">• United Provinces (55), Punjab (28)</text>
  <text x="50" y="191" fill="#475569" font-size="10.5">• Central Provinces &amp; Berar (17)</text>
  <text x="50" y="209" fill="#475569" font-size="10.5">• Bihar (36), Assam (10), Orissa (9)</text>
  <text x="50" y="227" fill="#047857" font-size="10" font-weight="600">3 Communal Quotas: General, Muslim, Sikh</text>

  <!-- 4 CHIEF COMMISSIONERS BOX -->
  <rect x="320" y="115" width="265" height="130" rx="4" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="330" y="135" fill="#0f172a" font-size="12" font-weight="700">4 Chief Commissioners (4)</text>
  <text x="330" y="158" fill="#334155" font-size="11">1. Delhi (1 seat)</text>
  <text x="330" y="178" fill="#334155" font-size="11">2. Ajmer-Merwara (1 seat)</text>
  <text x="330" y="198" fill="#334155" font-size="11">3. Coorg (1 seat)</text>
  <text x="330" y="218" fill="#334155" font-size="11">4. British Baluchistan (1 seat)</text>

  <!-- RIGHT TRACK: PRINCELY STATES (93 SEATS) -->
  <rect x="625" y="75" width="300" height="185" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
  <rect x="625" y="75" width="300" height="28" rx="6" fill="#fef3c7"/>
  <text x="640" y="94" fill="#92400e" font-size="11" font-weight="800">PRINCELY STATES : 93 SEATS</text>
  <rect x="640" y="115" width="270" height="130" rx="4" fill="#ffffff" stroke="#fde68a"/>
  <text x="650" y="135" fill="#78350f" font-size="12" font-weight="700">Nomination by Rulers</text>
  <text x="650" y="158" fill="#78350f" font-size="10.5">• Negotiated via States Committee</text>
  <text x="650" y="178" fill="#78350f" font-size="10.5">• Vacant in 1946 (Boycotted initially)</text>
  <text x="650" y="198" fill="#78350f" font-size="10.5">• First 6 joined April 1947 (Baroda, etc.)</text>
  <text x="650" y="224" fill="#b45309" font-size="10" font-weight="700">Hybrid: Partly Elected, Partly Nominated</text>

  <!-- FOOTER EXAM TRAP -->
  <rect x="25" y="275" width="900" height="60" rx="6" fill="#fff1f2" stroke="#fecdd3" stroke-width="1.5"/>
  <text x="40" y="295" fill="#9f1239" font-size="11" font-weight="700">EXAM TRAP: FRANCHISE &amp; NATURE OF ASSEMBLY</text>
  <text x="40" y="318" fill="#881337" font-size="10.5">The Constituent Assembly was NOT directly elected by the people of India on adult franchise. It was elected indirectly by provincial assemblies elected under the 1935 Act (28.5% franchise) and nominated by princely rulers.</text>
</svg>
```

**Accessible Text Twin:** The Cabinet Mission Plan of 16 May 1946 fixed the total membership of the Constituent Assembly at 389 seats, allocating roughly one seat per million population. British India received 296 seats (292 from 11 Governors' Provinces and 4 from Chief Commissioners' Provinces: Delhi, Ajmer-Merwara, Coorg, British Baluchistan), elected indirectly by provincial assemblies under proportional representation with single transferable vote across three communal quotas (General, Muslim, Sikh). Princely States received 93 seats, nominated by princely rulers.

**45-Second Exam Sketch:** Draw a top banner '389 Total Seats (1 per million)'. Split into two branches: Left '296 British India (292 Provinces + 4 Chief Comm)' and Right '93 Princely States (Ruler Nominated)'. Add an alert at bottom: 'Partly Elected, Partly Nominated; Limited Franchise'.

---

## 6. Model Answers

### 6.1 3-Marker: Chief Commissioners' Provinces in the Constituent Assembly (15-20 Words)
Four seats were allocated to four Chief Commissioners' Provinces: Delhi, Ajmer-Merwara, Coorg, and British Baluchistan (one seat each).

### 6.2 5-Marker: Describe the Composition Formula of the Constituent Assembly under the Cabinet Mission Plan (50-60 Words)
The Cabinet Mission Plan fixed 389 seats based on a 1-seat-per-million ratio. British India was allotted 296 seats (292 provincial, 4 chief commissioners) elected indirectly by provincial assemblies through single transferable vote across three communal quotas (General, Muslim, Sikh). Princely States were allotted 93 seats nominated by rulers, making the Assembly partly elected and partly nominated.

### 6.3 11-Marker: Critically Evaluate the Composition and Representativeness of the Constituent Assembly of 1946 (200 Words)
**1. Structural Formula:** The Cabinet Mission Plan of 16 May 1946 established a 389-member Constituent Assembly based on a demographic ratio of approximately one seat per million population. Seats were allocated between British India (296) and Princely States (93).

**2. Electoral Mechanism:** British Indian seats were elected indirectly by the Provincial Legislative Assemblies elected in early 1946 under the Government of India Act 1935. Voting took place by proportional representation through single transferable vote within three communal categories: Muslims, Sikhs, and General. Princely state delegates were nominated directly by their rulers.

**3. Limitations of Representativeness:** The Assembly was neither directly elected by the Indian masses nor based on universal adult franchise, as the 1935 franchise was restricted by tax, property, and educational qualifications to roughly 28.5 percent of the adult population. Furthermore, the 93 princely seats represented feudal rulers rather than the state peoples.

**4. Broad Societal Synthesis:** Despite indirect origins, the Congress leadership ensured that the Assembly represented every religious and social group: Hindus, Muslims, Sikhs, Parsis, Anglo-Indians, Indian Christians, Scheduled Castes, Scheduled Tribes, and 15 women members. It also co-opted eminent non-party jurists like Dr. B.R. Ambedkar and Alladi Krishnaswamy Iyer.

**5. Conclusion:** While technically indirect and partly nominated, the Constituent Assembly functioned with extraordinary moral legitimacy, transcending narrow party lines to draft a progressive, rights-centered democratic constitution.
"""

# 3. Atom 02-003
atom_02_003 = """# Atom 02-003: July-August 1946 Elections and Initial Boycott

**Atom ID:** POL-P01-C02-003  
**Part:** Part I: Constitutional Framework  
**Chapter:** 02: Making of the Constitution  
**Assigned Owner:** Implementor1  
**Primary References:** Laxmikanth 8e (pp. 40-41), D.D. Basu (Ch. 2), Granville Austin (Ch. 1-2)  
**Fact Coverage:** F-02-019 through F-02-025

---

## 1. Executive Summary & Core Learning Objective
Examine the conduct and results of the July-August 1946 elections to the 296 British Indian seats, evaluating the landslide victory of the Congress (208 seats), the Muslim League's communal consolidation (73 seats), the outbreak of Direct Action Day (16 August 1946), the boycott of the Assembly, the deliberate inclusion of non-party legal luminaries, and the notable absences of Mahatma Gandhi and M.A. Jinnah.

---

## 2. Narrative Arc & Four-Pillar Pedagogical Scaffolding

### 2.1 Trigger (Why It Happened)
The Cabinet Mission Plan required elections to be completed by August 1946 so the Assembly could convene before the end of the year, amidst communal polarization and the post-war breakdown of administrative control.

### 2.2 Mechanism (How It Worked)
- **Elections:** Conducted in July and August 1946 by members of Provincial Legislative Assemblies using single transferable vote.
- **Results:**
  - Congress won 208 seats (virtually sweeping the General quota).
  - Muslim League won 73 seats (winning 73 out of 78 Muslim seats).
  - Other groups and independents won 15 seats.
  - Princely states' 93 seats remained vacant initially as rulers stayed away.
- **Boycott:** Jawaharlal Nehru's press statement on grouping sovereignty triggered the League's rejection of the Plan on 29 July 1946, followed by 'Direct Action Day' on 16 August 1946 and boycott of the Assembly.
- **Non-Party Ingress:** Congress sponsored eminent non-party legal scholars: Dr. B.R. Ambedkar, Alladi Krishnaswamy Iyer, N. Gopalaswamy Ayyangar, K.M. Munshi, Dr. S. Radhakrishnan.
- **Notable Absences:** Mahatma Gandhi and M.A. Jinnah were not members of the Assembly.

### 2.3 Outcome (Constitutional Impact)
Produced a decisive nationalist majority in the Assembly while entrenching communal partition lines, creating an assembly characterized by exceptional legal competence despite the tragic boycott.

### 2.4 Exam Trap & Forensic Nuance
- **Trap 1:** Congress won 208 seats in 1946 out of 296; after partition in 1947, Congress held 82 percent of the 299 seats.
- **Trap 2:** Dr. Ambedkar was initially elected from Bengal with Scheduled Castes Federation support; after partition transferred his seat to Pakistan, Congress re-elected him from Bombay Presidency.
- **Trap 3:** Neither Gandhi nor Jinnah ever took a seat in the Constituent Assembly.

---

## 3. Fact Inventory Covered

| Fact ID | Canonical Fact Description | Primary Source Locator |
|---|---|---|
| F-02-019 | July-August 1946: Elections held for 296 British Indian seats | Laxmikanth 8e p. 40 |
| F-02-020 | Congress wins landslide of 208 seats | Official Election Returns 1946 |
| F-02-021 | Muslim League wins 73 seats; boycotts Assembly | Laxmikanth 8e p. 40 |
| F-02-022 | Small groups and independent candidates secure 15 seats | CAD Vol. 1 |
| F-02-023 | Princely states 93 seats remain vacant initially | Laxmikanth 8e p. 40 |
| F-02-024 | Broad representation: Hindus, Muslims, Sikhs, Christians, SCs, STs, 15 women | Granville Austin Ch. 1 |
| F-02-025 | Mahatma Gandhi and M.A. Jinnah were not members of the Assembly | Laxmikanth 8e p. 40 |

---

## 4. Contemporary Constitutional Bridge
- **Article 330 & 332 (SC/ST Reservation):** The broad social composition championed by the Congress in 1946 directly established the constitutional commitment to guaranteed legislative representation for Scheduled Castes and Scheduled Tribes.
- **Women's Representation:** The 15 women members of the Constituent Assembly (including Sarojini Naidu, Hansa Mehta, Amrit Kaur, Renuka Ray, Durgabai Deshmukh) pioneered gender equality provisions in Articles 14, 15, and 16.

---

## 5. Visual Blueprint Specification (Matte Editorial SVG)

### Option B (Selected): 1946 Election Results and Community Ingress Stepper SVG
```xml
<svg viewBox="0 0 950 360" xmlns="http://www.w3.org/2000/svg" style="width: 100%; height: auto; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;">
  <rect x="5" y="5" width="940" height="350" rx="8" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>

  <!-- LEFT PANEL: 296 SEATS ELECTION RESULT -->
  <rect x="25" y="25" width="430" height="230" rx="6" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="25" y="25" width="430" height="28" rx="6" fill="#e2e8f0"/>
  <text x="40" y="44" fill="#1e293b" font-size="11" font-weight="800">JULY-AUGUST 1946 ELECTION RESULTS (296 SEATS)</text>

  <!-- RESULT BARS -->
  <rect x="40" y="68" width="310" height="42" rx="4" fill="#eff6ff" stroke="#93c5fd"/>
  <text x="50" y="88" fill="#1e40af" font-size="12" font-weight="700">Indian National Congress : 208 Seats</text>
  <text x="50" y="102" fill="#3b82f6" font-size="10">Swept 199/208 General seats | National secular platform</text>

  <rect x="40" y="120" width="220" height="42" rx="4" fill="#fff1f2" stroke="#fecdd3"/>
  <text x="50" y="140" fill="#9f1239" font-size="12" font-weight="700">Muslim League : 73 Seats</text>
  <text x="50" y="154" fill="#881337" font-size="10">Won 73/78 Muslim seats | Total boycott declared</text>

  <rect x="40" y="172" width="140" height="42" rx="4" fill="#f0fdf4" stroke="#bbf7d0"/>
  <text x="50" y="192" fill="#166534" font-size="12" font-weight="700">Others : 15 Seats</text>
  <text x="50" y="206" fill="#15803d" font-size="10">Unionists, Scheduled Castes, Ind.</text>

  <text x="40" y="242" fill="#64748b" font-size="10.5">93 Princely States seats initially boycotted by rulers.</text>

  <!-- RIGHT PANEL: CROSS-COMMUNITY REPRESENTATION -->
  <rect x="495" y="25" width="430" height="230" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
  <rect x="495" y="25" width="430" height="28" rx="6" fill="#fef3c7"/>
  <text x="510" y="44" fill="#92400e" font-size="11" font-weight="800">CROSS-COMMUNITY &amp; NON-PARTY EMINENCE</text>

  <rect x="510" y="68" width="400" height="70" rx="4" fill="#ffffff" stroke="#fde68a"/>
  <text x="520" y="88" fill="#78350f" font-size="11" font-weight="700">Non-Party Legal Luminaries Sponsored by INC:</text>
  <text x="520" y="106" fill="#451a03" font-size="10.5">• Dr. B.R. Ambedkar (Re-elected from Bombay after partition)</text>
  <text x="520" y="122" fill="#451a03" font-size="10.5">• Alladi Krishnaswamy Iyer, N. Gopalaswamy Ayyangar, K.M. Munshi</text>

  <rect x="510" y="148" width="400" height="70" rx="4" fill="#ffffff" stroke="#fde68a"/>
  <text x="520" y="168" fill="#78350f" font-size="11" font-weight="700">Inclusion of Diverse Communities &amp; Women:</text>
  <text x="520" y="186" fill="#451a03" font-size="10.5">• 15 Women: Sarojini Naidu, Hansa Mehta, Amrit Kaur, Durgabai</text>
  <text x="520" y="202" fill="#451a03" font-size="10.5">• Parsis (H.P. Mody), Anglo-Indians (Frank Anthony from Jabalpur)</text>

  <text x="510" y="242" fill="#92400e" font-size="10.5" font-weight="700">Notable Absences: Mahatma Gandhi and M.A. Jinnah.</text>

  <!-- FOOTER TRAP -->
  <rect x="25" y="275" width="900" height="60" rx="6" fill="#fff1f2" stroke="#fecdd3" stroke-width="1.5"/>
  <text x="40" y="295" fill="#9f1239" font-size="11" font-weight="700">EXAM TRAP: AMBEDKAR ELECTION ROUTE</text>
  <text x="40" y="318" fill="#881337" font-size="10.5">Dr. B.R. Ambedkar was originally elected from East Bengal in July 1946 with support from Jogendra Nath Mandal. Following partition in 1947, his seat went to Pakistan; Congress leadership under Patel and Prasad ensured his re-election from Bombay Presidency by getting M.R. Jayakar to resign.</text>
</svg>
```

**Accessible Text Twin:** In the July-August 1946 elections for 296 British Indian seats, the Indian National Congress won 208 seats, the Muslim League won 73 seats, and small groups/independents secured 15 seats. The 93 princely seats remained vacant initially. Following the League boycott and Direct Action Day, the Congress leadership ensured that the Assembly included prominent non-party legal luminaries (Dr. Ambedkar, Alladi, Ayyangar, Munshi), 15 distinguished women leaders, and minority representatives. Mahatma Gandhi and M.A. Jinnah were notable absences.

**45-Second Exam Sketch:** Draw two boxes: Left box '1946 Results: INC 208, ML 73, Others 15, Princes Boycott'. Right box 'Inclusive Assembly: Non-party experts (Ambedkar, Alladi), 15 Women, Minority delegates'. Alert note: 'Gandhi and Jinnah NOT members'.

---

## 6. Model Answers

### 6.1 3-Marker: Election Results of the Constituent Assembly 1946 (15-20 Words)
In July-August 1946 elections for 296 British Indian seats, Congress won 208, Muslim League 73, and Others 15.

### 6.2 5-Marker: How Did the Constituent Assembly Achieve Broad Representation Despite Limited Franchise? (50-60 Words)
Although elected indirectly under the limited 1935 franchise, the Assembly achieved national representation because the Congress leadership sponsored eminent non-party jurists (Dr. B.R. Ambedkar, Alladi Krishnaswamy Iyer), accommodated diverse religious and tribal communities (Parsis, Christians, Anglo-Indians, SCs, STs), and included 15 prominent women leaders (Sarojini Naidu, Hansa Mehta).

### 6.3 11-Marker: Analyze the Circumstances Surrounding the 1946 Elections and the Muslim League Boycott of the Constituent Assembly (200 Words)
**1. Electoral Contest (July-August 1946):** Elections were held for the 296 British Indian seats allocated by the Cabinet Mission. Provincial assemblies served as electoral colleges, voting via proportional representation with single transferable vote. Congress won a crushing majority of 208 seats, while the Muslim League won 73 of the 78 reserved Muslim seats, demonstrating clear two-party polarization.

**2. Catalyst of the Boycott:** On 10 July 1946, Jawaharlal Nehru declared at a press conference in Bombay that Congress would enter the Assembly unfettered by agreements and that the grouping of provinces into Sections A, B, and C was not mandatory. Jinnah seized upon this statement to argue that Congress could not be trusted to honor minority safeguards.

**3. Direct Action and Secession:** On 29 July 1946, the Muslim League Council revoked its acceptance of the Cabinet Mission Plan and proclaimed 'Direct Action Day' on 16 August 1946. This unleashed massive communal pogroms in Calcutta, Noakhali, and Bihar, paralyzing national politics. When the Assembly convened on 9 December 1946, all 73 League members refused to attend.

**4. Nationalist Response:** The Congress proceeded with constitution-making, inviting all patriotic communities, co-opting eminent non-party jurists, and leaving the door open for princely states.

**5. Historical Conclusion:** The 1946 elections confirmed that while Congress represented national unity, the League commanded communal veto power, making the subsequent partition of India in August 1947 inevitable.
"""

with open(os.path.join(out_dir, '02-002-cabinet-mission-and-composition.md'), 'w', encoding='utf-8') as f:
    f.write(atom_02_002)

with open(os.path.join(out_dir, '02-003-elections-and-boycott.md'), 'w', encoding='utf-8') as f:
    f.write(atom_02_003)

print("Generated 02-002 and 02-003!")
