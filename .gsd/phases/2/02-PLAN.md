---
phase: 2
plan: 2
wave: 2
gap_closure: false
---

# Plan 2.2: Chapters 03 & 04 Blueprint Architecture (Salient Features & Preamble)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 03: Salient Features of the Constitution and Chapter 04: Preamble to the Constitution. Covers structural, philosophical, and political borrowing from global constitutions, federalism with unitary bias, fundamental rights vs DPSP synthesis, judicial review vs parliamentary sovereignty, and the Preamble as part of the Basic Structure (Berubari 1960, Kesavananda Bharati 1973, LIC of India 1995, 42nd Amendment 1976).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapters 3 and 4, pp. 52-80)
- Landmark Supreme Court Judgments (Kesavananda Bharati v. State of Kerala 1973)
- Constitution of India Preamble text

## Tasks

<task type="auto">
  <name>Chapter 03 & 04 Source Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-03-04.md
  </files>
  <action>
    Extract all facts from Laxmikanth Chapters 3 and 4:
    1. Salient Features: Lengthiest written constitution, blend of rigidity and flexibility (Article 368), federal system with unitary bias (K.C. Wheare "quasi-federal"), parliamentary form of government (Westminster model vs presidential), synthesis of parliamentary sovereignty and judicial supremacy, integrated and independent judiciary, fundamental rights, DPSP, fundamental duties, secular state, universal adult suffrage, single citizenship, independent bodies, emergency provisions, three-tier government (73rd/74th Amendments).
    2. Borrowed sources: GOI Act 1935 (structural chassis), Britain (parliamentary, rule of law, legislative procedure, single citizenship, cabinet), USA (fundamental rights, judicial review, impeachment, removal of judges), Ireland (DPSP, nomination of RS members, election of President), Canada (federation with strong Centre, residuary powers), Australia (concurrent list, joint sitting), Germany (suspension of FRs during emergency), USSR (fundamental duties, socialist ideals), France (republic, liberty/equality/fraternity), South Africa (amendment procedure), Japan (procedure established by law).
    3. Preamble text: "WE, THE PEOPLE OF INDIA... SOVEREIGN SOCIALIST SECULAR DEMOCRATIC REPUBLIC... JUSTICE, LIBERTY, EQUALITY, FRATERNITY".
    4. 42nd Amendment 1976: Added Socialist, Secular, and Integrity.
    5. Case law: Berubari Union 1960 (Preamble not part of Constitution); Kesavananda Bharati 1973 (overruled Berubari, Preamble is an integral part of Constitution, subject to Article 368 without destroying basic structure); LIC of India 1995 (reaffirmed integral part).
    Catalog with Fact IDs F-03-001 to F-03-050 and F-04-001 to F-04-050.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-03-04.md
  </verify>
  <done>
    keymap-03-04.md created with over 80 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Salient Features & Preamble Atom Blueprints</name>
  <files>
    subjects/polity/01-blueprints/part-02-constituent-assembly/ch-03/00-salient-features-blueprint.md
    subjects/polity/01-blueprints/part-02-constituent-assembly/ch-04/00-preamble-blueprint.md
  </files>
  <action>
    Author atom blueprints with visual scaffolding:
    1. Chapter 03: Global Constitution Borrowing Matrix & Federal-Unitary Balance SVG.
    2. Chapter 04: Preamble Keyword Anatomy & Landmark Supreme Court Judgment Storyboard SVG (Berubari 1960 -> Kesavananda 1973 -> 42nd Amendment 1976).
    Include 45-second ballpoint sketches and model answers (3m, 5m, 11m) in each blueprint.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-02-constituent-assembly/ch-03/ subjects/polity/01-blueprints/part-02-constituent-assembly/ch-04/
  </verify>
  <done>
    Both blueprints authored with 3 visual options, text twins, sketches, and model answers.
  </done>
</task>

## Success Criteria
- [ ] Chapters 03 and 04 blueprints complete with SVG specs and model answers.
- [ ] Preamble landmark cases analyzed with full ratio decidendi.
- [ ] Zero dashes on all files.

