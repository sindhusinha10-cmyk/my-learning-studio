---
phase: 5
plan: 1
wave: 1
batch: Batch 5 (Chapters 23, 24, 25, 26, 27, 28)
---

# Plan 5.1: Autonomous Production & Verification for Batch 5 (Chapters 23 to 28)

## Objective
Author and integrate production stations, programmatic SVG figures, and model answers for Batch 5 (Constitutional Bodies, Non-Constitutional Bodies, Regulatory Bodies, Elections/RPA, Administration/Governance, and Exam Laboratories), eliminating all remaining figure deficits (`!`) and missing MP stations across the entire book, and ensuring all 23 repository gates remain green.

## Context
- `.gsd/phases/05/RESEARCH.md`
- `polity/book/src/23-constitutional-bodies.html`
- `polity/book/src/24-non-constitutional-bodies.html`
- `polity/book/src/25-regulatory-quasi-judicial.html`
- `polity/book/src/26-elections-rpa.html`
- `polity/book/src/27-administration-governance.html`
- `polity/book/src/28a-prelims-how-and-method.html`
- `polity/book/src/29c-mains-models.html`
- `tools/figures_all.py`

## Tasks

<task type="auto">
  <name>Task 1: Production Refinement for Constitutional & Statutory Bodies (Chapters 23 and 24)</name>
  <files>
    polity/book/src/23-constitutional-bodies.html
    polity/book/src/24-non-constitutional-bodies.html
    tools/figures_all.py
  </files>
  <action>
    1. In `polity/book/src/23-constitutional-bodies.html`:
       - Document MPPSC Indore (Section 118(3) States Reorganisation Act 1956, first Chairman D.V. Rege).
       - Detail CAG audit flow to Public Accounts Committee (Articles 148 to 151).
    2. In `polity/book/src/24-non-constitutional-bodies.html`:
       - Detail NHRC 6-member selection panel, CVC Act 2003, and CIC under RTI 2005.
       - Add dedicated `<h2 id="mp">` station detailing MP SHRC Bhopal (1995) and MP Lokayukta Act 1981 (Justice P.V. Dixit).
       - Wire figure tokens `<!--FIG:ch24-nhrc-selection-panel-->` and `<!--FIG:ch24-mp-lokayukta-architecture-->` to eliminate the Chapter 24 figure deficit (`!`).
    3. Verify zero dashes using `python tools/nodash.py book/src/23-constitutional-bodies.html book/src/24-non-constitutional-bodies.html`.
  </action>
  <verify>python tools/nodash.py book/src/23-constitutional-bodies.html book/src/24-non-constitutional-bodies.html</verify>
  <done>Chapters 23 and 24 enriched; Chapter 24 figure deficit eliminated; clean nodash.</done>
</task>

<task type="auto">
  <name>Task 2: Production Refinement for Regulators & Elections (Chapters 25 and 26)</name>
  <files>
    polity/book/src/25-regulatory-quasi-judicial.html
    polity/book/src/26-elections-rpa.html
    tools/figures_all.py
  </files>
  <action>
    1. In `polity/book/src/25-regulatory-quasi-judicial.html`:
       - Detail NGT Central Zonal Bench at Bhopal, CCI, and MP RERA.
       - Wire figure tokens `<!--FIG:ch25-ngt-zonal-benches-map-->` and `<!--FIG:ch25-quasi-judicial-powers-matrix-->` to eliminate the Chapter 25 figure deficit (`!`).
    2. In `polity/book/src/26-elections-rpa.html`:
       - Dissect RPA 1950 vs 1951, Section 8(4) disqualification (Lily Thomas 2013), and Tenth Schedule Anti-Defection jurisprudence (Kihoto Hollohan 1992).
       - Add dedicated `<h2 id="mp">` station detailing MP State Election Commission (first in India, 1 Feb 1994, N.B. Lohani).
       - Wire figure tokens `<!--FIG:ch26-rpa-1950-vs-1951-matrix-->` and `<!--FIG:ch26-anti-defection-filter-->` to eliminate the Chapter 26 figure deficit (`!`).
    3. Verify zero dashes using `python tools/nodash.py book/src/25-regulatory-quasi-judicial.html book/src/26-elections-rpa.html`.
  </action>
  <verify>python tools/nodash.py book/src/25-regulatory-quasi-judicial.html book/src/26-elections-rpa.html</verify>
  <done>Chapters 25 and 26 enriched; Chapter 25 and 26 figure deficits eliminated; clean nodash.</done>
</task>

<task type="auto">
  <name>Task 3: Production Refinement for Administration & Exam Labs (Chapters 27 and 28)</name>
  <files>
    polity/book/src/27-administration-governance.html
    polity/book/src/28a-prelims-how-and-method.html
    polity/book/src/29c-mains-models.html
    tools/figures_all.py
  </files>
  <action>
    1. In `polity/book/src/27-administration-governance.html`:
       - Detail Article 311 safeguards and CAT tribunals under Article 323A.
       - Add dedicated `<h2 id="mp">` station on the **Madhya Pradesh Lok Sewa Guarantee Adhiniyam 2010** (first in the world, UN Award 2012).
       - Wire figure tokens `<!--FIG:ch27-art311-safeguards-fork-->` and `<!--FIG:ch27-mp-lok-sewa-guarantee-flow-->` to eliminate the Chapter 27 figure deficit (`!`).
    2. In Chapter 28 / 29 exam laboratories:
       - Wire scoring blueprints `<!--FIG:ch28-3marker-blueprint-->` and `<!--FIG:ch28-11marker-architecture-->` to eliminate the Chapter 28 figure deficit (`!`).
    3. Compile the complete book with `python tools/build_book.py`.
    4. Run `python tools/check_chapter.py` and verify all figure deficits are resolved across all 29 chapters.
    5. Run `python tools/check_all.py` to ensure all 23 repository gates remain GREEN.
  </action>
  <verify>python tools/check_all.py</verify>
  <done>Chapters 27 and 28 enriched; all figure deficits eliminated; all 23 gates GREEN.</done>
</task>

## Success Criteria
- [ ] All remaining figure deficits in Chapters 24, 25, 26, 27, and 28 eliminated.
- [ ] Dedicated Madhya Pradesh stations added to Chapters 24, 25, 26, and 27.
- [ ] All 23 gates in `python tools/check_all.py` remain GREEN.
- [ ] Zero dashes on all modified surfaces.
