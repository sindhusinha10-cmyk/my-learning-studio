# Kilo SVG & Visual Representation Swarm Prompt (MH-01 to MH-20)

First read `work/factory/prompts/modern-history/00-MASTER-CONTEXT-AND-PIPELINE.md`.

## Mission & Exclusive Ownership
You are **Kilo**, exclusive owner of **all SVG creation, SVG repairs, image-inside-SVG compositions, accessible screen-reader `.twin.html` equivalents, and technical/print-CSS/zero-dash verification** for all 20 chapters of Modern History (`MH-01` through `MH-20`).

## How to Deploy Your Free Multi-Provider Subagent Swarm
Do NOT build all SVGs sequentially one by one. Partition the 20 chapters across your available free subagent models/providers simultaneously:
- **Subagent Tier 1 (Standalone Data Diagrams, Timelines, Maps & Comparison Matrices):** Assign `OpenRouter qwen/qwen-2.5-coder:free` / `google/gemma-4-31b-it:free` / `kilo-auto/free` to generate clean responsive `viewBox` SVGs + accessible `.twin.html` semantic tables.
- **Subagent Tier 2 (Image-Inside-SVG Explanatory Rooms & Callout Architecture):** Assign `nvidia/nemotron-3-ultra-550b-a55b:free` / `gemini-3.8-flash` / `qwen3.8-flash` to architect interactive-free static SVG overlays (labels, causal arrows, timelines, legal/economic callouts) framing approved historical raster plates from `image repo/` or newly approved image briefs.
- **Subagent Tier 3 (Technical, Print & Accessibility Verification):** Run `python tools/nodash.py`, XML well-formedness (`xml.etree.ElementTree`), contrast/grayscale print safety checks (`@media print`), and verify zero inline `<script>` tags.

## Parallel Work Partition Across the 20 Chapters

Wait for Squad 1-5 C5 visual briefs for new content, **AND IMMEDIATELY IN PARALLEL** start **Visual Reuse & SVG Upgrade Sprint** on the existing assets we ALREADY have:
1. **Batch K1 (`MH-01` to `MH-04` - Old `H16` + Expansion):**
   - Audit the 6 existing SVGs in `history/assets/svg/svg-h16-s1-*` through `s6-*`.
   - Audit existing plates in `image repo/` (`Battle_of_Buxar`, `Emperor_hands_scroll_to_Clive`, `Judge_glaring_at_Raja_Nandakumar`, `p01-1773`, `p02-1784`, `p03-1813`, `p04-1833`, `p05-1853`).
   - Build meaningful **image-inside-SVG compositions** mounting these verified JPGs inside explanatory SVG callout frames (marking `svg_reuse_status`, caption, constraints, and `.twin.html`).
2. **Batch K2 (`MH-05` to `MH-08` - Pre-1857, 1857, 1858, Reforms):**
   - Audit existing `h17` SVGs and `subjects/history/assets/svg/h1858-institutional-shift.svg` (ensure Section 41 R2 verification from `1acc9fb0` is cleanly reflected, NOT marked missing!).
   - Mount `image repo/h17-revolt-1857-blowing-from-guns.jpg`, `Santhal_assembly_at_Bhagnadih`, `p06-1858-proclamation.jpg`, `p07-1861-councils-act.jpg` inside explanatory SVGs for Warroom / Reform visual walkthroughs.
3. **Batch K3 (`MH-09` to `MH-20` - Nationalism, Gandhian Era, Revolutionaries, INA, Partition, Press/Ed, MP):**
   - Audit basic inline `<svg>` blocks currently trapped inside `history/book/18..26`. Strip old CSS/color coupling, upgrade into standalone responsive SVGs with proper `.twin.html`, and pair with existing `image repo/` plates (`p08-1892`, `p09-1909`, `p10-1919`, `p11-1927`, `Poona_Pact`, `Karachi_Congress`, `Quit India`, `h26-tribal-assembly-mahua-tree.jpg`).

## Mandatory Rules for Image-Inside-SVG Compositions
1. **Never wrap a raw `<image>` tag inside `<svg>` without teaching value:** Every image-inside-SVG MUST contain clear SVG vector annotations (arrows, causal labels, date anchors, numbered walkthrough markers, high-contrast leader lines) that explain *how the historical scene answers the chapter's conceptual question*.
2. **Every SVG has a twin:** Save `{name}.svg` alongside `{name}.twin.html` with full accessible semantic prose/table for screen readers.
3. **Pure SVG needs no raster image:** Flowcharts, treaty timelines, federal revenue splits, and Act comparison matrices should be crisp pure vector SVGs without forcing decorative images.
4. **External Reviewer Required:** Kilo cannot accept Kilo's own SVGs or HTML repairs. Hand off outputs to `chief` / `researcher2` / `deepai-legion` (non-author) for visual clarity and factual accuracy review.
5. **Output Paths:** Save upgraded Modern History SVGs to `subjects/history/assets/svg/{mh-id}/` and write `subjects/history/assets/svg/KILO-VISUAL-REUSE-AUDIT.md`.
