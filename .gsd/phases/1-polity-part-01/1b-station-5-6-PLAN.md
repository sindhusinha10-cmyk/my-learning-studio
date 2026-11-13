---
phase: 1
plan: 2b
wave: 3
gap_closure: false
---

# Plan 1.2b: Chapter 01B Station 5-6 Production, SpecKit & GSD Activation

## Objective

Compile Stations 5 and 6 (The Parliamentary Embryo 1853 & Model Answer Cards) into `subjects/polity/02-production/_temp/01b-station-5-6.html`, enable the SpecKit (Topic SpecKit + AC-1 to AC-8 acceptance contract) and GSD (Get Shit Done) workflow for this chapter, and record the verification results.

## Context

Load these files for context:
- `.gsd/SPEC.md`  -  the StudyForge Sovereign Book Factory
- `.gsd/GSD-STYLE.md`  -  GSD style conventions (imperative voice, XML tags, atomic commits)
- `.gsd/STATE.md`  -  current project state
- `subjects/polity/speckit/SPEC-01B-S5S6.md`  -  this station's Topic SpecKit (created by the /speckit)
- `subjects/polity/02-production/_temp/01b-station-5-6.html`  -  the compiled station artifact

## Tasks

<task type="auto">
  <name>Create Topic SpecKit for Station 5-6</name>
  <files>
    subjects/polity/speckit/SPEC-01B-S5S6.md
  </files>
  <action>
    Create the Topic SpecKit with the six mandatory sections (metadata, 4/5 pillars, statutory register, two-tier visual scaffolding, examination blueprint, binary acceptance criteria) following `book/audit/TOPIC-SPECKIT-AND-ACCEPTANCE-CONTRACT-FRAMEWORK-01.md`.
    </action>
  <verify>
    python tools/verify_topic_acceptance.py --file subjects/polity/02-production/_temp/01b-station-5-6.html
    </verify>
    <done>
      SpecKit file written; gatekeeper exits 0 with ALL 6 ACCEPTANCE CRITERIA PASSED.
    </done>
</task>

<task type="auto">
  <name>Compile and verify Station 5-6 HTML deliverable</name>
  <files>
    subjects/polity/02-production/_temp/01b-station-5-6.html
  </files>
  <action>
    The deliverable contains:
    1. Station 5  -  4-Stage Centralization Ladder & Parliamentary Embryo Stepper SVG (viewBox 0 0 1400 650), text twin, 45-second sketch.
    2. Station 6  -  model answer cards (3/5/11 markers) and mini revision bank.
    3. Master One-Page Revision Card with Mega Comparison Matrix.
    </action>
  <verify>
    python tools/nodash.py subjects/polity/02-production/_temp/01b-station-5-6.html
    </verify>
    <done>
      nodash.py exits 0 (zero em-dashes and en-dashes); all 6 AC criteria PASS.
    </done>
</task>

<task type="auto">
  <name>Record results in GSD state and roadmap</name>
  <files>
    .gsd/STATE.md
    .gsd/ROADMAP.md
  </files>
  <action>
    Update STATE.md: mark Plan 1.2b Station 5-6 as complete with verification results and commit record.
    Update ROADMAP.md: Plan 1.2 marked DONE (Stations 5-6 compiled), Plan 1.3 still active.
    </action>
  <verify>
    grep -c "1b-station-5-6" .gsd/STATE.md
    </verify>
    <done>
      STATE.md records the completion and the acceptance results with the commit sha.
    </done>
</task>

## Must-Haves

- [x] Topic SpecKit `SPEC-01B-S5S6.md` created with 6 sections + AC-1 to AC-8
- [x] Acceptance gatekeeper `python tools/verify_topic_acceptance.py` → ALL 6 PASSED
- [x] `python tools/nodash.py` → zero em-dashes and en-dashes
- [x] GSD plan `1b-station-5-6-PLAN.md` written with `<verify>` blocks
- [x] `.gsd/STATE.md` updated with the completion record

## Success Criteria

- [x] All tasks verified passing
- [x] Must-haves confirmed
- [x] No regressions in tests
