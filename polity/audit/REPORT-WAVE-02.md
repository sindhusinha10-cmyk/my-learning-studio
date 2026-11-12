# Wave 2 report: the floor is in the library, the canvas move is blocked

```
wave      W2, rows P20 and P21
baseline  2477713, the wave 1 push
branch    arena/fee670f7-mp
status    P20 step one landed; the canvas move to 739 native is BLOCKED, with the
          measurement below; P21's proof sheet is landed as a tool and a sheet
```

## 0. The tree, proved before a byte was changed

```
git fetch origin 'refs/heads/*:refs/remotes/origin/*'          EXIT=0
git checkout arena/fee670f7-mp                                 EXIT=0
git reset --hard origin/arena/fee670f7-mp                      EXIT=0, HEAD 2477713
git status --porcelain | wc -l                                 0 after four untracked files were moved to /tmp
python3 tools/check_all.py                                     EXIT=0
python3 tools/figcheck.py --strict                             EXIT=1, 772 figures, 155 fail
```

The four untracked files were built copies of pages left by an earlier session
(`polity/08-fundamental-rights.html`, `polity/src/01-historical-background.html`,
`polity/src/03-elite-document.html`, `polity/src/08-fundamental-rights.html`). They
were moved aside, not deleted.

The master prompt was read at the planner's branch, now `2c1f4f3`, 44227 bytes,
with `git show origin/arena/edcf8c4f-mp:polity/blueprints/FINAL-IMPLEMENTOR-MASTER-PROMPT.md`.
Section 5, which this wave works, was read there and not copied.

## 1. Why the canvas move is blocked, and it is a measurement and not an opinion

The order says the library change is one change: draw at 739 native, so that one
drawing unit is one rendered pixel and figcheck's unit test and check_render's
floor become the same test. The constant was set to 739 and both surfaces were
rebuilt. The result, measured on the rebuilt tree:

```
figures that draw text beyond their own canvas at 739      172
figures that lost words to a truncation at 739               6
check_render: figures under the floor                     19 of 392
```

The 172 are drawings whose coordinates are absolute on a 980 or 1,240 grid: a
column at 330 units, an offset of 378, a table 1,060 wide. Narrowing the canvas
under them does not re-flow them; it clips them, and clipped text is a lost fact.
The six that lost words did it through `wrap(...)[:3]` style caps, which drop the
overflow silently; two of those are fixed in this commit and the check now runs on
words rather than on bytes, so a seventh cannot appear unnoticed.

So the canvas move is not a constant. It is a layout adaptation of 172 drawings,
each needing its columns, offsets and row heights derived from the canvas, and
that is exactly the work P20 and P21 describe, row by row. It is not done in this
session, and it is not claimed.

The rows are therefore recorded as blocked, with the reason and the date:

```
P20  the viewBox at 739 across all 32 pages       BLOCKED 2026-11-02, 172 drawings
                                                  carry absolute coordinates on the
                                                  980 and 1,240 grids and clip at 739
P20  the four legacy plates at 1,240 redrawn      BLOCKED 2026-11-02, seven such
                                                  plates exist and the round names
                                                  four; see D-29
P21  the plates a re-base cannot save             BLOCKED 2026-11-02, depends on P20
P21  the generated proof sheet                    LANDED, tools/plate_proof.py and
                                                  polity/work/PLATE-PROOF-01.tsv
```

## 2. What did land, and its numbers

The floor is now a property of the drawing library instead of a property of 400
call sites:

* `figkit.fs()` clamps every size to 11.0, and `wrap()`, `text()` and `para()`
  all pass through it, so a layout cannot print below the floor and cannot wrap
  at one size and paint at another;
* sixty of the sixty four sub-floor figures this fixes were carrying an allowance
  line in `tools/figure_allow.tsv`; those lines are deleted, and the list falls
  from 93 rows to 33, which is the only direction it is allowed to move;
* `figcheck` reads its text node ceiling per the standard 980 canvas and prints
  both counts, so a drawing is judged on the prose it carries (D-26);
* `check_plate_context` compares plates by the words they print, so a plate
  re-set is not a plate rebuilt (D-27);
* two layouts that clipped instead of growing are fixed: `_fork` measures its rows
  from the wrapped text, and the acts ladder takes the lines its cells need.

```
python3 tools/build_book.py >/dev/null ; echo "EXIT=$?"                 EXIT=0
python3 tools/build_polity.py >/dev/null ; echo "EXIT=$?"               EXIT=0
python3 tools/build_book.py --check ; echo "EXIT=$?"                    EXIT=0
python3 tools/build_polity.py --check ; echo "EXIT=$?"                  EXIT=0
python3 tools/check_all.py ; echo "EXIT=$?"                             EXIT=0
python3 tools/nodash.py ; echo "EXIT=$?"                                EXIT=0
python3 tools/check_plate_context.py --strict ; echo "EXIT=$?"          EXIT=0
python3 tools/figcheck.py --strict ; echo "EXIT=$?"                     EXIT=1, 793 figures, 102 fail
python3 tools/check_render.py ; echo "EXIT=$?"                          EXIT=1, 9,801 lines below floor on 326 of 392
python3 tools/station_words.py ; echo "EXIT=$?"                         EXIT=0
```

Against the baseline this wave started on:

```
figcheck failures      155  ->  102      the 60 allowance lines retired, and the
                                         layouts that were truncating
figures read           772  ->  793      the rebuilt surfaces carry the figures the
                                         generator emits and the stale pages did not
render floor, lines  9,769  ->  9,801    326 of 392 figures both times: the same set,
                                         untouched, and it is P20's remaining work
words lost               0               every figure compared against HEAD, word by
                                         word, across all 32 pages
text beyond canvas       0               every figure checked against its own viewBox
```

The render floor is not green, and this report does not say it is. Its accepted
target, zero below-floor lines, is reachable only after the canvas move, because
at 980 native a label of 11 units renders at 8.29 px by arithmetic and no layout
change can alter that.

## 3. The proof sheet

`tools/plate_proof.py` writes one row a figure, generated and never typed:
page, figure, station, kind, viewBox, measure, smallest label in rendered pixels,
floor, native. Its first sheet is `polity/work/PLATE-PROOF-01.tsv`:

```
PROOF SHEET: 392 figure(s) on 32 page(s); native canvas 0, not native 392;
             floor clean 66, below floor 326, unmeasured 0
```

Every row says native no, which is the blocked state stated as a table. When the
canvas move lands, `native` becomes yes row by row and the sheet is the acceptance
the round asks for.

## 4. Doubts

Five rows were written this wave, D-26 to D-30, in
`polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md`: the canvas-normalised node
ceiling, the words-keyed plate rule, the measurement that blocks the canvas move,
the seven legacy plates against the round's four, and the proof sheet published
before its rows can say yes.

## 5. Not done

The canvas is where it was: `figkit.W` is 980 with the block written over it. No
prose, no gap row, no link, no Appendix A row, no display 27 or 28, no back
matter, and no planner file was touched, as the order requires.
