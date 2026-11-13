---
phase: 9
plan: 2
wave: 2
gap_closure: false
---

# Plan 9.2: Municipalities & Urban Local Governance (Chapter 39)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 39: Municipalities (Part IXA, Articles 243P to 243ZG, 12th Schedule: 18 functional items). Covers 74th Constitutional Amendment Act 1992 (came into force 1 June 1993), three types of urban local bodies (Nagar Panchayat for transitional area, Municipal Council / Nagar Palika for smaller urban area, Municipal Corporation / Nagar Nigam for larger urban area), composition and wards committees, reservation of seats (1/3rd women, SC/ST proportion, MP 50 percent reservation), District Planning Committee (Article 243ZD) and Metropolitan Planning Committee (Article 243ZE), 8 types of urban governments in India, and Madhya Pradesh Urban Governance nuances (MP Municipal Corporation Act 1956, MP Municipalities Act 1961, direct vs indirect Mayor elections evolution).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapter 39, pp. 561-584)
- Constitution of India (Part IXA, Twelfth Schedule)
- Madhya Pradesh Municipal Corporation Act, 1956

## Tasks

<task type="auto">
  <name>Municipalities Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-39-municipalities.md
  </files>
  <action>
    Extract all constitutional, statutory, and MP-specific facts:
    1. Historical Evolution: First municipal corporation in India set up at Madras in 1688; Bombay and Calcutta corporations set up in 1726; Lord Ripon's Resolution of 1882 (Magna Carta of Local Self-Government in India).
    2. 74th Constitutional Amendment Act 1992: Added Part IXA (Arts 243P-243ZG) and Twelfth Schedule (18 functional items).
    3. Types of Municipalities (Art 243Q):
       - Nagar Panchayat: Transitional area (rural to urban).
       - Municipal Council (Nagar Palika Parishad): Smaller urban area.
       - Municipal Corporation (Nagar Nigam): Larger urban area.
    4. Planning Committees:
       - District Planning Committee (DPC - Art 243ZD): Consolidates plans prepared by Panchayats and Municipalities in district; 4/5th members elected by and from elected members of Zila Panchayat and Municipalities.
       - Metropolitan Planning Committee (MPC - Art 243ZE): Metropolitan area with population of 10 Lakh or more; 2/3rd members elected by elected members of Municipalities and chairpersons of Panchayats.
    5. Eight Types of Urban Local Bodies: Municipal Corporation, Municipality, Notified Area Committee, Town Area Committee, Cantonment Board (Cantonments Act 2006, Ministry of Defence control), Township, Port Trust, Special Purpose Agency.
    6. Madhya Pradesh Urban Nuances:
       - 16 Municipal Corporations (Nagar Nigam) in Madhya Pradesh.
       - Direct vs Indirect Mayor Elections: MP pioneered direct election of Mayors by citizens (Right to Recall introduced in 1999); later shifted between direct and indirect systems by state amendments.
       - 50 percent reservation for women in all urban local bodies since 2007.
    Catalog with Fact IDs F-39-001 through F-39-050.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-39-municipalities.md
  </verify>
  <done>
    keymap-39-municipalities.md created with over 50 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Municipalities Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-09-local-governance/ch-39/00-municipalities-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: Urban Governance Triad & Planning Committees Architecture SVG (viewBox="0 0 1150 650", 3 Municipal Tiers vs DPC 243ZD / MPC 243ZE composition vs 8 Urban Types).
    3. Model Answers: 3-markers (Lord Ripon Resolution 1882, Article 243ZD DPC composition, Cantonment Board administrative control), 5-markers (Salient features of 74th Amendment Act 1992, Role and structure of District Planning Committee), 11-markers ("Urbanization in India is accelerating, but municipal governments lack functional autonomy, fiscal resources, and managerial capacity." Critically evaluate the working of urban local governance with special focus on Madhya Pradesh).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-09-local-governance/ch-39/00-municipalities-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

