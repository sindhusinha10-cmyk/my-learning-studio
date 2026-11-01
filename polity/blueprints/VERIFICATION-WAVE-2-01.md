# Verification of the implementor tree at `df6f15e`: what is real, what is left, and four things that are not what they look like

**Issued by** Auditor 1, branch `arena/edcf8c4f-mp`, 2 November 2026
**Method** every number below was produced by this office on a fresh `git archive` of `origin/arena/fee670f7-mp`, running the tools itself. Nothing is taken from the implementor's report.
**Question asked** how much is actually left, and is any of it faked.

---

## 1. The short answer

**About half is built. 51 per cent, by the weighting in section 5.** The writing is nearly done and the last half is five blocks that are all at zero: Appendix A, displays 27 and 28, the office chapter, the back matter, and the cross links.

**No content was faked and no content was lost.** Two independent tests, both run here:

```
figures compared against 3af7782        392
figures that lost a word                  0
words lost in figures                     0
pages missing an Article, an Act, a case
  or a year, against 3af7782              0   (after normalising line breaks)
stations across the 32 pages            153   unchanged
prose words now                     238,712   (239,069 before the copy rewrite,
                                                the 357 removed are page talk)
em dashes and en dashes in source           0
```

**But four things are not what the gates report**, and they are the answer to the second half of the question. None of them is the implementor lying. Three are holes in the instrument, one is a branch that would throw the work away.

---

## 2. What is genuinely green, re-run here

| Gate | Exit | Note |
|---|---:|---|
| `build_book.py --check` | 0 | |
| `build_polity.py --check` | 0 | the orphan is retired |
| `nodash.py` | 0 | 0 em, 0 en on the served surfaces and in the 32 sources |
| `register_check.py --strict` | 0 | mean 1.1 per thousand, 0 above 3.0 |
| `check_copy.py` | 0 | 43 lines rewritten, 0 entities lost, verified |
| `station_words.py` | 0 | |
| `check_plate_context.py --strict` | 0 | |
| `check_render.py` | 0 | **392 of 392 at or above 11.00 px**, see 3.1 |
| `check_all.py` | 0 | **but see 3.2, it runs 16 gates and not all of them** |

**Still red, honestly reported by both sides:**

| Gate | Exit | Real size |
|---|---:|---|
| `figcheck.py --strict` | 1 | 124 of 793. **62 of the 124 are `figures.html`, a generated copy of every drawing.** Real population: 60 chapter figures and 2 on the site's `04-mains`. Causes: 25 no arrow or axis, 27 over the node ceiling, 2 aria |
| `check_chapter.py --strict` | 1 | 7 named, **3 real**: `25`, `26` and `27`. The other four are site pages and the retired stub |
| `coverage_audit.py --gaps --strict` | 1 | 5 TREATED, 14 PARTIAL, 17 ABSENT: **31 rows to write** |

---

## 3. The four things that are not what they look like

### 3.1 Nineteen figures clear the floor by being wider than the page

`check_render.py` was amended in this wave to read a width a drawing declares for itself. Nineteen figures use it:

```
figures declaring a width above 800px              19
  inside a scrollable figure.fig.page frame         7   legitimate: the reader scrolls
  inside a plain figure.fig with no frame           12   NOT legitimate: the page overflows
their size if measured at the real 739 column:
  hand-1 to hand-6 on 01b                       4.89 px
  ch01-sheet-* six on 01c                       8.29 px
  hand-1, hand-2 on 01c                         4.89, 5.01 px
  hand-1 to hand-3 on 02-making                 7.84 to 7.92 px
  hand-1 to hand-3 on 03a-the-assembly          7.84 to 8.67 px
```

The number "0 below floor" is true at the width each drawing declares. **It is not true at the page column for those twelve**, and because `figure.fig` has no `overflow-x`, a 980 to 1,039 px drawing inside a 739 px column widens the whole document and breaks the page grid. In print it is clipped. **Text is legible; layout is broken.** That is twelve fixes, not a lie, and it is row `P54`.

### 3.2 `check_all` prints GREEN while two gates exit 1

The runner's gate list holds sixteen names. **`check_chapter`, `coverage_audit`, `station_words` and `register_check` are not on it.** So the verdict line "GREEN on every closed gate, with 1 gate open by plan and still red: plates" is printed while `check_chapter` exits 1 and `coverage_audit` exits 1. The green is narrower than it sounds. Row `P55`.

### 3.3 Three gates pass because they find nothing to check

```
check_current_affairs.py   0 block(s) on 32 page(s), exit 0
  "no block in the source tree, so nothing was checked"
check_links.py             0 link block(s) on 32 page(s), exit 0
  "no link block in the source tree, so nothing was checked"
check_keys.py              0 keyed answers and 0 mains items checked, exit 0
```

All three are counted green by the runner. **A gate that passes on an empty tree cannot fail**, and these three are the acceptance instruments for current affairs, cross links and the question banks. They must exit 1 when the block count is zero, and `P55` carries that.

**And the useful counter-measurement, which the vacuous gate was hiding:** current affairs is not absent. **22 of the 32 pages already carry a station with `data-nav="Current affairs"`, and all 22 name a 2020 or later year**, 489 to 932 words each. So the current affairs work is 10 pages short, not 32. That is a materially better position than the gate or the plan said.

### 3.4 `arena/fee-master` is 23 commits newer and does not contain this work

```
arena/fee670f7-mp    df6f15e   2026-11-01 21:01   the real book: 32 pages, wave 2 closed
arena/fee-master     2ac78a7   2026-11-02 01:36   23 commits, every one of them "docs:"
merge-base of the two: 08e8902, older than wave 2
269dedf, 52708ca, 6409852, df6f15e: NONE of them is an ancestor of fee-master
polity/book/src on fee-master: 25 files against 32
tools/station_words.py, check_copy.py and 20 more: absent
```

**Every one of the 23 newest commits is a document**: `ULTIMATE-ONE-SHOT-IMPLEMENTOR-MASTER-PROMPT`, `IMPLEMENTATION-ACCEPTANCE-CHECKLIST`, "zero-doubt execution order", "creative visual standards". The last of them was written at 01:36 today, on a branch that **deletes** the floor fix, the copy rewrite and the proof sheet relative to the branch that has them.

**This is the single largest risk in the project right now.** If any instruction points an agent at `fee-master`, seven hours of real work disappears and 254,000 words of planning are duplicated a third time.

---

## 4. What is actually left, counted

| # | What | Now | Left | Where it goes |
|---|---|---:|---:|---|
| 1 | **Appendix A, the Article ledger** | 0 rows | **503 rows, 7 files** | wave 7, `P19`, register exists |
| 2 | **Display 27, the Prelims bank** | 0 files | **5 files, 9 stations** | wave 9, `P18`, needs `P53` |
| 3 | **Display 28, the Mains lab** | 0 files | **5 files, 12 models** | wave 9, `P16`, `P17` |
| 4 | **The office chapter** | 0 files | **2 files, 40 rows** | wave 8, `P38`, register exists |
| 5 | **The back matter** | 0 files | **4 files, 2 tools** | wave 10, `P41` to `P46` |
| 6 | **Gap rows** | 5 treated | **31 rows** | waves 3 to 6 |
| 7 | **Figure contract** | 669 pass | **62 figures** | wave 3, `P22a` to `P22c` |
| 8 | **The last three chapters** `25`, `26`, `27` | fail 6 checks each | **3 chapters**: figure kinds, story plate, card, Hindi block, MP station, current affairs | wave 6 |
| 9 | **Current affairs** | 22 pages have it | **10 pages** | wave 5 |
| 10 | **Cross links** | 0 | **30 chapters, 65 links** | wave 6 |
| 11 | **Nineteen own-width figures** | 7 framed | **12 to frame or narrow** | `P54` |
| 12 | **Three vacuous gates and the runner's scope** | green on nothing | **2 instruments to repair** | `P55` |
| 13 | **Three registers this office owes** | absent | **106 + 60 + question ledger** | `P51`, `P52`, `P53` |
| 14 | **`to verify` markers** | 117 | 117 dated or resolved | ongoing |
| 15 | **Images** | 9 served of 76 | 57 to retire or source | press audit |

---

## 5. The percentage, with the weights stated

| Block | Weight | Now | Earned |
|---|---:|---:|---:|
| Prose drafted, 238,712 of about 300,000 words | 10 | 80% | 8.0 |
| Pages built, 32 of 55 | 15 | 58% | 8.7 |
| Figures at the rendered floor, 392 of 392 | 10 | 97% (12 caveats) | 9.7 |
| Figures passing the contract, 669 of 731 | 15 | 92% | 13.8 |
| Gap rows, 5 of 36 | 10 | 14% | 1.4 |
| Current affairs, 22 of 32 pages | 10 | 69% | 6.9 |
| Cross links, 0 of 30 | 5 | 0% | 0.0 |
| Appendix A, 0 of 503 rows | 10 | 0% | 0.0 |
| Displays 27 and 28, 0 of 10 files | 5 | 0% | 0.0 |
| Office and back matter, 0 of 6 files | 5 | 0% | 0.0 |
| Gate suite honest and complete, 6 of 12 | 5 | 50% | 2.5 |
| **Total** | **100** | | **51.0** |

**Half. And the half that is left is five blocks that start from zero, not one long tail.**

---

## 6. The order from here, and it does not change

1. **Wave 3 first, and it is small now**: `P22a` the ceiling at 26 and the grid test, then 25 drawings with no axis, then 7 drawings over 26 nodes. That closes AC 1.7.
2. **`P54` and `P55` immediately after**, because they are instruments: 12 frames, and three gates that must be able to fail.
3. **Then the four blocks that are at zero**, in the ledger's order: current affairs on 10 pages, links on 30, Appendix A, office, tail, back matter.

**Nothing else is added to this list. The list is 15 lines and it is measured.**

## 7. One sentence

**Half the book is built and none of it is faked: 392 of 392 figures clear the floor with not one word lost, nine gates are green, and the half that is left is five blocks at zero, twelve figures that clear the floor by breaking the page, three gates that pass on an empty tree, and a newer branch that would delete the lot.**
