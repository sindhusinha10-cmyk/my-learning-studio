# Volume 4 Economy Quickstart

## 1. Read in this order

1. `economy/blueprints/FINAL-ARCHITECTURE-06.md`
2. `economy/blueprints/ARCHITECTURE-06-AMENDMENT-02-SPECKIT-UNITS-AND-CARRIERS.md`
3. `economy/blueprints/ARCHITECTURE-06-AMENDMENT-03-DISPLAY-AND-EXAMINATION-REMAP.md`
4. `economy/speckit/00-CONSTITUTION.md`
5. `economy/speckit/01-SPECIFICATION.md`
6. `economy/speckit/UNIT-INDEX-01.md`
7. The assigned file under `economy/speckit/units/`
8. `economy/work/GSD-ROADMAP-01.md`
9. The chapter blueprint or coverage plan for a chapter unit
10. The station rows in the data, mathematics, fact, representation, current, question, term and asset ledgers

## 2. First commands

```text
git fetch origin --prune
git rev-parse HEAD
git status --short
python3 economy/work/speckit_unit_check.py --mode design
python3 economy/work/audit_economy.py --allow-incomplete
python3 -m unittest discover -s economy/work/tests -v
```

## 3. First work queue

1. `SKU-CTRL-01`: independent seeded rerun of the control patch.
2. `SKU-SRC-01`: deposit books, briefs and the official priority pack.
3. `SKU-EXAM-01`: deposit or precisely inventory official examination sources.
4. `SKU-RES-01`: ingest RR-01 to RR-16.
5. Chief sprint D1 slices: `SKU-CH01` through RR-17 and `SKU-CH02` through RR-18.
6. `SKU-CH01` and `SKU-CH02` D2 locks and scoped story tests.
7. `SKU-CH01` and `SKU-CH02` D3 and D4, one display per return.

For one unit, run its design check first and its implementation check before coding. The initial red implementation result is the failing test.

## 4. Completion claim

Use `DEV_DONE` or `SUBMITTED FOR AUDIT`. Only Auditor 2 may use `ACCEPTED`.
