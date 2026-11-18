# Visual and Teaching Pod Plan

Date: 2026-11-18 (IST)
Status: PROPOSED, NOT YET DISPATCHED
Purpose: add specialist SVG and teacher-story lanes without weakening source, review, or release gates.

## Parallelism reality

This thread can keep two delegated tasks active at once under the current factory rule. More active child tasks would require a different concurrency rule or separate top-level threads, which are not child subagents. The practical answer is a queue of specialist waves, not an uncontrolled swarm.

Two active tasks are currently running:

1. Polity knowledge-base audit.
2. 1858 pilot gate and learner-probe design.

The SVG pod is queued for the next free slots.

## Why four SVG roles are not enough by themselves

The proposed roles are sound, but generation and review must be separated from planning and coverage:

- A planner decides what relationship needs a visual.
- A coverage auditor checks that the plan covers the claims and learner questions.
- A builder implements the approved plan.
- A reviewer challenges accuracy and clarity.
- The builder repairs.
- A technical auditor checks print, greyscale, accessibility, and hashes.

The builder must not approve its own SVG. The reviewer must not silently rewrite the plan. The coverage auditor must not count visuals as a proxy for learning.

## Specialist roles

| Role | Main question | Suggested route | Must not do |
|---|---|---|---|
| Visual pedagogy planner | Which relationship is invisible in prose, and what should the learner see? | DeepAI Qwen free | Draw decorative art or invent data |
| Visual coverage auditor | Does every high-value claim or question have a visual, a deliberate text-only decision, or a recorded gap? | DeepAI DeepSeek free | Enforce an arbitrary visual count |
| SVG builder | Can the approved plan become clean static SVG and a valid text twin? | Cline `cohere/north-mini-code:free`; fallback `recursive/flint-v1.0:free`; fallback DeepAI free | Change claims, add new facts, use scripts or external assets |
| SVG reviewer | Is the visual accurate, readable, honest, and pedagogically useful? | DeepAI Qwen free | Accept its own build or rewrite the source |
| Accessibility and print auditor | Does it work in greyscale, A4, screen reader, and offline print? | DeepAI Qwen free | Call a DOM inspection a screen-reader pass |
| Teacher-story author | Does the chapter explain like a teacher, with a causal story and no invented detail? | DeepAI DeepSeek free | Add dialogue, scenes, or sensory detail not in evidence |
| Source and fact checker | Is every claim traceable to an opened page or a declared inference? | DeepAI Qwen free | Approve an unsourced claim because it sounds right |
| Learner-probe designer | Can a non-author test understanding and transfer? | DeepAI DeepSeek free | Present an authored answer key as learner evidence |

## SVG pipeline

### Stage 0: Claim and question packet

Input:
- learner question
- claim IDs and evidence status
- source locators
- known gaps and may-not-claim list
- page/section structure

No visual work starts without this packet.

### Stage 1: Visual question inventory

The planner lists every place where the learner must see one of these:

- sequence
- causal chain
- institutional relationship
- territorial change
- comparison
- quantity or proportion
- decision path
- timeline
- hierarchy

For each, record whether prose is sufficient. A text-only decision is valid.

### Stage 2: Visual plan

Each visual gets a record:

```yaml
visual_id:
reader_question:
learning_job:
relationship:
form:
source_claim_ids:
data_rows:
encoding:
labels:
text_twin_outline:
print_constraints:
accessibility_checks:
what_it_must_not_imply:
acceptance_test:
```

A visual that cannot state its single relationship in one sentence is a table, not a diagram.

### Stage 3: Coverage gate

The coverage auditor maps:

- claim ID to visual ID
- learner question to visual ID
- visual ID to text twin
- visual ID to acceptance test
- missing or duplicate coverage

Gate result: `COVERED`, `PARTIAL`, or `GAP`. No build starts on `GAP` unless the gap is explicitly accepted.

### Stage 4: Build

The builder implements only the approved plan.

Hard requirements:
- static inline SVG
- valid `viewBox`
- unique `title` and `desc` IDs
- direct labels, not colour-only encoding
- greyscale-safe
- no client JavaScript
- no external network asset
- adjacent `sr-only visual-twin`
- no fact not present in the claim packet
- no generated raster image

### Stage 5: Independent review

The reviewer checks:

- historical or constitutional accuracy
- whether the visual implies more than the evidence
- whether the encoding is readable without colour
- whether the sequence is clear
- whether the text twin is equivalent
- whether the visual answers the reader question
- whether it creates a new misconception

Verdict: `ACCEPT_FOR_TECHNICAL_CHECK`, `CHANGES_REQUESTED`, or `BLOCKED`.

### Stage 6: Repair and recheck

The builder repairs. The reviewer rechecks the frozen SVG hash. The author cannot accept the repair without the reviewer.

### Stage 7: Technical and accessibility check

- zero em and en dashes
- no scripts
- no network dependency
- A4 print proof
- greyscale proof
- page-break and orphan check
- screen-reader reading order, or `NOT RUN`
- text-twin parity
- SVG hash binding

### Stage 8: Freeze

Freeze the SVG, twin, plan, review, and test record by hash. Any later claim change invalidates the visual approval.

## Teacher-story contract

The explanation should feel like a teacher thinking aloud, not a list of facts.

### Story beats

1. Puzzle: a question the learner can feel.
2. Stakes: why the answer changes how they understand the topic.
3. Concrete case: a named event, institution, or decision.
4. Mechanism: how it actually worked.
5. Turn: the common assumption that fails.
6. Consequence: what changed, and for whom.
7. Boundary: what the evidence does not allow us to say.
8. Retrieval: the learner explains it back in their own words.

### Voice rules

- Prefer cause and consequence over chronology alone.
- Use "because", "but", "therefore", and "for example" only when the relationship is real.
- Explain a term the first time it appears.
- Put the visual at the moment of confusion, not at the end as decoration.
- Use one concrete example before the general rule.
- Separate reported practice from statutory rule.
- State uncertainty plainly.
- Do not invent dialogue, scenes, uniforms, weather, or motives.
- Do not use exam-trap headings unless the exam actually tests that distinction.
- End with a transfer question, not a summary paragraph.

### Teaching quality tests

1. Can a reader retell the causal chain in 60 seconds?
2. Can the reader answer "why did this happen?" without reciting a list?
3. Can the reader distinguish the mechanism from the outcome?
4. Can the reader name one misconception and correct it?
5. Can the reader transfer the idea to a new case?
6. Is every factual detail traceable?
7. Does the visual clarify the exact point where prose is weak?
8. Does the chapter admit one unresolved question honestly?

## Coverage rules

- No fixed visual quota.
- No visual without a reader question.
- No duplicate visual that repeats the same relationship.
- No decorative map with invented boundaries.
- Every high-value claim gets one of: visual, explicit text-only decision, or recorded gap.
- Every visual gets a text twin and an acceptance test.
- Coverage is measured by relationships and questions, not by SVG count.

## Recommended first SVG pilot

Use the frozen 1858 page as a **read-only benchmark**, not an editable target.

Run two tasks in parallel:

1. Visual planner: define the seven-row matrix the charter requires and the missing relationship rows.
2. Coverage auditor: map the current five-row SVG, the three-row boundary table, and the claim packet against that requirement.

This produces a precise A3 repair plan without touching the frozen r4 bytes. Any actual new SVG requires a new revision and owner authorisation.

## Wave schedule

| Wave | Slot A | Slot B | Gate |
|---|---|---|---|
| 1 | 1858 visual planner | 1858 coverage auditor | Plan and gap report |
| 2 | SVG builder for approved plan | Independent SVG reviewer for another chapter | Builder needs an approved plan |
| 3 | Accessibility and print auditor | Teacher-story author for the next chapter | Frozen build and claim packet |
| 4 | Source and fact checker | Learner-probe designer | Story draft and probe draft |
| 5 | Cline coding specialist for validator | Decision reviewer for the visual system | All evidence present |

## What this achieves

- Better visuals without turning the book into an image-generation project.
- Clear separation of planning, building, reviewing, and coverage.
- Teacher-like explanation with causal storytelling and honest evidence boundaries.
- Two-task parallelism without bypassing review or release gates.
- A reusable visual contract for every chapter, not a one-off 1858 patch.

## Constraints

- 1858 r4 stays frozen.
- No generated image may satisfy the SVG requirement.
- Article 136 stays pending official source.
- No subagent may commit or push.
- A completed build is not an approved visual.
- A visual review is not a release approval.
