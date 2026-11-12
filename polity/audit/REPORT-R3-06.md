# R3 round: the four standing gates, the two markers, the ledger by slug, and six new checkers

```
python3 tools/build_book.py --check        exit 0   (ALLOWED 93 under cap 93; PLATES 234, 8 declare;
                                                     MARKERS 0; IMAGES 0; FIGURE COUNT 0; STRICT PLATES 0 new)
python3 tools/build_book.py --stale        exit 0   (STALE: 0 page(s))
python3 tools/check_numbering.py           exit 0   (387 headings, 0 disagree; PLANNED 0)
python3 tools/check_render.py              exit 0   (392 figures, 71 under the floor, 0 pages break the count)
```

The round defined in `polity/blueprints/R3-WORK-ORDER.md` (planner commit `3b00ce2`) and ruled in
`RULINGS-R3-03.md` (`bff087e`), worked from the baseline `53d576e`. Every number below carries the
command that printed it. The two documents are on the planner branch; nothing from them is copied
into the tree except the two artefacts the ruling asks for, named in section 7.

## 1. The four standing gates, items 0.1 to 0.4

Exit codes read from the processes, unpiped, at this commit:

| gate | exit | what it says |
|---|---:|---|
| `python3 tools/check_plates.py` | **1** | 0 plates under budget, 0 drawn and unused, **14 stations promised a Room or Hub plate and without one**, each now resolved and printed with its resolution |
| `python3 tools/check_units.py` | **0** | **19 count(s) without a base on 32 pages**, printed by row as 16 in the class that is a defect and 18 as pairs read together |
| `python3 tools/check_chapter.py` | **0** | the per chapter scorecard, now printed by every `--check` as a table and never as a failure |
| `python3 tools/check_keys.py` | **0** | **0 keyed answers checked**, and the report never calls that a pass |

**0.1, the 14.** Each is resolved one of the three ways and the choice is recorded in the tool, so the
gate prints its own resolution beside each name. `check_plates.py` stays out of `--check` until it is
green, as ruled.

| station | resolution |
|---|---|
| `s10-0`, `s10-7`, `s10-8`, `s14-3`, `s14-11`, `s18-1` | **promise withdrawn with a reason**: no room and no proceeding is depicted. The six are written into the chapter blueprint table, in the action cell of the station itself |
| `s11-3` | **drawn in R8** as `ch11-impeachment-hub` |
| `s11-5` | **drawn in R8** as `ch11-veto-hub` |
| `s11-11` | **drawn in R8** as `ch11-college-mp-hub` |
| `s14-1` | **drawn in R8** as `ch14-assembly-room` |
| `s14-4` | **drawn in R8** as `ch14-membership-room` |
| `s14-5` | **drawn in R8** as `ch14-officers-room` |
| `s14-7` | **drawn in R8** as `ch14-money-bill-hub` |
| `s18-5` | **drawn in R8** as `ch18-levers-hub` |

8 drawn in R8 by name, 6 promises withdrawn, 0 deferred, 0 with no resolution recorded. A drawn plate
takes its allowance line out of an existing one at R8 and the cap stays 93; where the plate trips no
structural check it spends no line at all, as the two sceneplates did this round. The six withdrawals are
in `polity/blueprints/chapters/10-system-of-government.md`, `14-state-legislature.md` and
`18-centre-state-relations.md`, in the row for each station, with the reason.

**0.2, the unit counts.** The tool prints 19 counts without a base. By row that is 16 rows in the class
the ruling calls the genuine defect, and 18 rows the tool reads as a count and its base. **No chapter
prose was edited**, and that is the work order contradicting itself: item 0.2 asks for fixes that are
chapter edits, and section 4 forbids any chapter edit beyond the two markers. The prohibition is the
narrower instruction and it wins, so the 16 rows are listed here for the round that may touch prose:

| page | station | count | noun |
|---|---|---|---|
| 02-making-of-constitution | `s2-17` | 230 | seats |
| 03a-the-assembly | `s3a-1` | 389 | seats |
| 03b-the-charges | `s3b-1` | 93 | seats |
| 03c-the-legacy | `s3c-2` | 73 | seats |
| 05-preamble | `s4-11` | 284 | members |
| 06-citizenship | `s5-1` | 9 | states |
| 07-union-and-territories | `s6-9` | 28 | states |
| 08a-architecture-of-rights | `s7a-10` | 24 | articles |
| 08b-equality-and-freedom | `s7b-3` | 16 | states |
| 11-system-of-government | `s10-2` | 11 | provinces |
| 11-system-of-government | `s10-10` | 230 | members |
| 13-union-legislature | `s12-11` | 50 | members |
| 21-local-government | `s20-6` | 11 | entries |
| 22-uts-scheduled-tribal-areas | `s21-1` | 5 | judge |
| 22-uts-scheduled-tribal-areas | `s21-4` | 30 | members |
| 22-uts-scheduled-tribal-areas | `s21-6` | 5 | judge |

**0.3 and 0.4.** `check_chapter` is now called by `--check` and its table appears in every build report;
it raises nothing, by design. `check_keys` stays a counter and prints `0 keyed answers checked`; it
becomes a gate the day chapter 27 prints its first item.

## 2. Item 3.1: the elite row, and the rule that would have caught it

Four carriers held display 28 for a chapter with no page. Two rows are deleted and two are corrected:

| file | before | after |
|---|---|---|
| `tools/build_book.py` | a `planned` row `('28-elite-document', '28', ...)` | deleted, with the reason in its place |
| `tools/build_polity.py` | `('28', 'elite-document', ...)` and `('29', 'mains-answer', ...)` | one row, `('28', 'mains-answer', 'Mains Answer Lab', ...)` |
| `tools/make_prompts.py` | `'28': 'Constituent Assembly criticism elite'` and `'29': ...` | `'28': 'UPSC GS Paper 2 answer writing'` |
| `tools/chapter_data_c.py` | `ch('28', 'elite-document', ...)` | deleted, with a note that the elite document is display 03, whose page `polity/03-elite-document.html` already exists |

**Display 28 is the Mains Answer Lab and the elite document is 03.** One deliberate departure: in
`chapter_data_c.py` the row is deleted rather than renumbered to 03, because display 03 is already held
by the preamble in that file's own legacy numbering, and renumbering it to 03 would have been the very
collision the new rule exists to catch.

**The rule, in `check_numbering.py`:** a `planned` row may not hold a display number another chapter
owns, nor share one with another planned row, and the build fails on either. It prints
`PLANNED: 0 row(s) promised a number the book does not have` at this commit, and it is what would have
stopped the four carriers drifting apart.

## 3. Item 3.2: the two source markers, one kind of token

`grep -rn 'PLATE:' polity/book/src` returned two at `53d576e`. Both are answered, and neither is deleted:

- `01a-trading-company.html` `<!--PLATE:Plassey-->` becomes `<!--FIG:Plassey-->`
- `01b-company-rule.html` `<!--PLATE:Buxar 1764-->` becomes `<!--FIG:Buxar 1764-->`

`resolve()` now draws a `FIG` whose name is registered in `plates.PLATES` through `plates.plate_html`,
so a plate is a figure with the plate layout it already had, there is one kind of token in the source,
and no allowance line was spent: the two figures trip no structural check, so the ledger is 93 before
and 93 after. No marker survives in the source: `grep -rn 'PLATE:' polity/book/src` now returns nothing,
and `check_markers.py` still fails any built page that carries one.

## 4. Items 4.1 and 4.2: the render floor, and the fourteen holes

**4.1, `tools/check_render.py`.** Rendered px is computed, never eyeballed:
`font size x display width / viewBox width`, floor 11.00. At this commit:

```
python3 tools/check_render.py
  FLOOR: 392 drawn figure(s), 71 with text under 11.00 rendered px
  FIGURE COUNT: every page numbers every captioned figure from 1, no hole, no duplicate
  RENDER: clean                                                          exit 0
```

71 is the planner's count, to the figure. The rewrites are R8's, in the order the work order gives, and
this round reports the count and nothing else. `--strict` turns the floor into a failure and is the tool
for the round that has finished the rewrites.

**4.2, the holes.** 01c printed 100 numbers running to 114, with holes at 79, 87 to 98 and 105, because
an uncaptioned thumbnail spent a number that nothing printed. The cause was structural: `resolve()` had
a counter of its own, running before the hand written figures on a page were known. The counter is now
spent once, in one pass over the finished body, only on a figure that prints a caption:

| page | figures | printed | sequence |
|---|---:|---:|---|
| 01a-trading-company | 17 | 17 | 1 to 17 |
| 01b-company-rule | 43 | 43 | 1 to 43 |
| 01c-crown-and-transfer | 116 | 102 | 1 to 102, the 14 bare thumbnails take no number |
| 02-making-of-constitution | 12 | 12 | 1 to 12 |
| 03a-the-assembly | 9 | 9 | 1 to 9 |

The 14 holes are closed and the closing is a consequence of the rule and not a renumber by hand: four
pages that carried captioned figures with no number at all (01b 6, 01c 2, 02 3, 03a 3) now print one, so
every page numbers every captioned figure consecutively. The gate is inside `check_render.py` and wired
into `--check`; proved both ways in section 8.

## 5. Item 5: the allowance ledger, from ordinals to figure slugs

`tools/figure_allow.tsv` keyed each line on `(slug, ordinal, problem)`, where the ordinal was the figure's
place among the svgs on the page. When chapter 02 lost a duplicate, three keys moved and no plate moved.
Every figure now carries its own id in the built page, `data-fig`, and the ledger is keyed on it.

- **93 lines before, 93 after, and the cap still 93 with `0 left to shrink`.**
- **The key's form, not the reasons, is the diff:** every one of the 93 lines changed its second field
  and no line was added, removed or reworded. A figure from the registry is named by its slug, a scene
  `scene-<id>`, a plate `plate-<key>`, and a hand written figure `hand-<n>` among the hand written
  figures on its page.
- The residual fragility is declared: `hand-<n>` still moves if a hand written figure is inserted above
  it on the same page. No such figure was inserted this round, and a figure that gains a registry slug
  loses the weakness.
- `build_book.py` gained the stamping pass and the problem keys now name the figure. A stale allowance
  still fails the build, as before.

## 6. The three new checkers, each proved on a broken sample

| checker | what it proves | the broken sample | exit |
|---|---|---|---:|
| `tools/check_annot.py` | six fields per pin, unique ids, key covering every pin and no others, sources that open, the floor at `11 x canvas / 980`, no script in the svg, a resolvable image, and the script stripped run still printing | a plate missing `data-why`, citing "a picture", with 9 px text and a script inside the svg: four rules fire | 1 on the broken, 0 on the clean |
| `tools/check_selfcontained.py` | expansions within 140 characters of first use, no bare `Article N`, captions of 15 words with a text key, no thin pointer paragraph | a page with an unexplained NHRC, a bare `Article 21.`, a three word caption and a `See 4.2.` paragraph | 1 on the broken, 0 on the clean |
| `tools/check_images.py` | every file has a status row, every reference resolves from its own directory | `01-p04-buxar.webp` moved out of the folder: 3 problems, 2 dead references | 1 moved out, 0 restored |

**The prototype the work order names, `polity/audit/prototypes/scene-nandakumar.html`, is not in this
tree.** It lives with the planner, and a checker proved on a file this branch cannot open is a checker
nobody has run. The proof here is a generated clean sample and a deliberately broken one, and the
contract the checker implements is written in its own docstring.

**Self containment, measured at this commit:** 123 abbreviations across 34 pages, 0 expanded by the
mechanical rule, 21 sentences that are only a number, 50 figures under the caption or key rule, 0 thin
reference paragraphs. The planner measured 120 across 32 pages and 12 expanded; the difference is the
base (built pages with nav and cards included) and the expansion rule, which here counts only a bracket
within 140 characters. The tool prints rather than fails, because the expansions are prose work.

**Item 7, `--strict` for the plates a round builds.** `tools/plate_undeclared.tsv` freezes the 226
undeclared plates at this commit. `--strict` fails a plate that declares nothing and is not in that file,
`--strict --all` is the gate for the end of R8, and the list may only fall. Proved both ways: a baseline
line removed gives exit 1 with `NEW UNDECLARED`; restored gives exit 0; `--strict --all` gives exit 1,
which is the honest state of the backfill.

## 7. Items 8 and 10, and the ruling on the 57

**Item 8, the status file.** `polity/audit/GENERATED-STATUS-01.md`, generated by
`python3 tools/book_status.py`, 34 pages, 387 stations, 246,452 words, 401 figures, 71 under the floor,
234 plates of which 8 declare, 7 scene tokens in the source, 117 `to verify` notes. It states the commit
it measured, `53d576e`, which is its parent: a commit cannot contain its own hash. From this commit no
report may quote a status number that is not in that file.

**Item 10, the ledger gate.** `tools/check_images.py` reads the ledger section of
`polity/audit/REPORT-IMAGES-01.md` and fails a file with no row, a row for a file that is not there, a
status outside the four, a hold without a round and a station, and any reference that does not resolve.
At this commit: 76 files, 9 served, 10 held, 57 retired and scheduled, 0 unaccounted, 18 references on 4
pages, 0 dead.

**The ruling is carried out: nothing is deleted, nothing is recorded as kept, and every row is settled.**
The reconciliation the ruling owes, both sides summing to 76:

| from, at bfe37cd | to, now | the movement |
|---|---|---|
| 7 served | **9 served** | `01-s01-plassey` and `01-s03-buxar-1764`, Fig 17 on 01a p1-s2 and Fig 1 on 01b p2-s1 |
| 34 retired | **34 of the 57** | unchanged, each still naming the plate that carries its fact |
| 35 unused | **2 served + 10 held + 23 of the 57** | the 2 are the expanded markers; the 10 are 6 `01-s*` and 4 `08b-i*`; the 23 are 21 ingested jpgs and the 2 orphans. 2 + 10 + 23 = 35 |
| | **57 = 34 + 21 + 2** | 34 retired, 21 jpgs, 2 orphans, which are `01-s*` files and not a separate species |

The 57 rows read `retired, deletion scheduled: end of R8`; the 10 read `held: R8, <station>`. The three
gates the deletion commit has to meet are written into `polity/audit/R8-BACKFILL-ACCEPTANCE.md`, with
the five things that commit must carry and the four things it does not license.

## 8. Departures, the proofs, and what is not done

**The order of work was changed in one place, deliberately.** The work order puts the hole closing
(item 4.2) before the ledger migration (item 5). The ledger had to move first: closing 14 holes changes
the printed number of every figure after them, and an ordinal keyed ledger cannot survive that, which is
the defect item 5 names. Both landed in the same commit, the ledger first.

**The proofs, exit codes from the commands and not from a pipe.**

```
01a with Fig 5 relabelled 6      python3 tools/check_render.py       exit 1
                                 FIGURE COUNT: 1 page(s) break the count
                                 01a-trading-company.html: printed 17 number(s), holes at 5; duplicates 6
restored from the build          python3 tools/check_render.py       exit 0
01-p04-buxar moved out           python3 tools/check_images.py       exit 1
                                 3 problems, 2 dead references
moved back                       python3 tools/check_images.py       exit 0
a baseline line removed          python3 tools/check_plate_context.py --strict   exit 1
restored                         python3 tools/check_plate_context.py --strict   exit 0
                                 python3 tools/check_plate_context.py --strict --all  exit 1
                                 python3 tools/check_markers.py --selftest       exit 0
                                 python3 tools/check_annot.py --selftest         exit 0
                                 python3 tools/check_selfcontained.py --selftest exit 0
                                 python3 tools/check_images.py --selftest        exit 0
```

**Gates at this commit, all unpiped.**

```
python3 tools/build_book.py --check    exit 0
python3 tools/build_book.py --stale    exit 0
python3 tools/check_render.py          exit 0
python3 tools/check_numbering.py       exit 0
python3 tools/check_polity.py          exit 0
python3 tools/check_markers.py         exit 0
python3 tools/check_images.py          exit 0
python3 tools/check_plate_context.py   exit 0
python3 tools/nodash.py                exit 0
python3 tools/check_plates.py          exit 1   the backlog of 8 plates, resolved and named
python3 tools/check_units.py           exit 0   19 counts, classified, no prose edited
python3 tools/check_chapter.py         exit 0   the R8 work list, printed
python3 tools/check_keys.py            exit 0   0 keyed answers checked
```

**Not done, and why.** The 16 unit fixes: they are chapter edits and section 4 forbids chapter edits this
round. The 71 figures under the floor: the rewrites are R8's by the same ruling. The 8 R8 plates: drawn
in R8, named here. The 57 deletions: scheduled, gated, and not taken. Nothing was annotated: there is no
annotated page in the book and the prototype is not in this tree.

**One consequence to read carefully.** Because the counter is now spent once, four pages that carried
captioned figures with no number print one from this commit: 01b 43 of 43 instead of 37, 01c 102 of 116
instead of 100, 02 12 of 12, 03a 9 of 9. The 14 unnumbered figures on 01c are the bare drill thumbnails,
which print no caption and therefore take no number. This supersedes the figure counts in
`REPORT-R3-05.md` section 5, and the supersession is the point of item 4.2.
