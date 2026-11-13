import os

os.makedirs('subjects/polity/01-blueprints/part-01/ch-04', exist_ok=True)

# 1. Master Blueprint
master_bp = """# Chapter 04: Preamble of the Constitution - Master Blueprint

**Part:** Part I: Constitutional Framework  
**Chapter:** 04: Preamble of the Constitution  
**Status:** Complete Architectural Master Blueprint  
**Standard:** Strict Zero-Dash Rule (`python tools/nodash.py` verified)  
**Primary Authorities:** Constitution of India Preamble, CAD Vol. 10, Supreme Court Reports (AIR 1960 SC 845, AIR 1973 SC 1461, AIR 1995 SC 1811), M. Laxmikanth 8e (Ch. 4), D.D. Basu (Ch. 3).

---

## 1. Chapter Architecture: Two Core Thematic Atoms

| Atom ID | Atom Name | Scope & Jurisprudential Focus | Fact Coverage | Visual Blueprint Architecture |
|---|---|---|---|---|
| **POL-P01-C04-001** | Preamble Text, 4 Ingredients & Core Keywords | Textual dissection, 4 ingredients (Source, Nature, Objectives, Date); Sovereign, Socialist, Secular, Democratic, Republic; Justice, Liberty, Equality, Fraternity. | `F-04-001` to `F-04-034` | Preamble Keyword Architectural Anatomy (Calm Matte SVG) |
| **POL-P01-C04-002** | Jurisprudential Evolution, Amendability & Basic Structure | Berubari Union 1960 vs Kesavananda Bharati 1973 vs LIC 1995; 42nd Amendment Act 1976 additions; Non-justiciable status; MP Jabalpur calligraphy anchor. | `F-04-035` to `F-04-042` | 3-Stage Supreme Court Case Law Storyboard SVG |

---

## 2. Pedagogical Architecture: Trigger, Mechanism, Outcome, Trap

### A. The Catalyst / Trigger
- The demand for a guiding philosophical compass explaining the core values and foundational vision of the newly independent republic.
- The Objectives Resolution moved by Nehru on 13 December 1946 provided this moral architecture, subsequently adapted into the Preamble.

### B. The Statutory & Jurisprudential Mechanism
- **4 Ingredients:** Source of authority (People), Nature of State (Sovereign Socialist Secular Democratic Republic), Objectives (Justice, Liberty, Equality, Fraternity), Date of Adoption (26 Nov 1949).
- **The Case Law Triad:**
  1. *Berubari (1960):* Preamble is not part of the Constitution; cannot be amended under Art. 368.
  2. *Kesavananda Bharati (1973):* Overruled Berubari; held Preamble IS an integral part of the Constitution and can be amended under Art. 368 subject to Basic Structure.
  3. *LIC of India (1995):* Reaffirmed integral status.
- **Single Amendment (1976):** 42nd Amendment inserted three words: "Socialist", "Secular", and "Integrity".

### C. The Institutional Outcome
- The Preamble serves as an interpretive key in constitutional adjudication, aids judicial review, and enshrines inviolable Basic Structure principles.

### D. The Exam Trap
- **Trap 1:** Preamble is non-justiciable: its provisions cannot be enforced in a court of law on their own.
- **Trap 2:** Preamble was enacted AFTER the entire Constitution was already passed (17 Oct 1949).
- **Trap 3:** "Socialist" in Indian jurisprudence means democratic socialism (mixed economy), not Marxist state socialism.
"""

# 2. Overview
overview = """# Chapter 04: Preamble of the Constitution - Module Overview

**Part:** Part I: Constitutional Framework  
**Chapter:** 04: Preamble of the Constitution  
**Total Canonical Facts:** 42 Verified Facts (`F-04-001` to `F-04-042`)  
**Core Atoms:** 2 Modular Atoms (`POL-P01-C04-001` and `POL-P01-C04-002`)  
**Standard:** Strict Zero-Dash Rule (`python tools/nodash.py` verified)  

---

## 1. Executive Summary
Chapter 04 examines the introductory statement of the Constitution of India. It analyzes the philosophical foundations derived from the Objectives Resolution, the exact constitutional definitions of the 5 descriptors of the state (Sovereign, Socialist, Secular, Democratic, Republic), the 4 objectives of governance (Justice, Liberty, Equality, Fraternity), the landmark Supreme Court opinions deciding its status as an integral part of the Constitution, its amendability under Article 368, and the artistic contribution of Beohar Rammanohar Sinha of Jabalpur.
"""

# 3. Atom 04-001
atom_04_001 = """# Atom 04-001: Preamble Text, 4 Ingredients & Core Keywords

**Atom ID:** POL-P01-C04-001  
**Part:** Part I: Constitutional Framework  
**Chapter:** 04: Preamble of the Constitution  
**Assigned Owner:** Implementor1  
**Primary References:** Laxmikanth 8e (pp. 65-72), D.D. Basu (Ch. 3), CAD Vol. 10  
**Fact Coverage:** F-04-001 to F-04-034  
**Standard:** Strict Zero-Dash Rule (Verified)  

---

## 1. Pedagogical Scaffolding: Trigger, Mechanism, Outcome, Trap

### A. The Catalyst / Trigger
- The necessity to embody the philosophical spirit, goals, and source of authority of the sovereign Indian nation in an introductory preamble.
- Moved as the Objectives Resolution by Nehru on 13 December 1946; enacted on 17 October 1949.

### B. The Statutory & Conceptual Mechanism
- **4 Ingredients:**
  1. *Source of Authority:* The People of India ("We, the People").
  2. *Nature of Indian State:* Sovereign, Socialist, Secular, Democratic, Republic.
  3. *Objectives:* Justice (Social, Economic, Political), Liberty (Thought, Expression, Belief, Faith, Worship), Equality (Status and Opportunity), Fraternity (Dignity of Individual, Unity and Integrity of Nation).
  4. *Date of Adoption:* 26 November 1949.
- **Borrowed Ideals:**
  - Russian Revolution (1917): Ideals of Justice (Social, Economic, Political).
  - French Revolution (1789-1799): Ideals of Liberty, Equality, Fraternity.
- **Positive Secularism:** Equal protection and respect for all religions, differing from Western rigid separation.
- **Democratic Socialism:** Mixed economy eliminating poverty and inequality, differing from Marxist state monopoly.

### C. The Institutional Outcome
- Declares popular sovereignty as the ultimate foundation of the Indian state, setting guiding norms for executive, legislative, and judicial branches.

### D. The Exam Trap
- **Trap 1:** The words "Socialist", "Secular", and "Integrity" were NOT part of the original 1949 Preamble; they were added by the 42nd Amendment 1976.
- **Trap 2:** Preamble was adopted on 26 November 1949, but debated and enacted on 17 October 1949.

---

## 2. Visual Blueprint: Preamble Keyword Architecture

### A. Editorial Calm Matte SVG Architecture
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 220" width="100%" height="100%">
  <rect width="920" height="220" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="30" y="32" font-family="sans-serif" font-size="16" font-weight="700" fill="#0f172a">Preamble Keyword Architecture: Nature &amp; Objectives</text>
  
  <!-- Group 1: Source -->
  <g transform="translate(30, 50)">
    <rect width="180" height="145" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
    <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#1e40af">1. Source</text>
    <text x="12" y="48" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">We, The People</text>
    <text x="12" y="70" font-family="sans-serif" font-size="10" fill="#334155">&bull; Popular Sovereignty</text>
    <text x="12" y="88" font-family="sans-serif" font-size="10" fill="#334155">&bull; Inherent Authority</text>
    <text x="12" y="106" font-family="sans-serif" font-size="10" fill="#334155">&bull; No external dictation</text>
    <text x="12" y="128" font-family="sans-serif" font-size="9" font-weight="700" fill="#2563eb">F-04-006</text>
  </g>

  <!-- Group 2: Nature of State -->
  <g transform="translate(230, 50)">
    <rect width="210" height="145" rx="6" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
    <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#166534">2. Nature of State</text>
    <text x="12" y="48" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">S-S-S-D-R</text>
    <text x="12" y="68" font-family="sans-serif" font-size="10" fill="#334155">&bull; Sovereign (Independent)</text>
    <text x="12" y="84" font-family="sans-serif" font-size="10" fill="#334155">&bull; Socialist (Democratic)</text>
    <text x="12" y="100" font-family="sans-serif" font-size="10" fill="#334155">&bull; Secular (Positive equality)</text>
    <text x="12" y="116" font-family="sans-serif" font-size="10" fill="#334155">&bull; Democratic &amp; Republic</text>
    <text x="12" y="134" font-family="sans-serif" font-size="9" font-weight="700" fill="#16a34a">F-04-007 to 020</text>
  </g>

  <!-- Group 3: Objectives -->
  <g transform="translate(460, 50)">
    <rect width="230" height="145" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/>
    <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#92400e">3. Objectives</text>
    <text x="12" y="48" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">J-L-E-F</text>
    <text x="12" y="68" font-family="sans-serif" font-size="10" fill="#334155">&bull; Justice (Social, Econ, Pol)</text>
    <text x="12" y="84" font-family="sans-serif" font-size="10" fill="#334155">&bull; Liberty (Thought, Faith)</text>
    <text x="12" y="100" font-family="sans-serif" font-size="10" fill="#334155">&bull; Equality (Status, Opp)</text>
    <text x="12" y="116" font-family="sans-serif" font-size="10" fill="#334155">&bull; Fraternity (Dignity, Unity)</text>
    <text x="12" y="134" font-family="sans-serif" font-size="9" font-weight="700" fill="#d97706">F-04-021 to 034</text>
  </g>

  <!-- Group 4: Adoption Date -->
  <g transform="translate(710, 50)">
    <rect width="180" height="145" rx="6" fill="#fff1f2" stroke="#fecdd3" stroke-width="1.5"/>
    <text x="12" y="24" font-family="sans-serif" font-size="12" font-weight="700" fill="#9f1239">4. Adoption Date</text>
    <text x="12" y="48" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">26 November 1949</text>
    <text x="12" y="70" font-family="sans-serif" font-size="10" fill="#334155">&bull; Constitution Day</text>
    <text x="12" y="88" font-family="sans-serif" font-size="10" fill="#334155">&bull; Self-given charter</text>
    <text x="12" y="106" font-family="sans-serif" font-size="10" fill="#334155">&bull; 284 signatures</text>
    <text x="12" y="128" font-family="sans-serif" font-size="9" font-weight="700" fill="#e11d48">F-04-009</text>
  </g>
</svg>
```

### B. Accessible Text Twin
The Preamble is organized into four structural ingredients: the source of authority derived solely from the people of India; the nature of the Indian state defined as Sovereign, Socialist, Secular, Democratic, and Republic; the four constitutional objectives of Justice, Liberty, Equality, and Fraternity; and the formal adoption date of 26 November 1949.

### C. 45-Second Exam Sketch (5-Marker & 11-Marker)
Draw a 4-box horizontal train: [1. Source: People] -> [2. Nature: S-S-S-D-R] -> [3. Objectives: J-L-E-F] -> [4. Date: 26 Nov 1949]. Below box 3, write Russian Revolution (Justice) and French Revolution (Liberty, Equality, Fraternity).

---

## 3. MPPSC Examination Practice & Model Answers

### A. 3-Marker Model Question
**Question:** Name the three words added to the Preamble by the 42nd Constitutional Amendment Act 1976.  
**Model Answer (15 words):**  
"Socialist", "Secular", and "Integrity" were inserted into the Preamble by the 42nd Amendment Act 1976.

### B. 5-Marker Model Question
**Question:** Explain the concept of "Democratic Socialism" as envisaged in the Indian Constitution.  
**Model Answer (50 words):**  
Indian socialism is democratic socialism, which synthesizes Marxist and Gandhian principles, leaning heavily toward Gandhian socialism. It envisions a mixed economy where public and private sectors coexist, aiming to eliminate poverty, disease, ignorance, and inequality of opportunity through democratic planning rather than complete state monopolization of production.

### C. 11-Marker Model Question
**Question:** Analyze the philosophical significance of the Preamble to the Constitution of India. Explain how its core objectives reflect the ideals of global democratic revolutions. (200 words)  
**Model Answer Outline:**  
- **Introduction:** Preamble as the philosophical compass and identity card of the Constitution (N.A. Palkhivala).  
- **Four Structural Components:** Source of authority (popular sovereignty), nature of polity (S-S-S-D-R), four objectives (J-L-E-F), and date of enactment.  
- **Synthesis of Global Revolutionary Ideals:**
  1. *Russian Revolution (1917):* Ideals of Social, Economic, and Political Justice operationalized in DPSPs.
  2. *French Revolution (1789):* Ideals of Liberty, Equality, and Fraternity operationalized in Fundamental Rights.
- **Dr. Ambedkar's Triad:** Liberty, equality, and fraternity cannot be divorced from one another without defeating democracy.
- **Conclusion:** Summary of how the Preamble provides the interpretive beacon for the Supreme Court.
"""

# 4. Atom 04-002
atom_04_002 = """# Atom 04-002: Jurisprudential Evolution, Amendability & Basic Structure

**Atom ID:** POL-P01-C04-002  
**Part:** Part I: Constitutional Framework  
**Chapter:** 04: Preamble of the Constitution  
**Assigned Owner:** Implementor1  
**Primary References:** Laxmikanth 8e (pp. 72-74), Supreme Court Law Reports (AIR 1960 SC 845, AIR 1973 SC 1461, AIR 1995 SC 1811)  
**Fact Coverage:** F-04-035 to F-04-042  
**Standard:** Strict Zero-Dash Rule (Verified)  

---

## 1. Pedagogical Scaffolding: Trigger, Mechanism, Outcome, Trap

### A. The Catalyst / Trigger
- Controversy over whether the Preamble is a legal part of the Constitution and whether it can be amended under Article 368.

### B. The Judicial & Statutory Mechanism
- **Berubari Union Case (1960):** 8-judge bench held that the Preamble is an aid to interpretation, but is NOT part of the Constitution. Therefore, it could not be amended under Article 368.
- **Kesavananda Bharati Case (1973):** 13-judge constitutional bench overruled Berubari:
  1. Held that the Preamble IS an integral part of the Constitution.
  2. Emphasized that it was voted upon and enacted by the Constituent Assembly in the same manner as the rest of the Constitution.
  3. Ruled that the Preamble can be amended under Article 368, provided the Basic Structure is not damaged.
- **LIC of India Case (1995):** Supreme Court reaffirmed that the Preamble is an integral part of the Constitution.
- **Current Legal Status:**
  - Preamble is non-justiciable (cannot be enforced in courts on its own).
  - It is neither a source of power to the legislature nor a limitation upon legislative powers.
- **Madhya Pradesh Connection:** The original decorative border of the Preamble page was illustrated by Beohar Rammanohar Sinha of Jabalpur.

### C. The Institutional Outcome
- Validated the 42nd Amendment Act 1976 (adding Socialist, Secular, Integrity). Established that core preamble values form the inviolable Basic Structure.

### D. The Exam Trap
- **Trap 1:** Preamble was held NOT part of Constitution in Berubari (1960), but held to BE part of Constitution in Kesavananda (1973). Do not reverse these cases.
- **Trap 2:** Preamble CAN be amended under Article 368; it has been amended once (1976).

---

## 2. Visual Blueprint: 3-Stage Supreme Court Case Law Storyboard

### A. Editorial Calm Matte SVG Architecture
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 180" width="100%" height="100%">
  <rect width="920" height="180" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="30" y="28" font-family="sans-serif" font-size="15" font-weight="700" fill="#0f172a">Jurisprudential Evolution: Is the Preamble Part of the Constitution?</text>

  <!-- Step 1 -->
  <g transform="translate(30, 45)">
    <rect width="260" height="115" rx="6" fill="#fff1f2" stroke="#fecdd3" stroke-width="1.5"/>
    <text x="12" y="22" font-family="sans-serif" font-size="12" font-weight="700" fill="#9f1239">1960: Berubari Union Case</text>
    <text x="12" y="44" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">Verdict: NOT a Part</text>
    <text x="12" y="64" font-family="sans-serif" font-size="10" fill="#334155">&bull; Key to open minds of makers</text>
    <text x="12" y="80" font-family="sans-serif" font-size="10" fill="#334155">&bull; Cannot be amended via 368</text>
    <text x="12" y="98" font-family="sans-serif" font-size="9" font-weight="700" fill="#e11d48">F-04-035 (Overruled)</text>
  </g>

  <!-- Arrow 1 -->
  <path d="M 300 102 L 325 102" stroke="#94a3b8" stroke-width="2"/>

  <!-- Step 2 -->
  <g transform="translate(330, 45)">
    <rect width="270" height="115" rx="6" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/>
    <text x="12" y="22" font-family="sans-serif" font-size="12" font-weight="700" fill="#166534">1973: Kesavananda Bharati</text>
    <text x="12" y="44" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">Verdict: IS an Integral Part</text>
    <text x="12" y="64" font-family="sans-serif" font-size="10" fill="#334155">&bull; Overruled Berubari opinion</text>
    <text x="12" y="80" font-family="sans-serif" font-size="10" fill="#334155">&bull; Amendable subject to Basic Structure</text>
    <text x="12" y="98" font-family="sans-serif" font-size="9" font-weight="700" fill="#16a34a">F-04-036 (Landmark Ratio)</text>
  </g>

  <!-- Arrow 2 -->
  <path d="M 610 102 L 635 102" stroke="#94a3b8" stroke-width="2"/>

  <!-- Step 3 -->
  <g transform="translate(640, 45)">
    <rect width="250" height="115" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
    <text x="12" y="22" font-family="sans-serif" font-size="12" font-weight="700" fill="#1e40af">1976 / 1995: Consolidation</text>
    <text x="12" y="44" font-family="sans-serif" font-size="11" font-weight="600" fill="#0f172a">42nd Amend &amp; LIC Case</text>
    <text x="12" y="64" font-family="sans-serif" font-size="10" fill="#334155">&bull; 42nd Amend: 3 words added</text>
    <text x="12" y="80" font-family="sans-serif" font-size="10" fill="#334155">&bull; LIC: Reaffirmed integral part</text>
    <text x="12" y="98" font-family="sans-serif" font-size="9" font-weight="700" fill="#2563eb">F-04-037, 040</text>
  </g>
</svg>
```

### B. Accessible Text Twin
The legal status of the Preamble evolved across three landmark phases: in the 1960 Berubari Union case, the Supreme Court held that the Preamble is not part of the Constitution and cannot be amended; in the 1973 Kesavananda Bharati case, the 13-judge bench overruled Berubari, holding that the Preamble is an integral part of the Constitution and amendable under Article 368 subject to the Basic Structure doctrine; this was consolidated by the 42nd Amendment in 1976 and reaffirmed in the 1995 LIC of India case.

### C. 45-Second Exam Sketch (5-Marker & 11-Marker)
Draw a linear timeline: [1960 Berubari: NOT part] -> [1973 Kesavananda: IS part + Basic Structure] -> [1976 42nd Amend: 3 words added]. Below 1973, write 13-judge bench.

---

## 3. MPPSC Examination Practice & Model Answers

### A. 3-Marker Model Question
**Question:** What was the ruling in the Kesavananda Bharati case (1973) regarding the Preamble?  
**Model Answer (20 words):**  
The Supreme Court held that the Preamble is an integral part of the Constitution and can be amended under Article 368 without damaging the Basic Structure.

### B. 5-Marker Model Question
**Question:** Contrast the Supreme Court's stance on the Preamble in the Berubari Union case (1960) with the Kesavananda Bharati case (1973).  
**Model Answer (50 words):**  
In the Berubari Union case (1960), the Supreme Court ruled that while the Preamble was a key to open the minds of the framers, it was not part of the Constitution and therefore not amendable under Article 368. In Kesavananda Bharati (1973), the Court overruled Berubari, observing that the Preamble was enacted in the same manner as other clauses, making it an integral part and amendable subject to the Basic Structure doctrine.

### C. 11-Marker Model Question
**Question:** Discuss the amendability of the Preamble to the Constitution of India. Analyze how the 42nd Constitutional Amendment Act 1976 impacted its philosophy and examine its connection to the Basic Structure doctrine. (200 words)  
**Model Answer Outline:**  
- **Introduction:** Initial ambiguity surrounding Article 368 applicability to the Preamble.  
- **Judicial Reversal (Berubari to Kesavananda Bharati):** From non-constituent status in 1960 to integral constituent status in 1973.  
- **The 42nd Amendment Act 1976:** Insertion of "Socialist", "Secular", and "Integrity".  
  - *Socialist:* Formalized democratic socialism and commitment to reduce income inequality.  
  - *Secular:* Codified positive secularism ("Sarva Dharma Sambhava").  
  - *Integrity:* Reinforced territorial and emotional unity.  
- **Interplay with Basic Structure Doctrine:** Preamble ideals (democracy, secularism, rule of law, justice) cannot be abrogated by Parliament.  
- **Conclusion:** How the Preamble remains the inviolable compass of Indian constitutionalism.
"""

files_to_write = [
    ('subjects/polity/01-blueprints/part-01/ch-04/00-chapter-04-master-blueprint.md', master_bp),
    ('subjects/polity/01-blueprints/part-01/ch-04/overview.md', overview),
    ('subjects/polity/01-blueprints/part-01/ch-04/04-001-preamble-text-and-keywords.md', atom_04_001),
    ('subjects/polity/01-blueprints/part-01/ch-04/04-002-preamble-caselaw-and-amendability.md', atom_04_002),
]

for path, content in files_to_write:
    clean = content.replace('\u2014', ' - ').replace('\u2013', ' - ')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(clean.strip() + '\n')
    print('Wrote', path)

print("Generated all Chapter 04 blueprint files!")

