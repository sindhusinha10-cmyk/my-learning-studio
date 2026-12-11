# Command: verify-all (.studio/commands/verify-all.md)

End-to-end verification command for Kilo, Aniket, Qoder, Researcher 2, and all coding agents.

## Purpose
Run the complete deterministic guardrail, schema, QA, and preflight checks across the Universal Book Studio before any handoff, PR, or Owner gate request.

## Verification Checklist
1. **Guardrail Scan (`pre_tool_use.py`):**
   - Confirm `0` `U+2013` (en-dash) and `0` `U+2014` (em-dash) across all modified text, Markdown, YAML, JSON, HTML, SVG, and code files.
   - Confirm `0` banned `.phase-trigger`, `.phase-mech`, `.phase-mechanism`, `.phase-outcome`, `.phase-trap` tokens.
   - Confirm `0` writes to legacy global `runtime/step2/` or `runtime/step3/` paths and `0` leaked credentials or `.env` files.
   - Confirm `auto_signed: false` on all Owner gate records.
2. **Contract & Schema Validation:**
   - Validate all `.json` files parse cleanly and conform to `.studio/pedagogy/topic_goal_charter.schema.json`, `.studio/contracts/state_schema.json`, `.studio/contracts/ui_and_event_schema.json`, and `.studio/contracts/api_v2_openapi.json`.
3. **Book & Visual QA (when `mode="book"`):**
   - Execute the 6-layer QA suite and applicable 7 in-between step gates.
   - Run `step_critic`, `ai_judge`, `S-Transfer`, `P11`, and `5B-Preflight`.
   - Confirm SVG font floor `>= 12px` (`9pt` at `96 DPI`), `data-step` layers, Real-First waterfall compliance, and zero third-party copyrighted logos.
4. **Webapp QA (when `mode="webapp"`):**
   - Run FastAPI v2 router tests, SQLite WAL / single-DB checks, SSE `LiveAgentDock` stream tests, and verify React/Tiptap/React Flow initial gzipped JS bundle `< 150 KB`.
5. **Telemetry & Reporting:**
   - Emit a `qa.layer_completed` (or `qa.gate_blocked`) event via `.studio/hooks/post_tool_use.py`.
   - Remember: passing `verify-all` is informational (`PASS_INFO`) and NEVER substitutes for manual Owner gate approval.
