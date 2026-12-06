# Step 0 Stories, Acceptance Criteria and Test Cases (US/AC/IQ/TC suite)

Module: Step 0 (Source Library, Inventory and Deterministic Conversion)
Author: AUTHOR subagent session (evidence author, not a validator)
Companion automated suite: `step0/test_story_acceptance_s0.py`
Verdict vocabulary used below is the one defined in
`work/factory/manuals/07-STAGE-CRITERIA-register` (`PASS`, `FAIL`, `BLOCKED`,
`NOT_RUN`, `PENDING`); no verdict in this document is an acceptance decision.
An independent validator must inspect the exact revision of the suite and the
Step 0 code before recording any of those words.

## 1. Scope and observed sources

Every path is relative to the repository root `F:/Code by Akshat/mppsc` unless
marked as untracked runtime state. Each row states the concrete fact taken
from the file during this inspection.

| # | File inspected (real path) | Concrete fact taken from it |
| :--- | :--- | :--- |
| 1 | `work/factory/manuals/07-STAGE-CRITERIA-REGISTER.md` | Defines C1-01..C1-12, C2-01..C2-12, C3-01..C3-12 and X-01..X-06 plus the five verdict words; it contains no Step 0 rows, which is why this suite proposes `C0-xx` ids (Section 3). Gate rule 4: build success and HTTP 200 are technical signals only and close no stage. |
| 2 | `work/factory/manuals/teaching-style/HISTORY-TEACHING-STYLE-MASTER-SPEC.md` | Section 10 splits implementor questions from independent validator gates, including "zero U+2014 and U+2013 in the authored Markdown/HTML/SVG" and producer/reviewer separation. |
| 3 | `work/factory/manuals/teaching-style/BOOKSTAWA-TEACHING-METHODOLOGY.md` | Frame-based clarity and "zero isolated dates" are Step 3 authoring concerns; for Step 0 it only supplies the intake/notes reader context, no gate rows. |
| 4 | `work/factory/manuals/teaching-style/MASTER-QUESTION-AND-PLACEMENT-REGISTER.md` | Section 1 puts Step 0 questions in `protocol for ai/STEP0-VALIDATION-PROTOCOL.md` and Chief briefs R2-093/R2-096; core question 3: native extraction, local OCR and `BLOCKED_ENCRYPTED` states must be "reported honestly without false completion"; core question 4 names `step0/test_step0.py` and `test_browser.cjs`. |
| 5 | `mppsc new nov/protocol for ai/STEP0-VALIDATION-PROTOCOL.md` | Five validation questions; page ledger must "account for all pages exactly once"; "empty extraction is not a verified blank page"; persist PASS/WARNING/FAIL/NOT_CHECKED per check; "no opaque 98-percent quality badge"; encrypted/unsupported sources are explicit blockers. |
| 6 | `mppsc new nov/testing/USE-CASES-AND-TEST-CASES.md` | UC-01/UC-02 scope Step 0 catalog routes and "encrypted PDF non-bypass"; its TC-01 documents an expected 229 books / 227 with verified `book.md` and TC-02 requires encrypted Vision books to never be `md_ready=true`. These are the document's claims, not verified counts. |
| 7 | `mppsc new nov/testing/run_all_tests.py` | Runner sets `PYTHONPATH` to the package root, has a guarded `--alluredir` (only when the `allure_pytest` plugin is importable; it is not installed here) and converts `junit.xml` to Allure result JSONs; `--full` lists fixed step0 unit files and does not yet include this new suite file. Note: this file was being edited concurrently by another session during inspection, so treat its line content as drifting. |
| 8 | `mppsc new nov/step0/server.py` | Standard-library HTTP server. Catalog ids are `sha256(str(resolved_path))[:24]` (line 738); routes `/api/pipeline/status` and `/api/pipeline/subject-status` share `pipeline_status` (line 2143); `/api/pipeline/reports` (GET line 1604, POST line 2311); intake `POST /api/intake/suggest-subject` and `/api/intake/assign` in JSON (lines 2334, 2357) and multipart (line 2226) forms; all POSTs require `X-Step0-Token` (line ~2219, 403 fail-closed); batch validators compute `accepted_90 = pct >= 90.0` at lines 2599 and 2738. |
| 9 | `mppsc new nov/step0/subject_pipeline.py` | `normalize_status` never guesses a pass ("MISSING" from silence); `BLOCKED` is in `FAIL_WORDS`; `GateLedger.record` raises unless a PASSED/FAILED status or `ok` is present; `record` persists through `audit_log.save_report(..., subject_id=...)`; `step_view` marks a step PASSED only when all three report kinds are PASSED and downstream steps LOCKED; `read` flags tampering by re-hashing the stored report body; `build` derives per-subject `books_total`, `books_eligible`, `encrypted_count`, `books_with_md` and `percent = with_md/eligible`. |
| 10 | `mppsc new nov/step0/audit_log.py` | `save_report` (line 211) writes `runtime/reports/subjects/<subject_id>/<step>/<kind>/<id>.json` plus a same-id Allure-style `.html`, prepends `reports/index.json` with a SHA-256 of the JSON bytes, and derives the persisted `ok` flag from `ok`, else `accepted_90`, else `verdict == ACCEPTED`. `get_report` (line 294) only looks in the flat `runtime/reports/` directory. |
| 11 | `mppsc new nov/step0/book_index_loader.py` | Reads `runtime/step0/book_md_index.json` (that file is ABSENT in this checkout at inspection time) and otherwise rebuilds an equivalent index from `jobs.json` where "the most recent COMPLETED job per book wins" and `by_subject` buckets use the first path segment. |
| 12 | `mppsc new nov/step0/validation_runner.py` | `ENCRYPTED_BOOK_IDS = frozenset({'c38db46907ebdd9b78be7d9d'})` (line 50) with a comment that an earlier wrong id made the guard never fire; `validate_book` returns verdict BLOCKED with `blocked_reason` ENCRYPTED before reading any transcript; READY needs `total_score >= 85` with no dimension below 70; page checks reconcile declared sheets, markers and the ledger count. |
| 13 | `mppsc new nov/step0/notes_ingest.py` | PDF intake verifies the `%PDF-` magic inside the first 1024 bytes of bytes (never the declared content type), stores under `sources/pdfs/<subject>/`, `ingest_text` stores notes under `sources/notes/<subject>/`, subject slugs are regex-bounded and paths are verified inside the project root; `detect_subject` is a keyword guess that the operator must confirm. |
| 14 | `mppsc new nov/step0/intake_assist.py` | `suggest_subject` returns `method: "keyword"` by default and only upgrades to `method: "ai"` when the free-model router answers with valid JSON whose subject resolves in the registry; unknown AI subjects keep the keyword answer and record it in `reason`. |
| 15 | `mppsc new nov/step0/test_step0.py` | Existing worker-level suite (native extraction, blank-page ledger, watermark/encrypted PDF "not success", restart/interrupt honesty, symlink guards); it imports `server.Store` and `worker.execute` directly. |
| 16 | `mppsc new nov/step0/test_vault.py` | Vault seal/unlock/rate-limit/tamper suite plus its own zero-dash check over source and tests. |
| 17 | `mppsc new nov/step0/test_book_index_and_validation.py` | Already proves: guarded id is in `ENCRYPTED_BOOK_IDS`; a COMPLETED guarded fixture still yields BLOCKED/ENCRYPTED with score 0; index fallback from jobs; `run_modern_validation` writes per-book JSON plus summary (all with tmp-path monkeypatching). This new suite therefore focuses on reconciliation math, gate ledger, persistence and HTTP contracts. |
| 18 | `mppsc new nov/step0/test_server_routes.py` | Proves route-level behavior over an in-process 127.0.0.1 server with tmp PROJECT/RUNTIME monkeypatching (vault unlock, step0 ingest note routes, later-step routes). |
| 19 | `mppsc new nov/step0/test_subject_pipeline.py` | Proves subject count independence, period non-collapsing, scoping, three-report gate, tamper detection and custom subject directories at unit level. |
| 20 | `mppsc new nov/step0/test_subject_api.py` | Proves `/api/state`, `/api/catalog`, `/api/pipeline/status`, `/api/pipeline/subject-status`, `/api/pipeline/reports` and intake routes end-to-end. During this inspection `python -m pytest step0/test_subject_api.py -q` FAILED with `NameError: name '_EXCLUDED_DIRS' is not defined` at `step0/server.py:720` (see Section 7); that suite is currently red for reasons outside my two files. |
| 21 | `mppsc new nov/runtime/step0/catalog.json` (untracked runtime state) | Entry `c38db46907ebdd9b78be7d9d` has title `Vision_2021_Modern_History`, path `F:\Code by Akshat\mppsc\history\resource\modern\Vision_2021_Modern_History.pdf`, `bytes` 5329981, `missing` false; the id equals `sha256(entry.path)[:24]`. 206 catalog entries present at inspection. The PDF itself was NOT opened during this inspection (only stat metadata). |
| 22 | `mppsc new nov/runtime/step0/book_md_index.json` | ABSENT at inspection time, so `book_index_loader` currently falls back to `jobs.json`; the "229/227" figures in row 6 cannot be asserted from this checkout and are not hardcoded in any test here. |
| 23 | `mppsc new nov/runtime/step0/validation_reports/modern_validation_summary.json` (untracked runtime state) | Currently reports `total_books: 0` with an empty `verdict_counts`, so no persisted Modern History validation run exists in this checkout yet. |
| 24 | `mppsc new nov/prompts/DEEPAI-USER-STORIES-AC-AND-TESTCASES-PROMPT.md` | The dispatch brief for this suite: C0 must cover per-subject PDF/MD reconciliation, the guarded encrypted id marked BLOCKED, `>=90%` test pass, Allure HTML plus JSON persisted via `audit_log.save_report`, and the `subject-status` plus intake endpoint contracts. It also states Modern History has 25 PDFs on disk; a directory listing of `history/resource/modern` returned 25 PDF file names at inspection. |
| 25 | `tools/verify_zero_dash.py` and `tools/nodash.py` (repo root `tools/`) | Exist and are invoked by `run_all_tests.py --full`; used here only to re-check the two deliverables. |

## 2. User Stories

- US-S0-01. As a [Owner], I want [every source PDF to carry a stable catalog identity (id, title, path, bytes) whose derivation is reproducible] so that [the measured outcome is: any tool can recompute the id from the path string and confirm the entry, as proven by TC-S0-01, without ever opening encrypted content].
  Measure of success: recomputed `sha256(path)[:24]` equals the stored id for the guarded entry; zero file-body reads of the encrypted PDF.
- US-S0-02. As a [Validator], I want [the encrypted Vision_2021_Modern_History source to be structurally incapable of reaching a READY or md_ready state] so that [the measured outcome is: validation returns verdict BLOCKED with reason ENCRYPTED even against a perfectly shaped completed transcript fixture (TC-S0-02, TC-S0-03)].
  Measure of success: guarded verdict set contains exactly the one catalog id and BLOCKED cannot be overridden by fixture quality.
- US-S0-03. As a [Owner], I want [per-subject PDF-versus-Markdown reconciliation] so that [the measured outcome is: books_total equals eligible plus encrypted per subject, books_with_md counts only ready outputs, and percent uses the eligible denominator (TC-S0-04, TC-S0-07)].
  Measure of success: count identity holds on a synthetic 5-book corpus and the guarded book never enters the denominator.
- US-S0-04. As a [Learner], I want [the pipeline to only unlock later steps from genuine evidence] so that [the measured outcome is: all three report kinds (implementation, testing, validation) must be PASSED to pass a step, absence stays MISSING, tampering flips to FAILED, and a failed report re-locks downstream (TC-S0-09, TC-S0-10, TC-S0-11, TC-S0-14)].
  Measure of success: gate status strings asserted per scenario; never a silent pass.
- US-S0-05. As a [Validator], I want [the >=90 percent batch test-pass entry rule and the Allure-style reports to be persisted artifacts, not chat claims] so that [the measured outcome is: JSON plus HTML reports land under runtime/reports/subjects/<subject_id>/<step>/<kind>/ indexed by SHA-256, and an accepted_90 false report persists with ok false (TC-S0-08, TC-S0-12)].
  Measure of success: files exist on disk with matching hashes; 9/10 accepted, 8/9 not.
- US-S0-06. As a [Owner], I want [the intake HTTP surface (subject-status, suggest-subject, assign) to keep a stable, fail-closed contract] so that [the measured outcome is: scoped and aggregate status payloads expose the documented keys, unknown subjects 404, missing CSRF token 403s, and assigned notes land in sources/notes/<subject_id>/ with an audit event (TC-S0-13, TC-S0-15, TC-S0-16)].
  Measure of success: contract keys asserted against the live in-process server, zero writes outside tmp directories.

## 3. Acceptance Criteria

Step 0 has no rows in the stage criteria register, so `C0-01..C0-11` are
proposed by this suite: C0-01 catalog identity binding; C0-02 encrypted source
stays BLOCKED and is never bypassed; C0-03 per-book transcript/page
reconciliation; C0-04 per-subject count reconciliation; C0-05 subject scoping
and alias resolution; C0-06 persisted subject-scoped JSON plus Allure HTML
reports; C0-07 three-report sequential gate; C0-08 honest MISSING/tamper/
BLOCKED handling; C0-09 the >=90 percent entry rule at the persistence layer;
C0-10 the subject-status HTTP contract; C0-11 the intake HTTP contract.

| ID | Criterion question (measurable, binary) | Maps to | Verdict rule | Evidence source |
| :--- | :--- | :--- | :--- | :--- |
| AC-S0-01 | Does the catalog entry c38db46907ebdd9b78be7d9d bind to title Vision_2021_Modern_History and equal sha256(its stored path)[:24], with the PDF body never opened? | C0-01, X-01 | PASS if TC-S0-01 assertions hold on the inspected runtime catalog; BLOCKED (skip) if runtime/step0/catalog.json is absent; FAIL on any mismatch. | `step0/test_story_acceptance_s0.py::test_s0_tc01_catalog_binding_guarded_pdf` |
| AC-S0-02 | Is validation_runner.ENCRYPTED_BOOK_IDS exactly the frozenset containing only c38db46907ebdd9b78be7d9d? | C0-02 | PASS on exact set equality; FAIL otherwise. | `...::test_s0_tc02_encrypted_ids_exact_single_entry` |
| AC-S0-03 | Does a guarded book stay verdict BLOCKED (blocked_reason ENCRYPTED, score 0, no page analysis run) even when the fixture transcript and status are otherwise perfect? | C0-02, X-04 | PASS on all five assertions; FAIL if any READY path exists for the guarded id. | `...::test_s0_tc03_guarded_book_blocked_never_ready` |
| AC-S0-04 | Do book-index totals reconcile (total = books + non_completed; linked count = md_ready entries) in the index-file path, and in the jobs fallback does the newest COMPLETED job win while by_subject buckets count every book exactly once? | C0-03, C0-04 | PASS if both lanes assert; FAIL otherwise. | `...::test_s0_tc04_index_loader_reconciles_counts` |
| AC-S0-05 | Does validation flag a transcript that declares 3 PDF sheets but presents 2 markers, naming the exact missing sheet, and refuse READY? | C0-03 | PASS when missing_sheets == [2] and verdict != READY while the complete control is READY. | `...::test_s0_tc05_page_ledger_flags_missing_sheet` |
| AC-S0-06 | Is READY gated on total_score >= 85 with no dimension below 70, and does a modified output hash (index mismatch) block READY with artifact_integrity scored down? | C0-03, C0-09 | PASS on both fixture outcomes; FAIL if READY survives a hash mismatch. | `...::test_s0_tc06_ready_needs_score_and_intact_hash` |
| AC-S0-07 | Does every subject bucket satisfy books_total == books_eligible + encrypted_count, with books_with_md counted only from ready outputs and percent = round(with_md/eligible*100, 1)? | C0-04 | PASS on the synthetic corpus arithmetic; FAIL on any off-by-one or denominator error. | `...::test_s0_tc07_subject_counts_partition_and_percent` |
| AC-S0-08 | Does pipeline_status scope to exactly one subject for an alias ("modern"), expose the aggregate with 6 steps when unscoped, and raise ValueError (never a guess) for an unknown subject? | C0-05 | PASS on all three behaviors. | `...::test_s0_tc08_pipeline_scope_alias_and_unknown` |
| AC-S0-09 | Does GateLedger.record persist a subject-scoped JSON report plus an Allure-style HTML with indexed SHA-256 and subject_id, normalizing skipped-encrypted rows to the SKIPPED case status? | C0-06, X-01 | PASS when files exist under reports/subjects/<sid>/step0/testing/, index sha equals file bytes hash, and counts normalize to passed 1 / failed 0 / skipped 1. | `...::test_s0_tc09_report_persisted_json_html_subject` |
| AC-S0-10 | Is a step PASSED only when all three report kinds are PASSED, is downstream step1 LOCKED until then, and does a later FAILED validation report re-lock it? | C0-07 | PASS on the full status string sequence; FAIL if any single report can unlock a step. | `...::test_s0_tc10_gate_needs_three_reports_and_locks` |
| AC-S0-11 | Are silent, absent, tampered or BLOCKED-worded reports always unable to read as PASSED (MISSING when absent, FAILED with tampered flag when the body changed, ValueError when no status exists, BLOCKED normalizing to FAILED)? | C0-08, X-04 | PASS on all four behaviors. | `...::test_s0_tc11_missing_tampered_blocked_are_honest` |
| AC-S0-12 | Does the >=90 percent entry rule persist: a report with accepted_90 false and no ok key saves with ok false, 9/10 is accepted while 8/9 (88.9) is not, and plain saves refresh latest_step0.html? | C0-09 | PASS on boundary arithmetic and persisted ok flags. | `...::test_s0_tc12_ninety_percent_rule_persisted` |
| AC-S0-13 | Does GET /api/pipeline/subject-status return the documented contract (ok, subjects, subject_order, steps of 6 with reports_required 3 and all three kinds, gate, counts, resume_step/resume_reason), scope by subject, aggregate otherwise, and answer 404 with ok false for an unknown subject? | C0-10 | PASS when every listed key/shape assertion holds over the in-process loopback server. | `...::test_s0_tc13_http_subject_status_contract` |
| AC-S0-14 | Do POST /api/intake/suggest-subject and /api/intake/assign fail closed without X-Step0-Token (403), accept AI suggestions only for registered subjects (method ai, confidence preserved), place assigned notes under sources/notes/<subject_id>/ with an intake audit event, and 400 on content-free requests? | C0-11, X-03 | PASS on all four behaviors; FAIL if any unregistered or content-free request is accepted. | `...::test_s0_tc15_http_intake_suggest_contract`, `...::test_s0_tc16_http_intake_assign_places_note` |
| AC-S0-15 | Do the nine Step 0 modules named in Section 1 contain zero U+2013 and zero U+2014 characters? | X-02 | PASS on the per-file scan of exactly those nine files (scope statement, not a repository-wide claim). | `...::test_s0_tc17_zero_dash_in_step0_sources` |
| AC-S0-16 | Does the companion Markdown document list every AC id, TC id and pytest node id in STORY_INDEX, and itself contain zero U+2013/U+2014? | X-01, X-02 | PASS when the document parses clean; FAIL on any missing id (keeps this document and the suite from drifting apart). | `...::test_s0_tc18_index_matches_document` |

## 4. Implementation Questions

The implementor must answer each question in its checkpoint before handing the
artifact to an independent validator.

- IQ-S0-01. For the guarded encrypted catalog id, list every code path that can mark a book READY, md_ready or PASSED (validation_runner.validate_book, server batch validators, subject_pipeline.build readiness, audit_log case extraction) and state which line of each file enforces the block. Can any of them mark the guarded id ready without opening the PDF? If yes, that is a defect to report, not a feature.
- IQ-S0-02. In the batch validators, why does /api/step0/validate-books compute percent over `eligible_total = total - encrypted_skipped` (server.py:2583) while /api/step0/test-books divides by the full `total` (server.py:2725), and what is the exact pass-rate difference on a corpus that contains one encrypted book? Which denominator does the >=90 percent entry rule intend?
- IQ-S0-03. How does per-subject reconciliation expose books that are ready through a stale index entry (idx_by_id md_path) whose file no longer exists, and which test proves the stale entry is demoted rather than counted?
- IQ-S0-04. Where is the page ledger written during conversion, and does validation_runner reconcile all three numbers (declared sheets line, marker count, pages.json ledger length) for every subject or only `history/modern`? Name the code path that runs it for non-Modern subjects, or record NOT_RUN.
- IQ-S0-05. Given audit_log.get_report only searches the flat reports directory (audit_log.py:294) while save_report places subject reports in reports/subjects/..., how does the UI retrieve a subject report body by id, and should GET /api/reports/get gain a subject-aware lookup or should save_report also place a flat pointer? Answer with a concrete reproduction, not an intention.
- IQ-S0-06. server.py line 2186 sanitizes the report id with re.sub(r'[a-zA-Z0-9_.-]+', '_', rid), which replaces the allowed characters rather than the disallowed ones. Demonstrate what /api/reports/html?id=<real report id> returns today and state the intended pattern.
- IQ-S0-07. server.py Store.snapshot shadows the imported worker `now` function with a local float (server.py:1127) and then calls `updated_at=now()` (server.py:1170). Reproduce the TypeError and state which routes fail closed, fail open, or 500 while it exists.
- IQ-S0-08. Which report kinds can the >=90 percent testing verdict legitimately unlock, and where is `accepted_90` translated into a GateLedger record? If nothing posts it today, say so; do not claim the ledger enforces the rule.
- IQ-S0-09. For intake suggestions, confirm that an AI answer naming an unregistered subject falls back to the keyword result and that the fallback reason is returned to the caller; show the response body from a real request against a fake router.
- IQ-S0-10. Which Step 0 tests in this repository write only inside tmp directories, and does the new suite ever call run_modern_validation or store.scan against real sources? If any capability here depends on untracked runtime state (catalog.json, book_md_index.json), state the BLOCKED fallback the suite uses.

## 5. Test Cases

All node ids are relative to the package directory `mppsc new nov` (run pytest
from there; see Section 6). Type: POS = positive path, NEG = negative /
fail-closed path, META = suite-consistency check.

| ID | Type | Acceptance criterion | Automated test (exact pytest node id) | Expected result |
| :--- | :--- | :--- | :--- | :--- |
| TC-S0-01 | POS | AC-S0-01 | `step0/test_story_acceptance_s0.py::test_s0_tc01_catalog_binding_guarded_pdf` | Guarded entry binds title/path/bytes; id equals recomputed hash; skip with "BLOCKED: ..." if the runtime catalog file is absent. |
| TC-S0-02 | POS | AC-S0-02 | `step0/test_story_acceptance_s0.py::test_s0_tc02_encrypted_ids_exact_single_entry` | ENCRYPTED_BOOK_IDS == frozenset({'c38db46907ebdd9b78be7d9d'}). |
| TC-S0-03 | NEG | AC-S0-03 | `step0/test_story_acceptance_s0.py::test_s0_tc03_guarded_book_blocked_never_ready` | Guarded tmp fixture yields BLOCKED/ENCRYPTED, score 0, no page analysis artifacts. |
| TC-S0-04 | POS | AC-S0-04 | `step0/test_story_acceptance_s0.py::test_s0_tc04_index_loader_reconciles_counts` | Index-file totals reconcile; jobs fallback picks newest COMPLETED and buckets every book once. |
| TC-S0-05 | NEG | AC-S0-05 | `step0/test_story_acceptance_s0.py::test_s0_tc05_page_ledger_flags_missing_sheet` | Missing sheet 2 named; verdict not READY; complete control READY. |
| TC-S0-06 | NEG | AC-S0-06 | `step0/test_story_acceptance_s0.py::test_s0_tc06_ready_needs_score_and_intact_hash` | READY requires score floors; tampered hash blocks READY. |
| TC-S0-07 | POS | AC-S0-07 | `step0/test_story_acceptance_s0.py::test_s0_tc07_subject_counts_partition_and_percent` | Per-subject count identity and percent formula hold; guarded book excluded from denominator. |
| TC-S0-08 | POS | AC-S0-08 | `step0/test_story_acceptance_s0.py::test_s0_tc08_pipeline_scope_alias_and_unknown` | Alias scoping, aggregate shape, ValueError for unknown subject. |
| TC-S0-09 | POS | AC-S0-09 | `step0/test_story_acceptance_s0.py::test_s0_tc09_report_persisted_json_html_subject` | Subject-scoped JSON plus HTML persisted; index SHA matches bytes; SKIPPED case rendered. |
| TC-S0-10 | POS | AC-S0-10 | `step0/test_story_acceptance_s0.py::test_s0_tc10_gate_needs_three_reports_and_locks` | Three PASSED reports required; step1 LOCKED/READY/LOCKED sequence exact. |
| TC-S0-11 | NEG | AC-S0-11 | `step0/test_story_acceptance_s0.py::test_s0_tc11_missing_tampered_blocked_are_honest` | MISSING, tamper FAILED, ValueError on silence, BLOCKED normalizes to FAILED. |
| TC-S0-12 | POS | AC-S0-12 | `step0/test_story_acceptance_s0.py::test_s0_tc12_ninety_percent_rule_persisted` | accepted_90 false persists ok false; 90 percent boundary arithmetic; artifacts on disk. |
| TC-S0-13 | POS | AC-S0-13 | `step0/test_story_acceptance_s0.py::test_s0_tc13_http_subject_status_contract` | Scoped plus aggregate contract keys; 404 ok=false for unknown subject. |
| TC-S0-14 | POS | AC-S0-13 | `step0/test_story_acceptance_s0.py::test_s0_tc14_http_reports_route_lists_missing` | Three MISSING reports listed for a fresh subject; bad step or kind filters 400. |
| TC-S0-15 | NEG | AC-S0-14 | `step0/test_story_acceptance_s0.py::test_s0_tc15_http_intake_suggest_contract` | 403 without token; method ai only for registered subjects; empty input 400. |
| TC-S0-16 | POS | AC-S0-14 | `step0/test_story_acceptance_s0.py::test_s0_tc16_http_intake_assign_places_note` | New subject created from label; note under sources/notes/heritage-mp/; audit event; content-free 400. |
| TC-S0-17 | POS | AC-S0-15 | `step0/test_story_acceptance_s0.py::test_s0_tc17_zero_dash_in_step0_sources` | Zero U+2013/U+2014 in the nine named Step 0 modules. |
| TC-S0-18 | META | AC-S0-16 | `step0/test_story_acceptance_s0.py::test_s0_tc18_index_matches_document` | Every AC, TC and node id in STORY_INDEX appears in this file; this file is dash-free. |

## 6. How to execute

From the package directory (PowerShell or any shell):

1. `cd "F:/Code by Akshat/mppsc/mppsc new nov"`
2. New Step 0 story suite only:
   `python -m pytest "step0/test_story_acceptance_s0.py" -q`
   (run from this directory so the node ids in Section 5 match; the module
   adds the package root and `step0/` to sys.path itself, so PYTHONPATH does
   not need to be set)
3. Whole Step 0 unit lane plus the new file:
   `python -m pytest "step0" -q`
   (note from Section 7: two pre-existing step0 suites currently fail against
   the working-tree server.py)
4. Factory runner with Allure summary:
   `python "testing/run_all_tests.py" --full`
   This suite is not yet in the runner's `--full` target list because editing
   run_all_tests.py is outside my assignment; the validator should either run
   command 2 or add the file to the registry.
5. Zero-dash re-check of the two deliverables:
   `python "F:/Code by Akshat/mppsc/tools/verify_zero_dash.py" "step0/test_story_acceptance_s0.py" "testing/stories/STEP0-STORIES-AC-TESTS.md"`
   (or the whole-tree variant `python ../tools/nodash.py .`)

The suite writes only inside pytest tmp directories; the three HTTP tests bind
an ephemeral port on 127.0.0.1 for the in-process server (same pattern as
`step0/test_subject_api.py`) and touch no external network.

## 7. BLOCKED, NOT_RUN and known gaps

BLOCKED / NOT_RUN:

- BLOCKED: TC-S0-01 self-skips with reason "BLOCKED: runtime/step0/catalog.json is untracked runtime state and absent here" on machines without that untracked file; it passed on this machine where the file exists.
- BLOCKED (repo state, asserted nowhere): `runtime/step0/book_md_index.json` is absent in this checkout, so the 229/227 book counts documented in `testing/USE-CASES-AND-TEST-CASES.md` TC-01 cannot be verified or falsified here; no test hardcodes them.
- NOT_RUN: whole-corpus `run_modern_validation()` against real sources (it would write inside the repo and depends on the absent index; covered with tmp fixtures by the existing `step0/test_book_index_and_validation.py`).
- NOT_RUN: `step0/test_browser.cjs` (Playwright browser lane; not a pytest capability and outside this author's two-file scope).
- NOT_RUN: multipart/form-data variant of the two intake endpoints (JSON variants are covered; the shared `_assign_intake` handler is unit-reached by both).
- PENDING: independent validation verdicts for every AC row; nothing in Section 3 is a recorded PASS yet.

Known gaps and real defects noticed while inspecting or exercising the step
(observations for the validator; none are fixed by this author):

1. `step0/server.py:720` NameError: `_EXCLUDED_DIRS` is assigned inside class Store but referenced as a module global in `_is_excluded`, so `Store.scan()` crashes whenever a root contains a PDF. Reproduced: `python -m pytest "step0/test_subject_api.py" -q` fails with `NameError: name '_EXCLUDED_DIRS' is not defined` on the working tree at inspection time.
2. `step0/server.py:1127` plus `:1170`: local `now = time.monotonic()` shadows the imported `worker.now`, and `updated_at=now()` then raises `TypeError: 'float' object is not callable` on every uncached `Store.snapshot()` (observed in a traceback during this inspection). The new suite avoids it by patching snapshot or not calling routes that use it; several existing routes (`/api/subjects`, `/api/state` consumers, batch validators) are affected in principle.
3. `step0/server.py:2186`: `re.sub(r'[a-zA-Z0-9_.-]+', '_', rid)` sanitizes allowed characters instead of disallowed ones (`[^a-zA-Z0-9_.-]` intended), so GET /api/reports/html?id=... can never resolve a real report id.
4. `step0/audit_log.py:294`: `get_report` searches only the flat reports directory while `save_report` stores subject-scoped reports under `reports/subjects/<sid>/<step>/<kind>/`, so subject reports recorded through GateLedger are unreachable by id via /api/reports/get.
5. `step0/server.py:2725` vs `:2583`: the testing batch divides by the full total (encrypted-skipped rows included as passed) while the validation batch divides by the eligible total; the same corpus can therefore produce two different pass rates, and the >=90 percent entry rule is not anchored to one denominator.
6. No code posts a batch report (with `accepted_90`) into the GateLedger, so the >=90 percent rule currently gates only the persisted `ok` flag, not step progression; IQ-S0-08 asks the implementor to confirm or repair this.
7. Old documents (register row 4, protocol section) still describe Step 0 statuses like WARNING/NOT_CHECKED that validation_runner emits as verdicts BLOCKED/RECHECK/NEEDS_REVIEW; reconciliation of vocabulary is a validator decision, not an author one.
