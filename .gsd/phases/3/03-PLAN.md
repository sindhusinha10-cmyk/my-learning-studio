---
phase: 3
plan: 3
wave: 2
gap_closure: false
---

# Plan 3.3: Union and its Territory & Citizenship (Chapters 05 & 06)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 05: Union and its Territory (Part I, Articles 1 to 4) and Chapter 06: Citizenship (Part II, Articles 5 to 11). Covers "Union of States" vs "Federation", parliamentary power to admit/form new states (Articles 2 and 3), state reorganization commissions (Dhar Commission 1948, JVP Committee 1948, Fazl Ali Commission 1953), constitutional provisions on citizenship at commencement (Articles 5-8), loss of citizenship, Citizenship Act 1955 acquisition mechanisms, OCI cards, and Citizenship Amendment Act (CAA) 2019 legal contours.

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapters 5 and 6, pp. 81-94)
- Constitution of India (Parts I and II)
- Landmark Supreme Court Judgments (Berubari Union 1960, Babulal Parate 1960)

## Tasks

<task type="auto">
  <name>Territory & Citizenship Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-05-06-territory-citizenship.md
  </files>
  <action>
    Extract all statutory and constitutional facts:
    1. Article 1: India, that is Bharat, shall be a Union of States (Indestructible Union of destructible States - Dr. Ambedkar). "Territory of India" is wider than "Union of India".
    2. Article 2 vs Article 3: Article 2 relates to admission/establishment of new states that were NOT part of India; Article 3 relates to formation of or changes in existing states of the Indian Union.
    3. Article 3 procedure: Prior recommendation of the President required; bill referred to concerned State Legislature for views (views are NOT binding on Parliament); simple majority in Parliament.
    4. Cession of Territory: Berubari Union 1960 (Parliament cannot cede Indian territory under Article 3; requires Constitutional Amendment under Article 368; 9th Amendment 1960, 100th Amendment 2015 Indo-Bangladesh land boundary).
    5. Reorganization Committees: SK Dhar Commission (1948: rejected linguistic basis); JVP Committee (1948: Jawaharlal Nehru, Vallabhbhai Patel, Pattabhi Sitaramayya: rejected linguistic basis); Potti Sreeramulu hunger strike and creation of Andhra State (1953, first linguistic state); Fazl Ali Commission / States Reorganization Commission (1953: Fazl Ali, K.M. Panikkar, H.N. Kunzru: accepted language as basis but rejected "one language, one state"); 7th Amendment 1956 abolished Part A, B, C, D states and created 14 States and 6 UTs.
    6. Citizenship: Articles 5 to 11; single citizenship; domicile, migration from/to Pakistan, persons of Indian origin residing abroad; Parliament empowered under Article 11 to regulate citizenship.
    7. Citizenship Act 1955: Acquisition by Birth, Descent, Registration, Naturalization, Incorporation of Territory. Loss by Renunciation, Termination, Deprivation.
    8. CAA 2019: Fast-track citizenship for 6 persecuted minority communities (Hindus, Sikhs, Buddhists, Jains, Parsis, Christians) from Pakistan, Bangladesh, and Afghanistan who entered India on or before 31 December 2014.
    Catalog with Fact IDs F-05-001 through F-05-040 and F-06-001 through F-06-035.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-05-06-territory-citizenship.md
  </verify>
  <done>
    keymap-05-06-territory-citizenship.md created with over 70 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Territory & Citizenship Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-03-rights-duties/ch-05/00-territory-master-blueprint.md
    subjects/polity/01-blueprints/part-03-rights-duties/ch-06/00-citizenship-master-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor for Territory: Article 3 Constitutional Reorganization Flowchart SVG (viewBox="0 0 1200 650", President recommendation -> State referral -> Parliamentary simple majority -> Indestructible Union).
    3. Visual Anchor for Citizenship: Citizenship Acquisition & Loss Decision Matrix SVG (viewBox="0 0 1100 650").
    4. Model Answers: 3-markers (Indestructible Union, Article 2 vs 3, Fazl Ali Commission), 5-markers (Article 3 procedure and state consent, Citizenship Act 1955 modes), 11-markers (Linguistic reorganization of Indian states and its constitutional impact).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-03-rights-duties/ch-05/00-territory-master-blueprint.md
    python tools/nodash.py subjects/polity/01-blueprints/part-03-rights-duties/ch-06/00-citizenship-master-blueprint.md
  </verify>
  <done>
    Both blueprint files validated with zero dashes.
  </done>
</task>

