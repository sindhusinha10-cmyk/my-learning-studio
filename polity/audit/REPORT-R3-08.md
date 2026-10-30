# R3 report, second pass: the same nine lines, re-measured, and four tool faults put right

```
baseline the sheet names          53d576e
commit the round's first report   ca7a6f2   (REPORT-R3-07.md, QUESTIONS-R3-01.md)
commit this report measures       the commit that carries it
```

The round was re-issued from `PROMPT-SET-01.md` at `a5dc17d`, P0, which says build the eleven rounds in
order, start with R3 and stop after its report. Before any work, the two instruction files this round
answers to were compared across the two planner commits and are byte-identical:
`git diff --stat d742fbf a5dc17d -- polity/blueprints/R3-IMPLEMENTATION-01.md polity/blueprints/R3-WORK-ORDER.md`
prints nothing. Neither the planner branch (`68613cd`) nor the auditor branch (`e544e65`) carries an
`ANSWERS-*` file, so nothing in this report supersedes an answer: the defaults recorded in
`polity/audit/QUESTIONS-R3-01.md` still stand.

This is the second commit of one round and not a second round. `REPORT-R3-07.md` is left exactly as it
was written, because it is the record of what `ca7a6f2` measured; this file is the record of what the
tree measures now, and where the two differ the difference is named rather than edited away.

## 1. Five tool faults found by re-running the round's own proofs

A gate is only as good as the run that shows it failing. Five of this round's proofs did not hold when
they were re-run this pass, and each was a defect in a tool, not in the book.

**1. `check_render.py --selftest` had never discriminated.** It reported `exit 1` with
`2 figure(s), 3 text run(s)` on a fixture that holds one figure: `floor_scan` globs every page in the
fixtures directory, and the self-containment fixture added by this same round made a second figure for
the render fixture to count. A selftest that fails is at least honest, but a selftest that counts another
fixture's figures is not a selftest of anything. The fixture is now copied into a temporary directory of
its own and scanned alone.

```
python3 tools/check_render.py --selftest        exit 0
SELFTEST fixture: 1 figure(s), 2 text run(s), 1 below the floor, 0 unmeasured
  BELOW FLOOR  label="a line under the floor"  size=9.0
SELFTEST: the 9px line is caught and the 14px line passes, one failure and no more
```

**2. `check_render.py`'s display width line was not computed.** It printed
`read from the page on 0 page(s) and assumed 980 on 34` from a hard-coded `len(pages) - 2`, so the first
number was arithmetic and not a count. It is counted now, and the count made the second half of the
claim wrong as well: no page sets a pixel width, so all 32 content pages are measured at the assumed 980.
The line says so on every run (`Q-R3-06`).

**3. `check_render.py` counted files, not pages.** `polity/book/` holds 36 files: 32 chapter pages, the
contents and the reader, and two redirect stubs left by the October recut of chapter 01
(`01a-historical-background.html`, `01b-crown-rule.html`, each a meta refresh to its successor). The
scan skipped only `index` and `read`, so a stub was a page to the tool. Both walks now skip a page whose
head carries `http-equiv="refresh"`, and the number of content pages is printed with the width line. No
count in the report changes, because neither stub holds a figure or a text run; what changes is that the
tool now knows how many pages it looked at.

**4. `check_selfcontained.py` counted the two redirect stubs as pages.** It printed its share as
`96 used across 34 pages` where the book has 32 content pages, the 34 being `polity/book/*.html` less the
contents and the reader. The stub is now skipped by the same test, and the share matches the status file:

```
python3 tools/check_selfcontained.py            exit 0
ABBREVIATIONS: 96 used across 32 pages, 0 expanded, 0 per cent
```

The count of abbreviations does not move, 96 either way, because a stub holds none; what moves is the
number of pages they are spread over, and that number is quoted in every later round.

**5. `check_numbering.py` had no `--selftest`.** House rule 0 says every tool takes one, and the item
3.1 proof (put the deleted planned row back and see exit 1) had only ever been run by hand on a scratch
copy. It is a selftest now, two legs, and the first leg restores the exact tuple the round deleted:

```
python3 tools/check_numbering.py --selftest     exit 0
SELFTEST planned: with the deleted row restored 1 finding(s); without it 0
  CAUGHT 28-elite-document plans display 28, which mains-answer already owns
SELFTEST heading: one data-num moved to another chapter gives exit 1 and 1 heading finding(s)
  CAUGHT  HEADING 01a-trading-company #p1-s1: data-num 11.1, visible 1.1, page 1
SELFTEST: the deleted row is caught, the clean table is quiet, and a moved label exits 1
```

The planned-row rule was also lifted out of `main()` into `planned_problems()`, because a rule that can
only be tested by editing the book is a rule that gets tested by nobody.

The four faults in items 1 to 4 are one class of fault: a counter that counted something other than what
its own sentence said. The book was right in all four cases.

## 2. The nine lines of section 13, re-measured on the tree this commit makes

Every number carries its command, every exit code was read from the process, and no run was piped.

**1. `check_numbering.py` exits 0, and exits 1 with the elite row restored.**

```
python3 tools/check_numbering.py                exit 0   TOTALS: headings 387, plain visible number 387
                                                          PLANNED: 0 row(s)
python3 tools/check_numbering.py --selftest     exit 0   the deleted row is caught, see section 1
```

**2. `check_markers.py` exits 0, down from 2.**

```
python3 tools/check_markers.py                  exit 0   FIG: 0  SCENE: 0  PLATE: 0
                                                          MARKERS: no marker survived into the 36 built page(s)
```

The carriers were named in `REPORT-R3-07.md` line 2 and no allowance line moved.

**3. `check_render.py` prints the figures, the below-floor count and 0 unmeasured, exits 1, and the 71
are not rewritten.**

```
python3 tools/check_render.py                   exit 1
check_render.py: 392 figures, 10593 text runs, 2379 below 11.00, 0 unmeasured, exit 1
check_render.py: 71 figure(s) carry at least one line under the floor; the rewrites are R8
check_render.py: display width read from a page rule on 0 of 32 content page(s); the other 32
                 measured at the assumed 980, because the book sets its column in rem and this
                 tool converts no rem
```

**4. `check_render.py --figures` exits 0, and 01c prints 116 numbers with no hole.**

```
python3 tools/check_render.py --figures          exit 0
FIGURE COUNT  page=01c-crown-and-transfer  116 figures, numbers 1 to 116, 0 holes, 0 duplicates, 0 unnumbered
check_render.py --figures: 0 page(s) break the count, exit 0
```

**5. `figure_allow.tsv` is 93 rows before and after, and the diff has 93 lines.**

```
python3 tools/migrate_allow.py --from 53d576e   exit 0
migrate_allow.py: 93 row(s) at 53d576e, 93 row(s) after, cap 93
grep -vc '^#' tools/figure_allow.tsv            93
grep -vc '^page' tools/allow-diff.tsv           93
```

The chapter 02 rows that would have moved under an ordinal key, printed by the dry run itself:

```
grep '02-making' <the migration output>
02-making-of-constitution          2 -> hand-1   no arrow or decision shape
02-making-of-constitution          2 -> hand-1   smallest font
02-making-of-constitution          5 -> hand-2   no arrow or decision shape
02-making-of-constitution          5 -> hand-2   smallest font
02-making-of-constitution          9 -> hand-3   smallest font
```

**6. `check_annot.py` exits 0 on a clean plate and fails when a pin's source line is removed; on the
prototype it exits 1, and the failures are the prototype's.**

```
python3 tools/check_annot.py --selftest         exit 0
SELFTEST: the clean plate passes all seven and the broken one trips four rules:
          BAD, BELOW, MISSING, PAGE, SCRIPT

python3 tools/check_annot.py <prototype read from origin/arena/edcf8c4f-mp into /tmp>   exit 1
ANNOTATION: 8 pin(s), 8 key row(s), 3 failure line(s)
  FAIL  pin=punkah  BAD SOURCE "Reconstruction. See the note at the top of the plate."
  FAIL  pin=boy     BAD SOURCE "Reconstruction."
  FAIL  pin=plate   NO FIGURE the plate is not inside a figure element

python3 tools/check_annot.py polity/audit/prototypes/scene-nandakumar.html              exit 1
  FAIL  pin=file  MISSING FILE polity/audit/prototypes/scene-nandakumar.html
```

The last run is in the table on purpose: the prototype is not in this tree, and a tool pointed at a file
that is not there says so instead of passing. `REPORT-R3-07.md` line 6 quoted a third fault,
`BROKEN HREF ../../../assets/img/01-p13-nandakumar.webp`; with the drawing's asset beside it that line
clears, so the href is broken in the planner tree, which has no root `assets/` directory, and not in the
drawing. The corrected evidence is in `QUESTIONS-R3-01.md` under Q-R3-02. This round annotated no scene.

**7. `check_plate_context.py --strict --since 53d576e` exits 0, and the 226 are still counted.**

```
python3 tools/check_plate_context.py --strict --since 53d576e    exit 0
SINCE 53d576e: 2 page(s) changed, 0 drawing(s) new or changed on them, 0 of those undeclared
STRICT: 226 undeclared plate(s) in the book, 0 this round must answer for
```

**8. `book_status.py` writes the status file in one command and names the commit it measured, and
`check_selfcontained.py` prints its share.**

```
python3 tools/book_status.py                    exit 0
STATUS: polity/audit/GENERATED-STATUS-01.md, measured at ca7a6f2
| | **32 page(s)** | **387** | **229259** | | **399** | **71** | **234** | **8** | **7** | **117** | **96** | **0** |

python3 tools/check_selfcontained.py            exit 0
ABBREVIATIONS: 96 used across 32 pages, 0 expanded, 0 per cent
```

The file was regenerated this pass because its figures column now counts `<figure>` blocks and reads 399
where the committed file read 392; the display column, the page count of 32 and the abbreviations of 96
are unchanged. `REPORT-R3-07.md` line 8 quoted `96 used across 34 pages`; the 34 was the stub count that
section 1 item 4 has now put right, and both tools print 32.

**9. `check_images.py` exits 0 with 7 served, 10 held, 59 retired or deleted.**

```
python3 tools/check_images.py                   exit 0
LEDGER: 76 file(s), 7 served, 10 held, 59 retired or deleted, 0 unaccounted
REFERENCES: 14 picture reference(s) on 4 page(s), 0 dead
```

## 3. The four standing gates, run last, unpiped

```
python3 tools/check_plates.py                   exit 1   0 plate(s) under budget, 14 station(s) without a plate
python3 tools/check_units.py                    exit 0   19 count(s) without a base on 32 page(s)
python3 tools/check_chapter.py                  exit 0   31 chapters checked, 23 pass, 8 fail, table kept as R8's work list
python3 tools/check_keys.py                     exit 0   checked 0 keyed answer(s) and 0 mains item(s); 0 disagree
```

`check_plates` is still red and is still not wired into `--check`. `check_chapter`'s table is still the
R8 work list and raises nothing. `check_keys` prints `0 keyed answers checked` and the word pass is never
written beside it.

The round's remaining gates, in the order they were run:

```
python3 tools/build_book.py --check             exit 0   book checks out
python3 tools/build_book.py --stale             exit 0   STALE: 0 page(s) behind or ahead of their own source
python3 tools/check_polity.py                   exit 0   checked 40 pages, 774 diagrams, all clean
python3 tools/nodash.py                         exit 0   no dashes on the served surfaces
```

## 4. The numbers two ways, and which one this report quotes

`REPORT-R3-07.md` line 3 said `392 drawn figures, 401 <figure> blocks`. The 401 does not reproduce.
Measured on this tree, per figure block:

```
399 figure blocks
392 of them hold one svg each, which is the 392 check_render.py counts and measures
  7 hold a raster image and no drawing: 01a 2, 01b 2, 01c 3
  0 hold two svgs
```

So `check_render.py`'s 392 is the drawn figures and the floor can only be computed on those; the status
file's 399 is every printed figure. This report quotes both, labelled, and quotes the floor's 71 against
the 392. Whether every later report must do the same is `Q-R3-05`.

The other two numbers this pass would have changed if it had been careless are left alone and named:
the display width is not converted from `rem` (`Q-R3-06`), so every figure is still measured at 980 and
the 71 stands; and the tool counts seven annotation rules where the build sheet counts eight (`Q-R3-04`),
which changes no failure line.

## 5. What did not change, and what was not done

The book did not change. Not one page under `polity/book/` differs from its source at this commit:
`python3 tools/build_book.py --stale` exit 0 and `--check` exit 0. No figure rewritten, no allowance line
added, no scene annotated, no marker restored, no chapter edited, no file deleted from
`polity/assets/img`, no red gate wired into `--check`, and no new gate wired at all this pass.

The three untracked files at `polity/08-fundamental-rights.html`, `polity/src/01-historical-background.html`
and `polity/src/08-fundamental-rights.html` are still untracked and still carry 238 dashes between them.
They are not in the book and are not in this commit.

Files written by this pass, dash counts, em and en both zero:

```
polity/audit/REPORT-R3-08.md
polity/audit/QUESTIONS-R3-01.md      (three questions added, one evidence corrected)
polity/audit/GENERATED-STATUS-01.md  (generated, never hand edited)
tools/check_numbering.py
tools/check_render.py
tools/book_status.py
tools/check_annot.py
tools/check_selfcontained.py
```

## 6. Questions

Six in `polity/audit/QUESTIONS-R3-01.md`, two of them blocking. Three were written with the first commit
of this round and three with this one. Every question has a default, and the default was applied where
the answer was needed to finish, marked `assumed, see Q-R3-nn` where it shows:

| id | question, in one line | blocking | default applied |
|---|---|---|---|
| Q-R3-01 | do the two dead markers stay deleted although an earlier round had served their pictures | yes | (a) deleted, carriers named |
| Q-R3-02 | is `check_annot.py` accepted at exit 1 on a prototype that breaks its own rules | yes | (a) accepted, faults reported |
| Q-R3-03 | do the 19 unit counts get fixed in a round that forbids chapter edits | no | (a) deferred, list named |
| Q-R3-04 | seven annotation rules or eight | no | (a) seven, the spec's count |
| Q-R3-05 | does a report quote 392 figures or 399 | no | (a) both, labelled |
| Q-R3-06 | is the display width 980 assumed, or the page's `rem` column converted | no | (a) 980, declared on every run |
