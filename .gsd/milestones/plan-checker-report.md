---
milestone: Polity Master Blueprint Architecture (All Chapters)
check_date: 2026-11-14T01:59:00+05:30
verdict: FAIL (DEFECTIVE PLAN / BLOCKED)
auditors: [Antigravity, Auditor 1, Auditor 2, Auditor 3]
---

# GSD Plan Checker Audit Report: Polity Syllabus & Subtopic Coverage

> **Overall Verdict:** **FAIL / DEFECTIVE**  
> **Evaluation:** Current phase plans in `.gsd/phases/1/` and the overarching roadmap exhibit critical syllabus coverage deficiencies across primary canonical authorities (Laxmikanth 8th Edition, D.D. Basu, Spectrum Modern India, Ghatna Chakra 2026, and MPPSC past 15-year examination archives). The existing plan must be rejected and replaced with a gap-closed, comprehensive plan.

---

## 1. Dimension 1: Requirement Coverage Audit

| Requirement / Subtopic | Planned Status | Actual Syllabus & Standard Book Baseline | Coverage Verdict | Issue Severity |
|---|---|---|---|---|
| **Diwani Grant & Revenue Sovereign Foundations (1765)** | Covered superficially | Treaty of Allahabad (Aug 1765), Shah Alam II 26 Lakh tribute, dual government revenue extraction vs collapsed nizamat administration | **PARTIAL** | Moderate |
| **Agrarian Revenue Constitution (Bengal Reg I of 1793)** | **COMPLETELY OMITTED** | Permanent Settlement (Cornwallis Code), recognition of zamindars as proprietors, fixed revenue demand, Sunset Law, creation of colonial agrarian state | **ZERO COVERAGE** | **BLOCKER** |
| **Regulating Act 1773 & Judicial Crisis (1773 to 1781)** | Covered | 13 Geo. III, c. 63, Calcutta SC under 1774 Royal Charter, Impey, Nand Kumar forgery trial, Kasijora case, Act of Settlement 1781 official immunity | **PASS** | Minor |
| **Double Government (Pitt's 1784 & 1786 Veto)** | Covered | 24 Geo. III, sess. 2, c. 25, 6-member Board of Control vs Court of Directors, "British possessions in India", 1786 Cornwallis override veto | **PASS** | Minor |
| **Charter Act 1793 Subordinate Presidency Primacy** | **OMITTED** | 33 Geo. III, c. 52, Governor-General override over Bombay and Madras, payment of Board salaries from Indian revenues (legal foundation of Drain of Wealth) | **MISSING CLAUSES** | **BLOCKER** |
| **Charter Act 1813 Free Trade Breach & Moral Duty** | Covered | 53 Geo. III, c. 155, end of trade monopoly except tea and China, Rs 1 Lakh education grant, Christian missionaries entry | **PASS** | Minor |
| **Charter Act 1833 vs Section 87 Eligibility Principle** | **BLURRED / CONFUSED** | 3 & 4 Will. IV, c. 85, complete commercial abolition, Governor-General of India, Law Member Macaulay, 1st Law Commission 1834. Section 87 was merely an eligibility principle negated by Court of Directors, NOT open competition | **CONCEPTUAL ERROR** | **BLOCKER** |
| **Charter Act 1853 Separation of Powers & Open Merit** | Covered | 16 & 17 Vict., c. 95, separation of executive and legislative functions, 12-member Indian Legislative Council (mini-parliament), 4 local representatives (Madras, Bombay, Bengal, Agra), open competitive exams via Macaulay Committee 1854 | **PASS** | Minor |
| **Tribal & Excluded Non-Regulation Tracts Evolution** | **COMPLETELY OMITTED** | Precursor to Fifth and Sixth Schedules (Regulation VII of 1822, 1833 non-regulation tracts, MP tribal forest administrative separation) | **ZERO COVERAGE** | **BLOCKER** |
| **15-Year MPPSC / UPSC Mains PYQ Transcription** | Synthetic / Generic | Lack of exact year-by-year verified questions with official evaluation rubrics and word-count strictness (3-marker: 15-20 words, 5-marker: 50-60 words, 11-marker: 200 words) | **EVIDENCE DEFICIT** | **BLOCKER** |

---

## 2. Dimension 2: Task Completeness Audit

- **Defect in Plan 1.2:** Lacked explicit tasks for compiling the Agrarian Revenue Constitution (Bengal Regulation I of 1793).
- **Defect in Plan 1.3:** Crown Rule plan lacked concrete statutory breakdown for the Morley-Minto 1909 separate electorate mechanics and the 1932 Poona Pact joint electorates with reserved seats.
- **Defect in Visual Verification:** Initial plans did not mandate rendering interactive visual previews for all three pedagogical options (Option A table, Option B primary SVG, Option C alternative SVG) in the Blueprint Review Studio.

---

## 3. Dimension 3: Dependency Correctness Audit

- The dependency graph failed to gate Chapter 01B publication on verifying the 1793 Permanent Settlement and the Macaulay 1854 Civil Service Committee reports.
- Synthesis tasks were attempting to run ahead of atomic statutory fact verification.

---

## 4. Formal Plan-Checker Issues Registered

```yaml
issues:
  - id: COV-01
    dimension: requirement_coverage
    severity: blocker
    description: "Bengal Regulation I of 1793 (Permanent Settlement / Cornwallis Code) has zero coverage in current plans."
    fix_hint: "Add dedicated statutory and agrarian mechanism tasks to Atom 01B.4 and update keymap-01b.md."
  - id: COV-02
    dimension: requirement_coverage
    severity: blocker
    description: "Conflation between Section 87 of 1833 (eligibility principle) and open competition under 1853 (Macaulay Committee 1854)."
    fix_hint: "Disambiguate in narrative, model answers, and exam trap cards across Atom 01B.4."
  - id: COV-03
    dimension: requirement_coverage
    severity: blocker
    description: "Charter Act 1793 Governor-General override over Bombay and Madras and Indian revenue salaries omitted."
    fix_hint: "Incorporate 33 Geo. III, c. 52 provisions into keymap-01b.md."
  - id: COV-04
    dimension: requirement_coverage
    severity: blocker
    description: "Absence of tribal, non-regulation tract governance origins (crucial for MPPSC state history)."
    fix_hint: "Add MP-specific tribal administrative links to Chapter 01B and 01C."
  - id: COV-05
    dimension: requirement_coverage
    severity: blocker
    description: "Synthetic practice questions used instead of transcribing verified past 15-year examination archives with confidence tags."
    fix_hint: "Ingest Researcher 12-question practice bank with confidence ratings and statutory anchors."
```

---

## 5. Auditor Recommendation

The current plan is formally marked **DEFECTIVE**. Execution of subsequent chapters must not proceed until a comprehensive, gap-closed milestone plan (`.gsd/milestones/gap-closure-plan.md`) is authored and approved by all auditors.

