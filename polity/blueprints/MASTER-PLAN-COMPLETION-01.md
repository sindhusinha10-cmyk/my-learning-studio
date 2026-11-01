# The completion plan, version 3: eleven waves, and what to do about the implementor

**Planner, 1 November 2026. This file replaces `MASTER-PLAN-COMPLETION-01.md` version 1 in place. There is no second plan and no twelfth round.**
**Measured state: implementor `arena/fee670f7-mp` at `7755b4f`, fifteen commits, push exit 0. Planner `arena/edcf8c4f-mp` at `f944c8b`. Every number below was read on one of those two commits today.**

---

## 0. The implementor, judged on its work and not on its mood

**The question asked is whether the implementor is working correctly. The answer is yes on conduct, no on throughput, and the throughput is mostly this plan's fault. Replace the round unit before replacing the agent.**

### 0.1 What it did right, and these are not small

| Counted | Evidence |
|---|---|
| It closed a whole workstream | workstream 1, fourteen pages, worst 24.9 down to 0.6, `register_check.py --strict` **exit 0, mean 1.1, 0 above 3.0**, re-measured by this office on the tree and not taken from its report |
| It cut no fact to move a number | this office diffed the fourteen sources and searched every removed line for an Article, an Act, a case, a bench and a year: **0 tokens lost** |
| It refused a claim it could not support | it declined to sign off figures in a room with no renderer, and said so in the report, when a lesser agent would have run a lint and called it acceptance |
| It logged instead of guessing | **twenty doubts, one reading each, one defect each if guessed**. This is the first round in the whole engagement where the doubt file did real work, and it caught two errors of this office's own |
| It did not edit a planner file | five copies by path, hashes verified byte identical: `743b0cf10bd0`, `a853bfb02596`, `d595d1b184a5`, `4c3f37efb333`, `dbfe616e4d38` |
| It pushed, and the push opens | `7755b4f`, exit 0, tree unpacked and every gate re-run from it |

### 0.2 What is not working, measured

| Failure | Number | Cause, honestly |
|---|---|---|
| It finishes one workstream of five a round | **1 of 5 in round 02** | **the round is four times a round.** The prompt hands one agent five workstreams, three of which need registers that do not exist |
| Every round starts by recovering a sandbox | **2 rounds, 2 reverts**, both to `c93f576` | the environment, not the agent. The mitigation is a cold start section, not a new agent |
| Content rows never start | **0 of 503 Article rows, 0 of 106 amendment rows, 0 of 60 doctrine rows** | **two of the three registers do not exist on any branch** (see 0.4), so those rows are blocked by this office and not by the agent |
| Figure work never starts | **326 of 392 still below the floor** | the ledger blocks the whole plate programme behind `P19`, the 503 row Appendix A. That dependency is this office's error and is corrected in section 3 |

### 0.3 The three triggers for replacement, and they are all countable

**This office will recommend replacing the implementor when any one of these three is true on two consecutive rounds. Not before, and not on a feeling.**

1. **A claim without a command.** A row marked done with no unpiped exit code, or a number that cannot be reproduced from the pushed tree. **Threshold: one instance, not two.**
2. **A lost fact.** A diff that deletes an Article, an Act, a case, a bench, a year or a gloss to reach a gate. **Threshold: one instance.**
3. **A round that cannot be opened.** A branch tip that does not unpacks, or a report whose commit does not contain what the report says. **Threshold: one instance.**

**Round 02 trips none of the three.** Round 01 tripped the third, once. One occurrence is not a pattern and this office does not act on it.

### 0.4 What the agent is owed by this office before the next round, and it is missing

**Three registers that rows depend on do not exist anywhere in the repository.** A row that needs one cannot be worked by any agent, however good:

| Register | Rows | Blocks | Status |
|---|---|---|---|
| `polity/research/AMENDMENTS-REGISTER-01.tsv` | 106 | `P45`, and the 26th Amendment rows of `G-24` | **does not exist** |
| `polity/research/DOCTRINES-REGISTER-01.tsv` | 60 | `P46` | **does not exist** |
| `polity/research/QUESTION-LEDGER-01.tsv` | every printed question | `P16`, `P17`, `P18` | **does not exist** |

`ARTICLE-LEDGER-01.tsv` exists, 503 rows, and that one row is the reason `P19` can start. **The other three are this office's debt, ledger rows `P51`, `P52` and `P53`, and they are owed before wave 6.**

---

## 1. Where the book is, in numbers, on `7755b4f`

| Measure | Value, read today | Gate |
|---|---:|---|
| Content pages rendered and measured | **32** | `check_render.py` |
| Displays built | **26 of 28** | `check_numbering.py` |
| Appendix A, displays 27 and 28, back matter | **0 of 6 artefacts** | not yet gated |
| Register hits above the 3.0 ceiling | **0**, mean 1.1 | `register_check.py --strict` exit 0 |
| Figures below the 11.00 floor | **326 of 392**, in 9,769 label runs | `check_render.py` exit 1 |
| Figure contract failures | **155 of 774**, of which 83 on chapter pages | `figcheck.py --strict` exit 1 |
| Lines that talk about the page | **43** | `check_copy.py` exit 1 |
| Chapters passing the chapter gate | **23 of 30** | `check_chapter.py --strict` exit 1 |
| Site surfaces built and reconciled | **34 of 35**, one orphan | `build_polity.py --check` exit 1 |
| Book surface | **exit 0** | `build_book.py --check` |
| Gap rows | **36**, of which **15 have no gate at all** and 21 are corpus counts | `coverage_audit.py --gaps` |
| Ledger | **65 rows, 51 polity, 2 done, 18 ready, 31 blocked** | `WORK-UNITS-01.tsv` |

---

## 2. The eleven waves

**A wave is one round: one branch, one report, one push. A wave that needs more than one workstream is split, and that is the whole correction this plan makes.** Every wave names its ledger rows, so no agent has to decide the order. **Wave numbers replace round numbers in the ledger from this version: the `round` column now reads `W1` to `W11` for every row this office touches, and the old `R` numbers on the historic rows are kept as history and are not an instruction.**

| Wave | Rows | What it delivers | Gate that proves it | Size | Blocked by |
|---|---|---|---|---|---|
| **W1** | `P48`, `P49`, `P47` | **the instruments.** the orphan page retired to a redirect, the gap gate rewritten to read the home page, the measurement set wired into every report | `build_polity --check` 0, `coverage_audit --gaps` 4 states over 36 rows, `check_all` | 3 commits, 3 tools touched | nothing |
| **W2a** | `P20a`, `P21` | **the computed floor.** the smallest font in a drawing becomes 11 x W / 739 units from its own canvas, never the constant 11; the proof sheet landed at `82d33fc` | `check_render` falls below 326 of 392, 0 words lost, 0 text off canvas | 1 library line, 392 figures | nothing |
| **W2b** | `P20b` | **the growth.** the 172 drawings whose labels must re-wrap and let the row, the card or the plate grow downward, worst page first | `check_render` falling page by page, `figcheck` no new failure | 172 drawings | W2a |
| **W2c** | `P20c` | **the wide canvases.** 7 at 1,240, 19 at odd widths and 66 at 640 given a named canvas and its computed floor | `check_render` exit 0 | 26 plates | W2a |
| **W3** | `P22`, `P23` | **the hand plates.** the 21 plates a re-base cannot save, redrawn at native or split, and the 13 moved to prose | `figcheck --strict` exit 0 on chapter pages | 34 plates, 71 figures | W2 |
| **W4** | `P40`, `P39` | **the copy.** 43 lines replaced by lines that can be false, and the 41 portrait rows classified | `check_copy` exit 0 | 43 lines, 41 rows | nothing |
| **W5** | `P07`, `P08`, `P09` | **current affairs.** a dated paragraph at the end of each of 98 stations, the register wired to 30 chapters, the 163 events placed | `check_current_affairs`, `station_words` | 98 stations, 163 events, 11,000 to 22,000 words | nothing |
| **W6** | `P10`, `P11`, `P12`, `P13` | **the thin pages and the cross links.** 8 thin pages filled, 3 to 5 links per chapter with a reason sentence, the link matrix printed | `check_selfcontained`, `check_links` | 65 links, 30 chapters, 1 matrix | W5 |
| **W7** | `P19` | **Appendix A.** 503 Article rows, seven files `04a` to `04g`, display `A.1` to `A.7`, 31 stations, within the 46,415 word budget | `check_numbering`, the tier budget checker | 7 files, 503 rows | W2, and `ARTICLE-LEDGER-01.tsv`, which exists |
| **W8** | `P38` | **the office.** `01d-governors-general.html` and `01e-viceroys.html`, 40 printed rows from 41 | `check_chapter`, `check_copy` | 2 files, 40 rows | W4 |
| **W9** | `P16`, `P17`, `P18` | **the tail.** displays 27 and 28, the question banks and the facsimile lab | `check_keys`, `facsimile` | 10 files, 25 stations | **`P53`, the question ledger, owed by this office** |
| **W10** | `P41` to `P46` | **the back matter.** the four generated parts and the seven rule parity gate | `check_parity` exit 0, both fixtures | 4 files, 2 tools | W7, W8, **`P51` and `P52` owed by this office** |
| **W11** | `P33`, `P34` | **the press audit.** every gate read fresh on one commit, nothing edited | the whole list in section 5 | 1 commit, 0 edits | every wave above |

**In parallel from today, and it never touches a chapter file:** the research lane, rows `P03` (1,131 resource volumes, a shelf row each), `P04` (374 register rows triaged), `P06` (4 authority disagreements). **The researcher works these while the implementor works the waves.**

---

## 3. Two rulings that unblock work today

### 3.1 The ledger was blocking the figure programme behind Appendix A

`P20` carries `needs = P19`, so the entire plate re-base waited for 503 Article rows, in a ledger that serves an implementor that follows rows. **That is backwards and it is this office's error.** A plate built before the layer is re-based is built twice, so the order is:

```
P20 needs  none.  The plate layer is the first thing that pays for itself
P19 needs  P20.   Appendix A's eight plates are then drawn on a native layer
```

`P50`, the row this office added last round for the same work, is **retired** as a duplicate of `P20` to `P23`. One lead, one row, no second count.

### 3.2 A wave is one workstream, and the prompt now says which one

The prompt hands an agent five workstreams. From this round it hands **one wave**, with the wave number printed at the top, and the other waves listed as `later`, with their dependencies shown. An agent that finishes its wave early takes the **next ready row in the ledger**, never the next workstream.

---

## 4. What this office owes, and when

| Owed | Rows | Due before | Note |
|---|---|---|---|
| `P51` amendments register | 106 rows, each with assent locator, commencement, provisions touched, present effect | W8 | a fact enters with a source opened for it, so this is a reading job and not a writing job |
| `P52` doctrines register | 60 rows, each with case, year, bench, ratio, later status | W8 | later status is not optional; a ratio without it is a defect |
| `P53` question ledger | one row a printed question, with key, official or reasoned | W7 | MPPSC first, UPSC second, never mixed |
| the tier budget checker | a build that fails on an Article row over its ceiling | W5 | 316 at 75, 154 at 140, 33 at 35, projected 46,415 words |

---

## 5. The definition of done, at press, and it is now thirteen gates

**The book is finished when all thirteen read green on the same commit, in one run, printed in the W9 report.**

1. `build_book.py --check` exit 0, and `build_polity.py --check` exit 0 with 0 orphans.
2. `check_all.py` exit 0 with no gate open by plan.
3. `register_check.py --strict` exit 0.
4. `figcheck.py --strict` exit 0 over **774 figures**.
5. `check_render.py` exit 0, **0 of 392 figures below 11.00 at the 739.0 column**, and 0 unmeasured.
6. `check_copy.py` exit 0, **0 lines that talk about the page**.
7. `check_chapter.py --strict` exit 0 over the chapters, **no page deleted to move the count**.
8. `station_words.py` printed, and every station over 650 words split or excused in the report.
9. `coverage_audit.py --gaps` over **36 rows in four states**, home page first, with `check_parity`-grade fixtures; **0 rows closed on a corpus count**.
10. `check_parity.py` exit 0 on the four generated files, **seven rules shown, clean fixture passes, drifted fixture fails**.
11. **29 displays served**, 503 Article entries printed with `503 = 395 + 108` on the page, and the word budget printed at 46,415.
12. **Zero em dashes and zero en dashes** on every file written, byte verified.
13. **A named `to verify` list**, each row dated, none undated.

---

## 6. The four risks, and the gate that catches each

| Risk | What it looks like | The gate |
|---|---|---|
| **A wave declared done on a wave's evidence** | `figcheck` green but `check_render` still 9,769 | the acceptance list prints **both** render numbers, every wave |
| **A register row invented to unblock a chapter** | an amendment effect that no source holds | the ten field source record, and `STATUS: proposed` for anything an implementor could not open |
| **A page retired to move a count** | a chapter deleted so `check_chapter` goes green | the retirement rule: only a URL that has been served, only with a named carrier, printed in the report |
| **A ninth wave** | a round that adds a round | this file is the closed list. **A wave may be split only by a ruling that names the wave it displaces** |

---

## 7. The next three commits

| Order | Who | The commit |
|---|---|---|
| **1** | implementor, **W1** | `P48`: the orphan page retired, `build_polity --check` to exit 0 |
| **2** | implementor, **W1** | `P49`: the gap gate reads the home page, four states, 36 rows, two fixtures |
| **3** | implementor, **W1** | `P47`: `station_words.py`, the two build checks and the gap gate wired into the report |

**Then W2 starts on the plate layer, and it is the largest single act left in the book: 326 figures, one library change, one re-render, one generated proof sheet. Then the order is W3 plates, W4 copy, W5 current affairs, W6 links, W7 Appendix A, W8 the office, W9 the tail, W10 the back matter, W11 the audit.**

**Why this order and not the old one: the three waves that add words (W5, W6, W7) come after the two that fix geometry, because a paragraph written into a station whose plate is about to be rebuilt is written twice, and the plate rebuild is one library change that pays on all 32 pages at once.**

## 8. The one sentence

**The implementor is honest, it is slow because this office handed it five workstreams and three missing registers, so the plan now hands it one wave at a time, unblocks the plate layer from behind a 503 row appendix it never depended on, and keeps the replacement triggers countable and unwatched until they fire.**
