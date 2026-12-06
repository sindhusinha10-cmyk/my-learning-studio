# Step 1 Modern History: Real HTTP Route Verification

- Date: 2026-12-06 (local probe window 23:53 to 23:59, UTC 18:23 to 18:29)
- Host: Windows, repository F:\Code by Akshat\mppsc
- Branch: arena/deepai-master-factory (no checkout or branch switch performed)
- Verifier: independent session, read-only requests plus this report file
- Server: python 'mppsc new nov/step0/server.py' --port 8097, PID 11372, started from the repository root
- Readiness: /api/state polled until 200 OK (server ready on first successful poll)
- Client: Python 3.13 urllib (no cache, no cookies); bodies hashed for evidence

## Verdict: FAIL

Three of the six required requests did not meet the stated expectations:

1. GET /api/reports/html?step=step1 returns 200 but the HTML contains no subject label, so the required string 'Modern History' is absent.
2. GET /api/reports/html?step=step1&id=modern-history returns 404, so no subject-scoped report can be opened by subject slug.
3. GET /api/step1/export returns 404 because the export packet route is implemented as POST only.

The state endpoint confirms the intended post-build status (PENDING_M4_REVIEW, is_accepted_toc false), and the export file route serves byte-identical coverage.md.

## Required endpoint results

| # | Endpoint | Status | Key observation |
| --- | --- | --- | --- |
| 1 | GET /api/state | 200 | JSON, 274171 bytes, sha256 49c079d66a331843. Registry shows total_books 206, books_with_md_count 26, queued 0, running 0. Subject registry includes Modern History. |
| 2 | GET /api/step1/state | 200 | JSON, 322307 bytes, sha256 64253abeb9514453. acceptance_status PENDING_M4_REVIEW, is_accepted_toc false, generated_at 2026-12-06T18:18:33Z. |
| 3 | GET /api/reports/html?step=step1 | 200 | text/html, 2433 bytes, sha256 88d912ac69851ad6. Badge reads PASSED, but totals are 'Total Cases 0' and detail 'No itemized cases recorded in this report.' String 'Modern History' absent. |
| 4 | GET /api/reports/html?step=step1&id=modern-history | 404 | JSON body: {"error": "Allure HTML report not generated yet."} No subject slug mapping exists; the id resolver accepts only a flat report id or a timestamped subject-scoped file name. |
| 5 | GET /api/step1/export | 404 | JSON body: {"error": "Not found"}. The packet route exists only under do_POST in step0/server.py; GET is not routed. |
| 6 | GET /api/step1/export/file?name=coverage.md | 200 | application/octet-stream, attachment filename coverage.md, 437 bytes, sha256 2C763CE16328AE84. Identical hash to work/step1-artifacts/modern-history/coverage.md. Body begins '# Step 1 coverage' and 'Status: PENDING_M4_REVIEW. This is not an accepted table of contents.' |

Content check for the two report HTML responses:

- PASSED present: yes in response 3, not applicable in response 4 (404).
- 'Modern History' present: no in response 3, not applicable in response 4 (404).

## Step 3 confirmation

Observed on three separate GET /api/step1/state calls (two dedicated repeats plus the probe run):

- acceptance_status equals PENDING_M4_REVIEW
- is_accepted_toc equals false

No acceptance flip occurred during the verification window.

## Supplementary probes

| Endpoint | Status | Key observation |
| --- | --- | --- |
| GET /api/reports/html?step=step1&id=20261206T182603Z_step1_testing_d915b8da | 200 | Same 2433-byte document, so a real timestamped report id resolves through both the flat and subject-scoped lookups. |
| GET /api/reports/html?step=step1&subject=modern-history | 200 | Subject query parameter is ignored; the generic latest_step1.html is served. |
| GET /api/reports?step=step1 | 200 | JSON report index, count 12, newest entry id 20261206T182603Z_step1_testing_d915b8da. |

## Defects

| ID | Severity | Defect | Evidence and impact |
| --- | --- | --- | --- |
| D1 | Medium | /api/reports/html with id=modern-history returns 404. resolve_report_html maps id only to reports/<id>.html or subjects/<subject>/<step>/<kind>/<id>.html, so a subject slug is never resolved even though subjects/modern-history/step1/testing/ holds generated HTML files. | Reproduced twice. A UI or reader link built from the subject id fails; the report is reachable only with a timestamped report id. |
| D2 | Medium | Generated Allure HTML carries no subject identity. The template prints only 'STEP1 : testing' plus timestamp and SHA-256, so the required string 'Modern History' never appears in the report body. | Response 3 and the supplementary id probe. A PENDING_M4_REVIEW report cannot be attributed to its subject from the HTML alone. |
| D3 | Low | GET /api/step1/export returns 404. The export packet is implemented as POST /api/step1/export only, while the verification request (and a naive consumer) uses GET. | Response 5 plus code inspection of the POST-only handler. Per-file retrieval through /api/step1/export/file works, so the packet itself is intact. |
| D4 | Medium | The published latest Step 1 testing report renders PASSED while reporting zero itemized cases ('Total Cases 0', 'No itemized cases recorded in this report.'). The corresponding published artifact work/step1-artifacts/modern-history/latest_step1_testing.json has an empty checks list with status PASSED. | Response 3. A pass badge without itemized evidence weakens the acceptance signal; counts in the artifact (test_files_run 5, full_dir_tests_passed 60) are not carried into the HTML. |

## Environment observations (not counted as route failures)

- While the probe window was open, runtime/reports/latest_step1.html changed from 5512 bytes (5 itemized cases, timestamp 2026-12-06T18:19:52Z) to 2433 bytes (0 cases, timestamp 2026-12-06T18:26:03Z). The earlier 5-case document remains readable by its timestamped id, so the change came from concurrent activity in the shared runtime, not from the GET requests. Repeated GET /api/step1/state calls produced no file writes.
- A commit (60248c20) landed on the branch at 23:56:32 local and did not touch step0/server.py, so the running process matched the published route code. No repository file was modified except this report.
- A stale runtime/step0/server.lock (PID 28176, owner dead) blocked the first start; after confirming the owner was dead the lock was removed. The lock created by this session (PID 11372) was removed after shutdown.

## Shutdown

- Killed exactly PID 11372 (the python process started for this verification).
- Port 8097: no LISTEN and no ESTABLISHED sockets after shutdown; residual TIME_WAIT client sockets drained to zero. Final socket count on 8097 is 0.

## Scope limits

- This verifies HTTP status, headers, body hashes and the two required string checks. It does not validate the factual content of the TOC, the test results behind the PASSED badge, or subject report completeness.
- POST /api/step1/export was not executed because it requires the same-origin CSRF token and this verification was scoped to GET routes.
