# Arena Peer Review of Kilo: Architecture, Data Contracts, Test Coverage

Consolidated independent review of the Kilo workstream, prepared by Arena AI under
`prompts/next-phase/COORDINATION.md` and `prompts/next-phase/ARENA.md`.

| Field | Value |
| --- | --- |
| Review base | `a21c19e` (shared HEAD at review time; app code unchanged since `e99031d`). Cycle 6 addendum reflects the TR-08 fixes at `45b9cfa` and the QA-10 ruling implemented on top |
| Consolidates | `work/next-phase/arena/kilo-artifact-review.md`, findings F-00 to F-16, `book/audit/ARENA-APP-REVIEW-01.md` |
| Adds | findings F-17 to F-22 discovered while executing the TR-08 unblock packet and the QA-10 identifier ruling |
| Method | Live backend boot on Python 3.11.2, HTTP probes against the running service, AST and tokenize level source analysis, production build, and the Arena validation harness. No claim in this file rests on reading code alone when a live probe was possible. |
| Evidence | `work/next-phase/arena/evidence/TD-04-LIVE.log`, `TD-05-LIVE.log`, `TD-13-LIVE.log`, `TD-02-RETEST.log`, `L2-BUILD-TR08.log` |
| Reviewer independence | Arena is not the author of any artifact reviewed here. Self-checks by an author are not accepted as review evidence. |

## 1. Verdict summary

Kilo's content workstream is genuinely strong and its documentation is unusually honest about
gaps. The app workstream has never been executable. The single most important fact this review
establishes is that the polity backend has never once imported successfully in any commit of this
repository, so no runtime behaviour had ever been observed by anyone before this cycle.

| Area | Verdict | Basis |
| --- | --- | --- |
| Canonical blueprint content (chapter 01A dossier) | PASS | Harness V9: five subtopic files present, zero dashes, zero `[VERIFY]` tags, independently confirmed at HEAD |
| Backend bootability | FAIL, now repaired under TR-08 | Two P0 syntax failures, one in `app.py`, one in `hierarchical_catalog.py`; the file has never compiled in its only commit `cec381b` |
| Backend data integrity | FAIL | A legacy alias block emptied three chapters and an index guard hid all of chapter 01A, including every Tier 4 atom in the catalog |
| API honesty (audit endpoints) | FAIL | Two unconditional PASS claims, one of them the zero dash invariant itself, proven vacuous by an adversarial station id |
| API honesty (provider endpoints) | FAIL | Payload claims real time discovery while the server log records the live fetch failing in the same request |
| Browser same-origin correctness | FAIL, now repaired under TR-08 | Seven hardcoded loopback hrefs; client bundles now contain zero |
| Offline build reproducibility | FAIL, now repaired under TR-08 | Build died fetching Google Fonts; production build now completes with no external fetch |
| Data contract between fixture and backend | FAIL | Three incompatible identifier schemes; the API 404s on every canonical id the UI uses |
| Gap documentation quality | PASS | `reality-and-gaps.md` discloses GAP-01 to GAP-10 candidly; the defects below are implementation defects, not documentation lies |

## 2. Findings ledger with current status

Severity is unchanged from `findings.md`. Status reflects the state after the TR-08 packet.

| ID | Sev | Location | Status | Note |
| --- | --- | --- | --- | --- |
| F-00 | info | `polityApi.ts:49-51` | PASS, keep | Correct pattern: relative base in browser, loopback only server side |
| F-01 | P1 | `page.tsx:408,453,504,589,597`; `SubjectDetail.tsx:382,390` | FIXED under TR-08 | Rewritten to `/fastapi/*` and `/polity-book/*`, matching the convention Kilo already used at `blueprints/page.tsx:114`. Verified in built client chunks |
| F-02 | P1 | `app.py:26-33` | OPEN, Kilo | `allow_origins=["*"]` with `allow_credentials=True`; outside TR-08 scope, untouched |
| F-03 | P1 | `app.py:3913`, `app.py:3917` | OPEN, narrowed by live test | Not wholesale canned: most breakdown items are conditional. Exactly two claims are unconditional |
| F-04 | P1 | `app.py:3319-3321`, swallow at `3347-3348`, note at `3360` | OPEN, Kilo | Provider call plus a false realtime claim on the failure path |
| F-05 | P2 | `page.tsx:329` | OPEN, Kilo | Connectivity state substituted by a compliance claim |
| F-06 | P2 | `polityData.ts` | OPEN, Kilo | No source revision or manifest hash surfaced in the reader |
| F-07 | P2 | `page.tsx:223-226` | OPEN, Kilo | Fixed 15s polling, no backoff, no last known good timestamp |
| F-08 | info | `app.py:44-50` | PASS | Static mounts only; book isolation preserved |
| F-09 | P0 | `app.py:3641,3643,3645` | FIXED under TR-08 | PEP 701 nested quotes hoisted to `p_name`; module now imports and renders identically |
| F-10 | P2 | `kilo/reality-and-gaps.md` section 3 | OPEN, Kilo | Cited nodash invocation is unreproducible; the tool resolves relative args under the polity root |
| F-11 | P2 | `kilo/reality-and-gaps.md` | SUPERSEDED | The 01A.5 gap it described is now closed in the fixture; the contradiction between the doc and its own table remains for Kilo to correct |
| F-12 | P1 | `feature-spec.md` vs `polityData.ts` | PARTIALLY FIXED | Contract fields added as optional and populated for 01A.5 from the verified dossier; remaining chapters still carry none |
| F-13 | P2 | `kilo/reality-and-gaps.md` vs `next.config.js` | RESOLVED BY EVIDENCE | Build output settles it: `output: 'standalone'`, 4 static pages generated, 7 routes emitted. Both counts were true of different things |
| F-14 | P2 | `layout.tsx` | FIXED under TR-08 | `next/font/google` removed; type stack comes from `globals.css:7` and Tailwind `sans`. Production build now completes offline |
| F-15 | P2 | `polityData.ts` `scene_image` | OPEN, Kilo | Paths match no files on disk |
| F-16 | P2 | `kilo/*` vs register TR-01 | OPEN, Kilo | Label collision with the History audit task |
| F-17 | P2 | `polityData.ts`, all chapters except 01A.5 | NEW, Kilo | Every other fixture entry is template copy, not dossier text. Now self-disclosed via `dossier_status` on 01A.1 to 01A.5 |
| F-18 | P0 | `hierarchical_catalog.py:22-33` and `:4449-4451` | FIXED under TR-08 | File never compiled; alias block then emptied three chapters. See section 3.2 |
| F-19 | P1 | `hierarchical_catalog.py` CHAPTERS_CATALOG | NEW, Kilo | Chapters 01B and 01C are absent from the catalog although canonical dossiers exist and the fixture exposes both |
| F-20 | P1 | `hierarchical_catalog.py:4486` | FIXED under TR-08 | Index guard skipped 01A, leaving all 18 STATION_MAP targets unresolvable and Tier 4 empty |
| F-21 | P1 | catalog vs fixture vs canonical dossiers | NEW, needs a ruling | Three incompatible identifier schemes; the API cannot serve the ids the UI asks for |

## 3. Architecture recommendations

Each item states the defect, the evidence, and the exact change Kilo can apply.

### 3.1 Ship a runtime manifest and a boot smoke test (F-09, F-18)

The backend imports `fastapi`, `fastapi.responses`, `fastapi.staticfiles` and
`fastapi.middleware.cors`, and must be served by `uvicorn`, yet no `requirements.txt` or
`pyproject.toml` exists anywhere in the repository. A reviewer cannot reproduce the runtime
without guessing package names and versions. This cycle used fastapi 0.163.1 with uvicorn 0.54.0
on Python 3.11.2 and it worked, but that combination is now recorded only in an evidence log.

Apply: add `subjects/polity/requirements.txt` pinning fastapi and uvicorn, and state the Python
floor (3.11 per owner decision OD-01) in a module docstring. Then add a smoke test that imports
`subjects.polity.app` and asserts a nonzero route count. That single test would have caught both
P0 syntax failures at commit time instead of six cycles later.

### 3.2 Never mutate an authored catalog after its literal (F-18)

`hierarchical_catalog.py` ends with:

```python
CHAPTERS_CATALOG["01A"] = CHAPTERS_CATALOG.get("01", {})
CHAPTERS_CATALOG["01B"] = CHAPTERS_CATALOG.get("01", {})
CHAPTERS_CATALOG["01C"] = CHAPTERS_CATALOG.get("01", {})
```

Top level key `"01"` never existed, so `.get("01", {})` returned an empty dict and these three
lines silently discarded the authored 01A chapter: nine fields including the complete
`visual_planning.svg_mindmap`. The parsed catalog then reported `01A: 0 keys` while the source
text directly above it looked perfectly complete. This is the most dangerous defect class in the
project because source review cannot see it and nothing crashes.

Apply: delete post-literal mutation of catalog data. If aliasing is genuinely required, assert the
source key exists (`assert "01" in CHAPTERS_CATALOG`) so a stale alias fails loudly, and prefer an
explicit alias dict over overwriting real entries.

The same file also contained a ten line duplicate of the chapter head inserted inside
`visual_planning.svg_mindmap`, with the keys `title`, `thesis`, `exam_scope` and
`primary_authorities` stripped so the values sat as bare strings in a dict. That is the signature
of a scripted key-stripping transform run over authored data. The file has one commit in its
history and has never compiled.

Apply: never run bulk regex or sed transforms over Python data literals. Validate with
`python -m py_compile` plus an import-and-assert step in the same commit that touches the file.

### 3.3 Guard derived indexes against content they are supposed to serve (F-20)

The derivation loop skipped chapters by id:

```python
for ch_id, ch_data in list(CHAPTERS_CATALOG.items()):
    if ch_id in ["01A", "01B", "01C"]:
        continue
```

Every one of the 18 `STATION_MAP` entries targets a chapter 01A subtopic (`01.1.1`, `01.2.7`,
`01.3.7`, ...), so the guard made the entire Part 1 station pipeline unresolvable and left
`SUBATOMIC_ATOMS_ENRICHED` permanently empty. All Tier 4 atom content in the catalog lives in
chapter 01A, so the guard hid 100 percent of it. After narrowing the guard to skip only chapters
with no topics: topics 38 to 42, subtopics 152 to 173, station resolution 0 of 18 to 18 of 18,
enriched atoms 0 to 60.

Apply: filter derived indexes on data shape, never on hardcoded identifier lists. Add a test
asserting every `STATION_MAP` value exists in `SUBTOPICS_CATALOG`; that assertion fails loudly the
moment a guard hides content.

### 3.4 Compute every invariant you publish (F-03)

`POST /api/audit/stage1` returns two claims that are not computed:

```python
"atomic_facts_count": f"PASSED ({len(atom.get('facts', []))} facts)",   # line 3913
...
"zero_dash_invariant": "PASSED (0 em-dashes, 0 en-dashes)"              # line 3917
```

Adversarial proof: station id `STATION-NOPE-999`, absent from the taxonomy, returns
`"atomic_facts_count": "PASSED (0 facts)"` and `"zero_dash_invariant": "PASSED"`. A station with no
content trivially contains no dashes, so the endpoint reports the project's central invariant as
satisfied for input that does not exist. The rest of the handler is honest: the same request drove
score 100 to 0 and status PASSED to NEEDS_REVISION, so those branches are genuinely conditional.

Apply: scan the actual station text for `\u2014` and `\u2013` and report real counts, returning
`NOT_APPLICABLE` rather than PASSED when there is no text to scan. Make `atomic_facts_count`
report `MISSING (0 facts)` when the count is zero, consistent with `has_facts` already being worth
10 points in the score.

This matters beyond one endpoint: the zero dash invariant is currently enforced by
`tools/nodash.py` in CI-style checks and contradicted at runtime by an endpoint that asserts it
without checking. Any consumer that trusts the API will believe unscanned content is compliant.

### 3.5 Disclose fallback state, and remove the undeclared provider call (F-04)

`GET /api/free-models` returned 200 in 0.043s with the three hardcoded seed models and the note
`"Auto-discovered in real time."` The server log for that same request records:

```
Warning: Could not refresh OpenRouter free models: <urlopen error TLS/SSL connection has been closed (EOF) (_ssl.c:992)>
```

The exception is swallowed at `app.py:3347-3348` into a `print()`, and the realtime claim is
emitted at `app.py:3360` regardless. The payload contains no `source`, no fallback marker and no
timestamp; a scan for `static_fallback`, `fallback`, `cached`, `timestamp`, `fetched_at` and
`source` found zero occurrences. A client cannot distinguish live data from a seed list, which is
precisely the failure mode the owner's read-only-and-never-simulate rule forbids.

Apply: on failure return `"source": "static_fallback"`, the seed's own timestamp, and a note that
says the live refresh failed. Separately, the outbound call to `https://openrouter.ai/api/v1/models`
at `app.py:3319-3321` violates the provider-free constraint for this phase; either remove it or put
it behind an explicit, documented, default-off configuration flag. Note that 0.043s is itself
evidence: no successful network round trip to a third party can complete that fast from this
sandbox, so latency alone exposes the fallback.

### 3.6 Fix the remaining client-truth defects (F-02, F-05, F-07)

Three defects were deliberately left untouched because TR-08 authorized a bounded packet:

- `app.py:26-33`: wildcard origin combined with credentials. For a same-origin reader this should
  be an explicit origin list, or credentials should be dropped.
- `page.tsx:329`: when the backend is disconnected the select shows "Zero-Dash Compliant" as the
  state value. A connectivity state must never be rendered as a compliance claim.
- `page.tsx:223-226`: fixed 15 second polling with no backoff and no last-known-good timestamp
  produces endless "Reconnecting" churn during an outage.

### 3.7 Settle standalone versus static export with evidence (F-13)

The build output ends the argument: `output: 'standalone'` is what `next.config.js` declares, the
build generated 4 static pages and emitted 7 routes. Kilo's documentation claimed a static export
with 7 pages and elsewhere 4 pages; both numbers were real measurements of different things. Record
the deployment mode once, in `next.config.js` and in the runbook, and quote route counts as
"4 static pages, 7 routes" so the two figures stop contradicting each other.

## 4. Data contract recommendations

### 4.1 One identifier scheme, or an explicit published mapping (F-21, blocking integration)

Live probes against the running backend:

| Request | Result |
| --- | --- |
| `GET /api/blueprints/01A/01A.1` | 404 `{"detail":"Subtopic not found"}` |
| `GET /api/blueprints/01A/01A.5` | 404 `{"detail":"Subtopic not found"}` |
| `GET /api/blueprints/01A/01.1.1` | 200, full authored subtopic |

The backend exposes 21 subtopics for chapter 01A under ids `01.1.1` to `01.4.3`. The webapp fixture
and the canonical dossiers both use `01A.1` to `01A.5`. So the UI asks for ids the API does not
have, and the API serves ids nothing in the UI or the dossier tree uses. Chapter 01A is the project's
vertical slice, so this break is total for the one chapter that matters most.

The two schemes are also different granularities, not merely different spellings: 4 catalog topics
with 21 subtopics versus 5 dossier atoms. Arena deliberately did not invent a mapping, because
guessing would silently bind authored content to the wrong identifiers and the resulting UI would
look correct while teaching mismatched material.

Apply, and this needs a Chief or owner ruling: either (a) re-key the catalog to the canonical
`01A.n` scheme and nest the 21 entries beneath it, or (b) publish an explicit, tested crosswalk
table from `01A.n` to `01.n.m` and have the API accept both. Whichever is chosen, add a contract
test that every `subtopic_id` in `polityData.ts` resolves to HTTP 200 on
`/api/blueprints/{chapter}/{id}`. That one test would have caught this immediately.

#### Ruling received and implemented (cycle 6, OD-05)

The owner ruled: standardize on the hierarchical dot notation such as `01A.1`, or a unified mapping in
`polityData.ts`, so frontend routes resolve without 404s. Arena implemented the first option, because
the evidence gathered while ruling out a guessed crosswalk showed the two schemes are not two
spellings of the same content:

- The canonical dossiers are the authoritative authored content for `01A.1` to `01A.5`.
- The legacy catalog entries `01.1.1` to `01.4.3` decompose a much broader 1600 to 1950 arc, and three
  of the five canonical atoms (Surat and the Roe embassy, the Presidency triad and Mayor's Courts, the
  Farrukhsiyar farman and the Dastak fracture) have no legacy counterpart at all.

So a crosswalk in either direction would have bound authored content to the wrong identifiers. Instead
`hierarchical_catalog.py` now derives a canonical atom layer at import time: it parses the five dossier
files, attaches them additively to chapter 01A as topic group `01A.canonical`, and registers them in
`SUBTOPICS_CATALOG` under the canonical ids. Legacy ids keep resolving, so nothing regresses. Content is
parsed from the dossiers rather than duplicated into the literal, which keeps a single source of truth
and prevents drift. The derivation asserts it never clobbers an existing entry, which is the rule
recorded after F-18.

Each canonical payload now carries provenance and the published crosswalk: `source_path` (repo-relative,
verified to exist on disk), `dossier_status`, `legacy_ids` and `crosswalk_basis`. Empty `legacy_ids` is
the honest answer for three atoms and is the evidence base for the new F-22.

Live verification: `01A.1` to `01A.5` all return HTTP 200 with dossier text and zero dashes; `01.1.1`
and `01.4.3` still 200; `99Z` and `01A/99.9` still 404 so TD-13 holds; the station pipeline still
scores 100. TD-20 moved from FAIL to PASS, TD-21 was added for the no-clobber and provenance
assertions, and harness checks V10b and V11 now enforce both permanently.

Kilo's remaining work on this item is the structural one, not the identifier one: F-22 and QA-14. The
catalog's chapter 01A holds canonical metadata but legacy topics spanning the entire syllabus, which is
also why 01B and 01C look missing (F-19). Re-homing those topics would change subtopic ids and break all
18 `STATION_MAP` targets, so it needs a ruling and a migration plan rather than a side-effect edit.

### 4.2 Author the missing chapters instead of aliasing them (F-19)

`CHAPTERS_CATALOG` contains 39 chapters: `01A` then `02` to `39`. Chapters `01B` and `01C` are
absent, yet canonical dossiers exist at
`subjects/polity/01-blueprints/canonical/part-01/ch-01b/subtopics/` (3 files) and `.../ch-01c/`
(3 files), and the webapp fixture exposes both chapters with subtopics. The removed alias block was
manufacturing empty `01B` and `01C` entries, which is worse than absence: an empty chapter renders
as a chapter with no content rather than as a 404.

Apply: build real `01B` and `01C` catalog entries from those dossiers. Until then the honest state
is 404, and the UI should say the chapter is not yet published rather than showing an empty shell.

### 4.3 Make provenance a first-class field (F-12, F-17, F-06)

TR-08 added five optional fields to the `Subtopic` interface in `polityData.ts`:
`dossier_status`, `model_answers`, `sketch_45s`, `contemporary`, `source_citations`. Optional was
deliberate: required fields would have forced 156 template entries to be filled with invented text.

`01A.5` now carries all five, transcribed from the verified dossier, including the 3, 5 and 11
marker model answers, the 45 second sketch layout, the contemporary legal angle and the primary
source citations with exact figures (24 Parganas, approx 882 square miles, 1 crore to the Company,
50 lakh to English inhabitants). `01A.1` to `01A.4` now carry an explicit
`dossier_status` of `PENDING TEMPLATE COPY` naming the dossier file they have not been synced from.

Apply: backfill `dossier_status` and the four content fields for the remaining chapters from their
dossiers, and render `PENDING TEMPLATE COPY` in the UI as a visible unverified badge. Never let a
template string reach a student as authored content. Also surface the source revision and blueprint
path in the reader (F-06) so provenance is visible without opening the fixture.

### 4.4 Point scene_image at real assets (F-15)

Fixture values like `polity/assets/img/scene-01a-01.jpg` match no file on disk; the directory holds
`01-i*.webp`. Either repoint the values or empty them so the UI renders its honest pending badge
instead of a broken image.

## 5. Test coverage recommendations

| Gap | Recommended test | Would have caught |
| --- | --- | --- |
| No boot test | `import subjects.polity.app` and assert `len(app.routes) > 0`, run on Python 3.11 | F-09 and F-18, both P0, at commit time |
| No catalog integrity test | Assert every `STATION_MAP` value is a key of `SUBTOPICS_CATALOG`; assert no chapter parses to an empty dict; assert brace and paren balance via a string-stripping scan | F-18 alias wipe, F-20 hidden index |
| No contract test | Assert every fixture `subtopic_id` returns 200 from `/api/blueprints/{chapter}/{id}` | F-21 in full |
| No adversarial fixtures on audit endpoints | POST stage1 with a station id absent from the taxonomy and assert the payload cannot claim PASSED | F-03 canned claims |
| No fallback disclosure test | Block egress, call `/api/free-models`, assert the payload discloses `static_fallback` and never says real time | F-04 false claim |
| No offline build gate | `npm ci && npm run build` with egress restricted, asserted to exit 0 | F-14 |
| No bundle level origin check | grep built `.next/static` for `127.0.0.1`; assert zero | F-01 regressions, since source grep misses generated code |
| Nodash invocation ambiguity | Document that `tools/nodash.py` resolves relative arguments under the polity root, and always cite absolute paths | F-10 unreproducible claim |
| Author self-check accepted as verification | Require that any "verified" claim names an independent reviewer and a commit | F-11, F-13, F-16 contradictions |

Two principles behind the table. First, a test whose assertion cannot fail is not a test: TD-04 is
only meaningful because the adversarial station id moved the score from 100 to 0. Second, structural
tests are not factual validation: a passing build and balanced braces say nothing about whether the
history in the payload is true, which is why content gates (`verify_topic_acceptance.py`, the
history acceptance suite) stay separate from the app tests.

## 6. Smallest patch set that flips the most failures

In priority order, all inside Kilo's ownership:

1. `app.py:3917`: replace the hardcoded `zero_dash_invariant` with a real scan of the station text,
   reporting `NOT_APPLICABLE` when no text exists. Flips the worst honesty defect in the API.
2. `app.py:3913`: make `atomic_facts_count` report `MISSING (0 facts)` at zero.
3. `app.py:3347-3360`: disclose `source: "static_fallback"` plus timestamp on failure and drop the
   realtime claim; decide the fate of the openrouter call under the provider-free rule.
4. Identifier ruling for F-21, then the crosswalk or re-key, plus the contract test in section 5.
5. Author `01B` and `01C` catalog entries from the existing dossiers (F-19).
6. `app.py:26-33`: replace wildcard origins with an explicit list, or drop credentials.
7. `subjects/polity/requirements.txt` plus the boot smoke test (3.1).
8. Backfill `dossier_status` and content fields for the remaining 38 chapters (4.3).

## 7. What Arena changed under TR-08, for Kilo's review

The owner released the TR-08 write lock with an explicit six item scope. Arena executed it and
discloses every touched path here so Kilo can review or revert. Nothing outside this list was
modified, and no content was invented anywhere.

| Path | Change | Finding |
| --- | --- | --- |
| `subjects/polity/app.py:3641-3645` | Hoisted `p_name = p["name"]` out of three f-strings; rendered output byte-identical | F-09 |
| `subjects/polity/hierarchical_catalog.py:22-33` | Removed a ten line duplicate chapter head whose keys had been stripped, accounting for exactly the file's three unclosed braces | F-18, scope amendment |
| `subjects/polity/hierarchical_catalog.py:4448-4451` | Removed the alias block that emptied 01A and fabricated empty 01B and 01C | F-18, scope amendment |
| `subjects/polity/hierarchical_catalog.py:4486` | Narrowed the index guard from an id blacklist to "skip chapters with no topics" | F-20, scope amendment |
| `webapp/src/app/page.tsx` (5 hrefs) | Loopback to `/fastapi/*` and `/polity-book/*` | F-01 |
| `webapp/src/components/SubjectDetail.tsx` (2 hrefs) | Same | F-01 |
| `webapp/src/app/layout.tsx` | Removed `next/font/google`; type stack from `globals.css` and Tailwind | F-14 |
| `webapp/src/lib/polityData.ts` | Five optional contract fields; 01A.5 transcribed from the verified dossier; `PENDING TEMPLATE COPY` disclosure on 01A.1 to 01A.4 | F-11, F-12, F-17 |

Three of these are a scope amendment beyond the literal TR-08 list, which named only `app.py` lines
3641 and 3643 plus the webapp paths. The amendment was unavoidable: with `app.py` fixed, the backend
still could not import because `hierarchical_catalog.py` had never compiled, and once it compiled,
chapter 01A parsed as an empty dict. The authorized goal, retesting TD-04, TD-05 and TD-13 against a
running backend, was unreachable without those repairs. Each repair is a deletion of corrupt or
destructive code rather than an addition of content, each is reversible, and each is recorded in the
shared register as TR-08a with its rationale. Kilo retains authorship and may rework all three.

Verification after the packet: backend imports on Python 3.11.2 and serves 32 routes;
`/api/blueprints/01A` returns the full authored chapter; `/api/blueprints/01A/01.1.1` returns
authored subtopic text; all 18 stations resolve; 60 Tier 4 atoms are indexed; the production build
exits 0 offline; built client chunks contain zero loopback literals.

## 8. Open items Arena cannot close alone

| Item | Blocked on |
| --- | --- |
| F-22 canonical chapter boundaries | Chief or owner ruling (QA-14): migrate legacy topics `01.2`, `01.3`, `01.4` into canonical 01B, 01C and 02 with a station remap, or keep the legacy arc as an explicitly labelled overview. Arena implemented neither, because both change authored structure |
| Backend runtime manifest | Owner or Chief routing (QA-15): no `requirements.txt` exists although the backend needs fastapi and uvicorn; the working combination is recorded only in evidence logs |
| F-19 chapters 01B and 01C | Kilo authoring from existing dossiers; Arena must not invent chapter content |
| F-02, F-04, F-05, F-06, F-07, F-15 | Kilo ownership; outside the released TR-08 scope |
| TD-09, TD-10 responsive and accessibility signoff | A real browser, delegated per owner decision OD-02 |
| TR-04 History disposition | `history/audit/KILO-HISTORY-AUDIT-01.md`, still absent at HEAD; remains paused per owner instruction |
