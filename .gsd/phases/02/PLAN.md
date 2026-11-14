---
phase: 2
plan: 1
wave: 1
batch: Batch 2 (Chapters 08, 09, 10, 11, 12)
---

# Plan 2.1: Autonomous Production & Verification for Batch 2 (Chapters 08 to 12)

## Objective
Author and integrate production stations, programmatic SVG figures, and model answers for Batch 2 (DPSP, Fundamental Duties, Amendment/Basic Structure, System of Government, and Union Executive), ensuring all factual criteria and zero-dash invariants pass.

## Context
- `.gsd/phases/02/RESEARCH.md`
- `polity/book/src/09-dpsp.html`
- `polity/book/src/10-amendment-basic-structure.html`
- `polity/book/src/11-system-of-government.html`
- `polity/book/src/12-union-executive.html`
- `tools/figures_all.py`

## Tasks

<task type="auto">
  <name>Task 1: Production Refinement for DPSP and Fundamental Duties (Chapters 08 and 09)</name>
  <files>
    polity/book/src/09-dpsp.html
    tools/figures_all.py
  </files>
  <action>
    1. In `polity/book/src/09-dpsp.html`:
       - Solidify the threefold DPSP classification (Socialist, Gandhian, Liberal-Intellectual).
       - Ensure the 5 November 2024 Supreme Court 9-judge bench ruling in *Property Owners Association v. State of Maharashtra* on Article 39(b) is fully integrated.
       - Expand Fundamental Duties station with Justice Verma Committee recommendations and 86th CAA 2002 11th duty.
    2. Wire figure tokens `<!--FIG:ch09-dpsp-classification-->` and `<!--FIG:ch09-verma-committee-->` in `tools/figures_all.py`.
    3. Verify zero dashes using `python tools/nodash.py book/src/09-dpsp.html`.
  </action>
  <verify>python tools/nodash.py book/src/09-dpsp.html</verify>
  <done>DPSP and Fundamental Duties stations enriched with 2024 SC ruling and clean nodash.</done>
</task>

<task type="auto">
  <name>Task 2: Production Refinement for Amendment and Basic Structure (Chapter 10)</name>
  <files>
    polity/book/src/10-amendment-basic-structure.html
    tools/figures_all.py
  </files>
  <action>
    1. In `polity/book/src/10-amendment-basic-structure.html`:
       - Dissect the Article 368 amendment procedures: Simple majority outside 368, Special majority under 368(2), and Special majority + 50% state ratification.
       - Track the judicial lineage: Shankari Prasad (1951), Sajjan Singh (1965), Golaknath (1967), 24th CAA (1971), Kesavananda (1973), Minerva Mills (1980), NJAC (2015).
       - Catalog the 20+ basic features recognized by the Supreme Court.
    2. Wire figure tokens `<!--FIG:ch10-basic-structure-elements-->` and `<!--FIG:ch10-amendment-fork-->` in `tools/figures_all.py`.
    3. Verify zero dashes using `python tools/nodash.py book/src/10-amendment-basic-structure.html`.
  </action>
  <verify>python tools/nodash.py book/src/10-amendment-basic-structure.html</verify>
  <done>Chapter 10 statutory procedures and basic structure elements fully articulated with zero dashes.</done>
</task>

<task type="auto">
  <name>Task 3: Production Refinement for System of Govt & Union Executive (Chapters 11 and 12)</name>
  <files>
    polity/book/src/11-system-of-government.html
    polity/book/src/12-union-executive.html
    tools/figures_all.py
  </files>
  <action>
    1. In `polity/book/src/11-system-of-government.html`:
       - Detail Westminster parliamentary executive vs US presidential model, collective responsibility under Article 75(3), and S.R. Bommai (1994) federalism ruling.
    2. In `polity/book/src/12-union-executive.html`:
       - Detail Presidential Electoral College value formulas (MLA and MP vote arithmetic).
       - Detail Article 61 impeachment procedure (14 days notice, 1/4th signature, 2/3rd total membership majority).
       - Contrast Article 72 Presidential clemency with Article 161 Governor clemency.
    3. Wire corresponding figure tokens in `tools/figures_all.py`.
    4. Recompile with `python tools/build_book.py` and run `python tools/check_all.py`.
  </action>
  <verify>python tools/check_all.py</verify>
  <done>Chapters 11 and 12 updated and verified across all 23 repository gates.</done>
</task>

## Success Criteria
- [ ] Batch 2 chapters (08 to 12) fully structured with deep statutory and judicial facts.
- [ ] Programmatic SVG figures wired and resolved cleanly in `build_book.py`.
- [ ] All 23 gates in `python tools/check_all.py` remain GREEN.
- [ ] Zero dashes on all modified surfaces.
