# Spec-Kit 003 - Doc 07: Content Quality, Storytelling Craft & Existing Standards Audit

**Spec ID:** `003-unified-fast-architecture-and-audit`
**Status:** LOCAL SPECIFICATION (Zero Drive Writes Until Owner Approval)
**Zero-Dash Rule:** 0 `U+2013` (en-dash), 0 `U+2014` (em-dash). Plain ASCII `-` only.

---

## 1. Purpose & Honest Recon Summary

A pipeline can pass every technical gate (`200 OK`, valid JSON, valid SHA-256, `0` bad dashes) and still produce a weak book: garbled OCR, illogical TOC progression, misplaced claims, repetitive AI filler, unreadable SVGs, or invented historical scenes.

Before designing a new content-quality layer from scratch, we performed a full cross-audit of:
1. **What Researcher 1, Researcher 2, and the Chiefs ALREADY designed, tested, and generated** in Google Drive and `release_bundle/`.
2. **What Mak's Content & Output Quality Framework adds** (and where both Mak's and our earlier Spec-Kit 003 planning were too narrow because they missed the rich standards already built).
3. **What Researcher 2 and the Chiefs MISSED** (enforcement gaps, internal policy contradictions, silent subject-leak bugs, unwired evaluators, and missing non-PSC storytelling craft).
4. **How we unify all three into one non-limiting, DB-backed, 3-Tier Content Quality & Multi-Domain Storytelling Engine** across all 4 `domain_profile`s (`exam_psc`, `technical`, `general`, `current_affairs`).

---

## 2. Complete Inventory: What Researcher 1, Researcher 2 & Chiefs ALREADY Built

### 2.1 Governing Pedagogy & Storytelling Manuals
1. **`TEACHING-STANDARD-02.md` (Researcher 1 Governing Authority - Supersedes `TEACHING-STANDARD-01.md`)**
   - Core Principle: **"Freedom in Form, Rigor in Outcomes."**
   - Explicitly **withdraws** forced 8 fixed beats per station, mandatory exam trap boxes, `>= 1 SVG per station` quotas, and rigid sentence-length pass/fail gates (demoted to diagnostics).
   - Enforces the **8-Step Pre-Write & Review Process**: (1) Investigate learner questions & evidence -> (2) Set learner goals & syllabus scope -> (3) Teaching blueprint -> (4) Independent Specialist AI challenge -> (5) Phase Architect recommendation -> (6) Main Architect approval (NO writing before this) -> (7) Author writes -> (8) Test, revise, retest (a producer NEVER accepts its own work).
   - Defines the **4 Learner Assessment Questions + S-Transfer Test**:
     - Can the learner follow the explanation?
     - Do they understand the facts and their relationships (why, not just what)?
     - Can they interpret the visuals without a teacher beside them?
     - **S-Transfer Test:** Can a fresh reader apply the chapter to an unseen question the material supports? (If it fails this, the chapter fails regardless of tool scores.)
   - Codifies **Claude 6.4** (raster image = atmosphere; native SVG = meaning), **Claude 6.5** (Look, Notice, Think, Link, Check visual walkthrough), and **Kimi P6/S5/T5** (visual-verbal callout cooperation + Teacher Logic Test: prose alone must reconstruct the reasoning if visuals vanished).
2. **`HISTORY-TEACHING-STYLE-MASTER-SPEC.md` (58.6 KB)**
   - **3-Pillar Hybrid System:** History Connect (analytical documentary) + Khabargaon / Alif Laila (cinematic narrative) + Bookstawa (frame clarity).
   - **10 Core Pedagogical Pillars:** Triple-Hook Opening, Continuity Bridge & Time-Rewind, Character Psychology ("Face vs. Brain") & Chekhov's Gun, Macro-Micro Zooming, Detective Twist & Multi-Evidence Historiography, Jargon Demystification & Concrete Logistics Math, Epistemic Honesty & Myth-Busting, Act-Based Cliffhangers, Structural Synthesis ("4 Walls"), Active Recall Endcap.
   - **6 Callout Tags:** `[MAP ANCHOR]`, `[TERM DECODER]`, `[LOGISTICS MATH]`, `[HISTORIANS DEBATE]`, `[MYTH VS REALITY]`, `[EXAM ANCHOR]`.
   - **Visual Standards:** 6-Part Raster Image Justification Spec; 5 SVG Archetypes (`#FAF8F5` canvas, `#1E293B` ink, `#B91C1C` / `#0F766E` / `#B45309` accents, `>= 12px` text); 12-Point Editorial QC Checklist; Section 10.1 (6 Implementor Qs) & Section 10.2 (6 Independent Validator Gates).
3. **`BOOKSTAWA-TEACHING-METHODOLOGY.md` (33.2 KB)**
   - Audited 5 Bookstawa videos; defines **1-1-1 Micro-Frame Rule** and **4-Step Frame Progression** (Macro Boundary -> Zoom-In Mechanic -> Exam-Pruning Micro-Note -> Closure & Hand-Off).
   - **6 Static Inline SVG + 2-4 Sentence Micro-Story Underneath Archetypes:** Movement Map, 10-Dot Electorate Simulation, Voting-Math Bar, Taxonomic Tree, Before->Change->After Diff Matrix, Everyday-Prop Metaphor (e.g., Car Bumper/Airbag, Gullak).
   - **4 Causal Linking Engines:** "Drawback -> Next Act", "Before -> Change -> After Diff", "Why-First Paradox", "Layered Formula Ladder (M0 -> M4)".
   - **Mandatory 6-Heading Act Architecture** for Polity Historical Acts (1773-1935).
   - **Multi-Book Routing Matrix:** History (40/35/25 Bookstawa / History Connect / Alif Laila), Polity (70/30 Bookstawa / History Connect), Economy (75/25 Bookstawa / Analytical Data).
   - **Non-Limiting AI Authoring Protocol:** "Quality floor, NOT a creative cage."

### 2.2 Question Registers, User Stories, Acceptance Criteria & Executable Checkers
1. **`MASTER-QUESTION-AND-PLACEMENT-REGISTER.md` (Step 0 to P16):** Maps every core question and owner across Step 0, Step 1 (`P0-P2.5`), Step 2 (`P3`), Step 3 (`P4-P9`), and Step 4-5 (`P10-P13`).
2. **`07-STAGE-CRITERIA-REGISTER.md`:** `C1-01..C1-12`, `C2-01..C2-12`, `C3-01..C3-12`, `X-01..X-06`, with strict 5-word verdict vocabulary (`PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`, `PENDING`).
3. **`MASTER-UNIFIED-PHASE-PROTOCOL.md` (33.9 KB):** 21-stop production map (`P0..P16 + Gate F`) plus **Five Question Flows** (Flow G Goals, Flow S Self-Inquiry, Flow C Confusion Protocol, Flow T Falsification Tests, Flow B Betterment Sweep).
4. **Per-Step User Story / AC / TC Suites (`testing/stories/`):**
   - `STEP0-STORIES-AC-TESTS.md` through `STEP5-STORIES-AC-TESTS.md`
   - `STEP1-ERA-PARENTING-STORIES-AC-TESTS.md` (`US-EP-01..04`)
   - `STEP3-STORYTELLING-STORIES-AC-TESTS.md` (`US-STORY-01..11`, `AC-STORY-01..18`, `TC-STORY-01a..18`) & `STORYTELLING-STYLE-AC-SPEC.md` (33.8 KB)
   - `STEP4-IMAGE-PROMPTS-STORIES-AC-TESTS.md` (Perchance CLI + 20/batch 100-cap)
   - `PIPELINE-RUNNER-STORIES-AC-TESTS.md` (`US-PLR-01..05`)
5. **Executable Quality & Storytelling Code Already Built Locally:**
   - `step1/story_builder.py`, `story_coverage.py` (`G-STORY-1..2`, `G-COV-1..4`), `story_readiness.py`
   - `step3/checkers/run_all.py` (6 validation pillars: Data & Fact, All-Books Coverage, Current Affairs & Subtopic, Storytelling & Teaching-Style, SVG & Image Validation, Technical/Zero-Dash/Print) + `storytelling_teaching_style.py`, `section_10.py`, `data_fact_checker.py`, `explanation_scorer.py`
   - `step4/quality_evaluator.py` (1,730 LOC! Already implements `evaluate_storytelling()`, `build_storytelling_judge_prompt()`, `run_blind_transfer_test()`, `audit_visual_fact_consistency()`, `detect_cross_source_contradictions()`, `generate_owner_scorecard()`, `BANNED_TEMPLATES`, and 8 `DEPTH_DIMENSIONS_SPEC`!)

### 2.3 Content Already Generated
- **Polity:** 44 chapters in `polity/book/src/` (`560,442` words, `410` tables, `43` SVGs), audited in `POLITY-RESEARCHER-FACT-AND-STORY-VALIDATION-REPORT-01.md` with 2024-2026 Supreme Court rulings (`2025 INSC 1333`, `Davinder Singh`, `MADA v SAIL`, `ADR`, BNS/BNSS/BSA).
- **Modern History:** `history/book/src/16-advent-europeans-expansion-v2.html` (`1,553` lines, `131.5 KB`, `6` SVGs) + staged `17-great-revolt-1857.staged.html` + Researcher 2's 5 Teaching POCs (including `1857 in Central India: actors, territory and aftermath`). Note: per `TEACHING-STANDARD-02.md` §6, `H16-S1` is an unapproved demonstration draft (`Investigation`, `Goals`, `Specialist Challenge`, `Main Architect Approval`, `Transfer Test`, and `Independent Review` are `NOT_RUN`, and 18/77 claims await source resolution).

---

## 3. Gap Analysis: What Mak & Earlier Spec-Kit 003 Missed vs. What Researcher 2 & Chiefs Missed

### 3.1 What Mak & Earlier Spec-Kit 003 Missed (Why Earlier Planning Was Too Narrow)
1. **Reinventing existing standards:** Earlier Spec-Kit 003 docs (`01`..`06`) spoke generically about "8-dimension teaching clarity" and "6 QA User Stories", ignoring `TEACHING-STANDARD-02.md`, `HISTORY-TEACHING-STYLE-MASTER-SPEC.md`, `BOOKSTAWA-TEACHING-METHODOLOGY.md`, `07-STAGE-CRITERIA-REGISTER.md`, `MASTER-UNIFIED-PHASE-PROTOCOL.md`, and the 10 existing `testing/stories/STEP*-STORIES-AC-TESTS.md` suites.
2. **Ignoring existing executable quality code:** `step4/quality_evaluator.py` (1,730 LOC) already has `run_blind_transfer_test()`, `build_storytelling_judge_prompt()`, `audit_visual_fact_consistency()`, `detect_cross_source_contradictions()`, and `generate_owner_scorecard()`, and `step3/checkers/run_all.py` already runs 6 validation pillars. We must wire and upgrade these existing engines instead of rewriting duplicates.
3. **Missing the pre-write investigation & challenge loop:** Mak's framework checked quality *after* generation, whereas `TEACHING-STANDARD-02.md` §4 proves that **Investigation -> Goals -> Blueprint -> Specialist Challenge -> Main Architect Approval BEFORE Writing** is what prevents shallow chapters in the first place.

### 3.2 What Researcher 2 & Chiefs Missed (Critical Gaps Uncovered in Their Own Files)
| Gap Category | Concrete Evidence Found in Audit | Risk If Unfixed |
| --- | --- | --- |
| **1. Enforcement Chasm (`11/18` `TEST_PENDING`)** | `STEP3-STORYTELLING-STORIES-AC-TESTS.md` admits `11/18` storytelling tests are `TEST_PENDING`. Largest hole: **`AC-STORY-06`** has NO executable checking quotes/scenes against the Step 2 source ledger to catch invented dialogue/facts. Also missing: `AC-STORY-14` (4-part 90% aggregate gate), `AC-STORY-02` beat ordering, `AC-STORY-08b` natural MP weaving, and `AC-STORY-12` 12px floor (`section_10.py` checks `10px`, not `12px`) + rendered SVG label-overlap detection. | AI can fabricate dramatic dialogue or overlap SVG text and still get green checks. |
| **2. Internal Policy Contradictions** | `RESEARCHER-POLITY-CHIEF-VALIDATOR-PROTOCOL-1000LOC.md` and older Squad 2 prompts still mandate `.phase-trigger/.phase-mech/.phase-outcome/.phase-trap` boxes and rigid 3/5/11-marker bands (`Gate 8`), directly violating `TEACHING-STANDARD-02.md` & `AGENTS.md §3.1/3.3`. `HISTORY-TEACHING-STYLE-MASTER-SPEC.md` & `BOOKSTAWA-TEACHING-METHODOLOGY.md` contain raw `U+2014`/`U+2013` dashes, duplicate Section 10, and mandate "2-3 SVGs per chapter" (violating withdrawn visual quotas). | Agents receive conflicting instructions and oscillate between rigid templates and freeform narrative. |
| **3. Silent `story.json` Subject-Leak Bug** | Step 1 `story.json` for `modern-history` and `economy` leaked **Polity segment titles** (`Fundamental Rights`, `Directive Principles of State Policy`). `story_builder.py` has `'economy': []` (empty `PART_MAPS`), dumping every Economy segment into `Further topics`. | Economy and Modern History outlines silently corrupt before Step 2 even runs. |
| **4. Zero Wiring to Webapp, DB & Live UI** | `step3/checkers/run_all.py`, `step4/quality_evaluator.py`, `story_readiness.py`, and `era_parenting.py` are siloed CLI scripts not wired into `server.py`, `db_store.record_step_bundle()`, or `<LiveAgentDock />`. | Owner cannot see quality scores, contradictions, or `TEST_PENDING` items in the webapp. |
| **5. Regex-Only Heuristics Easily Gamed** | `quality_evaluator.py` (`use_ai=False`) and `storytelling_teaching_style.py` rely heavily on regex keyword lists (`\bbecause\b`, `\bparadox\b`). There is no automated **Tier 2 Independent Non-Author LLM Critic + Targeted 4D Repair Loop** or **Tier 3 Owner Quality Risk Digest** wired into Step 3/4. | Verbose AI fluff with buzzwords passes regex gates while failing actual teaching. |
| **6. PSC-Only Storytelling Scope** | 95% of existing manuals target MPPSC/UPSC History/Polity/Economy. There are no storytelling/pedagogy craft standards for `technical`, `general`, or `current_affairs` books, and no cross-chapter anti-repetition memory ledger. | Non-PSC books get awkward exam-style framing, and multi-chapter books repeat the same hooks and analogies. |

---

## 4. Policy Conflict Resolution Table (Single Source of Truth)

Whenever older Chief/Researcher documents disagree, this table governs all agents and code:

| Topic | Legacy / Conflicting Rule | Governing Rule (Spec-Kit 003 + `TEACHING-STANDARD-02.md`) |
| --- | --- | --- |
| **Chapter Structure** | Mandatory `.phase-trigger`, `.phase-mech`, `.phase-outcome`, `.phase-trap` boxes; 8 fixed beats in fixed order | **BANNED as mandatory templates.** Form follows evidence and learner goals. The 8 beats and 6-heading Act pattern are *optional tools*, never quotas. |
| **Visual Quotas** | Mandatory `>= 1 SVG/station` or `2-3 SVGs/chapter` | **Withdrawn.** Use an SVG/visual whenever it clarifies a relationship (space, sequence, mechanism, comparison); zero decorative filler. |
| **SVG Typography** | `section_10.py` checks `>= 10px` | **Upgraded to `>= 12px (9pt at 96 DPI)` floor** + Playwright/headless bounding-box overlap check (`AC-STORY-12`). |
| **Readability Metrics** | Mean sentence `< 18` words, max `40` as pass/fail gate | **Diagnostic only.** Never split complex causal reasoning into choppy fragments just to game word counts. |
| **Exam Practice** | Embedded inside narrative flow | Kept in separate `.exam_companion.html` (or clean endcap only when explicitly configured). Never interrupts narrative flow. |
| **Zero-Dash Hygiene** | Older manuals themselves contain `U+2013` / `U+2014` | **Strict 0 `U+2013` / `U+2014`** across all manuals, code, HTML, SVGs, reports, and UI outputs. |
| **Owner Gates** | Auto-accept if scripts pass | **Strictly Manual (`PENDING_M4_REVIEW`).** Scripts are necessary, never sufficient. |

---

## 5. Unified Content & Output Quality Framework (Steps 0 to 5)

This merges Mak's **Structural Pass vs. Real Content Quality** framework with `TEACHING-STANDARD-02.md`, `07-STAGE-CRITERIA-REGISTER.md`, and `step4/quality_evaluator.py`.

### 5.1 Step-by-Step Content Quality Matrix
| Step & Substeps | "Structural Pass" (Not Enough) | Real Content & Output Quality Verified Before Passing |
| --- | --- | --- |
| **Step 0 (`0A..0F`)** | `.md` exists, non-empty, valid SHA-256 | **Text & Source Fidelity:** Clean OCR (`garble_ratio < 0.01`), running headers/footers/page numbers stripped so sentences are never cut mid-thought, tables & footnotes preserved intact, no truncated chapters, verified `subject_slug` & `domain_profile`, and authoritative as-of dates on `.md` research books. |
| **Step 1 (`1A..1G`)** | Valid tree JSON, 17/17 guards pass, `>= 90%` keyword match | **Pedagogical Architecture:** Logical learning progression (foundations -> core -> advanced -> current updates), balanced chapter depth (no 40-subtopic bloat next to 1-line stubs), zero semantic duplicates (`"Monetary Policy"` vs `"RBI Policy Tools"`), zero cross-subject title leaks (fixing the Polity-in-History/Economy bug), and real topic coverage (not false credit from a preface/footnote). |
| **Step 2 (`2A..2G`)** | `>= 90%` claims placed on valid `toc_node_ids` | **Semantic Precision & Conflict Resolution:** High placement precision (not dumped to hit 90%), multi-book factual contradictions explicitly flagged (e.g., older textbook figure vs. 2025-26 Economic Survey with newer authoritative source marked primary), causal chains & tables preserved intact, and `ca_01..06` bound to exact static chapters with as-of dates. |
| **Step 3 (`3A..3G`)** | Valid HTML, 0 bad dashes, citation tags present | **Teaching Depth, Accuracy & Transfer:** Pre-write blueprint + specialist challenge (`TEACHING-STANDARD-02.md` §4); **zero invented dialogue/scenes** verified against Step 2 claim ledger (`AC-STORY-06`); natural causality ("why", not fact-dumps); 8 depth dimensions covered where relevant; cross-chapter zero-repetition; passes **S-Transfer Test** (unseen application question). |
| **Step 4 (`4A..4F`)** | Assets exist, non-empty `book.html` & `book_proof.pdf` | **Visual & Print Craft:** Claude 6.4 division of labour (SVG = meaning, raster = atmosphere); SVG `>= 12px` text, zero label/element overlap (headless bounding-box audit), standalone caption/micro-story underneath + accessible text equivalent; visual-vs-text fact consistency (`audit_visual_fact_consistency`); clean print CSS (no orphan headings, no clipped tables/SVGs, survives monochrome print). |
| **Step 5 (`5A..5E`)** | All manifest files exist, SHA-256 matches | **Publication Readiness:** Cross-chapter terminology & numbering consistency, working internal TOC/page anchors, complete bibliography/as-of-date ledger, zero `TBD`/`TODO`/broken-image placeholders, and Owner Quality Risk Digest attached for manual `PENDING_M4_REVIEW` sign-off. |

### 5.2 Five Content-Quality User Story Questions (Merged with Existing Registers)
Every step's `validation.json` and Owner Quality Risk Digest must answer these 5 learner-centric questions (extending `MASTER-QUESTION-AND-PLACEMENT-REGISTER.md` and `TEACHING-STANDARD-02.md` §5):
1. **Source Truthfulness (Steps 0, 2, 3):** *If a reader audits any statistic, quote, date, or map in the final book, does it trace verbatim to an inspected source with zero OCR corruption, zero invented dialogue, and zero silent outdated figures?*
2. **Logical Learning Spine (Step 1):** *Could a solo learner study the TOC from Chapter 1 to the end without hitting missing prerequisites, semantic duplicate chapters, or subject-leaked titles?*
3. **Genuine Explanation & Transfer (Step 3):** *After reading a chapter without a teacher beside them, can a fresh learner explain WHY events/mechanisms happened and answer an unseen transfer question (`S-Transfer Test`)?*
4. **Standalone Visual Clarity (Step 4):** *If you cover the surrounding prose, does every SVG/diagram still teach one clear relationship with zero clipped/overlapping labels and exact numerical agreement with the text?*
5. **Publication Polish & Honest Gaps (Steps 4, 5):** *Does the printed/PDF book read cleanly with zero ugly page breaks, zero banned templates, zero repetitive hooks across chapters, and every unresolved source gap honestly flagged instead of smoothed over?*

### 5.3 Six Golden & Poisoned-Input Content Tests (Automated CI Fixtures)
Add these 6 behavioral fixtures under `paper new nov/testing/fixtures/content_quality/` so CI proves the gates catch real content defects (not just schema bugs):
1. **Poisoned OCR & Header-Split PDF (`TC-CQ-01` - Step 0):** Injects garbled Devanagari/Unicode noise, mid-sentence running header breaks, and a truncated final chapter -> inline gate `0B` MUST flag `OCR_QUALITY_FAIL` / `TRUNCATED_SOURCE` instead of passing on non-empty byte count.
2. **Semantic Duplicate & Leaked-Subject TOC (`TC-CQ-02` - Step 1):** Injects `"Monetary Policy"` alongside `"RBI Policy Tools"` and a Polity title (`"Directive Principles"`) inside `economy` -> inline gate `1C`/`1D` MUST fail with `SEMANTIC_DUPLICATE_NODE` and `SUBJECT_DOMAIN_LEAK`.
3. **Contradictory Multi-Book Claims & Misplaced Dump (`TC-CQ-03` - Step 2):** Injects conflicting GDP/repo-rate figures from a 2021 book vs. a 2026 Economic Survey, plus 15 unrelated claims dumped into one chapter -> gate `2D`/`2F` MUST flag `UNRESOLVED_CONTRADICTION` (marking newer authoritative source primary) and `LOW_PLACEMENT_PRECISION`.
4. **Invented Dialogue & Buzzword-Fluff Chapter (`TC-CQ-04` - Step 3):** Injects an invented historical quote absent from the Step 2 ledger + repetitive buzzword paragraphs that game regex checks -> `AC-STORY-06` ledger matcher MUST fail with `UNGROUNDED_QUOTE_OR_SCENE` and Tier 2 Non-Author Critic MUST fail `S-Transfer` / depth.
5. **Overlapping SVG & Visual-Text Fact Mismatch (`TC-CQ-05` - Step 4):** Injects an SVG with `<text font-size="9px">`, two overlapping `<text>` bounding boxes, and a chart value (`7.2%`) contradicting the prose (`6.5%`) -> headless SVG gate + `audit_visual_fact_consistency()` MUST fail with `SVG_TEXT_OVERLAP`, `SVG_FONT_BELOW_12PX`, and `VISUAL_FACT_MISMATCH`.
6. **Golden End-to-End Clean Chapter (`TC-CQ-06` - Steps 0-5):** Runs a verified, source-grounded chapter (e.g., clean Modern History / Economy fixture) -> MUST pass Tier 1 deterministic checks, Tier 2 Independent Critic (`>= 85%` rubric + `S-Transfer` PASS), and produce a complete Tier 3 Owner Quality Risk Digest with `status = PENDING_M4_REVIEW`.

---

## 6. The 3-Tier Content Quality Gate Stack (Closing the `11/18` `TEST_PENDING` Chasm)

All three tiers wire directly into `db_store.record_step_bundle()` and stream live progress over SSE to `<LiveAgentDock />`:

### Tier 1: Deterministic Inline & Checkers Gate (`< 2s` per substep, Zero LLM Cost)
Upgrades and wires existing `step3/checkers/run_all.py` + `step4/quality_evaluator.py` + `step1/story_readiness.py`:
- **Close `AC-STORY-06` (Source-Ledger Quote & Fact Grounding):** Extract every quoted string (`"..."`) and numerical/date claim in Step 3 HTML and verify against the Step 2 `our_data.json` claim ledger; flag any ungrounded quote/dialogue as `FAIL` (`UNGROUNDED_QUOTE`).
- **Close `AC-STORY-14` (4-Part Aggregate Gate):** Compute weighted aggregate across Data/Fact, All-Books Coverage, Storytelling/Clarity, and Visual/Technical inside `run_all.py` and persist in `validation.json`.
- **Close `AC-STORY-12` (Rendered SVG Audit):** Upgrade `section_10.py` font floor from `10px` to `12px` and run headless Playwright bounding-box intersection check on every inline `<svg>` in Step 4 to catch overlapping text, clipped viewBoxes, and broken print CSS.
- **Fix `story_builder.py`:** Populate `PART_MAPS['economy']` and add a strict subject-domain guard so Polity titles can never leak into `modern-history` or `economy`.
- **Enforce `BANNED_TEMPLATES` & Zero-Dash:** Hard fail on `.phase-trigger`, `.phase-mech`, `.phase-mechanism`, `.phase-outcome`, `.phase-trap`, and any `U+2013`/`U+2014`.

### Tier 2: Independent Non-Author LLM Critic + Targeted 4D Repair Loop
Never let the authoring model grade its own chapter (`TEACHING-STANDARD-02.md` §4 Rule 8). After Tier 1 passes:
- Invoke an independent critic model using `quality_evaluator.build_storytelling_judge_prompt()` + `run_blind_transfer_test(use_ai=True)`.
- Score 4 concrete dimensions without rigid word/box quotas:
  1. **Causal Clarity & Anti-Fluff** (does it explain *why* and *how*, or just list facts?)
  2. **Source Grounding & Epistemic Honesty** (zero invented scenes; disagreements preserved; dated CA)
  3. **Visual-Verbal Cooperation** (Claude 6.5 Look/Notice/Think/Link/Check + Kimi Teacher Logic Test)
  4. **S-Transfer Readiness** (generate 2 unseen application questions; verify the chapter's prose actually equips a fresh reader to answer them)
- If any dimension fails, emit a structured **4D Targeted Repair Ticket** (exact section/paragraph ID + defect + required fix) back to Step 3 for at most `2` bounded repair passes before escalating to Owner.

### Tier 3: Owner Quality Risk Digest (`PENDING_M4_REVIEW`)
Rendered directly in `<StepReportBar />` and persisted in `step_reports` (`validation.json`) so the Owner never has to read raw logs to make an informed manual decision:
- Top-line verdict (`READY_FOR_OWNER_REVIEW` vs. `BLOCKED_QUALITY_RISK`) + SHA-256 bundle hash.
- **Honest Gap Ledger:** Exact count of unresolved source claims (like H16's 18/77), flagged cross-book contradictions, `TEST_PENDING` items, and quarantined PDFs.
- **Transfer & Critic Summary:** Independent Critic scores, 2 unseen `S-Transfer` sample questions + verdicts, and visual-fact consistency status.
- **Explicit Manual Action:** Owner clicks `Approve`, `Request Targeted Revision`, or `Hold` (never auto-approved).

---

## 7. Upgraded Multi-Domain Storytelling Craft Engine (Beyond Bookstawa + History Connect + Alif Laila)

We keep the proven **Bookstawa + History Connect + Alif Laila** foundation for MPPSC/UPSC and elevate it with **5 high-impact pedagogical techniques** + **4-Domain Routing**:

### 7.1 Five Storytelling Upgrades Added to the Factory
1. **Researcher 2 "Decision-First Anti-Myth" Framing** (codified from the `1857 in Central India` POC): Open complex historical/policy chapters with 2-3 sharp diagnostic puzzles that dismantle modern-map or hindsight myths *before* narrating the chronology.
2. **3Blue1Brown / Veritasium "Misconception-First" Progression** (high-leverage for Economy, Science, and Technical): Pose the intuitive wrong prediction first, show concretely why it breaks with a small worked number/example, then reveal the real mechanism.
3. **Kurzgesagt "3-Step Visual Zoom Ladder"**: When a complex system needs multiple visuals, progress cleanly from Macro Boundary -> Internal Mechanism -> Real-World Consequence, each with a 2-4 sentence Bookstawa micro-story underneath.
4. **Mrunal "Cross-Subject Inter-Linkage Web"**: Automatically pull `linked_subjects` bindings from Step 0/2 to weave concise cross-subject bridges (e.g., connecting a Polity constitutional amendment to its Economy fiscal impact and MP state implementation).
5. **Cross-Chapter Narrative Continuity & Anti-Repetition Memory (`chapter_memory.json`)**: Persist a lightweight per-subject ledger of already-taught concepts, analogies, and opening hooks across chapters so Chapter 8 builds on Chapter 4 instead of re-explaining basics or repeating the same rhetorical opening.

### 7.2 4-Domain Storytelling Routing Matrix (`domain_profile`)
| `domain_profile` | Primary Craft Blend | Narrative / Explanation Spine | Visual Strategy |
| --- | --- | --- | --- |
| **`exam_psc`** (History, Polity, Economy, Geo, MP) | History: 40/35/25 Bookstawa / History Connect / Alif Laila + R2 Anti-Myth. Polity: 70/30 Bookstawa / History Connect. Economy: 75/25 Bookstawa / 3Blue1Brown Misconception-First. | Natural causal story -> mechanism -> trade-offs -> MP linkage -> dated CA -> separate `.exam_companion.html` | Native SVGs for maps, timelines, voting/formula ladders, diff matrices; raster only for atmosphere (Claude 6.4) |
| **`technical`** (CS, AI, Systems, Engineering) | 3Blue1Brown Misconception-First + Systems-Design Documentary | Real engineering problem -> naive approach -> concrete failure mode -> architecture/algorithm -> worked trace & runnable code -> production trade-offs | Sequence/architecture SVGs, state-machine diagrams, complexity/benchmark charts (zero decorative clip art) |
| **`general`** (Non-Fiction, Strategy, Self-Development) | Analytical Documentary + Narrative Case-Study Arc | Compelling real-world tension -> core mental model -> concrete sourced case studies -> counter-examples & limits -> practical takeaway | Mental-model SVGs, comparison matrices, 2x2 decision frameworks |
| **`current_affairs`** (Rolling Delta Books `ca_01..06`) | Dated Diff & Impact Briefing | As-of date banner -> What changed (`Before -> Change -> After`) -> Why it matters -> Static chapters impacted (`linked_subjects` cross-links) | Compact diff tables, timeline deltas, policy-transmission SVGs |

---

## 8. Immediate Implementation Hooks for Phase 2

1. **Wire existing engines into `db_store.py` & `factory_v2.py`:** Expose `step3/checkers/run_all.py` and `step4/quality_evaluator.py` as canonical Step 3/4 inline + end-of-step verifiers writing to `record_step_bundle()`.
2. **Fix the 3 immediate bugs found in Chief/Researcher code:**
   - Fix `story_builder.py` (`economy` `PART_MAPS` + subject-leak guard).
   - Upgrade `section_10.py` SVG font check from `10px` to `12px` + add headless overlap check.
   - Implement `AC-STORY-06` (Step 2 source-ledger quote/fact verifier) and `AC-STORY-14` (4-part aggregate gate) inside `run_all.py`.
3. **Add the 6 Golden/Poisoned CI Fixtures (`TC-CQ-01..06`)** to `paper new nov/testing/test_content_quality.py`.
4. **Keep `PENDING_M4_REVIEW` strictly manual** with the Tier 3 Owner Quality Risk Digest surfaced in `<StepReportBar />`.

---

## 9. Mak Reconciliation Addendum: Unwired Phases (`P8..P16`), Live Code Stubs & Expanded 6-Mode Storytelling Suite

Cross-checking Mak's audit against the live codebase (`server.py`, `step_critic.py`, `Step1View.jsx`, `ai_question_registry.py`, `ai_judge.py`) adds the following concrete inventory, 7 live wiring gaps, and 6 goal-led storytelling modes to Spec-Kit 003 so Phase 2 wires and extends existing modules rather than rebuilding from zero.

### 9.1 Additional Existing Drive Corpus Confirmed
- **21-Stop Phase Architecture & Topic Goal Charter:** `CLAUDE-KIMI-QUESTION-CROSSWALK-01.md`, `PHASE-QUESTION-INDEX.json`, and `QUESTION-ENGINE-CORRECTION.md` formalize the 21 stops (`P0..P16` plus 4 half-phase gates `P1.5`, `P2.5`, `P7.5`, `P10.5`), parallel Knowledge Track `K0..K3`, and the **Topic Goal Charter** (learner puzzle, observable outcomes, misconception targets, evidence obligations) driven by the 5 Question Flows (`G`, `S`, `C`, `T`, `B`).
- **Studio Requirements Baseline:** `DESIGN-REQUIREMENTS-AND-APPROACHES.md` captures `113` studio requirements across `2,177` lines.
- **Executable AI Question & Judge Bank:** `PLAN-AI-TESTER-2026-12-09.md`, `ai_question_registry.py` (`21` core questions: `Q01-Q08`, `Q-P0..Q-P16`, and subject rules `Q-POL-01/02`, `Q-HIS-01/02`, `Q-ECO-01/02` with positive/negative fixtures), and `ai_judge.py` (strictly advisory: AI can flag issues, never approve).
- **28-Chapter Legacy Contamination Audit:** `R2-CROSS-CHAPTER-SEVEN-PILLAR-MATRIX.md` audited `28` generated History chapters and honestly found that **`27` of `28` still contain `12` to `28` banned `phase-*` template tokens** (only `H17` had `0`), leaving real narrative quality as `QUALITY_NOT_ASSESSED`.

### 9.2 Seven Additional Live Wiring & Enforcement Gaps to Close in Phase 2
| # | Gap Identified | Live Code Evidence | Required Phase 2 Fix |
| --- | --- | --- | --- |
| **1** | **Six Planned Phases Have Zero Live Wiring (`P8`, `P9`, `P11`, `P14`, `P15`, `P16`)** | Zero routes, substeps, or automated gates in `server.py` for Depth Enhancement (`P8`), Editorial Refinement (`P9`), **Cross-Chapter & Cross-Subject Consistency (`P11`)**, Preview/Deployment (`P14`), Learner Feedback Loop (`P15`), and Quality Benchmarking (`P16`). | Wire `P8/P9` into Step 3 targeted 4D repair; add a dedicated **`P11` Cross-Book Consistency Gate** in Step 4/5 (checking dates, Acts, and economic policies across History, Polity, Economy, and `linked_subjects`); add `P14..P16` hooks in Step 5 & DB telemetry. |
| **2** | **Static Advisory Stubs in `step_critic.py`** | Five storytelling checks (`CRIT-STAKES`, `CRIT-FLOW`, `CRIT-FRAME`, `CRIT-DATE`, `CRIT-MP`) do not inspect chapter prose; they emit static `"ADVISORY: <question>"` strings. Concrete-anchor half of `AC-STORY-01` is `TEST_PENDING`. | Replace static advisory strings in `step_critic.py` with real Tier 1 deterministic checks + Tier 2 `ai_judge.py` / `quality_evaluator.py` evaluation and close `AC-STORY-01` concrete-anchor verification. |
| **3** | **`ai_question_registry.py`, `story_readiness.py` & `ai_judge.py` Unwired** | Exist only as standalone CLI scripts; never executed inside `server.py` Step 3/4 runs or streamed over SSE. No automated blind `S-Transfer` comprehension run wired in. | Wire all three + `quality_evaluator.run_blind_transfer_test()` as mandatory Step 3/4 substeps persisting into `db_store.record_step_bundle()` and streaming over SSE. |
| **4** | **Narrow 3-Subject Scope in Question & Readiness Registries** | `ai_question_registry.py` restricts `subject` to `("polity", "modern-history", "economy", "all")`; `story_readiness.py` defines rules only for those 3 subjects. | Expand both registries to support all subjects (Geography, Science & Tech, Current Affairs) and all 4 `domain_profile`s (`exam_psc`, `technical`, `general`, `current_affairs`). |
| **5** | **Step 1 UI Hides `story.json` Behind 4,000-Node `skeleton.json`** | `Step1View.jsx` leads with the raw 4,000-node extraction tree instead of the Owner-facing `story.json` narrative arc. | Make **Story Arc (`story.json`)** the default primary view in `Step1View.jsx`, with the raw `skeleton.json` extraction tree available as a secondary drill-down tab. |
| **6** | **Step 4 Monochrome Palette & Headless Visual Preflight Missing (`IQ-S4-02`)** | `STEP4-STORIES-AC-TESTS.md` (`IQ-S4-02`) notes required `#FAF8F5` / `#1E293B` palette is missing from assembled and proof HTML; no headless check catches SVG label overlap, clipped tables, or orphaned headings before PDF render. | Enforce `#FAF8F5` / `#1E293B` CSS tokens in Step 4 assembly and run Playwright headless visual preflight (overlap, clipping, `>= 12px` SVG text, orphan headings) before `book_proof.pdf` generation. |
| **7** | **No Legacy-Template Quarantine Gate (`27/28` History Chapters Contaminated)** | `27` of `28` History chapters carry `12-28` banned `phase-*` tokens, yet nothing blocks them from entering Step 4 or Step 5. | Add hard pre-Step 4 / pre-Step 5 **Legacy Contamination Gate**: any chapter containing banned `phase-*` tokens is automatically quarantined as `NEEDS_CLEAN_REGEN` and blocked from assembly/release. |

### 9.3 Expanded Goal-Led Storytelling Modes (Zero Rigid Templates, Zero Invented Facts)
Every mode is selected **only when the Topic Goal Charter needs it** (never forced as a template, and strictly grounded in inspected sources):

| Storytelling Mode | Inspired By | Best-Fit Subjects | Grounded Core Mechanism |
| --- | --- | --- | --- |
| **1. Misconception-First Discovery** | Veritasium / 3Blue1Brown | Science, Economy, Technical | Open with an intuitive belief most readers hold, expose the concrete contradiction via real data or a worked example, then derive the true mechanism step by step. |
| **2. Zoom-In Spatial Map Narrative** | Vox / Johnny Harris | Geography, Geopolitics, History | Anchor in one map or terrain feature, zoom from macro (monsoon system, trade corridor, border) down to one real local district or bottleneck, and link terrain directly to human/policy outcomes. |
| **3. Systems & Scale Zoom** | Kurzgesagt / Wait But Why | Ecology, Macro-Economy, System Architecture | Trace one concrete unit (a rupee of credit, a drop of water, a network packet) across scales from micro-actor to system-wide cascade, showing feedback loops visually. |
| **4. Courtroom & Constitutional Drama** | Supreme Court oral-history / legal documentary | Polity, Law, Ethics | Frame landmark doctrines around the real petitioner, exact constitutional tension, competing arguments on both sides, and the razor-edge logic that tipped the verdict. |
| **5. Micro-History / Ordinary-Citizen Lens** | William Dalrymple / Ramachandra Guha | Modern History, MP Regional, Society | Ground macro policies (Permanent Settlement, 1857, industrial shifts) in documented primary-source realities of a real farmer, artisan, or official before zooming back to imperial strategy. |
| **6. Problem -> Naive Fix -> Failure -> Real Design** | Systems engineering postmortems | Technical & Programming Books | Start with a real production failure or bottleneck, show why the obvious first fix breaks under load, and let the real algorithm or architecture emerge as the inevitable solution. |

### 9.4 Three Cross-Cutting Narrative Craft Upgrades (Wired Into `STORYTELLING-STYLE-AC-SPEC.md` & `ai_judge.py`)
1. **Active Information-Gap Pacing (Anti-Textbook-Dump Rule):** Open every major section with a concrete puzzle or tension and close by resolving it while naturally raising the next question, rather than listing disconnected definitions.
2. **Concrete Scale Anchoring:** Anchor abstract numbers (crores, percentages, hectares, milliseconds, years) once to an everyday physical or historical comparison so the learner feels the magnitude without cluttering the prose.
3. **Cross-Chapter Continuity & Anti-Repetition Memory (`chapter_memory.json`):** Track already-taught concepts, analogies, and hooks across chapters so later chapters build forward instead of repeating earlier explanations.

---

## 10. Book-Scale Failure Modes & Phased Rollout Options (80-120 Chapter Horizon)

Even after wiring `0A..5E`, `P8/P9/P11/P14/P15/P16`, and the 3-Tier Content Quality Gate, five book-scale operational failure modes must be guarded explicitly:

1. **Voice & Depth Drift Across Chapters -> Step 2.5 Pilot-Chapter Calibration Gate (`style_fingerprint.json`):**
   - Before bulk Step 3 generation, generate **2 pilot chapters** (1 narrative, 1 conceptual). Owner tunes storytelling mode, depth, glossary register, and visual cadence, then locks `style_fingerprint.json` as an immutable input for the remaining chapters so mid-book model fallbacks never make Chapter 4 and Chapter 62 sound like different authors.
2. **Repair Infinite Loops on Free Models -> Substep-Aware Routing + Max-2-Retry Escalation:**
   - Route extraction/filtering to fast/cheap models and storytelling/blind-judging to the strongest available model. Enforce a hard **max 2 repair retries** per chapter; stubborn failures escalate cleanly to an **Owner Triage Queue** instead of burning quota.
3. **Silent Fact Drift During Storytelling Rewrites -> Claim-Level Lineage (`claim_id`) + Yellow Highlighting:**
   - Bind every factual sentence to Step 2 `claim_id`s, expose hover-to-source inspection in the Review UI, and auto-highlight ungrounded sentences in yellow alongside the blind PYQ / technical edge-case `S-Transfer` simulator.
4. **Book-Level Macro Coherence -> Full Continuity Ledger (`continuity_ledger.json`):**
   - Extend `chapter_memory.json` into a pre-Step 4 Book-Level Continuity Ledger covering: first-mention glossary, forward/backward cross-reference resolver (`"as covered in Chapter 12"`), chapter-length balancer (eliminating 800-word vs 8,000-word swings), and `P11` cross-subject consistency.
5. **Owner Review Burnout -> Exception-First Review UI + Surgical Hot-Edit:**
   - Surface only RED/AMBER flagged chapters, ungrounded claims, SVG overlaps, and before/after diffs with inline **`Approve` / `Switch Mode` / `Regenerate Section`** actions and surgical 1-chapter / 1-SVG hot-rebuild (`< 15s`), stamped with `prompt_version` and `rubric_version`.

### Phased Rollout Track (Recommended Sequence)
- **Stage 1 (Core + Pilot Calibration):** Unified DB + SSE + `job_locks` + 3-report bundles + `step_critic`/`story_builder`/`AC-STORY-06`/`NEEDS_CLEAN_REGEN` + `P11` + max-2-retry circuit breaker + **Step 2.5 2-Chapter Pilot Calibration Gate (`style_fingerprint.json`)** + surgical 1-chapter hot-edit.
- **Stage 2 (Maximum Trust & Review Speed):** Claim-lineage hover-to-source yellow highlighter + blind `S-Transfer` PYQ/edge-case simulator + Exception-First Owner Diff UI + `prompt_version`/`rubric_version` tracking.
- **Stage 3 (Universal Publishing Studio - Optional Phase 4):** Semantic Book IR JSON compiling into print-checked PDF, Bookstawa-style interactive step-through web reader, EPUB, and revision flashcards.
