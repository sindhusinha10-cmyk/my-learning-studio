---
phase: 5
plan: 2
wave: 2
gap_closure: false
---

# Plan 5.2: State Legislature & MP Vidhan Sabha Nuances (Chapter 32)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 32: State Legislature (Articles 168 to 212). Covers bicameralism vs unicameralism (Article 168, 6 States with Legislative Councils: UP, Bihar, Maharashtra, Karnataka, Andhra Pradesh, Telangana), creation and abolition of Legislative Councils (Article 169 procedure), composition of Legislative Assembly (Vidhan Sabha) and Legislative Council (Vidhan Parishad), asymmetric legislative relationship (Vidhan Parishad is a dilatory chamber with NO veto and NO joint sitting), Speaker of Vidhan Sabha, and specific Madhya Pradesh institutional nuances (MP Vidhan Sabha seat composition, 230 elected seats + 1 Anglo Indian abolished, SC/ST reservations, historic Bhopal Assembly building by Charles Correa: Bharat Bhavan / Indira Gandhi Vidhan Bhavan).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapter 33, pp. 449-480)
- Madhya Pradesh Legislative Assembly Official Manual & Historical Archives
- Constitution of India (Articles 168 to 212)

## Tasks

<task type="auto">
  <name>State Legislature & MP Nuances Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-32-state-legislature-mp.md
  </files>
  <action>
    Extract all constitutional and MP-specific examination facts:
    1. Unicameral vs Bicameral: Most states are unicameral; only 6 states have Councils (Andhra Pradesh, Telangana, Uttar Pradesh, Bihar, Maharashtra, Karnataka; J&K Council abolished by Reorganization Act 2019).
    2. Article 169 (Creation/Abolition of Council): State Assembly must pass resolution by special majority (majority of total membership + 2/3rd members present and voting); Parliament then passes an Act by SIMPLE majority; not deemed an amendment under Article 368.
    3. Legislative Council Composition (Art 171): Max strength = 1/3rd of Assembly; min strength = 40.
       - 1/3rd elected by local bodies (municipalities, district boards).
       - 1/12th elected by graduates of 3 years standing.
       - 1/12th elected by teachers (secondary school + 3 years experience).
       - 1/3rd elected by MLAs from among non-MLAs.
       - 1/6th nominated by Governor (Literature, Science, Art, Cooperative Movement, Social Service).
    4. Subordinate Status of Council in Legislation: Council has NO power to reject bills; can delay ordinary bill for max 3 months in first instance and 1 month in second instance (total max delay 4 months); Assembly overrides Council automatically; NO Joint Sitting provision at State level; Money Bill delay max 14 days.
    5. Madhya Pradesh Vidhan Sabha Specific Nuances:
       - Total Seats: 230 elected constituencies (formerly 230 + 1 Anglo-Indian nominated).
       - Reserved Seats: 35 seats reserved for Scheduled Castes (SC); 47 seats reserved for Scheduled Tribes (ST) (highest ST reserved seats in India).
       - Building: Indira Gandhi Vidhan Bhavan, Bhopal, designed by renowned architect Charles Correa (opened in 1996, Aga Khan Award for Architecture).
       - Historical Firsts: First Speaker of MP Vidhan Sabha: Pandit Kunjilal Dubey ("Vidhan Sabha Vidhi Purush"); first Deputy Speaker: Vishnu Vinayak Sarwate; first Leader of Opposition: Vishwanath Yadavrao Tamaskar.
    Catalog with Fact IDs F-32-001 through F-32-065.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-32-state-legislature-mp.md
  </verify>
  <done>
    keymap-32-state-legislature-mp.md created with over 60 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author State Legislature Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-05-state-government/ch-32/00-state-legislature-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: Legislative Council Asymmetry & MP Vidhan Sabha Matrix SVG (viewBox="0 0 1200 680", Article 169 process, Council 5-part composition radial, Dilatory vs Overriding flow, MP 230 seats + 35 SC / 47 ST distribution).
    3. Model Answers: 3-markers (Article 169 procedure, Pandit Kunjilal Dubey, Dilatory power of Council), 5-markers (Composition and election of Legislative Council under Art 171, Comparison between Rajya Sabha and Legislative Council powers), 11-markers ("Unlike the Rajya Sabha which is a revising chamber with federal significance, the Legislative Council is merely a dilatory and subordinate body." Critically analyze the constitutional position, utility, and relevance of the Legislative Council in Indian States).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-05-state-government/ch-32/00-state-legislature-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

