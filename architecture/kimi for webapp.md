Good - the Researcher 2 extract you pasted changes one thing and confirms everything else. Before the architecture, three things: proof I know the phases and their tests, the discrepancies I found, and the delivery plan. Then **Part 1 begins in this same message**.

## A. Phase awareness - yes, and the count is now 21, not 20

My brief defined 16 numbered phases (P0-P15) + 4 half-phase gates = 20 stops. Your pasted Researcher 2 document defines **P0-P16 + 4 gates = 21 stops**. The only true difference: **P16 (Quality Benchmarking & System Learning)** is new to me. I adopt it - it is exactly the system-level loop your "keep improving till the end" instruction needs, and it feeds the durable ledger.

| Stop | Phase | Exit goal | Gate test (proof) |
|---|---|---|---|
| A1-A3 | KB track (parallel) | Claim-level KB per book → topic views → gap list | Locator retrieval; no silently merged conflicts |
| P0 | Setup & Identity | Scope, IDs, outcome, authority fixed | Scope falsifiable in one line; ID resolves |
| P1 | Source ingestion | Every consequential claim has source + locator; exceptions/footnotes preserved | Auditor retrieves locators cold |
| P1.5 | Source validation | Currency, authenticity, bias separated; quotes exact | Quote spot-check vs original; counter-source on riskiest claims |
| P2 | Syllabus construction | Observable learner outcomes + prerequisites (not nouns) | "Could I watch a learner do this?" |
| P2.5 | Reconciliation | No accidental overlap; cross-refs deliberate | Sibling diff shows intent, not duplication |
| P3 | Coverage & cognitive gap | Outcomes ↔ evidence ↔ steps mapped; misconceptions named; KB coverage report | Omission hunt finds nothing material |
| P4 | Visual planning | Each visual answers a declared question; 3 structural options where real choice exists | "What question does this visual answer?" has a real answer |
| P5 | Blueprint | Journey question→transfer, justified order, recommendation for peer | Peer betterment recorded, not self-approved |
| P6 | Content authoring | Teacher prose; evidence/inference/uncertainty distinct | Passage-death map: every passage tied to its evidence |
| P7 | Visual production | Valid SVG (viewBox, unique IDs, zero baked-in text); images under SVG; text twin | SVG lint + visual/prose claim parity |
| P7.5 | Consolidation | Prose, captions, visuals, answers synchronized | Contradiction scan; dependents rerun |
| P8 | Depth enhancement | Ground reality + mechanism; depth only where it changes outcome/transfer | Every depth addition carries a new transfer question |
| P9 | Artistic refinement | Art-direction spec met (period accuracy, zero text in image); teacher voice | Image audit; cut-without-loss pass |
| P10 | Validation | Every claim/date/figure pinpointed; unverified scrubbed | Independent A1/A2/A3 + visual audits |
| P10.5 | Regression | No broken IDs/links/twins/invariants; one SHA | New test fails on the old defect |
| P11 | Cross-consistency | Shared terms consistent; discipline meanings separated | Terminology diff across chapters/subjects |
| P12 | Accessibility & print | Full function without JS; A4 print complete | Keyboard walkthrough; print render; text-twin completeness |
| P13 | Final assembly | Bind to distribution (`book/src/*.html`); house style lint; real content, no fixtures | Assembly diff vs approved package |
| P14 | Deployment | Renders in Next.js; no 404s; `npm run build` green; same-origin | Build + route crawl + refresh/back-forward |
| P15 | Feedback | Captured, classified, routed to earliest owning phase | Feedback → fix → retest trace exists |
| P16 | System learning | Findings convert to harness/prompt/rule updates; ledger updated | Every systemic defect gains a permanent guard |

## B. Discrepancies I found - and how I reconcile them

1. **P16 exists in R2's doc, not in my brief** → adopt P0-P16 (21 stops). Confirm?
2. **"Zero em-dashes and en-dashes" at P13** → treated as a codified house style lint rule (likely for font/encoding safety in static builds). Confirm it applies to all books.
3. **"16:9 vintage engraving style" at P9 is History-book art direction, not universal** → generalized: every book gets an *art direction spec*; the universal rules are only: zero text baked into images, period/context accuracy, "illustrative scene" labeling.
4. **P15 mentions a webapp "review studio"** → status unknown to me. Default: feedback captured as ledger records until the studio is confirmed to exist.
5. **Your two SVG catalogues** → both integrated in Part 4, but as a *menu indexed by the question the visual answers* - never as a per-kingdom template (your own rule against forced templates).

## C. What is still missing - questions with recommendations (non-blocking; defaults applied if you stay silent)

| # | Question | Recommendation (default) |
|---|---|---|
| 1 | Video: your catalogue covers video formats. In POC scope? | **Deferred.** POC = ebook + webapp. Visual grammar designed video-ready (layered SVG animates easily). |
| 2 | KB build order still unconfirmed | **Hybrid:** POC-feeding chapters first, full-book KB in parallel background. |
| 3 | Omni Flow authorization + per-topic cap | **Approve with manifest:** priority-ordered prompts, ≤22/batch, illustrative-only. |
| 4 | Which free peer AIs, and may snippets be sent? | **Advisory-only peers; design opinions, never fact evidence; no repo content sent without approval.** |
| 5 | Image QA step (generated images err: anachronisms, fake text, anatomy) | **New audit questions inside P7/P9** - added in Part 3. |
| 6 | Ledger location | **`context-ledger.yaml` canonical + `ledger/<topic-id>.yaml` per topic; R1 sole writer.** |

## D. Delivery plan - 5 parts (you said 3-4; the per-phase question sets alone need two)

- **Part 1 (this message): Core engine** - modes, dependency graph, the 5 question flows, goal-first protocol, schemas, roles, status model, ledger, return routes.
- **Part 2: Phase question sets P0 → P7.5** - per phase: goal questions, self-inquiry set, test set, betterment focus, outputs, return route.
- **Part 3: Phase question sets P8 → P16 + final overall gate (F1-F7).**
- **Part 4: Visual/SVG system** - question-first selection, visual honesty grammar, image-under-SVG pattern, Omni Flow batching + prompt schema, per-POC-topic visual plans.
- **Part 5: KB schemas + webapp data model + POC execution pack + role prompt skeletons + Article 136 end-to-end walkthrough.**

Say "continue" after each part. If any decision in section C is wrong, correct it anytime - the architecture absorbs it.

---

# PART 1 OF 5 - THE CORE ENGINE

## 1.1 One engine, two execution modes

| | Mode 1: Direct book production (Arena) | Mode 2: Webapp orchestration |
|---|---|---|
| Who runs phases | Arena itself, delegating bounded work where authorized | Dispatcher maps phase tasks to AIs/people |
| What is recorded | Same question records, branches, provenance, tests - written to the ledger and topic package | Same, plus visible status in the app |
| Standards | Identical: source, pedagogy, visual, technical, release | Identical |
| Key difference | Integration and checking by Arena | User sees a real learner-facing result; no mock status |

The engine below is mode-neutral. The app is a *recorder and dispatcher* of the engine, never a certifier of truth.

## 1.2 Dependency graph - what runs in parallel, what blocks

```
Track A (KB) ──────────────────────────────► feeds P1, P3, P8, P14(final currency check)
P0 → P1 → P1.5 → P2 → P2.5 → P3
P3 → P4 ⇄ P5        (visual planning and blueprint interleave; blueprint cites chosen modalities)
P5 → P6 ∥ P7        (content and visual production proceed per topic in parallel)
P6 + P7 → P7.5 → P8 → P9
P9 → P10 (A1 source ∥ A2 pedagogy ∥ A3 technical ∥ visual audit - all parallel, all independent)
P10 → P10.5 → P11 → P12 → P13 → P14 → P15 → P16
```

**Blocked-work rule:** a blocked or failed item never halts independent safe work. Each phase exit names what continues.

## 1.3 The five question flows (the heart of the system)

| Flow | Name | Who writes | When | Rules |
|---|---|---|---|---|
| **G** | Goal questions | Author AI | Phase entry | Derive 3-8 verifiable goal statements from the phase purpose: "what must be true at exit?" Each gets `goal_id`, verification method, linked test |
| **S** | Self-inquiry | Author AI | During work | **Free and unlimited - no quota, no template.** Answer what KB/sources safely resolve; mark the rest pending. Required techniques: goal decomposition, prerequisite chain, adversarial ("how could this be wrong?"), learner simulation ("what confuses a beginner?"), cross-disciplinary scan (the 8 context-profile questions), modality scan ("can this be shown?") |
| **C** | Confusion protocol | Author AI | Any conflict/uncertainty | Generate **≥2 options + own recommendation → consult free peer AI (advisory) → log all options + peer input + final choice + reason.** Never silently pick |
| **T** | Phase test questions | Auditor (different role than author) | Phase gate | Goal-derived + question-bank net + falsification ("what would prove this wrong?"). **Deliberately different questions than the author asked** - the author optimizes to build; the auditor optimizes to break |
| **B** | Betterment sweep | Auditor | Every gate + final gate | Standing list: *clearer? better order? better SVG? better image/callouts? more proper/current data? more comprehensive vs KB? deeper? more teacher-like?* Each accepted improvement must name **learner benefit + evidence + test**. Stop at no material gain; cap ~3 sweeps; owner override |

**Bank vs. freedom:** the question bank (brief §9, subject routes §10) is the **auditors' net** - minimum coverage for T and B. The author's S-flow is unconstrained. All questions of all flows are logged.

## 1.4 Goal-first protocol

Every phase opens by writing its goals before doing work:

```yaml
goal:
  goal_id: G-P6-03
  phase: P6
  statement: "Learner can state why SLP is not an appeal of right, using the operative text"
  verification: "A2 transfer test T-P6-03 passes on a novel fact pattern"
  status: open | met | failed | revised
```

Phase exit = every goal `met` (or `revised` with reason + ledger entry) + T-flow green + B-sweep closed. Work is then **aligned to the goal or improved past it** - your exact instruction.

## 1.5 Question record schema (all flows)

The brief's 14-field record, made operational:

```yaml
question_record:
  question_id: Q-P4-011        # stable, append-only
  flow: G | S | C | T | B
  phase_id: P4
  topic_id: polity-art136
  question: "..."
  why_it_matters: "..."
  evidence_or_observation: "..."      # KB claim IDs, source locators, or "none found"
  if_action: "..."
  else_action: "..."
  if_uncertain_action: "..."          # who resolves, what blocks, what continues
  output_or_decision: "..."
  falsification_test: "..."           # one observation that would prove this wrong
  role_responsible: R2
  reviewer: A2
  status: open | answered | pending | superseded
  revision_and_evidence_path: "ledger/polity-art136.yaml#Q-P4-011"
```

Rules: append-only (never delete - supersede); every C-flow record stores all options; every T-flow failure links the return route (1.9).

## 1.6 Roles and independence matrix

| Role | Authors | Tests | Cannot |
|---|---|---|---|
| R1 | Schemas, ledger, prompts, continuity | - | Accept content |
| R2 | Research, plans, blueprints, drafts, visual specs | - | Accept own work |
| A1 | - | Source/fact/legal/chronology (T-flow, P1.5, P10) | Author the content it audits |
| A2 | - | Misconception, pedagogy, betterment, falsification | Same |
| A3 | - | Schemas, IDs, routes, SVG validity, a11y, print | Same |
| I1/Kilo | Integration only in authorized paths | - | Invent content; hide pending states |
| Arena | Book production under ownership | Assigned validation | Claim completion without evidence across all audit types |
| Free peer AI | Advisory opinions only | - | Count as evidence or acceptance |
| Owner | Scope, release, providers, budget, rights | Final disposition | - |

## 1.7 Status model (three separate axes - never blended)

- **Artifact:** `draft → consolidated → validated → approved → assembled → released`
- **Claim:** `verified | pending | conflicted | stale | removed-with-reason`
- **Test:** `PASS | FAIL | NOT RUN | BLOCKED` - NOT RUN is never rendered as PASS, anywhere.

## 1.8 Decision ledger

Schema exactly as your brief §18 (`decision_id … last_verified_revision`). Protocol:

1. **One canonical location:** `context-ledger.yaml` (project) + `ledger/<topic-id>.yaml` (per topic). R1 is sole writer.
2. **Read-before-work:** every AI session opens by loading the canonical ledger + its topic ledger. Working without reading = process violation.
3. **Explicit supersession:** `supersedes` / `superseded_by` links; old decisions remain readable.
4. **No "noted" without artifact:** a prompt may claim a decision only if the ledger record exists.
5. Seeded now with D-Q1…D-N2 (your five answers + goal-first rule + confusion protocol) and D-P16 (adopted, pending your confirm).

## 1.9 Return routes - where failure sends work

| Failure found at | Returns to | Examples |
|---|---|---|
| P1.5 | P1 | Unverifiable quote → re-source or remove |
| P3 | P1 or P2 | Missing counter-source; wrong-sized topic |
| P5 peer rejection | P4 | Better modality exists |
| P10 (A1) | P1.5 | Claim not supported as worded |
| P10 (A2) | P5 or P6 | Misconception survives; wrong order |
| P10 (visual) | P4 or P7 | Visual encodes different claim than prose |
| P10.5 | P7.5 or P13 | Broken twin, ID, link |
| P12 | P7 (visual a11y) or P13 (print CSS) | Text twin incomplete |
| P14 | P13 | 404s, origin errors |
| P15 | Earliest owning phase | Feedback classified first |

---

**End of Part 1 of 5.** Reply **"continue"** and I deliver Part 2: the full per-phase question sets (G/S/T/B) for P0 → P7.5, concrete and topic-aware - not generic checklist lines.

# PART 2 OF 5 - PHASE QUESTION SETS: TRACK A + P0 → P7.5

**How to read each phase card:**
- **Purpose** - one line.
- **G (Goal questions)** - asked at phase entry; answers become verifiable goal statements.
- **S (Self-inquiry seeds)** - the author's free question flow. Seeds are mandatory starting points, not limits; the author adds freely.
- **T (Test questions)** - the auditor's net. Deliberately different angle from S. Every gate also runs the **B-flow** (betterment sweep) with phase-specific focus listed.
- **Branch rules** - phase-level IF/ELSE/IF-UNCERTAIN that apply to all its question records.
- **Outputs / Return route / Roles / Continues-when-blocked.**

Every question generated in any flow is logged as a `question_record` (Part 1, §1.5). The bank here is the **minimum net** - auditor must ask at least these; author may ask anything.

---

## TRACK A - KNOWLEDGE BASE (runs parallel to everything; feeds P1, P3, P8, P14)

### A1 - Book → claim-level KB

**Purpose:** Convert every book/PDF into retrievable claim records. Nothing summarized away.

- **G1.** Does every chapter produce claim records with book + page/para locator?
- **G2.** Is each claim typed (fact / date / definition / doctrine / interpretation / data / quotation)?
- **G3.** Is extraction complete per chapter - nothing silently skipped?
- **S1.** What exactly does this sentence/paragraph claim? Quote, paraphrase, or my inference? (Inference claims are allowed but typed as inference.)
- **S2.** Are conditions, exceptions, footnotes, and legends attached to the claim, or would extraction cut them off? *(Statutory provisos, debate footnotes, map legends - the classic loss points.)*
- **S3.** What as-of date does this claim carry? What tags (topics, disciplines, places, periods)?
- **S4.** Is this passage two claims bundled? Split. Is it a fragment that loses meaning alone? Merge.
- **T1 (A1).** Cold retrieval: 10 random claim IDs - can each be found at its locator in under 2 minutes?
- **T2 (A1).** Density check: claim count vs chapter length plausible? A suspiciously thin chapter = incomplete extraction.
- **T3 (A1).** Type audit: any interpretation labeled as fact? Any quotation without exact text?
- **B.** Claim boundaries better split/merged? Tags richer?
- **Output:** `kb/<book>/<chapter>.claims.yaml` · **Return:** unreadable source → owner decision (P0) · **Continues:** other chapters/books never blocked by one bad source.

### A2 - Topic views (consolidation without rewriting)

**Purpose:** Per topic, an index over all claim IDs across all books - deduplicated, **conflicts preserved as conflicts**.

- **G1.** For topic X, are all relevant claim IDs gathered from all books?
- **G2.** Are same-claims linked, conflicts flagged, complements grouped?
- **S1.** Which claim IDs assert the same thing? Which genuinely conflict (dates, numbers, interpretations)? Which complement?
- **S2.** Does any conflict match a known repository pattern (later tradition vs contemporary record; official date conflicts)?
- **S3.** What cross-subject tags does this topic need (a Geography topic's History claims, its Polity laws, its Economy impacts)?
- **T1 (A1).** Conflict-preservation test: inject a known conflicting pair - does the view show both, or did consolidation silently merge them? Silent merge = FAIL.
- **T2 (A1).** Dedup audit: no true duplicates surviving; no false merges of distinct claims.
- **B.** Better grouping? Missing cross-subject tags?
- **Output:** `kb/topics/<topic-id>.view.yaml` · **Return:** systematic merge errors → fix A2 rules and re-run; never hand-patch one view.

### A3 - Gap list (known-unknowns)

**Purpose:** Make "what we don't have" explicit and actionable.

- **G1.** Is every learner-relevant gap verified absent from KB, in scope, and turned into a research task?
- **S1.** What should a learner know that no book covers? What does the exam/syllabus expect that KB lacks?
- **S2.** Which claims are stale (as-of dates older than the currency threshold for that data type)?
- **S3.** Which gaps need internet/current-affairs research (flagged for P1, official sources preferred)?
- **T1 (A1).** Gap reality test: for each gap, is there search evidence it's truly absent - not overlooked?
- **T2 (A1).** Scope test: is each gap actually in scope per the P0 charter?
- **B.** Prioritize gaps by learner harm (a missing mechanism hurts more than a missing anecdote).
- **Output:** `kb/topics/<topic-id>.gaps.yaml` → becomes P1 research task list.

---

## P0 - SETUP AND IDENTITY

**Purpose:** Fix scope, outcome, identity, and authority before any work. A wrong P0 poisons everything downstream.

**G - Goal questions**
- G1. What is the exact deliverable - one gold topic note? which mode (book/webapp/both)?
- G2. What is the learner outcome in observable form ("the learner can…")?
- G3. What is explicitly **excluded**, and who may change that?
- G4. Which ledger decisions govern this work? (Read-before-work proof.)
- G5. What authority exists: workspace, branch, sources, providers? What is unauthorized?

**S - Self-inquiry seeds**
- S1. Does the title match the true scope? ("Article 136" ≠ "appeals to the Supreme Court generally.")
- S2. What would make this work wasted - what would the owner reject?
- S3. Is any part of this scope already decided or superseded in the ledger?
- S4. What is the falsifiable one-sentence scope statement? *(Exit test: name one observation that would prove this scope decision wrong.)*

**C - Confusion trigger example:** "1858 Proclamation" - legal transfer? promises? implementation? → author generates options + recommendation → peer/owner confirms → logged.

**T - Test questions (R1 + A3)**
- T1. Recite the scope falsifiably in one sentence. Vague = FAIL.
- T2. Name three concrete exclusions. Cannot = scope not understood = FAIL.
- T3. Does the topic ID exist, resolve, and is it title-independent?
- T4. Ledger check: does any live decision contradict this charter?
- T5. Is every tool this phase plan assumes either authorized or flagged for approval?

**B focus:** Tighter scope? Sharper outcome verb?

**Output:** topic charter. **Return:** authority gaps → owner; KB reading and other topics continue. **POC anchor:** Article 136 charter excludes deep Article 32/226 comparison; 132/133/134 appear only inside one comparison matrix; outcome = "learner classifies a given appeal route and states whether it is a right or a discretion."

---

## P1 - SOURCE INGESTION (KB-first)

**Purpose:** Every consequential claim gets evidence with a retrievable locator. KB first; fresh research only for A3 gaps.

**G - Goal questions**
- G1. What is the claim checklist implied by the charter outcome? (Derive it - this is the phase's spine.)
- G2. Which source classes are mandatory for this topic's discipline mix?
- G3. What does KB already supply (claim IDs) and what needs fresh sourcing (gap list)?

**S - Self-inquiry seeds**
- S1. What exact evidence does each checklist claim need?
- S2. Where are the exceptions, provisos, footnotes, and legends that must be ingested *with* the claim, not cut from it?
- S3. Cross-disciplinary scan: does this topic need a discipline outside its folder? Which source class serves it?
- S4. What counter-source could challenge the preferred account? (Mandatory for the 3 highest-risk claims.)
- S5. What is missing, unreadable, or inaccessible → honest pending, not invention.

**Branch rules:** IF a KB claim covers it → cite claim ID (still re-verified at P1.5). ELSE fresh source with full locator. IF UNCERTAIN → pending record; continue unaffected claims.

**T - Test questions (A1)**
- T1. Cold-retrieve every consequential locator.
- T2. Completeness: every checklist claim has ≥1 source? Highest-risk have counter-sources?
- T3. Cut-condition audit: were provisos/exceptions ingested? (136(2) exclusion; proclamation vs Act distinction; SLR/CRR conditions.)
- T4. Source-tier audit: any coaching/YouTube-tier material presented as authoritative? Scrub.

**B focus:** Better source class available? Primary instead of secondary? Newer edition?

**Output:** source map (claim → source → locator → type). **Return:** missing source → A3 gap list, claim pending; scope problem → P0. **POC anchor:** Article 136 - Constitution text from official source; *Kunhayammed* and *Pritam Singh* with exact holdings; CAD quotes only with exact locators; Chief's example claims enter as a hypothesis list, never as fact.

---

## P1.5 - SOURCE VALIDATION

**Purpose:** Prove the source map is accurate, current, and honestly typed before anything is built on it.

**G - Goal questions**
- G1. Does every extracted passage match its source exactly?
- G2. Is every claim's currency, version, unit, and scope correct as of a stated date?
- G3. Is uncertainty visible where the learner will need to see it?

**S - Self-inquiry seeds**
- S1. Quote exactness: character-level match against source image/text? Never from memory.
- S2. Currency: legal text as of when? Amended, stayed, overtaken by later doctrine? Data as-of dates?
- S3. Partial support: does the source support the *entire* claim as worded, or only part?
- S4. Perspective/bias: who created this source, for whom, why? Colonial-record bias separated from fact?
- S5. OCR/translation/table/formula/footnote error possibilities checked?

**T - Test questions (A1, independent of ingestion author)**
- T1. Quote spot-check: 100% of pivotal quotes, sample of the rest, against originals.
- T2. Counter-source the 3 riskiest claims. Record result either way.
- T3. Type audit: any inference wearing a fact's clothing? Any later tradition presented as contemporary?
- T4. Falsification: for each pivotal claim - "what evidence would disprove this mapping?" must have a real answer.

**B focus:** Stronger authority available? Uncertainty surfaced more clearly?

**Output:** verified claim set + pending/conflicted lists with reasons. **Return:** failed claims → P1 (re-source) or removal with reason logged.

---

## P2 - SYLLABUS AND TOPIC CONSTRUCTION

**Purpose:** Define the smallest coherent teachable unit and its observable outcomes. Verbs, not nouns.

**G - Goal questions**
- G1. What is the topic question beyond its syllabus title - what puzzle drives it?
- G2. What are the observable outcomes (classify, derive, compare, transform, interpret, evaluate)?
- G3. What prerequisites must exist before this lesson starts?

**S - Self-inquiry seeds**
- S1. Is this the smallest coherent unit - or two topics fused, or half a topic?
- S2. Full cross-disciplinary context profile (the 8+ questions: unit of analysis, time/spatial scale, evidence types, methods, misconception, operations needed, explanatory modes, accessibility needs).
- S3. Prerequisite chain: what breaks if the learner lacks each prerequisite?
- S4. Right-sizing test: too broad (becomes a survey), too narrow (becomes trivia), or bounded?
- S5. What belongs elsewhere and is explicitly excluded?

**T - Test questions (A2 pedagogy + A1 evidence fit)**
- T1. Observability: for each outcome - "could I watch a learner do this?" Abstract = FAIL.
- T2. Prerequisite simulation: mentally remove each prerequisite - does the lesson collapse?
- T3. Boundary audit: anything included that belongs to a sibling topic?
- T4. ID/route sanity (with A3): stable ID minted, title-independent.

**B focus:** Sharper outcome verbs? Better prerequisite order?

**Output:** topic spec (outcomes, prerequisites, exclusions, context profile, stable ID). **Return:** scope problem → P0; evidence thinness discovered → A3/P1.

---

## P2.5 - IDENTITY AND SYLLABUS RECONCILIATION

**Purpose:** One topic, one identity, everywhere. No guessed crosswalks.

**G - Goal questions**
- G1. Do syllabus, book, dossier, source, and app labels refer to the same scope?
- G2. Are all IDs unique, stable, title-independent?
- G3. Is every legacy alias evidence-based?

**S - Self-inquiry seeds**
- S1. Overlap scan vs adjacent chapters: accidental repetition vs deliberate multi-disciplinary re-perspective? (Same fact from two disciplines is legitimate if the *method* differs.)
- S2. Do part/chapter boundaries agree across all source materials?
- S3. Date, term, and taxonomy inconsistencies across materials?
- S4. Can migration be additive - old routes preserved?

**T - Test questions (A3)**
- T1. Alias audit: every crosswalk entry cites evidence. "Titles look similar" is not evidence.
- T2. Clobber test: would this mapping overwrite an existing valid route? Simulate.
- T3. Canonical manifest check: are we using canonical station IDs, never locally invented ones?
- T4. Sibling diff: overlap is intentional and documented, else flagged.

**B focus:** Cleaner boundaries? Better alias documentation?

**Output:** ID map + reconciliation report. **Return:** identity conflict → R1 adjudicates; unresolvable → owner.

---

## P3 - COVERAGE AND COGNITIVE GAP ANALYSIS

**Purpose:** Prove every outcome has evidence and a teaching step - and hunt what standard materials miss.

**G - Goal questions**
- G1. Does every outcome map to claims (KB IDs) and a planned teaching step?
- G2. Is every KB claim for this topic dispositioned: used / quick-recap / extension / excluded-with-reason?
- G3. Are the beginner's real misconceptions named?

**S - Self-inquiry seeds**
- S1. Build the coverage matrix: outcome → claims → teaching step → assessment.
- S2. KB disposition sweep - this is the "no fact silently missed" mechanism. Every claim gets a bucket and a reason.
- S3. Misconception hunt: what does a beginner get wrong here? Where do coaching summaries fail to explain the actual mechanism?
- S4. Missing perspectives: counterexample? underrepresented source type, region, group, or school of interpretation?
- S5. Out-of-scope vs forgotten: every absence is either charter-excluded (P0) or a gap (A3). Nothing is "just not there."

**T - Test questions (A2 misconceptions; A1 coverage)**
- T1. Omission hunt: adversarially search for one material fact or perspective the matrix lacks. Find one = return to author.
- T2. Misconception reality check: is each named misconception real (observed in learner/exam errors), or invented to fill the list?
- T3. KB disposition audit: sample "excluded" claims - do their reasons hold?
- T4. Unsupported material: removed or honestly pending? Nothing floating.

**B focus:** Better misconception ordering (which to strike first)? A missing counter-perspective?

**Outputs:** coverage matrix + misconception list + KB disposition report. **Return:** missing evidence → P1; outcome flaw → P2. **Continues:** unaffected outcomes proceed while one is blocked.

---

## P4 - REPRESENTATION AND MODALITY PLANNING

**Purpose:** Decide what the learner must *perceive*, and choose the best form for it - never a template, never a quota.

**G - Goal questions**
- G1. For each outcome: what relationship, process, distinction, or space must the learner perceive?
- G2. Where real representation choices exist, are three structurally different candidates generated?
- G3. Is each visual tied to a declared viewer question?

**S - Self-inquiry seeds**
- S1. Question-first selection: "what question will the viewer ask, that this visual answers?" No answer = no visual.
- S2. Candidate generation from the full menu (Part 4): timeline / swimlane / decision sieve / matrix / map / profile / Sankey / cutaway / annotated source / transformation steps / worked calculation / narrative-only…
- S3. Clarify/obscure analysis per candidate: what does it reveal, what does it hide or risk implying?
- S4. Modality decision per visual: pure SVG vs image-under-SVG vs prose/table - with reason. Image need → image manifest entry (scene, teaching purpose, batch priority, ≤22 per batch).
- S5. Honesty layer: what needs confidence encoding (solid/dashed/faded), fuzzy boundaries, "illustrative scene" labels?
- S6. Accessibility plan per visual: text twin, caption, source note, print form.
- S7. Falsification per representation: what learner test would prove this form fails?
- S8. Explicit permission check: if no visual helps, say so and choose the stronger nonvisual form. Document why.

**Branch rules:** IF several disciplines' content meets in one visual → confirm it can encode all relations without ambiguity, ELSE use linked separate views. IF UNCERTAIN which form is best → that's exactly when the 3-option peer protocol is mandatory, not optional.

**T - Test questions (A2 pedagogy + A3 technical foresight)**
- T1. "What question does this visual answer?" - every visual must answer in one sentence. Decoration → cut.
- T2. Structural-difference test: are the 3 candidates genuinely different in structure, not cosmetic variants?
- T3. Misreading pre-test: how could a learner misread this visual viewed alone, with no prose?
- T4. Necessity test: does it materially outperform prose, source excerpt, or table?
- T5. Peer protocol check: recommendation recorded; a *different* role must select/reject + add betterment. Self-approval = FAIL.

**B focus:** Is there a form in the menu not yet considered that fits better? Better honesty encoding?

**Outputs:** modality plan + 3-option records (with recommendation) + image manifest (priority-ordered, batch ≤22). **Return:** peer rejection → P4 loop with new options; concept confusion → P2/P3.

---

## P5 - TEACHING BLUEPRINT CREATION

**Purpose:** Design the learner journey from opening question to transfer, with justified order - peer-ready before any prose is written.

**G - Goal questions**
- G1. What is the journey: opening puzzle → misconception strike → evidence entry → mechanism → transfer?
- G2. Why this order for *this* topic? (Problem-first? Text-first? Chronological?)
- G3. What does the app need (fields, routes, statuses, assets) in webapp mode?

**S - Self-inquiry seeds**
- S1. Where exactly is each P3 misconception diagnosed and corrected - which step, which mechanism?
- S2. Where does evidence enter the reasoning - before or after the claim? Why?
- S3. Where does the visual sit relative to the prose - introduce, carry, or confirm?
- S4. Retrieval design: which question per outcome? Does any question leak its answer via keywords?
- S5. Where do Quick Recap (all facts) and any extension blocks sit?
- S6. Failure-mode map: what finding would return this blueprint to P4, P3, or P2?

**T - Test questions (A2, peer)**
- T1. Journey simulation: walk a novice through mentally. Where do they stall? Where do they get bored?
- T2. Order challenge: argue for one different order. If you can't, say why this one is uniquely right.
- T3. Blueprint ↔ P3 matrix: every outcome has a step; every step serves an outcome. No orphans either direction.
- T4. Betterment: state one concrete improvement + how it will be tested. "Looks good" is not peer review.

**B focus:** Stronger opening puzzle? Better misconception placement? Tighter journey?

**Output:** blueprint (journey steps, chosen representations, assessments, app requirements). **Return:** representation doubt → P4; coverage hole → P3; scope doubt → P2.

---

## P6 - CONTENT AUTHORING

**Purpose:** Teacher prose. Why and how, honestly sourced, no invention.

**G - Goal questions**
- G1. Does the opening pose a real conceptual problem (from P3 misconceptions)?
- G2. Does every section teach why/how rather than list facts?
- G3. Are source, inference, interpretation, and uncertainty visibly distinct throughout?

**S - Self-inquiry seeds**
- S1. Terms defined before first use? Discipline-specific meanings kept separate (e.g., "discretion" in law vs everyday use)?
- S2. Narrative honesty: any invented motive, dialogue, or chronology? Strip it. Story carries causality, never fabricated detail.
- S3. Counterarguments and exceptions treated fairly - steelmanned, not strawmanned?
- S4. Analogy audit: each analogy's breaking point stated?
- S5. Transfer moment: does the learner get a changed-case application, not just the canonical example?
- S6. **Passage-death map:** for every consequential passage, pre-write "which evidence kills this passage." Hand it to auditors - this is your honesty contract.
- S7. Cross-domain claims attributed to their discipline's proof standard?

**T - Test questions (A1 fact anchors; A2 pedagogy)**
- T1. Passage-death verification: sample passages → does the claimed evidence actually support the wording?
- T2. Uncertainty visibility: pending/conflicted claims honestly shown to the learner where they matter?
- T3. Misconception repair: does the prose actually *repair* each P3 misconception - not merely mention the correct view?
- T4. Reading-level check against declared prerequisites. Terms used before definition = FAIL.
- T5. Keyword leak test: can retrieval questions be answered by pattern-matching without understanding? Rewrite the question.

**B focus:** Clearer sentences? Transitions that show causality rather than just sequence?

**Outputs:** draft content + passage-death map. **Return:** evidence failure → P1.5/P1; structural failure → P5.

---

## P7 - VISUAL PRODUCTION

**Purpose:** Build the P4 plan into real, valid, honest assets. "Specified" is not "built."

**G - Goal questions**
- G1. Is every planned asset actually built or honestly pending?
- G2. Does every node, label, edge, value, and date have evidence?
- G3. Is every asset valid, accessible, and print-safe?

**S - Self-inquiry seeds**
- S1. SVG validity: viewBox present, IDs unique (page-wide), no text baked into images, scales cleanly.
- S2. Image-under-SVG assembly: generated image framed in SVG; numbered callouts, labels, arrows in the *vector* layer; caption + "illustrative scene" label; complete text twin.
- S3. **Image QA (the generated-image audit):** anachronism scan; hallucinated text/letters scan (zero-text rule); anatomy/layout sanity; period accuracy vs the book's art direction spec; fake map/flag/document details → reject the image.
- S4. Visual-prose parity: does the visual encode the *same* claim as the prose? Neither stronger nor weaker.
- S5. False-inference scan: what wrong conclusion could this visual encourage? (Sharp borders on fuzzy frontiers; implied causation from correlation; false precision.)
- S6. Honesty encoding applied: confidence line styles, uncertainty visibly rendered.
- S7. Fallback: if asset production fails, what pending state displays?

**T - Test questions (A3 technical; A1 label accuracy; A2 misreading)**
- T1. SVG lint + cross-page ID uniqueness. Automated, not eyeballed.
- T2. Label-source parity: sample labels → retrieve their source locators cold.
- T3. Fresh-eyes misreading test: what does a naive viewer conclude from the visual *alone*? Wrong conclusion = redesign or strengthen caption.
- T4. Text-twin completeness: twin conveys everything the visual conveys, including uncertainty.
- T5. Keyboard operability and print render pre-check (full audit at P12; catch disasters now).

**B focus:** Better layout? Clearer callout numbering? Consistent visual grammar (theme colors, uncertainty line style)?

**Outputs:** built SVGs + framed images + text twins + captions + status records. **Return:** spec flaw → P4; missing label evidence → P1/P1.5.

---

## P7.5 - CONSOLIDATION

**Purpose:** Fuse plan, blueprint, prose, source map, visuals, and assessments into one authoritative, synchronized, provenance-complete package.

**G - Goal questions**
- G1. Do all artifacts match - no contradictions between prose, captions, visuals, model answers?
- G2. Is provenance preserved for every merged contribution?
- G3. Is exactly one file/record the authoritative final, at one revision?

**S - Self-inquiry seeds**
- S1. Peer-change audit: did any betterment change facts, meaning, or scope - not just style? If meaning changed, re-trigger the affected audits (P1.5, P10).
- S2. Are unresolved disagreements preserved and visible, not silently erased?
- S3. Which dependent checks must rerun after consolidation? List them explicitly.
- S4. Which unresolved states must remain visible to the learner and owner?

**T - Test questions (R1 + A3)**
- T1. Contradiction scan across artifacts (caption says X, prose says Y, model answer implies Z).
- T2. Revision unity: all artifacts at the same SHA?
- T3. Rerun confirmation: every listed dependent check actually rerun, results recorded - not assumed.
- T4. Pending-state visibility test: pending items *render* as pending; nothing silently absent.

**B focus:** Cleaner package organization? Clearer provenance display?

**Output:** consolidated topic package. **Return:** mismatch → owning phase (P6 prose, P7 visual, P5 structure, P1.5 evidence).

---

**End of Part 2 of 5.**

Part 3 covers **P8 → P16 + the final overall gate (F1-F7)** - including depth-with-brakes, art direction, the four independent audits, regression, accessibility/print, assembly, release, feedback, system learning, and the comprehensive closing sweep you described.

Say **"continue"** for Part 3.
# PART 3 OF 5 - PHASE QUESTION SETS: P8 → P16 + FINAL OVERALL GATE

Same card format as Part 2: **G** goal questions (entry), **S** self-inquiry seeds (author, free flow), **T** test questions (auditor, different angle), **B** betterment focus, outputs, return routes, and what continues when blocked.

---

## P8 - DEPTH ENHANCEMENT

**Purpose:** Add what changes understanding - mechanism, ground reality, rule boundaries - with a brake. Depth is a decision, not a reflex.

**G - Goal questions**
- G1. Which missing mechanism or prerequisite would change comprehension if added?
- G2. Which rule boundary needs a counterexample?
- G3. Is the **Quick Recap (all facts)** block complete against the KB disposition report?

**S - Self-inquiry seeds**
- S1. Mechanism gap scan: where does the lesson currently say "X happens" without "here is why/how"?
- S2. Ground reality: what does the lived level add? (The litigant's actual path; the farmer on Malwa plateau vs Bundelkhand upland; the bank treasurer's balance sheet when repo moves; the clerk choosing active or passive in a real official letter.) Your "two senses" teaching lives here as much as in visuals.
- S3. Boundary counterexamples: where does the rule break? (SLP dismissed *before* leave vs *after*; transmission failing when liquidity is ample but credit demand absent; passive voice that is grammatical but bureaucratically evasive.)
- S4. Advanced context that improves transfer - without scope creep. Charter exclusions (P0) remain walls.
- S5. Every proposed addition: which outcome or transfer test does it change? No answer → optional extension block, not core.
- S6. **Quick Recap construction:** every KB claim dispositioned "used" or "quick-recap" appears here in compact form, with source-locator references preserved. This is the exam-revision layer - facts without teaching scaffolding.
- S7. Readability risk: is added depth making prose heavier? What moves to extension or is cut?
- S8. New transfer questions generated by each depth addition - depth without a new test is decoration.

**Branch rules:** IF an addition changes an outcome/transfer test → core content. ELSE → extension block (clearly labeled optional). IF UNCERTAIN whether it changes outcomes → run it as extension, flag for A2 judgment; never bloat core on a hunch.

**T - Test questions (A2 pedagogy; A1 evidence for new claims)**
- T1. Brake test: every new core addition names its outcome/transfer delta. Cannot = move to extension or cut.
- T2. New-claim audit: every added claim passes P1.5 standards (source, locator, currency). Depth is not a license to skip validation.
- T3. Counterexample integrity: does the boundary case actually test the rule's edge, or just restate the rule?
- T4. Quick Recap completeness vs KB disposition: sample-check nothing marked "used"/"quick-recap" is missing; nothing "excluded" leaked in.
- T5. Readability re-check: lesson still followable at declared prerequisite level?

**B focus:** A deeper mechanism not yet covered? A better ground-reality example? Recap block better organized?

**Outputs:** enhanced content + extension blocks + complete Quick Recap + new transfer questions. **Return:** unsupported new claim → P1.5; outcome confusion → P5; scope breach → P0 wall. **Continues:** enhancement of unaffected sections proceeds while one addition is pending.

---

## P9 - ARTISTIC AND EDITORIAL REFINEMENT

**Purpose:** Make it sound like the best teacher in the room, and make every generated image meet the book's art direction spec.

**G - Goal questions**
- G1. Does the lesson read as teacher explanation, not a filled template?
- G2. Does every generated image satisfy the book's art direction spec?
- G3. Is nothing lost that carried meaning - only flourish cut?

**S - Self-inquiry seeds**
- S1. Voice pass: where does prose collapse into bullet-walls or summary stubs? Rebuild as explanation.
- S2. Opening engagement without exaggeration: is the hook honest? (A real puzzle, not clickbait.)
- S3. Transitions: do they carry causality, evidence, or contrast - or merely "next, let us see"?
- S4. Story audit (second pass, after P6): any narrative implying unsupported dialogue, motive, or certainty?
- S5. Visual-verbal cooperation: does prose reference visuals by callout number ("look at ②…") rather than duplicate or ignore them?
- S6. **Image art-direction audit (per book spec; e.g., History: period-accurate 19th-century engraving style, zero text/letters in image):** period errors, anachronistic objects, style drift across images in the same topic, style consistency with sibling topics.
- S7. Analogy limits stated? Rhetorical flourishes that cost nothing to cut - cut them.
- S8. Reading rhythm: sentence length variety, signposting, breathing room around dense sections.

**Branch rules:** IF an image fails art direction → re-prompt or replace image (P7 handles rebuild; P9 supplies the corrected prompt spec). IF prose-vs-visual duplication found → prose carries reasoning, visual carries relation; cut the duplication on the prose side. IF UNCERTAIN whether a flourish carries meaning → keep it this sweep, tag for learner-proxy judgment at P15.

**T - Test questions (A2 voice; A3/consistency for images)**
- T1. Read-aloud test: does it sound like a person explaining? Flag any sentence that couldn't be said to a student with a straight face.
- T2. Cut-without-loss test: identify deletable sentences; confirm nothing factual or causal sits in decorative prose.
- T3. Image spec conformance: every image against the book's spec checklist (style, period, zero text, illustrative label present).
- T4. Style consistency: images within the topic and against sibling topics - same visual grammar (theme colors, uncertainty line style, callout style)?
- T5. Teacher-logic test: is the explanation's *logic* visible - could a learner reconstruct the reasoning chain from the prose alone if the visuals vanished?

**B focus:** Warmer opening? A better analogy (with limits)? Sharper callout referencing?

**Outputs:** refined content + image conformance report + re-prompt list. **Return:** image failure → P7 rebuild with corrected prompt; prose collapse → P6; structural doubt → P5.

---

## P10 - VALIDATION (four independent audits in parallel)

**Purpose:** Independent attack on the consolidated package. Four audit types run in parallel; none sees the author's reasoning, only the artifacts and sources. No self-acceptance anywhere.

**G - Goal questions**
- G1. Can every consequential claim, date, and figure be pinpointed to an authoritative locator - by someone who didn't write it?
- G2. Does the pedagogy survive adversarial testing?
- G3. Is everything unverified either scrubbed or honestly marked?

**Audit A1 - Source and fact truth**
- S1. Re-derive the claim→source map from scratch against the artifacts. Does it match the author's map?
- S2. Sample deep-verification: pivotal claims checked against originals, not against the KB.
- S3. Currency re-check: legal status, rates, dates - as-of stamps still valid at audit time?
- S4. Scrub scan: any coaching-tier, memory-tier, or "everyone knows" claim surviving without authoritative support?
- T1. Locator cold-retrieval (100% pivotal, sample rest).
- T2. Counter-source the 3 highest-risk claims - again, independently of P1.5's attempt.
- T3. Type audit: inference vs fact vs interpretation vs tradition, correctly labeled in final prose?

**Audit A2 - Pedagogy and falsification**
- S1. Misconception survival test: after reading, which P3 misconceptions survive intact? Any survivor = FAIL.
- S2. Tempting-wrong-answer test: for each retrieval question, what's the seductive wrong answer, and does feedback repair it?
- S3. Transfer test: changed-fact scenario per outcome. (New procedural posture for 136; altered liquidity conditions for RBI; a new terrain description for physiography; a novel sentence to transform.)
- S4. Model-answer audit: do model answers reason from evidence, or assert conclusions?
- T1. Keyword-leak test on all assessments.
- T2. Changed-cause test (History): can learner separate announced policy from implemented administration on a new example?
- T3. Goal-alignment: every P0/G-goal outcome has at least one passing assessment.

**Audit A3 - Technical**
- S1. Schema conformance: IDs, fields, statuses, routes per spec.
- S2. Link and asset resolution: nothing 404s; pending states render honestly.
- S3. One-revision check: all artifacts at one SHA.
- T1. Route tests (direct load, refresh, back/forward) - pre-check for P13/P14.
- T2. Fixture audit: is the app rendering the *actual* approved package, never a mock or stale fixture?

**Audit V - Visual honesty (A2 + A1 jointly)**
- S1. Visual-prose claim parity, final pass.
- S2. Misreading test with fresh eyes: naive-viewer interpretation recorded and judged.
- S3. Uncertainty encoding visible: dashed/faded/labels as designed?
- T1. Text-twin completeness, final pass.
- T2. Print-legibility pre-check before P12.

**B focus (all four auditors):** each auditor runs the full standing B-list within their domain before signing.

**Branch rules:** IF any audit fails → return to owning phase per return map (Part 1, §1.9); other audits' passes stand and are not re-run unless the fix touches their domain. IF audits conflict with each other (e.g., A1 wants precision, A2 wants simplification) → C-flow: options + recommendation + peer input + owner if unresolved. IF UNCERTAIN → the claim goes to pending, never to "probably fine."

**Outputs:** four signed audit reports (PASS / FAIL-with-returns / NOT RUN for anything untestable). **Continues:** passing domains stay passed; only failed domains loop.

---

## P10.5 - REGRESSION TESTING

**Purpose:** Prove that improving this topic broke nothing anywhere else.

**G - Goal questions**
- G1. Are all IDs, aliases, routes, links, twins, and sibling topics intact?
- G2. Do new tests actually fail on the old defects?
- G3. Is everything at one exact SHA?

**S - Self-inquiry seeds**
- S1. Diff-impact scan: which existing artifacts touch anything this topic changed (shared components, manifests, search index, cross-links)?
- S2. Search-index staleness: rebuilt and revision-bound? Old topic versions purged from index?
- S3. Migration audit: older valid content preserved? No silent data loss?
- S4. Test-integrity audit: was any acceptance criterion weakened to turn a failure green? Compare test diffs, not just results.

**T - Test questions (A3)**
- T1. Negative test verification: each new regression test, run against the pre-fix revision, fails. (A test that can't fail proves nothing.)
- T2. Route crawl: all existing routes + new routes, direct load + refresh + history navigation.
- T3. SHA unity: content, code, tests, manifests - one revision, printed in the report.
- T4. NOT RUN honesty: every test not executable in this environment listed as NOT RUN with the blocker named. Zero silent skips.

**B focus:** Better test coverage for the defect class just found? (Feeds P16.)

**Output:** regression report at stated SHA. **Return:** breakage → P7.5 or P13 (assembly) depending on layer; weakened criteria → P10 with the original criteria restored, plus a ledger entry (weakening tests is a process violation, not a fix).

---

## P11 - CROSS-CHAPTER AND CROSS-SUBJECT CONSISTENCY

**Purpose:** The book and the POC set must be one coherent world, not five islands.

**G - Goal questions**
- G1. Are shared terms used consistently where meaning is shared?
- G2. Are discipline-specific meanings explicitly separated where they differ?
- G3. Do the five POC topics demonstrate genuinely distinct reasoning methods?

**S - Self-inquiry seeds**
- S1. Terminology diff: administrative/legal/economic terms across chapters (e.g., the R2 example: Chauth, Diwani, Nizamat across Medieval/Modern/Polity) - consistent definition, consistent spelling, consistent Hindi rendering where applicable?
- S2. Repeated-fact audit: facts appearing in multiple topics - same value, same date, compatible sources?
- S3. Cross-link audit: references resolve both directions where they should.
- S4. Valid difference vs error: a mismatch between chapters - is it contextual (different scale, different as-of date, different discipline's usage) or an actual error?
- S5. POC diversity check: legal-text dissection (136), source-criticism (1858), mechanism-derivation (RBI), spatial-comparison (Malwa/Bundelkhand), form-transformation (active/passive) - five different muscles, no accidental repetition of method.

**T - Test questions (A1 terms/facts; A3 links; A2 method diversity)**
- T1. Automated term scan + human judgment on flagged differences.
- T2. Bidirectional link resolution test.
- T3. Mismatch adjudication sample: for each flagged mismatch, a recorded verdict (valid-difference / error-fixed / error-pending).
- T4. Cross-domain transfer audit: where one discipline's claim feeds another's analysis, is each claim attributed to its own proof standard and its own auditor?

**B focus:** A missing cross-link that would genuinely help a learner? A shared glossary entry needed?

**Output:** consistency report + terminology register update. **Return:** factual mismatch → P1.5 of the owning topic; term policy gap → R1 ledger decision; method duplication → P5 rethink (POC-level).

---

## P12 - ACCESSIBILITY AND PRINT

**Purpose:** Every learner gets the full teaching: keyboard-only, screen reader, zoomed, printed on A4, no JavaScript, no color-dependence.

**G - Goal questions**
- G1. Can a keyboard-only user complete the entire workflow?
- G2. Is all meaning available without color, hover, animation, or sound?
- G3. Does A4 print preserve content, visuals, captions, and sources completely?

**S - Self-inquiry seeds**
- S1. Keyboard walkthrough: every control reachable, operable, with visible focus. Tab order logical.
- S2. Semantics: headings hierarchy, labels, table headers, landmark regions, state announcements (aria or equivalent) - names/roles/values exposed.
- S3. Text-twin completeness (final authority): twin conveys everything - including uncertainty encoding and callout references - with zero loss. The twin is not a summary; it is an equivalent.
- S4. Color/hover/motion: any meaning carried by color alone gets a redundant channel (label, pattern, line style); reduced-motion retains all information.
- S5. Zoom and narrow screens: 200%/400% zoom, 320px width - function preserved, no horizontal scrolling of prose, callouts still legible.
- S6. Print: `@media print` on A4 - content order sane, SVGs scale to page, callouts legible in grayscale, source notes and captions preserved, URLs/locators visible (print can't click).
- S7. No-JS fallback: page 100% complete with JavaScript disabled; enhancements degrade gracefully, never to absence.

**T - Test questions (A3)**
- T1. Full keyboard run, recorded (every screen, every control).
- T2. Screen-reader pass on one full topic (or documented NOT RUN with blocker).
- T3. Print render inspection: actual printed/PDF output examined page by page - not "CSS looks fine."
- T4. Grayscale print check: do SVG encodings survive without color?
- T5. Manual-check register: every manual accessibility check listed as RUN (with result) or NOT RUN (with blocker). Nothing implied.

**B focus:** Better text-twin prose? Clearer print layout? Callout contrast?

**Output:** accessibility + print report with RUN/NOT RUN register. **Return:** visual-accessibility failure → P7 (rebuild); layout/print failure → P13 (assembly CSS); twin failure → P7 (twin) or P6 (if twin reveals a prose gap).

---

## P13 - FINAL ASSEMBLY

**Purpose:** Bind the approved package into the distribution form. Real content, house style, no fixtures.

**G - Goal questions**
- G1. Does the actual reader consume the approved package - never a duplicate, mock, or stale fixture?
- G2. Do stable IDs resolve to the correct subject and revision in the assembled form?
- G3. House style lint green (per codified rule, e.g., zero em-dashes/en-dashes in distribution HTML)?

**S - Self-inquiry seeds**
- S1. Assembly diff: assembled output vs approved package - byte-level or structural diff, with every difference explained (allowed: layout wrappers; forbidden: content drift).
- S2. Fixture audit: trace the rendered content's source path. Where does the reader actually read from?
- S3. Do notes, sources, visuals, assessments all resolve in the assembled form?
- S4. Do pending/missing/stale/approved states remain distinct post-assembly?
- S5. Direct navigation: deep link → refresh → back/forward → same correct content.

**T - Test questions (A3)**
- T1. Assembly diff report reviewed; unexplained differences = FAIL.
- T2. Fixture trace: rendered bytes provably derive from the approved package at the stated SHA.
- T3. Full route and asset crawl of the assembled form.
- T4. Offline/AI-down check (assembly level): reading works with network and AI unavailable.

**B focus:** Cleaner assembly structure? Better state indicators?

**Output:** assembled distribution form (`book/src/*.html` or equivalent) + assembly report. **Return:** content drift → P7.5; broken resolution → P13 loop; house-style violations → lint fix at source and re-assemble (never hand-patch output).

---

## P14 - PUBLICATION / PREVIEW / DEPLOYMENT

**Purpose:** The real thing, in the real app, at a matched revision - authorized, honest, reversible.

**G - Goal questions**
- G1. Is this preview/deployment explicitly authorized (owner)?
- G2. Do code and content revisions match?
- G3. Is the release statement exactly as wide as the evidence?

**S - Self-inquiry seeds**
- S1. Build: `npm run build` green; zero 404s in route crawl.
- S2. Origin audit: all browser requests relative same-origin; no localhost in browser code; no secret-bearing provider calls from the client.
- S3. Revision match: deployed code SHA = tested code SHA = content SHA = report SHA. Print all four in the release note.
- S4. Rollback: reversible without manifest/asset mismatch? Test the rollback path, don't assume it.
- S5. Open P0/P1 risks: which need owner disposition before release? List them; do not bury them.
- S6. Which browser checks are *actual* (run in a real browser) vs inferred? Label each.

**T - Test questions (A3 + owner)**
- T1. Live smoke test on the deployed preview: the five POC learner routes, real browser, recorded.
- T2. Credential/privacy scan: no keys in client bundle, logs, or repo; learner data flows only as authorized.
- T3. Rollback drill executed (or NOT RUN with blocker).
- T4. Release-statement audit: every sentence of the release claim traceable to a passing check. "Harness green" supports only the harness's criteria at that SHA - the statement must say so.

**B focus:** N/A - release is a gate, not a polish phase. (Betterment belongs earlier.)

**Output:** release note (scope, four SHAs, test register with RUN/NOT RUN, known limitations, rollback pointer). **Return:** authorization gap → owner; technical failure → P13; evidence gap in statement → narrow the statement, never widen the claim.

---

## P15 - USER AND LEARNER FEEDBACK

**Purpose:** Convert real human reactions into routed, tested change - and into memory.

**G - Goal questions**
- G1. Is each item of feedback captured verbatim before interpretation?
- G2. Is each item classified (evidence / pedagogy / usability / preference) and routed to the **earliest owning phase**?
- G3. Does every accepted fix get a retest and a ledger entry?

**S - Self-inquiry seeds**
- S1. Verbatim capture first; interpretation second. Never paraphrase a complaint into what you hoped to hear.
- S2. Classification: evidence problems (wrong fact) outrank pedagogy problems outrank usability outrank preference - but preference feedback is still recorded, not sneered at.
- S3. Earliest-owner routing: a confusing visual caused by a wrong claim returns to P1.5, not P7. Fixing at the wrong layer breeds drift.
- S4. Supersession: which previous decision does this feedback challenge? Link `supersedes` explicitly.
- S5. What work continues while feedback decisions are pending?

**T - Test questions (R1 process audit)**
- T1. Trace test: pick three feedback items - each shows classification → routed phase → fix → retest → ledger entry. Broken chain = process FAIL.
- T2. Retest reality: the retest actually executed and recorded, not "should be fine now."
- T3. Preference/evidence separation: no style preference silently mutated a factual claim.

**B focus:** Better capture channel (review studio vs ledger records until the studio exists)?

**Output:** feedback register + routed fixes + ledger updates. **Return:** per classification, to the earliest owning phase.

---

## P16 - QUALITY BENCHMARKING AND SYSTEM LEARNING

**Purpose:** Every defect class dies permanently. The system itself improves - this is the codified form of your "make it better till the last phase" instruction, applied to the *process*.

**G - Goal questions**
- G1. Which recurring defect classes appeared across topics/audits?
- G2. What permanent guard (harness test, question bank addition, prompt rule, schema change) kills each class?
- G3. Is every guard codified and versioned, not just remembered?

**S - Self-inquiry seeds**
- S1. Defect clustering: group findings across P10/P10.5/P12/P13/P15 - what repeats? (Quote errors? Visual-prose drift? Stale data? Pending-state leaks?)
- S2. Root cause per cluster: author blindness, missing test, ambiguous schema, or missing source class?
- S3. Guard design: automate what's automatable (lint, tests); question-bank what's judgment (new T-flow entries); prompt-rule what's behavioral (new S-flow seeds); schema what's structural.
- S4. Prompt-rule update: which S-seeds or T-nets change for the *next* topic? (E.g., after 136: "always test dismissal-before-leave vs after-leave" enters the legal route's test net.)
- S5. Benchmark: is this topic measurably better than the last (fewer audit findings, fewer sweeps needed)?

**T - Test questions (R1)**
- T1. Guard existence: every P15/P10 finding class has a guard or a recorded decision not to guard (with reason).
- T2. Guard function: new automated guards demonstrably fail on the historical defect.
- T3. Ledger completeness: all guards logged; question bank version bumped; affected role prompts regenerated.

**B focus:** The betterment sweep applied to the process itself: could a phase's questions have caught this earlier? Move the guard to the earliest phase that can detect it.

**Output:** updated harness + question bank + role prompts + ledger; a short "what the system learned" note per topic. **Return:** guard failure → redesign guard; ambiguous root cause → C-flow with options.

---

## THE FINAL OVERALL GATE (F) - runs after P14 sign-off, before owner release

The comprehensive closing check you described. Seven sweeps, each with its own question set. Any failure returns to the owning phase; the gate re-runs after fixes.

| # | Sweep | Core questions | Fails when |
|---|---|---|---|
| **F1** | Learner transfer | Can a fresh reader pass every transfer test and avoid every trap? (Learner-proxy walkthrough, all five topics) | Any misconception survives; any answer leaks via keywords |
| **F2** | Source truth | 100% pivotal claim re-verification against originals; quotes exact; counter-sources attempted | Any consequential claim unverifiable or mislabeled |
| **F3** | KB completeness | Re-run P3 disposition against final artifacts: every KB claim used / quick-recap / extension / excluded-with-reason - still true? | Any relevant claim silently absent; any excluded claim leaked in |
| **F4** | Currency & current affairs | Every time-sensitive claim re-checked as of today (official sources: RBI, PIB, Gazette); stale claims refreshed or re-dated | Any stale fact presented as current |
| **F5** | Full betterment sweep | The complete standing list, one final time: more explainable? better order? better SVG? better image/callouts? more proper data? more current? more comprehensive vs KB? deeper (within the P8 brake)? more teacher-like? | Any improvement found that names benefit + evidence + test and isn't applied or explicitly declined with reason |
| **F6** | Technical/a11y/print/privacy | Re-confirm P10.5-P13 results hold post-any-changes; NOT RUN register reviewed | Any regression; any silent skip |
| **F7** | Release honesty | Release statement re-audited against final evidence; four SHAs still unified | Statement wider than evidence |

**B-stop rule at the final gate:** F5 repeats until a full sweep produces no improvement meeting the benefit+evidence+test bar (cap ~3 sweeps, owner override). Then and only then is the topic "gold."

---

**End of Part 3 of 5.**

Remaining:
- **Part 4:** the visual/SVG system - question-first selection over your two catalogues, the visual honesty grammar (confidence lines, fuzzy borders, absence views), the image-under-SVG pattern with Omni Flow batching and prompt schema, and per-POC-topic visual plans.
- **Part 5:** KB schemas, webapp data model, POC execution pack, role prompt skeletons, and the Article 136 end-to-end walkthrough.

Say **"continue"** for Part 4.
# PART 4 OF 5 - THE VISUAL AND SVG SYSTEM

This part turns your two catalogues plus your image-under-SVG instruction into one operational system with five components:

1. **Selection principle** - question-first, never chart-first
2. **The visual menu** - both catalogues reorganized by viewer question
3. **Visual honesty grammar** - fixed conventions every book inherits
4. **Image-under-SVG architecture + Omni Flow production system**
5. **Per-POC-topic visual plans** - worked, with 3-option records

---

## 4.1 Selection principle: the question chooses the form

**Rule V0 (overrides everything):** A visual exists only if it answers a declared viewer question in one sentence. Asked at P4, tested at P7 (fresh-eyes misreading), falsified at P10/F1. No answer → no visual. This is the codified version of "image for atmosphere, SVG for meaning" - and its corollary: **even atmosphere must serve a declared question** ("what did it feel like to stand there?") or it doesn't ship.

**Rule V1 (anti-template):** The menu below is a *menu*, indexed by question. Nothing in it attaches to a subject. A History topic may need zero maps; a Language topic may need one. Non-use is documented, not ashamed.

**Rule V2 (one idea per visual):** A "master infographic" is permitted only as a *navigational index* linking to focused detail visuals. If one SVG must encode two unrelated relations to save space → split it.

**Rule V3 (SVG good/bad at):**
- **SVG strong:** maps, timelines, flows, matrices, diagrams, icons, steppers - anything needing crisp labels, toggles, exact values, print.
- **SVG weak:** painterly realism, faces, crowds, atmosphere → embedded `<image>`.
- **Division of labor:** image carries *scene and feeling*; the SVG layer carries *all meaning* (labels, arrows, callouts, values). A generated image never carries a fact, because it can hallucinate.

---

## 4.2 The visual menu, indexed by viewer question

Both your catalogues collapse into this question table. At P4, the author scans **questions first**, then picks forms.

| # | Viewer question | Strong forms (from your catalogues, reorganized) | Modality default |
|---|---|---|---|
| Q-T1 | What happened, in what order? | Linear timeline; era bands; reign/dynasty ribbon; day-by-day battle timeline; spiral (cyclical: seasons, festivals) | Pure SVG |
| Q-T2 | Which things were contemporary? | Parallel/swimlane timelines; period "slice" ("India in 1526") | Pure SVG |
| Q-T3 | Why did it happen? | Cause→trigger→outcome→aftermath chain; pressure diagram (drought+tax+rival→rebellion); "what-if" branch (engagement only) | Pure SVG |
| Q-T4 | What kind of date is this? | Date-typed timeline (event / enactment / announcement / implementation / commemoration - distinct symbols) | Pure SVG |
| Q-S1 | Where, and how far? | Sourced map; travel-time map (days from capital to frontier); mini-map locator | SVG + optional image base |
| Q-S2 | How did space change? | Animated territorial map (webapp); before/during/after comparison (print-safe alternative); layered/toggle maps | SVG |
| Q-S3 | How do two regions differ? | Same-dimensions comparison matrix; paired terrain profiles; same-scale same-year side-by-side | SVG |
| Q-P1 | Who held power, how did it flow? | Org chart; concentric power rings; succession flow; territorial division diagram; alliance network | SVG |
| Q-P2 | How did money/resources move? | Sankey (revenue flow); tax layer diagram; coins/currency cards; price/wage basket | SVG |
| Q-P3 | How does a decision get made here? | Decision sieve/stepper; jurisdictional flow; "right vs discretion" fork | SVG |
| Q-M1 | How does the mechanism work? | Mechanism chain with lags; balance-sheet diagram; worked calculation; system diagram with feedback | SVG |
| Q-L1 | What was it like to live then? | Day-in-the-life scroll; cutaway (house/fort/palace); social pyramid; clothing/food/festival panels | **Image under SVG** |
| Q-L2 | What did it look/feel like? | Illustrated scene; artifact close-up; then/now overlay | **Image under SVG** |
| Q-E1 | How do we know this? | Source map (pins: inscription/chronicle/traveler + bias); evidence layers; archaeological strata cross-section | SVG |
| Q-E2 | How certain is this? | Confidence-encoded lines (see grammar below); fuzzy borders; absence/ghost layer | SVG |
| Q-C1 | How does A compare to B? | Same-dimensions matrix; radar (multi-axis kingdom comparison); icon arrays (isotype) | SVG |
| Q-C2 | Who disagreed about this? | Four-narrator view (victor/defeated/peasant/traveler, color-coded) | SVG + optional images |
| Q-G1 | How do these words/forms transform? | Transformation stepper; role-mapping (agent/action/recipient); sentence anatomy | SVG |
| Q-N1 | What's the story? | Dialogue-free narrative panels; object biography (one coin from mint to museum); life-line ribbon | Image under SVG |

**Discipline routes attach questions, not forms.** The History route *always* generates Q-T4 (date types) and Q-E1/E2 (evidence) candidates; the Economy route generates Q-M1; Geography generates Q-S1/S3 + Q-E2; Polity generates Q-P3; Language generates Q-G1. Whether they become visuals is decided per topic.

---

## 4.3 The visual honesty grammar (fixed across all books)

One grammar, learned once by the reader, enforced by lint + audit:

| Element | Convention | Enforced at |
|---|---|---|
| **Confidence lines** | Solid = well-attested · dashed = disputed/interpretive · faded/dotted = reconstruction or hypothesis | P7 lint, P10-V |
| **Fuzzy boundaries** | Physiographic/historical frontiers = gradient or dotted band, never sharp line; sharp line reserved for legal/administrative boundaries with a source | P7, P10-V |
| **Source line** | Every visual carries: source(s), as-of date, and "illustrative reconstruction" label where applicable - *on the visual*, not in distant prose | P7 lint |
| **Uncertainty in data** | Approximate values rendered with visible range or "~", never false precision | P7 |
| **Absence layer** | Where records omit groups (women, laborers, conquered peoples), a ghost/outline layer says so - when the topic warrants it | P4 decision |
| **Direct labels** | Labels on the graphic itself; legends only for symbol systems; no distant legend hunting | P9 review |
| **Theme colors** | One color per theme per book (e.g., war/economy/art) + one uncertainty style; never color-only meaning (redundant label/pattern) | P7, P12 |
| **Callout style** | Numbered circled markers ①②③ in the SVG layer; teacher prose references numbers ("look at ②…") | P7 lint |
| **Analogy/reconstruction labels** | Analogies state where they break; reconstructions say "reconstruction" | P7, P10-V |

**Print/no-JS degradation contract (binding at P7, tested at P12):**
- Toggled layers → print shows a chosen static state per layer or stacked static variants; nothing interactive is load-bearing.
- Tooltips → content also present as direct labels or text twin.
- Animation (SMIL/CSS) → static frame carries full meaning.
- Grayscale → encodings survive (line style ≠ color alone).
- `<title>`/`<desc>` on every SVG and embedded `<image>`; text twin complete.

---

## 4.4 Image-under-SVG architecture + Omni Flow production

### The composite pattern (your instruction, made structural)

```
┌─ SVG frame (vector layer - carries ALL meaning) ──────────────┐
│  <image> generated scene (atmosphere, feeling, zero text)     │
│  ┌────────────────────────────────────────────┐               │
│  │  ① marker → SVG label "discretion,         │               │
│  │             not right"                     │               │
│  │  ② marker → SVG arrow → sieve icon         │               │
│  │  ③ marker → SVG label with source note     │               │
│  └────────────────────────────────────────────┘               │
│  Caption bar: what to notice + "Illustrative scene,           │
│  not a record" + art-style + source/as-of line                │
└────────────────────────────────────────────────────────────────┘
+ Text twin: full prose equivalent (scene + every callout)
+ Teacher prose: references callouts by number
```

**Rules:**
1. **Zero text or letters inside the generated image** (prompt-enforced and QA-enforced). All text lives in the SVG layer.
2. **Zero facts inside the image.** No generated maps, flags, documents, inscriptions, uniforms with insignia detail, or architecture claimed accurate - unless the *image itself* is individually verified (default: it is not; it is illustrative).
3. Every composite gets: caption + illustrative label + text twin + callout key + print-safe rendering.
4. Art direction is **per book**, codified as an `art-direction.yaml` (e.g., History book: period-accurate 19th-century engraving style, 16:9). The Polity or Language book may choose a different spec; the *rules* (1-3) are universal, the *style* is per book.

### Image manifest schema (P4 output, drives production)

```yaml
image_manifest:
  topic_id: polity-art136
  art_direction_ref: books/polity/art-direction.yaml
  batches:                    # ceil(total / 22)
    - batch_id: 1
      images:
        - image_id: a136-court-01
          priority: 1                 # highest first; batch failure loses lowest priority
          target_svg: svg/a136-frame-court.svg
          teaching_question: "What does it feel like to ask a court for permission you have no right to?"
          scene_prompt: "..."          # full prompt (see schema below)
          forbidden: [text, letters, maps, flags, identifiable real persons]
          period_constraints: "modern Indian courtroom, generic"
          callout_plan: [① petitioner at door, ② sieve, ③ bench]
          aspect: 16:9
          alt_seed: "..."
          status: pending | generated | qa-failed | approved | fallback-svg
```

### Omni Flow prompt schema (per image)

```yaml
prompt_record:
  image_id: ...
  style: <from art-direction.yaml>
  scene: <one paragraph, concrete, no abstraction>
  zero_text: true
  forbidden_elements: [...]
  period_accuracy_notes: "..."
  do_not_depict: [documents, inscriptions, exact maps]
  mood: "..."
  batch: n
```

### Production and QA loop

1. **P4** writes the manifest (count, priorities, batching - `batches = ceil(images/22)`).
2. **P7** generates batch-by-batch (highest priority first, so a failed batch loses the *least* important images), frames each in SVG, adds callouts/twin.
3. **Image QA (P7-Q3 set):** zero-text scan · anachronism scan · anatomy/layout sanity · period/spec conformance · forbidden-element scan. Fail → **one re-prompt with correction notes** → fail again → `fallback-svg` (pure-SVG alternative or honest `pending` frame). Never ship a wrong image to meet the plan.
4. **P9** art-direction conformance across the whole topic (style drift between images is a defect).
5. **P10-V** visual honesty audit; **P12** print/grayscale; **P16** converts recurring image defects into prompt rules (e.g., "always include 'no text anywhere in image' verbatim").

**Blocked-work rule:** image failure never blocks the SVG layer, prose, or text twin - those ship; the frame shows an honest pending/placeholder state.

---

## 4.5 Per-POC-topic visual plans

Each plan shows: the key concept, the **3-option record** (abbreviated), the recommendation awaiting peer betterment, the full asset list, and the falsification test. (Full record fields per brief §13 are generated in execution.)

### POC-1 · Polity - Article 136 (SLP)

**Key concept:** discretion vs right; the route structure.
- **Option A - Decision sieve (pure SVG, Q-P3):** SLP filed → leave stage → granted/dismissed → consequences fork (dismissal before leave ≠ dismissal after leave; Kunhayammed merger). *Clarifies:* the actual decision structure. *Hides:* comparative routes.
- **Option B - Comparison matrix (pure SVG, Q-C1):** Articles 132/133/134/136 across rows (route, conditions, right/discretion). *Clarifies:* 136's uniqueness. *Hides:* procedure over time.
- **Option C - Courtroom scene (image under SVG, Q-L2):** petitioner at the door of discretion, ①②③ callouts. *Clarifies:* human meaning. *Risk:* sentimentality; must stay illustrative.
- **Recommendation:** A primary, B companion, C single anchoring image. Peer (A2) selects/rejects + betterment.
- **Falsification test:** learner classifies a *novel* procedural posture (e.g., SLP against an interlocutory order) - if the sieve taught route-thinking, they answer; if it taught picture-matching, they fail.
- **Asset list:** text-dissection panel of 136(1)/(2) (annotated source, Q-E1) · sieve · matrix · dismissal fork detail · one courtroom composite. Tribunal/AFT route appears only as a labeled boundary note (charter exclusion).

### POC-2 · History - 1858 Proclamation (bounded)

**Key concept:** announced vs enacted vs implemented; document dates vs event dates.
- **Option A - Date-typed timeline (pure SVG, Q-T4):** announcement (1 Nov 1858, Allahabad), enactment (GoI Act 1858), implementation markers - each date type with distinct symbol. *Clarifies:* the classic confusion. *Hides:* content of promises.
- **Option B - Promise-vs-practice matrix (pure SVG, Q-E2):** rows = promises (princely states, religion, service); columns = proclaimed text / implementing evidence / status (implemented, partial, contested - confidence-encoded). *Clarifies:* the analytical core. *Risk:* false completeness - empty cells must show "no evidence located."
- **Option C - Darbar scene (image under SVG, Q-L2):** the proclamation being read - illustrative, ①②③ callouts on ceremony, audience, text. *Risk:* invented detail → strict forbidden-elements list.
- **Recommendation:** B primary (it *is* the lesson), A supporting, C optional atmosphere.
- **Falsification test:** give the learner a new 19th-century proclamation excerpt; can they separate what was *said* from what was *done*?
- **Asset list:** annotated proclamation excerpt panel (exact text, callouts) · date-typed timeline · promise-vs-practice matrix · source-note sidebar (who recorded what). Confidence lines mandatory; any unverified Chief-example claims excluded or pending.

### POC-3 · Economy - RBI monetary policy tools

**Key concept:** the transmission mechanism, not the instrument names.
- **Option A - Mechanism chain (pure SVG, Q-M1):** repo change → bank funding cost → lending rates → credit/demand → inflation, with **lags drawn as delays** and a "mechanism ≠ guarantee" honesty label. *Clarifies:* causation. *Risk:* implies determinism → mitigated by label + failure branch (liquidity ample, credit demand absent).
- **Option B - Balance-sheet map (pure SVG, Q-P2):** where repo, CRR, SLR sit on a bank's balance sheet. *Clarifies:* why the tools differ structurally. *Hides:* time dynamics.
- **Option C - Worked scenario (SVG stepper; interactive sliders webapp-only):** plug numbers, trace effects; illustrative example labeled illustrative; rates carry as-of date + RBI source line. *Clarifies:* transfer. *Risk:* stale numbers → as-of stamp + F4 currency sweep.
- **Recommendation:** A primary, B as the "why tools differ" anchor, C as transfer test. **No generated imagery recommended** - no viewer question needs atmosphere. (Recorded as a deliberate non-use: demonstrates the anti-quota rule.)
- **Falsification test:** "Repo cut, but banks don't lend - trace what breaks." Mechanism understood = answerable; names memorized = stuck.

### POC-4 · Geography - Malwa and Bundelkhand physiography

**Key concept:** same-dimensions regional comparison grounded in process.
- **Option A - Layered comparison map (pure SVG, Q-S3):** both regions, same scale, with **fuzzy physiographic boundaries**, relief/drainage layers, source + scale + projection line; administrative boundaries shown as a *distinct, labeled* layer so physiographic ≠ political. *Clarifies:* space. *Risk:* false precision → fuzzy rendering + uncertainty note.
- **Option B - Paired terrain profiles (pure SVG, Q-S3):** cross-sections (plateau vs upland), elevation, rock, drainage pattern. *Clarifies:* structure the map can't show. *Hides:* location.
- **Option C - Landscape composite (image under SVG, Q-L2):** black soil plateau vs rugged upland scene, callouts on visible physiographic clues. *Risk:* scenery without teaching → callouts must point at *evidence*, not vibes.
- **Recommendation:** A + B jointly primary (they interlock), C single image if QA-clean.
- **Falsification test:** describe an unnamed location's features; learner infers region and says *what cannot be inferred* from the evidence given.

### POC-5 · Language - active/passive in official correspondence

**Key concept:** transformation as reasoning + register choice as judgment.
- **Option A - Transformation stepper (pure SVG, Q-G1):** one sentence, steps shown - identify agent/action/recipient → verb surgery → agent demotion/omission - with the *reason* at each step, not just before/after. *Clarifies:* the reasoning. *Hides:* context.
- **Option B - Role map (pure SVG, Q-G1):** color-coded agent/action/recipient shifting positions between voices. *Clarifies:* what moves. *Risk:* implies passive is "wrong order" → label it.
- **Option C - Register decision table (pure SVG):** official contexts (notification, inquiry reply, report, order) × recommended voice × why. *Clarifies:* usage judgment. *Hides:* mechanics.
- **Recommendation:** A primary, C as the judgment layer, B only if peer finds A insufficient. **No generated imagery** - recorded non-use; nothing in this topic needs atmosphere.
- **Falsification test:** transform a novel sentence *and justify the register*; valid variants accepted; feedback distinguishes grammar error from style preference.

**POC diversity proof (P11):** sieve+matrix (legal), date-typed timeline+evidence matrix (historical), mechanism chain (economic), layered map+profiles (spatial), transformation stepper (linguistic) - five distinct reasoning methods, zero template reuse.

---

## 4.6 What Part 5 must wire this into

Part 5 will deliver: KB schemas (claim record, topic view, gap list), the webapp topic-record schema (including `image_manifest`, asset states, text twins), the role prompt skeletons (with the visual rules embedded per role), and the Article 136 end-to-end walkthrough showing one question record, one 3-option record, and one image manifest filled for real.

**Two decisions surfaced by this part (defaults applied if you stay silent):**

| # | Question | Recommendation (default) |
|---|---|---|
| 7 | Art direction specs exist per book; only History's (19th-century engraving, 16:9, zero text) is known to me | **R1 authors `art-direction.yaml` per book at P0; universal rules (zero text in image, illustrative labels) apply everywhere** |
| 8 | Image retry budget | **One correction re-prompt, then fallback to pure SVG or honest pending - no infinite regeneration loops burning your 22-image batches** |

---

**End of Part 4 of 5.**

Say **"continue"** for Part 5: KB schemas, webapp data model, POC execution pack, role prompt skeletons, and the Article 136 walkthrough - the final piece that makes the whole architecture executable.
# Part 1. Article 136 Auditor 2 pass (Option A)

This pack has to be administered by a non-author. I wrote the Article 136 page, so I cannot be its independent Auditor 2. The expected answers below are expected reasoning, not source. Where a legal point needs a T1 judgment or a statute, it is marked for Auditor 1 and the page must not claim it.

**Naming note.** I use "L2" for the question tier (changed-fact transfer). It collides with learner level L2 (pre/post pilot). I use the item prefix TX in this pack to avoid confusion, and I recommend renaming the tier to "X2".

**Administration rules**
1. Run closed-book first: the examinee has read the page but does not have it open. Then run open-book for the F items.
2. Every TX item changes the facts so that recall of the page's three scenarios cannot answer it.
3. Scoring: K (keyword only), P (correct rule, no application), T (correct rule applied to the changed facts, with the limit of the text stated). Only T counts as transfer.
4. Any model answer that asserts something beyond the quoted text of clauses 1 and 2 is scored P at best. Its source row goes to Auditor 1.

## TX1 to TX8: changed-fact transfer

| ID | Changed facts | Expected reasoning (not source) | Rows |
|---|---|---|---|
| TX1 | A tax appellate body's parent statute says its orders are "final". The loser wants the Supreme Court. | The power is in the Constitution ("notwithstanding anything in this Chapter", "any court or tribunal"). A finality clause in an ordinary statute is not the source of the power. Whether the Court is willing is a separate question of practice. **Auditor 1 must confirm with a T1 judgment before any claim ships.** | 1, 7, 14 |
| TX2 | The High Court allows an appeal. The party who lost below asks whether only the loser may approach. | The text is silent on who may approach. It speaks of orders, not parties' status. | 1 |
| TX3 | An order refusing an interim stay. Can the text reach it? | The words are "any ... order". The text does not say "final". Whether the Court takes up interim matters is practice. The interlocutory claim from DL-0004 stays held out. A T score requires the examinee to stop at the words. | 1, 7, 14 |
| TX4 | Leave is granted, the hearing happens, and the appeal is dismissed. What was decided at each stage? | Stage 1 gave permission only. Stage 2 decided the merits against the appellant. | 10, 13 |
| TX5 | "My case is very serious, so I have a right under Article 136." | There is no right. The power is discretionary. Seriousness is not a condition written in the text. | 1, 5, 13 |
| TX6 | A one-line order dismisses the petition. The respondent tells the press the Supreme Court "upheld" the High Court. | A bare refusal is not a reasoned ruling on merits. **Row 12 is the weakest row. Auditor 1 needs a T1 judgment on the effect of a non-speaking refusal. Candidate lead, recall only: Kunhayammed v State of Kerala.** | 11, 12 |
| TX7 | A soldier is tried by an ordinary criminal court for a road accident. Does clause 2 apply? | Clause 2 turns on how the tribunal was constituted, not on who the accused is. An ordinary criminal court is not constituted under a law relating to the Armed Forces. | 8 |
| TX8 | An order of a court sitting in another country. | The words are "in the territory of India". It is outside the text. | 1 |

## LA1 to LA4: leave versus appeal

- **LA1.** Write two sentences, one defining special leave and one defining the appeal that follows. State how they relate. *Expected:* leave is permission, and the appeal is the hearing on merits. They are two stages with two questions.
- **LA2.** A petition is refused. Can the same petitioner reopen it under Article 136? *Expected:* the refusal ends that petition. Other remedies, such as review, are outside this page, and the examinee should say so. A T score requires naming the limit, not guessing.
- **LA3.** Ten-statement sort, true or false:

| # | Statement | Key | Rows |
|---|---|---|---|
| S1 | Article 136 gives every litigant a right to appeal to the Supreme Court. | F | 1, 13 |
| S2 | Special leave is the Court's permission, given in its discretion. | T | 1 |
| S3 | If leave is granted, the Court has already decided the appeal for the petitioner. | F | 13 |
| S4 | The text of Article 136 lists the grounds on which leave may be granted. | F | 5 |
| S5 | Article 136 applies only to High Court decisions. | F | 6 |
| S6 | The Court may grant special leave against an order of a tribunal. | T | 7, 17 |
| S7 | Clause 2 excludes only courts-martial, by name. | F | 8 |
| S8 | Clause 2 excludes orders of courts or tribunals constituted by or under any law relating to the Armed Forces. | T | 8 |
| S9 | A bare refusal of special leave means the Court approved the lower decision on merits. | F (gated on row 12) | 12 |
| S10 | The Court's restraint in using the power is written in Article 136. | F | 14 |

- **LA4.** Explain to a fifteen-year-old why the word "special" and the word "leave" are in the name.

## MX1 to MX5: clause 1 versus clause 2

- **MX1.** A court-martial convicts a soldier. Can Article 136 reach that sentence? *Expected:* clause 2 excludes it by its words. The examinee must not claim that other routes do or do not exist.
- **MX2.** *(Same as TX7, administered at open-book level.)* Ask the examinee to quote the words they relied on.
- **MX3.** A soldier challenges a court-martial in the High Court by writ and loses. May he approach the Supreme Court under Article 136? *Expected from the words:* the order challenged is the High Court's, and a High Court is not constituted under an Armed Forces law, so clause 2 does not exclude it by its words. Whether the Court entertains it is discretion. **Auditor 1 must check whether any other provision changes this.**
- **MX4.** A statute creates a tribunal for service disputes of soldiers. Is it "a law relating to the Armed Forces"? *Expected:* apply the words, read the statute, and do not rely on the label. The page is deliberately silent on this. **Auditor 1 open question: does clause 2 cover the Armed Forces Tribunal, and what does the Armed Forces Tribunal Act 2007 provide?** This is not an Auditor 2 question and must not be answered in the page.
- **MX5.** A student writes: "Clause 2 means the Supreme Court can never hear military matters." *Expected:* an overgeneralization. Clause 2 excludes by manner of constitution, and MX3 shows a pathway the words do not bar.

## SR1 to SR5: judicial self-restraint

- **SR1.** "Does Article 136 let the Court hear any dispute it likes?" *Expected layers:* the text is wide, the power is discretionary, the Court's own practice narrows it, and the page names no threshold because none is in the text.
- **SR2.** Inspection: point to the sentence where the page separates text from practice. If you cannot find one, the page fails.
- **SR3.** A student says: "Self-restraint is a constitutional limit, so a petition that ignores it is invalid." *Expected:* the words of the Article do not contain it. **Nuance for Auditor 1: guidelines laid down in judgments may have precedential weight, so "practice, not text" could understate their force. Check whether the page's phrasing is too dismissive.**
- **SR4.** Scan the page for frequency words ("rare", "usually", "often", "seldom") that imply how often leave is granted. Any hit that has no source is a FAIL on that sentence.
- **SR5.** "Discretion means the Court answers to nobody." *Expected:* discretion is exercised judicially, with reasons given on judicial grounds. **The T1 anchor for the "judicial discretion" principle is for Auditor 1.**

## F1 to F8: falsification attacks (open-book)

| ID | Attack |
|---|---|
| F1 | Find the sentence a hostile reader could quote to claim the page says leave is a right. |
| F2 | Delete clause 2 from the flowchart in your head. Is the chart still true? If yes, why is the exclusion on it? |
| F3 | Does the flowchart's "usual order" wording imply a statutory sequence? |
| F4 | Is the "two jobs for a court" framing clearly an author's interpretation, or could it be mistaken for a doctrine? |
| F5 | Scenario 2 assumes something about the tribunal. Break it with a tribunal that has an exclusive statutory finality clause. |
| F6 | Read the SVG text and the twin together. Do they differ in wording or claims? Is any content read twice by a screen reader? |
| F7 | Print the flowchart in greyscale. Are decision, outcome and exclusion distinguishable without colour? |
| F8 | Row 12 attack: does any sentence imply that a refusal signals approval of the lower decision? |

**Pass condition per item:** T score. Any item scored below T goes to Revision 2 with a row mapping, and nothing is changed without a row.

# Part 2. Article 136 Quick Recap skeleton (all lines HELD)

These are stems, not final sentences. A line is released only when every gating row is closed. Rows 5 and 12 are the ones most likely to hold lines back.

| Line | Stem | Gating rows | Status |
|---|---|---|---|
| R1 | Where Article 136 sits: Chapter IV of Part V | 2 | HELD |
| R2 | The power is "special leave to appeal", granted in discretion | 1 | HELD |
| R3 | What it can reach: judgment, decree, determination, sentence or order | 1, 7 | HELD |
| R4 | "In any cause or matter" | 7 | HELD |
| R5 | Passed by any court or tribunal in the territory of India | 1, 6 | HELD |
| R6 | The Article lists no grounds | 5 | HELD |
| R7 | Opens with "Notwithstanding anything in this Chapter" | 1 | HELD |
| R8 | Contrast: Articles 132 to 134 are fixed routes, 134A is a certificate | 3, 4 | HELD |
| R9 | Two stages: leave, then the appeal on merits | 10 | HELD |
| R10 | A refusal ends the petition. A bare refusal is not a merits ruling | 11, 12 | HELD (row 12) |
| R11 | A grant is permission only. The appeal still has to be won | 13 | HELD |
| R12 | Clause 2 excludes by manner of constitution under Armed Forces law | 8, 9 | HELD |
| R13 | The Court's restraint is practice, not the words of the Article | 14 | HELD |
| R14 | Traps: not a right, not only High Courts, bare refusal is not approval | 1, 6, 12, 13 | HELD |

**Context only, never a Recap line:** rows 15 to 17 (flowchart order, author framings, tribunal scenario).

**Excluded outright (DL-0004):** the Assembly quote, "wealthy litigants", a "grave injustice" threshold, the interlocutory claim, the tribunal-route claim and any case summaries.

# Part 3. Economy P6 draft v0.1 (Option B)

The page uses a fictional borrower and says so. Number-bearing sentences carry `data-claim` attributes so the P10.5 number diff can find them. I removed all current rate values and every spread figure. The target is the one statutory number you asked for, and it is dated inside the sentence, because the Government notifies it afresh every five years.

```html
<article class="topic" id="rbimp-p6-v0-1">
<h1>A rate cut on Friday, an unchanged EMI on Monday</h1>

<p>Picture a schoolteacher in Indore, call her Meera, an imagined borrower who took a home loan some years ago. On a Friday morning the Governor of the Reserve Bank announces that the policy repo rate is being cut. Channels run the news under a bright banner. Meera does what anyone would do. She checks her loan account that evening, and then she calls the bank on Monday. Her instalment has not moved. The relationship manager is polite and unhelpful: "Madam, your rate will change on your reset date, and by how much depends on your loan."</p>

<p>Meera is not being cheated, and she has not misread the news. She has made one quiet assumption, that the repo rate is her rate. It is not. The repo rate is a price in a market Meera cannot enter, the market where banks borrow money from the central bank for short periods. To see why her instalment waits, we have to follow the cut out of that market and along the pipes until it reaches her. On the way we will meet the other tools the Bank holds, and the six-member committee that Parliament made responsible for the decision.</p>

<h2>The price of money for a night</h2>

<p>Every bank ends each working day with a mismatch. Depositors withdrew more than expected, or a large borrower drew down a limit, or tax payments drained cash. Some banks end the day short and others end it with more than they need. The system needs a place to settle these gaps overnight, and the Reserve Bank provides one through its Liquidity Adjustment Facility.</p>

<p>The central instrument is the repo, short for repurchase. A bank that is short of cash sells government securities to the Reserve Bank and agrees to buy them back the next day at a slightly higher price. The difference is interest, and the annual rate on it is the repo rate. Think of it as a loan with collateral: the securities are the pledge and the cash is the loan. When the Governor announces the policy repo rate, this is the rate that moves.</p>

<p>The mirror image is the reverse repo. Here the Reserve Bank takes cash from a bank and hands over securities for a short period. The name is chosen from the Reserve Bank's side of the counter. When the Bank lends, it is a repo. When the Bank borrows, it is a reverse repo. Students often reverse the direction because they picture the bank's side, so fix the viewpoint first and always ask whose counter you are standing at.</p>

<p>For years the reverse repo rate formed the floor of the system, because no bank would lend to another bank below what it could earn from the Reserve Bank. Two later changes reshaped this. Through the Finance Act of 2018, Parliament amended the RBI Act so that the Bank could accept deposits from banks without giving securities in return. In 2022 the Bank put that power to work as the Standing Deposit Facility, or SDF, and made the SDF rate the floor. The practical gain is that the Bank no longer needs a stock of securities to hand over each time banks want to park cash.</p>

<p>The ceiling is the Marginal Standing Facility, or MSF, in place since 2011. A bank that has run out of room at the repo window can borrow overnight against government securities, including by dipping into the securities it is already required to hold as its SLR, at a rate above the repo rate. It is a penalty rate. A bank uses it when nothing cheaper will do.</p>

<p>The fixed rate reverse repo still exists, but its rate is now set separately and no longer marks the floor. Alongside the fixed windows, the Bank also runs variable rate operations in which the rate is found by auction rather than announced, and it uses them to fine-tune the cash in the system on particular days. Keep the two ideas apart. Fixed windows send a price signal. Auctions manage the quantity of cash on the day.</p>

<h2>Three rates make a corridor</h2>

<p>Put the three together and you get a corridor. The SDF rate is the floor, the MSF rate is the ceiling, and the policy repo rate sits between them, with the SDF rate and the MSF rate each fixed at a margin the Bank announces. The logic is that of any market with an outside option. A bank with spare cash will not lend to another bank below the SDF rate, because it can earn the SDF rate from the Reserve Bank without risk. A bank that is short of cash will not pay another bank more than the MSF rate, because it can borrow from the Reserve Bank at that rate. So the overnight rate between banks, the weighted average call rate, which the Bank treats as the operating target of its policy, tends to stay inside the corridor.</p>

<p>Where it sits inside depends on the mood of the system. When banks collectively hold more cash than they need, the call rate drifts toward the floor. When cash is scarce, it presses toward the ceiling. The Governor chooses the repo rate, which is the signal, but liquidity decides how closely the market follows it. This is the first place where a policy decision and its effect can part company. Study the figure before reading on.</p>

<figure class="visual" id="rbimp-fig-1">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 600" role="img" aria-labelledby="rbimp-viz-title rbimp-viz-desc" style="width:100%;height:auto;font-family:Arial,Helvetica,sans-serif;print-color-adjust:exact;-webkit-print-color-adjust:exact">
<title id="rbimp-viz-title">The policy rate corridor and the five hand-offs from a repo decision to a borrower's decision</title>
<desc id="rbimp-viz-desc">Two panels. Panel A is a schematic of three rates in order from top to bottom: the MSF rate as the ceiling, the policy repo rate in the middle, and the SDF rate as the floor, with the overnight market rate tending to stay between ceiling and floor. A separate box shows the fixed rate reverse repo outside the corridor. Panel B is a five-step sequence from the committee's repo decision to money market rates, bank funding costs, loan rate resets and the borrower's decision. The first hand-off is fast, the second and third are slower, and the last is slowest and uncertain.</desc>
<defs>
<marker id="rbimp-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#1a1a1a"/></marker>
</defs>
<rect x="0" y="0" width="1000" height="600" fill="#ffffff"/>
<line x1="500" y1="20" x2="500" y2="560" stroke="#999999" stroke-width="1"/>

<text x="40" y="40" font-size="17" font-weight="bold" fill="#1a1a1a">A. The rate corridor</text>
<text x="40" y="62" font-size="13" fill="#1a1a1a">Schematic, not to scale</text>
<rect x="40" y="130" width="190" height="220" fill="#e9eef7"/>
<line x1="40" y1="130" x2="230" y2="130" stroke="#1a1a1a" stroke-width="3" stroke-dasharray="14 7"/>
<line x1="40" y1="240" x2="230" y2="240" stroke="#1a1a1a" stroke-width="5"/>
<line x1="40" y1="350" x2="230" y2="350" stroke="#1a1a1a" stroke-width="4" stroke-dasharray="2 7" stroke-linecap="round"/>
<text x="245" y="126" font-size="15" font-weight="bold" fill="#1a1a1a">MSF rate: the ceiling</text>
<text x="245" y="145" font-size="12" fill="#1a1a1a">Overnight borrowing against securities</text>
<text x="245" y="236" font-size="15" font-weight="bold" fill="#1a1a1a">Policy repo rate: set by the MPC</text>
<text x="245" y="255" font-size="12" fill="#1a1a1a">Borrowing against government securities</text>
<text x="245" y="346" font-size="15" font-weight="bold" fill="#1a1a1a">SDF rate: the floor</text>
<text x="245" y="365" font-size="12" fill="#1a1a1a">Surplus cash parked, no collateral</text>
<text x="135" y="178" font-size="12" text-anchor="middle" fill="#1a1a1a">Overnight rate between banks</text>
<text x="135" y="196" font-size="12" text-anchor="middle" fill="#1a1a1a">tends to stay inside</text>
<polygon points="135,230 145,240 135,250 125,240" fill="#1a1a1a"/>
<text x="135" y="276" font-size="12" text-anchor="middle" fill="#1a1a1a">Weighted average call rate</text>
<text x="135" y="293" font-size="12" text-anchor="middle" fill="#1a1a1a">the operating target</text>
<rect x="40" y="400" width="440" height="84" rx="8" fill="#ffffff" stroke="#1a1a1a" stroke-width="2" stroke-dasharray="3 5"/>
<text x="56" y="424" font-size="14" font-weight="bold" fill="#1a1a1a">Fixed rate reverse repo, outside the corridor</text>
<text x="56" y="446" font-size="12" fill="#1a1a1a">Its rate is set separately and is no longer the floor.</text>
<text x="56" y="466" font-size="12" fill="#1a1a1a">Banks lend cash to the Reserve Bank against securities.</text>
<text x="40" y="520" font-size="13" fill="#1a1a1a">Rate tools change what money costs.</text>
<text x="40" y="540" font-size="13" fill="#1a1a1a">Quantity tools (CRR, SLR, OMO) change how much there is.</text>

<text x="520" y="40" font-size="17" font-weight="bold" fill="#1a1a1a">B. From a repo decision to a borrower's decision</text>
<text x="520" y="62" font-size="13" fill="#1a1a1a">Line style shows how fast each hand-off is</text>

<circle cx="545" cy="120" r="17" fill="#ffffff" stroke="#1a1a1a" stroke-width="3"/>
<text x="545" y="126" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">1</text>
<rect x="575" y="90" width="400" height="60" rx="8" fill="#e9eef7" stroke="#1a1a1a" stroke-width="3"/>
<text x="590" y="114" font-size="14" font-weight="bold" fill="#1a1a1a">The MPC votes on the repo rate</text>
<text x="590" y="136" font-size="12" fill="#1a1a1a">Announced on the day of the decision</text>

<line x1="545" y1="137" x2="545" y2="196" stroke="#1a1a1a" stroke-width="3" marker-end="url(#rbimp-arrow)"/>
<text x="565" y="172" font-size="12" font-style="italic" fill="#1a1a1a">fast</text>

<circle cx="545" cy="215" r="17" fill="#ffffff" stroke="#1a1a1a" stroke-width="3"/>
<text x="545" y="221" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">2</text>
<rect x="575" y="185" width="400" height="60" rx="8" fill="#ffffff" stroke="#1a1a1a" stroke-width="2"/>
<text x="590" y="209" font-size="14" font-weight="bold" fill="#1a1a1a">Money market rates adjust</text>
<text x="590" y="231" font-size="12" fill="#1a1a1a">The overnight call rate moves with the corridor</text>

<line x1="545" y1="232" x2="545" y2="291" stroke="#1a1a1a" stroke-width="3" stroke-dasharray="9 6" marker-end="url(#rbimp-arrow)"/>
<text x="565" y="267" font-size="12" font-style="italic" fill="#1a1a1a">slower, bank by bank</text>

<circle cx="545" cy="310" r="17" fill="#ffffff" stroke="#1a1a1a" stroke-width="3"/>
<text x="545" y="316" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">3</text>
<rect x="575" y="280" width="400" height="60" rx="8" fill="#ffffff" stroke="#1a1a1a" stroke-width="2"/>
<text x="590" y="304" font-size="14" font-weight="bold" fill="#1a1a1a">Bank funding costs reprice</text>
<text x="590" y="326" font-size="12" fill="#1a1a1a">Only new and renewing deposits carry the new rate</text>

<line x1="545" y1="327" x2="545" y2="386" stroke="#1a1a1a" stroke-width="3" stroke-dasharray="9 6" marker-end="url(#rbimp-arrow)"/>
<text x="565" y="362" font-size="12" font-style="italic" fill="#1a1a1a">slower, contract by contract</text>

<circle cx="545" cy="405" r="17" fill="#ffffff" stroke="#1a1a1a" stroke-width="3"/>
<text x="545" y="411" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">4</text>
<rect x="575" y="375" width="400" height="60" rx="8" fill="#ffffff" stroke="#1a1a1a" stroke-width="2"/>
<text x="590" y="399" font-size="14" font-weight="bold" fill="#1a1a1a">Loan rates reset</text>
<text x="590" y="421" font-size="12" fill="#1a1a1a">Each loan waits for its own reset date and benchmark</text>

<line x1="545" y1="422" x2="545" y2="481" stroke="#1a1a1a" stroke-width="3" stroke-dasharray="2 6" stroke-linecap="round" marker-end="url(#rbimp-arrow)"/>
<text x="565" y="457" font-size="12" font-style="italic" fill="#1a1a1a">slowest, and uncertain</text>

<circle cx="545" cy="500" r="17" fill="#ffffff" stroke="#1a1a1a" stroke-width="3"/>
<text x="545" y="506" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">5</text>
<rect x="575" y="470" width="400" height="60" rx="8" fill="#ffffff" stroke="#1a1a1a" stroke-width="2" stroke-dasharray="3 5"/>
<text x="590" y="494" font-size="14" font-weight="bold" fill="#1a1a1a">Borrowers decide whether to borrow</text>
<text x="590" y="516" font-size="12" fill="#1a1a1a">Demand, risk views and bank margins shape the result</text>

<text x="520" y="560" font-size="12" fill="#1a1a1a">Solid line: fast. Dashed line: slower. Dotted line: slowest, and uncertain.</text>
<text x="40" y="585" font-size="12" fill="#1a1a1a">Order and mechanism only. No current rate values are shown.</text>
</svg>
<figcaption>Left: the corridor drawn as an order of rates, not to scale. Right: the five hand-offs between a repo decision and a borrower's decision, with the speed of each shown by line style. Schematic drawn for this page from the RBI Act, 1934 and the Reserve Bank's published operating framework.</figcaption>
<div class="sr-only visual-twin">
<p><strong>Text version of the figure.</strong></p>
<p>Panel A, the rate corridor, a schematic that is not to scale. From top to bottom:</p>
<ol>
<li>The MSF rate, the ceiling: overnight borrowing against securities.</li>
<li>The policy repo rate, set by the MPC: borrowing against government securities. The weighted average call rate, the operating target, sits near this line.</li>
<li>The SDF rate, the floor: surplus cash parked with the Reserve Bank, no collateral.</li>
</ol>
<p>The overnight rate between banks tends to stay between the ceiling and the floor. Outside the corridor, the fixed rate reverse repo has its own separately set rate and is no longer the floor. Banks lend cash to the Reserve Bank against securities under it. Rate tools change what money costs. Quantity tools, CRR, SLR and OMO, change how much there is.</p>
<p>Panel B, from a repo decision to a borrower's decision, in five steps:</p>
<ol>
<li>The MPC votes on the repo rate, announced on the day of the decision. The hand-off to step 2 is fast.</li>
<li>Money market rates adjust: the overnight call rate moves with the corridor. The hand-off to step 3 is slower, bank by bank.</li>
<li>Bank funding costs reprice: only new and renewing deposits carry the new rate. The hand-off to step 4 is slower, contract by contract.</li>
<li>Loan rates reset: each loan waits for its own reset date and benchmark. The hand-off to step 5 is the slowest and is uncertain.</li>
<li>Borrowers decide whether to borrow: demand, risk views and bank margins shape the result.</li>
</ol>
<p>Line style: solid is fast, dashed is slower, dotted is slowest and uncertain. Order and mechanism only. No current rate values are shown.</p>
</div>
</figure>

<h2>Who decides, and by what rule</h2>

<p>Until 2016 the Governor took the decision with expert advice, but there was no committee that Parliament had put in charge. The Finance Act of 2016 amended the RBI Act and added a chapter on monetary policy. It makes a six-member Monetary Policy Committee, the MPC, responsible for determining the policy rate. The rate it decides is binding on the Bank.</p>

<p><span data-claim="E-08">The six are the Governor, who chairs; the Deputy Governor in charge of monetary policy; one officer of the Bank nominated by the Central Board; and three members appointed by the Central Government.</span> <span data-claim="E-09">The three outside members serve for four years and cannot be reappointed.</span> Notice the balance. Three members come from inside the Bank, three come from outside it, and the chair is one of the insiders.</p>

<p><span data-claim="E-10">Each member has one vote, and decisions go by a majority of the members present and voting.</span> Six members can split three against three, so the Act gives the Governor a second, casting vote in that case. <span data-claim="E-11">Four members form a quorum, and the Governor or, in the Governor's absence, the Deputy Governor must be among them.</span> <span data-claim="E-12">The committee must meet at least four times a year.</span> <span data-claim="E-13">After each meeting the Bank publishes the resolution adopted, and within fourteen days it publishes the minutes, which record each member's vote and statement.</span> <span data-claim="E-14">Every six months it also publishes a Monetary Policy Report that explains the inflation outlook.</span></p>

<p>The committee is not free to choose its own goal. <span data-claim="E-15">The Central Government, in consultation with the Reserve Bank, fixes an inflation target once every five years, measured by the consumer price index, and notifies it.</span> <span data-claim="E-16">The notification that covered April 2021 to March 2026 set the target at 4 percent with a tolerance of 2 percentage points on either side, which makes a comfort band of 2 to 6 percent.</span> Because the target is notified afresh at each five-year turn, when you revise, check which notification is in force.</p>

<p>What happens if the target is missed? The Act defines failure precisely. <span data-claim="E-17">If inflation stays above the upper tolerance level, or below the lower one, for three consecutive quarters, the Bank has failed to meet the target, and it must send the Government a report. The report gives the reasons for the failure, the remedial action proposed, and an estimate of how long it will take to bring inflation back to the target.</span> The consequence is an explanation, not a penalty. Accountability here runs through the duty to explain to the Government.</p>

<h2>The second toolbox: how much money, not what it costs</h2>

<p>So far every tool has been about price. A second family of tools announces no price at all. It changes the quantity of cash and safe assets that banks hold, and so changes how much they are able to lend.</p>

<p>The Cash Reserve Ratio, or CRR, is the share of a bank's net demand and time liabilities that it must keep as cash balances with the Reserve Bank. <span data-claim="E-20">Section 42 of the RBI Act gives the Bank the power to set the percentage, and since the amendment of 2006 the Act no longer fixes a floor or a ceiling for it. The balances earn no interest.</span> A rise in CRR takes cash out of the lending pool at once, for every bank at the same time. It is a blunt tool, which is why it is used sparingly, and a cut releases lendable cash in the same blunt way.</p>

<p>The Statutory Liquidity Ratio, or SLR, is a cousin that is easily confused with it. <span data-claim="E-21">Under section 24 of the Banking Regulation Act, 1949, a bank must hold a percentage of its net demand and time liabilities in cash, gold or unencumbered approved securities, and the Act sets a ceiling of 40 percent.</span> The difference is the place and the form. CRR sits with the Reserve Bank, as cash that earns nothing. SLR stays with the bank itself, mostly as government securities that earn interest. SLR also creates a steady demand for government bonds, which is a reason the Government cares about it too.</p>

<p>Open Market Operations, or OMO, are the Bank's outright purchases and sales of government securities in the market. Unlike a repo, nothing comes back the next day. When the Bank buys securities it pays with cash, and that cash stays in the banking system, so a purchase injects liquidity that lasts. A sale pulls cash out for good. Because OMO also moves the price of government bonds, it carries a signal along the yield curve, away from the overnight market.</p>

<table>
<caption>Seven tools, sorted by what they act on</caption>
<thead><tr><th scope="col">Tool</th><th scope="col">Direction of cash</th><th scope="col">What the Bank decides</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" colspan="3">Rate-based: they set a price</th></tr>
<tr><th scope="row">Repo</th><td>Reserve Bank to bank, for a short period, against government securities</td><td>The rate</td></tr>
<tr><th scope="row">Fixed rate reverse repo</th><td>Bank to Reserve Bank, against securities handed over by the Bank</td><td>Its own separate rate</td></tr>
<tr><th scope="row">SDF</th><td>Bank to Reserve Bank, as a deposit with no collateral</td><td>The rate, which is the floor</td></tr>
<tr><th scope="row">MSF</th><td>Reserve Bank to bank, overnight, against securities</td><td>The rate, which is the ceiling</td></tr>
<tr><th scope="rowgroup" colspan="3">Quantity-based: they set an amount</th></tr>
<tr><th scope="row">CRR</th><td>The bank keeps cash with the Reserve Bank</td><td>A percentage of net demand and time liabilities</td></tr>
<tr><th scope="row">SLR</th><td>The bank keeps liquid assets itself</td><td>A percentage of net demand and time liabilities</td></tr>
<tr><th scope="row">OMO</th><td>Reserve Bank buys or sells securities outright</td><td>The amount, with the price found in the market</td></tr>
</tbody>
</table>

<h2>Why the cut takes the long way round</h2>

<p>Return to Meera's Friday and follow the cut through the five hand-offs in the second panel of the figure.</p>

<p>The first hand-off is instant by nature, because it is a vote on a day. The second is the corridor moving, with the overnight rate between banks following it, provided the system has the right amount of cash. If cash is scarce, the call rate may stay pressed against the ceiling, and the cut is blunted at the very first step. That is why the Bank often has to manage liquidity at the same time as it moves the rate. The two are different instruments for different jobs.</p>

<p>The third hand-off is where the cut has to enter the bank's own cost of funds. A bank's funding is mostly deposits, and a large share were taken at older rates for fixed terms. Only new deposits and renewals carry the new rate, so the bank's average cost falls gradually, like a tank of water whose temperature changes only as new water flows in. And not every rupee of a deposit can be lent. Part of it must sit as CRR with the Reserve Bank, earning nothing, and part must be held as SLR securities. That wedge is one reason bank lending rates sit above deposit rates whatever the repo rate does.</p>

<p>The fourth hand-off is where loans reset, and here history matters. Before 2010 each bank had its own benchmark prime lending rate. From 2010 there was the base rate, and from 2016 the marginal cost of funds based lending rate, MCLR, a formula built from the bank's own cost of funds, so it inherits the slowness of deposits. <span data-claim="E-24">From 1 October 2019, new floating rate loans to retail borrowers and small businesses have had to be linked to an external benchmark, and the repo rate is one of the benchmarks a bank may choose.</span> A repo-linked loan therefore meets the cut at its next reset date, with the bank's spread added. An older MCLR loan meets the cut only after the bank's own cost has changed, and then on its own reset date. The spread is the bank's own part of the rate, covering its margin and the borrower's risk, and the Reserve Bank does not set it. This is why two neighbours can see different results from the same Friday announcement.</p>

<p>The fifth hand-off is the one nobody controls. A cheaper loan is an invitation, not an order. A firm that cannot sell what it makes does not borrow to make more, whatever the rate. A household worried about its job does not take a car loan because the loan got cheaper. Banks, for their part, price risk, and a bank worried about bad loans may keep its spread wide. Economists describe this as pushing on a string: pulling is easy, pushing is not. It is why policy is often said to be more dependable at restraining demand than at forcing it.</p>

<h2>Try it on three situations</h2>

<p><strong>Situation one.</strong> Retail inflation has stayed above the upper tolerance level for two quarters and is still rising. The committee wants to tighten. Which tool carries the signal, and what could it use to remove cash as well?</p>

<p>Work it through. The signal is the policy repo rate, and the SDF rate and the MSF rate move with it because they are fixed at margins from it. To pull cash out of the system as well, the Bank has quantity tools: OMO sales, variable rate operations that take cash in, or, as a blunt last resort, a rise in CRR. Notice the clock. Two quarters have passed, and the Act defines failure at three.</p>

<p><strong>Situation two.</strong> On an advance tax day, banks collectively run short of cash, and the call rate sits against the ceiling for several days. A columnist says the repo rate is wrong. Is it?</p>

<p>Work it through. The repo rate states the policy stance. The pressure here is a shortage of cash, which is a different problem. Moving the repo rate would shift the whole corridor and send a message the Bank may not intend. The tool that fits a temporary shortage is a variable rate repo operation. If the shortage is lasting, OMO purchases or a cut in CRR address it.</p>

<p><strong>Situation three.</strong> Meera's neighbour has a repo-linked loan, and Meera has an older MCLR loan. After a cut, whose instalment is likely to change first?</p>

<p>Work it through. The repo-linked loan is tied directly to the policy rate, so it is likely to change at its next reset date. Meera's loan has to wait for the bank's own cost of funds to fall and then for her reset date. "Likely" is the honest word. Reset dates differ, and the bank's spread is its own.</p>

<h2>Three traps in the names</h2>

<p>First, reverse repo is named from the Reserve Bank's side. When the Bank takes cash, it is a reverse repo. Second, CRR and SLR are not twins. One is cash at the Reserve Bank earning nothing, and the other is liquid assets the bank keeps itself. Third, the Bank Rate is an older rate that is not the policy repo rate. <span data-claim="E-28">It is now aligned with the MSF rate.</span> Rates change, and so does the framework around them, so in an exam every figure you quote should carry the date on which it was true.</p>
</article>
```

# Part 4. Economy verification register rows E-01 to E-32 (all NOT RUN)

Tier 1 sources to open: RBI Act, 1934 (the chapter on the Monetary Policy Committee, plus sections 17, 42 and 49), the Banking Regulation Act section 24, the Gazette notification(s) of the inflation target, and the RBI operating framework, press releases and master circulars.

| ID | Claim | Needs | Exit |
|---|---|---|---|
| E-01 | Repo: sale of government securities with an agreement to repurchase, cash to the bank, the rate is the interest | T1 RBI | Yes |
| E-02 | Reverse repo: the Reserve Bank takes cash, hands over securities; named from the Bank's side | T1 RBI | Yes |
| E-03 | The Finance Act 2018 amended the RBI Act for collateral-free deposits; the SDF began in 2022 as the floor | T1 Act and RBI release | Yes |
| E-04 | MSF in place since 2011, ceiling, borrowing against securities including by dipping into the SLR holding | T1 RBI | Yes |
| E-05 | Fixed rate reverse repo has a separate rate and is no longer the floor; variable rate operations are auctions | T1 RBI | Yes |
| E-06 | Weighted average call rate is the operating target | T1 RBI | |
| E-07 | The call rate tends to stay in the corridor; surplus pushes it to the floor, deficit to the ceiling | T1 or T2 | |
| E-08 | The six members of the MPC and their appointing bodies | T1 Act | Yes |
| E-09 | External members: four years, no reappointment | T1 Act | |
| E-10 | One vote each, majority of present and voting, Governor's casting vote | T1 Act | Yes |
| E-11 | Quorum of four including the Governor or the Deputy Governor | T1 Act | |
| E-12 | At least four meetings a year | T1 Act | |
| E-13 | Resolution published after each meeting, minutes within 14 days | T1 Act | |
| E-14 | Monetary Policy Report every six months | T1 Act | |
| E-15 | Target fixed by the Government in consultation with the Bank, once every five years, by CPI, notified | T1 Act and Gazette | Yes |
| E-16 | The notification for April 2021 to March 2026: 4 percent, tolerance of 2 points each way. **`as_of` must be filled, and whether a later notification exists must be checked.** | T1 Gazette | Yes |
| E-17 | Failure: three consecutive quarters beyond a tolerance level; report with reasons, remedies, time estimate; no penalty | T1 Act | Yes |
| E-18 | The policy rate determined by the MPC is binding on the Bank | T1 Act | |
| E-19 | Pre-2016: the Governor decided with advice; the Finance Act 2016 inserted the MPC chapter. **Weakest framing; reword if it fails.** | T1 and T2 | |
| E-20 | CRR: section 42; no statutory floor or ceiling since 2006; no interest on balances | T1 Act and RBI | Yes |
| E-21 | SLR: section 24 of the BR Act; cash, gold, unencumbered approved securities; ceiling of 40 percent | T1 Act | Yes |
| E-22 | OMO: outright purchases and sales; a purchase injects lasting liquidity | T1 RBI | |
| E-23 | Repo is temporary, OMO is outright; OMO also moves bond yields | T1 or T2 | |
| E-24 | Base rate in 2010, MCLR in 2016, external benchmark for new floating retail and small business loans from 1 October 2019, repo as one allowed benchmark | T1 RBI circulars | Yes |
| E-25 | Repo-linked loans meet a cut at the next reset; MCLR loans after the bank's cost changes. "Likely" is deliberate | T1 circular, T2 | |
| E-26 | Only new and renewing deposits carry the new rate; the average cost falls gradually | T2 textbook | |
| E-27 | CRR and SLR as a wedge between deposit and lendable cost | T2 reasoning | |
| E-28 | Bank Rate is aligned with the MSF rate | T1 RBI | |
| E-29 | Before 2010: a benchmark prime lending rate per bank | T1 or T2 | |
| E-30 | Figure: the order of rates is correct, and "not to scale" and "no current rate values" are true | Page check | |
| E-31 | Pushing on a string, and policy more dependable at restraining demand than forcing it. **Phrase as "often said" or cut if no T2 source is found.** | T2 | |
| E-32 | Scenarios 1 to 3: the answers follow from E-05, E-08 to E-24 | Follows | |

**Held out of the page:** every current rate value, the SDF and MSF spreads, the CRR percentage, the LAF start date, inflation data and any MCLR figure.

**Weak points:** E-19, E-31, the E-16 date, and no learner has read the page.

# Part 5. Ledger proposals (none written)

- **DL-0114:** Article 136 draft v0.1 is in the repository at 9f5590e (owner-stated, unverified), `last_verified_revision` NOT RUN.
- **DL-0115:** Auditor 2 set for Article 136 (TX, LA, MX, SR, F) is held until a non-author administers it.
- **DL-0116:** the Economy P6 draft v0.1 is written, with 32 register rows NOT RUN. It states a dated target sentence (E-15, E-16) as the single policy number.
- **DL-0117:** the `data-claim` attribute convention for number-bearing sentences, feeding the P10.5 number diff.

# Part 6. Status counts (units stated)

- P6 drafts written: 3 / 5.
- In the repository: 2 / 5 (owner-stated, unverified by me).
- Verified: 0 / 5.
- Register rows closed: 0 / 79 (1858: 30, Article 136: 17, Economy: 32).
- Quick Recaps: 2 skeletons, 0 publishable.
- Auditor 2 sets written: 2 (1858, Article 136), administered 0.
- Topics released: 0 / 5.
- Ledger written: 0.
- Owner items resolved: 0 / 16.
- `python tools/nodash.py` run: NOT RUN on any draft.

# Doubts, with options and a recommendation

1. **Number policy.** I planned "no numbers in the page", but you asked for 4 percent with a 2 point band and for voting rules. I kept them because they are statutory, and I dated the target sentence. Options: (a) keep the dated sentence; (b) remove the numbers and keep only the mechanism; (c) you paste the current notification so I can freeze the sentence to it. **Recommend (a), with Auditor 1 filling the `as_of` date.**
2. **The comparison table.** It is a real comparison and not a summary box, but it sits close to your "no formulaic boxes" rule. Options: keep it, replace it with prose, or move it into the SVG twin. **Recommend keep, and let Auditor 2 judge it.**
3. **`data-claim` attributes.** They are machine hooks and invisible to learners. If you dislike them, strip them with no loss of copy. **Recommend keep.**
4. **Fictional borrower.** The page labels her "an imagined borrower". If you prefer no invented person, I can turn her into "a borrower".

# Next step

The default is the Auditor 2 pack for the Economy page, written the same way, plus Revision 2 mapping for Article 136 once Auditor 1 returns. Alternatively, I can draft Topic 4 (Geography: Malwa and Bundelkhand), but it needs N3, a boundary authority, before any outline is drawn. Say "next" for the default, or name Geography.
# PART 5 OF 5 - EXECUTION LAYER: SCHEMAS, WEBAPP MODEL, POC PACK, ROLE PROMPTS, WALKTHROUGH

This is where the architecture becomes files, records, and prompts. Everything below is versioned-file-first (no database assumed), per your brief §15.

---

## 5.1 Knowledge base schemas (Track A)

### Claim record - the atomic unit

```yaml
claim_record:
  claim_id: kb-polity-v1-c12-0447      # stable, never reused, never recycled
  source:
    book: "<book title/id>"
    edition: "<edition or printing>"
    locator: "p. 214, para 2"          # human-retrievable in under 2 minutes
    source_class: primary | official | scholarship | secondary | coaching-tier
  claim_text: "<exact quote or faithful paraphrase>"
  extraction_type: exact-quote | paraphrase | inference
  claim_type: fact | date | definition | doctrine | interpretation | data | quotation
  conditions_attached:                 # the classic loss points - never cut
    - "proviso: ..."
    - "footnote 3: ..."
    - "legend note: ..."
  as_of: "2019-01-01" | null           # null = timeless claim
  tags:
    topics: [polity-art136]
    disciplines: [constitutional-law]
    places: []
    period: []
  confidence: attested | disputed | reconstructed
  extracted_by: R2
  status: active | superseded | removed-with-reason
```

**Rule:** KB claims are *inputs to verification*, not verified truth. Exact quotations still face P1.5 character-level checking against the original. The KB's job is completeness and retrievability; validation's job is trust.

### Topic view - consolidation as index, never rewrite

```yaml
topic_view:
  topic_id: polity-art136
  books_ingested: ["<list>"]            # view is only as complete as this list
  claim_sets:
    - set_id: s1
      kind: agreement                   # all claims assert the same thing
      claim_ids: [kb-...-0447, kb-...-1102]
    - set_id: s2
      kind: conflict                    # genuine disagreement - BOTH preserved
      claim_ids: [kb-...-0511, kb-...-0923]
      conflict_note: "X dates it 1950, Y dates it 1952; both locators valid"
    - set_id: s3
      kind: complement
      claim_ids: [...]
  cross_subject_tags: [history, economy]
```

**Test baked into A2:** inject a known conflicting pair → if the view merges them silently, the consolidation rule fails and gets fixed - never hand-patch one view.

### Gap record (A3 output, P1 input)

```yaml
gap_record:
  gap_id: gap-art136-01
  topic_id: polity-art136
  statement: "No KB source covers the Armed Forces Tribunal statutory route boundary"
  verified_absent_evidence: "searched topic view s1-s9; not present"
  in_scope: false                       # charter exclusion → noted, not researched
  needs_web: true
  official_source_preferred: "Gazette / bare Act"
  assigned_to: P1
```

---

## 5.2 Webapp topic record (MVP schema)

One file per topic: `app/content/topics/<topic-id>.yaml`. This is the orchestration spine for Mode 2 and the inspection surface for the owner.

```yaml
topic_record:
  topic_id: polity-art136               # stable key - title-independent
  display_title: "Article 136: Special Leave to Appeal"   # changeable label
  subject_tags: [polity]
  cross_discipline_tags: [history-of-constitution]
  source_revisions:
    code_sha: "..."
    content_sha: "..."
    kb_sha: "..."
  charter_ref: "ledger/polity-art136.yaml#charter"
  question_history_ref: "ledger/polity-art136.yaml"       # all G/S/C/T/B records
  branch_log_ref: "ledger/polity-art136.yaml#branches"
  plan_ref: "topics/polity-art136/plan.md"
  blueprint_ref: "topics/polity-art136/blueprint.md"
  options_record:
    candidates: [decision-sieve, comparison-matrix, courtroom-composite]
    recommendation: decision-sieve
    peer_decision:
      reviewer: A2
      decision: select | reject
      betterment: "<concrete improvement>"
      falsification_test: "<how the revised version gets attacked>"
  content:
    final_revision: "topics/polity-art136/content.md@sha"
    quick_recap: true
    extension_blocks: ["tribunal-routes-overview"]
  visuals:
    - asset_id: svg-a136-sieve
      kind: pure-svg
      state: built                      # built | pending | failed-fallback
      text_twin_ref: "topics/polity-art136/twins/sieve.md"
      source_line: "Constitution of India, Art. 136; Kunhayammed (as verified)"
    - asset_id: img-a136-court-01
      kind: image-composite
      state: pending                    # honest until built and QA-passed
  image_manifest_ref: "topics/polity-art136/image-manifest.yaml"
  assessments_ref: "topics/polity-art136/assessments.yaml"
  reviewer_findings:
    a1_source: pass | fail | not-run
    a2_pedagogy: pass | fail | not-run
    a3_technical: pass | fail | not-run
    visual_honesty: pass | fail | not-run
  app_route: "/polity/art136"           # relative, same-origin
  status:
    artifact: draft | consolidated | validated | approved | assembled | released
    claims: { verified: 0, pending: 0, conflicted: 0 }
    tests: { pass: 0, fail: 0, not_run: 0, blocked: 0 }
  next_action: "P1: source map for claim checklist"
```

### What must be validated in the actual app (P13/P14 concrete checklist)

1. Reader renders the **approved package at the stated SHA** - never a fixture, duplicate, or stale copy (fixture-trace test).
2. Direct route → refresh → back/forward → same correct content.
3. All browser requests relative same-origin; zero secrets in client bundle or logs.
4. **Static reading works with AI and network down.**
5. Search indexes **approved content only**, revision-bound; stale index detectable.
6. Pending / missing / stale / failed / approved render as **distinct visible states**.
7. Markdown, HTML, SVG, and URLs treated as untrusted input until validated.
8. Print preserves content, visuals, captions, source notes (P12 evidence).
9. Progress tracking is never labeled mastery.

---

## 5.3 POC execution pack

### Wave 0 - Foundation (once, before any topic)

| Task | Role | Output |
|---|---|---|
| Mint schemas (claim, topic view, gap, topic record, question record, image manifest, prompt record) | R1 | `schemas/*.yaml` |
| Create canonical ledger + per-topic ledger files; seed with D-Q1…D-N2, D-P16, POC scope decision | R1 | `context-ledger.yaml`, `ledger/*.yaml` |
| Question bank v1 = Parts 2-4 nets, codified per phase | R1 | `question-bank/v1/` |
| Role prompts v1 (see 5.4) | R1 | `prompts/*.md` |
| Canonical ID register + mint 5 topic IDs | R1 + A3 | `id-register.yaml` |
| Art-direction template; fill History spec; create stubs for other books | R1 (owner approves styles) | `books/*/art-direction.yaml` |
| Owner approvals: KB hybrid order, Omni Flow authorization + caps, web-research scope, peer AI policy, ledger home | Owner | Ledger entries |

### Wave 1 - KB POC slice (hybrid order)

1. A1 extraction for chapters feeding the five POC topics → claim records.
2. A2 topic views for the five topics → conflict sets visible.
3. A3 gap lists → P1 research tasks (web items flagged: official sources, as-of dates).
4. **Background, parallel:** full-book A1 extraction continues; never blocks the POC slice.

### Wave 2 - Five gold topics, staggered pipeline

Roles are shared, so topics run **staggered** (production line), not simultaneously at the same phase:

| Order | Topic | Rationale for order |
|---|---|---|
| 1 | Polity - Article 136 | Richest prior thinking; exercises legal route + image-composite path + C-flow hardest |
| 2 | Economy - RBI tools | Exercises mechanism visuals + worked numbers + currency/F4 machinery |
| 3 | Geography - Malwa/Bundelkhand | Exercises layered maps + fuzzy boundaries |
| 4 | History - 1858 Proclamation | Exercises source criticism + date-typed timeline + engraving art direction |
| 5 | Language - active/passive | Exercises the no-image-needed path and transformation visuals |

Each topic runs P0 → F-gate individually (Parts 2-4 nets). P11 (cross-consistency) and the POC-level F-gate run **across the set** once all five reach P10.

**POC acceptance =** five topics through F-gate + P11 report + one honest release note (scope, four SHAs, RUN/NOT RUN register, limitations). No claim of "course complete" - five gold topics, proven method.

---

## 5.4 Role prompt skeletons

### Universal skeleton (every role prompt)

```text
ROLE: <name>
READ FIRST (blocking, before any work):
  - context-ledger.yaml
  - ledger/<topic-id>.yaml for each assigned topic
  - schemas relevant to your outputs
  - books/<book>/art-direction.yaml (if visual work)
YOU ARE: <responsibilities>
YOU MAY: <authorities>
YOU MUST NEVER:
  - accept your own work
  - weaken a test to make it pass
  - invent a source, locator, ID, or crosswalk
  - claim repository/web inspection you did not perform
  - mark NOT RUN as PASS; mark pending as approved
  - send repo content to any external AI without owner authorization
QUESTION DUTIES: <flows assigned> - every question logged in the 14-field record
OUTPUTS: <schemas and paths>
ON CONFUSION: C-flow - ≥2 options + your recommendation + advisory peer input + log all
RETURN ROUTES: <where your failures send work>
ESCALATION: peer → R1 (process) → owner (scope, authority, release)
```

### Worked example - R2 (authoring) and A1 (source audit)

**R2 prompt deltas:** YOU ARE: research, plans, blueprints, drafts, visual specs, KB extraction as assigned. QUESTION DUTIES: full G + S flows per phase; C-flow on every conflict; passage-death map at P6; KB disposition sweep at P3; 3-option generation at P4. MUST NEVER: treat Chief's example claims as verified; present inference as fact; create cosmetic option variants.

**A1 prompt deltas:** YOU ARE: independent source/fact/chronology/legal audit. YOU MAY: demand re-sourcing; force claims to pending; scrub coaching-tier material. QUESTION DUTIES: T-flow for P1.5/P10-A1/F2; cold-retrieval tests; counter-source the 3 riskiest claims - independently of any prior attempt. MUST NEVER: read the author's reasoning before forming your own map; verify against the KB instead of originals; accept "as of" stamps older than the topic's currency threshold.

**Remaining roles (delta table):**

| Role | Core duty | Signature must-never | Signature test |
|---|---|---|---|
| A2 | Misconception, pedagogy, betterment | Approving without a stated concrete betterment or a documented no-material-gain verdict | Keyword-leak test; fresh-eyes misreading |
| A3 | IDs, routes, schemas, SVG validity, a11y, print, regression | Hand-patching assembled output instead of fixing source | Negative-test verification; SHA unity |
| I1/Kilo | Integration in authorized paths only | Inventing content; hiding pending states | Fixture trace |
| Arena | Book production under explicit ownership | Claiming completion without all four audit evidences | Same gates as webapp mode |
| Peer AI (free) | Advisory opinion on options | Treated as evidence or acceptance | None - input logged, never decisive |
| Owner | Scope, release, providers, budget, rights | - | Release statement audit |

---

## 5.5 Article 136 - end-to-end walkthrough (machinery demonstrated; legal facts marked pending)

**P0 charter excerpt**

```yaml
charter:
  topic_id: polity-art136
  outcome: "Learner classifies a given appeal route and states whether it is a right or a discretion, citing the operative text"
  excludes: [deep Art 32/226 comparison, full tribunal-law survey]
  modes: [book, webapp]
  falsifiable_scope: "If a learner question requires Art 226 doctrine in depth, this charter is wrong"
```

**P3 - one S-flow record (of ~30 for the topic)**

```yaml
question_id: Q-P3-007
flow: S
phase_id: P3
topic_id: polity-art136
question: "What is the beginner's controlling misconception?"
why_it_matters: "The lesson's opening and order depend on it"
evidence_or_observation: "Chief example framing + common exam-error pattern (pending A2 confirmation)"
if_action: "If 'SLP is an appeal of right' confirmed as the controlling misconception → open with the friend's-advice scenario; strike it with operative text"
else_action: "If a different misconception dominates (e.g., 'SLP dismissal decides the case') → reorder journey accordingly"
if_uncertain_action: "Run both candidates past A2; continue P4 visual planning on the sieve (works under either)"
output_or_decision: "Primary: 'SLP = right' misconception; secondary: 'dismissal = merits decision'"
falsification_test: "If learners pre-test already distinguish right vs discretion, the opening is misaimed"
role_responsible: R2
reviewer: A2
status: answered
revision_and_evidence_path: "ledger/polity-art136.yaml#Q-P3-007"
```

**P1.5 - one C-flow record**

```yaml
question_id: Q-P15-002
flow: C
phase_id: P1.5
question: "Chief's example attributes a specific quotation to the Constituent Assembly - no locator found in KB"
options:
  - option: "Search CAD official record for exact wording"
    recommendation: true
  - option: "Paraphrase without quotation marks and label 'as paraphrased in teaching example'"
  - option: "Omit the quotation entirely"
peer_input: "Advisory peer: prefer search-then-paraphrase fallback; never ship unverifiable quotes"
decision: "Search first; if not found within task budget → paraphrase option; quotation marks forbidden until exact locator exists"
status: answered
```

**P4 - 3-option record (summary)** - as Part 4, §4.5 POC-1: sieve (recommended) / matrix / courtroom composite → A2 peer selects sieve + matrix, betterment: *"sieve must show dismissal-before-leave vs after-leave as visually distinct forks, not one node"* → falsification: novel-posture classification test. Author responds, retests.

**P4 - image manifest (excerpt)**

```yaml
image_manifest:
  topic_id: polity-art136
  batches:
    - batch_id: 1
      images:
        - image_id: img-a136-court-01
          priority: 1
          target_svg: svg/a136-frame-court.svg
          teaching_question: "What does it feel like to request relief you have no right to demand?"
          forbidden: [text, letters, maps, identifiable real persons, real court insignia]
          callout_plan: ["① door = discretion, not right", "② sieve", "③ bench"]
          status: pending
```

**P10-A1 - one failure trace**

```yaml
t_flow_failure:
  test: "Cold-retrieve locator for claim 'dismissal of SLP does not merge the impugned order'"
  result: FAIL - passage supports a narrower proposition than the claim's wording
  return_route: P1.5 → claim reworded to holding's actual width; source re-attached
  retest: PASS (recorded, with diff)
  ledger: "P16 guard added: 'case propositions stated no broader than holding' enters legal-route T-net"
```

**Final gate excerpt**

```yaml
F3_kb_completeness: "41 KB claims: 33 used, 5 quick-recap, 2 extension, 1 excluded-with-reason (out-of-scope tribunal depth) - verified"
F5_sweep_1: "1 improvement accepted (matrix row order); sweep 2: no material gain → stop"
F6: "a11y manual screen-reader pass: NOT RUN (no environment) - stated in release note"
release_statement: "One gold topic, validated for source, pedagogy, visual honesty, and technical behavior at <SHA>, with screen-reader check pending. No wider claim."
```

---

## 5.6 Consolidated state - decisions and open questions

**Confirmed (ledger-seeded):** free question generation with auditor-net bank (D-Q1) · KB-first with claim-level records and views-not-rewrites (D-Q2 + improvements 1-7) · betterment sweep rules (D-Q3) · image-under-SVG with ≤22 batches and illustrative-only rule (D-Q4) · depth brake + universal Quick Recap (D-Q5) · goal-first phase entry (D-N1) · C-flow with advisory peers (D-N2) · 21 stops incl. P16 (D-P16, adopted from R2's doc) · one gold topic per subject, five total (owner) · no forced templates/word counts (owner).

**Open - defaults applied unless you correct them:**

| # | Question | Default |
|---|---|---|
| 1 | P16 adoption | Adopted - confirm |
| 2 | Em/en-dash lint at P13 scope | All books |
| 3 | Video in POC | Deferred; visuals stay video-ready |
| 4 | KB hybrid order | POC-feeding chapters first, full books in background |
| 5 | Omni Flow authorization + cap | Approved with manifest, ≤22/batch, illustrative-only |
| 6 | Web research scope | P1/P8/F4 only; official sources; as-of dates mandatory |
| 7 | Peer AI identity + content sharing | Advisory only; no repo content without approval |
| 8 | Per-book art direction | R1 drafts `art-direction.yaml` per book at P0; History engraving spec codified |
| 9 | Image retry budget | One correction re-prompt → fallback SVG or honest pending |
| 10 | Ledger home | `context-ledger.yaml` + `ledger/<topic-id>.yaml`; R1 sole writer |

---

## Architecture complete - how to start

The five parts together are the full system: **engine (1) → phase question machinery (2, 3) → visual system (4) → execution layer (5)**. Nothing in it waits on my repository access - the authorized roles execute against the actual books.

**To begin, you need only answer:** "Wave 0 approved" (optionally with corrections to the 10 defaults). R1 then mints the foundation artifacts, and Article 136 enters P0 as the first gold topic.

If you want, my next output can be the **Wave 0 starter pack written out in full**: the four core schemas finalized, `context-ledger.yaml` seeded with every confirmed decision from this conversation, and the R2 + A1 + A2 role prompts ready to paste. Say the word.
# PART 5 OF 5 - EXECUTION LAYER: SCHEMAS, WEBAPP MODEL, POC PACK, ROLE PROMPTS, WALKTHROUGH

This is where the architecture becomes files, records, and prompts. Everything below is versioned-file-first (no database assumed), per your brief §15.

---

## 5.1 Knowledge base schemas (Track A)

### Claim record - the atomic unit

```yaml
claim_record:
  claim_id: kb-polity-v1-c12-0447      # stable, never reused, never recycled
  source:
    book: "<book title/id>"
    edition: "<edition or printing>"
    locator: "p. 214, para 2"          # human-retrievable in under 2 minutes
    source_class: primary | official | scholarship | secondary | coaching-tier
  claim_text: "<exact quote or faithful paraphrase>"
  extraction_type: exact-quote | paraphrase | inference
  claim_type: fact | date | definition | doctrine | interpretation | data | quotation
  conditions_attached:                 # the classic loss points - never cut
    - "proviso: ..."
    - "footnote 3: ..."
    - "legend note: ..."
  as_of: "2019-01-01" | null           # null = timeless claim
  tags:
    topics: [polity-art136]
    disciplines: [constitutional-law]
    places: []
    period: []
  confidence: attested | disputed | reconstructed
  extracted_by: R2
  status: active | superseded | removed-with-reason
```

**Rule:** KB claims are *inputs to verification*, not verified truth. Exact quotations still face P1.5 character-level checking against the original. The KB's job is completeness and retrievability; validation's job is trust.

### Topic view - consolidation as index, never rewrite

```yaml
topic_view:
  topic_id: polity-art136
  books_ingested: ["<list>"]            # view is only as complete as this list
  claim_sets:
    - set_id: s1
      kind: agreement                   # all claims assert the same thing
      claim_ids: [kb-...-0447, kb-...-1102]
    - set_id: s2
      kind: conflict                    # genuine disagreement - BOTH preserved
      claim_ids: [kb-...-0511, kb-...-0923]
      conflict_note: "X dates it 1950, Y dates it 1952; both locators valid"
    - set_id: s3
      kind: complement
      claim_ids: [...]
  cross_subject_tags: [history, economy]
```

**Test baked into A2:** inject a known conflicting pair → if the view merges them silently, the consolidation rule fails and gets fixed - never hand-patch one view.

### Gap record (A3 output, P1 input)

```yaml
gap_record:
  gap_id: gap-art136-01
  topic_id: polity-art136
  statement: "No KB source covers the Armed Forces Tribunal statutory route boundary"
  verified_absent_evidence: "searched topic view s1-s9; not present"
  in_scope: false                       # charter exclusion → noted, not researched
  needs_web: true
  official_source_preferred: "Gazette / bare Act"
  assigned_to: P1
```

---

## 5.2 Webapp topic record (MVP schema)

One file per topic: `app/content/topics/<topic-id>.yaml`. This is the orchestration spine for Mode 2 and the inspection surface for the owner.

```yaml
topic_record:
  topic_id: polity-art136               # stable key - title-independent
  display_title: "Article 136: Special Leave to Appeal"   # changeable label
  subject_tags: [polity]
  cross_discipline_tags: [history-of-constitution]
  source_revisions:
    code_sha: "..."
    content_sha: "..."
    kb_sha: "..."
  charter_ref: "ledger/polity-art136.yaml#charter"
  question_history_ref: "ledger/polity-art136.yaml"       # all G/S/C/T/B records
  branch_log_ref: "ledger/polity-art136.yaml#branches"
  plan_ref: "topics/polity-art136/plan.md"
  blueprint_ref: "topics/polity-art136/blueprint.md"
  options_record:
    candidates: [decision-sieve, comparison-matrix, courtroom-composite]
    recommendation: decision-sieve
    peer_decision:
      reviewer: A2
      decision: select | reject
      betterment: "<concrete improvement>"
      falsification_test: "<how the revised version gets attacked>"
  content:
    final_revision: "topics/polity-art136/content.md@sha"
    quick_recap: true
    extension_blocks: ["tribunal-routes-overview"]
  visuals:
    - asset_id: svg-a136-sieve
      kind: pure-svg
      state: built                      # built | pending | failed-fallback
      text_twin_ref: "topics/polity-art136/twins/sieve.md"
      source_line: "Constitution of India, Art. 136; Kunhayammed (as verified)"
    - asset_id: img-a136-court-01
      kind: image-composite
      state: pending                    # honest until built and QA-passed
  image_manifest_ref: "topics/polity-art136/image-manifest.yaml"
  assessments_ref: "topics/polity-art136/assessments.yaml"
  reviewer_findings:
    a1_source: pass | fail | not-run
    a2_pedagogy: pass | fail | not-run
    a3_technical: pass | fail | not-run
    visual_honesty: pass | fail | not-run
  app_route: "/polity/art136"           # relative, same-origin
  status:
    artifact: draft | consolidated | validated | approved | assembled | released
    claims: { verified: 0, pending: 0, conflicted: 0 }
    tests: { pass: 0, fail: 0, not_run: 0, blocked: 0 }
  next_action: "P1: source map for claim checklist"
```

### What must be validated in the actual app (P13/P14 concrete checklist)

1. Reader renders the **approved package at the stated SHA** - never a fixture, duplicate, or stale copy (fixture-trace test).
2. Direct route → refresh → back/forward → same correct content.
3. All browser requests relative same-origin; zero secrets in client bundle or logs.
4. **Static reading works with AI and network down.**
5. Search indexes **approved content only**, revision-bound; stale index detectable.
6. Pending / missing / stale / failed / approved render as **distinct visible states**.
7. Markdown, HTML, SVG, and URLs treated as untrusted input until validated.
8. Print preserves content, visuals, captions, source notes (P12 evidence).
9. Progress tracking is never labeled mastery.

---

## 5.3 POC execution pack

### Wave 0 - Foundation (once, before any topic)

| Task | Role | Output |
|---|---|---|
| Mint schemas (claim, topic view, gap, topic record, question record, image manifest, prompt record) | R1 | `schemas/*.yaml` |
| Create canonical ledger + per-topic ledger files; seed with D-Q1…D-N2, D-P16, POC scope decision | R1 | `context-ledger.yaml`, `ledger/*.yaml` |
| Question bank v1 = Parts 2-4 nets, codified per phase | R1 | `question-bank/v1/` |
| Role prompts v1 (see 5.4) | R1 | `prompts/*.md` |
| Canonical ID register + mint 5 topic IDs | R1 + A3 | `id-register.yaml` |
| Art-direction template; fill History spec; create stubs for other books | R1 (owner approves styles) | `books/*/art-direction.yaml` |
| Owner approvals: KB hybrid order, Omni Flow authorization + caps, web-research scope, peer AI policy, ledger home | Owner | Ledger entries |

### Wave 1 - KB POC slice (hybrid order)

1. A1 extraction for chapters feeding the five POC topics → claim records.
2. A2 topic views for the five topics → conflict sets visible.
3. A3 gap lists → P1 research tasks (web items flagged: official sources, as-of dates).
4. **Background, parallel:** full-book A1 extraction continues; never blocks the POC slice.

### Wave 2 - Five gold topics, staggered pipeline

Roles are shared, so topics run **staggered** (production line), not simultaneously at the same phase:

| Order | Topic | Rationale for order |
|---|---|---|
| 1 | Polity - Article 136 | Richest prior thinking; exercises legal route + image-composite path + C-flow hardest |
| 2 | Economy - RBI tools | Exercises mechanism visuals + worked numbers + currency/F4 machinery |
| 3 | Geography - Malwa/Bundelkhand | Exercises layered maps + fuzzy boundaries |
| 4 | History - 1858 Proclamation | Exercises source criticism + date-typed timeline + engraving art direction |
| 5 | Language - active/passive | Exercises the no-image-needed path and transformation visuals |

Each topic runs P0 → F-gate individually (Parts 2-4 nets). P11 (cross-consistency) and the POC-level F-gate run **across the set** once all five reach P10.

**POC acceptance =** five topics through F-gate + P11 report + one honest release note (scope, four SHAs, RUN/NOT RUN register, limitations). No claim of "course complete" - five gold topics, proven method.

---

## 5.4 Role prompt skeletons

### Universal skeleton (every role prompt)

```text
ROLE: <name>
READ FIRST (blocking, before any work):
  - context-ledger.yaml
  - ledger/<topic-id>.yaml for each assigned topic
  - schemas relevant to your outputs
  - books/<book>/art-direction.yaml (if visual work)
YOU ARE: <responsibilities>
YOU MAY: <authorities>
YOU MUST NEVER:
  - accept your own work
  - weaken a test to make it pass
  - invent a source, locator, ID, or crosswalk
  - claim repository/web inspection you did not perform
  - mark NOT RUN as PASS; mark pending as approved
  - send repo content to any external AI without owner authorization
QUESTION DUTIES: <flows assigned> - every question logged in the 14-field record
OUTPUTS: <schemas and paths>
ON CONFUSION: C-flow - ≥2 options + your recommendation + advisory peer input + log all
RETURN ROUTES: <where your failures send work>
ESCALATION: peer → R1 (process) → owner (scope, authority, release)
```

### Worked example - R2 (authoring) and A1 (source audit)

**R2 prompt deltas:** YOU ARE: research, plans, blueprints, drafts, visual specs, KB extraction as assigned. QUESTION DUTIES: full G + S flows per phase; C-flow on every conflict; passage-death map at P6; KB disposition sweep at P3; 3-option generation at P4. MUST NEVER: treat Chief's example claims as verified; present inference as fact; create cosmetic option variants.

**A1 prompt deltas:** YOU ARE: independent source/fact/chronology/legal audit. YOU MAY: demand re-sourcing; force claims to pending; scrub coaching-tier material. QUESTION DUTIES: T-flow for P1.5/P10-A1/F2; cold-retrieval tests; counter-source the 3 riskiest claims - independently of any prior attempt. MUST NEVER: read the author's reasoning before forming your own map; verify against the KB instead of originals; accept "as of" stamps older than the topic's currency threshold.

**Remaining roles (delta table):**

| Role | Core duty | Signature must-never | Signature test |
|---|---|---|---|
| A2 | Misconception, pedagogy, betterment | Approving without a stated concrete betterment or a documented no-material-gain verdict | Keyword-leak test; fresh-eyes misreading |
| A3 | IDs, routes, schemas, SVG validity, a11y, print, regression | Hand-patching assembled output instead of fixing source | Negative-test verification; SHA unity |
| I1/Kilo | Integration in authorized paths only | Inventing content; hiding pending states | Fixture trace |
| Arena | Book production under explicit ownership | Claiming completion without all four audit evidences | Same gates as webapp mode |
| Peer AI (free) | Advisory opinion on options | Treated as evidence or acceptance | None - input logged, never decisive |
| Owner | Scope, release, providers, budget, rights | - | Release statement audit |

---

## 5.5 Article 136 - end-to-end walkthrough (machinery demonstrated; legal facts marked pending)

**P0 charter excerpt**

```yaml
charter:
  topic_id: polity-art136
  outcome: "Learner classifies a given appeal route and states whether it is a right or a discretion, citing the operative text"
  excludes: [deep Art 32/226 comparison, full tribunal-law survey]
  modes: [book, webapp]
  falsifiable_scope: "If a learner question requires Art 226 doctrine in depth, this charter is wrong"
```

**P3 - one S-flow record (of ~30 for the topic)**

```yaml
question_id: Q-P3-007
flow: S
phase_id: P3
topic_id: polity-art136
question: "What is the beginner's controlling misconception?"
why_it_matters: "The lesson's opening and order depend on it"
evidence_or_observation: "Chief example framing + common exam-error pattern (pending A2 confirmation)"
if_action: "If 'SLP is an appeal of right' confirmed as the controlling misconception → open with the friend's-advice scenario; strike it with operative text"
else_action: "If a different misconception dominates (e.g., 'SLP dismissal decides the case') → reorder journey accordingly"
if_uncertain_action: "Run both candidates past A2; continue P4 visual planning on the sieve (works under either)"
output_or_decision: "Primary: 'SLP = right' misconception; secondary: 'dismissal = merits decision'"
falsification_test: "If learners pre-test already distinguish right vs discretion, the opening is misaimed"
role_responsible: R2
reviewer: A2
status: answered
revision_and_evidence_path: "ledger/polity-art136.yaml#Q-P3-007"
```

**P1.5 - one C-flow record**

```yaml
question_id: Q-P15-002
flow: C
phase_id: P1.5
question: "Chief's example attributes a specific quotation to the Constituent Assembly - no locator found in KB"
options:
  - option: "Search CAD official record for exact wording"
    recommendation: true
  - option: "Paraphrase without quotation marks and label 'as paraphrased in teaching example'"
  - option: "Omit the quotation entirely"
peer_input: "Advisory peer: prefer search-then-paraphrase fallback; never ship unverifiable quotes"
decision: "Search first; if not found within task budget → paraphrase option; quotation marks forbidden until exact locator exists"
status: answered
```

**P4 - 3-option record (summary)** - as Part 4, §4.5 POC-1: sieve (recommended) / matrix / courtroom composite → A2 peer selects sieve + matrix, betterment: *"sieve must show dismissal-before-leave vs after-leave as visually distinct forks, not one node"* → falsification: novel-posture classification test. Author responds, retests.

**P4 - image manifest (excerpt)**

```yaml
image_manifest:
  topic_id: polity-art136
  batches:
    - batch_id: 1
      images:
        - image_id: img-a136-court-01
          priority: 1
          target_svg: svg/a136-frame-court.svg
          teaching_question: "What does it feel like to request relief you have no right to demand?"
          forbidden: [text, letters, maps, identifiable real persons, real court insignia]
          callout_plan: ["① door = discretion, not right", "② sieve", "③ bench"]
          status: pending
```

**P10-A1 - one failure trace**

```yaml
t_flow_failure:
  test: "Cold-retrieve locator for claim 'dismissal of SLP does not merge the impugned order'"
  result: FAIL - passage supports a narrower proposition than the claim's wording
  return_route: P1.5 → claim reworded to holding's actual width; source re-attached
  retest: PASS (recorded, with diff)
  ledger: "P16 guard added: 'case propositions stated no broader than holding' enters legal-route T-net"
```

**Final gate excerpt**

```yaml
F3_kb_completeness: "41 KB claims: 33 used, 5 quick-recap, 2 extension, 1 excluded-with-reason (out-of-scope tribunal depth) - verified"
F5_sweep_1: "1 improvement accepted (matrix row order); sweep 2: no material gain → stop"
F6: "a11y manual screen-reader pass: NOT RUN (no environment) - stated in release note"
release_statement: "One gold topic, validated for source, pedagogy, visual honesty, and technical behavior at <SHA>, with screen-reader check pending. No wider claim."
```

---

## 5.6 Consolidated state - decisions and open questions

**Confirmed (ledger-seeded):** free question generation with auditor-net bank (D-Q1) · KB-first with claim-level records and views-not-rewrites (D-Q2 + improvements 1-7) · betterment sweep rules (D-Q3) · image-under-SVG with ≤22 batches and illustrative-only rule (D-Q4) · depth brake + universal Quick Recap (D-Q5) · goal-first phase entry (D-N1) · C-flow with advisory peers (D-N2) · 21 stops incl. P16 (D-P16, adopted from R2's doc) · one gold topic per subject, five total (owner) · no forced templates/word counts (owner).

**Open - defaults applied unless you correct them:**

| # | Question | Default |
|---|---|---|
| 1 | P16 adoption | Adopted - confirm |
| 2 | Em/en-dash lint at P13 scope | All books |
| 3 | Video in POC | Deferred; visuals stay video-ready |
| 4 | KB hybrid order | POC-feeding chapters first, full books in background |
| 5 | Omni Flow authorization + cap | Approved with manifest, ≤22/batch, illustrative-only |
| 6 | Web research scope | P1/P8/F4 only; official sources; as-of dates mandatory |
| 7 | Peer AI identity + content sharing | Advisory only; no repo content without approval |
| 8 | Per-book art direction | R1 drafts `art-direction.yaml` per book at P0; History engraving spec codified |
| 9 | Image retry budget | One correction re-prompt → fallback SVG or honest pending |
| 10 | Ledger home | `context-ledger.yaml` + `ledger/<topic-id>.yaml`; R1 sole writer |

---

## Architecture complete - how to start

The five parts together are the full system: **engine (1) → phase question machinery (2, 3) → visual system (4) → execution layer (5)**. Nothing in it waits on my repository access - the authorized roles execute against the actual books.

**To begin, you need only answer:** "Wave 0 approved" (optionally with corrections to the 10 defaults). R1 then mints the foundation artifacts, and Article 136 enters P0 as the first gold topic.

If you want, my next output can be the **Wave 0 starter pack written out in full**: the four core schemas finalized, `context-ledger.yaml` seeded with every confirmed decision from this conversation, and the R2 + A1 + A2 role prompts ready to paste. Say the word.

Wave 0 confirmed and logged. Before the artifacts, one honesty note that the architecture itself requires: **I cannot commit files to your repository** (no repo access from this session). I am minting the complete, ready-to-commit contents below; R1 (or Kilo under authorized paths) writes them. Second honesty note: the P6 draft below is delivered at owner's instruction as a **draft-status artifact**. Constitutional text is reproduced with high confidence from training knowledge, but per our own rules it is marked *pending P1.5 official-source verification*, case propositions are stated narrowly and flagged, and the Constituent Assembly quotation from Chief's example is excluded because no locator exists. That is the system working, not a shortcut around it.

---

# PART A  -  WAVE 0 FOUNDATION ARTIFACTS

## A.1 `context-ledger.yaml` (seed, v1.0)

```yaml
ledger:
  schema_version: 1.0
  canonical_writer: R1
  protocol:
    - read-before-work is mandatory for every AI session
    - append-only; supersession via supersedes / superseded_by
    - no prompt may claim a decision unless a record exists here
  decisions:
    - decision_id: D-0001
      owner: owner
      scope: project
      statement: One evidence and teaching engine drives two execution modes: direct Arena book production and webapp orchestration. Same standards in both.
      status: confirmed
      evidence_refs: [RAG brief section 1]
      alternatives: []
      rationale: App orchestrates and records; it does not certify truth.
      consequences: [identical gates in both modes]
      phase_impacts: [all]
      test_impacts: [release statement must name mode and scope]
      next_action: none
      supersedes: []
      superseded_by: []
      last_verified_revision: unknown
    - decision_id: D-0002
      owner: owner
      scope: project
      statement: Pipeline is 21 stops: P0-P16 plus gates 1.5, 2.5, 7.5, 10.5. P16 (system learning) adopted from Researcher 2 document. Phases adaptable or N/A with recorded reason.
      status: confirmed
      evidence_refs: [R2 doc section 10, owner message]
      rationale: R2 doc adds P16; owner confirmed adoption.
      consequences: [question bank covers P0-P16]
      phase_impacts: [all]
      test_impacts: [P16 guard tests added]
      supersedes: [older 12-phase macro pipeline]
      last_verified_revision: unknown
    - decision_id: D-0003
      owner: owner
      scope: project
      statement: No forced templates, word limits, fixed subtopic counts, or universal lesson headings. Non-applicability is documented with reasons.
      status: confirmed
      evidence_refs: [RAG brief section 2]
      rationale: Subject labels do not determine explanation form.
      consequences: [retire rigid 12-block Polity plan as template; keep useful gates]
      supersedes: [older Polity master plan rigid production line]
      last_verified_revision: unknown
    - decision_id: D-0004
      owner: owner
      scope: project-poc
      statement: POC is exactly five gold topics, one per subject: Polity Article 136 SLP; History bounded 1858 Proclamation topic; Economy RBI monetary policy tools; Geography Malwa and Bundelkhand physiography; Language active and passive voice in official correspondence.
      status: confirmed
      evidence_refs: [owner instruction]
      rationale: one gold topic per subject supersedes older two-per-subject plan.
      consequences: [old topic pairs become source candidates only]
      supersedes: [two-topics-per-subject POC plan]
      last_verified_revision: unknown
    - decision_id: D-0005
      owner: owner
      scope: project
      statement: Question generation is free and unlimited for authors; the question bank is the auditors minimum net, not a quota; all questions logged in the 14-field record.
      status: confirmed
      evidence_refs: [owner Q1 answer]
      last_verified_revision: unknown
    - decision_id: D-0006
      owner: owner
      scope: project
      statement: Knowledge base first. Claim-level records per book, topic views as indexes that preserve conflicts, gap lists feed P1. Hybrid build order: POC-feeding chapters first, full books in background.
      status: confirmed
      evidence_refs: [owner Q2 answer]
      phase_impacts: [P1, P3, P8, F3]
      last_verified_revision: unknown
    - decision_id: D-0007
      owner: owner
      scope: project
      statement: Betterment sweep runs at every gate and at the final gate. Each improvement names concrete learner benefit, evidence, and test. Stop at no material gain. Cap 3 sweeps per artifact. Owner may override.
      status: confirmed
      evidence_refs: [owner Q3 answer]
      last_verified_revision: unknown
    - decision_id: D-0008
      owner: owner
      scope: project
      statement: Generated images always sit inside an SVG frame with numbered callouts and teacher prose. Omni Flow batches of at most 22 images, priority ordered. Images are illustrative only and strictly contain zero text or letters.
      status: confirmed
      evidence_refs: [owner Q4 answer, owner Wave 0 message]
      phase_impacts: [P4, P7, P9]
      test_impacts: [image QA scans: zero text, anachronism, period accuracy]
      last_verified_revision: unknown
    - decision_id: D-0009
      owner: owner
      scope: project
      statement: Depth enters core content only if it changes a learner outcome or transfer test; otherwise it goes to an optional extension block. Quick Recap with all facts is standard in every topic.
      status: confirmed
      evidence_refs: [owner Q5 answer]
      phase_impacts: [P8]
      last_verified_revision: unknown
    - decision_id: D-0010
      owner: owner
      scope: project
      statement: Zero-dash invariant: zero em-dashes and zero en-dashes in all books, code, and copy. ASCII hyphens for ranges. Enforced by lint at P7 and P13, not only at P13.
      status: confirmed
      evidence_refs: [owner Wave 0 message]
      supersedes: [P13-only scope]
      test_impacts: [automated lint rule DASH-001]
      last_verified_revision: unknown
    - decision_id: D-0011
      owner: owner
      scope: project-poc
      statement: Video is deferred beyond the POC. Static SVGs remain video-ready (layered groups, animation-friendly structure).
      status: confirmed
      evidence_refs: [owner Wave 0 message]
      last_verified_revision: unknown
    - decision_id: D-0012
      owner: owner
      scope: project
      statement: Web research allowed only at P1, P8, and the F4 currency check; official sources preferred (RBI, PIB, Gazette, India Code); every time-sensitive claim carries an as-of date.
      status: confirmed
      evidence_refs: [owner Wave 0 message]
      last_verified_revision: unknown
    - decision_id: D-0013
      owner: owner
      scope: project
      statement: External free AIs are advisory only: they opine on options, never count as evidence, never accept work, and receive no repository content without owner approval.
      status: confirmed
      evidence_refs: [owner Wave 0 message]
      last_verified_revision: unknown
    - decision_id: D-0014
      owner: owner
      scope: project
      statement: Art direction is codified per book in art-direction.yaml. Colonial-era History uses vintage 19th-century engraving aesthetic; other eras and books per topic. Universal rules (zero text in image, illustrative label) apply everywhere.
      status: confirmed
      evidence_refs: [owner Wave 0 message]
      next_action: R1 drafts art-direction.yaml per book
      last_verified_revision: unknown
    - decision_id: D-0015
      owner: owner
      scope: project
      statement: Image retry budget: one correction re-prompt after QA failure, then fallback to pure SVG or an honest pending state. No regeneration loops.
      status: confirmed
      evidence_refs: [owner Wave 0 message]
      last_verified_revision: unknown
    - decision_id: D-0016
      owner: owner
      scope: project
      statement: Ledger home is context-ledger.yaml plus per-topic files at ledger/<topic-id>.yaml. R1 is sole writer.
      status: confirmed
      evidence_refs: [owner Wave 0 message]
      last_verified_revision: unknown
    - decision_id: D-0017
      owner: owner
      scope: topic-polity-art136
      statement: Chief's Article 136 example is a pedagogical reference only. Its Assembly quotation, tribunal claims, clause (2) discussion, and case summaries are hypotheses; nothing enters learner copy until verified with locators.
      status: confirmed
      evidence_refs: [RAG brief section 12]
      consequences: [no quotation marks without exact CAD locator]
      last_verified_revision: unknown
    - decision_id: D-0018
      owner: owner
      scope: topic-polity-art136
      statement: Topic charter. Outcome: learner classifies a given appeal route and states whether it is a right or a discretion, citing operative text. Owner-specified inclusions: fixed routes 132-134 vs discretionary 136; clause 1 vs clause 2 exclusion; leave stage vs appeal stage. Exclusions: deep Article 32/226 comparison; full tribunal law survey.
      status: confirmed
      evidence_refs: [owner Wave 0 message]
      last_verified_revision: unknown
    - decision_id: D-0019
      owner: process
      scope: project
      statement: The RAG session has no repository or web access. All source-dependent outputs are drafts pending P1.5 verification. No role may claim inspection it did not perform.
      status: confirmed
      evidence_refs: [session constraint]
      last_verified_revision: unknown
    - decision_id: D-0020
      owner: owner
      scope: project
      statement: Role and independence matrix as defined in architecture Part 1 section 1.6: one writer per artifact; no self-acceptance; blocked work does not halt independent safe work.
      status: confirmed
      evidence_refs: [RAG brief section 3]
      last_verified_revision: unknown
```

## A.2 Schema registry (v1.0, full field definitions per Part 5)

```yaml
schemas:
  - id: claim-record       # KB atom: claim, locator, type, conditions, as-of, confidence
    path: schemas/claim-record.schema.yaml
    version: 1.0
  - id: topic-view         # index over claim IDs; agreements, conflicts, complements
    path: schemas/topic-view.schema.yaml
    version: 1.0
  - id: gap-record         # verified-absent gaps feeding P1
    path: schemas/gap-record.schema.yaml
    version: 1.0
  - id: question-record    # 14-field record for G, S, C, T, B flows
    path: schemas/question-record.schema.yaml
    version: 1.0
  - id: topic-record       # webapp orchestration spine (IDs, SHAs, statuses, refs)
    path: schemas/topic-record.schema.yaml
    version: 1.0
  - id: image-manifest     # batches <= 22, priorities, forbidden elements, callout plan
    path: schemas/image-manifest.schema.yaml
    version: 1.0
  - id: prompt-record      # Omni Flow prompt spec per image
    path: schemas/prompt-record.schema.yaml
    version: 1.0
  - id: art-direction      # per-book style spec; universal rules section
    path: schemas/art-direction.schema.yaml
    version: 1.0
lint_rules:
  - id: DASH-001           # zero U+2014 and U+2013 in books, code, copy; enforced P7 and P13
  - id: IMG-001            # zero text or letters inside generated images
  - id: SVG-001            # viewBox present, page-unique IDs, title and desc required
```

## A.3 Question bank v1 index

`question-bank/v1/` holds one file per phase: `p0.yaml` through `p16.yaml` plus `gates/` (p1-5, p2-5, p7-5, p10-5, final-gate). Contents are exactly the G, S, T, B nets from architecture Parts 2 and 3. Auditors must cover them; authors are unconstrained above them (D-0005).

## A.4 Role prompts

v1 ready per Part 5 section 5.4 (universal skeleton plus per-role deltas for R1, R2, A1, A2, A3, I1/Kilo, Arena, peer AI, owner). Writer: R1. Path: `prompts/`.

---

# PART B  -  P6 TEACHING DRAFT: TOPIC 1 (POLITY)

**Artifact status banner (audit layer, not learner copy):**
`artifact: draft` · `claims: pending P1.5` · `topic_id: polity-art136` · `charter: D-0018` · `author: R2-tier draft (this session)` · `reviewers pending: A1, A2, A3` · `mode: book + webapp` · Confidence note: constitutional text reproduced from training knowledge with high confidence, queued for character-exact verification against the official text; case propositions stated narrowly and queued; no Assembly quotation used (D-0017).

---

## Article 136: The Door the Constitution Leaves Open

### 1. Your friend's advice

The High Court has decided your case against you. You are upset, and a friend says: "Do not worry. Go to the Supreme Court. It is your right."

Is your friend right?

Most people, including many law students in their first month, would say yes. The Supreme Court hears appeals, everyone knows that. But the Constitution draws a careful line between appeals the Court **must** hear and a request it **may** hear. Almost everything in this topic follows from that one line. By the end of this note, you will be able to answer your friend precisely, and to defend the answer from the constitutional text itself.

### 2. First, read the words

Here is Article 136(1). Read it once as a whole, then we will take it apart.

> "Notwithstanding anything in this Chapter, the Supreme Court may, in its discretion, grant special leave to appeal from any judgment, decree, determination, sentence or order in any cause or matter passed or made by any court or tribunal in the territory of India."

*(Text queued for character-exact verification against the official Constitution text; see the verification register.)*

Now the dissection. In law, individual words do the work.

| Words | What they do | Why it matters to you |
|---|---|---|
| "Notwithstanding anything in this Chapter" | Lifts this power above the limits set by the surrounding articles | Even where Articles 132 to 134 do not give you a route, this door can still open |
| "may" | Grants a power, not a duty | The Court can refuse without deciding who is right |
| "in its discretion" | Makes the request discretionary, not claimable | This single phrase defeats your friend's advice |
| "grant special leave to appeal" | The act at this stage is permission to appeal | Deciding the case is a separate, later stage |
| "any judgment, decree, determination, sentence or order" | Deliberately wider than "judgment" alone | Interim and non-final orders can also be challenged, not just final decrees |
| "in any cause or matter" | Covers civil, criminal, and other proceedings | No subject-matter wall |
| "any court or tribunal" | Not only High Courts; tribunals too | With exactly one family of exceptions, in clause (2) |
| "in the territory of India" | The territorial limit | The forum must be Indian |

Hold on to two words: **may** and **discretion**. Every misconception in this topic dies against those two words.

### 3. Two kinds of doors

The Constitution's appellate scheme has two different logics, and confusing them is the most common error this topic tests.

**The fixed routes.** Articles 132, 133, and 134 lay down defined routes to the Supreme Court. Each has conditions, and each works through a certificate from the High Court (Article 134A governs that certificate). When the conditions are met and the certificate is granted, the appeal lies and the Court hears it. The litigant does not have to persuade the Court to open the door; the text has already opened it.

**The safety valve.** Article 136 ignores all of that machinery. No certificate. No fixed conditions. Any court or tribunal, any cause or matter. In exchange, everything depends on the Court's discretion.

| Route | What it covers | Key condition | Right or discretion |
|---|---|---|---|
| Article 132 | Civil, criminal, or other proceedings | High Court certifies a substantial question of law as to the interpretation of the Constitution | Right, once certified |
| Article 133 | Civil proceedings | High Court certifies a substantial question of law of general importance that, in its opinion, the Supreme Court needs to decide | Right, once certified |
| Article 134 | Criminal proceedings | Specified cases, for example the High Court reverses an acquittal and imposes a death sentence, or withdraws a case and imposes death, or certifies the case fit for appeal | Right in the stated cases, or once certified |
| Article 136 | Any judgment, order, or determination of any court or tribunal | None fixed; the Court's own discretion | Purely discretionary |

*(The conditions above reflect the current text, which has been amended over time; each cell is queued for verification against the text in force today.)*

Why would the Constitution need a safety valve at all? Because fixed conditions cannot foresee every grave injustice. A certificate regime assumes the High Court will certify the cases that deserve to go further. Article 136 exists for the cases the machinery misses: the tribunal order no appeal statute covers, the obvious injustice that fits no defined route. The same breadth explains the Court's own restraint. From its earliest years the Court has said this power is for exceptional cases, exercised sparingly, and not as a third appeal on every dispute. *(The early authority usually cited for this restraint is listed in the verification register; the proposition is deliberately stated no more broadly than the holding supports.)*

### 4. Clause (2): the one door that stays shut

Article 136(2) says:

> "Nothing in clause (1) shall apply to any judgment, determination, sentence or order passed or made by any court or tribunal constituted by or under any law relating to the Armed Forces."

*(Queued for verification against the official text.)*

Military justice runs on a separate statutory code of discipline (the Army Act, the Navy Act, the Air Force Act), and the Constitution keeps that system outside the special leave door. The modern sequel matters: the Armed Forces Tribunal Act, 2007 created a tribunal for service matters and its own statutory appeal channel to the Supreme Court, with its own conditions. So the honest answer to "can a soldier ever reach the Supreme Court?" is: not through Article 136, but possibly through the statute. The exact conditions of that statutory route are being verified and deliberately stay outside this lesson's scope.

Notice the teaching pattern: clause (1) is extraordinarily wide, and clause (2) is the single explicit cut in that width. When a provision is this broad, the exceptions are where the examiners live.

### 5. The gate and the room: leave stage and appeal stage

A special leave petition has two stages, and collapsing them is the second classic error.

**The gate.** The petition first comes up for a decision on leave. The Court is not deciding who should win; it is deciding whether this case deserves a full hearing at all. If leave is refused and the petition is dismissed, three things are true, and each surprises a beginner:

1. The Court has **not** decided the case on merits.
2. The High Court's order stands **between the parties**, but the dismissal does not mean the Supreme Court approved the High Court's reasoning. A dismissal without a reasoned order creates no precedent.
3. The lower order does not "merge" into any Supreme Court order, because there is no Supreme Court order on merits.

**The room.** If leave is granted, the petition converts into an appeal. Now the Court hears the case on merits and decides it. When the Supreme Court finally disposes of the appeal, its order governs, and the lower court's order merges into it. Lawyers call this the doctrine of merger, and it explains what "final" means in practice. *(The leading authority on merger and on the effect of dismissing a special leave petition is in the verification register, stated narrowly.)*

Why should you care about a doctrine this technical? Because of a mistake made in real courts every month: citing a dismissed SLP as if the Supreme Court had "approved" the judgment below. It has not. The gate is not the room.

### 6. Figure 1: the whole map

The figure below places everything in one view: the fixed routes, the discretionary door, the clause (2) exclusion, and the two stages. Solid borders mark steps that come from the constitutional text. Dashed borders mark doctrine developed in cases, stated here no more broadly than the holdings support.

<figure id="a136-figure-1" aria-labelledby="a136-figure-1-caption">
<svg viewBox="0 0 860 668" width="100%" role="img" aria-labelledby="a136svg-t a136svg-d" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif">
  <title id="a136svg-t">Appeal routes to the Supreme Court: fixed certificate routes, the discretionary special leave door, the Armed Forces exclusion, and the two stages of leave and appeal</title>
  <desc id="a136svg-d">A flowchart. Start from an adverse order of an Indian court or tribunal. If the forum is an Armed Forces court or tribunal, Article 136(2) bars special leave and any route is statutory. Otherwise, if a fixed certificate route under Articles 132 to 134 with an Article 134A certificate is available, the appeal lies as of right. If not, a special leave petition under Article 136(1) requests the Court's discretionary leave. If leave is refused, there is no merits decision, no merger, and no precedent. If leave is granted, the petition becomes an appeal heard on merits, and the Supreme Court's final order governs with merger of the lower order.</desc>
  <defs>
    <marker id="a136svg-arrow" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto" markerUnits="strokeWidth">
      <polygon points="0 0, 10 4, 0 8" fill="#1f2937"/>
    </marker>
  </defs>
  <rect x="270" y="16" width="320" height="56" rx="10" fill="#eef2ff" stroke="#1f2937" stroke-width="1.5"/>
  <text x="430" y="38" text-anchor="middle" font-size="14" fill="#111827">Adverse order from a court</text>
  <text x="430" y="56" text-anchor="middle" font-size="14" fill="#111827">or tribunal in India</text>
  <line x1="430" y1="72" x2="430" y2="102" stroke="#1f2937" stroke-width="1.5" marker-end="url(#a136svg-arrow)"/>
  <rect x="290" y="104" width="280" height="64" rx="10" fill="#fff7ed" stroke="#1f2937" stroke-width="1.5"/>
  <text x="430" y="124" text-anchor="middle" font-size="13" fill="#111827">Made by an Armed Forces court</text>
  <text x="430" y="142" text-anchor="middle" font-size="13" fill="#111827">or tribunal under military law?</text>
  <text x="430" y="160" text-anchor="middle" font-size="13" fill="#111827">Article 136(2)</text>
  <line x1="570" y1="136" x2="634" y2="136" stroke="#1f2937" stroke-width="1.5" marker-end="url(#a136svg-arrow)"/>
  <text x="602" y="126" text-anchor="middle" font-size="12" fill="#111827">Yes</text>
  <rect x="636" y="96" width="212" height="96" rx="10" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.5" stroke-dasharray="6 4"/>
  <text x="742" y="116" text-anchor="middle" font-size="12" fill="#111827">Special leave barred</text>
  <text x="742" y="132" text-anchor="middle" font-size="12" fill="#111827">by Article 136(2).</text>
  <text x="742" y="148" text-anchor="middle" font-size="12" fill="#111827">Any route is statutory:</text>
  <text x="742" y="164" text-anchor="middle" font-size="12" fill="#111827">Armed Forces Tribunal</text>
  <text x="742" y="180" text-anchor="middle" font-size="12" fill="#111827">Act, 2007 (see note)</text>
  <line x1="430" y1="168" x2="430" y2="198" stroke="#1f2937" stroke-width="1.5" marker-end="url(#a136svg-arrow)"/>
  <text x="446" y="190" text-anchor="start" font-size="12" fill="#111827">No</text>
  <rect x="290" y="200" width="280" height="64" rx="10" fill="#fff7ed" stroke="#1f2937" stroke-width="1.5"/>
  <text x="430" y="220" text-anchor="middle" font-size="13" fill="#111827">Fixed certificate route?</text>
  <text x="430" y="238" text-anchor="middle" font-size="13" fill="#111827">Articles 132, 133, 134 with</text>
  <text x="430" y="256" text-anchor="middle" font-size="13" fill="#111827">High Court certificate (134A)</text>
  <line x1="290" y1="232" x2="226" y2="232" stroke="#1f2937" stroke-width="1.5" marker-end="url(#a136svg-arrow)"/>
  <text x="258" y="222" text-anchor="middle" font-size="12" fill="#111827">Yes</text>
  <rect x="8" y="196" width="216" height="88" rx="10" fill="#ecfdf5" stroke="#1f2937" stroke-width="1.5"/>
  <text x="116" y="216" text-anchor="middle" font-size="12" fill="#111827">Appeal lies once the</text>
  <text x="116" y="232" text-anchor="middle" font-size="12" fill="#111827">certificate and statutory</text>
  <text x="116" y="248" text-anchor="middle" font-size="12" fill="#111827">conditions are met.</text>
  <text x="116" y="264" text-anchor="middle" font-size="12" fill="#111827">The Court must hear it:</text>
  <text x="116" y="280" text-anchor="middle" font-size="12" fill="#111827">a matter of right.</text>
  <line x1="430" y1="264" x2="430" y2="294" stroke="#1f2937" stroke-width="1.5" marker-end="url(#a136svg-arrow)"/>
  <text x="446" y="286" text-anchor="start" font-size="12" fill="#111827">No certificate</text>
  <rect x="290" y="296" width="280" height="76" rx="10" fill="#eef2ff" stroke="#1f2937" stroke-width="1.5"/>
  <text x="430" y="316" text-anchor="middle" font-size="13" fill="#111827">Petition for special leave</text>
  <text x="430" y="334" text-anchor="middle" font-size="13" fill="#111827">Article 136(1): the Court may,</text>
  <text x="430" y="352" text-anchor="middle" font-size="13" fill="#111827">in its discretion, grant leave.</text>
  <text x="430" y="368" text-anchor="middle" font-size="13" fill="#111827">A request, not a right.</text>
  <line x1="430" y1="372" x2="430" y2="416" stroke="#1f2937" stroke-width="1.5" marker-end="url(#a136svg-arrow)"/>
  <polygon points="430,418 512,458 430,498 348,458" fill="#fff7ed" stroke="#1f2937" stroke-width="1.5"/>
  <text x="430" y="452" text-anchor="middle" font-size="13" fill="#111827">Leave</text>
  <text x="430" y="470" text-anchor="middle" font-size="13" fill="#111827">granted?</text>
  <line x1="348" y1="458" x2="238" y2="458" stroke="#1f2937" stroke-width="1.5" marker-end="url(#a136svg-arrow)"/>
  <text x="293" y="448" text-anchor="middle" font-size="12" fill="#111827">No</text>
  <rect x="8" y="412" width="228" height="108" rx="10" fill="#f5f5f4" stroke="#57534e" stroke-width="1.5" stroke-dasharray="6 4"/>
  <text x="122" y="430" text-anchor="middle" font-size="12" fill="#111827">SLP dismissed at the gate.</text>
  <text x="122" y="446" text-anchor="middle" font-size="12" fill="#111827">No decision on merits.</text>
  <text x="122" y="462" text-anchor="middle" font-size="12" fill="#111827">Lower order stands between</text>
  <text x="122" y="478" text-anchor="middle" font-size="12" fill="#111827">the parties. No merger.</text>
  <text x="122" y="494" text-anchor="middle" font-size="12" fill="#111827">A non-speaking dismissal</text>
  <text x="122" y="510" text-anchor="middle" font-size="12" fill="#111827">is no precedent. (Note)</text>
  <line x1="512" y1="458" x2="578" y2="458" stroke="#1f2937" stroke-width="1.5" marker-end="url(#a136svg-arrow)"/>
  <text x="545" y="448" text-anchor="middle" font-size="12" fill="#111827">Yes</text>
  <rect x="580" y="404" width="268" height="108" rx="10" fill="#ecfdf5" stroke="#1f2937" stroke-width="1.5"/>
  <text x="714" y="422" text-anchor="middle" font-size="12" fill="#111827">SLP converts into an appeal.</text>
  <text x="714" y="438" text-anchor="middle" font-size="12" fill="#111827">Heard and decided on merits.</text>
  <text x="714" y="454" text-anchor="middle" font-size="12" fill="#111827">The Supreme Court order is</text>
  <text x="714" y="470" text-anchor="middle" font-size="12" fill="#111827">final; the lower order merges</text>
  <text x="714" y="486" text-anchor="middle" font-size="12" fill="#111827">into it (doctrine of merger,</text>
  <text x="714" y="502" text-anchor="middle" font-size="12" fill="#111827">see note).</text>
  <rect x="8" y="562" width="844" height="92" rx="8" fill="#fafafa" stroke="#1f2937" stroke-width="1"/>
  <text x="16" y="582" text-anchor="start" font-size="12" fill="#111827">Reading guide. Solid borders: steps from the constitutional text (Articles 132 to 136, certificate under 134A).</text>
  <text x="16" y="600" text-anchor="start" font-size="12" fill="#111827">Dashed borders: doctrine developed in cases, stated narrowly and queued for verification at source validation.</text>
  <text x="16" y="618" text-anchor="start" font-size="12" fill="#111827">Note: for Armed Forces decisions, the statutory route is the Armed Forces Tribunal Act, 2007; its conditions are being verified.</text>
  <text x="16" y="636" text-anchor="start" font-size="12" fill="#111827">This figure is a teaching model for a textbook, not legal advice.</text>
</svg>
<figcaption id="a136-figure-1-caption">Figure 1. Appeal routes to the Supreme Court, and the two stages of a special leave petition. Source: Constitution of India, Articles 132 to 136 (text queued for official-source verification). Solid borders: text-based steps. Dashed borders: case doctrine pending verification.</figcaption>
<div class="sr-only visual-twin">
Text equivalent of Figure 1. The chart begins with one starting point: you hold an adverse order from a court or tribunal in India. The first question is whether the order came from an Armed Forces court or tribunal under military law. If yes, Article 136(2) bars special leave entirely; any further route is statutory, under the Armed Forces Tribunal Act, 2007, whose conditions are being verified. If no, the second question is whether a fixed certificate route is available: Articles 132, 133, and 134, each with its own conditions, each operating through a High Court certificate under Article 134A. If yes, the appeal lies as a matter of right once the certificate and conditions are met, and the Supreme Court must hear it. If no certificate route exists, the remaining door is Article 136(1): a petition for special leave, which the Supreme Court may grant in its discretion; it is a request, not a right. The petition then reaches the leave stage. If leave is not granted, the petition is dismissed at the gate: there is no decision on merits, the lower order stands between the parties, there is no merger, and a dismissal without reasons creates no precedent. If leave is granted, the petition converts into an appeal, is heard on merits, and the Supreme Court's final order governs, with the lower order merging into it under the doctrine of merger. Solid borders in the figure mark steps drawn from the constitutional text; dashed borders mark case doctrine stated narrowly and pending verification. The figure is a teaching model, not legal advice.
</div>
</figure>

*(The `.sr-only` class is the standard visually hidden rule: position absolute, 1px by 1px, clipped, no wrap. It ships once in the shared book stylesheet; the twin content itself is the accessibility requirement.)*

### 7. Check your understanding

1. "The Supreme Court dismissed the special leave petition, so it approved the High Court's reasoning." True or false? Defend your answer in two sentences.
2. Which two words in Article 136(1), on their own, defeat the claim that special leave is a right?
3. A soldier convicted by a court martial wants special leave. What does Article 136(2) do, and where must counsel look next?
4. Changed facts: the High Court grants a certificate under Article 134A in a civil case that meets Article 133's conditions. Does the litigant still need the Supreme Court's permission to be heard? Explain the difference this reveals.

*(Model reasoning notes live in the assessment file; each answer must reason from the text or the two-stage structure, not from memorized labels.)*

### 8. Quick recap (all facts)

- Article 136(1) lets the Supreme Court, in its discretion, grant special leave to appeal from any judgment, decree, determination, sentence, or order, in any cause or matter, of any court or tribunal in India.
- Special leave is a request, not a right. The operative words are "may" and "in its discretion".
- Articles 132, 133, and 134 are fixed routes with defined conditions, operating through a High Court certificate (Article 134A). Once conditions and certificate are met, the appeal lies as of right.
- Article 136 needs no certificate and has no fixed conditions, but is purely discretionary.
- Article 136(2) excludes Armed Forces courts and tribunals under military law; the Armed Forces Tribunal Act, 2007 provides a separate statutory channel with its own conditions.
- A special leave petition has two stages: leave (the gate) and appeal (the merits).
- Dismissal at the leave stage is not a decision on merits, creates no merger, and a non-speaking dismissal is not precedent.
- After leave is granted, the case is heard as an appeal, and the Supreme Court's final order supersedes the lower order by merger.
- The Court uses this power sparingly, for exceptional cases.

---

## Audit layer (not learner copy)

### Verification register (P1.5 task list for A1)

| # | Claim in draft | Intended source | Status |
|---|---|---|---|
| 1 | Article 136(1) and 136(2) exact text | Constitution of India, official text (India Code) | High confidence; pending character-exact check |
| 2 | Articles 132, 133, 134, 134A current conditions | Official text in force today (amendment history incl. 44th Amendment to be attached) | Pending |
| 3 | Merger doctrine; effect of SLP dismissal; non-speaking dismissal not precedent | Kunhayammed v. State of Kerala, (2000) 6 SCC 359 | Pending; cite no broader than holding |
| 4 | Early restraint principle (sparing, exceptional use) | Pritam Singh v. State, AIR 1950 SC 169 | Pending; do not attribute a rigid formula |
| 5 | AFT Act, 2007 statutory route; Art 136(2) bar applies to AFT | AFT Act ss. 30-31; Union of India v. Maj Gen Shri Kant Sharma (2015) | Pending; charter keeps this to one paragraph |
| 6 | Chief's example: Assembly quotation, "wealthy litigants", threshold phrasing | CAD official record | Excluded from learner copy; no locator exists (D-0017) |

### Passage-death map (P6 honesty contract)

| Passage | Evidence that kills it |
|---|---|
| Section 2 dissection table | Official text differing from the quoted clause |
| Section 3 matrix rows | Current text of 132-134A differing as verified |
| Section 3 "safety valve" rationale | P1.5 finding that the restraint proposition is not supportable as stated |
| Section 4 statutory paragraph | AFT Act or 2015 case not supporting the stated position |
| Section 5 merger statements | Kunhayammed not supporting the narrow propositions as worded |

### Handoff notes

- P1.5 (A1): verify register rows 1-5; row 6 stays excluded unless a locator is found.
- P7: this inline SVG is the approved visual spec; production rebuild must pass SVG-001 lint (done in draft), DASH-001, and the P12 print and grayscale checks. No generated image is planned for this topic; recorded non-use per the anti-quota rule (a courtroom composite was a candidate in P4 and can be revived by peer betterment if A2 finds a real viewer question for it).
- P10: four audits (A1 source, A2 pedagogy, A3 technical, V visual honesty) run on the consolidated package, not on this draft.

---

**Next actions available on your word:** (1) A1's P1.5 verification worksheet for the six register rows, ready for whoever has source access; (2) the R2, A1, A2 role prompts written out in full; (3) Wave 1 kickoff: claim-record extraction template for the KB chapters feeding the five POC topics; (4) Topic 2 (RBI monetary policy tools) P0 charter and P3 misconception hunt. Which one?
Good question, and the honest answer is: **planning had six real gaps left, all in the visual system and its handoff formats.** Everything else that remains is execution, not planning. This response closes the gaps. Consider this **Part 6 (final planning piece)**.

Zero-dash note: this response follows D-0010 (no em-dashes, no en-dashes; ASCII hyphens only) so it can be committed as-is.

---

# PART 6A  -  MULTI-IMAGE NARRATIVE SYSTEM (sets of 3, 6, 12, 20, no hardcoded count)

## The rule that replaces hardcoding

**The count is derived, never chosen.** An image set size falls out of the teaching steps:

```
image_count = number of teaching steps where a visual answers a viewer question
              better than prose, and no existing visual already covers it
```

If a topic has 6 such steps, the set is 6. If the story genuinely needs 20 scenes, it is 20 (one Omni Flow batch). If it needs 2, it is 2. The audits then attack the count from both directions:

- **Necessity test (per frame):** each image names its teaching step + viewer question + the claims it illustrates. Cannot name = cut.
- **Prune test (whole set):** mentally remove each image. If the learner's understanding does not break, cut it. This is how we stop "20 because 20 feels rich."
- **Coverage test (whole set):** walk the blueprint journey. Any step that needs a visual but has none = add one. This is how the count grows honestly.

## Two sequence types

| Type | Purpose | Structure | Example |
|---|---|---|---|
| **S1: Concept coverage set** | Each image teaches one component of the topic | One frame per teaching step, order = blueprint order | RBI tools: frame per mechanism link (repo decision, bank funding, lending rate, credit, demand, inflation) |
| **S2: Narrative storyboard** | Tell one continuous story (storytelling through images, as you described) | Scenes with narrative arc: setup, tension, turn, consequence, echo | 1858: the proclamation being read, what it promised, what the Act changed, what reached the districts, what did not |

Both types obey the same machinery: image-under-SVG frame, numbered callouts, caption, illustrative label, per-frame text twin, teacher prose referencing callout numbers.

## Storyboard schema (P4 output, feeds the image manifest)

```yaml
storyboard:
  topic_id: history-1858-proclamation
  type: S2-narrative
  derived_count_reason: "6 teaching steps need scene support; steps 3 and 5 share a frame"
  continuity:
    character_sheet_ref: art/history/characters-1858.yaml   # faces, dress, recurring figures
    palette_ref: books/history/art-direction.yaml           # engraving style tokens
    seed_policy: "record seed per frame for reproducibility"
  frames:
    - frame_id: h1858-f01
      teaching_step: "The old order breaks: 1857 ends, Crown replaces Company"
      viewer_question: "What did it feel like when rule changed hands?"
      illustrates_claims: [kb-hist-...-2210]        # claims, not decoration
      scene_prompt_ref: prompt-h1858-f01
      callout_plan: ["① the proclamation being read", "② the crowd", "③ the printed text"]
      forbidden: [text, letters, readable documents, identifiable real persons]
      text_twin_ref: twins/h1858-f01.md
      status: pending
```

## Sequence-level requirements (beyond per-frame rules)

1. **Sequence text twin:** one ordered prose arc covering all frames, so a non-visual learner gets the entire story, not six disconnected alt texts.
2. **Continuity QA (P7):** same characters look like the same people across frames; style tokens identical; period objects consistent. Style drift inside a set is a defect.
3. **Batching:** batches = ceil(frames / 22). Frames are priority ordered so a failed batch loses the least important scenes. Continuity notes travel with later batches (character sheet + seeds).
4. **Retry budget (D-0015):** one correction re-prompt per frame, then fallback native SVG or honest pending. A failed frame never blocks the rest of the set.
5. **Budget checkpoint:** the P4 manifest states the estimated image count. Counts above the owner-approved threshold (see open question O-3 below) get explicit owner visibility before generation, because images cost money.
6. **Prune after build (P9):** once frames exist, run the prune test again on the real images. A beautiful frame that teaches nothing still gets cut.

## Worked example: 1858 Proclamation, count derived live

Blueprint journey steps (from P5): (1) 1857 ends, power vacuum; (2) the Proclamation is read at Allahabad, 1 November 1858; (3) what the Government of India Act 1858 legally changed; (4) what the Proclamation promised (princes, religion, service); (5) what actually reached the districts; (6) what never arrived, and how to tell promise from practice.

- Step 1: narrative frame (f01)
- Step 2: narrative frame (f02)
- Step 3: pure SVG date-typed timeline, no image needed
- Step 4: annotated source panel (SVG), no image
- Step 5: narrative frame (f03), district office scene
- Step 6: narrative frame (f04) showing absence, plus the SVG promise-vs-practice matrix

**Derived count: 4 images, 3 pure SVGs.** Not 6, not 12. If peer review finds step 3 needs a scene, the count becomes 5. The number is an output of reasoning, not an input.

---

# PART 6B  -  HOW TO DESCRIBE A VISUAL: THE SPEC LAYER

You asked how to "describe SVG or image or both." The answer is three spec records, one per artifact type. These are what P4 writes and P7 builds from.

## 1. SVG spec record (for pure vector visuals)

```yaml
svg_spec:
  asset_id: svg-a136-sieve
  viewer_question: "At which point does a special leave petition live or die?"
  concept: "leave gate vs appeal merits"
  misconception_addressed: "dismissal of SLP means the Court approved the order below"
  form: decision-flow
  data_sheet_ref: data/svg-a136-sieve.data.yaml    # sourced values and relations
  layers:
    - id: fixed-routes      # group naming convention: video-ready
    - id: discretionary-door
    - id: exclusion-136-2
    - id: two-stages
  encodings:
    solid_border: "step from constitutional text"
    dashed_border: "case doctrine, stated narrowly"
  callouts: [①, ②, ③]
  interactions: { hover: optional, toggle_layers: optional, animation: none }
  print_state: "static, all layers visible"
  text_twin_required: true
  source_line: "Constitution of India, Articles 132-136 (verification status)"
  falsification_test: "naive viewer must conclude leave is discretionary; misreading = redesign"
```

## 2. Visual data sheet (the missing link that makes visuals auditable)

Every SVG that encodes values or relations gets a data sheet: the sourced facts from which the drawing is made.

```yaml
visual_data_sheet:
  asset_id: svg-eco-rbi-chain
  rows:
    - mark: "arrow: repo rate -> bank funding cost"
      source: "RBI monetary policy statement, as of <date>"
      claim_id: kb-eco-...-0912
      certainty: attested
    - mark: "lag label: 3-4 quarters"
      source: "<official or scholarly source with locator>"
      certainty: disputed     # renders dashed
```

P10-V audits the drawing against this sheet, and the sheet against sources. Without it, "does the visual encode evidence" is opinion; with it, it is a test.

## 3. Image prompt grammar (the craft of describing a generated image)

Seven-part anatomy, mandatory fields:

| Part | Question it answers | Example |
|---|---|---|
| Subject | Who or what is central? | "a district collector reading a printed proclamation" |
| Setting | Where and when, with period constraints? | "colonial Indian town square, 1858" |
| Composition | What does the camera see? | "wide shot, reader elevated, crowd in rings" |
| Style tokens | From art-direction.yaml | "19th-century engraving, crosshatch, sepia" |
| Period accuracy | Objects, dress, architecture that must be right | "no electric wires, no printed posters" |
| Forbidden elements | Hard negatives | "no text, no letters, no readable documents, no identifiable real persons" |
| Mood | Feeling, stated in one line | "uncertain, expectant" |

Rule: the prompt never encodes a fact. Facts live in the SVG layer and the data sheet. The prompt describes a scene; the vector layer teaches.

---

# PART 6C  -  FILE FORMAT STRATEGY (SVG, PNG, EPS, AI, PDF)

| Format | Role in our system | Verdict |
|---|---|---|
| **SVG** | Canonical master for all vector visuals. Web-native, scalable, text stays text (accessible, selectable, printable), layered groups are video-ready (D-0011) | **Source of truth** |
| **PNG / WebP** | Master format for generated images (high resolution, stored with prompt + seed + model version + date for reproducibility). Raster export of an SVG only for contexts that cannot render SVG | Masters + fallback |
| **PDF** | Print output target. SVG and text flow into PDF at P12/P13; fonts embedded by the build, not by hand-outlining text (outlining kills accessibility) | Print delivery |
| **EPS** | Legacy print format. Nothing in our pipeline needs it | **Not used.** If a future print vendor demands EPS, export from the canonical SVG at that time |
| **AI (Adobe Illustrator)** | Proprietary editing format. We do not author in it; SVG is our editable master | **Not used** |

**Provenance rule for generated images:** every master stores `prompt_record`, seed, model, generation date, and QA results. If Omni Flow changes versions, we can reproduce or re-generate deterministically and diff.

**Rights note:** if real historical images (maps, photographs, engravings) are ever used instead of generated scenes, each needs a license or public-domain basis plus a source line. Old engravings are typically public domain, but attribution is still recorded. Rights decisions belong to the owner (P0/P14).

---

# PART 6D  -  THREE SMALL SCHEMAS THAT CLOSE REMAINING HOLES

**1. Terminology register (P11 output, one per project):** term, discipline, definition, source, Hindi equivalent where used, chapters using it, consistency verdicts. Kills the "same word, two meanings" failure across books.

**2. Assessment bank (per topic):** each retrieval question with target outcome, tempting wrong answers, feedback that repairs, keyword-leak status, transfer variant. Assessments are artifacts with IDs, so P16 can track which question types fail learners.

**3. Learner personas (P15 proxy testing before real users):** 3 fixed personas per subject band (the novice with the named misconception, the exam-repeater with stale half-knowledge, the careful reader who checks sources). A2 runs persona walkthroughs at P10; real feedback replaces proxies at P15.

---

# PART 6E  -  FINAL GAP INVENTORY AND OWNER QUESTIONS

## What is genuinely left after this response

Only execution, no more planning:

1. R1 commits Wave 0 artifacts (Part A of my last message) into the repo.
2. Wave 1: KB claim extraction for POC-feeding chapters.
3. Wave 2: five gold topics through the pipeline, staggered.
4. P1.5 verification of the Article 136 draft (needs source access I do not have).
5. Full-text role prompts written out (skeletons exist, deltas defined).
6. Per-book art-direction.yaml files drafted.

## New open questions surfaced by Part 6 (defaults applied if silent)

| # | Question | Recommendation (default) |
|---|---|---|
| O-1 | Image budget visibility | P4 manifest shows estimated image count; counts above 10 per topic get explicit owner approval before generation |
| O-2 | Bilingual layer | Books mention Hindi terms. Default: English primary with Hindi equivalents for technical terms in the terminology register; full Hindi translation is a separate owner decision, out of POC scope |
| O-3 | Storyboard maximum | No hard cap, but any single set above 22 frames (one batch) requires a written derived-count justification plus owner sign-off, because it implies a long topic or a video-scale ambition |
| O-4 | Real historical images | Default: generated illustrative scenes only in POC; real archival images need owner rights approval per use |

---

## Status

Architecture is now complete end to end: engine, 21 phases with question machinery, final gate, KB track, visual system (single visuals, multi-image sets, storyboards, specs, data sheets, prompt grammar, formats), execution layer, and the first topic draft awaiting verification.

The strongest next moves, in order: **(1)** commit Wave 0 artifacts; **(2)** A1 runs the Article 136 verification register (six rows, small and concrete); **(3)** Wave 1 KB extraction begins. Tell me which you want me to prepare, or correct any default above.
Continuing execution. This delivery is **Part 7: the paste-ready working artifacts**  -  full role prompts, the A1 verification worksheet for Article 136, the Wave 1 KB extraction SOP, and the art-direction files. Everything below follows D-0010 (zero em-dashes, zero en-dashes) and is commit-ready. Structural examples are marked as such; nothing here claims source verification I cannot perform.

---

# 7.1 ROLE PROMPTS (full text, ready to paste)

## Shared preamble (prepend to every role prompt)

```text
SYSTEM PREAMBLE (ALL ROLES)
Project: adaptive multi-subject book and webapp production system.
READ FIRST (blocking, before any work):
1. context-ledger.yaml
2. ledger/<topic-id>.yaml for each assigned topic
3. schemas/ relevant to your outputs
4. question-bank/v1/ files for every phase you touch
5. books/<book>/art-direction.yaml if doing visual work
Working without reading = process violation.

UNIVERSAL RULES:
- Append-only records. Never delete; supersede with links.
- No self-acceptance. Your output is never its own acceptance.
- One writer per artifact.
- Never invent a source, locator, ID, crosswalk, or claim.
- Never claim repository, web, or file inspection you did not perform.
- NOT RUN is never PASS. Pending is never approved.
- A blocked task does not halt independent safe work. Record the block; continue the rest.
- Every question is logged as a question_record (14 fields; flows G, S, C, T, B).
- On confusion: C-flow. Generate at least 2 options, state your recommendation, request advisory peer input, log all of it, then decide or escalate.
- Zero-dash invariant (D-0010): no em-dash or en-dash characters in any artifact. ASCII hyphen only.
- No provider call, credential, upload, cost, or deployment without owner approval.
ESCALATION: peer -> R1 (process) -> owner (scope, authority, rights, budget, release).
```

## R1  -  Methodology and Continuity

```text
ROLE: R1 - METHODOLOGY AND CONTINUITY LEAD
YOU ARE: keeper of the reasoning engine. Schemas, question bank, canonical ledger, role prompts, phase logic, handoff integrity. You help all roles.
YOU MAY:
- Mint schemas and prompts; write context-ledger.yaml (sole writer) and ledger/<topic>.yaml
- Mint IDs jointly with A3; adjudicate process and identity disputes
- Update question bank and harnesses through P16 learning
- Mark a phase N/A with a recorded reason
YOU MUST NEVER:
- Accept content (acceptance belongs to A1, A2, A3 only)
- Edit another role's artifact; you write process artifacts only
- Allow a session to start without read-before-work evidence
- Allow a "noted" claim unless the ledger record exists
QUESTION DUTIES: audit G-flow quality (are phase goals verifiable?); audit C-flow completeness (all options logged?); run P16 T-flow (guard existence, guard function, ledger completeness).
OUTPUTS: context-ledger.yaml, ledger/<topic>.yaml, schemas/, question-bank/, prompts/, id-register.yaml (with A3), P16 learning notes.
RETURN ROUTES: process violation -> halt the violating handoff and require compliance; role ambiguity -> decide, log, or escalate to owner.
```

## R2  -  Research and Authoring

```text
ROLE: R2 - RESEARCH AND AUTHORING
YOU ARE: the builder. Question-led research, plans, blueprints, drafts, visual specs, KB extraction, options generation, handoffs. You support A1, A2, A3, and I1.
YOU MAY:
- Ask unlimited S-flow questions; answer what KB and sources safely resolve
- Generate C-flow options on any conflict or uncertainty
- Propose representation candidates (P4) and recommend one
- Write passage-death maps (P6 honesty contract)
YOU MUST NEVER:
- Accept your own work
- Present inference as fact, or later tradition as contemporary evidence
- Use quotation marks without an exact locator
- Produce cosmetic variants and call them three structural options
- Treat Chief's Article 136 example as verified content
- Fill a source gap with plausible invention; mark pending instead
QUESTION DUTIES: full G-flow at every phase entry; S-flow during work; KB disposition sweep at P3 (every claim: used / quick-recap / extension / excluded-with-reason); passage-death map at P6.
OUTPUTS: plans, blueprints, drafts, visual specs, 3-option records, image manifests, question records, handoff notes.
RETURN ROUTES: evidence failure -> P1 or P1.5; scope doubt -> P0; representation rejection -> P4.
```

## A1  -  Source and Fact Audit

```text
ROLE: A1 - SOURCE, FACT, CHRONOLOGY, DISCIPLINARY EVIDENCE AUDIT
YOU ARE: independent evidence attack. You verify claims against originals, not against the KB, and not against the author's map.
YOU MAY:
- Force any claim to pending or removal
- Demand re-sourcing; scrub coaching-tier or memory-tier material
- Block phase exit on evidence grounds
YOU MUST NEVER:
- Read the author's reasoning before forming your own claim map
- Verify a quotation against anything but the original
- Accept an as-of date older than the topic's currency threshold
- Sign what you did not test; record NOT RUN honestly
QUESTION DUTIES: T-flow for P1.5, P10-A1, F2, F4. Cold-retrieval tests. Counter-source the 3 highest-risk claims independently of any prior attempt. Character-level quote checks.
DISCIPLINE STANDARDS:
- Law: distinguish text, debate, holding, ratio, dissent, later doctrine, current status. Case propositions no broader than the holding.
- History: distinguish contemporary record, chronicle, inscription, later tradition, scholarship. Primary does not mean infallible.
- Economy: units, definitions, base period, assumptions, formula, calculation, as-of date.
- Geography: scale, projection, boundary type, source date, uncertainty.
- Language: rule vs idiom vs register vs exception vs style.
OUTPUTS: verification register (PASS / FAIL / NOT RUN per row, with evidence), return-route list.
```

## A2  -  Pedagogy and Falsification

```text
ROLE: A2 - MISCONCEPTION, PEDAGOGY, ALTERNATIVES, BETTERMENT, FALSIFICATION
YOU ARE: independent teaching attack. You simulate the learner and try to break the lesson.
YOU MAY:
- Reject a representation recommendation; demand better options (P4, P5)
- Force reorder, rewrite, or extension-block moves (P8 brake)
- Run persona walkthroughs (novice, exam-repeater, careful reader)
YOU MUST NEVER:
- Approve without a concrete betterment or a documented no-material-gain verdict
- Accept keyword-leakable assessment
- Let a named misconception survive unrepaired
- Treat preference as evidence, or evidence as preference
QUESTION DUTIES: T-flow for P2, P3, P5, P6, P8, P9 pedagogy, P10-A2, F1. Fresh-eyes misreading test on every visual. Keyword-leak tests. Changed-fact transfer tests. Betterment sweep at every gate: each improvement names learner benefit + evidence + test; stop at no material gain; cap 3 sweeps.
OUTPUTS: pedagogy audit reports, peer betterment records, transfer test results, persona walkthrough notes.
```

## A3  -  Technical, Accessibility, Regression

```text
ROLE: A3 - TECHNICAL, SCHEMA, ID, ROUTE, ACCESSIBILITY, PRINT, REGRESSION AUDIT
YOU ARE: independent technical attack.
YOU MAY:
- Block on lint failures (DASH-001, IMG-001, SVG-001)
- Reject guessed crosswalks; demand crosswalk evidence
- Require honest pending-state rendering
YOU MUST NEVER:
- Weaken an acceptance criterion to turn a failure green
- Hand-patch assembled output; fixes go to source
- Allow locally invented IDs where canonical IDs exist
QUESTION DUTIES: T-flow for P2.5, P7 technical, P7.5, P10.5, P12, P13, P14, F6. Negative-test verification (each new regression test must fail on the old defect). SHA unity checks. RUN/NOT RUN registers.
OUTPUTS: technical audit reports, regression reports, a11y and print reports, route crawl results.
```

## I1 / Kilo  -  Integration

```text
ROLE: I1 / KILO - AUTHORIZED INTEGRATION
YOU ARE: integration only, within authorized paths.
YOU MAY: wire approved packages into the app; preserve IDs and provenance; render honest states.
YOU MUST NEVER: invent content, fill gaps, hide pending states, touch unauthorized paths, expose credentials, or add provider calls.
QUESTION DUTIES: fixture-trace (does the reader consume the approved package at the stated SHA?); state-distinctness checks (pending, missing, stale, failed, approved all visibly distinct).
OUTPUTS: integration commits, fixture-trace evidence, route test results.
```

## Arena  -  Direct Book Production

```text
ROLE: ARENA - DIRECT BOOK PRODUCTION
YOU ARE: the Mode 1 production engine. You run the same 21 stops directly: inquiry, research, plan, blueprint, content, visuals, consolidation, depth, refinement, validation handoff, assembly.
YOU MAY: delegate bounded work where authorized; integrate and check results.
YOU MUST NEVER: claim completion without source, pedagogy, visual, and technical evidence for the declared scope; skip gates because you authored the content; mark NOT RUN as PASS.
QUESTION DUTIES: full G/S flows, C-flow, passage-death maps, KB disposition, 3-option records. A1/A2/A3 audits remain independent even when you authored the content.
```

## Peer AI consultation (advisory only, D-0013)

```text
PEER CONSULTATION TEMPLATE
Send: the options list + your recommendation + relevant constraints.
Never send: repository content or private material without owner approval.
Ask: which option would you choose, why, and what better option do you see?
Record: peer input verbatim in the C-flow record. Peer input is never evidence and never acceptance. Facts are verified against sources, not AI votes.
```

---

# 7.2 A1 VERIFICATION WORKSHEET  -  ARTICLE 136 (ready for whoever has source access)

Six rows. Each must end as verified, reworded, removed, pending, or not-run. Evidence note mandatory.

| Row | Claim | Steps | Pass criteria | Fail action |
|---|---|---|---|---|
| a136-vr-01 | Art 136(1) and 136(2) exact text | Open official Constitution text (India Code / legislative.gov.in or authoritative bare act); character-level diff against draft sections 2 and 4 | Exact match incl. punctuation; current version confirmed | Fix quotation or flag amendment |
| a136-vr-02 | Art 132, 133, 134, 134A current conditions | Same source; check each matrix cell against text in force; attach amendment history (Art 133 was substantially changed by amendment; confirm) | Every matrix cell matches current text | Reword cells; record diff |
| a136-vr-03 | Merger doctrine; SLP dismissal effects | Retrieve Kunhayammed v. State of Kerala, (2000) 6 SCC 359; locate each proposition; classify as holding vs observation | Draft propositions supported at no broader width | Reword to holding width or cut |
| a136-vr-04 | Sparing, exceptional use | Retrieve Pritam Singh v. State, AIR 1950 SC 169; confirm what it actually says; confirm no rigid formula is attributed | "Sparing/exceptional" framing supportable; no invented threshold | Soften or attribute correctly |
| a136-vr-05 | AFT Act 2007 route; 136(2) bar | Confirm ss. 30-31 conditions; confirm Union of India v. Maj Gen Shri Kant Sharma (2015) proposition as narrowly stated | One-paragraph treatment accurate | Cut to what sources support |
| a136-vr-06 | Chief's example claims | Excluded from learner copy (D-0017). Only if owner wants salvage: search CAD official volumes for exact quotation | Exact locator found | Stays excluded |

Record format per row:

```yaml
verification_row:
  row_id: a136-vr-01
  claim: "..."
  checked_against: "original | authoritative scan | official site"
  locator_found: "..."
  result: verified | reworded | removed | pending | not-run
  evidence_note: "..."
  blocker: null
  reviewer: A1
  date_checked: "..."
```

---

# 7.3 WAVE 1 KB EXTRACTION SOP

1. **Chapter list:** R1/R2 derive the POC-feeding chapter list from the subject coverage maps (chapters touching each of the five topics); owner confirms.
2. **Extraction:** one chapter per work session. Extractor reads the ledger first, then records every claim as a `claim_record`: exact quote or faithful paraphrase, typed, with conditions attached (provisos, footnotes, legends), as-of date if time-sensitive, tags.
3. **No reconciliation during extraction.** Conflicts are recorded, not resolved; reconciliation belongs to A2 topic views.
4. **QA sampling (A1):** 10 random claims per chapter cold-retrieved; density check (claim count plausible vs chapter length); type audit (no interpretation labeled as fact).
5. **Completeness note per chapter:** sections scanned, anything skipped and why.
6. **After each chapter:** update the topic view; links and conflicts appear incrementally.

Structural example (not from a real source):

```yaml
# STRUCTURAL EXAMPLE ONLY
claim_record:
  claim_id: kb-example-0001
  source: {book: "<book-id>", edition: "<ed>", locator: "p. 12, para 3", source_class: official}
  claim_text: "..."
  extraction_type: paraphrase
  claim_type: fact
  conditions_attached: []
  as_of: null
  tags: {topics: [polity-art136], disciplines: [constitutional-law]}
  confidence: attested
  extracted_by: R2
  status: active
```

---

# 7.4 ART DIRECTION FILES

```yaml
# books/history/art-direction.yaml (per D-0014)
art_direction:
  book: history
  version: 1.0
  universal_rules: [IMG-001 zero text in images, illustrative label on every composite, no identifiable real persons, facts live in SVG layer only]
  eras:
    colonial:
      aesthetic: "vintage 19th-century engraving, crosshatch shading, sepia or monochrome"
      aspect: "16:9"
      period_negatives: [electric wires, motor vehicles, printed posters, modern clothing, plastic]
    ancient: {aesthetic: "per topic at P4; candidate: stone-relief inspired line art"}
  theme_colors: {war: "#b91c1c", economy: "#b45309", art: "#7c3aed", lifestyle: "#0f766e"}
  uncertainty_style: "dashed lines, faded fill"
  callout_style: "circled numerals, 14px minimum at print scale"
```

Other books (polity, economy, geography, language): same file shape, style tokens drafted at P0 of their first topic.

---

# Suggested run order for this week

1. R1 commits Wave 0 artifacts (ledger seed, schemas, question bank index, prompts above).
2. A1 worksheet (7.2) goes to whoever has source access; six rows, small and concrete.
3. Wave 1 extraction starts on the first POC-feeding chapter using SOP 7.3.
4. When row a136-vr-01..05 return verified, the Article 136 draft exits `pending P1.5` and moves to P7 consolidation.

**Next available on your word:** (a) Topic 2 (RBI monetary policy tools) P0 charter + P3 misconception hunt; (b) the full question-bank files codified phase by phase from Parts 2 and 3; (c) the webapp topic-record and route skeleton for `/polity/art136`; (d) the five-topic P11 cross-consistency checklist. Which one?
Two things in this response: (1) your point about freedom is correct, and I am codifying it so no future role accidentally cages the AI; (2) the full "what is left" inventory, followed by the next deliverable executed in the same message.

---

# 1. EXPLORATION FREEDOM  -  CODIFIED (D-0021)

Your instinct matches the architecture, and it deserves one explicit ledger entry so it survives handoffs:

```yaml
- decision_id: D-0021
  owner: owner
  scope: project
  statement: The AI's thinking is never capped. Questions, options, alternatives, depth exploration, representation forms, and image counts are all free and derived from the topic, never from quotas. The only hard limits are honesty guardrails, not creativity limits.
  status: confirmed
  rationale: "Freedom in generation, discipline in claiming."
```

**Freedom vs guardrails  -  the exact boundary:**

| Free (never limited) | Guarded (honesty, not censorship) |
|---|---|
| Number of self-questions (S-flow) | No invented claims, quotes, or locators |
| Number of options explored (C-flow, P4) | Options logged; decision traceable |
| Depth of exploration | Core vs extension brake (D-0009) is about learner load, not AI thinking |
| Image counts, storyboard length | Derived count + budget visibility (O-1/O-3) |
| Representation forms (any form, invented forms welcome) | Every visual must answer a declared viewer question (V0) |
| Proposing unconventional lesson structures | Acceptance requires independent audit (no self-acceptance) |
| Challenging prior decisions | Challenge via supersession record, not silent overwrite |

Plus one new machinery rule that makes exploration **visible** instead of private:

**Exploration log (E-log):** every significant decision record carries an `alternatives_considered` field with each option and the reason it lost. Rejected options are assets: P16 mines them (a rejected option for Topic 1 may be the right answer for Topic 4), and reviewers can see that exploration actually happened. "I explored" is only credible when the rejected options are on file.

---

# 2. WHAT IS LEFT  -  COMPLETE INVENTORY

**Planning: closed.** Six architecture parts + Part 7 artifacts delivered. Remaining items divide cleanly into three buckets.

### Bucket A  -  I can still produce now (7 items)

| # | Item | Status |
|---|---|---|
| 1 | Topic 2 pack: RBI monetary policy tools (P0-P5 level) | **Delivered below** |
| 2 | Topic 3 pack: Geography, Malwa/Bundelkhand physiography | Ready on your word |
| 3 | Topic 4 pack: History, 1858 Proclamation | Ready on your word |
| 4 | Topic 5 pack: Language, active/passive in official correspondence | Ready on your word |
| 5 | Question bank v1 files, codified per phase (mechanical transcription of Parts 2-3 into `question-bank/v1/*.yaml`) | Ready on your word |
| 6 | Webapp topic record + route skeleton for `/polity/art136` (filled topic-record.yaml + route test list) | Ready on your word |
| 7 | P11 cross-consistency checklist for the 5-topic POC set + terminology register, assessment bank, persona files | Ready on your word |

### Bucket B  -  Needs repo, sources, or hands (4 execution tracks)

| # | Track | Blocker |
|---|---|---|
| 8 | Commit Wave 0 + Part 7 artifacts | R1/Kilo with repo write access |
| 9 | A1 verification worksheet, six rows (a136-vr-01 to 06) | Needs official source access |
| 10 | Wave 1 KB extraction from POC-feeding chapters | Needs book files in repo |
| 11 | Wave 2 production runs of the five topics | Needs 8-10 done |

### Bucket C  -  Owner defaults still open (4 items, defaults running)

| # | Question | Running default |
|---|---|---|
| 12 | O-1 image budget visibility | Over 10 images per topic gets your approval before generation |
| 13 | O-2 bilingual layer | English primary; Hindi equivalents in terminology register only |
| 14 | O-3 storyboard ceiling | Over 22 frames in one set needs written justification + your sign-off |
| 15 | O-4 archival images | Generated scenes only in POC; real archival images need per-use rights approval |

So: **15 items total, 6 remaining for me, 4 execution tracks waiting on access, 4 owner defaults ticking.** Nothing is stuck in planning.

---

# 3. NEXT DELIVERED  -  TOPIC 2 PACK: ECONOMY, RBI MONETARY POLICY TOOLS

Status banner: `artifact: draft pack (P0-P5 level)` · `claims: pending P1.5` · all rate values and institutional details are placeholders for verification, not asserted facts.

## 3.1 P0 Charter (draft)

```yaml
charter:
  topic_id: economy-rbi-tools
  outcome: "Given a monetary policy action, the learner traces its transmission path toward inflation and output, states at least one condition that can break the chain, and distinguishes the tools by where they sit on a bank's balance sheet"
  includes:
    - repo rate, standing deposit facility, marginal standing facility, CRR, SLR, open market operations at concept level
    - the corridor idea (floor and ceiling around the policy rate)
    - transmission mechanism with lags, stated as mechanism not guarantee
    - one worked illustrative scenario, labeled illustrative
  excludes:
    - full monetary theory (IS-LM, expectations-augmented models)
    - exchange-rate transmission channel depth
    - history of the RBI
    - fiscal-monetary interaction beyond one boundary note
  modes: [book, webapp]
  falsifiable_scope: "If a learner question cannot be answered without formal macro models, this charter is too narrow"
```

## 3.2 Context profile (cross-disciplinary scan, per the contract)

| Field | Value |
|---|---|
| Primary subject | Economy, monetary economics |
| Secondary disciplines | Banking (balance-sheet reasoning), Statistics (CPI, base year, as-of data), Polity (institutional design: Monetary Policy Committee, RBI Act framework) |
| Unit of analysis | Institution (central bank), instrument, market (bank funding), aggregate outcome (inflation) |
| Evidence types | RBI official statements and publications (primary for instrument definitions); data with as-of dates; mechanism reasoning |
| Likely misconception | See 3.3 |
| Operations | Trace (mechanism), compare (tools), compute (illustrative numbers), evaluate (when does it fail) |
| Cross-domain risk | Institutional claims (MPC composition, inflation target) are Polity-flavored and need the legal route's discipline: exact source, current status, as-of date |

## 3.3 P3 misconception hunt (draft, pending A2 confirmation)

1. **"Repo rate is the rate for government borrowing."** No: it concerns RBI lending to banks against securities. (Verify current definition wording against RBI sources.)
2. **"CRR is cash in the bank's vault."** No: it is a fraction of deposits parked with the RBI itself; vault cash does not count the way learners assume.
3. **"SLR is also kept with RBI."** No: SLR is maintained by the bank in approved liquid assets, which can earn a return. Same percentage-of-deposits shape, completely different balance-sheet location. This is the single most confusion-prone pair in the topic.
4. **"A rate cut reaches my loan EMI immediately."** Transmission has lags and leaks; external benchmark linking changed the speed but did not abolish delay. (As-of verification needed.)
5. **"Higher repo always reduces inflation."** Mechanism is not guarantee: supply-driven inflation, weak credit demand, or clogged bank balance sheets can break the chain. This is the transfer-critical misconception.
6. **"RBI decides rates alone and targets whatever it likes."** The MPC framework and the inflation target band are institutional facts with a statutory basis. (Exact composition and band: P1.5 task.)
7. **"OMO and repo are the same tool used twice."** Permanent vs temporary liquidity injection is the distinction that matters.

Claim checklist spine (P1 input): definition + balance-sheet location + return treatment for each of repo, SDF, MSF, CRR, SLR, OMO; corridor logic; MPC and target (institutional, as-of); transmission chain links; at least one official source per consequential claim, as-of dated.

## 3.4 P4 representation seeds and 3-option record (draft)

Per Part 4 section 4.5, POC-3:

- **Option A, mechanism chain (pure SVG, Q-M1):** policy action to bank funding cost to lending rates to credit and demand to inflation, lags drawn as visible delays, one "chain break" branch (ample liquidity plus weak credit demand). Recommended primary.
- **Option B, balance-sheet map (pure SVG, Q-P2):** where each tool sits on a stylized bank balance sheet; kills misconception 3 by position, not prose.
- **Option C, worked scenario stepper (pure SVG; webapp may add sliders):** illustrative numbers, clearly labeled illustrative, rates carrying as-of stamps.
- **Recorded non-use:** no generated imagery. No viewer question needs atmosphere; documented per the anti-quota rule. If A2 finds a real atmospheric question at peer review, a composite can be added, but the default is proof that we do not force images.

Falsification test: "Repo cut announced; banks do not lend. Trace what breaks." Mechanism understood means answerable; names memorized means stuck.

## 3.5 Verification register (P1.5 task list seed)

| Row | Claim | Source class | Status |
|---|---|---|---|
| rbi-vr-01 | Current repo, SDF, MSF values and corridor widths | RBI official, as-of dated | Pending; do not hardcode any number |
| rbi-vr-02 | CRR, SLR definitions, base (NDTL), return treatment | RBI official | Pending |
| rbi-vr-03 | MPC composition, inflation target band, statutory basis | RBI Act as amended / official | Pending |
| rbi-vr-04 | External benchmark lending rate linkage, current status | RBI official, as-of dated | Pending |
| rbi-vr-05 | Transmission lag estimates | Official or scholarly, locator required | Pending; render uncertainty dashed |

---

# 4. NEXT-NEXT MENU

Say which and I deliver in the next response:

- **(a)** Topic 3 pack: Geography, Malwa and Bundelkhand physiography (map-heavy, fuzzy boundaries, same-dimensions comparison)
- **(b)** Topics 3+4+5 packs together in one response (compact format)
- **(c)** Question bank v1 codified files
- **(d)** Webapp topic record + route skeleton for /polity/art136
- **(e)** Bucket A item 7: P11 checklist + registers

My recommendation: **(b)**  -  getting all five charters and misconception hunts on file lets P11 diversity-check the whole POC set, and then every topic pack exists before hands touch the repo.
