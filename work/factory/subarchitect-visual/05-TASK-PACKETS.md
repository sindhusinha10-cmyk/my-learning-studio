# Task Packets: Visual and Teaching Lane

Status: `PROPOSED`. Each packet is ready to dispatch when a slot and a precondition exist.
No packet below has been sent. The three attempts made on 2026-11-18 were refused by the provider; see `DISPATCH-LOG.md`.
Every packet inherits these rules: free models only; zero em dashes (U+2014) and zero en dashes (U+2013), verified with Python before returning; do not edit `draft-r4.html`, `draft-r4-claims.yaml`, the charter, any review, or any decision record; no SVG until a plan carries status `PLAN_APPROVED`; no image generation; no git of any kind; `NOT_RUN` for anything unexecuted and `PROPOSED` for anything proposed; a producer never accepts its own work; report paths, evidence, blockers, and the next task.

## P-01 SVG builder (seven-row r5 matrix)

| Field | Content |
|---|---|
| Role | R-SVG-BUILD |
| Precondition | Owner `OD-V1` (evidence route or charter route) and `OD-V2` (r5 authorised), plus a plan with `PLAN_APPROVED` |
| Inputs | `visual-plan-r5-proposal.yaml` and `.md`; `charter.yaml`; `evidence-packet.yaml`; `draft-r4.html` read-only for grammar reference |
| Scope | Produce one static inline SVG with seven charter row bands in charter order, plus the seven-body-row twin with the six charter columns, in a new working file the owner names. |
| Must not | Change any claim, add any fact, widen `H1858-E01` or `H1858-E16`, draw a Section 41 relation, merge the two councils, invent a before-state, use a script or external asset, embed a raster, or touch the frozen pair. |
| Outputs | the working SVG plus twin file; `records/P-01-BUILD-NOTE.md` naming the plan hash, the byte count, and the SHA-256 of every produced file, plus a self-declaration that the builder is not the reviewer |
| Acceptance | T-VS2, T-VS3, T-VS4, T-VS5, T-VS6, T-VS7, T-VS10 executed by another task; the builder records its own measurements as `SELF_REPORTED_NOT_INDEPENDENT` |
| Model | `cohere/north-mini-code:free`, fallback `recursive/flint-v1.0:free`, fallback `deepai/deepseek-v4.1-flash`. The Cline route is provisional and `NOT_RUN`; if it fails, fall back inside the same run and record both routes. |

## P-02 SVG reviewer

| Field | Content |
|---|---|
| Role | R-SVG-REVIEW |
| Precondition | P-01 output exists and is frozen by hash |
| Inputs | frozen SVG and twin hashes, the approved plan, `charter.yaml`, `evidence-packet.yaml`, `02-VISUAL-PLAYBOOK.md`, `deliverables/A-SEVEN-ROW-COVERAGE-VERDICT.md` |
| Scope | Judge accuracy, honesty, readability without colour, sequence clarity, twin equivalence, whether the figure answers the reader question, and whether it creates a new misconception. Read-only on the artifact. |
| Must not | Rewrite the source, rewrite the plan, promote a claim, or accept its own prior authorship if it ever wrote the plan |
| Outputs | `records/P-02-SVG-REVIEW.md` with verdict `ACCEPT_FOR_TECHNICAL_CHECK`, `CHANGES_REQUESTED`, or `BLOCKED`, each defect numbered with the element reference and the expected correction, naming the reviewed hashes |
| Acceptance | Every finding cites an observed string or coordinate. No finding cites a general principle alone. |
| Model | `deepai/qwen-3.8-flash`. Record `SAME_FAMILY_REVIEW; HUMAN_INDEPENDENCE_NOT_RUN`. |

## P-03 Coverage checker

| Field | Content |
|---|---|
| Role | R-SVG-COVER |
| Precondition | The artifact and the plan exist. Deliverable A already covers r4, so this packet is for the r5 revision. |
| Inputs | `WAVE3-COVERAGE-AUDITOR-BRIEF.md`, `charter.yaml`, the r5 artifact, `A-coverage-matrix.yaml`, `gaps.yaml` |
| Scope | Re-measure the seven rows at the new bytes, re-run checks 1 to 14 from the brief, and issue `COVERAGE_HOLD`, `COVERAGE_PARTIAL`, or `COVERAGE_MET`. |
| Must not | Redefine the requirement, count visuals as learning, approve release, or trust the planner's table without measuring |
| Outputs | `records/P-03-COVERAGE-R5.md` plus an updated matrix YAML; the seven-row table in the final message |
| Acceptance | Every structural claim carries a measurement method. Frozen hashes observed and reported. |
| Model | `deepai/qwen-3.8-flash` |

## P-04 Accessibility and print tester

| Field | Content |
|---|---|
| Role | R-ACC, executed by a human operator |
| Precondition | A frozen artifact plus a named human. This lane cannot satisfy it alone. |
| Inputs | `deliverables/C-HUMAN-TEST-PROTOCOL.md`, the frozen artifact, `02-VISUAL-PLAYBOOK.md` |
| Scope | Run T-AC1 to T-AC10 and T-PR1 to T-PR9 as written. |
| Must not | Fix a defect during the run, substitute a DOM inspection for an assistive-technology run, label keyboard "not applicable" without running it, or commit anything |
| Outputs | one filled protocol record naming the artifact hash and tool versions, plus a defect list with reproduction steps |
| Acceptance | Any unfinished part is written `NOT_RUN` with a reason. `PASS_EXECUTED` only for steps actually completed. |
| Model | `deepai/qwen-3.8-flash` for record formatting only; the observation itself is human |

## P-05 Story author

| Field | Content |
|---|---|
| Role | R-STORY-AUTH |
| Precondition | A committed claim packet for the topic. For 1858, `deliverables/B-WORKED-EXAMPLE-1858.md` already exists as an unreviewed demonstration, so this packet targets the next chapter, or an owner-commissioned r5 section. |
| Inputs | `B-TEACHER-STORY-TEMPLATE.md`, `03-TEACHING-CONTRACT.md`, the topic charter, the topic evidence packet |
| Scope | Write one section following the eight beats, with the sentence-to-claim map, the rejected-claims list, and the unavailable-claim list. |
| Must not | Invent a scene, dialogue, uniform, weather, motive, or date; quote anything; use a claim outside the packet; use the quarantined Polity vector store; accept its own copy |
| Outputs | the story file plus its claim map, and a self-check block where every learner-facing test reads `NOT_RUN` |
| Acceptance | T-TC1 to T-TC9 run by P-06 and by the misconception designer. |
| Model | `deepai/deepseek-v4.1-flash` |

## P-06 Beta critic

| Field | Content |
|---|---|
| Role | R-BETA |
| Precondition | A story draft plus the visual or its plan |
| Inputs | the draft, the charter, `03-TEACHING-CONTRACT.md`, `B-TEACHER-STORY-TEMPLATE.md` |
| Scope | Read as a first-time learner. Report exactly where attention breaks, which sentence is unanswerable from the page, which term is used before explanation, where the figure should sit, and which wrong belief the prose would create. |
| Must not | Rewrite the artifact, assign a numeric score that hides a critical defect, claim learner evidence from its own reading, or approve release |
| Outputs | `records/P-06-CRITIC.md`: numbered findings with the offending quote, the reason, the smallest correction, and a verdict `CHANGES_REQUESTED` or `ACCEPT_FOR_TEACHING_REVIEW` |
| Acceptance | The critic names the artifact hash. The critic's reading is recorded as expert judgement, never as learner data. |
| Model | `deepai/qwen-3.8-flash` |

## Dispatch form for any packet above

```text
delegate_task(
  task = <packet body, verbatim, with the shared rules block at the top>,
  title = "<topic> <role> <packet ID>",
  role = <implementation | review | research | design | test>,
  mode = "wait",
  timeoutMs = 600000,
  clientRequestId = "factory-subarch-visual-<role>-<packet>-20261118-d1",
  target = { providerInstanceId = "deepai", model = <packet model> }
)
```

One client request ID per round, stable across retries of that round. Record the returned `taskId` immediately. A `wait` timeout does not cancel the child; keep the ID and read `task_status`.
