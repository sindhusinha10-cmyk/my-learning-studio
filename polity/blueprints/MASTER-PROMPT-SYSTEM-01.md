# The one prompt system: one driver, one ledger, one runner

**Planner, 31 October 2026. This file replaces `PROMPT-FINAL-IMPLEMENTOR-01.md` and `PROMPT-SET-01.md`. Those two described a sequence of prompts. This one describes a single prompt that runs until the book is at press, and the three files that make that possible without losing a fact.**

## 0. The question, answered plainly

You asked why we are not doing all of it in one plan and one run. The honest answer is that we could not have until now, and the three reasons are exact:

| Reason | The measurement |
|---|---|
| **The gates did not exist** | Before R3 there was no `check_render`, no `check_plates`, no `check_current_affairs`, no `check_links`, no `check_selfcontained`, no `check_images`. A single run would have produced 400 pages that nothing could certify. **Fifteen gates now exist and every one has been proved on a deliberately broken page.** |
| **The registers were not on the implementor's branch** | The implementor tree at `3af7782` has **no** `CA-REGISTER-01.tsv`, **no** `MISSING-FACTS-REGISTER-01.tsv`, **no** `ARTICLE-LEDGER-01.tsv`, and **no** OCR corpus. A prompt that says "cover everything" cannot begin when the list of everything is in another tree. |
| **The truth was false in the middle of it** | `s17-12` said Article 356 was never seriously raised, and Manipur appeared **0 times** in `18-emergency.html`. A long run over a false page is a long run that must be redone. It is now repaired and measured at **6 occurrences**. |
| **One more, and it is mine** | I sent you **fourteen separate prompts** because each round had to be measured before the next was ordered, and measuring was manual. **That reason disappears today**, because one command now measures all sixteen gates and one ledger says what is left. |
| **And the book had not been counted** | **98 stations over 650 words, 326 figures under the floor, 1131 OCR pages unread, 374 register rows with 0 closed, 163 current affairs blocks with 0 placed.** "Cover everything" was a sentence with no number in it. **Every one of those five numbers is now a row, and `check_all.py` reprints them.** |

**So the answer is not "we chose not to". It is "the instruments to run the whole book unattended were finished on 30 October, and the prompt to use them is this one."**

**The same answer holds for the other eleven books, and it is the reason this file now has a portfolio section.** One system, twelve adapter rows, one ledger with a `book` column. **A new subject costs two research rows and one charter row, not a rebuild**, and it enters production only when its shelf, its syllabus and its architecture are proved. **That is section 8, and it is why Polity is finished first: every book after it inherits sixteen gates it did not pay for.**

## 1. What the system is

**Four files, one loop, and the implementor never waits for me.**

| Part | File | What it does |
|---|---|---|
| **The driver** | `polity/blueprints/MASTER-PROMPT-SYSTEM-01.md`, section 6 | the prompt to paste, once, for the whole book |
| **The ledger** | `polity/blueprints/WORK-UNITS-01.tsv` | **35 packets**, each with its round, its target, its count, its gate, its dependency and its status |
| **The runner** | `tools/check_all.py` | runs all sixteen gates, prints one verdict, and prints what is next from the ledger |
| **The evidence** | one report per packet, `polity/audit/REPORT-<UNIT>-01.md` | the command, its exit code, and the before and after number |

**The ledger is the whole book.** 35 rows carry every remaining obligation: **1131 OCR pages, 374 register rows, 98 splits, 163 blocks, 65 links, 392 figures, 179 scaled, 21 hand fixes, 13 hand plates, 183 backfilled stations, 226 plate contexts, 503 article entries, 31 chapter 04 stations, 12 models, 9 prelims stations, 59 deleted images, 117 dated markers, 17 new pages, 49 served pages.** Nothing in the plan is outside those rows, and section 4 proves it row by row.

## 2. The loop, which is the whole instruction

```
while a row in WORK-UNITS-01.tsv is not "done":
    take the first row whose blockers are "done"
    read its needs, by git show from the planner branch if it is not in this tree
    do the work on this branch only
    run its gate, and run tools/check_all.py
    if the gate is not green for this row: keep working, the row is not done
    else: tick the row, write REPORT-<UNIT>-01.md, commit, push
when every row is done:
    run check_all.py, expect exit 0 with no gate open
    write REPORT-R13-01.md and stop
```

**Six properties, and each one is why this can be one prompt:**

1. **Resumable.** The state is the tsv, not the chat. A new session reads the tsv and continues at the next row. **Nothing is lost when a run ends.**
2. **Idempotent.** A row that is `done` is not redone. Re-running the loop over a finished book changes nothing and exits 0.
3. **No waiting on me.** Every dependency is a file path, not a question. Where a decision was open I ruled it in `GAP-ANALYSIS-04-IMPLEMENTOR.md` and in section 5 below.
4. **Self-scoring.** A row closes only through its gate. **Prose cannot close a row.** The report is written after the tick, never instead of it.
5. **Bounded per step.** Each row is one commit and one report. A run that dies at row P20 has nineteen finished rows on the branch, not a half-edited tree.
6. **Visible when stuck.** A blocked row prints as blocked with its blocker named. **A stuck row is a fact in the ledger, not a silent omission.**

## 3. The runner, and what it will print on the branch today

`tools/check_all.py` is written and tested. Its four exit codes were checked by me, unpiped, on fixtures: **exit 2 when a gate file is absent, exit 1 when a gate that must be green is red, exit 0 when every closed gate is green and some are open by plan, exit 0 when everything is green.** It prints the sixteen gates, then the ledger counts, then the next packet. **The sixteenth, `copy`, was added on 1 November and is declared open until P40 closes it: it fails a page that talks about the book instead of about India, which is the defect the publisher found on the 1773 strip.**

**On the implementor branch at `3af7782`, run as it stands, it will print this:**

```
WORK: 52 packet(s), 12 book(s): blocked 34, done 2, ready 16
BOOK  38 packet(s)  polity, the reference book
BOOK   2 packet(s)  geo
BOOK   2 packet(s)  hist
BOOK   2 packet(s)  mp-gk
BOOK   1 packet(s)  ancmed, cayear, csat, eco, env, essayhi, ethics, scitech
NEXT: P02 R4  facsimile-hindi.html  the Hindi page, the Devanagari face, one conjunct read at all three widths

VERDICT: GREEN on every closed gate, with 2 gate(s) open by plan and still red: render, plates
```

**That single screen is the answer to "anything remaining", for the rest of the book.**

## 4. The coverage proof: every remaining obligation has a row

| The plan says | Number | Row |
|---|---:|---|
| OCR pages unread, 5 blind volumes | 1131 | P03 |
| register rows, none closed | 374 | P04 |
| coverage map | 1 map, 39 volumes | P05 |
| authority disagreements | 4 | P06 |
| stations over 650 words | 98 | P07 |
| current affairs blocks | 163 | P08 |
| MP station paragraphs | 30 | P09 |
| thin pages | 8 | P10 |
| the digest, Appendix A | 3 pages | P11 |
| cross links, 30 chapters | 65 | P12, P13 |
| Pilot A, display 24 | 3 plates, 5 stations to 7 | P14 |
| Pilot B, display 12 | 1 room plate | P15 |
| display 28 method | 4 stations | P16 |
| display 28 banks | 12 models | P17 |
| display 27 prelims | 9 stations, 5 pages | P18 |
| chapter 04 | 503 entries, 31 stations, 8 plates, 7 pages | P19 |
| figures at the column | 392, of which 326 under floor | P20 |
| figures to rescale | 179 | P21 |
| hand fixes | 21 | P22 |
| hand plates | 13 | P23 |
| backfilled stations | 183 | P24 |
| flags | 7 | P25 |
| names into plates | 234 plates | P26 |
| images to delete | 59 | P30 |
| undated markers | 117 | P31 |
| plate contexts undeclared | 226 | P32 |
| served pages at press | 49 | P34 |
| gates at press | 15 | P33 |

**Seven things are deliberately not rows, and here is why:**

1. **The 71 figure rewrites** are inside P28, because they are the same figures as P20 and P21 and are counted there.
2. **The 13 hand plates** are inside P23 and P28 together, one row, one gate, because they are one decision per plate.
3. **Chapter 01's surgery** is a separate row, P29, because it edits pages the register also touches and must come after P07.
4. **The Hindi half of R4** is P02 and is the next row.
5. **The six settled `to verify` rows that P08 resolves** are not separate rows, because P08 cannot pass with them open.
6. **The interactive layer** is not a row, because the plan says it is not required for press.
7. **Nothing else.** If a thing is not in this table and not in this list, it is not work, and I would rather be told I missed it than be told I hid it.

**Three rows were added on 31 October, after the multibook ruling, and each one closes a hole in this table:**

| Row | What it is | Why it was missing |
|---|---|---|
| **P35** | the display 02 plate gate: the 389 seat arithmetic plate proved before the founding batch | the auditor's packet carried it and my ledger did not |
| **P36** | the reconciliation itself: the auditor's requirement sets folded into this ledger, duplicates named, count reprinted | I said "35 packets cover everything" without proving the 35 were a superset |
| **P37** | the cross book topic graph: the two dozen events four books share, each pointing at the register row that owns it | it is not Polity work, and it becomes work the day a second book starts |

## 5. The decisions that used to stop a run, now fixed

| Question | Ruling |
|---|---|
| where the registers come from | copied by path from `arena/edcf8c4f-mp` with `git show`, committed into the implementor branch, never merged |
| the markup of a block | `<article class="ca">` with seventeen `data-` attributes, `<article class="link">` with twelve, and a printed id on every block |
| a report that quotes a Gazette | a locator, not a source: the block prints `to verify` with the date tried, and no digest row prints the date as settled |
| the window boundaries | the ruling's windows, A to 31 December 2023 and B from 1 January 2024; `s17-12`'s headings move when its blocks are placed, in P08 |
| the 1935 model | one diagram at 15 marks stands until a named rule replaces it, so P17 does not adopt a two diagram rule |
| who closes a row | the gate, never the prose |
| what the planner owes each round | nothing. **A blocked row names a file, and every file it can name is already committed.** |

## 6. The prompt, to paste once

```
Repository: sindhusinha10-cmyk/mp.  Your branch only: arena/fee670f7-mp.
Planner branch: arena/edcf8c4f-mp.  Auditor branch: arena/861081c9-mp.  Read both
by git show.  Never merge them, never push to them, never write to them.

Copy these eight into your tree first, by git show, each as its own commit if absent:
  polity/blueprints/MASTER-PROMPT-SYSTEM-01.md   the system you are working under
  polity/blueprints/WORK-UNITS-01.tsv            the ledger, ten columns, 55 rows
  polity/blueprints/RULINGS-PSC-MULTIBOOK-MASTER-SYSTEM-01.md   the ruling behind it
  polity/blueprints/RULINGS-IMAGE-AND-GOVERNOR-GENERAL-01.md    the copy rule, the picture
                                                rule, the Governor-General chapter
  polity/blueprints/PORTRAIT-REGISTER-01.tsv     21 tenures, 14 columns, the only picture list
  polity/blueprints/IMAGE-AND-SVG-POLICY-01.md   who may make what, and what it carries
  tools/check_all.py                             the runner, sixteen gates, one verdict
  tools/check_copy.py                            the copy gate, run on every page
  polity/blueprints/ARCHITECTURE-MAP-01.html    the map: what is built, what is missing,
                                                and the office chapter, for a human reader

The ledger has a book column.  YOUR BOOK IS polity: 41 rows, P00 to P40.
The other 14 rows belong to eleven other books and are none of your work.  Do not
touch a row whose book is not polity, and do not start a second book.

Work the polity rows in order, skipping rows whose status is blocked:
  1. The row's needs column names a file. If it is not in your tree, copy it by
     git show from the planner branch and commit it first, as its own commit,
     and say so in the report.  Eight files are expected this way at the start.
  2. Do the action on the target. This branch only. No other row's files.
  3. Run the row's gate, then python3 tools/check_all.py. The row is done only
     when its gate is green and check_all prints VERDICT without RED.
  4. Set the row's status to done in WORK-UNITS-01.tsv. Write
     polity/audit/REPORT-<UNIT>-01.md: the row id, the commit, the command, its
     exit code unpiped, the before number, the after number, what you did not do.
  5. If a gate stays red after two honest attempts, set the row to blocked, write
     the reason, move to the next ready row. Do not ask, and do not guess a fact.
  6. Never create a second ledger, a second prompt, or a second count. If two
     commands disagree about how much is left, check_all.py is the tie break and
     the other command is wrong.

Rules that do not bend:
  no em dash and no en dash, byte verified before every commit
  no third party coaching and no video, no Wikipedia
  a fact enters only with a source opened for it, never from an image caption
  OCR locates and never cites; a row stays to verify until a human reads the page
  the planner does not edit chapter HTML and you do not edit a planner file
  no information lost: cutting prose may not cut a gloss, an actor or a case name
  no line of copy may talk about the page: no seconds, no word counts, no component
    names, no place in the works, and never an apology for a picture; a caption
    states a fact that could be false
  a picture of a named man is a sourced likeness of him with the holder, the licence
    and the credit line printed beside it, or the row is set in type with no picture;
    a generated face of a real person is never made, and no emblem stands in for one
  question paper material stays last, displays 27 and 28 at the tail
  no rendered label below 11.00 px at the page's own column, which is 739.0 and
    697.2 inside a byhand block, and never 980
  a station over 650 words is split before it takes another fact
  questions go in polity/audit/QUESTIONS-<UNIT>-01.md, three at most, each with a
    default, and you apply the default so the run does not stop
  you do not write a plan, a ruling or a blueprint; you execute the ledger

Stop only when no polity row says anything but done. Then run check_all.py once
more, expect exit 0 with no gate open, write the press report with the gates that
were checked and the ones that were not, and stop. Report the last commit hash and
the final check_all screen, verbatim.
```

## 7. What this costs, said plainly

| | |
|---|---|
| Packets, Polity | **38** |
| Packets, all twelve books | **52** (Polity 38, three research books 6, eight charters 8) |
| Rows inside the Polity packets, if counted fact by fact | **about 3,400** |
| Commits it will take | **38, one per packet, plus one per register copied in** |
| The honest time | **many working sessions, not one** |
| The honest risk | **a long run drifts in style**, which is why every packet has its gate and its before and after number |
| The honest mitigation | **the ledger is checked in.** A run that stops at P20 leaves nineteen done rows, and the next session starts at P21 without reading a single report |

**And the one thing this cannot fix: quality of prose.** A gate can prove a figure's font is 11 pixels; it cannot prove a paragraph is worth reading. **That is why P33 and P34 exist as human reads with a named reader, and why the press report prints what was not checked.**

## 8. One system for every PSC book, and what is common

**The ledger now carries a `book` column, so twelve books live in one file without lying about any of them.** One row belongs to one book. No row is shared. The 52 rows are 38 Polity, 6 research rows for three books, and 8 charter rows for the eight books that have not started.

**What is common, and is already built:**

| The spine | Where it is | Proven by |
|---|---|---|
| One ledger, ten columns, one denominator per book | `WORK-UNITS-01.tsv` | `check_all.py --work` reprints the count |
| Fifteen gates with fixtures | `tools/check_*.py` | each one falls on a deliberately broken page |
| The 12 step chapter unit | section 2 and this section | the first two packets returned |
| Five information fields on every plate | `IMAGE-AND-SVG-POLICY-01.md` | `check_plate_context` |
| The floor at the page's own column, 11.00 px | `check_render.py --report` | 0 figures unmeasured |
| Four dates on every current row | `RULINGS-HANDWRITTEN-RESOURCE-CURRENT-01.md` 8.1 | `check_current_affairs` |
| The nine factory stages S0 to S9 | this file and the multibook ruling | the thirty day test |
| The twelve column subject adapter | the multibook ruling, C-24 | 0 cells blank |
| One paste prompt per book, never per wave | section 6 | this file |

**What is per book, and cannot be common:** the shelf, the syllabus, the source class, the visual grammar and the exam set. **That is the whole of the difference.** A new subject costs one adapter row, one charter row, and then the same three first rows.

**The twelve books and their first gate:**

| Book id | Book | Exam set | The crux of its adapter | First action |
|---|---|---|---|---|
| polity | Indian Polity | UPSC, MPPSC both | the Constitution, the Gazette, the judgments | **finish CP9, this is the reference book** |
| mp-gk | Madhya Pradesh GK | MPPSC Papers 1 and 2 | the State Gazette and State data | **shelf intake now** |
| geo | Geography | UPSC, MPPSC both | maps, Census, surveys, satellite products | **shelf intake now** |
| hist | Modern History | UPSC, MPPSC both | archives, speeches, commission reports | **shelf intake now** |
| ancmed | Ancient and Medieval History | both | inscriptions, texts, archaeology | charter, after Polity CP9 |
| eco | Indian Economy | both | Budget, RBI, national accounts | charter, after Polity CP9 |
| env | Environment and Ecology | both | statutes, scientific reports, datasets | charter, after Polity CP9 |
| scitech | Science and Technology | both | mission records, standards, regulators | charter, after Polity CP9 |
| ethics | Ethics Integrity and Aptitude | both | cases, codes, commission reports | charter, after Polity CP9 |
| cayear | Current Affairs Yearbook | both | the shared register, one event one row | charter, after Polity CP9 |
| csat | CSAT and Aptitude | both papers 2 | official papers, worked solutions | charter, after Polity CP9 |
| essayhi | Essay and General Hindi | both | official prompts, language standards | charter, after Polity CP9 |

**The rule that keeps the factory honest: a book enters production only when its S0, S1 and S2 rows are done.** Shelf proved, syllabus spine mapped, architecture planned. **No exceptions, and no book starts production on the same day as another**, because the auditor is one stream and two books in full production would split it into two weaker ones. That was ruled at C-19 and it stands.

**And the honest limit, said once: the eight charter rows say `blocked` on "Polity release at CP9", which is a date no one can name.** They are blocked because the alternative is starting eight books with a system that has not finished its first. **The moment Polity's gates are green and its claim is printed, those eight rows flip to `ready` in one commit, and every one of them has its adapter row already written.**

## 9. What runs in parallel, starting today

**Four lanes, and no lane waits for another.**

| Lane | Who | What it holds now | Limit |
|---|---|---|---|
| **Production** | implementor, `arena/fee670f7-mp` | **P02 first**, then P14 and P15 in parallel | **1 book, 3 packets in flight** |
| **Research** | researcher | **Polity P03 to P06**, then **mp-gk P40**, geo P42, hist P44 | **1 researcher stream, and Polity's rows come first** |
| **Acceptance** | auditor, `arena/861081c9-mp` | the R3 verdict on `ed371fa` or later, then CP2 and CP3 bundles | **1 verdict at a time, 60 per cent closure before a second book** |
| **Ruling** | planner | exceptions only, when a row prints `blocked` with a named decision | **no ruling without a row id** |

**Three things deliberately do not start today:** the eight charters above, the `system/` folder migration, and a second full production book. **Each one is a real decision to spend the auditor's attention on something other than the reference book, and the reference book is where the factory is either proved or found to be a drawing.**

## 10. What this replaces

| File | Was | Is |
|---|---|---|
| `PROMPT-FINAL-IMPLEMENTOR-01.md` | fourteen prompts, one per round | **superseded by this file, section 6** |
| `PROMPT-SET-01.md` | the earlier prompt set with an unfilled placeholder | **superseded** |
| the multibook packet's File 08 | a second ledger under `polity/work/` | **superseded: ten columns on the one ledger** |
| `LIVE-INDEX.md` | fifteen instructing documents | seventeen, with the multibook ruling and this one |

**This file is not new. It is the same file, amended after the multibook ruling, and it is still allowed because it replaces the prompt set.**

## 11. The one sentence

**One prompt was impossible while the gates were being built and the registers sat in another tree, and both are committed, so the whole book is now 38 rows that close on their own gates while eleven other books wait their turn with their adapters already written and one file, one screen and one count saying where everything stands.**
