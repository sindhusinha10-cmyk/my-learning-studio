# Polity spec kit: the entry point

**Scope: Polity only.** Economy and English are out of scope for this kit and are not mentioned again below.

This folder holds the whole plan for Volume 1 and the machinery that keeps the plan from running out. It is small on purpose: eight documents and one generated ledger.

## 1. Read in this order

| File | What it answers |
|---|---|
| `00-CONSTITUTION.md` | the twelve clauses that bind every unit, and what "done" means |
| `01-SPECIFICATION.md` | 17 requirements, each with a command; 9 met, 8 open |
| `02-TECHNICAL-PLAN.md` | the toolchain, the ownership table, the known fragility |
| `03-DATA-MODEL-AND-CONTRACTS.md` | the ledger schema and the markup contracts |
| `04-TASKS.md` | the seven waves and the loop that refills the queue |
| `05-TEST-AND-REGRESSION-PLAN.md` | seven test layers and the negative fixture rule |
| `06-QUALITY-AND-HUMAN-REVIEW.md` | what a machine cannot certify |
| `07-QUICKSTART.md` | six commands a morning, one unit at a time |
| `STORY-LEDGER-01.tsv` | **822 authorised stories**, generated, never hand edited; 40 historical W7 interaction rows are preserved in `W7-INTERACTION-EXCLUSION-01.tsv` and excluded under the Book Only mediation |
| `08-AMENDMENT-01-STORY-AS-UNIT.md` | the unit is the station, four states, blockers, and a generated order |

## 2. The numbers today

```text
served pages            44 chapters and back matter, plus 2 redirect stubs
stations                436 across five id families
stories                 822 authorised, 789 open, 2 accepted and 31 blocked; W7 interaction work excluded
blueprints              29 files, 28 of 28 displays in parity, plan checks clean
requirements met         9 of 17
gates                    12 of 12 green on the implementor branch
```

## 3. The one habit

```text
python3 tools/order_for.py --next --root <tree>
```

Take the unit it names, in the order it prints. Run the command it prints. Commit. Regenerate the ledger. Repeat. **The queue is derived from the book, so it cannot run out while the book is unfinished.**

## 4. The four exit codes that run this project

| Exit | From | Meaning |
|---:|---|---|
| 0 | `next_work.py` | work exists today |
| 2 | `next_work.py` | the ledger cannot be read, so nothing may be claimed |
| 3 | `next_work.py` | every story is accepted, so regenerate and re-measure |
| 4 | `next_work.py` | nothing open and some blocked, so escalate: building cannot clear it |
| 1 | `census_built_surface.py`, `blueprint_parity.py` | findings exist, which is the normal state until the last wave |

**Nothing in this kit is signed off on a feeling. Every claim carries a command, an exit code and the tree it ran against.**
