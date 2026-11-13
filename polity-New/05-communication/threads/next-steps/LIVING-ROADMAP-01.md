# Living Swarm Roadmap and Backlog (What To Do Further)
**Repository:** `sindhusinha10-cmyk/mp`
**Execution Branch:** `arena/861081c9-mp`
**Current Phase:** Phase 1 (Swarm Architecture, Multi-Subject Isolation & Auditor 2 Co-Planning)
**Punctuation Rule:** Strict Zero-Dash Invariant (0 em-dashes, 0 en-dashes).

---

## 1. Living Multi-Stage Progress Kanban

| Task / Deliverable | Owner | Active Branch | Status | Next Trigger |
|---|---|---|---|---|
| Standardized 8-Pillar Directory Tree Setup | Chief Antigravity | `arena/861081c9-mp` | **COMPLETED** (84 dirs initialized with temp/ folders) | Done |
| Master Swarm Orchestration Spec | Chief Antigravity | `arena/861081c9-mp` | **COMPLETED** (`00-specs/...`) | Done |
| Acceptance Criteria Master Register (AC-1 to AC-7) | Chief Antigravity & Auditor 2 | `arena/861081c9-mp` | **COMPLETED** (`00-specs/...`) | Done |
| Master 10-Part Blueprint Inventory (64 Sub-topics) | Chief Antigravity | `arena/861081c9-mp` | **COMPLETED** (`01-blueprints/master-inventory.json`) | Done |
| Auditor 2 Orchestrator Planning Dispatch | Chief Antigravity | `arena/861081c9-mp` | **DISPATCHED** (`05-communication/threads/chief-to-auditor2/`) | Awaiting Auditor 2 Plan |
| Auditor 2 Swarm Orchestration Plan | Auditor 2 | `arena/861081c9-mp` | **IN PROGRESS** | Auditor 2 writes plan |
| Kilo Blueprint Review (Parts 1 and 2) | Kilo | Roaming (`arena/861081c9-mp`) | **QUEUED** | Triggers upon Auditor 2 spec |
| Master Swarm Orchestration WebApp Deployment | Chief Antigravity | `arena/861081c9-mp` | **IN PROGRESS** (port 8092 preview) | Ready to integrate Auditor 2 UI specs |
| User Interactive Blueprint Approval | User | Browser Studio | **ONGOING** | User clicks Approve / Revision |
| Production HTML Authoring (Chapters 01A to 29) | Implementors (Cline / Kilo) | `arena/861081c9-mp` | **LOCKED** | Unlocks upon 100/100 audit & user sign-off |

---

## 2. Immediate Next Steps Queue

1. **Step 1:** Auditor 2 analyzes the 4 core problems (Multi-AI UI layout, Git branch backend state, parallel part consolidation, and temp folder hygiene) and submits `AUDITOR2-SWARM-ORCHESTRATION-PLAN-01.md`.
2. **Step 2:** Chief Antigravity updates the Master Orchestrator WebApp incorporating Auditor 2 structural feedback and 1-click prompt dispatch desks.
3. **Step 3:** Dispatch task packet to Kilo to review blueprints for Part 1 (01A, 01B, 01C) and Part 2 (02, 03A, 03B, 03C, 05).
4. **Step 4:** Auditor 2 audits Kilo's review against AC-1 to AC-7.
5. **Step 5:** Present ratified blueprints in the webapp for user review and approval.

## 3. Reconciled Orchestrator WebApp status

The original rows above record the earlier launch plan. Current code inspection on `arena/fee670f7-mp` confirms that `orchestrator/MASTER-ORCHESTRATOR.html` is a single-column prototype with 34 chapter records, 64 subtopic records, localStorage, a prompt copy action, and JSON export. It is not yet the specified three-pane app, has no backend API, and has no durable multi-agent thread model. Do not describe a port 8092 deployment as currently verified without a live check.

A versioned app planning bundle is now maintained outside the subject content tree:

- `orchestrator/docs/architecture/WORKSPACE-AND-FOLDER-ARCHITECTURE-01.md`
- `orchestrator/docs/specs/ORCHESTRATOR-WEBAPP-SPEC-01.md`
- `orchestrator/docs/specs/ORCHESTRATOR-WEBAPP-AC-01.md`
- `orchestrator/docs/plans/ORCHESTRATOR-WEBAPP-GSD-PLAN-01.md`
- `orchestrator/docs/communications/THREAD-INDEX.md`

Auditor 2 already has `AUDITOR2-SWARM-ORCHESTRATION-PLAN-01.md` and `AUDITOR2-WEBAPP-STATE-REVIEW-02.md`. A new source-evidence review packet is prepared at `orchestrator/docs/communications/threads/chief-to-auditor2/AUDITOR2-WEBAPP-IMPLEMENTATION-REVIEW-02.md`. Auditor 1 and Kilo have separate copy-ready review requests in the same communications folder. These requests have not been sent by this session.

**Immediate next action:** copy and dispatch the reviewer packets, receive each response on its named return path, record branch and commit metadata, then reconcile findings before selecting the first app implementation slice. No reviewer report or user decision is implied by the prepared packets.

## 4. Polity blueprint coverage requirements

The blueprint coverage specification, measurable acceptance criteria and execution contract are now in:

- `polity-New/00-specs/POLITY-BLUEPRINT-COVERAGE-SPEC-01.md`
- `polity-New/00-specs/POLITY-BLUEPRINT-COVERAGE-AC-01.md`
- `polity-New/00-specs/POLITY-BLUEPRINT-COVERAGE-EXECUTION-01.md`

They require source-level reconciliation of the prior book and selected uploaded references, a master blueprint for every inventory chapter, an atomic blueprint for every subtopic, independent review and explicit blocker tracking. Part 2 includes chapter 05. The primary uploaded book has not yet been identified, so collection-level source coverage is blocked until the selection is recorded. The handoff in the execution contract is prepared, not dispatched.

## 5. Blueprint implementation: initial 01A slice

`polity-New/01-blueprints/BLUEPRINT-COVERAGE-MANIFEST-01.json` records all 34 chapter IDs and 64 subtopic IDs against the frozen inventory. It is a path and progress manifest, not proof of coverage or a validator.

`polity-New/01-blueprints/parts/part-01-constitutional-history/01A-chapter-blueprint.md` and the two 01A atomic files are partial working drafts. The source register, old-book coverage map, findings and blockers are in `polity-New/02-research-and-data/statutory-acts/CHAPTER-01A-SOURCE-AND-COVERAGE-01.md`. The opened Laxmikanth reference supports only a limited portion of the chapter; the prior book and inherited research remain leads. The 1717 atomic draft and complete factual answers remain blocked.

## 6. Blueprint implementation: 01B and prior chapter plan index

The 01B chapter master and its three atomic files now exist as working drafts in `polity-New/01-blueprints/parts/part-01-constitutional-history/`. The 01B.2 and 01B.3 drafts contain sourced secondary-reference summaries, visual plans and practice answers. 01B.1 remains blocked on primary sources. Their source and coverage ledger is `polity-New/02-research-and-data/statutory-acts/CHAPTER-01B-SOURCE-AND-COVERAGE-01.md`.

`polity-New/01-blueprints/CHAPTER-BLUEPRINT-REFERENCE-INDEX-01.md` connects all 34 inventory chapters and 64 subtopics to the earlier 42 chapter-level planning aids in `polity/work/IMPLEMENTOR-1-42-CHAPTER-BLUEPRINTS/`. The earlier aids are not completed source audits, atomic blueprints or reviewed answers.

## 7. Blueprint implementation: 01C and platform proposal assessment

A 01C master and its three atomic drafts now exist in `polity-New/01-blueprints/parts/part-01-constitutional-history/`. Their secondary-source register, old-book section-level mapping and unresolved gaps are in `polity-New/02-research-and-data/statutory-acts/CHAPTER-01C-SOURCE-AND-COVERAGE-01.md`. The earlier book contains movement, MP, tribal-area, exercise and visual material that still needs detailed reconciliation. No chapter or atomic blueprint has passed all coverage criteria.

The Chief working assessment of the proposed platform architectures is `orchestrator/docs/architecture/PLATFORM-SUGGESTIONS-ASSESSMENT-01.md`. It recommends adapting evidence catalogs and safer coordination to the existing architecture, not copying or moving the Polity book. It is not an Auditor report.

The 01A, 01B and 01C gaps, source-selection dependency, missing primary evidence and criteria conflict need resolution. Auditor 1 disposition and independent review have not been received. A review packet for 01A and 01B was prepared but not dispatched; no 01C reviewer request is implied. Do not count working drafts, prior plans or the manifest as passed blueprints.

## 8. Blueprint implementation: 02 and 03A

Chapter masters and atomic drafts for 02 and 03A are in `polity-New/01-blueprints/parts/part-02-constituent-assembly/`. Their evidence and initial old-book mappings are `polity-New/02-research-and-data/cad-debates/CHAPTER-02-SOURCE-AND-COVERAGE-01.md` and `CHAPTER-03A-SOURCE-AND-COVERAGE-01.md`. The 03A.2 debate draft is blocked until official Assembly proceedings are opened. The 02 ledger records an apparent signing-date conflict in the opened secondary reference; do not silently resolve it.

A content review packet is prepared at `orchestrator/docs/communications/threads/chief-to-auditor1/POLITY-02-03A-CONTENT-REVIEW-01.md`; it has not been sent and no review has been received.

## 9. Blueprint implementation: 03B

A 03B master and 03B.1 working draft now exist in `polity-New/01-blueprints/parts/part-02-constituent-assembly/`. The source and old-book coverage ledger is `polity-New/02-research-and-data/cad-debates/CHAPTER-03B-SOURCE-AND-COVERAGE-01.md`. The original statement attributed to Churchill and primary Assembly records have not been opened, so the historical critique and any definitive response remain unverified.

At this snapshot, 28 chapter masters and 51 atomic blueprints remain unstarted. None of the working drafts has passed all acceptance criteria. Continue unrelated unblocked work without an approval pause.

## 10. One-chapter pilot and portable skills

`polity-New/00-specs/ONE-CHAPTER-RESEARCH-TO-VALIDATION-OPERATING-MODEL-01.md` combines concept-level source mapping, three competing teaching approaches, independent selection, production and comprehension testing. `polity-New/04-analysis-and-audits/ONE-CHAPTER-GAP-ANALYSIS-AND-VERSION-DECISION-01.md` documents inspected StudyForge pages and specific gaps. The 01A pilot under `polity-New/02-research-and-data/pilot-01A/` has actual source access records and a partial machine-readable crosswalk; its 01A.1 draft and three author-generated approaches are under `polity-New/01-blueprints/parts/part-01-constitutional-history/pilot-01A/`. No independent selection, factual disposition or comprehension result is implied. Complete 01A.2 and all mapped chapter units next; do not pretend 01A is finished.

Six shared instruction skills live in `.agents/skills/` using the portable skill layout. The Cline and Kilo documentation describes that location, but tool discovery has not been tested in either app; iCline behavior is not established. They are instructions, not MCP servers or automatically executed agents. Handoffs in `01A-PILOT-COPY-READY-HANDOFFS-01.md` are prepared, not dispatched.

## 11. User-shared vision and proposal record

The user's goals, concerns, three AI proposals and architect report are recorded in `polity-New/05-communication/threads/next-steps/USER-SHARED-VISION-AND-PROPOSALS-01.md`. It distinguishes the user's actual direction from example claims and unverified review reports. Consult it alongside the operating model when researching, designing, implementing and validating the next chapter.
