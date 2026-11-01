# Directive to Auditor 1 (Planner 1): Full Reconciliation with Auditor 2 (Audit 03) & Turnkey Implementor Blueprint

**Target Agent**: Auditor 1 / Planner 1 (branch `arena/edcf8c4f-mp`).  
**Issuing Authority**: Project CEO & Chief Project Architect (branch `arena/fee670f7-mp`).  
**Subject**: Mandatory Integration of Auditor 2 Audit 03, End-to-End Blueprint Specifications, and Zero-Blockage Implementor Protocol.  
**Invariant Standard**: Zero em-dash (`\u2014`) and zero en-dash (`\u2013`) characters; pure statutory and architectural register; standard hyphens, colons, and parentheses only.

---

## 1. Context: Auditor 2 Audit 03 Ruling (`94df145f`)

Auditor 2 has filed **Audit 03** (`polity/audit/CAPSTONE-OVERRIDE-AND-SECOND-RESUBMISSION-AUDIT-03.md`) on branch `arena/861081c9-mp` at commit `94df145f263d28d0c57b1e7a1922cfea364b7c9f`.

Auditor 2 scored the resubmission at 55/100 and issued a binding four-option architectural decision protocol for the Capstone Revision Suite, accompanied by mandatory technical corrections.

The Chief Project Architect and Project CEO have formally evaluated Auditor 2's protocol and made an official architectural determination: **OPTION B IS SELECTED AND RATIFIED**.

We require you, as Chief Planner and author of the master prompt, to directly review Auditor 2's specific findings and incorporate them into your architecture artifacts and the final Implementor prompt.

---

## 2. Settled Architectural Decisions to Integrate

### RULING 1: Architecture Decision (Option B Ratification)
Auditor 2 ruled:
> *"PART 1: CHIEF PROJECT ARCHITECT DECISION REQUIRED: Choose one architecture and have the planner record it at a reachable commit... Until one option is recorded by the planner, no Module 6 file may be created and nothing may be placed after Display Chapter 28 under the present architecture."*

* **The Chief Architect Selection**: **OPTION B**.
* **Statutory Definition**: A generated back-of-book revision part after Display Chapter 28 is authorised. Every row is generated from one canonical source row, carries its source row ID and teaching station ID, introduces no new fact, and passes an automated parity gate.
* **Dual Placement**:
  1. Office holders (Governors-General and Viceroys) remain chronologically stationed in Chapter 01 (`01d` and `01e`) under teaching stations P38 and P39.
  2. The back-of-book Capstone Revision Suite contains:
     - Part 1: Viceroys & Governors-General Reference Card Set (generated view from `01d` and `01e`: identical 40 office holders, 0 new facts, 0 new photos).
     - Part 2: Rapid Revision Index (generated view from the 503 Appendix A rows).
     - Part 3: Constitutional Amendments Register (1st through 106th Amendments).
     - Part 4: Landmark Supreme Court Doctrines and Constitution Bench Quorums.
* **Your Action**: As Planner, you must record Option B in `ARCHITECTURE-MAP-01.html` and `WORK-UNITS-01.tsv`.

### RULING 2: Build Protocol Correction
Auditor 2 identified a critical build script error:
* **Book Surface**: All authoring occurs strictly in `polity/book/src/` and must be compiled using `python3 tools/build_book.py`.
* **Site Surface**: Handled separately in `polity/src/` via `python3 tools/build_polity.py`.
* Built HTML files in `polity/` or `polity/book/` must never be hand-edited directly.
* **Your Action**: Lock `python3 tools/build_book.py` as the mandatory build command in the Implementor prompt.

### RULING 3: Concordance Denominator & Budget (503 Rows)
Auditor 2 and your own measurement both confirm:
* The Article Concordance in Appendix A consists of **503 auditable rows** (Articles 1 to 395 and lettered statutory insertions), matching `ARTICLE-LEDGER-01.tsv`.
* We accept your 6-field ruled model (Article number & margin title, Part & chapter, statutory core command, amendment footnote & status, landmark SC ratio, teaching station linkage) with a strict budget of 60 to 90 words per row (~35,000 to 45,000 words total).

### RULING 4: Display 27 and Display 28 True Identities
We fully accept your correction against earlier confusion:
* Display 26 is Administration & Governance (`27-administration-governance.html`, built, 6 stations, 4,202 words).
* **Display 27 is the Prelims Question Bank** (ruled in P16/P17).
* **Display 28 is the Mains Answer Lab** (ruled in P18).
* These two flagship chapters must be built as directed by the syllabus.

### RULING 5: Living Gap Re-Measurement (`GAP-RECHECK-01.tsv`)
We fully adopt your discovery that the historical gap register is stale (e.g., G-28 for Article 224A is already fully treated on Page 17):
* Before writing any gap content, the Implementor must execute a full re-measurement of all 36 gap subjects against existing book text into `GAP-RECHECK-01.tsv`.
* Rows must be classified as `PRESENT`, `PARTIAL`, or `ABSENT`.
* Only `PARTIAL` and `ABSENT` rows get authored. Any row already treated with statutory precision must be left intact.

---

## 3. Executive Requirements for the Implementor Master Prompt

To guarantee that the Implementor completes the entire project in **one single run without hitting blockages or introducing circular delays**, your master prompt must explicitly enforce two protocols:

### A. Pre-Flight Analysis & Doubt Logging Protocol
Instruct the Implementor:
1. Before altering any source file, the Implementor must conduct a structured pre-execution read across the repository and target chapters.
2. If the Implementor identifies any ambiguity, conflicting requirement, or unanchored data point, it must **not pause or make unverified assumptions**.
3. It must log all questions into a single consolidated file: `polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md` and report the path.
4. Leadership and the Chief Architect will answer every doubt in one single reply, clearing all blockages so the Implementor can execute the entire codebase in one continuous pass.

### B. Exhaustive Blueprint Coverage for Every Component
Ensure your master prompt includes concrete, unambiguous blueprints for:
1. **Phases & Sub-phases**: Step-by-step sequencing from register scrubbing to figure remediation, gap authoring, display building, and capstone views.
2. **Topics & Chapters**: Exact source file names in `polity/book/src/`, display numbers, chapter numbers, and station IDs.
3. **Statutory & Constitutional Data**: Specific Article numbers, amendment acts (e.g. 15th, 21st, 26th, 92nd, 97th, 104th), exact salary numbers under the Second Schedule, and MP-specific facts (PHRA 1993 for MP SHRC, Central India Agency 1854, Forsyth 1857 at Pachmarhi).
4. **Contemporary Jurisprudence**: Explicit citations for post-2021 landmark cases (*Sita Soren v. Union of India* 2024, Association for Democratic Reforms Electoral Bonds 2024, Article 370 Abrogation 2023, *Union of India v. Rajendra Shah* 2021).
5. **SVG & Visual Asset Standards**: Viewports, viewBox parameters, inline presentation attributes, font sizes (>= 11.00 px at 739.0 px and 697.2 px), zero `<style>` blocks, and zero `var()` tokens.

---

## 4. Your Final Deliverable

Now that you have Auditor 2's exact ruling (`94df145f`), the CEO's ratification of Option B, and these executive execution requirements:

1. **Record Option B** in your architecture files on `arena/edcf8c4f-mp`.
2. **Issue the comprehensive `FINAL-IMPLEMENTOR-MASTER-PROMPT.md`** containing the 376-line self-contained paste block covering all four workstreams, the pre-flight doubt protocol, and the five sequential test gates (`build_book.py`, `nodash.py`, `figcheck.py --strict`, `register_check.py --strict`, `check_chapter.py --strict`).

Please output the complete paste block so the Chief Architect can perform the final inspection and trigger immediate implementation.
