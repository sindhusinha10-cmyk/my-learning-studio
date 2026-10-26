> Superseded in one respect, 27 October 2026: do not merge the auditor branch. Read files
> from it with the fetch and checkout in `polity/prompts/sync-protocol.md`. Everything else in
> this file stands.

# Round 3 for chapter 01: merge, light round, and the conversion pilot

One prompt, in order, with the reason for each step. Rounds 1 and 2 are verified at
`22ed03f`: 39 pages, 736 diagrams, zero dashes, 35 of 43 BY HAND blocks, six model
answers, three drill pages. The prose is nearly clean and the structure has not started.

The order below is not negotiable, and the first step is not writing.

---

## Step 0. Merge, before anything else

Four documents on the audit branch are not in your tree, and one of them changes the
number you report.

```
git fetch origin
git merge origin/arena/edcf8c4f-mp
git diff --stat HEAD~1
python3 polity/audit/prototypes/clarity_scan.py .
```

What arrives: `polity/audit/AUDIT-07.md`, `polity/audit/CLARITY-02.md`, the scan at
version 3.1, `polity/prompts/ch01-master-dispatch.md`, and
`polity/audit/prototypes/page-1919.svg`.

The `git diff --stat` must touch only `polity/audit/`, `polity/prompts/` and
`polity/work/`. If it touches a chapter HTML or a file in `tools/`, stop and say so: that
is a bad merge and it has already happened once.

**Why this is step 0.** Your report says 11 clarity flags. Your committed CSV at
`22ed03f` says 121 rows. Your in-tree scanner, run on your own tree, says 129. One number
was produced by a scanner that is not in the repository, because the merge that carries
version 3 never happened. After the merge all three agree, and the count is 3.

## Step 1. Regenerate the CSV at your own head, and commit it

```
python3 polity/audit/prototypes/clarity_scan.py .
```

Commit `polity/work/01/31-clarity-scan.csv` in the same commit as your change. A stale CSV
is worse than no CSV, because it makes a good round look like a bad one.

The audit branch now writes its scans under a dated name,
`polity/work/01/31-clarity-scan-at-<commit>.csv`, so the same file is not written by two
branches and the merges stop colliding.

**Accept:** the CSV row count equals the flag count you report, and both equal what the
command prints.

## Step 2. The three metaphors. Three edits.

Version 3.1 leaves exactly three flags in the whole chapter, and all three are the figures
of speech the editor named on day one.

| Where | Text | Repair |
|---|---|---|
| p2-s6 | "The last item on row 6 is the one with the longest shadow." | say what the item did, in a clause: licensed country trade reopened the door the Act had closed |
| p2-s1 | "The invisible fourth stream" | "private trade and presents, which no account records" |
| p2-s1 | "reduced itself to a handful of mud and salt" | "ended in a question about a handful of salt" or plainer: "became a question about salt" |

No fact leaves with the figure. If a repair would drop a number, it is the wrong repair.

**Accept:** the scan prints 0 flags.

## Step 3. The drill pages, reshaped

Three drill pages currently print all twelve drawings each, which is 36 figure instances
and the longest section in the book. Reshape:

| Page | Prints | Count |
|---|---|---|
| Drill, part 1 | the four drawings that part owns, in sequence | 4 |
| Drill, part 2 | the five that part owns | 5 |
| Drill, part 3 | all twelve, with the timing beside each | 12 |
| Everywhere else | the remaining drawings as named recipes, one line each, with the station reference | 0 |

**Accept:** 21 figure instances in total, the twelve-in-one-view requirement met once, and
no drill page longer than a normal station.

## Step 4. The eight remaining BY HAND blocks

Thirty five of forty three exist. The eight are named in your round 2 sheet. Same three
artifacts, same rules: a sketch from the bank of 12 or a new one drawn and looked at, four
to eight words of label, exactly two numbers; a card of six bullets under sixty words; a
skeleton whose marks total the question.

**Accept:** `byhand_check.py` reports 43 of 43, all three rules holding.

## Step 5. The conversion pilot. Three stations, not five.

This is the last large piece of the chapter, and the pilot decides how the other forty two
go. Do these three, in this order:

1. **3.13, the Act of 1935.** The three lists, the 1935 federal scheme, the 1935 to 1950
   graft.
2. **2.3, the Regulating Act of 1773.** The council of four, the Supreme Court of 1774,
   the override clause.
3. **3.23, the Flag Satyagraha.** A movement station, so the pilot covers both a statute
   and a movement.

**The models, and read them as drawings not as prose.** `page-revenue-1772.svg` is the easy
case: 478 words to 848, four streams, one fork. `page-1919.svg` is the real case: 2,614
words to 848, ten panels, and it carries the ledger, the fork, the ruler, the matrix, the
glossary, the answer box, the trap list and the note card on one page.

**The grammar, from `polity/prompts/ch01-page-system.md`:**

- Page 1240 by 1754, margin 36, twelve columns of 88 with a gutter of 10. A panel spans 3,
  4, 6 or 12 columns.
- Eight panel types only: flow, fork, matrix, ladder, ruler, ledger, section cut, tile. A
  panel may combine two and never three.
- Budgets, refused by the builder: panel title 6 words, box label 5, cell 12, arrow label
  3, gutter note 15, sentence rail 20, answer box 120 total.
- One glossary and one answer box per **section**, not per page.
- Every technical term appears twice: in the panel, and in the glossary with a bracket
  gloss of twelve words or fewer.
- Every station's page ends with the note card of six bullets, so the handwriting layer is
  visible beside the panels.

**The method, and this is the part that stops fact loss:**

1. Write the fact list first, from the old station, one line per fact, with its number.
2. Draw the panels.
3. Tick every fact off against the list.
4. Report: words before, words after, facts before, facts after, panels by type.

**Accept per station:** facts out equal facts in, no sentence on the page over 20 words
outside the rail, every cell at 12 words or fewer, no new clarity flag, and the page reads
in a Z without its caption.

## Step 6. Report

One table, as before, with the command, and one line per step saying what failed. The four
gate numbers, the scan total **read from the CSV**, blocks, drill instances, panels, and
the three conversion facts rows.

---

## What not to do this round

No work on the 90 open facts. A researcher is verifying the five risky Madhya Pradesh rows
and will send a sheet with sources; adding a fact without that sheet is how a wrong date
gets into a book. No renumbering. No new parts. No touching the 35 finished blocks.

## The stop rule

Finish a step, report, stop if it is not green. If step 5's first station takes the whole
turn, that is a good turn: one station converted properly is worth more than three half
converted, because the pilot is the template for forty two more.
