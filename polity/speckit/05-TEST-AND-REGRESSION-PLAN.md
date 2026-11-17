# Polity spec kit 05: test and regression plan

## 1. Seven layers

| Layer | Command | What it proves | Current |
|---|---|---|---|
| 1 schema | `python3 tools/tests/test_story_framework.py` | the ledger schema, the generator, the queue exits | to be run each wave |
| 2 unit | `python3 tools/tests/test_census_built_surface.py` | 19 cases: one clean pass, one seeded defect per check, threshold exemptions, isolation, exit 2 | **19 cases, 0 failures** |
| 3 gate | `bash tools/run_all_gates.sh` | twelve of twelve on the real tree | **EXIT 0** |
| 4 advisory | `python3 tools/census_built_surface.py --root polity/book` | ten checks on the live book | **10 fail, EXIT 1** |
| 5 parity | `python3 tools/blueprint_parity.py --root <tree>` | blueprint against served, per display | **16 mismatches, EXIT 1** |
| 6 probe | `python3 tools/probes/plate_exemption_probe.py --root <tree>` | the exemption clears only its own reason | **ACCEPTED, EXIT 1, open defect** |
| 7 human | sign off by slug | a plate is readable at 739.0 px and at 390 px | per plate, never batched |

## 2. The negative fixture rule

Every check has a defect it must catch, and the defect lives in a test file. The pattern that produced three real defects in one afternoon:

```text
write the check
write the fixture that must trip it
run the fixture            it must fail
run it on the clean tree   it must pass
run it on the real book    and read what it says
```

**Step five is the one that catches the check that skips pages.** A census was green on the suite and blind to twelve four label diagrams because it looked inside `<figure>` and the book wraps those sketches in `<div class="fm-sketch">`. A station regex was green and blind to 110 stations because the book numbers sections five ways.

## 3. Regression at every return

```text
python3 tools/tests/test_census_built_surface.py        EXIT 0
python3 tools/tests/test_story_framework.py             EXIT 0
bash tools/run_all_gates.sh                             EXIT 0
python3 tools/nodash.py                                 EXIT 0
python3 tools/build_polity_stories.py --root <tree> --check   EXIT 0, ledger current
git status --short                                      clean
```

**A return that turns its own check green and another check red is returned in full, not in part.**

## 4. What a test may never do

- Pass by skipping the tree it was pointed at.
- Compare a number with itself.
- Assert a count without naming the ruler.
- Treat an unreadable input as success. Exit 2 exists for that.
