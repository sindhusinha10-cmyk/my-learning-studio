---
phase: 7
plan: 3
wave: 2
gap_closure: false
---

# Plan 7.3: Emergency Provisions (Chapter 16)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 16: Emergency Provisions (Part XVIII, Articles 352 to 360). Covers National Emergency (Article 352: grounds of War, External Aggression, Armed Rebellion; 44th Amendment 1978 reforms replacing "internal disturbance", requiring written cabinet advice, special majority parliamentary approval within 1 month, 6-month periodic approval, revocation by Lok Sabha simple resolution Art 352(8)), impact on Fundamental Rights (Article 358 vs 359, inviolability of Articles 20 & 21), President's Rule (Article 356 & 365: grounds, 2-month approval by simple majority, max 3 years, S.R. Bommai 1994 landmark guidelines and judicial review), and Financial Emergency (Article 360: grounds, never invoked in India).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapter 16, pp. 209-228)
- Constitution of India (Part XVIII, Articles 352 to 360)
- Landmark Supreme Court Judgments (Minerva Mills 1980, S.R. Bommai v. Union of India 1994, Rameshwar Prasad 2006)

## Tasks

<task type="auto">
  <name>Emergency Provisions Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-16-emergency-provisions.md
  </files>
  <action>
    Extract all constitutional, historical, and judicial facts:
    1. National Emergency (Art 352):
       - Grounds: War, External Aggression ("External Emergency") or Armed Rebellion ("Internal Emergency").
       - 44th Amendment Act 1978: Substituted "armed rebellion" for "internal disturbance"; mandated that President can proclaim ONLY on written recommendation of Union Cabinet (the word "Cabinet" appears only in Art 352(3) in the entire Constitution!); approval reduced from 2 months to 1 month by SPECIAL MAJORITY of both Houses; operates for 6 months at a time, requires periodic approval; Lok Sabha can pass disapproval resolution by simple majority (requisitioned by 1/10th members).
       - Impact on Fundamental Rights:
         - Article 358: Automatically suspends Article 19 democratic freedoms, ONLY during external emergency (war/aggression), NOT during armed rebellion.
         - Article 359: Empowers President to suspend the right to move courts for enforcement of specified FRs (except Articles 20 & 21 which can NEVER be suspended via 44th Amendment).
       - Past invocations: 1962 (Chinese aggression), 1971 (Indo-Pak war), 1975 (internal disturbance declared by Indira Gandhi govt).
    2. President's Rule / State Emergency (Art 356 & 365):
       - Grounds: Art 356 (failure of constitutional machinery in State on Governor's report or otherwise); Art 365 (failure of State to comply with or give effect to lawful Union directions).
       - Parliamentary approval: Within 2 months by SIMPLE MAJORITY; continues for 6 months at a time up to maximum 3 years (beyond 1 year requires two conditions under 44th Amendment: National Emergency in operation + Election Commission certificate of election difficulty).
       - S.R. Bommai v. Union of India (1994):
         1. Proclamation is subject to judicial review.
         2. President's satisfaction must be based on relevant material; burden of proof on Centre.
         3. Secularism is a basic feature; anti-secular politics attracts Art 356.
         4. Floor test in Assembly is the ONLY legitimate forum to test majority, not Governor's subjective opinion.
         5. Assembly can be dissolved ONLY after Parliament approves the proclamation; till then Assembly kept in suspended animation.
         6. If proclamation held unconstitutional, Court can restore dismissed government and dissolved Assembly.
    3. Financial Emergency (Art 360):
       - Ground: Threat to financial stability or credit of India or any part thereof.
       - Approval: Within 2 months by simple majority; no periodic re-approval needed; continues indefinitely until revoked; never declared in India till date.
    Catalog with Fact IDs F-16-001 through F-16-065.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-16-emergency-provisions.md
  </verify>
  <done>
    keymap-16-emergency-provisions.md created with over 65 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Emergency Provisions Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-07-federal-emergency/ch-16/00-emergency-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: The Three-Tier Emergency Architecture & 44th Amendment Safeguards SVG (viewBox="0 0 1200 700", Article 352 vs 356 vs 360 comparative matrix, Article 358 vs 359 FR impact, S.R. Bommai guidelines flowchart).
    3. Model Answers: 3-markers (Cabinet mention in Art 352(3), Article 358 vs 359 difference, S.R. Bommai floor test rule), 5-markers (Safeguards introduced by 44th Amendment Act 1978 against misuse of National Emergency, Judicial guidelines under S.R. Bommai 1994), 11-markers ("Article 356 was intended by Dr. Ambedkar to remain a 'dead letter', but became the most misused constitutional provision." Critically analyze the evolution, misuse, and judicial discipline imposed on President's Rule in India).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-07-federal-emergency/ch-16/00-emergency-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

