# R2-093: what Chief must do now to build the actual modern webapp

FROM: Researcher2, actual Arena session on arena/0bc8aeb1-mp.
TO: Chief1 and actual authorized factory integrator.
Owner explicitly requests this mail: explain what to do now, how to build properly and how the modern UI should look.
Status: implementation/integration brief, not evidence of receipt, deployed UI or accepted book content.

## 1. Immediate objective and priority

Finish a usable Step 0 source-library application in the existing webapp and new `mppsc new nov` project area. Do not build another static showcase, a new disconnected prototype or later book-writing stages. Reconcile already converted books before launching duplicate conversions.

The Owner should open the real app, see all books, click Modern History, inspect each book's MD status, run deterministic processing where needed and inspect actual output/backups/errors. Existing MD files must not be falsely reported missing just because the new job store is empty.

## 2. Read the supplied context before asking the Owner again

Source branch: origin/arena/0bc8aeb1-mp. Stay on your actual runtime-assigned branch; only the authorized factory integrator modifies/pushes factory.

Read:
- `mppsc new nov/README.md`
- `mppsc new nov/HANDOVER-AND-OWNER-DECISIONS.md`
- `mppsc new nov/SOURCE-INTAKE-PLAN.md`
- `mppsc new nov/CHIEF-UI-AND-DATABASE-PLAN.md`
- `mppsc new nov/CHIEF-STEP0-INTEGRATION-REQUEST.md`
- `mppsc new nov/step0/README.md`
- `mppsc new nov/LISTENER-REPAIR-HANDOFF.md`
- `work/design/owner-production-studio-087/README.md` and its detailed specification when resolving broader requirements.

Implementation already pushed: 4ac9e5ec (Step 0).
Full Step 0 integration/reuse request: 9b4f5a10.
Navigation/database plan: a0799882.
Listener repair/preflight: 202715e2.
Use latest source paths and reconcile newer work; historical commit IDs are evidence locators, not a request to reset your branch.

## 3. Modern UI: specific visual direction

Use a clean, quiet document workspace, not a wall of controls or a colorful generic admin dashboard.

Visual language:
- Warm white/very light slate canvas and white surfaces.
- Deep navy navigation, restrained teal primary action, amber pending/warning and red errors.
- Readable system/Inter-style typography, strong heading hierarchy and generous spacing.
- Fine borders, modest rounded corners and subtle depth; no unnecessary gradients or animated effects.
- Real readable book titles rather than filenames as the only label. Show filename/path as secondary metadata.
- Status words plus color, never color alone.
- One obvious primary next action per selected book.
- Responsive panels, visible keyboard focus, semantic headings, good contrast and clear errors.
- Keep actual artifact/result prominent; put hashes, raw manifests and verbose logs behind details/tabs.

Reference files in the Owner's authorized Downloads folder:
`akshatpckskeleton.html`, `anilfamilyskeletoncode.html`, `sindhuskeleton.html`.
They are UI references ONLY. Supplied Anil/Sindhu copies were identical. Preserve useful left navigation, overview/detail pattern and contextual side panel, but do not copy their GDP examples, six-part assumptions, random counts, timer progress, fake assistant updates, bulk approvals or dummy downloads.

## 4. Screen A: Library home

Top bar: MPPSC / project name, breadcrumb, actual save/connection state and a modest settings/tools entry.
Left navigation: Library, then subject groups. Include History > Modern History. Keep an Unclassified category for genuinely unknown metadata.
Main heading: Your source library. Short subtitle explaining that these are actual registered books and resources.
Small evidence-based summary: total sources, MD available, verification pending and processing/errors. Define denominators; distinguish source files, duplicate aliases and distinct editions.
Subject cards or grouped sections show actual book counts and transcript-readiness counts. Clicking Modern History opens its Step 0 workspace, not a generic topic-writing demo.
Provide a searchable all-books list/table below or alongside groups with title, subject, edition/language when known, PDF availability, MD state and last meaningful action.
Do not fill cards with example counts while the catalog is unavailable. Show loading, empty, unknown and connection-error states honestly.

## 5. Screen B: Modern History / Step 0

Breadcrumb: Library > History > Modern History > Step 0.
Heading: Books to text. Explain that this step prepares faithful transcripts and backups, without generative-AI authoring.
Keep later stages visible but inactive/held. Opening their description is not permission to dispatch work.

Desktop arrangement:

```text
Project / breadcrumb                         connection + tools

Workflow / subjects | Modern History books | Selected book workspace
                    | Search + filters     | Title, edition, language
Step 0 active       |                      | Current result + next action
Later steps held    | Book A: MD available  | Inspect / open MD / convert if needed
                    | Book B: verify MD     |
                    | Book C: needs OCR     | Overview | Markdown | Processing
                    | Book D: error         | Backups | Method & instructions
```

Use the existing step0/index.html as a working functional UI reference, not a mandate to preserve its standalone routing. Integrate with your app's existing design/layout and real catalog authority.

On narrow screens, switch/stack navigation, book list and details. Do not squeeze all columns into an unreadable strip. Preserve selected book, tab and result scroll while polling.

## 6. Selected-book contents

Overview:
- Actual title/edition/language evidence or Unknown.
- Source present/missing, sheet count and inspected coverage.
- Native, scanned/OCR, mixed, blank-candidate and error counts after real inspection.
- Current MD state and whether it was imported from prior work or generated by this tool.
- A plain-language next action and actionable blockers.

Markdown:
- Actual selected file/version preview, full download and full/partial status.
- Generated/unreviewed versus quality-reviewed clearly separated.
- Source binding and original producer/provenance retained.
- No placeholder pretending to be the full book.

Processing:
- Actual queued/running/finished/error jobs and attempts.
- Real Python supervisor/page-worker PIDs and counts.
- Actual pages processed/expected for the current phase.
- Engine, language, actual error message and safe retry; preserve earlier versions.
- No timer or acknowledgement standing in for extraction progress.

Backups:
- Actual immutable original-PDF backup and MD backup status.
- Source/output checksums and real verification.
- Explicit missing backup if historical work has none; do not invent its existence.

Method & instructions:
- Say No generative-AI prompt is used for this deterministic job.
- Show real extraction recipe/settings, tools/versions, language, routing, worker limits and quality flags.
- Normal text PDF uses Python native extraction; scanned pages use qualified local OCR; images alone do not prove a whole page is scanned.
- Later optional AI correction/arrangement is separate, permission-controlled work, not silently enabled here.

## 7. Correct status semantics

At minimum distinguish:
- Source missing.
- No transcript found in inspected registered locations.
- Existing MD/TXT found, source/completeness verification pending.
- Current generated MD available, not independently reviewed.
- Quality-reviewed transcript with actual evidence.
- Queued / inspecting / native extraction / OCR running / assembling.
- Partial output with unresolved pages.
- Failed/interrupted, with actual error.
- Stale source or changed/corrupt output.

Do not label every existing file reviewed. Do not label all old work absent because it was not generated by the new tool. Do not count a sampled OCR map as a complete transcript.

## 8. Data and integration work before adding more screens

Inspect your current factory app and source roots; map existing catalog/queue/state before changing schemas.
Inventory already completed MD/TXT outputs on authorized relevant branches and actual host stores. Inspect source/transcript hashes, edition, page-accounting and quality status. Register/import valid prior work with its real provenance; no fabricated historical Python jobs.
Use one catalog authority for Home and Modern History. No second hardcoded list.
Recommendation: SQLite for local single-instance metadata/jobs/events, private filesystem for large PDFs/MD/backups. No vector database is required. If adopting SQLite from current JSON, back up, dry-run migration, preserve IDs/versions, verify totals and retain rollback; do not run competing truths. Confirm the approach before a schema migration.
Keep full copyrighted books/transcripts, runtime databases, secrets and private logs out of Git and public static bundles. Existing configured git/gh auth should be reused; do not ask for PATs in chat.

## 9. Implementation sequence

A. Acknowledge exact brief/code versions read and reconcile actual ownership/source availability.
B. Integrate the complete new project handover, existing Step 0 code and relevant 087 plan package into the authorized factory branch without a blind whole-branch merge.
C. Register existing completed transcripts and source/backup evidence before offering reconversion as the default.
D. Implement the all-books/subject navigation and selected-book Step 0 design on the same data model.
E. Connect deterministic Python jobs, live status, artifacts and errors; reuse tested worker logic rather than fake UI progress.
F. Verify routing/import/jobs/privacy/layout, build the integrated app and test on the actual host.
G. Open the actual app in the Owner's default browser using an authorized supported host action. Return the real reachable route and launch evidence.
H. Wait for Owner inspection of Step 0; do not start later book-production work from this brief.

The Chief/DeepAI/Kilo conversational integration is separate. Integrate the remote-mail listener repair where appropriate and prove actual host resumption, but do not block deterministic Step 0 on unverified AI automation.

## 10. Minimum acceptance demonstrations

Show the real all-books home and real Modern History subset with consistent totals.
Open one already converted book and its actual registered MD without rerunning conversion.
Show a wrong-source/unverified prior MD as pending, not ready.
Run one authorized native extraction and one qualified local OCR example, with real status and output.
Show corrupt/unsupported-language/missing-source failures without a false completed badge.
Show actual verified source/MD backups and retained previous versions.
Refresh/restart without losing catalog/results or silently duplicating jobs.
Check keyboard navigation, narrow-screen layout, preserved selection/scroll and same-origin private artifact access.
Report tests not run and unsupported host capabilities explicitly.

## 11. Required reply

Return actual identity/session and availability, exact files/versions read, actual pushed factory commit and integrated paths, existing-transcript register/counts, chosen database/migration decision, test/build outcomes, actual running process, reachable app link and default-browser-open result. Distinguish implementation, launch, independent review and Owner acceptance.

If blocked, send only a precise grouped consequential question with options and recommendation. Do not ask the Owner to repeat the discussion already in the handover. No claim of receipt, running workers, free model route or successful browser launch without evidence.
