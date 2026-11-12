# R3 report, third pass: the four defects that close the round, and the canvas the floor was never measured on

```
baseline the sheet names            53d576e
commit this report starts from      7cae724   (REPORT-R3-08.md)
commit this report measures         the commit that carries it
```

Worked from `polity/blueprints/R3-IMPLEMENTATION-01.md` at planner `1da5b68`, read by `git show`, never
merged. That file and `R3-WORK-ORDER.md` are byte identical at `a5dc17d` and at `1da5b68`, so nothing in
the order changed; the planner's three commits since are the current affairs folder and the completion
accounting, neither of which speaks to R3.

The four defects named in the instruction are closed in this commit. One of them, the display width, was
not a missing conversion but an arithmetic that had never been done, and doing it moved the round's
headline number from 71 to 326. That is line 3's answer and section 4 says what it means.

## 1. The four defects, each with its proof

### 1.1 The floor is now measured at the column the page actually gives a drawing

`check_render.py` assumed 980 for every page because it converted no `rem`. It converts now. The chain is
read from the page's own stylesheet, and it is the same chain on all 32 pages:

```
root      html{font-size:19px}                        the size a rem is
column    .page{max-width:47rem}                      = 893.0px
padding   .page{padding:4.5rem 3.4rem 6rem}           less 2 x 64.6 = 129.2px
svg box   figure.fig svg{width:100%;padding:.6rem;border:1px}
                                                      less 2 x 11.4 and 2 x 1px
                                                      = 739.0px on 352 figures
cap       .byhand figure.fig svg{max-width:38rem}     = 722px, less the same
                                                      = 697.2px on 40 figures
```

Media queries are dropped before parsing, because a rule that only binds below a breakpoint is not the
measure a reader sees at the book's own column. A page that declares no column still falls back to 980,
and the run prints how many pages were read and how many were assumed, which is the second half of the
defect:

```
python3 tools/check_render.py        exit 1
check_render.py: 392 figures, 10593 text runs, 9769 below 11.00, 0 unmeasured, exit 1
check_render.py: 326 figure(s) carry at least one line under the floor; the rewrites are R8
check_render.py: display width read from the page's own rules on 32 of 32 content page(s),
                 assumed 980 on 0; 326 of 392 figures under the floor
check_render.py: 71 figure(s) carry a line under 11.00 read against their own units, the canvas
                 equal to the viewBox; the gate scores the page measure above, and the sheet's
                 earlier 71 was this count
  display 739.0px on 32 page(s) and 352 figure(s): root html{font-size:19px}; .page{max-width:47rem}
            less 129.2px of side padding; the svg's own 22.8px padding and 2px border taken off
  display 697.2px on 3 page(s) and 40 figure(s): the same chain, capped at 722px inside a .byhand block
```

The selftest proves the conversion, because a tool that still assumed 980 would pass it:

```
python3 tools/check_render.py --selftest    exit 0
SELFTEST fixture: 1 figure(s), 2 text run(s), 1 below the floor, 0 unmeasured
SELFTEST leg one: the 9px line is caught and the 14px line passes, one failure and no more
SELFTEST rem column: display 739.0, 1 figure(s), 1 text run(s), 1 below the floor
  BELOW FLOOR  label="eleven units, which is nine in the column"  size=8.29  display=739.0
SELFTEST leg two: the rem column is read as 739.0px and the 11 unit line that passes at 980 is caught
SELFTEST: the floor measures the page as it is drawn, not a canvas it assumed
```

The new fixture is `tools/fixtures/render-rem-column.html`, carrying the book's own rules and one line at
11 units: 11.00px on an assumed 980, 8.29px at 739.0.

### 1.2 `--since` answers on an archive, from a stored manifest

`check_plate_context.py --strict --since <sha>` needed git history, so it exited 2 on a copy with no
`.git`. It takes a stored manifest now: `tools/baseline/plates-<ref>.tsv`, written by
`--write-baseline <ref>`, one row per plate drawing with the sha1 of its svg and the count of identical
drawings on that page. With git present the tool still uses history, because history names the pages that
changed; without it the tool compares every page against the manifest, which is more work and no less
honest, and the run prints which source it read.

```
python3 tools/check_plate_context.py --write-baseline 53d576e    exit 0
BASELINE: tools/baseline/plates-53d576e.tsv, 468 drawing(s) on 32 page(s) at 53d576e

# in this tree
python3 tools/check_plate_context.py --strict --since 53d576e    exit 0
SINCE 53d576e: 2 page(s) carrying a new or changed drawing, 0 drawing(s) new or changed,
               0 of those undeclared [read from git history]

# the same command in /tmp/arch, a copy of polity/ and tools/ with no .git
python3 tools/check_plate_context.py --strict --since 53d576e    exit 0
SINCE 53d576e: 0 page(s) carrying a new or changed drawing, 0 drawing(s) new or changed,
               0 of those undeclared [read from stored manifest tools/baseline/plates-53d576e.tsv]

# and the same archive with one undeclared plate added to a page
python3 tools/check_plate_context.py --strict --since 53d576e    exit 1
SINCE 53d576e: 1 page(s) carrying a new or changed drawing, 1 drawing(s) new or changed,
               1 of those undeclared [read from stored manifest tools/baseline/plates-53d576e.tsv]
  NEW UNDECLARED 01a-trading-company scratch
FAIL: 1 plate(s) declare nothing and this round built them

# and the same archive with the manifest moved away
python3 tools/check_plate_context.py --strict --since 53d576e    exit 2
FAIL: --since 53d576e could not be read: there is no git history here and no stored manifest at
      tools/baseline/plates-53d576e.tsv, so the gate cannot say what this round built
```

Three states and no fourth: history, manifest, or a refusal that names both. The archive copy was made
with `cp -r polity tools AGENTS.md /tmp/arch` and no `.git`, and the file added for the red run was
removed afterwards.

### 1.3 `check_annot.py` with no argument proves itself

With a plate named, nothing changed. With nothing named it reads
`polity/audit/prototypes/scene-nandakumar.html`; where that file is absent, as it is here because it lives
on the planner's branch and the no-copy rule stands, the tool says so and runs its own fixture instead of
exiting 2:

```
python3 tools/check_annot.py             exit 0
check_annot.py: the prototype is not in this tree at polity/audit/prototypes/scene-nandakumar.html
check_annot.py: no plate was named, so the tool proves itself on its own fixture rather than exiting 2
SELFTEST: the clean plate passes all seven and the broken one trips four rules: BAD, BELOW, MISSING,
          PAGE, SCRIPT

python3 tools/check_annot.py --selftest  exit 0
```

A path given explicitly is still audited as given, and a missing one is still a failure line and never a
pass: `python3 tools/check_annot.py polity/audit/prototypes/scene-nandakumar.html` exits 1 with
`FAIL pin=file MISSING FILE`.

### 1.4 The reconciliation the ruling owes names the two files

`RULINGS-R3-03.md` section 2 asked for the movement between 7 / 34 / 35 at `bfe37cd`, 9 / 10 / 57 at
`b6328a9` and the ledger's counts now, with the two files that moved named. The table in
`REPORT-IMAGES-01.md` now carries both directions in one row:

| file | served as, at `b6328a9` | left at | why it left |
|---|---|---|---|
| `01-s01-plassey.webp` | 01a **Fig 17**, "Plassey, 23 June 1757: a battle won before it was fought, because the commander of the opposing army had already changed sides" | R3 item 3.2 | a second plate of an event the page already draws, `IMAGE-AND-SVG-POLICY-01.md` section 5.7; carriers 01a Fig 2 and 01a Fig 5 |
| `01-s03-buxar-1764.webp` | 01b **Fig 1**, "Buxar, 22 October 1764: the battle that made the Company the power in the north, and the diwani of Bengal a year later" | R3 item 3.2 | the same rule; carrier 01b Fig 3 |

Read from the pages at that commit, not from memory:

```
git show b6328a9:polity/book/01a-trading-company.html | grep 01-s0
01-s01-plassey.webp
git show b6328a9:polity/book/01b-company-rule.html | grep 01-s0
01-s03-buxar-1764.webp
```

The arithmetic now runs 7 served, through 9, back to 7; 34 retired unchanged; 35 unused split 10 held and
25; `59 = 34 + 21 + 2 + 2`. Every column sums to 76.

```
python3 tools/check_images.py            exit 0
LEDGER: 76 file(s), 7 served, 10 held, 59 retired or deleted, 0 unaccounted
REFERENCES: 14 picture reference(s) on 4 page(s), 0 dead
```

The ten held files are named with their round and station in the table as well, which was the other half
of what the ruling asked for.

## 2. The nine lines of section 13, every exit code from the process, no run piped

```
python3 tools/check_numbering.py                                  exit 0
  TOTALS: headings 387, plain visible number 387, lettered 0, disagreeing 0
  PLANNED: 0 row(s) promised a number the book does not have
  SWEEP: labels, blueprints and references agree

python3 tools/check_numbering.py --selftest                       exit 0
  SELFTEST: the deleted row is caught, the clean table is quiet, and a moved label exits 1

python3 tools/check_markers.py                                    exit 0
  FIG: 0  SCENE: 0  PLATE: 0
  MARKERS: no marker survived into the 36 built page(s)

python3 tools/check_render.py                                     exit 1
  392 figures, 10593 text runs, 9769 below 11.00, 0 unmeasured
  326 figure(s) carry at least one line under the floor
  display width read from the page's own rules on 32 of 32 content page(s), assumed 980 on 0

python3 tools/check_render.py --figures                            exit 0
  FIGURE COUNT  page=01c-crown-and-transfer  116 figures, numbers 1 to 116, 0 holes,
                0 duplicates, 0 unnumbered
  0 page(s) break the count

python3 tools/check_render.py --selftest                          exit 0
  SELFTEST: the floor measures the page as it is drawn, not a canvas it assumed

python3 tools/check_annot.py                                      exit 0
python3 tools/check_annot.py --selftest                           exit 0

python3 tools/book_status.py --print                              exit 0
  | | **32 page(s)** | **387** | **229259** | | **399** | **326** | **234** | **8** | **7**
    | **117** | **96** | **0** |
  ABBREVIATIONS: 96 used across 32 pages, 0 expanded, 0 per cent

python3 tools/check_selfcontained.py                              exit 0
python3 tools/check_images.py                                     exit 0
  76 file(s), 7 served, 10 held, 59 retired or deleted, 0 unaccounted

python3 tools/check_plate_context.py --strict --since 53d576e     exit 0
  226 undeclared plate(s) in the book, 0 this round must answer for

python3 tools/migrate_allow.py --from 53d576e                     exit 0
  93 row(s) at 53d576e, 93 row(s) after, cap 93
```

`book_status.py` regenerated the status file in this commit, and the file names its parent `7cae724`, the
commit it measured. Its below-floor column moves from 71 to 326 for the reason in section 1.1 and its
figure column stays 399, which is every printed figure against the floor's 392 drawn ones.

**Line 5, the allowance, unchanged and unwritten.** 93 rows before and after, the diff 93 lines, and
`--write` was not run:

```
grep -vc '^#' tools/figure_allow.tsv     93
grep -vc '^page' tools/allow-diff.tsv    93
```

**Line 6, the annotation gate.** The tool enforces the spec's seven items, the selftest passes all seven
on a clean plate and trips four on a broken one, and the prototype on the planner's branch still exits 1
on faults of its own. `Q-R3-02` and `Q-R3-04` stand.

## 3. The standing gates, run last

```
python3 tools/check_plates.py                                     exit 1   14 stations without a plate
python3 tools/check_units.py                                      exit 0   19 count(s) without a base
python3 tools/check_chapter.py                                    exit 0   31 checked, 23 pass, 8 fail
python3 tools/check_keys.py                                       exit 0   0 keyed answers checked
python3 tools/build_book.py --check                               exit 0   book checks out
python3 tools/build_book.py --stale                               exit 0   0 page(s) behind their source
python3 tools/check_polity.py                                     exit 0   39 pages, 771 diagrams
python3 tools/nodash.py                                           exit 0   no dashes on the served surfaces
```

`check_plates` is red and still not wired into `--check`. `check_keys` prints `0 keyed answers checked` and
the word pass is never written beside it. `check_polity` reads 39 pages where the previous report read 40:
the fortieth was `polity/08-fundamental-rights.html`, an untracked scratch page that was never in the book
and is no longer in the working tree either.

## 4. What the display width did to the round's numbers

The sheet's line 3 acceptance is "71 not rewritten". That 71 was the count of drawings with a line under
11.00 read against the drawing's own units, on a canvas equal to the viewBox, and it reproduces exactly:
`python3 tools/check_render.py` prints 71 for it in the same run that prints 326 for the page's own
measure. The two numbers are not two opinions about the same thing:

- **326 figures** carry a line that renders under 11.00 CSS px in the 739.0px column a reader's window
  gives the drawing. This is the gate's number, and it is the number a reader's eye would agree with.
- **71 figures** carry a line drawn under 11.00 units on a 980 wide viewBox. That is the authoring
  convention the earlier rounds counted, and at a 980 display it is the same thing as the rendered size
  because the viewBox is 980.

So the sheet's 71 is not wrong, it is measured on a canvas the book never shows. At 739.0px, 11 units
render at 8.29px, and a line has to be drawn at about 14.59 units to reach 11.00px. The R8 rewrite list was
ordered 11 (13), 23 (13), 10 (9), 7 (17), 22 (6) on the 71; the same order against the 326 is a different
list of drawings and a larger job, and it is `Q-R3-07`.

Nothing was rewritten this round, so no drawing moved; what moved is the count of drawings the rewrite
owes.

## 5. What this commit did not do

No figure rewritten, no allowance line added, no scene annotated, no plate built, no marker restored, no
chapter prose edited, no file deleted from `polity/assets/img`, and no red gate wired into `--check`. The
book does not change: `python3 tools/build_book.py --stale` exit 0, `--check` exit 0, and
`git status --porcelain` shows only `tools/` and `polity/audit/`.

Files written or changed, dash counts, em and en both zero:

```
tools/check_render.py
tools/check_plate_context.py
tools/check_annot.py
tools/book_status.py
tools/fixtures/render-rem-column.html          (new)
tools/baseline/plates-53d576e.tsv              (new, generated)
polity/audit/REPORT-IMAGES-01.md               (the reconciliation table only)
polity/audit/GENERATED-STATUS-01.md            (generated, never hand edited)
polity/audit/QUESTIONS-R3-01.md
polity/audit/REPORT-R3-09.md
```

## 6. Questions

`polity/audit/QUESTIONS-R3-01.md`, now eight questions, three of them blocking. `Q-R3-06`, which asked
whether the `rem` column is converted, is **answered by instruction** and its answer is recorded there:
the column is converted, and the tool prints the chain so no report can quote the number without the
measure. Two questions are new:

| id | question, in one line | blocking | default applied |
|---|---|---|---|
| Q-R3-07 | is the round's floor number 326 at the page's own measure, or 71 at the drawing's own units, and which drives the R8 rewrite list | **yes** | the gate scores 326 and reports 71 beside it |
| Q-R3-08 | the R8 order 11, 23, 10, 7, 22 was derived from the 71; is it re-derived from the 326 or kept as named pages | no | kept as named pages, counts re-derived when R8 opens |
