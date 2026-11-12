# RETURN, exam traps, the twelve answer table, and the station tool

Batch three of the total remediation directive. Date 2026-11-06.
Branch `arena/fee670f7-mp`. Implementor status: `DEV_DONE`. Not `ACCEPTED`.

## 1. RP06 to zero: eleven exam traps

`representation_audit.py` looks for the words trap, myth, misconception, fact check,
common error, correction or wrong statement anywhere in a display of 1500 words or more.
Eleven pages had none. Layer 3 of the directive asks every station to carry an Exam Trap,
so these eleven were the same gap seen from two directions.

Each is a real misconception corrected, written in the house pattern `<p><b>The trap.</b>`
that the book already uses on pages 2 and 3a:

| page | the trap |
|---|---|
| `01a-trading-company` | Surat 1613 is the first factory; Calcutta 1690 is not the beginning of the order |
| `01b-company-rule` | the Board of Control is Pitt's Act of 1784, not the Regulating Act of 1773 |
| `03b-the-charges` | 389 planned, 296 elected, 93 nominated; the Assembly was not wholly nominated |
| `03c-the-legacy` | adopted 26 November 1949, in force 26 January 1950, two dates and not one |
| `06-citizenship` | one citizenship, no State citizenship, and the OCI card is not dual citizenship |
| `08a-architecture-of-rights` | Article 32 is itself a fundamental right, not a remedy outside Part III |
| `08c-exploitation-religion-minorities` | Article 25(2)(b) is the door the temple entry laws used, not an exception to them |
| `09-dpsp` | not enforceable is not the same as not law, on the words of Article 37 |
| `14-state-executive` | the Governor cannot pardon a death sentence, Article 72 keeps it |
| `26-elections-rpa` | the roll is the Act of 1950 and the contest is the Act of 1951 |
| `29c-mains-models` | a model answer is a structure to be reused, not a script |

**RP06: 11 to 0.**

Each trap was placed in a station that had room, so that no station crossed the 650 word
ceiling in the process. Two pages, `01a-trading-company` and `29c-mains-models`, put the
trap into a station that was already over the ceiling; those two were already on the
station inventory and their size is unchanged in kind.

One trap reached 47 words and was tightened to 44 rather than left for the splitter,
because a trap is one sentence by design and should break a rule only deliberately.

## 2. RP03 to zero: the twelve answers, counted

`29c-mains-models` carried 112 paragraphs of prose about twelve model answers and no
table. The page already states each answer's marks and word count in its own facsimile
heading, so the table is not new material: it is those twelve headings collected, with the
band and whether the count falls inside it.

Twelve rows, six columns: question, marks, board, words, band, inside. Built from the
page's own `fm-head` spans, so every figure in it is the page's figure.

The table uses the book's `class="tbl"`, which 39 other tables use.

**RP03: 1 to 0.**

## 3. The one line that talked about the page

`check_copy.py` flagged a sentence that described the book to the reader:

> the table is this page's illustration of how the doctrine is used

Rewritten to describe the subject instead:

> the table sets each one against the case that held it

**42 files scanned, 0 lines that talk about the page.**

## 4. The station split: a second tool, and the second blocker

`tools/split_stations.py` was written to split over-long stations at the `<h3>`
sub-sections they already carry, promoting a sub-section to a station rather than
inventing a division. It refuses to cut a BY HAND block, refuses a station with no
sub-section, and verifies that the prose word count is unchanged with headings excluded.
`--selftest` 6/6, and three of those seeds failed first writing, as before, because the
seed was wrong and the tool was right.

Run on the book it produced **74 new stations and 0 pages failing verification**, and the
twelve gates stayed green. It was then reverted, because of what it did to a gate that is
reported rather than counted:

```
check_plates.py   before:  PASS: every plate meets the budget and every promised station has one.
check_plates.py   after:   FAIL: 4 station(s) without a plate
```

The plate promises are indexed by station position in a chapter, and inserting a station
shifts every later one. That is the same class of coupling as the numbering question in
`RETURN-STATION-CEILING-01.md`, and it settles it: **the station set is a property of the
specification, not of the page.** Splitting 119 stations needs the planner to redraw the
station set and its plate promises together. The tool is kept, tested, and ready for the
day that happens; the book is untouched by it.

This was verified by stashing the change, re-running the plate gate to see PASS, and
restoring. The book is at the pre-split state and the plate gate passes.

## 5. Regression evidence after the last edit

| command | result |
|---|---|
| `bash tools/run_all_gates.sh --no-write` | **GREEN, 12 of 12** |
| `python3 tools/print_probe.py --book polity/book` | exit 0, **0 characters lost** |
| `python3 tools/nodash.py` | exit 0, clean |
| `python3 tools/split_long.py --verify` | 2 cuts, 0 residual, 0 failed |
| `python3 tools/split_stations.py --selftest` | **6/6** |
| `python3 tools/check_plates.py` | **PASS** |
| `python3 tools/check_copy.py` | 0 lines that talk about the page |

Audit state after this batch: **RP01 0, RP03 0, RP06 0**; RP02 27, RP04 25, RP05 77,
RP07 39, RP08 38, RP09 40 unchanged.

## 6. Honest status

Closed in this batch: RP06, RP03, the copy finding, and two tools.

Not closed, and not closable by an Implementor alone: the 119 stations over 650 words,
which need the station set redrawn with its plate promises. Open and in my remit: RP02
(27), RP04 (25), RP05 (77), RP07 to RP09 (39, 38, 40).
