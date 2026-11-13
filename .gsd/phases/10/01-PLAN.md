---
phase: 10
plan: 1
wave: 1
gap_closure: false
---

# Plan 10.1: Amendment of the Constitution (Chapter 10)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 10: Amendment of the Constitution (Part XX, Article 368). Covers constituent power vs ordinary legislative power, procedure under Article 368 (initiation in either House, no prior recommendation of President, passed by special majority in each House separately, no joint sitting, ratification by not less than half state legislatures by simple majority for federal provisions, mandatory presidential assent via 24th Amendment 1971), three types of amendments (by simple majority outside Art 368, by special majority under Art 368, by special majority + state ratification under Art 368), and criticisms of the amendment procedure.

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapter 10, pp. 135-144)
- Constitution of India (Part XX, Article 368)
- Constituent Assembly Debates (Dr. B.R. Ambedkar on flexible rigidity)

## Tasks

<task type="auto">
  <name>Amendment Procedure Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-10-amendment-procedure.md
  </files>
  <action>
    Extract all constitutional and procedural facts:
    1. Constitutional Basis: Borrowed from Constitution of South Africa; Part XX contains only one article: Article 368.
    2. Procedure under Article 368:
       - Initiated ONLY by introduction of bill in either House of Parliament; CANNOT be initiated in State Legislatures.
       - Can be introduced by a minister or private member; does NOT require prior recommendation of President.
       - Must be passed in EACH House separately by a special majority: majority of total membership of the House AND majority of not less than 2/3rd members present and voting.
       - NO provision for a Joint Sitting in case of disagreement between the two Houses (unlike ordinary bills).
       - Federal provisions require ratification by legislatures of not less than HALF of the States by SIMPLE MAJORITY before presented to President.
       - President MUST give assent; 24th Amendment Act 1971 made presidential assent mandatory ("shall give his assent").
    3. Three Types of Amendments:
       - Type 1: By Simple Majority of Parliament (outside Art 368): Admission/formation of new states (Arts 2/3), abolition/creation of legislative councils (Art 169), use of official language, citizenship acquisition/termination, 5th and 6th Schedules administration, quorum, salaries/allowances of MPs.
       - Type 2: By Special Majority of Parliament (under Art 368): Fundamental Rights (Part III), Directive Principles of State Policy (Part IV), and all other provisions not covered by Types 1 and 3.
       - Type 3: By Special Majority of Parliament and State Ratification (under Art 368): Election of President (Arts 54/55), extent of executive power of Union and States (Arts 73/162), Supreme Court and High Courts (Part V Ch IV, Part VI Ch V), distribution of legislative powers (7th Schedule), representation of states in Parliament, Article 368 itself.
    Catalog with Fact IDs F-10-001 through F-10-045.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-10-amendment-procedure.md
  </verify>
  <done>
    keymap-10-amendment-procedure.md created with over 45 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Amendment Procedure Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-10-amendments-review/ch-10/00-amendment-procedure-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: The Tri-Track Amendment Pipeline SVG (viewBox="0 0 1200 680", Simple Majority Track vs Special Majority Track vs Special Majority + 50% State Ratification Track; 24th Amendment mandatory assent badge; No Joint Sitting barrier).
    3. Model Answers: 3-markers (Mandatory Presidential Assent under 24th Amendment, Article 368 South African origin, Federal provisions requiring state ratification), 5-markers (Procedure for constitutional amendment under Article 368, Provisions amendable by simple majority outside Art 368), 11-markers ("The Indian Constitution is neither purely rigid like the American Constitution nor purely flexible like the British Constitution, but a synthesis of both." Critically analyze the amendment procedure under Article 368 with landmark constitutional cases).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-10-amendments-review/ch-10/00-amendment-procedure-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

