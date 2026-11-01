# Phase 4 Solution Blueprint: Automated Guards, S5 Forensic Audit Gate & Production Sync

* **Phase Code**: `PHASE-04`
* **Target Workspaces**: `polity/audit/`, `tools/`, and final publication trees in `polity/book/`.
* **Primary Objective**: Establish the automated testing, verification, audit gate scoring, and branch reconciliation protocols to guarantee that every single chapter meets the 100-mark evaluation contract with zero regressions.
* **Editorial Constraint**: Strict Zero-Dash Rule (`\u2014`, `\u2013` strictly prohibited). Automated enforcement via pre-commit build scripts.

---

## 1. Automated Guard Execution Pipeline

Every completed chapter or compendium file must pass three automated test harnesses before being submitted to the Chief Auditor:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        AUTOMATED VERIFICATION PIPELINE HARNESS                         │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ 1. ZERO-DASH INVARIANT SCAN (tools/nodash.py)                                          │
│    • Command: python tools/nodash.py                                                   │
│    • Logic: Scans every character in generated prose, tables, and SVG labels.          │
│    • Fail Condition: Presence of any U+2014 (em-dash) or U+2013 (en-dash).             │
│    • Action: Build immediately halts and raises DashFound exception with line context. │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ 2. HOUSE REGISTER COMPLIANCE CHECK (tools/register_check.py)                           │
│    • Command: python tools/register_check.py                                           │
│    • Logic: Regex scan across 10 House Register Rules (REGISTER.md).                   │
│    • Prohibited Tokens: "you", "let us", "dive in", "trap", "memorise", "hack",        │
│      "examiner", "trick", "earns a mark", rhetorical questions.                        │
│    • Pass Standard: 0.0 violations per 1,000 words.                                    │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ 3. PRODUCTION HTML COMPILATION (tools/build_polity.py)                                 │
│    • Command: python tools/build_polity.py                                             │
│    • Output: Generates standalone served pages in polity/book/ with metadata,          │
│      estimated reading times, responsive table wrappers, and interactive SVG frames.   │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. The S5 Forensic Audit Gate: 100-Mark Scorecard Specification

The Chief Auditor (Arena AI Validator on `arena/edcf8c4f-mp` and `arena/fee670f7-mp`) performs an independent forensic audit against primary statutory sources and assigns scores across five criteria:

| Category | Maximum Marks | Evaluation Criteria & Rigor | Minimum Pass |
| :--- | :--- | :--- | :--- |
| **1. Statutory Precision & Legal Authority** | **25 Marks** | Accurate citation of Article numbers, sub-clauses, Imperial statutes, Gazette dates, and constitutional amendment acts. Zero hallucinated article numbers. | 22 / 25 |
| **2. Madhya Pradesh Nuance & Regional Integration** | **20 Marks** | Subaltern and tribal movements (Bhil, Gond, Korku, Baiga), Jabalpur High Court case law, State Election Commission precedents, PESA rules 2022 across 89 tribal blocks. | 17 / 20 |
| **3. Pedagogical Architecture (4-Part Chunking)** | **20 Marks** | Clean subdivision into Trigger, Mechanism, Outcome, and Exam Trap. Zero monolithic paragraph blocks exceeding 200 words. | 18 / 20 |
| **4. Vector SVG & Visual Asset Contracts** | **20 Marks** | Full adherence of SVGs to proportional viewBox, responsive CSS tokens, semantic layout kind contracts; Omni Flow images adhering to 16:9 vintage engraving with zero typography. | 18 / 20 |
| **5. House Register & Punctuation Invariants** | **15 Marks** | Absolute zero em-dash / en-dash violations; impersonal civil servant tone; zero coaching vocabulary. | 15 / 15 |
| **TOTAL** | **100 Marks** | **Comprehensive Quality Metric** | **85 / 100** |

* **Gate Clearance Threshold**: Chapters scoring < 85/100 receive a *Conditional Revision Notice* with line-by-line patch directives; chapters scoring >= 85/100 receive the *Chief Auditor Production Seal*.

---

## 3. Git Branch Reconciliation & Synchronization Protocol

To ensure seamless merging across feature branches without regression or merge conflicts:

```
[Claude Research: origin/arena/edcf8c4f-mp]
                     │ (02-supplementary-research.md)
                     ▼
[Arena Architect: origin/arena/fee670f7-mp] ──> [Antigravity Local System]
                     │ (03-chapter-blueprint.md)        │ (PDF Extraction, build_polity.py)
                     ▼                                  ▼
           [Draft Book HTML] ─────────────────> [Automated Test Suite]
                                                        │
                                    ┌───────────────────┴───────────────────┐
                                    │                                       │
                               Pass (nodash, register)                 Fail (Violation)
                                    │                                       │
                                    ▼                                       ▼
                       [S5 Hard Forensic Audit Gate]                 [Patch Loop S3/S4]
                                    │
                                    ▼
                         Score >= 85/100 (Pass)
                                    │
                                    ▼
                    [Git Merge & Push: origin/arena/fee670f7-mp]
```

* **Branch Policy**:
  * Implementor branch `arena/fee670f7-mp` is the primary target for all production commits.
  * Audit artifacts reside in `polity/audit/`.
  * Blueprints reside in `polity/blueprints/`.
  * Production pages reside in `polity/book/`.
