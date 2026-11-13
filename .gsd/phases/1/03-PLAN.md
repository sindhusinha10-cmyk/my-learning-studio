---
phase: 1
plan: 3
wave: 3
gap_closure: false
---

# Plan 1.3: Chapter 01C Production Assembly & Phase 1 Validation

## Objective
Compile Chapter 01C (Crown Rule and Transfer of Power 1858 to 1947) into standalone production HTML, verify all inline SVGs, and complete the Phase 1 Tri-Party Forensic Sign-off across the entire Constitutional History Trilogy (01A, 01B, 01C).

## Context
Load these files for context:
- .gsd/SPEC.md
- subjects/polity/01-blueprints/part-01/ch-01c/00-chapter-01c-master-blueprint.md
- subjects/polity/01-blueprints/part-01/ch-01c/atoms/

## Tasks

<task type="auto">
  <name>Compile Chapter 01C Production HTML</name>
  <files>
    subjects/polity/02-production/01c-crown-rule.html
  </files>
  <action>
    Compile Chapter 01C from locked blueprints:
    1. Station 1: The Imperial Takeover & Portfolio System (1858 to 1892).
    2. Station 2: Communal Representation & Dyarchy (1909 to 1919).
    3. Station 3: The 1935 Federal Blueprint & Partition (1935 to 1947).
    4. Station 4: All 3/5/11-Marker Model Answers and 45-Second Sketches.
    5. Station 5: Constitutional Transmission Matrix (How 1935 Act became 1950 Constitution).
    Embed all 3 inline SVGs with accessible text twins.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/02-production/01c-crown-rule.html
  </verify>
  <done>
    01c-crown-rule.html is complete (>45 KB) and verified clean of dashes.
  </done>
</task>

<task type="auto">
  <name>Phase 1 Trilogy Forensic Sign-off Matrix</name>
  <files>
    subjects/polity/04-research/phase-1-constitutional-history-signoff.md
    LEDGER.json
    .gsd/STATE.md
  </files>
  <action>
    Conduct the Gate 5 Tri-Party Sign-off for Phase 1:
    1. Cross-check all 3 chapters (01A, 01B, 01C) against primary syllabus requirements.
    2. Verify all 150+ Fact IDs covered.
    3. Update LEDGER.json marking Phase 1 as COMPLETE.
    4. Update .gsd/STATE.md to advance to Phase 2.
  </action>
  <verify>
    python -c "import json; l = json.load(open('LEDGER.json')); print('Phase 1 verified')"
  </verify>
  <done>
    Phase 1 marked COMPLETE with all 3 chapters live and verified.
  </done>
</task>

## Success Criteria
- [ ] Chapter 01C published and accessible on port 8092.
- [ ] Phase 1 sign-off matrix signed by Chief, Auditor, and Researcher.
- [ ] Constitutional History trilogy 100% complete.

