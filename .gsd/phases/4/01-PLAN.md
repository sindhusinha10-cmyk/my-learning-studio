---
phase: 4
plan: 1
wave: 1
gap_closure: false
---

# Plan 4.1: President and Vice-President of India (Chapters 17 & 18)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 17: President of India (Articles 52 to 62, 72, 123) and Chapter 18: Vice-President of India (Articles 63 to 71). Covers Electoral College composition and value of votes (Article 54 and 55), proportional representation by single transferable vote, Executive, Legislative, Financial, Judicial, Diplomatic, Military, and Emergency powers, Veto powers (Absolute, Suspensive, Pocket), Ordinance-making power (Article 123, DC Wadhwa 1987), Pardoning power (Article 72, Kehar Singh, Epuru Sudhakar), Impeachment procedure (Article 61), and the ex-officio Chairman of Rajya Sabha (Vice-President).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapters 17 and 18, pp. 195-230)
- Constitution of India (Part V Chapter I)
- Landmark Supreme Court Judgments (Shamsher Singh 1974, DC Wadhwa 1987, Kehar Singh 1989)

## Tasks

<task type="auto">
  <name>President & Vice-President Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-17-18-president-vp.md
  </files>
  <action>
    Extract all constitutional and examination facts:
    1. President Election (Arts 54, 55): Elected members of Lok Sabha, Rajya Sabha, and Legislative Assemblies of States and UTs (Delhi, Puducherry, J&K); nominated members and Legislative Councils DO NOT vote.
    2. Value of Vote formula: MLA vote value = (Total State population based on 1971 census) / (Total elected MLAs * 1000); MP vote value = (Total value of votes of all MLAs of all States) / (Total elected MPs of LS + RS). Quota = [Total valid votes / 2] + 1.
    3. Impeachment (Art 61): Sole ground: "Violation of the Constitution" (undefined); initiated in either House with 1/4th members signing 14-day notice; passed by 2/3rd majority of TOTAL MEMBERSHIP of each House; nominated members participate; State MLAs DO NOT participate.
    4. Ordinance Power (Art 123): Only when either or both Houses not in session; immediate action necessary; co-extensive with legislative power; maximum life: 6 months and 6 weeks; DC Wadhwa 1987 (re-promulgation without tabling is fraud on Constitution).
    5. Pardoning Power (Art 72): Pardon, Commutation, Remission, Respite, Reprieve; covers court-martial sentences and death sentences; exercised on advice of Union Council of Ministers (Maru Ram 1980, Kehar Singh 1989); limited judicial review (Epuru Sudhakar 2006).
    6. Veto Powers: Absolute veto (withhold assent), Suspensive veto (send back for reconsideration - overridden by simple majority; no suspensive veto on Money Bills), Pocket veto (no time limit under Indian Constitution - Zail Singh 1986 Post Office Bill). No veto on Constitutional Amendment Bills (24th Amendment 1971).
    7. Vice-President (Arts 63-71): Ex-officio Chairman of Rajya Sabha (Art 64); election by electoral college of ALL MPs (elected + nominated); removal by effective majority of Rajya Sabha agreed to by simple majority of Lok Sabha (Art 67(b)).
    Catalog with Fact IDs F-17-001 through F-17-065 and F-18-001 through F-18-025.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-17-18-president-vp.md
  </verify>
  <done>
    keymap-17-18-president-vp.md created with over 80 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author President & VP Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-04-union-government/ch-17/00-president-master-blueprint.md
    subjects/polity/01-blueprints/part-04-union-government/ch-18/00-vice-president-master-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor for President: Presidential Powers & Veto Decision Matrix SVG (viewBox="0 0 1200 700", Electoral College vs Impeachment contrast, Veto types, Ordinance constraints).
    3. Visual Anchor for Vice-President: Dual-Role Swimlane SVG (viewBox="0 0 1000 600", Chairman of Rajya Sabha vs Acting President).
    4. Model Answers: 3-markers (Electoral Quota, Pocket Veto, Article 123 limits), 5-markers (Presidential vs US Veto comparison, Pardoning power under Art 72 vs 161), 11-markers ("The President of India reigns but does not rule." Critically examine the constitutional position with reference to 42nd and 44th Amendments and judicial decisions).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-04-union-government/ch-17/00-president-master-blueprint.md
    python tools/nodash.py subjects/polity/01-blueprints/part-04-union-government/ch-18/00-vice-president-master-blueprint.md
  </verify>
  <done>
    Both blueprint files validated with zero dashes.
  </done>
</task>

