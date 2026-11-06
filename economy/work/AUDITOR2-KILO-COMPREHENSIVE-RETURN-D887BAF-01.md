# Auditor 2 independent review of Kilo's Economy work

**Repository:** `sindhusinha10-cmyk/mp`
**Branch:** `arena/861081c9-mp`
**Inspected content commit:** `d887baf64c0ed03795f96ef49016731f48a932d4`
**Review date:** 7 November 2026
**Verdict:** Return for correction. No Economy display is accepted by this review.

## 1. Scope and attribution

Reviewed Kilo's reporting in `economy/work/PROGRESS-REPORT.md`, K00 to K05 and the source-intake history. Inspected the current canonical HTML for Displays 01 to 08 and 24 to 26, selected research results and the reported Sprint 09 to 12. Re-ran the unit and strict checks listed below. Earlier independent reviews of Displays 03, 04 and 05 remain open and are referenced rather than replaced.

The shared branch contains other roles' work. The 09 to 12 sprint is reviewed because it appears in the Kilo progress report and is in the integration surface. The author of each line is not established merely by the shared commit name or author field. This is a targeted review of the named deliverables, not a claim that every line, external source, book, question or visual has been independently cleared.

Kilo's useful work includes a six-station scaffold, distinctions such as release versus utilisation, explicit pending markers, preservation of negative research states in several newer units, and initial research-gap routing. These are useful starting points, not proof that source review, coverage or teaching is complete.

## 2. Current independent regression

At the inspected content commit, from the repository root:

| Check | Actual result | Interpretation |
|---|---|---|
| `python3 -m unittest discover -s economy/work/tests` | Exit 0, 37 tests passed. | A positive test suite, not a content, source or human acceptance verdict. |
| `python3 economy/work/audit_economy.py` | Exit 1, nine gate failures. | Strict release is blocked. |
| `python3 economy/work/speckit_unit_check.py --unit SKU-CH01 --mode implementation` and `SKU-CH02` | Both exit 0, zero findings. | Checker blind spots are demonstrated by the factual and markup defects below. |
| Same scoped command for each of CH03 to CH12 and CH24 to CH26 | Each exit 1, 12 findings. | At this commit all 13 units have missing built representation and asset ledger states, unresearched mathematics and facts, unclosed current duties, and seven stories not `DEV_DONE`. The exact causes are in the per-unit output. |
| Static source scan of inline SVG | E01 to E05: four each; E06: five; E07: four; E08: two; E09 to E12: zero; E24: six; E25 and E26: zero. | These are counts in source HTML, not proof of valid, served or readable figures. |

Strict failures are zero included schemes, zero question rows, 0 of 104 completed required Tier A handwritten slots, no verified current evidence, no built-surface visual proof, 0 of 42 research requests ingested, 0 of 182 stories accepted, and two Display 26 language findings: 6.60 informal markers per 1000 and a 52-word sentence. The ledger numbers are not independent proof of source validity.

## 3. Critical content defects

### A01. Display 01: broken gross and net identities

`economy/book/src/01-national-income-aggregates.html`, lines 189 to 194: the table states GNP at factor cost equals NDP at factor cost plus net factor income from abroad, then subtracts depreciation again for NNP. With GDP at factor cost 100, depreciation 10 and net factor income from abroad 5, the claimed GNP is 95 and NNP is 85. Correctly, GNP is 105 and NNP is 95 under these simplified aligned-basis assumptions. The table would deduct depreciation twice.

The same table equates GDP at market prices with GVA at market prices plus net product taxes, and equates GVA at factor cost with GDP less only net product taxes. This confuses basic, market and factor-cost valuation. MoSPI's 29 February 2024 press note, Statement 8A, states the current national-account bridge as GDP equals GVA at **basic** prices plus net taxes on products: `https://www.mospi.gov.in/sites/default/files/press_release/PressNote_onGDP_SAE_Q3_FRE_SRE_TRE01032024.pdf`. Its 27 February 2026 new-series release distinguishes GDP, NDP, GNI and NNI in Statement 1A: `https://www.mospi.gov.in/uploads/latestreleasesfiles/1772189988424-Press%20Note%20on%20New%20Series%20of%20GDP%20Estimates%20with%20Base%20Year%202022-23_27022026.pdf`.

**Repair:** Rebuild the valuation and gross-to-net bridge with explicit assumptions and a worked calculation. Explain residents rather than citizenship in the external-income definition. Check each table cell, inline SVG, explanation and twin together. Add an isolated negative fixture that fails for the NDP-to-GNP substitution and double depreciation, plus a passing numeric control. Run the existing CH01 checker but do not treat its green result as source proof.

### A02. Display 02: revised CPI categories are not the old six-group classification

`economy/book/src/02-price-indices-and-macro-stability.html`, line 62, identifies the 2024 base but lists the earlier six broad group names as the basket structure. MoSPI's first 2024-base CPI release on 12 February 2026, page 1, explicitly states that 12 divisions replace six groups and identifies rural housing as a new addition: `https://mospi.gov.in/uploads/latestReleases/latest_release_1770891893893_6b458c0a-c327-4fef-a554-41131ea67273_Press_Relase_of_CPI_for_Jan26.pdf`.

**Repair:** Teach the current 12-division structure or explicitly label a legacy regrouping and explain the distinction. Check every SVG and data twin for the same vintage and weights. Verify current figures and historical series separately. The CH02 green scoped check did not identify this content defect.

### A03. Display 07: wrong money-supply construction and broken accessibility

`economy/book/src/07-money-inflation-rbi.html`, lines 62 to 110, uses a reserve-money to M1 to M2 to M3 nesting chain. Lines 94 to 96 put M3 after M2 plus time deposits. RBI *Notes on Tables*, 29 August 2025, Tables 39 to 41, defines M2 as M1 plus post-office savings bank deposits, and M3 as M1 plus banking-system time deposits: `https://rbi.org.in/Scripts/PublicationsView.aspx?id=23419`. Reserve money has a separate definition. The illustration is not a valid hierarchy for these definitions.

Lines 124 to 149 duplicate `d07b-title`, omit the referenced `d07b-desc`, and insert an HTML `span` into SVG text. The same station treats the 4 percent policy target as a teaching-example number. The current policy target is a real dated policy fact, not a hypothetical value. RBI's monetary-policy overview separates section 45ZA target determination and section 45ZB MPC constitution: `https://www.rbi.org.in/scripts/fs_overview.aspx?fn=2752`.

**Repair:** Reconstruct M1, M2 and M3 as separate formulas from the RBI source. State relevant scope and reporting conventions. Use a branching diagram or table rather than a false nesting chain. Fix SVG semantics, unique IDs, real numeric provenance, accessible twin and legal allocation. Add wrong-nesting and broken-ID negative fixtures.

### A04. Display 06: Finance Commission mandate and fiscal-law scope

`economy/book/src/06-deficits-debt-fiscal-federalism.html`, lines 164 and 212, says the FRBM Act sets targets for Centre and States and that the Finance Commission decides devolution criteria and grants. Distinguish the Union Act from State fiscal laws and implementation. The Sixteenth Finance Commission report, introduction paragraph 1.8, describes its mandate as making recommendations, including on devolution and principles for grants: `https://fincomindia.nic.in/asset/doc/commission-reports/16th-FC/reports/Vol1-Main-Report.pdf`.

**Repair:** Identify the Union and applicable MP legal instruments separately, source the current targets and escape provisions, and describe recommendations and the constitutional implementation route accurately. Do not imply every PSU or SPV borrowing is necessarily off-budget or contingent on government support. Use a dated worked Centre-to-State example.

### A05. Display 08: NPA classification and bank balance sheet

`economy/book/src/08-banking-markets-inclusion.html`, line 107, says loans are NPAs when borrowers stop paying principal or interest, omitting the applicable asset-class rules and overdue thresholds. RBI's 1 July 2014 master circular, section 2.1, distinguishes a term loan overdue for more than 90 days from other credit categories: `https://www.rbi.org.in/commonman/Upload/English/Notification/PDFs/74MIR010714FL.pdf`. This historical circular is a verification starting point; reopen the latest effective directions before publication. A 2025 RBI draft found during the review is explicitly a draft, not current law.

The E08-S1 figure at lines 64 to 86 groups capital under liabilities without a separate equity component. Its title ID is duplicated on `desc`, and its referenced `d08a-desc` is missing. Other headings have malformed closing tags at lines 156, 176 and 217.

**Repair:** Explain asset classes and applicable NPA rules using current effective directions; distinguish early delinquency, SMA, NPA, provision, accounting write-off and legal debt waiver. Use `assets = liabilities + equity`, a worked T-account and a complete adjacent twin. Correct SVG IDs and headings.

## 4. Display-by-display repair and improvement matrix

| Unit | Independent finding or limitation | Priority repair and learning improvement |
|---|---|---|
| E01 | A01 is a critical formula error. Lines 261, 279 and 340 close `h2` using `</p>`. The same PLFS locator is used for both informal-sector measurement and national-account vintages at lines 273 and 334. MP GSDP base 2022-23 at line 347 needs an opened MP-specific release; national rebasing or a draft national guideline does not establish when MP adopted it. | Correct accounting identities, all heading markup, named source editions and actual table locators. Demonstrate intermediate-input assumptions and avoid claiming served MP data before source confirmation. |
| E02 | A02 mixes 2024-base presentation with a legacy grouping. WPI is called an earlier indicator than CPI without a qualified empirical or timing condition. Section 45ZB is presented as the entire targeting framework at lines 56 and 246. | Teach current classification and exact coverage; distinguish WPI, PPI and CPI as different measures, not a universal lead-lag guarantee. Source target determination and MPC role separately. |
| E03 | Prior review `economy/work/AUDITOR2-DISPLAY-03-INDEPENDENT-REVIEW-9BE675B-01.md` documents markup, evidence and conceptual issues. E03's 1991 timeline requires source-backed chronology and distinction between verified incident and unverified causal claims. | Apply each existing patch contract. Use the RBI 1991 history and exact transaction types; add an original causal and exam explanation, not a token date list. |
| E04 | Prior review `economy/work/AUDITOR2-DISPLAY-04-URGENT-EVIDENCE-0B8C504-01.md` identifies poverty and MPI source and comparison risks. | Reopen NITI methodology and exact survey vintage. Show headcount, intensity and cutoff with valid denominators and distinguish observed and modelled values. |
| E05 | Prior review `economy/work/AUDITOR2-DISPLAY-05-INDEPENDENT-REVIEW-4DABEA8-01.md` flags budget classifications and official-source gaps. Line 266 has a malformed heading. | Use opened Union Budget documents for charged versus voted expenditure and grants, repair markup and add a worked classification and source-specific text twin. |
| E06 | A04. The progress report says four SVGs, while the present source has five; this is a commit-specific discrepancy, not proof of who made a later change. | Repair law and finance commission statements. Reconcile the report against current asset IDs, actual served objects and current review commit. |
| E07 | A03 plus malformed heading at line 297. Generic sources are marked pending even for concepts which can be independently sourced. | Fix aggregates and institutional framework before extending examples. Distinguish real policy data, conceptual explanation and genuinely unavailable current figures. |
| E08 | A05. Present source has two inline SVGs, whereas Kilo's work-unit report claims four. | Correct the balance sheet and NPA definition. Build only evidence-led missing visuals if useful, and reconcile actual counts and text twins. |
| E09 to E12 | The sprint report claims four SVGs per display and 16 total; current source contains zero for all four. All six `h2` headings in each file close with `</p>`. These files are substantial pending-data scaffolds, not source-complete lessons. | Establish safe ownership and actual commit history, correct markup, build complete non-MCQ conceptual teaching and independently sourced content. Do not fabricate SVG counts or force a universal four-figure template. |
| E24 | `24-statistics-evidence.html` line 271 says expected value multiplies probability by outcome; for multiple discrete outcomes the expected value sums probability times outcome over outcomes. The six SVGs require accessibility, twin and rendered-size review. | Provide a small probability distribution with units and the sum, distinguish expected value from risk dispersion, explain design effects and confidence interval interpretation with stated assumptions. |
| E25 | Report says four SVGs; source contains zero. Five of six station headings close with `</p>`. Stations largely contain pending placeholders. Lines 154 and 175 need actual evaluation and scheme sources; a comparison group is one common design, not the only possible valid causal method. | Correct markup and build a verified real scheme case with eligibility, finance, exclusions and grievance. Distinguish experimental and nonexperimental identification methods. Review `book/AUDITOR2-LEARNING-DESIGN-AND-PROGRESS-REVIEW-0A8892B-01.md` and its explicitly fictional nonproduction prototype. |
| E26 | Report says four SVGs; source has zero. All six station headings close with `</p>`. The header fails sentence and register gates; current evidence rows are absent and placeholders remain. Lines 74 and 184 broadly describe Budget accounting as sanctioned receipts and expenditure without distinguishing estimates, grants, revised estimates and actuals. | Use opened current Union and MP budget stages and surveys; populate separate dated RBI banking and MP streams. Rebuild 2020 onward timeline with current sources, repair markup and rerun strict language tests. |

Display 13 to 23 and F00 require separate ownership and existence reconciliation. Their absence from this targeted matrix is not evidence of completion. The Economy book cannot be called complete while they or any required source and proof gates remain open.

## 5. Cross-cutting source, asset and reporting controls

1. The K02/K03 report at `economy/work/PROGRESS-REPORT.md` lines 1444 to 1460 asserts 13 number rows, 12 term rows, 48 representations, 72 asset requests, mathematics, facts and current duties are supported because fields or alt text exist. Those checks are not equivalent to opening authorities, verifying data dimensions, resolving served objects and human proof. A01 and A02 show that green CH01 and CH02 checks miss material errors. Independently sample every claimed row before keeping its status.
2. Source intake has genuine progress: the manifest lists 18 resources and the earlier duplicate was removed in commit `4d55ffe`. `git ls-files '*PMF*'` at this head shows the remaining Economy PMF PDF. Prior historical verdicts at a different commit must not be quoted as the current tree. Hash, edition, OCR, chapter mapping and full book coverage still require verification.
3. Later RR-19 to RR-24 and RR-40 to RR-42 repeat the assertion that no Economy textbook is deposited. At this head actual Economy textbook PDFs are present. An empty local official-source folder is a different claim from no textbook or no reachable official source. Open and cite suitable existing books and separately record missing official deposits. Naming 24 gaps is not completed D1 research.
4. Several reports cite `python economy/work/number_census.py --allow-unverified` with zero findings and zero referenced values. This does not establish that the numerical claims are complete, verified or registered. The CH01 formula defects also show that registration cannot substitute for arithmetic and source checks.
5. At E07-S1, `.d07a-label` sets white text while `.d07a-box` sets a white fill. Their combination lacks contrast in a renderer that honours those styles. On a 1200-unit viewBox, a 20-unit label rendered at 320 CSS pixels is only about 5.3 CSS pixels before zoom. This is a mathematical scaling warning, not a human mobile proof.
6. Auditor 2 rendered the first inline SVG from E07, E08 and E24 with PyMuPDF. Its SVG renderer did not apply the internal CSS reliably: black boxes and shifted or obscured labels appeared. This is evidence of a renderer compatibility problem or unsupported style handling, not proof that a browser renders identically. Test the actual target browser and PDF renderer, use supported explicit SVG styling where needed, and obtain human visual proof.
7. Inspect malformed headings, nested `p` tags and incorrect closing `div` or heading tags across all HTML with an actual HTML validation tool and browser DOM. Correct markup before print and accessibility proof. Source searches for malformed same-line headings are a triage, not a complete parser validation.
8. `01-macro-foundations.html` remains alongside canonical `01-national-income-aggregates.html`. Inspect the build manifest and served output to determine whether it is an excluded legacy draft or a duplicate. Do not delete another role's file without safe handoff.
9. Preserve the current non-MCQ book and Mrunal notes fact-review priority. Initial image opening, a filename hit or the claimed `RESEARCHED` state is not a page-level fact disposition. Defer standalone MCQ books for now, not official examination-source duties.

## 6. Kilo repair order and retest contract

1. Fetch and report the current branch, in-flight ownership and exact head. Do not overwrite other roles' work.
2. Fix A01, A02, A03, A04 and A05 first as distinct bounded work items. Link every affected station, original source, creative explanation and exact repaired asset.
3. Add isolated negative fixtures for double depreciation, mismatched valuation bases, 2024 CPI with obsolete classification, incorrect money-aggregate nesting, a missing SVG reference, invalid heading closing tag and no text twin. Prove each negative fails for its intended reason, with a clean positive control. Do not relax existing tests.
4. Reconcile every `BUILT`, `VERIFIED`, `CLOSED` and `RESEARCHED` claim with actual source and served file proof. Where evidence is missing, mark the honest pending state and continue nonconflicting conceptual work.
5. Apply the existing E03 to E05 independent reviews, and correct E09 to E12 and E24 to E26 under confirmed ownership. Report each work item with source, scope, exact files, checks and open criteria.
6. Re-run all 15 scoped checks, Economy full unit suite, source and numerical checks, strict audit, static HTML and SVG validation, actual served-page inspection and A4 PDF render. Report the unpiped exit code and content commit for every check.
7. Submit to Auditor 2. Mobile, print, handwriting, source and official-exam proof must remain pending until actually reviewed. A green checker, a filled ledger or a claimed number of visuals is not acceptance.

## 7. Inspection limits

No full PDF build, browser rendering, mobile or human print proof was performed in this return. The independent checks cover the named files and selected claims only. The underlying Economy textbooks, all claim-level mappings, current official sources and full Mrunal notes remain under review. The 90 percent target is not established by these results.
