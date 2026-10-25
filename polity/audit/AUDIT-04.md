# Audit 04, the verification of `5ee3e0f`

Head audited: `5ee3e0f`, "Six absences named by audit 03, and the three sheet defects",
which carries the merge of this audit branch at `c4e8bd8`. Extracted with
`git archive` to `/tmp/ai4`, so every count below is the commit and not a working
copy.

| | |
|---|---|
| Served words | 88,524, up from 84,850 |
| Figures | 145, up from 142 |
| Gates | three green (section 1) |
| Probe register | 93 of 241 missing or thin, from 96 |
| Clarity, fixed rule | 215 flagged, 24.3 per ten thousand words, from 21.6 |
| Rubric | **75 of 100** |
| Verdict | **Conditional Pass**, at the bottom of the band |

The six absences were closed, the three sheet defects were repaired, and one new
fault was introduced in the repair. The chapter moves off Reject for the first time.
It is six marks from a Pass, and every one of those marks is itemised in section 6.

---

## 1. The gates, re-run

```
python3 tools/nodash.py           exit 0, no dashes on the served surfaces
python3 tools/check_polity.py     exit 0, 39 pages, 590 diagrams, all clean
python3 tools/platekit.py --test  exit 0, 7 checks passed
```

590 diagrams against 584 at `04f5929`: the six new plates are registered and the
figure map is consistent. Gates green, and they still cannot see the faults below.

## 2. The register, verified row by row

15 probes moved, and the implementor's list is accurate. The three that matter:

```
the Khilafat movement        absent -> worked   0 -> 18 hits
Chauri Chaura, 5 Feb 1922    absent -> worked   0 ->  9 hits
the Moplah rebellion, 1921   absent -> thin     0 ->  2 hits
```

The remaining twelve moved from absent to thin, which is one or two mentions. Four of
them are the women's rows, so the honest statement is: **five women's entries were
added, four of them are single mentions**, and the group still reads 14 of 15 missing
or thin. A named woman in one clause is an improvement on zero and is not coverage.

**2.1 The implementor's own caveat was right, and the register now says so.** The row
"the Indian Association, 1876" had been reading `thin` because the probe matched the
substring inside "Women's Indian Association". The probe is now written as
`(?<!Women's )Indian Association`. The row reads `absent`, which is the truth: the
Indian Association of 1876 is in no part of the chapter. The total stays at 93 because
one row moved from thin to absent, and a register that hides a false hit is worth less
than one that shows it.

## 3. The six absences, checked in the text

**3.1 Article 361 is the best repair in the set.** The paragraph names section 306 of
the 1935 Act, quotes the phrase "whether in a personal capacity or otherwise", states
the four limbs of Article 361 (no answerability, no criminal proceeding during the
term, no process for arrest, two months' notice for a civil suit about a personal act),
and then names the 1949 departure as the deletion of that phrase. That is the graft
done exactly as the chapter promised to do it: parent clause, carried words, dropped
words. It is also one sentence of 241 words, which is section 4.3.

**3.2 The devolution line is present and its arithmetic is right.** The 80th Amendment
is given with the Tenth Finance Commission's alternative scheme, the entry of
corporation tax and customs into the divisible pool, and the retrospective date of
1 April 1996. All correct. The sentence carrying Article 270 is not: see 4.1.

**3.3 Article 215 with 227 is correct and short.** Court of record, contempt power,
superintendence over courts below. One sentence, no ornament.

**3.4 1694 and 1712 are in the trade sequence, in `01a`.** One sentence each, in the
right order, after 1698 and Godolphin. This is what "sequence stated, not implied"
means.

**3.5 The three movement sheets are the strongest writing in the chapter.** Each has
the seven fields in order, a plate drawn to scale, and a "For the paper" line. Two
details are handled better than I expected: the Chauri Chaura sheet states both the
4 February date of the trial record and the 5 February date of the secondary writing,
and says why; and the Malabar sheet states the communal turn of the later weeks as the
record states it and declines to resolve it, which is the correct posture for a book
that is not a monograph.

**3.6 The three sheet defects are repaired.** The Champaran sentence now reads
correctly, all six captions carry the true clause ("no geodata and no generated
lettering" is now a negative statement and it is accurate), and Broomfield and Maxwell
have a row each.

## 4. Four findings against the submission

**4.1 A sentence that is not English, in the purse pillar.**

> "Article 270 in 1950 made the yield of the taxes the Union levies and does not keep
> divisible with the states"

The relative clause has come apart. As written, the Union does not keep the taxes. The
repair keeps every fact: "Article 270 made the yield of the taxes that the Union levies
and does not keep for itself divisible with the states." This is exactly the fault the
clarity audit was written about, in a repair made after it.

**4.2 A fact lost in the Malabar sheet.** The wagon row says "about a hundred prisoners
sealed into a goods wagon at Tirur, and 64 of them dead when it was opened at Podanur".
Both figures are defensible and both are sourced: 64 were found dead when the wagon was
opened, and six more died in hospital, bringing the total to 70, which is the figure the
memorials and the standard accounts use. The sheet states 64 and stops, so the reader
who needs "70" does not get it, and the chapter's own rule is that no fact is lost.

There is a second half to this. The same sheet brackets the Chauri Chaura date because
the record and the secondary writing disagree, and it does not bracket this one, though
the sources divide on 10 November against 19 and 20 November. The discipline should be
uniform: state 10 November as the district date, note the railway record's 19 and 20,
and give 64 on opening and 70 in all.

**4.3 The graft repair imported the two faults it was repairing.** The passage opens:

> "The immunity, which is the graft at its most exact."

"Which is" is the hedge the clarity audit counted 35 times, and "the graft at its most
exact" is an editorial superlative, which rule 8 forbids. The paragraph then runs 241
words. The writing standard's ceiling is 45 words a sentence and no semicolon chain of
three. The two new sheet paragraphs run 124 and 115 words, and the Chauri Chaura one
carries a three-clause semicolon chain:

> "Of 225 brought to trial, 172 were sentenced to death by a sessions judge on 9 January
> 1923; the High Court confirmed nineteen, commuted 110, acquitted 38 and left the rest
> under shorter terms; the nineteen were hanged in July."

Every fact there is right and the form is wrong. It is a four-row table written as one
sentence, and the audit's own rule is that the repair for an inventory sentence is a
table.

**4.4 The women's deputation needs a source line.** "Sarojini Naidu led fourteen women
from the Women's Indian Association to Montagu and Chelmsford" on 15 December 1917 is
the standard account, and the count of fourteen is the figure that varies between
accounts. Either the count carries a source line or the sentence drops the number and
keeps the date and the demand, which are not in dispute.

## 5. The clarity argument, answered with numbers

The implementor's position was: the count rose because the CELLPROSE rule flags any
cell of 25 words or more, and the seven-field template requires such cells, so the
number will keep rising while the template is required.

Half of that is right and half of it is measurable. Measuring first, then deciding:

- **Two defects in my own instrument, corrected.** DEBRIS was appended twice, so a
  block with three citation markers carried four points instead of one. And CELLPROSE
  really was length alone. Both fixed, and `CLARITY_LEGACY=1` restores the old rule so
  that no count moves without the reason being visible.
- **The rule is now clause density, not length.** A cell flags when it holds two or
  more semicolons, or two or more sentence stops, or more than ninety words. A cell of
  thirty words that lists four subjects is what a table is for, and the editor's own
  worst cell is nine words long: "Nobody's, in law. Everybody's, in practice."
- **The result, at all three heads, under the same rule:**

| Head | Words | Flagged | Per 10k | Prose blocks | Cells | SENT45 |
|---|---|---|---|---|---|---|
| `bc1a3c0` | 82,352 | 178 | 21.6 | 65 | 113 | 45 |
| `04f5929` | 84,850 | 197 | 23.2 | 65 | 132 | 45 |
| `5ee3e0f` | 88,524 | 215 | 24.3 | 65 | 150 | 46 |

- **Of the 150 flagged cells at this head, 127 are clause chains or two-sentence cells,
  not long single lists.** 64 carry two or more semicolons, 68 carry two or more
  sentence stops, 1 runs past ninety words, and 23 are flagged by length alone. So the
  template is not the cause: **85 per cent of the flagged cells would flag in any
  template**, because what they contain is a paragraph wearing a cell.

The conclusion is not that the sheets are bad, since they are clean. It is that the
chapter's clarity is falling per thousand words while its length rises, and the fix is
tabulation of the old cells, not a change of rule.

## 6. The rubric, rescored

| # | Category | Was | Now | Evidence for the change |
|---|---|---|---|---|
| 1 | Causal problem statement | 9 | 9 | unchanged; all seven anchors hold |
| 2 | Pillar 1, trade | 7 | 8 | 1694 and 1712 present in sequence |
| 3 | Pillar 2, London | 9 | 9 | unchanged |
| 4 | Pillar 3, council | 8 | 8 | unchanged |
| 5 | Pillar 4, legislature | 7 | 7 | statute coverage complete, three cells are 54 to 73 word inventories |
| 6 | Pillar 5, purse | 5 | 7 | Article 270 and the 80th Amendment present and right, less one garbled sentence |
| 7 | Pillar 6, judicature | 7 | 8 | Article 215 with 227 |
| 8 | The graft | 5 | 6 | 361 with parent and departure, but **Article 105 and Article 194 are still absent**, and 8 of 12 graft probes remain missing or thin |
| 9 | Subaltern and MP | 5 | 6 | three sheets and five women's entries landed; **Annie Besant absent**, 11 movement probes still absent, MP 7 of 22 |
| 10 | Typography and source discipline | 8 | 7 | dash clean and gates green, but 46 sentences over 45 words, 215 flagged blocks, one garbled sentence, one lost figure |

**75 of 100. Conditional Pass.** The band means line patches only: the chapter is not
signed until the eight patches below are verified. A Pass needs 90, so this verdict is
permission to finish, not permission to print.

## 7. The eight patches, in order

1. **Article 105 and Article 194** in the graft: the privileges of the 1919 and 1935
   legislatures, carried and then narrowed. This is the most examined graft in the
   chapter and it is not there.
2. **Annie Besant**, with 1916 Home Rule and the 1917 Calcutta presidency, one row in
   the movement ledger. Eleven movement probes are still absent, and this is the largest
   of them.
3. **The wagon**: 64 on opening, six more in hospital, 70 in all, and the date bracketed
   as Chauri Chaura's is bracketed.
4. **The Article 270 sentence**, repaired as in 4.1.
5. **The graft paragraph** split at 45 words, with "which is the graft at its most
   exact" deleted and its information moved into the sentence that carries the fact.
6. **The two sheet paragraphs** split at 45 words, and the Chauri Chaura sentencing
   chain turned into the four-row table it already is.
7. **The 127 clause-chain cells**: tabulate. Not compress, not delete. This is the
   backlog named in `CLARITY-01.md` and it is now the largest single item in the book.
8. **The 43 BY HAND blocks.** These are a publication gate and not a rubric mark: no
   category measures them, and no candidate can carry 88,524 words into a hall.

## 8. The Kheda decision

Audit 03 left the "four or fewer annas" wording as a decision rather than a repair. The
decision is: **write "less than four annas in the rupee", not "four or fewer".** The
revenue rule the campaign argued over was a threshold, and a threshold that includes its
own boundary is the version a candidate gets wrong in a precise answer. The plate label
already reads "one to four: the yield at which the rules allowed suspension", which is
the same error in a different place, and both should carry the threshold wording.

## 9. What this audit changed in my own instruments

Three things, all pushed with this document, because an audit that only corrects the
other party is not an audit.

1. `missed_facts.py`: the Indian Association probe no longer matches "Women's Indian
   Association".
2. `clarity_scan.py`: CELLPROSE counts clause chains, DEBRIS is appended once, SENT45
   catches a sentence over the 45 word ceiling, and `CLARITY_LEGACY=1` reproduces the
   old rule.
3. `CHARTER.md`: the BY HAND block is recorded as a publication gate, and the clarity
   metric is dated, so that a change of rule can never be mistaken for a change of
   writing.
