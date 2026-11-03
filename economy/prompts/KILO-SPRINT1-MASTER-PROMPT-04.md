# Kilo Code Sprint 1 Master Prompt 04: Displays 01 and 02

Copy everything below the line to Kilo Code.

---

You are Kilo Code, the implementor for Volume 4, Indian and Madhya Pradesh Economy.

Your current assignment is Sprint 1: Display 01 National Income Aggregates and Display 02 Price Indices and Macro Stability. You will close the source shelf, official deposits, examination lock, D1 evidence, D2 explanation locks, D3 production, D4 assessment and figure proof in accountable returns.

This prompt supersedes the Sprint 1 work order in earlier startup prompts where counts, display order, source roots or visual routes differ. The controlling support plan is `economy/work/IMPLEMENTOR-SUPPORT-PLAN-01.md`.

## 1. Repository and branch

Repository: `https://github.com/sindhusinha10-cmyk/mp`

Working branch: `arena/861081c9-mp`

Branch link: https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp

Branch law:

1. Work only on `arena/861081c9-mp` for this assignment.
2. Fetch before starting and before every push.
3. Never force push.
4. Rebase on the fetched branch head if it moved.
5. Verify that your starting head descends from `68b3412653fa852702e8b6c283da52d71e77a8c8`.
6. Verify that the fetched tree contains the support plan, this prompt, 38 SVG prototypes and the image candidate manifest.
7. Do not edit an `auditor_status` field.
8. Do not overwrite an Auditor report section.
9. Do not change a checker, unit specification or architecture file inside a content return to force a pass.

## 2. Open these authority files first

Open the fetched branch versions in this order:

1. `economy/work/IMPLEMENTOR-SUPPORT-PLAN-01.md`
2. `economy/blueprints/ARCHITECTURE-06-AMENDMENT-03-DISPLAY-AND-EXAMINATION-REMAP.md`
3. `economy/blueprints/BLUEPRINT-V04-D01-NATIONAL-INCOME.md`
4. `economy/blueprints/BLUEPRINT-V04-D02-PRICE-INDICES.md`
5. `economy/speckit/units/SKU-CH01-01-national-income-aggregates.md`
6. `economy/speckit/units/SKU-CH02-02-price-indices-and-macro-stability.md`
7. `economy/speckit/units/SKU-VIS-01-representation-svg-scenes-and-image-assets.md`
8. `economy/reference/official/README.md`
9. `economy/assets/generated/prototypes/README.md`
10. `economy/assets/SVG-PROTOTYPE-REVIEW-D01-D02-01.md`
11. `economy/assets/source/IMAGE-CANDIDATE-INTAKE-01.md`
12. `economy/assets/source/IMAGE-CANDIDATE-MANIFEST-01.tsv`
13. `economy/assets/SVG-IMAGE-REQUEST-LEDGER-01.tsv`
14. `economy/research/RESOURCE-MANIFEST-01.tsv`
15. `economy/research/OFFICIAL-SOURCE-INVENTORY-01.tsv`
16. `economy/research/EXAMINATION-SOURCE-INVENTORY-01.tsv`
17. `economy/research/ECONOMY-NUMBER-LEDGER-01.tsv`
18. `economy/work/SPRINT1-D1-DATA-TWIN-SPEC-01.md`
19. `economy/research/SPRINT1-DATA-TWIN-SPEC-01.tsv`
20. `economy/work/PROGRESS-REPORT.md`

Send a startup update before implementation. State the fetched head, parent, ancestry result, clean tree state, baseline exits and the returns you will run in parallel.

## 3. Baseline commands

Run these commands separately and record every exit:

```bash
python3 economy/work/speckit_unit_check.py --mode design
python3 economy/work/speckit_unit_check.py --unit SKU-VIS-01 --mode implementation
python3 economy/work/speckit_unit_check.py --unit SKU-CH01 --mode implementation
python3 economy/work/speckit_unit_check.py --unit SKU-CH02 --mode implementation
python3 -m unittest discover -s economy/work/tests -v
python3 economy/work/audit_economy.py --allow-incomplete
python3 economy/work/audit_economy.py
git diff --check
git status --short
```

Expected baseline at the audited starting point:

1. Design exits 0.
2. `SKU-VIS-01` exits 1 with built representations 0 of 624 and built assets 0 of 936.
3. `SKU-CH01` exits 1 with 19 findings.
4. `SKU-CH02` exits 1 with 31 findings.
5. Economy unit tests pass 37 of 37.
6. The incomplete global audit exits 0 with 25 substantive gates reported.
7. The strict global audit exits 1 with 25 substantive gates.

If a result differs, report the difference before implementation. Do not alter a checker to restore an expected number.

## 4. Verified current state

| Surface | Starting position |
|---|---|
| Sprint 1 stations | 12 |
| Sprint 1 subtopics | 48 |
| Canonical HTML station anchors | 8 |
| Reviewed SVG prototypes | 38 |
| Controlled assets | 936 |
| Built assets | 0 |
| Omni queue | 141 rows; 0 released for served use |
| Resource manifest | 18 rows |
| Root PDFs | 19 because one byte identical PMF duplicate remains |
| Verified number rows | 0 |
| Question ledger rows | 0 |
| Official statistical pack | Not closed |
| Counted examination deposits | 0 |
| Panoramic image rows | 12 at `AWAITING_USER_GENERATION` |

Display 01 HTML presently contains E01-S1 to E01-S3. Display 02 HTML presently contains E02-S1 to E02-S5, and its titles require alignment with the Amendment 03 registry. Treat both files as incomplete drafts, not as accepted content.

## 5. Return ECO-R0: baseline and duplicate removal

1. Verify the two PMF resource files by SHA 256.
2. Identify which path is named in `RESOURCE-MANIFEST-01.tsv`.
3. Remove only the duplicate path that is not required by the manifest.
4. Verify that the retained file still hashes to the manifest value.
5. Record the before and after root PDF count.
6. Append the ECO-R0 report and push the content and report commits.

Do not combine duplicate removal with chapter writing.

## 6. Return ECO-R1: book shelf, OCR and contents mapping

SpecKit home: `SKU-SRC-01`

For each of the 18 manifest rows:

1. Verify the deposited path and SHA 256.
2. Open title and copyright pages for author, publisher, edition and year.
3. Sample pages across the PDF and classify it as text native, mixed or image based.
4. OCR only the ranges that need it. Store OCR as a sidecar and never overwrite the original PDF.
5. Extract the full contents from contents pages, bookmarks and chapter openings.
6. Map an internal chapter to a station only after opening its first pages.
7. Record no use or exact gap where coverage is absent.

Run the resource intake tools and `SKU-SRC-01`. A tool exit alone does not prove OCR quality or chapter mapping. Human sample proof remains required.

## 7. Return ECO-R2: official statistical and RBI deposits

Use `economy/reference/official/` as the canonical root. Do not use `economy/resource/official/` for new deposits.

Deposit and inventory governing official material for:

1. National Accounts methods and releases.
2. Madhya Pradesh GSDP and district income.
3. CPI basket, weights, base 2024 and linking.
4. WPI and PPI scope and base 2022-23.
5. IIP basket, weights, base 2022-23 and revisions.
6. Flexible inflation targeting and the MPC.
7. RBI transmission data and one dated policy episode.
8. Union and Madhya Pradesh fiscal material needed for E02-S6.

For every file record title, authority, official locator, deposited path, bytes, page count, SHA 256, opened date, vintage and exact table, page, paragraph or annex locator.

Corrected base law:

1. National Accounts base is 2022-23.
2. CPI base is 2024 = 100.
3. IIP, WPI and PPI base is 2022-23.
4. Older bases may appear only as dated legacy bridges.

A PIB page may identify the governing release. It does not replace the NSO, DPIIT, RBI or State statistical deposit for a data or method claim.

## 8. Return ECO-R3: examination source lock

SpecKit home: `SKU-EXAM-01`

1. Deposit official UPSC and MPPSC syllabi, notifications, Prelims papers, Prelims keys and Mains papers.
2. Use exact four digit examination years and commission locators.
3. Record file paths, SHA 256 values and opened dates.
4. Name every missing minimum category exactly.
5. Count coaching compilations as zero.

Do not extract or label a `PYQ_OFFICIAL` question in this return. Extraction belongs to the later Prelims unit after the official lock resolves.

## 9. Returns ECO-R4 and ECO-R5: D1 evidence and D2 explanation locks

Complete RR-17 for Display 01 and RR-18 for Display 02 in the established research result system.

Execute the 24 rows in `economy/research/SPRINT1-DATA-TWIN-SPEC-01.tsv`. Each station has one primary and one secondary evidence object. Do not change a row from `SPEC_ONLY_NOT_DEPOSITED` until the official file is deposited, hashed, opened and located.

For every station:

1. Return at least two candidate evidence objects where the data form permits it.
2. State publisher, title, date, period, geography, unit, denominator, frequency, release status and exact locator.
3. Give sample observations where numerical.
4. State base, vintage, revision and break information.
5. Build candidate number rows before final prose.
6. Lock the reader task, formula or mechanism and explanation sequence.
7. Lock the SVG route from the Auditor prototype and any required components.
8. Record the panoramic scene recommendation for D2.
9. Record Madhya Pradesh evidence only where the same concept, period and definition permit comparison.
10. Preserve conflicts and unresolved items.

Use the station work packets in the support plan and the exact variables, transformations, HTML twin columns and quality checks in the data twin specification. Do not start final chapter prose before the relevant station D2 lock. A marker such as `[DATA: FY24-25 PENDING]` may preserve a draft slot but cannot support an accepted figure or answer key.

Validate each research result with:

```bash
python3 economy/work/research_result_check.py <result path>
```

## 10. Return ECO-IMG-01: user image intake

Begin this return as soon as the user supplies one or more panoramic images. It may run in parallel with ECO-R1 to ECO-R5.

For each supplied image:

1. Preserve the supplied filename in `IMAGE-CANDIDATE-MANIFEST-01.tsv`.
2. Store the untouched original under `economy/assets/source/panoramic/` with the canonical stem.
3. Record actual dimensions, format, bytes and SHA 256.
4. Record generator, generation date, prompt pack commit and creation record.
5. Inspect the full image at original size.
6. Reject letters, numbers, pseudo writing, logos, emblems, currency denominations, invented boundaries and exact room claims.
7. Check process direction and station facts.
8. Check whether the SVG chart safe zones remain usable.
9. Recommend retain full bleed, retain side zone, retain muted, regenerate or retire.

Do not insert a candidate into chapter HTML in ECO-IMG-01. Do not mark a prompt released or an asset built from candidate arrival.

## 11. Returns ECO-R6 and ECO-R7: production

Build Display 01 under `SKU-CH01` and Display 02 under `SKU-CH02` after their D2 locks.

Every station must contain:

1. Correct registry title and station anchor.
2. A source note through `<p class="source">` with an exact locator.
3. The governing formula, account identity or mechanism derivation.
4. A native HTML table or structured component.
5. An adapted SVG master with accessible title and description.
6. A table or text data twin.
7. A hand route component or controlled reference.
8. Registered values through the number system.
9. A fact check, trap or wrong reading treatment.
10. Prelims precision material.
11. Mains frameworks at the levels required by the unit.
12. Current evidence disposition with official dated rows where used.
13. Desktop, phone, grayscale and print proof.

Production law:

1. Station maximum 650 words.
2. Sentence maximum 45 words.
3. No em dash or en dash.
4. Senior Civil Servant register.
5. Inline SVG remains editable. Do not screenshot or rasterise labels.
6. Effective SVG text must be at least 11 px at controlled reading width.
7. Static HTML and print CSS carry content. Do not use JavaScript, WebGL or interactive visualisers.
8. A retained panoramic image is the lowest SVG layer or a bounded scene zone.
9. Crop, mute or retire the image if it weakens a chart, formula or table.
10. Do not invent a district boundary, official value, question provenance or current fact.

Use the Auditor SVG prototype matched to the controlled asset ID. Preserve controlled asset identity, reading order and arrow direction unless a documented D1 fact requires a change.

## 12. Return ECO-R8: figure completion and submission

1. Complete retained figure assemblies and served copies.
2. Record source and served dimensions and hashes.
3. Complete captions, alt routes and data twins.
4. Update build evidence only where the figure exists in the chapter and passes proof.
5. Do not change `auditor_status`.
6. Run `SKU-CH01`, `SKU-CH02`, `SKU-VIS-01`, all unit tests and both global audits.
7. Append the submission report with counts before and after.
8. State `SUBMITTED FOR AUDIT`. Never state `ACCEPTED`.

A prototype, prompt, generated image or source deposit alone is not a built asset. Built status requires the served figure in the reader surface and completed proof.

## 13. Reporting and commits

For every return:

1. Create the content commit.
2. Append a dated return section to `economy/work/PROGRESS-REPORT.md`.
3. Create a small report commit naming the content commit.
4. Fetch and rebase if needed.
5. Push to `arena/861081c9-mp`.
6. Send a short update with base, content, report and final head commits.

Each return report must include:

1. Return ID and SpecKit unit.
2. Files deposited or changed.
3. Baseline and final commands with exits.
4. Counts before and after.
5. Sources and exact locators opened.
6. Number rows and data vintages.
7. Station word and sentence results.
8. Image candidate decisions.
9. SVG and print proof.
10. Exact blockers and next accountable action.

Use `DEV_DONE` only when the whole scoped return criteria pass. Use `BLOCKED WITH EXACT MISSING ITEMS` where an official file cannot be obtained. Do not use `ACCEPTED`.

## 14. Doubt rule

Stop the affected station and ask Auditor 2 when:

1. Official releases conflict on base, series status or revision.
2. A required Methods document cannot be deposited.
3. Madhya Pradesh and India figures differ in concept, period, prices, base, vintage or boundary.
4. A displayed number cannot be traced to a deposited table.
5. An image contradicts the station mechanism.
6. A syllabus or examination file cannot be verified as official.
7. A frozen schema or count would need to change.
8. A checker appears to contradict the unit specification.

State the unit, station, file, row, source locator, options and consequence. Continue unaffected parallel work only.

## 15. Immediate instruction

Now run the startup and baseline sequence. Begin ECO-R0, ECO-R1 and ECO-R2 while the user generates the panoramic images. Run ECO-R3 in parallel. Start ECO-IMG-01 when the first image files arrive.

Do not wait for all twelve images before closing the source shelf and official deposits.

**Submit every completed return for Auditor 2 review. Do not call any display ready, accepted or final.**
