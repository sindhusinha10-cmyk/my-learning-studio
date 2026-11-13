---
phase: 1
plan: 0
wave: 1
gap_closure: true
---

# Plan 1.0: Chapter 01B Syllabus Gap Closure & Statutory Realignment

## Objective
Remediate all five coverage blockers identified by the `/plan-checker` audit (`.gsd/milestones/plan-checker-report.md`) across Chapter 01B (Company Rule 1765 to 1853). Ensure 100% textbook alignment with Laxmikanth 8e, D.D. Basu, Spectrum Modern India, and Ghatna Chakra 2026. Ingest Bengal Regulation I of 1793, Charter Act 1793 override clauses, disambiguate Section 87 (1833) from 1853 Open Competition, integrate early tribal administration origins, and transcribe the 12-question practice bank.

## Context
Load these files for context:
- .gsd/milestones/plan-checker-report.md
- .gsd/milestones/gap-closure-plan.md
- subjects/polity/00-source-vault/keymap-01b.md
- subjects/polity/04-research/PART-1-COMPANY-RULE-PRACTICE-BANK.md
- subjects/polity/blueprint-studio.html

## Tasks

<task type="auto">
  <name>Ingest Bengal Regulation I of 1793 and Statutory Override into Keymap</name>
  <files>
    subjects/polity/00-source-vault/keymap-01b.md
  </files>
  <action>
    Add atomic facts F-01B-064 through F-01B-070 covering:
    1. Bengal Regulation I of 1793: Permanent Settlement, zamindars as absolute proprietors, 10/11th to EIC and 1/11th to Zamindar, Sunset Law.
    2. Cornwallis Code: Separation of revenue collection from judicial administration.
    3. Charter Act 1793 (33 Geo. III, c. 52): Governor-General override over Bombay and Madras Governors when present; Board of Control salaries charged to Indian revenues.
    4. Tribal and Excluded tracts: Origin of Non-Regulation administration (precursor to 5th & 6th Schedules).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-01b.md
  </verify>
  <done>
    keymap-01b.md contains 70 cataloged facts and passes nodash check.
  </done>
</task>

<task type="auto">
  <name>Ingest Researcher 12-Question Practice Bank & Confidence Map</name>
  <files>
    subjects/polity/04-research/PART-1-COMPANY-RULE-PRACTICE-BANK.md
  </files>
  <action>
    Author the definitive practice bank containing:
    1. 4 Three-Markers (Diwani 1765, Act of Settlement 1781, Board of Control, Saint Helena Act 1833) with strict 15-20 word counts.
    2. 4 Five-Markers (1773 Central Administration, 1784 Double Government, 1813 Commercial & Educational Policy, 1853 Law-Making Machinery) with strict 50-60 word counts.
    3. 4 Eleven-Markers (Parliamentary Control 1773 to 1853, 1833 Centralization Zenith, 1774-1781 Council vs Supreme Court conflict, 1793 Permanent Settlement state-building) with 200 word counts.
    4. Provide confidence ratings (Tier A statutory / Tier B documentary).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/04-research/PART-1-COMPANY-RULE-PRACTICE-BANK.md
  </verify>
  <done>
    PART-1-COMPANY-RULE-PRACTICE-BANK.md exists, clean of dashes, with all 12 model answers.
  </done>
</task>

<task type="auto">
  <name>Deploy Dynamic Option A, B, C Visual Renderers in Blueprint Studio</name>
  <files>
    subjects/polity/blueprint-studio.html
  </files>
  <action>
    Integrate dynamic live visual previews for each option card:
    1. Option A: Full responsive HTML comparison matrix / table component.
    2. Option B: High-fidelity inline SVG diagram (Swimlane, Storyboard, or Stepper).
    3. Option C: Alternative visual geometry SVG (Radial network, Organogram, or Concentric circles).
    Ensure live preview instantly switches on click for all 01B and 01C atoms.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/blueprint-studio.html
  </verify>
  <done>
    blueprint-studio.html renders live visual previews on port 8092 with HTTP 200 and zero dashes.
  </done>
</task>
