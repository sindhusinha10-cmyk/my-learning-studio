# Studio v2 Gate A report 01

Lane: lane/researcher2-ui
Scope: paper new nov/frontend/src/studio_v2/ and paper new nov/frontend/src/App.jsx wiring
Date: 2026-12-11

## What was built

- Seven module files in frontend/src/studio_v2/: StudioShell.jsx, Workspaces.jsx, LiveAgentDock.jsx, SubstepPipelineTrack.jsx, StepReportBar.jsx, SuggestionCards.jsx, index.js, plus theme.js.
- StudioShell mounts behind the /studio-v2 route and the #/studio-v2 hash. Legacy Step0View and Step1View routes stay unchanged.
- All step views and the studio shell load through React.lazy with React.Suspense.
- Warm Editorial Desk theme: background #FAF8F5, text #1E293B.
- Keyboard shortcuts: Ctrl+K quick jump, J next chapter, K previous chapter, A approve, E inline edit and lock, R return to 4D.
- X-Ray Grounding Lens highlights paragraphs that carry a source locator.
- Export Story Seed JSON writes story_seed.v1 with is_accepted_toc preserved and a sha256 plus license_verified record for each asset.
- LiveAgentDock reads /api/v2/events/stream or /api/v2/jobs/{id}/stream, flushes at most four renders per second, and has a Cancel button.
- SuggestionCards shows the top four OPEN suggestions and puts the rest in a collapsed "View N lower-priority suggestions" drawer.

## Checks run

| Check | Result |
| --- | --- |
| Production Vite build | PASS |
| Initial JS bundle | 105.18 kB gzip (limit 150 kB) |
| Studio v2 chunk | 9.16 kB gzip, loaded after the route opens |
| /studio-v2 renders | PASS, headless Chrome |
| All six workspace headings render | PASS, Playwright |
| Ctrl+K palette and jump | PASS |
| J and K chapter movement | PASS |
| A approve | PASS |
| E edit with human_locked: true | PASS |
| X-Ray lens marker | PASS |
| Export Story Seed JSON | PASS, schema and provenance fields checked |
| Top 4 suggestions plus drawer | PASS |
| Legacy #/step0 route still renders | PASS |
| Zero U+2013 and U+2014 in new files | PASS |

## Not verified

- The live SSE connection. server.py does not serve /api/v2 today, so the dock shows "offline". The connect, replay, and Cancel calls are written but not proven against a live server.
- Approve, inline edit, and repair POST calls return 404 against the current backend. The UI keeps the local state and shows the server answer.

## Gate A verdict

PASS for the UI scope. Backend route work is owned by another lane and is still pending.
