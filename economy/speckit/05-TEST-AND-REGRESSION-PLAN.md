# Volume 4 Economy Test and Regression Plan

## 1. Test ownership

Kilo Code is developer and regression tester. Kilo writes or runs the test first, records the failing result, implements, reruns and reports the unpiped exit codes.

Auditor 2 reruns the same commands at the pushed commit. A local pass that Auditor 2 cannot reproduce is not acceptance.

## 2. Test layers

| Layer | Purpose | Examples |
|---|---|---|
| Unit | One rule or function | Question class validation, formula calculation, ID parser |
| Schema | Ledger shape and cross references | 624 subtopics, 936 assets, 182 stories |
| Acceptance | User story outcome | Station packet closes with evidence, current, visual and exam links |
| Regression | Earlier accepted work stays true | Harness, link check, figure floor, source counts |
| Render | Reader behaves as a book | Phone, print, no script, keyboard and broken asset checks |
| Performance | Reader remains usable | Page weight, image weight, build repeatability |
| Creative | Representation is specific and better than a generic carrier | Human review by asset and station |

## 3. Required commands

From the repository root:

```text
python3 economy/work/audit_economy.py --allow-incomplete
python3 -m unittest discover -s economy/work/tests -v
git diff --check
git status --short
```

At a claimed complete milestone:

```text
python3 economy/work/audit_economy.py
```

Chapter and build specific commands are added to the story report when the production build tools exist.

## 4. Negative fixtures

Every gate needs a seeded failure. The minimum fixture set is:

1. A PYQ row without an official paper locator.
2. A model question without MOD in its ID.
3. A current model without a current evidence ID.
4. A completed Tier A answer with font status instead of genuine ink.
5. A verified current row without source or review date.
6. A proofed visual row without built counts.
7. A research result with no station home.
8. An asset request with no chapter anchor.
9. A formula row marked researched without a worked example.
10. A myth card with no documented trap evidence.

## 5. Acceptance loop

```text
Run AC-1 to AC-n
-> If any criterion fails, record the exact failure
-> Analyse cause: evidence, design, code, asset or test defect
-> Fix the smallest responsible layer
-> Rerun from AC-1
-> Rerun regression
-> Mark DEV_DONE only when all pass
-> Auditor 2 reruns and marks ACCEPTED or PATCH REQUIRED
```

A test defect is fixed in a separate commit with its own negative case. It is not corrected silently inside a content return.

## 6. Regression report fields

Every return reports:

- Base, content and report commits.
- Story IDs changed.
- Unit test count and result.
- Acceptance criteria passed and failed by ID.
- Regression commands and unpiped exits.
- Schema counts before and after.
- Source and built figure and raster counts.
- Performance result where reader output changed.
- Creative review changes.
- Known gaps and next parallel tasks.

## 7. Scoped SpecKit unit tests

Design mode validates the catalogue:

```text
python3 economy/work/speckit_unit_check.py --mode design
```

Implementation mode is the positive command for one unit:

```text
python3 economy/work/speckit_unit_check.py --unit SKU-CH02 --mode implementation
python3 economy/work/speckit_unit_check.py --unit SKU-CH02 --station E02-S1 --mode implementation
```

The minimum seeded battery now also includes a mixed geography computed ratio, a table whose values exceed its declared number IDs, a descendant value under an exempt element, expired number and current rows, a formula row without exact formula fields, a fact verdict without a source page and a product story rebound to the allow incomplete command alone.

A negative fixture passes as a test only when the scoped checker exits non zero for the seeded reason and the clean completed unit exits zero.
