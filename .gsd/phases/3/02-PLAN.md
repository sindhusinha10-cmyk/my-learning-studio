---
phase: 3
plan: 2
wave: 2
gap_closure: false
---

# Plan 3.2: Directive Principles of State Policy & Fundamental Duties (Chapters 08 & 09)

## Objective
Author the exhaustive source keymap, relational hierarchy, and atom blueprints for Chapter 08: Directive Principles of State Policy (Part IV, Articles 36 to 51) and Chapter 09: Fundamental Duties (Part IVA, Article 51A). Covers DPSP classification (Socialistic, Gandhian, Liberal-Intellectual), legal enforceability and judicial reconciliation with Fundamental Rights (Champakam Dorairajan, Golaknath, Kesavananda, Minerva Mills), 42nd and 44th Amendment additions, and the 11 Fundamental Duties recommended by the Swaran Singh Committee and Verma Committee.

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapters 8 and 9, pp. 156-180)
- Granville Austin, The Indian Constitution: Cornerstone of a Nation (The Conscience of the Constitution)
- Landmark Supreme Court Judgments (Minerva Mills v. Union of India 1980)

## Tasks

<task type="auto">
  <name>DPSP & Fundamental Duties Source Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-08-09-dpsp-duties.md
  </files>
  <action>
    Extract all facts from Laxmikanth Chapters 8 and 9:
    1. DPSP Nature: Borrowed from Irish Constitution (1937), Instrument of Instructions (GOI Act 1935), non-justiciable (Article 37), novel feature (Dr. Ambedkar), conscience of the Constitution (Granville Austin).
    2. Tripartite Classification:
       - Socialistic: Arts 38 (social order/welfare), 39 (equal livelihood, distribution of material resources, prevention of concentration of wealth, equal pay), 39A (free legal aid), 41 (right to work/education/public assistance), 42 (just and humane conditions/maternity relief), 43 (living wage), 43A (worker participation in management), 47 (nutrition and standard of living).
       - Gandhian: Arts 40 (Village Panchayats), 43 (cottage industries), 43B (cooperative societies - 97th Amendment), 46 (educational/economic interests of SCs/STs), 47 (prohibition of intoxicating drinks/drugs), 48 (prohibit slaughter of cows/calves).
       - Liberal-Intellectual: Arts 44 (Uniform Civil Code), 45 (early childhood care/education), 48 (modern agriculture/animal husbandry), 48A (environment/forests/wildlife), 49 (monuments of national importance), 50 (separation of judiciary from executive), 51 (international peace and security).
    3. Amendments: 42nd Amendment 1976 added Arts 39, 39A, 43A, 48A; 44th Amendment 1978 added Art 38(2) (minimize inequalities in income); 86th Amendment 2002 changed Art 45 subject matter; 97th Amendment 2011 added Art 43B.
    4. Conflict with Fundamental Rights: Champakam Dorairajan 1951 (FRs prevail); 25th Amendment 1971 (Art 31C saves laws giving effect to Art 39(b) and (c)); Minerva Mills 1980 (Harmony and balance between Part III and Part IV is part of Basic Structure).
    5. Fundamental Duties: Part IVA, Art 51A; USSR origin; Swaran Singh Committee (1976) recommendations; 42nd Amendment 1976 enacted 10 duties; 86th Amendment 2002 added 11th duty (education for children 6-14); Verma Committee (1999) legal provisions.
    Catalog with Fact IDs F-08-001 through F-08-050 and F-09-001 through F-09-030.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-08-09-dpsp-duties.md
  </verify>
  <done>
    keymap-08-09-dpsp-duties.md created with over 70 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author DPSP & Duties Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-03-rights-duties/ch-08/00-dpsp-master-blueprint.md
    subjects/polity/01-blueprints/part-03-rights-duties/ch-09/00-duties-master-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap for every cluster.
    2. Visual Anchor for DPSP: Minerva Mills Constitutional Balance Scale SVG (viewBox="0 0 1200 650", Bedrock of Balance between Part III and Part IV).
    3. Visual Anchor for Duties: 11-Spoke Civic Duty Wheel SVG (viewBox="0 0 1000 700").
    4. Model Answers: 3-markers (Uniform Civil Code, Minerva Mills ratio, Swaran Singh Committee), 5-markers (DPSP classification, Fundamental Duties enforceability), 11-markers (Reconciliation of Part III and Part IV).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-03-rights-duties/ch-08/00-dpsp-master-blueprint.md
    python tools/nodash.py subjects/polity/01-blueprints/part-03-rights-duties/ch-09/00-duties-master-blueprint.md
  </verify>
  <done>
    Both blueprint files validated with zero dashes.
  </done>
</task>

