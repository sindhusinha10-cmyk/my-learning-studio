# Wave 2b report: the type floor cleared, all 392 figures, and what is still red

```
round     the master order, sections 1 and 2 (the figure standard)
branch    arena/fee670f7-mp
basis     345f23d, wave 2a committed and unpushed at the start of this pass
commit    this commit
```

## 0. The measurement this pass started from, and where it ended

```
python3 tools/check_render.py                              911 lines under 11.00 on 40 figures
python3 tools/plate_proof.py --write polity/work/PLATE-PROOF-01.tsv   clean 352, below 40
python3 tools/check_render.py                              0 lines under 11.00 on 0 figures  EXIT=0
python3 tools/plate_proof.py --write polity/work/PLATE-PROOF-01.tsv   clean 392, below 0    EXIT=0
```

The 40 were all one defect, and it was not the type size. A layout wrote a
sentence as a single line, the line reached past 980, `fit_canvas` widened the
canvas to hold it, and every rendered pixel on that drawing fell by the same
ratio: at 1,583 units a 14.59 label prints at 10.52 px. So the repair was never to
shrink type or to drop a word. It was to make each drawing measure its own text
and grow downward, because height is free and width is not.

## 1. What changed, in the library first

```
tools/figkit.py      frame() grows to its own lowest ink plus 14 units (D-38)
                     _bottom() reads the lowest y a body reaches
                     tree() wraps every leaf to W - 26 - leaf_x and measures the row
                     bench() wraps the bench line and each party's name, and every
                             band's pitch comes from the size it prints at
                     bars() wraps its caption to the canvas, and the label column is
                             measured from the longest label instead of fixed at 320 (D-37)
                     timeline() keeps each label's box inside the canvas and jogs the
                             pointer to it, and the axis moves down for the tallest block
tools/figures_ch2223.py  _table() measures the header band and sets every cell on a
                             pitch taken from the printed size, not from 13.8
tools/figures_ch07.py    three pre-split panels became measured cards
tools/figures_ch1011.py  four notes became wrapped paragraphs, one box measured after
                             its sentence, and the pardon column ran on a cursor
tools/figures_all.py     four single-line notes wrapped, and _strike() can set a
                             correction as a sentence under the strike
tools/figcheck.py        the legibility rule reads the printed size (D-36)
```

Each rewrite was rebuilt and re-read on the proof sheet before the next one, one
page at a time, so the trend was: 40 figures under the floor, then 25, then 22,
then 15, then 14, then 11, then 0.

## 2. The gates, unpiped, with their exit codes

```
python3 tools/build_book.py --check                EXIT=0
python3 tools/build_polity.py --check              EXIT=0
python3 tools/check_all.py                         EXIT=0
python3 tools/nodash.py                            EXIT=0
python3 tools/register_check.py --strict           EXIT=0   37 pages, mean 1.1, 0 above 3.0
python3 tools/check_render.py                      EXIT=0   392 figures, 12,020 runs, 0 below 11.00, 0 unmeasured
python3 tools/check_copy.py                        EXIT=0   32 files, 0 lines about the page
python3 tools/station_words.py                     EXIT=0
python3 tools/check_plate_context.py --strict      EXIT=0   226 undeclared, 0 this round must answer for
python3 tools/figcheck.py --strict                 EXIT=1   793 figures, 124 fail, 669 pass
python3 tools/check_chapter.py --strict            EXIT=1   30 chapters, 22 pass, 8 fail (unchanged at 269dedf)
python3 tools/coverage_audit.py --gaps --strict    EXIT=1   14 PARTIAL, 17 ABSENT of 36 rows (wave 3)
python3 tools/check_parity.py                      does not exist in the tree (wave 5)
```

`check_chapter --strict` and `coverage_audit --gaps` were measured at 269dedf in a
stashed tree and read the same eight and the same thirty one rows, so neither is a
regression of this pass: the first is the chapter contract for pages that are not
yet built, the second is section 5's authoring work.

## 3. Words, and dashes

```
figure words against 269dedf, all 32 built pages       lost 0, gained 0
page words against 269dedf, all 32 built pages         lost 0, gained 0
python3 tools/nodash.py                                EXIT=0, every served surface clean
em and en dashes in this diff                          none
```

## 4. The structural gate, measured and not bought

```
python3 tools/figcheck.py --strict     EXIT=1   793 figures, 124 fail, 669 pass
```

Two readings were taken and one was withdrawn.

Taken: the legibility rule now reads the size as it prints, so a facsimile drawn
at 10.4 and printed at 11.02 through one wrapping `scale(k)` group is legible
(D-36). Taken: the structural rule accepts an axis, and a ruled grid of three
vertical and three horizontal rules is two axes (D-40). Between them the gate
moves from 134 failures to 124, and eight allowance lines in
`tools/figure_allow.tsv` became stale and were retired, which is the rule for that
file: a line that no longer matches a problem must be deleted.

Withdrawn: declaring the ladder, timeline and bars layouts plates at their wide
thresholds takes the gate to 102 failures, and it also takes `build_book --check`
and `check_plate_context --strict` from 0 to 1, because a drawing that calls
itself a plate must declare its slots and entries, and thirty two of them declare
nothing. Six gate counts are not worth thirty two undeclared plate declarations
made by an implementor, so the labels were put back. It is D-39, and it is the
planner's call.

What is left is 124 failures over 148 reasons, all counted from the tool's own
output: 72 drawings report no arrow or axis, 66 report more text nodes than the
ceiling allows at the standard canvas, and 2 want an aria-label that states the
relation. The first of those is figure content and is not done here; the second is
the open question in D-26 and D-39.
