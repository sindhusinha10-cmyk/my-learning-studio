# R2-073: Actual stage artifacts, acceptance and missing UI drilldowns

Date: 2026-11-16
Reviewer: researcher2
Factory inspected:35ac7ea3; branch snapshots in R2-073-STAGE-ARTIFACT-INVENTORY.json
Method: explicit fetch of five producer branches, enumerate exact stage JSON files and status fields, inspect MH01 complete-data/step3 validation, source index and actual UI/API source. No source-factual audit or Owner localhost runtime certification in this turn.

## Counts: artifacts are not accepted completion

| Candidate chapters | Step1 maps + producer validation | Step2 OurData + producer validation | Step3 CompleteData + producer validation | Independently accepted through Step3 |
|---|---|---|---|---|
| MH01..04, squad1-v2@2d260ddc |4|4|4|0|
| MH05..08, squad2@43445d82 |4|4|0|0|
| MH09..12, squad3@fcec2602 |4|0|0|0|
| MH13..16, squad54@d6709395 |4|0|0|0|
| MH17..20, squad54@d6709395 |4|4|0|0|
| UNIQUE TOTAL |20|12|4|0|

All enumerated producer validation files have independent_acceptance=PENDING. MH20 Step1 in current UI's configured squad54 snapshot is BLOCKED_MISSING_CORPUS; MH18/19 also label open gaps. Thus20 map files must not be described as20 completed chapters. Four Step3 files are real draft evidence, not four finished teacher-style chapters. MH01 has claims, source inspections, resolved/open gaps and a step3_teaching_blueprint/visual slots; its producer reports remaining substantive gaps and OCR_PENDING. Full end-to-end faithful extraction, final readable teaching and independent acceptance are not proven by that filename.

Separate lane5@90cb7d50 also has4maps+4OurData and validation but NO CompleteData. It overlaps MH17..20, so do NOT add it again. Current UI selects squad54 rather than that lane5 ref; reconcile revision precedence and conflicts explicitly, never newest-timestamp-wins. Source maps span sources, so unique chapter counts cannot yield number of books completed. Source index contains25modern PDFs plus missingMP placeholder, but no validated book-wide closure or approved per-book full extraction ledger was established. Number of source books independently established through all three stages by this inspection:0. That is a statement of accepted evidence, not zero work or zero useful scanned pages.

## Actual UI gap

Existing route /subject/history/modern fetches /api/modern-history. Page shows source/chapters/lanes/events tabs, stage states, claim counts, candidate headings, blockers and limited producer metadata. Events are explicitly static saved records, not live token streams.

API loads full raw documents internally but RETURNS SUMMARIES: source-map boolean, producer checks/limits, OurData claim count/hash and CompleteData boolean. The page does not expose full source map, OurData text, CompleteData teaching/claims, full stage2/3 validation reports or revision-bound input/output drilldowns. Therefore the requested readable stage-results/validation workbench is only PARTIALLY IMPLEMENTED. An HTTP200, page badge or hasCompleteData cannot substitute for readable output/review evidence. These are code-inspection findings, not a claim that the actual Windows app rendered or failed in this Linux sandbox.

Branch refs must be fetched by integrator using actual authorized transport. UI reads whatever local remote-tracking refs exist and does not inherently fetch fresh publication; lastRefreshed timestamp is response time, not worker's last activity. Display actual source revision/observation time and fetch errors separately. Current local-first API selection may hide newer remote revisions once local s1/s1Val exists: reconcile explicit version precedence. Missing/invalid JSON must have diagnostics rather than silent absence interpreted as never-started. Do not turn producer validation PASS into non-author acceptance.

## Reuse actual earlier architecture, not another invented process

Opened architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md at35ac7ea3. It names Claude/Kimi inputs architecture/rag claude for webapp.md and architecture/kimi for webapp.md and earlier R2 source evidence. Its authority order is opened page for facts, committed ledger for process and approved charter for scope; its ASK/GATHER/WRITE/CHECK/RELEASE loop requires questions/outcomes, evidence, claim-to-passage mapping, revision-bound independent review and static offline/print proof. Reuse these questions/conditions and map to Owner's latest Step1/2/3 sequence; do not treat its older five-POC release scope as authorization to replace whole ModernHistory scope. Owner latest corrections override conflicting historical quotas/layouts.

Required visible stage contract:

| Stage | Actual input | Readable output | Validation input and output | Gate/conditions |
|---|---|---|---|---|
|1:Sources+TOC/skeleton|Selected source/edition/hash, inspected page/region ranges, syllabus/learner questions and old draft inventory|Book-topic coverage matrix, proposed chapter/topic/subtopic/headings, observed locators, unread regions and source disagreements|Exact output revision + source pages -> non-author coverage/locator/omission findings, improvement critique, repairs/retest|All selected required regions accounted for; unread/access blockers resolved or explicitly authorized scope disposition; independent review and Owner TOC decision; no automatic closure from filename|
|2:Extract+place OurData|Approved Step1 and accessible source PDFs/figures/tables; extraction tool/settings|Immutable per-book Markdown+block/page ledger; exact original block placement by heading with book identity; manifest and restore evidence|Page images vs extraction and blockIDs/hashes vs placements -> fidelity findings, unresolved/exclusion accounting, semantic placement and independent restore review|OCR accuracy/reading order/qualifications checked; source accounting complete; original frozen; no unresolved necessary placements; verified backup; do not empty source files|
|3:Research+teacher draft|Verified OurData snapshot, gap/research plan, MP/context and relevant dated current affairs, prior Claude/Kimi/R2 draft ideas|Verified CompleteData snapshot, original teacher-quality explanation, claim/qualification/disagreement links and planned SVG/image slots|Exact draft+source/claim/backup map -> factual/omission/current-affairs/pedagogy findings, independent improvement alternatives, repair/retest|No fabricated facts/dialogue; essential qualifications in prose; claims traceable; no banned boxes; consequential failures repaired; independent decision and Owner pilot approval before scale-out|

Each UI stage must answer: What learner question/outcome? Which exact inputs? Who/which actual model/session? What actually ran? What text/table came out? Which source proves it? What was NOT inspected? Who independently checked exact revision? Which criterion PASS/FAIL/BLOCKED/NOT_RUN? What did critic suggest? What changed? What remains? Who authorized progression? Inputs, full outputs and reports need safe internal render/download links, not just paths/booleans. Attach source rights/disclosure and privacy limits; public/static export must not expose complete copyrighted book dumps. Final teaching remains static readable/offline/print-compatible; dynamic workbench is not a new factual authority.

## Immediate handoff to Chiefs/Kilo

1. Preserve real artifacts and actual source review queue, no claim zero work. No Step3 completion until review/teaching conditions established. Four producer Step3 drafts created before book-wide gate remain unpromoted, not retroactive authorization.
2. Integrate safe revision-bound read-only artifact viewer for ALL stage inputs/results/validation reports and critic/repair history. Resolve overlapping lane5 source precedence. No fake live AI stream or new competing application.
3. Review remaining source locators/regions rather than responding only with claim counts. Structured repairs of Chief2 audit findings still need actual output/retest.
4. Process question in new mail d7409f3b3d8840ddbf0959a39cab6f0b: no new mandatory GSD/BMAD/SpecKit ceremony introduced by this review. Reuse useful existing question/outcome/evidence/review contracts from actual architecture; retain any actual repository/Owner-mandated artifact requirements. New frameworks do not solve missing source results or UI drilldowns. This is scoped workflow advice, not override of unseen instructions.

Evidence JSON companion records all exact inspected branch revisions and per-file producer states. Raw source facts/current-affairs claims were NOT independently verified here. This review itself is subject to non-author review; R2 cannot accept own architecture/UI contract as implementation proof.
