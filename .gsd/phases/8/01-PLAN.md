---
phase: 8
plan: 1
wave: 1
gap_closure: false
---

# Plan 8.1: Constitutional Bodies (Chapters 42 to 49)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Constitutional Bodies: Election Commission of India (Article 324, Chief Election Commissioner and other Election Commissioners (Appointment, Conditions of Service and Term of Office) Act 2023, Anoop Baranwal 2023 verdict), Union Public Service Commission & State PSC / MPPSC (Articles 315 to 323, MPPSC Indore, First Chairman D.B. Rege), Finance Commission of India (Article 280, 15th & 16th Finance Commissions), Comptroller and Auditor General of India (Articles 148 to 151, guardian of the public purse, bulwarks of democratic system), Attorney General of India (Article 76) & Advocate General of State (Article 165), Special Officer for Linguistic Minorities (Article 350B), and National Commissions for SC (Article 338), ST (Article 338A - 89th Amendment 2003), and BC (Article 338B - 102nd Amendment 2018).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapters 42 to 49, pp. 585-645)
- Constitution of India (Articles 76, 148-151, 165, 280, 315-323, 324, 338, 338A, 338B, 350B)
- Landmark Supreme Court Judgments (TN Seshan 1995, Anoop Baranwal v. Union of India 2023)

## Tasks

<task type="auto">
  <name>Constitutional Bodies Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-42-49-constitutional-bodies.md
  </files>
  <action>
    Extract all constitutional, statutory, and MP-specific facts:
    1. Election Commission of India (Art 324):
       - Multi-member body (1 CEC + 2 ECs since Oct 1993); equal powers and salary equivalent to SC judge; decisions by majority.
       - Removal: CEC removed on same grounds and manner as SC judge (special majority of Parliament); other ECs cannot be removed EXCEPT on recommendation of the CEC.
       - Appointment: 2023 Act provides for Selection Committee: PM (Chair), Leader of Opposition in LS, and a Union Cabinet Minister nominated by PM.
    2. UPSC & MPPSC (Arts 315-323):
       - Composition: Strength determined by President (UPSC) / Governor (State PSC). Tenure: UPSC 6 years or 65 years; State PSC 6 years or 62 years.
       - Removal: Chairman/members removed ONLY by President (even for State PSC!) on ground of misbehavior after inquiry by Supreme Court under Art 317 (advice binding on President).
       - Independence: Expenses charged on Consolidated Fund; ineligible for further employment under Govt (UPSC Chairman completely barred; State PSC Chairman eligible only as UPSC Chairman/member or other State PSC Chairman).
       - MPPSC Nuances: Constituted under Section 118(3) of States Reorganization Act 1956 on 1 November 1956; HQ at Indore; first Chairman: D.B. Rege; first examination held in 1958.
    3. Finance Commission (Art 280):
       - Constituted by President every 5th year; 1 Chairman + 4 other members (qualifications fixed by Parliament via Finance Commission Act 1951: HC judge, finance/accounts expert, administration expert, economist).
       - Functions: Distribution of net tax proceeds (vertical devolution), allocation among states (horizontal devolution), principles governing grants-in-aid (Art 275), measures to augment Consolidated Fund of State for Panchayats and Municipalities. 15th FC Chairman N.K. Singh; 16th FC Chairman Arvind Panagariya.
    4. Comptroller and Auditor General (CAG - Arts 148-151):
       - Appointed by President by warrant; oath in Third Schedule; tenure 6 years or 65 years; removed like SC judge; salary charged on Consolidated Fund of India; ineligible for further office under Union/State.
       - Audit reports submitted to President under Art 151, who lays before Parliament (scrutinized by Public Accounts Committee).
    5. Law Officers: Attorney General (Art 76, qualified to be SC judge, pleasure of President, right of audience in all courts, right to speak in Parliament without right to vote Art 88); Advocate General (Art 165, qualified to be HC judge, pleasure of Governor).
    6. Special Commissions: NCSC (Art 338), NCST (Art 338A, split by 89th Amendment 2003), NCBC (Art 338B, constitutional status via 102nd Amendment 2018).
    Catalog with Fact IDs F-42-001 through F-49-080.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-42-49-constitutional-bodies.md
  </verify>
  <done>
    keymap-42-49-constitutional-bodies.md created with over 80 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Constitutional Bodies Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-08-bodies/ch-42/00-constitutional-bodies-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: The Four Bulwarks of Indian Democracy Matrix SVG (viewBox="0 0 1200 700", ECI vs UPSC/MPPSC vs CAG vs SC comparison across Appointment, Removal, Tenure, and Constitutional Guarantees).
    3. Model Answers: 3-markers (CAG tenure and removal, D.B. Rege MPPSC, Article 338B NCBC amendment), 5-markers (Removal procedure of State PSC members under Art 317, Mandate and functions of Finance Commission under Art 280), 11-markers ("The Comptroller and Auditor General of India shall be the most important officer in the Constitution of India." Dr. B.R. Ambedkar. Critically examine the constitutional independence, role, and emerging challenges before the CAG in contemporary public auditing).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-08-bodies/ch-42/00-constitutional-bodies-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

