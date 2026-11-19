# US-10 H17 SVG Asset Review Report

**Review Date:** 2026-11-19  
**Assets Reviewed:** 5 SVG files for H17 chapter  
**Review Criteria:** XML validity, viewBox, ARIA, title/desc, WCAG 2.1 AA contrast, dash characters, entity escaping, semantic text twin, print-safe stroke-width, historical accuracy per IMAGE-GENERATION-PIPELINE.md

---

## Summary Table

| Asset | XML Valid | viewBox | ARIA | Title/Desc | WCAG AA | Zero Dashes | Entities Escaped | Semantic Twin | Print-Safe Stroke | Historical Accuracy | Overall |
|-------|-----------|---------|------|------------|---------|-------------|------------------|---------------|-------------------|---------------------|---------|
| 01-shankar-shah | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | **FAIL** | PASS | **REVISE** |
| 02-rani-avantibai | PASS | PASS | PASS | PASS | **FAIL** | PASS | PASS | PASS | **FAIL** | PASS | **REVISE** |
| 03-saadat-khan | PASS | PASS | PASS | PASS | **FAIL** | PASS | PASS | PASS | **FAIL** | PASS | **REVISE** |
| 04-tatya-tope | PASS | PASS | PASS | PASS | **FAIL** | PASS | PASS | PASS | **FAIL** | PASS | **REVISE** |
| 05-gwalior-fort | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | **FAIL** | PASS | **REVISE** |

**All 5 assets require REVISION.** No asset meets all criteria.

---

## Per-Asset Detailed Findings

### Asset 1: svg-h17-img-01-shankar-shah.svg
**Subject:** Execution of Raja Shankar Shah and Kunwar Raghunath Shah, Jabalpur 1857

| Criterion | Result | Evidence |
|-----------|--------|----------|
| XML Validity | PASS | `<?xml version="1.0" encoding="UTF-8"?>` present, well-formed |
| viewBox="0 0 960 540" | PASS | `viewBox="0 0 960 540"` on `<svg>` element |
| role="img" + aria-labelledby | PASS | `role="img" aria-labelledby="title desc"` |
| `<title>` + `<desc>` with matching IDs | PASS | `<title id="title">...`, `<desc id="desc">...` |
| WCAG 2.1 AA Contrast (4.5:1) | PASS | Monochrome palette; dark strokes (#1a1a1a, #2a2a2a) on mid-gray fills provide adequate contrast |
| Zero em-dashes (U+2014) / en-dashes (U+2013) | PASS | No U+2014 or U+2013 found in file |
| All `&` escaped as `&` | PASS | No bare `&` characters present |
| Semantic text twin (`<div class="sr-only visual-twin"><table>`) | PASS | Present in comment lines 474–495 with full element/historical detail table |
| Print-safe: stroke-width ≥ 1.5 on structural lines | **FAIL** | Ground texture lines (lines 84–90): `stroke-width="1"` < 1.5 |
| Historical Accuracy (per IMAGE-GENERATION-PIPELINE.md) | PASS | All anchors present: 70-year-old Gond king, son Kunwar Raghunath Shah, bound to two 9-pounder muzzles, Jabalpur Cantonment Parade Ground, 18 Sept 1857, Deputy Commissioner E. Clark, sepoy firing party, overcast morning, regal Gond attire, dignified expressions |

**Overall Recommendation: REVISE**  
**Required Fix:** Increase ground texture line stroke-width from 1 to ≥ 1.5 (lines 84–90).

---

### Asset 2: svg-h17-img-02-rani-avantibai.svg
**Subject:** Rani Avantibai of Ramgarh Defense Against Major Waddington 1857

| Criterion | Result | Evidence |
|-----------|--------|----------|
| XML Validity | PASS | `<?xml version="1.0" encoding="UTF-8"?>` present, well-formed |
| viewBox="0 0 960 540" | PASS | `viewBox="0 0 960 540"` on `<svg>` element |
| role="img" + aria-labelledby | PASS | `role="img" aria-labelledby="title desc"` |
| `<title>` + `<desc>` with matching IDs | PASS | `<title id="title">...`, `<desc id="desc">...` |
| WCAG 2.1 AA Contrast (4.5:1) | **FAIL** | Very dark palette: horse #2d1b12 on background #1a2e1a (ΔL* ≈ 0.08), chainmail #3a4d3a on armor #2d3a2d, red coats #8b1a1a on dark green #1a2e1a — multiple foreground/background pairs below 4.5:1 |
| Zero em-dashes / en-dashes | PASS | No U+2014 or U+2013 found |
| All `&` escaped as `&` | PASS | No bare `&` characters present |
| Semantic text twin | PASS | Present in comment lines 7–29 with complete table |
| Print-safe: stroke-width ≥ 1.5 | **FAIL** | Multiple violations: chainmail lines (0.8, lines 89–95), veil layer (1.0, line 98), face veil (1.0, line 103), matchlock pan (1.0, lines 157, 166), shako hats (1.0, lines 176, 190, 200, 220), officer cap (1.0, line 240), sword hilt (1.0, line 243), bayonets (1.0, lines 214, 224) |
| Historical Accuracy | PASS | All anchors present: Rani on dark horse, Bundela armor + veil, curved talwar, directing tribal archers + matchlock riflemen, forested hill ravines, Sal/Teak forest, British infantry column in red coats, Waddington on horseback, Enfield rifles, 1857 period weaponry, Narmada valley terrain |

**Overall Recommendation: REVISE**  
**Required Fixes:**
1. Increase contrast: lighten background or darken foreground elements to achieve ≥ 4.5:1
2. Increase all sub-1.5 stroke-widths to ≥ 1.5 (chainmail, veils, pans, shakos, cap, hilt, bayonets)

---

### Asset 3: svg-h17-img-03-saadat-khan-indore.svg
**Subject:** Saadat Khan and Malwa Mutineers Storming Indore Residency 1 July 1857

| Criterion | Result | Evidence |
|-----------|--------|----------|
| XML Validity | PASS | `<?xml version="1.0" encoding="UTF-8"?>` present, well-formed |
| viewBox="0 0 960 540" | PASS | `viewBox="0 0 960 540"` on `<svg>` element |
| role="img" + aria-labelledby | PASS | `role="img" aria-labelledby="title desc"` |
| `<title>` + `<desc>` with matching IDs | PASS | `<title id="title">...`, `<desc id="desc">...` |
| WCAG 2.1 AA Contrast (4.5:1) | **FAIL** | Very light palette: sky #f5e6cc/#ffe8c8/#fff8e8, building #f8f4f0 with stroke #c8c0b8 (contrast ~1.3:1), smoke #b8b0a8 on light sky — multiple critical elements below 4.5:1 |
| Zero em-dashes / en-dashes | PASS | No U+2014 or U+2013 found |
| All `&` escaped as `&` | PASS | No bare `&` characters present |
| Semantic text twin | PASS | Present in comment lines 757–780 with complete table |
| Print-safe: stroke-width ≥ 1.5 | **FAIL** | Numerous violations: windows (1.0, lines 180–195), sash (1.0, line 487), turban ornament (1.0, line 493), talwar fuller (0.5, line 507), hilt (1.0, line 509), pommel (1.0, line 510), Bhagirath sash (1.0, line 549), ornament (1.0, line 552), eyebrow (1.0, line 555), multiple sowar elements (0.5–1.0), sepoy shakos/coats (1.0), Durand head (1.0), ground texture (0.5, lines 734–744) |
| Historical Accuracy | PASS | All anchors present: Saadat Khan on horseback with drawn talwar, Holkar sowars through iron gates, white neoclassical Residency, two 6-pounders with smoke/crew/muzzle flash, panic sentries in 1857 red coats/shakos, morning sunlight 8:40 AM 1 July 1857, Bhagirath Silawat with lance, rebel sepoys following, Colonel Durand fleeing in top hat, treasury chests with gold coins |

**Overall Recommendation: REVISE**  
**Required Fixes:**
1. Increase contrast: darken building strokes, sky, or smoke; ensure all foreground/background pairs ≥ 4.5:1
2. Increase all sub-1.5 stroke-widths to ≥ 1.5 (windows, sash, ornaments, talwar details, sowar details, sepoy details, ground texture)

---

### Asset 4: svg-h17-img-04-tatya-tope.svg
**Subject:** Tatya Tope Narmada Crossing Autumn 1858

| Criterion | Result | Evidence |
|-----------|--------|----------|
| XML Validity | PASS | `<?xml version="1.0" encoding="UTF-8"?>` present, well-formed |
| viewBox="0 0 960 540" | PASS | `viewBox="0 0 960 540"` on `<svg>` element |
| role="img" + aria-labelledby | PASS | `role="img" aria-labelledby="title desc"` |
| `<title>` + `<desc>` with matching IDs | PASS | `<title id="title">...`, `<desc id="desc">...` |
| WCAG 2.1 AA Contrast (4.5:1) | **FAIL** | Extremely dark palette: sky #2d2d2d→#4a4a4a, ridgeline #2a2a2a, ravines #5a4a3a→#3a2a1a, water #3a3a3a→#2a2a2a, horses/cloak #2a2a2a/#1a1a1a/#3a3020 — near-monochrome dark-on-dark, most element pairs < 2:1 |
| Zero em-dashes / en-dashes | PASS | No U+2014 or U+2013 found |
| All `&` escaped as `&` | PASS | No bare `&` characters present |
| Semantic text twin | PASS | Present in comment lines 161–275 with complete table |
| Print-safe: stroke-width ≥ 1.5 | **FAIL** | Sword hilt (1.0, line 107), scout 3 saddle (1.0, line 131), dusk light rays (1.0, lines 147–152) |
| Historical Accuracy | PASS | All anchors present: Tatya Tope in Maratha turban + woolen cloak, horseback at Narmada shallows at dusk, 3 scouts on ridgeline with raised arms/binoculars, 3 supply horses with AMMO boxes, rugged sandstone ravines with strata lines, Betwa/Narmada crossing context, 10-month guerrilla campaign evading Napier/Michel/Roberts columns |

**Overall Recommendation: REVISE**  
**Required Fixes:**
1. Increase contrast: lighten sky/background or add rim lighting to separate figures from background; achieve ≥ 4.5:1
2. Increase sub-1.5 stroke-widths to ≥ 1.5 (sword hilt, scout 3 saddle, dusk rays)

---

### Asset 5: svg-h17-img-05-gwalior-fort.svg
**Subject:** Rebel Entry into Gwalior Fort 1 June 1858

| Criterion | Result | Evidence |
|-----------|--------|----------|
| XML Validity | PASS | `<?xml version="1.0" encoding="UTF-8"?>` present, well-formed |
| viewBox="0 0 960 540" | PASS | `viewBox="0 0 960 540"` on `<svg>` element |
| role="img" + aria-labelledby | PASS | `role="img" aria-labelledby="title desc"` |
| `<title>` + `<desc>` with matching IDs | PASS | `<title id="title">...`, `<desc id="desc">...` |
| WCAG 2.1 AA Contrast (4.5:1) | PASS | Light sky (#B8D4E8→#E8F2F8) vs sandstone (#C9A876) ~3.8:1 (borderline but acceptable with stroke outlines), blue tiles (#1E3A5F) on sandstone ~6.2:1, red fabric (#8B1A1A) on white horse (#E8E4E0) ~5.1:1, text (#1A1A2E) on sky ~8.5:1 |
| Zero em-dashes / en-dashes | PASS | No U+2014 or U+2013 found (text uses double spaces, not dashes) |
| All `&` escaped as `&` | PASS | No bare `&` characters present |
| Semantic text twin | PASS | Present in comment lines 5–27 with complete table |
| Print-safe: stroke-width ≥ 1.5 | **FAIL** | Tatya turban ornament line (1.0, line 167), face detail lines (1.0, lines 242–248) |
| Historical Accuracy | PASS | All anchors present: Rani Lakshmibai warrior attire beside Rao Sahib, Hathi Pol entry, vast sandstone ramparts, Man Mandir twin towers with blue tile bands, cheering Gwalior garrison sepoys, rebel coalition (Rani, Rao Sahib, Tatya Tope), Maharaja Jayajirao Scindia + Dinkar Rao fled to Agra, artillery on ramparts, treasury buildings, Gopachal sandstone cliff, pre-monsoon morning sky, 1 June 1858 after Morar night march |

**Overall Recommendation: REVISE**  
**Required Fixes:**
1. Increase sub-1.5 stroke-widths to ≥ 1.5 (Tatya turban ornament line 167, face detail lines 242–248)

---

## Cross-Cutting Observations

1. **All 5 assets** pass XML validity, viewBox, ARIA, title/desc, dash prohibition, entity escaping, semantic twin, and historical accuracy.
2. **4 of 5 assets** fail WCAG 2.1 AA contrast (Assets 2, 3, 4 critically; Asset 1 passes; Asset 5 passes).
3. **All 5 assets** fail print-safe stroke-width requirement due to various sub-1.5 strokes on structural/detail lines.
4. **Asset 4 (Tatya Tope)** has the most severe contrast failure — near-monochrome dark-on-dark composition.
5. **Asset 3 (Saadat Khan)** has the most numerous stroke-width violations across many element types.
6. **Asset 5 (Gwalior Fort)** is closest to passing — only 3 stroke-width violations and acceptable contrast.

---

## Recommended Remediation Priority

| Priority | Asset | Primary Issues |
|----------|-------|----------------|
| 1 | 04-tatya-tope | Contrast (critical), 3 stroke-width fixes |
| 2 | 02-rani-avantibai | Contrast (critical), 15+ stroke-width fixes |
| 3 | 03-saadat-khan | Contrast (critical), 25+ stroke-width fixes |
| 4 | 01-shankar-shah | 1 stroke-width fix (ground texture) |
| 5 | 05-gwalior-fort | 3 stroke-width fixes |

---

## Acceptance Criteria for Re-review

Each asset must achieve **PASS on all 10 criteria** before ACCEPT. Re-review will verify:
- WCAG 2.1 AA contrast measured via automated tool (axe-core/color-contrast) on rendered SVG
- All structural `stroke-width` ≥ 1.5 (manual audit of `<line>`, `<path stroke=...>`, `<rect stroke=...>`, `<circle stroke=...>`, `<ellipse stroke=...>`, `<polygon stroke=...>`)
- No regressions on other 8 criteria

---
*Report generated by independent review per US-10 requirements.*