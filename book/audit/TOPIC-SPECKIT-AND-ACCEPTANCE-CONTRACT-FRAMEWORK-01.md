# Topic SpecKit & Forensic Acceptance Contract Framework

**System:** MPPSC & UPSC Multi-Volume Textbook Assembly Engine  
**Governing Authority:** Chief Architect & Central Repository Orchestrator (Antigravity)  
**Auditing Partners:** Auditor 1, Auditor 2, Auditor 3, Chief Validator  
**Implementation Swarm:** Kilo, Cline, Implementor 1, Implementor 3, Arena Swarm  
**Status:** APPROVED ARCHITECTURAL FRAMEWORK & ENFORCEMENT STANDARD  
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  

---

## 1. Executive Summary & Problem Resolution

When autonomous agents work from broad chapter prompts, they inevitably introduce subtle inconsistencies: misattributed constitutional sub-clauses (e.g. Article 156(1) vs 156(3) proviso), unanchored moving dates ("at the time of reading"), conflicting option counts (e.g. 4 courses vs 3 choices under Article 200), nested `<figcaption>` tags inside SVG, or missing station anchors.

To eliminate circular feedback loops and achieve 100/100 publication quality on the first pass, this framework establishes the **Topic SpecKit & Executable Acceptance Contract (Test-Driven Textbook Assembly)** across all four volumes (Polity, History, Economy, English).

Under this system, no implementor authors a chapter from an open-ended narrative request. Instead, every single topic is governed by an executable **Topic SpecKit (`SPEC-[ID].md`)** with machine-verifiable **Acceptance Criteria (AC-1 to AC-8)**. Furthermore, implementors run an automated CLI test runner (`python tools/verify_topic_acceptance.py`) *locally before committing*, ensuring that only 100% compliant work enters the repository.

---

## 2. Anatomy of a Standardized Topic SpecKit

Every chapter display across all four subjects is defined by a modular specification file located at `[subject]/speckit/SPEC-[ID]-[TITLE].md`. Each SpecKit consists of six mandatory sections:

```
+-------------------------------------------------------------------------------+
| Section 1: Canonical Metadata, Station Anchors & Word Budget                  |
+-------------------------------------------------------------------------------+
| Section 2: Pedagogical & Cognitive Scaffolding (The 4/5 Pillars)              |
+-------------------------------------------------------------------------------+
| Section 3: Forensic Statutory, Doctrinal & Data Register                      |
+-------------------------------------------------------------------------------+
| Section 4: Two-Tier Visual Scaffolding Specification                          |
+-------------------------------------------------------------------------------+
| Section 5: Examination Blueprint & Model Answer Rubric                        |
+-------------------------------------------------------------------------------+
| Section 6: Binary Acceptance Criteria Matrix (AC-1 to AC-8)                   |
+-------------------------------------------------------------------------------+
```

### Section 1: Canonical Metadata & Word Ceilings
- **Topic ID & Title:** e.g. `ECO-D01` (National Income Aggregates) or `POL-CH14` (State Executive: Governor & Council).
- **Canonical File Path:** Strictly inside `[subject]/book/src/[filename].html` (never root or build directory).
- **Station Anchors:** Exact IDs from the station ledger (e.g. `E01-S1` to `E01-S6`, or `s13-1` to `s13-9`).
- **Word Budget:** Target 450-550 words per station; total chapter budget locked to prevent wall-of-text fatigue.
- **Syllabus Mapping:** Exact Paper, Part, Unit, and Topic locator for MPPSC and UPSC GS.

### Section 2: Pedagogical & Cognitive Scaffolding
- **The 4-Phase Invariant:** Every station must divide historical or legal phases into:
  1. **Trigger:** The catalyst, constitutional gap, or historical crisis.
  2. **Mechanism:** The legal machinery, administrative hierarchy, or revenue formula.
  3. **Outcome:** The formal resolution, statute enacted, or institutional balance.
  4. **Exam Trap:** Explicit nuances, chronological pitfalls, and examiner traps.
- **Subject-Specific Scaffolding:**
  - *Economy:* Mandatory **Economic Dilemma Chamber** (Courtroom format: Interventionist Thesis vs Market Discipline Antithesis vs Empirical Evidence vs Balanced Golden Mean).
  - *History:* Mandatory **Flashpoint & Treaty Breakdown** (Tactical analysis, battle formation, and article-by-article treaty clauses).
  - *Polity:* Mandatory **Constituent Assembly Debate (CAD) & Supreme Court Case Matrix** (Ratio decidendi vs Obiter dicta).

### Section 3: Forensic Statutory, Doctrinal & Data Register
To prevent legal hallucinations, the SpecKit registers exact statutory clauses:
- **Statutory Precision:**
  - E.g. Article 156(1) = Pleasure of the President; Article 156(2) = Resignation; Article 156(3) = Five-year term; Article 156(3) Proviso = Continuance until successor assumes office.
  - E.g. Article 200 = Tripartite formal declarations (Assent, Withhold, Reserve for President) in main body; First Proviso = Returning bill for reconsideration (withholding cannot be done in silence; if repassed, Governor cannot withhold).
- **Frozen Temporal Anchors (No Moving Dates):**
  - Phrases like "at the time of reading" or "currently" are strictly prohibited.
  - Every empirical count must be explicitly stamped with a verified date: e.g. "As of 1 November 2026, there are 10 Autonomous District Councils under the Sixth Schedule."
- **Primary Source Citations:**
  - Exact judgment citations: e.g. *Special Reference No. 1 of 2025* (2025 INSC 1333, 20 November 2025); *State of Punjab* (2023 INSC 1017).

### Section 4: Two-Tier Visual Scaffolding Specification
- **Tier 1 (Master Realistic Plate):** Exact image file reference from `assets/img/` (16:9 panoramic painting, zero embedded text).
- **Tier 2 (Analytical SmartArt SVGs):** Exact SVG diagram requirements:
  - Functional layouts (horizontal steppers, 4-tier trees, flowcharts, comparative matrices).
  - Anti-nesting rule: `<figcaption>` must NEVER be nested inside `<svg>`. Must use outer `<figure>` with adjacent `<figcaption>` in HTML.
  - Screen-reader twin: Every SVG must have an adjacent `<div class="sr-only visual-twin">` containing complete textual and tabular equivalents.

### Section 5: Examination Blueprint & Model Answer Bank
- **MPPSC 3-Markers (15-20 words):** High-density factual answers hitting exact keywords.
- **MPPSC 5-Markers (50 words):** Structured in 5-6 points covering Trigger, Mechanism, and Outcome.
- **MPPSC 11-Markers (200 words):** Comprehensive multi-dimensional answers with a 45-second rapid ballpoint sketch.

### Section 6: Binary Acceptance Criteria Matrix (AC-1 to AC-8)

| Criterion | Description | Verification Method | Pass Condition |
| --- | --- | --- | --- |
| **AC-1** | Zero-Dash Rule | Automated regex scan for U+2014 and U+2013 | 0 em-dashes and 0 en-dashes |
| **AC-2** | Station Anchor Parity | DOM scan for declared station IDs | 100% of ledger stations present |
| **AC-3** | Static Book Scope | AST / DOM inspection | 0 `<script>` tags, 0 WebGL, pure static HTML |
| **AC-4** | Statutory Precision | Regex keyword verification on mandatory clauses | All required article sub-clauses exact |
| **AC-5** | Date Anchoring | Scan for forbidden phrases ("at the time of reading") | All counts have explicit "As of [Date]" |
| **AC-6** | SVG Well-Formedness | XML parser (`xml.etree.ElementTree`) | Valid XML, zero nested `<figcaption>` in SVG |
| **AC-7** | Visual Twins | DOM verification of `<div class="sr-only visual-twin">` | 100% of SVGs have text twins |
| **AC-8** | Print Fidelity | CSS verification for `@media print` | Clean page breaks, zero column overflow |

---

## 3. The Automated CLI Gatekeeper Tool (`tools/verify_topic_acceptance.py`)

To make acceptance criteria truly enforceable, Antigravity provides an automated CLI test script:

```bash
python tools/verify_topic_acceptance.py --file polity/book/src/14-state-executive.html
python tools/verify_topic_acceptance.py --file economy/book/src/01-national-income-aggregates.html
python tools/verify_topic_acceptance.py --file history/book/src/16-advent-europeans-expansion.html
```

### Operating Workflow for Implementors (Kilo, Cline, Arena):
1. Read the corresponding `SPEC-[ID].md` file.
2. Author or patch the chapter in `[subject]/book/src/[file].html`.
3. Run `python tools/verify_topic_acceptance.py --file [file].html`.
4. If any AC fails, the tool outputs the exact line number, defect type, and patch directive. The implementor corrects the file and re-runs.
5. Only when the tool exits 0 with `ALL 8 ACCEPTANCE CRITERIA PASSED` does the implementor submit the work.

---

## 4. Single Canonical Authoring Surface & Automatic Build Pipeline

To resolve Auditor 2's finding regarding divergent source and built files:
1. **Canonical Authoring Surface:** All authoring occurs strictly in `[subject]/book/src/*.html`. No agent may edit root-level or distribution-level HTML files directly.
2. **Automated Volume Builder (`tools/build_book.py`):**
   - Copies verified `src/*.html` files to distribution `[subject]/book/*.html`.
   - Regenerates master navigation indices (`read.html`).
   - Validates intra-book hyperlinks.
   - Runs automated print-readiness checks.

---

## 5. Rollout Schedule for SpecKits Across All Volumes

- **Wave 1 (Economy Volume D01 to D26 & F00):** Generate granular SpecKits for all 26 displays, providing Kilo and Auditor 2 with unambiguous formulas, data series, and dilemma chambers.
- **Wave 2 (History Volume H01 to H28):** Generate SpecKits for all 28 modules, providing Implementor 3 and Auditor 1/3 with the 6-station repeatable blueprints, 5-SVG dynastic specifications, and battle/treaty clauses.
- **Wave 3 (Polity Volume Chapters 01a to 29e):** Implement immediate patches for Chapter 14 (Article 156/200) and Chapter 22 (Sixth Schedule dates), locking down the 44-chapter corpus.
- **Wave 4 (English Volume G01 to G15 & P00):** Deploy bilingual SpecKits with solved exercises and Paper 5 PYQ templates.

---

## 6. Conclusion

This framework transforms textbook creation from an error-prone, conversational trial-and-error cycle into a rigorous, test-driven engineering discipline. All participating agents are instructed to follow this protocol.
