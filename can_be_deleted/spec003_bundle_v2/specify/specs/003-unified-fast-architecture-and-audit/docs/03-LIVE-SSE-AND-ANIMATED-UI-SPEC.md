# 03. Live SSE Streaming & Animated Agent UI Specification (Spec-Kit 003)

**Date:** 2026-12-11
**Scope:** Real-time background job streaming (`text/event-stream`), animated Mission Control UI components, and frontend performance / code-splitting plan.

## 1. Backend Async Job & SSE Wire Contract

### Job Launch (`202 Accepted`)
Every long-running action (`Step 0 ingest/amend`, `Step 1 build/research`, `Step 2 run`, `Step 3 write`, `Step 4 render-proof`, `Step 5 release`) returns immediately:
```json
{
  "ok": true,
  "job_id": "job_a1b2c3d4e5f6",
  "subject": "polity",
  "step": "step1",
  "status": "RUNNING",
  "stream_url": "/api/v2/jobs/job_a1b2c3d4e5f6/stream",
  "cancel_url": "/api/v2/jobs/job_a1b2c3d4e5f6/cancel"
}
```

### SSE Stream (`GET /api/v2/jobs/{job_id}/stream`)
- **Headers:** `Content-Type: text/event-stream`, `Cache-Control: no-cache`, `Connection: keep-alive`, `X-Accel-Buffering: no`.
- **Reconnect Replay:** Reads `Last-Event-ID` header (or `?after_seq=N`), replays missed rows from `db_store.list_job_events(job_id, after_seq)`, then tails new events until job reaches `DONE`, `FAILED`, or `CANCELLED`.
- **Heartbeat:** Sends `: keepalive\n\n` every `15s` so proxies never drop idle streams.
- **Event Payload (`event: substep`):**
```json
{
  "event_id": "job_a1b2c3d4e5f6_000012",
  "seq": 12,
  "job_id": "job_a1b2c3d4e5f6",
  "subject": "polity",
  "step": "step1",
  "substep": "1D_coverage_map",
  "agent_name": "Step1Worker",
  "model": "deterministic",
  "status": "RUNNING",
  "progress_pct": 68,
  "current_item": "pol_res_04_elections_federalism",
  "total_items": 45,
  "detail": "Mapped 109/112 syllabus units (97.3%)",
  "elapsed_ms": 1420,
  "created_at": "2026-12-11T17:45:12Z"
}
```

### Cancellation (`POST /api/v2/jobs/{job_id}/cancel`)
- Marks `jobs.status = 'CANCELLED'` in DB and sets the worker's `threading.Event` cancel flag so the current sub-step exits cleanly between items without corrupting artifacts.

## 2. Animated Live UI Components (60fps Pure CSS, `< 10 KB` Overhead)

### Component A: `<SubstepPipelineTrack subject={slug} step={step} activeJob={job} />`
- Horizontal visual rail rendered at the top of every Step view (`Step0` through `Step5`).
- Displays the exact ordered sub-steps for the active step (e.g., `0A Scan -> 0B Extract -> 0C Index -> 0D Link -> 0E Quarantine -> 0F 3-Reports`).
- **States & GPU-Accelerated Animations:**
  - `PENDING`: Muted slate circle + solid gray connector.
  - `RUNNING`: Pulsing emerald/cyan ring (`@keyframes radar-pulse` using `transform` and `opacity` only) + animated dashed/shimmer connector line flowing into the node + live elapsed seconds counter.
  - `DONE`: Crisp green check icon + exact duration badge (`1.4s`).
  - `WARN` / `FAILED`: Amber/red badge with 1-click jump to the exact error event in the trace drawer.

### Component B: `<LiveAgentDock />` (Global Mission Control Bar)
- Mounted once in `App.jsx` so switching tabs never loses live job visibility.
- **Collapsed Pill Mode:** Floating bottom-right status pill with animated radar dot, active subject + substep label (`Polity: 1D Coverage Map - 68%`), and expand button.
- **Expanded Panel Mode:**
  - Active Agent / Model header (shows worker name or free-model route, current item `Book 12 of 45`, smooth CSS width-transition progress bar, live elapsed timer, and red **Cancel Job** button).
  - Auto-scrolling live trace feed with `All / Warn / Error` filter chips.
  - **Owner Gate Callout Banner:** When a job finishes at a manual gate (`PENDING_M4_REVIEW`), highlights a crisp action card ("Step 1 Validation 17/17 PASS - Review TOC & Accept") without ever auto-accepting.

### Component C: `<StepReportBar subject={slug} step={step} />`
- Mounted on every Step view right below `<SubstepPipelineTrack />`.
- Fetches `GET /api/v2/subjects/{slug}/steps/{step}/reports` (and auto-refreshes via SSE `DONE` event).
- Renders 4 uniform pills side-by-side: **Implementation**, **Testing**, **Validation**, and **Owner Gate (`PENDING_M4_REVIEW` / `ACCEPTED`)** with 1-click JSON/summary drill-down modal.

## 3. Frontend Speed & Code-Splitting Plan

| Bottleneck Today | Fix in Phase 3 | Measurable Target |
| --- | --- | --- |
| Single 619 KB Vite bundle | `React.lazy(() => import('./views/Step1View'))` + `Suspense` per tab + Vite `manualChunks` (`vendor-react`, `vendor-icons`) | `< 150 KB` gzipped initial load |
| `Step0View.jsx` (2,038 lines) & `Step1View.jsx` (2,335 lines) | Split into focused subcomponents: `BookTable`, `QuarantineQueue`, `MaterialLinkerPanel`, `TocTreeVirtual`, `TocDiffModal`, `GapNotificationCard` | `< 350` lines per component |
| Full 3.8-5.7 MB `toc.json` parsed in browser | Paginated topic list + lazy-fetch children on expand + virtualized list rendering | `< 100 ms` tab switch, 60fps scroll |
| Manual `npm run build` drift | Add `npm run build` + `test_api_ui_contract.py` to pre-push / local verify script | Zero stale `dist/` or 404 UI buttons |
