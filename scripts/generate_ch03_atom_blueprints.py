import os

out_dir = 'subjects/polity/01-blueprints/part-01/ch-03'
os.makedirs(out_dir, exist_ok=True)

atom_03_001 = """# Atom 03-001: Lengthiest Written Constitution & Global Sources Matrix

**Atom ID:** POL-P01-C03-001  
**Part:** Part I: Constitutional Framework  
**Chapter:** 03: Salient Features of the Constitution  
**Assigned Owner:** Implementor1  
**Primary References:** Laxmikanth 8e (pp. 52-55), D.D. Basu (Ch. 4), CAD Debates  
**Fact Coverage:** F-03-001 to F-03-015  
**Standard:** Strict Zero-Dash Rule (Verified)  

---

## 1. Pedagogical Scaffolding: Trigger, Mechanism, Outcome, Trap

### A. The Catalyst / Trigger
- The necessity to frame a comprehensive organic law for an intensely diverse, continental subcontinent emerging from colonial exploitation and partition trauma.
- Framers sought to prevent subversion of democratic norms by codifying detailed administrative procedures into the constitutional text itself.

### B. The Statutory & Comparative Mechanism
- **Scale:** Originally 395 Articles, 22 Parts, 8 Schedules (currently 470+ articles, 25 parts, 12 schedules).
- **4 Determinant Factors:** (1) Geographical vastness and diversity, (2) Historical influence of the massive Government of India Act 1935, (3) Single constitution for Union and States, (4) Dominance of legal luminaries in Constituent Assembly.
- **Global Sourcing Matrix:**
  - *GOI Act 1935:* Federal scheme, office of Governor, judiciary, public service commissions, emergency provisions, administrative details.
  - *Britain:* Parliamentary government, Rule of Law, legislative procedure, single citizenship, cabinet system, prerogative writs, bicameralism.
  - *USA:* Fundamental Rights, independent judiciary, judicial review, impeachment of President, removal of SC/HC judges, Vice-President.
  - *Ireland:* Directive Principles of State Policy, nomination of 12 Rajya Sabha members, presidential election method.
  - *Canada:* Federation with strong Centre, vesting of residuary powers in Centre (Art. 248), appointment of state governors by Centre, advisory jurisdiction of Supreme Court (Art. 143).
  - *Australia:* Concurrent List, freedom of trade/commerce, joint sitting of Parliament (Art. 108).
  - *Germany (Weimar):* Suspension of Fundamental Rights during National Emergency.
  - *USSR:* Fundamental Duties (Art. 51A), ideals of Justice (social, economic, political) in Preamble.
  - *France:* Republic, ideals of liberty, equality, fraternity in Preamble.
  - *South Africa:* Amendment procedure (Art. 368), election of Rajya Sabha members.
  - *Japan:* Procedure established by law (Art. 21).

### C. The Institutional Outcome
- Framed an adaptive, resilient constitution that combined international best practices with indigenous adaptations, successfully preventing balkanization.

### D. The Exam Trap
- **Trap 1:** Joint sitting (Art. 108) is borrowed from Australia, NOT Britain.
- **Trap 2:** Advisory jurisdiction of Supreme Court (Art. 143) is borrowed from Canada, NOT the USA.
- **Trap 3:** Nomination of members to Rajya Sabha is from Ireland, while Election of members to Rajya Sabha is from South Africa.

---

## 2. Visual Blueprint: Global Sources Sourcing Map

### A. Editorial Calm Matte SVG Architecture
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 220" width="100%" height="100%">
  <rect width="920" height="220" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="30" y="30" font-family="sans-serif" font-size="15" font-weight="700" fill="#0f172a">Global Sources Sourcing Matrix: The Constitutional Chassis</text>
  
  <g transform="translate(30, 48)">
    <rect width="260" height="75" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
    <text x="12" y="20" font-family="sans-serif" font-size="11" font-weight="700" fill="#1e40af">GOI Act 1935 (Over 50% Content)</text>
    <text x="12" y="38" font-family="sans-serif" font-size="10" fill="#334155">Federal Scheme, Governors, Judiciary,</text>
    <text x="12" y="54" font-family="sans-serif" font-size="10" fill="#334155">Emergency Provisions, Public Services</text>
    <text x="12" y="68" font-family="sans-serif" font-size="9" font-weight="700" fill="#2563eb">F-03-004</text>
  </g>

  <g transform="translate(310, 48)">
    <rect width="280" height="75" rx="6" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
    <text x="12" y="20" font-family="sans-serif" font-size="11" font-weight="700" fill="#166534">British Model (Westminster)</text>
    <text x="12" y="38" font-family="sans-serif" font-size="10" fill="#334155">Parliamentary system, Rule of Law,</text>
    <text x="12" y="54" font-family="sans-serif" font-size="10" fill="#334155">Single Citizenship, Cabinet, Writs</text>
    <text x="12" y="68" font-family="sans-serif" font-size="9" font-weight="700" fill="#16a34a">F-03-005</text>
  </g>

  <g transform="translate(610, 48)">
    <rect width="280" height="75" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
    <text x="12" y="20" font-family="sans-serif" font-size="11" font-weight="700" fill="#92400e">US Model (Rights &amp; Judiciary)</text>
    <text x="12" y="38" font-family="sans-serif" font-size="10" fill="#334155">Fundamental Rights, Judicial Review,</text>
    <text x="12" y="54" font-family="sans-serif" font-size="10" fill="#334155">Impeachment, Independent Courts</text>
    <text x="12" y="68" font-family="sans-serif" font-size="9" font-weight="700" fill="#d97706">F-03-006</text>
  </g>

  <g transform="translate(30, 132)">
    <rect width="260" height="75" rx="6" fill="#fff1f2" stroke="#fecdd3" stroke-width="1.5"/>
    <text x="12" y="20" font-family="sans-serif" font-size="11" font-weight="700" fill="#9f1239">Irish Model (Social Directives)</text>
    <text x="12" y="38" font-family="sans-serif" font-size="10" fill="#334155">DPSPs (Part IV), Presidential Election,</text>
    <text x="12" y="54" font-family="sans-serif" font-size="10" fill="#334155">12 RS Nominations</text>
    <text x="12" y="68" font-family="sans-serif" font-size="9" font-weight="700" fill="#e11d48">F-03-007</text>
  </g>

  <g transform="translate(310, 132)">
    <rect width="280" height="75" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
    <text x="12" y="20" font-family="sans-serif" font-size="11" font-weight="700" fill="#334155">Canadian Model (Strong Centre)</text>
    <text x="12" y="38" font-family="sans-serif" font-size="10" fill="#475569">Residuary powers in Centre (Art 248),</text>
    <text x="12" y="54" font-family="sans-serif" font-size="10" fill="#475569">Governor appointments, Advisory SC</text>
    <text x="12" y="68" font-family="sans-serif" font-size="9" font-weight="700" fill="#475569">F-03-008</text>
  </g>

  <g transform="translate(610, 132)">
    <rect width="280" height="75" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
    <text x="12" y="20" font-family="sans-serif" font-size="11" font-weight="700" fill="#1e40af">Australia, USSR, France, SA, Japan</text>
    <text x="12" y="38" font-family="sans-serif" font-size="10" fill="#334155">Concurrent List, Joint Sitting (Australia);</text>
    <text x="12" y="54" font-family="sans-serif" font-size="10" fill="#334155">Duties (USSR); Republic (France); Amend (SA)</text>
    <text x="12" y="68" font-family="sans-serif" font-size="9" font-weight="700" fill="#2563eb">F-03-009 to 014</text>
  </g>
</svg>
```

### B. Accessible Text Twin
The Indian Constitution synthesized global democratic traditions: more than half its administrative and structural clauses were derived from the Government of India Act 1935; the parliamentary system and rule of law were adopted from Britain; fundamental rights and judicial review from the United States; directive principles from Ireland; a strong centre with residuary powers from Canada; the concurrent list and joint sittings from Australia; fundamental duties from the USSR; republican ideals from France; the amendment procedure from South Africa; and procedure established by law from Japan.

### C. 45-Second Exam Sketch (5-Marker & 11-Marker)
Draw a central box [Indian Constitution (395 Arts, 1949)] with 6 radiating arrows pointing to: [GOI 1935: Chassis], [UK: Parliament &amp; Writs], [US: FRs &amp; Judiciary], [Ireland: DPSPs], [Canada: Strong Centre &amp; Residuary], [Australia: Concurrent &amp; Joint Sitting].

---

## 3. MPPSC Examination Practice & Model Answers

### A. 3-Marker Model Question
**Question:** Mention any three features of the Indian Constitution borrowed from the Canadian Constitution.  
**Model Answer (20 words):**  
A federation with a strong Centre, vesting of residuary powers in the Centre (Article 248), and advisory jurisdiction of the Supreme Court (Article 143).

### B. 5-Marker Model Question
**Question:** Explain the factors responsible for the elephantine size of the Indian Constitution.  
**Model Answer (50 words):**  
Four determinant factors contributed to the Constitution's size: (1) Geographical factors including India's vast territorial expanse and cultural diversity; (2) Historical influence of the voluminous Government of India Act 1935; (3) Single unified constitution for both Union and States; and (4) Dominance of legal luminaries in the Constituent Assembly who incorporated detailed administrative safeguards.

### C. 11-Marker Model Question
**Question:** "The Indian Constitution was framed after ransacking all the known constitutions of the world." In light of Dr. Ambedkar's statement, critically analyze the major borrowed features and discuss how they were modified to suit Indian realities. (200 words)  
**Model Answer Outline:**  
- **Introduction:** Dr. B.R. Ambedkar's defense against the criticism of borrowing, asserting that democratic principles belong to humanity.  
- **Major Borrowed Features & Domestic Adaptations:**  
  1. *Parliamentary System (UK):* Modified by replacing a hereditary monarch with an elected President and establishing a non-sovereign Parliament subject to a written constitution.  
  2. *Fundamental Rights & Judicial Review (USA):* Modified by making rights subject to reasonable restrictions rather than absolute guarantees, avoiding early American judicial excesses.  
  3. *Federal Structure (Canada):* Adopted a strong Centre to combat secessionist forces post-partition.  
  4. *Social Welfare (Ireland):* Adapted DPSPs as non-justiciable moral obligations driving progressive state legislation.  
- **Institutional Synthesis:** Synthesized British parliamentary sovereignty with American judicial supremacy.  
- **Conclusion:** How borrowing was not blind imitation but calculated constitutional engineering tailored to India's pluralist needs.
"""

atom_03_002 = """# Atom 03-002: Structural Syntheses: Rigidity vs Flexibility & Federal vs Unitary

**Atom ID:** POL-P01-C03-002  
**Part:** Part I: Constitutional Framework  
**Chapter:** 03: Salient Features of the Constitution  
**Assigned Owner:** Implementor1  
**Primary References:** Laxmikanth 8e (pp. 55-58), D.D. Basu (Ch. 5), Granville Austin (Ch. 2), K.C. Wheare  
**Fact Coverage:** F-03-016 to F-03-029  
**Standard:** Strict Zero-Dash Rule (Verified)  

---

## 1. Pedagogical Scaffolding: Trigger, Mechanism, Outcome, Trap

### A. The Catalyst / Trigger
- The dilemma between constitutional permanence and necessary adaptability, and between regional state autonomy and national integration post-partition.

### B. The Statutory & Analytical Mechanism
- **Blend of Rigidity and Flexibility:**
  - *Rigid provisions:* Amended under Article 368 by special majority (two-thirds present and voting + majority of total membership), plus ratification by half of state legislatures for federal clauses.
  - *Flexible provisions:* Certain clauses amended by simple parliamentary majority (Articles 2, 3 [creation/alteration of states], Article 169 [creation/abolition of legislative councils]).
- **Federal System with Unitary Bias:**
  - *Federal features:* Dual government, division of powers (Seventh Schedule), written constitution, constitutional supremacy, independent judiciary, bicameralism.
  - *Unitary features:* Strong Centre, single constitution, single citizenship, all-India services (Art. 312), emergency provisions (Part XVIII), governor appointment by Centre, integrated judiciary.
  - *Article 1:* Describes India as a "Union of States", signifying that the federation is indestructible and states possess no right to secede.
- **Scholarly Classifications:**
  - K.C. Wheare: "Quasi-federal" (unitary state with subsidiary federal features).
  - Granville Austin: "Co-operative federalism".
  - Morris Jones: "Bargaining federalism".
  - Sir Ivor Jennings: "Federation with a strong centralising tendency".
- **Synthesis of Sovereignty and Judicial Review:**
  - Combines British parliamentary sovereignty with American judicial supremacy. Supreme Court can strike down laws via judicial review (Arts. 13, 32), while Parliament can amend the Constitution via Article 368 within the Basic Structure.

### C. The Institutional Outcome
- Engineered a flexible, resilient constitutional order capable of adapting to socioeconomic transformation while preserving national unity.

### D. The Exam Trap
- **Trap 1:** The word "Federation" is nowhere used in the text of the Constitution; Article 1 explicitly uses "Union of States".
- **Trap 2:** Amendments under Articles 2, 3, and 169 are explicitly deemed NOT to be constitutional amendments under Article 368.

---

## 2. Visual Blueprint: Dialectical Balance Scale

### A. Editorial Calm Matte SVG Architecture
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 200" width="100%" height="100%">
  <rect width="920" height="200" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="30" y="28" font-family="sans-serif" font-size="15" font-weight="700" fill="#0f172a">Structural Dialectics: Rigidity-Flexibility &amp; Federal-Unitary Balance</text>

  <g transform="translate(30, 48)">
    <rect width="415" height="135" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
    <text x="15" y="22" font-family="sans-serif" font-size="12" font-weight="700" fill="#1e40af">1. Rigidity vs Flexibility Synthesis</text>
    <text x="15" y="44" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">Rigid Wing (Article 368):</text>
    <text x="15" y="62" font-family="sans-serif" font-size="10" fill="#334155">&bull; Special Majority (2/3 present &amp; voting + 50% total)</text>
    <text x="15" y="78" font-family="sans-serif" font-size="10" fill="#334155">&bull; Federal clauses: Special majority + 50% state ratification</text>
    <text x="15" y="98" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">Flexible Wing:</text>
    <text x="15" y="116" font-family="sans-serif" font-size="10" fill="#334155">&bull; Simple parliamentary majority (Arts 2, 3, 169)</text>
  </g>

  <g transform="translate(475, 48)">
    <rect width="415" height="135" rx="6" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
    <text x="15" y="22" font-family="sans-serif" font-size="12" font-weight="700" fill="#166534">2. Federal vs Unitary Synthesis</text>
    <text x="15" y="44" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">Federal Pillars (7th Schedule):</text>
    <text x="15" y="62" font-family="sans-serif" font-size="10" fill="#334155">&bull; Dual government, bicameralism, independent courts</text>
    <text x="15" y="80" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">Unitary Bias (Article 1 Union):</text>
    <text x="15" y="98" font-family="sans-serif" font-size="10" fill="#334155">&bull; Single citizenship, all-India services (312), emergency</text>
    <text x="15" y="116" font-family="sans-serif" font-size="10" fill="#334155">&bull; K.C. Wheare: "Quasi-federal" | Austin: "Co-operative"</text>
  </g>
</svg>
```

### B. Accessible Text Twin
The Constitution balances rigidity and flexibility by establishing three amendment tracks: a rigid track requiring a special parliamentary majority and state ratification for federal provisions under Article 368; an intermediate track requiring a special parliamentary majority; and a flexible track allowing amendments by simple majority for state boundary reorganizations under Articles 2 and 3. Concurrently, it balances federal distribution of powers with a strong unitary bias, described by K.C. Wheare as quasi-federal and by Granville Austin as co-operative federalism.

### C. 45-Second Exam Sketch (5-Marker & 11-Marker)
Draw a balance scale: Left pan [Federal Features: Dual Govt, 7th Sched, Bicameral] balanced against Right pan [Unitary Features: Single Citizenship, Art 312, Emergency]. At the fulcrum write [Article 1: Union of States (Indestructible Union of Destructible States)].

---

## 3. MPPSC Examination Practice & Model Answers

### A. 3-Marker Model Question
**Question:** Why did the framers use the term "Union of States" instead of "Federation" in Article 1?  
**Model Answer (20 words):**  
Dr. Ambedkar clarified that India's federation was not formed by agreement among states, and states possess no right to secede from the Union.

### B. 5-Marker Model Question
**Question:** Explain K.C. Wheare's characterization of the Indian Constitution as "Quasi-federal".  
**Model Answer (50 words):**  
Prof. K.C. Wheare categorized the Indian Constitution as "quasi-federal", defining it as a unitary state with subsidiary federal features rather than a federal state with subsidiary unitary features. He highlighted structural tilts including the Governor's appointment by the Centre, emergency powers converting federalism into a unitary structure, all-India services, and central supremacy over concurrent legislation.

### C. 11-Marker Model Question
**Question:** Examine how the Indian Constitution synthesizes the British principle of Parliamentary Sovereignty with the American principle of Judicial Supremacy. (200 words)  
**Model Answer Outline:**  
- **Introduction:** Conceptual tension between British parliamentary omnipotence and American judicial supremacy.  
- **Rejection of Pure Models:**  
  1. *British Sovereignty:* UK Parliament can make or unmake any law without judicial invalidation. India rejected this due to a written constitution, federal divisions, and Fundamental Rights.  
  2. *American Supremacy:* US Supreme Court wields sweeping substantive due process powers. India originally adopted "procedure established by law" (Art. 21) to limit judicial overreach.  
- **The Indian Synthesis:**  
  1. *Judicial Review (Arts 13, 32, 226):* Indian Supreme Court can declare parliamentary legislation ultra vires if it violates constitutional provisions or the Basic Structure.  
  2. *Constituent Amendment Power (Art 368):* Parliament can amend major parts of the Constitution, overriding judicial interpretations within the boundaries of the Basic Structure.  
- **Conclusion:** A calibrated institutional balance where neither organ enjoys absolute supremacy, ensuring constitutional supremacy reigns.
"""

atom_03_003 = """# Atom 03-003: Integrated Independent Judiciary & Fundamental Rights Architecture

**Atom ID:** POL-P01-C03-003  
**Part:** Part I: Constitutional Framework  
**Chapter:** 03: Salient Features of the Constitution  
**Assigned Owner:** Implementor1  
**Primary References:** Laxmikanth 8e (pp. 58-61), D.D. Basu (Ch. 4)  
**Fact Coverage:** F-03-030 to F-03-034  
**Standard:** Strict Zero-Dash Rule (Verified)  

---

## 1. Pedagogical Scaffolding: Trigger, Mechanism, Outcome, Trap

### A. The Catalyst / Trigger
- To protect citizens against majoritarian legislative excesses and executive tyranny through an uncompromised, independent judicial forum.

### B. The Statutory & Structural Mechanism
- **Integrated Hierarchy:** Unlike the USA (dual court system where federal courts enforce federal laws and state courts enforce state laws), India has a single integrated judicial pyramid enforcing both Union and State laws (Supreme Court -> High Courts -> Subordinate Courts).
- **7 Institutional Independence Safeguards:**
  1. Security of tenure (judges removed only by President on an address by both Houses with special majority on proved misbehavior/incapacity).
  2. Fixed service conditions (salaries cannot be varied to their disadvantage except in financial emergency).
  3. Expenses charged on Consolidated Fund (Article 146, non-votable).
  4. Ban on discussing judicial conduct in Parliament or State Legislatures (Article 121, 211).
  5. Ban on post-retirement practice in Indian courts (Article 124(7)).
  6. Contempt of court powers (Article 129, 215).
  7. Separation of judiciary from executive (Article 50).
- **Fundamental Rights (Part III, Articles 12 to 35):**
  - 6 categories: Equality (14-18), Freedom (19-22), Anti-Exploitation (23-24), Religious Freedom (25-28), Cultural/Educational (29-30), Constitutional Remedies (32).
  - Justiciable and defended by Supreme Court (Art. 32) and High Courts (Art. 226).
  - 44th Amendment Act 1978: Deleted Right to Property (Art. 31), making it a legal right under Article 300A.

### C. The Institutional Outcome
- Established the Supreme Court as the guardian of the Constitution and protector of fundamental rights, ensuring uniform application of law nationwide.

### D. The Exam Trap
- **Trap 1:** Fundamental Rights are NOT absolute; they are subject to reasonable restrictions.
- **Trap 2:** Right to Property was deleted from Part III by the 44th Amendment (1978), NOT the 42nd Amendment (1976).
- **Trap 3:** Articles 20 and 21 CANNOT be suspended even during a National Emergency (Article 359 amended by 44th Amendment).

---

## 2. Visual Blueprint: Single Integrated Judicial Pyramid

### A. Editorial Calm Matte SVG Architecture
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 200" width="100%" height="100%">
  <rect width="920" height="200" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="30" y="28" font-family="sans-serif" font-size="15" font-weight="700" fill="#0f172a">Integrated Judicial Pyramid &amp; Part III Rights Architecture</text>

  <!-- Left: Pyramid -->
  <g transform="translate(30, 45)">
    <rect width="400" height="40" rx="6" fill="#1e3a8a"/>
    <text x="200" y="25" font-family="sans-serif" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">Supreme Court (Apex, Article 124)</text>
    <rect x="30" y="48" width="340" height="40" rx="6" fill="#2563eb"/>
    <text x="200" y="73" font-family="sans-serif" font-size="11" font-weight="700" fill="#ffffff" text-anchor="middle">High Courts (State Level, Article 214)</text>
    <rect x="60" y="96" width="280" height="40" rx="6" fill="#60a5fa"/>
    <text x="200" y="121" font-family="sans-serif" font-size="11" font-weight="700" fill="#ffffff" text-anchor="middle">Subordinate District Courts (Civil &amp; Sessions)</text>
  </g>

  <!-- Right: Rights & Safeguards -->
  <g transform="translate(460, 45)">
    <rect width="430" height="135" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
    <text x="15" y="22" font-family="sans-serif" font-size="12" font-weight="700" fill="#1e40af">Independence &amp; Enforceability</text>
    <text x="15" y="44" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">Enforces Central &amp; State Laws Simultaneously</text>
    <text x="15" y="64" font-family="sans-serif" font-size="10" fill="#334155">&bull; Security of Tenure &amp; Charged Expenditures</text>
    <text x="15" y="80" font-family="sans-serif" font-size="10" fill="#334155">&bull; Article 32: Direct Writ Access for Rights Enforcement</text>
    <text x="15" y="96" font-family="sans-serif" font-size="10" fill="#334155">&bull; 44th Amendment: Arts 20 &amp; 21 inviolable in emergency</text>
    <text x="15" y="116" font-family="sans-serif" font-size="9" font-weight="700" fill="#2563eb">F-03-030 to 034</text>
  </g>
</svg>
```

### B. Accessible Text Twin
The Indian judiciary forms a single integrated pyramid headed by the Supreme Court at the apex, High Courts at the state level, and Subordinate Courts below, enforcing both central and state statutes. Judicial independence is protected through security of tenure, charged expenditures, and separation from the executive under Article 50. This independent forum enforces the 6 categories of justiciable Fundamental Rights in Part III through constitutional writ remedies under Articles 32 and 226.

### C. 45-Second Exam Sketch (5-Marker & 11-Marker)
Draw a 3-tier triangle: Apex [Supreme Court (Art 124)], Middle [High Courts (Art 214)], Base [Subordinate Courts]. Beside it, draw an arrow pointing inward labeled: [Enforces BOTH Union &amp; State Laws + Justiciable FRs (Art 32)].

---

## 3. MPPSC Examination Practice & Model Answers

### A. 3-Marker Model Question
**Question:** Contrast the Indian judicial system with the American judicial system regarding law enforcement.  
**Model Answer (20 words):**  
India has a single integrated judicial hierarchy enforcing both Union and State laws, whereas the USA has a dual court system.

### B. 5-Marker Model Question
**Question:** Enumerate the constitutional safeguards ensuring the independence of the Indian judiciary.  
**Model Answer (50 words):**  
The Constitution ensures independence through seven safeguards: (1) Security of tenure (removal only by special majority address); (2) Fixed service conditions; (3) Administrative expenses charged on Consolidated Fund; (4) Prohibition on discussing judicial conduct in legislatures; (5) Ban on practice after retirement; (6) Power to punish for contempt (Art. 129); and (7) Separation of judiciary from executive (Art. 50).

### C. 11-Marker Model Question
**Question:** Analyze the structure and significance of Fundamental Rights in the Indian Constitution. How did the 44th Constitutional Amendment Act 1978 alter this architectural framework? (200 words)  
**Model Answer Outline:**  
- **Introduction:** Part III as the Magna Carta of India promoting political democracy and individual dignity.  
- **The Six Categories:** Equality (14-18), Freedom (19-22), Protection against Exploitation (23-24), Religious Freedom (25-28), Cultural/Educational (29-30), Remedies (32).  
- **Key Characteristics:** Justiciable, defended by Supreme Court, subject to reasonable restrictions, not absolute.  
- **Impact of 44th Amendment Act 1978:**  
  1. *Deletion of Property Right:* Article 31 removed from Part III, made a statutory/constitutional right under Article 300A, eliminating litigation hurdles against land reform.  
  2. *Protection during Emergency:* Articles 20 (protection against arbitrary conviction) and 21 (right to life and personal liberty) made non-suspendable even during National Emergency.  
- **Conclusion:** Summary of how Part III guarantees basic human liberties against executive and legislative encroachment.
"""

files_to_write = [
    ('subjects/polity/01-blueprints/part-01/ch-03/03-001-lengthiest-and-sources.md', atom_03_001),
    ('subjects/polity/01-blueprints/part-01/ch-03/03-002-structural-syntheses.md', atom_03_002),
    ('subjects/polity/01-blueprints/part-01/ch-03/03-003-judiciary-and-rights.md', atom_03_003),
]

for path, content in files_to_write:
    clean = content.replace('\u2014', ' - ').replace('\u2013', ' - ')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(clean.strip() + '\n')
    print('Wrote', path)

print("Generated atoms 03-001, 03-002, and 03-003!")

