---
phase: 4
plan: 5
wave: 3
gap_closure: false
---

# Plan 4.5: Parliamentary Committees & Forums (Chapter 22)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 22: Parliamentary Committees (Standing Committees, Ad Hoc Committees, Financial Committees) and Parliamentary Forums. Covers the Public Accounts Committee (PAC, 22 members, 15 LS + 7 RS, Chairman from Opposition, CAG as guide/philosopher/friend), Estimates Committee (30 members, ALL from Lok Sabha, largest committee, Continuous Economy Committee), Committee on Public Undertakings (COPU, 22 members, 15 LS + 7 RS), Departmentally Related Standing Committees (24 DRSCs, 31 members each: 21 LS + 10 RS), Business Advisory Committee, Committee of Privileges, and Ethics Committee.

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapter 23, pp. 336-358)
- Rules of Procedure and Conduct of Business in Lok Sabha
- Reports of the 2nd Administrative Reforms Commission (Ethics in Governance)

## Tasks

<task type="auto">
  <name>Parliamentary Committees Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-22-parliamentary-committees.md
  </files>
  <action>
    Extract all facts on parliamentary committees:
    1. Constitutional Basis: Article 105 (Parliamentary privileges) and Article 118 (Rules of Procedure). A committee is parliamentary if appointed/elected by House or nominated by Speaker/Chairman, works under direction of Speaker/Chairman, presents report to House or Speaker/Chairman, and has secretariat provided by Lok Sabha/Rajya Sabha.
    2. Financial Committees:
       - Public Accounts Committee (PAC): Set up in 1921 under GOI Act 1919; 22 members (15 Lok Sabha, 7 Rajya Sabha) elected annually by proportional representation by single transferable vote; minister CANNOT be a member; Chairman appointed by Speaker from among members (by convention from Opposition since 1967); examines audit reports of CAG (appropriation accounts, finance accounts, commercial audit).
       - Estimates Committee: Set up in 1950 on recommendation of Finance Minister John Mathai; 30 members, ALL from Lok Sabha; minister cannot be a member; Chairman appointed by Speaker from ruling party; examines estimates to suggest alternative policies and economies ("Continuous Economy Committee"); post-mortem nature.
       - Committee on Public Undertakings (COPU): Set up in 1964 on recommendation of Krishna Menon Committee; 22 members (15 LS, 7 RS); minister cannot be a member; Chairman appointed by Speaker from Lok Sabha members only; examines reports/accounts of PSUs and CAG audit reports on PSUs.
    3. Departmentally Related Standing Committees (DRSCs): Initiated in 1993, increased to 24 in 2004 (16 under Lok Sabha, 8 under Rajya Sabha); 31 members (21 LS, 10 RS); examine demands for grants, bills referred, annual reports, national basic long-term policy documents; recommendations are advisory.
    4. Other Key Committees: Business Advisory Committee (allocates time for government business; Speaker is ex-officio Chairman); Committee of Privileges (semi-judicial, 15 LS, 10 RS); Ethics Committee (established 1997 RS, 2000 LS, examines moral/ethical conduct of MPs).
    Catalog with Fact IDs F-22-001 through F-22-050.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-22-parliamentary-committees.md
  </verify>
  <done>
    keymap-22-parliamentary-committees.md created with over 50 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Parliamentary Committees Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-04-union-government/ch-22/00-parliamentary-committees-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: The Financial Committees Triad & Scrutiny Architecture SVG (viewBox="0 0 1100 650", PAC vs Estimates vs COPU comparison matrix and CAG institutional synergy).
    3. Model Answers: 3-markers (Public Accounts Committee composition, John Mathai Committee, DRSC strength), 5-markers (Role of PAC as parliamentary watchdog of expenditure, Estimates Committee as Continuous Economy Committee), 11-markers ("Parliamentary Committees are mini-parliaments that ensure executive accountability between sessions." Critically examine the functioning, strengths, and systemic limitations of the committee system in India).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-04-union-government/ch-22/00-parliamentary-committees-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

