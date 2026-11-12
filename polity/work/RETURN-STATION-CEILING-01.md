# RETURN, the 650 word station ceiling

Batch two of the total remediation directive. Date 2026-11-06.
Branch `arena/fee670f7-mp`. Implementor status: `DEV_DONE` for the measurement and the
feasibility trial. The ceiling itself is **not** closed, and this report says exactly why
rather than claiming otherwise.

## 1. What was measured

`tools/station_words.py` over all 42 pages. A station is an `<h2>` with an id, which is
the unit the blueprint itself names: "an `h2` with an id is the station unit".

| measure | value |
|---|---|
| stations in the book | **439** |
| stations over the 650 word ceiling | **119** |
| words held by those 119 | **139,729** |
| words in all stations | 264,856 |
| stations inside the ceiling | 320 |

So more than half the book's station words sit in stations that break the ceiling. The
full list, worst first, is in `polity/work/STATION-SIZE-INVENTORY-01.tsv`.

The distribution matters, because it rules out a trimming exercise:

| size band | stations |
|---|---|
| 650 or fewer | 320 |
| 651 to 1000 | 71 |
| 1001 to 1500 | 29 |
| 1501 to 2000 | 8 |
| 2001 to 2500 | 4 |
| 2501 to 3500 | 4 |
| 3501 to 4500 | 1 |
| 4501 to 5000 | 1 |
| over 7000 | 1 |

The worst are `p3-s6` at 7,366 words ("The pressure from below, 1805 to 1936"),
`p3-s23` at 4,854 ("Madhya Pradesh: two ancestries, one state") and `p2-s7` at 3,822
("The comparison: six aspects of power, nine statutes"). A station of 7,366 words is not
a station; it is a chapter that has been given a station's markup.

Note that the five stations named in the standing handoff (`s27-2` 2061, `s27-4` 2048,
`s18-9` 1786, `s22-2` 1576, `s22-3` ~1570) are real, but they are not the biggest. The
biggest are in the historical chapters, which the handoff did not reach.

## 2. What a split requires, and what I found when I tried it

Splitting a station means creating a second `<h2>` with its own id and its own printed
number, because the number is printed in the heading and the numbering gate reads it.

I made one trial split on `01a-trading-company`, adding a second heading inside `p1-s1`
with `data-num="1.1b"`, and ran `tools/check_numbering.py`:

```
HEADING 01a-trading-company #p1-s1b: data-num 1.1b but no visible number
exit 1
```

The trial heading had the `data-num` but not the visible `<span class="n">` the rail
prints. That is a mechanical fix, and it tells us something useful:

* the gate is **one directional**. It reports "PLANNED: 0 row(s) promised a number the
  book does not have". A station the blueprint never promised does not trip it. Adding a
  station is therefore not forbidden by the numbering gate;
* a new station must print its number, and the printed number must agree with its
  `data-num` and its page chapter. Any of `1.1b`, `1.1.1` or a renumbered `1.2` with
  every later station moved up one would satisfy it.

The trial was reverted. Nothing was left in the book.

## 3. Why I did not proceed, and what has to be decided first

The choice between `1.1b` and "renumber 1.2 to 1.3 and everything after it" is not an
Implementor's choice, because:

1. `polity/blueprints/` is the specification, is pinned at `6abada8`, and is read only by
   standing instruction. Each chapter blueprint lists its stations by id with a heading
   and a word count (`s26-0` to `s26-3`, and so on). A split changes that table.
2. Renumbering one station moves every later station on the page, every `data-num`, every
   cross reference of the form "Station 15.7", and the contents rail. The numbering gate
   counts 167 reference tokens, of which 152 point at a station. That is a book wide
   renumbering, not a local edit, and it conflicts with the instruction that the
   blueprint stays the specification.
3. A lettered sub-number (`1.1b`) needs no blueprint change and passes the gate, but it
   is a typographic convention that would have to be applied to all 119 stations at once
   or the book carries two conventions.

**Decision needed, from the planner or the Auditor, and it is one line:** either
`1.1b` style sub-numbers across all 119, or an authorised renumbering pass. On the answer,
the split itself is mechanical: the 650 word ceiling, the Trigger / Mechanism / Outcome /
Exam Trap shape, and every fact preserved.

## 4. What is already true and does not depend on that decision

Nothing in this batch changed a served word, so the regression state is the state batch
one left:

| command | result |
|---|---|
| `bash tools/run_all_gates.sh --no-write` | GREEN, 12 of 12 |
| `python3 tools/print_probe.py --book polity/book` | 0 characters lost |
| `python3 tools/nodash.py` | clean, zero dashes |
| RP01 | 0 findings |

The inventory TSV is the working document for the split: 119 rows, page, station, words,
heading, worst first.

## 5. Honest status

Layer 3 has two halves. The paragraph half is closed, 1365 to 0. The station half is
measured, costed and blocked on a numbering convention that the blueprint owns. I have
not written `ACCEPTED` against either, and I have not split a station in a way that
leaves the book with two numbering conventions.
