name: visual-svg-composer
description: Compose clean, readable SVG diagrams and illustrations with a minimum 12px font floor

---

## Purpose
Author SVG visuals (diagrams, flowcharts, timelines, illustrations) that are legible at print size and consistent with the book design system.

## When to Use
- A chapter needs a diagram, flow, timeline, or concept illustration
- Converting a rough sketch into a clean SVG
- Fixing an unreadable or overflowing figure

## Checklist
- [ ] Choose viewBox with print aspect ratio; avoid fixed pixel width/height
- [ ] Font size floor: every text element >= 12px (no 8px captions)
- [ ] Use the design system colors/fonts, not ad hoc hex values
- [ ] Measure text: estimate width and ensure labels fit inside shapes
- [ ] Keep a clear visual hierarchy: title, labels, notes
- [ ] Arrowheads and connectors end exactly on shape edges
- [ ] Render and inspect at final print size, not zoomed in
- [ ] Accessibility: meaningful text, no text baked into paths
- [ ] Export clean SVG (no editor metadata, no hidden layers)

## Anti-Patterns
- 8-10px labels that vanish in print
- Long labels overflowing boxes
- Raster images pasted inside SVG for diagrams
- Inconsistent colors across figures in one book