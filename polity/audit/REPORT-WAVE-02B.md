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
python3 tools/figcheck.py --strict                 EXIT=1   793 figures, 130 fail, 663 pass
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

## 4. What this pass did not do

`figcheck --strict` is still red at 130 of 793, and none of the reasons is the
floor any more. Counted from the tool's own output, those 130 carry 148 reasons:
80 drawings report no arrow or axis, 66 report more text nodes than the ceiling
allows at the standard canvas, and 2 report an aria-label that does not state the
relation. Those are figure work, not text work: an arrow has to state a
relation the drawing actually has, and a node ceiling has to be answered either by
splitting the drawing or by declaring it the plate it is. Neither is done here, and
neither is claimed.
