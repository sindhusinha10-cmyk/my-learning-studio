# Phase 10 Plan Audit & 4 Upgrades

1. **Image Slots + 20-Prompt Batch Packager (Flow AI / Antigravity / Gemini):**
   - Assemble the full book with all **SVGs** + explicit **Image Slots** (caption, accessible text, placement).
   - Add a UI **Image Prompt Packager** that chunks any N image slots into **batches of 20** detailed prompts (camera angle, people, setting, exclusions, print treatment per `AGENTS.md` Section 3.2) — e.g. 100 images = 5 batches of 20 ready to paste into **Flow AI** or dispatch to **Antigravity / DeepAI Gemini**.
2. **Cross-Book + Web Fact-Completeness Validator:**
   - Validate each sub-topic against **all 25 books** in `OurData` AND **official/trusted web sources** (dated current affairs, statutes, MP facts) to catch missing facts before Step 3/4 closes.
3. **Teaching-Style Critic & Auto-Improver Loop:**
   - Score every chapter against `work/factory/manuals/teaching-style/` (conceptual clarity, causal depth, zero length bias) and loop improvements until it passes.
4. **Between-Step Test & Validation Reports (Allure / `pytest-html` + `Paged.js` / `WeasyPrint`):**
   - Emit JUnit XML / Allure-compatible results between every step (`0 -> 1 -> 2 -> 3 -> 4 -> 5`) and showcase them in the webapp.
   - Recommended free open-source book-production tools: **Allure / `pytest-html`** (test reports), **`Paged.js` / `WeasyPrint`** (A4 print PDF proofs from static HTML), and **Playwright** (SVG/layout regression).
