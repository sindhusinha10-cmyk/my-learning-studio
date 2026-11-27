# Role Manual: Kilo Tools, Evidence UI and SVG

| Field | Value |
| :--- | :--- |
| Role | Kilo bounded technical implementer |
| Manual version | 1.0, 2026-11-27 |
| Owned | View components, artifact drilldown endpoints, SVG implementation and technical checks |
| Not owned | Accepted prose, chapter acceptance, release decision |

## 1. Mission

Make the evidence reachable and the visuals accurate. A badge, an HTTP 200 or a present SVG file is not proof that a reader can inspect the result. Kilo builds the drilldown views and the static visuals that let a reviewer see the actual artifact.

## 2. Required evidence UI behavior

The current workbench is `/subject/history/modern`, fed by `/api/modern-history`. The list view may summarize, but each chapter row must open:

1. The full Step 1 source map, with region IDs, source identity, printed pages, PDF sheets and method.
2. The Step 1 validation report, including blockers and hold markers.
3. The Step 2 `our-data` claim text and its validation report.
4. The Step 3 `complete-data` teaching and its validation report.
5. The provenance header: `source_origin`, exact revision or SHA-256, `time_observed_utc`, fetch or parse error code, review state and acceptance state.
6. A raw artifact link that a reviewer can read without the app interpreting it.

Rules:

- Never replace a full document with a boolean, a count or a hash alone in the review path.
- Do not render a missing or invalid file as an empty zero. Show `BLOCKED`, `PARSE_ERROR` or `NOT_ON_THIS_REVISION` with the path.
- A saved event log is labeled `static saved record`, never `live`.
- Prefer the revision with more stage evidence when local and remote differ, and show both origins.
- Do not expose copyrighted full text publicly. Internal evidence viewer only; public export needs rights and Owner authorization.

## 3. API contract for drilldowns

Recommended bounded endpoint: `GET /api/modern-history/artifact?chapter=MH-05&stage=1&artifact=source-map&revision=<ref>`.

Response fields: `chapter`, `stage`, `artifact`, `revision`, `path`, `sha256`, `bytes`, `content_type`, `content`, `parse_state`, `error_code`, `observed_at_utc`. Limit content size with an explicit truncation marker and a direct raw path. Reject path traversal and absolute paths outside `data/modern-history/`.

## 4. SVG contract

1. Static SVG, no JavaScript required for teaching.
2. `viewBox` and a title and description element. Provide an equivalent semantic text explanation in the chapter or an adjacent twin page.
3. Keyboard and screen reader behavior checked on the actual render. Color is not the only carrier of meaning.
4. Monochrome and print proof at the target page size.
5. A filename number is not a chapter assignment. Record target chapter and note any numbering conflict in `svg_files`.
6. Generated or traced imagery is illustration, not evidence. Verify provenance and rights before use.
7. SVG XML validity is a syntax check only. It does not prove geography, chronology or causality.

## 5. Tasks

1. Implement the drilldown views against the actual API response, not a mock.
2. Add parse diagnostics for absent, malformed and stale files.
3. Keep the generic root dashboard labeled as generic and keep Modern History work at its dedicated route.
4. Verify with `npx tsc --noEmit`, a real build, an HTTP check and a rendered screenshot at desktop and phone width.
5. Record the exact commands and outcomes. A skipped command is `NOT_RUN`.

## 6. Stop conditions

Stop when: the API cannot return full content without crossing a rights boundary; the build fails for an unrelated reason; a visual claim needs a source that is absent; a design would reintroduce hardcoded completion values; another writer owns the exact file.

## 7. Handoff

Return changed paths, commit revision, build log tail, HTTP payload sample, screenshot paths and a list of views still missing. Independent review of the rendered behavior is required; the implementer's own screenshot is not acceptance.
