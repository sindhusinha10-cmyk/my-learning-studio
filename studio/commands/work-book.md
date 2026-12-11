# Command: work-book (.studio/commands/work-book.md)

Standard workflow for Kilo, Aniket, Qoder, Researcher 2, and all coding agents operating in `mode="book"`.

## Startup Protocol
1. Read `.studio/NORTH-STAR.md` in full.
2. Fetch the active mission brief via `python3 tools/studio_cli.py brief --mode book --subject <slug>` (or `learning-studio-mcp`).
3. Claim a resource lock before editing any chapter or charter artifact (`claim-lock --resource-id work/<slug>/<target> --agent <agent_id>`).
4. Load `.studio/skills/book-craft.md` and `.studio/skills/visual-svg-composer.md`.

## Execution Steps
1. **Charter First:** Validate `work/<slug>/charter.json` against `.studio/pedagogy/topic_goal_charter.schema.json`.
2. **Style Composition:** Select composable Style Packs from `.studio/pedagogy/styles/` to serve the charter; never force rigid beat or visual quotas.
3. **Strict Isolation & Human-Edit Safety:** Write strictly inside `work/<slug>/`. Never touch legacy global `runtime/step2/` or `runtime/step3/` paths, and never overwrite `human_locked: true` Owner edits.
4. **Visuals & Media Safety:** Use Lane 1 Deterministic SVGs (`>= 12px` / `9pt` at `96 DPI`, `data-step` layers), 2-Layer TopoJSON maps, and the Real-First waterfall (`REAL_ARCHIVAL` -> `DATA_SVG` -> `AI_GENERATED_IMAGINATION`). Reject and replace any asset with third-party copyrighted logos.
5. **Pre-Write & Post-Write Hooks:** Pass all writes through `.studio/hooks/pre_tool_use.py` (zero `U+2013`/`U+2014`, zero `.phase-*` tokens, zero secrets) and emit heartbeats via `.studio/hooks/post_tool_use.py`.
6. **Manual Owner Gates:** Queue `step0_accept`, `step1_accept_toc`, `pilot_calibration`, or `step5_signoff` as `PENDING_M4_REVIEW` (`auto_signed: false`) via `request-owner-gate`. Never self-approve.
7. **Handoff & Unlock:** Record a concise handoff via `record-handoff` and release all claimed locks.
