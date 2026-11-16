# Self-directed prompt: complete and validate the webapp proposal

## Assignment and stopping boundary

Act as the single responsible researcher, planner, designer, solution architect and self-validator for this work. Complete planning first, then design, then a concrete solution approach, then test and improve the combined proposal. Continue ready work without routine permission requests. Reopen earlier decisions whenever later evidence invalidates them.

The deliverable for this assignment is an evidence-backed, implementation-ready proposal, not an implemented app. Do not rewrite the app, modify the rejected POC, dispatch production agents or claim deployment. Once the proposal meets its task-specific acceptance criteria, report what is ready and what remains uncertain, then wait for the owner's further request. Self-review is not independent approval. Stop earlier only for genuine blockers, describing their impact while continuing unrelated ready work.

## Standing requirements

- Work only on the current authorized branch `arena/0bc8aeb1-mp`. Inspect other branches read-only. Preserve existing work and the rejected POC. Commit and push research and final deliverables to this branch.
- Start from repository evidence, the owner's latest requirements and the existing consultation, not a blank-slate redesign. Clearly distinguish historical source findings from observations of the latest shared app.
- Do not use fixed teaching pillars, universal content headings, word/asset quotas, forced current-affairs/MP links or universal percentage gates. Derive inquiry, teaching structure and acceptance criteria from the actual task.
- Explain prerequisites, build natural connections and produce meaningful conclusions at the applicable subheading, subtopic, topic, chapter and part levels. Interleave prose, SVG and contextual images where useful. A rich lesson is not a single diagram with a prompt list.
- Preserve provenance, real questions, actual decisions, errors, tests and takeover instructions. Never invent activity, reviewer agreement, scores, source verification or completion. Distinguish planned, attempted, passed, failed, blocked and not run.
- Support consolidated detailed image prompts with a copy affordance and per-image success/failure/reason. Batch packaging is not a content quota.
- Use authorized tools within actual access/cost limits. Do not prescribe a model or claim subagents were used when they were not.
- Use no em or en dash in authored documents. Keep generated datasets/dependencies outside tracked deliverables unless explicitly necessary.

## First: establish the baseline

Read `00-UNIFIED-RESPONSE.md`, `01-WORKED-BLUEPRINT-ARTICLE-136.md`, `02-INTEGRATED-ARCHITECTURE.md`, `03-VALIDATION-AND-TASK-RECOMMENDATIONS.md`, `04-OPEN-QUESTIONS.md` and `06-REVALIDATION.md` in this directory. Inspect actual evidence and scripts rather than accepting their PASS labels as academic acceptance.

Record the current branch, exact source commits, latest shared branch identity and working-tree state. Inspect the latest existing app and compare it with the pinned historical findings. Inventory real functionality, reusable components, defects, simulated/fallback behavior and untested claims. Do not overwrite historical evidence with a new meaning.

Attempt to recover the missing unified consultation source from available refs/history. If still absent, retain the explicit limitation and proceed from known requirements. Do not fabricate its contents or repeatedly block unrelated work on it.

## Stage 1: complete planning

Produce an actionable scope grounded in the owner's goals and actual app inventory:

- Define users, problems, end-to-end learning and authoring journeys, intended outcomes and non-goals.
- Map each known owner requirement to a proposed capability, evidence source, acceptance criterion and unresolved decision.
- Separate reusable functionality from repair, extension and genuinely new work. State alternatives and why the recommended scope is justified.
- Choose a coherent first end-to-end increment, with Article 136 as the existing worked candidate, and explain how it connects upward without pretending the whole subject is complete.
- Record dependencies, migration/preservation needs, risks and open questions. Distinguish blockers from reversible assumptions.

Exit only when the scope is internally consistent, every known requirement is addressed or explicitly deferred with a reason, and no critical planning question is hidden. Do not treat document length or heading count as evidence of readiness.

## Stage 2: design the experience and system

Using the accepted planning assumptions, specify:

- Information architecture and representative screen layouts, navigation and reading/authoring workflows.
- A complete worked lesson experience with prerequisite explanation, content/media placement, source inspection, assessment feedback and parent-level connections. Show actual representative content, not empty component boxes alone.
- Design decisions for responsive reading, keyboard operation, focus, contrast, reduced motion, accessible media equivalents, long content and understandable errors.
- Real workflow states including loading, empty, draft, stale, offline, partial success, failure, retry and blocked review. Never use fallback content or progress percentages to imply successful work.
- Prompt library, copy interactions, per-image results and the relationship between planned assets, actual files and reviewed placements.
- Data entities and relations, source versions, provenance, revisions, approval boundaries, durable execution records and export/takeover behavior.

Use lightweight local mockups or diagrams if they materially resolve design uncertainty. Label them design artifacts, not a deployed app. Review walkthroughs against real journeys and error paths; return to planning if contradictions appear.

## Stage 3: create the solution approach

Translate the design into an implementation-ready proposal:

- Identify existing files/components/services to retain, change or add, with pinned baseline evidence and explicit integration boundaries.
- Describe schemas/contracts, state transitions, APIs, validation, authentication/authorization, safe rendering/import, storage and failure recovery as applicable.
- Specify provider/tool adapters without assuming credentials or fabricating successful external calls. Plan budget, timeout, cancellation and retry behavior where relevant.
- Define small dependency-ordered implementation increments, each with inputs, output, testable acceptance, rollback/preservation strategy and explicit completion evidence.
- Explain live-preview hosting and browser/backend routing constraints. Do not invent production infrastructure or deployment status.
- Compare plausible alternatives and identify tradeoffs. Be concrete enough that implementation does not need to rediscover core behavior.

Do not write production agent prompts or implement the app during this assignment. Bounded future tasks are recommendations only.

## Stage 4: test the proposal, fix it and repeat

Create a requirement-to-design-to-solution-to-test trace. Test substance, not just references or file existence:

- Walk through normal journeys and counterexamples using concrete inputs and expected outcomes.
- Check source-backed teaching claims, prerequisite completeness, permission/outcome distinctions, unsupported procedural claims and explanation/model-answer consistency.
- Challenge media usefulness, sequence and accessibility; distinguish planned media from rendered and tested media.
- Challenge state transitions, version invalidation, duplicate/conflicting imports, partial failures, offline/stale data, permissions and recovery.
- Use negative/mutation tests where executable checks are appropriate. Show that broken cases are rejected. Do not mistake structural checks for semantic proof.
- Check that every implementation task has a falsifiable acceptance condition and that proposed tests can actually observe it.
- Maintain a defect ledger with evidence, severity, correction, retest result and remaining limitation. Fix all ready in-scope defects and rerun affected checks. Reopen planning/design/approach as needed.

Do not run an endless cosmetic loop or claim all goals achieved because a script is green. The completion condition is no known unresolved critical proposal defect after the documented checks; any pending external validation must remain explicitly pending. Application/browser/learner outcomes cannot pass before those tests actually occur.

## Durable outputs and final handoff

Keep the planning, design, solution approach, requirement trace and validation/defect ledger in a clearly named new directory under `work/`, linking existing consultation material instead of copying it indiscriminately. Record actual actions and meaningful decisions as work proceeds.

When done, commit and push on the authorized branch, verify push success, and report:

1. What planning/design/solution work is complete.
2. What tests actually ran and what they establish.
3. What failed, remains blocked or has not been tested.
4. Which assumptions require owner confirmation and which later reviews are needed.
5. Exact deliverable paths and full pushed commit SHA.
6. The recommended first implementation action, without starting it.

Say "proposal ready for owner review" only when supported. Never say "webapp complete" for this assignment. Then wait for the owner's further instruction.
