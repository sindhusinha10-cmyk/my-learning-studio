---
phase: 1
plan: 1
wave: 1
gap_closure: false
---

# Plan 1.1: Chapter 01B Production Assembly & Final Merge

## Objective
Assemble the complete production HTML for Chapter 01B (Company Rule and Parliamentary Control 1765 to 1853). Compile Stations 1 & 2 (Diwani 1765 and Regulating Act 1773), merge with Cline's Stations 3-4 and iCline's Stations 5-6, verify zero dashes, and publish at `http://127.0.0.1:8092/subjects/polity/02-production/01b-company-rule.html`.

## Context
Load these files for context:
- .gsd/SPEC.md
- .gsd/ARCHITECTURE.md
- subjects/polity/01-blueprints/part-01/ch-01b/00-chapter-01b-master-blueprint.md
- subjects/polity/01-blueprints/part-01/ch-01b/atoms/01B.1-diwani-and-dual-government.md
- subjects/polity/01-blueprints/part-01/ch-01b/atoms/01B.2-regulating-act-1773.md
- subjects/polity/02-production/_temp/01b-station-3-4.html
- subjects/polity/02-production/_temp/01b-station-5-6.html

## Tasks

<task type="auto">
  <name>Compile Station 1 and Station 2 HTML Fragment</name>
  <files>
    subjects/polity/02-production/_temp/01b-station-1-2.html
  </files>
  <action>
    Convert Atom 01B.1 and 01B.2 blueprints into production HTML:
    1. Station 1: Diwani Grant 1765 and Dual Government (Clive, Shah Alam II, Treaty of Allahabad, 1770 Bengal famine).
    2. Embed Dual-Authority Friction Swimlane inline SVG (viewBox="0 0 1200 650", text twin, 45-sec sketch).
    3. Station 2: Regulating Act of 1773 and Act of Settlement 1781 (Warren Hastings, 4 Councilors, Calcutta Supreme Court 1774, Nand Kumar trial, Patna/Kasijora cases).
    4. Embed Courtroom Conflict Storyboard inline SVG (viewBox="0 0 1200 800", text twin, 45-sec sketch).
    5. Embed exam trap cards and modern constitutional bridges (Articles 50 and 361).
    AVOID: Any em-dash or en-dash characters; replace with hyphens or colons.
    USE: StudyForge master CSS variables from Chapter 01A benchmark.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/02-production/_temp/01b-station-1-2.html
  </verify>
  <done>
    01b-station-1-2.html exists, passes nodash check with 0 hits, and contains both valid inline SVGs.
  </done>
</task>

<task type="auto">
  <name>Merge Station Fragments into Master Production HTML</name>
  <files>
    subjects/polity/02-production/01b-company-rule.html
  </files>
  <action>
    Concatenate the three validated fragments into the final chapter:
    1. Standard HTML5 head with StudyForge master styles, responsive viewports, and print CSS.
    2. Header block with Chapter 01B metadata, reading time, and TOC stepper.
    3. Include Station 1 & 2 from _temp/01b-station-1-2.html.
    4. Include Station 3 & 4 from _temp/01b-station-3-4.html.
    5. Include Station 5 & 6 from _temp/01b-station-5-6.html.
    6. Include Mega Comparison Matrix and Master Revision Card.
    7. Clean footer with navigation links back to 01A and forward to 01C.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/02-production/01b-company-rule.html
  </verify>
  <done>
    01b-company-rule.html is complete (>40 KB), clean of dashes, and renders all 6 stations with SVGs.
  </done>
</task>

<task type="auto">
  <name>Live Preview Verification & Ledger Update</name>
  <files>
    LEDGER.json
    .gsd/STATE.md
  </files>
  <action>
    Test HTTP 200 response on local preview server:
    1. Request http://127.0.0.1:8092/subjects/polity/02-production/01b-company-rule.html.
    2. Confirm status 200 and valid HTML payload.
    3. Update LEDGER.json marking Chapter 01B status as PUBLISHED.
    4. Update .gsd/STATE.md recording Plan 1.1 completion.
  </action>
  <verify>
    python -c "import urllib.request; assert urllib.request.urlopen('http://127.0.0.1:8092/subjects/polity/02-production/01b-company-rule.html').status == 200"
  </verify>
  <done>
    Chapter 01B is live, verified, and recorded as PUBLISHED in LEDGER.json.
  </done>
</task>

## Success Criteria
- [ ] Chapter 01B production HTML file published with all 4 inline SVGs functioning.
- [ ] Zero dashes on all output surfaces.
- [ ] LEDGER.json updated with Chapter 01B PUBLISHED.

