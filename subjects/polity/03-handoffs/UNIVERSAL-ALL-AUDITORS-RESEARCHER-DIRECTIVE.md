# Universal StudyForge Multi-Auditor & Researcher Dispatch Manifest
**Document ID:** SF-DISPATCH-UNIV-01B  
**Target Agents:** Auditor 1, Auditor 2, Auditor 3, Researcher Arena AI, Free Web Claude  
**Target Repository:** `F:/Code by Akshat/mppsc`  
**Active Working Branches:**
- Auditor 1: `arena/edcf8c4f-mp`
- Auditor 2: `arena/861081c9-mp`
- Auditor 3: `arena/74dbb66f-mp`
- Researcher Arena: `arena/457a4487-mp`
- Antigravity / Master Hub: `arena/fee670f7-mp`
**Subject Scope:** Indian Polity | Chapter 01B: Company Rule and Parliamentary Control (1765 to 1853)  
**Live Blueprint Review Studio:** `http://127.0.0.1:8092/subjects/polity/blueprint-studio.html`

---

## TABLE OF CONTENTS
1. Executive System Mandate & Sovereign Pipeline Laws
2. Repository Architecture & File System Registry
3. The Complete Chapter 01B Blueprint Specification (Atoms 01B.1 through 01B.4)
4. Comprehensive Cross-Book Gap Analysis (Laxmikanth, Basu, Pandey, Ghatna Chakra, Vision IAS)
5. Auditor 1 Mandate: Legal & Constitutional Jurisprudence Audit
6. Auditor 2 Mandate: Pedagogical Scaffolding & Visual Elevation
7. Auditor 3 Mandate: Structural Integrity & Cross-Domain Linkages
8. The Feedback Protocol: How Each Auditor Must Respond ("How to Make It Better")
9. The Researcher Agent Mandate: Historic-to-Current Excavation & Mains Question Bank
10. Copy-Ready Terminal & Chat Dispatch Prompts

---

## 1. EXECUTIVE SYSTEM MANDATE & SOVEREIGN PIPELINE LAWS

### 1.1 The Anti-Bureaucracy Law
The past month of development was hindered by circular multi-agent bureaucracy where agents wrote speculative audit memos about other agents' proposals without producing production-grade chapters. That era is permanently closed.

Under the **StudyForge Sovereign Operating System (SYSTEM.md)**:
1. **No Standalone Critique Memos:** No agent is permitted to write an audit memo that merely points out flaws without fixing them. Every auditor must either:
   - Directly edit the blueprint or production artifact in place, OR
   - Specify the exact drop-in text replacement and line coordinate.
2. **Single-Pass Review:** Auditors receive exactly ONE review round per chapter. Prolonged debate is prohibited.
3. **The Blocker Ladder:** An agent may never mark an item as `[BLOCKED]` due to unverified facts or design dilemmas. They must tag `[VERIFY]` or `[RESEARCH]`, log an inquiry ticket, and continue working.

### 1.2 The Punctuation Invariant: Zero-Dash Rule
- **Absolute Rule:** Never use an em-dash character or en-dash character anywhere in markdown, HTML, code, SVG labels, or terminal dispatches.
- Use standard ASCII hyphens (`-`), colons (`:`), parentheses, or structured bulleted lists.
- Every commit is guarded by `python tools/nodash.py`. Any violation results in an immediate build rejection.

### 1.3 Strict Canonical Attribution Invariant
- Never cite, reference, or mention informal YouTube coaching handles or unverified study blogs.
- All legal, constitutional, and historical data must derive exclusively from:
  1. Official Constituent Assembly Debates (CAD) reports.
  2. The Constitution of India (Official Ministry of Law and Justice publication).
  3. Canonical academic texts: M. Laxmikanth (8th Edition), Dr. Durga Das Basu, Dr. J.N. Pandey, and Granville Austin.
  4. Standard State PSC archives (MPPSC past 15-year papers, UPPSC, BPSC, Ghatna Chakra 2026).

---

## 2. REPOSITORY ARCHITECTURE & FILE SYSTEM REGISTRY

The repository is organized under a modular, subject-isolated folder hierarchy. Every subfolder contains a dedicated `_temp/` isolation directory to prevent Git collisions during parallel operations.

```
mppsc/
├── SYSTEM.md                          <- Universal operational constitution
├── LEDGER.json                        <- Single source of truth for chapter states
├── .forge/
│   ├── no-stop-protocol.md            <- [TAG] system and continuation ladders
│   ├── skills/                        <- 5 core standardized skills (SKILL-01 to 05)
│   └── BOOT_PROMPTS.md                <- Standing boot prompts for all agent personas
│
└── subjects/
    └── polity/
        ├── 00-source-vault/           <- Raw extracted textbook chunks and key-maps
        │   ├── keymap-01b.md          <- 63 cataloged atomic facts
        │   ├── laxmikanth-8e-ch01-company-rule.json
        │   └── chapter-01b-cross-book-gap-analysis.md
        │
        ├── 01-blueprints/             <- 100% complete pedagogical specifications
        │   └── part-01/ch-01b/
        │       ├── 00-chapter-01b-master-blueprint.md
        │       └── atoms/
        │           ├── 01B.1-diwani-and-dual-government.md
        │           ├── 01B.2-regulating-act-1773.md
        │           ├── 01B.3-pitts-india-act-1784.md
        │           └── 01B.4-charter-acts-1793-1853.md
        │
        ├── 02-production/             <- Compiled publication chapters
        │   ├── _temp/                 <- Isolated builder fragments (stations 1-2, 3-4, 5-6)
        │   └── 01b-company-rule.html  <- Merged production output
        │
        ├── 03-handoffs/               <- Inter-agent task cards and review packets
        │   ├── HANDOFF-01B-GATE1.md
        │   └── UNIVERSAL-ALL-AUDITORS-RESEARCHER-DIRECTIVE.md
        │
        └── 04-research/               <- Empirical gap research and fact-check sheets
            ├── requests/              <- Research tickets for Researcher Agent
            └── responses/             <- Multi-part research replies
```

---

## 3. THE COMPLETE CHAPTER 01B BLUEPRINT SPECIFICATION

Chapter 01B covers the transformation of the British East India Company from commercial merchants to sovereign administrators under parliamentary control between 1765 and 1853.

### 3.1 Atom 01B.1: Diwani Grant 1765 and Dual Government (1765 to 1772)
- **Scope & Fact IDs:** F-01B-001 to F-01B-004.
- **Trigger:** Battle of Buxar (October 1764) and Treaty of Allahabad (August 1765) with Mughal Emperor Shah Alam II.
- **Mechanism:** Robert Clive instituted Dual Government. The Company seized Diwani (fiscal revenue and civil justice) for an annual imperial tribute of 26 Lakh rupees, while the puppet Nawab retained Nizamat (military defense, police, criminal justice).
- **Outcome:** Total separation of fiscal power from governing accountability. Rampant extortion and private trade caused the catastrophic 1770 Bengal Famine (killing 10 million people, one-third of Bengal population), driving the Company into insolvency and compelling British parliamentary intervention.
- **Visual Scaffolding:** Dual-Authority Friction Swimlane SVG (Company Navy `#1e3a8a` vs Nawab Crimson `#991b1b`) with 6-step numbered reading path and 85-word accessible text twin.
- **Exam Practical Sketch:** 45-second ballpoint diagram featuring two rectangular authority boxes, an arrow labeled "Power Without Responsibility", and a downward result bracket.
- **Model Answers:** Complete 3-marker (Diwani definition), 5-marker (Consequences of Dual Government), and 11-marker (Transformation from merchants to territorial rulers 1757-1765).

### 3.2 Atom 01B.2: Regulating Act of 1773 & Judicial Crisis (1773 to 1781)
- **Scope & Fact IDs:** F-01B-005 to F-01B-024.
- **Trigger:** EIC approached British Parliament for a 1 Million Pound loan to avert bankruptcy while returning "Nabobs" flaunted immense wealth.
- **Mechanism:** Lord North enacted the Regulating Act of 1773 (13 Geo. III c. 63). Governor of Bengal elevated to Governor-General of Bengal (Warren Hastings). Created 4-member Executive Council (Philip Francis, John Clavering, George Monson, Richard Barwell) governed strictly by majority vote. Created Supreme Court at Calcutta (1774) with Chief Justice Sir Elijah Impey and 3 puisne judges (Chambers, Lemaistre, Hyde). Prohibited private trade and bribes.
- **The Judicial Flashpoint:** Jurisdictional collision between Council and Supreme Court. Impey applied English common law to native zamindars:
  1. *Raja Nand Kumar (1775):* Accused Hastings of corruption; tried for forgery under English statute, sentenced to death, and executed ("Judicial Murder").
  2. *Patna Case (1777-1779):* Provincial judicial officers arrested by Supreme Court for enforcing native inheritance custom.
  3. *Kasijora Case (1779):* Hastings ordered Company troops to intercept court marshals, triggering an armed standoff.
- **The Legislative Fix:** Amending Act of 1781 (Act of Settlement). Granted official immunity to Governor-General and Council for official acts; barred the Supreme Court from revenue collection matters; mandated preservation of indigenous personal laws (Hindu and Mohammedan laws).
- **Visual Scaffolding:** Courtroom Drama & Jurisdictional Separation Storyboard SVG featuring a central division between Council Chamber and Court Bench with the three conflict nodes and the 1781 immunity shield.
- **Contemporary Bridge:** Early origin of official immunity under **Article 361** and separation of judiciary from executive under **Article 50**.

### 3.3 Atom 01B.3: Pitt's India Act of 1784 & Act of 1786
- **Scope & Fact IDs:** F-01B-025 to F-01B-036.
- **Trigger:** Collapse of Fox's East India Bill in the House of Lords; 24-year-old William Pitt the Younger assumed premiership and enacted a structural compromise between corporate trade and state sovereignty.
- **Mechanism:** System of Double Government. Court of Directors (24 members) retained commercial trade and civil appointments. A new 6-member Crown body, the Board of Control (Chancellor of Exchequer, Secretary of State, 4 Privy Councilors), assumed supreme superintendence over political, military, and revenue affairs. Indian territories termed "British possessions in India". Executive Council reduced from 4 to 3 members to eliminate voting deadlocks.
- **Cornwallis Settlement (1786):** Lord Cornwallis accepted Governor-Generalship only on two conditions: legal power to override council in extraordinary emergencies, and appointment as Commander-in-Chief. Parliament yielded via the Act of 1786.
- **Visual Scaffolding:** Dual-Channel Power Architecture Swimlane SVG showing parallel London tracks converging on Calcutta with the 1786 executive veto badge.

### 3.4 Atom 01B.4: The Charter Acts (1793, 1813, 1833, 1853)
- **Scope & Fact IDs:** F-01B-037 to F-01B-063.
- **1793:** Extended override powers; renewed trade monopoly 20 years; mandated Board of Control salaries be drawn from Indian revenues (legal foundation of the economic drain).
- **1813:** Industrial Revolution lobby broke Company trade monopoly in India; retained monopoly only in tea and China trade; Crown sovereignty asserted; Christian missionaries permitted; 1 Lakh rupees allocated annually for native education; local municipal taxing power granted.
- **1833 (Saint Helena Act):** Zenith of centralization. Governor-General of Bengal redesignated Governor-General of India (Lord William Bentinck). Bombay and Madras stripped of independent legislative powers. Company commercial functions terminated completely; Company converted into an administrative trustee for the Crown. Added 4th Law Member to Council (Lord Macaulay). Mandated First Law Commission (1834) initiating Indian Penal Code codification. Section 87 prohibited racial and religious disqualification from public office (precursor to Article 16). Attempted open civil service competition (blocked by Directors).
- **1853:** Watershed constitutional statute. Separated executive and legislative functions of the Council. Created 12-member Indian Central Legislative Council (Mini-Parliament) by adding 6 Legislative Councilors. Introduced local provincial representation (4 members appointed by Madras, Bombay, Bengal, Agra). Introduced meritocratic open competitive examination for civil services (Macaulay Committee Report 1854). Renewed Company governance without a fixed twenty-year lease, preparing the ground for direct Crown assumption.
- **Visual Scaffolding:** 4-Stage Centralization Ladder & Parliamentary Embryo Stepper SVG with an accessible text twin and 4-step exam sketch.

---

## 4. COMPREHENSIVE CROSS-BOOK GAP ANALYSIS

Our forensic comparison across the physical textbook corpus in `polity/resource/` reveals the following critical coverage discrepancies:

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│                      CROSS-BOOK COVERAGE HEATMAP (CHAPTER 01B)                   │
├────────────────────────┬─────────────┬─────────────┬─────────────┬───────────────┤
│ Topic / Mechanism      │ Laxmikanth  │ D.D. Basu   │ J.N. Pandey │ Ghatna Chakra │
├────────────────────────┼─────────────┼─────────────┼─────────────┼───────────────┤
│ 1765 Treaty Terms      │ Partial (C) │ High (B)    │ Low (D)     │ Tested (A)    │
│ 1770 Bengal Famine     │ Missing (F) │ Low (D)     │ Low (D)     │ Missing (F)   │
│ 1773 Council Names     │ Missing (F) │ High (A)    │ Medium (B)  │ Partial (C)   │
│ Nand Kumar Trial Story │ Missing (F) │ High (A)    │ High (A)    │ Missing (F)   │
│ Patna & Kasijora Cases │ Missing (F) │ High (A)    │ High (A)    │ Missing (F)   │
│ 1781 Immunity Clause   │ Bullet (B)  │ Juridical(A)│ Juridical(A)│ Tested (A)    │
│ Double vs Dual Govt    │ Confusing(C)│ High (A)    │ High (A)    │ Heavy MCQ (A) │
│ Cornwallis 1786 Veto   │ Bullet (B)  │ Medium (B)  │ Low (D)     │ Tested (B)    │
│ 1813 Tea/China Caveat  │ High (A)    │ Medium (B)  │ Low (D)     │ Heavy MCQ (A) │
│ 1833 Commercial Death  │ High (A)    │ High (A)    │ Medium (B)  │ Heavy MCQ (A) │
│ 1833 Sec 87 Equality   │ Missing (F) │ High (A)    │ High (A)    │ Tested (B)    │
│ 1853 Mini-Parliament   │ Bullet (B)  │ High (A)    │ Medium (B)  │ Heavy MCQ (A) │
│ 1853 Local Rep Cities  │ High (A)    │ High (A)    │ Low (D)     │ Heavy MCQ (A) │
│ 1854 Macaulay Comm.    │ Bullet (B)  │ Medium (B)  │ Low (D)     │ Heavy MCQ (A) │
└────────────────────────┴─────────────┴─────────────┴─────────────┴───────────────┤
  Legend: (A) Exhaustive / Primary Focus; (B) Standard Summary; (C) Partial / Vague;
          (D) Minimal Mention; (F) Completely Missing from Book.
```

### Strategic Lesson for StudyForge
Laxmikanth is deficient in institutional storytelling and constitutional linkages; D.D. Basu is deficient in state exam answer structuring and visual diagrams; Ghatna Chakra provides the exact testable points but lacks narrative coherence. 

Our blueprint reconciles these deficiencies by taking Basu's jurisprudence, Laxmikanth's clarity, Ghatna Chakra's empirical rigor, and our custom SVG storytelling architecture.

---

## 5. AUDITOR 1 MANDATE: LEGAL & CONSTITUTIONAL JURISPRUDENCE AUDIT

**Target Agent:** Auditor 1  
**Branch:** `arena/edcf8c4f-mp`  
**Reference Document:** `subjects/polity/01-blueprints/part-01/ch-01b/`  
**Core Objective:** Ensure legal accuracy, statutory clause verification, and doctrinal continuity with the Constitution of India.

### Specific Audit Tasks for Auditor 1:
1. **Statutory Nomenclature Check:**
   - Verify that enactments prior to 1833 are consistently identified as "Regulations" made by the Governor-General in Council for Bengal, and enactments from 1833 onwards are identified as "Acts" of the Governor-General in Council exercising all-India jurisdiction.
2. **Judicial Immunity Doctrine:**
   - Audit the formulation of the 1781 Act of Settlement provisions in Atom 01B.2. Verify that the exemption granted to Warren Hastings and his councilors from the jurisdiction of the Supreme Court for official actions accurately reflects Section 1 of 21 Geo. III c. 70, and verify its direct link to modern **Article 361**.
3. **Personal Law Jurisdiction:**
   - Verify that the mandate of the 1781 statute requiring the Supreme Court to administer Mohammedan law to Muslims and Hindu law to Hindus is accurately framed, noting its historical importance as the origin of statutory personal law in British India.
4. **Charter Act 1833 Section 87 Audit:**
   - Ensure Section 87 is explicitly cited as the historic progenitor of **Article 16(2)** (equality of opportunity in public employment). Confirm that the blueprint correctly notes that the Court of Directors blocked the open competition rules in 1833, delaying actual implementation to 1853.
5. **Separation of Powers in 1853:**
   - Audit the institutional composition of the 12-member Indian Central Legislative Council under the Charter Act of 1853. Ensure the exact breakdown is maintained: Governor-General, Commander-in-Chief, 4 Executive Councilors, Chief Justice of Supreme Court, 1 puisne judge, and 4 provincial representatives (Madras, Bombay, Bengal, Agra).

---

## 6. AUDITOR 2 MANDATE: PEDAGOGICAL SCAFFOLDING & VISUAL ELEVATION

**Target Agent:** Auditor 2  
**Branch:** `arena/861081c9-mp`  
**Reference Document:** `subjects/polity/01-blueprints/part-01/ch-01b/`  
**Live Studio URL:** `http://127.0.0.1:8092/subjects/polity/blueprint-studio.html`  
**Core Objective:** Evaluate the 3 visual representation options for each atom, optimize cognitive flow, and elevate model answers to top coaching standards.

### Specific Audit Tasks for Auditor 2:
1. **Interactive Visual Options Review:**
   - Open `blueprint-studio.html` on port 8092.
   - For Atom 01B.1, evaluate Option A (Table) vs Option B (Dual-Authority Swimlane SVG) vs Option C (Trade Radial). Validate whether Option B is truly the most intuitive for a beginner student.
   - For Atom 01B.2, evaluate Option B (Courtroom Drama Storyboard) and verify that the 3 flashpoints (Nand Kumar, Patna, Kasijora) are visually unmistakable without reading the text.
   - For Atom 01B.3, evaluate Option B (Dual-Channel Power Architecture) and ensure the contrast between Crown authority (Navy) and Company trade (Amber) is sharp and memorable.
   - For Atom 01B.4, inspect Option B (4-Stage Centralization Ladder) and check if the transition to the 1853 Mini-Parliament is obvious.
2. **60-Second Visual Blind Test:**
   - Apply the blind test rule: If a candidate views only the diagram without surrounding prose, can they retell the institutional mechanism? If not, suggest precise visual label additions.
3. **45-Second Exam Sketch Feasibility:**
   - Verify that every sketch block can realistically be drawn with a single ballpoint pen on unruled paper within 45 seconds during the actual MPPSC Mains examination.
4. **Word Limit & Model Answer Polish:**
   - Check word discipline across all model answers:
     - 3-marker: Strictly 15 to 20 words.
     - 5-marker: Strictly 50 to 60 words, structured into 2 or 3 distinct sub-points.
     - 11-marker: Exactly 200 words, structured with an introduction, analytical core, and forward-looking conclusion.

---

## 7. AUDITOR 3 MANDATE: STRUCTURAL INTEGRITY & CROSS-DOMAIN LINKAGES

**Target Agent:** Auditor 3  
**Branch:** `arena/74dbb66f-mp`  
**Reference Document:** `subjects/polity/01-blueprints/part-01/ch-01b/00-chapter-01b-master-blueprint.md`  
**Core Objective:** Audit macro-coherence, cross-subject linkages (History and Economy), and verification of the Mega Comparison Matrix.

### Specific Audit Tasks for Auditor 3:
1. **Chronological & Macro-Historical Integrity:**
   - Verify that the chronological master timeline in `00-chapter-01b-master-blueprint.md` contains zero gaps or overlapping dates between 1765 and 1853.
2. **Cross-Subject Bridges:**
   - Modern History Link: Cross-reference the 1765 Treaty of Allahabad and 1784 Pitt's India Act with British expansion policies in `history/` (Subsidiary Alliance, Permanent Settlement 1793).
   - Economics Link: Ensure the economic mechanism of the Company drain (1793 Board salaries paid from Indian revenues, 1813 commercial opening for Manchester cottons) connects conceptually with the public finance and foreign trade modules in `economy/`.
3. **Mega Comparison Matrix Forensic Audit:**
   - Check every cell of the 6-pillar comparison matrix (Executive Head, Council Strength, Crown Oversight, Commercial Status, Legislative Power, Civil Service) across the 1773, 1784, 1833, and 1853 Acts. Ensure zero ambiguous entries.

---

## 8. THE FEEDBACK PROTOCOL: HOW EACH AUDITOR MUST RESPOND

To eliminate debate, every auditor must format their response using the **Sovereign Feedback Template**. 

Auditors must submit their review into:
`subjects/polity/03-handoffs/AUDITOR-[NUMBER]-REVIEW-01B.md`

### Standard Review Response Format:

```markdown
# Auditor [Number] Review & Elevation Report: Chapter 01B

FROM: Auditor [1 / 2 / 3]
BRANCH: [Agent Branch]
TARGET FILE: subjects/polity/01-blueprints/part-01/ch-01b/00-chapter-01b-master-blueprint.md
VERDICT: [APPROVED | APPROVED_WITH_PATCHES]

## 1. Concrete Line-by-Line Improvements
- Location: Atom 01B.[X], Station [Y], Line [Z]
  Current Text: "[Exact text]"
  Upgraded Replacement: "[Exact replacement prose]"
  Reason: [Factual accuracy / pedagogical clarity / exam precision]

## 2. Visual & SVG Enhancements
- Atom 01B.[X]: [Specific visual label or arrow adjustment]

## 3. How to Make It Even Better (Strategic Recommendations)
- [Actionable pedagogical advice for production compilation]

## 4. Verification Check
- nodash.py: CLEAN (0 dashes)
- Fact IDs: All confirmed
```

---

## 9. THE RESEARCHER AGENT MANDATE: HISTORIC-TO-CURRENT EXCAVATION & MAINS QUESTION BANK

**Target Agent:** Researcher Arena AI (`arena/457a4487-mp`) and Free Web Claude Chat  
**Ticket ID:** `RES-POL-01B-MAINS-AND-ARCHIVES`  
**Output Target:** `subjects/polity/04-research/responses/RES-01B-MAINS-AND-ARCHIVES/` (split into `part-1.md`, `part-2.md`, `part-3.md`)

The Researcher Agent must conduct exhaustive empirical research across two primary domains:

### Domain A: 15-Year Past Examination Mains Question Archive
Excavate all questions asked on the 1765 to 1853 Company Rule era from the past 15 to 20 years across:
1. **MPPSC State Service Mains Exam** (Paper 2, Unit 1 / Unit 2).
2. **UPSC Civil Services Examination** (GS Paper 2 & Law Optional Paper 1).
3. **UPPSC Combined State Upper Subordinate Mains**.
4. **BPSC (Bihar PSC) & RAS (Rajasthan PSC)**.

For every single question found, record:
- Year of Examination and Examination Body.
- Question Type (3-marker / 5-marker / 11-marker or UPSC 10/15/20-marker).
- Exact Wording of Question in English.
- Evaluated Coaching Model Answer (from Vision IAS, OnlyIAS, Drishti IAS, or Ghatna Chakra).
- Exam Trap or Frequent Deduction Point noted by evaluators.

### Domain B: Historical Archival Excavation & Landmark Incident Dossiers
Provide the exhaustive factual narrative for three historic crisis events:
1. **The Trial of Raja Nand Kumar (1775):**
   - The trigger: Nand Kumar's charges of bribery against Warren Hastings before the Executive Council.
   - Hastings's countermove: Arrest of Nand Kumar under the charge of executing a forged bond (the Bulaki Das bond).
   - The court proceedings: Composition of the bench (Elijah Impey, Chambers, Lemaistre, Hyde), applicability of the English Forgery Act of 1728 to Calcutta native inhabitants.
   - The outcome: Execution by hanging in August 1775, subsequent impeachment charges against Hastings and Impey in British Parliament (Macaulay's essay and Burke's speeches).
2. **The Patna Case (1777-1779) & Kasijora Case (1779):**
   - Detailed breakdown of how the Supreme Court asserted jurisdiction over the provincial revenue councils, and how Hastings deployed the 3rd Regiment of Bengal Native Infantry to arrest the court sheriff.
   - The statutory compromise: Full terms of the 1781 Act of Settlement.
3. **The First Law Commission of India (1834):**
   - Macaulay's terms of reference under Section 53 of the Charter Act 1833.
   - Drafting of the Indian Penal Code (submitted 1837, enacted 1860) and Lex Loci report on civil law.

### Multi-Part Delivery Instructions for Researcher:
- **Part 1:** Complete Mains Question Bank (MPPSC, UPSC, State PSCs) with model answers.
- **Part 2:** Full Judicial Conflict Dossier (Nand Kumar, Patna, Kasijora, Act of Settlement 1781).
- **Part 3:** Codification & Civil Service Dossier (First Law Commission 1834, Macaulay Committee 1854).
- End each part with: `--- END OF PART [N]. REPLY "CONTINUE PART [N+1]" ---`.

---

## 10. COPY-READY TERMINAL & CHAT DISPATCH PROMPTS

### 10.1 Prompt for AUDITOR 1 (Legal Jurisprudence)
```text
You are Auditor 1 (Polity & Legal Jurisprudence). Branch: arena/edcf8c4f-mp
Repo: F:/Code by Akshat/mppsc
1. Run git pull origin arena/fee670f7-mp
2. Read subjects/polity/03-handoffs/UNIVERSAL-ALL-AUDITORS-RESEARCHER-DIRECTIVE.md (Section 5)
3. Inspect Chapter 01B blueprints in subjects/polity/01-blueprints/part-01/ch-01b/
4. Audit: Statutory nomenclature (Regulations vs Acts), 1781 official immunity link to Article 361, Section 87 link to Article 16, and 1853 council composition.
5. Submit your review in subjects/polity/03-handoffs/AUDITOR-1-REVIEW-01B.md using the Section 8 template.
6. Zero em-dashes and zero en-dashes. Commit and push cleanly.
```

### 10.2 Prompt for AUDITOR 2 (Pedagogy & Style)
```text
You are Auditor 2 (Pedagogical Scaffolding & Visuals). Branch: arena/861081c9-mp
Repo: F:/Code by Akshat/mppsc
1. Run git pull origin arena/fee670f7-mp
2. Open http://127.0.0.1:8092/subjects/polity/blueprint-studio.html to inspect Chapter 01B visually.
3. Read subjects/polity/03-handoffs/UNIVERSAL-ALL-AUDITORS-RESEARCHER-DIRECTIVE.md (Section 6)
4. Audit: Evaluate the 3 visual options per atom, test 60-second retell clarity, check 45-second sketches, and enforce model answer word limits (3m: 15-20w, 5m: 50-60w, 11m: 200w).
5. Submit your review in subjects/polity/03-handoffs/AUDITOR-2-REVIEW-01B.md with direct visual improvements.
6. Zero em-dashes and zero en-dashes. Commit and push cleanly.
```

### 10.3 Prompt for AUDITOR 3 (Structural Integrity)
```text
You are Auditor 3 (Structural Integrity & Cross-Domain Links). Branch: arena/74dbb66f-mp
Repo: F:/Code by Akshat/mppsc
1. Run git pull origin arena/fee670f7-mp
2. Read subjects/polity/03-handoffs/UNIVERSAL-ALL-AUDITORS-RESEARCHER-DIRECTIVE.md (Section 7)
3. Audit: Inspect 00-chapter-01b-master-blueprint.md, verify timeline continuity (1765-1853), check cross-domain linkages to history/ and economy/, and verify every cell of the Mega Comparison Matrix.
4. Submit your review in subjects/polity/03-handoffs/AUDITOR-3-REVIEW-01B.md.
5. Zero em-dashes and zero en-dashes. Commit and push cleanly.
```

### 10.4 Prompt for RESEARCHER AGENT (Arena AI or Free Web Claude)
```text
You are Principal Legal and Historical Researcher. Ticket: RES-POL-01B-MAINS-AND-ARCHIVES
Repo: F:/Code by Akshat/mppsc, Branch: arena/457a4487-mp
Read subjects/polity/03-handoffs/UNIVERSAL-ALL-AUDITORS-RESEARCHER-DIRECTIVE.md (Section 9)

Execute research in logical parts:
PART 1: Complete 15-Year Mains Question Bank (MPPSC, UPSC, UPPSC, BPSC) on Company Rule (1765 to 1853) with standard coaching model answers and evaluation traps.
PART 2: Full Archival Dossiers on Nand Kumar trial (1775), Patna Case, Kasijora Case, and Act of Settlement 1781.
PART 3: Codification and Civil Service Dossier (First Law Commission 1834, Macaulay Committee 1854).

Format: Structured tables, exact citations, confidence tiers. Zero em-dashes and zero en-dashes.
Complete PART 1 first, ending with: "--- END OF PART 1. REPLY CONTINUE PART 2 ---".
```

