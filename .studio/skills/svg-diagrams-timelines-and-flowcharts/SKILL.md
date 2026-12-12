---
name: svg-diagrams-timelines-and-flowcharts
description: Compile deterministic SVG diagrams - timelines, comparisons, flowcharts, decision trees, power webs, domino chains, architecture diagrams - with print-safe invariants.
cluster: C
version: 1.0.0
triggers: SVG diagram, timeline, flowchart, decision tree, before/after diff, power web, domino chain, architecture diagram
applies_to: step4-visuals, step3-diagrams
---

# SVG Diagrams Timelines and Flowcharts

## 1. Purpose & When to Load

Load when creating any deterministic SVG diagram or infographic. For maps use `svg-maps-and-geospatial-storytelling`; for data charts use charts-math-and-data-visualization.

Load examples:
- Building a chronological timeline of historical events
- Creating a before/after comparison diagram
- Drawing a flowchart for a decision process
- Designing an architecture/system diagram
- Creating a power web showing influence networks
- Building a cause-effect domino chain
- Making a side-by-side pros/cons matrix

Skip examples:
- Creating geospatial maps with base layers
- Plotting data charts with axes and series
- Making comic strips or illustrated storyboards
- Producing mathematical formula renderings
- Generating random or data-driven visualizations

## Core Principles & Non-Negotiable Rules

- **Lane 1 deterministic compiler only**: no randomness, no external fetches, no runtime data.
- **Supported types**: timeline (chronological/parallel), comparison (before/after diff, side-by-side matrix, pros/cons), flowchart, decision tree, power web, cause-effect domino chain, architecture/system diagram.
- **Print font floor**: >= 12px (9pt at 96 DPI) for every text element.
- **Crisp stroke hierarchy**: primary (2px), secondary (1px), hairline (0.5px) - consistent widths throughout.
- **Matte editorial palette harmony**; no harsh pure white (#FFFFFF) or black (#000000) fills.
- **Zero text overlap**; measure bounding boxes before placing labels.
- **Strict XSS sanitization**: no `<script>`, no `foreignObject`, no event handlers (`onclick`, `onmouseover`, etc.).
- **Semantic `<g data-step="1,2,3...">` layers** so the SVG animates cleanly later.
- **100% fact-grounded**: every node and label traceable to a source reference.
- **Grid-based layout**: all nodes snap to 8px grid for alignment.
- **Arrowheads**: consistent style (filled triangle, 8px length) across diagram.
- **Connection routing**: orthogonal (Manhattan) for flowcharts, curved for timelines.
- **Color semantics**: one hue per semantic category; max 6 hues per diagram.
- **Export metadata**: embed source references and creation date in SVG comments.
- **Node padding**: minimum 8px inside shape boundaries.
- **Label offset**: minimum 4px from node edge or connector.
- **Timeline markers**: consistent diamond shape, 10px size, on baseline.
- **Comparison columns**: equal width, aligned baselines, shared headers.

## Step-by-Step Execution Workflow

1. Pick the diagram type from the approved list.
2. List the nodes and edges from verified facts first; no decorative elements.
3. Lay out on an 8px grid; compute bounding boxes for text and shapes.
4. Draw with consistent stroke hierarchy and matte palette.
5. Wrap logical steps in `<g data-step="n">` layers for animation.
6. Set every text element to >= 12px and check for overlap using bounding boxes.
7. Sanitize: remove script, foreignObject, event handlers.
8. Render and visually inspect; fix collisions.
9. Verify each label against its source reference.
10. Add SVG metadata comments with sources and date.
11. Test at target resolution (print 300 DPI, screen 96 DPI).
12. Archive source data and layout JSON for future edits.
13. Validate color palette against 6-hue maximum.
14. Check all nodes have source reference IDs.
15. Verify data-step sequence is logical and gap-free.

## Concrete Anti-Patterns to Reject

- Random or externally fetched elements in the diagram.
- Text below 12px (9pt at 96 DPI).
- Overlapping labels or nodes.
- `<script>`, `foreignObject`, or event handlers present.
- Missing data-step layers in animated output.
- Decorative filler not grounded in facts.
- Mixing unrelated diagram types in one figure.
- Harsh #FFFFFF or #000000 color blocks.
- Inconsistent stroke widths for same hierarchy level.
- Non-orthogonal routing in flowcharts.
- More than 6 semantic hues in one diagram.
- Nodes not snapped to 8px grid.
- Arrowhead styles mixed within one diagram.
- Source references missing for any node or edge.
- Text labels rotated (keep horizontal for legibility).
- Node padding less than 8px inside boundaries.
- Label offset less than 4px from node or connector.
- Timeline markers inconsistent shape or size.
- Comparison columns unequal width or misaligned.
- Data-step sequence with gaps or duplicates.
- No source reference for any visual element.

## Verification Checklist

- [ ] Type is an approved Lane 1 type
- [ ] All content fact-grounded with source references
- [ ] All text >= 12px
- [ ] No text overlap (bounding boxes checked)
- [ ] Stroke hierarchy consistent (primary/secondary/hairline)
- [ ] Matte palette used (no pure white/black fills)
- [ ] XSS sanitized (no script/foreignObject/handlers)
- [ ] `<g data-step>` layers present for animation
- [ ] Rendered and visually inspected at target resolution
- [ ] Nodes snapped to 8px grid
- [ ] Arrowheads consistent style and size
- [ ] Routing appropriate (orthogonal/curved)
- [ ] Max 6 semantic hues used
- [ ] SVG metadata includes sources and date
- [ ] Source data and layout JSON archived
- [ ] Node padding >= 8px
- [ ] Label offset >= 4px
- [ ] Timeline markers consistent
- [ ] Comparison columns equal and aligned
- [ ] Data-step sequence logical and gap-free
