# US-14 Deviation Audit Brief: Auditor3 Cross-Fleet Audit

**Objective:** Define "cross-fleet deviation audit" in the AVD History book pedagogical context, identify workers/deviations to audit, and establish audit criteria and methodology.

---

## 1. Definition: "Cross-Fleet Deviation Audit"

In the AVD History book project, a **cross-fleet deviation audit** is a bounded, independent inspection of worker-produced artifacts across all active "fleet" lanes (Researcher2, Chief, Auditor3, Kilo, DeepAI Mak) to verify whether delivered outputs satisfy the **stated acceptance criteria** for the H17 chapter. The audit is:

- **Cross-fleet**: spans multiple independent workers/sessions, not a single-author self-review
- **Deviation-focused**: identifies where outputs *deviate* from — or *satisfy* — the explicit criteria defined in each worker's story/assignment
- **Independent**: performed by a reviewer (Auditor3) who recuses from his own artifacts and does not accept his own work
- **Bounded**: limited to inspected commits, mail evidence, and static checks; no whole-book acceptance claimed

This is distinct from a "full-source audit" or "fabricated peer approval." The audit inspects *artifacts against criteria*, not claims against an undefined truth.

**Source:** US-14 description (work/coordination-v1/data/stories/US-14.json), Audit Leads Blueprint (work/coordination-v1/AUDIT-LEADS-BLUEPRINT-AND-LIVE-VISIBILITY-PLAN.md:18: "Two-of-three is currently an approval policy requiring explicit serialized records, not an authenticated voting service").

---

## 2. Workers / Deviations to Audit

The audit inspects outputs from the following workers/fleets, extracted from their recorded commits and mail evidence:

| Worker/Fleet | Story/Assignment | Status | Audit Focus |
|---|---|---|---|
| **Researcher2** | H17 S4/S5 claim map (R2-015, R2-022) | PROPOSED/IN_PROGRESS | UNSUPPORTED/CONFLICT claims; source-locator gaps; 91 checkable claims graded UNSUPPORTED/CONFLICT |
| **Chief** | H17 staging/frozen candidate (commit 4e351c5) | frozen/fixed | Acceptance gates; CHIEF D1-D10 doubts; two-of-three quorum; source conflict adjudication |
| **Auditor3** | US-02 audit lane | IN_PROGRESS | Deviation instructions; bounded worker corrections; image lane blocked (no READY brief) |
| **Kilo** | US-05/US-12 technical lane | READY (pending freeze) | Browser/AT/print proof; zero em-/en-dashes; overflow/contrast; print proof (NOT_RUN) |
| **DeepAI Mak** | H17 military repair proposal (S6) | COMPLETED/review-required | F1-F5 source conflicts; exact-byte retests; qualification of timeframes |
| **Owner** | Cross-chapter coordination | AUTHORITY | Freeze target revision; serialise Chief/Researcher2 decisions; no canonical promotion |

**Specific deviations identified from claim-map audit:**

- **F1:** Madras/Bombay 1:3 vs 2:5 army ratio (Spectrum secondary source conflict)
- **F2:** Martial-races doctrine compressed into Peel 1859 (source places development later)
- **F3:** Practice companion claims "MPPSC 2024 scheme alignment" without authenticated official evidence
- **F4:** Claim map rows unsupported by ledger (regional administration, genealogy)
- **F5:** DeepAI execution-plan mail mandates exact historical premises before sources settle

**From US-14 overlap with US-02:** Preserve proposal, do not launch duplicate full audit. Bounded worker-deviation instructions can be US-02 subtask findings after Chief/actual Auditor3 checkpoint; release separately for distinct nonoverlapping scope.

---

## 3. Audit Criteria

Each worker output is graded against these **zero-tolerance** criteria:

| Criterion | Requirement | Evidence Type |
|---|---|---|
| **Zero em-dashes** | No U+2014 (—) or U+2013 (–) in authored text | Text scan of output file |
| **Zero en-dashes** | No U+2011 (-) in authored text | Text scan of output file |
| **Source traceability** | Every factual claim must have an inspected locator (PDF page, section, mail ID, commit hash) | SOURCE-ENVIRONMENT.json, claim map, BLU ledger |
| **Rendered/AT/print test** | Static structure verified; browser/AT/print proof noted as NOT_RUN where absent | STATIC-RESULTS.json, WEBPAGE output |
| **Scope boundaries** | No claims outside verified topic/subtopic scope; no silent expansion | Topic matrix, blueprint section 3, claim map grades |
| **No fabricated approval** | No self-approval; no model diversity as independence proof; two distinct mail decisions required for release | Audit Leads Blueprint:5-6 |
| **IMAGE_LANE_BLOCKED** | No image generation without READY image story and approved brief | US-14: "If no READY image brief exists, record IMAGE_LANED_BLOCKED_NO_READY_BRIEF" |

**Grading scale:** PASS (all criteria met), FAIL (any criterion violated), UNVERIFIABLE (inspected bytes not available or criterion inapplicable).

---

## 4. Current Worker Outputs to Audit

### 4.1 Static Structure Results (H17 staging commit 4e351c5)

From STATIC-RESULTS.json (sha256: 4354f213083a59b7e28a7b87e5b3fcc9c7b4f8ac9ccac689ec716566d3a11d5a):

- **0 dashes** (em or en) in authored text ✅
- **0 script elements** detected ✅
- **0 banned tokens** (phase-trigger, phase-mech, phase-mechanism, phase-outcome, phase-trap) ✅
- **1 H1** (correct) ✅
- **0 duplicate IDs** ✅
- **0 broken internal links** ✅
- **0 external resources** detected ✅
- **4 inline SVGs** with title/desc ✅
- **12 tables** all with captions ✅
- **NOT_RUN** items: Browser rendering, Screen-reader/keyboard trial, Monochrome print proof, Full source verification, Actual learner transfer trial

### 4.2 Source Environment

From SOURCE-ENVIRONMENT.json:

- pypdf 7.1.1, beautifulsoup4 4.15.0, weasyprint 70.0 installed
- Print attempt FAILED: missing system libpango-1.0-0 (no PDF proof produced)
- Browser/screen-reader: NOT_RUN
- Sources: Local PDFs only; no source access inferred from mail

### 4.3 H17 Claim-Map Audit (Researcher2 output)

From R2-015 and R2-022 JSON files: 91 checkable claims across S4 and S5:

- **35 VERIFIED_LEDGER** claims (ledger states the fact)
- **25 SUPPORTED_REPO** claims (another repo document asserts, but ledger does not)
- **20 UNSUPPORTED** claims (no inspected repo document asserts them)
- **11 CONFLICT** claims (two+ repo documents contradict)

**Key deviations (UNSUPPORTED/CONFLICT):**

- S4-02: Five-district list not asserted anywhere inspected
- S4-06: 1857 status for Rewa, Orchha, Panna, Dhar not recorded
- S4-08: Sagar/Narmada administrative attachment not in ledger/blueprint/chapter
- S4-14: Chandi religious detail has no repository support
- S5-02: Betwa date 1 April 1858 unsourced
- S5-03: 3 April breach date and night breakout unsourced
- S5-09: "Regime governed in Peshwa's name with Rao Saheb" has no source locator
- S5-18: "Only man among them" caution without locator for either version
- S5-33: John Lawrence mention not in ledger/blueprint/H17B
- S5-35: Savarkar book year 1909 not in any inspected document
- S5-40: Table row listing Holkar among British allies contradicts ledger and S4

### 4.4 Chief frozen candidate (commit 4e351c5)

- H17 staging HTML at work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html
- SHA256: 4354f213083a59b7e28a7b87e5b3fcc9c7b4f8ac9ccac689ec716566d3a11d5a, 124352 bytes
- Differs from prior revisions d5033a63 and technical report 3cba25f9
- Four F1-F5 findings requiring source adjudication or qualification

### 4.5 Auditor3 current state

- US-14: PROPOSED, no assigned work, Eleven of thirteen stories PROPOSED with empty assignee
- No READY image story exists → IMAGE_LANE_BLOCKED_NO_READY_BRIEF
- US-02: IN_PROGRESS, auditor3 as auditor
- Deviations from US-02 can be subtask findings but must not duplicate full audit

### 4.6 Kilo technical lane

- US-05/US-12: pending author freeze
- Requires: real browser, screen-reader/keyboard where available, overflow/contrast and print proof
- NOT_RUN: browser rendering, screen-reader/keyboard trial, monochrome print proof
- Zero em-/en-dashes in authored text

---

## 5. Audit Methodology (Stepwise Procedure)

### Phase 1: Freeze and Inventory (Day 1)
1. Freeze input chapter registry and exact manuscripts (commit hash 4e351c5 for H17 staging)
2. Inventory actual syllabus editions, book editions, and access
3. Verify registry scope (latest scope 1915-1942, not assumed 28 chapters or H20 boundary 1947)
4. Record exact prerequisite/source/design decisions

### Phase 2: Analyst Reports (Day 2-3)
1. Analyst (Auditor3) reports topic/subtopic matrix per worker
2. For each worker, mark each dimension INSPECTED/PARTIAL/NOT_ASSESSED:
   - Expected learner outcome
   - Prerequisites
   - Actual explanation
   - Factual/source gaps
   - Visual usefulness
   - Practice/revision
   - Representation/placement
   - Technical evidence and uncertainty
3. Actual peer(s) challenge the report, with authorship/conflict declarations, tests and exact comments

### Phase 3: Grading Each Item (Day 4)
For each worker output, grade per criterion:

| Output | Grade | Path Evidence | Defect | Required Change |
|---|---|---|---|---|
| R2-015 claim map (91 claims) | See individual grades above | R2-015.json, R2-022.json, BLU ledger | UNSUPPORTED/CONFLICT claims without source locators | Add inspected locator or regrade as UNSUPPORTED; qualify timeframes |
| Static structure (H17 staging) | PASS (0 dashes, 0 banned tokens, 1 H1, 12 tables with captions) | STATIC-RESULTS.json | NOT_RUN: browser/AT/print | Schedule browser/AT/print test; record NOT_RUN |
| Chief frozen candidate | PASS (static structure) | REVIEW-AND-FLEET-REPAIR-RETURN.md | F1-F5 source conflicts | Qualify timeframes; preserve disagreements in source ledger; do not silently harmonize |
| Auditor3 US-02 outputs | CASE-BY-CASE | US-02 work records | Varies | Bounded written instruction per FAIL |
| Kilo US-05/US-12 | CASE-BY-CASE | US-05/US-12 work records | Varies | Bounded written instruction per FAIL |
| DeepAI Mak S6 repair | CASE-BY-CASE | S6-SOURCE-HANDOFF-016.json | F1-F5 | Exact-byte retests; qualification; no silent harmonization |

### Phase 4: Bounded Written Instructions (Day 5)
For each FAIL, issue one bounded written instruction to the responsible worker containing:

- **Exact path** of the defective artifact
- **Defect** (precise description, with line numbers/sections)
- **Required change** (what to modify, with acceptance condition)
- **Paths not to touch** (scoping boundary)
- **Copied to** Chief and Researcher 2

Instructions must not expand authority; they are bounded and do not constitute acceptance.

### Phase 5: Report Publication (Day 6)
Publish one report with:
- Sender, recipients
- Inspected commit hashes
- Findings by grade (PASS/FAIL/UNVERIFIABLE)
- Instructions issued
- Scope not verified
- Next checkpoint

**Output:** `work/reports/AUDITOR3-DEVIATION-AUDIT-<input-revision>.md` plus copy of each instruction sent.

### Phase 6: Independent Reviewer Gate
- Distinct reviewer (not Auditor3) inspects repair proposals
- Two affirmative mail decisions from {Chief Main, Chief Demo/Clone, Researcher2} on the SAME report/blueprint/story-package SHA256
- No author self-approval
- If two eligible independent approvers unavailable, stay pending

---

## 6. Gaps Needing Filling

| Gap | Current Status | Required Action |
|---|---|---|
| **No READY image brief** | US-14: IMAGE_LANE_BLOCKED_NO_READY_BRIEF | Record blocker; do not generate filler image |
| **Browser/AT/print proof** | ALL workers: NOT_RUN | Run actual browser render or record NOT_RUN with justification |
| **Two-of-three approval** | Policy defined but not implemented in CLI | Kilo must implement gate; until then Chief validates mail evidence manually |
| **Source locators for 11 CONFLICT claims** | R2 claim map has no locators | Researcher2 must supply PDF page/section locators or regrade |
| **Zero em-/en-dash verification** | Static scan shows 0, but manual check needed | Kilo or Auditor3 to run text-scan on all authored outputs |
| **Print proof via WeasyPrint** | Failed: missing libpango-1.0-0 | Install system dependency or record NOT_RUN |
| **Chief/Researcher2 triage of US-14** | US-14 PROPOSED, needs claimant | Chief or Researcher 2 must confirm actual assignee and receipt |
| **Repair proposal independent review** | F4 (claim map) requires distinct reviewer | Distinct reviewer must inspect S6-MILITARY-REPAIR-PROPOSAL.html |

---

## 7. Recommended Approach with Independent Reviewer

1. **Chief triages US-14 to READY** — confirms an actual assignee and receipt (currently no claimant)

2. **Auditor3 conducts bounded cross-fleet audit** using the 6-phase methodology above, producing:
   - `work/reports/AUDITOR3-DEVIATION-AUDIT-4e351c5.md`
   - Bounded written instructions for each FAIL, copied to Chief and Researcher 2

3. **Distinct reviewer (not Auditor3) inspects repair proposals**:
   - S6-MILITARY-REPAIR-PROPOSAL.html (Mak's repair proposal)
   - R2-015/R2-022 claim map revisions
   - Kilo technical lane outputs

4. **Two-of-three approval** from {Chief Main, Chief Demo/Clone, Researcher 2} on the same SHA256 package:
   - Authorizes pool integration/readiness only, not factual/release acceptance
   - Changed package hash invalidates prior decisions

5. **Owner final authority** — sees actual chapter URL and can comment by stable section IDs
   - No full chapter acceptance or release certified until all gates close

6. **Image lane**: Record IMAGE_LANE_BLOCKED_NO_READY_BRIEF with date; no filler generation

7. **Preserve not-conflate**: Do not conflate submitted placement with accepted image evidence; do not claim all models active from dispatch text

---

## Cross-References

- **Chief/Directive mail**: DISPATCH-FLEET-DO-NOT-STOP.md (CHIEF section in claim map); chief serialises confirmation against actual availability and current claims
- **Fleet Directive**: AUDIT-LEADS-BLUEPRINT-AND-LIVE-VISIBILITY-PLAN.md — two-of-three quorum, lead workstreams, independent verification/release lead
- **US-02 overlap**: Preserve proposal; bounded worker-deviation instructions can be US-02 subtask findings after Chief/actual Auditor3 checkpoint; release separately for distinct nonoverlapping scope
- **H17-FULL-PIPELINE static results**: 0 dashes, 0 scripts, 0 banned tokens, 1 H1, 12 tables with captions, NOT_RUN items noted
- **Source environment**: PDF550/551 extracts recorded; pypdf 7.1.1; weasyprint 70.0 (print failed missing libpango)
- **DOUBT doubts D1-D10**: From DOUBT mailbox e769be399cd0482b981e292d34b46876 — approved defaults recorded; blueprint not corrected