# Chief2 Stage Artifact Drilldown Implementation

| Field | Value |
| :--- | :--- |
| Status | `IMPLEMENTED_AND_LIVE_VERIFIED`, `NOT_ACCEPTED` |
| Date | 2026-11-27 |
| Implementer | `deepai-avd` with one delegated Qwen child, then Chief2 review and refactor |
| Delegated task | `node:delegated-task:command%3Amcp%3A7e64614e-b2af-4565-861d-e01b2da420e7%3Adelegate-task%3Achief2-ui-drilldown-02` (cancel requested after code and tsc completed) |
| Branch | `arena/deepai-master-factory` |
| Build ID | `M5a6t9FZ2UPWgCcZU4xOm` |
| Running server | `node .next/standalone/server.js`, PID 16460, port 3000 |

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