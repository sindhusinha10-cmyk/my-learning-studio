"""
Script to generate Phase 4 Master Blueprints and Atom Blueprints.
Enforces strict Zero-Dash rule, calm matte editorial styling, 4-pillar scaffold, triple visuals.
"""

import os

for ch in ["ch-17", "ch-18", "ch-19", "ch-20", "ch-21", "ch-22"]:
    os.makedirs(f"subjects/polity/01-blueprints/part-02-union-government/{ch}", exist_ok=True)


# ----------------------------------------------------
# 1. CHAPTER 17: PRESIDENT OF INDIA
# ----------------------------------------------------

ch17_master = """# Chapter 17 Master Blueprint: President of India (Articles 52 to 62, 72, 123)

**Part:** Part V: The Union (Chapter I: The Executive)  
**Theme:** Constitutional Head of State, Electoral Quota, Veto Powers & Clemency  
**Canonical Sources:** Constitution of India (Articles 52 to 62, 72, 111, 123), CAD Debates (Dr. B.R. Ambedkar), Supreme Court Reports (Ram Jawaya Kapur 1955, Shamsher Singh 1974, Maru Ram 1980, DC Wadhwa 1987, Kehar Singh 1989, Epuru Sudhakar 2006), M. Laxmikanth (8th Edition, Chapter 17), D.D. Basu.  
**Standard:** Strict Zero-Dash Rule (python tools/nodash.py verified).

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Articles | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `17-001` | Presidential Election, Veto & Extraordinary Powers | Articles 52 to 62, 72, 123 | Electoral College formula, Impeachment (Art 61), 3 Veto types (Pocket veto Zail Singh 1986), Article 123 Ordinance rules (DC Wadhwa), Article 72 Pardoning power | Recommended: Presidential Powers & Veto Decision Matrix SVG (viewBox: 1200 650) |

---

## 2. Pedagogical Objectives (MPPSC Mains & Prelims)

1. **Electoral Arithmetic:** Master the exact 1971 census formula for MLA and MP vote values and the (Total Votes / 2) + 1 quota calculation.
2. **Impeachment Asymmetry:** Understand why nominated MPs participate in removal though excluded from election, while elected MLAs vote in election but are excluded from impeachment.
3. **Executive Powers Boundaries:** Trace the transformation of Article 74 under the 42nd and 44th Amendments (*Shamsher Singh 1974*), and analyze ordinance re-promulgation limits under *DC Wadhwa (1987)* and *Krishna Kumar Singh (2017)*.
"""

ch17_overview = """# Chapter 17 Overview: President of India

The President of India is the Head of State, the first citizen of the Republic, and the supreme commander of the defense forces. India adopted a parliamentary executive where the President is the nominal (de jure) executive, while real (de facto) executive authority is exercised by the Prime Minister and Council of Ministers.

This chapter explores the unique proportional representation election formula designed to maintain federal parity, the grounds and quasi-judicial procedure for impeachment, the three types of veto powers, the constitutional limits on emergency ordinances under Article 123, and the scope of judicial review over executive clemency under Article 72.
"""

ch17_atom_01 = """# Atom 17-001: Presidential Election, Veto & Extraordinary Powers

**Atom ID:** `17-001`  
**Fact Range:** `F-17-001` to `F-17-011`  
**Primary Authorities:** Constitution of India (Articles 52 to 62, 72, 111, 123), CAD Debates, Supreme Court Reports (Shamsher Singh 1974, DC Wadhwa 1987, Kehar Singh 1989, Epuru Sudhakar 2006).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
The Constituent Assembly rejected direct universal adult election for the President to avoid creating a competing power center against the Prime Minister and cabinet, choosing an indirect federal electoral college that reflects national consensus while maintaining parliamentary accountability.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Electoral College Composition (Article 54):**
   - Elected members of Lok Sabha and Rajya Sabha.
   - Elected members of State Legislative Assemblies (Vidhan Sabhas).
   - Elected members of UT Assemblies (Delhi, Puducherry, J&K).
   - *Excluded:* Nominated members and all State Legislative Council members.
2. **Vote Value Formula & Electoral Quota (Article 55):**
   - Value of MLA Vote = [State Population (1971 census)] / [Elected MLAs * 1000].
   - Value of MP Vote = [Total Value of Votes of all elected MLAs of all States] / [Total elected MPs of Lok Sabha and Rajya Sabha].
   - Electoral Quota = [Total valid votes polled / 2] + 1.
3. **Impeachment Mechanism (Article 61):**
   - Ground: "Violation of the Constitution" (undefined).
   - 14 days notice signed by at least 1/4th members of initiating House.
   - Passed by two-thirds (2/3rd) of **TOTAL MEMBERSHIP** in each House separately.
   - Nominated MPs participate; State MLAs do not participate.
4. **Veto Powers over Ordinary Bills (Article 111):**
   - *Absolute Veto:* Withholding assent terminates bill.
   - *Suspensive Veto:* Sent back for reconsideration; overridden by simple majority; no suspensive veto on Money Bills.
   - *Pocket Veto:* Keeping bill pending indefinitely (used by Zail Singh 1986 on Postal Bill). No veto on Constitutional Amendments (24th Amendment 1971).
5. **Ordinance Power (Article 123):**
   - Only when Parliament is in recess; co-extensive with legislative power; maximum life 6 months and 6 weeks.
   - *DC Wadhwa (1987):* Re-promulgating ordinances without placing before legislature is unconstitutional.
6. **Pardoning Power (Article 72):**
   - Covers court-martial and death sentences (Pardon, Commutation, Remission, Respite, Reprieve).
   - Exercised on binding advice of Cabinet (*Maru Ram 1980*); subject to limited judicial review for arbitrariness (*Epuru Sudhakar 2006*).

### Pillar 3: Institutional Outcome & Republican Impact
Ensures the President remains an impartial constitutional umpire and symbol of the nation, wielding reserve powers during hung parliaments while deferring to cabinet governance during normal times.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Confusing election voters with impeachment voters. Nominated MPs vote in impeachment but not in election; elected MLAs vote in election but not in impeachment.
- *Trap 2:* Thinking the President has a qualified veto like the US President. The Indian President has no qualified veto (which requires a higher majority to override).
- *Trap 3:* Believing the President exercises pardoning power in personal discretion. Clemency is exercised strictly on the advice of the Union Cabinet.

---

## 2. Visual Representation Options & Recommendation

### Visual Options Evaluated:
- **Option A: Presidential Powers Matrix Table:** Compares Executive, Legislative, Financial, and Judicial powers.
- **Option B: Calm Matte Presidential Powers & Veto Decision Matrix SVG (RECOMMENDED):** Visualizes Electoral College vs Impeachment contrast, the 3 Veto pathways, and the Article 123 ordinance timeline.
- **Option C: Clemenecy Instruments Wheel:** Radial diagram of Pardon, Commutation, Remission, Respite, Reprieve.

### Why Option B is the Best Recommendation:
Option B synthesizes the three most heavily tested examination mechanisms (election vs removal asymmetry, veto branches, and ordinance constraints) into one integrated visual.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 550" width="100%" height="100%">
  <rect width="1200" height="550" fill="#f8fafc" rx="16"/>
  <text x="600" y="45" text-anchor="middle" font-family="system-ui, sans-serif" font-size="22" font-weight="700" fill="#0f172a">President of India: Constitutional Authority &amp; Legislative Powers</text>
  <text x="600" y="75" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" fill="#475569">Electoral Balance, Article 111 Veto Scaffolding &amp; Article 123 Ordinance Limitations</text>

  <!-- Left: Election vs Impeachment Asymmetry -->
  <rect x="50" y="110" width="530" height="300" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="70" y="125" width="490" height="35" rx="6" fill="#eff6ff"/>
  <text x="315" y="148" text-anchor="middle" font-family="system-ui, sans-serif" font-size="15" font-weight="700" fill="#1e40af">Electoral College (Art 54) vs Impeachment (Art 61)</text>

  <rect x="70" y="175" width="230" height="150" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>
  <text x="185" y="200" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#0f172a">Election Voters (Art 54)</text>
  <text x="85" y="225" font-family="system-ui, sans-serif" font-size="11" fill="#15803d">• Elected MPs of Lok Sabha &amp; RS</text>
  <text x="85" y="245" font-family="system-ui, sans-serif" font-size="11" fill="#15803d">• Elected MLAs of States</text>
  <text x="85" y="265" font-family="system-ui, sans-serif" font-size="11" fill="#15803d">• Elected MLAs of Delhi/Puducherry</text>
  <text x="85" y="295" font-family="system-ui, sans-serif" font-size="11" fill="#b91c1c">x Nominated MPs excluded</text>
  <text x="85" y="315" font-family="system-ui, sans-serif" font-size="11" fill="#b91c1c">x All MLCs excluded</text>

  <rect x="330" y="175" width="230" height="150" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>
  <text x="445" y="200" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#0f172a">Impeachment Voters (Art 61)</text>
  <text x="345" y="225" font-family="system-ui, sans-serif" font-size="11" fill="#15803d">• Elected MPs of Lok Sabha &amp; RS</text>
  <text x="345" y="245" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1e40af">• Nominated MPs participate!</text>
  <text x="345" y="275" font-family="system-ui, sans-serif" font-size="11" fill="#b91c1c">x State MLAs DO NOT vote</text>
  <text x="345" y="295" font-family="system-ui, sans-serif" font-size="11" fill="#b91c1c">x UT MLAs DO NOT vote</text>
  <text x="345" y="315" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Threshold: 2/3rd of TOTAL seats</text>

  <rect x="70" y="340" width="490" height="55" rx="6" fill="#dbeafe"/>
  <text x="315" y="362" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1e40af">Electoral Quota Formula (Article 55)</text>
  <text x="315" y="382" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#1e293b">Quota = [Total Valid Votes Polled / 2] + 1 | Proportional Representation via STV</text>

  <!-- Right: Veto Powers & Ordinance -->
  <rect x="620" y="110" width="530" height="300" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="640" y="125" width="490" height="35" rx="6" fill="#f0fdf4"/>
  <text x="885" y="148" text-anchor="middle" font-family="system-ui, sans-serif" font-size="15" font-weight="700" fill="#166534">Article 111 Veto &amp; Article 123 Ordinance Rules</text>

  <!-- Veto Types -->
  <rect x="640" y="175" width="490" height="120" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>
  <text x="660" y="198" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#0f172a">Three Veto Powers (Article 111):</text>
  <text x="660" y="222" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Absolute Veto: Withhold assent completely (private bills / cabinet change).</text>
  <text x="660" y="244" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Suspensive Veto: Return for reconsideration; simple majority overrides it.</text>
  <text x="660" y="266" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Pocket Veto: No action taken; no constitutional time limit (Zail Singh 1986).</text>
  <text x="660" y="286" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#b91c1c">Note: No suspensive veto on Money Bills; Zero veto on Art 368 bills.</text>

  <!-- Ordinance Rules -->
  <rect x="640" y="310" width="490" height="85" rx="8" fill="#fffbeb" stroke="#fde68a"/>
  <text x="660" y="335" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#b45309">Article 123 Ordinance Safeguards:</text>
  <text x="660" y="358" font-family="system-ui, sans-serif" font-size="12" fill="#334155">Only during recess of either House. Co-extensive with statutory law.</text>
  <text x="660" y="378" font-family="system-ui, sans-serif" font-size="12" fill="#334155">Max lifespan: 6 months + 6 weeks. Re-promulgation is unconstitutional (DC Wadhwa).</text>

  <!-- Bottom Panel: Article 72 Clemency -->
  <rect x="50" y="430" width="1100" height="90" rx="10" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="80" y="460" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#0f172a">Article 72 Clemency Powers: Pardon, Commutation, Remission, Respite, Reprieve</text>
  <text x="80" y="485" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Covers court-martial and death sentences. Exercised on binding advice of Union Cabinet (Maru Ram 1980).</text>
  <text x="80" y="505" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Limited judicial review permitted for mala fides, arbitrariness, or extraneous grounds (Epuru Sudhakar 2006).</text>
</svg>
```

### Accessible Text Twin (Screen Reader & Rapid Revision)
The constitutional authority of the President of India is characterized by precise electoral mathematics and legislative limitations. Under Article 54, the President is elected by an electoral college consisting of elected members of both Houses of Parliament and elected members of State and Union Territory Legislative Assemblies, strictly excluding nominated members and all members of Legislative Councils. In contrast, under Article 61, impeachment requires a two-thirds majority of the total membership of each House of Parliament, in which nominated MPs participate, while State MLAs are excluded. Under Article 111, the President exercises three forms of veto: Absolute Veto, Suspensive Veto (which Parliament can override by simple majority), and Pocket Veto (where a bill is kept pending indefinitely, as exercised in 1986 by President Zail Singh). The President possesses no suspensive veto over Money Bills, and must grant assent to Constitutional Amendment Bills under the 24th Amendment. Under Article 123, ordinances can be promulgated only when Parliament is in recess, with a maximum lifespan of six months and six weeks. In DC Wadhwa (1987), the Supreme Court ruled that mechanical re-promulgation of ordinances without legislative approval is a fraud on the Constitution. Finally, Article 72 empowers the President to grant clemency on the binding advice of the Cabinet, subject to limited judicial review under the Epuru Sudhakar precedent.

### 45-Second Ballpoint Exam Sketch (For Mains Answer Writing)
1. Draw two boxes side-by-side: Left: "Electoral College (Art 54) = Elected MPs + Elected MLAs (No Nominated, No MLCs)". Right: "Impeachment (Art 61) = 2/3 Total Membership (Nominated MPs vote, State MLAs DO NOT vote)".
2. Below draw a 3-way arrow: "Veto (Art 111) -> Absolute | Suspensive (Overridden by Simple Maj) | Pocket (No time limit)".
3. Draw a footer box: "Art 123 Ordinance: 6 mo + 6 weeks (DC Wadhwa ban on re-promulgation)."

---

## 3. Practice Questions & Canonical Model Answers

### 3-Marker Question 1: How is the Electoral Quota calculated in the Presidential election?
**Model Answer:**  
Electoral Quota = [Total number of valid votes polled / (1 + 1)] + 1 = [Total valid votes / 2] + 1. A candidate must secure this quota to be declared elected.

### 3-Marker Question 2: What is the maximum lifespan of an ordinance issued under Article 123?
**Model Answer:**  
Six months and six weeks (maximum six months between two parliamentary sessions plus six weeks from the date Parliament reassembles).

### 5-Marker Question: Compare the pardoning power of the President under Article 72 with that of the Governor under Article 161.
**Model Answer:**  
1. **Court-Martial Sentences:** The President can pardon sentences inflicted by a Court Martial (military court). The Governor has no power to pardon court-martial sentences.
2. **Death Sentence:** The President can pardon, remit, or commute a death sentence. The Governor CANNOT grant a full pardon for a death sentence (though the Governor can suspend, remit, or commute death sentences).
3. **Territorial and Subject Jurisdiction:** The President grants clemency for offences against Union laws; the Governor grants clemency for offences against State laws.

### 11-Marker Question: "The President of India reigns, but does not rule." Critically examine the constitutional position and discretionary powers of the President of India in light of constitutional amendments and judicial rulings.
**Model Answer:**  
Dr. B.R. Ambedkar stated in the Constituent Assembly that the President of India occupies the same position as the British Crown in the English Constitution: the Head of the State, but not of the Executive, representing the nation but not ruling the nation.

**1. The Textual and Statutory Mandate (Article 74):**
- **Original Text:** Provided that there shall be a Council of Ministers with the Prime Minister at the head to "aid and advise" the President.
- **42nd Amendment Act 1976:** Substituted the wording to make the advice of the Council of Ministers absolute and unconditionally binding on the President.
- **44th Amendment Act 1978:** Introduced a democratic safeguard by adding a proviso: the President may require the Council of Ministers to reconsider its advice once. However, the President is bound to accept the advice tendered after such reconsideration.
- **Judicial Confirmation:** In *Ram Jawaya Kapur (1955)* and the landmark 7-judge bench ruling in *Shamsher Singh v. State of Punjab (1974)*, the Supreme Court held that the President is a constitutional head who must act on cabinet advice in all functions, except in narrow reserve spheres.

**2. Situational and Reserve Discretion of the President:**
While the Constitution does not explicitly grant personal discretion, the President exercises situational discretion in vital political contingencies:
1. **Appointment of Prime Minister:** When no single party or pre-poll alliance secures a clear majority in the Lok Sabha (hung parliament), or upon the sudden death of an incumbent Prime Minister when no recognized successor exists.
2. **Dismissal of Council of Ministers:** When the Ministry loses the confidence of the Lok Sabha and refuses to resign.
3. **Dissolution of Lok Sabha:** When the Council of Ministers has lost its majority and no alternative government can be formed.
4. **Suspensive and Pocket Veto:** Returning non-money bills for reconsideration, or keeping controversial bills pending (e.g. President Zail Singh's pocket veto on the Postal Bill 1986).

**Conclusion:**  
The President is neither an autocrat nor a mere rubber stamp. The office functions as the supreme constitutional brake and impartial guardian of the Republic, ensuring that government functions strictly in accordance with constitutional principles.
"""

with open("subjects/polity/01-blueprints/part-02-union-government/ch-17/00-president-master-blueprint.md", "w", encoding="utf-8") as f:
    f.write(ch17_master)
with open("subjects/polity/01-blueprints/part-02-union-government/ch-17/overview.md", "w", encoding="utf-8") as f:
    f.write(ch17_overview)
with open("subjects/polity/01-blueprints/part-02-union-government/ch-17/17-001-presidential-election-and-powers.md", "w", encoding="utf-8") as f:
    f.write(ch17_atom_01)

print("Chapter 17 blueprints written successfully!")

# ----------------------------------------------------
# 2. CHAPTER 18: VICE-PRESIDENT OF INDIA
# ----------------------------------------------------

ch18_master = """# Chapter 18 Master Blueprint: Vice-President of India (Articles 63 to 71)

**Part:** Part V: The Union (Chapter I: The Executive)  
**Theme:** Second Constitutional Office, Ex-Officio Rajya Sabha Chairmanship & Acting Presidency  
**Canonical Sources:** Constitution of India (Articles 63 to 71), CAD Debates, M. Laxmikanth (8th Edition, Chapter 18), D.D. Basu.  
**Standard:** Strict Zero-Dash Rule (python tools/nodash.py verified).

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Articles | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `18-001` | Vice-Presidential Mechanisms & Dual Functions | Articles 63 to 71 | Electoral College (all MPs), Ex-officio Chairman role, Effective Majority removal, Article 71 election disputes | Recommended: Vice-President Dual-Role Swimlane SVG (viewBox: 1000 500) |

---

## 2. Pedagogical Objectives (MPPSC Mains & Prelims)

1. **Electoral Comparison:** Contrast Vice-Presidential Electoral College (all MPs, no MLAs) with Presidential Electoral College.
2. **Dual-Hat Functional Mechanics:** Understand how the Vice-President draws salary as Chairman of Rajya Sabha and ceases legislative duties when acting as President under Article 65.
3. **Removal Precision:** Grasp the Effective Majority resolution in Rajya Sabha agreed to by Lok Sabha simple majority.
"""

ch18_overview = """# Chapter 18 Overview: Vice-President of India

The Vice-President of India occupies the second-highest constitutional office in the country, modeled on the Vice-President of the United States. However, unlike the US counterpart who succeeds to the presidency for the unexpired term upon a vacancy, the Indian Vice-President acts as President only until a new President is elected, with a constitutional maximum of six months.

This chapter covers the election, qualifications, removal procedure, ex-officio chairmanship of the Rajya Sabha, and the resolution of election disputes exclusively by the Supreme Court under Article 71.
"""

ch18_atom_01 = """# Atom 18-001: Vice-Presidential Mechanisms & Dual Functions

**Atom ID:** `18-001`  
**Fact Range:** `F-18-001` to `F-18-006`  
**Primary Authorities:** Constitution of India (Articles 63 to 71), CAD Debates, Supreme Court Reports.  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
To maintain continuous continuity of the executive in the event of sudden vacancy (death, resignation, removal) and provide an impartial, non-party presiding officer for the Council of States (Rajya Sabha), the Constituent Assembly created the dual-capacity office of the Vice-President.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Article 63 & 64: Office and Ex-Officio Chairmanship:**
   - Declares there shall be a Vice-President of India.
   - Vice-President is ex-officio Chairman of the Council of States (Rajya Sabha). Draws salary as Chairman (Second Schedule), not as Vice-President.
2. **Article 65: Acting as President:**
   - In vacancy caused by death, resignation, removal, acts as President until new President is elected (maximum 6 months).
   - During this period, receives presidential salary and emoluments, and does NOT perform duties of Chairman of Rajya Sabha (Deputy Chairman presides).
3. **Article 66: Election Mechanics:**
   - Electoral College: Members of BOTH Houses of Parliament (both elected and nominated).
   - *Contrast with President:* State MLAs do NOT participate; nominated MPs DO participate.
   - Proportional representation by single transferable vote, secret ballot.
   - Qualifications: Citizen of India, 35 years old, qualified for election to Rajya Sabha, no office of profit. Proposers: 20, Seconders: 20, Security deposit: Rs 15,000.
4. **Article 67: Removal Procedure:**
   - Initiated ONLY in the Rajya Sabha with 14 days advance notice.
   - Passed by an **Effective Majority** (majority of all the then members) of the Rajya Sabha, and agreed to by the Lok Sabha by a **Simple Majority**.
   - No grounds for removal specified in Constitution.
5. **Article 71: Election Disputes:**
   - Enquired into and decided exclusively by the **Supreme Court of India**, whose decision is final.

### Pillar 3: Institutional Outcome & Republican Impact
Maintains executive continuity and legislative dignity in the Upper House without partisan friction.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Believing MLAs vote for Vice-President. MLAs have NO vote in Vice-President election.
- *Trap 2:* Thinking the Vice-President succeeds to the presidency for the full remaining term like in the USA. In India, the Vice-President acts as President for a maximum of 6 months until a fresh election is held.
- *Trap 3:* Confusing the removal majority. Removal requires an Effective Majority in Rajya Sabha, but only a Simple Majority in Lok Sabha.

---

## 2. Visual Representation Options & Recommendation

### Visual Options Evaluated:
- **Option A: President vs Vice-President Matrix:** Tabulates election, tenure, removal, and qualifications.
- **Option B: Calm Matte Vice-President Dual-Role Swimlane SVG (RECOMMENDED):** Visualizes the Vice-President's split responsibilities: Ex-Officio Chairman of Rajya Sabha vs Acting President under Article 65.
- **Option C: Removal Threshold Process Diagram:** Step-by-step passage through Rajya Sabha effective majority and Lok Sabha agreement.

### Why Option B is the Best Recommendation:
Option B highlights the dual constitutional personality of the office, which is the foundational conceptual question asked in PSC examinations.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 420" width="100%" height="100%">
  <rect width="1000" height="420" fill="#f8fafc" rx="14"/>
  <text x="500" y="45" text-anchor="middle" font-family="system-ui, sans-serif" font-size="20" font-weight="700" fill="#0f172a">Vice-President of India: Dual Constitutional Personality</text>
  <text x="500" y="70" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" fill="#475569">Articles 63 to 71: Normal Legislative Function vs Emergency Executive Transition</text>

  <!-- Left: Normal Role -->
  <rect x="50" y="100" width="420" height="230" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="65" y="115" width="390" height="32" rx="6" fill="#eff6ff"/>
  <text x="260" y="136" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#1e40af">Normal Mode: Ex-Officio Chairman</text>
  <text x="75" y="175" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Presides over the Council of States (Rajya Sabha)</text>
  <text x="75" y="200" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Draws salary under Second Schedule as RS Chairman</text>
  <text x="75" y="225" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Maintains order, interprets rules, exercises casting vote</text>
  <text x="75" y="250" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Does not vote in first instance; votes only in a tie</text>
  <rect x="65" y="280" width="390" height="35" rx="6" fill="#dbeafe"/>
  <text x="260" y="302" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#1d4ed8">Article 64: Legislative Capacity</text>

  <!-- Right: Acting President Role -->
  <rect x="530" y="100" width="420" height="230" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="545" y="115" width="390" height="32" rx="6" fill="#f0fdf4"/>
  <text x="740" y="136" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#166534">Emergency Mode: Acting President</text>
  <text x="555" y="175" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Acts upon Presidential death, resignation, or removal</text>
  <text x="555" y="200" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Maximum period: 6 months (election must be held)</text>
  <text x="555" y="225" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Receives Presidential salary, allowances, and perks</text>
  <text x="555" y="250" font-family="system-ui, sans-serif" font-size="12" fill="#b91c1c">• Ceases to preside over Rajya Sabha (Deputy Chair acts)</text>
  <rect x="545" y="280" width="390" height="35" rx="6" fill="#dcfce7"/>
  <text x="740" y="302" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#15803d">Article 65: Executive Capacity</text>

  <!-- Bottom: Removal and Election Invariants -->
  <rect x="50" y="350" width="900" height="50" rx="8" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="500" y="380" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#0f172a">Electoral College: All MPs (Elected + Nominated) | Removal: RS Effective Majority + LS Simple Majority</text>
</svg>
```

### Accessible Text Twin (Screen Reader & Rapid Revision)
The Vice-President of India operates under a dual constitutional mandate. Under normal circumstances, governed by Article 64, the Vice-President functions as the ex-officio Chairman of the Rajya Sabha, presiding over its proceedings, drawing remuneration under the Second Schedule as Chairman, and possessing only a casting vote in the event of an equality of votes. Under emergency circumstances governed by Article 65, when a vacancy occurs in the office of the President due to death, resignation, or removal, the Vice-President acts as President for a maximum period of six months until a new President is elected. During this period, the Vice-President enjoys all presidential powers and emoluments, while the Deputy Chairman presides over the Rajya Sabha. The Vice-President is elected by an electoral college consisting of all members of Parliament (both elected and nominated), excluding State MLAs, and can be removed by an Effective Majority in the Rajya Sabha agreed to by a Simple Majority in the Lok Sabha under Article 67.

### 45-Second Ballpoint Exam Sketch (For Mains Answer Writing)
1. Draw a central box labeled "Vice-President (Art 63)".
2. Draw two arrows: Left Arrow: "Normal: Ex-Officio Chairman RS (Art 64), Draws RS salary, Casting vote only". Right Arrow: "Vacancy: Acting President (Art 65), Max 6 months, Draws President salary, Deputy Chair presides RS".
3. Add a footer note: "Elected by ALL MPs (no MLAs). Removed by RS Effective Maj + LS Simple Maj."

---

## 3. Practice Questions & Canonical Model Answers

### 3-Marker Question 1: What constitutes the Electoral College for the election of the Vice-President?
**Model Answer:**  
Under Article 66, the Electoral College consists of members of both Houses of Parliament (both elected and nominated members). Members of State Legislative Assemblies do not participate.

### 3-Marker Question 2: Explain the removal procedure of the Vice-President under Article 67.
**Model Answer:**  
The Vice-President can be removed by a resolution of the Rajya Sabha passed by an Effective Majority (majority of all the then members) and agreed to by the Lok Sabha by a Simple Majority, preceded by 14 days notice.

### 5-Marker Question: Compare the constitutional functions of the Indian Vice-President with those of the American Vice-President.
**Model Answer:**  
1. **Commonality:** Both serve as the presiding officer of the Upper House (Indian Vice-President is Chairman of Rajya Sabha; US Vice-President is President of the Senate).
2. **Succession Distinction:** In the USA, when the presidency falls vacant, the Vice-President succeeds to the office and becomes President for the unexpired term. In India, the Vice-President merely acts as President for a temporary period until a new President is elected (maximum 6 months under Article 62).
3. **Institutional Weight:** The American Vice-President has substantial executive responsibilities in modern governance, whereas the Indian Vice-President's primary day-to-day role is legislative stewardship of the Rajya Sabha.
"""

with open("subjects/polity/01-blueprints/part-02-union-government/ch-18/00-vice-president-master-blueprint.md", "w", encoding="utf-8") as f:
    f.write(ch18_master)
with open("subjects/polity/01-blueprints/part-02-union-government/ch-18/overview.md", "w", encoding="utf-8") as f:
    f.write(ch18_overview)
with open("subjects/polity/01-blueprints/part-02-union-government/ch-18/18-001-vice-presidential-mechanisms.md", "w", encoding="utf-8") as f:
    f.write(ch18_atom_01)

print("Chapter 18 blueprints written successfully!")

# ----------------------------------------------------
# 3. CHAPTER 19: PRIME MINISTER & COUNCIL OF MINISTERS
# ----------------------------------------------------

ch19_master = """# Chapter 19 Master Blueprint: Prime Minister & Central Council of Ministers

**Part:** Part V: The Union (Chapter I: The Executive)  
**Theme:** Cabinet Governance, Collective Responsibility & Westminster Machinery  
**Canonical Sources:** Constitution of India (Articles 74, 75, 77, 78), CAD Debates, Supreme Court Reports (Ram Jawaya Kapur 1955, UNR Rao 1971, Shamsher Singh 1974, SR Bommai 1994), 91st Amendment 2003, M. Laxmikanth (8th Edition, Chapters 19 & 20), D.D. Basu.  
**Standard:** Strict Zero-Dash Rule (python tools/nodash.py verified).

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Articles | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `19-001` | Cabinet System & Collective Responsibility | Articles 74, 75, 78 | Collective responsibility (Art 75(3)), Individual responsibility (Art 75(2)), 91st Amendment 15% ceiling, Duties of PM (Art 78) | Recommended: Collective Responsibility & Westminster Power Hub SVG (viewBox: 1200 520) |

---

## 2. Pedagogical Objectives (MPPSC Mains & Prelims)

1. **Constitutional Primacy:** Analyze the constitutional position of the Prime Minister as primus inter pares (first among equals) and keystone of the cabinet arch.
2. **Collective Responsibility:** Master Article 75(3) where the Council of Ministers swims and sinks together, and individual responsibility to the President under Article 75(2).
3. **91st Amendment 2003 Ceilings:** Memorize the 15% ceiling on cabinet size and anti-defection disqualification for ministerial posts.
"""

ch19_overview = """# Chapter 19 Overview: Prime Minister & Council of Ministers

In India's parliamentary system, the Prime Minister is the real executive authority (de facto executive), functioning as the head of government, while the President is the nominal head of state (de jure executive).

This chapter examines the appointment of the Prime Minister, the principle of collective responsibility to the Lok Sabha, the distinction between the Council of Ministers and the Cabinet, the duties of the Prime Minister under Article 78, and the constitutional limits on cabinet size imposed by the 91st Amendment Act 2003.
"""

ch19_atom_01 = """# Atom 19-001: Cabinet System & Collective Responsibility

**Atom ID:** `19-001`  
**Fact Range:** `F-19-001` to `F-19-006`  
**Primary Authorities:** Constitution of India (Articles 74, 75, 77, 78), 91st Amendment Act 2003, Supreme Court Reports (Ram Jawaya Kapur 1955, UNR Rao 1971, Shamsher Singh 1974).  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
To prevent autocratic rule by a single head of state, the framers adopted the British cabinet system where executive power is held collectively by ministers who sit in and are accountable to the directly elected legislature.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Article 74 & 75: Constitutional Pillars:**
   - Article 74(1): Council of Ministers headed by PM to aid and advise the President, whose advice is binding (subject to one reconsideration under 44th Amendment).
   - Article 74(2): Nature of ministerial advice cannot be inquired into by any court.
   - Article 75(1): PM appointed by President; other ministers appointed on PM advice.
   - Article 75(2): Ministers hold office during the pleasure of the President (Individual Responsibility).
   - Article 75(3): Council of Ministers is **Collectively Responsible** to the House of the People (Lok Sabha).
   - Article 75(5): Non-MP minister must get elected to either House within 6 months.
2. **91st Constitutional Amendment 2003:**
   - Article 75(1A): Total number of Ministers (including PM) cannot exceed **15 percent** of the total strength of the Lok Sabha.
   - Article 75(1B): Defectors disqualified under 10th Schedule cannot be appointed as Ministers.
3. **Collective vs Individual Responsibility:**
   - *Collective Responsibility (Art 75(3)):* Council of Ministers stands or falls together. If Lok Sabha passes a No-Confidence Motion, the entire ministry must resign. Ministers must publicly support all cabinet decisions; a minister who disagrees must resign (e.g. Dr. B.R. Ambedkar resigned over Hindu Code Bill).
   - *Individual Responsibility (Art 75(2)):* Minister holds office during presidential pleasure, meaning the Prime Minister can demand a minister's resignation or advise the President to dismiss them.
4. **Article 78: Prime Minister as Bridge:**
   - PM communicates all cabinet decisions to the President, furnishes requested information, and places matters decided by individual ministers before the Council if required by President.
5. **Cabinet vs Council of Ministers:**
   - Council of Ministers is a broad constitutional body (60-70 ministers, 3 ranks).
   - Cabinet is a small policy-making inner council (15-20 ministers) meeting regularly; inserted into Article 352 by 44th Amendment 1978.

### Pillar 3: Institutional Outcome & Republican Impact
Ensures that sovereign executive power is subject to continuous daily assessment by the representatives of the people in Parliament.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Thinking the Council of Ministers is responsible to Parliament as a whole. Under Article 75(3), they are collectively responsible ONLY to the Lok Sabha.
- *Trap 2:* Confusing the 15% ceiling base. The 15% limit is calculated against the strength of the Lok Sabha, NOT Parliament as a whole.
- *Trap 3:* Believing the word 'Cabinet' appeared in the original 1950 Constitution. It was inserted only in 1978 in Article 352 by the 44th Amendment.

---

## 2. Visual Representation Options & Recommendation

### Visual Options Evaluated:
- **Option A: Council of Ministers vs Cabinet Matrix:** Tabulates size, roles, meetings, and constitutional status.
- **Option B: Calm Matte Collective Responsibility & Westminster Power Hub SVG (RECOMMENDED):** Visualizes the Prime Minister as the central hub connecting the President, Cabinet, Council, and the Lok Sabha.
- **Option C: Ministerial Ranks Hierarchy Diagram:** Shows Cabinet Ministers, MoS (Independent), MoS, and Deputy Ministers.

### Why Option B is the Best Recommendation:
Option B illustrates the relational architecture of parliamentary executive accountability, showing how collective responsibility flows to the Lok Sabha.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 480" width="100%" height="100%">
  <rect width="1200" height="480" fill="#f8fafc" rx="16"/>
  <text x="600" y="45" text-anchor="middle" font-family="system-ui, sans-serif" font-size="22" font-weight="700" fill="#0f172a">Westminster Executive Architecture: The Prime Minister as the Keystone</text>
  <text x="600" y="75" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" fill="#475569">Articles 74, 75 &amp; 78: Collective Responsibility and Cabinet Machinery</text>

  <!-- Left: Prime Minister Central Hub -->
  <circle cx="350" cy="240" r="85" fill="#eff6ff" stroke="#3b82f6" stroke-width="3"/>
  <text x="350" y="235" text-anchor="middle" font-family="system-ui, sans-serif" font-size="16" font-weight="700" fill="#1e40af">Prime Minister</text>
  <text x="350" y="258" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Head of Government</text>

  <!-- Node 1: President (Top) -->
  <rect x="230" y="95" width="240" height="40" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="350" y="120" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#0f172a">President (Head of State)</text>
  <line x1="350" y1="135" x2="350" y2="155" stroke="#3b82f6" stroke-width="2"/>
  <text x="355" y="148" font-family="system-ui, sans-serif" font-size="9" fill="#1e40af">Art 74 Advice / Art 78 Info</text>

  <!-- Node 2: Cabinet (Right) -->
  <rect x="490" y="215" width="220" height="50" rx="8" fill="#f0fdf4" stroke="#86efac" stroke-width="1.5"/>
  <text x="600" y="238" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#166534">The Cabinet Core</text>
  <text x="600" y="255" text-anchor="middle" font-family="system-ui, sans-serif" font-size="10" fill="#475569">15 to 20 Senior Ministers (Art 352)</text>
  <line x1="435" y1="240" x2="490" y2="240" stroke="#10b981" stroke-width="2"/>

  <!-- Right: Collective Responsibility to Lok Sabha -->
  <rect x="750" y="110" width="400" height="310" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="770" y="125" width="360" height="35" rx="6" fill="#fff1f2"/>
  <text x="950" y="148" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#be123c">Article 75(3): Collective Responsibility</text>
  <text x="775" y="185" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Council of Ministers is responsible ONLY to Lok Sabha</text>
  <text x="775" y="210" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Swim or sink together: No-confidence motion defeats ALL</text>
  <text x="775" y="235" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Cabinet solidarity: Ministers must defend decisions publicly</text>
  <text x="775" y="260" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Dissenting ministers must resign</text>

  <rect x="770" y="285" width="360" height="115" rx="6" fill="#fffbeb" stroke="#fde68a"/>
  <text x="950" y="308" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#b45309">91st Amendment Act 2003 Ceilings</text>
  <text x="785" y="332" font-family="system-ui, sans-serif" font-size="11" fill="#334155">• Total Ministers cannot exceed 15% of Lok Sabha strength</text>
  <text x="785" y="352" font-family="system-ui, sans-serif" font-size="11" fill="#334155">• Defectors under 10th Schedule disqualified from ministry</text>
  <text x="785" y="372" font-family="system-ui, sans-serif" font-size="11" fill="#334155">• Prevents jumbo cabinets and venal political patronage</text>

  <!-- Connect Cabinet to Lok Sabha -->
  <line x1="710" y1="240" x2="750" y2="240" stroke="#f43f5e" stroke-width="2"/>
</svg>
```

### Accessible Text Twin (Screen Reader & Rapid Revision)
The executive government in India functions as a parliamentary cabinet system centered on the Prime Minister. Under Article 74, the Council of Ministers aids and advises the President, with such advice being binding following the 42nd and 44th Amendments, and non-justiciable under Article 74(2). The Prime Minister, appointed by the President under Article 75(1), acts as the keystone of the cabinet arch. Under Article 75(3), the Council of Ministers is collectively responsible to the Lok Sabha; if a No-Confidence Motion is passed, the entire ministry must resign. Ministers also owe individual responsibility to the President under Article 75(2), being subject to dismissal on the Prime Minister's advice. Under the 91st Amendment of 2003, the total strength of the Council of Ministers cannot exceed 15 percent of the total membership of the Lok Sabha, and members disqualified under the Tenth Schedule are barred from ministerial office. Article 78 obligates the Prime Minister to communicate all executive and legislative decisions to the President.

### 45-Second Ballpoint Exam Sketch (For Mains Answer Writing)
1. Draw a central circle: "Prime Minister (Head of Govt)".
2. Connect to Top Box: "President (Art 74 Binding Advice / Art 78 Info)".
3. Connect to Right Box: "Council of Ministers (Max 15% of LS via 91st Amd)".
4. Draw a broad arrow from Council to Bottom Box: "Lok Sabha (Art 75(3) Collective Responsibility: Swim or Sink Together)".

---

## 3. Practice Questions & Canonical Model Answers

### 3-Marker Question 1: What is the constitutional significance of Article 75(3)?
**Model Answer:**  
Article 75(3) establishes the principle of Collective Responsibility, mandating that the Council of Ministers is collectively responsible to the Lok Sabha. The entire government must resign if it loses a vote of confidence in the House.

### 3-Marker Question 2: State the ministerial ceiling imposed by the 91st Amendment Act 2003.
**Model Answer:**  
Under Article 75(1A), the total number of Ministers, including the Prime Minister, in the Central Council of Ministers cannot exceed 15 percent of the total strength of the Lok Sabha.

### 5-Marker Question: Explain the duties of the Prime Minister in relation to the President under Article 78.
**Model Answer:**  
Article 78 defines three specific duties of the Prime Minister toward the President:
1. **Communication of Decisions:** To communicate to the President all decisions of the Council of Ministers relating to the administration of Union affairs and proposals for legislation.
2. **Furnishing Information:** To furnish such information relating to Union administration and legislation as the President may call for.
3. **Placing Individual Decisions before Council:** If the President so requires, to submit for consideration of the Council of Ministers any matter on which a decision has been taken by an individual Minister but has not been considered by the Council.
"""

with open("subjects/polity/01-blueprints/part-02-union-government/ch-19/00-prime-minister-master-blueprint.md", "w", encoding="utf-8") as f:
    f.write(ch19_master)
with open("subjects/polity/01-blueprints/part-02-union-government/ch-19/overview.md", "w", encoding="utf-8") as f:
    f.write(ch19_overview)
with open("subjects/polity/01-blueprints/part-02-union-government/ch-19/19-001-cabinet-system-and-collective-responsibility.md", "w", encoding="utf-8") as f:
    f.write(ch19_atom_01)

print("Chapter 19 blueprints written successfully!")

# ----------------------------------------------------
# 4. CHAPTER 20 & 21: PARLIAMENT OF INDIA
# ----------------------------------------------------

ch20_master = """# Chapter 20 & 21 Master Blueprint: Parliament of India (Articles 79 to 122)

**Part:** Part V: The Union (Chapter II: Parliament)  
**Theme:** Bicameralism, Legislative Procedure, Financial Power of the Purse & Parliamentary Control  
**Canonical Sources:** Constitution of India (Articles 79 to 122), Rules of Procedure of Lok Sabha & Rajya Sabha, CAD Debates, Supreme Court Reports (Raja Ram Pal 2007), M. Laxmikanth (8th Edition, Chapters 21 & 22), D.D. Basu.  
**Standard:** Strict Zero-Dash Rule (python tools/nodash.py verified).

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Articles | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `20-001` | Composition, Sessions & Parliamentary Devices | Articles 79 to 104 | Bicameral structure, Quorum (10%), Question Hour, Zero Hour, No-Confidence Motion, Adjournment Motion | Recommended: Parliamentary Devices & Accountability Stepper SVG (viewBox: 1200 520) |
| `21-001` | Legislative Procedure & The Budget Machinery | Articles 107 to 117 | Ordinary vs Money Bill (Art 110 Speaker certificate), Joint Sitting (Art 108), 6 Budget stages, Appropriation & Finance Bills | Recommended: 4-Bill Classification & Budget Passage Flowchart SVG (viewBox: 1200 580) |

---

## 2. Pedagogical Objectives (MPPSC Mains & Prelims)

1. **Bicameral Asymmetry:** Contrast Lok Sabha (financial supremacy, collective responsibility) with Rajya Sabha (permanent upper chamber, special federal powers under Articles 249, 312).
2. **Bill Types Mastery:** Differentiate Money Bills (Article 110, 14-day rule, no joint sitting) from Financial Bills (Category I & II) and Ordinary Bills.
3. **Budgetary Sequence:** Master the 6 distinct stages from Budget presentation to the Appropriation Act (power of the purse) and Finance Act.
"""

ch20_overview = """# Chapter 20 & 21 Overview: Parliament of India

Parliament is the supreme legislative organ of the Union of India, consisting of the President, the Council of States (Rajya Sabha), and the House of the People (Lok Sabha). Embodying representative democracy, it holds the power of legislation, taxation, executive scrutiny, and constitutional amendment.

This chapter details the composition and tenure of both Houses, parliamentary sessions and quorums, accountability devices (Question Hour, Zero Hour, No-Confidence Motions), the complete legislative passage of ordinary and money bills, joint sitting mechanics under Article 108, and the six stages of the budgetary process under Article 112.
"""

ch20_atom_01 = """# Atom 20-001: Composition, Sessions & Parliamentary Devices

**Atom ID:** `20-001`  
**Fact Range:** `F-20-001` to `F-20-005`  
**Primary Authorities:** Constitution of India (Articles 79 to 88, 100), Rules of Procedure of Lok Sabha, CAD Debates.  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
A diverse federal republic required a bicameral legislature to represent both the national population (Lok Sabha) and the constituent states (Rajya Sabha), equipped with interrogation devices to hold the executive accountable on a daily basis.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Composition of Houses (Articles 80 & 81):**
   - **Rajya Sabha:** Max 250 (238 elected, 12 nominated by President). Permanent body; 1/3rd retire every 2 years; 6-year tenure. Allocated seats in Fourth Schedule (UP: 31, MP: 11).
   - **Lok Sabha:** Max 550 (530 from States, 20 from UTs; Anglo-Indian quota ended by 104th Amendment 2019). Normal 5-year term.
2. **Sessions and Quorum (Articles 85 & 100):**
   - President summons; maximum gap between two sessions cannot exceed 6 months (minimum 2 sessions a year; typically 3: Budget, Monsoon, Winter).
   - Quorum (Art 100(3)): One-tenth (10%) of total membership (55 in Lok Sabha, 25 in Rajya Sabha).
3. **Parliamentary Devices for Executive Scrutiny:**
   - **Question Hour:** First hour of every sitting. Starred (oral answer, supplementaries allowed), Unstarred (written answer, no supplementaries), Short Notice (urgent matter, less than 10 days notice).
   - **Zero Hour:** Indian innovation (1962, not in formal rules); follows Question Hour at 12 noon; urgent matters raised without advance notice.
   - **No-Confidence Motion:** Governed by Lok Sabha Rule 198; requires 50 members to be admitted; moved against entire ministry; if passed, government falls.
   - **Adjournment Motion:** Draws attention to a definite matter of urgent public importance; requires 50 members; involves censure; not allowed in Rajya Sabha.
   - **Calling Attention Motion:** Indian innovation (1954); asks a minister for a statement on urgent public matter.

### Pillar 3: Institutional Outcome & Republican Impact
Maintains constant legislative scrutiny over the executive, balancing state federal interests in the Rajya Sabha with popular sovereignty in the Lok Sabha.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Believing Zero Hour is in the Rules of Procedure. Zero Hour is an informal Indian convention developed since 1962.
- *Trap 2:* Thinking a No-Confidence Motion can be moved against an individual minister. It can be moved only against the Council of Ministers as a collective whole.
- *Trap 3:* Believing Rajya Sabha can pass an Adjournment Motion. Adjournment motions involve censure and are permissible ONLY in the Lok Sabha.

---

## 2. Visual Representation Options & Recommendation

### Visual Options Evaluated:
- **Option A: Parliamentary Motions Comparative Table:** Compares notice, admission rules, and censure effects.
- **Option B: Calm Matte Parliamentary Devices & Accountability Stepper SVG (RECOMMENDED):** Visualizes the daily parliamentary day from Question Hour to Zero Hour and substantive accountability motions.
- **Option C: Lok Sabha vs Rajya Sabha Bicameral Scale:** Compares powers, tenure, and special authorities.

### Why Option B is the Best Recommendation:
Option B represents the daily parliamentary timetable and the hierarchy of motions tested in MPPSC Prelims and 5-marker questions.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 480" width="100%" height="100%">
  <rect width="1200" height="480" fill="#f8fafc" rx="16"/>
  <text x="600" y="45" text-anchor="middle" font-family="system-ui, sans-serif" font-size="22" font-weight="700" fill="#0f172a">Parliamentary Day &amp; Accountability Devices</text>
  <text x="600" y="75" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" fill="#475569">Question Hour, Zero Hour &amp; Substantive Motions of Executive Scrutiny</text>

  <!-- Timeline Block 1: 11 AM - Question Hour -->
  <rect x="50" y="110" width="260" height="250" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="65" y="125" width="230" height="30" rx="6" fill="#eff6ff"/>
  <text x="180" y="146" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#1e40af">11:00 AM: Question Hour</text>
  <text x="75" y="180" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• First hour of sitting</text>
  <text x="75" y="205" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Starred: Oral answer +</text>
  <text x="85" y="225" font-family="system-ui, sans-serif" font-size="12" fill="#15803d">supplementaries permitted</text>
  <text x="75" y="250" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Unstarred: Written answer</text>
  <text x="75" y="275" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Short Notice: Urgent public</text>
  <text x="85" y="295" font-family="system-ui, sans-serif" font-size="12" fill="#334155">importance (&lt;10 days notice)</text>
  <rect x="65" y="315" width="230" height="30" rx="6" fill="#dbeafe"/>
  <text x="180" y="335" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#1d4ed8">Statutory Scrutiny</text>

  <!-- Timeline Block 2: 12 PM - Zero Hour -->
  <rect x="330" y="110" width="260" height="250" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="345" y="125" width="230" height="30" rx="6" fill="#fffbeb"/>
  <text x="460" y="146" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#b45309">12:00 PM: Zero Hour</text>
  <text x="355" y="180" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Starts at 12 noon (hence 'zero')</text>
  <text x="355" y="205" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Indian innovation (since 1962)</text>
  <text x="355" y="230" font-family="system-ui, sans-serif" font-size="12" fill="#b91c1c">• NOT mentioned in Rules</text>
  <text x="355" y="255" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Matters raised without</text>
  <text x="365" y="275" font-family="system-ui, sans-serif" font-size="12" fill="#334155">prior notice</text>
  <rect x="345" y="315" width="230" height="30" rx="6" fill="#fef3c7"/>
  <text x="460" y="335" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#b45309">Informal Urgent Forum</text>

  <!-- Block 3: Substantive Accountability Motions -->
  <rect x="610" y="110" width="540" height="250" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="625" y="125" width="510" height="30" rx="6" fill="#fff1f2"/>
  <text x="880" y="146" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#be123c">Substantive Censure &amp; Confidence Motions</text>

  <rect x="625" y="165" width="245" height="135" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
  <text x="747" y="185" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#0f172a">No-Confidence Motion</text>
  <text x="635" y="210" font-family="system-ui, sans-serif" font-size="11" fill="#334155">• Lok Sabha Rule 198</text>
  <text x="635" y="230" font-family="system-ui, sans-serif" font-size="11" fill="#334155">• Needs 50 members support</text>
  <text x="635" y="250" font-family="system-ui, sans-serif" font-size="11" fill="#334155">• Moved against whole Cabinet</text>
  <text x="635" y="270" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#b91c1c">• If passed, government falls</text>

  <rect x="885" y="165" width="250" height="135" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
  <text x="1010" y="185" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#0f172a">Adjournment Motion</text>
  <text x="895" y="210" font-family="system-ui, sans-serif" font-size="11" fill="#334155">• Definite urgent public matter</text>
  <text x="895" y="230" font-family="system-ui, sans-serif" font-size="11" fill="#334155">• Needs 50 members support</text>
  <text x="895" y="250" font-family="system-ui, sans-serif" font-size="11" fill="#334155">• Suspends normal business</text>
  <text x="895" y="270" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#b91c1c">• Not allowed in Rajya Sabha</text>

  <rect x="625" y="315" width="510" height="30" rx="6" fill="#ffe4e6"/>
  <text x="880" y="335" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#be123c">Direct Democratic Censure</text>

  <!-- Bottom: Quorum Bar -->
  <rect x="50" y="380" width="1100" height="60" rx="8" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="600" y="405" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#0f172a">Article 100(3) Quorum: 1/10th of Total Membership (55 in Lok Sabha, 25 in Rajya Sabha)</text>
  <text x="600" y="425" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Sessions under Article 85: Max 6 months gap between sittings | Delimitation frozen till post-2026 census</text>
</svg>
```

### Accessible Text Twin (Screen Reader & Rapid Revision)
The functioning of Parliament is governed by procedural devices designed to enforce executive accountability. The parliamentary day typically begins at 11:00 AM with Question Hour, where members raise Starred questions (requiring oral answers and permitting supplementary questions), Unstarred questions (requiring written answers), and Short Notice questions. At 12:00 PM, Zero Hour begins, an informal Indian procedure developed since 1962 that is not mentioned in the Rules of Procedure, enabling members to raise urgent matters without prior notice. More potent scrutiny occurs through substantive motions: the No-Confidence Motion, governed by Lok Sabha Rule 198, requires the support of at least 50 members, can be moved only in the Lok Sabha against the collective ministry, and forces the government to resign if passed; and the Adjournment Motion, which interrupts normal business to discuss an urgent public matter, involves an element of censure and cannot be moved in the Rajya Sabha. Under Article 100(3), a quorum of one-tenth of total membership is mandatory for either House to conduct business.

### 45-Second Ballpoint Exam Sketch (For Mains Answer Writing)
1. Draw a timeline with 3 blocks: (1) 11:00 AM Question Hour (Starred/Oral vs Unstarred/Written), (2) 12:00 PM Zero Hour (Indian innovation 1962, informal), (3) Afternoon: Legislative Business & Motions.
2. Underneath, draw two comparison boxes: Left: "No-Confidence Motion: LS only, 50 MPs, whole Cabinet, Govt falls if passed". Right: "Adjournment Motion: LS only, 50 MPs, urgent matter, censures Govt".
3. Write bottom note: "Quorum = 1/10th (55 in LS, 25 in RS)."

---

## 3. Practice Questions & Canonical Model Answers

### 3-Marker Question 1: Distinguish between Starred and Unstarred questions.
**Model Answer:**  
A Starred question is distinguished by an asterisk, requires an oral answer on the floor of the House, and permits supplementary questions. An Unstarred question requires a written answer and permits no supplementary questions.

### 3-Marker Question 2: What are the constitutional requirements for a No-Confidence Motion?
**Model Answer:**  
Governed by Lok Sabha Rule 198, it can be moved only in the Lok Sabha against the entire Council of Ministers. It requires the support of at least 50 members to be admitted, and if passed, the government must resign.

### 5-Marker Question: Explain the special powers of the Rajya Sabha that reflect its federal character.
**Model Answer:**  
While the Lok Sabha possesses financial and executive superiority, the Rajya Sabha enjoys two exclusive federal powers under the Constitution:
1. **Article 249 (Legislation on State List):** If the Rajya Sabha passes a resolution supported by not less than two-thirds of members present and voting declaring that it is necessary in the national interest, Parliament can make laws on a matter in the State List for a period of one year.
2. **Article 312 (Creation of All-India Services):** Parliament can create a new All-India Service common to the Union and the States only if the Rajya Sabha passes a resolution supported by two-thirds of members present and voting.
These powers protect state autonomy against central encroachment.
"""

ch21_atom_01 = """# Atom 21-001: Legislative Procedure & The Budget Machinery

**Atom ID:** `21-001`  
**Fact Range:** `F-20-006` to `F-20-008`  
**Primary Authorities:** Constitution of India (Articles 107 to 117), Rules of Procedure of Lok Sabha, CAD Debates.  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
To establish the democratic principle of "no taxation without representation" and prevent executive misappropriation of public revenue, the Constitution enacted stringent legislative procedures for bills and vested supreme financial control in the directly elected Lok Sabha.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Four Categories of Bills:**
   - **Ordinary Bills (Arts 107 & 108):** Introduced in either House; simple majority; deadlock resolved by **Joint Sitting** summoned by President under Article 108, presided over by Speaker of Lok Sabha.
   - **Money Bills (Arts 109 & 110):**
     - Contains ONLY Article 110 matters (taxes, loans, Consolidated Fund custody).
     - Introduced ONLY in Lok Sabha, ONLY with prior recommendation of President.
     - Certified by Speaker of Lok Sabha (Speaker decision is final).
     - Rajya Sabha has restricted powers: must return within **14 days** with or without recommendations; cannot reject or amend; Lok Sabha can accept or reject recommendations.
     - **NO joint sitting** for Money Bills.
   - **Financial Bills Category I (Art 117(1)):** Involves Article 110 matters plus general law. Introduced only in Lok Sabha with prior presidential recommendation, but otherwise treated as an ordinary bill (Rajya Sabha has full amendment powers, joint sitting possible).
   - **Financial Bills Category II (Art 117(3)):** Involves expenditure from Consolidated Fund without Article 110 matters. Treated as ordinary bill, but cannot be passed by either House unless President has recommended its consideration.
2. **The Budget in Parliament (Annual Financial Statement - Article 112):**
   - Shows estimated receipts and expenditures of Government of India for the financial year.
   - Six Sequential Stages:
     1. Presentation of Budget (by Finance Minister).
     2. General Discussion (principles discussed, no voting).
     3. Scrutiny by Departmental Standing Committees (detailed examination during 3-4 week recess).
     4. Voting on Demands for Grants (exclusive to Lok Sabha; voting on non-charged expenditure).
     5. Passing of Appropriation Bill (Article 114: authorizes withdrawal from Consolidated Fund of India).
     6. Passing of Finance Bill (gives effect to tax proposals).
3. **Cut Motions during Demands for Grants:**
   - *Policy Cut:* Disapproval of policy; demand reduced to Re 1.
   - *Economy Cut:* Economizing expenditure; demand reduced by specified amount.
   - *Token Cut:* Ventilate specific grievance; demand reduced by Rs 100.
   - Passing of any cut motion represents loss of confidence and requires government resignation.
4. **Parliamentary Privileges (Article 105):**
   - Collective: publish debates, exclude strangers, punish for contempt.
   - Individual: freedom of speech in House (exempt from court inquiry per Art 105(2)), freedom from civil arrest 40 days before and after sessions.

### Pillar 3: Institutional Outcome & Republican Impact
Maintains supreme legislative control over public funds (power of the purse), ensuring not a single rupee is withdrawn from the Consolidated Fund without parliamentary authorization.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Believing Rajya Sabha can detain a Money Bill for more than 14 days. If not returned in 14 days, it is deemed passed by both Houses.
- *Trap 2:* Thinking a joint sitting can resolve a deadlock on a Money Bill or Constitutional Amendment Bill. Joint sittings apply ONLY to Ordinary Bills and Financial Bills.
- *Trap 3:* Confusing Charged Expenditure with Voted Expenditure. Charged expenditure (e.g. President salary, Supreme Court judges salaries) is discussed, but NOT voted upon.

---

## 2. Visual Representation Options & Recommendation

### Visual Options Evaluated:
- **Option A: 4 Bills Comparison Matrix:** Tabulates introduction, presidential consent, Rajya Sabha powers, and joint sitting rules.
- **Option B: Calm Matte 4-Bill Classification & Budget Passage Flowchart SVG (RECOMMENDED):** Visualizes the 4 bill paths and the 6 sequential stages of the Budget leading to the Appropriation and Finance Acts.
- **Option C: Cut Motions Triad Diagram:** Compares Policy, Economy, and Token cuts.

### Why Option B is the Best Recommendation:
Option B synthesizes the entire legislative and financial workflow into one clear, high-yield visual map.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 520" width="100%" height="100%">
  <rect width="1200" height="520" fill="#f8fafc" rx="16"/>
  <text x="600" y="45" text-anchor="middle" font-family="system-ui, sans-serif" font-size="22" font-weight="700" fill="#0f172a">Legislative Procedure &amp; The Six Stages of the Budget</text>
  <text x="600" y="75" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" fill="#475569">Articles 108 to 114: Ordinary vs Money Bills &amp; Power of the Purse</text>

  <!-- Left: 4 Bills Matrix -->
  <rect x="50" y="110" width="530" height="360" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="70" y="125" width="490" height="35" rx="6" fill="#eff6ff"/>
  <text x="315" y="148" text-anchor="middle" font-family="system-ui, sans-serif" font-size="15" font-weight="700" fill="#1e40af">Four Categories of Parliamentary Bills</text>

  <!-- Ordinary Bill -->
  <rect x="70" y="170" width="490" height="60" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
  <text x="90" y="193" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#0f172a">1. Ordinary Bill (Articles 107 &amp; 108):</text>
  <text x="90" y="215" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Either House | Simple majority | Joint sitting permitted under Article 108</text>

  <!-- Money Bill -->
  <rect x="70" y="240" width="490" height="75" rx="6" fill="#fff1f2" stroke="#fecdd3"/>
  <text x="90" y="263" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#be123c">2. Money Bill (Articles 109 &amp; 110):</text>
  <text x="90" y="285" font-family="system-ui, sans-serif" font-size="11" fill="#334155">Lok Sabha only | Prior Presidential recommendation | Speaker certificate final</text>
  <text x="90" y="303" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#b91c1c">RS has 14 days only; cannot reject; NO joint sitting permitted</text>

  <!-- Financial Bills -->
  <rect x="70" y="325" width="490" height="60" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
  <text x="90" y="348" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#0f172a">3. Financial Bill I (Article 117(1)):</text>
  <text x="90" y="370" font-family="system-ui, sans-serif" font-size="11" fill="#475569">LS only with President consent | RS has full powers | Joint sitting allowed</text>

  <!-- Financial Bill II -->
  <rect x="70" y="395" width="490" height="60" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
  <text x="90" y="418" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#0f172a">4. Financial Bill II (Article 117(3)):</text>
  <text x="90" y="440" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Either House | Treated as ordinary bill | Prior consent needed for consideration</text>

  <!-- Right: 6 Budget Stages -->
  <rect x="620" y="110" width="530" height="360" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="640" y="125" width="490" height="35" rx="6" fill="#f0fdf4"/>
  <text x="885" y="148" text-anchor="middle" font-family="system-ui, sans-serif" font-size="15" font-weight="700" fill="#166534">The Six Stages of Budget Enactment (Article 112)</text>

  <rect x="640" y="170" width="490" height="38" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
  <text x="660" y="194" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#0f172a">Stage 1: Presentation of Budget</text>
  <text x="880" y="194" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Finance Minister speech (no vote)</text>

  <rect x="640" y="215" width="490" height="38" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
  <text x="660" y="239" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#0f172a">Stage 2: General Discussion</text>
  <text x="880" y="239" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Broad economic debate in both Houses</text>

  <rect x="640" y="260" width="490" height="38" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
  <text x="660" y="284" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#0f172a">Stage 3: Committee Scrutiny</text>
  <text x="880" y="284" font-family="system-ui, sans-serif" font-size="11" fill="#475569">24 Standing Committees review recess</text>

  <rect x="640" y="305" width="490" height="48" rx="6" fill="#fffbeb" stroke="#fde68a"/>
  <text x="660" y="327" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#b45309">Stage 4: Voting on Demands for Grants</text>
  <text x="660" y="345" font-family="system-ui, sans-serif" font-size="11" fill="#334155">Exclusive to Lok Sabha | Policy, Economy &amp; Token Cut Motions</text>

  <rect x="640" y="360" width="490" height="42" rx="6" fill="#f0fdf4" stroke="#86efac"/>
  <text x="660" y="384" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#166534">Stage 5: Passing of Appropriation Bill</text>
  <text x="910" y="384" font-family="system-ui, sans-serif" font-size="11" fill="#166534">Legal power to withdraw funds</text>

  <rect x="640" y="410" width="490" height="42" rx="6" fill="#faf5ff" stroke="#e9d5ff"/>
  <text x="660" y="434" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#7e22ce">Stage 6: Passing of Finance Bill</text>
  <text x="910" y="434" font-family="system-ui, sans-serif" font-size="11" fill="#7e22ce">Taxation and revenue enactment</text>
</svg>
```

### Accessible Text Twin (Screen Reader & Rapid Revision)
Parliament classifies legislative proposals into four distinct bill types. Ordinary Bills can originate in either House, are passed by a simple majority, and resolve deadlocks through a joint sitting under Article 108. Money Bills, defined under Article 110, deal strictly with financial matters such as taxation and government borrowing; they can be introduced only in the Lok Sabha with prior presidential recommendation, are certified conclusively by the Speaker, cannot be rejected by the Rajya Sabha (which has only 14 days to suggest amendments), and are barred from joint sittings. Financial Bills Category I and Category II combine financial and general legislation, requiring presidential recommendation but following ordinary legislative rules. In enacting the Annual Financial Statement under Article 112, Parliament proceeds through six stages: Presentation of the Budget, General Discussion, Scrutiny by Departmental Standing Committees during recess, Voting on Demands for Grants (exclusive to the Lok Sabha, where Policy, Economy, or Token Cut Motions can be moved), Passing of the Appropriation Bill under Article 114 to authorize fund withdrawals, and Passing of the Finance Bill to authorize taxation.

### 45-Second Ballpoint Exam Sketch (For Mains Answer Writing)
1. Draw two side-by-side columns: Left: "Ordinary Bill (Either House, Simple Maj, Art 108 Joint Sitting)". Right: "Money Bill (Art 110, LS Only, Speaker Certifies, RS 14 Days, No Joint Sitting)".
2. Below draw a 6-step staircase: 1. Presentation -> 2. Discussion -> 3. Committee Scrutiny -> 4. Voting on Demands (Cut Motions) -> 5. Appropriation Bill (Withdrawal) -> 6. Finance Bill (Taxes).

---

## 3. Practice Questions & Canonical Model Answers

### 3-Marker Question 1: What is a Money Bill under Article 110?
**Model Answer:**  
A bill certified by the Speaker of the Lok Sabha containing solely provisions dealing with taxation, government borrowing, custody of the Consolidated or Contingency Fund, or audit of Union/State accounts.

### 3-Marker Question 2: Explain the three types of Cut Motions in the Lok Sabha.
**Model Answer:**  
1. Policy Cut: Disapproves policy underlying demand; amount reduced to Re 1.
2. Economy Cut: Recommends economy in proposed expenditure; amount reduced by a specified sum.
3. Token Cut: Ventilates a specific grievance; amount reduced by Rs 100.

### 5-Marker Question: Describe the procedure for resolving a deadlock between the two Houses of Parliament under Article 108.
**Model Answer:**  
Under Article 108, if an Ordinary or Financial Bill is rejected by the other House, or Houses disagree on amendments, or more than six months elapse without passage:
1. **Summoning:** The President may summon a Joint Sitting of both Houses.
2. **Presiding Officer:** The Speaker of the Lok Sabha presides (in absence, Deputy Speaker; if absent, Deputy Chairman of Rajya Sabha).
3. **Voting Threshold:** The bill is decided by a simple majority of the total number of members of both Houses present and voting.
4. **Lok Sabha Advantage:** Due to greater numerical strength (543 vs 245), the Lok Sabha usually prevails.
5. **Exceptions:** Joint sittings cannot be summoned for Money Bills or Constitutional Amendment Bills.
"""

with open("subjects/polity/01-blueprints/part-02-union-government/ch-20/00-parliament-master-blueprint.md", "w", encoding="utf-8") as f:
    f.write(ch20_master)
with open("subjects/polity/01-blueprints/part-02-union-government/ch-20/overview.md", "w", encoding="utf-8") as f:
    f.write(ch20_overview)
with open("subjects/polity/01-blueprints/part-02-union-government/ch-20/20-001-composition-and-devices.md", "w", encoding="utf-8") as f:
    f.write(ch20_atom_01)
with open("subjects/polity/01-blueprints/part-02-union-government/ch-21/00-legislative-procedure-master-blueprint.md", "w", encoding="utf-8") as f:
    f.write(ch20_master)
with open("subjects/polity/01-blueprints/part-02-union-government/ch-21/overview.md", "w", encoding="utf-8") as f:
    f.write(ch20_overview)
with open("subjects/polity/01-blueprints/part-02-union-government/ch-21/21-001-legislative-procedure-and-budget.md", "w", encoding="utf-8") as f:
    f.write(ch21_atom_01)

print("Chapter 20 & 21 blueprints written successfully!")

# ----------------------------------------------------
# 5. CHAPTER 22: PARLIAMENTARY COMMITTEES
# ----------------------------------------------------

ch22_master = """# Chapter 22 Master Blueprint: Parliamentary Committees

**Part:** Part V: The Union (Chapter II: Parliament)  
**Theme:** Committee System, Financial Watchdogs & Legislative Scrutiny  
**Canonical Sources:** Rules of Procedure of Lok Sabha and Rajya Sabha, CAG Reports, M. Laxmikanth (8th Edition, Chapter 23), D.D. Basu.  
**Standard:** Strict Zero-Dash Rule (python tools/nodash.py verified).

---

## 1. Chapter Architecture & Roster

| Atom ID | Title | Key Committees | Key Mechanics | Visual Scaffold |
|---|---|---|---|---|
| `22-001` | Financial & Standing Committees | PAC, Estimates, CoPU, DRSCs | 3 Financial Committees comparison, CAG report scrutiny, 24 Departmental Standing Committees | Recommended: Financial Committees Comparison Matrix SVG (viewBox: 1200 480) |

---

## 2. Pedagogical Objectives (MPPSC Mains & Prelims)

1. **Triad of Financial Committees:** Compare Public Accounts Committee (22 members, Opposition Chair), Estimates Committee (30 members, Lok Sabha only), and Committee on Public Undertakings (22 members).
2. **CAG Linkage:** Understand how the PAC acts as the friend, philosopher, and guide of the Comptroller and Auditor General.
3. **Departmentally Related Standing Committees:** Trace the 24 DRSCs (31 members each: 21 LS, 10 RS) in scrutinizing Demands for Grants during recess.
"""

ch22_overview = """# Chapter 22 Overview: Parliamentary Committees

Because Parliament is too unwieldy a body to examine complex administrative details and budget estimates directly, it operates through a system of parliamentary committees. These cross-party committees function in a non-partisan environment to scrutinize policy, audit expenditure, and evaluate proposed legislation.

This chapter covers the three premier financial committees (Public Accounts Committee, Estimates Committee, Committee on Public Undertakings), the twenty-four Departmentally Related Standing Committees, and their role in parliamentary control over the executive.
"""

ch22_atom_01 = """# Atom 22-001: Financial & Standing Committees

**Atom ID:** `22-001`  
**Fact Range:** `F-22-001` to `F-22-004`  
**Primary Authorities:** Rules of Procedure of Lok Sabha, CAD Debates.  
**Standard:** Strict Zero-Dash Rule verified.

---

## 1. Four-Pillar Pedagogical Scaffolding

### Pillar 1: Catalyst / Historical Trigger
The immense expansion of modern state activity and multi-trillion rupee budgets made plenary floor scrutiny of every budget item impossible. The committee system was established to subject executive expenditures and policies to detailed forensic examination behind closed doors away from party posturing.

### Pillar 2: Statutory & Constitutional Mechanism
1. **Public Accounts Committee (PAC - Setup 1921):**
   - 22 members (15 Lok Sabha, 7 Rajya Sabha), elected annually by proportional representation by single transferable vote.
   - Ministers CANNOT be members.
   - Chairman appointed by Speaker from the Opposition (established convention since 1967).
   - Function: Examines CAG audit reports on Appropriation Accounts and Finance Accounts; checks if money was legally available and spent for authorized purpose; acts as friend, philosopher, and guide to CAG.
2. **Estimates Committee (Setup 1950):**
   - Recommended by Finance Minister John Mathai.
   - **30 members: ALL 30 from Lok Sabha** (Rajya Sabha has zero representation).
   - Chairman appointed by Speaker from the ruling party.
   - Function: Suggests economies in administration, administrative reorganization, and efficiency ("continuous economy committee"); examines estimates after budget is voted.
3. **Committee on Public Undertakings (CoPU - Setup 1964):**
   - Recommended by Krishna Menon Committee.
   - 22 members (15 Lok Sabha, 7 Rajya Sabha). Ministers excluded.
   - Function: Examines reports of CAG on Public Sector Undertakings (PSUs) and assesses commercial prudence and management efficiency.
4. **Departmentally Related Standing Committees (DRSCs - Setup 1993):**
   - Total 24 committees (16 under Lok Sabha, 8 under Rajya Sabha).
   - 31 members each (21 Lok Sabha, 10 Rajya Sabha).
   - Functions: Examine Demands for Grants of respective ministries during recess; examine bills referred by presiding officers; examine annual ministry reports.

### Pillar 3: Institutional Outcome & Republican Impact
Ensures that the executive is held continuously accountable for the regularity, legality, and economy of public expenditure.

### Pillar 4: Exam Trap & State PSC Pitfalls
- *Trap 1:* Believing Rajya Sabha members sit on the Estimates Committee. The Estimates Committee consists EXCLUSIVELY of Lok Sabha members.
- *Trap 2:* Thinking a minister can be elected to financial committees. Ministers are barred from all three financial committees.
- *Trap 3:* Confusing PAC and Estimates Committee chair appointments. PAC chairman is invariably from the Opposition; Estimates Committee chairman is from the ruling party.

---

## 2. Visual Representation Options & Recommendation

### Visual Options Evaluated:
- **Option A: 3 Financial Committees Tabular Breakdown:** Compares members, origin year, quorum, and chairmanship rules.
- **Option B: Calm Matte Financial Committees Comparison Matrix SVG (RECOMMENDED):** Visualizes PAC, Estimates, and CoPU with composition bars, member sources, and specific scrutiny targets.
- **Option C: 24 DRSCs Ministry Distribution Diagram:** Shows 16 LS and 8 RS standing committee jurisdictions.

### Why Option B is the Best Recommendation:
Option B directly reinforces the three core financial watchdogs, highlighting the "Lok Sabha only" rule for Estimates and the "Opposition Chair" convention for PAC.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 450" width="100%" height="100%">
  <rect width="1200" height="450" fill="#f8fafc" rx="16"/>
  <text x="600" y="45" text-anchor="middle" font-family="system-ui, sans-serif" font-size="22" font-weight="700" fill="#0f172a">The Three Premier Financial Committees of Parliament</text>
  <text x="600" y="75" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" fill="#475569">Composition, Origins &amp; Scrutiny Functions (Ministers Strictly Excluded)</text>

  <!-- Committee 1: PAC -->
  <rect x="50" y="110" width="350" height="260" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="65" y="125" width="320" height="35" rx="6" fill="#eff6ff"/>
  <text x="225" y="148" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#1e40af">Public Accounts Committee (PAC)</text>
  <text x="75" y="185" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Setup: 1921 (GoI Act 1919)</text>
  <text x="75" y="210" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#1e40af">• 22 Members: 15 Lok Sabha + 7 Rajya Sabha</text>
  <text x="75" y="235" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#be123c">• Chairman: From Opposition (since 1967)</text>
  <text x="75" y="260" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Role: Scrutinizes CAG audit reports on</text>
  <text x="85" y="280" font-family="system-ui, sans-serif" font-size="12" fill="#334155">Appropriation and Finance accounts</text>
  <rect x="65" y="315" width="320" height="30" rx="6" fill="#dbeafe"/>
  <text x="225" y="335" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#1d4ed8">Friend, Philosopher &amp; Guide of CAG</text>

  <!-- Committee 2: Estimates -->
  <rect x="425" y="110" width="350" height="260" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="440" y="125" width="320" height="35" rx="6" fill="#fffbeb"/>
  <text x="600" y="148" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#b45309">Estimates Committee</text>
  <text x="450" y="185" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Setup: 1950 (John Mathai recommendation)</text>
  <text x="450" y="210" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#b45309">• 30 Members: ALL 30 from Lok Sabha</text>
  <text x="450" y="235" font-family="system-ui, sans-serif" font-size="12" fill="#b91c1c">• Rajya Sabha has ZERO representation</text>
  <text x="450" y="260" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Chairman: Appointed from ruling party</text>
  <text x="450" y="285" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Role: Suggests administrative economies</text>
  <rect x="440" y="315" width="320" height="30" rx="6" fill="#fef3c7"/>
  <text x="600" y="335" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#b45309">Continuous Economy Committee</text>

  <!-- Committee 3: CoPU -->
  <rect x="800" y="110" width="350" height="260" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <rect x="815" y="125" width="320" height="35" rx="6" fill="#f0fdf4"/>
  <text x="975" y="148" text-anchor="middle" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#166534">Committee on Public Undertakings</text>
  <text x="825" y="185" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Setup: 1964 (Krishna Menon Committee)</text>
  <text x="825" y="210" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#166534">• 22 Members: 15 Lok Sabha + 7 Rajya Sabha</text>
  <text x="825" y="235" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Chairman: Appointed by Speaker</text>
  <text x="825" y="260" font-family="system-ui, sans-serif" font-size="12" fill="#334155">• Role: Examines CAG audit reports on PSUs,</text>
  <text x="835" y="280" font-family="system-ui, sans-serif" font-size="12" fill="#334155">evaluating commercial autonomy</text>
  <rect x="815" y="315" width="320" height="30" rx="6" fill="#dcfce7"/>
  <text x="975" y="335" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="600" fill="#15803d">Public Sector Commercial Audit</text>

  <!-- Bottom Panel: Invariant -->
  <rect x="50" y="390" width="1100" height="40" rx="8" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="600" y="415" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#0f172a">Common Invariant: Ministers CANNOT be elected to any of the three financial committees | 1-year tenure</text>
</svg>
```

### Accessible Text Twin (Screen Reader & Rapid Revision)
Parliament exercises forensic oversight over public money through three premier financial committees. The Public Accounts Committee (PAC), established in 1921, comprises 22 members (15 from Lok Sabha and 7 from Rajya Sabha) elected through proportional representation; by convention since 1967, its chairman is drawn from the Opposition, and it examines the audit reports of the Comptroller and Auditor General. The Estimates Committee, established in 1950 on John Mathai's recommendation, consists of 30 members drawn exclusively from the Lok Sabha, with zero Rajya Sabha representation; chaired by a ruling party member, it suggests administrative economies and efficiencies. The Committee on Public Undertakings (CoPU), established in 1964, comprises 22 members (15 Lok Sabha, 7 Rajya Sabha) and examines the commercial performance of Public Sector Undertakings. Ministers are strictly barred from membership in all three financial committees, ensuring independent legislative oversight.

### 45-Second Ballpoint Exam Sketch (For Mains Answer Writing)
1. Draw three horizontal boxes: (1) PAC: 22 Members (15 LS + 7 RS), Opposition Chair, CAG Reports audit. (2) Estimates: 30 Members (ALL 30 Lok Sabha, No RS), Continuous economy. (3) CoPU: 22 Members (15 LS + 7 RS), PSU commercial audit.
2. Bottom line: "Ministers strictly barred from all 3 committees. 1-year term."

---

## 3. Practice Questions & Canonical Model Answers

### 3-Marker Question 1: Mention the composition and origin of the Estimates Committee.
**Model Answer:**  
Setup in 1950 on the recommendation of Finance Minister John Mathai, it consists of 30 members, all elected exclusively from the Lok Sabha (the Rajya Sabha has no representation).

### 3-Marker Question 2: Why is the Public Accounts Committee called the 'friend, philosopher, and guide' of the CAG?
**Model Answer:**  
Because the PAC examines the audit reports submitted by the Comptroller and Auditor General (CAG), translating complex accounting discrepancies into legislative accountability with the CAG assisting committee hearings.

### 5-Marker Question: Compare the Public Accounts Committee with the Estimates Committee.
**Model Answer:**  
1. **Membership:** PAC has 22 members (15 Lok Sabha, 7 Rajya Sabha). Estimates Committee has 30 members, all from the Lok Sabha.
2. **Chairmanship:** By convention since 1967, the PAC chairman is selected from the Opposition. The Estimates Committee chairman is appointed from the ruling party.
3. **Timing and Nature of Scrutiny:** PAC conducts post-mortem audit of expenditure already incurred to detect illegality or waste. Estimates Committee examines proposed budget estimates to suggest economies and organizational improvements.
"""

with open("subjects/polity/01-blueprints/part-02-union-government/ch-22/00-committees-master-blueprint.md", "w", encoding="utf-8") as f:
    f.write(ch22_master)
with open("subjects/polity/01-blueprints/part-02-union-government/ch-22/overview.md", "w", encoding="utf-8") as f:
    f.write(ch22_overview)
with open("subjects/polity/01-blueprints/part-02-union-government/ch-22/22-001-financial-and-standing-committees.md", "w", encoding="utf-8") as f:
    f.write(ch22_atom_01)

print("Chapter 22 blueprints written successfully!")
