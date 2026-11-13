# Plan 1.2: Chapter 01B Production Assembly & Final Publication

**Phase:** Phase 1: Polity Part 1: Constitutional History  
**Chapter:** 01B: Company Rule and Parliamentary Control (1765 to 1853)  
**Target File:** `subjects/polity/02-production/01b-company-rule.html`  
**Dependencies:** Atoms 01B.1 through 01B.4 blueprints locked; Cline stations 3-4 and iCline stations 5-6 compiled.

---

## Objective
Complete the compilation of Chapter 01B into a standalone, publication-grade production HTML file. Compile Station 1 (Diwani 1765) and Station 2 (Regulating Act 1773), merge all station fragments into `01b-company-rule.html`, verify zero dashes, and publish on local preview port 8092.

---

## Context
- `subjects/polity/01-blueprints/part-01/ch-01b/atoms/01B.1-diwani-and-dual-government.md`
- `subjects/polity/01-blueprints/part-01/ch-01b/atoms/01B.2-regulating-act-1773.md`
- `subjects/polity/02-production/_temp/01b-station-3-4.html` (Compiled by Cline)
- `subjects/polity/02-production/_temp/01b-station-5-6.html` (Compiled by iCline)
- `polity-New/06-production-src/01a-trading-company.html` (Styling & layout benchmark)

---

## Tasks

### Task 1: Compile Station 1 and Station 2
<files>
`subjects/polity/02-production/_temp/01b-station-1-2.html`
</files>
<action>
Generate production HTML for:
- Station 1: Diwani Grant 1765 & Dual Government (incorporating Dual-Authority Friction Swimlane SVG, text twin, 45-sec sketch, and exam traps).
- Station 2: Regulating Act of 1773 & Act of Settlement 1781 (incorporating Courtroom Conflict Storyboard SVG, text twin, 45-sec sketch, and exam traps).
Ensure zero em-dashes and zero en-dashes.
</action>
<verify>
`python tools/nodash.py subjects/polity/02-production/_temp/01b-station-1-2.html` returns clean.
</verify>
<done>
Station 1-2 HTML fragment ready in `_temp/` with valid SVGs and zero dashes.
</done>

### Task 2: Merge All Fragments into Master Production HTML
<files>
`subjects/polity/02-production/01b-company-rule.html`
</files>
<action>
Assemble the master HTML document combining:
- Head & Master Stylesheet (using StudyForge production CSS variables from Chapter 01A benchmark).
- Station 1 & 2 (`01b-station-1-2.html`).
- Station 3 & 4 (`01b-station-3-4.html`).
- Station 5 & 6 (`01b-station-5-6.html`).
- Master One-Page Revision Card with Mega Comparison Matrix.
- Footer navigation linking back to Chapter 01A and forward to Chapter 01C.
</action>
<verify>
`python tools/nodash.py subjects/polity/02-production/01b-company-rule.html` returns clean.
</verify>
<done>
Standalone HTML chapter completely assembled with all 6 stations and SVGs functioning.
</done>

### Task 3: Local Server & Live Validation
<files>
`subjects/polity/02-production/01b-company-rule.html`
</files>
<action>
Test HTTP availability on port 8092 at `http://127.0.0.1:8092/subjects/polity/02-production/01b-company-rule.html`. Verify that all inline SVGs render properly, layout scales cleanly, and text twins are accessible.
</action>
<verify>
HTTP GET returns status 200 with complete content.
</verify>
<done>
Chapter 01B is live and accessible on local preview.
</done>

---

## Success Criteria
- [ ] `01b-company-rule.html` exists and is over 40 KB in size.
- [ ] All 4 inline SVGs render with responsive viewBoxes and zero question marks.
- [ ] `python tools/nodash.py` reports clean.
- [ ] Chapter 01B status in `LEDGER.json` is updated to `PUBLISHED`.

