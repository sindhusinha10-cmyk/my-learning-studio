---
phase: 7
plan: 2
wave: 2
gap_closure: false
---

# Plan 7.2: Inter-State Relations & River Water Disputes (Chapter 15)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 15: Inter-State Relations (Articles 261 to 263, 301 to 307). Covers Inter-State Water Disputes (Article 262, Inter-State River Water Disputes Act 1956, exclusion of Supreme Court original jurisdiction, Cauvery/Krishna/Godavari tribunals, Inter-State River Water Disputes (Amendment) Bill), Inter-State Council (Article 263, Sarkaria Commission recommendations, set up 1990 by V.P. Singh Government, composition and functions), Public Acts, Records and Judicial Proceedings (Article 261 Full Faith and Credit clause), Inter-State Trade and Commerce (Articles 301-307, freedom of trade and reasonable restrictions), and Zonal Councils (Statutory bodies under States Reorganization Act 1956: Northern, Central, Eastern, Western, Southern + North-Eastern Council Act 1971; Union Home Minister as common Chairman; MP in Central Zonal Council).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapter 15, pp. 195-208)
- Constitution of India (Articles 261 to 263, 301 to 307)
- States Reorganization Act 1956 (Section 15 to 22)

## Tasks

<task type="auto">
  <name>Inter-State Relations Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-15-interstate-relations.md
  </files>
  <action>
    Extract all constitutional, statutory, and institutional facts:
    1. Inter-State Water Disputes (Art 262):
       - Parliament may by law provide for adjudication of any dispute with respect to use, distribution or control of waters of inter-state rivers.
       - Article 262(2): Parliament may exclude Supreme Court and all other courts from exercising jurisdiction.
       - Inter-State River Water Disputes Act 1956: Central government constitutes ad-hoc tribunal upon request by state government; decision of tribunal is final and binding; has the force of an order of the Supreme Court.
       - Key river tribunals: Krishna (1969, 2004), Godavari (1969), Narmada (1969 - MP/Gujarat/Maharashtra/Rajasthan award 1979), Cauvery (1990), Ravi-Beas (1986), Mahanadi (2018).
    2. Inter-State Council (Art 263):
       - Constitutional body, set up by Presidential Order on recommendation of Sarkaria Commission in 1990.
       - Composition: Prime Minister (Chairman), Chief Ministers of all States, Chief Ministers of UTs with legislative assemblies, Administrators of UTs without assemblies, Governors of States under President's Rule, and 6 Union Cabinet Ministers nominated by PM.
       - Advisory body; investigates and discusses subjects of common interest; meets thrice a year (standing committee chaired by Union Home Minister).
    3. Public Acts & Full Faith and Credit (Art 261):
       - Full faith and credit shall be given throughout India to public acts, records, and judicial proceedings of the Union and every State.
       - Final judgments/orders of civil courts are executable anywhere within India.
    4. Zonal Councils:
       - STATUTORY, NOT constitutional bodies (created by States Reorganization Act 1956).
       - 5 Zones: Northern (HQ New Delhi), Central (HQ Prayagraj/Allahabad - includes Madhya Pradesh, Uttar Pradesh, Uttarakhand, Chhattisgarh), Eastern (HQ Kolkata), Western (HQ Mumbai), Southern (HQ Chennai).
       - North-Eastern Council created separately by North-Eastern Council Act 1971 (8 states: Assam, Manipur, Mizoram, Nagaland, Meghalaya, Tripura, Arunachal Pradesh, Sikkim added 2002).
       - Chairman of all Zonal Councils: Union Home Minister. Vice-Chairman: Chief Ministers of member states by rotation for one year.
    Catalog with Fact IDs F-15-001 through F-15-045.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-15-interstate-relations.md
  </verify>
  <done>
    keymap-15-interstate-relations.md created with over 45 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Inter-State Relations Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-07-federal-emergency/ch-15/00-interstate-relations-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: Inter-State Cooperation Mechanisms & Water Tribunal Dispute Pipeline SVG (viewBox="0 0 1150 650", Article 262 Tribunal flow vs Article 263 Council structure vs 5 Zonal Councils Map).
    3. Model Answers: 3-markers (Article 262 court exclusion bar, Central Zonal Council composition, Full Faith and Credit clause Art 261), 5-markers (Composition and constitutional mandate of Inter-State Council under Art 263, Statutory status and functioning of Zonal Councils), 11-markers ("Inter-state water disputes test the cooperative fabric of Indian federalism." Analyze the statutory and constitutional mechanisms for resolution of river disputes and suggest institutional reforms).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-07-federal-emergency/ch-15/00-interstate-relations-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

