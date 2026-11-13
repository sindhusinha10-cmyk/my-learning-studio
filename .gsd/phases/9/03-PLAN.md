---
phase: 9
plan: 3
wave: 2
gap_closure: false
---

# Plan 9.3: Scheduled & Tribal Areas (Chapter 41)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 41: Scheduled and Tribal Areas (Part X, Article 244 and 244A, Fifth and Sixth Schedules). Covers Fifth Schedule administration (applies to 10 states including Madhya Pradesh, declaration of scheduled areas by President, Governor's special legislative powers to direct that Acts of Parliament/State Legislature do NOT apply or apply with modifications, Tribes Advisory Council TAC), Sixth Schedule administration (applies to 4 North-Eastern states: Assam, Meghalaya, Tripura, Mizoram - AMTM; Autonomous District Councils ADCs and Regional Councils, law-making and judicial powers), comparison between Fifth and Sixth Schedules, and Madhya Pradesh tribal areas (Fifth Schedule districts in MP: Jhabua, Alirajpur, Mandla, Dindori, Barwani, Dhar, Khargone, Chhindwara, Betul, Shahdol, Anuppur).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapter 41, pp. 575-584)
- Constitution of India (Part X, Fifth & Sixth Schedules)
- Landmark Supreme Court Judgments (Samatha v. State of Andhra Pradesh 1997 on tribal land transfer)

## Tasks

<task type="auto">
  <name>Scheduled & Tribal Areas Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-41-scheduled-tribal-areas.md
  </files>
  <action>
    Extract all constitutional, statutory, and MP-specific facts:
    1. Article 244:
       - 244(1): Provisions of Fifth Schedule apply to administration and control of Scheduled Areas and Scheduled Tribes in any State OTHER than Assam, Meghalaya, Tripura, and Mizoram.
       - 244(2): Provisions of Sixth Schedule apply to administration of tribal areas in Assam, Meghalaya, Tripura, and Mizoram (AMTM).
    2. Fifth Schedule Administration (10 States: AP, Telangana, Jharkhand, Chhattisgarh, MP, Rajasthan, Gujarat, Maharashtra, Odisha, HP):
       - Declaration: President has power to declare an area as Scheduled Area, alter boundaries, or revoke declaration (in consultation with Governor).
       - Executive Power: Executive power of Union extends to giving directions to State regarding administration of these areas. Governor submits annual report to President.
       - Governor's Legislative Discretion: Governor may direct that any Act of Parliament or State Legislature shall NOT apply to a Scheduled Area, or apply with exceptions/modifications; Governor can make regulations prohibiting/restricting transfer of land by/among ST members and regulating business of money-lending (regulations require Presidential assent).
       - Tribes Advisory Council (TAC): Constituted in each state having scheduled areas (and if President directs, in states having STs but no scheduled areas); max 20 members, of which 3/4th shall be ST representatives in State Legislative Assembly.
    3. Sixth Schedule Administration (AMTM: 10 Autonomous District Councils):
       - Creation of Autonomous Districts and Autonomous Regions; Governor empowered to organize and re-organize districts.
       - District Council: Max 30 members (4 nominated by Governor, 26 elected on adult franchise for 5-year term).
       - Legislative Powers: ADCs can make laws on land, forests (other than reserved), canal water, shifting cultivation, village committees, inheritance, marriage/divorce, social customs (laws require Governor's assent).
       - Judicial Powers: ADCs can constitute village councils or courts for trial of suits/cases between ST members (High Court jurisdiction specified by Governor).
       - Regulatory: License or lease for extraction of minerals; assess and collect land revenue and taxes.
    4. Samatha Judgment (1997): Supreme Court held that mining leases granted to non-tribals or private companies in Scheduled Areas are null and void under the Fifth Schedule; tribal land cannot be leased to non-tribal entities.
    5. Madhya Pradesh Fifth Schedule Context:
       - Full Scheduled Districts: Jhabua, Alirajpur, Mandla, Dindori, Barwani.
       - Partially Scheduled Districts: Dhar, West Nimar (Khargone), East Nimar (Khandwa), Ratlam, Chhindwara, Seoni, Balaghat, Betul, Hoshangabad, Shahdol, Anuppur, Umaria, Sidhi, Sheopur.
       - MP Tribes Advisory Council chaired by Chief Minister.
    Catalog with Fact IDs F-41-001 through F-41-050.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-41-scheduled-tribal-areas.md
  </verify>
  <done>
    keymap-41-scheduled-tribal-areas.md created with over 50 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Scheduled & Tribal Areas Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-09-local-governance/ch-41/00-tribal-areas-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: Fifth Schedule vs Sixth Schedule Comparative Architecture & MP Scheduled Districts Map SVG (viewBox="0 0 1200 700", TAC 20-member rule vs ADC 30-member rule, Governor powers contrast, Samatha doctrine badge).
    3. Model Answers: 3-markers (Article 244(1) vs 244(2), Tribes Advisory Council composition, Samatha judgment 1997 ratio), 5-markers (Powers of Governor in Fifth Schedule areas, Powers and functions of Autonomous District Councils under Sixth Schedule), 11-markers ("The Fifth and Sixth Schedules represent an extraordinary constitutional experiment in asymmetric autonomy for indigenous tribal populations." Critically evaluate the constitutional mechanisms, implementation gaps, and tribal governance challenges with reference to Madhya Pradesh).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-09-local-governance/ch-41/00-tribal-areas-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

