# Volume 4 Economy: Implementor Support Plan 01

**Status:** Auditor 2 support package for Sprint 1 implementation. No Economy display is accepted through this plan.

**Scope:** Display 01 National Income Aggregates and Display 02 Price Indices and Macro Stability.

**Branch:** `arena/861081c9-mp`

**Implementor:** Kilo Code

**Current programme prompt:** `economy/prompts/KILO-COMPLETE-ECONOMY-MASTER-PROMPT-05.md` governs all remaining Economics work.

**Sprint 1 annex:** `economy/prompts/KILO-SPRINT1-MASTER-PROMPT-04.md` remains the detailed Display 01 and Display 02 station packet and is read under Prompt 05.

**Active Auditor support:** `book/AUDITOR2-ACTIVE-SUPPORT-PROTOCOL-01.md` and `book/CHIEF-ARCHITECT-REACTIVATION-AND-SUPPORT-PROMPT-04.md`.

**Image intake:** `economy/assets/source/IMAGE-CANDIDATE-INTAKE-01.md`

**Image manifest:** `economy/assets/source/IMAGE-CANDIDATE-MANIFEST-01.tsv`

**SVG prototype index:** `economy/assets/generated/prototypes/README.md`

**D1 and data twin specification:** `economy/work/SPRINT1-D1-DATA-TWIN-SPEC-01.md`

**Machine readable evidence register:** `economy/research/SPRINT1-DATA-TWIN-SPEC-01.tsv`

**Production boundary:** Auditor 2 supplies architecture, evidence rules, designs, prototypes and acceptance gates. Kilo Code deposits sources, writes research results, builds production HTML and completes served figures.

## 1. Verified starting position

The minimum required ancestry is commit `68b3412653fa852702e8b6c283da52d71e77a8c8`, which issued the reviewed Sprint 1 SVG prototypes.

| Control surface | Verified position |
|---|---|
| Numbered Economy displays | 26 |
| Sprint 1 displays | Display 01 and Display 02 |
| Sprint 1 stations | 12 |
| Sprint 1 subtopics | 48 |
| Draft station anchors in canonical HTML | 8 |
| Display 01 anchors present | E01-S1 to E01-S3 |
| Display 02 anchors present | E02-S1 to E02-S5, with production titles requiring registry alignment |
| Reviewed SVG prototypes | 38 |
| Controlled asset requests | 936 |
| Assets marked built | 0 |
| Omni queue rows | 141 |
| Omni prompts released for served use | 0 |
| Resource manifest baseline | 18 rows |
| Root resource PDFs | 19 files because one byte identical PMF duplicate remains |
| Verified Economy number rows | 0 |
| Actual question ledger rows | 0 |
| Official statistical deposit pack | Not closed |
| Counted official examination deposits | 0 |

The baseline mechanical position is also fixed:

| Command or gate | Baseline |
|---|---|
| SpecKit design | Exit 0; 44 units and 199 unit stories |
| `SKU-VIS-01` implementation | Exit 1; built representations 0 of 624 and built assets 0 of 936 |
| `SKU-CH01` implementation | Exit 1; 19 findings |
| `SKU-CH02` implementation | Exit 1; 31 findings |
| Economy unit tests | 37 of 37 pass |
| Global audit with incomplete work allowed | Exit 0 with 25 substantive gates reported |
| Global strict audit | Exit 1 with 25 substantive gates |

These red implementation checks are the work list. They are not checker defects.

## 2. Work that is already designed

Kilo Code does not need to redesign the Sprint 1 architecture. The following design layers are ready:

1. Architecture 06 Amendment 03 station and subtopic registry.
2. Display 01 and Display 02 blueprints.
3. `SKU-CH01`, `SKU-CH02` and `SKU-VIS-01` implementation units.
4. Topic data and subtopic explanation matrices.
5. Three aspect partitioned image prompt packs with 36 entries.
6. Thirty eight reviewed SVG prototypes.
7. Twelve panoramic image manifest rows at `AWAITING_USER_GENERATION`.
8. Twenty four Sprint 1 D1 evidence and data twin specifications, two for each station.
9. Asset, number, fact, current, question and source ledgers.

The missing work is evidence deposit, explanation lock, production writing, data registration, figure assembly and human proof. Planning counts must not be reported as built content.

## 3. Parallel lanes

| Lane | Work | May start now | Completion dependency |
|---|---|---|---|
| A | Book shelf, OCR proof and contents mapping | Yes | Manifest and hash verification |
| B | Official statistical and RBI deposits | Yes | Official files opened and inventoried |
| C | Official examination source lock | Yes | Exact year official papers and keys |
| D | Display 01 D1 and D2 | After candidate deposits begin | Evidence packet and explanation lock |
| E | Display 02 D1 and D2 | After candidate deposits begin | Evidence packet and explanation lock |
| F | User image candidate intake | As soon as files arrive | Manifest, hash and candidate checks |
| G | Display 01 and 02 D3 and D4 production | After the relevant D2 lock | HTML, data twins, questions and figure proof |

Lane F does not block Lanes A to E. The SVG prototypes are complete enough for evidence and geometry work without a raster scene.

## 4. Return sequence

### ECO-R0: baseline and tree hygiene

**Purpose:** Establish the exact Sprint 1 starting point.

Required work:

1. Fetch `arena/861081c9-mp` and verify that the support package commit descends from `68b3412`.
2. Record local head, remote head, parent and clean tree state.
3. Run design, Sprint 1 unit checks, all Economy tests and both global audit modes.
4. Confirm the 18 row manifest and identify the duplicate PMF file by SHA 256.
5. Remove only the duplicate file after proving that the manifest path retains the other identical copy.
6. Do not alter a checker, specification or auditor status.

**Exit gate:** Baseline exits are reported exactly and the resource root has no unexplained duplicate.

### ECO-R1: book shelf and OCR closure

**SpecKit home:** `SKU-SRC-01`

Required work:

1. Verify every manifest row against the deposited file and SHA 256.
2. Open title and copyright pages for bibliography. Do not infer edition data from a filename.
3. Classify every PDF as text native, mixed or image based from distributed page samples.
4. Produce OCR sidecars only where the original lacks usable text. Never overwrite the original PDF.
5. Extract complete tables of contents from contents pages, bookmarks and chapter openings.
6. Map internal chapters to Display 01 and Display 02 stations where the opening proves coverage.
7. Record exact gaps where a book cannot support a station claim.

**Exit gate:** The resource manifest and book contents ledger are internally consistent. A filename search or keyword hit is not accepted as chapter mapping.

### ECO-R2: official statistical and policy deposits

**Canonical storage:** `economy/reference/official/`

Deposit and inventory the governing official packs for:

1. National Accounts methods, current releases and revision information.
2. Madhya Pradesh GSDP and district income.
3. CPI basket, weights, base 2024 and linking.
4. WPI and PPI scope, base 2022-23 and release method.
5. IIP basket, weights, base 2022-23 and revisions.
6. Flexible inflation targeting law, MPC resolutions and accountability material.
7. RBI transmission statistics and dated policy episodes.

Each inventory row must name title, authority, official locator, deposited path, bytes, page count where applicable, SHA 256, opened date, release status and exact table, page, paragraph or annex locator.

**Exit gate:** Every Sprint 1 station has at least one load bearing official deposit or an exact named deposit gap. A PIB summary may locate a release but does not replace the governing statistical file.

### ECO-R3: official examination source lock

**SpecKit home:** `SKU-EXAM-01`

Required work:

1. Deposit official UPSC and MPPSC syllabi, notifications, Prelims papers, Prelims keys and Mains papers under the canonical official root.
2. Use exact four digit examination years.
3. Record track, stage, document type, paper, authority, commission locator, path, hash and opened date.
4. Report every missing minimum category by name.
5. Keep coaching compilations at zero counted value.

**Exit gate:** Counted rows satisfy the checker contract or exact missing categories remain blockers. No question is labelled `PYQ_OFFICIAL` in this return.

### ECO-R4: Display 01 D1 and D2

Required work:

1. Complete the Display 01 research return under RR-17.
2. For each station, return at least two candidate evidence objects where the data form permits it.
3. Give period, geography, unit, denominator, frequency, vintage, exact locator and known breaks.
4. Build the candidate number rows before prose is finalised.
5. Lock the explanation sequence and visual route from the found evidence.
6. Decide whether each user panoramic scene is retained, cropped, muted, regenerated or retired.
7. Record conflicts and unresolved items rather than smoothing them.

**Exit gate:** Six station evidence packets and six explanation locks are ready for production. No pending data marker supports an accepted conclusion.

### ECO-R5: Display 02 D1 and D2

Complete the same D1 and D2 duties under RR-18 for CPI, WPI, PPI, IIP, inflation decomposition, inflation targeting and transmission.

**Exit gate:** Six station evidence packets and six explanation locks are ready for production. Corrected base vintages are used throughout: National Accounts 2022-23, CPI 2024 = 100, and IIP, WPI and PPI 2022-23.

### ECO-IMG-01: panoramic image candidate intake

This return may run in parallel when the user supplies images.

Required work:

1. Store originals under `economy/assets/source/panoramic/` with manifest canonical stems.
2. Complete dimensions, format, bytes, SHA 256, generator, date and creation record.
3. Run text free, factual scene and safe zone checks.
4. Record `RETAIN`, `CROP`, `MUTE`, `REGENERATE` or `RETIRE` as the candidate recommendation.
5. Do not place a candidate in chapter HTML or served storage.

**Exit gate:** Twelve manifest rows identify supplied, missing and rejected files exactly.

### ECO-R6: Display 01 D3 and D4 production

**SpecKit home:** `SKU-CH01`

Build all six stations in `economy/book/src/01-national-income-aggregates.html` from the D2 locks.

Each station must close:

1. Registry title and anchor.
2. Exact source note with `<p class="source">`.
3. Formula or accounting derivation.
4. Native table or categorised component.
5. Adapted SVG master and data twin.
6. Hand route placement or reference.
7. Registered numbers with `data-number-id`.
8. Fact check or trap treatment.
9. Prelims precision material.
10. Mains answer frameworks at the unit specified levels.
11. Current evidence disposition.
12. Phone, desktop, grayscale and print proof.

**Exit gate:** `SKU-CH01` implementation passes or every remaining finding is an evidence blocker named by station.

### ECO-R7: Display 02 D3 and D4 production

**SpecKit home:** `SKU-CH02`

Build all six stations in `economy/book/src/02-price-indices-and-macro-stability.html` under the same station contract. Correct any HTML station title that does not match the amended registry.

**Exit gate:** `SKU-CH02` implementation passes or every remaining finding is an evidence blocker named by station.

### ECO-R8: figure completion and Sprint 1 submission

**SpecKit home:** `SKU-VIS-01` for the Sprint 1 asset slice

Required work:

1. Assemble retained panoramic scenes below the editable SVG overlays.
2. Retire any scene that weakens a chart or formula.
3. Complete served copies, dimensions, hashes, captions, alt routes and data twins.
4. Update asset build evidence without changing `auditor_status`.
5. Run `SKU-CH01`, `SKU-CH02`, `SKU-VIS-01`, all unit tests and both global audits.
6. Append the Sprint 1 submission report with before and after counts.
7. Submit for Auditor 2 review. Do not mark a display accepted.

**Exit gate:** Sprint 1 built assets and representations increase from zero only where a served chapter figure exists and passes human proof.

## 5. Station work packets

| Station | Reader task | D1 evidence to deposit | Derivation or operation | SVG starting point | Image prompt | Central trap |
|---|---|---|---|---|---|---|
| E01-S1 | Reconcile production, income and expenditure | Sector GVA, taxes less subsidies, income and expenditure components | GDP from GVA; expenditure identity; discrepancy | `AST-E01-S1-MASTER` plus D01-B component | `ASSET-ECO-E01-S1-PANORAMA` | Adding the three approaches or double counting intermediate output |
| E01-S2 | Build GDP to NDP, NNP and income per person | GDP, consumption of fixed capital, net factor income and population | Subtract depreciation; add net factor income; divide by population | `AST-E01-S2-MASTER` | `ASSET-ECO-E01-S2-PANORAMA` | Reading per capita income as welfare or distribution |
| E01-S3 | Separate volume change from price change | GDP at current and constant prices, base method and implicit deflator | Deflator and real growth derivation | `AST-E01-S3-MASTER` | `ASSET-ECO-E01-S3-PANORAMA` | Treating base revision as new production |
| E01-S4 | Judge how activity outside registers is measured | Formal and informal definitions, survey frames, benchmarks and indicators | Share with named concept and denominator | `AST-E01-S4-MASTER` | `ASSET-ECO-E01-S4-PANORAMA` | Treating formal, informal and unorganised as synonyms |
| E01-S5 | Compare estimates by vintage | Release calendar, advance and revised tables, revision sources | Revision difference and vintage matching | `AST-E01-S5-MASTER` | `ASSET-ECO-E01-S5-PANORAMA` | Comparing an advance State figure with a revised national figure |
| E01-S6 | Move from State income to a district average | MP GSDP, sector evidence, district allocation, boundaries and population | Allocation and per capita division | `AST-E01-S6-MASTER` | `ASSET-ECO-E01-S6-PANORAMA` | Treating a district average as household welfare |
| E02-S1 | Build and read the CPI | Basket, item specification, price collection, weights, base 2024 and linking | Index construction and year on year inflation | `AST-E02-S1-MASTER` | `ASSET-ECO-E02-S1-PANORAMA` | Confusing index level with inflation rate |
| E02-S2 | Read price pressure at pipeline gates | WPI and PPI scope, transactions, weights and base method | Pass through with margins, tax, transport and inventories | `AST-E02-S2-MASTER` plus D02-A component | `ASSET-ECO-E02-S2-PANORAMA` | Asking which index is true without naming its transaction |
| E02-S3 | Read industrial volume | Item basket, production relatives, sector and use based weights, revisions | Weighted production volume index and base effect | `AST-E02-S3-MASTER` | `ASSET-ECO-E02-S3-PANORAMA` | Treating IIP as sales value or profit |
| E02-S4 | Decompose headline inflation and judge breadth | Group weights, group inflation, core definition and item breadth | Contribution in percentage points | `AST-E02-S4-MASTER` | `ASSET-ECO-E02-S4-PANORAMA` | Adding overlapping food, fuel and core groups |
| E02-S5 | Apply the inflation target and accountability test | Statutory target, MPC composition, resolutions, forecasts and CPI path | Average inflation and duration outside the band | `AST-E02-S5-MASTER` | `ASSET-ECO-E02-S5-PANORAMA` | Calling one monthly print outside the band a target failure |
| E02-S6 | Trace one monetary and one fiscal impulse | Policy rates, market rates, credit, exchange rate, budgets and one MP case | Channel sequence with lags and break points | `AST-E02-S6-MASTER` | `ASSET-ECO-E02-S6-PANORAMA` | Treating the repo rate as a direct price control |

## 6. Production contract

Every Sprint 1 station in HTML must satisfy the Economy gates:

1. At most 650 station words.
2. No sentence over 45 words.
3. No em dash or en dash.
4. Senior Civil Servant register with technical terms glossed.
5. Exact source notes through `<p class="source">`.
6. Every visible data value traceable through `data-number-id` where the number system requires it.
7. A table or text data twin for every figure.
8. Editable SVG text at an effective size of at least 11 px at controlled reading width.
9. Zero typography in raster pixels.
10. Static HTML and print CSS without JavaScript carrying teaching content.
11. A fact check, trap or wrong reading treatment.
12. Prelims and Mains material separated by examination purpose.

A hand SVG is a pen route specification. It does not satisfy genuine Mains ink production. Tier A handwritten answers remain a later accountable product with scans, transcripts and examiner treatment.

## 7. Current affairs and questions

1. Keep India data, Madhya Pradesh and banking awareness evidence in their separate current streams.
2. Place 2020 to 2024 structural change separately from detailed change after 2024.
3. A year printed in prose is not current coverage. A verified evidence row is required.
4. Do not create a `PYQ_OFFICIAL` row until ECO-R3 closes and the later Prelims unit can verify paper and key locators.
5. Original model questions may be drafted during D3, but their class must state that they are model items.
6. A pending data marker may preserve layout during drafting. It cannot support a figure, ranking, trend, answer key or conclusion.

## 8. Reporting law

After every return, Kilo Code must append a new section to `economy/work/PROGRESS-REPORT.md`. Earlier Auditor and implementor sections must not be overwritten.

Each report must state:

1. Return ID and SpecKit unit.
2. Base, content and report commits.
3. Files deposited or changed.
4. Baseline and final exits.
5. Counts before and after.
6. Station word and sentence results.
7. Number, source and asset rows changed.
8. Figure and image decisions.
9. Human proof performed.
10. Exact blockers and requested Auditor action.

Use `DEV_DONE` only after the scoped substantive criteria pass. Never use `ACCEPTED` for Kilo work.

## 9. Immediate work while images are generated

Kilo Code should begin ECO-R0, ECO-R1 and ECO-R2 without waiting for the panoramic files. ECO-R3 may run in parallel. ECO-IMG-01 begins when the user supplies the images.

The highest value first production gain is a clean, mapped source shelf plus deposited official National Accounts and price index packs. Those deposits unlock both D1 returns and prevent prose built on remembered base years or unsourced values.

**Auditor verdict:** **SPRINT 1 IS FULLY DESIGNED AND READY FOR EVIDENCE LED IMPLEMENTATION. THE SVG AND IMAGE ROUTES ARE READY. NO ECONOMY DISPLAY IS BUILT, READY, ACCEPTED OR FINAL.**
