---
phase: 5
plan: 1
wave: 1
gap_closure: false
---

# Plan 5.1: Governor & State Council of Ministers (Chapters 30 & 31)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 30: Governor (Articles 153 to 162, 213) and Chapter 31: Chief Minister and State Council of Ministers (Articles 163, 164, 166, 167). Covers appointment by President (Article 155), pleasure doctrine (Article 156), dual role (constitutional head of state vs agent of the Union), discretionary powers under Article 163(1) and 163(2) (constitutional vs situational), comparison with President (veto under Article 200/201, ordinance under Article 213, pardoning under Article 161), Sarkaria Commission (1988) and Punchhi Commission (2010) recommendations on appointment/removal, and State Council of Ministers collective responsibility (Article 164(2)).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapters 30 and 31, pp. 415-448)
- Constitution of India (Articles 153 to 167, 200, 201, 213)
- Landmark Supreme Court Judgments (BP Singhal 2010, Nabam Rebia 2016, Shamsher Singh 1974)

## Tasks

<task type="auto">
  <name>Governor & State Executive Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-30-31-governor-executive.md
  </files>
  <action>
    Extract all constitutional, judicial, and commission facts:
    1. Appointment & Tenure: Appointed by President under warrant under his hand and seal (Canadian model); holds office during pleasure of President (BP Singhal 2010: cannot be removed arbitrarily merely for change in Union government; reason must exist); 7th Amendment 1956 permitted same person as Governor of two or more states.
    2. Discretionary Powers: Distinct from President because Article 163(1) explicitly recognizes discretionary powers of Governor; Article 163(2) makes Governor's decision on whether a matter falls in discretion final and non-challengeable.
       - Constitutional Discretion: Reservation of bill for President (Art 200), recommending President's Rule (Art 356), determining administrative matters in Sixth Schedule areas.
       - Situational Discretion: Appointment of CM when no party has clear majority, dismissal of ministry when it loses floor majority, dissolution of Assembly.
    3. Legislative Powers: Summons, prorogues, dissolves Assembly; addresses under Art 175/176; nominates 1/6th members of Legislative Council (Literature, Science, Art, Cooperative Movement, Social Service - Note: Cooperative Movement is in Council, not in Rajya Sabha!).
    4. Veto Power (Art 200, 201): Assent, Withhold, Send back for reconsideration, or Reserve for President. When reserved, President can assent, withhold, or direct Governor to return; if State re-passes, President is NOT bound to give assent (unlike ordinary presidential veto).
    5. Ordinance Power (Art 213): Can promulgate only when State Legislature not in session; requires prior presidential instructions in certain cases; max life: 6 weeks from reassembly.
    6. Pardoning Power (Art 161): Can grant pardons, reprieves, respites, remissions or commute sentences for offenses against laws relating to matters within executive power of State. CANNOT pardon death sentence (only President can pardon death, though Governor can suspend/remit/commute); CANNOT touch court-martial sentences.
    7. Commissions on Governor: Sarkaria (1988: eminent person, from outside state, detached from local politics, consult CM); Punchhi (2010: amendment to Art 156 to remove pleasure doctrine, impeachment by State Legislature similar to President).
    Catalog with Fact IDs F-30-001 through F-30-060 and F-31-001 through F-31-030.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-30-31-governor-executive.md
  </verify>
  <done>
    keymap-30-31-governor-executive.md created with over 75 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Governor & State Executive Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-05-state-government/ch-30/00-governor-blueprint.md
    subjects/polity/01-blueprints/part-05-state-government/ch-31/00-chief-minister-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor for Governor: The Dual Role & Discretionary Power Friction Swimlane SVG (viewBox="0 0 1200 650", Constitutional Head vs Union Agent, Article 200/201 Reservation Pipeline, Article 356 trigger).
    3. Model Answers: 3-markers (Article 163(2) discretion finality, Cooperative Movement in Council nomination, BP Singhal 2010 ruling), 5-markers (President vs Governor Pardoning Power comparison Art 72 vs 161, Sarkaria Commission recommendations on Governor), 11-markers ("The office of the Governor is the linchpin of the constitutional apparatus at the state level, but often becomes the epicentre of federal friction." Critically evaluate the constitutional position, discretionary powers, and controversial role of the Governor in India).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-05-state-government/ch-30/00-governor-blueprint.md
    python tools/nodash.py subjects/polity/01-blueprints/part-05-state-government/ch-31/00-chief-minister-blueprint.md
  </verify>
  <done>
    Both blueprint files validated with zero dashes.
  </done>
</task>

