# Comprehensive audit & issue report: MPPSC Master Factory

**Audited target:** `origin/arena/deepai-master-factory` at `199c8d0e4ca7e6550bd433a0cb9e9330ab9d58fb`  
**Audit date:** 2026-11-16 UTC (Arena session date)  
**Deliverable branch:** `arena/0bc8aeb1-mp` at base `728d9608b95b4e350495434f45f03533c216d857`  
**Disposition:** **NOT READY for a full 13-subject Step 0–5 release or Step 1 acceptance.**  
**Scope:** Step 1 TOC/skeleton evidence and coverage for every subject; committed status reports; fresh Python tests; both webapp surfaces; live API/build checks; dependency audit.

> **Clock/provenance caveat:** The sandbox filesystem, Step 0 server logs, and fresh validator JSON `checked_at` fields report 2026-12-10, which is later than the Arena-supplied audit date. I preserve those embedded values as target/sandbox metadata, but do not treat them as reliable chronology. “Fresh” below means newly executed against the isolated target archive during this audit, not a claim that the embedded timestamp is correct.

## Executive summary

- **Step 1 evidence exists for only 3 of 13 subjects:** Polity, Modern History, and Economy. The other 10 have no committed `runtime/step1/<subject>/toc.json` plus `skeleton.json` pair. Their coverage is **not evidenced**, not zero and not a pass.
- **All 3 fresh Step 1 validators returned `ok=false`.** Their skeleton coverage figures are high (99.7%, 97.2%, and 98.1%), but TOC rows still include ambiguous/unconfirmed locations, printed page labels are unobserved, `coverage.json` is absent, syllabus provenance is incomplete, and Owner Accept remains pending. Polity also contains entries from a quarantined book.
- **Core live GET contracts are broken by route ordering** in the Step 0 server: Step 0 book-index returns 404; Step 2 proposals, Step 3 chapter HTML, and Step 4 image-prompt listings are intercepted by broader state handlers and return the wrong payload shape. This explains the live Step 3 empty-HTML failure.
- **The Next.js dashboard is not integrated with its API contracts:** it expects bare arrays while its subject endpoints return envelopes; TOC accept/reject POSTs return 404; its backend rewrites target port 8095, which was unreachable during the smoke test. The repository has 13 subjects, the Next dashboard lists 5, and the Step 0 API returned 10.
- **Full Python suite:** 859 passed, 11 failed, 10 skipped (880 total; exit 1). Several failures are real API issues; others are stale expectations or missing local fixtures and must not be treated as product failures without a corrected rerun.
- **Builds:** Vite and Next production builds passed; Next TypeScript check passed. Vite reports a 586.08 kB JS chunk warning. `npm run lint` stopped at interactive ESLint setup. `npm audit --omit=dev` found 1 critical, 1 high, and 1 moderate vulnerability.
- No target source was changed. Pre-existing modified/untracked workspace paths were left untouched; this audit adds only this report. The target was tested from an isolated archive.

## Evidence conventions and method

Evidence is deliberately separated:

1. **Fresh execution:** validators, builds, route smoke tests, syntax checks, dependency audit, and the full Python suite were run on a staged archive of the exact target SHA above. Full Python testing was run after restoring the target-tracked `tools/perchance_image.mjs` into that isolated archive. The Step 0 server was active on 8089; the Next app on 3000; Vite on 5173.
2. **Committed evidence:** `work/subjects/<subject>/reports/...`, `pipeline-state.json`, README claims, and runtime JSON files are facts about what the audited commit contains. They are not new test executions or Owner acceptance.
3. **Source inspection/live smoke:** file/line references below show code and observed responses. Source-level suspicion is labelled as such; an HTTP response is called confirmed only where it was directly probed.
4. **Missing evidence:** no success is inferred for a subject without its Step 1 TOC/skeleton artifacts.

The archive was not the assigned worktree. No production code was fixed in this audit. A sandbox browser binary and Playwright/Puppeteer packages were absent, so no real browser automation was run; the README’s committed claim that Chromium passed was not independently revalidated.

## 1. Step 1 topic coverage and TOC quality

### Subjects with committed Step 1 TOC/skeleton artifacts

Counts below come from the audited target’s `mppsc new nov/runtime/step1/<subject>/toc.json` and `skeleton.json`. TOC row status counts and skeleton node-status counts are separate measures: a `COVERED` skeleton node does not erase an ambiguous or unconfirmed TOC locator.

| Subject | Source books / TOC rows | TOC rows: `COVERED` / `UNCONFIRMED_LOCATOR` / `AMBIGUOUS_HEADING` / `GAP` | Skeleton node array: `COVERED` / `GAP` | Fresh validator coverage | Result |
|---|---:|---:|---:|---:|---|
| Polity | 41 / 1,973 | 1,521 / 264 / 184 / 4 (77.1% rows `COVERED`) | 1,748 / 6 of 1,754 | 1,748/1,754 (99.7%) | `ok=false` |
| Modern History | 26 / 1,509 | 1,032 / 270 / 194 / 13 (68.4% rows `COVERED`) | 1,487 / 43 of 1,530 | Stored aggregate 1,503/1,546 (97.2%); see discrepancy below | `ok=false` |
| Economy | 136 / 1,547 | 1,246 / 191 / 99 / 11 (80.5% rows `COVERED`) | 1,476 / 28 of 1,504 | 1,476/1,504 (98.1%) | `ok=false` |

**Acceptance:** all three skeleton artifacts have `is_accepted_toc=false`; the fresh validators say Owner Accept remains `PENDING_M4_REVIEW`. These are not accepted TOCs, irrespective of the high skeleton percentages.

**Common fresh-validator failures/limitations:**

- `coverage.json` is absent for each of the three subjects. The Modern History `toc.json` and `skeleton.json` timestamps also differ (`2026-12-10T10:54:58.850921Z` vs `10:54:59.047763Z`), so the freshness check fails there for both absence and timestamp mismatch.
- `pages.json` is missing for **41/41 Polity**, **26/26 Modern History**, and **136/136 Economy** books. The validator says sheet locators come from inline markers; printed page labels are unobserved. Inline markers were source-PDF-verified on only three books, according to the validator’s limitation text.
- C1-01 identity/provenance evidence fails in all three. Missing evidence-index entries reported: Polity `ea5452a94bd40c8f595bc155`; Modern History `028d85e9a4fbb43d39452718`, `2181834e6b81bb240dc87cc2`, `29f190009d3c276ace4feb21`, `324ad6d48f6965187dae4e1c`; Economy `0301e48d53b6ddabc2d35813`, `03cdc4978774f52d123f0785`, `04cfe465038e0fc13c5b1d27`, `07e7d6815deae3c81b9874db`.
- C1-08 is `NOT_RUN` and C1-09 is `PENDING` in each fresh checklist. Four of seven shared syllabus files lack `exam_id`, `exam_date`, `exam_url`, and `content_sha256`: `economy.json`, `modern-history.json`, `polity.json`, `polity_official_draft.json`.
- Positive checks: no unreadable headings were reported (3,727 Polity; 3,039 Modern History; 3,051 Economy), and the skeletons pass the forbidden-dash check. The validator also reports **zero body headings promoted** and that inspected books lacked readable Markdown (41, 26, and 136 respectively), limiting independent content-level verification.

**Subject-specific findings:**

- **Polity:** the validator fails the “not usable book” gate: 3 TOC rows and 2 skeleton nodes trace to quarantined book `1307f2201fea6637d62961de`. This is a data-integrity blocker even though those headings pass the legibility detector.
- **Modern History:** the `coverage` object claims 1,546 total / 1,503 covered nodes, while the actual `nodes` array contains 1,530 entries (1,487 `COVERED` + 43 `GAP`). The percentage rounds to 97.2% either way, but 16 covered nodes in the aggregate have no corresponding node in the array; regenerate or document the aggregation before relying on the raw counts.
- **Economy:** an independent title scan found four same-book duplicate-title clusters (four extra rows): “Financial market” in `431d58403a9f634519ceef45`; “Budget and fiscal policy” and “Fiscal policy” in `e1b0c79a99690b37b42e6559`; and “How?” in `f09e55e5b3c8f5d1191259fa`. These may be legitimate repeated headings; they are review candidates, not asserted defects.

### Subjects without Step 1 coverage artifacts

No `runtime/step1/<subject>/toc.json` plus `skeleton.json` pair was found for:

`ancient-history`, `art_culture`, `current_affairs`, `english`, `geography`, `maths`, `medieval-history`, `mp-gk`, `programming`, `science`.

For all 10, coverage is **unknown/not evidenced**. Some have committed report JSONs (see matrix below), but that does not substitute for subject-specific TOC/skeleton artifacts or establish coverage.

## 2. Committed report-status scan across subjects and steps

This table is **committed snapshot evidence** from `work/subjects/<subject>/reports/stepN/{implementation,testing,validation}.json` at the target SHA. It is not the fresh Python test run below and is not an acceptance decision.

Legend: each cell is `Implementation / Testing / Validation`; `P` = `PASSED`, `F` = `FAILED`, `!` = validation JSON has `ok=false` but no top-level `status`, `NS` = report JSON exists but the scan found no parseable status/verdict, `—` = no report JSON found for that role.

| Subject | Step 0 | Step 1 | Step 2 | Step 3 | Step 4 | Step 5 |
|---|---|---|---|---|---|---|
| ancient-history | NS/NS/NS | NS/NS/NS | NS/NS/NS | NS/NS/NS | NS/NS/NS | NS/NS/NS |
| art_culture | —/—/— | —/—/— | —/—/— | —/—/— | —/—/— | —/—/— |
| current_affairs | —/—/— | —/—/— | —/—/— | —/—/— | —/—/— | —/—/— |
| economy | P/P/P | P/P/P | NS/P/F | NS/F/F | NS/P/P | NS/P/F |
| english | —/—/— | —/—/— | —/—/— | —/—/— | —/—/— | —/—/— |
| geography | NS/NS/NS | NS/NS/NS | NS/NS/NS | NS/NS/NS | NS/NS/NS | NS/NS/NS |
| maths | —/—/— | —/—/— | —/—/— | —/—/— | —/—/— | —/—/— |
| medieval-history | NS/NS/NS | NS/NS/NS | NS/NS/NS | NS/NS/NS | NS/NS/NS | NS/NS/NS |
| modern-history | P/F/F | P/F/P | P/NS/NS | NS/NS/NS | NS/NS/NS | NS/NS/NS |
| mp-gk | NS/NS/NS | NS/NS/NS | NS/NS/NS | NS/NS/NS | NS/NS/NS | NS/NS/NS |
| polity | P/F/P | P/P/! | NS/P/F | NS/NS/NS | NS/NS/NS | NS/NS/NS |
| programming | —/—/— | —/—/— | —/—/— | —/—/— | —/—/— | —/—/— |
| science | —/—/— | —/—/— | —/—/— | —/—/— | —/—/— | —/—/— |

The three `pipeline-state.json` files add a separate provenance concern: their internal `revision.commit` values are `825eb3cd` (Economy), `1c84d7c2` (Modern History), and `6a1c43c3` (Polity), not the audited target SHA. Their Step 1 summaries say Economy `PASS`, Modern History `PASSED`, Polity `FAILED`; the new validators return `ok=false` for all three. Treat the committed labels as revision-bound historical reports, not current fresh validation.

## 3. Webapp quality and live API findings

There are two distinct UIs in the audited tree: the root Next.js `webapp/` and the Vite Factory Studio under `mppsc new nov/frontend/`. They do not currently share one consistent API/subject contract.

### Next.js `webapp/`

**Build-positive, integration-negative:** production build and `npx tsc --noEmit --pretty false` passed. `/api/health` returned healthy. However:

- `webapp/src/app/api/subjects/route.ts:5-18` returns `{ok, subjects}`; `src/app/api/subjects/[subject]/chapters/route.ts:22-32` returns `{ok, subject, chapters}`. `src/app/page.tsx:14-31` treats both responses as bare arrays, and lines 163-183 use `.length`/array methods. The live page API returned objects, so the subject and chapter states are silently not populated as the component expects.
- The Next subject API returned **5** entries (`polity`, `history`, `economy`, `geography`, `language`), versus **13** `work/subjects` directories and **10** subjects returned by the Step 0 server. This may reflect a legacy dashboard, but there is no single explicit mapping to the 13-subject Step 1 scope. `/api/subjects/history/chapters` returned 28 chapters; `/api/subjects/modern-history/chapters` returned 404.
- The Home TOC controls call `POST /api/step1/prepared-toc/accept` and `POST /api/pipeline/reports` (`src/app/page.tsx:219-290`). Both returned **404 HTML** in the live Next smoke test. No matching Next API route or rewrite exists in the inspected route inventory/config. Thus accept/reject controls cannot reach the Step 0 server through this app.
- `next.config.js:4-24` sets `output: 'standalone'` and rewrites Polity/backend APIs to `127.0.0.1:8095`. During this audit, `GET /api/polity/stats` and `/api/backend/stats` returned 500; Next logs show `ECONNREFUSED 127.0.0.1:8095`. The separate `mppsc new nov/backend/step0_backend` service defaults to 8765. This is an integration/startup configuration mismatch in the tested launch, even if a separate legacy service is intended on 8095.
- Next `npm start` logs warn that `next start` is incompatible with `output: 'standalone'`; the production launch should use the generated standalone server or configuration should be made consistent.
- The intake component updates its local state and calls its parent callback, but `src/app/page.tsx:414-460` passes `onChange={() => {}}`. Parent state/persistence never receives those changes; data is lost when that component is remounted.
- The dashboard labels its figures “Legacy registry figures, not acceptance records,” which is an appropriate caveat, but the current figures must not be treated as Step 1 evidence.

### Vite Factory Studio and Step 0 server

- Vite production build passed; it produced a 586.08 kB JS chunk (above the configured 500 kB warning threshold). The built CSS exists and contains both light and dark theme selectors.
- The live Vite dev server root returned 200, and its `/api/state` proxy returned 200. In the isolated archive, the Step 0 inventory had `roots: []` and no books; this is a missing local corpus/runtime fixture, not a judgment that the owner’s corpus is empty.
- The Python server route dispatcher has broad GET handlers before the specific GET handlers:

| Live GET request to Step 0 server (`127.0.0.1:8089`) | Observed response | Source explanation |
|---|---|---|
| `/api/step0/book-index` | 404 `Unknown subject: book-index` | Generic `/api/step0/{subject}` branch at `step0/server.py:2406-2418` precedes specific book-index route at ~2905. |
| `/api/step2/proposals?book_id=modern` | 200 state payload, no `proposals` | Generic Step 2 path branch at ~2728 precedes proposal route at ~2777. The test fails with `KeyError: 'proposals'`. |
| `/api/step3/chapter?name=_qa_test_ch01.html` | 200 chapter-list/checker payload, no `html` | Generic Step 3 path branch at ~2784 precedes chapter-detail route at ~2826. The live roundtrip POST generates successfully, but the subsequent GET returns no chapter HTML. |
| `/api/step4/image-prompts?subject=polity` | 200 Step 4 state payload, no `batches` | Generic Step 4 branch at ~2846 precedes image-prompts route at ~3019. Its response shape is wrong for the listing contract. |
| `/api/step4/visual-options` | 200 Step 4 state payload, not visual options | Same generic Step 4 branch precedes the specific handler at ~3002. |

The focused tests confirm Step 2 proposal and Step 4 image-prompt GET failures; the live Step 3 response explains why `test_tc14_live_webapp_content_quality_roundtrip` sees `len(html_out)==0`. These are high-confidence route-dispatch defects, not merely a build issue.

### Port/configuration drift

Observed target settings are split across ports: Step 0 server default **8090** (`step0/server.py:5221`); Step 0 README example **8088** (`step0/README.md:66`); Vite proxy, test harness, and Windows launcher **8089**; FastAPI backend default **8765** (`backend/step0_backend/__main__.py:11`); Next rewrites **8095**. The Windows launcher also hard-codes a developer-specific absolute path. Document and configure one supported launch topology before claiming end-to-end integration.

## 4. Fresh test/build results

### Full Python suite

Command: `PYTHONPATH=<staged project> <isolated venv>/bin/python testing/run_all_tests.py --full` with the Step 0 HTTP server active.

| Suite group | Passed | Failed | Skipped | Total |
|---|---:|---:|---:|---:|
| Step 0 | 146 | 3 | 4 | 153 |
| Step 1 | 447 | 1 | 3 | 451 |
| Step 2 | 119 | 0 | 0 | 119 |
| Step 3 | 51 | 0 | 0 | 51 |
| Step 4 | 29 | 2 | 1 | 32 |
| Step 5 | 26 | 0 | 0 | 26 |
| Backend | 37 | 0 | 0 | 37 |
| Cross-step testing / E2E | 4 | 5 | 2 | 11 |
| **Total** | **859** | **11** | **10** | **880** |

The suite exits 1. Module-level Step 2, Step 3, and Step 5 suites are green, but that does not offset live route failures or establish coverage for all subjects.

**The 11 failures, with triage notes:**

1. **OCR-unavailable job reports `COMPLETED`, expected `ERROR`** (`step0.test_converter_inventory`). The fixture creates a 100×100 pure-white PDF then requests Hindi OCR while only English Tesseract is available. Because it may be a blank-page case, replace/strengthen the fixture or prove OCR was required before classifying this as a product failure; do not silently treat it as a pass.
2. **Preconverted-link discovery returns 0, expected at least 13** (`step0.test_preconverted_links`). `runtime/step0/catalog.json` is absent and required catalog IDs are missing in this staged runtime. Related manifest-pair verification is skipped. Re-run with the correct catalog before making a corpus-discovery acceptance claim.
3. **Step 2 proposals response lacks `proposals`** (`step0.test_server_routes`). Confirmed GET route-order issue above.
4. **Modern History story test expects a `Part ...` segment title** (`step1.tests.test_story_builder`) but gets `Historical Background and Making of the Constitution`. `story_builder.py` documents that segment titles remain topic titles and unsupported topics go to “Further topics”; align the test and product contract.
5. **Step 4 image-prompts listing lacks `batches`** (`step4.tests.test_image_prompts_routes`). Confirmed specific GET is shadowed by the generic Step 4 state handler.
6. **Perchance source declaration assertion fails** (`step4.tests.test_perchance_cli`): the expected exact “Exit codes: 0 success, 2 timeout / page structure failure, 1 bad usage” declaration is absent. This is a source-contract/documentation test failure; it does not establish that the live external Perchance service was tested.
7. **C1 checklist count test expects 12, implementation exposes 13** (`testing.e2e.test_api_contract`). The current validator emits C1-01 through C1-13. This is test/spec version drift.
8. **Live GET contract fails with HTTP 404** (`/api/step0/book-index`). Confirmed response and source location above.
9. **UI CSS test says “Built frontend CSS missing”** (`testing.e2e.test_ui_e2e`). The test sets `ROOT` to the `testing/` directory and looks for `testing/frontend/dist/assets`; the actual Vite build output is `frontend/dist/assets`, exists, and contains both theme selectors. This is a test path bug, not missing built CSS.
10. **Modern History Step 3–5 E2E returns checker `ok=false`**. A direct reproduction of the test’s small synthetic chapter fixture against the staged target code shows `data_fact_checker` reports 0% subject-category and MP-fact coverage, `mp_current_affairs` count 0 (“No MP-related current affairs detected”), `all_books_coverage` has 0 linked run entries, and the current-affairs checker has no Step 1 subtopics. The fixture does not satisfy those positive-checker requirements; revise the fixture/contract or provide complete evidence before treating this as a production-content verdict.
11. **Live Step 3 content-quality roundtrip returns empty chapter HTML** (`testing.integration.test_webapp_content_quality`). POST `/api/step3/generate` returns 200, but GET `/api/step3/chapter` is intercepted by the generic route and has no `html` field. Confirmed route bug.

**Ten skips and their limits:** two Step 0 tests cannot verify OCR because `rapidocr_onnxruntime` is not installed; two catalog/preconverted-link checks lack runtime catalog IDs; two Step 1 real-corpus tests lack their source corpora; Step 1 acceptance-record test has no acceptance directory; Step 4 PDF proof test has no `msedge`; two E2E Step 0 tests lack `runtime/step0/book_md_index.json`. These are blocked/not-run evidence, not passes.

### Builds, static checks, browser, and package audit

- `mppsc new nov/frontend`: `npm ci` and `npm run build` passed; 586.08 kB JS chunk warning. Built CSS is present at `frontend/dist/assets` and contains both theme selectors.
- Root `webapp/`: `npm ci`, `npm run build`, and `npx tsc --noEmit --pretty false` passed. `npm run lint` exited at the interactive ESLint configuration prompt, so a noninteractive lint pass is **not** evidenced.
- Python syntax: 232 Python files compiled; one file named `mppsc new nov/step0/check_polity_simple.py` is actually a Windows batch script and fails Python compilation. This is a tooling/extension hygiene problem, not a test-suite failure.
- Browser automation: unavailable here (no Chromium/Edge executable and no Playwright/Puppeteer module). The Step 0 `test_browser.cjs` was not run. The Python UI contract test is not a browser test.
- `npm audit --omit=dev --audit-level=high`: **3 findings** in the Next app dependency tree: Next.js critical, PostCSS high, YAML moderate. The target manifest pins Next `14.2.0`; audit metadata offered Next `14.2.35` and YAML `2.9.1`. Treat this as a release blocker until dependencies/lockfile are remediated and the audit is clean.

## 5. Prioritized issue register

| ID | Severity | Finding / impact | Recommended action |
|---|---|---|---|
| A-01 | **Blocker** | Step 1 TOC/skeleton evidence exists for only 3/13 subjects; the other 10 have no coverage evidence. | Keep missing subjects explicitly `NO_EVIDENCE`; produce source-bound TOC/skeleton/coverage artifacts and fresh validation per subject before claiming coverage. |
| A-02 | **High** | All three available Step 1 validators fail; Owner Accept is pending. Polity references a quarantined book; page labels, source identity, freshness and syllabus provenance are incomplete. | Resolve quarantine, identity/provenance gaps and locator/page-label evidence; regenerate matching TOC/skeleton/coverage stamps; obtain an explicit Owner decision. |
| A-03 | **High** | Step 0–4 broad GET handlers shadow detail routes, breaking book index, proposals, chapter HTML, visual options and image-prompt listings. | Match exact routes before generic subject/state fallbacks; add payload-shape tests for each GET route and the live Step 3 roundtrip. |
| A-04 | **High** | Next subject/chapter APIs return envelopes while the page expects arrays; Next TOC accept/reject POSTs return 404. Subject registry counts also differ (5/10/13). | Define one typed API contract and subject registry; unwrap envelopes or return arrays consistently; add/route accept and reject endpoints to the actual backend. |
| A-05 | **Critical** | Next.js dependency audit reports a critical vulnerability, plus high and moderate vulnerabilities. | Upgrade Next/PostCSS/YAML to patched compatible versions, regenerate lockfile, rerun production build and audit before exposure. |
| A-06 | **High** | Next rewrites point to 8095 and return 500 when no service is listening; backend defaults to 8765 and other apps use 8088–8090. | Publish a single supported startup/config matrix; ensure the service targeted by each rewrite is started and health-checked. |
| A-07 | **Medium** | Committed statuses conflict with fresh validation and carry different internal revisions; several subjects have statusless/missing report records. | Bind every report to the audited commit and artifact hashes; distinguish `NOT_RUN`, `NO_EVIDENCE`, and `FAIL`; regenerate stale rollups. |
| A-08 | **Medium** | 11 test failures include real API defects, stale contracts, and missing local fixtures. | Fix confirmed product defects; correct stale C1/story/CSS contracts; stage the real catalog/corpora/browser/OCR dependencies and rerun the full suite. |
| A-09 | **Medium** | Home intake component’s `onChange` callback is a no-op, so parent-level state/persistence is lost. | Lift intake state to the parent or persist it through a documented API; add a remount/persistence test. |
| A-10 | **Low** | Step 0 README/default/test ports disagree; Windows launcher is host-path-specific; a `.py` file contains batch syntax. | Normalize launch instructions, use a repository-relative launcher path, and rename or convert the mislabeled script. |

## Recommended acceptance sequence

1. Treat all 10 missing Step 1 subjects as **no coverage evidence**. Do not infer success from a subject folder, generic status report, or the cross-step test total.
2. For Polity, Modern History, and Economy, resolve the fresh validator failures, regenerate complete `coverage.json` and source identity/page-label evidence, reconcile the Modern History count discrepancy, then rerun validators. Keep Owner acceptance separate from automated validation.
3. Fix and regression-test specific GET dispatch before any further downstream Step 2–4 acceptance. Verify the Step 3 GET returns the generated HTML and Step 4 listing returns the required `batches` envelope.
4. Align Next.js API response shapes, subject slugs, accept/reject routes, and backend ports. Test the running Next + backend topology rather than only compiling each application independently.
5. Patch dependency findings, make lint noninteractive, and fix the test fixtures/contracts identified above. Rerun the full Python suite plus genuine browser, OCR, catalog, and corpus checks in a complete authorized environment.
6. Publish a subject-by-subject, revision-bound Step 0–5 evidence matrix. Keep `NO_EVIDENCE`, `NOT_RUN`, `FAIL`, and `PASS` distinct.

## Key target source references

- Step 0 route order: `mppsc new nov/step0/server.py:2406-2418`, `2728-2778`, `2784-2833`, `2846-3025`, `2905-2933`.
- Next subject/chapter envelopes: `webapp/src/app/api/subjects/route.ts:5-18`; `webapp/src/app/api/subjects/[subject]/chapters/route.ts:22-32`.
- Next client array assumptions: `webapp/src/app/page.tsx:14-31`, `163-183`; TOC actions `219-290`; intake callback `414-460`.
- Next rewrites/build mode: `webapp/next.config.js:1-25`; backend helper `webapp/src/lib/polityApi.ts:50-96`.
- Vite proxy: `mppsc new nov/frontend/vite.config.ts:4-19`.
- Test contract mismatches: `mppsc new nov/testing/e2e/test_api_contract.py:69-95`; CSS root check `mppsc new nov/testing/e2e/test_ui_e2e.py:25-44`; Modern E2E `mppsc new nov/testing/integration/test_pipeline_e2e_modern.py:98-183`; Step 3 roundtrip `mppsc new nov/testing/integration/test_webapp_content_quality.py:63-111`.
- Step 1 story contract: `mppsc new nov/step1/story_builder.py:1-24` and its Modern History test in `mppsc new nov/step1/tests/test_story_builder.py:186-...`.
