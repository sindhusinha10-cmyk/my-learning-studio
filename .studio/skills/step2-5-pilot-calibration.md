name: step2-5-pilot-calibration
description: Calibrate on one pilot chapter before scaling the full book pipeline

---

## Purpose
Run the full pipeline on one representative chapter (the pilot), measure quality against rubrics, and lock settings before processing the rest of the book.

## When to Use
- After Step 2 claims are ready, before Step 3 full run
- Whenever pipeline prompts/settings change materially
- After an Owner feedback round

## Checklist
- [ ] Owner selects 1 pilot chapter (representative difficulty, not the easiest)
- [ ] Run Steps 2-3 on pilot only, producing pilot artifacts
- [ ] Score against rubric: factual fidelity, pedagogy, clarity, visual quality, dash compliance
- [ ] Compare scores across alternative prompt/settings variants (A/B)
- [ ] Record winner + rationale in `pilot-calibration.json`
- [ ] Owner gate `pilot_calibration` remains PENDING_M4_REVIEW with auto_signed: false until signed
- [ ] Only after sign-off, apply locked settings to full-book run

## Anti-Patterns
- Calibrating on a trivially easy chapter
- Changing settings mid-book run
- Auto-signing the pilot gate
- Skipping A/B and locking the first attempt