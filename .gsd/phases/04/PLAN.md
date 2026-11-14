---
phase: 4
plan: 1
wave: 1
batch: Batch 4 (Chapters 18, 19, 20, 21, 22)
---

# Plan 4.1: Autonomous Production & Verification for Batch 4 (Chapters 18 to 22)

## Objective
Author and integrate production stations, programmatic SVG figures, and model answers for Batch 4 (Emergency, Centre-State Relations, Inter-State Relations, Local Government, and UTs/Tribal Areas), eliminating the figure deficits in Chapters 19 and 21, adding dedicated MP regional stations, and passing all repository gates.

## Context
- `.gsd/phases/04/RESEARCH.md`
- `polity/book/src/18-emergency.html`
- `polity/book/src/19-centre-state-relations.html`
- `polity/book/src/20-inter-state-relations.html`
- `polity/book/src/21-local-government.html`
- `polity/book/src/22-uts-scheduled-tribal-areas.html`
- `tools/figures_all.py`

## Tasks

<task type="auto">
  <name>Task 1: Production Refinement for Emergency & Centre-State Relations (Chapters 18 and 19)</name>
  <files>
    polity/book/src/18-emergency.html
    polity/book/src/19-centre-state-relations.html
    tools/figures_all.py
  </files>
  <action>
    1. In `polity/book/src/18-emergency.html`:
       - Expand Article 352 (National Emergency), Article 356 (President's Rule), and Article 360 (Financial Emergency).
       - Ingest S.R. Bommai (1994) 6-point guidelines and Article 358 vs 359 distinctions.
    2. In `polity/book/src/19-centre-state-relations.html`:
       - Dissect the Seventh Schedule (Union, State, Concurrent Lists), residuary powers under Article 248, and Finance Commission devolution under Article 280.
       - Add dedicated `<h2 id="mp">` station detailing Madhya Pradesh's share in central taxes and grants under Article 275.
       - Wire figure tokens `<!--FIG:ch19-seventh-schedule-matrix-->` and `<!--FIG:ch19-tax-distribution-sheet-->` to eliminate the Chapter 19 figure deficit (`!`).
    3. Verify zero dashes using `python tools/nodash.py book/src/18-emergency.html book/src/19-centre-state-relations.html`.
  </action>
  <verify>python tools/nodash.py book/src/18-emergency.html book/src/19-centre-state-relations.html</verify>
  <done>Chapters 18 and 19 enriched; Chapter 19 figure deficit eliminated; clean nodash.</done>
</task>

<task type="auto">
  <name>Task 2: Production Refinement for Inter-State & Local Government (Chapters 20 and 21)</name>
  <files>
    polity/book/src/20-inter-state-relations.html
    polity/book/src/21-local-government.html
    tools/figures_all.py
  </files>
  <action>
    1. In `polity/book/src/20-inter-state-relations.html`:
       - Detail Article 262 (River Water Disputes - NWDT Narmada Award 1979), Article 263 (Inter-State Council), and Central Zonal Council (Prayagraj).
       - Add dedicated `<h2 id="mp">` station for MP inter-state agreements.
    2. In `polity/book/src/21-local-government.html`:
       - Detail 73rd and 74th CAAs (Eleventh & Twelfth Schedules, Articles 243 to 243ZG).
       - Detail MP Pioneer Status: MP Panchayati Raj Adhiniyam 1993, first State to conduct elections in 1994, 50 percent reservation for women (2007), first State Election Commission (N.B. Lohani).
       - Wire figure tokens `<!--FIG:ch21-mp-panchayat-architecture-->` and `<!--FIG:ch21-73rd-vs-74th-matrix-->` to eliminate the Chapter 21 figure deficit (`!`).
    3. Verify zero dashes using `python tools/nodash.py book/src/20-inter-state-relations.html book/src/21-local-government.html`.
  </action>
  <verify>python tools/nodash.py book/src/20-inter-state-relations.html book/src/21-local-government.html</verify>
  <done>Chapters 20 and 21 enriched; Chapter 21 figure deficit eliminated; MP pioneer facts verified.</done>
</task>

<task type="auto">
  <name>Task 3: Production Refinement for UTs & Tribal Areas (Chapter 22)</name>
  <files>
    polity/book/src/22-uts-scheduled-tribal-areas.html
    tools/figures_all.py
  </files>
  <action>
    1. In `polity/book/src/22-uts-scheduled-tribal-areas.html`:
       - Detail Fifth Schedule (Article 244(1)) governance: Governor's exceptional powers and Tribes Advisory Council.
       - Detail PESA Act 1996 (Bhuria Committee) and the **Madhya Pradesh PESA Rules 2022** notified on 15 November 2022 at Shahdol.
       - Add dedicated `<h2 id="mp">` station mapping MP's 89 tribal blocks and Gram Sabha powers over minor forest produce and minerals.
    2. Wire figure tokens `<!--FIG:ch22-fifth-schedule-machinery-->` and `<!--FIG:ch22-mp-pesa-rules-2022-->` in `tools/figures_all.py`.
    3. Recompile with `python tools/build_book.py` and run `python tools/check_all.py`.
  </action>
  <verify>python tools/check_all.py</verify>
  <done>Chapter 22 updated and passing all 23 repository gates.</done>
</task>

## Success Criteria
- [ ] Chapter 19 and Chapter 21 figure deficits eliminated (no `!` in check_chapter.py).
- [ ] Dedicated Madhya Pradesh stations added to Chapters 19, 20, 21, and 22.
- [ ] All 23 gates in `python tools/check_all.py` remain GREEN.
- [ ] Zero dashes on all modified surfaces.
