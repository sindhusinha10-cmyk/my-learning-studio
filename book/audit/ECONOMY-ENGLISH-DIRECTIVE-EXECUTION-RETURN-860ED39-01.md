# Economy and English directive execution return

## Scope and preservation

- Active branch: `arena/861081c9-mp`.
- Fetched and fast-forwarded from `9bb93b6` to `860ed39` after safeguarding untracked work. The retained stash and independently verified archive `/home/user/mp-safeguard-before-860ed39.tar.gz` contain the original untracked files; no conflicting file was overwritten. Previously requested local audit and planning documents that did not already exist in the incoming checkout were restored.
- The two requested master directives exist and were inspected, including their Section 2. Their full contents have not been independently verified fact by fact.
- This is a small corrective increment, not reconstruction or acceptance of D01 to D26 or G01 to G20. No external agents were dispatched. Actual publication, screen-reader testing and independent review remain pending.

## Changes made

1. `economy/book/src/01-national-income-aggregates.html`: correct the previously contradictory GDP at market prices, GVA at basic prices and GVA at factor cost table. Add separate production-tax and product-tax bridges, illustrative numbers and a linked MoSPI source. Replace the nationality shorthand with resident factor income. The remaining D01 visuals, twin, sources and chapter require independent review.
2. `language/english/book/src/00-primer-sentence-anatomy.html`: replace the claim that every English sentence is strictly SVO with examples of intransitive clauses, questions and subject complements; clarify that adverbs may appear between subject and verb.
3. `language/english/book/src/01-grammar-foundations.html`: clarify past reference in the past perfect and context-dependent reported-speech backshift and deictic choice. Other statements in the same chapter still require a complete grammar audit.
4. `language/english/book/src/10-composition-translation.html`: make precis length follow the actual question and distinguish an approximately one-third instruction from a universal rule. Tense, person and reported speech depend on context and the question.
5. `book/auditor2-regression/test_economy_english_targeted_860ed39.py`: add four narrow regression checks including a wrong-price-basis negative fixture. Passing these does not establish overall correctness or accessibility.

## Directive issues that must not be copied as settled fact

- **1991 gold operations:** RBI's published history distinguishes the April sale of approximately 20 tonnes to UBS with a repurchase option for $200 million from the July transfer of about 47 tonnes to the Bank of England for $405 million. Japanese bilateral assistance is a separate event. Do not describe a Bank of Japan gold pledge or a pawn analogy as the literal documented transaction without direct supporting evidence. See https://rbidocs.rbi.org.in/rdocs/content/PDFs/Chapter12_04122018.pdf .
- **Bakery valuation:** inputs are deducted from output. Wages are normally part of value added, not an intermediate input to be added to flour and sugar. Identify the price basis and product taxes and subsidies before converting GVA to GDP.
- **Primary deficit:** use the actual Budget document's definition for the specific series and jurisdiction. Gross fiscal deficit less interest payments is the conventional Budget identity; do not substitute net interest without explicit authority and matching terms.
- **SDF and state fiscal windows:** verify the RBI's dated operating framework and the applicable year-specific Union borrowing permissions and Finance Commission recommendations. The directive's assertions of unlimited absorption or an unqualified permanent state limit need support and context.
- **MSP and MPI:** verify current official crop-wise CACP and government materials for the A2 plus family labour convention and the national MPI's indicator weights. MSP support must not be represented as a universal private-market legal floor. Do not treat directive text as a substitute for the underlying source.
- **Grammar:** common stative uses such as `I know` generally resist a progressive, but some verbs can take progressive forms in dynamic or temporary readings, such as `I am loving this course` in appropriate context. A past perfect reference can be implicit; reported `today` and `here` do not always shift; a precis must follow the actual examination instructions rather than a universal exact length or tense. Canonical grammar references should support each usage.
- **Module mapping:** the incoming canonical English source has seven HTML files and markers G00 to G15. The requested G01 to G20 map is not yet reconciled with the official syllabus, existing material or reported `english/` work. Do not rename or discard material to make the count match.
- **Current affairs:** a 2022 to 2024 historical section must not erase developments after 2024. Date each series, cite the primary release and distinguish estimates from actuals. Removing superficial Exam Trap Radar components does not justify removing essential misconceptions and distinctions from explanations.

## Verification

- `python tools/nodash.py economy/book/src/*.html language/english/book/src/*.html`: exit 0, 33 source HTML files scanned, zero literal em or en dash codepoints. Does not certify all served files or encoded entities.
- `python tools/check_english.py`: exit 0, seven source pages and 16 station markers, zero scoped findings.
- `python book/auditor2-regression/scan_retest_399a52a.py`: exit 1, 13 findings: two unclosed headings in D11 and 11 missing legacy canonical paths. Reconcile its expected homes with the actual architecture rather than silently renaming files. This result is not a completed content audit.
- Initial `python -m unittest discover -s economy/tests -v` failed because that directory is absent. Correct command `python -m unittest discover -s economy/work/tests -v`: exit 0, 37 tests passed.
- `python book/auditor2-regression/test_economy_english_targeted_860ed39.py -v`: exit 0, four targeted tests including one negative fixture.
- `python tools/verify_topic_acceptance.py --file economy/book/src/01-national-income-aggregates.html`: exit 0, eight reported checks. This tool's checks do not establish factual or visual correctness.
- `python tools/build_book.py --volume economy` and `--volume english` were run in an isolated scratch copy: exit 0, 26 and seven files copied. The builder overwrites generated distribution HTML from source; previous trials changed 24 Economy distribution pages, including SVG sizes. Therefore the live distribution copies were not overwritten in this increment. Source and distribution remain out of sync until an implementor reconciles the build and obtains visual proof.
- No browser, A4, grayscale or actual screen-reader proof was performed. No Economy or English acceptance is granted.

## Next actions

Cline or an assigned implementor should complete D13 to D23 as source-mapped explanations, using coherent stations without padding to reach a word target. Resolve D11 HTML and station-home mismatches first. A language specialist should reconcile G01 to G20 with the actual syllabus and preserve earlier work, then complete one functional-grammar slice before scaling. Independent reviewers must verify official and academic sources, formula and grammar exceptions, text twins, print rendering, official exam provenance and coverage page by page.
