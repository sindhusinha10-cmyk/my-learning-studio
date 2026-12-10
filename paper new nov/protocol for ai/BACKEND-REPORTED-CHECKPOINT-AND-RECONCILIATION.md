# Backend worker report: preserved facts and required reconciliation

Source: Owner pasted a backend DeepAI worker report into this conversation. Attribution: worker self-report, NOT independently inspected or retested by Researcher2. No child/session ID or commit was supplied. Store this checkpoint separately from verified implementation status.

## Reported implementation

- No Claude Haiku subagents deployed. Claude provider unauthenticated. A DeepAI route named deepai/claude-haiku-5-5 was listed with child capability but absent from the inspected free catalog. Worker did not verify free use and did not dispatch children. Model availability/cost claims have not been independently verified here.
- Worker completed only first milestone itself, not the whole backend.
- Claimed input commit 96fc9621 unavailable in its clone after git fetch origin; consequently handover/execution/API documents unread and its route table self-designed.
- Actual reported checkout arena/deepai-master-factory. Files uncommitted, no commit made there. Whether that session is authorized to write that branch remains to be reconciled.
- Files reportedly under mppsc new nov/backend/: FastAPI, SQLAlchemy 2, Alembic 0001 migration; model/migration matching tested.
- Reported routes: health, capabilities, subjects, books, transcript candidates, transcript list/detail, bounded UTF-8 preview, SHA256-header download, scan and import events. Planned missing operations return HTTP 501 rather than fake success.
- Bearer token required except health; server refuses startup without STEP0_TOKEN. Do not disclose that token or put it in frontend source, URLs, Git or ordinary logs.
- Traversal/absolute paths/symlinks refused; sources not moved/deleted.
- Reported tests: 12 passed, 1 skipped for missing Windows symlink privilege. This is not independent review, and skipped behavior still needs suitable coverage.

## Reported host inventory

244 PDFs: economy 138, history 58, polity 40, english 8. These totals reconcile numerically but history includes unspecified history scope; 58 is NOT established as Modern History count. 112 encrypted PDFs reportedly have unknown page counts; confirm failure classification/password requirements without bypassing access controls.

14 transcripts registered from polity/work/01/ocr and polity/prompts/responses, all EXISTING_UNVERIFIED and none bound to a book. These 14 are NOT Modern History completion evidence and may include non-book responses requiring classification. Candidate name matches are not verified bindings.

project-sources reportedly absent. Database reportedly backend/runtime/step0.sqlite and ignored. Confirm ignore rules before any commit; keep private artifacts and secrets out of Git.

## Reported not implemented

Native/OCR conversion, durable jobs/worker, validation, backups, Hindi OCR, verified transcript binding, frontend type generation, Windows concurrency checks, later milestones and independent review. Step1/2/3 held. Worker reports no uploads/publication.

## Chief: required immediate reconciliation

1. Preserve uncommitted files without reset/clean/overwrite. Determine actual session authority and conflicting backend/UI ownership before further overlapping edits. Authorized integrator reviews scoped changes, tests, then integrates under actual branch policy. Do not blindly merge a mail branch.
2. Resolve document access: on the authorized runtime read the published reference branch without switching. Inspect origin/remote/refspec and whether it is the correct repository, including shallow/restricted fetch state. A generic fetch can omit another branch. Reference: origin/arena/0bc8aeb1-mp at 96fc9621 or newer protocol revision. Fetch the explicit reference into its remote-tracking ref if permitted, then git show the required documents. If unavailable, pass a reviewed document bundle with original revision/hash. Do not request tokens or change assigned branch.
3. Read agreed backend plan and produce old-actual-route to agreed-route crosswalk: retain/adapt/add/defer with rationale. Existing useful code should not be discarded merely because route names differ. Do not declare contract compatibility until checked.
4. Inspect actual startup/auth behavior and UI integration. Bearer auth alone does not establish authorization, safe token storage or CSRF/session integration. Do not put a long-lived server token into a public browser build. Keep preview private pending a reviewed auth arrangement.
5. Verify model/migration alignment by upgrading a temporary database and testing API fixtures; inspect Windows evidence and skipped security-test alternatives. Report actual current commands and outcomes.
6. Reconcile Modern History separately using R2-096 per-book report. Locate existing conversion artifacts on authorized host stores, not only the scanned polity paths. Existing unbound transcripts and all-subject PDF totals cannot answer Modern History readiness.
7. Record one canonical backend owner and actual UI owner. Next vertical slice: verified existing Modern History source/MD registration -> list/detail -> safe preview/download through the shared API. If no accessible verified MD exists, report that scope honestly and continue authorized fixture/engine work.
8. Continue authorized work without children if no verified free route exists. No new paid authentication or payment authority is granted. A working parent does not need to stop all milestones until a model is enabled. Consult Owner only for consequential scope/security/cost decisions.
9. Return revision, file inventory, contract crosswalk, actual tests, missing functionality and independent review status. Do not call milestone 1 an accepted Step0 backend.

## Documentation maintenance

Chief should store this folder as the startup protocol package in factory, keep raw worker report evidence in its authorized checkpoint records, and append verified dispositions linked to exact revisions. Preserve earlier reports rather than silently rewriting them as accepted facts.
