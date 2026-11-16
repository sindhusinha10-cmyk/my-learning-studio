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

| ID | Layer | Type | Preconditions | Steps | Observable expected result | Criteria | Status at e99031d  Status at TR-08 fix state (cycle 5) |
| --- | --- | --- | --- | --- | --- | --- | ---  --- |
| TD-01 | L0 | positive | none | grep `BACKEND_BASE` in polityApi.ts; assert browser branch equals `/api/polity` | relative path in browser branch; loopback only behind `typeof window === 'undefined'` | ARS-01 | PASS (polityApi.ts:49-51) | PASS unchanged. `polityApi.ts` untouched by TR-08; browser branch still relative |
| TD-02 | L0 | negative | none | grep rendered hrefs and srcs in webapp/src for `127.0.0.1` or `localhost` | zero matches in browser-rendered markup | ARS-02 | FAIL: 7 matches (findings F-01) | PASS (was FAIL). Retested: zero `127.0.0.1` literals in built client bundles, all 7 hrefs same-origin. `evidence/TD-02-RETEST.log` |
| TD-03 | L0 | negative | none | read CORSMiddleware block in app.py | explicit origin allowlist or `allow_credentials=False` | ARS-03 | FAIL: wildcard plus credentials (F-02) | FAIL unchanged. CORS wildcard plus credentials (`app.py:26-33`) was outside the released TR-08 scope and was deliberately not touched |
| TD-04 | L1 | adversarial fixture AF-01 | backend up (BLOCKED at e99031d by F-09) | POST `/api/audit/stage1?station_id=STATION-p1-s1`; then same with a station id absent from taxonomy; inspect `zero_dash_invariant` and breakdown strings | payload claims only what the handler computed; canned PASSED strings absent | ARS-04 | FAIL by code read; live run BLOCKED by F-09 (F-03) | FAIL (was BLOCKED). Live against booted backend: two unconditional PASS claims at `app.py:3913` and `app.py:3917`, proven vacuous by AF-01. `evidence/TD-04-LIVE.log` <br>Cycle 7: PASS, live known and absent station plus nested dash adversarial test; `evidence/TD-04-CYCLE7.log`. |
| TD-05 | L1 | failure and recovery | backend up in sandbox (BLOCKED at e99031d by F-09) | GET `/api/free-models`; record latency, `note`, and whether payload discloses fallback source | payload states `source: static_fallback` style disclosure and fetch timestamp; note must not claim realtime on failure | ARS-05 | FAIL by code read; live run BLOCKED by F-09 (F-04) | FAIL (was BLOCKED). Live: no fallback disclosure, no timestamp, note claims real time while the server log records the fetch failing. `evidence/TD-05-LIVE.log` <br>Cycle 7: PASS, provider-free live default plus mocked failure, cache and recovery; `evidence/TD-05-CYCLE7.log`. |
| TD-06 | L1 plus L2 | failure | backend stopped | load dashboard; observe badge texts and polling behavior for 60 s | offline label with last-known timestamp; backoff instead of fixed 15 s retries; no compliance text as connectivity state | ARS-06, ARS-13 | FAIL (design): line 329 label and fixed interval (F-05, F-07) | NOT RUN. Requires a browser; delegated per OD-02 |
| TD-07 | L0 plus L2 | negative | none | open chapter and blueprint pages; search DOM for revision or manifest hash | visible source revision for fixture and blueprint data | ARS-07 | FAIL: none displayed (F-06) | FAIL unchanged. No source revision or manifest hash in the fixture or reader (F-06); TR-08 added provenance per entry but not a revision pin |
| TD-08 | L4 | positive | none | run book gates over all history modules and both synced copies | exit 0; 28 of 28 modules; zero dashes | ARS-08 | PASS (execution-log) | PASS unchanged. Re-run this cycle by harness V3: 28 of 28 modules, 56 of 56 files accepted, zero dashes |
| TD-09 | L3 | positive | real browser | open `/polity-book/read.html` and one history chapter; print emulate A4; capture page breaks of figures and tables | captions and twins on same page as visuals or explicitly continued; no clipped SVG | ARS-09 | NOT RUN: no browser here; repro saved | NOT RUN. Real browser required; delegated per OD-02 with repro steps recorded |
| TD-10 | L3 | positive | real browser | tab through navbar, chapter list, blueprint stepper at 1280 px and 360 px | focus visible; no trapped focus; no horizontal scroll at 360 px | ARS-10 | NOT RUN: repro saved | NOT RUN. Real browser required; delegated per OD-02 with repro steps recorded |
| TD-11 | L2 | adversarial fixture AF-02 | persistence implemented (future) | record review at rev X; advance content to rev Y; attempt certify | certification blocked with explicit stale-review error naming both revisions | ARS-11 | BLOCKED: persistence absent | BLOCKED unchanged. Persistence not implemented |
| TD-12 | L2 | positive | packet endpoint (future) | export packet for one station; validate fields offline | packet carries chapter, station, criteria ids, base SHA, return schema | ARS-12 | BLOCKED: endpoint absent | BLOCKED unchanged. Packet endpoint not implemented |
| TD-13 | L1 | boundary | backend up | GET `/api/blueprints/99Z` and `/api/blueprints/01A/99.9` | 404 with actionable detail, distinguishable from empty-but-valid list | ARS-06 | BLOCKED by F-09 | PASS (was BLOCKED). Live: 99Z returns 404 `Chapter not found`, 01A/99.9 returns 404 `Subtopic not found`, controls return 200 with authored content. `evidence/TD-13-LIVE.log` |
| TD-14 | L1 | negative malformed AF-03 | proxy stub returning truncated JSON at `/api/polity/stats` | load dashboard | UI shows actionable error and keeps last-known state; no blank white page | ARS-06, ARS-14 | BLOCKED by F-09 | NOT RUN. Requires proxy stub plus browser |

| TD-15 | L0 | negative | none | reproduce Kilo-cited `python tools/nodash.py webapp/` | command exits 1 with missing path; claim must be re-issued with valid invocation | ARS-04 honesty family | FAIL of claim (F-10); evidence/TD-15-KILO-NODASH.log | FAIL unchanged. `python tools/nodash.py webapp/` still exits 1; the cited claim remains unreproducible as written |
| TD-16 | L0 | negative | none | inventory fixture keys and 01A ids; compare with feature-spec contract | missing required fields listed; 01A.5 absent; scene paths unmatched | ARS-07, F-11, F-12, F-15 | FAIL (evidence/TD-16-FIXTURE-CONTRACT.log) | PARTIAL PASS (was FAIL). Fixture now exposes 01A.5 and the five contract fields for it; 01A.1 to 01A.4 self-disclose as `PENDING TEMPLATE COPY`. Remaining 38 chapters still carry template copy (F-17). This case also surfaced the new F-21 identifier break |
| TD-17 | L2 | failure | npm ci from lockfile | npm run build in restricted egress | build fails at next/font google fetch; classified environment plus portability defect | ARS-14 honesty of not-run | BLOCKED in sandbox (F-14); evidence/TD-17-L2-BUILD.log | PASS (was FAIL). `npm ci` then `npm run build` exits 0 with restricted egress: 4 static pages, 7 routes. `evidence/L2-BUILD-TR08.log` |
| TD-18 | L0 | positive | Python 3.11 interpreter | `python -m py_compile` on `subjects/polity/app.py` and `hierarchical_catalog.py`, then import `subjects.polity.app` and assert a nonzero route count | both files compile, module imports, route count greater than 0 | Backend must be loadable on the owner-mandated Python floor (OD-01) before any L1 case can run | PASS at TR-08: imports on Python 3.11.2 with 32 routes. FAIL at every prior commit (F-09 then F-18). Added because no such gate existed and two P0s survived six cycles |
| TD-19 | L1 | positive plus adversarial | backend up | Assert every `STATION_MAP` value exists in `SUBTOPICS_CATALOG`; assert no chapter in `CHAPTERS_CATALOG` parses to an empty dict; POST stage1 with a station id absent from the taxonomy (AF-01) | 18 of 18 stations resolve, zero empty chapters, adversarial station cannot report PASSED | Derived indexes must serve the content they index, and no post-literal mutation may empty authored data | PASS on the first two assertions at TR-08 (0 of 18 before the guard fix, 3 empty chapters before the alias removal). FAIL on the third: AF-01 still returns canned PASSED claims (F-03) <br>Cycle 7: PASS for all three assertions, including the unknown station. |
| TD-20 | L1 | contract | backend up | For every `subtopic_id` in `polityData.ts` chapter 01A, GET `/api/blueprints/01A/{id}` and record the status | HTTP 200 with authored content for every id the UI can request | The UI and the API must agree on identifiers, otherwise the vertical slice cannot render its own chapter | PASS (was FAIL) at cycle 6 under owner ruling QA-10. All five canonical ids `01A.1` to `01A.5` return HTTP 200 with authored dossier text and zero dashes; legacy ids and 404 boundaries unchanged. `evidence/TD-20-CANONICAL-IDS.log` |
| TD-21 | L1 | positive plus adversarial | backend up | Assert the canonical atom layer loaded all five atoms with no missing dossier sections, no dash violations, provenance (`source_path` resolving to a real file) and a published crosswalk in every payload; then assert the legacy ids still resolve and that a canonical id cannot clobber a legacy entry | load report clean, 5 atoms loaded, every `source_path` exists on disk, legacy `01.1.1` and `01.4.3` intact | Additive derivation must never overwrite authored entries (the F-18 rule), and parsed content must carry provenance and stay zero-dash | PASS at cycle 6: load report shows 5 loaded, 0 missing files, 0 missing sections, 0 dash violations; crosswalk published for all 5; no clobber (assertions in `attach_canonical_atoms`). Codified as harness V11 |

## Adversarial fixtures

- **AF-01 missing taxonomy station:** unknown `station_id` to stage1 audit; expect honest MISSING breakdown, no crash, no canned zero-dash pass.
- **AF-02 stale review certification:** two revisions of one chapter fixture; review pinned to first; certify second; expect rejection (future persistence).
- **AF-03 truncated JSON:** proxy stub cuts `/stats` body mid-object; dashboard must degrade gracefully.
- **AF-04 unsafe markup:** agent-submitted markdown containing script tag and javascript: link ingested by a future renderer; sanitizer must strip both (future ingestion; test prepared now as fixture file `work/next-phase/arena/evidence/af04-unsafe.md` when created).
- **AF-05 broken blueprint link:** blueprint id present in fixture but absent on disk; page must render a missing-artifact state naming the path, not a silent empty pane.

## Assertion self-test

For each automated case above, the harness includes one deliberately invalid fixture proving the assertion can fail (AF-01 for TD-04, AF-03 for TD-14, plus a seeded loopback href copy in a scratch file for TD-02). A case whose assertion cannot fail is recorded as NOT RUN regardless of green output.

## Cycle 7 frozen retest extension

TD-04 and TD-05 acceptance criteria above are unchanged. Before the cycle 7 code repair,
`tests/test_backend_cycle7.py` produced two failures and three errors at base `7070540`.
The same cases check missing and known stations, a nested synthetic em and en dash, absent
facts, offline default with network access forbidden, mocked discovery failure and cache,
and mocked discovery success with explicit mixed provenance. A sixth case verifies the
OD-07 legacy labels and station references. Live endpoint results are in
`evidence/TD-04-CYCLE7.log` and `evidence/TD-05-CYCLE7.log`; the mocked tests are in
`evidence/TD-04-05-UNIT-CYCLE7.log`. TD-04 and TD-05 are PASS for these scoped contracts.
TD-19 also passes its missing station condition. None of these tests certify stage2, factual
correctness, a browser, or current live provider availability. The old logs are preserved.
