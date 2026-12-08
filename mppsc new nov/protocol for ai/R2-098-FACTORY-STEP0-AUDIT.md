# R2-098: independent bounded factory Step0 audit

Auditor: actual researcher2 session, assigned arena/0bc8aeb1-mp. Subject: read-only factory snapshot cce92e04b9af4a7081f4aca4f153793254d31056. Extracted tracked code into ignored sandbox cache; no factory branch writes or Owner corpus processing. Attribution of a brand-new app to Chief2 remains unverified; findings address the published code, not assumed author identity.

Verdict: CHANGES_REQUIRED for integrated Step0 closure. Useful substantial implementation exists. This is not a full security audit, corpus fidelity verdict, actual Windows/browser acceptance or authority to execute downstream stages.

## Actual executed evidence

Installed pinned backend requirements into isolated ignored dependency directory. Ran backend pytest from its documented backend working directory: 13 PASS, one Starlette/httpx deprecation warning. Running from repository root with backend import path instead produced 1 PASS / 12 setup errors because Alembic script_location=migrations is working-directory-relative. The documented backend-directory run works; root/service working-directory independence does not.

Additional TestClient fixture probes on authored temporary artifacts:
- POST /api/v1/step0/books/example/conversions -> 501.
- UTF-8 Hindi transcript preview at offset=1 -> HTTP 200, empty text, next_offset=1, eof=false: cursor makes no progress.
- Transcript root renamed unavailable, then scan -> previously registered transcript state MISSING rather than unavailable/unknown.

Read actual step0 server/UI route branches, backend app/inventory/config and Next frontend proxy configuration. Did not launch source corpus/vault/provider calls or mutate factory runtime. Did not execute Step2 production, inspect private keys or dispatch any AI.

## Findings and required repairs

### F1 HIGH: two unreconciled implementations, no demonstrated shared FastAPI conversion path

`backend/step0_backend/app.py` PLANNED routes return 501 for conversion, jobs, validation, retry/cancel and backups. Book responses always return bound=None and NO_BOUND_TRANSCRIPT. No verified binding mutation exists. Meanwhile `step0/index.html` calls prototype /api/start, /api/state, /api/catalog, /api/artifact; `step0/server.py` is a separate JSON Store with its own scheduler. Next next.config.js has 8095 polity/backend rewrites, not this FastAPI Step0 service's documented 8765 path. No integration adapter to the agreed service was found in the inspected code.

Impact: milestone tests pass but do not prove the promised one-catalog Tools/Step0 workflow. Repair: identify one canonical running app/data owner, deliver one connected existing-source/MD and conversion slice, add an actual UI/API contract test and retire/migrate competing truth safely. Do not rewrite good converter code unnecessarily.

### F2 HIGH: AI setup UI references missing server routes

Current UI calls GET /api/vault/status, POST /api/vault/unlock, POST /api/vault/lock, GET /api/ai/models/discover, GET /api/ai/config, POST /api/ai/ide-config and POST /api/ide/dispatch. These branches are absent from inspected server.py; it provides vault init, ai status, POST ai config, IDE targets and IDE master-prompt instead. Static route mismatch confirmed; actual-host smoke not run.

Repair: explicit route crosswalk with real handler/contract tests; disable unavailable actions honestly. Keep deterministic PDF conversion usable without vault/model setup. Never claim discovery/unlock/dispatch completed from a configuration success.

### F3 HIGH, code-inspection security finding: validation report traversal

server.py GET /api/reports/validation/<id> constructs `RUNTIME / validation_reports / (report_id + '.json')` without validating ID or resolved containment. A raw request suffix ../ai_config can target runtime/ai_config.json if present. Leaf is_symlink does not reject traversal/ancestor escape. Authentication defaults optional, so deployment exposure matters. No private file exploit was performed.

Repair: strict opaque ID allowlist plus resolved root containment and symlink policy; negative raw-path tests including literal/encoded traversal. Keep service private until verified. Inspect other artifact/report handlers consistently.

### F4 MEDIUM: preview cursor can stall on valid UTF-8

app.py preview slices by arbitrary byte offset then repeatedly trims only the end on UnicodeDecodeError. Starting within a multibyte character removes the entire chunk, returning same cursor forever. Also reads entire file and hashes it again for a bounded response.

Repair: documented boundary normalization or explicit 422 for invalid offset; bounded seek/read and incremental digest policy/snapshots. Test Hindi, emoji, small byte limits and invalid UTF-8; ensure returned cursor advances or errors clearly.

### F5 MEDIUM: unavailable source roots falsely mark artifacts missing

inventory.py skips nonexistent configured roots but final missing loop includes every configured root alias. Reproduced transcript root unavailable -> MISSING. Same pattern exists for books. This conflates offline/uninspectable storage with verified absence and corrupts corpus status.

Repair: only mark absent entries for roots successfully enumerated; expose ROOT_UNAVAILABLE/UNKNOWN separately. Add offline/reappearing root tests and reconcile prior missing states.

### F6 MEDIUM: transcript versions retain hashes, not immutable artifact bytes

scan_transcripts records TranscriptVersion hashes when content changes, but retains no immutable prior file copy/locator. Preview/download serve the current path. Historical records cannot reproduce old versions if overwritten.

Repair: do not call these immutable artifact versions until bytes are preserved; implement private content-addressed snapshots and source/output verification or clearly label metadata-only history. Test old-version retrieval after overwrite.

### F7 MEDIUM: scan and catalog semantics need production safeguards

POST imports/scan hashes/inspects all PDFs synchronously in a request and transaction; there is no durable job, idempotency/claim guard or safe asynchronous recovery. Book IDs use root alias+path, and subject totals count rows without content-hash alias reconciliation. Default transcript roots only cover two polity locations, not known Modern History stores.

Repair: durable bounded discovery/import workflow, distinct-source/edition denominators, accessible root inventory and source-bound Modern History reuse. Preserve unverified candidates rather than auto-binding by filename. Return exact partial/unknown totals; do not reuse reported 244/14 as MH completion.

### F8 MEDIUM: bootstrap depends on working directory

Backend documented-directory pytest passes; root invocation fails Alembic migration lookup. Fix script_location relative to config/module and test create_app from another cwd. Serialize migrations safely for actual startup configuration rather than running competing upgrades per API process.

### F9 HIGH-priority scope verification, not asserted gate bypass

Factory includes Step2 build/AI-place/export handlers and UI while Owner reserved downstream production behind stage gates. Presence of code alone does not prove unauthorized execution or bypass. Audit actual service gate authorization and exact approved artifact binding; add negative integration tests demonstrating no dispatch/placement/export promotion before required approval. Do not execute real Step2 to test this.

## Repair order and return requested

1. Protect report paths; retain private access and test boundaries.
2. Make the actual canonical select -> convert -> preview/download slice work against one catalog, without AI setup dependency.
3. Correct route mismatches and binding/import behavior.
4. Fix preview, offline roots, snapshot/recovery and bootstrap issues with regression tests.
5. Provide actual running revision/URL, ownership, safe fixture E2E and real Modern History inventory; arrange actual non-author repair retest. No completion/acceptance based solely on 13 catalog tests.

Chief: forward to actual current app author and backend/UI owners, reconcile whether Chief2 is that actual author, and return per-finding disposition, commits and test evidence. Copy deepai-avd is notification only, not a request to wake or reassign a stopped historical session. Preserve all current work; no blind branch merges.
