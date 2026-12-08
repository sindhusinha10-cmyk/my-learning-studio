# Candidate API contract: freeze current routes before parallel implementation

Feature 006's logical evidence-mapping, intake, decision, impact, and work-packet operations are proposed in `contracts/mapping-workbench-resume.md`. It does not freeze any URL, route prefix, runtime, or new service; reconcile the active app and reuse the existing authorized API/domain authority first.
This document describes target semantics, not an immediate route rename. In the fetched source tree, the existing Studio uses relative `/api/...` routes served by `mppsc new nov/step0/server.py`; `mppsc new nov/backend/step0_backend/app.py` is a separate FastAPI milestone. The app map and real host/auth must be refreshed first. The incoming Option B mail proposes `gate_service` and `/api/gates -> /api/step0 -> /api/step1`; the literal service was not found in the fetched source snapshot, so treat that plan as unverified until actual code/branch inspection.

After Chief freezes one shared domain authority and old-route mapping, choose one of: preserve compatible existing paths with typed responses, or add `/api/v1` as a versioned facade. No third server, frontend cutover to an incomplete service, or old-route removal before consumer parity. JSON is UTF-8; same-origin clients; auth is enforced by one shared service. Trusted-local unauthenticated mode requires explicit deployment decision and loopback-only host. Arena previews bind 0.0.0.0 and need appropriate auth/allowed preview origin; no anonymous full-corpus exposure. No inference that sandbox URL is Owner desktop launch.

All success/error responses include request_id and schema_version. Error: {error:{code,message,details,retryable},request_id,schema_version}. Stable statuses: 400 syntax, 401/403 auth, 404 opaque unknown id, 409 stale manifest/idempotency/conflicting state, 422 typed semantic validation, 503 required root/worker unavailable. Never HTML traceback to UI; sensitive paths redacted.

GET /subjects -> [{id,slug,label}]
GET /books?subject_id=&cursor=&limit= -> {items:[{book_id,title,edition,availability,source_hash,transcript:{id,md_hash,status}|null}],next_cursor}; cap server page size.
GET /books/{id} -> full safe metadata + version summaries, no absolute file paths or secrets.
POST /books/{id}/convert with Idempotency-Key; body {source_hash,expected_book_version,mode:'auto'|'native'|'ocr',force_new_revision:false}. Server chooses admitted installed extractor only. -> 202 {job_id,state,status_url}; 200 {reused:true,transcript_id,md_hash} if exact source/config-qualified output already exists; 409 on stale source/version. Double click gives same job; same key/different body conflicts.
GET /jobs/{id} -> {state,attempt,stage,progress:{completed,total,unit},warnings,blocker,error,output_refs}; total null if unknown, never fabricated percent. Terminal blocker is explained.
POST /jobs/{id}/cancel -> cooperative cancellation status. Cancellation preserves already published prior versions; partial output quarantined and labeled non-final.
POST /jobs/{id}/retry -> 202 only on authorized retryable/changed-input disposition; new attempt has lineage, never relabels old failure.
GET /transcripts/{id}/preview?sheet=&limit= -> bounded UTF-8 text with fidelity status, page labels and warnings; JSON parser/schema clients avoid manual lossy byte slicing.
GET /transcripts/{id}/download -> attachment text/markdown; fixed safe filename; auth/no-store; stream closes cleanly on disconnect.
GET /subjects/{id}/stages/{stage}/gate?manifest_hash= -> GatePolicy response exactly.
POST /subjects/{id}/stages/{stage}/runs -> {input_manifest_hash,idempotency_key}; transaction rechecks eligibility then 202 or 409 blocked with reason codes.
POST /reviews -> authenticated registered actual reviewer; body includes task_id, artifact_manifest_hash, verdict, defect refs/conflict declaration; no caller-granted trust; 422/403 for self/untrusted review.
POST /approvals -> authorized Owner only; body {subject_id,stage,artifact_manifest_hash,action,reason,expected_version}; 409 stale review/artifact, preserve history. A worker cannot approve.
GET /subjects/{id}/evidence -> bounded versioned reports/review/approval metadata with exact dependencies.

Polling initially uses GET /jobs with bounded interval and AbortController cleanup/backoff; no need for a new WebSocket infrastructure. Pause/slow polling on hidden tab; abort on navigation; display disconnected and last observation. Server performs actual jobs independently of tab lifetime.

Compatibility: A inventories existing /api routes and adds a mapping table showing shared command/service, response translation, consumers and retirement condition. No existing active route deleted until consumers migrated and contract parity tested. Backend-to-worker internal calls use Python service/queue, not browser localhost URLs.
