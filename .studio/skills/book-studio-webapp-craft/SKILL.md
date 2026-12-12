---
name: book-studio-webapp-craft
description: Build the Book Studio webapp: UI/UX, React, Vite, 60fps micro-interactions, SQLite/Neon single-active DB, MCP/CLI parity, owner gate locks.
version: 1.0.0
applies_to: webapp-engineering, studio-v2
---

# Book Studio Webapp Craft Skill

Trigger: loading this skill when a task involves building or modifying the Book Studio web application (React + Vite frontend, backend API, database, or MCP/CLI surface).

## Core Principles & Non-Negotiable Rules

- **UI / UX**: UI UX Pro Max + React best practices + 60fps web micro-interactions.
- **Warm Editorial Desk UI**: `#FAF8F5` canvas, `#1E293B` ink.
- **6 lazy workspaces** under `/studio-v2`.
- **< 150 KB gzipped** Vite initial bundle.
- **Ctrl+K** quick-jump; **J / K / A / E / R** keyboard triage; **X-Ray Grounding Lens**.
- **Throttled SSE <LiveAgentDock />**: <= 4 renders/sec + Cancel button.
- **Top 3-5 OPEN suggestion cards** with collapsed drawer.
- **Backend**: single-active DB (SQLite WAL locally outside Drive sync OR Neon Postgres via `NEON_DATABASE_URL`, never dual-write), `active_locks`, `409` lock collision, `423` human_locked protection, Drive-sync boot guard.
- **1-to-1 MCP / CLI parity**: every MCP capability must have an equivalent CLI command and vice versa.
- **Owner gates**: never auto-approve `step0_accept`, `step1_accept_toc`, `pilot_calibration`, `step5_signoff`.

## Step-by-Step Execution Workflow

1. Scaffold `/studio-v2` with 6 lazy workspaces.
2. Implement Warm Editorial Desk UI theme: `#FAF8F5` canvas, `#1E293B` ink.
3. Build React + Vite frontend: < 150 KB gzipped initial bundle.
4. Add Ctrl+K quick-jump and J/K/A/E/R keyboard triage.
5. Add X-Ray Grounding Lens component.
6. Build `<LiveAgentDock />` with throttled SSE (<= 4 renders/sec) + Cancel button.
7. Add top 3-5 OPEN suggestion cards with collapsed drawer.
8. Configure single-active DB: SQLite WAL locally (outside Drive sync) or Neon Postgres via `NEON_DATABASE_URL`; never dual-write.
9. Implement `active_locks`, `409` lock collision response, `423` human_locked protection.
10. Add Drive-sync boot guard (refuse to boot if Drive sync path detected as active DB).
11. Ensure 1-to-1 MCP / CLI parity for every capability.
12. Wire owner gate endpoints; never auto-approve.

## Concrete Anti-Patterns to Reject

- Dual-write to SQLite and Neon simultaneously.
- Storing active DB inside Google Drive sync path.
- Missing CLI equivalent for an MCP capability (or vice versa).
- Exceeding 150 KB gzipped Vite initial bundle.
- Missing `423` human_locked protection on owner-gate endpoints.
- Auto-approving any Owner gate.
- `<LiveAgentDock />` SSE exceeding 4 renders/sec without Cancel.

## Verification Checklist

- [ ] 6 lazy workspaces under `/studio-v2`
- [ ] UI theme: `#FAF8F5` canvas, `#1E293B` ink
- [ ] Vite initial bundle < 150 KB gzipped
- [ ] Ctrl+K quick-jump present
- [ ] J/K/A/E/R keyboard triage present
- [ ] X-Ray Grounding Lens present
- [ ] `<LiveAgentDock />` SSE <= 4 renders/sec + Cancel
- [ ] Top 3-5 OPEN suggestion cards with collapsed drawer
- [ ] Single-active DB (SQLite WAL or Neon Postgres, not both)
- [ ] `active_locks`, `409`, `423`, Drive-sync boot guard implemented
- [ ] MCP / CLI parity (1-to-1)
- [ ] Owner gates never auto-approved
