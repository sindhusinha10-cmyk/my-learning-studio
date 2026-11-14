# Master Implementor 1 Blueprint & Representation Triage Architecture

## 1. Executive Summary & Objective

To systematically build out the remaining Indian Polity curriculum on branch `arena/fee670f7-mp`, this architecture establishes a collaborative authoring, review, and selection workflow between **Implementor 1** (the dedicated author and visual engineer), **Antigravity Central Orchestrator** (the chief auditor and repository synchronizer), and the **User**.

Instead of authoring chapters as monolithic walls of text or committing unreviewed single visual choices, every remaining chapter is decomposed into atomic subtopics. For each subtopic, Implementor 1 authors:
1. **Five Operational Sub-Headings**: Strict 4-pillar pedagogical anatomy plus state-specific MPPSC governance.
2. **Underlying Data Engine**: Unambiguous statutory citations, CAD debates, landmark Supreme Court cases, bench ratios, and dates.
3. **Three Distinct Representation Options**:
   - **Option A**: Procedural Workflow / Causal Stepper / Logic Gate (Chronological & Algorithmic Flow).
   - **Option B**: Structural Hierarchy / Radial Node Tree / Organogram (Architectural & Concentric Balance).
   - **Option C**: Comparative Matrix / Delta Grid / Juxtaposition Table (High-Density Multi-Column Contrast).
4. **Pedagogical Recommendation & Rationale**: Explicit evaluation of which option provides the highest exam retention.
5. **45-Second Exam Hall Ballpoint Sketch Blueprint**: Rapid geometric layout for MPPSC Mains answer writing under timed conditions.

The User and Orchestrator review each proposal in the living [SUBTOPIC-TRIAGE-REGISTER.md](file:///f:/Code%20by%20Akshat/mppsc/polity/blueprints/SUBTOPIC-TRIAGE-REGISTER.md), audit the facts and pedagogy, select the winning option (or refine it), and instruct Implementor 1 to produce the production HTML and SVG assets.

```mermaid
flowchart TD
    subgraph S1["1. Implementor 1 Authoring"]
        A1["Identify Subtopic (e.g. 03.1 Salient Features)"] --> A2["Draft 5 Mandatory Sub-Headings"]
        A2 --> A3["Compile 100% Fact Engine (CAD, Bare Act, Cases)"]
        A3 --> A4["Formulate 3 Representation Options (A, B, C)"]
        A4 --> A5["Provide Recommendation + 45s Exam Sketch"]
    end

    subgraph S2["2. Triage & Review Desk (User + Antigravity)"]
        B1["Log in SUBTOPIC-TRIAGE-REGISTER.md"] --> B2["Forensic Audit: Zero-Dash & Fact Gaps"]
        B2 --> B3["Pedagogical Triage: Compare Options A vs B vs C"]
        B3 --> B4{"User & Auditor Decision"}
        B4 -->|Select Option A| C1["Directive: Implement Procedural Stepper"]
        B4 -->|Select Option B| C2["Directive: Implement Structural Hierarchy"]
        B4 -->|Select Option C| C3["Directive: Implement Comparative Matrix"]
        B4 -->|Refine / Combine| C4["Directive: Hybrid Layout Directive"]
    end

    subgraph S3["3. Production Execution & Verification"]
        D1["Implementor 1 Builds HTML Station & Inline SVG"] --> D2["Execute 3/5/11-Marker Answer Labs"]
        D2 --> D3["Run 23-Gate Suite (tools/check_all.py)"]
        D3 --> D4["Atomic Git Commit & Push on fee670f7-mp"]
    end

    A5 --> B1
    C1 --> D1
    C2 --> D1
    C3 --> D1
    C4 --> D1
```

---

## 2. The 5-Subheading Blueprint Standard

Every subtopic must be structured into exactly five operational limbs:

| Sub-Heading | Operational Focus | Content & Rigor Requirements |
|:---|:---|:---|
| **1. Constitutional / Statutory Basis & Trigger** | Historical Catalyst & Legal Genesis | Exact constitutional Articles, Parts, Schedules; colonial frictions (1773 to 1947); why the framers codified this specific clause. |
| **2. Institutional Mechanisms & Operational Rules** | Institutional Machinery & Formulas | Composition, eligibility, appointment, removal procedures, voting formulas (simple, absolute, special 2/3), quorums, statutory timelines. |
| **3. Judicial Jurisprudence & Doctrinal Evolution** | Landmark Precedents & Assembly Debates | Supreme Court / High Court rulings, bench sizes, majority vs dissent voting ratios, legal doctrines, relevant CAD debates and rejected amendments. |
| **4. Madhya Pradesh Linkages & State Realities** | State-Specific Governance & MPPSC Footprint | MP Vidhan Sabha rules, MP High Court Jabalpur/benches, MP PESA 2022, MP Panchayati Raj 1993, MP Lokayukta, past 15-year MPPSC questions. |
| **5. Exam Trap Matrix & Model Answer Laboratory** | Nuances, Pitfalls & Answer Models | Distinctions between easily conflated articles, examiner traps, full model answers for 3-marker (20 words), 5-marker (60 words), and 11-marker (200 words). |

---

## 3. The Three Representation Archetypes

```
+----------------------------------------------------------------------------------------------------+
| OPTION A: PROCEDURAL FLOW / LOGIC GATE                                                             |
| [Trigger Crisis] ---> [Institutional Filter] ---> [Decision Fork (Yes/No)] ---> [Final Resolution] |
| Best for: Legislative passages, Impeachment, Emergency declarations, Amendment pathways           |
+----------------------------------------------------------------------------------------------------+

+----------------------------------------------------------------------------------------------------+
| OPTION B: STRUCTURAL / ARCHITECTURAL HIERARCHY                                                     |
| [Apex Authority / Source] ===> [Core Pillar 1] | [Core Pillar 2] | [Core Pillar 3]                 |
|                                       |                |                 |                         |
|                                [Sub-Mechanism]  [Sub-Mechanism]  [Sub-Mechanism]                  |
| Best for: Salient Features, Separation of Powers, Judicial Tiers, Fundamental Rights classification|
+----------------------------------------------------------------------------------------------------+

+----------------------------------------------------------------------------------------------------+
| OPTION C: COMPARATIVE MATRIX / DELTA GRID                                                          |
| | Parameter | Constitutional Model X | Constitutional Model Y | MPPSC Examination Trap |            |
| Best for: FR vs DPSP, President vs Governor powers, Simple vs Special Majority, Union vs State      |
+----------------------------------------------------------------------------------------------------+
```

---

## 4. Exemplar Subtopics Active in Triage Desk

The live register at [SUBTOPIC-TRIAGE-REGISTER.md](file:///f:/Code%20by%20Akshat/mppsc/polity/blueprints/SUBTOPIC-TRIAGE-REGISTER.md) currently holds full proposals for:

### 1. Subtopic 03.1: Salient Features of the Indian Constitution
- **Factual Spine**: 395 Articles, 22 Parts, 8 Schedules (1949) to 470+ Articles, 25 Parts, 12 Schedules; GOI Act 1935 (60% administrative framework) + 10 foreign constitutions; Synthesis of Rigidity (Art 368 special majority) and Flexibility (simple majority acts like Art 2, 3, 169).
- **Option A**: 5-Stage Evolutionary Pipeline (`Colonial Framework` -> `Global Synthesis` -> `Assembly Drafting` -> `Codification` -> `Living Adaptation`).
- **Option B**: Concentric Balance Architecture (Center: GOI Act 1935 Admin Spine; Left Pillar: US/Irish Philosophical Spine; Right Pillar: British Political Spine; Seesaw Base: Rigidity vs Flexibility).
- **Option C**: Rigidity vs Flexibility Multi-Column Amendment Matrix.
- **Auditor Recommendation**: **Option B** (Highest structural retention for 11-marker answer writing).

### 2. Subtopic 04.1: The Preamble of the Constitution
- **Factual Spine**: Objectives Resolution (13 Dec 1946 / 22 Jan 1947); 42nd CAA 1976 added "Socialist", "Secular", and "and Integrity"; Berubari (1960) vs Kesavananda (1973) vs LIC of India (1995); MP illumination by Beohar Rammanohar Sinha (Jabalpur); Art 394A Hindi authoritative text.
- **Option A**: 6-Rung Jurisprudential Case Law Ladder (1950 Gopalan to 1995 LIC).
- **Option B**: 4-Pillar Temple Facade (Roof: "We, The People"; 4 Pillars: Sovereign, Socialist, Secular, Democratic Republic; Architrave: J-L-E-F Objectives; Foundation: Non-Justiciable Constitutional Core).
- **Option C**: Textual Delta Matrix (1949 Original vs 1976 Post-42nd CAA).
- **Auditor Recommendation**: **Option B** (Immediate 45-second visual reproduction in MPPSC Mains).

### 3. Subtopic 07.1: Fundamental Rights - Concept of State & Judicial Review (Articles 12 & 13)
- **Factual Spine**: Art 12 (Govt, Parliament, State Govt, Legislature, Local Authorities, Other Authorities); Ajay Hasia (1981) 6 tests; Pradeep Kumar Biswas (2002) CSIR held State; Zee Telefilms (2005) BCCI not State; Art 13 Doctrines: Severability (RMDC 1957), Eclipse (MP landmark: Bhikaji Narain Dhakras 1955), Non-Waiver (Basheshar Nath 1959).
- **Option A**: Dual Procedural Logic Gate (Tree 1: 'Is it State?'; Tree 2: 'Is it Law?').
- **Option B**: Constitutional Fortress (Expanding Leviathan of State vs Protected Citizen Domain with Art 13 Defensive Shield).
- **Option C**: Tripartite Doctrinal Grid (Severability, Eclipse, Non-Waiver compared across 5 legal parameters).
- **Auditor Recommendation**: **Option A** with Option C sub-panel (Algorithmic clarity on entity tests and invalidation mechanics).

---

## 5. Execution Roadmap Across 5 Priority Waves

Implementor 1 will draft blueprints and 3-way options in strict batch sequences:

| Wave | Chapters Covered | Key Pedagogical Challenges | Target Timetable |
|:---|:---|:---|:---|
| **Wave 1** | **Ch 03, 04, 05, 06** (Foundations: Salient Features, Preamble, Territory, Citizenship) | Art 3 boundary reorganization formulas, CAA 2019 legal status, 2024 Assam Sec 6A SC ruling. | Days 1 to 2 |
| **Wave 2** | **Ch 07, 08, 09, 10, 11** (Rights, Duties, Principles, Amendments, Basic Structure) | Sub-classification of SC/ST (2024 SC ruling), Article 39(b) private property doctrine (2024 SC ruling). | Days 3 to 5 |
| **Wave 3** | **Ch 12, 13, 14, 15, 16, 17** (Union & State Executive and Legislature) | Ordinance mechanics (Art 123 vs 213), Governor's discretion (Art 163/200), Parliamentary committees. | Days 6 to 8 |
| **Wave 4** | **Ch 18, 19, 20, 21, 22** (Judiciary, Centre-State Relations, Emergency) | Collegium vs NJAC, Sarkaria & Punchhi recommendations, Art 356 judicial review (Bommai 1994). | Days 9 to 11 |
| **Wave 5** | **Ch 23, 24, 25, 26, 27, 28, 29** (Local Governance, Bodies, Elections, Governance) | 73rd/74th CAA, MP PESA 2022, MP Panchayati Raj 1993, MP Public Service Delivery Guarantee 2010. | Days 12 to 14 |

---

## 6. Verification & Quality Gates

Every subtopic submission must pass before approval:
1. `python tools/nodash.py`: **CLEAN** (0 em-dashes, 0 en-dashes).
2. `python tools/check_all.py`: **VERDICT: GREEN** across all 23 repository gates.
3. `python tools/test_e2e_suite.py`: **PASS** (Canonical attribution, vector index integrity, AI route validation).
4. `npm --prefix webapp run build`: **EXIT 0** (No broken types, unresolved imports, or unescaped JSX).
