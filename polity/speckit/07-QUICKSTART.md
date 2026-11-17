# Polity spec kit 07: quickstart, the daily loop

## 1. Six commands, every morning

```text
cd /home/user/mp && git fetch origin 'refs/heads/*:refs/remotes/origin/*'
git reset --hard origin/arena/edcf8c4f-mp
rm -rf /tmp/p && mkdir -p /tmp/p && git archive origin/arena/fee670f7-mp | tar -x -C /tmp/p
python3 tools/build_polity_stories.py --root /tmp/p
python3 tools/next_work.py --status
python3 tools/next_work.py --count 5
```

You now know how many units exist, how many are done, and which five are next.

## 2. One unit

```text
python3 tools/order_for.py --next --root <tree>      the order, generated from the ledger
   build what the row's carrier says, in the page it names
   run the row's test_command                       exit as the acceptance says
   python3 tools/census_built_surface.py --root /tmp/p/polity/book
   python3 tools/nodash.py                          exit 0
   git add -A && git commit -m "<story id>: what changed" && git push
```

## 3. One wave

```text
   all units of the wave pushed
   python3 tools/build_polity_stories.py --root /tmp/p     regenerate
   python3 tools/next_work.py --status                     the board
   python3 tools/tests/test_census_built_surface.py        exit 0
   bash tools/run_all_gates.sh                             exit 0
   the wave report: one line per story, command and exit, unpiped
```

## 4. The three signals, and what each means

| Signal | Meaning | Do this |
|---|---|---|
| `next_work.py` exit 0 | work exists today | take the units |
| `next_work.py` exit 3 | every story is DONE | regenerate; if still empty, the volume is finished and a certificate is due |
| `next_work.py` exit 2 | no ledger | run the story builder |
| `next_work.py` exit 4 | nothing open, some blocked | escalate; building cannot clear it |

## 5. What never happens

- You never ask what to work on next. The queue answers.
- You never edit the ledger. The generator writes it.
- You never mark a story done by hand. Regeneration removes a fixed finding.
- You never stop because a unit is blocked. Log it and take the next.

## 6. Where the files are

```text
polity/speckit/00-CONSTITUTION.md              the twelve clauses
polity/speckit/01-SPECIFICATION.md             17 requirements, 9 met, 8 open
polity/speckit/02-TECHNICAL-PLAN.md            the toolchain, ownership, fragility
polity/speckit/03-DATA-MODEL-AND-CONTRACTS.md  the ledger schema and markup contracts
polity/speckit/04-TASKS.md                     the waves and the refill loop
polity/speckit/05-TEST-AND-REGRESSION-PLAN.md  seven layers, the negative fixture rule
polity/speckit/06-QUALITY-AND-HUMAN-REVIEW.md  what a machine cannot certify
polity/speckit/07-QUICKSTART.md                this file
polity/speckit/STORY-LEDGER-01.tsv             281 stories, generated
```
