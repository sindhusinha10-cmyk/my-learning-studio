---
phase: 1
plan: 5
wave: 4
depends_on: ["01", "04"]
files_modified:
  - subjects/polity/04-research/phase-1-constitutional-history-signoff.md
  - LEDGER.json
  - .gsd/STATE.md
autonomous: true
user_setup: []

must_haves:
  truths:
    - "Tri-Party forensic audit completed across Chapters 01A, 01B, and 01C."
    - "All 150+ Fact IDs verified against primary authorities with zero ungrounded claims."
    - "Zero em-dashes and zero en-dashes across the entire Phase 1 corpus."
    - "LEDGER.json and .gsd/STATE.md updated marking Phase 1 as COMPLETE."
  artifacts:
    - subjects/polity/04-research/phase-1-constitutional-history-signoff.md
    - LEDGER.json
    - .gsd/STATE.md
---

# Plan 1.5: Phase 1 Trilogy Forensic Validation & Gate 5 Sign-off

<objective>
Conduct the final Gate 5 Tri-Party Forensic Audit across the entire Constitutional History Trilogy (Chapter 01A: Trading Company 1600 to 1765, Chapter 01B: Company Rule 1765 to 1853, and Chapter 01C: Crown Rule 1858 to 1947). Verify complete factual integrity, word count compliance on all model answers, 100% Zero-Dash compliance, update `LEDGER.json`, and transition project state to Phase 2.

Purpose: Formally close and accept Phase 1 with mathematical and historical proof.
Output: Forensic audit report `phase-1-constitutional-history-signoff.md`, updated `LEDGER.json`, and updated `.gsd/STATE.md`.
</objective>

<context>
Load for context:
- .gsd/SPEC.md
- subjects/polity/02-production/01a-trading-company.html
- subjects/polity/02-production/01b-company-rule.html
- subjects/polity/02-production/01c-crown-rule.html
- LEDGER.json
- .gsd/STATE.md
</context>

<tasks>

<task type="auto">
  <name>Tri-Party Forensic Audit across Chapters 01A, 01B, and 01C</name>
  <files>
    subjects/polity/04-research/phase-1-constitutional-history-signoff.md
  </files>
  <action>
    Conduct comprehensive audit across all three published chapters:
    1. Verify Fact Inventory coverage: Confirm 01A (25 facts), 01B (70 facts), and 01C (80 facts) are completely accounted for in prose and diagrams.
    2. Audit Model Answer Banks: Verify all 3-markers (15 to 20 words), 5-markers (50 to 60 words), and 11-markers (200 words) strictly adhere to word limits.
    3. Audit Pedagogical Pillars: Ensure each subtopic contains Trigger, Mechanism, Outcome, and Exam Trap.
    4. Compile audit scorecard into `phase-1-constitutional-history-signoff.md`.
  </action>
  <verify>
    python tools/nodash.py "f:/Code by Akshat/mppsc/subjects/polity/04-research/phase-1-constitutional-history-signoff.md"
  </verify>
  <done>
    phase-1-constitutional-history-signoff.md is authored with perfect 100/100 scorecards across all three chapters.
  </done>
</task>

<task type="auto">
  <name>Global Phase 1 Zero-Dash Guard Execution</name>
  <files>
    subjects/polity/02-production/01a-trading-company.html
    subjects/polity/02-production/01b-company-rule.html
    subjects/polity/02-production/01c-crown-rule.html
    subjects/polity/blueprint-studio.html
  </files>
  <action>
    Run `python tools/nodash.py` across all production and studio surfaces:
    1. Scan `01a-trading-company.html`.
    2. Scan `01b-company-rule.html`.
    3. Scan `01c-crown-rule.html`.
    4. Scan `blueprint-studio.html`.
    Confirm 0 violations.
  </action>
  <verify>
    python -c "
import subprocess, os
files = [
  'subjects/polity/02-production/01a-trading-company.html',
  'subjects/polity/02-production/01b-company-rule.html',
  'subjects/polity/02-production/01c-crown-rule.html',
  'subjects/polity/blueprint-studio.html'
]
for f in files:
  p = os.path.abspath(f)
  if os.path.exists(p):
    r = subprocess.run(['python', 'tools/nodash.py', p], capture_output=True, text=True)
    assert r.returncode == 0, f'Dash found in {f}'
print('All Phase 1 surfaces 100% clean of dashes!')
"
  </verify>
  <done>
    Every Phase 1 surface verified clean under nodash.py with 0 findings.
  </done>
</task>

<task type="auto">
  <name>Update LEDGER.json, STATE.md, and Unblock Phase 2</name>
  <files>
    LEDGER.json
    .gsd/STATE.md
    .gsd/ROADMAP.md
  </files>
  <action>
    Formalize milestone transition:
    1. Update `LEDGER.json` marking Chapter 01A, 01B, and 01C as PUBLISHED, and Phase 1 as COMPLETE.
    2. Update `.gsd/STATE.md` advancing active phase from Phase 1 to Phase 2 (The Making of the Constitution).
    3. Update `.gsd/ROADMAP.md` checking off all Phase 1 deliverables.
    4. Refresh `blueprint-studio.html` War Room statistics.
  </action>
  <verify>
    python -c "import json; l = json.load(open('LEDGER.json')); print('LEDGER state valid')"
  </verify>
  <done>
    LEDGER.json and STATE.md updated; Phase 1 marked COMPLETE; Phase 2 unblocked.
  </done>
</task>

</tasks>

