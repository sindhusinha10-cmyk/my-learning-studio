---
name: comics-and-visual-storytelling
description: Create comics and visual stories in SVG or image modes with series-universe continuity, comic truth guardrails, and clean pacing.
cluster: B
version: 1.0.0
triggers: comic strip, storyboard, graphic panel, speech bubble, character sheet, series world bible, visual narrative
applies_to: comic-creation, visual-storytelling, series-management
---

# Comics and Visual Storytelling

Trigger: loading this skill when a task involves creating a comic, illustrated storyboard, or any visual narrative, or when managing a series universe. Skip for plain text chapters.

Load examples:
- Creating a comic strip with speech bubbles and panel layout
- Building a storyboard for an illustrated book chapter
- Setting up a new series with world bible and character sheets
- Producing technical comics linked to real code repos
- Designing character model sheets for consistent art
- Planning multi-page graphic novel sequences

Skip examples:
- Writing prose chapters without visual elements
- Creating data charts or math diagrams
- Generating standalone SVG diagrams without narrative flow
- Making single illustrations without panel structure
- Producing technical documentation without story framing

## Core Principles & Non-Negotiable Rules

- **Two modes**: Story via SVG (vector comic strips, annotated panels, diagrams-as-stories) and Story via Images (consistent illustrated or archival storyboards). Pick one per project.
- **Series universe**: `series/<series_slug>/` must hold world_bible.md, character sheets, and visual_style_sheet.yaml.
- **Technical comic worlds** (e.g. Ancient-India-Modernized) link to real code repos under `shared_inputs/code_repos/` (e.g. SGK-Tech).
- **Researcher 2's 5 comic truth guardrails**:
  1. Never invent historical or factual claims for drama.
  2. Clearly label fictional framing vs verified facts.
  3. Keep period details accurate or explicitly stylized.
  4. Attribute real people and events correctly.
  5. Flag any dramatized scene as such.
- Speech bubbles are vector text kept outside raster art, at most 15 words each.
- Clear panel reading order (left-to-right, top-to-bottom) and emotional beat pacing.
- Footer invariant: zero U+2013 or U+2014; ASCII hyphen only.
- Character visual consistency: same proportions, colors, and distinguishing marks across all panels.
- Panel aspect ratios: standard 16:9 or 4:3 for screen, 3:2 for print; do not mix in one story.
- Background detail level: consistent per scene type (establishing shot detailed, close-up minimal).
- Gutter spacing: minimum 4px between panels, 8px between rows for visual separation.
- Sound effects: vector text integrated into art, not separate bubbles; max 2 per panel.
- Thought bubbles: distinct cloud style from speech; max 10 words.
- Caption boxes: rectangular, top or bottom of panel, max 20 words.
- Color palette per series: max 8 hues defined in visual_style_sheet.yaml.
- Panel count: maximum 6 panels per page spread for readability.

## Step-by-Step Execution Workflow

1. Choose mode: SVG or Images.
2. Read or create the series world_bible.md, character sheets, visual_style_sheet.yaml.
3. Link any technical world to its code repo under `shared_inputs/code_repos/`.
4. Write the panel script: beat, image description, bubble text (max 15 words), emotional tone.
5. Sketch the panel layout with clear reading order (number panels 1, 2, 3...).
6. Produce each panel in the chosen mode with consistent characters and style.
7. Keep all speech-bubble text as vector overlays, never baked into raster art.
8. Apply the 5 truth guardrails and label any fictional framing explicitly.
9. Review pacing: alternate action, dialogue, and breathing panels.
10. Verify character consistency across all panels using reference sheets.
11. Check panel flow: no jumps, clear transitions, max 6 panels per page spread.
12. Sanitize SVG output: remove scripts, foreignObject, event handlers if in SVG mode.
13. Render final pages and inspect at target resolution.
14. Archive panel sources and scripts in series folder for future edits.
15. Export panel scripts as JSON for localization and accessibility.

## Concrete Anti-Patterns to Reject

- Inventing history or facts for drama without labeling as fiction.
- Baking speech bubbles into AI raster art instead of vector overlays.
- Inconsistent character appearance across panels (height, colors, features).
- Ambiguous reading order (unclear panel sequence).
- Bubbles over 15 words each.
- Missing or stale world_bible.md for an active series.
- Technical comics not linked to their code repo.
- Flat pacing with no emotional rhythm (all action or all dialogue).
- Any en-dash (U+2013) or em-dash (U+2014) in text.
- Mixing panel aspect ratios within one story.
- Decorative panels that add no story beats.
- Speech bubbles overlapping critical art elements.
- Unattributed real-world references in technical comics.
- Hard-to-read fonts or text below 12px equivalent.
- Panel transitions that confuse time or space continuity.
- More than 8 hues in series color palette.
- Gutter spacing less than 4px or inconsistent.
- Sound effects as separate bubble elements.
- Caption boxes exceeding 20 words.
- Missing panel numbers in reading order.

## Verification Checklist

- [ ] Mode chosen (SVG or Images)
- [ ] Series world_bible.md, character sheets, style sheet updated
- [ ] Technical world linked to code repo
- [ ] Panel script complete with max 15-word bubbles
- [ ] Reading order clear (panels numbered)
- [ ] Characters consistent across all panels
- [ ] Bubbles are vector, not raster
- [ ] 5 truth guardrails applied, fictional framing labeled
- [ ] Pacing reviewed (action, dialogue, breathing balance)
- [ ] Zero banned dashes
- [ ] Panel aspect ratios consistent
- [ ] Panel count per spread <= 6
- [ ] SVG sanitized if SVG mode
- [ ] Sources archived in series folder
- [ ] Color palette <= 8 hues from style sheet
- [ ] Gutter spacing >= 4px consistent
- [ ] Sound effects integrated, max 2 per panel
- [ ] Thought bubbles distinct style, max 10 words
- [ ] Caption boxes max 20 words
- [ ] Panel scripts exported as JSON
- [ ] Thumbnail contact sheet generated
