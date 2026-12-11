# Skill: qa-and-judging (.studio/skills/qa-and-judging.md)

Maintained for all Universal Book Studio coding agents (Kilo, Aniket, Qoder, Researcher 2, and background workers).

## Purpose
Enforce deterministic verification, pedagogical judging, and pre-release calibration across both book generation (`mode="book"`) and webapp engineering (`mode="webapp"`).

## Core Principle: Flag or Block, Never Approve
- Automated QA suites, `step_critic`, and `ai_judge` may **PASS (informational)**, **FLAG**, or **BLOCK**.
- They **NEVER** approve manual Owner gates (`step0_accept`, `step1_accept_toc`, `pilot_calibration`, `step5_signoff`). All Owner gates stay `PENDING_M4_REVIEW` with `auto_signed: false` until explicitly signed by the Owner.

## 6-Layer Core QA Architecture
1. **Layer 1 - Schema & Contract Validation:** JSON Schema validation for `TopicGoalCharter`, `state_schema.json`, `ui_and_event_schema.json`, OpenAPI contract, and per-`<slug>` isolation.
2. **Layer 2 - Hygiene & Guardrails:** Zero `U+2013` / `U+2014` dashes, zero banned `.phase-*` tokens, zero secret leaks, and `human_locked` integrity check.
3. **Layer 3 - Factual & Source Grounding:** 100% traceability of dates, statistics, quotes, and Exam SVG claims against inspected chapter sources; zero invented historical dialogue (`>= 99%` real in Modern History).
4. **Layer 4 - Visual & Media Safety:** SVG font floor `>= 12px` (`9pt` at `96 DPI`), `viewBox` and `data-step` checks, monochrome contrast check, Real-First waterfall audit, and zero cropped third-party copyrighted logos.
5. **Layer 5 - Print & Pagination Fidelity (`5B-Preflight`):** Verify `break-inside: avoid` on panels/SVGs/tables, bleed/margin bounds, embedded font integrity, zero orphan headings, and clean Digital + Print PDF output.
6. **Layer 6 - Webapp & Runtime Integration:** FastAPI v2 router tests, SQLite WAL / Neon single-DB invariant, React/Tiptap/React Flow bundle `< 150 KB` check, and SSE `LiveAgentDock` streaming tests.

## 7 In-Between Step Gates (Continuous Verification)
Run lightweight deterministic checks between every pipeline transition so defects never compound downstream:
1. **0->1 Charter-to-TOC Gate:** Every TOC unit maps to a valid `TopicGoalCharter` and chosen Style Packs.
2. **1->2 TOC-to-Research Gate:** Source dossier covers all charter claims without ungrounded gaps.
3. **2->2.5 Research-to-Pilot Gate:** Pilot chapter adheres to `TEACHING-STANDARD-02.md` before scaling.
4. **2.5->3 Pilot-to-Drafting Gate:** Owner `pilot_calibration` signed and calibration deltas applied.
5. **3->4 Draft-to-Visual/Layout Gate:** SVGs, TopoJSON maps, and media overlays pass Lane 1 and copyright checks.
6. **4->5 Layout-to-Proof Gate (`5B-Preflight`):** Full print/digital layout preflight passes with zero blockers.
7. **5->Export Signoff-to-Release Gate:** Owner `step5_signoff` verified before publishing PDFs and read-only `story_seed.json`.

## Specialized Evaluators & Audits
- **`step_critic`:** Fast per-step structural and pedagogical critic that checks charter alignment, causal clarity, banned templates, and pacing immediately after a step completes.
- **`ai_judge`:** Rubric-driven multi-axis judge scoring documentary engagement, factual fidelity, visual utility, and exam relevance; emits structured findings and quarantine tickets when thresholds fail.
- **`S-Transfer` (Student Transfer Audit):** Tests whether a reader can solve unseen exam application questions solely from the chapter's causal explanation and Exam SVGs without rote memorization.
- **`P11` (Pedagogical Pillar 11 Check):** Verifies active misconception resolution, cognitive-load discipline, and absence of hollow filler or rigid beat quotas.
- **`5B-Preflight`:** Pre-press PDF and HTML proof check verifying margins, pagination, SVG rasterization, font embedding, link integrity, and print legibility.
- **Judge Calibration:** Periodically benchmark `step_critic` and `ai_judge` against Owner-scored golden pilot chapters (Step 2.5) to measure inter-rater agreement, detect rubric drift, and tune thresholds before full-book batch runs.
