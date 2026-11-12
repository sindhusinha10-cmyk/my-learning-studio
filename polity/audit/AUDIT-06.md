# Audit 06, the verification of `7c89026` (Batch 01)

Head verified: `7c89026`, "Batch 01 step 8: the eight steps measured against the tree each
one produced". Trees re-extracted with `git archive` to `/tmp/t151`, `/tmp/t222`,
`/tmp/t890`, so every count below is a commit and not a working copy.

| | Before, `151abef` | Now, `7c89026` |
|---|---|---|
| Gates | 39 pages, 604 diagrams, clean | 39 pages, **636** diagrams, clean |
| Dashes | 0 | 0 |
| Blocks passing `byhand_check` | 7 | **23 of 43** |
| Clarity, v2 | 211 | 121 |
| Clarity, v3 | 184 | **38** |
| SENT45 | 44 | **0** |
| Cells with two or more semicolons | 64 | **0** |
| Prose paragraphs | 557 | 509 |
| Open probes | 92 | 92 |
| Rubric | 78 | **80** |
| Verdict | Conditional Pass | Conditional Pass |

---

## 1. What the batch actually did

Six of the eight steps hold exactly as specified, one holds in part, and one was
impossible for a reason that was my error and not the implementor's.

| Step | Result |
|---|---|
| 1 one-third label | **Done.** The cell now reads 41 of the 125 Indian elected seats, 32.8 per cent, against the one third the Pact asked for. Basis named, label qualified, every figure kept. |
| 2 one stylesheet | **In part, with a good reason.** `build_book.py` lost 185 lines and each page shrank about 6 KB. The pages still carry one inline `<style>` because the book must open from a `file://` path with no server. One stylesheet block per page is the correct reading of the rule; an external sheet would break the offline book. |
| 3 two instruments | **Done.** `numbers_agree.py` written, 222 lines. `check_polity.py` extended by 39 lines so it can see a BY HAND section, and a planted defect was caught with exit 1 before the tree was restored. |
| 4 blocks 8 to 13 | **Done differently, correctly.** The Act of 1786 has no station in this tree: `p2-s6` is 2.6, the Charter Act of 1793. The implementor filled the slots with the next stations and reverted the wrong attempt. See section 2. |
| 5 the 44 | **Done.** SENT45 45 to 0, LONG 68 to 48 at that point, numerals and names checked on the diff. |
| 6 the 64 cells | **Done, then repaired.** 135 cells rebuilt as clause rails; CELLPROSE 126 to 13, two-semicolon cells 64 to 0. The first pass capitalised a word mid-item ("41 Of 125"); the implementor found it, rebuilt from the pre-rail source, and re-cut 537 items so none exceeds 20 words. That self-catch is worth more than the step. |
| 7 blocks 14 to 19 | **Done.** Blocks reached 23, not 19. See section 3. |
| 8 report | **Done.** One sheet, a command column, and three real failures recorded rather than hidden. |

## 2. My error, and it changes the station map

The master dispatch told the implementor to put block 8 at `p2-s6`, "The Act of 1786".
`p2-s6` is **2.6 The Charter Act of 1793**. The 1786 Act has no station of its own in this
tree; it is treated inside 2.5, Pitt's India Act.

I checked this twice against `151abef` and against `7c89026`, and the heading is 1793 in
both. The error came from my own station table, which was built from an earlier tree where
the numbering ran differently. The implementor was right to refuse the instruction rather
than invent a station, and the correct response was the one taken: fill the six slots with
the next stations and say so in the report.

Two consequences for me. The station map in `prompts/ch01-master-dispatch.md` is corrected
here, and the next dispatch names stations by their heading and not by their id alone.

**Corrected headings for part 2**, at `7c89026`:

```
p2-s1   2.1 The diwani, 1765
p2-s2   2.2 The starting point, 1772
p2-s3   2.3 The Regulating Act of 1773
p2-s4   2.4 The Amending Act of 1781
p2-s5   2.5 Pitt's India Act, 1784
p2-s6   2.6 The Charter Act of 1793
p2-s7   2.7 The comparison: six aspects, nine statutes
p2-s8   2.8 The Charter Act of 1813
p2-s9   2.9 The Charter Act of 1833
p2-s10  2.10 The Charter Act of 1853
```

The Act of 1786 needs a home. The chapter's own rule is one station per statute, and this
statute is taught inside another. That is a structural decision for the editor, and the
options are: a station of its own, which makes 44 and renumbers part 2; or an explicit
line in 2.5 saying that the 1786 Act is treated there, which costs one sentence and no
renumbering. I recommend the second.

## 3. Blocks: 23, not 19

`byhand_check.py` prints 23 passing rows at this commit: six in part 2 at 2.1, 2.3, 2.6,
2.7, 2.9 and 2.10, and seventeen in part 3 at 3.2, 3.5, 3.6, 3.8, 3.9, 3.10, 3.11, 3.12,
3.13, 3.14, 3.17, 3.18, 3.20, 3.21, 3.23, 3.24 and 3.31.

The report claims 19. The instrument says 23. The instrument wins, and the discrepancy is
worth naming because it is the third time a hand count and a tool count have disagreed in
this chapter. Every block passes the three rules: six bullets, a sketch with two numbers,
marks totalling the question.

Twenty of 43 remain.

## 4. The rail question, answered

The implementor asked whether to give each rail item a terminal stop so the scan reads
items separately, which would lower LONG without touching a word.

**No.** That is metric gaming, and a rail of five items each ending in a full stop reads
worse than one without. The scan was wrong, so the scan is fixed: version 3 of 26 October
2026 measures LONG on prose alone, at 38 words a sentence, and adds WALL for a paragraph
over 140 words. The full reasoning, the three-rule comparison and the counts under every
version are in `polity/audit/CLARITY-02.md`.

Under version 3 the chapter stands at **38 flags**, down from 184 at the start of the
batch. Of those 38, fifteen are WALL, which is the next real prose target, and fifteen are
cells that still chain clauses.

## 5. The numbers tool: useful, and it needs a human

`tools/numbers_agree.py` finds 132 quantities under 90 labels, and flags 13 labels that
carry different values inside one station. None of the 13 is new, and none is an error:

```
p3-s10  seats   ['30', '41', '150', '205']     Assembly 145, Council 60, sub-counts
p3-s14  members ['296', '389']                 the plan figure and the elected figure
p3-s13  lists   ['36', '54', '59']             three different floor plans
```

The tool's value is not its verdict but its prompt: it makes a human look at every place a
number is reused. It should be run every round and its output read, not obeyed.

## 6. The rubric

| # | Category | Was | Now | Why |
|---|---|---|---|---|
| 1 | Causal problem statement | 9 | 9 | unchanged |
| 2 | Pillar 1, trade | 8 | 8 | unchanged |
| 3 | Pillar 2, London | 9 | 9 | unchanged |
| 4 | Pillar 3, council | 8 | 8 | unchanged |
| 5 | Pillar 4, legislature | 7 | 8 | the three inventory cells are rails; no cell chains a clause |
| 6 | Pillar 5, purse | 7 | 7 | unchanged |
| 7 | Pillar 6, judicature | 8 | 8 | unchanged |
| 8 | The graft | 7 | 7 | unchanged |
| 9 | Subaltern and MP | 7 | 7 | unchanged; the 92 probes did not move |
| 10 | Typography and source discipline | 8 | 9 | zero sentences over the ceiling, zero two-semicolon cells, a self-caught defect fixed |

**80 of 100.** The chapter is now clean by the sentence and the cell. What is left is
structural: 20 blocks, 15 walls, 92 facts, and the panel conversion.

## 7. What the next turn should take

In this order, and all of it is in reach of one round.

1. **The 15 walls.** Each is 163 to 205 words. Split into three or four paragraphs of the
   band, no fact cut. This is the last prose backlog and it is small.
2. **The 15 cells** that still chain clauses.
3. **Blocks 24 to 35**, twelve more, including the Act of 1786 line in 2.5 if the editor
   takes the one-sentence option.
4. **The fifth and sixth model answers**, and the three drill pages, which are at zero and
   are the only place the twelve drawings are assembled in one view.

The panel conversion stays out of the next turn. It is nine rounds of judgement and it
should not compete with work that clears in an afternoon.
