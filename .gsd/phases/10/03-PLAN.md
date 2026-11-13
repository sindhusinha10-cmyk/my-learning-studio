---
phase: 10
plan: 3
wave: 2
gap_closure: false
---

# Plan 10.3: Major Constitutional Amendments (1st to 106th Amendments)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for the Comprehensive Chronology of Major Constitutional Amendments (1st to 106th Amendments). Covers landmark transformational amendments: 1st Amendment 1951 (Ninth Schedule, land reforms, reasonable restrictions on Art 19(2)), 7th Amendment 1956 (States reorganization, common High Courts), 24th, 25th, 26th Amendments 1971 (privy purses abolition, Art 31C), 42nd "Mini-Constitution" Amendment 1976 (Swaran Singh Committee, Preamble words, Fundamental Duties, Part XIVA tribunals, DPSP expansion), 44th Amendment 1978 (undoing emergency distortions, right to property removed from Part III to Art 300A, Arts 20/21 protection), 52nd Amendment 1985 (Tenth Schedule Anti-Defection Law), 61st Amendment 1988 (voting age reduced from 21 to 18), 73rd and 74th Amendments 1992 (Panchayati Raj and Municipalities), 86th Amendment 2002 (Right to Education Article 21A), 91st Amendment 2003 (15 percent council ceiling), 99th Amendment 2014 (NJAC), 101st Amendment 2016 (GST), 102nd Amendment 2018 (NCBC constitutional status), 103rd Amendment 2019 (10 percent EWS reservation), 104th Amendment 2019 (SC/ST reservation extension, Anglo-Indian nomination ended), 105th Amendment 2021 (restoring states power to identify SEBCs), and 106th Amendment 2023 (Nari Shakti Vandan Adhiniyam: 33 percent women reservation in Lok Sabha and State Assemblies).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Appendix I: Constitutional Amendments, pp. 1100-1150)
- Ministry of Law and Justice, Government of India: Official Text of Constitutional Amendment Acts

## Tasks

<task type="auto">
  <name>Constitutional Amendments Master Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-amendments-1-to-106.md
  </files>
  <action>
    Extract all facts on landmark amendments:
    1. 1st Amendment (1951): Added Ninth Schedule to protect land reform laws from judicial review; added 3 grounds of restriction to free speech (public order, friendly relations with foreign states, incitement to an offence); validated abolition of zamindari.
    2. 7th Amendment (1956): Implemented States Reorganization Commission recommendations; abolished categorization of states into Part A, B, C, D; introduced 14 states and 6 UTs; provided for establishment of common High Courts; provided for appointment of additional and acting judges.
    3. 24th, 25th, 26th Amendments (1971):
       - 24th: Affirmed Parliament's power to amend any part of Constitution; made President's assent compulsory on amendment bills.
       - 25th: Curtailed right to property; added Article 31C protecting laws giving effect to Articles 39(b) and (c) from Articles 14 and 19.
       - 26th: Abolished privy purses and privileges of former rulers of princely states.
    4. 42nd Amendment (1976 - "Mini-Constitution"): Added "Socialist", "Secular", "Integrity" to Preamble; added Part IVA (Fundamental Duties, Art 51A); added Part XIVA (Tribunals, Arts 323A/323B); shifted 5 subjects from State List to Concurrent List; extended duration of Lok Sabha and State Assemblies from 5 to 6 years; barred judicial review of constitutional amendments (Art 368(4)/(5)).
    5. 44th Amendment (1978): Restored 5-year tenure of Lok Sabha/Assemblies; replaced "internal disturbance" with "armed rebellion" in Art 352; mandated written Cabinet advice for National Emergency; prohibited suspension of Arts 20 and 21 during emergency; removed Right to Property from Fundamental Rights (Art 19(1)(f) and Art 31) and made it an ordinary legal right under Article 300A in Part XII.
    6. 52nd Amendment (1985): Added Tenth Schedule (Anti-Defection Law); disqualified MPs/MLAs for defection.
    7. 61st Amendment (1988): Reduced voting age for Lok Sabha and State Legislative Assembly elections from 21 years to 18 years by amending Article 326.
    8. 73rd & 74th Amendments (1992): Constitutionalized Panchayati Raj (Part IX, 11th Schedule) and Municipalities (Part IXA, 12th Schedule).
    9. 86th Amendment (2002): Added Article 21A making elementary education a Fundamental Right for children aged 6 to 14; amended Article 45 in DPSP; added 11th Fundamental Duty under Article 51A(k).
    10. 91st Amendment (2003): Capped size of Council of Ministers to 15% of Lok Sabha / Legislative Assembly (minimum 12 in states); disqualified defectors from holding remunerative political posts; removed exemption for split of one-third members in Tenth Schedule.
    11. 101st to 106th Recent Amendments:
       - 101st (2016): Introduced Goods and Services Tax (GST, Arts 246A, 269A, 279A).
       - 102nd (2018): Conferred constitutional status on National Commission for Backward Classes (NCBC, Art 338B).
       - 103rd (2019): Provided 10% reservation for Economically Weaker Sections (EWS) in civil posts and education (Arts 15(6) and 16(6)).
       - 104th (2019): Extended reservation of seats for SCs and STs in Lok Sabha and State Assemblies for 10 years (till 2030, Art 334); abolished reservation of seats for Anglo-Indians by nomination.
       - 105th (2021): Restored power of State Governments to identify and specify Socially and Educationally Backward Classes (SEBCs).
       - 106th (2023 - Nari Shakti Vandan Adhiniyam): Reserved one-third (33%) of all seats for women in Lok Sabha, State Legislative Assemblies, and Delhi Assembly (Arts 330A, 332A, 334A) for 15 years, effective post-delimitation.
    Catalog with Fact IDs F-AMEND-001 through F-AMEND-085.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-amendments-1-to-106.md
  </verify>
  <done>
    keymap-amendments-1-to-106.md created with over 80 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Major Amendments Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-10-amendments-review/ch-12/00-major-amendments-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: The Transformative Amendments Timeline & Constitutional Shifts SVG (viewBox="0 0 1250 700", Chronological ribbon highlighting 1st, 7th, 42nd, 44th, 73rd, 86th, 91st, 101st, 103rd, 106th Amendments with key statutory badges).
    3. Model Answers: 3-markers (44th Amendment Article 300A transition, 61st Amendment Article 326 change, 104th Amendment Anglo-Indian termination), 5-markers (Comparison between 42nd and 44th Amendments in restoring constitutional balance, Salient features of 106th Constitutional Amendment Act 2023), 11-markers ("The amendment process of the Indian Constitution has demonstrated remarkable adaptability in accommodating socio-economic aspirations without eroding the core constitutional framework." Trace the evolution of major transformational amendments from 1951 to 2023).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-10-amendments-review/ch-12/00-major-amendments-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

