# 082 Owner book-building clarification workshop

Status: runnable Q&A prototype and illustrative transformation example. NOT the full production book app, accepted architecture, deployed worker or requested 5,000+ line architecture. That architecture is pending Owner decisions, not claimed complete.

## Why the correction matters

Owner explicitly rejects a TOC-only catalogue as the Step1 skeleton. Required visible outcome is actual Word-style nested book structure: TOC, chapter, topic, subtopic, H1, H2, H3 and meaningful deeper divisions where needed. Step2 puts actual source passages from immutable per-book Markdown under those exact nodes with short book labels and line/block accounting. Step3 rearranges/reconciles, researches gaps and creates complete material without repetitive source-book labels in reader prose; private provenance persists. Final Step3 depth and internal3A/3B naming require Owner confirmation in workshop. Existing tiny1858sample is not completion/depth acceptance.

## Run and use

python work/design/book-builder-082/server.py

Binds0.0.0.0:8088; PORT and BOOK_QNA_STATE environment overrides supported. No external assets, npm install or model calls. Open root.24questions, recommendations not preselected, custom fields on every question. Save draft explicitly. Download JSON backup. Lock requires all answers and confirmation; locked state read-only. Local answers/version history live under.cache/book-builder-082, outside committed source. Server restart on this workspace reuses them, but cache is not a durable cross-environment archive: Owner should download backup. No import/unlock endpoint; a later changed decision needs explicit authorized versioning, not silent edits.

This is a single trusted Owner workshop with no authentication, not multi-user production or tamper-proof identity verification. Anyone with access to the preview can read answers and alter unlocked state. Keep link private; do not enter credentials/private textbook dumps. Lock is application-enforced, not cryptographic proof of Owner identity. SHA binds answer content only. No claim of production security. Server serves only fixed routes and no repository/source directory browsing. JSON writes reject cross-site browser fetches, invalid content/types, unknown answers, oversized payloads, stale revisions and locked updates.

## Files

- index.html: responsive workshop and worked-example tab.
- questions.json:24reviewable decision records, recommendations and choices.
- EXAMPLE.md: explicitly fictional source passages demonstrating empty hierarchy -> attributed placement -> arranged prose with unresolved gap clearly held. Not verified source extraction.
- server.py: local JSON state, atomic saves, revision backups, lock and export.
- test_server.py: lifecycle checks, incomplete lock/invalid answer rejection, stale update rejection, locked write rejection, export/history and path rejection.

Tests: python work/design/book-builder-082/test_server.py
Automated HTTP/state tests PASS locally. Actual browser interaction/render/accessibility/independent review are NOT_RUN. No artificial Owner answers are saved by tests; tests use temporary storage.

## Requested final architecture: deliver after decisions lock

Do not pad a file to reach5,000lines. Final deliverable must satisfy Owner's5,000+substantive-line request with full practical detail and no arbitrary content-length limits imposed on the book. Proposed architecture sections:
1. Locked Owner decisions, conflicts with earlier manuals, terminology/migration and exact acceptance criteria.
2. Source inventory/identity/permissions, PDF-native/HindiOCR selection, immutable per-book transcripts, images/tables/errors and backups.
3. Stable hierarchy/node registry, Word-style/full-tree views, source coverage and forward/reverse omission review.
4. Source-block schema and exact placement workflow, book abbreviations, multi-destination/deduplication/conflict/unplaced handling.
5. Step3 reconciliation, research, gap closure, full explanation, ordering, visible-label removal and private provenance.
6. Visual blueprint, verified actual assets, full-chapter pilot, Owner decision and production scale constraints.
7. Actual app views/APIs/data schemas, readable artifacts, versions/diffs, exports and workflow gates.
8. Chief/producer/OCRworker/non-authorvalidator/improvementcritic/integrator/Owner checklists with input/action/output/test/repair/handoff for each; authorship independence is explicit.
9. End-to-end source-grounded complete worked chapter plus carefully labelled small examples, failed cases and repairs. No fictional text presented as a real source quote.
10. Test fixtures, exhaustive vs sampled check distinctions, failure/retry/restore/resume/concurrency/claim reconciliation and runtime evidence.
11. Migration of existing20maps/held drafts without deletion, revised current-gap tasks and evidence-linked execution plan.
12. Question-level originalClaude/Kimi/R2crosswalk with source locators, retained examples and explicit dispositions; no phase-summary substitute.

Final architecture should reference locked answer hash/revision and distinguish Owner-approved requirements from proposals. It must not silently override source/security/cost/independent-review gates. Route remaining ambiguities back through explicit decisions. Existing manuals remain reference evidence until an authorized reconciled replacement is accepted; do not add a competing canonical queue.

## Interactive showcase addition

Book showcase tab: expandable hierarchy with three selectable example destinations; switch the same node between empty skeleton, attributed placement and arranged text. Source labels/passages are fictional demonstration data, not real quotes. An unresolved research branch remains held.

AI workspace tab: proposed role cards and inspectable example task showing eligibility/inputs, actions/output, non-author finding/improvement, repair/retest and nextcursor. All activity is explicitly DEMO, not actual worker telemetry. Questions21and23customfields accept interface/operation corrections. Existing Owner answers are not modified by this UI addition.

Direct preview fragments: /#book, /#ai, /#decisions. Browser behavior/rendering remains independently unverified; JavaScript syntax and server state lifecycle checked locally.
