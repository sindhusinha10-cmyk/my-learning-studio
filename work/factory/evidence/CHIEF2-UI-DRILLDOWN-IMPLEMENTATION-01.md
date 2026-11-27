# Chief2 Stage Artifact Drilldown Implementation

| Field | Value |
| :--- | :--- |
| Status | `IMPLEMENTED_AND_LIVE_VERIFIED`, `NOT_ACCEPTED` |
| Date | 2026-11-27 |
| Implementer | `deepai-avd` with one delegated Qwen child, then Chief2 review and refactor |
| Delegated task | `node:delegated-task:command%3Amcp%3A7e64614e-b2af-4565-861d-e01b2da420e7%3Adelegate-task%3Achief2-ui-drilldown-02` (cancel requested after code and tsc completed) |
| Branch | `arena/deepai-master-factory` |
| Build ID | `xhwX5Hx5WVCfPu9Nhh3CK` |
| Last verified server | `node .next/standalone/server.js`, PID 18036, bound to `127.0.0.1:3000`, stopped after verification |

## Purpose

Reviewers previously saw stage counts and summaries, not the full saved artifacts. This change adds a read-only viewer for the six known stage files per chapter. It does not promote any stage, create acceptance, or read unmerged remote lanes.

The final rebuild also contains the independently committed `/showcase` and `/api/showcase` feature from `96f7f18d`, which is not part of this drilldown task.

## Changed paths

- `webapp/src/lib/modern-history-artifact.ts` (new shared resolver and whitelist)
- `webapp/src/app/api/modern-history/artifact/route.ts` (new thin GET route)
- `webapp/src/app/subject/history/modern/artifacts/page.tsx` (new server-rendered viewer)
- `webapp/src/app/subject/history/modern/page.tsx` (one link added)

## API contract

`GET /api/modern-history/artifact?chapter=MH-01&stage=1&artifact=source-map`

Allowed chapters: `MH-01` through `MH-20`. Allowed stages: `1`, `2`, `3`. Allowed artifacts: `source-map`, `step1-validation`, `our-data`, `step2-validation`, `complete-data`, `step3-validation`. Artifact and stage must match; a mismatch is a 400 `STAGE_ARTIFACT_MISMATCH`.

Response fields: `chapter`, `stage`, `artifact`, `path`, `sha256`, `bytes`, `parse_state` (`OK`, `MISSING`, `INVALID_JSON`, `NOT_FOUND`), `error_code`, `content`, `truncated`.

Resolution is limited to `data/modern-history/v2/<chapter>/`, `data/modern-history/our-data/` and `data/modern-history/complete-data/`. Traversal, unknown names and stage mismatches are rejected with 400. Content is capped at 200000 characters with an explicit truncation flag.

## Verified live

- `npx tsc --noEmit`: exit 0.
- `npm run build`: compiled successfully; route `/api/modern-history/artifact` and page `/subject/history/modern/artifacts` are in the build manifest.
- `MH-01` stage 1 source map: 200, `parse_state=OK`, 9656 bytes, SHA-256 `a69254f1df42a3fc049690b2cad3653a78db104cb63aeb9c2b14092821763537`.
- `MH-20` stage 3 complete data: `parse_state=NOT_FOUND`, `error_code=PATH_NOT_ON_THIS_REVISION`.
- `MH-01` stage 2 OurData: resolves `data/modern-history/our-data/h16.json` with `error_code=LEGACY_CROSSWALK_FILE`, so the page labels it as a legacy join file, not a chapter-owned artifact.
- Traversal query: HTTP 400.
- Stage and artifact mismatch (`stage=1`, `artifact=complete-data`): HTTP 400, `error_code=STAGE_ARTIFACT_MISMATCH`.
- Viewer page: HTTP 200 and contains `Stage artifact drilldown` and `c1-source-map.json`.
- Existing `/subject/history/modern`: HTTP 200. Legacy chapter 16 still contains `LEGACY DRAFT, NOT AN ACCEPTED CHAPTER`.

## Limits

- Reads only the local factory tree. Producer files on unmerged squad branches are not fetched or shown.
- Raw JSON and text only. SVG and image files are not previewed here.
- No acceptance badge, no stage promotion and no claim that a file being present closes a gate.
- No independent review of this viewer yet. UI presence is not reader acceptance.
- Whole-book truth remains 0 of 20 chapters independently accepted; Step 1 gate open.

## Next checks

1. Independent reviewer opens the page on this exact build and records findings.
2. Add a remote-ref fallback only after a bounded fetch design is approved.
3. Add SVG preview with its own rights and accessibility check, not as part of this raw-text viewer.
## Addendum: verification by child B after its code was superseded

This addendum was written by the delegated child after Chief2 had already refactored and committed the route. It is kept because it records a real write collision and a 120-request matrix. The child's build and PID observations are historical, not the current server. Its checks are producer checks, not independent acceptance.

| Field | Value |
| :--- | :--- |
| Actor | UI drilldown implementation child for Chief2 (`deepai-avd` child run) |
| Added | 2026-11-27, after commit `c85d46b3` |
| Scope of this addendum | Independent re-verification of the committed drilldown against the child brief, plus the write collision record |
| Commits or push | NONE by this child run. No `next build`, no server restart, no process killed |

### 1. Collision record (what actually happened in this checkout)

1. The child brief named four paths: `webapp/src/app/api/modern-history/artifact/route.ts`, `webapp/src/app/subject/history/modern/artifacts/page.tsx`, one link in `webapp/src/app/subject/history/modern/page.tsx`, and this evidence file.
2. The child wrote those four paths with the resolver inlined in the route module. Between 19:32 and 19:45 another writer in the same checkout replaced the child route module with a thin GET wrapper, moved the resolver into a fifth path `webapp/src/lib/modern-history-artifact.ts`, rewrote the drilldown page, and committed everything as `56132517` ("webapp: add read-only stage artifact drilldown and live verification"; the earlier `c85d46b3` was rewritten by rebase).
3. The child did not restore its own version. One shared artifact keeps one writer, and the committed layout is the one now served. The child therefore switched to verification of the committed bytes.
4. The single link the child added on `/subject/history/modern` (href `/subject/history/modern/artifacts`, label "Open Stage Artifact Drilldown") is present in the committed file and in live HTML.
5. During the same window `data/modern-history/v2/mh-02/our-data.json` (63151 bytes) and `data/modern-history/v2/mh-03/our-data.json` (45415 bytes) appeared on disk at 19:45:57. The child wrote nothing under `data/`. Stage counts in any viewer are therefore a moving target across writer commits.

### 2. Contract as committed (verified behavior, not a restatement of intent)

`GET /api/modern-history/artifact?chapter=<MH-01..MH-20>&stage=<1|2|3>&artifact=<whitelist>`

Whitelist: `source-map`, `step1-validation`, `our-data`, `step2-validation`, `complete-data`, `step3-validation`.

Response: `chapter`, `stage`, `artifact`, `path`, `sha256`, `bytes`, `parse_state` (`OK`, `MISSING`, `INVALID_JSON`, `NOT_FOUND`), `error_code`, `content`, `truncated`. UTF-8 read, content capped at 200000 characters with `truncated=true`.

Resolution is limited to `data/modern-history/v2/<lower-id>/`, then `data/modern-history/our-data/` (chapter file, then the candidate skeleton `legacy_our_data_keys` join files), then `data/modern-history/complete-data/`. No git ref is read.

HTTP 400 codes: `MISSING_PARAMETER`, `PATH_TRAVERSAL`, `UNKNOWN_CHAPTER`, `UNKNOWN_STAGE`, `UNKNOWN_ARTIFACT`, `PATH_OUTSIDE_ROOT`, plus `STAGE_ARTIFACT_MISMATCH`. The mismatch rejection is stricter than the child brief, which required only unknown chapter, stage, artifact and traversal to be rejected; a reviewer URL such as `chapter=MH-01&stage=1&artifact=our-data` is a 400 and the page shows `REJECTED (STAGE_ARTIFACT_MISMATCH)` rather than the file.

Non-400 `error_code` values: `ARTIFACT_NOT_ON_THIS_REVISION` (parent directory present, file absent, `parse_state=MISSING`), `PATH_NOT_ON_THIS_REVISION` (no candidate parent present, `parse_state=NOT_FOUND`), `READ_ERROR`, `JSON_PARSE_ERROR` (`parse_state=INVALID_JSON`, raw text still returned), `LEGACY_CROSSWALK_FILE` (`parse_state=OK` but the bytes came from a legacy H-id join file, for example `MH-01` stage 2 returns `data/modern-history/our-data/h16.json`).

### 3. Commands run by this child run and results

| Command or check | Result |
| :--- | :--- |
| `npx tsc --noEmit` in `webapp/`, against the committed bytes | exit code 0, no output |
| Offline resolver harness on a copy of `webapp/src/lib/modern-history-artifact.ts` (Node 24 type stripping, `NextResponse` shim, `MPPSC_REPO_ROOT` pointed at a scratch fixture outside the repo) | `OK`, `MISSING`, `NOT_FOUND`, `INVALID_JSON` and `truncated=true` all reproduced. 250035 byte fixture returned exactly 200000 characters with `truncated=true`. Malformed JSON returned `INVALID_JSON` / `JSON_PARSE_ERROR` with raw text |
| Traversal and whitelist probes (`../etc`, `..%2Fpass`, `MH-21`, `MH-00`, `stage=9`, `artifact=c1-source-map`, missing parameter) | HTTP 400 with the matching `error_code` in every case |
| Full live matrix: 20 chapters x 6 artifacts = 120 requests against `http://127.0.0.1:3000/api/modern-history/artifact` | 120 HTTP 200 responses: `OK` 28, `MISSING` 12, `NOT_FOUND` 80. No 5xx, no empty success |
| SHA-256 cross check | API `sha256` equals an independent Python `hashlib` digest for `data/modern-history/v2/mh-01/c1-source-map.json` (`a69254f1df42a3fc049690b2cad3653a78db104cb63aeb9c2b14092821763537`), `data/modern-history/v2/mh-01/step1-validation.json` (`1ce3d3f07d23a3de0d76cc901743fa21c24634450d57b646d3ca1423733e727a`, which also matches the hash recorded in `data/modern-history/v2/HOLD-MARKERS-MH01-08.json`), and `data/modern-history/our-data/h16.json` |
| Drilldown page fetches (`/subject/history/modern/artifacts` with `MH-01` stage 1, `MH-05` stage 1, `MH-21`, no parameters, and a stage mismatch) | HTTP 200 server-rendered HTML in each case, containing the resolved path or the `NOT_FOUND` / `REJECTED` diagnostic text |
| Dash scan of the five touched paths for U+2014 and U+2013 | zero occurrences |

### 4. Live build state the child observed, without causing it

Historical at the time of this addendum: the child's first probe of both new paths returned HTTP 404 while PID 19112 served `node .next/standalone/server.js`. That server was later replaced after the refactor: `webapp/.next/BUILD_ID` was `M5a6t9FZ2UPWgCcZU4xOm`, the standalone copy listed `/api/modern-history/artifact` and `/subject/history/modern/artifacts`, and the port 3000 listener was PID 16460. The child ran no build, restarted nothing, and killed no PID. The current hardened build is `xhwX5Hx5WVCfPu9Nhh3CK`, PID 18036, described below.

### 5. What remains unverified

1. No browser render, screenshot, keyboard or screen reader pass, print or monochrome proof, and no phone width check. HTTP 200 plus HTML string presence is not rendered-behavior acceptance.
2. No independent non-author review of the viewer. The implementer's own checks, including this addendum, are not acceptance.
3. No source-factual audit of any displayed artifact. `parse_state=OK` means the bytes parse as JSON, nothing more.
4. Rights and disclosure limits for showing full copyrighted book text in this viewer are unreviewed. Treat the route as internal localhost evidence only until a source-rights check and Owner authorization exist.
5. Stage 2 and stage 3 producer files that R2-073 enumerated on unmerged squad refs are not reachable here. The 80 `NOT_FOUND` rows are local disk truth, not proof that no producer artifact exists.
6. `LEGACY_CROSSWALK_FILE` resolution can present one partial legacy H-id file as the OurData view for several chapters (`MH-01` and `MH-04` both return `h16.json`). Whether that misleads a reviewer is an open design question for Owner or Researcher2 feedback.
7. The strict `STAGE_ARTIFACT_MISMATCH` rule is not in the child brief. Whether reviewers want stage-independent URLs needs a decision.
8. The shared-lib move (`webapp/src/lib/modern-history-artifact.ts`) also removed the child's inline resolver. Any future edit must respect the committed single source of truth, not a second copy.
9. Whole book truth is unchanged: 0 of 20 chapters independently accepted, Step 1 gate open.

## Security checks (final build)

Scope: the HTTP surface and changed files at this revision. These checks do not prove that the displayed content is rights-cleared or factually accepted.

- The listener is `127.0.0.1:3000` only. No LAN or public bind was observed.
- The API is GET only. POST and PUT return 405.
- Percent-encoded `..`, backslash, absolute paths and NUL in `chapter`, `stage` or `artifact` return 400 `PATH_TRAVERSAL`.
- Unknown chapter, stage and artifact values are rejected. Stage and artifact must match.
- Responses send `Cache-Control: no-store, max-age=0`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: no-referrer` and `Cross-Origin-Resource-Policy: same-origin`.
- A secret-pattern scan of the changed code and evidence found no API keys, tokens, private keys, passwords or tracked `.env` files. A local absolute path scan of the changed code and evidence found none.
- LIMIT: there is no authentication or per-user authorization. The endpoint returns full saved artifact text, including internal source filenames and model labels. It is safe only as a local review surface. Public deployment requires access control, a rights review and an Owner decision on which artifacts may be exposed.

## Final status

- Build `xhwX5Hx5WVCfPu9Nhh3CK` was verified with standalone PID 18036 on `127.0.0.1:3000`, then stopped. Port 3000 is no longer listening.
- API and viewer return 200 for a valid saved artifact. A stage mismatch returns 400 `STAGE_ARTIFACT_MISMATCH`. Traversal returns 400. Non-GET returns 405.
- This is a partial UI implementation. The full R2-076 section 6 view, with purpose, exact inputs, processing records, validator verdict, improvement disposition and repair history, remains `PENDING` independent review.
- Whole-book acceptance remains 0 of 20 chapters. Step 1 gate is open.
- Server state: `STOPPED`. No AVD listener or daemon remains.
