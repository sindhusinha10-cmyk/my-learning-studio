# GSD Phase 00: Solution Approach, Stack Decisions & Team Ownership Matrix

**Spec Reference:** `.specify/specs/003-unified-fast-architecture-and-audit/` (Docs 01-12, Frozen)
**Status:** LOCAL PLANNING - READY FOR OWNER, RESEARCHER 2 & MAK REVIEW (Zero Drive Writes)
**Zero-Dash Rule:** 0 `U+2013` (en-dash), 0 `U+2014` (em-dash). Plain ASCII `-` only.

---

## 1. Core Architectural Philosophy

We are turning a 6,012-line single-threaded monolith (`server.py`) and 15+ siloed scripts into a **fast, calm, commercial-grade Universal Book Studio** without doing a risky big-bang rewrite:
1. **Strangler-Fig Migration:** Keep working legacy routes alive behind Port `8089` while extracting hot routers (`books`, `ingest`, `toc`, `jobs_sse`, `agent_coordination`) into async FastAPI first, then Steps 2-5.
2. **Single Source of Truth:** One active DB per environment (`runtime/factory.db` SQLite WAL strictly outside Google Drive sync, OR Neon Postgres when `NEON_DATABASE_URL` is set; explicit one-way push via `tools/db_snapshot_push.py`).
3. **5 Clean Runtime Modules (Zero Bloat):**
   - `db_store.py` + `tools/migrate_legacy_to_db.py` (Data, 6 coordination tables, `input_hash` caching, diffs)
   - `.studio/` + `tools/mcp/learning_studio_mcp.py` + `studio_cli.py` + `.studio/hooks/` (Vendor-neutral control plane for Kilo, Aniket, Qoder, Researcher 2)
   - `llm_runtime.py` (Context Budget Packer, JSON/HTML Auto-Healer, version stamping, RPM/TPM cooldown scheduler)
   - `pipeline_runner.py` + `routers/` (Steps `0A..5E` + `2.5` Pilot, PDF layout repair, cooperative Cancel, Zombie-Lock Reaper, SSE)
   - `quality_gate.py` (Single `run_gate_check()` running `step_critic`, `ai_question_registry`, `story_readiness`, `ai_judge`, `S-Transfer`, `P11`, and atomic 3-report bundles)

---

## 2. Independent 2026 Stack Evaluation & Locked Decisions (ADRs)

| Layer | Candidate Options | Locked Decision | Rationale |
| --- | --- | --- | --- |
| **Planning & Drift Control** | GitHub Spec-Kit + GSD + OpenSpec vs. BMAD-METHOD | **Spec-Kit + GSD + Lightweight OpenSpec Delta Specs (`.studio/changes/`)** | Locks master architecture via Spec-Kit 003, tracks execution via GSD `.planning/`, and handles daily brownfield tweaks without BMAD enterprise overhead. |
| **Backend API & DB** | FastAPI + SQLite WAL / Neon Postgres | **FastAPI (Async ASGI) + Single-Active `db_store.py`** | Sub-50ms reads, native SSE streaming (`Last-Event-ID`), and auto-generated `api_v2_openapi.json` for zero-drift route parity testing. |
| **Workflow & Typed AI** | LangGraph + Pydantic AI vs. Custom Runner | **Pydantic v2 / Pydantic AI inside substep nodes + Thin SQLite `pipeline_runner.py` in Phase 1 (Optional LangGraph adapter in Phase 2)** | Pydantic schemas immediately fix malformed JSON/Visual Spec outputs; keeping Phase 1 outer state machine directly on our existing SQLite `chapter_checkpoints` + `owner_gates` avoids heavy dependency drag while preserving exact `interrupt()`-style pause/resume. |
| **Commercial PDF Engine** | `Paged.js` (Headless Chromium) vs. `Typst` | **`Paged.js` Primary (Phase 3A) + Optional `Typst` Batch Compiler (Phase 3B)** | Our studio already generates `.twin.html`, `.exam_companion.html`, and inline SVGs; `Paged.js` gives 100% single-template CSS reuse with `@page :left/:right`, mirror gutters, and live TOC counters immediately, while `Typst` can be added later for ultra-fast 400-page PDF/A-UA offset print runs. |
| **SVG Maps & Infographics** | D3-geo + TopoJSON + ELKjs/Dagre vs. Freehand LLM | **D3-geo + TopoJSON (2-Layer Base Maps) + Deterministic Layout Compiler (ELKjs/Dagre/Python)** | 100% accurate India/MP/World borders, zero LLM coordinate drift, semantic `data-step` `<g>` layers, and auto-split `Part 1 / Part 2` exam infographics (`>= 9pt` print floor). |
| **Editorial Studio UI** | React + Vite + Tailwind + shadcn/ui + TanStack Query/Virtual + Tiptap + React Flow | **Adopted in Full (Phased)** | `< 150 KB` initial bundle via `React.lazy`; TanStack Virtual handles 4,000-node TOCs; Tiptap natively supports `human_locked` paragraph marks, yellow X-Ray highlights, and embedded SVGs; React Flow powers Step `4B` infographic node nudging. |

---

## 3. Four Signature UI Experiences (Built Into Workspaces 1-6)

1. **Editorial Desk Paper-First Theme:** Warm `#FAF8F5` paper canvas and `#1E293B` ink so proofing feels like reading a real book, with SSE logs tucked cleanly inside collapsible `<LiveAgentDock />`.
2. **Documentary Storyboard Filmstrip View (Workspace 5):** Zoom-out horizontal beat strip (`Hook -> SVG Map -> Courtroom Card -> Archival Photo -> Exam Infographic`) that exposes any 600-word wall of text in 3 seconds.
3. **X-Ray Grounding Lens Toggle (Workspace 5):** Softly highlights claim-verified sentences (click -> exact Step 0 source page), flags ungrounded sentences in yellow, and displays lock icons on `human_locked` Owner edits.
4. **Live Split-Proof View (Workspace 5/6):** Side-by-side editable `.twin.html` / `.exam_companion.html` on the left and live-paginated commercial PDF page on the right with red overflow/sub-9pt badges.

---

## 4. Zero-Collision Team Ownership Matrix (Parallel Git Worktrees)

| Lane | Owner | Owned Directories / Modules | Explicit Non-Overlap Rule |
| --- | --- | --- | --- |
| **Backend, DB, MCP & Runtime** | **Aniket** | `db/migrations/`, `step0/db_store.py`, `step0/routers/`, `tools/migrate_legacy_to_db.py`, `tools/mcp/`, `studio_cli.py`, `.studio/`, `llm_runtime.py`, `pipeline_runner.py` | Never directly edits `frontend/src/` components or Kilo's test fixture files without a handoff record. |
| **Tests, Critics & Editorial UI** | **Kilo** | `paper new nov/testing/`, `step1/story_builder.py`, `step1/story_readiness.py`, `step3/step_critic.py`, `ai_question_registry.py`, `ai_judge.py`, `frontend/src/` (6-Workspace Shell, Tiptap, `<LiveAgentDock />`) | Consumes `api_v2_openapi.json` & `studio_cli`; never mutates `db/migrations/` directly. |
| **Independent Quality & Transfer Audit** | **Researcher 2** | `work/researcher-2/` (Read-only audits, `JUDGE-CALIBRATION-BENCHMARK-01.md`, `S-Transfer` packs, post-build sample audits) | Strictly independent; never grades code/chapters it authored; zero Drive writes. |
| **Architecture Red-Team & Review** | **Mak** | Spec & plan review, edge-case red-teaming, commercial publishing standards | Reviews completed phase plans & vertical-slice outputs before scaling. |
