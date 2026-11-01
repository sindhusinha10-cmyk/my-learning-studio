# Master End-to-End Execution Plan: Gap Closure & Rapid Revision Suite

**Date**: November 2026  
**Objective**: Complete the remaining phases of the MPPSC / UPSC Indian Polity masterwork in a single, coordinated execution pipeline.  
**Standard**: Senior civil servant publication grade. Zero conversational AI filler. Strict adherence to the Zero-Dash Rule (`\u2014`, `\u2013` strictly prohibited) and canonical constitutional authorities.

---

## 1. Architectural Strategy & Structural Reorganization

To ensure maximum instructional clarity and rapid retention:
1. **Core Syllabus (Modules 1 to 5, Chapters 01 to 29)**: The foundational, comprehensive treatise on Indian Constitutional Law, Central and State Institutions, Local Governance, and Special Provisions.
2. **Capstone Module (Module 6: Rapid Revision & Compendium Suite)**: Placed deliberately at the conclusion of the volume. This section gathers high-yield constitutional reference instruments designed for quick consolidation and Mains answer synthesis:
   * **Compendium 01 (`REV-01`)**: Viceroys and Governors-General of India (1773 to 1950)
   * **Compendium 02 (`REV-02`)**: Master Concordance of All Constitutional Articles (Articles 1 to 395)
   * **Compendium 03 (`REV-03`)**: Complete Constitutional Amendments Register (1st to 106th)
   * **Compendium 04 (`REV-04`)**: Landmark Supreme Court Jurisprudence & Constitutional Doctrines
   * **Compendium 05 (`REV-05`)**: Madhya Pradesh Constitutional & Administrative Compendium
   * **Compendium 06 (`REV-06`)**: Constitutional, Statutory & Regulatory Bodies Comparative Matrix

---

## 2. Directory Structure & Modular Workspaces

Every workstream operates inside dedicated, isolated directories within `polity/work/` to eliminate merge collisions and facilitate automated verification:

```
polity/work/
├── 01/ to 19/               # Existing chapter workspaces
├── 20/                      # Ch 20: Central Council of Ministers rewrite
├── 21/                      # Ch 21: Parliament of India overhaul (G-04, G-23, G-34)
├── 22/                      # Ch 22: Supreme Court & Judicial Review (G-35)
├── 23/                      # Ch 23: The Governor & State Executive
├── 24/                      # Ch 24: Chief Minister, State Council & Commissions (G-05 to G-11)
├── 25/                      # Ch 25: State Legislature & Subordinate Judiciary (G-01, G-02, G-10)
├── 26/                      # Ch 26: Elections, Political Dynamics & Language (G-13 to G-19)
├── 27/                      # Ch 27: Panchayati Raj, Municipalities & PESA (G-03, G-12, G-14, G-16, G-21)
├── 28/                      # Ch 28: Constitutional & Non-Constitutional Bodies (G-36)
├── 29/                      # Ch 29: Special Provisions for States & Scheduled Tribes (G-20, G-27, G-30)
├── gaps/                    # Fact-level and subject gap resolution registers (G-01 to G-36)
├── figures-remediation/     # Refactoring workspace for the 52 contract-failing SVG figures
└── revision/                # Capstone Module 6 Workspaces:
    ├── 01-viceroys/         # 20-entry canonical table, imperial acts, MP treaties/revolts
    ├── 02-all-articles/     # Articles 1 to 395 part-by-part concordance
    ├── 03-amendments/       # 1st to 106th Amendments exhaustive register
    ├── 04-sc-doctrines/     # 15 core doctrines & constitution bench quorums
    ├── 05-mp-compendium/    # MP High Court, Governors, CMs, PESA rules, Lokayukta
    └── 06-bodies-matrix/    # 25 national and MP bodies comparative matrix
```

---

## 3. Four-Phase Master Execution Sequence

### PHASE 1: Remediation of Built Surfaces (Chapters 01 to 19 + Figures)

#### Sub-Phase 1.1: Chapter 01 Stage Gate Resolution (`polity/work/01/`)
* **Objective**: Elevate Chapter 01 audit score from 75/100 Conditional Pass to >= 90/100 Clean Pass.
* **Deliverables**:
  1. Authoritative resolution of 1773 proposal column: Retain statutory enacted text as primary; isolate Burgoyne/North secret committee report in a Trigger card.
  2. Integration of 1858 CP military troop stations (Mhow, Jabalpur, Sagar) into Ledger D (Madhya Pradesh Special Jurisprudence).
  3. Close movement and MP row authority gaps identified in Audit 04.

#### Sub-Phase 1.2: Close Fact-Level Gaps G-22 to G-33 in Built Chapters (`polity/work/gaps/`)
* **G-22**: Second Schedule emoluments (Pres, Govs, Judges, CAG) explicitly integrated into Ch 12, 13, 16, 17.
* **G-23**: Lok Sabha strength (545 composition: 530+13+2, 104th Amendment change) integrated into Ch 13.
* **G-24**: 26th Amendment (abolition of privy purses) integrated into Ch 12.
* **G-27**: Article 244A (autonomous state within Assam, 22nd Amendment) integrated into Ch 14.
* **G-28**: Article 224A (retired judges sitting in High Court) integrated into Ch 17.
* **G-29**: Article 335 (claims of SC/ST to services) integrated into Ch 09.
* **G-30**: Article 371J (Hyderabad-Karnataka region, 98th Amendment) integrated into Ch 14.
* **G-31**: Article 129 & 215 (contempt jurisdiction named by article) in Ch 16, 17.
* **G-32**: Article 122 & 212 (bar on court inquiries into proceedings) in Ch 13, 15.
* **G-33**: Article 105 & 194 (parliamentary & legislative privileges named by article) in Ch 13, 15.

#### Sub-Phase 1.3: SVG Figure Contract Remediation (`polity/work/figures-remediation/`)
* **Objective**: Refactor all 52 contract-failing figures identified in `00-VISUAL-GSD.md`.
* **Standard**: Strict proportional viewBox, responsive CSS variables, semantic layouts (`tree`, `flow`, `ladder`, `cascade`, `delta`, `bench`), zero static box wrappers.

---

### PHASE 2: Production Rewrite of State, Local & Special Bodies (Chapters 20 to 29)

#### Sub-Phase 2.1: Chapter 20 (Central Council of Ministers)
* Expand from 879-word stub to ~5,500 words.
* Cabinet Committees (CCS, ACC, CCPA, CCEA); Kitchen Cabinet vs Constitutional Council.
* Collective responsibility (Article 75(3)) vs Individual responsibility (Article 75(2)).

#### Sub-Phase 2.2: Chapter 21 (Parliament of India)
* Expand from 1,137-word stub to ~12,000 words.
* Close **G-04** (Indian Parliamentary Group, IPU membership, CPA).
* Close **G-34** (Parliamentary committees depth: PAC, Estimates, CoPU, Departmentally Related Standing Committees).
* Bicameral legislative procedure, Money vs Finance Bills (Art 109, 110, 117), Anti-defection (10th Schedule, Kihoto Hollohan).

#### Sub-Phase 2.3: Chapter 22 (Supreme Court & Judicial System)
* Expand from 1,131-word stub to ~9,000 words.
* Close **G-35** (Supreme Court case law post-2021, collegium evolution, NJAC, master of roster, curative petition Art 137).

#### Sub-Phase 2.4: Chapters 23 & 24 (State Executive & Commissions)
* Governor constitutional vs situational discretion (Article 163, Shamsher Singh, Nabam Rebia).
* MP Governors historical register (Pattabhi Sitaramayya to present).
* Close **G-05** (State Human Rights Commission), **G-08** (NIA), **G-09** (NDMA), **G-11** (Law Commission of India).

#### Sub-Phase 2.5: Chapters 25 & 26 (State Legislature, High Court & Subordinate Judiciary)
* MP Vidhan Sabha structure and committees.
* MP High Court at Jabalpur (history, benches at Gwalior and Indore, judicial hierarchy).
* Close **G-01** (Consumer commissions), **G-02** (Lok Adalats, family courts, permanent Lok Adalats), **G-10** (Bar Council of India).

#### Sub-Phase 2.6: Chapter 27 (Local Self-Government & PESA)
* Expand from 684-word stub to ~8,500 words.
* MP was 1st state to implement 73rd Amendment (MP Panchayati Raj Act 1993).
* Close **G-03** (Part IXB Co-operative Societies, 97th Amendment).
* PESA Act 1996 in MP scheduled areas (Gram Sabha powers, minor forest produce, land alienation prevention).

#### Sub-Phase 2.7: Chapter 28 (Constitutional & Non-Constitutional Bodies)
* Close **G-06** (NCPCR), **G-07** (NCM), **G-12** (NCRWC Venkatachaliah Commission), **G-36** (depth across 14 non-constitutional bodies).
* MPPSC (Article 315), State Election Commission, MP Lokayukta Act 1981.

#### Sub-Phase 2.8: Chapter 29 (Elections, Parties, Language & Special Provisions)
* Close **G-13** (Regional parties), **G-14** (Pressure groups), **G-15** (Voting behaviour), **G-16** (National integration), **G-17** (Official language Part XVII), **G-18** (Coalition government), **G-19** (Corrupt practices under RPA 1951), **G-20** (Special provisions Articles 371A to 371J), **G-21** (Contracts and suits Articles 299 and 300).

---

### PHASE 3: Module VI :  The Rapid Revision & Compendium Suite (Final Capstone Part)

#### Sub-Phase 3.1: Compendium 01 :  Viceroys and Governors-General of India (1773 to 1950)
* **Workspace**: `polity/work/revision/01-viceroys/`
* **Content**: Canonical 20-entry reference dossier covering Warren Hastings (1773) to C. Rajagopalachari (1950).
* **Core Dimensions**: Institutional nomenclature shifts, imperial statutes passed, Central India / MP treaties and revolts (Salbai, Sleemanabad, Rani Lakshmibai, Shankar Shah, Turia Jungle Satyagraha, Charan Paduka), high-yield MPPSC traps.
* **Visuals**: 4 SVG figures (Timeline, Dual Machinery Tree, MP Impact Matrix, 45-Sec Ballpoint Sketch) + 4 Omni Flow engraving plates.

#### Sub-Phase 3.2: Compendium 02 :  Master Article Concordance (Articles 1 to 395)
* **Workspace**: `polity/work/revision/02-all-articles/`
* **Content**: Part-by-part comprehensive concordance covering all 22 original parts and subsequent parts (IVA, IXA, IXB, XIVA).
* **Columns**: Article Number, Constitutional Margin Note, Statutory Essence, Amending Acts, Landmark Supreme Court Cases, MPPSC Prelims/Mains Frequency Tag.

#### Sub-Phase 3.3: Compendium 03 :  Complete Constitutional Amendments Register (1st to 106th)
* **Workspace**: `polity/work/revision/03-amendments/`
* **Content**: Chronological register of all 106 Amendment Acts.
* **Columns**: Act Title & Year, Articles Added / Substituted / Repealed, Catalyst & Constitutional Objective, Major Judicial Challenges (e.g. 24th/25th in Kesavananda, 42nd in Minerva Mills, 99th NJAC, 103rd EWS).

#### Sub-Phase 3.4: Compendium 04 :  Landmark Supreme Court Jurisprudence & Doctrines
* **Workspace**: `polity/work/revision/04-sc-doctrines/`
* **Content**: 15 Core Doctrines with Case Law, Bench Strength, and Ratio Decidendi.
* **Doctrines Covered**: Severability, Eclipse, Waiver, Basic Structure, Due Process of Law, Essential Religious Practices, Public Trust, Pith and Substance, Colorable Legislation, Territorial Nexus, Harmonious Construction, Constitutional Morality, Curative Jurisdiction.

#### Sub-Phase 3.5: Compendium 05 :  Madhya Pradesh Constitutional & Administrative Compendium
* **Workspace**: `polity/work/revision/05-mp-compendium/`
* **Content**:
  * MP High Court at Jabalpur (Charter, Chief Justices, jurisdiction of Indore and Gwalior benches).
  * MP Governors & Chief Ministers (chronological table with key constitutional events).
  * MP State Election Commission (first in India post-73rd Amendment).
  * MPPSC structure and powers under Article 315.
  * MP Lokayukta and Up-Lokayukta Act 1981.
  * PESA Act 1996 and MP PESA Rules 2022 across 89 tribal blocks.

#### Sub-Phase 3.6: Compendium 06 :  Constitutional, Statutory & Regulatory Bodies Comparative Matrix
* **Workspace**: `polity/work/revision/06-bodies-matrix/`
* **Content**: 25 national and state bodies compared across 8 uniform axes (Constitutional vs Statutory status, Appointing Authority, Tenure, Removal Process, Advisory vs Binding Powers, Annual Report Submission).

---

### PHASE 4: Automated Verification, Audit Gate & Production Sync

1. **Production Build**: Execute `python tools/build_polity.py` to assemble all surfaces into `polity/book/`.
2. **Zero-Dash Guard**: Run `python tools/nodash.py` across all served surfaces (fails on any em/en-dash).
3. **House Register Guard**: Run `python tools/register_check.py` to verify 0.0 coaching violations.
4. **S5 Forensic Audit**: Arena Validator issues 100-mark evaluation scorecards for all newly built chapters.
5. **Git Synchronization**: Merge cleanly into `origin/arena/fee670f7-mp` and sync with `origin/arena/edcf8c4f-mp`.

---

## 4. Immediate Action Checklist for Implementor & Auditor

| Priority | Task | Target Workspace | Primary Responsible Agent |
| :--- | :--- | :--- | :--- |
| **P1** | Close Chapter 01 Stage Gates (1773 proposal, 1858 CP troop stations) | `polity/work/01/` | Implementor (`fee670f7`) |
| **P2** | Close Fact-Level Gaps G-22 to G-33 in built chapters | `polity/work/gaps/` | Implementor (`fee670f7`) |
| **P3** | Refactor 52 contract-failing SVG figures | `polity/work/figures-remediation/` | Antigravity / Implementor |
| **P4** | Draft Compendium 01: Viceroys and Governors-General | `polity/work/revision/01-viceroys/` | Arena Architect (`fee670f7`) |
| **P5** | Draft Compendium 02: Master Article Concordance (Articles 1 to 395) | `polity/work/revision/02-all-articles/` | Arena Architect (`fee670f7`) |
| **P6** | Rewrite Stubs 20, 21, 22 into full publication chapters | `polity/work/20/`, `21/`, `22/` | Implementor (`fee670f7`) |
| **P7** | Independent forensic S5 audit and scorecard issue | `polity/audit/` | Chief Auditor (`edcf8c4f`) |
