# R3 item 1: chapter 25 tightened, and the count per station

```
python3 tools/station_words.py 26-elections-rpa --min 350 --max 700
26-elections-rpa: 6 stations, opening block 139 words, stations 3363, page 3502 words (583 per station)
  station      words  heading
  s25-0          429  25.0The map: six articles, two statutes, and a code that i
  s25-1          600  25.1The two Acts of 1950 and 1951: which one governs, and
  s25-2          565  25.2Disqualification: from the conviction to the empty sea
  s25-3          696  25.3The cases, the petition and the money: 1975 to 2024
  s25-4          375  25.4The machinery: six steps from the roll to the result,
  s25-5          698  25.5Madhya Pradesh: 230 seats, the poll of 17 November 202
BAND 350 to 700: 0 station(s) outside it, 6 measured
exit 0
```

That is the whole test, on one screen, with the command that produced it.
Parent `2609ff2`. One commit on top of it. The commit touches the source page, the figures module, and a new counter; the build rewrote the two served pages.

---

## Before and after, same command, same page

| Station | Before `2609ff2` | After | Words out |
|---|---:|---:|---:|
| `s25-0` | 429 | 429 | 0 |
| `s25-1` | 600 | 600 | 0 |
| `s25-2` | 565 | 565 | 0 |
| `s25-3` | 870 | **696** | 174 |
| `s25-4` | 570 | **375** | 195 |
| `s25-5` | 926 | **698** | 228 |
| **stations** | **3960** | **3363** | **597** |
| page, opening block included | 4099 | 3502 | 597 |
| per station, the figure the tool prints | 683 | **583** | 100 |

Target was 550 a station and about 3,300 for the chapter; the chapter lands at 3,363 and 583 a station, which is 1.9 per cent over the chapter figure and inside the band on all six. Nothing was padded to reach it: the two stations that fell hardest are the two that lost prose restating a table.

## The counter is a file, so the number can be re-run

`tools/station_words.py`, new in this commit.

* The unit is the page in `polity/book/src`, not the served page, because the served page adds the rail, the running head and the nav.
* A station is an `h2` with an id, running to the next `h2`; the block before the first `h2` is counted and printed separately as the opening block.
* `<svg>` is stripped before counting. A fact moved out of prose and into a plate therefore shows as a fall in prose and is not counted twice.
* Tags are stripped, entities unescaped, text split on whitespace.
* `--min` and `--max` turn it into a gate: it exits 1 when any station is outside the band. `--all` runs every chapter.

The reason for the file: the last two rounds disagreed about the number because each of us counted something different. Now there is one command and it can fail.

---

## The eight lines

**1. Round.** R3, item 1, chapter 25 only. New: `tools/station_words.py`, this report. Edited: `polity/book/src/26-elections-rpa.html`, `tools/figures_ch25.py`. Built: `polity/book/26-elections-rpa.html` and `polity/book/read.html`, by the build, not by hand. One commit, parent `2609ff2`.

**2. State, re-run on the built tree.** 30 chapter pages, **376 stations**, **386 figures** on those pages, **93** allowance lines before and after. `check_numbering.py`: references 159 tokens, 144 pointing at a station, 15 decimal magnitudes, 0 pointing nowhere, and the sweep agrees. The chapter keeps its six stations with their ids and their `data-num`.

**3. Stations.** Six of six, `s25-0` to `s25-5`, unchanged.

**4. Produced.** Two plates on the chapter where there was one. `ch25-steps` is rebuilt to the five slots and `ch25-state` is new, replacing the prose that used to list the counts. **34 of 34 blocks of part 19 remain carried.** No block was deleted and no id was touched: the count of every id in the source page is identical before and after this commit.

**5. Checkers, run unpiped, exit codes as printed.**

```
python3 tools/station_words.py 26-elections-rpa --min 350 --max 700   exit 0
python3 tools/build_book.py                                           exit 0   book built
python3 tools/build_book.py --check                                   exit 0   ALLOWED: 93 under cap 93
python3 tools/build_book.py --stale                                   exit 1   0 page(s) stale
python3 tools/check_units.py                                          exit 0   19 count(s) without a base on 30 page(s)
python3 tools/check_numbering.py                                      exit 0   SWEEP: labels, blueprints and references agree
python3 tools/check_polity.py                                         exit 0   checked 40 pages, 774 diagrams, all clean
python3 tools/nodash.py                                               exit 0   no dashes on the served surfaces
```

`--stale` exits 1 by design when it finds nothing stale; the line it printed is `STALE: 0 page(s) behind or ahead of their own source.`

**6. `tools/figure_allow.tsv`: 93 lines before, 93 after, none added.** Both plates pass the structural checks with no allowance: `ch25-steps` is 85 text nodes, `ch25-state` 35, both carry `role="img"` and an aria-label that states the relation, and the steps plate carries the structural mark the check looks for.

**7. Numbers in the plan this tree contradicts, corrected.** Two, and one of them corrects me.

**a. The median.** You said the served book's median is 442. Measured with this counter: the median **station** is **435** words, and the median **chapter average** is **462**. 442 sits between them and is close to the station median, so the figure is sound and I was wrong to doubt it: my first pass in this round printed 574 and I am not standing behind that. Station median 435, chapter median 462, 376 stations on 30 pages.

**b. A band of 350 to 700 is met by 18 of 30 chapters.** Per chapter average: 18 inside the band, 4 above it (`01c` 1816, `01a` 1407, `01b` 1117, `23-constitutional-bodies` 889), 8 below it (`10-amendment-basic-structure` 238 at the bottom). Per station, **73 of 376 are over 700 and 131 are under 350**. Chapter 25 now meets a band that most of the book does not, and items 2 and 3 will be measuring against a standard the rest of the tree fails. That is worth a decision before the sweep, not after it.

**8. Dashes.** 0 em and 0 en in each file this commit touches and in this report.

---

## Section 2 of the plate standard: the column test, per column

**`s25-4`, the six steps.** The prose carried the six steps, six sections and four officials. The table it replaced had two columns.

| Column | Where its facts went |
|---|---|
| the step | **drawn**, as the row |
| the section | **drawn**, under the step |
| the officer who acts, which prose carried in a separate paragraph | **drawn**, WHO ACTS |
| what exists after the step | **drawn**, PRODUCED, and it is more than the prose had |
| why the step is on this page | **drawn**, WHY HERE |
| the deposit, the forfeiture, the 2022 ceiling | **kept in prose**, in the paragraph under the plate, because a second number column would have halved the row width; the paragraph is shorter than what it replaced |
| the model code | **drawn**, in the dashed panel outside the chain, with the five slots, including that it has no section number and no penalty of its own |

**`s25-5`, the State's counts.** The prose carried six counts and a paragraph of instruments.

| Column | Where its facts went |
|---|---|
| the number | **drawn** |
| what it counts | **drawn** |
| the instrument that gives it | **drawn**, and this is the column the prose spent about a hundred words on |
| the arithmetic | **drawn**: 82 reserved, 148 general, 20.4 per cent, 29 of 543, 11 of 233, none on a resolution |
| the poll of 17 November 2023 | **drawn**, in its own dashed band, marked *to verify as on 30 October 2026*, not asserted |
| the two commissions | **drawn** as a row, and the plate **closes on them** with the deciding line |

**No column vanished.** The two columns that did not become plate columns are named above with the paragraph that kept them.

**Rows grow, the page grows, the type does not move.** `ch25-steps` was built twice: the first version was six short boxes and could not carry WHO without a separate label node per field. The version committed is **85 text nodes, 3,056 characters of text, height 959**. `ch25-state` is **35 nodes, 1,699 characters, height 863**. Smallest type on both is **11.0px**, the floor, unchanged. The method copied from the demonstration is the row that gets taller, not the type that gets smaller; the one deviation is that a label sits inline with its value in a single node, because separate labels would have spent the node ceiling on labels and carried no extra fact.

---

## What was cut, and why no fact went with it

Every cut was a restatement, named here so it can be checked against `2609ff2`.

1. `s25-4`: the sentence listing the six steps and their sections. The plate is that list with more in it.
2. `s25-4`: the paragraph naming the four officials. The plate names each on the row that needs him.
3. `s25-5`: the sentence listing 230, 29 and 11 with their instruments. The plate is that table.
4. `s25-5`: "35 plus 47 is 82, and 230 minus 82 is 148" from prose. The arithmetic column prints it.
5. `s25-3`: the restatement of Lily Thomas, which `s25-2` carries with its dates and which `s25-3` still points at.
6. `s25-3`: a repeated 45 day and six year sentence in the money paragraph already answered above it.
7. The sources lines in `s25-3` and `s25-5` lost section numbers the station does not cite in its own text. The block ids stayed.

## The block audit, resolved

Three counts, and the second one is the one that settles it.

* Ids printed literally in the page: **25**.
* Ids whose count changed across this commit: **0**. Every one of those 25 appears the same number of times before and after. Nothing was deleted; a grep cannot show a fact that was removed, and this diff shows none was.
* Blocks carried by the sources lines: **34 of 34**, because five lines cite ranges. `F-023 to F-026` (4), `F-027 to F-030` (4), `F-031 to F-034` (4), `F-035 to F-038` (4), `F-039 to F-041` (3), then `F-042`, `F-066`, `V-003`, `V-004`, `J-006` to `J-009`, `C-002`, `C-003`, `M-003`, `M-004`, `P-003`, `X-002`, `X-003`. Total 34.

The two draft tokens the earlier audit called missing, Shariat and Electoral Symbols, are in **neither** version of the page: 0 occurrences at `2609ff2`, 0 now. They belong to the draft set, not to this page, and were never lost here. I am not claiming them as carried.

---

## Not started

Item 2 (chapter 24, then 26) and item 3 (the five slots on every figure touched) are untouched in this commit. Item 3 has begun in substance for the two chapter 25 plates, since both were rebuilt against section 2 above, but the sweep has not started and `check_plate_context.py` does not exist yet.
