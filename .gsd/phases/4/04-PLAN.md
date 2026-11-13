---
phase: 4
plan: 4
wave: 2
gap_closure: false
---

# Plan 4.4: Parliament of India Part 2: Legislative Procedure & Budget (Chapter 21)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 21: Parliament of India (Part 2 - Legislative Procedure, Money Bills, Financial Bills, and the Budgetary Process) (Articles 107 to 122). Covers types of bills (Ordinary, Money, Financial Category I, Financial Category II, Constitutional Amendment), Joint Sitting procedure (Article 108), definition and certification of Money Bills (Article 110), Annual Financial Statement / Budget stages (Article 112: presentation, general discussion, scrutiny by DRSCs, voting on demands for grants, Appropriation Bill, Finance Bill), Guillotine, Cut Motions (Policy, Economy, Token), and Consolidated Fund, Contingency Fund, and Public Account of India (Articles 266-267).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapter 22, pp. 296-335)
- Constitution of India (Articles 107 to 122, 266, 267)
- Landmark Supreme Court Judgments (Aadhaar Case: KS Puttaswamy 2018 on Money Bill certification review)

## Tasks

<task type="auto">
  <name>Legislative Procedure & Budget Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-21-legislative-budget.md
  </files>
  <action>
    Extract all constitutional and procedural financial facts:
    1. Ordinary Bills (Art 107, 108): Can originate in either House; Rajya Sabha can withhold for maximum 6 months; deadlock resolved by Joint Sitting summoned by President, presided over by Speaker; decided by simple majority of total members present and voting.
    2. Money Bills (Art 109, 110): Definition under Art 110(1) (taxation, borrowing, custody of Consolidated Fund/Contingency Fund, expenditure charged); Speaker's certificate is conclusive (Art 110(3)); can originate ONLY in Lok Sabha with prior recommendation of President; Rajya Sabha cannot amend or reject, can only withhold for maximum 14 days; NO Joint Sitting for Money Bills; President cannot return Money Bill (can assent or withhold).
    3. Financial Bills:
       - Category I (Art 117(1)): Contains Art 110 matters + general legislation; originates only in Lok Sabha with President's recommendation; treated as ordinary bill in Rajya Sabha; Joint Sitting applicable.
       - Category II (Art 117(3)): Involves expenditure from Consolidated Fund; can originate in either House without prior recommendation; President's recommendation required before consideration stage; Joint Sitting applicable.
    4. Budget Stages (Art 112):
       - Stage 1: Presentation of Budget (Finance Minister speech).
       - Stage 2: General Discussion (no cut motions, no voting).
       - Stage 3: Scrutiny by Departmentally Related Standing Committees (DRSCs, 24 committees, 3-4 week recess).
       - Stage 4: Voting on Demands for Grants (only in Lok Sabha; voting on voted expenditure; charged expenditure discussed but NOT voted).
       - Cut Motions: Policy Disapproval Cut (amount reduced to Re 1), Economy Cut (amount reduced by specific sum), Token Cut (amount reduced by Rs 100).
       - Guillotine: All remaining undisposed demands put to vote together on final day.
       - Stage 5: Passing of Appropriation Bill (Art 114, authorizes withdrawals from Consolidated Fund).
       - Stage 6: Passing of Finance Bill (gives legal effect to taxation proposals, passed within 75 days under Provisional Collection of Taxes Act 1931).
    5. Funds:
       - Consolidated Fund of India (Art 266(1)): All revenues received, loans raised, and loan repayments; withdrawn only with Parliamentary appropriation law.
       - Public Account of India (Art 266(2)): Provident funds, judicial deposits, savings bank deposits; executive operated.
       - Contingency Fund of India (Art 267): Imprest of President (Rs 500 Crore, enhanced to Rs 30,000 Crore in 2021) for unforeseen expenditure pending parliamentary authorization.
    Catalog with Fact IDs F-21-001 through F-21-075.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-21-legislative-budget.md
  </verify>
  <done>
    keymap-21-legislative-budget.md created with over 70 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Parliament Part 2 Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-04-union-government/ch-21/00-legislative-budget-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor 1: Bill Classification & Passage Stepper SVG (viewBox="0 0 1200 650", Ordinary vs Money vs Financial I vs Financial II comparative tracks).
    3. Visual Anchor 2: The 6-Stage Budget Cycle & Parliamentary Financial Control SVG (viewBox="0 0 1200 650", Presentation to DRSCs to Cut Motions to Appropriation to Finance Act).
    4. Model Answers: 3-markers (Money Bill definition under Art 110, Guillotine, Contingency Fund of India), 5-markers (Money Bill vs Financial Bill Category I distinction, Three types of Cut Motions), 11-markers ("The power of the purse is the ultimate instrument of parliamentary democracy." Discuss the budgetary procedure in Parliament and evaluate the effectiveness of parliamentary control over public expenditure in India).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-04-union-government/ch-21/00-legislative-budget-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

