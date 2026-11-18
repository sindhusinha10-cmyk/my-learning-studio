# Addendum to Deliverables A and E: Twin Contract Is Adjacency

Date: 2026-11-18 (IST)
Authority: lead decision recorded in guidance, master transfer section 2
rule 2: "adjacent to every SVG visual".

## 1. Canonical contract (replaces my earlier containment wording)

A twin is valid when either holds, and not otherwise:
1. The element whose class list contains both `sr-only` and `visual-twin`
   is inside the same `<figure>` that contains the SVG.
2. It is the immediately following sibling element after the closing
   `</figure>` or after the closing `</svg>` that contains the SVG.
A twin anywhere else in the file does not count. No file-wide string
search is used. `tests/coverage_check.py` now implements this and records
which placement paired each SVG.

## 2. Regression evidence (real runs this cycle)

1. Fixture suite after the change: 7 findings, exit 1, identical class
   distribution to the pre-change citable run. The deliberately defective
   05-citizenship page (plain sr-only caption, no visual-twin class)
   still fires. The reversed class order still passes.
2. Adversarial suite: 13 findings, exit 1, unchanged.
3. Cross-subject census re-run after the change
   (`qa-runs/2026-11-18-CROSS-SUBJECT-CENSUS-RAW.tsv`):

| Layer | Before (containment) | After (adjacency) |
|---|---|---|
| history/book/src | 20 VISUAL_WITHOUT_TWIN files | 0. 26 of 26 SVG paired, all SIBLING_AFTER_FIGURE |
| economy/book/src | 36 files, 121 SVG unpaired | unchanged: 121 of 121 unpaired, S1 stands |
| language/english/book/src | 6 files, 10 SVG unpaired | unchanged: 10 of 10 unpaired, S1 stands |
| Total findings | 147 | 127 |

## 3. Withdrawals and closures

1. The 20 History `VISUAL_WITHOUT_TWIN` census findings are withdrawn;
   the History layer passes the canonical contract at 26 of 26 SVG.
2. `C-PROP-011` is closed as a contract clarification (it was a
   divergence between my test-plan wording and the master document,
   resolved in favor of the master document).
3. A placement note replaces it as S3: History twins sit after the
   closing figure tag, not inside figures; valid, but the in-figure form
   is the pattern used by the pilot and is the one future tooling will
   emit. No defect action is required for validity.
4. Economy 121 of 121 and Language 10 of 10 remain S1 twin absence under
   both readings. Nothing in this addendum softens them.

## 4. Doc alignment

`05-BOOK-TEST-PLAN.md` section 3 contract 2 is updated to the adjacency
form. Coverage is not approval; counts here are contract-corrected, not
gate-closed.
