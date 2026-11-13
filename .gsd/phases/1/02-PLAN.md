---
phase: 1
plan: 2
wave: 2
gap_closure: false
---

# Plan 1.2: Chapter 01C Blueprint Architecture (Crown Rule 1858 to 1947)

## Objective
Author the exhaustive source keymap, relational hierarchy, and atom blueprints for Chapter 01C: Crown Rule and Transfer of Power (1858 to 1947). Covers the Government of India Act 1858, Indian Councils Acts of 1861, 1892, and 1909 (Morley-Minto), the Government of India Acts of 1919 (Montagu-Chelmsford) and 1935, and the Indian Independence Act of 1947.

## Context
Load these files for context:
- .gsd/SPEC.md
- subjects/polity/00-source-vault/chapter-01b-cross-book-gap-analysis.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (pp. 29-37)
- polity/resource/Ghatna Chakra Preview Purvavlokan Polity 2026 (pp. 9-15)

## Tasks

<task type="auto">
  <name>Chapter 01C Source Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-01c.md
  </files>
  <action>
    Extract all statutory and constitutional facts from Laxmikanth 8e (pp. 29-37) and Ghatna Chakra (pp. 9-15):
    1. GOI Act 1858: Abolition of Board of Control and Court of Directors; Secretary of State for India (15-member council); Viceroy title (Lord Canning).
    2. Indian Councils Act 1861: Portfolio system (Canning 1859 statutory recognition); ordinance powers; non-official Indian members (Raja of Benaras, Maharaja of Patiala, Sir Dinkar Rao); restoration of Bombay/Madras legislative powers.
    3. Indian Councils Act 1892: Indirect election mechanism for non-officials; right to discuss budget and address questions to executive.
    4. Indian Councils Act 1909 (Morley-Minto): Direct elections to councils; separate electorates for Muslims (Lord Minto as Father of Communal Electorate); Satyendra Prasad Sinha first Indian in Viceroy Executive Council.
    5. GOI Act 1919: Dyarchy in provinces (Transferred vs Reserved subjects); bicameral central legislature; Central Public Service Commission (Lee Commission 1926).
    6. GOI Act 1935: All-India Federation (never materialized); provincial autonomy; dyarchy at Centre; 3 legislative lists; Federal Court 1937; Reserve Bank of India.
    7. Indian Independence Act 1947: Partition, termination of British suzerainty, Constituent Assemblies empowered as sovereign dominion legislatures.
    Catalog with unique Fact IDs F-01C-001 through F-01C-080 with confidence tiers.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-01c.md
  </verify>
  <done>
    keymap-01c.md exists with over 70 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Chapter 01C Atom Blueprints</name>
  <files>
    subjects/polity/01-blueprints/part-01/ch-01c/atoms/01C.1-crown-takeover-and-councils-1858-1892.md
    subjects/polity/01-blueprints/part-01/ch-01c/atoms/01C.2-communal-representation-and-dyarchy-1909-1919.md
    subjects/polity/01-blueprints/part-01/ch-01c/atoms/01C.3-federation-and-independence-1935-1947.md
  </files>
  <action>
    Write complete atom blueprints following the 4-pillar pedagogical architecture:
    1. 01C.1: 1858 Act for Good Government + 1861 & 1892 Councils Acts. Visual: Evolution of Legislative Councils Swimlane SVG.
    2. 01C.2: 1909 Morley-Minto Reforms + 1919 Montagu-Chelmsford Dyarchy. Visual: Provincial Dyarchy Mechanics Stepper SVG.
    3. 01C.3: 1935 Government of India Act Blueprint (Federal Court, 3 Lists, Autonomy) + 1947 Independence Act. Visual: The 1935 Federal Blueprint SVG.
    Include 45-second ballpoint sketches and full model answers (3m, 5m, 11m) in each atom.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-01/ch-01c/atoms/
  </verify>
  <done>
    All three atom blueprints authored with 3 visual options, text twins, sketches, and model answers.
  </done>
</task>

<task type="auto">
  <name>Chapter 01C Master Blueprint Synthesis</name>
  <files>
    subjects/polity/01-blueprints/part-01/ch-01c/00-chapter-01c-master-blueprint.md
  </files>
  <action>
    Synthesize Chapter 01C:
    1. Master Chronological Timeline (1858 to 1947).
    2. Mega Comparison Matrix (1858, 1861, 1892, 1909, 1919, 1935, 1947).
    3. Direct Article Bridge to the modern Constitution of India (Articles 123, 246, 300, 315, 324, 352-360).
    4. One-Page Revision Card for state exam preparation.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-01/ch-01c/00-chapter-01c-master-blueprint.md
  </verify>
  <done>
    00-chapter-01c-master-blueprint.md complete and clean of dashes.
  </done>
</task>

## Success Criteria
- [ ] Chapter 01C source map and all 3 atom blueprints complete.
- [ ] Direct article mapping linking 1935 Act to the 1950 Constitution.
- [ ] All files pass nodash check.

