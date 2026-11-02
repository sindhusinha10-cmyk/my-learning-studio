# Round 51 report: the Polity spec kit and the queue that refills

**Scope: Polity only.** Economy and English were not touched this round.

## 1. What was built

| # | File | What it is |
|---:|---|---|
| 1 | `polity/speckit/00-CONSTITUTION.md` | twelve binding clauses, the definition of done, the scope line |
| 2 | `polity/speckit/01-SPECIFICATION.md` | 17 requirements, each with a command, 9 met and 8 open |
| 3 | `polity/speckit/02-TECHNICAL-PLAN.md` | toolchain in run order, ownership table, five station id families, three fragility notes |
| 4 | `polity/speckit/03-DATA-MODEL-AND-CONTRACTS.md` | the fifteen column ledger schema, three markup contracts, the display to page map |
| 5 | `polity/speckit/04-TASKS.md` | seven waves, the unit loop, the refill rule, the blocker rule |
| 6 | `polity/speckit/05-TEST-AND-REGRESSION-PLAN.md` | seven layers, the negative fixture rule, the five return commands |
| 7 | `polity/speckit/06-QUALITY-AND-HUMAN-REVIEW.md` | four human reviews, the 11.00 px floor, the refusals |
| 8 | `polity/speckit/07-QUICKSTART.md` | six commands a morning, three signals, file map |
| 9 | `polity/speckit/README.md` | the entry point |
| 10 | `polity/speckit/STORY-LEDGER-01.tsv` | 281 stories, generated, 2 DONE and 279 open |
| 11 | `tools/build_polity_stories.py` | the generator, with `--check` drift detection |
| 12 | `tools/next_work.py` | the queue, exits 0, 2 and 3 with three different meanings |
| 13 | `tools/blueprint_parity.py` | blueprint against served, per display, 28 displays, 16 mismatches |
| 14 | `tools/tests/test_story_framework.py` | eight cases on the framework itself |
| 15 | `tools/census_built_surface.py` | **fixed**: the station regex now reads five id families, which recovers 110 stations the old ruler could not see |

## 2. Why the queue cannot run out

The ledger is derived from the book, not typed. `tools/next_work.py` prints the next units and exits 0 while work exists, exits 2 when the ledger cannot be read, and exits 3 only when every story is DONE. Exit 3 is the instruction to regenerate from the current tree, and regeneration reads the served pages again. So a fixed defect removes its own row, a new defect adds one, and the queue can only empty when the surface is genuinely clean.

## 3. Measure and command, each unpiped

```text
python3 tools/tests/test_story_framework.py              8 cases, 0 failures        EXIT 0
python3 tools/tests/test_census_built_surface.py        19 cases, 0 failures        EXIT 0
python3 tools/build_polity_stories.py --root /tmp/p51 --check
                                                         ledger current, 281 rows    EXIT 0
python3 tools/next_work.py --status                      281 stories, 2 done, 279 open EXIT 0
python3 tools/blueprint_parity.py --root /tmp/p51        28 displays, 16 mismatches  EXIT 1
python3 tools/census_built_surface.py --root /tmp/p51/polity/book
                                                        10 checks, findings         EXIT 1
bash tools/run_all_gates.sh   (in the extracted tree)   twelve of twelve GREEN      EXIT 0
python3 tools/nodash.py                                  no dashes on served surfaces EXIT 0
```

## 4. Open state carried in this report, not hidden behind it

1. **279 open stories.** 121 of them are sections with nothing to look at, 44 are pages with no reveal, 35 are provenance and fact cards, 34 are raster and scene plates, 26 are structural lists, 16 are blueprints, 3 are correctness defects, and the rest follow in wave order.
2. **Blueprint parity is 16 of 28.** Twelve displays match. The rest are stale or have no blueprint at all, and display 01 is served short by one station.
3. **One duplicate anchor** on `24-non-constitutional-bodies.html`, `s23-17` twice. It is W1 because a wrong anchor outranks a missing picture.
4. **Twenty counts without a base** remain, and `check_units.py` exits 0 while reporting them. The story names the number to drive to zero, not the exit code.
5. **The plate exemption is still ACCEPTED**, so the probe exits 1 and a banned raster can still pass a gate.

## 5. What is not claimed

This round does not claim the volume is complete, does not claim a certificate, and does not claim the figures are signed. A figure is accepted when a person has seen it at its own rendered measure and signed off by slug, and that has not happened for any new plate this round.
