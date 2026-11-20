# R2-042 feature and story map

Status: PROPOSED_NOT_IMPLEMENTED. Existing catalog membership retained; new stories unassigned and not READY.

## All feature outcomes

| Feature | Outcome | Existing stories reused | New proposal stories |
|---|---|---:|---:|
|F-H17|H17 full acceptance|8|1|
|F-H20|H20 evidence and design|4|1|
|F-EVIDENCE|Cross-chapter source and syllabus evidence|2|3|
|F-COMPLIANCE|Independent compliance and probe quality|3|2|
|F-OPERATIONS|Existing instruction and pool reconciliation|4|3|
|F-VISUAL-EXPLAINABILITY|Explainable visuals and independent fact coverage|2|0|
|F-H16-CONTINUATION|H16 current-evidence atomic continuation and exact-byte review|8|0|
|F-CHIEF-PEER-LOOP|Staggered Chief evidence reviews and actual peer handoffs|3|0|
|F-STUDIO-REVIEW|Persistent block review and source-to-worker Studio slice|5|0|
|F-H01-CHAPTER|H01 scope and evidence-backed chapter completion|1|1|
|F-H02-CHAPTER|H02 scope and evidence-backed chapter completion|1|1|
|F-H03-CHAPTER|H03 scope and evidence-backed chapter completion|1|1|
|F-H04-CHAPTER|H04 scope and evidence-backed chapter completion|1|1|
|F-H05-CHAPTER|H05 scope and evidence-backed chapter completion|1|1|
|F-H06-CHAPTER|H06 scope and evidence-backed chapter completion|1|1|
|F-H07-CHAPTER|H07 scope and evidence-backed chapter completion|1|1|
|F-H08-CHAPTER|H08 scope and evidence-backed chapter completion|1|1|
|F-H09-CHAPTER|H09 scope and evidence-backed chapter completion|1|1|
|F-H10-CHAPTER|H10 scope and evidence-backed chapter completion|1|1|
|F-H11-CHAPTER|H11 scope and evidence-backed chapter completion|1|1|
|F-H12-CHAPTER|H12 scope and evidence-backed chapter completion|1|1|
|F-H13-CHAPTER|H13 scope and evidence-backed chapter completion|1|1|
|F-H14-CHAPTER|H14 scope and evidence-backed chapter completion|1|1|
|F-H15-CHAPTER|H15 scope and evidence-backed chapter completion|1|1|
|F-H18-CHAPTER|H18 scope and evidence-backed chapter completion|1|1|
|F-H19-CHAPTER|H19 scope and evidence-backed chapter completion|1|1|
|F-H21-CHAPTER|H21 scope and evidence-backed chapter completion|1|1|
|F-H22-CHAPTER|H22 scope and evidence-backed chapter completion|1|1|
|F-H23-CHAPTER|H23 scope and evidence-backed chapter completion|1|1|
|F-H24-CHAPTER|H24 scope and evidence-backed chapter completion|1|1|
|F-H25-CHAPTER|H25 scope and evidence-backed chapter completion|1|1|
|F-H26-CHAPTER|H26 scope and evidence-backed chapter completion|1|1|
|F-H27-CHAPTER|H27 scope and evidence-backed chapter completion|1|1|
|F-H28-CHAPTER|H28 scope and evidence-backed chapter completion|1|1|
|F-SAFE-WORKER-RUNTIME|Safe real worker invocation and scheduler lifecycle|0|3|
|F-BOOK-ASSEMBLY|Cross-chapter integration and reproducible book assembly|0|2|
|F-ACCESSIBLE-RELEASE|Accessible, rights-cleared and human-authorized book release|0|4|

## New non-chapter work

Each story includes bounded scope, evidence, dependencies, independent reviewer and handover requirements. Existing related work is reconciled before Chief makes any READY decision.

### R2-042-OFFICIAL-SYLLABUS: Verify official exam version, syllabus and pattern evidence
- Feature: F-EVIDENCE
- Scope: Complement US-07: locate actual official commission document/version/provenance; distinguish coaching outline from official authority; inspect relevant image-only pages via permitted OCR or real visual review, verify extracted text against page image; map actual units/topics and distinguish unknown exam pattern from practice design. Do not assert factory has never read any official document from one report.
- Acceptance: Actual issuer/date/version/source hash, PDF physical and printed page locators, read/OCR/visual evidence, verified exact claims and explicit unavailable/unread; different source reviewer checks. Coaching or uninspected image-only PDF cannot establish marks/word limits.
- Dependencies: None encoded; actual authority/current-input gates still apply.

### R2-042-SOURCE-REGISTER: Canonical source identity and coverage inventory
- Feature: F-EVIDENCE
- Scope: Extend existing source inventories, not new database: deduplicate hashes while preserving editions/rights/provenance; inventory unread/image-only/encrypted files and define per-source/topic applicability/read cursors.
- Acceptance: Existing-store adapter and migration preserves rows; actual source identity/edition/hash/rights/path; known unrelated/duplicate spans reasoned; restart cursor and positive/negative unread versus read tests; independent sample. No claim every inventoried PDF read.
- Dependencies: None encoded; actual authority/current-input gates still apply.

### R2-042-CLAIM-COVERAGE: Book-by-topic claim comparison and non-circular evidence ledger
- Feature: F-EVIDENCE
- Scope: Extend canonical claim/source ledger with SUPPORTED_PRESENT/missing/unsupported/conflict/unread and staged source-backed deltas. SUPPORTED_REPO is derived assertion, not independent factual verification. Trace manuscript-to-source lineage and preserve contradictions; integrate actual bounded Mak child returns under proper authorization.
- Acceptance: One real book/topic pilot with actual locators/current block/figure/answer hashes, KEEP versus missing delta, parent-child limits, independent source sampling, no double counting copied sources, interrupted resume and honest source sufficiency decision.
- Dependencies: R2-042-SOURCE-REGISTER

### R2-042-EXAM-CLAIMS: Reconcile unsupported exam-pattern claims across chapters
- Feature: F-COMPLIANCE
- Scope: Audit actual chapters/questions for purported current marks/word bands/PYQ authority. Link official evidence or clearly label practice design; no mandatory generic bands and no automatic mass rewrite.
- Acceptance: Versioned chapter/block finding list; current official authority where verified, otherwise scoped transparent practice labels; author-owned accepted patches and different factual/teaching retest. Preserve relevant explanations, do not impose replacement quotas.
- Dependencies: R2-042-OFFICIAL-SYLLABUS

### R2-042-ISOLATED-TESTS: Isolate test workspaces and preserve non-vacuous regression evidence
- Feature: F-COMPLIANCE
- Scope: Fix shared cache/negative-fixture collisions reported in H17; per-run unique temporary roots, deterministic input snapshots, cleanup scoped to owned paths and honest retention of failures.
- Acceptance: Two concurrent actual fixture runs cannot overwrite one another; injected bad claims still detected; original failure evidence retained; different reviewer reruns. Static success is not content acceptance.
- Dependencies: None encoded; actual authority/current-input gates still apply.

### R2-042-CLAIM-CONTRACT: Authoritative ownership, reservation and claim reconciliation
- Feature: F-OPERATIONS
- Scope: Reconcile actual READY+assignee, stale status and submitted reset hazards in existing service. Represent reservation separately from actual claim if needed; preserve true owner/state/events, dependency checks and cross-clone canonical serialization/fencing.
- Acceptance: Actual H19/H22/US15 incident dispositions and history, receiver-compatible migration, duplicate contenders one winning claim before writes, stale reservation/lease/restart negatives, no invented claim events or blind owner clearing.
- Dependencies: None encoded; actual authority/current-input gates still apply.

### R2-042-DISPATCH-GATE: Gate dispatch on actual chapter, scope and current input identity
- Feature: F-OPERATIONS
- Scope: Integrate reviewed040/041guards into actual authorized dispatcher; selected current mail/story/feature/manuscript/target/blueprint identity and explicit semantic scope review. Correct H19 INC versus tribal H22/H26 routing through superseding packet.
- Acceptance: Actual selected bad H19 packet blocked; current corrected packet independently revalidated; wrong academic scope despite matching filename caught by actual curriculum review; stale/renamed/dirty bytes stop; original mail/history preserved.
- Dependencies: R2-042-CLAIM-CONTRACT

### R2-042-MAIL-DIAGNOSTICS: Visible transport errors, durable publication and legitimate receipts
- Feature: F-OPERATIONS
- Scope: Keep existing mail service; explicit UTF8/schema validation and structured diagnostics instead of silently dropping malformed active stories/mail. Separate published/received/read/start/result/verdict; fix receiver-compatible aliases without fabricating identity.
- Acceptance: Malformed/missing-to/UTF16/network/duplicate cases visible, affected assignments fail closed, raw evidence preserved, actual origin push visibility and receiver ACK correlated, existing history retained; no daemon ACK counts as substantive model review.
- Dependencies: None encoded; actual authority/current-input gates still apply.

### R2-042-SCHEDULER-SAFETY: Contain scheduler over-broadcast and make lifecycle changes safe
- Feature: F-SAFE-WORKER-RUNTIME
- Scope: Investigate reported ten tasks/two conversation IDs; reconcile authorized actual session map. Replace broad top-level all-task DB rebind/enable with scoped guarded dry-run/approval/backup/rollback and one appropriate dedicated automation intake; no mandatory children or no-parent-thinking deadlock.
- Acceptance: Actual before/after task IDs and thread bindings, only approved rows changed, unrelated tasks untouched, import no mutations, duplicate/busy/approval/context/stop/rollback tests, real receiver output and independently reviewed bounded pilot; task count not worker count.
- Dependencies: None encoded; actual authority/current-input gates still apply.

### R2-042-FREE-CAPABILITY: Verify real free capabilities and capacity without exposing credentials
- Feature: F-SAFE-WORKER-RUNTIME
- Scope: Record permitted route/tool/child/image capability and bounded actual cost/availability proof, failures and CHILD_UNAVAILABLE fallback. Provider/model labels or HTTP200 alone do not prove future free execution; no key discovery or paid spillover.
- Acceptance: Redacted authorized capability receipt and actual local help/tool probe, explicit quota/error handling, no-charge guard/stop, child actual run evidence or unavailable and safe alternative, independent security review. No funded Cline fallback.
- Dependencies: None encoded; actual authority/current-input gates still apply.

### R2-042-SAFE-INVOCATION: Prove one safe real task invocation and recovery
- Feature: F-SAFE-WORKER-RUNTIME
- Scope: Extend existing US-13/session routes and R2-038 alert, not parallel queue. Bind actual conversation identity, protect drafts/busy/approval/focus, durable dedup and actual receiver output; route real authorized task through claim then different review.
- Acceptance: One actual task complete with input/output hashes, real worker and independent reviewer; wrong target/duplicate/restart/offline/locked/quota failure safe; actual stop control; no localhost browser API misuse or simulated workers.
- Dependencies: R2-042-SCHEDULER-SAFETY, R2-042-FREE-CAPABILITY, R2-042-CLAIM-CONTRACT

### R2-042-CROSS-CHAPTER: Reconcile book-wide chronology, concepts and chapter boundaries
- Feature: F-BOOK-ASSEMBLY
- Scope: Use current chapter candidates to detect duplicate/contradictory dates/names/maps/definitions and prerequisite handoffs across Ancient/Medieval/Modern/MP; shared stable IDs, links, glossary/index entries and evidence lineage.
- Acceptance: Actual cross-chapter conflict/dependency report, attributed sources and owner-scoped accepted corrections with current-byte non-author retest; no circular corroboration, no missing topic hidden by headings.
- Dependencies: R2-042-CLAIM-COVERAGE

### R2-042-BOOK-ASSEMBLY: Reproducible approved-manifest book assembly and navigation
- Feature: F-BOOK-ASSEMBLY
- Scope: Assemble exact selected chapter/assets revisions with provenance manifest and accepted cross-links, search/index/navigation and staged/served identity; retain H16 legacy/v2 selection as actual explicit decision. Reuse CONTENT-EXPORT.
- Acceptance: Repeat same manifest builds same content; missing/renamed/stale asset/chapter fails visibly; serving maps to declared bytes; no regression of approved chapters, no silent inclusion of unaccepted staging; actual Owner-readable artifact.
- Dependencies: R2-042-CROSS-CHAPTER, R2-034-CONTENT-EXPORT

### R2-042-BROWSER-AT: Actual book browser and assistive-technology verification
- Feature: F-ACCESSIBLE-RELEASE
- Scope: Test real assembled pages/Studio interactions with keyboard, meaningful reading order, headings/landmarks, alt/text twins, contrast, mobile layout, persistence and appropriate actual assistive technology.
- Acceptance: Named environment/tool/versions/actual page hashes, reproducible checks and user-visible evidence, different reviewer and defect dispositions; jsdom/build/HTML presence never substitute; unavailable actual AT remains NOT_RUN.
- Dependencies: R2-042-BOOK-ASSEMBLY

### R2-042-PRINT-EXPORT: Actual print/PDF export and page inspection
- Feature: F-ACCESSIBLE-RELEASE
- Scope: Print/export declared current assembled artifact; inspect page breaks, table/figure clipping, text size/contrast, reading order/navigation as applicable; scope print assets with rights.
- Acceptance: Actual generated print artifact/version and inspected-page log with representative plus risk-focused coverage, defects repaired and independently retested; CSS presence not print acceptance.
- Dependencies: R2-042-BOOK-ASSEMBLY

### R2-042-RIGHTS-REVIEW: Book-wide rights, provenance and attribution clearance
- Feature: F-ACCESSIBLE-RELEASE
- Scope: Consolidate existing per-source/image rights, generated-illustration labels and permitted quotation limits; verify licenses before external code/asset copying; no blanket assumption repository file equals reusable.
- Acceptance: Every released externally sourced asset/extract has declared provenance/license/permission or approved replacement/removal; factual visual and accessibility review separate; current manifest and independent review.
- Dependencies: None encoded; actual authority/current-input gates still apply.

### R2-042-HUMAN-RELEASE: Authorize exact complete book release with honest remaining limits
- Feature: F-ACCESSIBLE-RELEASE
- Scope: Consolidate all chapter exit packets and book integration/source/teaching/rights/browser/AT/print gates into actual authorized human release decision. No story counter alone can release the book.
- Acceptance: Actual named authorized human, exact chapter/asset/export manifest, independent gate receipts, remaining issues disposition and rollback/revocation; any required unavailable essential gate blocks. Distinguish publication/demo/review candidate from accepted finished book.
- Dependencies: R2-042-H01-COMPLETE, R2-042-H02-COMPLETE, R2-042-H03-COMPLETE, R2-042-H04-COMPLETE, R2-042-H05-COMPLETE, R2-042-H06-COMPLETE, R2-042-H07-COMPLETE, R2-042-H08-COMPLETE, R2-042-H09-COMPLETE, R2-042-H10-COMPLETE, R2-042-H11-COMPLETE, R2-042-H12-COMPLETE, R2-042-H13-COMPLETE, R2-042-H14-COMPLETE, R2-042-H15-COMPLETE, R2-022-H16-EXACT-RETEST, R2-042-H17-COMPLETE, R2-042-H18-COMPLETE, R2-042-H19-COMPLETE, R2-042-H20-COMPLETE, R2-042-H21-COMPLETE, R2-042-H22-COMPLETE, R2-042-H23-COMPLETE, R2-042-H24-COMPLETE, R2-042-H25-COMPLETE, R2-042-H26-COMPLETE, R2-042-H27-COMPLETE, R2-042-H28-COMPLETE, R2-042-BOOK-ASSEMBLY, R2-042-BROWSER-AT, R2-042-PRINT-EXPORT, R2-042-RIGHTS-REVIEW, R2-042-EXAM-CLAIMS

## Chapter exit map

These are aggregate evidence decisions, not automatic approval or a fixed author task quota. Source-led decomposition remains open.

| Chapter | Existing feature | Exit record | Treatment |
|---|---|---|---|
|H01|F-H01-CHAPTER|R2-042-H01-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H02|F-H02-CHAPTER|R2-042-H02-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H03|F-H03-CHAPTER|R2-042-H03-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H04|F-H04-CHAPTER|R2-042-H04-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H05|F-H05-CHAPTER|R2-042-H05-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H06|F-H06-CHAPTER|R2-042-H06-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H07|F-H07-CHAPTER|R2-042-H07-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H08|F-H08-CHAPTER|R2-042-H08-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H09|F-H09-CHAPTER|R2-042-H09-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H10|F-H10-CHAPTER|R2-042-H10-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H11|F-H11-CHAPTER|R2-042-H11-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H12|F-H12-CHAPTER|R2-042-H12-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H13|F-H13-CHAPTER|R2-042-H13-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H14|F-H14-CHAPTER|R2-042-H14-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H15|F-H15-CHAPTER|R2-042-H15-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H16|F-H16-CONTINUATION|R2-022-H16-EXACT-RETEST|REUSE existing exact retest|
|H17|F-H17|R2-042-H17-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H18|F-H18-CHAPTER|R2-042-H18-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H19|F-H19-CHAPTER|R2-042-H19-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H20|F-H20|R2-042-H20-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H21|F-H21-CHAPTER|R2-042-H21-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H22|F-H22-CHAPTER|R2-042-H22-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H23|F-H23-CHAPTER|R2-042-H23-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H24|F-H24-CHAPTER|R2-042-H24-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H25|F-H25-CHAPTER|R2-042-H25-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H26|F-H26-CHAPTER|R2-042-H26-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H27|F-H27-CHAPTER|R2-042-H27-COMPLETE|New proposed aggregate exit; reuse underlying work|
|H28|F-H28-CHAPTER|R2-042-H28-COMPLETE|New proposed aggregate exit; reuse underlying work|
