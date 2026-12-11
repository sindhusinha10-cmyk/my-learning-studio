# GSD Phase 04: End-to-End Master Flow (Book -> Annotated SVG Frames -> Animation Handoff -> Proactive Step Suggestions -> Agent MCP/Skills)

**Status:** LOCAL PLANNING - READY FOR REVIEW (Zero Drive Writes Until Approved)
**Zero-Dash Rule:** 0 `U+2013` (en-dash), 0 `U+2014` (em-dash). Plain ASCII `-` only.

---

## 1. End-to-End Lifecycle: From Raw Sources to Commercial Book & Animation Seed

```text
[Step 0: Sources & Profiles] -> [Step 1: Story Arc & Frozen TOC] -> [Step 2: Claims, CA & Orphans]
        |                                                                     |
        v                                                                     v
[Step 2.5: 2-Chapter Pilot Calibration -> style_fingerprint.json] -> [Step 3: Documentary + Visual Planner]
        |                                                                     |
        v                                                                     v
[Step 4: Annotated SVG Frames + Exam Infographics + Active Critics + 4D Repair + Paged.js Preflight]
        |
        +---> [Step 5A-D: Commercial book_digital.pdf + book_print.pdf + .exam_companion.pdf]
        |
        +---> [Step 5D Read-Only Export: story_seed.json (Beats + Claims + Annotated data-step SVGs)]
                    |
                    v
              [Future Separate Cartoon / Video Studio Webapp]
              (Consumes story_seed.json + semantic data-step="1,2,3" SVG layers directly)
```

---

## 2. Universal "Image-Inside-SVG" Annotated Frame Architecture

Every raster image (whether `REAL_ARCHIVAL` or disclosed `AI_GENERATED_IMAGINATION`) is wrapped inside a **Master Annotated SVG Frame** (`<svg viewBox="0 0 1200 720">`) rather than dropped as a bare `<img>` tag:
- **Layer 0 (`<clipPath id="safe-frame">` + `<image>`):** Cleanly frames the image and trims benign scan borders or permitted corner marks on owned/open-licensed assets (while `CRIT-COMM-LIC` + `CRIT-IMG-QUAL` strictly hard-reject copyrighted third-party stock/publisher watermarked images rather than cropping them illegally).
- **Layer 1 (`<g data-step="1" class="callout-pins">`):** Numbered visual pins (`1`, `2`, `3`) anchored directly on key parts of the scene so the reader sees *what is happening* inside the image.
- **Layer 2 (`<g data-step="2" class="callout-arrows">`):** Crisp vector arrows, zoom rings, or route lines connecting elements inside the image.
- **Layer 3 (`<g data-step="3" class="caption-overlays">`):** Vector-sharp explanation boxes, speech bubbles (`<= 15` words in comic mode), or timeline stamps (`>= 12px` text, searchable in `.twin.html`, zero AI spelling gibberish, editable in 2 seconds without regenerating artwork).
- **Layer 4 (`<g class="provenance-bar">`):** Non-removable attribution caption (`REAL_ARCHIVAL` license + creator + era year) OR mandatory AI disclosure (`"AI-Generated Illustration (Fictional visual reconstruction; not a real photograph)"`).
- **Animation Payoff:** Because Layers 1-3 carry semantic `data-step="1,2,3..."` attributes, the future Cartoon/Video Studio can animate the exact same SVG frame (Ken Burns pan -> pop Pin 1 -> draw Arrow 2 -> reveal Bubble 3) with zero redraw.

---

## 3. Proactive AI Suggestion Engine (Every Step Suggests How to Make the Book Better)

Every step emits both hard `gates[]` (PASS/FAIL) and non-blocking 1-click `suggestions[]` cards in the UI (never auto-applied without Owner click):

| Step | Concrete Proactive Suggestions Surfaced to Owner |
| --- | --- |
| **Step 0 (Sources)** | Suggests table-preserve mode on 2-column Economic Survey PDFs; suggests `linked_subjects` cross-links for new CA docs; flags duplicate Drive copies for SHA-256 resolution; suggests `book_profile.yaml` defaults. |
| **Step 1 (Story & TOC)** | Flags chapter bloat vs. stub imbalance (*"Split Ch 6 (38 subtopics) into 2 chapters?"*); suggests prerequisite bridge sections; recommends targeted `1E` gap-closure research briefs. |
| **Step 2 (Claims & CA)** | Clusters orphan claims into suggested new subtopics; flags conflicting figures across editions (*"2021 book 6.2% vs 2026 Survey 6.8% - mark 2026 primary?"*); recommends exact CA chapter bindings. |
| **Step 2.5 (Pilot)** | Recommends best-fit Style Packs per chapter archetype (e.g., History Connect + Power-Web for multi-actor wars; Veritasium Misconception-First for Monetary Policy; Comic Storyboard for citizen dilemmas). |
| **Step 3 & 4 (Story, Images & SVGs)** | Per-beat visual advisor: *"420-word causal stretch detected - pick 1: (A) 2-Layer India/MP SVG Map, (B) Annotated SVG Frame over Wikimedia archival sketch with 3 callout arrows, (C) 4-Panel Comic Strip, or (D) Cause-Effect Domino SVG."* Also suggests splitting dense Exam Companion SVGs into `Part 1 / Part 2` before text hits `9pt`. |
| **Step 5 (Release & Animation)** | Suggests print-vs-digital compression tweaks, flags top documentary scenes as `animation_ready: true` for `story_seed.json`, and queues `P15` Errata patches when new CA/rulings arrive. |

---

## 4. End-to-End Coding Agent Path: `.studio/` MCP + CLI + Modular Skills

Any coding agent (**Kilo, Aniket, Qoder, Researcher 2**, or CLI worker) can execute ANY task end-to-end through one deterministic path:

1. **Discover & Orient:** `get_mission_brief(mode="book" | "webapp")` (via `learning-studio-mcp` or `python -m studio_cli brief`) loads `.studio/NORTH-STAR.md`, active contracts (`api_v2_openapi.json`, `state_schema.json`, `ui_and_event_schema.json`), and ONLY the relevant modular skill:
   - `.studio/skills/book-craft.md` (documentary storytelling, 7 Style Packs, 100% fact-grounded Exam SVGs)
   - `.studio/skills/visual-svg-composer.md` (Image-Inside-SVG Annotated Frames, 2-Layer TopoJSON Maps, Auto-Split Infographics, Real-First `3D-Media`, `4A-Image-Clean`)
   - `.studio/skills/webapp-engineering.md` (FastAPI routers, `db_store`, SSE, 6-Workspace React/Tiptap/React Flow UI)
   - `.studio/skills/qa-and-judging.md` (6-layer + 7 in-between test suites, `step_critic`, `ai_judge`, `S-Transfer`, `P11`, `5B-Preflight`)
2. **Lock & Stream Live:** `claim_lock(resource_id, agent)` + `open_live_job(...)` lights up `<LiveAgentDock />` on Port `8089`.
3. **Execute Under Code-Enforced Hooks:** `pre_tool_use.py` blocks `U+2013`/`U+2014`, `.phase-*`, non-`<slug>` paths, `human_locked` overwrites, Owner-gate tampering, and secret leaks; `post_tool_use.py` emits heartbeats & SSE progress.
4. **Verify & Hand Off:** `run_gate_check(...)` writes atomic 3-report bundles (`implementation`, `testing`, `validation`), records `agent_handoffs`, releases locks, and pauses cleanly at manual Owner gates (`PENDING_M4_REVIEW`).
