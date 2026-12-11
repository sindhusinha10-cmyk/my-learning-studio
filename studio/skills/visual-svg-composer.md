# Skill: visual-svg-composer (.studio/skills/visual-svg-composer.md)

Maintained for all Universal Book Studio coding agents (Kilo, Aniket, Qoder, Researcher 2, and background workers).

## Purpose
Define deterministic, print-safe, and legally safe visual composition rules for book illustrations, exam diagrams, spatial maps, and multi-layered media assets across Digital and Print PDFs.

## Lane 1: Deterministic SVGs (`>= 12px` / `9pt` at `96 DPI`)
- **Typography floor:** Every `<text>` and `<tspan>` element inside an inline or standalone SVG MUST be `>= 12px` (`9pt` at `96 DPI`). Smaller micro-labels are rejected by QA.
- **Explicit `viewBox` and print safety:** Always declare integer `viewBox="0 0 W H"`, `role="img"`, and `<title>` + `<desc>` for accessibility. Avoid CSS filters or blend modes that rasterize poorly in print PDFs.
- **Progressive `data-step` layers:** Group logical teaching stages in `<g data-step="1">`, `<g data-step="2">`, etc., so interactive digital readers, React previewers, and downstream video storyboards can reveal causal steps sequentially while print renders the complete final frame cleanly.
- **Zero overlap & monochrome survival:** Maintain generous padding around labels, verify bounding boxes programmatically, and ensure contrast distinguishes hierarchy via line weight, dash patterns, and shape even in grayscale print.
- **Zero forbidden dashes:** Never use `U+2013` or `U+2014` in SVG labels, titles, or descriptions; use plain ASCII `-` only.

## 2-Layer TopoJSON Maps
- Construct spatial and historical maps as a strict **2-Layer TopoJSON** stack:
  - **Layer 1 (Base Geography):** Deterministic TopoJSON geometry (coastlines, rivers, administrative boundaries, terrain contours) projected with an explicit, reproducible projection and scale bar.
  - **Layer 2 (Semantic Teaching Overlay):** Crisp vector pins, trade routes, battle vectors, migration arrows, and `>= 12px` callout labels tagged with `data-step` layers and grounded 100% in inspected chapter sources.
- Never freehand-draw inaccurate coastlines or state borders when TopoJSON geometry is available.

## Optional Image-Inside-SVG Overlays
- When combining archival photography, museum artifacts, or text-free comic artwork with vector annotations, embed the base image cleanly inside an SVG container (`<image href="..." preserveAspectRatio="xMidYMid slice" />`) and render all speech bubbles, leader lines, callouts, and labels as crisp SVG vector elements on top.
- Keep base artwork completely text-free so typography stays sharp at arbitrary print DPI and remains editable without regenerating the image.

## Real-First 3D-Media Waterfall & Commercial Media Safety
Follow the strict **Real-First** waterfall for every non-diagram visual slot:
1. **`REAL_ARCHIVAL`:** Public-domain, Creative Commons (license-verified), or officially cleared archival photographs, manuscripts, maps, and artifacts with full attribution metadata.
2. **`DATA_SVG`:** Deterministic Lane 1 vector diagrams, 2-Layer TopoJSON maps, charts, and timelines derived 100% from verified data.
3. **`AI_GENERATED_IMAGINATION`:** Used only when archival media does not exist or a conceptual/comic teaching frame is explicitly required. Must carry a mandatory disclosure badge (`Visual reconstruction` or `AI-assisted illustration`) and never fabricate historical evidence.

## Copyright & Logo Hygiene (Hard Block)
- **Never crop, blur, paint over, or mask third-party copyrighted stock watermarks or publisher logos.**
- If a candidate asset contains a stock watermark, newsroom bug, or third-party publisher logo, **reject and quarantine** the asset immediately and replace it via the Real-First waterfall.
