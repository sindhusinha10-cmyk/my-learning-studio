# Chapter 01, round 3: three metaphors, the drill reshape, the last eight blocks

Scan is version 3.1, taken unchanged from `c499800` on the auditor's branch; `polity/audit/`
is not edited in this branch. The tree begins at `22ed03f`. Nothing else was touched: no panel
conversion, no research, no new station.

| Measure | Before | After | Command |
|---|---|---|---|
| Flags, v3.1, from the CSV | 3 (METAPHOR 3) | **0** | `python3 polity/audit/prototypes/clarity_scan.py .` |
| WALL · CELLPROSE · SENT45 · NOBODY | 0 · 0 · 0 · 0 | 0 · 0 · 0 · 0 | same CSV |
| BY HAND blocks | 35 of 43 | **43 of 43** | `python3 tools/byhand_check.py` |
| Drill figure instances | 36 | **21** (4 + 5 + 12) | `python3 tools/drill_reshape.py` |
| Model answers | 6 | 6 | `grep -c 'class="answer"' polity/book/src/01*.html` |
| Pages and diagrams | 39 · 736 | 39 · **728** | `python3 tools/check_polity.py` |
| Dashes | 0 | 0 | `python3 tools/nodash.py` |
| Numbers | 131 under 89 labels, 13 disagree, 0 new | **134 under 91 labels, 13 disagree, 0 new** | `python3 tools/numbers_agree.py --strict` |
| Figures | 739 · 70 · 669 | 731 · 70 · 661 | `python3 tools/figcheck.py` |
| Fact register | 1620 rows, 0 not found | 1650 rows, 0 not found | `python3 tools/fact_register.py --check` |
| Open probes | 92 of 241 | 90 of 241 | `python3 polity/audit/prototypes/missed_facts.py .` |

## 1. The three metaphors, out, with the facts kept

| Station | Was | Now | Fact kept |
|---|---|---|---|
| 2.6 | "The last item on row 6 is the one with the longest shadow." | "The last item on row 6 had the largest consequences." | licensed country trade, the Malwa and Patna opium routes, the monopoly auctions, all untouched |
| 2.1, the revenue table | "The invisible fourth stream: the servants' own commerce, and gifts from Indian rulers and merchants, which in some years exceeded their salaries many times over." | "The fourth stream, outside the accounts: …" | the stream, its two components and the comparison with salaries are unchanged |
| 2.1, the salt paragraph | "the constitutional question of this chapter then reduced itself to a handful of mud and salt" | "then became a handful of mud and salt" | Dandi, 1930, and the salt tax line are unchanged |

No other sentence in those blocks moved, so the digit and name counts of 2.1 and 2.6 are
unchanged. The scan now reports zero flags of any kind.

**One defect in the instrument, reported not hidden.** Version 3.1 crashes when the chapter is
clean: `rows[0].keys()` on an empty list, so a zero result writes no CSV at all and exits with a
traceback. A local copy at `/tmp/clarity_v31_fix.py` writes the header row when there are no
rows, which is three lines and changes no rule and no count. The three-chapter total was also
recounted by calling the scan's own `flags_for` and `cell_is_prose` over 1,423 blocks, with the
same result: zero flags by every rule. The auditor should carry that guard upstream; I did not
edit `polity/audit/`.

## 2. The drill pages, reshaped

| Page | Prints | Recipes | Figure instances |
|---|---|---|---|
| Drill, part 1 | the spine, the purse of 1765, the pyramid of courts, two masters | 8, each with its station | 4 |
| Drill, part 2 | the rising and the Act, the ladder, the fork of 1919, the three lists, the graft | 7 | 5 |
| Drill, part 3 | all twelve, in sequence, with the timing beside each | none, it is the full rehearsal | 12 |
| Total | | | **21** |

Every printed sketch carries its timing, its station and the order it is drawn in. Every
drawing not printed on a page is a one-line recipe with the station that teaches it, so nothing
in the bank is unreachable. A part-1 drill now runs three minutes, a part-2 drill three minutes
forty five, and the part-3 rehearsal nine minutes.

The bank had no drawing for the pyramid of courts, which the standards list as S11 and which
2.4 needs, so one was drawn: three lines, widest at the base, one arrow marked appeal, the
dates 1774 and 1937, seven words of label and two numbers. It was rendered and looked at three
times before it was placed; the first two versions had no arrow, and `figcheck` rejected both.

## 3. The last eight blocks

| Station | Question the block answers | Sketch | Marks | Card words |
|---|---|---|---|---|
| 2.4 | what 1781 settled between the Court and the Council | the pyramid of courts | 10 | 47 |
| 4.2 | the blueprint claim, critically examined | the three lists of 1935 | 15 | 50 |
| 4.5 | the six sketches and what each answers | two masters, 1784 | 10 | 50 |
| 4.6 | the lexicon, each term with its instrument | four streams, 1765 | 10 | 43 |
| 4.7 | the machine of 1772 and the two answers of 1773 | the chain and the fork | 10 | 48 |
| 4.8 | the exam hall, its timing and how a key is checked | six categories on a line | 10 | 48 |
| 4.9 | the fifteen verdicts, one sentence each | the ladder | 15 | 44 |
| 4.10 | the coverage ledger, and what is still thin | the demand ledger | 10 | 54 |

`byhand_check` reports **43 of 43**, all three rules holding on every block: six bullets under
sixty words, a sketch of eight words of label and two numbers, marks that add to the question.
Every one of the 43 stations now carries a block, and every built page has one block id per
station with no duplicate. The ids name the station's number inside its part, which is why
`byhand-s1` appears once in each of the three parts and never twice in one page.

## 4. What the eight blocks cost, and what was fixed

Two number labels collided in the new prose before they were cleared. "The three lists of 59,
54 and 36" in the 4.2 block made `numbers_agree` report a new disagreement inside 4.2, where
the model answer already carried those figures; the line now reads "321 sections and 10
schedules drawn into 59, 54 and 36 subjects", and the tool is back to 13 labels disagreeing,
none of them new. The other was a duplicated clause caught by reading the block back.

## 5. The remaining targets, in the auditor's order

| Item | Now |
|---|---|
| BY HAND blocks | **43 of 43, complete** |
| Panel spreads | 0 of 45, the last large piece |
| Open probes | 90 of 241 |
| Metaphors | 0 |
| Drill pages | 3, shaped as audit 07 decided |
