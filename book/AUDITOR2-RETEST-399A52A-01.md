# Auditor 2 retest board: commit 399a52a

Branch: `arena/861081c9-mp`
Audited production baseline: `399a52a`
Date: 2026-11-08
Decision: **Targeted improvements verified, but repair package and volumes NOT ACCEPTED.**

This is a targeted source inspection and command rerun, not a full visual, accessibility, syllabus, source or book acceptance. The commit is present on the fetched shared branch and physically modifies the reported files. Auditor 2 did not change production HTML.

## Economy repair board

| Item | Retest | Evidence and residual action |
| --- | --- | --- |
| E01 arithmetic and GDP bridge | PASS for specific formula and example; station NOT ACCEPTED | `01-national-income-aggregates.html:189-194` now states GVA at basic prices + net product taxes = GDP at market prices; GNP at factor cost = GDP at factor cost + NFIA; NNP at factor cost = GNP at factor cost - depreciation. Example gives 100 + 5 = 105 and 105 - 10 = 95. No double depreciation in those rows. However, the new table has four headings and only three cells in each replacement row. It removed the NDP and other previous rows, creating a coverage regression. Its GNP description says income of nationals rather than applying national-accounts residence concepts. The cited NSO table/page has not been independently matched to the deposited release here. Restore accurate coverage and validate sources and table semantics. |
| E07 reserve money | PASS for requested prose components | `07-money-inflation-rbi.html:62` now uses currency in circulation plus bankers deposits and other deposits with RBI. It distinguishes currency with public in M1. The sentence about currency and deposits is duplicated. |
| E07 label contrast | PASS for requested source CSS only; visual proof PENDING | `.d07a-label` and `.d07a-small` now use `#0f172a`. This fixes the identified white-label-on-white source styling, but actual browser, grayscale, A4 and layout checks were not performed. The figure still requires complete adjacent text and verification of its arrows. |
| E06 Commission | PASS for specific contradiction | `06-deficits-debt-fiscal-federalism.html:164,212` now says recommendations rather than decisions. Article 281 concerns laying recommendations and an explanatory memorandum before each House. This is not full fiscal-federalism acceptance. |
| E08 balance sheet | PARTIAL | `08-banking-markets-inclusion.html:85-87` adds liabilities and equity and separates deposits/borrowings from equity in the source. Both labels contain raw `&` characters inside inline SVG. Extracting the first SVG and parsing it as XML fails at line 22. Escape these as `&amp;` and check actual browser and print rendering, layout and complete text twin. Inline HTML parser recovery is not proof of valid standalone SVG. |
| E08 NPA | PARTIAL, NOT ACCEPTED | Line 108 adds a 90-day statement and 2 short-duration or 1 long-duration crop seasons, but presents `90 days overdue` generically for commercial loans and the crop-season test for all agricultural loans. RBI's historical commercial-bank circular describes more than 90 days for a term loan, specific tests for other facilities, and crop-season rules for specified agricultural advances. Retest exact threshold, facility and crop-loan scope against the applicable effective RBI directions, including overdue wording. The source only says `RBI Master Circular`, with no date or paragraph. A 2025 commercial-bank circular opened during this retest is visibly marked `Withdrawn`, so it must not be presented as the effective authority without identifying its replacement. |
| Heading closures | FAIL | The reported `</p>` substitutions did repair several files, including D01, D05, D07, D09 to D12, D25 and D26. But D08 lines 61, 157, 177 and 218 still have `<h2>` closed with `</p>`. A source-level heading-stack scan also finds unmatched `</h3>` endings in question headers across existing Economy files, for example D01 lines 357-361 and D08 lines 239-241. D13 to D16 are not present and could not be checked. |

## English retest and critical regressions

`language/english/book/src/08-sentence-correction.html` is present and 15,174 bytes, not a zero-byte stub. It contains three syntactically recognised stations G07, G08 and G09. The gate passes, but the content cannot be accepted:

1. `07-articles-determiners-modifiers.html:78` and `08-sentence-correction.html:189-191` answer `an European` while their own explanation correctly says the initial sound requires `a European`. Both option key and explanation must agree. `an EU official` is different: EU starts with a vowel sound. Test each independently.
2. `08-sentence-correction.html:197-198` presents both options (c) and (d) as equivalent correct answers but marks only (d). Single-answer items need one defensible answer.
3. Line 203 already has `sign` after the blank, while option (a) is `to sign`. Inserting the key produces `to sign sign`. Fix the stem or the options and solve the rendered sentence.
4. Lines 106-120 and 231-233 contain `See trap` and `See rule` placeholders, not completed drills. They must not be counted as real questions.
5. G08 at lines 140-149 asserts `between` is limited to two and `among` to more than two. That is an unsafe universal. Cambridge describes distinctions in separation and grouping; `between` can describe distinct relationships among more than two entities. Provide contextual examples and avoid number-only rules.
6. G06 lines 41-66 presents Devanagari letters as though they determine English article and preposition selection, counts five vowels while listing ten symbols, and its 20 rows are isolated letters, not 20 English exam traps. The Hindi sound-class analogy must not replace actual English pronunciation or determine preposition usage. Restore article, determiner and modifier teaching, context and verified examples.
7. Commit `399a52a` removes the prior inline G06 SVG and its caption; no replacement SVG exists in the new G06 or in G07-G09. This is a regression in the requested visual integration. Counts and title references do not replace accessible figures and complete adjacent text twins.
8. G07 covers articles and G08 covers prepositions rather than the planned G07 spotting errors and G08 transformation scope. G09 lacks its planned conjunctions and parallelism coverage. The `Model Exam Practice (MPPSC Pattern)` label appears only in an HTML comment, not a visible label. No official exam-pattern evidence was verified here. Use a visible `Original model practice` label unless the pattern itself is evidenced; never call it an actual PYQ without official paper and key.
9. Research/task instructions leak into learner-facing prose at G06 line 78 and G09 line 191. Remove them. The answer text and tables must be independently checked, not copied on the strength of a dossier claim.

## Commands actually run

- `python3 -m unittest discover -s economy/work/tests`: 37 tests passed. The test suite does not catch the faults listed above.
- `python3 tools/check_english.py`: exit 0, 4 pages and 9 recognised stations, zero findings. These are structural and mechanical checks, not proof of correct content or syllabus coverage.
- `python3 tools/check_english.py --selftest`: exit 0; all seeded defects were caught.
- `python3 economy/work/audit_economy.py`: exit 1, seven gate failures: no included schemes, no question rows, incomplete handwritten Tier A Mains, no verified current-evidence rows, no proofed visual-density rows, no completed research ingestions and no accepted user stories.
- Source heading-stack scan and XML parsing of E08's two extracted inline SVGs: first SVG failed due to raw ampersands; second parsed successfully. This does not substitute for a standards validator or browser proof.

## Source notes

- RBI Notes on Tables for reserve money and money aggregates: https://rbi.org.in/Scripts/PublicationsView.aspx?id=23419 .
- Historical RBI commercial-bank IRAC circular: https://www.rbi.org.in/commonman/Upload/English/Notification/PDFs/74MIR010714FL.pdf . It is historical and cannot alone establish the latest effective rule.
- RBI commercial-bank IRAC circular dated 1 April 2025, opened for this retest: https://rbidocs.rbi.org.in/rdocs/notification/PDFs/13MC01042025792E33CF094B46F2B838E6409777438D.PDF . It is marked `Withdrawn` in the retrieved document. Determine the current effective successor and institutional scope before publication.
- Cambridge, between or among: https://dictionary.cambridge.org/grammar/british-grammar/between-or-among . Cambridge, articles and sound: https://dictionary.cambridge.org/grammar/british-grammar/a-an-and-the . Cambridge EU pronunciation: https://dictionary.cambridge.org/dictionary/english/eu .
- The external research dossier and official MPPSC papers and keys were not independently opened and reconciled against all inserted claims in this retest.

## Owner actions and acceptance

Kilo should repair the remaining D08 headings and malformed question headers, valid SVG escaping, NPA scope and effective sourcing, E01 table and lost coverage, and document visual proofs. Cline should correct and independently solve every new item, replace placeholders, restore subject coverage and useful accessible SVGs, use honest visible labels and verify the Hindi analogy. Add negative fixtures for these failures, then rerun tests and review the actual rendered pages. Preserve previous files and source facts.

No display, station or volume is accepted by this return. No completion percentage has been increased. Existing seven Economy audit gates, incomplete source study, official PYQ provenance, figure quality, current affairs and final A4 and human proofs remain open. The previous final compliance rejection remains in effect except for the specific repairs marked as passing above.
