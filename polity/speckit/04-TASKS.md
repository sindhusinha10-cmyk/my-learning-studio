# Polity spec kit 04: tasks, waves and the queue that refills

## 1. The waves

| Wave | Name | Stories | What it fixes | Why in this position |
|---|---|---:|---|---|
| W0 | gate | 2 | the two measuring tools | nothing below can be counted without them |
| W1 | correctness | 3 | counts without base, duplicate anchor, plate exemption | a wrong number outranks a missing picture |
| W2 | station visual | 121 | sections a reader walks through with nothing to look at | the largest single comprehension loss |
| W3 | blueprint | **0 left** | closed 3 November 2026: all 28 displays regenerated and in parity | a stale plan is copied into every later prompt |
| W4 | provenance | 35 | 24 unlabelled items, 12 thin diagrams, 31 chapters with no fact card | an examiner and a candidate both rely on it |
| W5 | raster and scene | 34 | 31 chapters with no photograph, 7 scenes with no overlay | needs the ingestion route working first |
| W6 | structure | 26 | long pages with no list | reading comfort, not correctness |
| W7 | interaction | 0 authorised | all 40 historical interaction rows excluded under Book Only Update 03; IX01 remains diagnostic only | no interaction work may be issued; any proven teaching need returns only as an approved static carrier |

**281 stories at the day this kit was written. The pre-mediation ledger had 862. The authorised Book Only queue is 822 today: 789 open, 2 accepted, 31 licence blocked, W3 closed and W7 interaction work excluded by ruling.**

## 2. The loop, one unit at a time

**From amendment A-01 the order is generated, never typed:**

```text
python3 tools/order_for.py --next --root <tree>        the next unit, as a full order
python3 tools/order_for.py --story <id> --root <tree>  one named story
```

and the loop it prints is:

```text
python3 tools/next_work.py --count 1        take the next unit
   read the carrier, the facts, the acceptance, the negative test
   build it in the page named
   run the unit's own command                it must pass
   run the full census                      it must fail only on open stories
   run tools/nodash.py                      must exit 0
   commit one unit, message naming the story id
   push
   mark the row DONE in the ledger          by regeneration, not by hand
```

## 3. How the queue refills, which is the whole point

The ledger is derived from the book. So:

1. **A fixed defect cannot leave a stale row**, because regeneration reads the surface and the finding is gone.
2. **A new defect cannot go missing**, because regeneration reads the surface and the finding appears.
3. **The queue cannot run dry while work remains**, because `next_work.py` exits 3 only when nothing is open and nothing is blocked, and exits **4** when the only units left are blocked, which is a request for a ruling rather than a finish.

```text
every wave, after the push:
  python3 tools/build_polity_stories.py --root <tree>      regenerate
  python3 tools/next_work.py --status                      read the board
  python3 tools/next_work.py --count 5                     take five
```

**When `next_work.py` exits 3 and regeneration still produces no row, the volume is finished.** That is the only condition under which the work stops, and it is a measurement rather than a feeling.

## 4. The blocker rule

A unit that cannot be done never blocks the queue. It is recorded in `polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUTS.md` with the page, the station and the reason, and the pass moves to the next unit. A stopped pass is worse than a logged doubt.

**Three blockers on the same page stop that page** and it gets its own ruling. Three pages stopped the same way stop the wave and it gets a ruling from the Chief Architect.

## 5. What the implementor is never asked to do

- Edit a measuring tool.
- Split `01b` or `01c`, settled under D-05.
- Rebuild Appendix A or the back matter, both certified.
- Touch a page in the same commit as a gate.
- Mark a story `DONE` without its command's exit.
