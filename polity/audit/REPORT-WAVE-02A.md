# Wave 2a report: the computed font floor, and what it does and does not reach

```
round     the master order of 2026-11-02, sections 1 to 3
baseline  82d33fc, the wave 2 push
branch    arena/fee670f7-mp
commit    e3b06e0 (the ingest), 269dedf (the floor), this commit (the ledger)
```

## 0. The tree, proved before a byte was changed

```
git fetch origin 'refs/heads/*:refs/remotes/origin/*'      EXIT=0
git checkout arena/fee670f7-mp                             EXIT=0
git reset --hard origin/arena/fee670f7-mp                  EXIT=0, HEAD 82d33fc
git status --porcelain | wc -l                             0 after four untracked files were moved to /tmp
python3 tools/check_all.py                                 EXIT=0
python3 tools/figcheck.py --strict                         EXIT=1, 102 fail of 793
```

`git rev-parse HEAD` is 82d33fc. The four untracked files were built copies of
pages left by an earlier session and were moved aside, not deleted.

## 1. The ingest, section 1 of the order

```
git fetch origin arena/fee-master                          EXIT=0, at 2ac78a7
git checkout origin/arena/fee-master -- \
    polity/prompts/FINAL-IMPLEMENTOR-MASTER-PROMPT.md \
    polity/work/IMPLEMENTATION-ACCEPTANCE-CHECKLIST.md     EXIT=0
cmp polity/prompts/FINAL-IMPLEMENTOR-MASTER-PROMPT.md /tmp/MASTER.md
                                                           identical, 15287 bytes
```

Both files carry zero em dashes and zero en dashes. The prompt is in the tree
because this round's section 1 says so, which reverses the earlier rule that it
stays on the planner branch; the doubt is D-31, and the copy is byte identical to
the `git show` read, so no second instruction set exists.

## 2. The floor, section 3 of the order

`figkit.floor_for(W)` is `round(11.0 * W / 739.0, 2)`:

| canvas | floor in units | prints at |
|---|---|---|
| 640 | 9.53 | 11.00 px and above |
| 739 | 11.00 | 11.00 px |
| 980 | 14.59 | 11.00 px |
| 1,240 | 18.46 | 11.00 px |

The floor is applied inside `wrap()`, `text()` and `para()`, so a layout cannot
print below it and cannot wrap at one size and paint at another. Height is free
and width is not, so every truncation that amputated text to make it fit is gone:
delta headings and items, cascade headings, bench verdicts, the stat cards, the
acts ladder cells, the room and bench plates, and the Article spoke plate all take
the lines their sentences need and grow downward. The cascade ceiling became a
share of the page instead of a count of lines, because the same sentence takes
more lines at larger type.

## 3. The four measurements the order asks for

```
python3 tools/build_book.py ; echo "EXIT=$?"                  EXIT=0
python3 tools/build_polity.py ; echo "EXIT=$?"                EXIT=0
python3 tools/check_render.py ; echo "EXIT=$?"                EXIT=1
python3 tools/figcheck.py --strict ; echo "EXIT=$?"           EXIT=1
python3 tools/plate_proof.py --write polity/work/PLATE-PROOF-01.tsv
                                                              EXIT=0
```

```
                              baseline 82d33fc      now
check_render below-floor lines        9,801          2,983
check_render figures under floor    326 of 392      73 of 392
figcheck failures                   102 of 793     134 of 793
words lost against the baseline        20 figures      0
figures drawing text off canvas        172             0
proof sheet, floor clean               66 of 392     319 of 392
```

Deleting a fact to fit was never done. Twenty figures were losing words to
truncation caps before this commit and none lose one now, which is the measurement
that says the growth was honest.

## 4. What is still red, named

`check_render` is not 0. The 73 figures still under the floor are on the proof
sheet, one row each, and they are two classes:

* 13 never pass through figkit. Seven are pagekit facsimiles of an A4 answer
  sheet drawn at 1,240, and six are hand written inline SVG in
  `polity/book/src` with sizes set before the floor existed.
* 60 are figkit layouts whose own arithmetic places a label past the right edge of
  a 980 canvas, so the canvas was widened to hold the word and the type in it
  renders smaller than the floor. Repairing those is per layout column arithmetic,
  which is what P20 and P21 describe, and it is not done.

`figcheck` is not 0 either, and it rose rather than fell: 102 to 134 failures,
because a drawing that carries the same sentences at 40 per cent larger type
carries more text nodes, and the ceiling is a fixed 22. Loosening a gate in the
commit that makes it fail is the defect the gate exists to catch, so the ceiling
was left alone and the rise is reported here; the reading for the next commit is
D-33.

## 5. The ledger

`polity/work/IMPLEMENTATION-ACCEPTANCE-CHECKLIST.md` is ticked where a command
exits 0 and left open where it does not: nine boxes are `[x]`, with the command
and its exit code written beside each, and sixty six are open. Register check came
out already green (37 pages, mean 1.1 per 1,000 words, 0 above 3.0), so AC 2.2 and
AC 2.3 are ticked without a prose edit being needed.

Work is not done. The completion gate in section 11 forbids saying so until every
box is ticked and all twelve gates are 0, and three of the twelve are not.

## 6. The layout repair, first pass, and the fault it caught in itself

The 73 under the floor were not one fault. Two classes were separated by reading
each drawing's own text nodes rather than by guesswork:

* the full width note lines. A long sentence handed to `figkit.text()` is one
  line, so it runs past the canvas, and `fit_canvas()` then widens the canvas to
  hold it, which lowers the rendered pixel size of every other line on that
  drawing. The repair is `figkit.notes()`, which wraps each sentence to the column
  and grows the drawing downward. 20 note lines were converted, at the left and
  centre columns of the layouts of chapters 7, 10, 11 and 23.
* the sheets and the facsimiles. `ch01-sheet-*` are `platekit` drawings whose
  floor is still the 11.0 unit floor of the 739 canvas, and the `hand-*` drawings
  never pass through either kit. Neither is repaired by wrapping a note.

```
                       at 269dedf   after the notes
check_render below-floor lines   2,983           2,569
figures under the floor             73              59
proof sheet floor clean        319/392         333/392
text runs                       11,887          11,913
words lost against 269dedf            0               0
words gained against 269dedf         0               0
```

Zero lost and zero gained is the measurement that matters: the text nodes were
re-flowed and not one word of fact moved.

### The pass that was reverted, and why

A wider version of the same substitution was tried first, and it converted 61
sites including the labels inside cards. It read better on the sheet, 54 figures
under the floor, and it was wrong. Those card labels are not sentences: a single
sentence was laid out as two or three `K.text` calls at fixed baselines inside a
card of fixed height, so wrapping one fragment on its own broke the sentence
across a card edge and left the next fragment stranded at its old baseline. The
sheet cannot see that, because both fragments are still inside the canvas and
still above the floor.

The substitution was therefore reverted for every site whose x is inside a panel
or a card, and kept only for the full width notes, where the string handed over is
a whole sentence. The card case is the next pass, and its repair is not a
substitution: the fragments have to be joined into one sentence, wrapped to the
card's own width, and the card grown to hold the lines it needs.

The card case then got its own primitive, `figkit.card()`, which takes the head and
the sentences of a card, wraps each sentence to the card's own width, and returns
the height the card needs. Two cards on chapter 7B were redrawn with it, and the
note pass was re-run against the drawings that had been left alone, with a guard
that refuses any site sitting inside a `K.rect`: 28 notes are wrapped in total, and
two cards are measured.

That is the state this report is written in: 59 figures under the floor, none of
them made worse, and the remaining work named rather than counted as done.
