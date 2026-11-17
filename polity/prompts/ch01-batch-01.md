# Batch dispatch 01: the turn that clears the two backlogs

The editor's question: what do we tell the implementor so that the next turn does as much
as one turn can do? The answer begins with arithmetic, because "all the things" and "one
turn" are not the same size.

## 1. What one turn can and cannot do

| Item | Size | One turn? |
|---|---|---|
| The one-third label in 3.10 | 2 edits | yes |
| Duplicate `.byhand` stylesheet | 1 edit | yes |
| `byhand_check` as a gate, `numbers_agree.py` | 2 small tools | yes |
| Sentences over 45 words | 44 blocks | yes, with care |
| Cells holding a clause chain | 126, of which **64 are semicolon chains** | the 64, yes; the rest is a second turn |
| BY HAND blocks | 36 left | **no**. Twelve is a good turn, eighteen is a great one |
| Panel spreads | 45 | no. Nine rounds of judgement |
| Open facts | 92 | no. Each needs a source |

So the turn is not "everything". It is: **two backlogs cleared, twelve to eighteen blocks
added, two instruments written.** That is the maximum honest payload, and at the end of
it the chapter's worst reader-facing numbers move for the first time in a way the editor
can feel.

## 2. The queue, in order, with the acceptance for each step

The order is deliberate. The cheap edits come first so the turn banks progress early, the
tools come second so the rest of the turn is verified as it goes, and the judgement work
is split into two halves so that a turn which runs out of time still ends with blocks
built rather than half-built.

### Step 1. The one-third label. Two edits.

In 3.10 the plate says "30 Muslim out of 104 elected, which is where the Lucknow Pact's
one third went", and the seat table says "41 of 125 Indian elected seats are Muslim, the
Pact's one-third". Thirty of 104 is 28.8 per cent, forty one of 125 is 32.8 per cent.
The Pact's one third is honoured at the centre at just under a third and in the provinces
at just over. Repair: name the base in both places and stop calling either one exactly a
third. The figures are right; only the label is wrong.

**Accept:** both places name their base, and neither says "one third" without a range or a
qualifier.

### Step 2. One stylesheet. One edit.

`.byhand` now exists in `assets/notes.css` and in the book's own CSS. Keep the rule in
`notes.css` and have the book build import it, or generate both from one file. Two copies
of a style is how the plate transcripts drifted in chapter 01.

**Accept:** the stylesheet text exists once in the repository, and both surfaces still
render the panel, the dashed card and the marks column.

### Step 3. Two instruments.

**3a. Wire the block check into the gate.** `tools/byhand_check.py` passes seven of seven
and nobody runs it unless they remember. Add it to `tools/check_polity.py` so a round
cannot report green while a block is malformed.

**3b. Write `tools/numbers_agree.py`.** It pulls every number with its unit or label from
a station and flags the cases where the same label carries different numbers in the same
station. This exists because the seat arithmetic lived in a card, a table and an MCQ, and
only a human noticed. Output a CSV at `polity/work/01/32-numbers.csv` with the station,
the label, the value, the file and the line.

**Accept:** `check_polity.py` exits non-zero when a block is broken, and the numbers tool
runs across all three parts without crashing and prints its findings.

### Step 4. Blocks 8 to 13. Six BY HAND blocks.

Continue the queue from the completion plan: the long statutes and the arithmetic
stations, in exam order, six of them. Each is a sketch from the bank of 12, a card of six
bullets under sixty words, and a skeleton whose marks total the question.

**Accept:** `byhand_check` reports 13 of 43 with all three rules holding.

### Step 5. The 44. Split every sentence over 45 words.

The scan names the block; the fix is to split, never to cut a fact. A sentence of 55 words
usually holds two facts and two dates, and becomes two or three sentences.

**Accept:** SENT45 zero on scan v2, LONG under 20, and no fact lost: for each split,
the count of numbers and proper names in the block before equals the count after.

### Step 6. The 64 semicolon cells.

Take only the cells flagged for two or more semicolons. Each becomes either two rows, or
a sentence rail of twelve-word items. Count the clauses before and the rows after: equal,
or the cell does not pass.

**Accept:** CELLPROSE under 60, zero cells with two or more semicolons.

### Step 7. Blocks 14 to 19. Six more.

**Accept:** `byhand_check` reports 19 of 43.

### Step 8. Report.

The four gate numbers, the scan breakdown read from the CSV and not counted by hand, the
block count, and a one-line statement of what was attempted and not finished.

## 3. The commands, in the order they are run

```
python3 tools/nodash.py
python3 tools/check_polity.py
python3 tools/byhand_check.py
python3 polity/audit/prototypes/clarity_scan.py .
python3 polity/audit/prototypes/missed_facts.py
python3 tools/numbers_agree.py
```

## 4. The stop rule

Stop at the end of any step, report, and do not begin the next one if the current one is
not green. A turn that ends with steps 1 to 4 finished is worth more than a turn that
tries eight and reports six. If a step fails twice, leave it, write one line in the report
saying which rule failed, and move on: the audit will pick it up.

## 5. What not to do in this turn

No panel spreads, no new research, no renumbering, no touching the seven finished
stations' blocks, no rewriting a sourced sentence that is already inside the ceiling.
Every one of those is a different turn, and mixing them is how the last two rounds ended
with numbers that nobody could compare.
