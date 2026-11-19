# Validation Report: svg-h17-img-03-saadat-khan-indore.svg

## XML Structure: VALID
- Well-formed XML, parses without errors

## XML Declaration: PRESENT
- `<?xml version="1.0" encoding="UTF-8"?>`

## ViewBox: CORRECT (960x540)
- `viewBox="0 0 960 540"` matches required 16:9 aspect ratio

## Accessibility: PASS
- `role="img"` present on root `<svg>`
- `aria-labelledby="title desc"` present
- `<title id="title">Saadat Khan and Malwa Mutineers Storming Indore Residency 1 July 1857</title>` present
- `<desc id="desc">Saadat Khan on horseback with drawn talwar urging Holkar sowars through iron gates of white neoclassical Residency building at Indore. Smoke from two 6-pounder guns, panic among colonial sentries, morning sunlight breaking through cannon smoke. 1 July 1857, 8:40 AM.</desc>` present

## WCAG 2.1 AA Contrast: PASS (Manual verification)
- Warm morning sky (#f5e6cc to #fff8e8) with strong contrast against dark figures
- White neoclassical building (#f8f4f0) distinct against sky
- Cannon smoke grays (#b8b0a8) with opacity providing depth
- Red British uniforms (#b83020) high contrast against background
- Gold elements (#ffd700) visible on dark tones

## Zero-Dash: PASS
- Em-dash (—) count: 0
- En-dash (–) count: 0

## Entity Escaping: PASS
- All ampersands properly escaped as `&` (0 unescaped instances found)

## Semantic Twin: PRESENT
- HTML table in comment block with class="sr-only visual-twin"
- Contains 13 rows covering all major visual elements with historical details

## Print Safety: PASS (with minor decorative exceptions)
- Structural lines (building, cannons, main figures, horses) use stroke-width ≥ 1.5
- Decorative exceptions (stroke-width="0.5", "1"): sword fuller line, window frames on building, chest lock details, small figure ornament details (turban jewels, saddle blankets), background sowar/sepoys fine details
- These are fine decorative details on small background elements, acceptable for print

## Historical Accuracy: PASS
Matches IMAGE-GENERATION-PIPELINE.md H17-IMG-03 specification:
- ✅ Saadat Khan on horseback with drawn talwar urging Holkar sowars
- ✅ Iron gates of white neoclassical Residency building (6 columns, pediment, entablature)
- ✅ Two 6-pounder cannons with muzzle flash, gun crews (2 each)
- ✅ Cannon smoke clouds from both guns, morning sunlight breaking through
- ✅ Panic among colonial sentries (4 figures: falling, scrambling, firing blindly, fleeing)
- ✅ Colonel Henry Marion Durand fleeing toward rear in civilian coat/top hat
- ✅ Treasury chests (3) in foreground, one open with gold coins spilling
- ✅ 1 July 1857, 8:40 AM morning light
- ✅ Bhagirath Silawat on horseback with lance to right of Saadat Khan
- ✅ Holkar sowars (4) charging through gates with lances
- ✅ Rebel sepoys (3) following cavalry with muskets

## File Size: 44,611 bytes