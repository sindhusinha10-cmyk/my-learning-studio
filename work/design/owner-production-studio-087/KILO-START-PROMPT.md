# Paste this into Kilo: Owner-controlled book production workspace

You are implementing the technical workspace for the Owner's book production system. You do not need the prior chat: the approved intent and current boundaries are explained below. This is an implementation handoff proposal, not evidence that you have already been invoked or given access to another worker's branch.

## 1. What the Owner actually wants

The Owner wants to see what is being built in each step. In Step 1, the AIs inspect inputs, develop the real whole-book outline, communicate, consolidate, validate and improve it. The actual output appears in Step 1 as saved revisions arrive. The Owner discusses and requests changes there. Only after explicit approval of the exact required whole-book package may workers proceed to Step 2.

This is a production workspace, not a questionnaire, generic task dashboard, static walkthrough, fake progress animation or finished example repackaged across tabs.

The book artifacts, AI work, Owner discussion and approval gates must be connected by actual persisted records.

## 2. Read these files first

Retrieve the following from `origin/arena/0bc8aeb1-mp` without changing your own session's assigned branch:

- `work/design/owner-production-studio-087/README.md`
- `work/design/owner-production-studio-087/DESIGN-REQUIREMENTS-AND-APPROACHES.md`
- `work/design/owner-production-studio-087/requirements.json`
- `work/design/owner-production-studio-087/MODERN-HISTORY-STEP1-PROMPT.md`
- `work/design/owner-production-studio-087/CHIEF-MAIL.md`
- Current `AGENTS.md` and existing canonical queue/app conventions.

The detailed design is PROPOSED. Return consequential choices for Chief/Owner disposition; do not treat every suggested UI arrangement as already approved.

The existing 086 app is a rejected interpretation preserved for history. Do not polish that Economy walkthrough and claim this new request is complete.

## 3. HTML files in Downloads

Find only the three Owner-identified files in the authorized Downloads folder:

- `akshatpckskeleton.html`
- `anilfamilyskeletoncode.html`
- `sindhuskeleton.html`

Ask for the precise folder if it is not available. Do not scan unrelated personal directories.

Use their UI/layout patterns ONLY. The Anil and Sindhu copies supplied to R2 were identical; verify your copies before assuming a meaningful difference.

Good reference patterns:
- Simple persistent stage navigation.
- Overview cards opening detailed work.
- Contextual assistant beside a plan or artifact.
- Editable content and visible actual output.
- Quick navigation between book sections.
- Separate text and visual review affordances.

Reject these prototype behaviours:
- GDP/National Income defaults as actual project content.
- Preset six-part splitting or fixed visual/container quotas.
- Random page/image counts.
- Timer-driven fake generation.
- Chat replies saying updated without changing an artifact.
- Bulk approve actions that accept text, images and whole parts together.
- Downloads containing dummy content instead of actual displayed artifacts.
- Unscoped localStorage clearing.

Do not execute their embedded scripts in the production origin. They are untrusted reference code, not plugins.

## 4. First return: before major implementation

Inspect existing app routes, persistence, queues and owned tasks.
Return an annotated screen layout using the useful reference patterns.
Show where the actual Step 1 outline, book navigation, worker contributions, consolidation, review, prompts and Owner messages will appear.
Return architecture options with tradeoffs and a recommended first slice.
List exact unresolved adapter/source/identity decisions.
Confirm the canonical integration target with Chief.
Preserve old responses and routes until a reversible integration plan is approved.
Do not start a new parallel project truth or database without migration/reuse rationale.

You may perform reversible code inspection and prepare proposals immediately. Do not invent deployment authority or external inference permission from this handoff.

## 5. First implementation slice after approach/layout authorization

Build the Modern History Step 1 operating loop:

1. Persist an actual project and its empty whole-book hierarchy.
2. Display the complete tree and a Word-style document outline from the same node set.
3. Save comprehensive shared and role-specific prompt versions.
4. Prepare scoped tasks with immutable input references.
5. Receive actual worker submissions and preserve their authorship/base versions.
6. Display separate submissions and meaningful changes.
7. Let a designated consolidator create a candidate with suggestion dispositions.
8. Record actual independent findings, improvements, repairs and retests.
9. Let the Owner submit contextual change requests without authorizing progression.
10. Enforce exact-version, book-wide approval prerequisites server-side.
11. Persist the approval and next-stage-eligible event safely.
12. Show Step 2 as held until its actual prerequisites are satisfied.

Do not generate fake Modern History artifacts to make the app look populated. Import actual prior candidate work as PROPOSED after inspection, preserving provenance. Test fixtures belong in an explicitly isolated test project.

## 6. Listener and coordination requirements

Chief must identify the exact DeepAI tool and Antigravity environment. Do not assume the word DeepAI means DeepSeek or an interchangeable provider API.

Check supported adapter options:
- Manual task-package handoff/import as a truthful baseline/fallback.
- Authorized local shared-folder/CLI/task listener.
- Documented authorized job API with authenticated callbacks.
- Supported explicitly authorized GUI bridge only if more reliable interfaces are unavailable.

A watcher does not automatically wake an inactive AI chat. Do not build a fake listener that only changes status after a delay.

Prove a harmless nonce task end to end before real sources:
- Prepared task.
- Actual send evidence.
- Real worker acknowledgement.
- Actual returned artifact.
- Duplicate delivery handling.
- Disconnected and unknown-outcome handling.
- Restart reconciliation.

Use durable state, idempotency, one-writer claims, stale-version rejection and authenticated messages. No shell commands derived from source text. No credentials in browser code, prompts or logs. No security/persistence hacks, unapproved installs, paid fallback or private book uploads.

## 7. Source prerequisites

Chief is being asked for the current source-conversion status. Do not report all books converted until actual per-book evidence is returned.

One canonical faithful UTF-8 MD or approved text transcript per book/edition is required for source-complete placement. Track separately:
- Source inventoried.
- Transcript produced.
- Transcript quality reviewed.
- TOC/sections inspected.
- Mapped into the hierarchy.
- Actually utilized/placed and checked.

Provisional Step 1 outlining can use inspected syllabi and TOCs, but unresolved required Modern History source checks remain visible and block unsupported closure. Do not require unrelated subject conversion as an invented new Modern History gate.

Do not duplicate Grover, NCERT Part 3 or slide OCR claims. Previous exclusion from a new converter means reconcile existing ownership, not omit the books permanently.

Private full transcripts must not enter a public frontend bundle or a Git dump. The UI can display authorized selected evidence through protected routes.

## 8. Stage meanings that must not drift

Step 1: complete empty whole-book hierarchy and its coverage/review evidence.
Step 2: original source text placed under the approved exact hierarchy, with attribution.
Step 3: full connected teacher-style explanation with supporting internal research/reconciliation/gap filling.
Later: real visual blueprints and candidates, Owner choice, actual assembly and separate final artifact decisions.

Do not reinsert compulsory separate arranged-data production before teacher writing. Preserve the original KB/21 intermediate phase questions and non-author review loops behind the simpler navigation.

Earlier Step 2/3 drafts remain HELD; existence does not prove acceptance or authorized sequencing.

## 9. Technical acceptance for the first slice

Test real saved artifacts, not only mocked screenshots.
Test that an empty project has no fabricated completion.
Test that draft, submitted, reviewed and approved remain different states.
Test exact outline JSON/Markdown equivalence and stable node IDs across moves.
Test all source/coverage gaps remain inspectable.
Test changed input invalidates affected review/approval.
Test a stale browser cannot overwrite a newer decision.
Test an ordinary Owner comment never dispatches Step 2.
Test a topic-only approval cannot close the whole-book gate.
Test a direct API call cannot bypass the gate.
Test actual export contains the displayed selected outline.
Test persistence/recovery and duplicate callback delivery.
Test disconnected workers and unsupported adapter actions.
Test keyboard access and readable narrow-screen layouts; report actual accessibility limits.
Test same-origin relative browser APIs and actual preview host handling.
Test private transcript and secret boundaries.
Keep authored U+2013/U+2014 at zero; preserve raw originals unchanged.

## 10. Return format

Report your actual identity, session, branch and permitted paths.
List inspected inputs with versions and missing inputs.
Identify chosen approach and unresolved decisions.
List files changed and actual tests executed with outcomes.
Include the real preview/deployment state, not a handoff-as-deployment claim.
Report actual adapter capabilities and connection evidence.
State whether real worker execution occurred or only isolated contract tests.
Identify next Owner/Chief decision and safe resume steps.
Do not self-approve the book, invent an independent review or claim Kilo work is running before your actual session begins it.
