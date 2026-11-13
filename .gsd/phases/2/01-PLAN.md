---
phase: 2
plan: 1
wave: 1
gap_closure: false
---

# Plan 2.1: Chapter 02 Blueprint Architecture (Making of the Constitution)

## Objective
Author the comprehensive source key-map, relational hierarchy, and atom blueprints for Chapter 02: Making of the Constitution. Covers the demand for Constituent Assembly (M.N. Roy 1934, INC 1935, August Offer 1940, Cripps 1942), Cabinet Mission Plan 1946, Assembly composition and elections, working of the Assembly, Objectives Resolution (13 Dec 1946), Committees (Drafting Committee under Dr. B.R. Ambedkar), readings, enactment (26 Nov 1949), and enforcement (26 Jan 1950).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapter 2, pp. 38-51)
- Constituent Assembly Debates (Official Reports Vol 1 to Vol 12)
- Granville Austin, The Indian Constitution: Cornerstone of a Nation (Chapters 1-3)

## Tasks

<task type="auto">
  <name>Chapter 02 Source Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-02.md
  </files>
  <action>
    Extract all historical and constitutional facts from Laxmikanth Ch 2 and CAD:
    1. Demand timeline: M.N. Roy (1934), INC demand (1935), August Offer (1940), Cripps Mission (1942), Cabinet Mission (1946: Pethick-Lawrence, Stafford Cripps, A.V. Alexander).
    2. Seat formula: Total 389 seats (296 British India, 93 Princely States); allocation based on population (approx 1 per million); voting by single transferable vote.
    3. Election results: Congress 208, Muslim League 73, Others 15; boycott by Muslim League.
    4. First meeting: 9 December 1946; temporary chairman Dr. Sachchidananda Sinha; permanent President Dr. Rajendra Prasad elected 11 December 1946; Vice-Presidents H.C. Mukherjee and V.T. Krishnamachari; Constitutional Advisor Sir B.N. Rau.
    5. Objectives Resolution: Moved by Jawaharlal Nehru 13 December 1946, adopted unanimously 22 January 1947.
    6. Mountbatten Plan (3 June 1947) & Assembly changes: Seats reduced to 299; Assembly became sovereign legislative body (Chaired by Rajendra Prasad as CA, G.V. Mavalankar as Dominion Legislature).
    7. Drafting Committee: Set up 29 August 1947, 7 members (Dr. B.R. Ambedkar Chairman, N. Gopalaswamy Ayyangar, Alladi Krishnaswamy Iyer, Dr. K.M. Munshi, Syed Mohammad Saadulla, N. Madhava Rau replacing B.L. Mitter, T.T. Krishnamachari replacing D.P. Khaitan).
    8. Enactment & Signatures: Final draft passed 26 November 1949 (284 members signed); 395 Articles, 8 Schedules, 22 Parts. Articles 5, 6, 7, 8, 9, 60, 324 enforced immediately on 26 Nov 1949; remaining on 26 Jan 1950.
    Catalog with Fact IDs F-02-001 through F-02-075.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-02.md
  </verify>
  <done>
    keymap-02.md created with over 70 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Chapter 02 Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-02-constituent-assembly/ch-02/atoms/02.1-demand-and-composition.md
    subjects/polity/01-blueprints/part-02-constituent-assembly/ch-02/atoms/02.2-working-and-committees.md
    subjects/polity/01-blueprints/part-02-constituent-assembly/ch-02/atoms/02.3-drafting-and-enactment.md
  </files>
  <action>
    Author atom blueprints following the 4-pillar pedagogical architecture:
    1. 02.1: Demand & Seat Formula. Visual: Cabinet Mission 389-Seat Allocation Matrix SVG.
    2. 02.2: Working, Objectives Resolution & Committees. Visual: Dual-Role Legislative/Constituent Stepper SVG (Prasad vs Mavalankar).
    3. 02.3: Drafting Committee & Enactment. Visual: Drafting Committee 7-Member Engine & Enactment Timeline SVG.
    Include 45-second ballpoint sketches and full model answers (3m, 5m, 11m) in each atom.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-02-constituent-assembly/ch-02/atoms/
  </verify>
  <done>
    All three atom blueprints complete with 3 visual options, text twins, sketches, and model answers.
  </done>
</task>

<task type="auto">
  <name>Chapter 02 Master Synthesis Blueprint</name>
  <files>
    subjects/polity/01-blueprints/part-02-constituent-assembly/ch-02/00-chapter-02-master-blueprint.md
  </files>
  <action>
    Create master synthesis:
    1. Chronological Timeline (1934 to 1950).
    2. Major vs Minor Committees Table (Chairman, Subject, Constitutional Output).
    3. State MP Regional Link: Members from Central Provinces and Berar (Pt. Ravishankar Shukla, Seth Govind Das, Hari Singh Gour, Frank Anthony).
    4. One-Page Revision Card with Prelims traps (Date of adoption vs commencement, total sessions: 11 sessions over 2 years 11 months 18 days).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-02-constituent-assembly/ch-02/00-chapter-02-master-blueprint.md
  </verify>
  <done>
    00-chapter-02-master-blueprint.md complete and verified clean of dashes.
  </done>
</task>

## Success Criteria
- [ ] Chapter 02 source keymap and all 3 atom blueprints complete.
- [ ] MP regional delegates from Central Provinces cataloged.
- [ ] All files pass nodash check.

