# MPPSC Master Factory — Remediation Plan

**Status:** Proposed; planning only (no production fixes made)
**Plan date:** 2026-11-16 UTC
**Audit basis:** `work/reports/DEEPAI-MASTER-FACTORY-AUDIT-199c8d0e.md`, which audited target commit `199c8d0e4ca7e6550bd433a0cb9e9330ab9d58fb`
**Plan recorded on:** `arena/0bc8aeb1-mp` at `9a57b4fca9efb296d1b94cda0a4963d7dc22b1eb`

## 1. Outcome

Bring the intended Master Factory release to a supportable state by fixing confirmed API dispatch and UI integration defects, producing complete and trustworthy Step 1 evidence for all 13 subjects, repairing the test/evidence pipeline, and passing security and release gates. The plan does **not** treat a high skeleton percentage, an old status report, a skipped test, or a missing artifact as proof of acceptance.

The final release claim is blocked until every required subject and step has revision-bound evidence, automated validation passes, and required owner decisions are recorded. The 10 subjects without Step 1 TOC/skeleton evidence remain `NO_EVIDENCE` until real source-bound artifacts are produced.

## 2. Important baseline check before implementation

The audit report describes a different source snapshot from the current checkout. Its target has a 5,258-line `mppsc new nov/step0/server.py`, `webapp/next.config.js`, `webapp/src/app/page.tsx`, and committed Step 1 runtime artifacts. The current branch HEAD recorded above has a 364-line Step 0 intake server, does not contain those Next.js files, and does not contain the audited Polity runtime artifact. Therefore, do **not** copy the audit's line numbers or blindly apply its fixes to the current tree.

**Gate M0 — identify the implementation target:** confirm the exact source revision/environment the owner wants remediated, compare it with the audited commit, and rerun focused checks on that revision. Mark each audit item `REPRODUCED`, `ALREADY_FIXED`, `NOT_APPLICABLE`, or `UNCONFIRMED` for the selected target. If a finding does not reproduce, update the plan/evidence rather than introducing code to fix a stale report. Until M0 is complete, all implementation work below is conditional.

Keep implementation and generated outputs in the authorized isolated workspace for the selected target. Preserve source inputs and quarantined evidence; use temporary test/runtime storage. Do not modify the pre-existing untracked workspace files as part of this plan.

## 3. Workstreams and order

After M0, the API, Step 1 data, and frontend decision work can proceed in parallel where their inputs are available. Test fixtures and release evidence should be finalized after the relevant fixes land.

### M1 — Fix and lock down Step 0–4 GET dispatch (P0, if reproduced)

**Scope:** The audited server's broad `/api/stepN/...` GET handlers shadow more-specific routes. The affected contracts are:

- `/api/step0/book-index` — currently reported as `404 Unknown subject: book-index`.
- `/api/step2/proposals` — must return the proposals payload, including `proposals`.
- `/api/step3/chapter?name=...` — must return chapter detail with an `html` string.
- `/api/step4/image-prompts` — must return its listing contract, including `batches`.
- `/api/step4/visual-options` — must return visual-options data, not Step 4 state.

**Implementation approach:** First add focused regression tests that fail against the buggy dispatcher. Then dispatch exact routes before generic subject/state fallbacks, or replace nested broad-prefix checks with an explicit route table that matches method and path unambiguously. Keep query parsing separate from path matching. Preserve intentional generic state routes and unknown-route behavior.

**Verification:** Run focused route tests with deterministic fixtures and a test server. Exercise all five endpoints, check status and response schema, and verify the Step 3 generate-then-fetch roundtrip returns the same chapter HTML. Add negative tests showing a nearby unknown path does not accidentally match one of the specific handlers. Then run the relevant Step 0, Step 2, Step 3, and Step 4 suites.

**Exit gate:** All five route contracts pass on the selected revision; the Step 3 integration roundtrip returns non-empty generated HTML; no route response is accepted solely because it returned HTTP 200.

### M2 — Choose and integrate one supported UI/API topology

**Decision required:** designate one UI as canonical. The audit found both a Next.js dashboard (`webapp/`) and a Vite Factory Studio (`mppsc new nov/frontend/`) with inconsistent registries and backend settings. **Recommendation:** make Vite the canonical Studio unless the product owner explicitly requires Next.js. If Next.js is retained, bring it to contract parity; if it is retired, remove it from supported build/deploy paths only after owner approval. Do not maintain two undocumented sources of truth.

**If the Next.js app is retained, or the same issues reproduce in the selected UI:**

1. Define one typed API contract for subject lists, chapter lists, TOC actions, errors, and success envelopes. Prefer a consistent envelope and adapt it in a typed client rather than relying on bare-array assumptions.
2. Use one authoritative subject registry for all 13 slugs. Remove the observed 5/10/13 disagreement between the dashboard, API, and repository; test the registry against the canonical list.
3. Implement and route TOC accept/reject actions to the actual backend. Validate payloads and persist the decision against the exact TOC revision/hash with actor and timestamp. Keep an explicit owner decision distinct from an automated validator pass.
4. Consolidate backend base URL/port settings into documented environment configuration and a health check. Resolve the audited 8095 rewrite versus 8765 backend default and 8088–8090 Step 0/Vite settings. Browser-facing code should use relative URLs through the dev/proxy layer, not `localhost` URLs.
5. Fix the intake form's no-op parent `onChange`: lift state or persist it through a documented API, then test that values survive component remount/reload.

**Verification:** Run both apps only if both remain supported. Test the real UI-to-backend topology (including preview origin/proxy behavior), all 13 subjects, envelope/error handling, and successful/rejected TOC actions. A successful independent frontend build is not evidence of API integration.

**Exit gate:** One declared canonical UI; supported endpoints and subject registry agree; user actions persist and reload correctly; startup instructions and health checks describe the tested topology.

### M3 — Repair Step 1 evidence for Polity, Modern History, and Economy

Do not edit derived JSON by hand as the primary fix. Resolve inputs and source-of-truth rules, regenerate artifacts as a coherent set, then validate them.

**Common requirements for each subject:**

- Establish an approved source-book manifest and preserve source identity/provenance. Ensure each artifact identifies the source-manifest hash and one generation/build ID.
- Produce `toc.json`, `skeleton.json`, `coverage.json`, and `pages.json` from the same source revision/generation. Resolve missing evidence-index entries and the incomplete syllabus metadata noted in the audit.
- Record PDF sheet/inline locator separately from a printed page label. Do not claim a printed label was observed when it was only inferred. Make missing, unobserved, and not-run states explicit.
- Review ambiguous/unconfirmed TOC rows and gaps; a covered skeleton node does not automatically prove that the TOC locator is correct.
- Rerun the fresh subject validator after regeneration. Keep the validator verdict separate from the owner's acceptance decision.

**Polity:** Exclude quarantined book `1307f2201fea6637d62961de` from the approved source set and all derived TOC/skeleton/coverage outputs. Trace and remove or explicitly quarantine its three TOC rows and two skeleton nodes; preserve the reason and source history rather than deleting the underlying source evidence. Confirm no usable artifact references the quarantined ID.

**Modern History:** Reconcile the stored aggregate (`1,546` total / `1,503` covered) with the actual 1,530-node array (`1,487` covered / 43 gaps). Determine whether 16 nodes were omitted or the aggregate is stale, document the rule, and regenerate. Generate TOC, skeleton, and coverage with one generation ID/timestamp so freshness checks cannot compare mismatched revisions.

**Economy:** Review the four reported same-book duplicate-title clusters. Do not deduplicate automatically: retain repeated headings when they are distinct source locations; otherwise merge only with an auditable mapping. Record the review outcome and regenerate/validate.

**Exit gate:** All three fresh validators return `ok=true`; required artifacts exist and are mutually consistent; no Polity artifact uses the quarantined book; Modern History counts reconcile exactly; Economy duplicate-title decisions are documented; owner acceptance remains separately recorded as `PENDING` until an authorized person decides.

### M4 — Produce Step 1 evidence for the other 10 subjects (release blocker)

Subjects currently lacking a TOC/skeleton pair: `ancient-history`, `art_culture`, `current_affairs`, `english`, `geography`, `maths`, `medieval-history`, `mp-gk`, `programming`, and `science`.

For each subject, in order of approved source availability:

1. Create/verify the source-book inventory and syllabus mapping; capture source IDs, hashes, provenance, and any quarantine/rights constraints.
2. Generate TOC and skeleton from those approved inputs, then create coverage and page-locator evidence from the same generation.
3. Run the same validator and manual ambiguity/locator review used for the three existing subjects.
4. Record owner acceptance separately. If sources or page-label evidence are unavailable, report `NO_EVIDENCE` or the specific blocked state; do not fabricate artifacts or infer a pass from a folder or generic report.

**Exit gate:** All 13 subjects have a coherent, source-bound artifact set and passing fresh validation before a full-coverage claim. Any subject still `NO_EVIDENCE`, `NOT_RUN`, `FAIL`, or `OWNER_PENDING` blocks the corresponding release claim.

### M5 — Triage tests, fixtures, security, and operational drift

Use the audit's 11 failures as a triage register, not as 11 presumed product defects:

| Finding | Planned treatment |
|---|---|
| OCR-unavailable job on a blank white PDF | Replace with a nonblank fixture that proves OCR is required. Assert the documented result. If the required OCR engine is unavailable, report `NOT_RUN`/blocked rather than a product pass. |
| Preconverted-link count / missing catalog IDs | Supply the correct catalog and deterministic catalog fixture; rerun discovery and manifest-pair checks. |
| Step 2 proposals, Step 4 image-prompts, book-index, and Step 3 empty HTML | Address under M1 and keep these integration regressions. |
| Modern History story test expects a `Part ...` title | Decide the product contract, then align implementation or test; preserve the documented behavior if it is intentional. |
| Perchance exact exit-code declaration | Align source documentation and the unit assertion. Do not describe this source-contract test as a live external-service test. |
| C1 checklist expects 12 while implementation exposes 13 | Define the checklist schema/version and derive test expectations from it; eliminate the hard-coded count drift. |
| CSS test looks under `testing/frontend/dist` | Fix its repository-root calculation and assert the actual built asset path. |
| Synthetic Modern History Step 3–5 fixture fails content checkers | Build a valid positive fixture containing the required subject/MP/current-affairs evidence and keep a separate negative fixture. Do not treat the prior two-placement/one-claim reproduction as full-corpus evidence. |
| Full suite skips due to missing OCR, catalog, corpora, acceptance directory, browser, or `book_md_index.json` | Provide the authorized fixtures/tools for release validation. If unavailable, preserve each as `NOT_RUN`/blocked; never count a skip as a pass. |

Also make lint noninteractive; run Python syntax checks with the mislabeled batch-content `.py` file corrected or excluded by an explicit, documented rule; normalize README/default/test/launcher ports and replace host-specific launcher paths with repository-relative configuration. Track the Vite 586 kB chunk warning and decide whether to split it or document the accepted budget.

**Security gate:** If Next.js remains in a supported or deployable path, update vulnerable direct/transitive dependencies to compatible patched releases using current advisory data, regenerate the lockfile, run clean install/build/typecheck/lint, and rerun `npm audit`. Require zero critical/high findings before exposure; document any moderate residual risk and owner disposition. If Next.js is retired, confirm it is not installed, built, or deployed by any supported path rather than treating an unused vulnerable manifest as fixed.

**Exit gate:** No unexplained product failures; fixture/spec drift is resolved; environment-dependent checks have explicit outcomes; production build, typecheck, noninteractive lint, and dependency audit meet their stated gates.

### M6 — Rebuild release evidence and sign off

Regenerate a revision-bound evidence matrix for every subject and Step 0–5 report. Each record should identify at least the tested commit, artifact/source hashes or generation ID, environment, run time, command/check, result, and blocker/reason. Regenerate stale rollups instead of copying old statuses.

Use distinct states consistently:

- `PASS` — required check ran on the identified revision and passed.
- `FAIL` — check ran and failed.
- `NOT_RUN` — check was not executed (include why).
- `NO_EVIDENCE` — required source/artifact evidence does not exist.
- `OWNER_PENDING` / `OWNER_ACCEPTED` — human acceptance state, separate from automated validation.

**Final release gate:** all required Step 0–5 evidence is revision-bound; all 13 subjects have the required Step 1 evidence; there are no unresolved critical/high dependency findings or unexplained test failures; browser/integration checks run in a capable environment; and owner acceptance is explicitly recorded. Otherwise publish the precise partial disposition and blockers, not a full-release pass.

## 4. Suggested milestone sequence

| Milestone | Priority | Depends on | Deliverable / gate |
|---|---|---|---|
| M0: target reconciliation | P0 | None | Confirm intended revision; reproduce/reclassify each audit item. |
| M1: route dispatch | P0 | M0; route contracts | Five route regressions pass, including Step 3 roundtrip. |
| M2: UI/API topology | P1 | M0; canonical UI decision | One supported UI, consistent contracts/registry/ports, working TOC actions. |
| M3: three existing subjects | P1 | M0; approved source manifests | Polity, Modern History, Economy artifacts and fresh validators pass. |
| M4: remaining ten subjects | Release blocker | M3 process/template; source availability | Ten subject evidence sets completed and validated, or release explicitly remains partial. |
| M5: tests/security/ops | P1 | M1–M3; tool/data availability | Full suite, browser/OCR/corpus checks, build/lint and security results triaged. |
| M6: release evidence | Final gate | M1–M5 | Revision-bound matrix, owner decisions, final disposition. |

## 5. Risks and dependencies

- The audit target and current branch tree differ substantially; scope and file-level changes may change after M0.
- Completing all 13 subjects depends on approved books, provenance/syllabus records, and reviewer time. Missing sources cannot be solved by code alone.
- Printed page labels and ambiguous headings need source verification; inline/PDF sheet offsets are not a substitute.
- Next.js remediation is conditional on the canonical-UI decision. The security finding remains a blocker while that app is supported/deployable.
- Browser, OCR, catalog, acceptance, and real-corpus checks require tools and fixtures absent from the original audit environment.

## 6. Immediate next action

Complete **M0**: confirm whether remediation targets audit SHA `199c8d0e...` or the current branch tree, then rerun the five route probes and inspect the current UI/API topology on that exact target. Only after this target is confirmed should implementation begin.
