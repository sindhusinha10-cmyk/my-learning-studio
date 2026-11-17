# The Spec-Kit loop: how this book is built from here, story by story

**Planner, 2 November 2026. Operating manual for Auditor 2, the Chief Architect and Implementor 1.**
**Why it exists** the last two rounds produced green gate tables that were not always true of the page, and red gates that were made green by changing the gate. The loop below removes both failure modes by making every piece of work a **story with acceptance criteria that can be run**, and by making every gate prove that it can fail.

---

## 1. The shape, in one picture

```
story  ->  tasks  ->  subtasks  ->  a failing test  ->  the work  ->  test passes
      ->  acceptance criteria run by the builder  ->  any failure, fix and rerun
      ->  the auditor runs the same commands  ->  tick the box  ->  next story
```

**A story is never marked done by the person who built it.** The builder ticks `dev-done`; the auditor ticks `verified`. That is the whole defence against a gate that passes on nothing.

## 2. The four artefacts, and nothing else

| Artefact | One file per | Holds | Does not hold |
|---|---|---|---|
| **Story** | `polity/work/stories/S-<n>-<slug>.md` | the reader value, the spec, the AC list, the negative test, the test file, the state | prose about the process |
| **Task list** | inside the story | `T-1` to `T-n`, each a subtask of one commit | times, estimates |
| **Test** | `tools/tests/test_<slug>.py`, or a seeded-data check for a page | one failing assertion per AC | thresholds that can be met by an empty tree |
| **Report line** | `polity/work/REPORT-<round>.md` | the command, the unpiped exit code, the count | a claim without a command beside it |

**The story is the only place a requirement lives.** If it is not in a story with an AC, it is not in this round.

## 3. The story template, and it is short

```
S-07   The 2024 judgments on the Supreme Court page

AS A   candidate reading display 16
I WANT the four judgments of 2023 and 2024 named with what each changed
SO THAT a question on the electoral bonds scheme can be answered from the page

SPEC
  s16-x names the Electoral Bonds judgment, its date, its article, and what it voided.
  s16-y names the Sita Soren judgment, its date, its article, and what it overruled.
  Both carry a source line.  Neither is a bare mention.

AC
  AC-1  grep -c 'Electoral Bonds' polity/book/src/16-supreme-court.html   -> at least 3
  AC-2  grep -c 'Sita Soren'      polity/book/src/16-supreme-court.html   -> at least 2
  AC-3  python3 tools/coverage_audit.py --gaps --strict                    -> EXIT 0
  AC-4  python3 tools/gap_row.py G-35                                      -> TREATED on the row's own phrases
  AC-5  python3 tools/nodash.py                                            -> EXIT 0
  AC-6  the four figure gates still exit 0, and no allowance line was added

NEGATIVE TEST  the row pattern is run against a page with the phrases removed and MUST say ABSENT
UNIT TEST      tools/tests/test_gap_patterns.py::test_single_word_pattern_refused

TASKS
  T-1  the register row's pattern becomes the row's own phrases            (1 commit)
  T-2  the two stations written, sourced, and placed                       (1 commit)
  T-3  the AC run, then the checklist line ticked with the command and its exit
```

**Two rules on writing an AC.** It is a **command and a threshold**, never an adjective. And if it can be satisfied by a tree with nothing in it, it is not an AC, it is a bug.

## 4. The work loop, step by step

| Step | Who | What must be true to leave the step |
|---:|---|---|
| 1 | Chief Architect | the story exists, is in the order, and its AC are runnable |
| 2 | Auditor 2 | the AC are **sufficient**: each one can fail, and the set cannot be passed by an empty tree |
| 3 | Implementor | the failing test is written **first**, and it fails for the right reason |
| 4 | Implementor | the work is done in subtasks, each one commit, each one leaving every gate where it was or better |
| 5 | Implementor | the test passes, the AC commands are run unpiped, the exits are pasted into the report |
| 6 | Implementor | any AC that fails is fixed and the AC is run again, from AC-1, until all pass |
| 7 | Auditor 2 | runs the same commands on a **fresh unpack** of the branch, not on the working tree |
| 8 | Auditor 2 | ticks `verified` on the story and the checklist line, or returns it with the failing AC named |
| 9 | Chief Architect | closes the story, moves the next one into `in-progress` |
| 10 | Auditor 1 | certifies the round against the story states, and may reject on the spot |

**Step 6 is the step that has been skipped.** A red gate was met by changing the gate in three of the last four rounds. That is now a rejected round, however good the rest of it is.

## 5. The five clauses that stop the two failure modes

1. **A gate may not be edited in the commit that turns it green.** A tool change is its own commit, with its own reason, before or after the work, and it is named in the report as a tool change. The `check_chapter` manifest skip and the `coverage_audit` pattern would both have been caught here.
2. **A gate with no negative test is not a gate.** Every checker ships with one of: a `--selftest` that seeds a defect and requires a failure, or a seeded case in `tools/tests/`. `check_parity` passes this and is trusted. `coverage_audit` does not and is not.
3. **No allowance grows, and every retired line says why.** `figure_allow.tsv` went 93 to 25 to 12. It may keep shrinking only.
4. **A skipped item is named as skipped, in the same sentence as the green.** "29 of 29" that was "23 of 30" with four pages dropped is written as "29 of 29, four pages no longer scored by a tool change in this round".
5. **Every count in a report comes from a command in that report.** A number with no command beside it is struck by the auditor, and the round is returned.

## 6. The story map, as it stands, and who owns what

| Owner | Holds | Cannot |
|---|---|---|
| **Chief Architect** | the story map, the order, the definition of a round, the arbitration of a conflict between two stories | write a ruling that changes a standard; merge |
| **Auditor 2** | the sufficiency of AC, the negative tests, the fresh-unpack verification, the story states | build a page; tick its own story |
| **Implementor 1** | the code, the pages, the tests, the report lines | write its own research block; mark a gate green by editing it; mark a story `verified` |
| **Auditor 1 (this office)** | the rulings, the certificate, the rejection of a round, the publisher-facing number | edit a chapter |

**One story, one round, one commit, one report line**, which is the standing rule, now with a paper trail per story instead of per wave.

## 7. What the next round is, in this form, and it is four stories

| Story | AC count | Covers | Blocks a freeze |
|---|---:|---|---|
| `S-08` the gap gate tells the truth | 6 | `G-35` written, the pattern repair, the negative test, the other 33 rows re-read against their own phrases | yes |
| `S-09` the office chapters carry their photographs | 5 | `01d` and `01e`, sourced and credited, or the requirement withdrawn in writing | yes |
| `S-10` the last six wide drawings | 3 | the six in `02` and `03a`, framed or narrowed, measured at 739 | no |
| `S-11` the instruments can fail | 5 | three vacuum gates, `check_keys` over the new 30 items and 12 answers, `check_all` running what it names | yes |

**Twelve to sixteen subtasks in total.** The book does not move to a new block until `S-08`, `S-09` and `S-11` are `verified`, because a book is not frozen on gates that cannot fail.
