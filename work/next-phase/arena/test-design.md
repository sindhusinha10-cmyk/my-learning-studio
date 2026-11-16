# Arena AI Test Design: App Slice Stress Harness (Provider-Free)

**Branch:** `arena/f3417d95-mp`
**Target revision:** `e99031ddcf6a12c0992a5053f70c2e1a50512b2f`
**Author:** Arena AI
**Date:** 2026-11-16 UTC
**Companion documents:** `review-spec.md` (frozen criteria ARS-01 to ARS-14), `findings.md` (results), `execution-log.md` (raw outputs).
**Evidence convention:** each executed case saves stdout and exit code under `work/next-phase/arena/evidence/<case-id>.log`; browser-only cases save a NOT RUN note with repro steps instead of a fabricated pass.

## Layers

- **L0 Static and contract analysis (executable now, zero providers):** grep and AST level inspection of rendered URLs, CORS config, payload honesty, fixture drift; existing book gates.
- **L1 Backend contract (executable now):** run `subjects/polity/app.py` under uvicorn on 127.0.0.1:8095 inside the sandbox; exercise API routes with python http client; sandbox egress allowlist makes openrouter.ai unreachable, which turns the provider-fallback path into an observable failure case.
- **L2 Frontend build and route smoke (conditional):** `npm ci` from `webapp/package-lock.json` (registry.npmjs.org allowed), then `npm run build` and `npm run start`; route fetches through the rewrite proxy with backend up and down. If install or build fails for environment reasons, record environment limitation separately from application defect.
- **L3 Real browser checks (NOT RUN in this sandbox):** keyboard, mobile width, print emulation, visual overflow. Each case carries exact repro steps for a human or a browser-equipped session.
- **L4 Book isolation and print-static gates (executable now):** `tools/verify_topic_acceptance.py`, `history/work/tests/test_history_acceptance.py`, `tools/nodash.py` with absolute paths.

## Case table

| ID | Layer | Type | Preconditions | Steps | Observable expected result | Criteria | Status at e99031d |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TD-01 | L0 | positive | none | grep `BACKEND_BASE` in polityApi.ts; assert browser branch equals `/api/polity` | relative path in browser branch; loopback only behind `typeof window === 'undefined'` | ARS-01 | PASS (polityApi.ts:49-51) |
| TD-02 | L0 | negative | none | grep rendered hrefs and srcs in webapp/src for `127.0.0.1` or `localhost` | zero matches in browser-rendered markup | ARS-02 | FAIL: 7 matches (findings F-01) |
| TD-03 | L0 | negative | none | read CORSMiddleware block in app.py | explicit origin allowlist or `allow_credentials=False` | ARS-03 | FAIL: wildcard plus credentials (F-02) |
| TD-04 | L1 | adversarial fixture AF-01 | backend up (BLOCKED at e99031d by F-09) | POST `/api/audit/stage1?station_id=STATION-p1-s1`; then same with a station id absent from taxonomy; inspect `zero_dash_invariant` and breakdown strings | payload claims only what the handler computed; canned PASSED strings absent | ARS-04 | FAIL by code read; live run BLOCKED by F-09 (F-03) |
| TD-05 | L1 | failure and recovery | backend up in sandbox (BLOCKED at e99031d by F-09) | GET `/api/free-models`; record latency, `note`, and whether payload discloses fallback source | payload states `source: static_fallback` style disclosure and fetch timestamp; note must not claim realtime on failure | ARS-05 | FAIL by code read; live run BLOCKED by F-09 (F-04) |
| TD-06 | L1 plus L2 | failure | backend stopped | load dashboard; observe badge texts and polling behavior for 60 s | offline label with last-known timestamp; backoff instead of fixed 15 s retries; no compliance text as connectivity state | ARS-06, ARS-13 | FAIL (design): line 329 label and fixed interval (F-05, F-07) |
| TD-07 | L0 plus L2 | negative | none | open chapter and blueprint pages; search DOM for revision or manifest hash | visible source revision for fixture and blueprint data | ARS-07 | FAIL: none displayed (F-06) |
| TD-08 | L4 | positive | none | run book gates over all history modules and both synced copies | exit 0; 28 of 28 modules; zero dashes | ARS-08 | PASS (execution-log) |
| TD-09 | L3 | positive | real browser | open `/polity-book/read.html` and one history chapter; print emulate A4; capture page breaks of figures and tables | captions and twins on same page as visuals or explicitly continued; no clipped SVG | ARS-09 | NOT RUN: no browser here; repro saved |
| TD-10 | L3 | positive | real browser | tab through navbar, chapter list, blueprint stepper at 1280 px and 360 px | focus visible; no trapped focus; no horizontal scroll at 360 px | ARS-10 | NOT RUN: repro saved |
| TD-11 | L2 | adversarial fixture AF-02 | persistence implemented (future) | record review at rev X; advance content to rev Y; attempt certify | certification blocked with explicit stale-review error naming both revisions | ARS-11 | BLOCKED: persistence absent |
| TD-12 | L2 | positive | packet endpoint (future) | export packet for one station; validate fields offline | packet carries chapter, station, criteria ids, base SHA, return schema | ARS-12 | BLOCKED: endpoint absent |
| TD-13 | L1 | boundary | backend up | GET `/api/blueprints/99Z` and `/api/blueprints/01A/99.9` | 404 with actionable detail, distinguishable from empty-but-valid list | ARS-06 | BLOCKED by F-09 |
| TD-14 | L1 | negative malformed AF-03 | proxy stub returning truncated JSON at `/api/polity/stats` | load dashboard | UI shows actionable error and keeps last-known state; no blank white page | ARS-06, ARS-14 | BLOCKED by F-09 |

| TD-15 | L0 | negative | none | reproduce Kilo-cited `python tools/nodash.py webapp/` | command exits 1 with missing path; claim must be re-issued with valid invocation | ARS-04 honesty family | FAIL of claim (F-10); evidence/TD-15-KILO-NODASH.log |
| TD-16 | L0 | negative | none | inventory fixture keys and 01A ids; compare with feature-spec contract | missing required fields listed; 01A.5 absent; scene paths unmatched | ARS-07, F-11, F-12, F-15 | FAIL (evidence/TD-16-FIXTURE-CONTRACT.log) |
| TD-17 | L2 | failure | npm ci from lockfile | npm run build in restricted egress | build fails at next/font google fetch; classified environment plus portability defect | ARS-14 honesty of not-run | BLOCKED in sandbox (F-14); evidence/TD-17-L2-BUILD.log |

## Adversarial fixtures

- **AF-01 missing taxonomy station:** unknown `station_id` to stage1 audit; expect honest MISSING breakdown, no crash, no canned zero-dash pass.
- **AF-02 stale review certification:** two revisions of one chapter fixture; review pinned to first; certify second; expect rejection (future persistence).
- **AF-03 truncated JSON:** proxy stub cuts `/stats` body mid-object; dashboard must degrade gracefully.
- **AF-04 unsafe markup:** agent-submitted markdown containing script tag and javascript: link ingested by a future renderer; sanitizer must strip both (future ingestion; test prepared now as fixture file `work/next-phase/arena/evidence/af04-unsafe.md` when created).
- **AF-05 broken blueprint link:** blueprint id present in fixture but absent on disk; page must render a missing-artifact state naming the path, not a silent empty pane.

## Assertion self-test

For each automated case above, the harness includes one deliberately invalid fixture proving the assertion can fail (AF-01 for TD-04, AF-03 for TD-14, plus a seeded loopback href copy in a scratch file for TD-02). A case whose assertion cannot fail is recorded as NOT RUN regardless of green output.
