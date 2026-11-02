# Volume 4 Economy Quickstart

## 1. Read in this order

1. `economy/blueprints/FINAL-ARCHITECTURE-06.md`
2. `economy/speckit/00-CONSTITUTION.md`
3. `economy/speckit/01-SPECIFICATION.md`
4. `economy/work/GSD-ROADMAP-01.md`
5. The chapter coverage plan for the assigned display
6. The station rows in the data, mathematics, fact, representation, current, question and asset ledgers

## 2. First commands

```text
git fetch origin --prune
git rev-parse HEAD
git status --short
python3 economy/work/audit_economy.py --allow-incomplete
python3 -m unittest discover -s economy/work/tests -v
```

## 3. First work queue

1. WU-E0: deposit briefs and books.
2. WU-E0X: deposit or inventory official examination sources.
3. RR-01 to RR-16: ingest cross cutting research.
4. RR-18: complete Display 02 chapter D1 research.
5. Display 02 D2 lock and gold story tests.
6. `KC-E02`: build and report Display 02.

## 4. Completion claim

Use `DEV_DONE` or `SUBMITTED FOR AUDIT`. Only Auditor 2 may use `ACCEPTED`.
