---
phase: 7
plan: 1
wave: 1
gap_closure: false
---

# Plan 7.1: Centre-State Relations (Chapter 14)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 14: Centre-State Relations (Part XI & XII, Articles 245 to 293). Covers Legislative Relations (territorial extent Art 245, subject-matter distribution under 7th Schedule Art 246: Union List 100 items, State List 61 items, Concurrent List 52 items, residuary powers in Parliament Art 248, 5 exceptional circumstances where Parliament legislates on State List: Arts 249, 250, 252, 253, 356, and Doctrine of Repugnancy Art 254), Administrative Relations (executive direction Arts 256/257, delegation of executive functions Art 258, All-India Services Art 312), Financial Relations (allocation of taxing powers, 101st Amendment GST Act 2016 Articles 246A, 269A, 279A, Finance Commission Art 280, grants-in-aid statutory Art 275 vs discretionary Art 282, borrowing powers Arts 292/293), and Commission recommendations (Sarkaria 1988, Punchhi 2010).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapter 14, pp. 165-194)
- Constitution of India (Parts XI & XII, Seventh Schedule)
- Landmark Supreme Court Judgments (Prafulla Kumar Mukherjee 1947, State of West Bengal v. Kesoram 2004, Mohit Minerals GST 2022)

## Tasks

<task type="auto">
  <name>Centre-State Relations Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-14-centre-state.md
  </files>
  <action>
    Extract all constitutional, judicial, and federal facts:
    1. Legislative Relations (Arts 245-255):
       - Territorial extent: Parliament has extraterritorial legislation power; States limited to state territory (Doctrine of Territorial Nexus).
       - Subject Matter: Union List (List I, originally 97, now 100); State List (List II, originally 66, now 61); Concurrent List (List III, originally 47, now 52 - 42nd Amendment transferred 5 subjects: education, forests, weights/measures, protection of wild animals/birds, administration of justice). Residuary powers with Centre (Article 248, borrowed from Canada, unlike US/Australia).
       - 5 Parliamentary overrides on State List:
         1. Rajya Sabha Resolution in National Interest (Art 249: 2/3rd present and voting, valid 1 year).
         2. National Emergency (Art 250: operates during emergency, ceases 6 months after expiry).
         3. Agreement by two or more States (Art 252: applies only to consenting states; amendable ONLY by Parliament).
         4. Implementing International Treaties (Art 253: Geneva, WTO, environmental pacts).
         5. President's Rule (Art 356).
       - Repugnancy (Art 254): Central law prevails over State law in Concurrent List; Exception: if State law received President's assent under Art 254(2), State law prevails in THAT state unless Parliament subsequently enacts a law.
    2. Administrative Relations (Arts 256-263):
       - Obligation of States: Art 256 (comply with Union laws); Art 257 (do not impede executive power of Union; directions for construction of national highways, military communications, protection of railways). Non-compliance triggers Art 365 (failure to comply with directions deemed failure of constitutional machinery under Art 356).
       - All-India Services: Art 312 (IAS, IPS, IFoS); created by Rajya Sabha resolution supported by 2/3rd majority.
    3. Financial Relations & GST (Arts 268-293):
       - 101st Amendment 2016: Introduced GST; Article 246A confers concurrent power to make laws on GST; Article 269A (IGST on interstate trade levied and collected by Centre, apportioned between Centre and States); Article 279A (GST Council chaired by Union Finance Minister, 1/3rd voting weight to Centre, 2/3rd to States, 3/4th majority required for decisions).
       - Finance Commission (Art 280): Quinquennial; recommends net proceeds distribution (vertical devolution) and allocation among states (horizontal devolution).
       - Grants-in-Aid: Statutory grants under Art 275 (charged on Consolidated Fund on FC recommendation); Discretionary grants under Art 282.
    Catalog with Fact IDs F-14-001 through F-14-080.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-14-centre-state.md
  </verify>
  <done>
    keymap-14-centre-state.md created with over 80 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Centre-State Relations Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-07-federal-emergency/ch-14/00-centre-state-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: The Federal Division of Powers & 5-Key Parliamentary Override Stepper SVG (viewBox="0 0 1200 700", 7th Schedule 3 Lists + Arts 249, 250, 252, 253, 356 + GST Council 279A decision matrix).
    3. Model Answers: 3-markers (Residuary Powers under Art 248, Article 249 procedure, Article 365 sanction), 5-markers (Five circumstances when Parliament legislates on State List, GST Council voting architecture under Art 279A), 11-markers ("Indian federalism is a sui generis structure with an indestructible Union of destructible States." Critically evaluate the legislative and financial relations between the Centre and States with special reference to recent fiscal developments).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-07-federal-emergency/ch-14/00-centre-state-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

