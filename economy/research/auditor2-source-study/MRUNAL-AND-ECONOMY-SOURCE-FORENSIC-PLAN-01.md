# Mrunal and Economy Books: Page-Based Coverage Study

**Branch:** `arena/861081c9-mp`.
**Inspected content head:** `50f325204cf815a17a4279b34c63b3e5e5ba96a6`.
**Scope correction:** The user means notes-type PDFs, not the solved-paper compilation. Fictional stories are optional, not a required template. Use relevant verified real incidents where available.
**Purpose:** Identify every available book, examine every page, capture candidate claims and teaching methods, map them to the book, and independently check them. The programme is open, not complete.

## 1. Discovery, identity and limits

A recursive filename and path search for `mrunal`, `pcb` and the relevant handout pattern was run on all eight GitHub branches visible at inspection. It finds the two Economy handouts on the shared branch and `arena/fee-master`. Their Git blob IDs match across those two branches. The solved-paper compilation appears on the shared branch, not `arena/fee-master`. A filename search cannot find books with unrelated names or material outside the repository. The author line on every other PDF has not yet been checked.

| ID | Source and identity | Pages | Inspection status |
|---|---|---:|---|
| MR-PCB9 | `economy/resource/EF7_HDT_MicroEconomics_PCB9.pdf`; SHA-256 `50a96fb781622be3428310f95274361a12d98e8033640a51578004ce2b02ba9c` | 29 | All 29 page text layers and page images initially opened. Text extraction damages Hindi and symbols. Claim capture, full visual detail checking, verification and mapping are incomplete. |
| MR-PCB5 | `economy/resource/FAQ_MASTERFILE_PCB5_Mrunal_Economy.pdf`; SHA-256 `22dc941636b066b8d072db66bafed7200190c57cc21726a96bd6f51e9fe27d93` | 321 | Physical pages 1 to 13 initially visually opened. Pages 2 to 13 are contents, not the linked answers. The remainder is not page-by-page reviewed. It is a broad FAQ with examination strategy as well as subject questions, not necessarily a complete Economy textbook. |
| MR-SOLVED-CANDIDATE | `economy/resource/exam/26 Years UPSC IAS IPS Prelims Topic-wise Solved Papers 1  2 (1995 - 2020) 11th Edition (Mrunal Patel) (Z-Library).pdf`; SHA-256 `3f35ba37977cb3009517a1c6130b897d4fa71f81e44bd0699eed6c1d735c367a` | 604 | OUTSIDE the clarified notes request. Historical candidate only. Its inclusion in the inventory does not count towards notes coverage. |

`ECONOMY-PDF-INVENTORY-01.tsv` records 20 reachable Economy PDF files, including two exam sources, actual page counts, SHA-256 hashes, text-layer sample and bookmark counts. It is an inventory, not a claim that all sources have been read. The 18 resource PDFs and the two exam PDFs are kept distinct. The file `economy/research/06-mrunal-pcb5.md` is an existing text extraction, not a separate book. `07-mrunal-pcb9.md` is likewise an extraction, not another edition.

`MRUNAL-PAGE-REVIEW-LEDGER-01.tsv` retains 954 inventory rows, but the `request_scope` field excludes all 604 solved-paper rows from the notes request. The two currently identified notes candidates total 350 pages. Initial page images have been opened for all 29 PCB9 pages and PCB5 pages 1 to 13. PCB5 pages 14 to 321 remain unopened in this review. The ledger is not a claim-level verification or proof of production coverage.

A text-layer scan of the 18 top-level Economy PDFs found named Mrunal or PCB text in PCB9 and PCB5. Several resources contain sparse or image-only pages, so this cannot establish that no other notes exist. Inspect title pages and OCR where needed. Request filenames or deposits for other intended notes if they cannot be located.

## 2. What a complete check requires

1. Open the actual source page, not just a filename, keyword hit, contents entry or OCR extract. For charts, Hindi, tables, equations and image based pages, inspect a numbered page image at useful resolution. Check page boundaries and mark uncertain text for reinspection.
2. Record each distinct teachable claim, definition, number, date, assumption, exception, causal statement, comparison and referenced exam question. Record physical PDF page, printed page when visible, topic, subtopic, quotation span or precise non-copied locator and inspection method. Do not copy the book into production.
3. Give each claim a disposition: independently verified, historical with as-of date, qualified, contradicted, non-syllabus but retained as context, duplicate linked to a canonical claim, or pending. An unread page cannot be assigned a factual disposition. Keep verification and publication decisions separate.
4. Open the relevant authoritative textbook or original research for concepts, and official laws, statistical releases, budget or agency documents for current claims. Record source publisher, exact section, table or page, release date, vintage, jurisdiction, unit, population, definition and review date. A secondary study aid alone cannot establish a current fact.
5. Map every retained item to an exact F00 or E01 to E26 station and subtopic. A candidate destination is not evidence that the lesson contains it. Identify orphaned facts, duplicate coverage, conflicting definitions and syllabus gaps. Route confirmed gaps to Kilo without overwriting his production files.
6. Verify historical questions against actual official paper, question number and official key before marking them official PYQs. A coaching compilation is a locator only. Write original model questions if official source custody is missing.
7. Review page by page the remaining Economy books in the 20-file inventory. Check author and edition from opened title and publication pages, not filenames alone. OCR image based pages as needed, with visual verification. Audit other branches and additional supplied books using the same identity and page controls.
8. Integrate evidence, original creative explanation, worked calculations, accessible static visual, source twin and separately tracked current affairs. Run negative fixtures and all affected checks, then obtain genuine human handwriting and print proof. Only Auditor 2 may mark acceptance.

User's requirement to cover every fact means every distinct relevant candidate claim receives a documented disposition. It does not justify copying obsolete claims, including erroneous assertions, presenting each anecdote as fact, or inserting a source as served authority against the existing coaching source restriction. Where a concept is useful, teach it in original language after independent verification.

## 3. Initial PCB9 crosswalk and high priority risks

The following is a **partial triage**, not an exhaustive fact register. All 29 text pages were opened. The page-level ledger identifies every page's topics. Only the following selected claims have preliminary independent comparison.

| Candidate source location | Issue and supporting evidence | Proposed home and action |
|---|---|---|
| PCB9 pages 3 and 22 | The source prints opportunity cost as the next best alternative's return minus the chosen option's return. OpenStax *Principles of Economics 3e*, section 2.1, explicitly defines opportunity cost as the value of the next best alternative forgone. A difference between alternatives can instead be a net comparison, depending on the calculation. | F00-S1.3 and F00-S1.4. Explain the forgone value, units, example and distinction from net gain. Compare the existing planned F00 crosswalk. No production coverage is claimed. |
| PCB9 page 25 | The source describes marginal propensity to consume in terms of percentage changes and applies 0.9 to original consumption. OpenStax, Appendix D, defines it as the share of an additional unit of income spent on consumption. | E05-S5 candidate and F00 bridge. Use change in consumption divided by change in income under consistent assumptions. In a separate simplified model, state assumptions before deriving the multiplier. Do not treat the model's multiplier as a guaranteed actual effect. |
| PCB9 page 6 | The source puts minimum support price in a list of legal price floors and says selling below the listed floors is not possible. The PIB backgrounder dated 10 October 2025 describes MSP as a procurement mechanism at a predetermined price. It does not establish a universal private transaction prohibition. | E09 to E12 agriculture price support candidate. Verify the current legal framework, commodity specific rules and procurement conditions. Distinguish a government support instrument from a universally binding legal floor. |
| PCB9 pages 9 and 10 | The source mixes anticipatory shortage buying with its Giffen explanation and labels some named goods as examples. | F00-S2.4 candidate. Independently verify the income and substitution mechanism, assumptions and evidence. Do not treat expected shortage or all inferior goods as proof of Giffen behaviour. |
| PCB9 pages 14 and 15 | The market table makes categorical claims about buyers, advertising, competition and natural monopoly, with dated company examples. | F00 market structure candidate, with E08 and industry links only after mapping. Check market definition, entry barriers, cost structure and current examples. Do not assume that a named firm is a monopoly in all markets. |
| PCB9 pages 18 and 21 | The source places returns to scale, variable proportions and cost economies near one another. It also states that indifference curves run parallel. | F00 production and choice candidates. Distinguish changes in all inputs from changing one input and distinguish nonintersection from parallelism. Open a suitable textbook and document assumptions. |
| PCB9 pages 27 to 29 | Liquidity trap, consumption hypotheses and inverted U relationships are presented in compact form. | E02-S6, E04 and F00 candidates. Distinguish a model or hypothesis from a universal forecast. Open original or authoritative economics sources before acceptance. |

### Opened independent sources

- OpenStax, *Principles of Economics 3e*, section 2.1, `https://openstax.org/books/principles-economics-3e/pages/2-1-how-individuals-make-choices-based-on-their-budget-constraint`, subsection Concept of Opportunity Cost. Opened webpage, not deposited as a source pack.
- OpenStax, *Principles of Economics 3e*, Appendix D, `https://openstax.org/books/principles-economics-3e/pages/d-the-expenditure-output-model`, subsection Consumption as a Function of National Income. Opened webpage, not deposited as a source pack.
- Press Information Bureau, Ministry of Agriculture backgrounder, `https://www.pib.gov.in/PressReleasePage.aspx?PRID=2177219&reg=48&lang=2`, 10 October 2025, introduction and MSP Policy and Determination. This is historical evidence for the explanation and is not a current statutory legal opinion. Reopen the current law and release before production.

## 4. Current next work

- Reinspect PCB9 page details, Hindi and equations. Capture individual claims with exact locators, dispositions, independent authorities and proposed output homes. All pages remain incomplete.
- Continue PCB5 from physical page 14, distinguish contents from actual answers, and prioritise subject claims. A contents entry does not establish that its answer was reviewed.
- Do not review the solved-paper compilation as fulfilment of the notes request. Other books remain within the overall separate all-books programme.
- Expand identity checks to all inventoried Economy PDFs and other branches. Image-only and sparse-text sources require visual opening or OCR. Continue Aman and other subject obligations.
- Apply the user clarification over any contrary blanket interpretation of `economy/blueprints/ECON-NARRATIVE-REAL-WORLD-GUIDELINE-01.md`: do not mandate fiction or a narrative for each topic. Treat that guideline's suggested incidents and figures as leads, not independently verified facts.
- Run ledger completeness validation, record inspected and pushed commits, and never mark a unit accepted merely because a page row exists.
