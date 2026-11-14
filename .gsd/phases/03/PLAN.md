---
phase: 3
plan: 1
wave: 1
batch: Batch 3 (Chapters 13, 14, 15, 16, 17)
---

# Plan 3.1: Autonomous Production & Verification for Batch 3 (Chapters 13 to 17)

## Objective
Author and integrate production stations, programmatic SVG figures, and model answers for Batch 3 (Union Legislature, State Executive, State Legislature, Supreme Court, and High Courts), ensuring thorough MPPSC state linkages and zero-dash compliance.

## Context
- `.gsd/phases/03/RESEARCH.md`
- `polity/book/src/13-union-legislature.html`
- `polity/book/src/14-state-executive.html`
- `polity/book/src/15-state-legislature.html`
- `polity/book/src/16-supreme-court.html`
- `polity/book/src/17-high-courts.html`
- `tools/figures_all.py`

## Tasks

<task type="auto">
  <name>Task 1: Production Refinement for Union Legislature (Chapter 13)</name>
  <files>
    polity/book/src/13-union-legislature.html
    tools/figures_all.py
  </files>
  <action>
    1. In `polity/book/src/13-union-legislature.html`:
       - Dissect the legislative procedure: Ordinary Bills, Money Bills (Article 110), Financial Bills I and II, and Joint Sitting (Article 108).
       - Contrast Parliamentary Motions: Censure Motion vs No-Confidence Motion vs Adjournment Motion.
       - Document the standing Financial Committees: Public Accounts Committee, Estimates Committee, and Committee on Public Undertakings.
    2. Wire figure tokens `<!--FIG:ch13-committee-architecture-->` and `<!--FIG:ch13-motions-matrix-->` in `tools/figures_all.py`.
    3. Verify zero dashes using `python tools/nodash.py book/src/13-union-legislature.html`.
  </action>
  <verify>python tools/nodash.py book/src/13-union-legislature.html</verify>
  <done>Chapter 13 enriched with full legislative procedures and committee architecture with clean nodash.</done>
</task>

<task type="auto">
  <name>Task 2: Production Refinement for State Executive and MP Legislature (Chapters 14 and 15)</name>
  <files>
    polity/book/src/14-state-executive.html
    polity/book/src/15-state-legislature.html
    tools/figures_all.py
  </files>
  <action>
    1. In `polity/book/src/14-state-executive.html`:
       - Detail the Governor's office: Articles 153 to 167, constitutional discretion under Article 163, and the 4 pathways of bill assent under Article 200.
       - Include MP specific historical Governors: Dr. Pattabhi Sitaramayya, H.V. Pataskar, Mangubhai C. Patel.
    2. In `polity/book/src/15-state-legislature.html`:
       - Map the MP Vidhan Sabha unicameral structure: 230 seats, reservation for SCs (35) and STs (47).
       - Document Pt. Kunji Lal Dubey as first Speaker (Vidhi Purush) and Assembly procedures.
    3. Wire figure tokens `<!--FIG:ch14-art200-flowchart-->` and `<!--FIG:ch15-mp-assembly-seat-matrix-->` in `tools/figures_all.py`.
    4. Verify zero dashes using `python tools/nodash.py book/src/14-state-executive.html book/src/15-state-legislature.html`.
  </action>
  <verify>python tools/nodash.py book/src/14-state-executive.html book/src/15-state-legislature.html</verify>
  <done>Chapters 14 and 15 enriched with MP governance details and clean nodash.</done>
</task>

<task type="auto">
  <name>Task 3: Production Refinement for Supreme Court and High Courts (Chapters 16 and 17)</name>
  <files>
    polity/book/src/16-supreme-court.html
    polity/book/src/17-high-courts.html
    tools/figures_all.py
  </files>
  <action>
    1. In `polity/book/src/16-supreme-court.html`:
       - Detail Supreme Court jurisdictions: Original (Art 131), Appellate (Arts 132-136), Advisory (Art 143), Complete Justice (Art 142).
       - Track the Collegium lineage: 1st, 2nd, 3rd, and 4th Judges Cases.
    2. In `polity/book/src/17-high-courts.html`:
       - Document Madhya Pradesh High Court: Principal Seat at Jabalpur (Section 49 SRA 1956), permanent benches at Indore and Gwalior (Section 51(2)).
       - Highlight Justice M. Hidayatullah as first Chief Justice of MP.
       - Contrast Article 32 vs Article 226 writ jurisdiction.
    3. Wire figure tokens `<!--FIG:ch16-collegium-evolution-->` and `<!--FIG:ch17-art32-vs-art226-->` in `tools/figures_all.py`.
    4. Compile with `python tools/build_book.py` and run `python tools/check_all.py`.
  </action>
  <verify>python tools/check_all.py</verify>
  <done>Chapters 16 and 17 updated and passing all repository gates.</done>
</task>

## Success Criteria
- [ ] Batch 3 chapters (13 to 17) updated with statutory provisions and MP judiciary facts.
- [ ] Programmatic SVG diagrams registered in `tools/figures_all.py`.
- [ ] All 23 gates in `python tools/check_all.py` remain GREEN.
- [ ] Zero dashes on all modified surfaces.
