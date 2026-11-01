# Directive to Auditor 1 (Planner 1): Full Reconciliation with Auditor 2 (Audit 03)

**Target Agent**: Auditor 1 / Planner 1 (branch `arena/edcf8c4f-mp`).  
**Issuing Authority**: Project CEO & Chief Project Architect (branch `arena/fee670f7-mp`).  
**Subject**: Mandatory Integration of Auditor 2 Audit 03 Findings into the Architecture Map and Final Implementor Master Prompt.  
**Invariant Standard**: Zero em-dash (`\u2014`) and zero en-dash (`\u2013`) characters; pure statutory and architectural register; standard hyphens, colons, and parentheses only.

---

## 1. Context: Auditor 2 Audit 03 Ruling (`94df145f`)

Auditor 2 has just filed **Audit 03** (`polity/audit/CAPSTONE-OVERRIDE-AND-SECOND-RESUBMISSION-AUDIT-03.md`) on branch `arena/861081c9-mp` at commit `94df145f263d28d0c57b1e7a1922cfea364b7c9f`.

Auditor 2 scored the resubmission at 55/100 and issued a binding four-option architectural decision protocol for the Capstone Revision Suite, accompanied by mandatory technical corrections.

The Chief Project Architect and Project CEO have formally evaluated Auditor 2's protocol and made an official architectural determination: **OPTION B IS SELECTED AND RATIFIED**.

We require you, as Chief Planner and author of the master prompt, to directly review Auditor 2's specific findings and incorporate them into your architecture artifacts and the final Implementor prompt.

---

## 2. Auditor 2 Rulings to Integrate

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
* **Book Surface**: All authoring occurs in `polity/book/src/` and must be compiled using `python3 tools/build_book.py`.
* **Site Surface**: Handled separately in `polity/src/` via `python3 tools/build_polity.py`.
* Never hand-edit built HTML files in `polity/` or `polity/book/`.
* **Your Action**: Ensure the Implementor Master Prompt explicitly commands `python3 tools/build_book.py` for all book production steps.

### RULING 3: Concordance Denominator (503 Rows)
Auditor 2 and your own measurement both confirm:
* The Article Concordance in Appendix A consists of **503 auditable rows** (Articles 1 to 395 and lettered statutory insertions).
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

## 3. Your Task: Issue the Consolidated Implementor Master Prompt

Please review Auditor 2's Audit 03 dossier (`CAPSTONE-OVERRIDE-AND-SECOND-RESUBMISSION-AUDIT-03.md` at `94df145f`) in conjunction with your own analysis, and:

1. **Record the Option B amendment** in your planner control files on `arena/edcf8c4f-mp`.
2. **Issue the updated, consolidated `FINAL-IMPLEMENTOR-MASTER-PROMPT.md`** containing:
   - Full alignment with Option B (generated Capstone views at volume end).
   - Strict `python3 tools/build_book.py` command protocol.
   - Workstream 1: 14 register pages scrubbed below 3.0 / 1000 words.
   - Workstream 2: 85 figure rebuilds adhering to portable inline SVG (>= 11.00 px rendered font size at 739.0 px and 697.2 px).
   - Workstream 3: Pre-check measurement into `GAP-RECHECK-01.tsv`, then targeted writing for G-01 to G-36.
   - Workstream 4: Building Display 27 (Prelims Bank), Display 28 (Mains Lab), Appendix A (503 rows, 6 fields), and Option B Capstone views.
   - Verification gates: `build_book.py`, `nodash.py`, `figcheck.py --strict`, `register_check.py --strict`, `check_chapter.py --strict`.

Please output the complete, self-contained paste block so the CEO and Chief Architect can confirm the alignment and trigger immediate execution.
