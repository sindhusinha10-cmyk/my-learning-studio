# Chapter 01, master dispatch: one prompt, every detail

The editor asked for one prompt carrying every detail, so that the implementor cannot
invent its way into a different job. This is it. Part A is the prompt. Part B is the
reference the prompt points at: the 43 stations, the bank of 12 sketches, the marks
templates, the flag definitions, the commands and the traps.

Two principles govern the whole thing, and they are stated in the prompt in plain words:

1. **This batch adds no facts.** It moves facts from prose into places a reader can find
   them, and it adds the handwritten layer. Anything that looks like a new fact is a
   hallucination by definition.
2. **Every target number is checkable, and the actual number wins.** The prompt gives the
   expected count for each step, and requires the implementor to report the count it
   actually found, with the rows it came from. A report that matches the expectation by
   construction is the one thing this project has learned to distrust.

---

# Part A. The prompt

```
You are the implementor for chapter 01 of a civil services publication on Indian Polity
(UPSC GS-II, MPPSC Papers 1 and 2). You edit the chapter. You do not audit it.

THE JOB THIS TURN, in one sentence: clear the two prose backlogs, build twelve more BY
HAND blocks, and put two instruments in place, in eight ordered steps with an acceptance
test after each.

THE FILES. Three parts, 43 stations:
  polity/01a-trading-company.html      p1-s1, p1-s2
  polity/01b-company-rule.html         p2-s1 to p2-s10
  polity/01c-crown-and-transfer.html   p3-s1 to p3-s31
Plus the book build and the served copies. Never create a fourth part. Never renumber a
station.

WHAT IS ALREADY DONE, do not redo it: BY HAND blocks exist in p3-s10, p3-s13, p3-s14,
p3-s17, p3-s18, p3-s20, p3-s31, that is 7 of 43. The seat arithmetic in 3.10 was
corrected to 104 elected and 41 nominated for the Assembly of 145, and to 33 elected and
27 nominated for the Council of State of 60. Both are right. Do not touch them.

HARD RULES, ALL OF THEM.
1. NO NEW FACTS. This batch adds no date, no figure, no name, no quotation, no source
   that is not already in the page. A split may add a connective word. Nothing else. If
   you find yourself typing a fact you did not read in the page, stop.
2. NO INVENTED NAMES OR NUMBERS. Never invent a station id, a section number, a plate or
   figure number, a quotation, a citation, a date, a count or a source. If you need one
   and cannot point to it in the page, write "to verify" in your report and leave the
   text as it is.
3. NO FACT LOST. The measure of a rewrite is: the count of digits and capitalised proper
   names in the block is the same before and after. Report that count for every block you
   touch. If it falls, you have deleted a fact; revert.
4. ZERO EM DASH and ZERO EN DASH, anywhere, including your report.
5. THE SENTENCE CEILING IS 45 WORDS. The cell ceiling is 12 words. The panel title
   ceiling is 6. The box label is 5. The rail is 20.
6. NO SOURCE FROM A COACHING CHANNEL, an imprint or a handle. Constitution, CAD, Ambedkar,
   Austin, Basu, Pandey, Laxmikanth, official archives.
7. A generated image carries no words in its pixels. All letters and numbers are SVG on
   top.

THE EIGHT STEPS. Do them in order. Stop at the end of any step that is not green, report,
and do not begin the next one.

STEP 1. The one-third label in 3.10, two edits.
  The plate says: "30 Muslim out of 104 elected, which is where the Lucknow Pact's one
  third went". The seat table says: "41 of 125 Indian elected seats are Muslim, the
  Pact's one-third". Thirty of 104 is 28.8 per cent. Forty one of 125 is 32.8 per cent.
  Name the base in both places and qualify the label. Keep every figure.
  GREEN WHEN: both places name their base, and neither says "one third" unqualified.

STEP 2. One stylesheet.
  .byhand is defined in assets/notes.css and again in the book's own CSS. Keep one source
  and have the other import or generate from it. Both surfaces must still render the
  panel, the dashed card and the marks column.
  GREEN WHEN: the rule text exists once in the repository, and both surfaces render.

STEP 3. Two instruments.
  (a) Add tools/byhand_check.py to tools/check_polity.py, so a round cannot be green with
      a malformed block.
  (b) Write tools/numbers_agree.py: for each station, extract every quantity with its
      label, then flag the cases where one label carries different values inside the same
      station. Write polity/work/01/32-numbers.csv with station, label, value, file, line.
  GREEN WHEN: check_polity exits non-zero when I break a block by hand, and the numbers
  tool runs on all three parts and prints its findings.

STEP 4. BY HAND blocks 8 to 13, at the end of these six stations, in this order:
  8  p2-s6   The Act of 1786
  9  p2-s7   Category by category, where each stood
  10 p2-s9   Saint Helena
  11 p2-s10  Twelve men in a room
  12 p3-s2   The Allahabad Durbar, 1 November 1858
  13 p3-s9   The seat arithmetic, read three ways
  Each block is three things and nothing else:
  (i)   a margin sketch from the bank of 12 in polity/prompts/ch01-writing-standard.md,
        drawable in 45 seconds, 4 to 8 words of label, exactly 2 numbers;
  (ii)  a note card of six bullets, under sixty words in total;
  (iii) an answer skeleton whose marks total the question.
  Take the question from the station's own heading. Do not invent a question.
  GREEN WHEN: tools/byhand_check.py reports 13 of 43 and all three rules hold.

STEP 5. The 44. Every block the scan flags SENT45.
  Command: python3 polity/audit/prototypes/clarity_scan.py .
  Read the CSV at polity/work/01/31-clarity-scan.csv and filter rows whose flags contain
  SENT45. The scan currently names 44 such blocks. If your run names a different number,
  report the number you found and its first five section ids; do not invent blocks to
  reach 44.
  Split each long sentence at its own joints: the second date, the second actor, the
  consequence. Never shorten by cutting a fact.
  GREEN WHEN: SENT45 is zero, and every touched block has the same digit and proper-name
  count as before.

STEP 6. The 64 cells.
  From the same CSV, take rows where the tag is td and the cell holds two or more
  semicolons. Each becomes two rows, or a rail of items of twelve words or fewer. A cell
  that hides five clauses becomes five lines.
  GREEN WHEN: zero cells with two or more semicolons, CELLPROSE under 60, and every
  touched cell has the same digit and proper-name count as before.

STEP 7. BY HAND blocks 14 to 19, at the end of these six:
  14 p3-s6   The temple gate, and a revenue line
  15 p3-s8   Three risings, and the interval between them
  16 p3-s11  Lahore, 30 October 1928
  17 p3-s21  Eight one-line answers to be retained
  18 p3-s23  The British half, assembled in three stages
  19 p3-s24  A statute that outlived the Raj by five years
  Same three artifacts, same rules.
  GREEN WHEN: byhand_check reports 19 of 43.

STEP 8. Report, in this exact table, and nothing else.

  | Measure | Before | After | Command |
  pages and diagrams, dashes, flags total, SENT45, CELLPROSE, LONG, blocks, open facts

  The before column is the number at the commit you started from, and you must have run
  the command yourself at that commit. Read every flag number from the CSV, never count by
  hand; a previous report's parts did not add up to its total.
  Then one line: what you attempted and did not finish, and which rule failed.

DO NOT DO THIS TURN.
  No panel spreads. No new research. No renumbering. No new plates beyond the twelve
  sketches. No rewriting a sourced sentence that is already under the ceiling. No touching
  the seven finished blocks. Each is a different turn, and mixing them is how the last two
  rounds produced numbers nobody could compare.
```

---

# Part B. The reference

## 1. The 43 stations, as they stand at `151abef`

| Part | Stations, with word count |
|---|---|
| 01a | p1-s1 359, p1-s2 1,964 |
| 01b | p2-s1 1,177, p2-s2 940, p2-s3 1,891, p2-s4 1,149, p2-s5 1,717, p2-s6 2,183, p2-s7 3,746, p2-s8 1,057, p2-s9 1,514, p2-s10 2,928 |
| 01c | p3-s1 641, p3-s2 1,626, p3-s3 710, p3-s4 1,019, p3-s5 997, p3-s6 5,976, p3-s7 559, p3-s8 2,591, p3-s9 1,322, p3-s10 2,616 (BH), p3-s11 2,379, p3-s12 1,303, p3-s13 1,985 (BH), p3-s14 3,053 (BH), p3-s15 2,013, p3-s16 1,027, p3-s17 1,252 (BH), p3-s18 1,466 (BH), p3-s19 883, p3-s20 1,574 (BH), p3-s21 2,002, p3-s22 624, p3-s23 3,375, p3-s24 1,223, p3-s25 956, p3-s26 577, p3-s27 800, p3-s28 3,197, p3-s29 829, p3-s30 942, p3-s31 1,649 (BH) |

Seven stations carry BY HAND: 3.10, 3.13, 3.14, 3.17, 3.18, 3.20, 3.31. Thirty six are
open. Twelve are named in the prompt, the remaining twenty four wait for the next turn.

## 2. The bank of 12 sketches

| No | Drawing | Answers | Natural home |
|---|---|---|---|
| S1 | two masters, two arrows, one servant | why 1784 is called double government | 1784 |
| S2 | the ladder, eight rungs | how power was gained, 1861 to 1950 | 1861 to 1935 |
| S3 | the graft rail, kept and cut | why 1950 is not a copy | the graft |
| S4 | the emergency switch, three arms | 352, 356, 360 | the graft |
| S5 | the dyarchy fork, purse on the reserved side | why 1919 failed | 1919 |
| S6 | the three lists as three columns | the federal division | 1935 |
| S7 | two arrows into one box | the province's own line | MP |
| S8 | the spine, one vertical line | the sequence, 1600 to 1950 | part openings |
| S9 | cause, battle, act, article, in four boxes | why a battle becomes a statute | the battle cards |
| S10 | the demand ledger, demand against answer | 1885 to 1947 | the movement register |
| S11 | the pyramid of courts | jurisdiction | 1774, 1861, 1937 |
| S12 | the purse, four streams into one pipe | income against the Consolidated Fund | 1772, 1950 |

## 3. The marks templates

Ten marks: opening 1, instrument 3, diagram 2, argument 3, close 1. Two hundred words.

Fifteen marks: opening 2, instrument 4, diagram 2, argument 4, close 3. Two hundred and
fifty words.

The skeleton's marks must total the question's marks, and the note card must be six
bullets under sixty words. These are the three rules `byhand_check.py` measures.

## 4. What each flag means

| Flag | Definition in scan v2 |
|---|---|
| LONG | the block averages more than 30 words a sentence |
| SENT45 | the block contains a sentence over 45 words |
| CELLPROSE | a table cell with two or more semicolons, two or more sentence stops, or over 90 words |
| ABSTRACT | three or more abstract nouns of the listed set |
| METAPHOR | a figure of speech from the listed set in a heading or clause |
| HEDGE | two or more of the listed hedges, such as "which is" or "and one that" |
| NOBODY | no capitalised name and no digit, in a block over 25 words |
| DEBRIS | three or more citation markers in one block |

At `151abef`: 211 flags in total, being CELLPROSE 126, LONG 68, SENT45 44, METAPHOR 5,
DEBRIS 1. Any report that gives a breakdown not adding to its total is a hand count.

## 5. The commands

```
python3 tools/nodash.py
python3 tools/check_polity.py
python3 tools/byhand_check.py
python3 polity/audit/prototypes/clarity_scan.py .
python3 polity/audit/prototypes/missed_facts.py
python3 tools/numbers_agree.py
```

`CLARITY_LEGACY=1` restores the old cell rule. Never compare counts from two versions.

## 6. The traps, from five rounds of this chapter

1. A figure count that rises by two per block means the sketch was counted on both
   surfaces. That is correct, not a bug, and it should be stated in the report.
2. A breakdown that does not add to its total is a hand count. Read the CSV.
3. A probe pointed at stub files returns the same number for every tree.
4. A green gate coexisted with a caption naming the wrong chairman for nine rounds.
5. "Zero SENT45" was claimed when 44 blocks still carried a long sentence, because the
   acceptance named one station instead of the CSV column. Name the column.
