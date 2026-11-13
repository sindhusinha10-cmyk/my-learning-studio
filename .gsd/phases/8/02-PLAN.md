---
phase: 8
plan: 2
wave: 2
gap_closure: false
---

# Plan 8.2: Statutory & Regulatory Bodies (Chapters 50 to 57)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Non-Constitutional and Statutory Bodies: NITI Aayog (established 1 January 2015 replacing Planning Commission, cooperative federalism, Governing Council), National Human Rights Commission (NHRC, Protection of Human Rights Act 1993, 2019 amendment), Central Information Commission (CIC, Right to Information Act 2005, 2019 amendment), Central Vigilance Commission (CVC, Santhanam Committee recommendation 1964, statutory status via CVC Act 2003), Central Bureau of Investigation (CBI, DSPE Act 1946, Vineet Narain 1997 single directive invalidation), and Lokpal and Lokayuktas (Lokpal and Lokayuktas Act 2013, jurisdiction over Prime Minister and public servants, MP Lokayukta Act 1981).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapters 50 to 57, pp. 646-710)
- Protection of Human Rights Act 1993 & Right to Information Act 2005
- Landmark Supreme Court Judgments (Vineet Narain 1997, Anjali Bhardwaj 2019)

## Tasks

<task type="auto">
  <name>Statutory Bodies Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-50-57-statutory-bodies.md
  </files>
  <action>
    Extract all statutory, administrative, and institutional facts:
    1. NITI Aayog: Non-constitutional, non-statutory body (created by executive cabinet resolution on 1 January 2015 replacing 1950 Planning Commission); bottom-up approach; Chairperson: Prime Minister; Governing Council includes CMs of all States and Lt Governors of UTs.
    2. NHRC: Statutory body under Protection of Human Rights Act 1993; Chairperson is a former CJI or a Judge of Supreme Court (2019 amendment); Selection Committee: PM (Chair), Speaker of LS, Deputy Chairman of RS, Union Home Minister, Leaders of Opposition in LS and RS; recommends compensation, recommendatory nature.
    3. Central Information Commission (CIC): Statutory body under RTI Act 2005; 1 Chief Information Commissioner + up to 10 ICs; appointed by President on recommendation of Committee (PM, LoP in LS, Union Cabinet Minister); 2019 amendment empowered Central Government to prescribe tenure, salaries, and allowances.
    4. Central Vigilance Commission (CVC): Set up in 1964 on Santhanam Committee recommendations; given statutory status by CVC Act 2003; 1 Central Vigilance Commissioner + up to 2 VCs; appointed by President on recommendation of Committee (PM, Union Home Minister, LoP in LS); supervisory superintendence over CBI in anti-corruption offenses under Prevention of Corruption Act 1988.
    5. CBI: Non-statutory investigating agency; derives police investigation powers from Delhi Special Police Establishment (DSPE) Act 1946; Santhanam Committee recommendation; Director appointed on recommendation of Committee: PM, CJI (or nominee), and LoP in LS under Lokpal Act; general consent of States vs specific consent.
    6. Lokpal and Lokayuktas:
       - 1st ARC (1966) under Morarji Desai recommended ombudsman on Scandinavian model; passed as Lokpal and Lokayuktas Act 2013.
       - Lokpal composition: 1 Chairperson (former CJI or SC judge or eminent jurist) + up to 8 members (50% judicial, 50% SC/ST/OBC/minorities/women); Selection Committee: PM, Speaker of LS, LoP in LS, CJI (or nominee), and eminent jurist.
       - MP Lokayukta: Madhya Pradesh Lokayukta and Up-Lokayukta Act 1981; first Lokayukta of MP: Justice P.V. Dixit.
    Catalog with Fact IDs F-50-001 through F-57-070.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-50-57-statutory-bodies.md
  </verify>
  <done>
    keymap-50-57-statutory-bodies.md created with over 70 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Statutory Bodies Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-08-bodies/ch-50/00-statutory-bodies-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: The Integrity & Transparency Watchdogs Selection Matrix SVG (viewBox="0 0 1200 680", NHRC vs CIC vs CVC vs Lokpal Selection Committees, Appointment, Tenure, and Powers contrast).
    3. Model Answers: 3-markers (NITI Aayog Governing Council, Santhanam Committee 1964, Justice P.V. Dixit MP Lokayukta), 5-markers (Appointment and composition of Lokpal under 2013 Act, CVC superintendence over CBI), 11-markers ("Statutory bodies like NHRC and CIC were conceived as citizens' defenders, but toothless powers reduce them to paper tigers." Critically evaluate this criticism and suggest measures to empower independent regulatory institutions).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-08-bodies/ch-50/00-statutory-bodies-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

