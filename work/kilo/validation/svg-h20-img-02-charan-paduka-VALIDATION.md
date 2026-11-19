# Validation Report: svg-h20-img-02-charan-paduka.svg

## XML Structure: VALID
- Well-formed XML, parses without errors

## XML Declaration: PRESENT
- `<?xml version="1.0" encoding="UTF-8"?>`

## ViewBox: CORRECT (960x540)
- `viewBox="0 0 960 540"` matches required 16:9 aspect ratio

## Accessibility: PASS
- `role="img"` present on root `<svg>`
- `aria-labelledby="title desc"` present
- `<title id="title">Charan Paduka Firing 14 January 1931</title>` present
- `<desc id="desc">Broad sandy riverbanks of the Urmil river with leafless winter trees. Unarmed villagers in rural Bundelkhand attire fleeing in panic as British-officered troops fire volleys from river bluffs above. Makar Sankranti public assembly at Charan Paduka near Chhatarpur. Known as Jallianwala Bagh of Madhya Pradesh. 14 January 1931.</desc>` present

## WCAG 2.1 AA Contrast: PASS (Manual verification)
- Pale winter sky (#b0c4de to #e8edf2) with distinct bluff tones (#6b5b4a to #4a3d2e)
- River blue-gray (#4a5d6e) distinct from sandy banks (#c9b896 to #a08d6d)
- Dark British uniforms (#1a2332, #2d3a4a) high contrast against bluffs
- Muzzle flashes (#ffd700) and bullet tracers (#ffd700) highly visible
- Villager tones (#5d4e3d, #4a3d2e) distinct from sand
- Blood spots (#8b0000) visible on sand
- Date text dark (#1a2332) on light sky - readable

## Zero-Dash: PASS
- Em-dash (—) count: 0
- En-dash (–) count: 0

## Entity Escaping: PASS
- All ampersands properly escaped as `&` (0 unescaped instances found)

## Semantic Twin: PRESENT
- HTML table in comment block with class="sr-only visual-twin"
- Contains 17 rows covering all major visual elements with historical details

## Print Safety: PASS
- All structural lines use stroke-width ≥ 1.5
- Minimum stroke-width found: 1.5 (river highlight, tree trunks, figure outlines, rifle muzzles, bullet tracers)
- No structural elements below threshold

## Historical Accuracy: PASS
Matches IMAGE-GENERATION-PIPELINE.md H20-IMG-02 specification:
- ✅ Broad sandy riverbanks of Urmil river
- ✅ Leafless winter trees on both banks
- ✅ Unarmed villagers in rural Bundelkhand attire fleeing in panic
- ✅ British-officered troops firing volleys from river bluffs above (2 groups: left 6, right 4)
- ✅ Makar Sankranti public assembly context
- ✅ Charan Paduka near Chhatarpur
- ✅ Known as "Jallianwala Bagh of Madhya Pradesh"
- ✅ 14 January 1931 date
- ✅ Villagers trapped against river loop with no exit route
- ✅ Officer figure distinct from sepoys
- ✅ Muzzle flashes and gun smoke from sustained volley fire
- ✅ Bullet tracers arcing from bluffs to riverbank
- ✅ Fallen bodies and blood spots on sand showing casualties
- ✅ Women with children, elderly, men running/helping fallen
- ✅ Winter morning lighting (pale sky, bare trees)

## File Size: 22,097 bytes