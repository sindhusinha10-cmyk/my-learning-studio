name: step3-book-craft
description: Write the actual book prose - chapters, pedagogy, examples - from calibrated claims

---

## Purpose
Produce the final book text: clear prose, worked examples, pedagogy tuned to target exams, built strictly from the claims ledger.

## When to Use
- After pilot calibration is signed
- Rewriting a chapter after QA findings
- Owner requests style or depth changes

## Checklist
- [ ] Every factual statement traces to a claim id (no new facts from memory)
- [ ] Follow the pedagogy mode for the target exam (see mppsc-upsc-pedagogy)
- [ ] Include: intro, concepts, worked examples, common traps, summary, practice
- [ ] Plain ASCII only: zero U+2013, zero U+2014 (use `-`)
- [ ] Keep section lengths within contract limits
- [ ] Mark Owner-locked edits `human_locked: true` and never overwrite them
- [ ] Self-check each chapter: claim coverage, readability, no dangling references

## Anti-Patterns
- Adding facts not present in the claims ledger
- Copying source text verbatim without transformation
- Overwriting human-locked paragraphs
- Bloating chapters past contract limits