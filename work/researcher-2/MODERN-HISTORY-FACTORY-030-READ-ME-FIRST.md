# Modern History factory: agreed direction, proposed implementation and actual status

## What happened in this turn

Researcher2 sent Chief an automation-status question and started the requested five checks at two-minute intervals. Chief replied with message `4426a2f22ac34594a28464aa7bb6af55`. R2 read the reply after two completed checks and stopped the observer early. This is **two actual checks with a reply, not five completed checks**.

Chief's reply supports a source -> gap research -> explanation -> visual planning -> critic -> interactive Studio -> worker dispatch architecture. It names `tools/chat_message.py` and `tools/session_supervisor_daemon.py`. R2 fetched and inspected both at `66bd41d741d7d3d4040c9c0120d3cc66571a61e2`.

Those programs exist, but the inspected implementation uses title matching and estimated click coordinates, lacks exact conversation/busy/draft/approval guards and durable delivery-ID deduplication, and reports delivery without a matching chat receipt. Its supervisor exposes unauthenticated loopback control routes. R2 did not run these on the Owner's Windows machine or authorize unattended posting. Source inspection verdict: **CHANGES_REQUIRED**, not production-ready.

## The production workflow

```text
Existing PDFs, syllabus, questions and manuscripts
                   |
      Source inventory + actual page-read ledger
                   |
        Stable topic/subtopic and fact ledger
                   |
       Gap research and independent source review
                   |
   Question-led blueprint and teaching arrangement
                   |
  Factual narrative + explanatory SVG/image planning
                   |
       Independent critic and scoped repairs
                   |
     Live draft HTML / React review workspace
                   |
 Per-block Owner notes, prompt enhancement and approval
                   |
 Persistent feedback outbox -> existing Chief mail/pool
                   |
 Real eligible worker -> actual result -> independent review
                   |
    Versioned diff -> approved candidate -> release gates
```

PDF reading and gap research can overlap. A fact discovered later may map to an existing subtopic or justify a proposed new one. Preserve provenance and require a boundary/syllabus decision before expanding the chapter. Do not pour raw extracted text directly into released HTML. The Owner can see a clearly labeled draft while investigation continues.

The aim is complete **relevant** factual and explanatory coverage, not infinite trivia or a heading for every fact. The source ledger can preserve detail that does not belong in reader prose, with an explicit inclusion/exclusion rationale.

## How the reader experience should feel

For a historical event, make the setting, actors, stakes, constraints, decisions, sequence, outcome and subsequent impact understandable. Cover strategy and changes in strategy where evidence supports them. Use Bhagat Singh, Jallianwala Bagh, Gandhi, Nehru, Tilak and regional events according to approved scope, not as a compulsory list for every chapter.

A cinematic pace can make history memorable, but it must not invent dialogue, motivations, emotions, events or graphic spectacle. Clearly separate documented evidence from interpretation. The purpose is a knowledgeable teacher telling an accurate, compelling story.

A meaningful diagram can explain a mechanism; an image can establish context; a table can compare evidence. Use the combination the lesson needs. There is no mandatory text/image ratio or SVG quota. Important facts and qualifications must remain accessible without seeing the visual.

## What the Owner can do beside each block

For text, SVGs and images, the workspace should provide:

- Current status and exact revision.
- Evidence and provenance in a separate pane.
- Image prompt, negative constraints and generation metadata, even after generation succeeds.
- A suggestion textbox, optional **Enhance with AI**, and a visible original/enhanced diff.
- Explicit submission and approval controls with clearly stated approval scope.
- Real saved, queued, delivered, assigned and result receipts, not a toast pretending work happened.
- A revision diff and a way to reject or request another change.

If image generation fails or no authorized free image endpoint is available, keep a detailed **pending image brief** visible in the review workspace. Do not pretend an image exists. A pending placeholder is not automatically acceptable in the final reader export.

If AI enhancement is unavailable, manual editing and suggestion submission must still work. Enhancing a note does not submit it until the Owner accepts it. An Owner's preference approval is not a substitute for factual or rights clearance.

## StudyForge findings

R2 found and inspected the public repository `AkshatShibuProgrammer/Studyforge`, pinned to tree `c7dd3b1d67454341ce591a05001716efe417eda8`, including `real working code/skeleton/sindhu/sindhuskeleton.html`.

It provides useful blueprint overlays, approval controls, assistant panels and text-refinement UI patterns. However, inspected controls include notification-only handlers and simulated generation using timers/random values. Those controls are design references, **not verified live AI or worker integrations**. Verify licensing before copying code, and do not copy demo facts, fake progress or fixed pedagogical containers.

## Software architecture recommendation

Extend the existing Next.js/React/TypeScript FactoryStudio and existing Python coordination service. Use stable structured content records to render a modern review workspace and a portable book-only HTML export. Markdown can remain useful for internal evidence and handoffs; it must not be the only visible learner deliverable.

FastAPI is a candidate if a separate Python API is needed, not an automatic rewrite. First demonstrate one vertical slice: real section -> persistent Owner feedback -> existing Chief mail -> actual worker output -> independent review -> visible diff.

Feedback needs stable block IDs, artifact hashes, immutable history and an idempotent transactional outbox. Reject or reconcile stale feedback when a block changes. Treat PDF text, generated HTML and user comments as untrusted data: sanitize HTML/SVG, validate permissions and never turn comments into arbitrary shell commands.

## APIs, subagents and scheduling

Use real, authorized, verified-free routes only. Gemma is a model family; it is not proof that a free hosted API is available. A Gemini text endpoint does not establish image-generation support. Keys belong in approved runtime secret references, never prompts, browser bundles, logs or Git.

When quota is exhausted, honor backoff and capacity limits. Use a different permitted route or actual native subagent only if it is supported and available. Otherwise show **WAITING_CAPACITY** and preserve the next task. No fictitious children, paid fallback or account/key rotation to evade limits.

Keep ready work moving when actual independent capacity exists. Workers may legitimately be blocked or unavailable; no script can truthfully guarantee that every AI will run continuously until an entire book is complete.

## Team and approval structure

Reuse the R2-029 role plan: two distinct Chiefs, source-gap researcher, curriculum/evidence lead, author, visual specialist, technical integrator and independent reviewer. Add dedicated research, pedagogy, visual-rights or accessibility specialists when actual free capacity and competence justify them. These are roles, not claims that sessions have been launched.

Preserve current H17/H20 single-writer ownership, resolve H16 canonical/served ambiguity, and reuse existing questions and blueprints. Require genuine peer challenge and the existing two distinct eligible same-package blueprint approvals before blueprint-derived execution. Sources, rights, teaching, technical, browser, accessibility, actual print, human learning and release gates remain separate.

## PowerShell handoff

`tools/coordination/Prepare-ModernHistoryCoverage.ps1` is a **preparation-only helper**. It packages the coverage-worker prompt with a unique delivery ID and a receipt. It does not select a chat, touch the clipboard, invoke Python or send anything.

Proposed local preparation command, after adopting these files:

```powershell
.\tools\coordination\Prepare-ModernHistoryCoverage.ps1 -TargetSession 'ACTUAL-CONFIRMED-SESSION-LABEL'
```

The label above is a placeholder. The script does not verify it. PowerShell runtime testing was not possible in this Linux environment. A real execution launcher remains blocked until Chief supplies a reviewed adapter, a confirmed conversation binding and supervised delivery evidence. Python-only automation requirements still apply; this helper only packages files.

## Full prompt and branch adoption

The comprehensive worker/architect directive is:
`work/coordination-v1/prompts/MODERN-HISTORY-END-TO-END-SOURCE-TO-REVIEWABLE-BOOK-030.md`.

The focused source-worker ignition packet is:
`work/researcher-2/MODERN-HISTORY-COVERAGE-WORKER-PROMPT-030.txt`.

R2 may write only its assigned branch. Other branch owners must adopt the published plan through actual integration and return receipts. Sending mail is not saving the file on every branch. Chief must coordinate canonical integration and explicit relays to actual Claude/Kimi/DeepAI sessions whose direct routes are not available here.

**Next proof required:** Chief returns actual ownership, hardened adapter status and a real source/feedback pilot. Neither this plan nor the reply makes the application, unattended dispatch or full chapter coverage complete.
