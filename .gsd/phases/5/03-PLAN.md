---
phase: 5
plan: 3
wave: 3
gap_closure: false
---

# Plan 5.3: Special Provisions for Some States (Chapter 33)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 33: Special Provisions for Some States (Part XXI, Articles 371 to 371J). Covers asymmetric federalism in India, historical evolution and abrogation of Article 370 & 35A (Constitution Application to Jammu and Kashmir Orders 2019, Supreme Court ruling In Re Article 370 (2023)), and special statutory/developmental boards across Maharashtra & Gujarat (371), Nagaland (371A), Assam (371B), Manipur (371C), Andhra Pradesh & Telangana (371D & 371E), Sikkim (371F - 36th Amendment 1975), Mizoram (371G), Arunachal Pradesh (371H), Goa (371-I), and Karnataka-Hyderabad region (371J - 98th Amendment 2012).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapter 37, pp. 515-532)
- Constitution of India (Part XXI, Articles 370 to 371J)
- Supreme Court Constitution Bench Judgment: In Re Article 370 of the Constitution (December 2023)

## Tasks

<task type="auto">
  <name>Special Provisions Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-33-special-provisions-states.md
  </files>
  <action>
    Extract all constitutional provisions:
    1. Asymmetric Federalism: Designed to meet aspirations of backward regions, protect cultural/customary rights of tribal populations, and maintain law and order.
    2. Article 371 Series Mapping:
       - 371: Maharashtra (Vidarbha, Marathwada) and Gujarat (Saurashtra, Kutch) development boards.
       - 371A: Nagaland (13th Amendment 1962: Acts of Parliament regarding Naga religious/social practices, customary law, land ownership do NOT apply without Naga Assembly resolution; Governor has special responsibility for law and order).
       - 371B: Assam (22nd Amendment 1969: Committee of Assembly consisting of members from tribal areas).
       - 371C: Manipur (27th Amendment 1971: Committee of Assembly from Hill Areas).
       - 371D & 371E: Andhra Pradesh and Telangana (32nd Amendment 1973: equitable opportunities in public employment and education; Central University in AP).
       - 371F: Sikkim (36th Amendment 1975: full statehood; Governor has special responsibility for peace and equitable socio-economic advancement).
       - 371G: Mizoram (53rd Amendment 1986: protection of Mizo religious/social customs and land).
       - 371H: Arunachal Pradesh (55th Amendment 1986: Governor has special responsibility for law and order).
       - 371-I: Goa (56th Amendment 1987: minimum 30 members in Assembly).
       - 371J: Karnataka (98th Amendment 2012: Hyderabad-Karnataka region backward districts board and reservation).
    3. Article 370 Abrogation: Presidential Order C.O. 272 (5 Aug 2019) and C.O. 273 (6 Aug 2019); J&K Reorganization Act 2019 created UT of J&K (with legislature) and UT of Ladakh (without legislature); Supreme Court 5-judge bench unanimously upheld the abrogation in December 2023, ruling that Article 370 was a temporary provision and J&K did not retain sovereignty upon accession.
    Catalog with Fact IDs F-33-001 through F-33-040.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-33-special-provisions-states.md
  </verify>
  <done>
    keymap-33-special-provisions-states.md created with over 40 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Special Provisions Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-05-state-government/ch-33/00-special-provisions-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: Indian Asymmetric Federalism Map & Article 371 Matrix SVG (viewBox="0 0 1100 680", Interactive geographic/state lookup cards for 371 to 371J).
    3. Model Answers: 3-markers (Article 371A Naga protection, Article 371F Sikkim admission, Article 371J Hyderabad-Karnataka), 5-markers (Asymmetric federalism features under Article 371, Summary of Supreme Court verdict on Article 370 in 2023), 11-markers ("Indian federalism is characterized by asymmetrical arrangements tailored to historical and ethnic realities." Discuss this statement with special reference to Articles 371 to 371J).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-05-state-government/ch-33/00-special-provisions-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

