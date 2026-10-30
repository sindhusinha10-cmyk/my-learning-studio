# The prompt set: one prompt to run everything, and one prompt per round

**Planner, 31 October 2026. Everything an implementor, a researcher or an auditor needs said to them, in one file, so that no instruction lives only in a chat message.**
**This file supersedes `PROMPTS.md` as the thing you paste. `PROMPTS.md` stays as the index of documents; this file is the index of instructions.**

## 0. How to use it

- **`P0` is the one prompt.** Paste it, and the implementor runs the eleven rounds in order, one round per commit, stopping only to file questions.
- **`P1` to `P11` are the same work, one round at a time**, for when a round needs to be restarted, reviewed separately, or handed to a second implementor. **`P0` points at them, so they are never out of date separately.**
- **`P12` is the researcher. `P13` is the auditor. `P14` and `P15` are the question and answer prompts.**
- **Two placeholders only:** `<PLANNER_SHA>`, the commit that carries this file, taken with `git log -1 --format=%h -- polity/blueprints/PROMPT-SET-01.md` on the planner branch; and `<ANSWER_BRANCH>`, the branch the publisher answers in.
- **If a prompt and a document disagree, the document wins**, because the prompt points at documents and the documents are the record.

---

## P0. The one prompt

```
You are the implementor of a UPSC GS-II and MPPSC polity book that is already 26 of 29
chapters built. Your job is to finish it. Work through the eleven rounds below in order.

REPOSITORY AND BRANCHES
  repo            sindhusinha10-cmyk/mp
  your branch     arena/fee670f7-mp     baseline 53d576e
  planner branch  arena/edcf8c4f-mp     commit <PLANNER_SHA>
  auditor 2       arena/861081c9-mp     commit e544e65
  Read the planner branch by fetch and git show. NEVER merge it, never push to it,
  never check it out.

READ FIRST, IN THIS ORDER, ALL BY git show <PLANNER_SHA>:<path>
  1  polity/blueprints/LIVE-INDEX.md              the thirteen documents that instruct
  2  polity/blueprints/MASTER-PLAN-COMPLETION-01.md   the eleven rounds, the press gates
  3  polity/blueprints/IMPLEMENTOR-PACK.md        every round in detail, the standing rules
  4  polity/blueprints/R3-IMPLEMENTATION-01.md    how R3 is built, item by item
  5  polity/blueprints/IMAGE-AND-SVG-POLICY-01.md
  6  polity/blueprints/QUESTION-PROTOCOL-01.md
  7  polity/blueprints/SELF-CONTAINMENT-STANDARD-01.md
  Everything else in the repository records; it does not instruct.

THE ELEVEN ROUNDS, IN THIS ORDER, ONE COMMIT EACH
  R3   the instruments and truth gates, per R3-IMPLEMENTATION-01, six sessions
  R4   the handwritten facsimile proof page, per rounds/R4-facsimile.md
  R11  the shelf closed: read the OCR corpus, triage 374 register rows to zero
  R9   current affairs 2020 to press: the register and a dated paragraph per station
  R5   display 28, the method half, 29a-0 to 29a-3
  R6   display 28, the banks and 12 facsimile models
  R7   display 27, the prelims bank, nine stations
  R10  cross links, three to five per chapter with a reason sentence
  R12  chapter 04, 503 article entries, the dot map, three ledgers
  R8   backfill, the 71 figure rewrites, chapter 01 surgery, the image deletion LAST
  R13  nothing but the press audit, every gate read fresh

RULES THAT BIND IN EVERY ROUND
  one round, one commit, one report; never two rounds in one commit
  no fact without a source opened for it; to verify with a date is a pass
  zero em dashes and zero en dashes, checked bytewise before each commit
  every number in a report carries the command that produced it
  an exit code comes from the process, never from a pipe
  the allowance ledger stays at 93 lines and may only shrink
  no plate without a sourced fact, a declaration and a key in words
  no picture leaves a page without a named carrier
  no new raster image; the 57 images are deleted at the end of R8, not before
  you may not write a research block; proposals only, STATUS: proposed

WHEN YOU ARE UNSURE
  Do not ask in chat. Take the default, mark it "assumed, see Q-Rn-nn" in the report,
  and at the END of the round write polity/audit/QUESTIONS-Rn-01.md on your branch,
  per QUESTION-PROTOCOL-01.md: at most three blocking, every question with a default.
  Answers will appear as polity/audit/ANSWERS-Rn-01.md on <ANSWER_BRANCH>;
  read them by git show and apply them in the next commit, never by amending.

START WITH R3 AND STOP AFTER ITS REPORT, unless the report is green, in which case
continue to R4 in a new commit. Do not plan. Do not write a new planning document.
```

---

## P1. R3, the instruments

```
ROUND R3 ONLY. Repo sindhusinha10-cmyk/mp, your branch arena/fee670f7-mp, baseline 53d576e.
Read: polity/blueprints/R3-IMPLEMENTATION-01.md at <PLANNER_SHA>, then R3-WORK-ORDER.md.

Build, in the six sessions of R3-IMPLEMENTATION-01 section 1:
  1  the elite rows at build_book.py:131, build_polity.py:152, chapter_data_c.py:197,
     make_prompts.py:54, plus the check_numbering rule that a planned row may not hold
     a display number another chapter owns; and the two dead markers, deleted with the
     figure that carries the event named in the report
  2  tools/check_render.py, the 11 pixel floor, computed, with --selftest
  3  the printed figure number gate and the 14 holes on 01c closed by renumbering
     in document order; figure_allow.tsv migrated to figure slugs, 93 rows before and after
  4  tools/check_annot.py, proven by removing a pin's source line;
     check_plate_context.py --strict --strict added as --since <sha>;
     tools/check_images.py, the image ledger gate
  5  tools/check_selfcontained.py with its four checks and its false positive rules;
     tools/book_status.py writing polity/audit/GENERATED-STATUS-01.md
  6  the four standing gates re read unpiped, and the report

Do not rewrite a figure below the floor. Do not add an allowance line. Do not annotate
a served scene. Do not wire a red gate into --check. Do not move an image file.

Report the nine lines of R3-IMPLEMENTATION-01 section 13, each with its command.
Then write QUESTIONS-R3-01.md if anything is open.
```

---

## P2. R4, the facsimile proof

```
ROUND R4 ONLY. Read polity/blueprints/rounds/R4-facsimile.md at <PLANNER_SHA>.
Build ONE page, polity/work/exam/facsimile-proof.html, not in the served book.
A real question from chapter 01's served mains stations, answered at its own word budget
from facts the page already carries. Cream #fbf8f1, rules every 26px at 1px #d9e2ea,
margin 64px #e0a0a0, ink #1c2b4a, Kalam 2.001 with the {{A}} prefix, 16 to 19px on 26px
leading. One hand drawn diagram, in the body where the argument turns. No image inside
the page. The answer stays selectable text.
Acceptance: tools/check_fonts.py green; renders at 1200, 768 and 360 read; the seven
marks readable in under a minute; the five questions of the round file answered.
Report: the five answers, the byte cost, the three renders, the seven marks.
```

---

## P3. R11, the shelf closed

```
ROUND R11 ONLY. Read polity/blueprints/R9-R11-WORK-ORDER.md part R11 at <PLANNER_SHA>.
  read the OCR corpus in polity/research/sources/ocr/ and quote the first and last page
  of each volume with its page number; ten proper nouns off one random page, and if more
  than three are wrong say the corpus is unusable
  triage all 374 rows of polity/research/MISSING-FACTS-REGISTER-01.md into printed,
  substance carried, artefact, or not owed, with zero rows left untriaged
  write polity/research/COVERAGE-MAP-01.md: 28 chapter rows, 30 volume rows capped at
  five missing facts each, and the four authority disagreements with two page citations
  re run shelf_coverage.py with the OCR text and print the row count before and after
Acceptance: grep -c untriaged returns 0; every printed row resolves to a station id.
Research may not edit a chapter file.
```

---

## P4. R9, current affairs

```
ROUND R9 ONLY. Read polity/blueprints/R9-R11-WORK-ORDER.md part R9 at <PLANNER_SHA>.
Build polity/research/CA-REGISTER-01.md: nine fields per row, and a row without
"why it changes the reading" is not a row. Floor: every display chapter carries three
dated events from 2020 or later, one of them 2024 or later; the book carries forty.
Write one paragraph per content station: the date, what happened, the article or bench,
how it changes the reading, the 1950 link. 60 words normal, 120 the cap.
The sixteen owed events of the omnibus audit section 3.1 come first; the eight thin pages
02, 03a, 06, 07, 10, 20, 23, 26 come next, with 20 and 26 first.
Build tools/check_dated.py and wire it: an owed station with no dated event, an event
with no row, a printed row with no matching string, a paragraph over 120 words, a date
past press, a row with no source.
May not: create a current affairs chapter; print a judgment from a summary; exceed 120
words; smuggle back prose that R8 is cutting.
Report: rows by year, by chapter, by status, and what was done about 2021 and 2022.
```

---

## P5. R5, the mains method half

```
ROUND R5 ONLY. Read polity/blueprints/rounds/R5-mains-method.md at <PLANNER_SHA>.
Build 29a-mains-method.html, display 28, four stations:
  29a-0 the directive words, a matrix, both services
  29a-1 the one decision flow: opening kinds, body machines, conclusion kinds, worked
  29a-2 marks to words to minutes, with the parts of every skeleton summing visibly
  29a-3 the seven marks, tiles, each pointing to where it sits on a model page
Migrate ids, do not delete content: question and decode to 29a-0; architecture, page and
mistakes to 29a-1; short and bold to 29a-2. Print the old to new table.
Two figures, both figkit layouts. Allowance: two lines out, zero in. No images.
Until R-37 lands, 29a-2 prints the book's own bands and marks the notification line to
verify with the date. Do not print an MPPSC pattern from memory.
04-mains-answer.html becomes a redirect stub; read.html gains the page after it builds.
```

---

## P6. R6, the mains banks and the models

```
ROUND R6 ONLY. Read polity/blueprints/rounds/R6-mains-banks-and-models.md and
BLUEPRINT-CH27-28-TAIL.md part B at <PLANNER_SHA>.
Build 29b-mains-upsc-bank.html, 29c-mains-models.html, 29d-mains-mppsc.html,
29e-mains-ledger.html. Twelve facsimile models now, not fifty, each on a question the
book itself poses, and every spine carries "practice question, not a previous year
question". Hindi models for at least half the priority set, and read every conjunct on
one printed Hindi page before printing the rest.
Every model page carries its own hand drawn diagram in the body. No image inside a
facsimile. Three plates at most, allowance zero in.
Report: the twelve questions, the word budget of each, the Hindi page read, and the
count of models deferred to a second edition behind R-36.
```

---

## P7. R7, the prelims bank

```
ROUND R7 ONLY. Read polity/blueprints/rounds/R7-prelims-bank.md and
BLUEPRINT-CH27-28-TAIL.md part A at <PLANNER_SHA>.
Five files, display 27: 28a-prelims-how-and-method, 28b-prelims-upsc, 28c-prelims-mppsc,
28d-prelims-mocks, 28e-prelims-ledger. Nine stations.
Buildable today: 28a-0, 28a-1, 28b-1, 28e-0, 28e-1. The four item stations get items
only where an item carries year, paper, number, four options and an opened key.
The chapter prints its own stock: 189 MPPSC questions over 30 years, 183 with a compiled
key, 6 with none, 0 with four options printed, 1 known wrong key, 0 buildable item cards.
Three figures: the decision flow, the 30 year matrix, the four line solution tiles.
Allowance zero in. No images.
Report: items printed, items deferred with the reason, the key count, and the disputed
key printed with both readings.
```

---

## P8. R10, cross links

```
ROUND R10 ONLY. Read polity/blueprints/R9-R11-WORK-ORDER.md part R10 at <PLANNER_SHA>.
One block per display chapter after the last content station and before the question
material, headed "What this chapter connects to". Three to five links, each with the
target chapter and station, a subject tag from GS-I history, GS-I geography, GS-II
polity, GS-III economy, GS-III environment, GS-IV ethics, a reason sentence of 25 to 40
words, and one way or both. At least one link out of GS-II per chapter, one to the State
case, and every content chapter links to display 27 and display 28.
Build tools/check_links.py: count, a target that does not exist, a missing or unknown
tag, a reason under 25 or over 40 words, a self link, a chapter with no GS-II link.
May not restate the other chapter; two sentences of other chapter content is the ceiling.
Report: the link matrix and the three most linked pairs.
```

---

## P9. R12, chapter 04

```
ROUND R12 ONLY. Read polity/blueprints/CHAPTER-04-ARTICLES.md at <PLANNER_SHA>, and
work from polity/research/ARTICLE-LEDGER-01.tsv, 503 rows.
Display 04, the one vacant number. Seven pages: 04a the dot and the key, 04b Articles
1 to 51, 04c 52 to 151, 04d 152 to 243ZT, 04e 244 to 323B, 04f 324 to 360, 04g 361 to 395.
Thirty one stations, never more than twenty Articles in one. Eight plates, the first the
dot map, and every plate carries the eleven purposes in words inside its key.
Every Article gets six lines and no seventh: quoted heading from the ledger, what it does,
why it is there, what changed, the case that reads it, and where it is explained in depth.
Close the 67 Article rows of the missing facts register as printed.
Ruled already: the State case where a story exists, floor four in the chapter, none
forced on Article 366; 395 plain dots and 108 named chips.
Research first: R-41 reads Articles 315 and 316 from print, because the transcript omits
them, and R-42 opens the cases. A case that cannot be opened is not attached.
Report: 503 = 395 + 108 printed on the page, headings matched byte for byte, the six line
resolution to station ids, the eight plates above 11 pixels, and the 67 rows closed.
```

---

## P10. R8, the backfill and the deletion

```
ROUND R8 ONLY. Read polity/blueprints/rounds/R8-backfill.md at <PLANNER_SHA>.
In this order:
  1 the pattern backfill, one drill and one skeleton per content station, ceiling two
    items and 120 words, chapter 01 last
  2 the seven flags of IMPROVEMENT-ANALYSIS-01.md section 2, page by page
  3 the names into plates, per PLATE-CONTEXT-STANDARD-01.md, cheapest first, the twelve
    organisations page is the worked example
  4 the scenes, per INTERACTIVE-SVG-SPEC-01.md, seven served then the held ones
  5 the 71 figures below the floor, in the order 11, 23, 10, 7, 22, rest, and each rewrite
    retires the allowance line it no longer needs
  6 chapter 01 surgery: split inside the three files, renumber ids in document order,
    p3-s6 first, legacy anchors retired, the picture register carried
  7 then, and only then, the deletion commit
Before the deletion commit, three gates must be green and printed:
  check_plate_context --strict on every plate a retired row names;
  chapter 01 surgery done;
  check_images green with 9 served, 10 held, 57 retired.
If a gate is red the deletion commit does not run and the report names the gate.
In the deletion commit, one file per line with its sha256 and its quoted reason, and the
ledger row changes in the same commit. Served and held print unchanged before and after.
No new picture, no new allowance line.
```

---

## P11. R13, the press audit

```
ROUND R13 ONLY. Write no content. Read polity/blueprints/MASTER-PLAN-COMPLETION-01.md
section 5 at <PLANNER_SHA>.
Run all eleven gates fresh, unpiped, and paste each exit code from the process.
Then print the eleven press gates with pass or fail and the command for each.
Check: 29 display chapters and 36 pages served; 503 = 395 + 108 printed; register 374
rows with zero untriaged; 40 or more sourced current affairs events; three to five links
per chapter; allowance at 93 or fewer with a row diff; zero figures under 11 pixels;
images 9 served, 57 deleted, ledger reconciled; zero em and en dashes; the named to verify
list with every row dated.
If any gate fails, the report names it and the round does not close.
```

---

## P12. The researcher

```
You are the researcher. You may not edit a chapter file, ever. Proposals only, and every
proposal file starts with STATUS: proposed and carries the commit it was written against.
Repo sindhusinha10-cmyk/mp. Your work is R11 and the nine research items R-34 to R-42 of
MASTER-PLAN-COMPLETION-01.md section 4 at <PLANNER_SHA>.
Start with R-39, the OCR corpus of 859 pages already in polity/research/sources/ocr/,
and R-40, the coverage map, because R9 blocks on them. Then R-41, which reads Articles
315 and 316 from print because the transcript omits them, and R-42, about 120 cases.
Every fact you propose carries: the volume, the printed page, the sentence, and the
station it is owed to. An OCR string is never a citation; it is a locator. A fact you
cannot open is proposed as to verify with the date, never asserted.
Write proposals to polity/research/proposals/R-<nn>-<slug>.md.
```

---

## P13. The auditor

```
You are the auditor. You may not edit anything. You re measure the implementor's branch on
a fresh archive: git archive <sha> | tar -x -C /tmp/audit-<sha>, never a checkout, never a
merge. You judge the round against its work order, not against its report.
For each round: run every gate unpiped and paste the exit codes from the process; re count
the numbers the report claims; name every place the report and the measurement disagree,
and which one is right; then give one verdict: accepted, accepted with conditions, or
rejected with the item list.
You never accept "the tool said so" unless you ran the tool. You never quote a status
number that is not in polity/audit/GENERATED-STATUS-01.md at that commit.
```

---

## P14. The implementor's question prompt

```
At the end of this round, before you report, write polity/audit/QUESTIONS-<ROUND>-01.md
in your own branch, at the commit you built, per polity/blueprints/QUESTION-PROTOCOL-01.md.
Eight fields per question, at most three blocking, and a default on every one so that no
work waits. Do not ask anything the work order already answers; close those in the file
with one line naming the section. Do not ask in chat.
```

---

## P15. The publisher's answer prompt

```
Read polity/audit/QUESTIONS-<ROUND>-01.md at <implementor sha>. Answer every question in
polity/audit/ANSWERS-<ROUND>-01.md on <ANSWER_BRANCH>, one block per id, five lines:
id, verdict, ruling, reason, authority. The verdict is one of: yes, do it; no, because;
do this instead; defer to R<n>; already ruled in <file> section <n>.
"Let us discuss" is not an answer, and an unanswered question keeps its default.
Where an answer settles a principle, also write it into the ruling file it belongs to.
```

---

## 9. The three sentences to remember, whoever you are

1. **One round, one commit, one report**, and the report's numbers come from commands.
2. **A question is a file with an id and a default**, never a message in a chat.
3. **The prompt points; the document instructs.** If this file is ever wrong, the document it names is right.
