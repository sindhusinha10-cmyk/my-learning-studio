---
phase: 1
plan: 1
wave: 1
batch: Batch 1 (Chapters 03, 04, 05, 06, 07)
---

# Plan 1.1: Autonomous Production & Verification for Batch 1 (Chapters 03 to 07)

## Objective
Execute complete production updates across the five foundational chapters of Indian Polity (The Assembly, The Preamble, Union & Territory, Citizenship, Fundamental Rights), close all identified syllabus topic gaps, integrate 2024 Constitution Bench precedents, wire programmatic SVG figure tokens in `tools/figures_all.py`, compile with `python tools/build_book.py`, and achieve a 100% clean pass across the 23 repository verification gates.

## Context
- `.gsd/phases/01/RESEARCH.md`
- `polity/book/src/05-preamble.html`
- `polity/book/src/07-union-and-territories.html`
- `polity/book/src/06-citizenship.html`
- `polity/book/src/08a-architecture-of-rights.html`
- `polity/book/src/08b-equality-and-freedom.html`
- `tools/figures_all.py`

## Tasks

<task type="auto">
  <name>Task 1: Close Chapter 04 Preamble Gap and Wire Doctrine & Fraternity SVGs</name>
  <files>
    polity/book/src/05-preamble.html
    tools/figures_all.py
  </files>
  <action>
    1. In `polity/book/src/05-preamble.html`, update Station s4-4 and s4-10:
       - Add the missing syllabus topic: Article 51A(e) and the machinery of fraternity.
       - Explain how single citizenship provides structural unity while Article 51A(e) duty provides psychological fraternity.
       - Add 25 November 2024 Supreme Court dismissal of challenges to "Socialist" and "Secular".
       - Insert figure tokens `<!--FIG:ch04-doctrine-ladder-->` and `<!--FIG:ch04-fraternity-machinery-->`.
    2. In `tools/figures_all.py`, register generator functions `fig_ch04_doctrine_ladder()` and `fig_ch04_fraternity_machinery()` using figkit.
    3. Ensure zero dashes in all additions.
  </action>
  <verify>python tools/nodash.py book/src/05-preamble.html</verify>
  <done>Article 51A fraternity topic present; 2024 SC ruling documented; zero dashes.</done>
</task>

<task type="auto">
  <name>Task 2: Update Chapter 05 Union & Territory and Chapter 06 Citizenship</name>
  <files>
    polity/book/src/07-union-and-territories.html
    polity/book/src/06-citizenship.html
    tools/figures_all.py
  </files>
  <action>
    1. In `polity/book/src/07-union-and-territories.html`:
       - Expand Article 3 procedural boundary formula (Presidential recommendation, reference to state legislature, non-binding nature, simple majority in Parliament).
       - Add detailed Madhya Pradesh Reorganisation history: 1956 Fazal Ali Commission merger of CP & Berar, Madhya Bharat, Vindhya Pradesh, Bhopal; and 2000 Chhattisgarh bifurcation under 84th CAA.
       - Insert figure token `<!--FIG:ch05-art3-stepper-->`.
    2. In `polity/book/src/06-citizenship.html`:
       - Add 17 October 2024 Supreme Court Constitution Bench ruling upholding Section 6A of Citizenship Act 1955 (Assam Accord).
       - Insert figure token `<!--FIG:ch06-assam-accord-timeline-->`.
    3. In `tools/figures_all.py`, wire the corresponding SVG generators.
    4. Ensure zero dashes.
  </action>
  <verify>python tools/nodash.py book/src/07-union-and-territories.html book/src/06-citizenship.html</verify>
  <done>Article 3 formula, MP reorganisation, and 2024 Section 6A ruling integrated with clean nodash.</done>
</task>

<task type="auto">
  <name>Task 3: Update Chapter 07 Fundamental Rights and Run Full Batch Verification</name>
  <files>
    polity/book/src/08a-architecture-of-rights.html
    polity/book/src/08b-equality-and-freedom.html
    tools/figures_all.py
  </files>
  <action>
    1. In `polity/book/src/08a-architecture-of-rights.html`:
       - Expand Article 13 doctrines: Severability (RMDC 1957), Eclipse (MP landmark: Bhikaji Narain Dhakras 1955), Non-Waiver (Basheshar Nath 1959).
       - Insert figure token `<!--FIG:ch07-art13-doctrines-->`.
    2. In `polity/book/src/08b-equality-and-freedom.html`:
       - Ingest *State of Punjab v. Davinder Singh (1 Aug 2024)* SC 7-judge bench ruling upholding SC sub-classification under Art 15(4)/16(4).
       - Ingest *Property Owners Association v. State of Maharashtra (5 Nov 2024)* SC 9-judge bench ruling on Art 39(b) material resources.
    3. In `tools/figures_all.py`, wire `fig_ch07_art13_doctrines()`.
    4. Compile the entire book using `python tools/build_book.py`.
    5. Run `python tools/check_chapter.py` and `python tools/check_all.py` to verify all 23 gates pass clean.
  </action>
  <verify>python tools/check_all.py</verify>
  <done>All 5 chapters updated, built, and passing all 23 gates with zero dashes.</done>
</task>

## Success Criteria
- [ ] Absent topic in Chapter 04 (Article 51A fraternity) eliminated.
- [ ] 2024 Supreme Court Constitution Bench rulings integrated across Batch 1.
- [ ] Programmatic SVGs drawn and resolved cleanly in `build_book.py`.
- [ ] Zero dashes on all served surfaces (`tools/nodash.py`).
- [ ] All 23 gates in `tools/check_all.py` remain GREEN.
