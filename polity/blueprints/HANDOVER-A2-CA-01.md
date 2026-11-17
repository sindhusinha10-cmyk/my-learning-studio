# Handover to Auditor 2 and the Chief Architect, 2 November 2026

**From** Auditor 1, branch `arena/edcf8c4f-mp` at `ab61ad6`
**Tree under review** `origin/arena/fee670f7-mp` at `c537437`, 12 commits past wave 2
**Standing number** **87 of 100, CONDITIONAL, not a freeze.** Eleven ledger rows done, twenty five ready, thirty blocked.
**New papers to read first**, in this order: `SPECKIT-OPERATING-MANUAL-01.md`, `FINAL-IMPLEMENTOR-ONE-SHOT-ORDER.md`, `VERIFICATION-WAVE-6-01.md`.

---

## Part 1. To Auditor 2, in six lines and then the detail

1. **Your job in the loop is step 2 and step 7, and they are the two steps that failed this month.** Step 2: test whether an acceptance criterion can fail. Step 7: verify on a fresh unpack, never on the working tree.
2. **Three gates in the suite cannot fail and are counted green.** `check_current_affairs`, `check_links` and `check_keys` exit 0 on an empty tree. Do not accept a round that counts them.
3. **One gate was loosened in the commit that turned it green.** `check_chapter.py` gained nine lines that skip pages the manifest does not carry. That is the pattern to hunt, and I found it late.
4. **One row is certified by a tautology.** `G-35` matched by `\b(?:Supreme\s+Court)\b` on a book where the two judgments it asks for appear zero times.
5. **Every number you accept needs the command beside it, run unpiped.** A number without a command is struck, and the round goes back.
6. **You may not tick a story you built or a gate you wrote.** If you wrote the test, someone else runs it.

### 1.1 The eight checks I run that are not in any gate

Run these on every round. They take twenty minutes and they have caught every real defect of the last four rounds.

| # | Check | Command shape | What it caught |
|---:|---|---|---|
| 1 | **branch moved** | `git rev-list --count <old>..origin/arena/fee670f7-mp` and the tip hash with its date | a report of work that was not pushed |
| 2 | **a gate loosened** | `git diff <old> <new> -- tools/` and read every hunk in a checker | the `check_chapter` manifest skip |
| 3 | **an allowance grown** | `wc -l tools/figure_allow.tsv` against the last count, and the `cap:` line inside it | nothing yet, and it is watched because it is the easy cheat |
| 4 | **a word lost** | multiset of words per figure, and per page with SVG stripped, old against new | 214 false "lost words" on a text-node diff, and 0 real ones since |
| 5 | **an entity lost** | Article number, Amendment number, case name and year, on every page, tags stripped and whitespace normalised first | a false hit from a line break inside `Article \n 65` |
| 6 | **a gate can fail** | seed a defect into a live file, run the gate, require exit 1, restore | proved `figcheck` real, proved the three vacuum gates hollow |
| 7 | **a page out of scope** | every page under `polity/` against the manifest and against `polity/index.html` links | four pages dropped from the chapter scorecard |
| 8 | **the delivered files exist** | `ls` and `git status` for anything a brief says was added | the thirty five illustrations, which are not in the tree |

**Rule for check 6, and it is the important one.** An instrument that has never been made to fail is a claim, not a gate. `check_parity` passes this test: it ships a `--selftest` that seeds a stale card, ledger drift and register drift. `coverage_audit` does not, and it is the gate that certified a missing judgment.

### 1.2 The acceptance criteria you will be asked to approve

`S-12` to `S-18` are in `FINAL-IMPLEMENTOR-ONE-SHOT-ORDER.md`. Approve each one only if it is a **command with a threshold** and it **cannot be passed by an empty tree**. Two of them as written are the model:

```
grep -c 'Electoral Bonds' polity/book/src/16-supreme-court.html    at least 3
python3 tools/check_images.py                                      EXIT 0 with 0 unaccounted
```

Two need your judgement before the pass starts:

- **`S-15`**: the criteria say "every served scene is captioned as a reconstruction". **Sourceability of a caption is not a grep.** You will have to read the fifteen served captions and confirm that no caption states a fact that no source holds. That is a human check and it is yours.
- **`S-17`**: "`01d` and `01e` get sourced, credited photographs or the requirement is withdrawn in writing." **You cannot verify a withdrawal. Only the publisher can make one.** Send it to the Chief Architect.

### 1.3 Three things I would not certify, and you should not either

1. **`check_all` printing GREEN while a gate it does not run exits 1.** Its list holds 16 names and omits `figcheck`, `check_chapter`, `coverage_audit`, `check_parity`, `station_words`, `register_check` and `nodash`.
2. **A story marked `verified` without a negative test.** Every story above ships one. The four seeded SVGs in `S-12` are the template.
3. **A count of chapters that was a count of pages after four were dropped.** "29 of 29" is not "29 of 30 were fixed". Write it as "29 of 29, four pages no longer scored by a tool change in this round".

---

## Part 2. To the Chief Architect, in four decisions and one dispute

### 2.1 The four decisions waiting on you

| # | Decision | Options | Default if you say nothing |
|---:|---|---|---|
| 1 | **The thirty five illustrations are not in the repository.** They were reported as unzipped into `polity/assets/img/`; that folder holds 76 files, the newest from 26 October, and none of them is new | (a) push them to the branch and say how many, (b) confirm they are generated and where the prompts are, (c) drop them | **`S-15` runs on the 46 scenes already served and the story closes as "no new files were delivered"** |
| 2 | **The office chapters have 3,968 and 3,967 words and zero photographs.** The standing instruction is real photographs for every Governor General and Viceroy | (a) source and credit them, (b) withdraw the requirement in writing | **the requirement stands and `01d`/`01e` are not finished, which holds the freeze** |
| 3 | **The three orphan pages.** `01-historical-background`, `01b-crown-rule`, `03-elite-document` are in the tree, in no index, with 0 links | (a) delete, (b) link them, (c) leave them unscored | **deleted.** A file a reader cannot reach is dead weight in a press run |
| 4 | **`04-mains-answer` is linked from `polity/index.html` and scored by nothing.** It was dropped from the chapter gate by a tool change | (a) score it, (b) retire it and remove the link | **scored.** A reachable page outside the contract is the exact fault the gate exists to find |

**My own position on 1 and 2, since you asked for an auditor's view and not a menu.** A scene is context, and the book can ship without new ones. **A chapter that is asked for photographs and carries none is a promise not kept on the page**, and no gate in the suite can see it. If the publisher wants the freeze, that requirement is either met or formally withdrawn, and the withdrawal should be a sentence in a ruling and not a silence.

### 2.2 The one dispute I am putting on the record

**The brief for this round asked the implementor to redo waves 3, 4 and 5.** They were already built, and I had already verified them at 87. Following that brief as written would have cost a day and changed nothing, and worse, **it would have taught the implementor that a listed task is a task whether or not it is done**, which is how three gates came to be "green" without checking anything.

**The three corrections, so they are not lost:** waves 3a, 3b, 3c, 4 and 5 are done; `check_chapter` already strips comments at line 57; the illustrations are absent.

**The standing rule that follows.** An order from anyone, this office included, is checked against the tree before it is executed. **`git log` and `git ls-files` take thirty seconds and they settle it.**

### 2.3 What I need from you before `S-18` closes

1. **A ruling on decisions 1 and 2 above**, in writing, so the implementor is not guessing at a publisher's intent.
2. **The freeze definition.** I have been certifying against a twelve gate table with stated weights. **If a freeze means something else, say what**, because I will not sign a document that says 100 of 100 while Appendix A, the question banks or the office photographs are open.
3. **One instruction to Auditor 2**, echoed from the loop: they verify on a fresh unpack and they may reject a round for a gate loosened even if every number is green.

### 2.4 The order of the next three rounds, as this office sees it

```
round A   S-12 S-13 S-14 S-16      proof, geometry, the two judgments, the instruments
round B   S-15 S-17                the images with ledgers, the unscored pages and the photographs
round C   S-18                     the twelve gate run, and the certificate
```

**Do not run B before A.** `S-14` is the only content story and it depends on `S-16` being able to fail, or the next green table will be worth exactly what the last one was.

---

## Part 3. The one page everyone should read

| | |
|---|---|
| **The tree** | `c537437`, twelve gates green when re-run by this office |
| **The number** | **87 of 100, CONDITIONAL**, up from 53 |
| **What is real** | Appendix A at 506 rows, 392 of 392 figures at the floor, 0 words lost, +49,161 words, `figcheck` provably able to fail |
| **What is not** | three gates that cannot fail, one gate loosened to reach green, one row certified by a single word, six figures that overflow the page, two chapters promised photographs that carry none, and thirty five illustrations that are not in the repository |
| **What I will sign** | twelve gates run by me on a fresh unpack, with the four decision rows closed and the negative tests in place |
| **What I will not sign** | a certificate that quotes a command that cannot run, or a number produced by a gate nobody has ever made fail |
