# The one prompt system: one driver, one ledger, one runner

**Planner, 31 October 2026. This file replaces `PROMPT-FINAL-IMPLEMENTOR-01.md` and `PROMPT-SET-01.md`. Those two described a sequence of prompts. This one describes a single prompt that runs until the book is at press, and the three files that make that possible without losing a fact.**

## 0. The question, answered plainly

You asked why we are not doing all of it in one plan and one run. The honest answer is that we could not have until now, and the three reasons are exact:

| Reason | The measurement |
|---|---|
| **The gates did not exist** | Before R3 there was no `check_render`, no `check_plates`, no `check_current_affairs`, no `check_links`, no `check_selfcontained`, no `check_images`. A single run would have produced 400 pages that nothing could certify. **Fifteen gates now exist and every one has been proved on a deliberately broken page.** |
| **The registers were not on the implementor's branch** | The implementor tree at `3af7782` has **no** `CA-REGISTER-01.tsv`, **no** `MISSING-FACTS-REGISTER-01.tsv`, **no** `ARTICLE-LEDGER-01.tsv`, and **no** OCR corpus. A prompt that says "cover everything" cannot begin when the list of everything is in another tree. |
| **The truth was false in the middle of it** | `s17-12` said Article 356 was never seriously raised, and Manipur appeared **0 times** in `18-emergency.html`. A long run over a false page is a long run that must be redone. It is now repaired and measured at **6 occurrences**. |
| **One more, and it is mine** | I sent you **fourteen separate prompts** because each round had to be measured before the next was ordered, and measuring was manual. **That reason disappears today**, because one command now measures all fifteen gates and one ledger says what is left. |

**So the answer is not "we chose not to". It is "the instruments to run the whole book unattended were finished on 30 October, and the prompt to use them is this one."**

## 1. What the system is

**Four files, one loop, and the implementor never waits for me.**

| Part | File | What it does |
|---|---|---|
| **The driver** | `polity/blueprints/MASTER-PROMPT-SYSTEM-01.md`, section 6 | the prompt to paste, once, for the whole book |
| **The ledger** | `polity/blueprints/WORK-UNITS-01.tsv` | **35 packets**, each with its round, its target, its count, its gate, its dependency and its status |
| **The runner** | `tools/check_all.py` | runs all fifteen gates, prints one verdict, and prints what is next from the ledger |
| **The evidence** | one report per packet, `polity/audit/REPORT-<UNIT>-01.md` | the command, its exit code, and the before and after number |

**The ledger is the whole book.** 35 rows carry every remaining obligation: **1131 OCR pages, 374 register rows, 98 splits, 163 blocks, 65 links, 392 figures, 179 scaled, 21 hand fixes, 13 hand plates, 183 backfilled stations, 226 plate contexts, 503 article entries, 31 chapter 04 stations, 12 models, 9 prelims stations, 59 deleted images, 117 dated markers, 17 new pages, 49 served pages.** Nothing in the plan is outside those rows, and section 4 proves it row by row.

## 2. The loop, which is the whole instruction

```
while a row in WORK-UNITS-01.tsv is not "done":
    take the first row whose blockers are "done"
    read its needs, by git show from the planner branch if it is not in this tree
    do the work on this branch only
    run its gate, and run tools/check_all.py
    if the gate is not green for this row: keep working, the row is not done
    else: tick the row, write REPORT-<UNIT>-01.md, commit, push
when every row is done:
    run check_all.py, expect exit 0 with no gate open
    write REPORT-R13-01.md and stop
```

**Six properties, and each one is why this can be one prompt:**

1. **Resumable.** The state is the tsv, not the chat. A new session reads the tsv and continues at the next row. **Nothing is lost when a run ends.**
2. **Idempotent.** A row that is `done` is not redone. Re-running the loop over a finished book changes nothing and exits 0.
3. **No waiting on me.** Every dependency is a file path, not a question. Where a decision was open I ruled it in `GAP-ANALYSIS-04-IMPLEMENTOR.md` and in section 5 below.
4. **Self-scoring.** A row closes only through its gate. **Prose cannot close a row.** The report is written after the tick, never instead of it.
5. **Bounded per step.** Each row is one commit and one report. A run that dies at row P20 has nineteen finished rows on the branch, not a half-edited tree.
6. **Visible when stuck.** A blocked row prints as blocked with its blocker named. **A stuck row is a fact in the ledger, not a silent omission.**

## 3. The runner, and what it will print on the branch today

`tools/check_all.py` is written and tested. Its four exit codes were checked by me, unpiped, on fixtures: **exit 2 when a gate file is absent, exit 1 when a gate that must be green is red, exit 0 when every closed gate is green and some are open by plan, exit 0 when everything is green.** It prints the fifteen gates, then the ledger counts, then the next packet.

**On the implementor branch at `3af7782`, run as it stands, it will print this:**

```
VERDICT: GREEN on every closed gate, with 2 gate(s) open by plan and still red: render, plates
WORK: 35 packet(s): done 2, ready 11, blocked 22
NEXT: P02  facsimile-hindi.html  1
```

**That single screen is the answer to "anything remaining", for the rest of the book.**

## 4. The coverage proof: every remaining obligation has a row

| The plan says | Number | Row |
|---|---:|---|
| OCR pages unread, 5 blind volumes | 1131 | P03 |
| register rows, none closed | 374 | P04 |
| coverage map | 1 map, 39 volumes | P05 |
| authority disagreements | 4 | P06 |
| stations over 650 words | 98 | P07 |
| current affairs blocks | 163 | P08 |
| MP station paragraphs | 30 | P09 |
| thin pages | 8 | P10 |
| the digest, Appendix A | 3 pages | P11 |
| cross links, 30 chapters | 65 | P12, P13 |
| Pilot A, display 24 | 3 plates, 5 stations to 7 | P14 |
| Pilot B, display 12 | 1 room plate | P15 |
| display 28 method | 4 stations | P16 |
| display 28 banks | 12 models | P17 |
| display 27 prelims | 9 stations, 5 pages | P18 |
| chapter 04 | 503 entries, 31 stations, 8 plates, 7 pages | P19 |
| figures at the column | 392, of which 326 under floor | P20 |
| figures to rescale | 179 | P21 |
| hand fixes | 21 | P22 |
| hand plates | 13 | P23 |
| backfilled stations | 183 | P24 |
| flags | 7 | P25 |
| names into plates | 234 plates | P26 |
| images to delete | 59 | P30 |
| undated markers | 117 | P31 |
| plate contexts undeclared | 226 | P32 |
| served pages at press | 49 | P34 |
| gates at press | 15 | P33 |

**Seven things are deliberately not rows, and here is why:**

1. **The 71 figure rewrites** are inside P28, because they are the same figures as P20 and P21 and are counted there.
2. **The 13 hand plates** are inside P23 and P28 together, one row, one gate, because they are one decision per plate.
3. **Chapter 01's surgery** is a separate row, P29, because it edits pages the register also touches and must come after P07.
4. **The Hindi half of R4** is P02 and is the next row.
5. **The six settled `to verify` rows that P08 resolves** are not separate rows, because P08 cannot pass with them open.
6. **The interactive layer** is not a row, because the plan says it is not required for press.
7. **Nothing else.** If a thing is not in this table and not in this list, it is not work, and I would rather be told I missed it than be told I hid it.

## 5. The decisions that used to stop a run, now fixed

| Question | Ruling |
|---|---|
| where the registers come from | copied by path from `arena/edcf8c4f-mp` with `git show`, committed into the implementor branch, never merged |
| the markup of a block | `<article class="ca">` with seventeen `data-` attributes, `<article class="link">` with twelve, and a printed id on every block |
| a report that quotes a Gazette | a locator, not a source: the block prints `to verify` with the date tried, and no digest row prints the date as settled |
| the window boundaries | the ruling's windows, A to 31 December 2023 and B from 1 January 2024; `s17-12`'s headings move when its blocks are placed, in P08 |
| the 1935 model | one diagram at 15 marks stands until a named rule replaces it, so P17 does not adopt a two diagram rule |
| who closes a row | the gate, never the prose |
| what the planner owes each round | nothing. **A blocked row names a file, and every file it can name is already committed.** |

## 6. The prompt, to paste once

```
Repository: sindhusinha10-cmyk/mp.  Branch: arena/fee670f7-mp.  Work only on it.
Planner branch: arena/edcf8c4f-mp.  Auditor branch: arena/861081c9-mp.  Read them by
git show.  Never merge, never push to, never write to either.

Read these three files first, by git show, and commit them into your tree if absent:
  arena/edcf8c4f-mp:polity/blueprints/MASTER-PROMPT-SYSTEM-01.md   (this system)
  arena/edcf8c4f-mp:polity/blueprints/WORK-UNITS-01.tsv           (the 35 packets)
  arena/edcf8c4f-mp:tools/check_all.py                            (the runner)

Your work is the ledger, from the top, until no row says anything but done.
For each row, in order of P number, skipping rows whose blockers are not done:

  1. Read the row's needs. If a named register is not in your tree, copy it by
     git show from arena/edcf8c4f-mp and commit it first, as its own commit.
  2. Do the action on the target, on this branch only. No other row's files.
  3. Run the row's gate. Run python3 tools/check_all.py. The row is done only
     when its gate is green and check_all is not red.
  4. Tick the row's status to done in WORK-UNITS-01.tsv. Write
     polity/audit/REPORT-<UNIT>-01.md with: the row id, the commit, the command
     you ran, its exit code unpiped, the before number, the after number, and
     what you did not do. Then one commit, and push.
  5. If the gate stays red after two honest attempts, stop that row, set its
     status to blocked, write the reason in the report, and move to the next
     ready row. Do not ask me, and do not guess a fact.

Rules that do not bend:
  no em dash and no en dash, anywhere, byte verified before every commit
  no third party coaching or video, no Wikipedia
  a fact enters only with a source opened for it, never from an image caption
  OCR locates, it never cites; a row stays to verify until a human reads the page
  no chapter HTML edited by the planner, and no planner file edited by you
  no information lost; cutting prose may not cut a gloss, an actor, or a case name
  question paper material stays last, chapters 27 and 28 at the tail
  questions go in polity/audit/QUESTIONS-<UNIT>-01.md, three at most, each with a
    default, and the default is applied so the run does not stop
  do not write a plan, a ruling, or a blueprint; you execute the ledger

When every row is done: run check_all.py once more, expect exit 0 with no gate
open, write the eighteen line press report, and stop. Report the last commit
hash and the final check_all screen, verbatim.
```

## 7. What this costs, said plainly

| | |
|---|---|
| Packets | **35** |
| Rows inside them, if counted fact by fact | **about 3,400** |
| Commits it will take | **35, one per packet, plus one per register copied in** |
| The honest time | **many working sessions, not one** |
| The honest risk | **a long run drifts in style**, which is why every packet has its gate and its before and after number |
| The honest mitigation | **the ledger is checked in.** A run that stops at P20 leaves nineteen done rows, and the next session starts at P21 without reading a single report |

**And the one thing this cannot fix: quality of prose.** A gate can prove a figure's font is 11 pixels; it cannot prove a paragraph is worth reading. **That is why P33 and P34 exist as human reads with a named reader, and why the press report prints what was not checked.**

## 8. What this replaces

| File | Was | Is |
|---|---|---|
| `PROMPT-FINAL-IMPLEMENTOR-01.md` | fourteen prompts, one per round | **superseded by this file, section 6** |
| `PROMPT-SET-01.md` | the earlier prompt set with an unfilled placeholder | **superseded** |
| `LIVE-INDEX.md` | fifteen instructing documents | sixteen, with this one first |

**This is a new file, and it is allowed because it replaces two.**

## 9. The one sentence

**One prompt was impossible while the gates were being built and the registers were in another tree; both are now committed, so the whole book can be one prompt that reads 35 rows, closes each on its own gate, and hands back a single screen that says whether anything is left.**
