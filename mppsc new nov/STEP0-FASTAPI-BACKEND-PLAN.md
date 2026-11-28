# Step0 backend/frontend contract and Kilo build request

Status: proposed architecture and bounded implementation request from Researcher2 following Owner instruction. Not a claim that Kilo is invoked or that factory integration is complete. Scope: shared PDF-to-Markdown tool and Step0 only.

## 1. Decision and current evidence

Recommend FastAPI, Pydantic request/response models, SQLAlchemy 2 and Alembic, with SQLite for the initial single-host installation. Keep the existing frontend framework and inspect its actual factory revision before choosing adapters. Django/DRF is reasonable if the current app already relies on Django administration/authentication; do not introduce a second framework just to follow this recommendation.

R2 checkout has `webapp/src` but no `webapp/package.json`. Chief previously reported a Next.js-style app under `webapp/` on factory. Therefore framework/build commands must be confirmed from the actual factory checkout, not inferred from this incomplete snapshot.

Inspect and reuse `mppsc new nov/step0/worker.py`, tests and extraction recipes. The existing `server.py` is a standard-library prototype server, not the desired durable API architecture. Adapt useful behavior; do not run its JSON catalog beside a competing SQLite truth.

No Redis/Celery, vector database, Kubernetes, microservices or external AI API is required initially. CPU-heavy extraction/OCR must NOT run inside FastAPI request handlers or in-memory background tasks as the durable job system.

## 2. Runtime architecture

```text
Browser: existing frontend
  Tools / PDF to Markdown        Library / Modern History / Step0
                 \                /
              same typed API client
                       |
         same-origin /api/v1/step0/* proxy
                       |
                 FastAPI service
           validation / access / transactions
                   |          |
            SQLite catalog    private artifact service
                   |                  |
       separate Python worker    configured storage roots
                   |
         bounded native / local OCR subprocesses
```

Frontend never calls a different host's localhost. Actual web server proxies API routes to the private backend. Bind appropriately to the runtime and allow only configured origins/hosts. In Arena a preview must support its actual proxy hostname; do not wildcard CORS with credentials. Never expose copyrighted artifacts via a public unauthenticated preview.

Initial worker: one separate supervised process, transactional job claims and bounded subprocess execution. Persist job state before acknowledgment. Use short DB transactions, WAL/busy timeout as appropriate, explicit concurrency limits and no OCR inside DB transactions. API process count and worker count must be documented; production defaults should not accidentally spawn one scheduler per API worker.

## 3. Data model

- Book: stable ID, title, subject, edition/language evidence, unknown fields allowed.
- SourceFile: content hash, configured root reference, relative private locator, bytes/page count, aliases and source availability. Same bytes may have aliases; editions must not be merged by title.
- TranscriptVersion: hash, source binding, producer/import provenance, coverage, method/settings, quality flags, artifact ID. Immutable versions.
- ImportCandidate/ImportRun: inspected roots, proposed bindings, conflicts, decisions and counts. Discovery is not automatic approval of uncertain matches.
- Job/Attempt: kind, source/settings identity, state, progress phase/units, lease/heartbeat, cancel request, errors and attempt lineage.
- PageResult: PDF index, printed label if actually known, extraction method, errors/quality flags and text locator. Never infer printed page offset.
- Artifact/Backup: opaque ID, private locator, type, bytes, hash, verification evidence.
- ValidationRun: source/output/settings hashes, check results, suspicious pages and reviewed coverage. Automated pass is not fidelity acceptance.
- ReviewAnnotation: page, issue/disposition, actual authenticated reviewer, inspected artifact hashes. Identity comes from trusted request/session context, not arbitrary reviewer names in payloads.
- Event: durable ordered job event ID, timestamp, safe structured message. No full private book text or secrets in operational logs.

Do not collapse extraction status, automated validation status and human/independent review status into one completed flag.

## 4. API count: 24 MVP operations

Count means method-plus-path operations, not 24 separate Python programs. Prefix all routes with `/api/v1/step0`. Generated OpenAPI is the executable contract. Later stages are deliberately excluded.

| # | Method and route | Purpose |
| --- | --- | --- |
| 1 | GET /health | Liveness/readiness, no sensitive paths. Return failure status for unavailable required dependencies. |
| 2 | GET /capabilities | Real native/OCR languages, versions, configured limits and unsupported paths. |
| 3 | GET /subjects | Subject groups with defined source/book/transcript denominators. |
| 4 | GET /books | Paginated searchable/filterable real catalog. |
| 5 | GET /books/{book_id} | Detail, transcript versions, backups, quality and allowed actions. |
| 6 | POST /imports | Start asynchronous source/transcript discovery dry-run on server-configured root IDs. |
| 7 | GET /imports/{import_id} | Status, paginated candidate bindings, counts, conflicts and provenance. |
| 8 | POST /imports/{import_id}/commit | Apply explicitly selected safe candidates; copies/registration happen in durable work, originals retained. |
| 9 | POST /books/{book_id}/inspections | Queue per-page inspection, return job reference. |
| 10 | POST /books/{book_id}/conversions | Queue native/OCR/mixed conversion, respecting existing usable MD and duplicate guards. |
| 11 | GET /jobs | Filtered/paginated job list. |
| 12 | GET /jobs/{job_id} | Actual phase, progress units, attempt/error and output references. |
| 13 | GET /jobs/{job_id}/events | Ordered cursor-based event polling, bounded page size. |
| 14 | POST /jobs/{job_id}/cancel | Durable cancellation request, not an immediate cancelled claim. |
| 15 | POST /jobs/{job_id}/retry | Create a safe linked attempt, retain prior outputs. |
| 16 | GET /books/{book_id}/transcripts/{transcript_id} | Bounded page/range text preview, version and coverage metadata. |
| 17 | GET /artifacts/{artifact_id}/download | Controlled PDF/MD/TXT download using opaque IDs. |
| 18 | GET /books/{book_id}/pages/{page_index}/image | Bounded rendered source page for source/text comparison. |
| 19 | POST /books/{book_id}/validations | Queue automated checks bound to exact transcript/source versions. |
| 20 | GET /validations/{validation_id} | Findings, checks, suspicious-page counts and review coverage. |
| 21 | GET /books/{book_id}/pages | Paginated page accounting and review/quality filters for selected transcript. |
| 22 | POST /books/{book_id}/review-annotations | Persist actual page findings/dispositions against exact artifact version. No implicit acceptance. |
| 23 | GET /books/{book_id}/backups | Actual backup versions, hashes and verification status. |
| 24 | POST /books/{book_id}/backup-verifications | Queue checksum verification; do not invent missing backups. |

PDF copy/backup is part of import/conversion policy and durable work, not a separate browser filesystem API. Transcript metadata is included in book detail; do not add endpoints solely to duplicate it. Initial known-root imports avoid introducing a public upload surface. Uploads, bulk action endpoints, SSE, user administration and stage approval APIs are deferred pending real need and authorization.

## 5. Contract conventions

- IDs are opaque. Browser input cannot specify arbitrary local paths, command strings, executables or engine installation commands.
- Long work returns HTTP 202 with job_id and status URL; completed reads use 200, synchronous annotation creation may use 201. Import discovery returns import_id plus job_id; commit returns durable job_id and import revision.
- Mutation Idempotency-Key: persist key, actor, operation and request hash. Same request returns its existing response; changed payload under same key is 409. Make DB uniqueness/transactions enforce duplicate active job guards.
- Imports bind selections to a dry-run revision/source snapshot. Detect stale or changed files before committing/copying. Ambiguous candidates require explicit selection, never auto-attach by title.
- Standard errors: error.code, message, request_id, safe details and retryable. Use 404 unknown/inaccessible resource, 409 state conflict, 422 invalid input, 503 unavailable capability; no private paths/stack traces in browser errors.
- Bound list page sizes, preview bytes, page-render dimensions, worker limits and timeouts. Stable cursor ordering for events; document progress denominator and phase.
- Validate transcript belongs to book/source. Prevent traversal, symlink escape and unauthorized artifact access. Sanitize Markdown or show escaped text; disable active HTML/scripts.
- Cookie-authenticated mutations need CSRF protection. Existing frontend/session auth should be reused via verified integration, not a fabricated trust header. If auth is unavailable, keep service private/local and report preview blocked; do not publicly expose book endpoints.
- Cancelling running work is best effort until worker confirms termination. Windows and POSIX subprocess cleanup require explicit tests. Retry is not claimed page-resume unless implemented and verified.
- Validation report: page-accounting/encoding/short-output/watermark/script-loss/error/backup/hash checks. Thresholds are heuristics with evidence, not claims of full fidelity. Source/output changes make prior validation stale.

## 6. Frontend/backend ownership and integration

Kilo backend lane proposed owned subtree: `mppsc new nov/backend/`, plus explicitly agreed worker adapter files. Suggested internal layout:

```text
backend/
  pyproject.toml
  app/main.py
  app/api/                 route handlers only
  app/schemas/             Pydantic contracts
  app/models/              SQLAlchemy models
  app/services/            import, artifacts, conversion, validation
  app/worker.py            durable queue consumer
  migrations/              Alembic
  tests/                   unit/integration and contract tests
  README.md                run, config, recovery and limitations
```

Confirm this path against current claims before writing. No competing canonical service. Kilo must stay on its runtime-assigned branch and return a scoped patch/commit; only factory's assigned integrator modifies that branch.

Frontend worker owns explicitly assigned existing UI files and generated typed-client integration. Backend owns OpenAPI/schema definitions; frontend must not hand-maintain competing status enums. Export a nonsecret schema snapshot or generate client types reproducibly. Fixtures are test-only, never production fallback.

Screens: Library home; Tools converter; Modern History Step0 selected-book workspace. Shared book/job hooks/client. Main tabs Overview, Markdown, Processing, Backups, Method; Validate opens real report and source/text comparison. Real empty/loading/error/partial/stale states, accessible status words and responsive layout. Preserve selected book/tab/scroll during polling. Tool and Step0 point at the same artifact versions.

## 7. Bounded build sequence for Kilo

A. Read handover/overnight prompt, inspect actual factory app, current ownership, auth/storage and source transcript stores. Publish actual identity, assigned branch and owned files. Verify free route before inference/delegation; no paid fallback.
B. Confirm FastAPI decision with a short ADR describing actual framework and adaptation. Do not spend the task only planning. Implement app bootstrap, configuration, DB migration and the first OpenAPI contracts.
C. First vertical slice: existing book and existing transcript register -> books/detail -> actual safe text preview/download -> frontend integration instructions. No reconversion required to demonstrate existing work.
D. Add durable import/inspection/conversion jobs and bounded worker using the existing extraction engine. Add native/OCR/mixed capability reporting and safe errors.
E. Add validation/page review, backups, cancellation/retry and recovery with documented unsupported cases. Implement the 24-operation contract, or explicitly mark unfinished operations as unavailable rather than fake success.
F. Return runnable backend, migration/rollback guide, exact tests and API examples using authored fixtures. Supply actual artifact/OpenAPI revisions to UI owner and Chief. Request real non-author review, then repair/retest.

Request one genuine supported free subagent only if useful and authorized, for isolated API/test work. Do not claim a child or independent review when no actual invocation exists. Parent remains accountable. Owner-requested UI parallelism belongs to its actual UI owner; backend Kilo must not silently duplicate it.

## 8. Test and acceptance matrix

Required tests: import dry-run changes nothing; copy checksum and original retention; valid prior transcript reuse; wrong-source/ambiguous binding; duplicates and concurrent submit; safe paths/symlinks; sanitization/unauthorized access; native/mixed/OCR and unsupported Hindi; corrupted PDF and partial output; job crash/restart/lease recovery; cancellation/child cleanup; retry/version retention; hash mismatch/stale validation; event ordering; migration round-trip/rollback and catalog totals; identical API outputs consumed by both entry points.

Chief reported Windows standalone results 1/9 passed, 4 failed, 4 errored: concurrent JSON replace access denied, pypdf compatibility and symlink privilege. Inspect current fixes and verify actual Windows behavior. Moving to SQLite does not by itself prove artifact-file writes are safe. No privilege escalation just to pass tests.

Acceptance evidence: actual backend process and protected reachable route, OpenAPI document, current commit, commands/results, actual book/transcript demonstration, known limitations, genuine non-author findings/retest and separate Owner inspection. Historical fixture PASS, mail publication and HTTP health success are not corpus fidelity or accepted Step0.

## 9. Handoff and gates

Read `mppsc new nov/DEEPAI-FRESH-SESSION-HANDOVER.md` and `DEEPAI-STEP0-OVERNIGHT-PROMPT.md`. Notify Chief and Researcher2 of actual ownership/conflicts, schema revision, findings and result. Existing Git-backed mail does not invoke a stopped agent. Check authoritative remote inbox AND pool; observe bounded waiting/runtime limits without replacing useful work with reminder loops.

No Step1/2/3 content production, destructive moves, new paid services, credential discovery or unauthorized source disclosure. Keep private runtime data out of Git. Newly authored prose uses no U+2013/U+2014. At stop leave a durable exact-revision checkpoint. The requested backend is a deliverable, not a claim that Kilo has already started.
