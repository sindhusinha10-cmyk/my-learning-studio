# Auditor 2 open questions and parallel review log

Branch: `arena/861081c9-mp`
Baseline: `ec4fda8`
Date: 2026-11-08
Purpose: record specific findings and dependencies while Kilo, Cline and iCline continue nonconflicting work. This is not a blanket sprint hold, acceptance or percentage claim.

## Verified baseline correction

The earlier scanner at `d05abee` did return zero, but its result was a false green: the commit made 16 Economy HTML files zero bytes. Auditor 2 corrected the scanner at `ec4fda8` to detect empty/missing files and renamed placeholders. At that baseline the scanner returns exit 1 with 28 narrow findings. The Economy audit returns exit 1 with 97 findings. The English mechanical checker exits 0 for 9 recognised stations but does not verify answers, source coverage, rendered output or unit acceptance. See `book/AUDITOR2-URGENT-RETEST-D05ABEE-01.md`.

The prior assembly authorisation remains effective. Continue safe research, drafting, figures and source work. The critical defects below prevent acceptance of affected units; they do not require every other task to stop.

## Open items and next actions

| ID | Scope | Finding or question | Status and next owner |
| --- | --- | --- | --- |
| AQ-01 | Economy F00, D01 to D12, D24 to D26 | All 16 existing HTML source paths were zero bytes at `ec4fda8`. Which exact recovery commit preserves the previous content and any newer work? | Critical. Kilo restores affected paths from verified parent `9539c05` or newer sound version, preserving concurrent work; reports physical commit and station anchors. Previous content remains unaccepted and needs repair. |
| AQ-02 | Economy D13 to D23 | Eleven numbered source paths required by the station ledger are absent at baseline. Has a newer build been pushed to this branch? | Pending delivery. Kilo implements and submits exact files, evidence and tests; Auditor 2 reviews on arrival. |
| AQ-03 | Economy D01 to D12 | The old scanner's zero was caused by empty files. No meaningful station content exists in those files at the baseline. | Cannot certify. Restore first, then check sources, maths, reader, print and visual twins. No volume percentage raised. |
| AQ-04 | English G01 to G09 | Mechanical gate is green, but `08-sentence-correction.html` has renamed placeholder rows and unreviewed exercises. G06 SVG's short caption is not a full text twin. | Not accepted. Cline supplies independently solved answers, actual learning content and complete visual twin; Auditor 2 retests. |
| AQ-05 | English P00, G10 to G15 and diagnostic | The stated batches are not identifiable as complete production deliverables in `language/english/book/src/` at the baseline. Is there another exact pushed commit and authoritative unit mapping? | Pending delivery and root decision. Cline/iCline report paths, base and commits without overwriting either English tree; Auditor 2 reviews actual artefacts. |
| AQ-06 | English source fidelity | Auditor 2's page log covers physical pages 1 to 88; 89 to 292 remain unreviewed by Auditor 2. Local PDF and Drive edition identity remains unresolved. | Parallel page review remains open. Cline and Auditor 1 work independently; reconcile with Auditor 2 logs. |
| AQ-07 | Exam and bilingual evidence | Which official paper and key, syllabus version and exact locator support each actual PYQ, pattern claim and G15 translation model? | Pending owner evidence and qualified bilingual review. Clearly label original questions and continue unblocked work. |
| AQ-08 | Reference dossier on `arena/457a4487-mp` | What is its exact content commit, complete source list and permitted comparison? It has not been independently opened in this return. | Chief supplies the exact commit or copyable deposited dossier. Do not assume that a branch name establishes validity or change this session's branch. |
| AQ-09 | Gati Shakti D14 | PIB's opened 9 June 2022 release lists roads, railways, airports, ports, mass transport, waterways and logistics. Is the incoming book phrased with the same scope and date? | Source-backed research note available; production D14 absent. Kilo compares after delivery. PIB release is not a deposited primary plan or proof of completed implementation. |
| AQ-10 | Disinvestment D13 | DIPAM's opened procedure distinguishes minority sale, buyback and strategic disinvestment. Does the lesson retain appropriate sector-specific approvals? | Source-backed research note available; production D13 absent. Kilo verifies effective version, exact case and source inventory. |
| AQ-11 | Ladli Behna D17 to D23 | Official portal says benefits use an eligible woman's own Aadhaar-linked DBT-enabled bank account, but the same page contains potentially conflicting benefit/exclusion amounts and may change. Which effective orders apply on the book's stated date? | Open portal and latest effective orders; do not copy numbers or universal eligibility from a page fragment without reconciliation. |
| AQ-12 | MP Bhavantar and Narmada | The MP agriculture Bhavantar page did not open in this research call. What are the exact operative scheme orders, season, formula, eligibility and canal/area data sources? | Pending primary documents. Do not infer scheme operation or MP results from snippets. Continue nonconflicting conceptual work. |
| AQ-13 | 1991 BoP and gold | RBI history separates an April sale from a July gold shipment. Which details are actually in the incoming D13 to D16 case, and are causation and interventions independently sourced? | RBI source opened; compare exact production after recovery/delivery. Do not merge separate transactions. |
| AQ-14 | 90% milestone | No agreed audited calculation currently shows that either volume meets 90%, and prior accepted-unit evidence is not established here. Which actual units have passed all criteria and human proofs? | No accreditation or percentage until denominator, unit evidence and independent acceptance are verified. Continue progressing units in parallel. |

## Required retest for each incoming batch

1. Fetch and identify exact content commit, unit and source/output paths. Preserve other agents' work.
2. Verify actual content exists and matches syllabus, full opened evidence, terminology, facts, examples, questions, visuals and complete text twins. A claim in a summary is not a file.
3. Reproduce scoped and regression tests; check actual reader, A4, grayscale and accessibility with documented proof. Record unresolved external or human gaps without blocking unrelated work.
4. Issue a precise unit return with first failure and owner or accept only when all applicable criteria are met. Record factual support separately from unit sign-off.
5. Maintain this log without overwriting another role's report. Update each row with exact commit and disposition when verified.

Associated source research: `book/audit/AUDITOR2-PARALLEL-SOURCE-REQUEST-01.md` and `book/audit/AUDITOR2-PARALLEL-SOURCE-RESULT-01.md`. No production HTML was modified by this return.
