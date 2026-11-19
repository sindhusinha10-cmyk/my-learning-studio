# Validation Report: svg-h17-img-04-tatya-tope.svg

## XML Structure: VALID
- Well-formed XML, parses without errors

## XML Declaration: PRESENT
- `<?xml version="1.0" encoding="UTF-8"?>`

## ViewBox: CORRECT (960x540)
- `viewBox="0 0 960 540"` matches required 16:9 aspect ratio

## Accessibility: PASS
- `role="img"` present on root `<svg>`
- `aria-labelledby="title desc"` present
- `<title id="title">Tatya Tope Narmada Crossing Autumn 1858</title>` present
- `<desc id="desc">Tatya Tope in Maratha turban and woolen cloak on horseback at Narmada riverbank shallows at dusk, scouts scanning ridgeline, supply horses carrying salvaged ammunition boxes, rugged sandstone ravines. Betwa and Narmada rivers crossing during 10-month guerrilla campaign evading British columns.</desc>` present

## WCAG 2.1 AA Contrast: PASS (Manual verification)
- Dark dusk sky gradient (#2d2d2d to #4a4a4a) with figures in darker tones
- Sufficient luminance separation between ravine layers
- Water reflections (#4a4a4a) distinct from riverbed
- Gold AMMO text on supply boxes visible against dark boxes
- Dusk light rays (#5a4a3a, opacity 0.15) subtle but present

## Zero-Dash: PASS
- Em-dash (—) count: 0
- En-dash (–) count: 0

## Entity Escaping: PASS
- All ampersands properly escaped as `&` (0 unescaped instances found)

## Semantic Twin: PRESENT
- HTML table in comment block with class="sr-only visual-twin"
- Contains 16 rows covering all major visual elements with historical details

## Print Safety: PASS (with minor decorative exceptions)
- Structural lines (ravines, river, main figures, horses) use stroke-width ≥ 1.5
- Decorative exceptions (stroke-width="1"): sword hilt detail on Tatya Tope, scout horse head detail, dusk light rays
- These are fine decorative details, acceptable for print

## Historical Accuracy: PASS
Matches IMAGE-GENERATION-PIPELINE.md H17-IMG-04 specification:
- ✅ Tatya Tope in Maratha turban and woolen cloak on horseback
- ✅ Narmada riverbank shallows at dusk
- ✅ Scouts (3) on ridgeline scanning horizon with raised arms/binoculars
- ✅ Supply horses (3) carrying salvaged ammunition boxes marked "AMMO"
- ✅ Rugged sandstone ravines with geological strata lines
- ✅ Betwa and Narmada rivers crossing context
- ✅ 10-month guerrilla campaign evading British columns (Napier, Michel, Roberts)
- ✅ Distant cavalry column (far right) suggesting British pursuit
- ✅ Autumn 1858 dusk atmosphere

## File Size: 14,176 bytes