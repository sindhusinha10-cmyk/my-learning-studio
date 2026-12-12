name: map-choropleth-builder
description: Build accurate maps and choropleth data maps as print-ready SVG

---

## Purpose
Create geographic visuals: location maps, regional maps, and choropleth (color-by-value) maps that are accurate, legible, and honest with data.

## When to Use
- Chapter needs a map of a region, river system, or distribution
- Showing data by district/state (choropleth)
- Exam-prep geography visuals

## Checklist
- [ ] Use a realistic projection appropriate to the area (not a stretched box)
- [ ] Source boundary geometry; simplify only with care so shapes stay recognizable
- [ ] Choropleth: classify values (quantile or natural breaks), don't use raw linear binning blindly
- [ ] Sequential palette for magnitude; diverging palette only for +/- data
- [ ] Legend with breaks, units, and data year
- [ ] Label the largest/most important regions; avoid label collisions
- [ ] All text >= 12px; contrast-check text on fill colors
- [ ] Cite data source in caption
- [ ] Verify a couple of extreme values against the raw data

## Anti-Patterns
- Rainbow palettes for magnitude
- Missing legend or data year
- Distorting boundaries to fit the frame
- Hiding zero / no-data regions without a visible note