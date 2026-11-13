---
phase: 4
plan: 3
wave: 2
gap_closure: false
---

# Plan 4.3: Parliament of India Part 1: Structure & Sessions (Chapter 20)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 20: Parliament of India (Part 1 - Structure, Composition, Officers, and Parliamentary Devices) (Articles 79 to 104). Covers Rajya Sabha and Lok Sabha composition, delimitation freezes (84th and 87th Amendments, 104th Amendment reservation extension, 106th Amendment Nari Shakti Vandan Adhiniyam 33 percent women reservation), Speaker and Deputy Speaker (Articles 93-97), Chairman and Deputy Chairman of Rajya Sabha (Articles 89-92), Leader of Opposition, parliamentary sessions (summoning, prorogation, dissolution), Question Hour, Zero Hour, and parliamentary motions (Adjournment, No-Confidence, Censure, Calling Attention).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapter 22, pp. 256-295)
- Rules of Procedure and Conduct of Business in Lok Sabha
- Constitution of India (Articles 79 to 104)

## Tasks

<task type="auto">
  <name>Parliament Structure & Sessions Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-20-parliament-structure.md
  </files>
  <action>
    Extract all constitutional and procedural facts:
    1. Parliament Structure (Art 79): President, Council of States (Rajya Sabha), and House of the People (Lok Sabha).
    2. Rajya Sabha: Max 250 (238 representatives of States/UTs elected by proportional representation by single transferable vote + 12 nominated by President from Literature, Science, Art, Social Service); permanent body not subject to dissolution; 1/3rd retire every second year; tenure of member 6 years (fixed by Representation of People Act 1951, NOT by Constitution).
    3. Lok Sabha: Max 550 (530 from States, 20 from UTs); Anglo-Indian nomination of 2 members abolished by 104th Amendment 2019; normal term 5 years; dissolved by President.
    4. Delimitation: 42nd Amendment froze seats till 2000; 84th Amendment 2001 extended freeze till 2026 based on 1971 census; 87th Amendment 2003 allowed rationalization of territorial constituencies based on 2001 census.
    5. 106th Amendment Act 2023: 33 percent reservation for women in Lok Sabha and State Legislative Assemblies (Articles 330A, 332A, 334A), effective after delimitation following first census after enactment.
    6. Speaker of Lok Sabha: Elected by Lok Sabha from among its members; date of election fixed by President; resigns to Deputy Speaker; removed by resolution passed by effective majority (majority of all the then members); casts vote only in equality of votes (casting vote Art 100); certifies Money Bills (final authority Art 110(3)); presides over Joint Sitting (Art 118(4)); decides disqualification under 10th Schedule (Anti-Defection Law, Kihoto Hollohan 1992 subject to judicial review).
    7. Devices of Parliamentary Proceedings: Question Hour (Starred = oral answer + supplementary questions; Unstarred = written answer + no supplementaries; Short Notice = 10 days notice), Zero Hour (Indian innovation since 1962, informal), Motions (Adjournment Motion = 50 members support, censures government; No-Confidence Motion = Art 75, only in Lok Sabha, 50 members support, need not state reasons; Censure Motion = must state reasons, against individual/council).
    Catalog with Fact IDs F-20-001 through F-20-070.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-20-parliament-structure.md
  </verify>
  <done>
    keymap-20-parliament-structure.md created with over 70 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Parliament Part 1 Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-04-union-government/ch-20/00-parliament-structure-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: Bicameral Parliamentary Power Matrix & Speaker Constitutional Office SVG (viewBox="0 0 1200 700", Composition contrast, Speaker powers, Question Hour vs Zero Hour vs Motions comparison).
    3. Model Answers: 3-markers (Zero Hour, Casting Vote of Speaker, 106th Constitutional Amendment), 5-markers (Powers of Speaker of Lok Sabha, No-Confidence Motion vs Censure Motion), 11-markers ("The Speaker of the Lok Sabha is the symbol of the nation's freedom and liberty." Critically examine the constitutional status, powers, and neutrality of the Speaker's office in India).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-04-union-government/ch-20/00-parliament-structure-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

