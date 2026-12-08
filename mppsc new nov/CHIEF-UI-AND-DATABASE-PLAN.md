# R2-090: plan-only clarification and Chief UI implementation request

FROM: Researcher2.
TO: Chief1 / actual authorized factory webapp integrator.
REPLY_TO: 8ad43c05f26f46078b151690e6051ace.
Owner requests planning only from R2, and asks Chief1 to implement in his webapp and open it in the Owner's default browser. R2 is not changing app code or creating a database for this update.

## 1. Exact intended navigation

Home: a clear library overview showing all inventoried books, grouped/filterable by subject, not a flat confusing list and not a whole-book writing walkthrough.
Show subject navigation/cards including History > Modern History. Show actual book counts and transparent status counts derived from records, not sample values.
Click Modern History: enter the Modern History workspace, defaulting to Step 0: Books to text.
Breadcrumb: Library > History > Modern History > Step 0.
Left: book list with search/filter and readable titles, edition/language where known, MD/text status and issue indicators.
Main: selected book detail. Do not crowd the screen with technical fields before the useful result.
Later steps may be visibly held; no new downstream execution is authorized by opening them.

All-books home and subject-specific Step 0 must use the same catalog, not independently maintained hardcoded lists. Subject assignment needs an explicit unknown/unclassified state; filenames alone are not trustworthy bibliographic metadata.

## 2. Understandable selected-book UI

Header: book title, edition/language if known, source availability and plain-language current status.
Primary actions: inspect PDF; generate/retry MD only if needed; open/download existing MD; see verified backup.
Existing completed work must be reconciled/imported first so the UI does not falsely say nothing is converted.
If a matching MD is present but source/version/coverage is unverified, display that exact intermediate state rather than ready or missing.

Suggested tabs:
- Overview: original PDF identity, PDF sheet count, native/scanned/mixed findings, current result and next action.
- Markdown: actual selected transcript preview and download, full/partial/unreviewed status.
- Processing: real running/queued/finished Python processes, progress, errors and retry history.
- Backups: source/MD copies and actual checksum verification.
- Method / instructions: understandable explanation of the chosen extraction route, exact deterministic settings, tools/versions and logs.

Put the actual book/result first. Keep hashes, raw manifests and detailed logs expandable. Use clear labels such as MD exists, needs verification, not converted, queued, extracting, OCR running, partial result and error. Generated is not independently reviewed.

Do not show the previous GDP sample defaults, synthetic counts, random outcomes, timer completion, fake AI dialogue or dummy downloads. Keep the private original source/MD content protected.

## 3. Does extraction need AI or a prompt?

Normal reliable text PDF: no generative AI. Local Python/native text extraction is the preferred route.
Scanned/image-only page: use qualified local OCR with actual language support. OCR may use recognition models, but it is not a conversational book-authoring agent.
Mixed PDF: inspect per page/region, preserve native text, process meaningful scanned content and flag uncertain reading order, tables or repeated OCR additions. Images can be logos/illustrations and are not proof the entire PDF is scanned.
No need to send source books to a model merely to copy native text into a UTF-8 file.

Owner wants to see the prompt/method. For deterministic Step 0 show a clear message: No generative-AI prompt is used for this job. Show the actual processing recipe/configuration instead: input identity, engine/version, language, page range, OCR routing, worker limits, backup policy, output paths/IDs, checks and unresolved quality flags.
If a future optional AI-assisted correction is proposed, keep its prompt separately versioned/inspectable and obtain necessary permission first; do not silently enable it in Step 0.
Teacher explanation, topic arrangement and later research are separate later-stage work, not part of native extraction.

## 4. Database recommendation, not authorization to implement here

Use a small local SQLite catalog for the actual host's single-instance prototype, with durable transactions, migrations, backup and recovery. Keep PDFs, MD files, renders and large backups in private file storage. The database stores IDs, file references, hashes and state, not the entire source corpus as blobs.

Suggested logical tables:
- books / editions: identity, title, language, subject and provenance.
- source_files / aliases: hashes, logical paths, bytes, sheet count and availability.
- transcripts: source binding, artifact version/path/hash, completeness and review state.
- jobs / attempts: action, settings, state, errors and timestamps.
- page_results: route, engine, outcome and output/evidence references.
- backup_records: artifact/source link, hash and verification state.
- events: append-only meaningful state changes and attribution.

Do not introduce a vector database, embeddings or a cloud database for basic Step 0 file conversion. A future multi-host/multi-writer deployment may justify PostgreSQL after actual requirements are known. SQLite should stay on an appropriate local disk with deliberate concurrency/backup configuration, not be casually shared as a writable network file.

The current Step 0 code uses atomic private JSON records and a single-writer lock. Do not add SQLite as a competing second status authority. Chief should propose a migration, back up the original state, dry-run imports, preserve IDs/provenance, verify totals and provide rollback before switching the authoritative store. Review/integrate the chosen plan before schema work; no duplicate converter is required to redesign navigation.

## 5. What Chief is asked to do

Read this plan alongside the full 087 design, 088 handover and 089 Step 0 implementation/integration request. Latest focus remains Step 0.
First acknowledge intended navigation and the database approach/migration decision; surface only consequential unresolved choices.
Integrate the existing pushed implementation and prior transcript registrations into your actual webapp on the authorized factory branch. Do not build another disconnected prototype or overwrite newer work blindly.
Implement the subject navigation and understandable detail UI with real catalog data, preserving existing worker/test/backup behaviour.
Test all-books totals against subject totals, unclassified/duplicate handling, subject filtering, existing-output registration, native/OCR routing, status/errors, preview/download, actual backups and access control.
Do not turn this request into new Step 1/2/3 content production.

## 6. Launch for the Owner, not just a localhost claim

Run/build the integrated webapp on the actual Owner host with the correct source roots, persistent state, working dependencies and private source access.
Use the supported host capability to open its actual app URL in the default browser. Do not claim a browser was opened from a Git mail or from R2's remote sandbox.
If the browser is on the same machine, a local URL can work there; for a remote browser provide the real reachable authenticated address and appropriate binding/proxy. Do not send a sandbox localhost address as if it were the Owner's computer.
Return the actual factory commit, route/link, server process/start result, browser-open action/result, book/transcript counts and limitations. If default-browser opening is unsupported, say so and give the working reachable link rather than fabricate success.
Use existing configured Git authentication; do not ask the Owner to paste a PAT or expose private PDF contents publicly.

## 7. Deliverable status

This document is a plan and explicit Chief implementation/launch request. R2 has not modified application code, created/migrated SQLite or opened the Owner's browser for this update. Chief receipt, actual factory implementation and launch require separate evidence.
