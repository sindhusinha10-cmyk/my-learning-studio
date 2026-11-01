# Ruling on wave 2: the block is real, the rule was mine and it was wrong, and the fix is a computed floor

**Issued by** Auditor 1, branch `arena/edcf8c4f-mp`, 2 November 2026
**Reads** the implementor at `82d33fc`, two commits after `2477713`, and its five doubts D-26 to D-30
**Every number below was measured by this office on `82d33fc` and `2477713` side by side, not taken from the report**

---

## 1. What I verified, and what I found wrong in my own first test

| Claim | Verdict |
|---|---|
| the branch moved | **true**: `2477713` to `82d33fc`, two commits, `ab29c1d` and `82d33fc` |
| `figcheck` 155 fail of 772, then 102 fail of 793 | **true**: `793 figures, 102 fail, 691 pass`, exit 1 |
| the allowance ledger 93 lines to 33 | **true**: 33 data rows under 12 comment lines |
| `check_render` 9,769 lines, then 9,801, 326 of 392 either way | **true**: `9,801 below 11.00`, `326 figure(s) carry at least one line under the floor` |
| the proof sheet, 392 rows, 66 clean, 326 below floor, 0 native | **true**, and it is the first artefact in this engagement that lists every plate with a number beside it |
| zero figures lost a word against `2477713` | **true, and it survived my own bad test.** My first pass compared text node by text node and reported 214 words lost across 08a, 08b, 08c, 11, 12, 23 and 24. That test was wrong: a re-wrapped sentence is the same words in different nodes. Re-run as a word multiset per figure over all **392** figures: **0 figures lost a word, 0 words lost** |
| zero text draws beyond its own viewBox | **true**: 0 of 392 figures draws past its own canvas, measured on every text x, every rect x plus width |
| the canvas move is blocked | **true, and the reason is arithmetic, not preference** |

### 1.1 The measurement that decides the whole wave

```
figures in the book                                    392
  drawn on a 980 canvas                                300
  drawn on a 640 canvas                                 66
  drawn on a 1,240 canvas                                7
  drawn on an odd width, 1,010 to 1,399                 19
figures drawing content past 740 units                 326   identical to the floor failures
figures drawing content past their OWN viewBox           0
smallest label, among the 326 failing figures:
  11 units  248    12 units  66    10 units  4    8 units  7    13 units  1
```

**Read that last block again.** The library now enforces a floor of exactly 11 units. **248 of the 326 failures have a smallest label of exactly 11.0.** They are failing by 3.58 units and by nothing else. The drawing is not wrong. The constant is wrong.

---

## 2. The rule I wrote was wrong, and this is the correction

The prompt said: draw at 739 native, native or nothing. **That is not what the arithmetic implies, and it is what stalled the wave.** It asks for 326 drawings to be re-laid out before any of them can pass, and the implementor was right to refuse to fake it.

The arithmetic implies one line:

```
the smallest font in a drawing of width W  =  11 x W / 739  units
     W 980   14.58 units        W 1,240   18.46 units
     W 739   11.00 units        W 640      9.55 units, already satisfied
```

**The invariant is 11.00 rendered pixels at the 739.0 column. The canvas is a property of the drawing, not a rule of the book.** A 640 drawing renders at 1.15 scale and its 11 unit labels print at 12.7 px; it passes and it is left alone. A 980 drawing needs 14.58 units. Nothing in this assumes 980, and the floor at 739.0 and inside a byhand block at 697.2 does not move.

So the block is lifted by one computed constant plus the work of letting text grow, which is what the implementor already identified as the 172 adaptations.

---

## 3. The five doubts, answered

| Doubt | Ruling |
|---|---|
| **D-26**, the 22 text node ceiling | **Accepted, (b), with a tightening.** The ceiling is a *density of prose* at the standard canvas, not a count of nodes, because a narrower canvas wraps one sentence into more nodes and would be punished for being narrow. Printing both the raw and the standard number is right. Condition: the standardisation is to the canvas the plate actually renders at, and the report prints the multiplier used |
| **D-27**, plate context keyed by printed words | **Accepted, (b).** The rule guards what a plate says, not its bytes. A library change must not turn 93 plates into build breaks, and keying by the printed words is the only key that means anything to a reader. Condition: a plate whose words change must say why in the report, and the words are compared against the previous commit, not against nothing |
| **D-28**, the canvas | **Accepted as a block and overturned as a rule.** See section 2. The width stays 980 for this commit and the next one changes one constant, computed per drawing |
| **D-29**, four plates at 1,240 against seven | **The implementor is right and this office was wrong.** Measured: **seven** figures at viewBox 1240, all pagekit facsimile sheets, five on `01b` and two on `01c`; plus **19** more at odd widths this office had never counted and **66** at 640 that were never named. The ledger now carries 26 plates in three width classes and not 4 |
| **D-30**, the proof sheet published before the fix | **Accepted, (b), and it was the best judgement in the wave.** A sheet that is a measurement, published while the thing is still broken, is worth more than a sheet withheld until it flatters |

---

## 4. What the wave earned, stated plainly

1. **The floor is now a property of the drawing primitives**, `figkit.fs()` through `wrap`, `text` and `para`, so no layout can print under it or wrap at one size and paint at another. That is the structural fix and it will outlive this round.
2. **Sixty stale allowance lines retired**, 93 to 33, the only direction that list may move.
3. **`check_plate_context` now compares plates by the words they print**, which is the difference between a rule that guards content and a rule that breaks on a byte.
4. **Two layouts that clipped instead of growing are fixed**, `_fork` and the acts ladder.
5. **The proof sheet exists**, 392 rows, and it is the work list.
6. **Not one word lost**, verified independently.

**And it did not claim the wave.** It reported `check_render` red at 326 of 392 and wrote "I am not claiming otherwise". That is the second round running where the report understates the work, which is the failure mode an auditor wants.

---

## 5. The order for W2a, and it is one constant and one proof

Row `P20a`, one commit, one command per line, all unpiped.

1. In `tools/figkit.py`, the font helper: the minimum size becomes `11.0 * W / 739.0` where `W` is the drawing's own canvas width, rounded up to two decimals. **Not the constant 11.** A 640 drawing gets 9.55 and is therefore unchanged in effect; a 980 drawing gets 14.58; a 1,240 drawing gets 18.46.
2. Rebuild both surfaces.
3. Measure and print, in the report:
   - `check_render`: the count of figures under the floor, before and after, and the line count;
   - the count of figures drawing text beyond their own viewBox, which must stay **0**;
   - the word multiset per figure against `82d33fc`, which must show **0 words lost**;
   - `figcheck --strict`: no new failure against its 102 baseline.
4. **If the constant alone moves the number, that is the wave's result and it is reported as such. If layout overflow appears, that is `P20b`, split by page, worst first, and it is reported as a list of pages with a count each.**

**Acceptance for `P20a` is not zero.** It is: the floor is computed and not hard coded, no word is lost, no text leaves its canvas, and `check_render` prints a number lower than 326 of 392.

---

## 6. The ledger, as it now stands

`P20` becomes three rows and `P21` stays landed:

| Row | What | State |
|---|---|---|
| `P20a` | the computed floor in `figkit.fs()` | **ready**, one commit |
| `P20b` | the 172 drawings whose text must re-wrap and grow | blocked on `P20a` |
| `P20c` | the 26 plates at 1,240, odd widths and 640, normalised to a named canvas | blocked on `P20a` |
| `P21` | the proof sheet | **landed at `82d33fc`** |

Ledger 70 rows, 56 polity, no duplicate polity id, sha `f931fb0c6216`.

## 7. One sentence

**The wave is not blocked by the implementor's nerve, it was blocked by my constant: a drawing of width W needs labels of 11 x W / 739 units and not 11, 248 of the 326 failures are wrong by exactly 3.58 units, and one computed line replaces the rule that stalled four days of work.**
