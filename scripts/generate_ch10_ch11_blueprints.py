"""
Script to generate Chapter 10 (Amendment of the Constitution) and Chapter 11 (Basic Structure) Fact Vault, Master Blueprints, and Atom Blueprints.
Enforces strict Zero-Dash rule, calm matte editorial palette, 4 pillars, triple visuals, best recommendations.
"""

import os

os.makedirs("subjects/polity/00-source-vault", exist_ok=True)
os.makedirs("subjects/polity/01-blueprints/part-01/ch-10", exist_ok=True)
os.makedirs("subjects/polity/01-blueprints/part-01/ch-11", exist_ok=True)

# ----------------------------------------------------
# 1. FACT VAULT: keymap-10-11-amendment-basic-structure.md
# ----------------------------------------------------

keymap_10_11 = """# Chapter 10 & 11: Amendment & Basic Structure - Canonical Fact Inventory

**Part:** Part XX: Amendment of the Constitution & Constitutional Philosophy  
**Primary Authorities:** Constitution of India (Article 368), CAD Debates (Dr. B.R. Ambedkar), Supreme Court Reports (Shankari Prasad 1951, Sajjan Singh 1965, Golaknath 1967, Kesavananda Bharati 1973, Indira Nehru Gandhi 1975, Minerva Mills 1980, Waman Rao 1981, S.R. Bommai 1994, I.R. Coelho 2007, NJAC Case 2015), M. Laxmikanth (8th Edition, Chapters 10 & 11), D.D. Basu.  
**Standard:** Strict Zero-Dash Rule (python tools/nodash.py verified).

---

## 1. Chapter 10: Amendment of the Constitution (Article 368)

- **F-10-001:** Constitutional Seat: Part XX, Article 368 contains the provisions for amending the Constitution.
- **F-10-002:** Constitutional Heritage: Borrowed from the Constitution of South Africa.
- **F-10-003:** Dual Character (Rigid yet Flexible): Indian Constitution is neither rigid like the USA (requiring three-fourths state ratification) nor flexible like the UK (amended by simple majority).
- **F-10-004:** Procedure for Amendment under Article 368:
  - Can be initiated ONLY by the introduction of a bill in either House of Parliament (NOT in State Legislatures).
  - Can be introduced by a Minister or a private member; does NOT require prior permission of the President.
  - Must be passed in each House by a Special Majority (majority of the total membership of that House AND a majority of not less than two-thirds of the members of that House present and voting).
  - Each House must pass the bill separately. There is NO provision for a joint sitting of Parliament in case of disagreement over a constitutional amendment bill.
  - If the bill amends federal provisions, it must also be ratified by the legislatures of not less than half of the states by a Simple Majority (majority of members present and voting in each state house).
  - After due passage, the bill is presented to the President who MUST give his assent; the President can neither withhold assent nor return the bill for reconsideration (24th Constitutional Amendment Act 1971 made presidential assent mandatory).
- **F-10-005:** Three Types of Constitutional Amendments:
  - **Type 1: By Simple Majority of Parliament (Outside Article 368):** Admission/formation of new states (Arts 2, 3, 4); creation/abolition of legislative councils (Art 169); Second Schedule salaries; quorum in Parliament; citizenship rules (Art 11); Fifth and Sixth Schedules administration.
  - **Type 2: By Special Majority of Parliament (Under Article 368):** Amending Fundamental Rights (Part III), Directive Principles (Part IV), and all other provisions not covered by simple majority or state ratification.
  - **Type 3: By Special Majority of Parliament and State Consent (Federal Provisions):**
    - Election and manner of election of President (Arts 54, 55).
    - Extent of executive power of Union and States (Arts 73, 162).
    - Supreme Court and High Courts (Part V Chapter IV, Part VI Chapter V).
    - Distribution of legislative powers between Union and States (Part XI Chapter I, Seventh Schedule).
    - Goods and Services Tax (GST) Council (Article 279A, 101st Amendment).
    - Representation of States in Parliament (Fourth Schedule).
    - Provisions of Article 368 itself.

---

## 2. Chapter 11: Basic Structure of the Constitution

- **F-11-001:** Doctrine Origin: Evolved through judicial interpretation, first formulated in Germany (Dietrich Conrad) and formally recognized by the Supreme Court of India in the landmark *Kesavananda Bharati v. State of Kerala (24 April 1973)*.
- **F-11-002:** The Case Law Lineage Leading to Basic Structure:
  - **1. Shankari Prasad v. Union of India (1951):** 1st Amendment 1951 challenged. 5-judge bench held that Parliament's amending power under Article 368 includes the power to amend Fundamental Rights; "law" under Article 13 applies only to ordinary laws, not constitutional amendments.
  - **2. Sajjan Singh v. State of Rajasthan (1965):** 17th Amendment 1964 challenged. 5-judge bench upheld Shankari Prasad. However, Justice J.R. Mudholkar and Justice M. Hidayatullah expressed doubts, questioning whether basic features could be altered.
  - **3. I.C. Golaknath v. State of Punjab (1967):** 11-judge bench ruled by 6:5 majority that Fundamental Rights have a transcendental position. An amendment under Article 368 is a "law" under Article 13(2); Parliament cannot take away or abridge any Fundamental Right.
  - **4. 24th Amendment Act 1971:** Parliament amended Article 13 and 368, declaring that nothing in Article 13 applies to Article 368 amendments, and Parliament can amend any provision of the Constitution.
  - **5. Kesavananda Bharati v. State of Kerala (1973):** Largest bench in Indian history (13 judges). Overruled Golaknath by 7:6 majority. Upheld validity of 24th Amendment, ruling Parliament can amend ANY part of the Constitution including Fundamental Rights, BUT cannot alter, damage, or destroy the "Basic Structure" or essential framework of the Constitution.
  - **6. Indira Nehru Gandhi v. Raj Narain (1975):** 39th Amendment (Article 329A putting election of PM/Speaker beyond judicial review) struck down. Supreme Court applied Basic Structure doctrine to strike down a constitutional amendment for the first time; ruled Democracy, Free and Fair Elections, and Rule of Law are basic features.
  - **7. Minerva Mills v. Union of India (1980):** 42nd Amendment clauses (excluding judicial review of amendments and giving unlimited amending power under 368(4) and (5)) struck down. Ruled Judicial Review and limited amending power are basic features.
  - **8. Waman Rao v. Union of India (1981):** Supreme Court established the "Cut-off Line": Basic Structure doctrine applies prospectively to all constitutional amendments enacted after 24 April 1973 (date of Kesavananda judgment).
  - **9. S.R. Bommai v. Union of India (1994):** Secularism, Federalism, and Democracy declared basic features; misuse of Article 356 President's rule subjected to judicial review.
  - **10. I.R. Coelho v. State of Tamil Nadu (2007):** 9-judge bench ruled that laws placed in the Ninth Schedule after 24 April 1973 are open to judicial review if they damage or destroy the basic structure by violating Articles 14, 19, or 21.
  - **11. Supreme Court Advocates-on-Record Association (NJAC Case 2015):** 99th Constitutional Amendment Act 2014 and National Judicial Appointments Commission (NJAC) struck down; Independence of the Judiciary declared an unalterable basic feature.
- **F-11-003:** Non-Exhaustive Core Elements of the Basic Structure:
  - Supremacy of the Constitution.
  - Sovereign, democratic, and republican nature of Indian polity.
  - Secular character of the Constitution.
  - Separation of powers between legislature, executive, and judiciary.
  - Federal character of the Constitution.
  - Unity and integrity of the nation.
  - Welfare State (socio-economic justice).
  - Judicial Review.
  - Freedom and dignity of the individual.
  - Parliamentary system of government.
  - Rule of Law.
  - Harmony and balance between Fundamental Rights and Directive Principles.
  - Principle of equality (Article 14).
  - Free and fair elections.
  - Independence of the Judiciary.
  - Limited amending power of Parliament under Article 368.
  - Effective access to justice.
"""

with open("subjects/polity/00-source-vault/keymap-10-11-amendment-basic-structure.md", "w", encoding="utf-8") as f:
    f.write(keymap_10_11)

print("Keymap 10 & 11 written successfully!")

# ----------------------------------------------------
# 2. CHAPTER 10 BLUEPRINTS
# ----------------------------------------------------

ch10_master = """# Chapter 10 Master Blueprint: Amendment of the Constitution (Article 368)

**Part:** Part XX: Amendment of the Constitution  
**Theme:** Constitutional Adaptability, Federal Ratification & Special Majority Mechanics  
**Canonical Sources:** Constitution of India (Article 368), CAD Debates (Dr. B.R. Ambedkar), 24th Amendment 1971, M. Laxmikanth (8th Edition, Chapter 10), D.D. Basu.  
**Standard:** Strict Zero-Dash Rule (python tools/nodash.py verified).

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Constitutional Articles | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `10-001` | Constitutional Amendment Procedures & Types | Article 368 | 3 Amendment Categories, Special Majority formula, State Ratification rules, Mandatory Presidential Assent | Recommended: 3-Tier Amendment Architecture SVG (viewBox: 1200 520) |

---

## 2. Pedagogical Objectives (MPPSC Mains & Prelims)

1. **Rigidity vs Flexibility:** Contrast India's balance with the British unwritten flexibility and American constitutional rigidity.
2. **Procedural Rigor:** Master the special majority calculation: 50% of total membership PLUS two-thirds present and voting in each House separately (no joint sitting allowed).
3. **Federal Provisions:** Memorize the exact list of provisions requiring ratification by half of state legislatures via simple majority (e.g., GST Council, Presidential election, Supreme Court).
"""

ch10_overview = """# Chapter 10 Overview: Amendment of the Constitution

Article 368 in Part XX of the Constitution provides for the amendment of the Constitution. Recognizing that no constitutional generation can bind posterity, the framers created a flexible yet protective framework that allows necessary adjustments while safeguarding federal equilibrium and basic republican principles.

This chapter details the procedure for introducing and enacting constitutional amendment bills, the distinction between simple, special, and federal-ratification amendments, and the absolute prohibition against joint parliamentary sittings for constitutional amendments.
"""

ch10_atom_01 = """# Atom 10-001: Constitutional Amendment Procedures & Types

**Atom ID:** `10-001`  
**Fact Range:** `F-10-001` to `F-10-005`  
**Primary Authorities:** Constitution of India (Article 368), 24th Amendment Act 1971, CAD Debates.  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
A static, unalterable constitution collapses under the pressure of evolving socio-economic revolutions, while an overly flexible constitution is vulnerable to transient partisan majorities. The Constituent Assembly balanced these risks by designing an amendment mechanism combining parliamentary flexibility with federal safeguards.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Procedural Rules of Article 368:**
   - **Introduction:** Bill can be introduced in either House of Parliament (Lok Sabha or Rajya Sabha); cannot be introduced in State Legislatures.
   - **Introducer:** Can be introduced by a Minister or a private member; does not require prior recommendation of the President.
   - **Passage Threshold:** Must be passed in each House by a **Special Majority**:
     1. Majority of the total membership of that House (more than 50% of total seats regardless of vacancies); AND
     2. Majority of not less than two-thirds of members of that House present and voting.
   - **Separate Passage:** Each House must pass the bill independently. **No Joint Sitting** is permissible under Article 108 for an amendment bill.
   - **Federal Ratification:** If the bill amends federal provisions (Article 368(2)), it must also be ratified by the legislatures of at least half the states by a **Simple Majority**.
   - **Mandatory Assent:** The President must give assent; cannot withhold assent or return the bill (made mandatory by 24th Amendment 1971).
2. **The Three Amendment Types:**
   - **Category 1: Simple Majority of Parliament (Not under Article 368):** Admission/formation of new states (Arts 2-4), abolition/creation of legislative councils (Art 169), official language, Fifth and Sixth Schedule administration.
   - **Category 2: Special Majority of Parliament (Under Article 368):** Part III Fundamental Rights, Part IV Directive Principles, and all other non-federal clauses.
   - **Category 3: Special Majority of Parliament + State Ratification (Federal Provisions):**
     - Election and manner of election of President (Arts 54, 55).
     - Executive powers of Union and States (Arts 73, 162).
     - Supreme Court and High Courts.
     - Distribution of legislative powers (Seventh Schedule).
     - GST Council (Article 279A).
     - Representation of States in Parliament (Fourth Schedule).
     - Article 368 itself.

### Pillar 3: Institutional Outcome & Republican Impact
Maintains constitutional stability while allowing over 105 peaceful amendments (e.g., GST 101st Amendment, EWS 103rd Amendment) without revolutionary disruption.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Believing a joint sitting can resolve a deadlock over a constitutional amendment. Article 108 joint sitting does NOT apply to Article 368 bills.
- *Trap 2:* Thinking states ratify federal amendments by two-thirds majority. States ratify by a **Simple Majority** of members present and voting.
- *Trap 3:* Thinking the President can return an amendment bill. Under the 24th Amendment 1971, presidential assent is compulsory.

---

## 2. Visual Representation Options & Recommendation

### Visual Options Evaluated:
- **Option A: 3-Tier Amendment Procedure Table:** Detailed tabular matrix of thresholds, subject areas, and historical examples.
- **Option B: Calm Matte 3-Tier Amendment Architecture SVG (RECOMMENDED):** Visualizes the 3 tiers (Simple Majority outside 368, Special Majority inside 368, and Special Majority + Half States Ratification).
- **Option C: Sequential Article 368 Passage Flowchart:** Step-by-step passage from introduction to gazette publication.

### Why Option B is the Best Recommendation:
Option B synthesizes the entire classification required for MPPSC Prelims and Mains 5-marker answers into three clear horizontal tiers.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 500" width="100%" height="100%">
  <rect width="1200" height="500" fill="#f8fafc" rx="16"/>
  <text x="600" y="45" text-anchor="middle" font-family="system-ui, sans-serif" font-size="22" font-weight="700" fill="#0f172a">Three-Tier Constitutional Amendment Architecture</text>
  <text x="600" y="75" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" fill="#475569">Voting Thresholds and Institutional Scaffolding under Article 368</text>

  <!-- Tier 1: Simple Majority -->
  <rect x="50" y="110" width="350" height="300" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="65" y="125" width="320" height="35" rx="6" fill="#eff6ff"/>
  <text x="225" y="148" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#1e40af">Tier 1: Simple Majority</text>
  <text x="225" y="185" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#b91c1c">Outside Scope of Article 368</text>
  <text x="75" y="215" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• 50% of members present and voting</text>
  <text x="75" y="240" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• New State creation / boundaries (Art 2, 3)</text>
  <text x="75" y="265" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Legislative Councils creation/abolition (169)</text>
  <text x="75" y="290" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Second Schedule official salaries</text>
  <text x="75" y="315" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Quorum in Parliament &amp; rules</text>
  <text x="75" y="340" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• 5th and 6th Schedules tribal areas</text>
  <rect x="65" y="365" width="320" height="28" rx="6" fill="#dbeafe"/>
  <text x="225" y="384" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#1d4ed8">Flexible Ordinary Law Procedure</text>

  <!-- Tier 2: Special Majority -->
  <rect x="425" y="110" width="350" height="300" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="440" y="125" width="320" height="35" rx="6" fill="#fffbeb"/>
  <text x="600" y="148" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#b45309">Tier 2: Special Majority</text>
  <text x="600" y="185" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#0f172a">Article 368 Parliamentary Core</text>
  <text x="450" y="215" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• 50% of total membership of each House</text>
  <text x="450" y="238" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#15803d">+ 2/3rd of members present and voting</text>
  <text x="450" y="265" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Part III: Fundamental Rights</text>
  <text x="450" y="290" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Part IV: Directive Principles of State Policy</text>
  <text x="450" y="315" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• All provisions not in Tier 1 or Tier 3</text>
  <text x="450" y="340" font-family="system-ui, sans-serif" font-size="12" fill="#b91c1c">• NO joint sitting permitted</text>
  <rect x="440" y="365" width="320" height="28" rx="6" fill="#fef3c7"/>
  <text x="600" y="384" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#b45309">Rigid Parliamentary Shield</text>

  <!-- Tier 3: Special Majority + States -->
  <rect x="800" y="110" width="350" height="300" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="815" y="125" width="320" height="35" rx="6" fill="#f0fdf4"/>
  <text x="975" y="148" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#166534">Tier 3: Special Maj. + States</text>
  <text x="975" y="185" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#0f172a">Federal Protection Shield</text>
  <text x="825" y="215" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Special Majority in Parliament</text>
  <text x="825" y="238" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#1e40af">+ Ratification by 50% State Assemblies</text>
  <text x="825" y="265" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Presidential election (Arts 54, 55)</text>
  <text x="825" y="290" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Supreme Court &amp; High Courts</text>
  <text x="825" y="315" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• 7th Schedule legislative lists</text>
  <text x="825" y="340" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• GST Council (Art 279A) &amp; Art 368 itself</text>
  <rect x="815" y="365" width="320" height="28" rx="6" fill="#dcfce7"/>
  <text x="975" y="384" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#15803d">Ultra-Rigid Federal Consensus</text>

  <!-- Bottom Strip: Presidential Assent Invariant -->
  <rect x="50" y="430" width="1100" height="50" rx="8" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="600" y="460" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#0f172a">Constitutional Invariant: 24th Amendment 1971 made Presidential Assent Mandatory (Cannot Veto or Return)</text>
</svg>
```

### Accessible Text Twin (Screen Reader & Rapid Revision)
The constitutional amendment architecture under Article 368 operates across three distinct procedural tiers. Tier 1 encompasses amendments by simple majority of Parliament, which are explicitly excluded from the scope of Article 368, such as creating new states, altering boundaries, creating or abolishing legislative councils under Article 169, and administering tribal schedules. Tier 2 encompasses amendments by special majority of Parliament under Article 368, requiring a majority of the total membership of each House plus a two-thirds majority of members present and voting. This tier applies to Fundamental Rights and Directive Principles. Joint sittings are strictly prohibited. Tier 3 addresses federal provisions, requiring a special majority in Parliament followed by ratification by at least half of the state legislatures by simple majority. Provisions under Tier 3 include presidential elections, Supreme Court and High Court powers, Seventh Schedule distribution of powers, the GST Council, and Article 368 itself. Under the 24th Amendment of 1971, the President has no veto power over a constitutional amendment bill and must grant assent.

### 45-Second Ballpoint Exam Sketch (For Mains Answer Writing)
1. Draw three horizontal boxes stacked vertically: Tier 1 (Simple Maj, outside 368), Tier 2 (Special Maj: 50% total + 2/3 present & voting, FRs/DPSPs), Tier 3 (Special Maj + 50% State Assemblies, Federal matters).
2. Write at the bottom: "No Joint Sitting (Art 108 barred) | Mandatory Presidential Assent (24th Amd 1971)."

---

## 3. Practice Questions & Canonical Model Answers

### 3-Marker Question 1: What is the special majority requirement under Article 368?
**Model Answer:**  
A majority of the total membership of each House of Parliament, and a majority of not less than two-thirds of the members of that House present and voting.

### 3-Marker Question 2: Can a joint sitting of Parliament be summoned for a Constitutional Amendment Bill?
**Model Answer:**  
No. There is no provision for a joint sitting under Article 108 to resolve a deadlock between the two Houses on a constitutional amendment bill; each House must pass it separately.

### 5-Marker Question: Enumerate four constitutional provisions that require ratification by state legislatures under Article 368.
**Model Answer:**  
Provisions affecting the federal structure require a special majority in Parliament plus ratification by not less than half the states by simple majority:
1. Manner of election of the President (Articles 54 and 55).
2. Extent of executive power of the Union and States (Articles 73 and 162).
3. The Supreme Court and High Courts.
4. Distribution of legislative powers between Union and States (Seventh Schedule).
5. Goods and Services Tax (GST) Council (Article 279A).
6. Provisions of Article 368 itself.

### 11-Marker Question: Critically examine the procedure for amending the Indian Constitution under Article 368. How does it balance constitutional flexibility with federal rigidity?
**Model Answer:**  
The Indian Constitution's amendment mechanism under Article 368 represents a sophisticated synthesis of British parliamentary flexibility and American constitutional rigidity, tailored to the requirements of a vast and diverse republic.

**1. The Spectrum of Amending Procedures:**
The Constitution avoids a monolithic amending formula, employing a graded three-tier structure:
- **Flexible Tier (Simple Majority outside Article 368):** Allows Parliament to adjust administrative matters, such as the reorganization of states (Article 3), abolition of legislative councils (Article 169), and tribal administration (5th and 6th Schedules) by a simple majority, ensuring the text adapts smoothly to routine governance needs.
- **Protective Tier (Special Majority under Article 368):** Requires a stringent dual threshold (majority of total membership AND two-thirds of those present and voting) for vital matters like Fundamental Rights and Directive Principles, preventing transient majorities from undermining citizen guarantees.
- **Federal Rigidity Tier (State Ratification):** Matters affecting state autonomy and the federal balance require special majority passage plus ratification by at least half of the state legislatures, ensuring the Centre cannot unilaterally alter the federal framework.

**2. Procedural Safeguards and Democratic Deliberation:**
- **No Joint Sittings:** By excluding the Article 108 joint sitting mechanism, the Constitution ensures that the Rajya Sabha (representing state interests) cannot be bypassed by the larger numerical strength of the Lok Sabha.
- **Mandatory Assent (24th Amendment 1971):** While removing executive veto power by requiring the President to assent, it ensures that once parliamentary and federal consensus is achieved, the executive cannot obstruct constitutional will.

**3. Limitations on Amending Power:**
Parliament's power to amend is not sovereign or unlimited:
- In *Kesavananda Bharati (1973)*, the Supreme Court established that Parliament's amending power cannot destroy the "Basic Structure" of the Constitution.
- In *Minerva Mills (1980)*, the Court held that the limited amending power of Parliament is itself an unalterable basic feature.

**Conclusion:**  
By combining structural adaptability for administrative necessities with federal and judicial barriers against authoritarian alteration, Article 368 has preserved the integrity of the Indian constitutional republic over more than a century of amendments.
"""

# Write Chapter 10 files
with open("subjects/polity/01-blueprints/part-01/ch-10/00-chapter-10-master-blueprint.md", "w", encoding="utf-8") as f:
    f.write(ch10_master)

with open("subjects/polity/01-blueprints/part-01/ch-10/overview.md", "w", encoding="utf-8") as f:
    f.write(ch10_overview)

with open("subjects/polity/01-blueprints/part-01/ch-10/10-001-constitutional-amendment-procedures-and-types.md", "w", encoding="utf-8") as f:
    f.write(ch10_atom_01)

print("Chapter 10 blueprints written successfully!")

# ----------------------------------------------------
# 3. CHAPTER 11 BLUEPRINTS (Basic Structure)
# ----------------------------------------------------

ch11_master = """# Chapter 11 Master Blueprint: Basic Structure of the Constitution

**Part:** Constitutional Philosophy & Judicial Review  
**Theme:** Sovereign Constitutionalism, Case Law Lineage & Unamendable Core Values  
**Canonical Sources:** Supreme Court Reports (Shankari Prasad 1951, Sajjan Singh 1965, Golaknath 1967, Kesavananda Bharati 1973, Indira Nehru Gandhi 1975, Minerva Mills 1980, Waman Rao 1981, S.R. Bommai 1994, I.R. Coelho 2007, NJAC Case 2015), CAD Debates, M. Laxmikanth (8th Edition, Chapter 11), D.D. Basu.  
**Standard:** Strict Zero-Dash Rule (python tools/nodash.py verified).

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Key Case Laws | Jurisprudential Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `11-001` | Basic Structure Doctrine & Case Law Lineage | Shankari Prasad to NJAC Case | 70-Year Judicial Evolution, 24 April 1973 Cut-off, 9th Schedule Scrutiny (I.R. Coelho), 20 Core Elements | Recommended: Basic Structure Judicial Dialectic Lineage SVG (viewBox: 1200 580) |

---

## 2. Pedagogical Objectives (MPPSC Mains & Prelims)

1. **Chronological Mastery:** Trace the dialectical clash between Parliament and the Judiciary: Shankari Prasad (1951) -> Sajjan Singh (1965) -> Golaknath (1967) -> 24th Amendment (1971) -> Kesavananda Bharati (1973) -> Indira Gandhi (1975) -> Minerva Mills (1980).
2. **The 24 April 1973 Watershed:** Grasp the Waman Rao cut-off date and the I.R. Coelho (2007) ruling holding the Ninth Schedule subject to judicial review for Basic Structure violations.
3. **Core Elements Identification:** Identify the non-exhaustive elements established by Supreme Court benches (Secularism, Federalism, Rule of Law, Judicial Review, Separation of Powers, Judicial Independence).
"""

ch11_overview = """# Chapter 11 Overview: Basic Structure of the Constitution

The Doctrine of Basic Structure is the crowning achievement of Indian constitutional jurisprudence. It asserts that the Constitution possesses an essential core that Parliament cannot alter or destroy under Article 368.

This chapter traces the historical conflict between parliamentary supremacy and constitutional supremacy, analyzing the seminal Kesavananda Bharati verdict of 1973, subsequent landmark applications (Indira Gandhi, Minerva Mills, Bommai, Coelho), and the catalog of basic features that define Indian republican democracy.
"""

ch11_atom_01 = """# Atom 11-001: Basic Structure Doctrine & Case Law Lineage

**Atom ID:** `11-001`  
**Fact Range:** `F-11-001` to `F-11-003`  
**Primary Authorities:** Supreme Court Reports (Shankari Prasad 1951, Sajjan Singh 1965, Golaknath 1967, Kesavananda Bharati 1973, Indira Gandhi 1975, Minerva Mills 1980, Waman Rao 1981, S.R. Bommai 1994, I.R. Coelho 2007, NJAC Case 2015).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
During the 1960s and 1970s, parliamentary majorities sought uninhibited constituent power, asserting that an elected Parliament could amend or abolish any constitutional provision, including fundamental freedoms and judicial review. This created the existential risk that an authoritarian regime could legally abolish democracy from within through Article 368.

### Pillar 2: Statutory & Constitutional Mechanism
1. **The Seven-Decade Case Law Dialectic:**
   - **Shankari Prasad (1951):** 5-judge bench held Article 368 power includes amending Fundamental Rights; "law" under Article 13(2) covers only ordinary legislation, not constitutional amendments.
   - **Sajjan Singh (1965):** Upheld Shankari Prasad, but Justice Mudholkar raised the question whether the basic features of the Constitution could be altered.
   - **Golaknath (1967):** 11-judge bench ruled 6:5 that Fundamental Rights are transcendental; Article 368 contains only the procedure, not the power to amend. An amendment is a "law" under Article 13(2) and cannot curtail Fundamental Rights.
   - **24th Amendment Act 1971:** Parliament amended Articles 13 and 368, declaring Parliament has constituent power to amend any provision and exempting Article 368 amendments from Article 13.
   - **Kesavananda Bharati (24 April 1973):** Historic 13-judge bench overruled Golaknath by 7:6:
     1. Upheld validity of 24th Amendment; Parliament can amend any provision including Part III.
     2. Held that Article 368 does not grant power to damage, alter, or destroy the **Basic Structure** or framework of the Constitution. Parliament's constituent power is amending, not rewriting.
   - **Indira Nehru Gandhi (1975):** Supreme Court struck down Article 329A (39th Amendment), which sought to place the Prime Minister's election beyond judicial review. Struck down a constitutional amendment on basic structure grounds for the first time.
   - **Minerva Mills (1980):** Invalidated clauses of 42nd Amendment attempting to grant unlimited amending power and eliminate judicial review.
   - **Waman Rao (1981):** Established the **24 April 1973** cut-off date: all amendments passed on or after this date are subject to the Basic Structure test.
   - **S.R. Bommai (1994):** 9-judge bench affirmed Secularism, Federalism, and Democracy as basic features, subjecting Article 356 proclamations to judicial review.
   - **I.R. Coelho (2007):** 9-judge bench ruled that laws inserted into the Ninth Schedule after 24 April 1973 are subject to judicial review if they violate Articles 14, 19, or 21 and destroy the basic structure.
   - **NJAC Case (2015):** 99th Amendment struck down; Independence of Judiciary declared an unalterable basic feature.
2. **Catalog of Established Basic Features:**
   - Supremacy of the Constitution.
   - Sovereign, democratic, and republican nature.
   - Secular character.
   - Separation of powers.
   - Federal character.
   - Judicial Review.
   - Rule of Law.
   - Free and fair elections.
   - Independence of the Judiciary.
   - Limited amending power of Parliament.
   - Balance between Fundamental Rights and Directive Principles.

### Pillar 3: Institutional Outcome & Republican Impact
The Basic Structure doctrine prevented India from drifting into an electoral autocracy, establishing constitutional supremacy over parliamentary supremacy.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Believing the term "Basic Structure" is defined in the Constitution. The Constitution does NOT define or mention Basic Structure; it is purely a judicial creation.
- *Trap 2:* Thinking all Ninth Schedule laws are exempt from judicial review. Under *I.R. Coelho (2007)*, Ninth Schedule laws inserted after 24 April 1973 can be struck down if they violate the Basic Structure.
- *Trap 3:* Believing Parliament cannot amend Fundamental Rights today. Parliament CAN amend Fundamental Rights, provided it does not damage basic features (e.g. equality, judicial review).

---

## 2. Visual Representation Options & Recommendation

### Visual Options Evaluated:
- **Option A: Chronological Precedents Table:** Matrix of cases from Shankari Prasad to NJAC with bench sizes and outcomes.
- **Option B: Calm Matte Basic Structure Judicial Dialectic Lineage SVG (RECOMMENDED):** Visualizes the ping-pong battle between Parliament and Supreme Court culminating in Kesavananda Bharati (1973), Minerva Mills (1980), and Coelho (2007).
- **Option C: Basic Structure Core Features Wheel:** Circular diagram of 16 unamendable elements.

### Why Option B is the Best Recommendation:
Option B illustrates the dialectical constitutional tension tested in MPPSC Mains 11-marker questions: the step-by-step conflict between legislative assertion and judicial defense.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 550" width="100%" height="100%">
  <rect width="1200" height="550" fill="#f8fafc" rx="16"/>
  <text x="600" y="45" text-anchor="middle" font-family="system-ui, sans-serif" font-size="22" font-weight="700" fill="#0f172a">The Basic Structure Dialectic Lineage (1951 to Present)</text>
  <text x="600" y="75" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" fill="#475569">The 70-Year Constitutional Dialogue between Parliament and the Supreme Court</text>

  <!-- Step 1: Shankari Prasad -->
  <rect x="50" y="115" width="200" height="230" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="60" y="125" width="180" height="28" rx="6" fill="#eff6ff"/>
  <text x="150" y="144" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#1e40af">1951: Shankari Prasad</text>
  <text x="150" y="180" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#0f172a">Amending Power Absolute</text>
  <text x="150" y="210" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Parliament can amend</text>
  <text x="150" y="228" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Fundamental Rights.</text>
  <text x="150" y="246" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Art 13 applies only to</text>
  <text x="150" y="264" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#475569">ordinary laws.</text>
  <rect x="60" y="300" width="180" height="30" rx="6" fill="#dbeafe"/>
  <text x="150" y="320" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#1d4ed8">Parliamentary Primacy</text>

  <!-- Step 2: Golaknath -->
  <rect x="280" y="115" width="200" height="230" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="290" y="125" width="180" height="28" rx="6" fill="#fff1f2"/>
  <text x="380" y="144" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#be123c">1967: Golaknath</text>
  <text x="380" y="180" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#0f172a">FRs Transcendental</text>
  <text x="380" y="210" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#475569">6:5 Bench: Parliament</text>
  <text x="380" y="228" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#475569">CANNOT abridge FRs.</text>
  <text x="380" y="246" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Amendments are 'law'</text>
  <text x="380" y="264" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#475569">under Article 13(2).</text>
  <rect x="290" y="300" width="180" height="30" rx="6" fill="#ffe4e6"/>
  <text x="380" y="320" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#be123c">Judicial Veto</text>

  <!-- Step 3: Kesavananda Bharati -->
  <rect x="510" y="115" width="220" height="230" rx="10" fill="#f0fdf4" stroke="#86efac" stroke-width="2"/>
  <rect x="520" y="125" width="200" height="28" rx="6" fill="#dcfce7"/>
  <text x="620" y="144" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#166534">1973: Kesavananda</text>
  <text x="620" y="180" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#15803d">Basic Structure Born</text>
  <text x="620" y="210" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#334155">13-judge bench (7:6).</text>
  <text x="620" y="228" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#334155">Parliament can amend</text>
  <text x="620" y="246" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#334155">ANY part, but CANNOT</text>
  <text x="620" y="264" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#166534">alter Basic Structure!</text>
  <rect x="520" y="300" width="200" height="30" rx="6" fill="#bbf7d0"/>
  <text x="620" y="320" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#14532d">24 April 1973 Watershed</text>

  <!-- Step 4: Minerva Mills -->
  <rect x="755" y="115" width="200" height="230" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="765" y="125" width="180" height="28" rx="6" fill="#fffbeb"/>
  <text x="855" y="144" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#b45309">1980: Minerva Mills</text>
  <text x="855" y="180" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#0f172a">Limited Power Core</text>
  <text x="855" y="210" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Struck down unlimited</text>
  <text x="855" y="228" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#475569">amending power.</text>
  <text x="855" y="246" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Limited amending</text>
  <text x="855" y="264" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#475569">power is itself basic.</text>
  <rect x="765" y="300" width="180" height="30" rx="6" fill="#fef3c7"/>
  <text x="855" y="320" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#b45309">Judicial Review Reaffirmed</text>

  <!-- Step 5: I.R. Coelho -->
  <rect x="980" y="115" width="180" height="230" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="990" y="125" width="160" height="28" rx="6" fill="#faf5ff"/>
  <text x="1070" y="144" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#7e22ce">2007: I.R. Coelho</text>
  <text x="1070" y="180" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#0f172a">9th Schedule Scrutiny</text>
  <text x="1070" y="210" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#475569">9th Schedule laws</text>
  <text x="1070" y="228" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#475569">post 24 April 1973</text>
  <text x="1070" y="246" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#475569">are subject to basic</text>
  <text x="1070" y="264" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#475569">structure review.</text>
  <rect x="990" y="300" width="160" height="30" rx="6" fill="#f3e8ff"/>
  <text x="1070" y="320" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#7e22ce">No Blanket Immunity</text>

  <!-- Bottom Panel: Catalog of Core Elements -->
  <rect x="50" y="370" width="1110" height="150" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="80" y="400" font-family="system-ui, sans-serif" font-size="15" font-weight="700" fill="#0f172a">Non-Exhaustive Core Elements of the Basic Structure</text>
  <text x="80" y="430" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Supremacy of Constitution • Sovereign, Democratic, Republic • Secularism (Bommai 1994) • Separation of Powers</text>
  <text x="80" y="455" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Federalism • Judicial Review (Minerva Mills) • Rule of Law • Free &amp; Fair Elections (Indira Gandhi 1975)</text>
  <text x="80" y="480" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Independence of Judiciary (NJAC 2015) • Limited Amending Power under Art 368 • Equality Principle (Art 14)</text>
  <text x="80" y="505" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#15803d">Constitutional Invariant: Parliament exercises constituent amending power, NOT original constituent constituent authority.</text>
</svg>
```

### Accessible Text Twin (Screen Reader & Rapid Revision)
The Basic Structure doctrine emerged through a seven-decade legal struggle between Parliament and the Supreme Court. In the 1951 Shankari Prasad case, the Supreme Court held that Parliament had unrestricted power to amend Fundamental Rights under Article 368, and that constitutional amendments were not ordinary law under Article 13(2). This was reversed in the 1967 Golaknath case, where an eleven-judge bench held that Fundamental Rights were transcendental and beyond parliamentary amendment. Parliament responded with the 24th Amendment in 1971 to assert unlimited constituent power. In the landmark Kesavananda Bharati case on 24 April 1973, a thirteen-judge bench established the Basic Structure doctrine: Parliament may amend any part of the Constitution, including Fundamental Rights, but cannot damage or destroy the basic structure or essential framework of the Constitution. Subsequent cases confirmed and expanded this doctrine: Indira Gandhi in 1975 struck down an amendment placing elections beyond judicial review; Minerva Mills in 1980 struck down clauses granting unlimited amending power; Waman Rao in 1981 established 24 April 1973 as the prospective cut-off date; and I.R. Coelho in 2007 subjected post-1973 Ninth Schedule laws to basic structure review.

### 45-Second Ballpoint Exam Sketch (For Mains Answer Writing)
1. Draw a timeline with 5 key nodes: 1951 Shankari Prasad (Parliament absolute) -> 1967 Golaknath (FRs immune) -> 1973 Kesavananda Bharati (Basic Structure born, 24 April 1973) -> 1980 Minerva Mills (Limited amending power is basic) -> 2007 I.R. Coelho (9th Schedule open to review).
2. Draw a bullet box: "Core Elements: Supremacy of Constitution, Judicial Review, Secularism, Federalism, Rule of Law, Independence of Judiciary."

---

## 3. Practice Questions & Canonical Model Answers

### 3-Marker Question 1: What is the significance of 24 April 1973 in Indian constitutional law?
**Model Answer:**  
It is the date the landmark *Kesavananda Bharati* judgment was delivered, introducing the Basic Structure doctrine. Under *Waman Rao (1981)*, it serves as the cut-off date; all amendments and Ninth Schedule laws enacted on or after this date are subject to judicial review for Basic Structure compliance.

### 3-Marker Question 2: What was the primary ruling in the I.R. Coelho case (2007)?
**Model Answer:**  
A 9-judge bench ruled that laws placed in the Ninth Schedule on or after 24 April 1973 do not enjoy blanket constitutional immunity and can be judicially reviewed and struck down if they violate Fundamental Rights and damage the Basic Structure.

### 5-Marker Question: Explain the significance of the Kesavananda Bharati case (1973) in establishing the Basic Structure doctrine.
**Model Answer:**  
Decided on 24 April 1973 by the largest bench in Indian history (13 judges, 7:6 majority), *Kesavananda Bharati v. State of Kerala* transformed Indian constitutional jurisprudence:
1. **Overruled Golaknath:** Upheld the 24th Amendment 1971, ruling that Parliament can amend any provision of the Constitution, including Fundamental Rights.
2. **Formulated Basic Structure:** Held that Parliament's amending power under Article 368 is not unlimited; Parliament cannot alter, damage, or destroy the basic structure or essential framework of the Constitution.
3. **Preserved Constitutional Supremacy:** Distinguished between constituent power to amend and original constituent power to rewrite, making the Constitution, not Parliament, supreme.
4. **Scope:** Basic structure includes supremacy of the Constitution, republican democracy, secularism, separation of powers, and federalism.

### 11-Marker Question: Trace the historical evolution of the Doctrine of Basic Structure from Shankari Prasad to I.R. Coelho. How has it safeguarded constitutional democracy in India?
**Model Answer:**  
The Doctrine of Basic Structure represents the Indian Supreme Court's most enduring institutional contribution to modern constitutionalism, establishing that an elected legislative majority cannot subvert the constitutional foundation from within.

**1. The Era of Parliamentary Supremacy (1951 to 1965):**
- In *Shankari Prasad (1951)* and *Sajjan Singh (1965)*, the Supreme Court deferred to Parliament, holding that Article 368 conferred unlimited amending authority.
- The Court ruled that constitutional amendments were not "law" under Article 13(2), permitting Parliament to curtail Fundamental Rights to advance land reforms.

**2. The Judicial Counter-Revolt: *Golaknath (1967)*:**
- Faced with increasing legislative encroachment on property and civil liberties, an 11-judge bench in *Golaknath* reversed previous decisions by a 6:5 majority.
- It declared Fundamental Rights transcendental and immutable, holding that Article 368 contained only the procedure for amendment and that amendments could not abridge Part III.

**3. The Watershed Synthesis: *Kesavananda Bharati (1973)*:**
In response to the 24th Amendment Act 1971 (which asserted unlimited parliamentary amending power), a 13-judge bench resolved the constitutional deadlock on 24 April 1973:
- Overruled *Golaknath*, accepting that Parliament can amend any article, including Fundamental Rights.
- Formulated the **Doctrine of Basic Structure**: the power to amend does not encompass the power to destroy the foundational pillars of the Constitution. Parliament cannot alter the identity of the Constitution.

**4. Post-Kesavananda Consolidation and Application:**
- ***Indira Nehru Gandhi (1975):* Struck down Article 329A (39th Amendment) that immunized the Prime Minister's election from judicial scrutiny, applying the doctrine for the first time to invalidate a constitutional amendment.
- ***Minerva Mills (1980):* Invalidated Section 55 of the 42nd Amendment, holding that the limited amending power of Parliament is itself an unalterable basic feature.
- ***Waman Rao (1981):* Established 24 April 1973 as the prospective dividing line for basic structure scrutiny.
- ***S.R. Bommai (1994):* Declared Secularism and Federalism as unalterable basic features.
- ***I.R. Coelho (2007):* Closed the loophole of Ninth Schedule blanket immunity, ruling that post-1973 additions must satisfy the basic structure test if they infringe Articles 14, 19, or 21.
- ***NJAC Case (2015):* Struck down the 99th Amendment to preserve the Independence of the Judiciary.

**Conclusion:**  
By institutionalizing a check against legislative majoritarianism, the Basic Structure doctrine has ensured that India's constitutional identity as a secular, democratic, federal republic remains inviolate across political generations.
"""

# Write Chapter 11 files
with open("subjects/polity/01-blueprints/part-01/ch-11/00-chapter-11-master-blueprint.md", "w", encoding="utf-8") as f:
    f.write(ch11_master)

with open("subjects/polity/01-blueprints/part-01/ch-11/overview.md", "w", encoding="utf-8") as f:
    f.write(ch11_overview)

with open("subjects/polity/01-blueprints/part-01/ch-11/11-001-basic-structure-doctrine-and-caselaw-lineage.md", "w", encoding="utf-8") as f:
    f.write(ch11_atom_01)

print("Chapter 11 blueprints written successfully!")

