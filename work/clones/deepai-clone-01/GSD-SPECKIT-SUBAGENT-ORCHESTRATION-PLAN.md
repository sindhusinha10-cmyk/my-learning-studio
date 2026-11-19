# GSD + SpecKit Subagent Orchestration Plan (H17-H20 lane)

- Prepared by: Glyph Cluster session (user-requested deployment), branch `work/deepai-3-3a-staging-h20-builder`
- Date context: 2026-04-19 (session-local)
- Method mapping: **GSD** = `.planning/` phases, discuss/plan/execute/verify discipline; **SpecKit** = topic specs, claim-evidence ledgers, AC/test contracts (`history/speckit/`, `book/audit/TOPIC-SPECKIT-AND-ACCEPTANCE-CONTRACT-FRAMEWORK-01.md`, `tools/verify_topic_acceptance.py` where applicable); **BMAD** = not a documented local framework in this repo, interpreted as Break down -> Model/Map evidence -> Analyze gaps -> Design/Deliver in bounded phases.
- Constraints: app-owned child delegation only (no simulated independent workers/reviews), max 2 active DeepAI child tasks observed, disjoint output paths per task, zero em/en dashes in new prose, no invented source inspection, one writer per shared artifact.

## Phase 0: Intake and Capability Check (completed)

- Checked `mcp__deepai-code__orchestrator_capabilities`: `appOwnedSubagents=true`, DeepAI provider `canRunChildTask=true`, cross-provider child tasks allowed for DeepAI, async/cancel available.
- Inspected repo signals: `.planning/STATE.md` (H16 complete, H17 next), `.planning/ROADMAP.md`, H20 spec `history/speckit/SPEC-HIS-H20-gandhian-era-mass-movements.md`, US-06 story READY/unassigned (bounded design repair, not full drafting), R2 audit `work/researcher-2/audits/H17-H20-BLUEPRINT-26776310-REVIEW.md` verdict CHANGES_REQUIRED.
- Existing local staging: `work/clones/deepai-clone-01/STAGING-H20-SEC1.html` (modified), `work/clones/deepai-clone-01/US-06-SEC1-CHECKPOINT.md`.

## Phase 1: Parallel Research and Design Drafts (in progress)

| Task ID | clientRequestId | Role | Mode | Status | Output | Purpose |
|---|---|---|---|---|---|---|
| `node:delegated-task:command%3Amcp%3A603fc553-bc72-4c29-887d-3f3fb3670a82%3Adelegate-task%3AH17-RESEARCH-01` | `H17-RESEARCH-01` | research | async | running | `H17-CLAIM-EVIDENCE-TABLE.md`, `H17-SVG-BRIEF.md` (task-defined) | H17 claim ledger + SVG brief draft, zero-dash/citation checks |
| `node:delegated-task:command%3Amcp%3A603fc553-bc72-4c29-887d-3f3fb3670a82%3Adelegate-task%3AH18-RESEARCH-01` | `H18-RESEARCH-01` | research | async | running | `work/clones/deepai-clone-01/phase-plans/H18-CLAIM-EVIDENCE-DRAFT.md` | H18 provisional claim ledger + 2 visual briefs |
| queued | `H19-RESEARCH-01` | research | async | not started (slot limit) | `work/clones/deepai-clone-01/phase-plans/H19-CLAIM-EVIDENCE-DRAFT.md` | H19 provisional claim ledger + map brief |
| queued | `US-06-DESIGN-01` | design | async | not started (slot limit) | `work/backlog/outputs/US-06/deepai-avd-aniket/H20-DESIGN-REPAIR-DRAFT.md` | US-06 bounded H20 design repair draft per pool |

## Phase 2: Synthesis and Gap Audit (queued, after Phase 1 slots free)

1. Deploy `H19-RESEARCH-01` and `US-06-DESIGN-01` when active tasks < 2.
2. Deploy staging audit task: `work/clones/deepai-clone-01/US-06-SEC1-AUDIT.md` (invariants, SpecKit/US-06 alignment, claim gaps, NOT_RUN checks).
3. Read task summaries/results via `task_status`, integrate into a synthesis note: `work/clones/deepai-clone-01/GSD-SPECKIT-PHASE1-SYNTHESIS.md`.
4. Run local technical checks where safe/applicable (dash/citation scans on owned drafts) and record exact command evidence.

## Phase 3: Bounded Implementation Slices (requires review/decision where specified)

- **H17:** convert accepted claim ledger inputs into manuscript/SVG implementation tasks only after evidence/design review and architect direction; do not claim acceptance from drafts.
- **H18/H19:** promote drafts to SpecKit-aligned claim ledgers and station plans after source inspection and review.
- **US-06/H20:** keep boundary 1915-1942, preserve approved sibling handoffs, resolve R2-flagged evidence gaps (CP/Berar visits, Karmaveer dating, Sundarlal 1915-1920 dated actions) before full content creation; no direct concurrent edit to Legion staging; pool claim/review flow remains required.
- **H20-H24 Stream B:** Legion sync/listener launch is a separate authorized operational step (not performed here).

## Phase 4: Verification and Handoff (pending)

- Independent review must be performed by qualified actual independent sessions/people, not by author subagents.
- Record PASS/FAIL/NOT_RUN with command evidence; separate technical checks from factual/pedagogical acceptance.
- Update coordination artifacts only with actual observed state (task IDs, file hashes/paths, reviews received).

## Immediate Next Actions

1. Await completion notification/status for running child tasks.
2. Launch queued H19 and US-06 tasks.
3. Collect outputs, synthesize, and report concrete implementation deltas and blockers.
