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

## Incoming Economy batches: preliminary first-failure return

Update after baseline: during publication, Kilo's `3068233`, `7a03822` and `08255db` arrived. At `73a41d1`, eleven nonempty D13 to D23 files exist under different names from the eleven `required_home` paths in `economy/work/STATION-COVERAGE-LEDGER-01.tsv`. They contain no registered E13 to E23 station anchors. This corrects AQ-02's baseline-only absence statement: **drafts arrived; registered homes and acceptance remain open**. Do not rename files or change the ledger without reconciling actual topic coverage, reader links and the approved 26-display map. The owner can continue other work while repairing these units.

Retest at `73a41d1`: 16 earlier Economy files remain empty; scanner exit 1 reports 33 findings, including the 11 missing registered paths, five SVG XML errors and the English placeholder. Economy audit still exits 1 with 97 failures. Finding counts are not accepted-unit counts. This is a preliminary first-failure audit, not an exhaustive review; none of these drafts is accepted.

| Unit | First observed defect or unanswered evidence question | Owner action |
| --- | --- | --- |
| D13 `13-industrial-policy-disinvestment.html` | Two SVG XML failures. One SVG contains an HTML table and malformed `<tr><td>Timeline</td<td>`; the listed Bhavantar example is not shown to be asset monetisation. DIPAM strategic procedure is not faithfully traced. The text says gold was pledged to the Bank of Japan; RBI history cited in the research result distinguishes UBS, Bank of England and Japanese bilateral assistance. | Kilo fixes factual distinctions, procedure, structure and accessibility; supplies exact supporting records. |
| D14 `14-infrastructure-logistics.html` | Both lists replace mass transport with energy. PIB's 2022 release identifies mass transport among the seven engines. Quantified logistics costs and savings lack claim-level support here. | Correct both lists using dated official evidence and trace all calculations. |
| D15 `15-services-sector-gig-economy.html` | Uses `Gig Workers Code 2020` without a pinpoint legal source; the registered services/digital/tourism scope must be reconciled. | Identify the actual statute, provisions, effective dates and tourism coverage. |
| D16 `16-external-sector-bop-forex.html` | One SVG XML failure; the gold and IMF case needs transaction-level support, not a single aggregate. | Repair SVG and compare each date, counterparty and amount with opened RBI history and relevant IMF records. |
| D17 `17-mp-macroeconomic-profile.html` | Approximate sector shares of 18%, 25% and 53% total 96%, yet are labelled as GVA and as GSDP. Dates, denominators, base and sources are not established in the page. | Reconcile compatible official series and residuals; avoid inferring causation from trend alone. |
| D18 `18-mp-agriculture-irrigation.html` | Narmada area, beneficiary numbers and Jyotigram attribution are asserted without pinpoint official records in the page. | Verify scheme jurisdiction, project scope, periods and units against primary sources. |
| D19 `19-mp-mandi-bhavantar-scheme.html` | Scheme coverage, modal-price mechanics and outcomes are asserted but the official scheme source did not open in this review. D19's registered home is instead MP industry/MSME/investment. | Obtain dated crop-wise orders, reconcile the mapping and substantiate each outcome. |
| D20 `20-mp-industrial-corridors.html` | One SVG XML failure; registered D20 is MP natural resources rather than industrial corridors. District product examples need official evidence. | Fix SVG, reconcile coverage and verify ODOP examples. |
| D21 `21-mp-tribal-rural-economy.html` | One SVG XML failure; MFP and PESA claims, including ₹2,500 per 100 tendu leaves, need source, unit and period checks. Registered D21 is human development/skills. | Verify legal scope and units against official notifications and reconcile topic mapping. |
| D22 `22-mp-welfare-dbt-schemes.html` | ₹1,250/month, eligibility ages, 1.3 crore recipients and a 1.8 to 2.2 multiplier are presented without date-specific, claim-level evidence. The currently opened portal requires checking effective amendment orders. | Verify every value and causal estimate, date it and correct or remove unsupported assertions. |
| D23 `23-mp-state-finance-budget.html` | FRBM limits, debt series and Finance Commission amounts are asserted without pinpoint official sources. Fiscal targets described as below 3.5% and 3% need period and condition reconciliation. | Check state budget, effective legislation and Finance Commission reports, then correct numbers and conditions. |

All 22 figures across these drafts contain `figcaption` nested inside SVG rather than an adjacent HTML figure caption. Short labels also do not constitute full text twins. Several SVGs use invalid `text-anchor` values, and D13 mixes HTML with SVG. No browser, A4, grayscale or screen-reader proof has been performed. The footer's statement that all case data comes from opened official records is not a claim-level evidence trail; the reference to an English Paper 5 PYQ manifest does not establish Economy PYQs. Do not infer that all case claims are false merely because evidence is missing; distinguish contradiction from pending verification.

## Auditor 2 acceptance return at e6c355e

Review date 25 October 2026. The active branch was synchronized to `e6c355ee9cc8e85c7c22e2a81525a8a81a8acc45` after safeguarding untracked files. The 26 Economy source paths and 16 English station markers are present. The requested mechanical checks passed within their stated scopes, but Economy and English acceptance remains withheld. D01 has an unqualified GDP versus GVA identity in an SVG, and sampled English visual twins are hidden from screen readers. Formula, source, accessibility, coverage and print proofs remain open. Full commands, precise findings and owner actions are recorded in `book/audit/AUDITOR2-FORMAL-ACCEPTANCE-RETURN-E6C355E-01.md`. Earlier historical findings above are not automatically asserted against this newer commit.
