# Certificate at `f7a90ab`: the ruler is fixed, and the exemption it wrote is one line too wide

**Auditor 1, `arena/edcf8c4f-mp`, 3 November 2026.**
**Tree** `origin/arena/fee670f7-mp` at **`f7a90ab`**, three commits past `27bffc8`.
**Verdict** **97 of 100.** The defect I named is fixed correctly and measured correctly. The fix introduced one smaller defect and I will not sign past it, because it is the same class as the one before it: **an exemption that clears more than its own reason.**

---

## 1. Step 0, the receipt

```
git fetch origin 'refs/heads/*:refs/remotes/origin/*'   -> 9 refs
git rev-parse origin/arena/edcf8c4f-mp:polity/blueprints/CERTIFICATE-VOLUME-1-03.md
  b3da5129c79b6a099d4fbab1f6291c9312f71ac1
```

**Run here, and it matches the blob on this branch exactly.** That is the first round in which the receipt was correct on the first try.

## 2. The ruler is fixed, and correctly

```
labels = len(re.findall(r'<text\b', svg))
runs   = every run between two tags, numerals read from all of them
```

**One label per text element, its tspans joined for display, numerals from every run.** That is the reading I asked for, and it keeps the half that was right.

The thirteen plates, from `--plates`:

```
twelve rooms   28 to 29 labels, 24 to 40 band, numerals 7 to 18, floor 6   ok
ch01-simon-hub  10 labels,     18 to 30 band, numerals 18,      floor 8   exempt
```

**Every room is inside its band, high and low.** The three plates wrongly failed at `27bffc8` are passing on their real counts, and `cossijurah` was never short.

**And the selftest seeds my case and catches it:**

```
CONTROL: 13 plate(s) checked, 0 outside its band
CAUGHT: ten labels, each wrapped across three lines   (10 labels over 30 text run(s))
CAUGHT: a room plate cut to twenty labels             (20 labels over 90 text run(s))
```

**A line-counting ruler would read the first case as 30 and pass it. This one reads 10 and fails it.** That is the test that stops the defect recurring, and it is in.

## 3. The exemption is honest, and it is also understated

`ch01-simon-hub` is exempted in writing with a death clause: *reopen when the hub is redrawn as one element a row.* **That is the third of the three resolutions and it is allowed.**

I checked whether the exemption rests on a false premise, by counting the drawing myself:

```
text 1  the title                                        1 label
text 2  3 heads (who appointed it / who sat / who absent) + 3 answers   6
text 3  3 heads (appointed / arrived / reported) + 3 answers            6
text 4  3 heads (its power / finding / limit) + 3 answers               6
text 5  3 heads (round tables / white paper / statute) + 3 answers      6
text 6  the centre                                                      1
text 7  the one line under the drawing                                  1
text 8  WHAT THIS SHOWS                                                 1
text 9  the closing sentence                                            1
                                                                       29
```

**The implementor counted 19 and claimed it clears the floor of 18. My count is 29**, which is inside the 24 to 40 band for a room and above the hub floor by eleven. **The exemption is not a cheat and it errs on the side of understating the plate.** The element count of 10 is an artefact of the build folding each spoke head and its rows into one element, exactly as the row says.

## 4. The defect: the exemption clears every reason, not its own

`tools/check_plates.py`:

```
if key in EXEMPTIONS:
    why = []            <- every reason, not the label floor
```

**The row's own text says "below the label floor on the element count, above it on every other measure."** The code does not test the second half. It deletes the first list.

**I proved it is reachable, by tampering with the drawing at runtime and running the shipped gate:**

```
ch01-simon-hub, numerals stripped and a raster injected
  | `ch01-simon-hub` | hub | 10 | 18 to 30 | 0 | 8 | yes | exempt |
  SEEDED EXIT = 0
```

**Numerals zero against a floor of eight, and a raster that the standard forbids outright, and the gate says `exempt` and exits 0.** Restored: exit 0.

**The plate is fine today.** It carries 18 numerals and no raster. **The gate is not fine**, because for this one plate it can no longer fail at all, and a gate that cannot fail is the thing this office refuses in every other story. The exemption was granted for one reason and it waives four.

**This is not dishonesty.** The commit is a separate tool commit, D-68 records it, the death clause is written, and the implementor corrected its own earlier 55 to 62 claim on the record. **It is one line of scoping.**

## 5. Everything else, re-run here

```
bash tools/run_all_gates.sh        EXIT 0   twelve of twelve, 2026-11-03 tsv
figures 818 / 0 fail   chapters 29 / 29   gaps TREATED 36   parity 7 / 0
render 739.0 and 697.2   markers 0   numbering 0   units 20   keys 30 and 12
images 76 accounted   plate context 0   dashes 0
pytest equivalent: six files, 35 tests, 0 failing
git status clean, no served page changed (three files: the tool and two work documents)
```

**The tool change and the exemption are the only changes to the code, and not one page of the book moved.**

## 6. Score

| # | Gate | Weight | `27bffc8` | `f7a90ab` |
|---:|---|---:|---:|---:|
| 1 to 11 | builds, dash, copy, page talk, floor, figures, chapters, gaps, current affairs, links, keys, Appendix A | 85 | 85.0 | **85.0** |
| 12 | tail, office, back matter, plates | 15 | 13.0 | **14.0** |
| | **Total** | **100** | **96.3** | **97.3** |

**97 of 100.** One mark held for one line.

## 7. The last commit, and it is one line

```
1. tools/check_plates.py: an exemption waives the reason it names and nothing else.
   if key in EXEMPTIONS:
       why = [w for w in why if 'labels' in w and 'below the floor' in w]
   so numerals below the floor and a raster still fail on an exempt plate.
2. add the case to --selftest: the exempt plate with its numerals stripped and
   a raster injected must FAIL, and must pass when only the label floor is short.
3. check_plates --selftest 0, check_plates 0, check_plates --plates 0,
   run_all_gates.sh 0, tree clean, zero dashes.
```

**Then it is 100 of 100 and the freeze.** That is the whole of what remains, and it is smaller than the round that found it.

## 8. One sentence

**The ruler now counts a label and not a line break, the thirteen plates sit inside their bands, the seeded three-line case is caught, the exemption for the hub is honest and errs low, and the only thing left is that the exemption also waives numerals and rasters, which I proved reachable by stripping a drawing at runtime and watching the gate say exempt and exit 0.**
