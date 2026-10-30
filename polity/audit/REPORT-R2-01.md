# R2 report: chapter 25, Elections, served from the draft

**For.** the user and the planner, auditing `arena/fee670f7-mp`.
**At.** parent `c94b16f`. This round is one commit on top of it, and the hash is in the PR comment that carries this report, because a file cannot print the hash of the commit that adds it.
**Scope.** The blueprint pin, and **chapter 25 only**. Chapters 24 and 26 were not started, and no draft of theirs was touched.

---

## 1. The eight lines

**1. Round.** R2, chapter 25. Created: `polity/blueprints/chapters/` (30 files copied from the planner branch), `polity/blueprints/SPEC-PIN.md`, `polity/book/src/26-elections-rpa.html`, `tools/figures_ch25.py`, `polity/audit/REPORT-R2-01.md`. Edited: `tools/check_numbering.py`, `tools/build_book.py`, `tools/figures_all.py`. The build rewrote `polity/book/26-elections-rpa.html`, `index.html` and `read.html`, and changed one line of `polity/book/24-non-constitutional-bodies.html`, its next-page link, without its source being touched. Commit: one, on `arena/fee670f7-mp`, parent `c94b16f`.

**2. The baseline, re-run before anything was written.**

```
git log --oneline -1
c94b16f R1 report amendment: four four option items on 01c, not two

python3 tools/check_numbering.py | tail -3
TOTALS: headings 370, plain visible number 370, lettered 0, disagreeing 0
REFERENCES: 158 tokens, 143 point at a station, 15 are decimal magnitudes and not references,
            0 carry an old label only, 0 point nowhere
SWEEP: labels, blueprints and references agree                 exit 0

grep -c '^[^#]' tools/figure_allow.tsv
93

figures, on the 30 built pages and not on read.html
391        stations 357
```

After this round: **headings 376**, `REFERENCES` **159 tokens, 144 at a station, 0 point nowhere**, ledger **93**, **392 figures**, **363 stations**. The six new stations are `s25-0` to `s25-5`.

**3. Stations.** **6 of 6**, exactly as the blueprint names them: `s25-0` to `s25-5`, with `data-num` 25.0 to 25.5 and `data-chapter="25"`. No station is `to verify` only. Three figures inside `s25-5` are marked `to verify as on 30 October 2026`: the 163 seats, the 66 seats and the turnout, each with the Commission's results page named as the source the pack relies on and could not be opened from here.

**4. Produced.** One page, six stations, one figure, and nothing else. **0** exam items, **0** models, **0** facsimile pages. The chapter prints no previous year question: the pack's one PYQ block (`P-003`) is low confidence with the paper and the wording unverified, so the page records the question as the pack's and marks it `to verify` rather than printing it as a paper.

**5. Checkers, exit codes pasted.**

```
tools/check_numbering.py            exit 0
    BLUEPRINTS: 42 page file(s) named by 28 chapter blueprint(s)
    BLUEPRINT RULE: 30 of 30 page(s) print the display number their blueprint states
    TOTALS: headings 376, plain visible number 376, lettered 0, disagreeing 0
    REFERENCES: 159 tokens, 144 point at a station, 15 magnitudes, 0 old label, 0 nowhere
    SWEEP: labels, blueprints and references agree
tools/check_numbering.py --blueprints /tmp/nonexistent   exit 2   (the new failure mode, quoted below)
tools/build_book.py --check         exit 0   ALLOWED: 93 figure problem(s) under 93 allowance line(s), cap 93
tools/build_book.py --stale         exit 1   STALE: 0 page(s) behind or ahead of their own source
tools/check_units.py                exit 0   UNIT CHECK: 19 count(s) without a base on 30 page(s)
tools/check_polity.py               exit 0   checked 40 pages, 774 diagrams, all clean
tools/nodash.py                     exit 0   no dashes on the served surfaces
```

**6. `figure_allow.tsv`: 93 before, 93 after.** No line added, removed or edited, and the cap is untouched. The one new figure trips no structural check, so it needs no line: the build's own count of figure problems is 93 before and after, which is the whole ledger. The other two draft figures are retired rather than converted, so the page carries one figure and not three.

**7. Numbers in the plan that this tree contradicts.** Seven, named.

**a. The blueprint directory was not in this tree.** R1 left it open; this round closes it. All 30 files were copied from `arena/edcf8c4f-mp` at `6abada8` with `git archive`, nothing was edited, and `polity/blueprints/SPEC-PIN.md` records the branch, the commit, the date, the read-only rule and what requires a re-copy. `tools/check_numbering.py` now **fails**: a missing directory prints `BLUEPRINTS: MISSING` and returns **exit 2**, where it used to print a note and pass. Measured: `--blueprints /tmp/nonexistent` exits 2. The default path is now the pinned directory, so the plain command runs the rule with no argument.

**b. The draft is not 1,805 words.** Measured on this tree, the draft's article text without its SVGs is **1,351 words**; the blueprint's own count of **1,416** includes the text inside the three hand-embedded drawings, which the new page does not have. The 1,805 is not reproducible by either method.

**c. "s25-5 is the heaviest station in the three at 21 blocks" is 6 blocks here.** Part 19 carries **34** chapter 25 blocks in all, which matches the plan, and **6** of them are homed at `s25-5`: F-039, F-040, F-041, M-003, M-004 and P-003. No grouping of the pack gives 21 for that station.

**d. "Expect the page to roughly double" is 2.9 times.** Station text runs **4,047 words** against the blueprint's 1,416, and 4,186 words for the page with its opening block. The growth is the seven pattern elements on six stations and all 34 blocks, and no sentence of the draft was dropped to keep the number down. **This is the one place I would expect to be pushed back on**: three times is not "roughly double", and the shortest honest repair is to cut the four `The State's case` lines that say no block is held for the station.

**e. The blueprint's station band is not met, and the built book does not meet it either.** Blueprint section 13 puts a teaching station at 200 to 380 words. This page runs 445 to 941. Chapter 23, already served, runs 8 stations and 7,197 words, an average of **899**; chapter 24 runs **610**; chapter 22 runs **394**. The band is contradicted by the tree as it stands, and it was not introduced here.

**f. The blueprint retires `exam` and `quiz` to chapter 27, which does not exist.** Following that literally would have dropped 427 words of the draft, against R2's own acceptance that every content sentence survives. So the six propositions of law and the five answered questions were placed in the stations they belong to, and the two ids are retired with nothing lost: the roll at 325 was already in `s25-0`, the age and the registration in `s25-1`, the conviction in `s25-2`, the petition and NOTA in `s25-3`, and the model code in `s25-4`. When chapter 27 is built, official paper text belongs there and this page keeps the propositions.

**g. A planned contents row makes a dead link.** `book/28-elite-document` is a `planned` row, so a nav link to it pointed at a file that does not exist. `nav()` now picks the previous and next **written** rows, which changes exactly one page, this one, and leaves every other page's navigation as it was. The row itself, and its printed `28`, are still there and are still the planner's open item (R1 line 7e).

**8. Dashes.** 0 em dashes and 0 en dashes per file, in all 41 files this commit touches: 30 blueprint files, `SPEC-PIN.md`, `check_numbering.py`, `build_book.py`, `figures_ch25.py`, `figures_all.py`, the new source page, the three rebuilt pages plus chapter 24's one line, and this report. Counted as U+2013 and U+2014.

---

## 2. The pin

| Reading | Value |
|---|---|
| Branch | `arena/edcf8c4f-mp` |
| Commit | `6abada8e983d0cbc962c0ba3ae28f81aaf108162` |
| Read at | 30 October 2026 |
| Files copied | 30, into `polity/blueprints/chapters/` |
| Chapter blueprints | 28, which name 42 page files |
| Pages checked against them | 30 of 30 pass, up from 29 of 29 |
| Named and not built | 12, reported by name and absent from the check rather than failed |

`SPEC-PIN.md` also records the rule that the blueprints are the specification and not a place to author: a disagreement is resolved by changing the page, never by editing a blueprint to match a page.

---

## 3. The id table

The draft's six word ids are the old convention. The blueprint's station map gives the mapping, and the count is six stations in and six out.

| Old id | Old words | New id or ids | New words | What moved |
|---|---:|---|---:|---|
| `framework` | 116 | `s25-0` and `s25-1` | 445 and 617 | the six articles to `s25-0`, the two Acts and the vote to `s25-1` |
| `process` | 49 | `s25-4` | 586 | the sequence caption, now the statutory-sequence paragraph beside the figure |
| `disqualification` | 54 | `s25-2` | 577 | the five grounds caption, kept as the paragraph on what the list means for Parliament |
| `cases` | 316 | `s25-3` | 881 | the six cases, the petition and the money |
| `exam` | 210 | spread over `s25-0` to `s25-4` | counted in those stations | the six propositions of law, one in each station it belongs to |
| `quiz` | 217 | spread over `s25-1`, `s25-2` and `s25-5` | counted in those stations | the five answered questions, as the checks each station already asks |
| the lead block | 80 | the opening block | 139 | the dek, and a settles list in place of the hero badges |
| the chapter's own new station | none | `s25-5` | 941 | the State's numbers, from six blocks the draft never reached |

**Six stations, 4,047 words of station text, and 34 of 34 blocks used.** The check that no fact was lost: every distinctive token of the draft, 37 of them, including the section numbers, the article numbers, the years and the citations, appears in the new page. Two failed on the first draft of the page (`Article 325` and `section 80A`, both written there in a shortened form) and both were put back in the plain form the draft used.

---

## 4. The three acceptance items from the station map, quoted and answered

**One.** "the model code prints OUTSIDE the six steps, because it is not a statute and a page that lists it as a step teaches the wrong thing". The page prints the six steps as six boxes, 1 the roll to 6 the count, and draws the model code as a **bracket under the middle four boxes** and under nothing else, with the words "The model code of conduct covers this stretch, and it is not a step" and "no section number, no statute, no penalty of its own" inside the drawing. The prose says the same thing twice, once as the trap pair and once in the seven errors box: "The model code of conduct is not a statute and not a step in the poll."

**Two.** "s25-5 is the heaviest station in the three at 21 blocks: the 230 seats and the 17 November 2023 result are sourced or marked to verify with today's date, never asserted". The **230 seats** are printed plainly, with the Delimitation Order of 2008 and Article 332 as the instrument, because the order is not a moving figure. The **163 seats, the 66 seats and the turnout of about 77 per cent** are printed **to verify as on 30 October 2026**, with the Commission's results page named as the source the pack relies on; this tree cannot open that page, so the number carries the date instead of an assertion. The date of the poll and the single phase are printed plainly, because they are fixed.

**Three.** "s25-2 keeps Lily Thomas and the seat that falls the same day". `s25-2` prints section 8(3) verbatim, the two year threshold, the six year tail, Lily Thomas of 10 July 2013, and the worked arithmetic: sentenced on 1 March 2024, disqualified that day, released 1 March 2026, disqualified until 1 March 2032. The trap pair says that the only thing that restores the seat is a stay of the conviction, and an appeal on its own does nothing.

---

## 5. The three draft figures

| Draft figure | What it drew | Converted or retired |
|---|---|---|
| Fig 26.1 | the sequence of an election | **converted** as `ch25-steps` in `tools/figures_ch25.py`, registered in `figures_all.py`, drawn by the `flow` layout with the model code as a bracket |
| Fig 26.2 | the grounds of disqualification | **retired**; the five heads and the article grounds are a list in `s25-2`, and a drawing of five boxes with no relation between them would have been the panel the figure contract exists to stop |
| Fig 26.3 | the course of electoral reform | **retired**; the six cases are a dated list in `s25-3` and the paragraph beneath it carries the reform argument, which is the same content in the shape a reader can copy into an answer |

**No hand-embedded SVG was pasted through.** The served page carries exactly one `<svg>`, and it is generated: `data-layout="flow"`, a `data-kind="plate"` twin, `role="img"` and an aria-label stating the relation, 29 text nodes, smallest font 11.0px, arrows between the six boxes and a bracket path. The figure is drawn at W 980 with its height measured from its own captions, so no citation wraps out of its box; the first attempt did, at 11px, and the box height is now computed from the wrapped text before anything is drawn.

---

## 6. What this round did not do

1. Chapter 24 and chapter 26 were not opened, and neither draft was edited. Chapter 24's served page changed in one line, its next-page link, because the build now points it at the chapter that exists.
2. No allowance line was added, and the ledger did not move.
3. The page is in `read.html` and in the contents rail because it builds; the build ran before the report, and `--stale` reports zero pages behind.
4. The printed `28` row in the contents is untouched, and the dead link to it is gone from this page only.
5. No PYQ item was printed, because the pack's one block is low confidence and its paper is unverified.
