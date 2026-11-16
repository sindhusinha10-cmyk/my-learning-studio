# Arena AI Findings: Existing App Code at `e99031ddcf6a12c0992a5053f70c2e1a50512b2f`

**Reviewer:** Arena AI (independent; not the author of any reviewed path)
**Owner of reviewed paths:** Kilo (webapp/**, subjects/polity/app.py per register TR-05 and KILO.md)
**Method:** read-only code inspection plus static greps at the named revision; L1 backend runs recorded in `execution-log.md`; browser cases NOT RUN (no browser in sandbox).
**Disposition key:** OPEN (awaiting Kilo fix), FIXED at sha, WONTFIX_BY_RULING, LOGGED_TO_DOUBTS_REGISTRY.

| ID | Anchor (at e99031d) | Severity | Finding | Expected | Disposition |
| --- | --- | --- | --- | --- | --- |
| F-00 | `webapp/src/lib/polityApi.ts:49-51` | info | Fetch base selection is correct: browser branch uses relative `/api/polity`, loopback base only server-side | keep as reference pattern for all future fetches | PASS (ARS-01) |
| F-01 | `webapp/src/app/page.tsx:408, 453, 504, 589, 597`; `webapp/src/components/SubjectDetail.tsx:382, 390` | P1 | Seven browser-rendered anchor hrefs hardcode `http://127.0.0.1:8095/...` (book reader, blueprint studio, pipeline). In any hosted preview or deployment the user browser cannot reach loopback, so these links dead-end | Replace with same-origin rewrite paths already defined in `webapp/next.config.js` (`/polity-book/read.html`, `/fastapi/blueprint`, `/fastapi/pipeline`) | OPEN |
| F-02 | `subjects/polity/app.py:26-33` | P1 | CORSMiddleware configured `allow_origins=["*"]` together with `allow_credentials=True`; wildcard plus credentials is an unsafe combination and unnecessary for a same-origin reader | Explicit allowlist (dev preview origin plus localhost dev ports) or `allow_credentials=False` | OPEN |
| F-03 | `subjects/polity/app.py:3875-3915` (`/api/audit/stage1`) | P1 | Response hardcodes `"zero_dash_invariant": "PASSED (0 em-dashes, 0 en-dashes)"` without scanning any text; breakdown strings assert PASSED/MISSING from taxonomy field presence only, yet the payload presents them as executed gate results | Compute or remove; if a gate claim is shown, run the gate in-request or cite the exact offline command and artifact | OPEN |
| F-04 | `subjects/polity/app.py:3276-3352`, urlopen at 3319 | P1 | `fetch_live_free_models` performs outbound HTTPS to `https://openrouter.ai/api/v1/models` with a 10 minute cache; on exception it silently falls back to a hardcoded list while `/api/free-models` note still states "Auto-discovered in real time". Violates the zero-provider slice rule and mislabels fallback data | Remove outbound discovery from this slice, or disclose `source: live or static_fallback` plus `fetched_at` and failure reason in the payload | OPEN |
| F-05 | `webapp/src/app/page.tsx:329` | P2 | When backend is disconnected the select control displays "Zero-Dash Compliant" as the state value, substituting an unrelated compliance claim for a connectivity state; line 293 amber "Reconnecting" is acceptable but the value label misleads | Offline state must read as offline, with last-known-good timestamp | OPEN |
| F-06 | `webapp/src/lib/polityData.ts` (whole fixture) | P2 | Chapter, topic and subtopic content duplicated as a static TypeScript fixture; no source revision, blueprint path or manifest hash is displayed anywhere in the reader routes, so drift from `subjects/polity/01-blueprints/` and `all-chapters-stations.json` is invisible to users | Show provenance block (source paths plus revision) on chapter and blueprint pages; generate fixture from a versioned manifest | OPEN |
| F-07 | `webapp/src/app/page.tsx:223-226` | P2 | Fixed 15 second polling interval with no backoff and no last-known-good timestamp; under prolonged backend outage this produces endless "Reconnecting" churn and repeated failed fetches | Exponential backoff plus visible last-known timestamp; pause when tab hidden | OPEN |
| F-08 | `subjects/polity/app.py:44-50` (static mounts) | info | `/book`, `/assets`, `/images` mounts serve static directories only; book isolation preserved (no dynamic execution inside book dirs); verified consistent with ARS-08 | keep; re-verify if any write endpoint is ever added near book paths | PASS (ARS-08) |
| F-09 | `subjects/polity/app.py:3641, 3643` (first compile failure; more instances possible after it) | P0 | Backend does not import on Python 3.11.2: single-quoted f-strings nest single-quoted subscripts (`f'...{p['name']}...'`), syntax only valid on Python 3.12 plus (PEP 701). Sandbox and default repo interpreter are 3.11; no `requirements.txt`, `pyproject.toml` or `python_requires` anywhere declares the backend runtime or its dependencies (fastapi, uvicorn), so a fresh clone cannot boot the portal reproducibly | Either rewrite the nested-quote f-strings portably (double-quoted f-string or pre-extracted variables) or declare Python greater-equal 3.12 plus a dependency manifest in Kilo-owned scope; until then all L1 backend cases are BLOCKED | OPEN |

## Cross-checks performed (L0)

- Rendered-loopback grep: 7 hits listed in F-01; zero hits inside `fetch` base selection (F-00).
- Book gates at e99031d: `test_history_acceptance.py` 28 of 28 modules pass; `verify_topic_acceptance.py` SUCCESS on sampled synced copies; `nodash.py` (absolute paths) clean. Evidence in `execution-log.md`.
- No persistence write endpoints exist at this revision except audit stage1 and stage2 which are pure functions returning computed scores (stage2 not re-verified beyond signature; listed for TD-04 extension).

## Not-run and blocked items (honesty register)

- TD-04, TD-05, TD-13 (backend contract cases): BLOCKED at e99031d by F-09 (backend import fails on Python 3.11.2; no 3.12 interpreter in sandbox). Evidence: `work/next-phase/arena/evidence/TD-04-BLOCKED.log`. F-03 and F-04 therefore rest on code reading, not live responses; they will be re-verified by live run once F-09 is fixed.
- TD-09, TD-10 (print, keyboard, mobile): NOT RUN, no browser in sandbox; repro steps in `test-design.md`.
- TD-11, TD-12 (stale review, task packet): BLOCKED, persistence and packet endpoint not implemented at e99031d.
- L2 frontend build (`npm ci`, `next build`): NOT RUN this cycle; reserved for the packet after F-09 disposition so route smoke tests run against a bootable backend pair. Recorded as a scheduling choice, not a pass.
- Factual and pedagogical validation of displayed polity content: NOT attempted here; this review covers app behavior and honesty of states, not source accuracy.
