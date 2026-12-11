# Command: pilot-chapter (.studio/commands/pilot-chapter.md)

Step 2.5 Pilot Calibration workflow for Kilo, Aniket, Qoder, Researcher 2, and all coding agents.

## Purpose
Produce and evaluate **one complete, bookstore-ready pilot chapter** inside `work/<slug>/pilot/` before scaling to full-book generation, enabling Owner `pilot_calibration` signoff and Judge Calibration.

## Execution Steps
1. Read `.studio/NORTH-STAR.md`, `.studio/skills/book-craft.md`, `.studio/skills/visual-svg-composer.md`, and `.studio/skills/qa-and-judging.md`.
2. Verify `step0_accept` and `step1_accept_toc` are signed by the Owner (`APPROVED`, `auto_signed: false`). If not signed, stop and notify the Owner.
3. Build the pilot chapter from its validated `TopicGoalCharter` using the selected Style Packs under `TEACHING-STANDARD-02.md` with 100% fact-grounded Exam SVGs (`>= 12px` / `9pt` at `96 DPI`) and zero banned `.phase-*` templates or `U+2013`/`U+2014` dashes.
4. Run `step_critic`, `ai_judge`, `S-Transfer`, `P11`, and `5B-Preflight` on the pilot chapter.
5. Generate both Digital PDF and Print PDF proofs plus a preview of read-only `story_seed.json`.
6. Submit `pilot_calibration` via `python3 tools/studio_cli.py request-owner-gate --subject <slug> --gate pilot_calibration` and pause until the Owner explicitly signs off and records calibration notes.
7. After Owner scoring, run **Judge Calibration** to align `step_critic` and `ai_judge` thresholds with the Owner's golden pilot scores before unlocking Step 3 batch drafting.
