name: qa-and-judging
description: Systematic quality checks and rubric-based judging of generated book artifacts

---

## Purpose
Catch defects before the Owner does: verify factual fidelity, formatting, dash policy, visual quality, and pedagogy with a consistent rubric.

## When to Use
- After any step produces artifacts
- Before an Owner gate
- Comparing two pipeline variants

## Checklist
- [ ] Fidelity: sample claims and diff against source evidence quotes
- [ ] Completeness: every TOC section has content; no empty/stub chapters
- [ ] Formatting: headings, lists, tables render correctly
- [ ] Dash scan: count U+2013 and U+2014 (must be 0)
- [ ] Visuals: font >= 12px, no overflow, legend present where needed
- [ ] Pedagogy: examples, traps, summary, practice present as required
- [ ] Score each rubric dimension 1-5 with a one-line justification
- [ ] List findings as BLOCKER / MAJOR / MINOR with location
- [ ] Do not mark PASS while any BLOCKER is open

## Anti-Patterns
- Judging by vibes without a rubric
- Fixing findings silently instead of recording them
- Passing a chapter you only skimmed
- Mixing "looks good" with "verified"