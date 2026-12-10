# MPPSC Master Factory — Solution Design and User Stories

**Status:** Proposed solution; acceptance criteria drafted; no product-code fixes made
**Created:** 2026-11-16 UTC
**Audit:** `work/reports/DEEPAI-MASTER-FACTORY-AUDIT-199c8d0e.md`
**Remediation plan:** `work/reports/DEEPAI-MASTER-FACTORY-REMEDIATION-PLAN-199c8d0e.md`
**Audited target:** `199c8d0e4ca7e6550bd433a0cb9e9330ab9d58fb`
**Current branch snapshot when drafted:** `arena/0bc8aeb1-mp` at `9a57b4fca9efb296d1b94cda0a4963d7dc22b1eb`

## 1. Solution summary

The remediation is a combination of deterministic API dispatch, one supported frontend/API topology, coherent source-bound Step 1 artifact generation, real owner review, and a revision-bound validation/release gate. The solution must be applied only after confirming the target revision: the audited SHA has a 5,258-line Step 0 server, a Next.js `webapp/`, and Step 1 runtime artifacts, while the current branch snapshot has a 364-line Step 0 server and lacks those audited Next.js/runtime paths. The first story is therefore to reconcile the target and reproduce the findings; the audit's old line references are not implementation instructions for a different tree.

### Recommended design decisions

1. **API dispatch:** Replace broad-prefix-first `if` dispatch with explicit method/path matching. Exact routes are resolved before state/subject fallbacks. Keep query parameters out of route identity. Add route-contract tests before changing behavior.
2. **Endpoint contracts:** Document and test each existing endpoint's exact response schema. Do not globally wrap unrelated Step 0 responses and accidentally break clients. For Next.js proxy routes, keep an explicit success/error envelope and make the typed client unwrap and validate it. Do not turn API errors into silent empty arrays.
3. **Canonical UI:** Record an architecture decision (ADR) naming one supported interface. **Recommendation:** use Vite Factory Studio as canonical unless the product owner confirms Next.js is required. If Next.js is retained, it must meet all stories below, including security and integration gates. Do not leave two competing dashboards with different subject registries and ports.
4. **Subject registry:** Create one versioned, language-neutral registry of the 13 canonical subject slugs and display metadata. The API and supported UI must consume it or generated outputs from it; no independent hard-coded 5-, 10-, or 13-subject lists.
5. **Step 1 artifacts:** Generate `toc.json`, `skeleton.json`, `coverage.json`, and `pages.json` as one atomic bundle from an approved source manifest. Include `schema_version`, `subject_id`, `generation_id`, `generated_at_utc`, `source_manifest_sha256`, and tool version. Validate the bundle in a staging directory and publish it only if validation passes. Keep the prior bundle intact on failure.
6. **Evidence and acceptance:** Represent automated validation separately from owner approval. Use `PASS`, `FAIL`, `NOT_RUN`, `NO_EVIDENCE`, `OWNER_PENDING`, and `OWNER_ACCEPTED`; never coerce a missing artifact or skipped test into a pass.
7. **Runtime configuration:** Use one documented configuration source for service URLs/ports, plus health checks. A browser calls same-origin/relative routes through the dev or production proxy; it must not call `localhost`. Keep deployment secrets and source/runtime data out of generated frontend bundles.

## 2. API contract table for the audited target

These are the contracts already visible in the audited target's specific handlers and should be preserved when fixing route ordering. If M0 selects another revision, inspect its contract before using this table.

| Method and path | Required result on the audited target | Regression assertion |
|---|---|---|
| `GET /api/step0/book-index` | `200` JSON containing `books`, `chapters`, `total_books`, `linked_md_count`, `step0_books`, and `updated_at` | A book-index request must not enter the generic `/api/step0/{subject}` handler or return `Unknown subject: book-index`. |
| `GET /api/step2/proposals?book_id=…` | `200` JSON containing `book_id` and `proposals` | The result has a `proposals` key even when the valid fixture has an empty proposal list. |
| `GET /api/step3/chapter?name=…` | `200` JSON with `name`, `bytes`, and `html` for a valid generated chapter | `html` is a non-empty string for the fixture; generate then fetch returns the generated chapter, not a list/state payload. |
| `GET /api/step4/image-prompts?subject=…` | `200` JSON returned by the image-prompt state loader, including the documented `batches` collection | The result is an image-prompt listing, not Step 4 state. |
| `GET /api/step4/visual-options?topic=…` | `200` JSON containing `topic`, `options`, and `decision`; without `topic`, return the all-topic `topics` and `decisions` payload | Both variants match their schema and neither returns Step 4 state. |

For Next.js proxy endpoints, the audited responses are `{ ok: true, subjects: [...] }` and `{ ok: true, subject, chapters: [...] }`, with `{ ok: false, error }` on failures. The client must validate `ok`, extract `subjects`/`chapters`, and surface failures to the UI. Silently returning `[]` on an HTTP or parse error is prohibited because it looks like valid empty data.

## 3. User stories and acceptance criteria

Priorities: **P0** blocks any remediation/release; **P1** blocks an integrated release; **P2** is required before a full quality/release claim. A story is accepted only on the M0-selected target and with evidence attached to the tested commit.

### Epic A — establish the correct baseline

#### US-00 — Confirm the remediation target (P0)
**As a release lead, I want every finding tied to the exact source revision being fixed, so that stale audit findings are not applied to a different codebase.**

Acceptance criteria:
- **Given** the audit report names target SHA `199c8d0e…` and the current branch has a different tree, **when** remediation is authorized, **then** the target commit/ref, repository tree, and runtime-artifact location are recorded before implementation begins.
- **Given** each audit item, **when** focused probes and path checks run on the selected target, **then** it is classified `REPRODUCED`, `ALREADY_FIXED`, `NOT_APPLICABLE`, or `UNCONFIRMED` with command/output evidence.
- **Given** a finding does not reproduce, **when** the plan is updated, **then** it is not “fixed” by speculative code changes; its disposition is documented.

### Epic B — deterministic API behavior

#### US-01 — Resolve exact API routes before generic fallbacks (P0)
**As a frontend/API consumer, I want an exact endpoint to reach its intended handler, so that broad state routes cannot shadow detail endpoints.**

Acceptance criteria:
- **Given** each of the five GET paths in the API contract table, **when** the exact method/path is requested with its fixture, **then** the specific handler is selected and its schema assertion passes.
- **Given** a generic Step 0–5 state route, **when** it is requested, **then** existing state behavior remains unchanged.
- **Given** an unknown path below a Step prefix, **when** it is requested, **then** it returns the documented not-found response and is not accepted as a subject/state route by accident.
- **Given** a route has query parameters, **when** route matching occurs, **then** the path chooses the handler and validated query values choose its resource; query strings do not alter dispatch priority.

#### US-02 — Retrieve the Step 0 book index (P0)
**As a dashboard user, I want the Step 0 book/chapter index to load, so that I can select available material.**

Acceptance criteria:
- **Given** a valid test runtime with books and chapters, **when** I call `GET /api/step0/book-index`, **then** I receive HTTP 200 and the documented index keys.
- **Given** an empty but valid test runtime, **when** I call the endpoint, **then** it returns a valid empty index, not a 404 or a fabricated book count.

#### US-03 — Read Step 2 proposals (P0)
**As a reviewer, I want proposals returned as proposals, so that I can inspect Step 2 outputs.**

Acceptance criteria:
- **Given** a valid `book_id`, **when** I call `GET /api/step2/proposals`, **then** the response contains that `book_id` and a `proposals` array.
- **Given** the Step 2 service is unavailable or the book is invalid, **when** I call the endpoint, **then** I receive the documented error status/body rather than a successful Step 2 state object.

#### US-04 — Read the generated Step 3 chapter (P0)
**As a chapter author/reviewer, I want to fetch the chapter I just generated, so that I can inspect its HTML.**

Acceptance criteria:
- **Given** a test fixture chapter, **when** generation succeeds and I fetch its name, **then** the response contains the matching `name`, byte count, and HTML string.
- **Given** the chapter does not exist or its name is invalid, **when** I fetch it, **then** the endpoint returns the documented 4xx response without reading outside the chapter directory.
- **Given** a successful POST-generate/GET-fetch roundtrip, **when** response content is compared, **then** the fetched HTML matches the generated artifact hash/content.

#### US-05 — List Step 4 image prompts and visual options (P0)
**As an editor, I want prompt batches and visual candidates from their detail APIs, so that I can review Step 4 content.**

Acceptance criteria:
- **Given** a valid subject, **when** I call `GET /api/step4/image-prompts`, **then** I receive the image-prompt loader's documented payload with `batches`.
- **Given** a topic, **when** I call `GET /api/step4/visual-options?topic=…`, **then** I receive that topic, its `options`, and its `decision`.
- **Given** no topic, **when** I call the visual-options endpoint, **then** I receive the all-topic `topics` and `decisions` response.

### Epic C — a supported and integrated user interface

#### US-06 — Declare one canonical frontend (P1)
**As a product owner, I want one supported dashboard, so that users and maintainers do not rely on two inconsistent interfaces.**

Acceptance criteria:
- **Given** the current Vite and audited Next.js surfaces, **when** the UI architecture is reviewed, **then** an ADR names the canonical app, its supported routes, build command, and deployment owner.
- **Given** the recommended Vite choice is approved, **when** the release is packaged, **then** the Next.js app is not represented as a supported production UI; its retirement is explicit and its build/deploy path is removed only with owner approval.
- **Given** the product owner requires Next.js, **when** the ADR records that choice, **then** US-07 through US-10 apply to Next.js and its dependency findings remain release-gating.

#### US-07 — Load subjects and chapters through a typed contract (P1)
**As a dashboard user, I want the full canonical subject list and its chapters to load accurately, so that the UI reflects the actual pipeline.**

Acceptance criteria:
- **Given** the canonical registry contains 13 subjects, **when** the supported UI requests subjects, **then** all 13 canonical slugs are returned once each in the documented order, with no hard-coded divergent list.
- **Given** the API returns the documented success envelope, **when** the client parses it, **then** it returns a validated subject/chapter array to the view.
- **Given** the API returns a non-2xx response, malformed JSON, or `{ok:false}`, **when** the client handles it, **then** the UI shows an error/retry state and does not silently show an empty list as success.
- **Given** the registry changes, **when** API/UI contract tests run, **then** they detect missing, duplicate, or unknown slugs.

#### US-08 — Record TOC acceptance and rejection (P1)
**As an authorized owner/reviewer, I want to accept or reject a specific TOC revision, so that human approval is auditable and cannot be confused with automated validation.**

Acceptance criteria:
- **Given** a current, validated TOC and an authorized reviewer, **when** they accept it, **then** the action persists the subject, TOC artifact hash/generation ID, reviewer, UTC time, and decision; the UI reads back that record after reload.
- **Given** a reviewer rejects a TOC, **when** they submit a non-empty reason, **then** the rejection and reason persist against that TOC revision and the UI identifies it as needing revision.
- **Given** a stale or missing TOC, **when** acceptance is attempted, **then** the API rejects it and does not create an accepted record.
- **Given** an unauthenticated/unauthorized request or malformed payload, **when** accept/reject is called, **then** the API returns an appropriate error and changes no acceptance state.
- **Given** Next.js is retained, **when** the UI calls `/api/step1/prepared-toc/accept` and its rejection/report endpoint, **then** neither action returns 404 and both follow the same persisted decision model.

#### US-09 — Use a single tested service topology (P1)
**As an operator, I want one documented API base URL and health check, so that the UI connects to the backend in local, test, and preview environments.**

Acceptance criteria:
- **Given** supported service configuration, **when** the app starts, **then** each API service has one explicit configurable bind/upstream port and a health endpoint; conflicting defaults are removed or documented as separate services.
- **Given** the browser is running behind a dev/preview proxy, **when** it makes API calls, **then** it uses same-origin/relative URLs and the proxy reaches the configured backend; browser code contains no hard-coded `localhost`/`127.0.0.1` backend URL.
- **Given** an upstream is unavailable, **when** the UI loads, **then** it shows a clear connection error; the integration test does not treat a frontend-only build as backend connectivity.

#### US-10 — Preserve Home Intake state (P2)
**As an intake operator, I want my source-scope and review changes saved, so that they are not lost when the component rerenders or remounts.**

Acceptance criteria:
- **Given** I update an intake item, **when** the component calls `onChange`, **then** the parent receives the updated state or a documented persistence API stores it.
- **Given** I navigate away and return or reload, **when** saved intake data is loaded, **then** the same values and review status are shown.
- **Given** persistence fails, **when** I save, **then** the UI reports failure and does not show a false saved state.

### Epic D — trustworthy Step 1 evidence

#### US-11 — Generate a coherent artifact bundle (P1)
**As a subject reviewer, I want TOC, skeleton, coverage, and page evidence generated from one approved source snapshot, so that counts and locators are reproducible.**

Acceptance criteria:
- **Given** an approved subject source manifest, **when** Step 1 generation completes, **then** all four required JSON files exist and carry the same `generation_id`, subject ID, source-manifest hash, schema version, and generation timestamp.
- **Given** any artifact is missing, malformed, stale, or has a mismatched generation/source hash, **when** validation runs, **then** the bundle fails and is not promoted over the last valid bundle.
- **Given** the node array contains `N` nodes, **when** coverage totals are calculated, **then** the declared total equals `N` and covered/gap counts sum exactly to `N`.
- **Given** page evidence is recorded, **when** printed page labels are not observed, **then** they are explicitly `UNOBSERVED`/`NOT_RUN`, not inferred from a PDF sheet number.
- **Given** an approved book manifest contains a book, **when** the `pages.json` bundle is validated, **then** the book has page evidence or an explicit, reasoned non-observation state; an absent file is a failure.

#### US-12 — Remove quarantined Polity source from usable artifacts (P1)
**As a Polity reviewer, I want quarantined books excluded from accepted coverage, so that invalid sources cannot make a TOC appear complete.**

Acceptance criteria:
- **Given** book `1307f2201fea6637d62961de` is quarantined, **when** Polity artifacts are regenerated, **then** none of its three audited TOC rows or two skeleton nodes are present as usable entries.
- **Given** quarantine history is retained, **when** a reviewer inspects the source manifest/evidence, **then** the book and exclusion reason remain traceable without treating it as approved coverage.
- **Given** validation runs, **when** any active TOC/skeleton node references the quarantined ID, **then** the Polity validator fails.

#### US-13 — Reconcile Modern History coverage counts (P1)
**As a Modern History reviewer, I want aggregate coverage to equal the actual node list, so that progress figures cannot conceal missing nodes.**

Acceptance criteria:
- **Given** the audited mismatch of 1,546 total/1,503 covered versus 1,530 nodes/1,487 covered, **when** the source-of-truth data is reviewed and regenerated, **then** the resolution of the 16-node discrepancy is documented.
- **Given** the new artifacts, **when** the validator runs, **then** coverage total equals the number of nodes and covered plus gap equals total, with no unexplained delta.
- **Given** TOC, skeleton, and coverage are emitted, **when** freshness is checked, **then** they share the same generation ID and source manifest hash.

#### US-14 — Adjudicate Economy duplicate-title clusters (P1)
**As an Economy reviewer, I want repeated headings checked against source locations, so that distinct sections are not incorrectly merged or counted twice.**

Acceptance criteria:
- **Given** the four audited duplicate-title clusters, **when** each is reviewed, **then** it is recorded as either a legitimate repeated heading or a confirmed duplicate with source/page evidence and a reviewer decision.
- **Given** two headings are distinct source occurrences, **when** artifacts are generated, **then** both remain with distinct locators.
- **Given** a duplicate is removed, **when** the mapping is inspected, **then** the retained node points to the removed source row and the audit trail records the reason.

#### US-15 — Produce source-bound coverage for the other 10 subjects (release blocker)
**As a candidate preparing coverage across all subjects, I want each subject processed from approved source material, so that no subject is reported as covered without evidence.**

Acceptance criteria:
- **Given** one of the 10 subjects has approved source books and syllabus provenance, **when** Step 1 runs, **then** its TOC, skeleton, coverage, and page evidence are generated as one bundle and pass the same subject validator.
- **Given** an input source or required provenance is unavailable, **when** status is published, **then** the subject remains `NO_EVIDENCE` or a specific blocked state; no empty/synthetic artifact is labelled `PASS`.
- **Given** the release claims full 13-subject coverage, **when** the release gate runs, **then** every subject has a passing current artifact bundle; any subject without one blocks that claim.

#### US-16 — Keep human acceptance separate from validator results (P1)
**As an owner, I want automated quality and my approval shown separately, so that a validator pass cannot be mistaken for an accepted TOC.**

Acceptance criteria:
- **Given** automated validation passes but no owner decision exists, **when** status is displayed, **then** validation is `PASS` and owner state is `OWNER_PENDING`.
- **Given** an owner decision is made, **when** it is recorded, **then** it references the exact artifact generation/hash and cannot silently approve a later regenerated TOC.
- **Given** required C1 identity, syllabus provenance, page evidence, or checklist checks are `NOT_RUN`/incomplete, **when** a subject is evaluated, **then** the report shows the specific blocker rather than an aggregate percentage alone.

### Epic E — reliable test and release gates

#### US-17 — Distinguish product failures from test/spec/fixture gaps (P1)
**As a maintainer, I want each failing test to have a valid contract and adequate fixture, so that test results identify real regressions.**

Acceptance criteria:
- **Given** the reported failures for OCR, catalog fixtures, story titles, Perchance declaration, C1 count, CSS path, and Modern History synthetic E2E, **when** each is triaged, **then** its outcome is one of product defect, stale contract, invalid fixture, or environment blocker with rationale.
- **Given** a positive E2E fixture, **when** content checkers run, **then** the fixture contains the documented evidence needed for a positive result; negative behavior is tested separately.
- **Given** a test requires OCR, browser automation, real corpus/catalog, or acceptance records that are unavailable, **when** the suite runs, **then** it reports `NOT_RUN`/skipped with reason and is never counted as a pass.
- **Given** the full suite is rerun on the selected target, **when** results are published, **then** no confirmed product failure remains unexplained and the baseline `859 passed / 11 failed / 10 skipped` is not reused as a new result.

#### US-18 — Secure supported frontend dependencies and make checks reproducible (P1)
**As a release owner, I want deployable packages and CI checks to meet security/build standards, so that known critical/high vulnerabilities and interactive-only checks do not reach release.**

Acceptance criteria:
- **Given** Next.js is retained, **when** production dependencies are audited using current advisory data, **then** there are zero critical/high findings; the lockfile is regenerated and a clean install/build/typecheck passes.
- **Given** Next.js is retired, **when** release packaging is inspected, **then** it is absent from supported build/deploy paths and is not described as a fixed-but-still-deployed app.
- **Given** the supported frontend, **when** lint runs in automation, **then** it is noninteractive and exits successfully; build and TypeScript checks are run against the same lockfile.
- **Given** operational scripts and docs are checked, **when** a developer follows them, **then** ports and paths match the tested topology and no developer-specific absolute launcher path is required.

#### US-19 — Publish a revision-bound release evidence matrix (P1)
**As a release reviewer, I want every status linked to the exact source and artifacts tested, so that stale reports cannot be presented as current acceptance.**

Acceptance criteria:
- **Given** each subject and Step 0–5 report, **when** the matrix is generated, **then** it records commit SHA, source/artifact hashes or generation ID, check name/command, environment, timestamp, status, and blocker/reason.
- **Given** a check was skipped or an artifact is absent, **when** matrix status is computed, **then** it is `NOT_RUN` or `NO_EVIDENCE`, not `PASS` or zero coverage.
- **Given** a report references a different revision, **when** the rollup is generated, **then** it is marked stale and excluded from the current release gate.
- **Given** the release gate is evaluated, **when** any mandatory API, data, security, test, or owner-acceptance criterion is unmet, **then** the result is `BLOCKED` with the precise unmet criteria.

## 4. Delivery order and dependencies

1. **US-00 (P0):** identify the exact implementation target and re-probe the findings. No remediation story starts before this gate.
2. **US-01–US-05 (P0):** add route contracts, fix exact dispatch, and verify live Step 3 generation/readback.
3. **US-06–US-10 (P1/P2):** record canonical frontend and topology decisions, then align contracts, registry, approval actions, and intake persistence. UI work depends on the owner decision.
4. **US-11–US-16 (P1):** repair the three existing subjects and build the repeatable pipeline; process the other 10 as sources become approved. These data tasks can run in parallel with API work after US-00.
5. **US-17–US-18 (P1):** fix test contracts/fixtures and security/build checks after API/UI decisions are settled; acquire missing browser/OCR/corpus capabilities for release validation.
6. **US-19:** regenerate the full evidence matrix and obtain final owner/release sign-off.

## 5. Definition of done

The remediation is done only when:

- The selected target revision is recorded and all in-scope audit findings have current dispositions.
- The five specific GET contracts pass, including the Step 3 generate/fetch roundtrip.
- One canonical frontend and tested backend topology are documented; all 13 subject slugs come from one registry.
- All 13 subjects have coherent source-bound Step 1 artifact bundles and passing fresh validators for a full-coverage claim; owner decisions are separately recorded.
- Polity has no active references to the quarantined book; Modern History counts reconcile; Economy duplicate clusters have auditable decisions.
- No confirmed product failures, unlabelled skips, critical/high dependency findings, or stale reports are represented as passes.
- The final Step 0–5 evidence matrix is revision-bound and the owner/release disposition is explicit.
