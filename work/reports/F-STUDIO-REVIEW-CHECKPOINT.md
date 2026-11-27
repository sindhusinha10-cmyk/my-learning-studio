# F-STUDIO-REVIEW Checkpoint and Staged Proposal

## A. Identity and scope
- Actor and session: DeepAI Code session operating on branch arena/deepai-master-factory.
- Distinctness: This session is distinct from kilo-antigravity (registered actor operating in the VSCode sidecar) and distinct from the Operations Kilo session (actors kilo and kilo-aniket-service).
- Packet addressee: The feature-lead packet at origin/arena/0bc8aeb1-mp:work/coordination-v1/prompts/feature-leads-044/04-KILO-STUDIO.md is addressed to "Actual distinct Antigravity Kilo session via registered kilo-antigravity", which is a different session.
- Authority status: The relay of this prompt represents a handoff fact, not an autonomous execution authority. No Kilo process, sidecar or listener was started or claimed by this thread.

## B. Reconciled Studio surface table
| Surface | Path | Status | Command and Line Evidence |
|---|---|---|---|
| Webapp routes | webapp/src/app/ | PARTIAL | webapp/src/app contains page.tsx, layout.tsx, owner/page.tsx, subject/[subject]/poc/[topicId]/page.tsx, blueprints, and chapters. Route webapp/src/app/studio is ABSENT. Verified via directory listing. |
| API routes | webapp/src/app/api/ | PARTIAL | webapp/src/app/api contains fleet/route.ts, health/route.ts, messages/[id]/route.ts. Defect: webapp/src/app/api/messages/[id]/route.ts line 12 hardcodes mailDir to actor kilo. No studio feedback route exists. |
| Factory record | work/topics/history-1858/studio-record.json | PARTIAL | Present with sha256 a58d372a4a627fb7643ce5b65b594975e9128e4bbf6e5441f780ea5911d5b6c7. Contradiction: record declares artifact history/book/src/17b-crown-rule-1858.html with sha256 null and status TEACHING_AND_TECHNICAL_CLOSED_COMMITTED, but that canonical file is MISSING. Draft work/topics/history-1858/content/draft-r4.html is PRESENT with sha256 dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b. |
| Static print path | history/book/src/17b-crown-rule-1858.html and webapp/public/book/history/17b-crown-rule-1858.html | ABSENT | Canonical source history/book/src/17b-crown-rule-1858.html is missing. Served static target webapp/public/book/history/17b-crown-rule-1858.html is missing. Verified via os.path.exists checks. |
| Feedback store | work/topics/history-1858/feedback/studio-feedback.jsonl | ABSENT | No persistent block, revision, or approval feedback store exists in webapp/ or work/topics/history-1858/. Path checked via os.path.exists. |
| Outbox | work/coordination-v1/data/mail/ | PARTIAL | Mail directories exist for registered actors in work/coordination-v1/data/mail/, but no Studio UI outbox route or component is wired, and webapp/src/app/api/messages/[id]/route.ts hardcodes actor kilo. |

## C. Frozen input block
- File path: work/topics/history-1858/content/draft-r4.html
- File hash (sha256): dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b
- File size: 53257 bytes
- Section element: <section aria-labelledby="instruments">
- Section id: instruments
- Heading quoted exactly: "Two instruments, two jobs" (h2 element: <h2 id="instruments">Two instruments, two jobs</h2>)
- Byte range: start offset 16483, end offset 19099 (exclusive), total length 2616 bytes
- Line endings: CRLF (37 occurrences of CRLF line breaks, 0 lone LF, 0 lone CR)
- Exact command used:
  python -c "c = open('work/topics/history-1858/content/draft-r4.html', 'rb').read(); s = c.find(b'<section aria-labelledby=\"instruments\">'); e = s + c[s:].find(b'</section>') + len(b'</section>'); print(s, e, c[s:e].count(b'\r\n'))"

## D. Authorization verdict
Implementation writes to webapp/ are NOT authorized.
Verification command: python tools/coordination/coordination.py --actor deepai-avd status
Observed state of relevant stories:
- R2-034-BLOCK-FEEDBACK: PROPOSED, assignee null
- R2-034-ENHANCE-NOTE: PROPOSED, assignee null
- R2-034-FEEDBACK-OUTBOX: PROPOSED, assignee null
- R2-034-PHASE-VIEW: PROPOSED, assignee null
- R2-034-CONTENT-EXPORT: PROPOSED, assignee null

Verdict rationale: Features are scope containers, not claimable execution tasks. New stories start in PROPOSED status and require actual triage plus a serialized claim by an authorized worker. No story is in READY state with an active assignment. Therefore, direct implementation writes to webapp/ are prohibited, and the proposed slice is staged as a patch file at work/reports/F-STUDIO-REVIEW-SLICE.patch rather than applied to the working tree.

## E. Proposed bounded slice inside the existing app, file-first
The proposed bounded slice operates strictly within the existing application architecture without adding databases or separate runtimes:
1. File-first persistent store (webapp/src/lib/studioFeedbackStore.ts):
   - Backed by an append-only JSONL file at work/topics/history-1858/feedback/studio-feedback.jsonl.
   - Guarded by optimistic concurrency: requests must supply expectedRevision; mismatched revisions reject with HTTP 409 Conflict.
   - Idempotent retries: duplicate requests with identical idempotencyKey return existing entry with status 200.
   - Strict content sanitization: strips script tags, style tags, all HTML elements, dangerous event handlers (on*), and javascript: URIs. Caps input length to 4000 characters. Escapes characters on render.
   - Zero eval and zero dangerouslySetInnerHTML throughout the codebase.
   - Preserves original Owner text verbatim alongside optional AI suggestions that require explicit user confirmation (aiConfirmed: true).
2. Studio server component (webapp/src/app/studio/history-1858/page.tsx):
   - Server Component reading directly from filesystem records.
   - Displays topic identity (history-1858, Crown Rule 1858, charter G1-1858).
   - Prominent status banner: NOT RELEASED - DRAFT R4 - SOURCE REVIEW HOLD.
   - Explicitly flags the record contradiction: canonical artifact history/book/src/17b-crown-rule-1858.html is missing while draft-r4.html is served.
   - Displays frozen section instruments ("Two instruments, two jobs") safely escaped.
   - Renders complete revision history and approval status (PENDING).
3. Studio API route (webapp/src/app/api/studio/feedback/route.ts):
   - GET handler queries feedback history and latest revision for topic and section.
   - POST handler enforces same-origin validation (Sec-Fetch-Site and Origin headers), validates required JSON payload fields, returns HTTP 422 on invalid/missing fields, returns HTTP 409 on stale revisions, and returns HTTP 201 on success.
4. Outbox linkage to existing coordination mail:
   - Integrates with the file-based coordination mail store in work/coordination-v1/data/mail/.
   - Validates actors against the authorized registry: chief, researcher2, auditor3, coordinator, kilo, deepai-avd, deepai-legion, kilo-aniket, kilo-antigravity, kilo-aniket-service, deepai-aniket, deepai-rakesh, and owner.
   - Eliminates single-actor hardcoding found in the existing messages API route.
   - No external database, no SQLite, no daemon pool.

## F. Acceptance criteria for each of the four packet tasks
Every task is currently marked NOT_RUN. Real evidence required for acceptance:
- Task 1: Reconcile existing Studio/Next/React/TypeScript routes and R2-034 stories; name actual current scope/owner and freeze one real section input.
  - Status: NOT_RUN
  - Required evidence: Documented status output from tools/coordination/coordination.py confirming story states; confirmed absence of parallel databases; verified sha256 and byte offsets for section instruments in draft-r4.html; written acknowledgment by feature lead or coordinator.
- Task 2: Implement one legitimately claimed persistent block/revision feedback and note/approval view with history, stale/concurrent rejection and sanitized imported content.
  - Status: NOT_RUN
  - Required evidence: Deterministic test suite execution showing HTTP 409 on stale revision append; test showing duplicate idempotency; test demonstrating XSS and script stripping; verification of verbatim Owner text storage; static inspection confirming zero eval and zero dangerouslySetInnerHTML.
- Task 3: Wire existing coordination outbox to actual authorized worker route/claim, current artifact and different peer review.
  - Status: NOT_RUN
  - Required evidence: File-backed message generated in work/coordination-v1/data/mail/<actor> with valid schema; inspection showing removal of hardcoded kilo path; acknowledged delivery and review response from an independent peer session (not self-approval or subagent).
- Task 4: Validate restart/reload, duplicate retry, authorization/untrusted HTML, keyboard/browser and actual preview reachability.
  - Status: NOT_RUN
  - Required evidence: Test execution logs verifying restart reload and duplicate idempotency; network server log verifying 0.0.0.0 binding; browser DOM snapshot or screenshot from preview tool; explicit verification logs for keyboard accessibility; explicit NOT_RUN markers for unexecuted screen-reader and print proofs.

## G. NOT_RUN and limits
- No production build was run (npm run build was not executed).
- No web development server was started (npm run dev and next start were not run).
- No browser navigation, keyboard navigation, or screen-reader / assistive-technology (AT) checks were performed.
- No physical print or browser print-to-PDF output was generated or inspected.
- No independent peer review was conducted (child subagents and self-reviews do not constitute independent review).
- No primary source documents (1858 Act, Queen's Proclamation) or copyright/rights clearance were verified.
- No existing repository file was modified; no commits, pushes, or patch applications were made.
