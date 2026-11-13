---
phase: 4
plan: 2
wave: 1
gap_closure: false
---

# Plan 4.2: Prime Minister & Central Council of Ministers (Chapter 19)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 19: Prime Minister and Central Council of Ministers (Articles 74, 75, 77, 78). Covers appointment by President (Article 75(1)), individual and collective responsibility (Article 75(3)), size of Council of Ministers capped at 15 percent of Lok Sabha (91st Amendment 2003), three tiers (Cabinet, Ministers of State, Deputy Ministers), Kitchen Cabinet, Prime Minister as primus inter pares and keystone of the Cabinet arch, and duties of Prime Minister under Article 78.

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapters 19 and 20, pp. 231-255)
- Constitution of India (Articles 74, 75, 77, 78)
- Landmark Supreme Court Judgments (Ram Jawaya Kapur 1955, UNR Rao 1971, Shamsher Singh 1974)

## Tasks

<task type="auto">
  <name>PM & Council of Ministers Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-19-pm-council.md
  </files>
  <action>
    Extract all constitutional and administrative facts:
    1. Constitutional Basis: Article 74(1) mandates a Council of Ministers with PM at the head to aid and advise the President (advice is binding after 42nd and 44th Amendments; President may require reconsideration once); nature of advice tendered CANNOT be inquired into by any court (Article 74(2)).
    2. Article 75: PM appointed by President; other ministers appointed by President on PM's advice; ministers hold office during pleasure of President (individual responsibility); Council of Ministers collectively responsible to Lok Sabha (Article 75(3)).
    3. Size Limit: 91st Amendment Act 2003 added Article 75(1A) restricting total ministers including PM to maximum 15 percent of total Lok Sabha strength.
    4. Non-MP Minister: Person who is not an MP can be minister for at most 6 consecutive months; must obtain seat in either House within this period (Article 75(5)).
    5. Collective Responsibility: Westminster convention; ministers sink and swim together; if no-confidence motion passes, entire ministry resigns; cabinet secrecy and solidarity.
    6. Prime Minister Powers: Leader of the House, head of government, recommends dissolution of Lok Sabha, channel of communication between President and Council of Ministers (Article 78).
    Catalog with Fact IDs F-19-001 through F-19-045.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-19-pm-council.md
  </verify>
  <done>
    keymap-19-pm-council.md created with over 45 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author PM & Council Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-04-union-government/ch-19/00-prime-minister-council-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: Keystone of Cabinet Arch & Responsibility Radial SVG (viewBox="0 0 1100 650", Article 75(3) Collective vs Individual Responsibility to Lok Sabha and President).
    3. Model Answers: 3-markers (Article 74(2) judicial bar, 91st Amendment 15 percent ceiling, Article 78 duties), 5-markers (Collective responsibility mechanism and conventions, Cabinet vs Council of Ministers distinction), 11-markers ("The Prime Minister is the keystone of the cabinet arch and the real executive of the Indian Republic." Analyze the role, powers, and constitutional position of the Prime Minister).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-04-union-government/ch-19/00-prime-minister-council-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

