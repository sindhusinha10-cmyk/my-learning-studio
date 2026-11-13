# Questions for R3, eight of them, three blocking

Written at the end of R3, per `QUESTION-PROTOCOL-01.md`, in the branch the work is in. The `sha` field
names the parent and says plainly that the questions travel in the commit that carries this file,
because a commit cannot contain its own hash. Every question has a default, and each default was
applied where the answer was needed to finish, marked `assumed, see Q-R3-nn` in the report.

Questions 1 to 3 were written in the first commit of this round and name `b6328a9` as their parent.
Questions 4 to 6 were added when the round was re-run from `PROMPT-SET-01.md` at `a5dc17d` and name
`ca7a6f2`; **Q-R3-06 is answered by instruction** and that answer is recorded under it. Questions 7 and
8 were added in the third pass, which closed the four defects named at `7cae724`, and name that commit.
Nothing in the first six is withdrawn.

---

## Q-R3-01

| field | value |
|---|---|
| `id` | Q-R3-01 |
| `sha` | the commit that carries this file, on top of `b6328a9` |
| `question` | Do the two dead markers stand deleted, when the previous round had already served the two pictures behind them as figures? |
| `evidence` | `R3-IMPLEMENTATION-01.md` section 3 orders both markers deleted because each page already draws the event, and `IMAGE-AND-SVG-POLICY-01.md` section 5.7 forbids a second plate of an event the page draws. The tree at `b6328a9` had instead served `01-s01-plassey.webp` as 01a Fig 17 and `01-s03-buxar-1764.webp` as 01b Fig 1, both now gone. Measured after the deletion: `python3 tools/check_markers.py` exit 0, 0 markers in 36 pages; `python3 tools/check_images.py` exit 0, 7 served, 10 held, 59 retired, 0 unaccounted. |
| `options` | **(a) the sheet wins:** the markers stay deleted and the two files stay `retired, deletion scheduled: end of R8`. **(b) the earlier round wins:** the two markers come back as figures, the two rows go back to `served`, and section 3 of the sheet is corrected. **(c) both:** deleted here, re-served in R8 when the duplicate rule is re-read against the annotation work. |
| `default` | **(a)**, which is what the round did: the sheet says delete, the carrier is named in each ledger row, and no allowance line moved. |
| `blocking` | **blocking**: it decides whether the two files are served or retired in the ledger, and every later round quotes that count. It stops the ledger from being final and it stops the R8 deletion list being countable. |
| `needed by` | the R8 image deletion commit, and any report that quotes served versus retired |

## Q-R3-02

| field | value |
|---|---|
| `id` | Q-R3-02 |
| `sha` | the commit that carries this file, on top of `b6328a9` |
| `question` | Does `check_annot.py` count as accepted when it exits 1 on the prototype because the prototype itself breaks two of the eight rules? |
| `evidence` | `python3 tools/check_annot.py <prototype>` exit 1. Read at `origin/arena/edcf8c4f-mp` into `/tmp`, never copied into this tree: `8 pin(s), 8 key row(s), 3 failure line(s)`, two of them `pin=punkah BAD SOURCE "Reconstruction. See the note at the top of the plate."` and `pin=boy BAD SOURCE "Reconstruction."`, the third `pin=plate NO FIGURE the plate is not inside a figure element`. With the drawing's asset supplied beside it the earlier `BROKEN HREF ../../../assets/img/01-p13-nandakumar.webp` clears, so the href is a fault of the planner tree and not of the drawing: that tree has no root `assets/` directory at all. `python3 tools/check_annot.py --selftest` exit 0, the clean plate passing all seven rules and the broken one tripping four. |
| `options` | **(a) accepted as it stands:** the tool is proved on its own fixture and reports the prototype's three faults as findings; the prototype is corrected on the branch that owns it. **(b) the source rule widens:** `Reconstruction.` becomes a permitted source for a pin whose identity the record does not give, and the tool then passes seven of eight. **(c) the prototype is copied into this branch** so it can be corrected here, which breaks the no-copy rule. |
| `default` | **(a)**: the rule stands as `INTERACTIVE-SVG-SPEC-01.md` section 6 writes it, the prototype's three faults are in this report as findings, and no file was copied. |
| `blocking` | **blocking**: R4 annotates a served scene, and the tool that judges it is the one under question. If (b) is the answer, R4's first scene may use `Reconstruction.` as a source and the rule needs to say so before the scene is built. |
| `needed by` | R4, the facsimile proof and the first annotated scene |

## Q-R3-03

| field | value |
|---|---|
| `id` | Q-R3-03 |
| `sha` | the commit that carries this file, on top of `b6328a9` |
| `question` | Do the 19 unit counts get fixed in a round that the same sheet forbids to edit a chapter? |
| `evidence` | `R3-IMPLEMENTATION-01.md` section 0.2 orders every row the tool prints as *"the only count of its class in this station, and no base word within a sentence of it"* fixed; section 14 forbids any chapter edit beyond the two markers, and `polity/blueprints/rounds/00-INDEX.md` section 2 rule 5 says do not open a second chapter inside a round. Measured: `python3 tools/check_units.py` exit 0, `19 count(s) without a base on 32 page(s)`, of which 19 rows are in the defective class and 22 are pairs read together. The 19 are named by page, station, count and noun in `polity/audit/R3-UNITS-01.md`. |
| `options` | **(a) deferred with the list:** no chapter prose is edited this round and the 19 are fixed in the round that may edit chapters. **(b) fixed here:** the 19 sentences are edited in this commit, which makes R3 a chapter round as well as a tool round. **(c) fixed page by page in R8,** with the figure rewrites, since R8 is already the chapter touch round. |
| `default` | **(a)**: the narrower instruction wins, and the list is named so nothing is lost. |
| `blocking` | **not blocking**: the round finished without the edits and the count is reported. It bounds what R3 claims, and it decides which round carries the work. |
| `needed by` | the round that next edits chapter prose, and the R13 press audit's count |

## Q-R3-04

| field | value |
|---|---|
| `id` | Q-R3-04 |
| `sha` | the commit that carries this file, on top of `ca7a6f2` |
| `question` | Does `check_annot.py` answer to the seven rules `INTERACTIVE-SVG-SPEC-01.md` section 6 numbers, or to the eight that `R3-IMPLEMENTATION-01.md` section 7 and `PROMPT-SET-01.md` P1 count? |
| `evidence` | `git show origin/arena/edcf8c4f-mp:polity/blueprints/INTERACTIVE-SVG-SPEC-01.md` numbers seven checks and folds the page's script count into item 5 and the `role` or `alt` into item 6. The same branch's `polity/blueprints/R3-IMPLEMENTATION-01.md` section 7 lists eight, splitting the href check from the `role` or `alt` check. `PROMPT-SET-01.md` P1 says eight in one line and points at the spec. `python3 tools/check_annot.py --selftest` exit 0 prints `the clean plate passes all seven and the broken one trips four rules: BAD, BELOW, MISSING, PAGE, SCRIPT`, so the tool as committed counts seven while enforcing every class the sheet's eight names. These are not two behaviours: the same failure lines are produced either way, and only the number printed in the summary and asserted in the selftest differs. |
| `options` | **(a) seven, the spec's count:** the summary line and the selftest keep saying seven, and the report records that the sheet's eight is the same set with two checks split, made moot because the tool enforces both. **(b) eight, the sheet's count:** the summary and the selftest line are reworded to eight and the tool prints eight numbered checks, which renumbers nothing the tool does but changes every report that quotes it. **(c) both, with the mapping:** the report prints `7 (8 by the build sheet's split of item 6)` and the tool prints a mapping table. |
| `default` | **(a)**: the spec is the normative document and the build sheet cites it, the tool enforces every class named in either count, and no rule was dropped to reach seven. |
| `blocking` | **not blocking**: it changes no measurement and no exit code, but every report that quotes the tool's count has to quote one number. |
| `needed by` | R4's annotation report and any table of the round's gates |

## Q-R3-05

| field | value |
|---|---|
| `id` | Q-R3-05 |
| `sha` | the commit that carries this file, on top of `ca7a6f2` |
| `question` | When a report says how many figures the book has, does it quote 392 or 399? |
| `evidence` | Two counters answer two questions on the same built tree. `python3 tools/check_render.py` walks the svg drawings and prints `392 figures`; `python3 tools/book_status.py` counts `<figure>` blocks and prints `399` in its figures column, and `polity/audit/GENERATED-STATUS-01.md` carries that 399. The difference is exact and measured: 399 figure blocks, 392 of them holding one svg each, 7 holding a raster image and no drawing (`01a` 2, `01b` 2, `01c` 3), and no block holding two. The floor can only be computed on the 392, because a webp has no viewBox and no font size. `REPORT-R3-07.md` line 3 quotes 392 as drawn figures and 401 `<figure>` blocks, which was the count before this pass recounted the blocks; the block count is 399 today and the 401 does not reproduce. |
| `options` | **(a) both, always labelled:** `392 drawn figures and 399 figure blocks, of which 7 are a raster plate with no drawing`, in that order, and the floor number is always stated against the 392. **(b) 392 only:** the drawn figures are the book's figures and a raster plate is a picture, not a figure, which retires the block count from reports. **(c) 399 only:** every printed figure is a figure, and the floor's 392 is described as `392 of the 399 measured`. |
| `default` | **(a)**: the two numbers are both true, each answers a different question, and a report that prints one without its label has printed a number nobody can reconcile. `REPORT-R3-08.md` uses it, states the 401 as superseded, and quotes the floor only against the 392. |
| `blocking` | **not blocking**: nothing downstream computes from either number, but the R13 press audit and every station table will quote one of them. |
| `needed by` | the R8 rewrite list, which is ordered against the 71 figures under the floor, and the press audit |

## Q-R3-06

| field | value |
|---|---|
| `id` | Q-R3-06 |
| `sha` | the commit that carries this file, on top of `ca7a6f2` |
| `question` | Is the display width of a plate `60 per cent` of a column set in `rem`, or the assumed 980 the floor is computed against? |
| `evidence` | `R3-IMPLEMENTATION-01.md` section 4 orders the display width read from the page's own rule and 980 assumed only where the page sets none. Every built page sets `.page{max-width:47rem}` and `.byhand figure.fig svg{max-width:38rem}`, and no page sets a pixel width on a figure: `python3 tools/check_render.py` now prints `display width read from a page rule on 0 of 32 content page(s); the other 32 measured at the assumed 980, because the book sets its column in rem and this tool converts no rem`. A rem is not a pixel without a root size, and 38rem at the 16px default is 608, not 980: converting it would make the drawn font smaller and the below-floor count larger. The committed numbers (392 figures, 10,593 runs, 2,379 lines and 71 figures under 11px) are all at 980, and the sheet's acceptance number, 71, is the 980 number. |
| `options` | **(a) 980, declared:** the house convention is the measure, every page is marked `assumed 980`, and the summary says why, which is what the tool prints today; the 71 stands and the rem rules are recorded as not converted. **(b) converted:** the tool reads `rem` at a declared 16px root, the page measure becomes 608 for a figure capped by `38rem` and 752 for the column, and the floor count is recomputed and reported as a new number, which supersedes the 71 until the rewrites. **(c) converted in R8:** the rewrites are done against the rem measure then, and until then every report prints the count at 980 and says the page rule is not read. |
| `default` | **(a)**: the sheet's own acceptance number is the 980 number, the round must not silently change the basis of a count it is reporting, and the tool prints the basis on every run so no report can quote the number without it. |
| `blocking` | **not blocking for this round**, and blocking for R8: the rewrite order is a list of figures under the floor, and a different basis produces a different list. |
| `needed by` | R8, the rewrite of the 71 figures |

**ANSWERED BY INSTRUCTION, third pass.** Q-R3-06 asked whether the display width stays at the assumed 980
or is converted from the page's `rem` column. The instruction at `7cae724` says *convert the root rem to
px, or make pages declare a px width, and print how many pages were read rather than assumed*, so option
(b), convert, is the answer and it is applied: `check_render.py` reads `html{font-size:19px}`,
`.page{max-width:47rem}`, the page's side padding and the svg's own padding and border, prints the chain,
and prints `read from the page's own rules on 32 of 32 content page(s), assumed 980 on 0`. The fallback to
980 survives only for a page that declares no column, which no page in this book does. The consequence is
Q-R3-07, and it is not a re-opening of this question.

## Q-R3-07

| field | value |
|---|---|
| `id` | Q-R3-07 |
| `sha` | the commit that carries this file, on top of `7cae724` |
| `question` | Is the round's floor number 326, the drawings that render under 11.00px in the column the page gives them, or 71, the drawings that carry a line under 11.00 units on their own 980 wide viewBox, and which of the two orders the R8 rewrite list? |
| `evidence` | `python3 tools/check_render.py` exit 1 prints both counts in one run: `326 figure(s) carry at least one line under the floor` against the page's own measure, and `71 figure(s) carry a line under 11.00 read against their own units, the canvas equal to the viewBox; the sheet's earlier 71 was this count`. The measure is read from the pages: root 19px, `.page{max-width:47rem}` less 3.4rem of side padding, the svg's own 0.6rem padding and 1px border, which leaves 739.0px on 32 pages and 352 figures, and 697.2px on 40 figures inside `.byhand` blocks capped at 38rem. At 739.0px a line drawn at 11 units renders at 8.29px, and a line needs about 14.59 units to reach 11.00px. The sheet's line 3 acceptance is the 71, and the R8 order 11 (13), 23 (13), 10 (9), 7 (17), 22 (6) was derived from the 71. |
| `options` | **(a) 326 scores, 71 is quoted beside it:** the gate keeps the page measure, every report quotes both with their definitions, and the R8 rewrite list is the 326. **(b) 71 is the acceptance:** the floor is defined against the drawing's own canvas, the tool prints 326 as a reading advisory and does not gate on it, and the R8 list stays the 71. **(c) widen the column:** the press column is set so that an 980 wide viewBox is drawn at 980px, which needs about 1134px of column at a 19px root, and then the 71 is the rendered count too. This is a press decision and not a tool one, and it changes every page's layout. |
| `default` | **(a)**: the sheet's own section 4 says the display width comes from the page's own rule, so the page measure is what the rule was written for, and a gate that scores a canvas nobody sees is the defect this pass was sent to fix. The 71 is printed by the same command so nothing is lost, and R8 is the round that must decide (c) if the column is to be widened. |
| `blocking` | **blocking**: it fixes the size of the R8 rewrite and it decides which number every report from here quotes as the floor. |
| `needed by` | R8, and any report that quotes a below-floor count |

## Q-R3-08

| field | value |
|---|---|
| `id` | Q-R3-08 |
| `sha` | the commit that carries this file, on top of `7cae724` |
| `question` | Is the R8 rewrite order, given as 11 (13), 23 (13), 10 (9), 7 (17), 22 (6), re-derived against the 326, or kept as the named pages with their counts recomputed when R8 opens? |
| `evidence` | The order was written against the 71, which counts a line drawn under 11 units. At the page's own measure the per-page counts are larger and their ranking need not be the same: `python3 tools/book_status.py` prints a below-floor column per page in `polity/audit/GENERATED-STATUS-01.md`, and its total is 326. Nothing in the work order says which measure the order was ranked on, and the round cannot know whether the planner ranked by drawings under the floor, by printed lines, or by drawing count per chapter. |
| `options` | **(a) keep the named pages, recompute counts in R8:** the five pages named stay first and their counts are printed from the tool when R8 opens. **(b) re-derive now:** the tool prints a fresh ordering and this report adopts it, which edits an order the work order wrote. **(c) re-derive at R8 open, with the planner's ranking rule stated:** the ranking key is written into the R8 round file before the rewrites start. |
| `default` | **(a)**: this round does not rewrite and does not re-rank somebody else's order; it reports the counts and leaves the ranking to the round that does the work. |
| `blocking` | **not blocking**: the round closes without it, and R8 opens with a decision either way. |
| `needed by` | R8's first session |
