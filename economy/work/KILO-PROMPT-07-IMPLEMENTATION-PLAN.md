# Kilo Prompt 07 — Implementation Plan

**Repository:** `sindhusinha10-cmyk/mp`
**Branch:** `arena/861081c9-mp`
**Current HEAD:** `1eb60ef` (pushed)
**Lane:** Kilo Code — all Economy Displays 01–26, source/examination locks, production SVG, shared ledgers, generated build and freeze
**Supersedes:** Kilo Prompt 05 and Cline Lane C ownership of Displays 09–23

---

## 1. Current State (as of HEAD `1eb60ef`)

### What is complete
| Item | Status |
|------|--------|
| SKU-CH01 (Display 01) implementation check | 0 findings |
| SKU-CH02 (Display 02) implementation check | 0 findings |
| SKU-SRC-01 implementation check | 0 findings |
| Design check (all 44 units, 199 stories) | 0 findings |
| nodash (both Display HTML files) | 0 dash codepoints |
| `verify_final2.py` | Exit 0 |
| `number_census.py --allow-unverified` | 0 findings on both displays |
| D1 research results | RR-17 (D01), RR-18 (D02) written |
| Research ledgers (D01/D02) | Representations BUILT/D2_LOCKED, maths RESEARCHED, facts RESEARCHED, current CLOSED, terms VERIFIED, assets BUILT with alt text |
| Product stories | US-CH01, US-CH02, US-E01-S1..S6, US-E02-S1..S6 marked DEV_DONE |

### What is blocked (7 hard blockers — external inputs only)
| # | Blocker | Required input | Owner |
|---|---------|---------------|-------|
| 1 | Schemes ledger: zero included rows | Scheme data deposit | User / Auditor 2 |
| 2 | Question ledger: zero actual question rows | Official PYQ papers and keys | User / Auditor 2 |
| 3 | Mains Tier A: 0 of 104 handwritten slots | Genuine handwritten answers | User |
| 4 | Current evidence ledger: zero VERIFIED rows | Verified current data from official deposits | User / Auditor 2 |
| 5 | Visual density ledger: zero stations proofed | Human visual proof | Auditor 2 |
| 6 | Research ingestion: 0 of 42 COMPLETED | Research results marked COMPLETED | Auditor 2 |
| 7 | User story acceptance: 0 of 182 ACCEPTED | Auditor 2 acceptance | Auditor 2 |

### Unit test state
| Test | Status |
|------|--------|
| `test_amended_chapter_drafts_fail_for_the_right_reasons` | FAIL — stale expectations; HTML/ledgers fixed but test not updated (per rules, test is not edited) |
| `test_researched_formula_without_formula_text_fails` | FAIL — pre-existing, unrelated to Lane K changes |
| Overall | 2 of 37 fail |

### Cline Lane C state (Displays 09–23)
- Production HTML: 0 of 15 present
- D1 research files: 0 of 15 present
- Proposal files exist under `economy/work/cline-lane-c/` (7 files), none integrated into canonical ledgers
- RR-25 to RR-39 all BLOCKED on official deposits (none deposited locally)
- Cline is moving to English per Prompt 07 — needs handoff confirmation

### Key constraints from Prompt 07
- Kilo must NOT edit Cline display HTML (Displays 09–23) until Cline reports handoff or Project Lead resolves collision
- Kilo must fetch before every return, record local/remote heads
- No force push, no destructive reset, no blind checkout over local changes
- One bounded unit per return; no blanket completion claims
- `--allow-incomplete` is regression only; strict audit is the real gate
- Only Auditor 2 marks ACCEPTED; Kilo marks DEV_DONE
- Zero em/en dashes, sentences ≤45 words, stations ≤650 words, register <3 markers/1000

---

## 2. K00 — Safe Transition (Cline Handoff)

**Objective:** Secure Cline's Economy handoff before touching any Cline-owned path.

**Tasks:**
1. Ask Cline for its current uncommitted and pushed Economy handoff (Displays 09–23)
2. Inventory `economy/work/cline-lane-c/` — already read: 7 proposal files, none canonical
3. Inventory `economy/research/research-result/RR-25-ch09-d1-research.md` through `RR-39-ch23-d1-research.md` — all 15 BLOCKED on official deposits
4. Record commit, files, status, open questions, proposal IDs
5. Do NOT alter any in-flight Cline path until Cline confirms handoff or Project Lead resolves collision

**Deliverable:** A K00 handoff section appended to `economy/work/PROGRESS-REPORT.md` recording:
- Cline commit and files
- All 15 RR-25 to RR-39 statuses (all BLOCKED)
- All 7 cline-lane-c proposal file names and statuses
- Any unresolved collisions

---

## 3. K01 — Independent Baseline

**Objective:** Record the true current state at HEAD `1eb60ef` by rerunning all checks (do not assume historical numbers).

**Checks to run:**
| Command | Purpose |
|---------|---------|
| `python3 economy/work/speckit_unit_check.py --mode design` | Prove SpecKit package shape |
| `python3 -m unittest discover -s economy/work/tests -v` | Unit suite |
| `python3 economy/work/speckit_unit_check.py --unit SKU-CH01 --mode implementation` | Display 01 scoped check |
| `python3 economy/work/speckit_unit_check.py --unit SKU-CH02 --mode implementation` | Display 02 scoped check |
| `python3 economy/work/audit_economy.py` | Strict global audit |
| `python3 tools/nodash.py` | Zero em/en dash check |
| `git diff --check` | Whitespace and conflict check |

**Review K-01 to K-04** from `book/AUDITOR2-TWO-BOOK-VALIDATION-AND-RECOVERY-01.md` before declaring K0 complete.

**Deliverable:** K01 section in PROGRESS-REPORT.md with exact commands, exit codes, findings, and test names.

---

## 4. K02 — Fix Tests Without Losing Detection

**Objective:** Repair the two failing tests while preserving their defect-detection intent.

**Test 1: `test_amended_chapter_drafts_fail_for_the_right_reasons`**
- Current: expects SKU-CH01/CH02 to exit non-zero with stale strings (`missing station anchor e01-s4`, `stale base year claim`, `source locator is generic or missing`, `built representations: 0 of 24`, `product story is not DEV_DONE`)
- Reality: those issues are fixed; the test now exits 0
- Problem: per rules, tests must not be edited or weakened
- **Decision needed:** The test expectations are stale relative to the corrected production state. This is a contract change that requires Auditor 2 or Chief Architect review. Record as a blocker, do not edit the test.

**Test 2: `test_researched_formula_without_formula_text_fails`**
- Pre-existing failure, unrelated to Lane K
- Investigate whether it tests a real defect that still exists
- Record findings

**Negative fixture approach (per Prompt 07):**
- Mathematics negative fixture: `formula_text`, `symbol_table`, `unit_of_result` absent in isolated fixture; checker must exit non-zero
- Chapter regression fixture: missing anchors, generic source, missing required base, missing representation; each defect caught
- Positive state tested separately

**Deliverable:** K02 section recording diagnosis, evidence, and whether any test revision was submitted for audit.

---

## 5. K03 — Reconcile Claims to Objects

**Objective:** Verify every claimed `BUILT`, `D2_LOCKED`, `CLOSED`, `VERIFIED`, `DEV_DONE` row against actual evidence.

**Tasks:**
1. Map every claimed built/locked visual: asset ID → exact built file → served occurrence → source → text twin → alt text → rendered size → human proof
2. Check `CLOSED`, `RESEARCHED`, `VERIFIED`, `DEV_DONE` rows against real sources and acceptance criteria
3. Record before/after IDs and reasons for any corrections
4. Never turn a missing original example into a claimed textbook quotation
5. Focus on Display 01/02 rows first (already seeded), then expand to other displays as work proceeds

**Deliverable:** K03 section with IDs inspected, evidence, original status, corrected status, reason.

---

## 6. K04 — Evidence and Source Locks

**Objective:** Compare actual source register paths with opened PDF paths and hashes.

**Tasks:**
1. Verify all 18 RESOURCE-MANIFEST-01.tsv rows are DEPOSITED with valid SHA-256 and page counts
2. Open official source inventory (OSR rows) — all currently PENDING
3. Open examination source inventory — zero counted official deposits
4. For each numerical claim in RR-17/RR-18, locate the real PDF, identify edition, printed and PDF page
5. Open official syllabus, notification, paper and key by exam and stage
6. Record publisher, source date, opened date, release period, unit, denominator, geography, price basis, revision status
7. Do NOT call coaching papers official PYQs
8. Check base revision claims against actual released series

**Deliverable:** K04 section with source register vs opened path comparison, gaps, and exact locators.

---

## 7. K05 — D1 and D2 Per Display (All 26 Displays)

**Objective:** Research, map, and design each display before implementation.

**Display sequence (per Prompt 06/Prompt 07):**
1. Display 05 (module opener after Sprint 1)
2. Display 03
3. Display 04
4. Display 06
5. Display 07
6. Display 08
7. Display 24
8. Display 25
9. Display 26 (integration displays)
10. Displays 09–23 (former Cline lane, after Cline handoff)

**Per display tasks:**
1. Review six station IDs and four planned subtopics per station
2. Enumerate syllabus anchors, reader tasks, sources, gaps, limitations, calculations
3. Conceptual explanation, current and MP evidence, examination use, data form
4. D1: identify actual source pages or clearly marked gaps
5. D2: choose representation based on found evidence (not planning index alone)
6. Record rejected alternatives, component and asset IDs, data twin, mobile/grayscale/print plan
7. Write numbered D1 result (RR-XX-ch##-d1-research.md)
8. Do not force a universal story; match representation to data form

**Deliverable:** One D1 result file per display, plus D2 design notes.

---

## 8. K06 — Implement One Bounded Display Per Return

**Objective:** Implement displays one at a time with full verification.

**Per display implementation:**
1. Maintain source, number, term, mathematics, fact, current, visual and question ledgers
2. Preserve each item under its native story ID (no bulk marking)
3. For each fact: meaning, importance, mechanism, limits, verified source
4. For formulas: define every symbol, unit, derivation, worked example, interpretation
5. MP and banking material in separate streams; mark non-comparable data
6. Original model questions or cited official questions, labelled honestly
7. Static HTML, print CSS, accessible tables, editable inline SVG
8. No WebGL, 3D, interactive visualizers, JavaScript carried teaching content
9. Zero em/en dashes; sentences ≤45 words; stations ≤650 words

**Verification per display:**
- `python3 economy/work/speckit_unit_check.py --unit SKU-CH## --mode implementation`
- `python3 economy/work/research_result_check.py` followed by the real result file
- `python3 economy/work/number_census.py` followed by the real HTML file
- Desktop, phone, grayscale, A4/PDF proof

**Deliverable:** One implementation return per display with exact files, commands, exits, human proof, blockers.

---

## 9. K07 — Build, Integration and Freeze

**Objective:** Final reader build, Cline proposal integration, and freeze.

**Tasks:**
1. Integrate approved Cline shared ledger proposals ID by ID (after Cline handoff)
2. Never hand-edit generated output if the build contract generates it
3. Preserve legacy `01-macro-foundations.html` until reviewed migration decision
4. Update source-to-built-reader provenance
5. Render responsive and print proofs
6. Review asset rights and zero typography
7. Run full unit suite and strict global audit
8. SKU-FREEZE-01: current refresh, full regression, final acceptance

**Deliverable:** Freeze report, strict audit exit zero, all blockers resolved or formally accepted.

---

## 10. Immediate Next Actions (First Return)

1. **K00:** Ask Cline for Economy handoff; inventory cline-lane-c/ and RR-25 to RR-39
2. **K01:** Rerun all checks at HEAD `1eb60ef`; record exact numbers
3. **K02:** Diagnose the 2 failing tests; determine if test revision is needed (submit for audit, not self-edit)
4. **K03:** Reconcile Display 01/02 claims against actual objects
5. **K04:** Verify source register vs opened paths for RR-17/RR-18 sources
6. **Next display:** After K0-K4, begin Display 05 as the next module opener (SKU-CH05)

---

## 11. Blockers Requiring External Input

| Blocker | Required | Owner |
|---------|----------|-------|
| Official source packs (OSR-001 to OSR-004 PENDING) | GDP/CPI/IIP/WPI-PPI releases deposited | User / Auditor 2 |
| Official examination papers | UPSC/MPPSC syllabi, papers, keys | User / Auditor 2 |
| Genuine Mains Tier A handwriting | 104 handwritten answer slots | User |
| Cline handoff confirmation | Displays 09–23 uncommitted/pushed state | Cline / Project Lead |
| Test revision for stale expectations | Auditor 2 or Chief Architect review | Auditor 2 / Chief |

---

## 12. Acceptance Definition

Programme complete only when:
- All 26 Economy displays pass unit and product criteria
- Source, examination and official data locks closed from deposited evidence
- Prelims, schemes, visuals and genuine Mains materials complete
- Generated reader and back matter derive from accepted sources
- Strict audit passes or every exception formally accepted by Chief
- No unresolved blocker hidden in narrative

**Only Auditor 2 marks ACCEPTED.** Kilo marks DEV_DONE per unit.
