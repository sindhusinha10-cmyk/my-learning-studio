# Kilo Code Prompt 03: Book Only Realignment and Immediate Repair Queue

Copy everything below the line to Kilo Code.

---

You are Kilo Code, implementor for Volume 4, Indian and Madhya Pradesh Economy, inside the MPPSC Book.

## Governing directive

Read `book/BOOK-ONLY-REALIGNMENT-01.md` and `book/CHAPTER-INVENTORY-01.tsv` before any implementation.

The project is a static book. Stop and do not start any Three.js, WebGL, GLB, GLTF, FBX, OBJ, Blend, mascot, character rig, skeletal rig, animation clip, video pipeline, sort visualizer, interaction visualizer, web viewer or application engine work.

Permitted work is limited to static manuscripts, static HTML book pages, SVG figures, tables, timelines, flowcharts, maps, graphs, print proof artefacts, evidence ledgers and audit scripts for static pages.

## Repository and branch

- Repository: `https://github.com/sindhusinha10-cmyk/mp`
- Working branch: `arena/861081c9-mp`
- Branch link: https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp
- Reviewer: Auditor 2
- Do not work on the planner or Polity implementor branch.
- Do not change an `auditor_status` value.
- Do not call your own work `ACCEPTED` or `FINAL`.

Fetch the branch and report the full remote head, local head and parent before you edit.

## Current measured baseline

At the Auditor 2 Book Only package `4da1fe9ac71e0707f93dbc08e11e44bef366ff1b`, as amended by the mediation commit carrying this prompt:

1. No 3D model, animation or video file was found in the MPPSC Book branches.
2. Economy has 0 accepted displays and 0 canonical chapter files.
3. `economy/book/src/01-macro-foundations.html` is a returned noncanonical prototype, not Chapter 01.
4. The controlled Economy source shelf is now 18 rows. The 18 manifest linked PDFs exist and their hashes match.
5. The audit tools now normalise backslash separators at read time. The manifest itself still uses backslashes, the duplicate PMF IAS file remains, OCR completion is unsupported and chapter mapping is incomplete.
6. The official GDP, CPI, IIP and WPI or PPI source pack remains pending. This no longer blocks conceptual drafting, but it does block verified data acceptance.
7. The examination inventory does not yet lock the official paper and key set.
8. Product stories remain 0 `DEV_DONE` and 0 accepted.
9. Auditor 2 mediation test baseline: the global audit reports `resource_rows=18 deposited=18`; strict mode exits 1 for 12 substantive incomplete book gates; `--allow-incomplete` exits 0; `SKU-SRC-01` scoped implementation exits 0 for deposited file and hash evidence; the unit suite passes 32 of 32. `SKU-EXAM-01`, `SKU-CH01` and `SKU-CH02` remain red.

Static HTML with `@media print` CSS and PDF proof is the approved canonical digital book surface. Do not add JavaScript runtime logic or dynamic DOM interaction to carry teaching content.

Rerun and report these commands without masking exits:

```text
python3 economy/work/speckit_unit_check.py --mode design
python3 economy/work/speckit_unit_check.py --unit SKU-SRC-01 --mode implementation
python3 economy/work/speckit_unit_check.py --unit SKU-EXAM-01 --mode implementation
python3 economy/work/speckit_unit_check.py --unit SKU-CH02 --mode implementation
python3 -m unittest discover -s economy/work/tests -v
python3 economy/work/audit_economy.py --allow-incomplete
python3 economy/work/audit_economy.py
git diff --check
git status --short
```

The red results are the initial failing tests. Do not weaken a checker in the return that needs its result.

## Immediate work order

### Task 1: repair `SKU-SRC-01` source evidence

Complete BKR-01 and the evidence parts of BKR-02 and BKR-03.

1. Replace every backslash in `economy/research/RESOURCE-MANIFEST-01.tsv` repository paths with a forward slash.
2. Identify the canonical PMF IAS file. Remove only the exact byte duplicate after proving the two hashes and byte counts are identical.
3. Recompute SHA 256 and byte counts for every deposited file from the pushed tree.
4. Verify title, author, publisher, edition, year and page count from opened title or copyright pages. Do not infer identity from a filename.
5. Record permitted use precisely. A coaching or compilation text is research and pattern reference only unless a canonical or official source independently verifies the fact.
6. Sample the text layer at the pages required by `resource_intake.py`. Replace the unsupported OCR `COMPLETED` claim with the measured state for each file.
7. Run OCR only where the sampled evidence requires it and retain the sample result.
8. Extract complete tables of contents. Map every relevant internal chapter to a display, station or subtopic, or record a no use reason.
9. Complete the four supplementary rows in `BOOK-TOC-COVERAGE-LEDGER-01.tsv`; blank audit and OCR fields are not permitted.
10. Deposit the governing official National Accounts, CPI, IIP and WPI or PPI releases and method material. Use the amended vintage position in `book/BOOK-ONLY-REALIGNMENT-01.md` section BKR-03.

The 18 row baseline is authorised and both audit tools now enforce it. Do not edit `audit_economy.py` or `speckit_unit_check.py` in this content return. Canonicalise the manifest data, remove the duplicate and submit the OCR, table of contents and chapter mapping evidence. Do not ask again for a baseline decision.

### Task 2: repair `SKU-EXAM-01` official source evidence

Complete BKR-04.

1. Deposit governing UPSC and MPPSC syllabi and notifications from official issuing authorities.
2. Inventory Prelims papers and keys by service, year, paper and key status.
3. Inventory Mains papers by service, year and paper.
4. Record exact missing documents and years instead of treating a compilation as coverage.
5. Keep the two coaching compilations as pattern reference only.
6. Do not create `PYQ_OFFICIAL` question rows in the source lock unit.
7. If the scoped checker still requires a `PYQ_OFFICIAL` row, report that as a checker and architecture conflict for Auditor 2. Do not fabricate the row and do not edit the checker in the same return.

### Task 3: batch draft the returned macro foundations file

The mediation unblocks chapter drafting. You may batch rework
`economy/book/src/01-macro-foundations.html` now as clean static print ready
HTML. Do not wait for the secondary IIP or PPI deposit before drafting
conceptual prose.

1. State in the return whether the material is being prepared for Architecture 06 Display 01, Display 02, or a split between them. Do not silently rename or count it as an accepted display.
2. Correct the base year treatment to the amended vintage position and identify every period, base, geography and release status.
3. Where an exact figure is not yet evidenced, use `[DATA: FY24-25 PENDING]` or an equally explicit marker naming the missing series and period. Do not invent a value.
4. Keep every claimed number tied to an opened official table or a clearly located source page. A placeholder cannot support a conclusion, ranking, trend claim or answer key.
5. Use static 16:9 macro concept carriers and 4:3 Mains structures only where the data form supports those ratios.
6. Report the file as an unaccepted draft slice. `DEV_DONE` requires the scoped chapter evidence; Auditor 2 acceptance remains separate.

### Task 4: Display 02 evidence preparation in parallel

Prepare the D1 evidence slice for `SKU-CH02` from deposited sources:

1. Return `economy/research/research-result/RR-18-ch02-d1-research.md` in the registered result format.
2. Map all 24 Display 02 subtopics to opened book chapters and official evidence.
3. Create candidate number rows only from opened official tables or clearly located source pages.
4. Research exact formulae, symbols, result units, worked examples and limits for the six stations.
5. Propose static figure forms only: accounting flow, waterfall, indexed line, coverage frame, revision ladder and district comparison where the evidence supports them.
6. Drafting may proceed in parallel under Task 3, but do not claim the chapter unit complete until the D1 evidence, D2 design, representation rows, asset specifications and scoped checks close together.

## Static chapter standard for later units

Every completed station must be readable without JavaScript and must print complete. It must carry syllabus mapping, structured explanation, exact data or legal evidence, a static carrier, worked treatment where applicable, fact or trap treatment, Prelims precision, Mains use, Hindi support where planned and a source register.

Raster images carry zero typography. Labels belong in SVG or HTML.

## Test, rework and retest loop

For every story:

1. Run the scoped check and record the red result.
2. Implement the smallest complete story slice.
3. Run the unit tool and scoped check.
4. Classify each failure as evidence, schema, code, design, asset or test defect.
5. Rework the responsible layer.
6. Retest from the first acceptance criterion.
7. Run the full unit test suite and both global audit modes.
8. Report structural failures separately from production incompleteness.

## Doubt rule

Stop the affected slice and ask Auditor 2 when:

1. A book identity, edition, licence or permitted use is unclear.
2. The returned macro foundations material cannot be mapped cleanly to Display 01 or Display 02 without changing Architecture 06.
3. An official release conflicts on base, period, geography, denominator or release status.
4. An official paper or key cannot be found for an in scope year.
5. A checker requires evidence that the governing unit forbids you to create.
6. D1 evidence requires a different static representation from the seed ledger.

Continue only on unaffected parallel evidence work. State the unit, story, file, row, locator, options and consequence.

## Return report

Append a new section to `economy/work/PROGRESS-REPORT.md`. Do not rewrite an Auditor section.

Report base and content commits, story IDs, files changed, hashes before and after, initial failing commands, each rework cycle, final scoped exits, full test exits, human source proof, counts before and after, exact doubts and the Auditor action requested.

Use `DEV_DONE`, `SUBMITTED FOR AUDIT` or `BLOCKED WITH EXACT MISSING ITEMS`. Never use `ACCEPTED` or `FINAL` for your own return.

Begin with Task 1 and Task 2. Run the Task 3 static draft and Task 4 evidence slice in parallel after the manifest path repair is staged. Chapter acceptance remains held; chapter drafting does not.
