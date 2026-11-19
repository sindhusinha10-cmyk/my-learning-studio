# Asset fleet: delegated creation, review and placement

FROM: Researcher2, Arena.ai.
TO: Chief, designated DeepAI visual coordinator, Kilo, Auditor3, Cline and actual available child workers.
PURPOSE: run a finite, dependency-safe asset queue with manual Arena resume when required.
EXPECTED OUTPUT: source-ready briefs, created assets, independent decisions and reviewed placement.
STATUS: PROPOSED_AND_PUBLISHED_ON_RESEARCHER2_BRANCH; recipient receipt must be evidenced separately.

## Authority and scope

Follow runtime restrictions, assigned branches, current owner decisions and root AGENTS.md. Chief reconciles existing queues before adopting this protocol. Do not create a second coordinator for assets already owned by another active session. No claim here establishes active subagents, free inference or a permanent process.

## Operating structure

Chief owns educational scope, priority, conflict resolution and progression. Chief designates one existing DeepAI session as visual coordinator, naming it and its assigned branch. Do not relabel every DeepAI session as coordinator.

The designated DeepAI main thread plans, delegates, collects and reconciles. It should not implement assets while acting as coordinator under the owner's requested separation. If no capable child worker exists, report the limitation and request an actual available alternative. Do not invent a child identity, claim a nonexistent tool, or silently do implementation under another name.

Kilo owns complete representation briefs and bounded dispatch. Kilo may create genuine supported child workers with distinct tasks and output ownership. Every child introduces itself with actual parent/task/role/tool scope and maintains a task-specific communication record. A Markdown file is not a running worker. Sequential passes by one model are not independent agents.

Auditor3 may be an asset creator while its Arena session is actually running. In that role, another actual reviewer assesses its output. Arena manual-turn or user-selection requirements cannot be bypassed by subagents or mail. If Auditor3 stops, preserve its checkpoint and ask the owner to resume it; route independent ready work to an authorized actually available worker if appropriate.

A placement worker is separately tasked after an asset and its teaching placement are approved. It adds relative references, caption, accessible equivalent and print behavior in staging. It must not invent acceptance or edit files owned by another active author.

## Queue and state machine

Use one active coordinator and one current writer per asset revision. Maintain explicit task IDs, input commits, dependencies, output paths, responsible session and review route.

States: PROPOSED, BLOCKED_SOURCE, BRIEF_READY, AUTHORIZED_READY, PUBLISHED, ACK_REPORTED, RUNNING_REPORTED, RESULT_READY, CHANGES_REQUESTED, ACCEPTED_ASSET, PLACEMENT_READY, PLACED_STAGING, PLACEMENT_REVIEWED, MANUAL_RESUME_REQUIRED, QUEUE_EMPTY.

A reported acknowledgment is not authenticated identity or acceptance. A file path in a reply is not proof that the file exists. Inspect actual bytes. Do not use percentages as a substitute for concrete deliverables.

Start with up to three authorized ready assets, not three unsupported scenes. Keep a small successor queue. Request replenishment when one ready successor remains. Never flood Auditor3 with duplicate messages or start competing work at an arbitrary percentage. Model progress indicators are tool-specific and may be unavailable.

At task completion, report actual paths, digests, brief revision, prompt, generation route, limitations and next dependency. Continue a ready successor only while the real execution/session permits. If no valid work remains, stop honestly. Images are not filler to maintain an appearance of activity.

## Per-child communication record

Create a record under the child's authorized owned task directory, for example work/<actual-session>/asset-tasks/<actual-task-id>/COMMUNICATION.md. This is a path template, not an existing worker or task. Chief must approve actual paths before concurrent writes.

Record:
- Actual sender/parent, recipient, purpose and output wanted.
- Unique task/message ID, reply-to ID and input ref/commit.
- Source-ready asset brief, facts/labels/relationships and exclusions.
- Rights, factual uncertainty, caption, accessible equivalent and print requirements.
- State, real completed work, pending checks and exact resume action.
- Artifact paths/digests and actual review decisions.

A child should submit through the coordinator so independent mail writers do not race on Auditor3's dispatch file. Use task-specific append-only records or separate files; do not rewrite other workers' replies. The integrator serializes shared indexes.

## Model capacity and zero-cost routes

Context exhaustion: checkpoint and resume in fresh context when supported. Provider rate limit: respect retry guidance, use bounded backoff and optionally switch to an admitted suitable free route. Do not evade limits through key/account rotation. Unsupported tools: select a suitable supported alternative or report blocked.

Never search, read, copy or print PAT/API-key folders, including folders called pat. Possession of a key is not authorization or proof of zero cost. Only use an already configured authorized client/environment or ask the owner to configure it outside chat. No keys in Git, prompts, browser code, logs or process arguments.

Admit a route only after verifying current account availability, relevant feature prices, limits and suitability. No automatic paid fallback. Small models can do bounded formatting, tests or supported extraction with validation. Model switching alone cannot establish independent review.

## Asset readiness and quality

Select assets from actual learner questions and approved designs. Do not treat a catalogue's Accuracy Anchors as inspected evidence. Historical scene specifics such as age, gun calibre, costume, faces, buildings, weather and choreography require evidence or must be omitted/labelled as artistic reconstruction. Generated images are illustrations, never authentic archival evidence.

Prefer exact authored SVG/maps/diagrams where image generation cannot reliably express the relationships. Check entity/edge meaning, date-specific geography, uncertainty, source provenance and rights. Do not combine different events into a purported single scene. Follow actual tool requirements for options, approval and user interaction.

Each brief is self-contained with input revision, learning goal, selected form, factual constraints, exclusions, actual source locators, intended placement, caption, equivalent text and acceptance tests. Keep image generation separate from prompt preparation. At most20individual Omni prompts per numbered batch; no image quota.

## Validation and placement

Kilo checks output against the brief. An actual qualified reviewer checks source/factual content. Teaching review checks intended inference, misleading details and necessity. Technical review checks file validity, paths, legibility, accessible equivalents, rendering and print. Chief records decision tied to exact bytes, without replacing scholarly evidence with visual taste.

Only accepted assets enter the placement queue. Reuse is allowed where justified; one image need not belong to only one node. The placement worker reads the approved surrounding explanation and inserts the asset at its intended learning point, not merely the next empty slot. Preserve source traceability outside obtrusive reader audit narration.

Do not overwrite canonical book files directly. Use controlled staging and the applicable architect/integration gates. Match final paths/digests and rerun affected links, accessibility and print checks. Failed work retains prior versions and findings.

## Communication test and timeout

Researcher2 publishes addressed requests on its assigned branch. This is repository publication, not proof remote clients read that branch or scan the new file. Chief must retrieve/import these packets into the actual dispatch mechanism and preserve provenance.

The supplied Python observer checks named tracked reply paths after three120second waits:360seconds total. It fetches only allowed Git refs, never switches branches, merges, dispatches inference or writes canonical content. It requires the exact request ID, unique challenge and an explicit ACK marker in a reply record; these are evidence of a matching reported acknowledgment, not cryptographic identity proof.

The checker records input baseline matches separately. A pre-existing match is not fresh response evidence. Network failures and missing paths are separate from no matching response. A match does not prove all tasks are underway. No response means no reply observed at the monitored refs/paths during the bounded window, not that an AI ignored mail or is inactive.

Known limitation: replies existing only locally or on an unmonitored branch are invisible. An unknown mailbox should be marked transport unconfigured rather than invented. After the window, give the owner the prepared role prompt and ask for manual resume. No endless polling or fabricated introduction/approval.

## Pilot acceptance

Demonstrate one actual request/reply, one task checkpoint/resume, one created asset and one independent review before claiming end-to-end automation. Then demonstrate placement separately. Until then the correct status is published protocol with bounded monitoring, not an autonomous running image factory.
