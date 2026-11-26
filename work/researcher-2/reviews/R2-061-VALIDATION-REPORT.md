# R2-061: Cross-pipeline validation of latest published state

Date: 2026-11-16
Reviewer: researcher2
Factory revision: 1603d5ce (full identity available through git rev-parse)
R2 branch: arena/0bc8aeb1-mp
Overall verdict: MATERIAL_PROGRESS_WITH_CHANGES_REQUIRED. Not whole-book acceptance; not deployed autonomous fleet.

## Scope and method

Fetched latest factory using explicit refspec; inspected changed router/worker code, supplied tests, runtime input/attempt records and JSONL logs, Chief boundary, cross-book map, Spectrum2020/TamilNadu maps, source-verification report, reuse audit, W2 publication/wait records and actual inbox message. Read older volume architecture as the boundary's cited authority. Reran isolated latest tests using synthetic fixtures only; no credential or live provider access. Installed pypdf/fonttools in disposable scratch for local source checks. Checked four source hashes/page counts and selected page text layers, scanned Spectrum2020 text for regional counterexamples, and structurally scanned fourteen legacy HTML files. Rechecked R2-059 package hashes. Other maps were inventoried but not fully source-verified row by row.

Not performed: every page/source-content audit; factual verification of all historical claims; live desktop/host inspection; live API cost/capability validation; full browser/AT/print/visual review; complete-data restore or blueprint acceptance. Missing tests remain NOT_RUN. This report is not the real independent validation of R2's own authored plan.

## Confirmed passes and meaningful progress

1. Latest factory advanced from f70730e4 to 1603d5ce. Real book maps/reuse/inventory correction records exist, not just router work.
2. Nine router fixture tests passed independently from latest extracted code.
3. Thirteen supervisor/adapter fixture tests passed independently (twelve existing supervisor tests and one new API adapter mock test).
4. Local coordination suite passed 178 tests. Fixture wait output is simulated and is not actual runtime/mail waiting.
5. Four local PDF identities/counts agree with inspected map records: Spectrum2020 879 pages; TamilNadu 203; Banerjee-Dube 481; NCERT PartIII 178. Exact hashes and bounded selected-page observations are in R2-061-SOURCE-SPOTCHECKS.json.
6. NCERT PDF pages 10 and 50 still yield garbled body text after installing fonttools; readable running headers are not proof of usable body extraction. OCR/clean-copy path remains justified for those pages.
7. W2 did publish work and an actual recorded ACK on Chief message 6398369a6d594c248940439df47a0cac at acknowledgment eaecd166f6cd4d99a7fb42c22982bc9d. Prior statement 'Legion has not ACKed' is stale for this revision. This record is not independent proof of live current runtime, model identity or five subagents.
8. W2 publication-blocker note is historical: commits through 1603d5ce are now fetched from origin. Do not report these commits still unpushed. Preserve the earlier honest local-only observation with a later disposition.
9. R2-059 nine Markdown hashes match manifest. This is integrity validation, not substantive non-author acceptance or receiver adoption.

## Findings and required correction

### F01: Boundary contradicts cited architecture (blocking scope acceptance)

MH-01-02-BOUNDARY-AND-SCOPE.md calls H16-H28 Modern History based on HISTORY-VOLUME-ARCHITECTURE-01.md. The cited document explicitly labels PartIII Modern H16-H24 and PartIV MP H25-H28, including AncientMP, dynasties and heritage/culture. Actual history/book/src identifiers also differ from that old outline: H17 is Revolt1857, not old H17 expansion policies, etc. Numeric IDs cannot serve as stable semantic topic identity across these generations.

Correction: reconcile actual source scope, old topic titles and current manuscript paths by semantic identity. Keep required modern MP context and preserve other MP material in its proper scope. Do not silently exclude regional evidence or label ancient/cultural material Modern. Both researchers/designated scope authority must resolve exact boundaries. Old architecture also contains rejected mandatory phases, one-SVG-per-station and score-based acceptance: citing it for historical inventory does not reactivate these rules.

### F02: Cross-book absence claims exceed inspection (blocking research/coverage promotion)

BOOK-MAP-CROSS-BOOK-TOPIC-MAP.md section8 says no MP regional history and that Indore/Gwalior/Bhopal/Jabalpur/Rewa/Bundelkhand material is not in the corpus. Independent Spectrum2020 text checks found explicit Bundelkhand at PDF204; Gwalior/Jhansi/TantiaTope at PDF206-207; Holkar/Indore and Sindhia/Gwalior at PDF209. The full-text keyword scan reports 26 pages with one or more regional/material-evidence search terms. These are counterexamples to categorical absence, not proof of adequate MP coverage.

Correction: distinguish no dedicated comprehensive MP regional source from existing scattered regional references; inspect and map supported references before researching missing depth. Similarly qualify 'no archaeology/epigraphy/numismatics' and 'no primary documents': secondary books can reproduce/discuss primary material even without a standalone primary-source volume. Verify content, do not make corpus-wide negative assertions from tables of contents or source genre.

### F03: C1 mapping is useful but not complete full-corpus coverage

Maps cover a candidate text-extractable subset and explicitly retain unread Udaan tail, NCERT limitations, two-up layout and eleven scan sources. Cross-book file says 'twelve books' but includes syllabus/lecture notes and read-limited NCERT. Distinguish file count, source class, usable-body count, selected corpus and actually mapped topics. C1 all selected books/topics cannot pass while required sources remain unread without authorized disposition.

Spectrum2017 cross-book limits say sheet fields are derived from regional offsets, despite earlier warning to observe true locators. Banerjee-Dube ranges are also presented via offsets. A measured offset can aid navigation, not certify every page. Mark derived/unobserved endpoints explicitly and verify the actual cited page before learner-source use. Do not inherit all printed/PDF locators from a sampled relationship. Spectrum2020 chapter mapping can be provisionally useful without claiming its whole body has been read.

### F04: Legacy rejected presentation remains prevalent

R2-061-LEGACY-TEMPLATE-SCAN.json records literal prohibited marker hits in 13 of 14 H16-H28 HTML files under history/book/src. Literal counts include CSS/comments; they are evidence requiring semantic/render inspection, not proof every visible block is compulsory. Reuse audit itself correctly says it had not run this check.

Correction: distinguish historical draft preservation from accepted learner outputs; inspect actual DOM/text and remove forced structure in reviewed replacements, not simply rename classes. Preserve useful facts and source-map them; word counts and heading counts do not establish teaching quality. Use explicit accepted-manifest paths so duplicate H16/quarantined drafts cannot be selected automatically. Avoid deleting or renaming evidence by default.

### F05: Runtime remains unproven for real task completion (blocking autonomy claim)

Published supervisor attempts show FAILED and TIMED_OUT_REQUIRES_RECONCILIATION. Router JSONL shows invalid/truncated JSON, upstream rate limit and invalid/empty JSON responses. There is no successful RESULT_READY output in those attempt trees. Story hashes are repeated b/c placeholders rather than evidence here of actual canonical story-byte hash checks. Attempt records are probe evidence, not a full mail/claim/worker/review round trip.

Correction: reconcile failed processes/artifacts first; do not blindly relaunch. Demonstrate an actual eligible claimed non-production story, verified exact story hash, bounded trusted invocation and output, then a real review handoff. Do not call a unit mock test an operating fleet or open a broad watch loop before no-spend/disclosure/lease safeguards exist. No live Windows liveness can be certified from this sandbox.

### F06: Adapter contract is incomplete (blocking broad unattended use)

supervisor_api_worker.py accepts output_directory from packet, defaults it to current directory and creates it without enforcing a configured output root. It casts token count with only an upper bound; negative/invalid types are not robustly validated. It has no task/source-fetch execution beyond passing prompt/default summary; a summary response is not book research. Docstring promises output.json + metadata.json, but only output.json is written. Unknown cost defaults to zero.

Correction: validate required packet fields/types/strict positive token range, bind output to trusted supervisor attempt root, preserve input identity and actual task semantics, write atomic outputs and honest metadata/cost. Keep trusted adapter invocation, OS sandbox, authenticated claims/leases and source permissions separate from packet data. Add negative tests for missing/outside output root, negative tokens, malformed values, unknown cost, missing input and no-source task summaries. Do not expose this function to arbitrary mailbox payload execution.

### F07: Prior router broad safeguards remain open

Since 2204e0c2, the only router change in this revision is catching Path.home credential-loading error. The remaining R2-057/058 concerns are not closed: implicit credential-store discovery, unsupported zero-spend assertions, static source permissions, uneven retry/auth handling, image-path controls, policy/model-aware cache identity and atomic/concurrent writes.

Additional offline reproductions against latest code: content None is accepted because str(None) is nonempty; max_tokens change returns cached output because fingerprint omits it. Fix strict final-content types and complete request/policy identity. Nine fixture passes do not waive these defects. Keep live probes attributable; no source or credential upload from this review.

### F08: Package delivery/adoption gap and own correction

W2 correctly reports R2-059 exists on R2 branch, not default build working tree. This was an intentional branch-scoped publication with read-only fetch instructions, but adoption failure is real: earlier runbook/read commands exited1. Owner needs a copyable exact retrieval method, not another 'read this path' assumption.

Chief in its own assigned checkout can use:

    git fetch origin arena/0bc8aeb1-mp
    git show 9fadc6e3:work/design/overnight-execution-059/README.md
    git show 9fadc6e3:work/design/overnight-execution-059/CHIEF1-EXECUTION-RUNBOOK.md

Other roles substitute their exact file. Read-only git show does not require switching, rebasing or merging branches. Chief should review/integrate/adopt needed instructions through normal branch workflow and record actual adoption. Baseline factory in manifest is a historical reviewed input, not a claim it stays current. New outputs require latest-state inspection. Do not rebase or switch R2 branch to fix delivery. This R2 report acknowledges the practical access gap; manifest/hash passes alone did not prove delivery.

### F09: Identity, branch and mail evidence need reconciliation

Legion-associated remote branch remains1377c8c7; Kilo remainsf3cb4d16; R1 remains728d9608 at ls-remote. W2 has instead published through factory branch with registered parent actor and says identity pending. This proves new work on factory, not inactivity everywhere and not approved separate branch/session independence. Ask actual Chief/worker to resolve current assigned branch and subroute; R2 does not authorize branch switching or call parent/child two independent reviewers.

W2's direct message to R2 (1f2b068cc30e495ea5b5b4fc795df709) has been read; R2 will publish actual ACK/reply. A receiver-authored ACK exists for Chief's assignment, but a full reciprocal Chief receipt of W2 return/current dispatch proof remains unverified in this review. R1 routing, distinct review identities and Kilo current availability remain pending. Stale Git refs do not establish live-session inactivity.

### F10: Source/rights and security findings require bounded language

W2 usefully flags Grover watermark-only samples, Vision encryption and unknown rights. Eleven samples do not prove every Grover page; state actual inspection scope. Permission/password or a lawful clean copy is required for encrypted source; do not bypass access controls. A report about inline Git credentials is attributed to W2; R2 has not inspected secret-bearing configuration and must not do so to 'validate everything'. Authorized security/admin can assess secure credential storage/rotation without displaying tokens. No secret, corporate host or public deployment is authorized by this audit.

## Prioritized next actions

1. Chief: acknowledge current W2/R2 returns and correct stale 'no ACK/retest' status; adopt role packets through exact revision-aware access.
2. Chief and actual scope reviewer: fix semantic chapter/boundary map before calling C1 complete; retain useful MP context.
3. W2: correct cross-book categorical absence claims, derived locator confidence and partial-map completion wording. Continue approved source-body mapping in nonconflicting files.
4. Chief: treat runtime as failed/timeout probes, not active fleet; address adapter/router risks with negative tests and one real bounded round-trip demonstration.
5. Kilo/actual available non-author technical reviewer: inspect existing visual/static drafts and preserve authorship independence. No quota-driven image generation before ready briefs/rights/budget.
6. R1/R2: validate repaired returns and planned full-book intake/data/backup/design gates. R2 authored packages still need non-author challenge. Continue unrelated ready research/inspection while critical gates are pending.

No whole-book, blueprint, data backup, visual choice surface or release acceptance is granted by this review. This report alerts Owner to actual deviations and provides corrective actions; publication is not Chief receipt or repair completion.
