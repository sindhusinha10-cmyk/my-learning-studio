---
milestone: Polity Master Blueprint Architecture (All Chapters)
gap_closure_date: 2026-11-14T02:00:00+05:30
status: ACTIVE REMEDIATION
---

# GSD Gap Closure Plan: Comprehensive Cross-Book Syllabus Realignment

## 1. Executive Summary & Audit Context

Following the formal `/plan-checker` failure report (`.gsd/milestones/plan-checker-report.md`), this document establishes the binding gap closure plan for Chapter 01B (Company Rule 1765 to 1853), Chapter 01C (Crown Rule 1858 to 1947), and subsequent Polity chapters. It resolves all omissions identified between current repo drafts and canonical authorities:
- **Laxmikanth 8th Edition** (Polity chapters 1 to 80)
- **D.D. Basu** (*Introduction to the Constitution of India*, 26th ed.)
- **Granville Austin** (*The Indian Constitution: Cornerstone of a Nation*)
- **Spectrum Modern India** (Colonial state formation chapters)
- **Ghatna Chakra 2026** (State PSC & UPSC 15-year past question bank)
- **British Imperial Statutes at Large** (1773 to 1947)

---

## 2. Master Gap Register & Remediation Protocol

### Gap 1: Ingestion of Bengal Regulation I of 1793 (Permanent Settlement)
- **Syllabus Anchor:** Colonial Agrarian and Fiscal Constitution; Company State Formation.
- **The Defect:** Existing plans treated 1793 solely as a 20-year commercial charter extension, ignoring Lord Cornwallis's revolutionary transformation of Bengal's property relations.
- **Remediation Task:**
  1. Add Fact IDs `F-01B-064` to `F-01B-067` to `keymap-01b.md`:
     - `F-01B-064`: Enacted by Lord Cornwallis in March 1793, declared zamindars as absolute proprietors of land.
     - `F-01B-065`: Fixed the state revenue demand in perpetuity at 10/11th for the Company and 1/11th for the Zamindar.
     - `F-01B-066`: Introduced the Sunset Law: failure to pay by sunset on the appointed date resulted in public auction of estates.
     - `F-01B-067`: Created a loyal landed aristocracy and separated revenue collection from judicial administration (Cornwallis Code).
  2. Embed into Atom 01B.4 and update Station 4 production HTML.

### Gap 2: Statutory Pinpointing of Charter Act 1793 (33 Geo. III, c. 52)
- **Syllabus Anchor:** Centralization of British Indian Administration.
- **The Defect:** Omission of subordinate presidency override and fiscal salary mechanics.
- **Remediation Task:**
  1. Add Fact IDs `F-01B-068` and `F-01B-069` to `keymap-01b.md`:
     - `F-01B-068`: Empowered Governor-General to override the Governors of Madras and Bombay Presidencies whenever present in their presidencies.
     - `F-01B-069`: Mandated that salaries of the Board of Control and its establishment be paid out of Indian revenues (statutory origin of the Drain of Wealth).

### Gap 3: Disambiguation of Section 87 (1833) vs Open Merit System (1853)
- **Syllabus Anchor:** Civil Services in British India; Constitutional Non-Discrimination.
- **The Defect:** Confused the statutory declaration of eligibility with the actual introduction of competitive examinations.
- **Remediation Task:**
  1. Update Fact `F-01B-057` and `F-01B-058` to explicitly state:
     - Section 87 of Charter Act 1833 declared that no native of India would be disabled from holding place, office, or employment by reason only of religion, place of birth, descent, or colour. This was an **eligibility principle on paper**, negated in practice by the Court of Directors.
     - Open competitive examinations were introduced by the **Charter Act of 1853** (Section 36), abolishing Court of Directors patronage.
     - The Committee on the Indian Civil Service was appointed in 1854 under Lord Macaulay (**Macaulay Committee Report of 1854**), leading to the first competitive exam in London in 1855.

### Gap 4: Integration of Tribal and Non-Regulation Governance Evolution
- **Syllabus Anchor:** MPPSC Paper 1 (History of MP) & Paper 2 (Scheduled & Tribal Areas).
- **The Defect:** Zero reference to the historical evolution of excluded and tribal governance.
- **Remediation Task:**
  1. Add Fact `F-01B-070`: Early tribal uprisings (Chuar 1768, Paharia 1778, Kol 1831) forced the British to treat tribal areas as "Non-Regulation Tracts" (e.g. Regulation VII of 1822 and Regulation XIII of 1833), establishing the historical precursor to the Government of India Act 1935 Excluded Areas and the Fifth and Sixth Schedules of the 1950 Indian Constitution.

### Gap 5: Transcribe Verified 12-Question Researcher Practice Bank
- **Syllabus Anchor:** MPPSC & UPSC Mains Model Practice.
- **The Defect:** Generic synthetic questions without confidence tiers and standard word counts.
- **Remediation Task:**
  1. Author `subjects/polity/04-research/PART-1-COMPANY-RULE-PRACTICE-BANK.md` compiling the Researcher's 12-question bank:
     - 4 Three-Markers (15 to 20 words each)
     - 4 Five-Markers (50 to 60 words each)
     - 4 Eleven-Markers (200 words each)
  2. Embed source anchors and confidence grades (Tier A statutory / Tier B documentary).

---

## 3. Multi-Agent Division of Labor for Gap Closure

```
[System Orchestrator: Antigravity]
  ├── Kilo: Macro/fiscal audit of revenue figures, Permanent Settlement math, and Drain of Wealth clauses.
  ├── Cline: Assembly of high-fidelity inline SVGs and HTML stations.
  ├── iCline: Word-count strictness across 3, 5, and 11-marker model answers.
  ├── Implementor1: Atom blueprints, source key-maps, and production Git synchronization.
  ├── Auditors 1, 2, 3: Forensic cross-book checks and Zero-Dash compliance.
  └── Researcher: Primary document tracking and statutory clause verification.
```

---

## 4. Acceptance Criteria for Milestone Resumption

1. All 70 Fact IDs in `keymap-01b.md` verified against primary statutory texts.
2. `subjects/polity/blueprint-studio.html` actively renders live visual previews for Option A, Option B, and Option C for every atom.
3. `tools/nodash.py` reports zero dashes across all modified and generated files.
4. Preview server on port 8092 returns HTTP 200 with complete gap-closed content.

