# R3 report: the ten items, six sessions, and the nine lines

```
baseline this round was asked to start from   53d576e
branch HEAD when the round began              b6328a9  (a part-built R3, see line 7)
commit this report measures                  the commit that carries it
```

Worked from `polity/blueprints/R3-IMPLEMENTATION-01.md` and `R3-WORK-ORDER.md` at planner `d742fbf`,
read by `git show`, never merged. Every number below carries the command that produced it, and every
exit code was read from the process and not from a pipe.

## 1. The eight lines

**1. Round, files, commit.** R3. Nine tools touched, four fixtures and ledgers added, two markers
deleted, 35 built pages regenerated, three reports under `polity/audit/`. The commit is the one that
carries this file, `git log -1 --format=%h`.

**2. The baseline re-run, on the built tree.**

```
python3 tools/check_numbering.py | tail -3
TOTALS: headings 387, plain visible number 387, lettered 0, disagreeing 0
REFERENCES: 159 tokens, 144 point at a station, 15 are decimal magnitudes and not references, 0 carry an old label only, 0 point nowhere
SWEEP: labels, blueprints and references agree
python3 tools/build_book.py --check | grep ALLOWED
ALLOWED: 93 figure problem(s) under 93 allowance line(s), cap 93
```

387 stations on 34 built pages, 392 drawn figures, 401 `<figure>` blocks with the nine raster figures
counted apart.

**3. Stations against the blueprint count, and every `to verify` only station.** 387 stations; the
classification of the 117 `to verify` notes is `polity/audit/GENERATED-STATUS-01.md`, per page. This
round added none and removed none.

**4. What the round was meant to produce, and what it produced.** Ten items, six sessions: produced
ten. Two markers deleted, one ledger migrated, six tools built or rewritten, three fixtures added, one
gate wired, two red gates left red and named.

**5. Every checker run, exit codes pasted** from the process:

```
python3 tools/check_numbering.py                                  exit 0
python3 tools/check_markers.py                                    exit 0
python3 tools/check_render.py --figures                           exit 0
python3 tools/check_render.py                                     exit 1
python3 tools/check_annot.py <prototype copy>                     exit 1
python3 tools/check_selfcontained.py                              exit 0
python3 tools/check_images.py                                     exit 0
python3 tools/check_plate_context.py --strict --since 53d576e      exit 0
python3 tools/check_plate_context.py                              exit 0
python3 tools/build_book.py --check                               exit 0
python3 tools/build_book.py --stale                               exit 0
python3 tools/check_polity.py                                     exit 0
python3 tools/nodash.py                                           exit 0
python3 tools/check_plates.py                                     exit 1
python3 tools/check_units.py                                      exit 0
python3 tools/check_chapter.py                                    exit 0
python3 tools/check_keys.py                                       exit 0
```

**6. `figure_allow.tsv` before and after.** 93 data rows at `53d576e`, 93 after the migration, cap 93,
`0 left to shrink`. The diff is `tools/allow-diff.tsv`, 93 lines:

```
grep -vc '^#' tools/figure_allow.tsv          -> 93
grep -vc '^page' tools/allow-diff.tsv         -> 93
```

**7. Numbers in this plan that the tree contradicts.** Seven, named.

**8. Dash count per file touched.** Zero em and zero en dashes in every file this round wrote; 238 in
the three untracked strays (`polity/08-fundamental-rights.html` 64, `polity/src/01-historical-background.html`
121, `polity/src/08-fundamental-rights.html` 53), which are not in the book and are never committed.

## 2. The nine lines of section 13

**1. `check_numbering.py` exits 0, and exits 1 with an elite row restored.**

```
python3 tools/check_numbering.py                        exit 0   PLANNED: 0 row(s)
# the planned 28-elite-document row put back for the proof
python3 tools/check_numbering.py                        exit 1
  PLANNED 28-elite-document plans display 28, which mains-answer already owns
```

The rule is cross table, because the four carriers disagreed across tables: a planned row may not hold
a display number another chapter owns in `build_book.BOOK` **or** in `build_polity.CHAPTERS`, nor share
one with another planned row. The four edits: the tuple deleted from `tools/build_book.py`; the
`elite-document` row deleted from `tools/build_polity.py`, whose `mains-answer` row stays at 28; the
prompt label corrected in `tools/make_prompts.py`; and `ch('29', 'mains-answer', ...)` corrected to
`ch('28', ...)` in `tools/chapter_data_c.py`. **28 appears once in the build tables and it is the mains
lab.**

**2. `check_markers.py` exits 0, down from 2 markers.** Both markers are deleted, and the carrying
figure is named, which is the condition the work order puts on a deletion:

| marker | page and line at `53d576e` | what carries the event |
|---|---|---|
| `<!--PLATE:Plassey-->` | `01a-trading-company.html` 275 | **01a Fig 2**, "How the British arrived, 1600 to 1765, in four moves", prints Siraj ud Daula taking Calcutta in June 1756 and Clive beating him at Plassey on 23 June 1757; **01a Fig 5** prints "Plassey: a trading company becomes the power behind a Nawab" |
| `<!--PLATE:Buxar 1764-->` | `01b-company-rule.html` 14 | **01b Fig 3**, "The Treaty of Allahabad: why, what, on what terms, and what followed", prints the three allies who fought at Buxar, the loss, and its limit: "Buxar settled who could fight. It did not settle who could tax." |

A second plate of an event the page already draws is the thing `IMAGE-AND-SVG-POLICY-01.md` section 5.7
forbids, and the two files' rows in `REPORT-IMAGES-01.md` now read `retired, deletion scheduled: end of
R8` with the carrier named. **No allowance line was spent or added.**

**3. `check_render.py` prints the floor, exit 1, and the 71 are not rewritten.**

```
python3 tools/check_render.py
check_render.py: 392 figures, 10593 text runs, 2379 below 11.00, 0 unmeasured, exit 1
check_render.py: 71 figure(s) carry at least one line under the floor
```

71 is the planner's count and this tool reaches it independently: 71 figures carry at least one line
under the floor. The floor is computed, never eyeballed: display from the page, viewBox from the svg the
text sits in, size from the element, the style, the nearest `<g>` or the svg default, in that order, with
the nesting depth printed. An unresolvable size is a failure line, not a pass; a non default
`preserveAspectRatio` prints `unscored: preserveAspectRatio`. The selftest is a fixture with one 14px
line and one 9px line and it reports exactly one:

```
python3 tools/check_render.py --selftest       exit 0
SELFTEST fixture: 1 figure(s), 2 text run(s), 1 below the floor, 0 unmeasured
```

The gate is not wired into `--check`, because it is red and a red gate wired in is a gate that gets
switched off. The rewrites stay R8, in the order 11 (13), 23 (13), 10 (9), 7 (17), 22 (6), rest.

**4. `check_render.py --figures` exits 0 on every page, and 01c prints 116 numbers with no hole.**

```
python3 tools/check_render.py --figures
FIGURE COUNT  page=01a-trading-company  16 figures, numbers 1 to 16, 0 holes, 0 duplicates, 0 unnumbered
FIGURE COUNT  page=01b-company-rule  42 figures, numbers 1 to 42, 0 holes, 0 duplicates, 0 unnumbered
FIGURE COUNT  page=01c-crown-and-transfer  116 figures, numbers 1 to 116, 0 holes, 0 duplicates, 0 unnumbered
check_render.py --figures: 0 page(s) break the count, exit 0
```

The cause was structural: the counter ran inside the token resolver, before the hand written figures on
a page were known, so a thumbnail spent a number that nothing printed. The counter is now spent once, in
one pass over the finished body, and **every drawn figure takes a number**, caption or no caption, so a
reader counting figures and a text saying "Fig 66" agree. That closed the 14 holes at 79, 87 to 98 and
105, and gave a number to the 14 figures that printed none. Proved both ways: relabelling one figure
gives exit 1 (`printed 17 number(s), holes at 5; duplicates 6`), the built page gives exit 0.

**5. `figure_allow.tsv` has 93 rows before and after, the diff has 93 lines, and no key can move when a
figure is deleted.** `tools/migrate_allow.py --from 53d576e --write` reads the old rows at that commit
and the slugs from the built pages, refuses if a page's figure count changed, and writes the ledger and
the diff. The chapter 02 rows that would have moved under ordinals:

```
grep '02-making' tools/allow-diff.tsv
02-making-of-constitution	2	hand-1	no arrow or decision shape
02-making-of-constitution	2	hand-1	smallest font
02-making-of-constitution	5	hand-2	no arrow or decision shape
02-making-of-constitution	5	hand-2	smallest font
02-making-of-constitution	9	hand-3	smallest font
```

The proof that the key cannot move: delete `<!--FIG:ch07-room-->` from the 08a source and build:

```
python3 tools/build_book.py                 exit 1
figure_allow.tsv: 2 line(s) no longer match a problem, so they are stale allowances and must be deleted:
  08a-architecture-of-rights figure ch07-room no arrow or decision shape
  08a-architecture-of-rights figure ch07-room smallest font
```

The stale lines name **the figure that left**, and no other line moved. Under an ordinal key the same
deletion would have reported eight 08a lines stale and eight live problems at the wrong figures. The
source was restored and the build re-run, exit 0.

**6. `check_annot.py` exits 0 on a clean plate and fails when a pin's source line is removed; on the
prototype it exits 1, and the failures are the prototype's.** Read by `git show` from the planner branch
into `/tmp`, never copied into the tree:

```
python3 tools/check_annot.py --selftest                                  exit 0
SELFTEST: a clean plate passes and the broken one trips four rules: BAD, BELOW, MISSING, SCRIPT

python3 tools/check_annot.py <prototype>                                 exit 1
  FAIL  pin=punkah  BAD SOURCE "Reconstruction. See the note at the top of the plate."
  FAIL  pin=boy     BAD SOURCE "Reconstruction."
  FAIL  pin=plate   BROKEN HREF ../../../assets/img/01-p13-nandakumar.webp
```

Eight pins, eight key rows, and six rules pass: ids unique, key covering every pin and no phantom row,
no script inside the svg, floor green at a 1240 canvas (floor 13.9 source px), and the stripped run keeps
every label and key row. Two pins cite `Reconstruction.`, which is neither a chapter reference nor
`to verify`, and the image href resolves to `<root>/assets/img/...`, which does not exist: the file lives
at `polity/assets/img/`. So the acceptance as written cannot be met by a tool that is honest, and the
report does not make it met by weakening the rule. Asked as `Q-R3-02`.

**7. `check_plate_context.py --strict --since 53d576e` exits 0, and the 226 are still counted.**

```
python3 tools/check_plate_context.py --strict --since 53d576e            exit 0
SINCE 53d576e: 2 page(s) changed, 0 drawing(s) new or changed on them, 0 of those undeclared
STRICT: 226 undeclared plate(s) in the book, 0 this round must answer for

# the red proof: one undeclared plate added to a scratch copy of polity/book
python3 tools/check_plate_context.py --strict --since 53d576e --book /tmp/booktest   exit 1
SINCE 53d576e: 2 page(s) changed, 1 drawing(s) new or changed on them, 1 of those undeclared
  NEW UNDECLARED 01a-trading-company ?
```

The compare is drawing by drawing against the same page at the ref, hashed on the svg, so a figure
renumbered by a build is not a plate the round built. `--since` is wired into `--check` with
`ROUND_BASELINE = '53d576e'`, which a round's report bumps and nothing else does.

**8. `book_status.py` writes `GENERATED-STATUS-01.md` in one command, carrying the commit it measured,
and `check_selfcontained.py` prints the share it finds.**

```
python3 tools/book_status.py
STATUS: polity/audit/GENERATED-STATUS-01.md, measured at b6328a9
| **32 page(s)** | **387** | **229259** | | **392** | **71** | **234** | **8** | **7** | **117** | **123** | **0** |

python3 tools/check_selfcontained.py | grep ABBREVIATIONS
ABBREVIATIONS: 96 used across 34 pages, 0 expanded, 0 per cent
```

The status file re-implements no counter: `station_words` for stations and words, `check_render` for the
floor, `check_plate_context` for declarations, `check_selfcontained` for abbreviations. It names its
parent commit, `b6328a9`, because a commit cannot contain its own hash. **The plan's 120 used and 12
expanded is contradicted: see line 7.**

**9. `check_images.py` exits 0 with 7 served, 10 held, 59 retired, 0 files moved.**

```
python3 tools/check_images.py
LEDGER: 76 file(s), 7 served, 10 held, 59 retired or deleted, 0 unaccounted
REFERENCES: 14 picture reference(s) on 4 page(s), 0 dead

# the proof: one served file moved out of the folder with its row untouched
python3 tools/check_images.py                                            exit 1
  MISSING FILE status=served row=01-p04-buxar.webp resolved=polity/assets/img/01-p04-buxar.webp
# moved back
python3 tools/check_images.py                                            exit 0
```

7 and not 9, because the two files served for one commit at `b6328a9` left the book when their markers
were deleted this round, and each row now reads `retired` with its carrier named. The ledger's
reconciliation moves with it: 7 served, 10 held, 59 = 34 + 21 + 2 + 2, and the 35 unused of
`REPORT-IMAGES-01.md` split 10 held + 25 into the 59.

## 3. The four standing gates, read last on the changed book

```
python3 tools/check_plates.py       exit 1   0 plates under budget, 0 drawn and unused,
                                             14 stations promised a plate and without one
python3 tools/check_units.py        exit 0   19 count(s) without a base on 32 page(s)
python3 tools/check_chapter.py      exit 0   31 chapters checked, 23 pass, 8 fail, listed
python3 tools/check_keys.py         exit 0   0 keyed answers and 0 mains items checked
```

**0.1, the 14, each resolved and printed by the tool itself:** 8 drawn in R8 by name
(`ch11-impeachment-hub`, `ch11-veto-hub`, `ch11-college-mp-hub`, `ch14-assembly-room`,
`ch14-membership-room`, `ch14-officers-room`, `ch14-money-bill-hub`, `ch18-levers-hub`), **6 promises
withdrawn with a reason** in the chapter blueprint (`s10-0`, `s10-7`, `s10-8`, `s14-3`, `s14-11`,
`s18-1`), 0 deferred, 0 with no resolution recorded. `check_plates.py` is not wired into `--check`.

**0.2, the 19 unit counts.** 19 rows the tool prints in the defective class (*"the only count of its
class in this station, and no base word within a sentence of it"*), and 22 rows it reads as a count and
its base. **No chapter prose was edited**: item 0.2 asks for fixes that are chapter edits and section 14
of the build sheet forbids chapter edits beyond the two markers, and the narrower instruction wins. The
19 are named by page, station, count and noun in `polity/audit/R3-UNITS-01.md` for the round that may
edit prose.

**0.3 and 0.4.** `check_chapter` is called by `--check` and its table prints on every build; it raises
nothing. `check_keys` prints `0 keyed answers checked` and the word pass is never written beside it.

## 4. Line 7: the plan's numbers this tree contradicts

1. **Build sheet section 4, the summary line.** It reads `234 figures, 392 text runs, 71 below`. The tree
   measures **392 figures, 10,593 text runs, 71 figures below** (`python3 tools/check_render.py`). Their
   "figures" is my figure count and their "392 text runs" is my figure count again; the 234 is the plate
   count, not the figure count.
2. **Build sheet section 5.** It says 01c has 116 figures and "the 16 figures that carried no number gain
   one". Measured: 116 figures, **14** carried no number (the bare drill thumbnails), and closing the
   holes meant numbering the thumbnails too, which is a different rule from the one written.
3. **Build sheet section 10, the starting number.** It reads 120 abbreviations used across 32 pages and
   12 expanded. Measured by the rule as written: **96 used across 34 built pages, 0 expanded**
   (`python3 tools/check_selfcontained.py`). The 32 is pages the planner counted before chapter 26 was
   built; the 12 does not reproduce on any rule I can write that also catches the 96.
4. **Build sheet section 7, the acceptance.** `check_annot.py` exits 1 on the prototype, for three
   reasons that are in the prototype and not in the tool. See nine line 6.
5. **Build sheet section 0, the baseline.** `git rev-parse --short HEAD` did not print `53d576e`: the
   branch was at `b6328a9`, which already carried a part built R3 written before this build sheet
   existed. This round rebuilt those items to the sheet and did not amend that commit, per the standing
   rule that a round is a new commit.
6. **Build sheet section 8.** It says `book_status.py` imports `image_register.py` for scene tokens.
   `image_register.py` writes a picture register CSV and counts no token, so scene tokens are counted
   from the source pages and the substitution is declared in the status file's own header.
7. **Build sheet section 6, the migration example.** The sample row `02-making-of-constitution 2` maps to
   `hand-1`, not to a registry slug, because that figure is hand written and a hand written figure has
   no slug. The migration says so and the residual fragility is declared: `hand-<n>` still moves if a
   hand written figure is inserted above it on its page.

## 5. What the round did not do

No figure rewritten, no allowance line added, no scene annotated, no red gate wired into `--check`, no
marker deleted without its carrier named, no chapter edited beyond the two markers, and no file deleted
from `polity/assets/img`. The 59 retired files are deleted in one commit at the end of R8 behind the
three gates in `polity/audit/R8-BACKFILL-ACCEPTANCE.md`.

## 6. Questions

Three, in `polity/audit/QUESTIONS-R3-01.md`, two blocking. The defaults are applied where the answer was
needed to finish the round, and each is marked `assumed, see Q-R3-nn` where it shows.
