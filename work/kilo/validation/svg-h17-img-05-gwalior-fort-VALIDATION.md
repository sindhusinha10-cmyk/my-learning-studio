# Validation Report: svg-h17-img-05-gwalior-fort.svg

## XML Structure: VALID
- Well-formed XML, parses without errors

## XML Declaration: PRESENT
- `<?xml version="1.0" encoding="UTF-8"?>`

## ViewBox: CORRECT (960x540)
- `viewBox="0 0 960 540"` matches required 16:9 aspect ratio

## Accessibility: PASS
- `role="img"` present on root `<svg>`
- `aria-labelledby="title desc"` present
- `<title id="title">Rebel Entry into Gwalior Fort 1 June 1858</title>` present
- `<desc id="desc">Rani Lakshmibai in warrior attire beside Rao Sahib entering Gwalior Fort Elephant Gate (Hathi Pol). Vast sandstone ramparts, Man Mandir palace towers, cheering local soldiers, rebel coalition led by Rani Lakshmibai of Jhansi, Rao Sahib, and Tatya Tope. 1 June 1858.</desc>` present

## WCAG 2.1 AA Contrast: PASS (Manual verification)
- Pale morning sky (#b8d4e8 to #e8f2f8) with warm sandstone tones (#c9a876 to #a0825a)
- Blue tile bands (#1e3a5f to #2e5a8a) on Man Mandir towers distinct against sandstone
- Red fabric (#8b1a1a) and saffron (#c46210) on figures high contrast
- Gold trim (#d4a843) visible on artillery
- Dark text labels at bottom (#1a1a2e) readable on sky

## Zero-Dash: PASS
- Em-dash (—) count: 0
- En-dash (–) count: 0

## Entity Escaping: PASS
- All ampersands properly escaped as `&` (0 unescaped instances found)

## Semantic Twin: PRESENT
- HTML table in comment block with class="sr-only visual-twin"
- Contains 13 rows covering all major visual elements with historical details

## Print Safety: PASS (with minor decorative exceptions)
- Structural lines (ramparts, palace towers, gate, main figures, horses) use stroke-width ≥ 1.5
- Decorative exceptions (stroke-width="1"): fine turban ornament lines, facial hair detail lines on figures
- These are fine decorative details on faces, acceptable for print

## Historical Accuracy: PASS
Matches IMAGE-GENERATION-PIPELINE.md H17-IMG-05 specification:
- ✅ Rani Lakshmibai in warrior attire beside Rao Sahib entering Elephant Gate (Hathi Pol)
- ✅ Vast sandstone ramparts dominating composition (35m high)
- ✅ Man Mandir palace towers with blue ceramic tile bands (2 towers shown)
- ✅ Massive arched Elephant Gate with elephant motif carvings
- ✅ Tatya Tope in woolen cloak behind lead riders
- ✅ Rebel cavalry (Maratha/Bundela horsemen) following through gate
- ✅ Cheering Gwalior garrison sepoys on ramparts
- ✅ Artillery on ramparts (captured British and Scindia guns)
- ✅ Treasury buildings visible within fort interior
- ✅ Sandstone cliff face of Gopachal hill below ramparts
- ✅ Pale pre-monsoon morning sky with scattered clouds
- ✅ 1 June 1858 dawn entry after night march from Morar
- ✅ Text labels identifying key figures and date

## File Size: 19,910 bytes