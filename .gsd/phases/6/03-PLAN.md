---
phase: 6
plan: 3
wave: 2
gap_closure: false
---

# Plan 6.3: Tribunals & Alternative Dispute Resolution (Part XIVA & ADR)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Tribunals (Part XIVA, Articles 323A and 323B) and Alternative Dispute Resolution (Lok Adalats, Legal Services Authorities Act 1987, NALSA, Gram Nyayalayas Act 2008, Family Courts Act 1984). Covers 42nd Amendment 1976 insertion of Part XIVA (Swaran Singh Committee recommendations), Administrative Tribunals Act 1985 (CAT and SATs), L. Chandra Kumar v. Union of India (1997) landmark judgment restoring judicial review of High Courts under Articles 226/227, Lok Adalats statutory status, non-appealability of Lok Adalat awards, and Gram Nyayalayas mobile courts in rural India.

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapter 36, pp. 505-520)
- Landmark Supreme Court Judgments (L. Chandra Kumar 1997, Rojer Mathew 2019)
- Legal Services Authorities Act 1987 & Gram Nyayalayas Act 2008

## Tasks

<task type="auto">
  <name>Tribunals & ADR Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-tribunals-adr.md
  </files>
  <action>
    Extract all statutory and constitutional facts:
    1. Part XIVA (42nd Amendment 1976):
       - Article 323A: Administrative Tribunals (established only by Parliament; for public service recruitment/conditions; one at Centre CAT, one for each State SAT).
       - Article 323B: Tribunals for other matters (taxation, foreign exchange, industrial disputes, land reforms, ceiling on urban property, elections to Parliament/State legislatures, foodstuffs, rent); can be established by BOTH Parliament and State Legislatures.
    2. Administrative Tribunals Act 1985: CAT principal bench at New Delhi; guided by principles of natural justice, NOT bound by Code of Civil Procedure 1908.
    3. Landmark Case L. Chandra Kumar (1997): Supreme Court held that judicial review under Articles 226/227 (High Court) and Article 32 (Supreme Court) is an integral part of Basic Structure; tribunals are supplemental, not substitutional to High Courts; appeals from tribunals MUST lie before a Division Bench of the concerned High Court before approaching Supreme Court under Article 136.
    4. Lok Adalats & NALSA:
       - Legal Services Authorities Act 1987: Statutory status to Lok Adalats; NALSA (National Legal Services Authority, CJI Patron-in-Chief); Free legal aid under Article 39A.
       - Composition: Sitting or retired judicial officers + social workers/lawyers.
       - Jurisdiction: Compoundable criminal offenses, motor accident claims, matrimonial disputes, property disputes; NO jurisdiction over non-compoundable criminal cases.
       - Award: Deemed to be a decree of a civil court; final and binding on all parties; NO APPEAL lies against an award of Lok Adalat to any court.
    5. Gram Nyayalayas Act 2008: Mobile rural courts presided over by Nyayadhikari (appointed by State Government in consultation with High Court; same salary/powers as Judicial Magistrate First Class); summary criminal trials and civil suits; guided by natural justice.
    Catalog with Fact IDs F-36-001 through F-36-045.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-tribunals-adr.md
  </verify>
  <done>
    keymap-tribunals-adr.md created with over 45 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Tribunals & ADR Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-06-judiciary/ch-36/00-tribunals-adr-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: Article 323A vs 323B & L. Chandra Kumar Judicial Review Architecture SVG (viewBox="0 0 1100 650", Tribunal to Division Bench HC to SC appeal ladder; Lok Adalat non-appealable award flow).
    3. Model Answers: 3-markers (Article 323A vs 323B, L. Chandra Kumar ratio, Lok Adalat award finality), 5-markers (Salient features and benefits of Lok Adalats, Gram Nyayalayas Act 2008 provisions), 11-markers ("Tribunals in India were intended to reduce judicial pendency, but the judicial review mechanism established by L. Chandra Kumar reinstated High Court oversight." Critically evaluate the constitutional validity, structure, and effectiveness of administrative tribunals in India).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-06-judiciary/ch-36/00-tribunals-adr-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

