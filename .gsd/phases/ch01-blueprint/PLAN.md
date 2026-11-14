---
phase: ch01-blueprint
plan: 1
wave: 1
---

# Plan ch01-blueprint.1: Canonical Hierarchy, Navigation Engine & Full Chapter 1 Blueprint

## Objective
Fix the navigation and improper subtopic structure in the Blueprint Studio, and complete the comprehensive, canonical blueprint for Chapter 01 (Historical Background) across all 4 levels (Chapter, Topic, Subtopic, Sub-Atomic Atom) with 3-way pedagogical options, SVG blueprints, 45-second exam sketches, and model answers.

## Context
- `subjects/polity/blueprint-studio.html`
- `subjects/polity/hierarchical_catalog.py`
- `polity/blueprints/01-historical-background-antigravity.md`
- `polity/prompts/01-historical-background.md`
- `subjects/polity/app.py`

## Tasks

<task type="auto">
  <name>1. Re-architect Chapter 1 Hierarchy & Fix Studio Navigation</name>
  <files>subjects/polity/blueprint-studio.html, subjects/polity/hierarchical_catalog.py</files>
  <action>
    - Replace the erroneous medieval history entries ("Topic 1: Mughal Backdrop 1400-1600", "Mansabdari & Zabt") with the canonical Indian Polity Chapter 1 structure.
    - Establish a standardized 4-tier hierarchy:
      * Level 1: Chapter 01 (Historical Background 1600-1947)
      * Level 2: 4 Major Topics (Topic 1: Mercantile Prelude 1600-1772; Topic 2: Company Rule 1773-1858; Topic 3: Crown Rule 1858-1947; Topic 4: 1950 Constitutional Survival Register)
      * Level 3: 18 Canonical Statutory Subtopics (1600 Charter to 1947 Independence Act)
      * Level 4: Granular Sub-Atomic Atoms with 4 pillars, 3 options, SVGs, sketches, and answers.
    - Synchronize the 4 level tabs ("1. Chapter Plan", "2. Topic Plan", "3. Subtopic Plan", "4. Sub-Atomic Live Page") so each tab displays its respective view and syncs with the left sidebar.
    - Ensure zero em-dashes and en-dashes across all files.
  </action>
  <verify>python -c "import subjects.polity.hierarchical_catalog; print('Catalog syntax valid')"</verify>
  <done>Chapter 1 taxonomy is canonically grounded in Indian Polity and navigation across all 4 tiers is fully interactive.</done>
</task>

<task type="auto">
  <name>2. Author Exhaustive Chapter 1 Blueprint Data & Master File</name>
  <files>subjects/polity/hierarchical_catalog.py, polity/blueprints/01-historical-background-master-blueprint.md</files>
  <action>
    - Populate all 18 subtopics and atoms with rich, non-boilerplate content:
      * 4 Pillars: Trigger, Mechanism, Outcome, Exam Trap.
      * 3-Way Pedagogical Options (e.g. Option A: Stepper, Option B: Matrix, Option C: Flowchart).
      * SVG Diagram Specification (viewBox, carrier type, node labels).
      * 45-Second Exam Hall Ballpoint Sketch (step-by-step for answer writing).
      * 16:9 Historical Scene Plate Prompt (period accurate, zero raster text).
      * 3/5/11-Marker Model Answers grounded in CAD, Bare Act, Laxmikanth, and D.D. Basu.
    - Write the complete master blueprint document to polity/blueprints/01-historical-background-master-blueprint.md.
  </action>
  <verify>python tools/nodash.py</verify>
  <done>Full Chapter 1 blueprint is completely authored without dummy placeholders and strictly zero-dash compliant.</done>
</task>

<task type="auto">
  <name>3. Live Integration & Quality Gate Validation</name>
  <files>subjects/polity/app.py, tools/test_http_endpoints.py</files>
  <action>
    - Ensure FastAPI endpoints (/blueprint, /api/blueprints, /api/blueprints/01) serve the updated canonical data.
    - Run python tools/nodash.py to ensure zero dashes.
    - Run python tools/check_all.py to ensure all 23 gates remain GREEN.
  </action>
  <verify>python tools/check_all.py</verify>
  <done>All 23 gates GREEN and live studio serves the updated Chapter 1 blueprint seamlessly.</done>
</task>

## Success Criteria
- [ ] Chapter 1 starts with the canonical constitutional timeline rather than medieval history.
- [ ] Studio UI allows seamless navigation across Chapter, Topic, Subtopic, and Atom levels.
- [ ] Every subtopic provides 3 distinct pedagogical representation options.
- [ ] All 23 quality verification gates remain GREEN.
- [ ] Strict Zero-Dash invariant verified (0 em-dashes, 0 en-dashes).
