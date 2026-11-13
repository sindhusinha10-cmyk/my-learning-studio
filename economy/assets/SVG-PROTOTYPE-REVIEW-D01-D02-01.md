# Volume 4 Economy: Auditor 2 SVG Prototype Review for Displays 01 and 02

**Status:** SVG prototypes reviewed and passed for implementor use. No display or asset is accepted as final.

**Reviewed output folder:** `economy/assets/generated/prototypes/`

**Prototype index:** `economy/assets/generated/prototypes/README.md`

**Controlling asset ledger:** `economy/assets/SVG-IMAGE-REQUEST-LEDGER-01.tsv`

**Reviewed count:** 38 SVG files

**Production boundary:** Auditor 2 created and reviewed reusable SVG prototypes. Auditor 2 did not edit production chapter HTML and did not place any file in `economy/assets/served/`.

## 1. Route decision

| Family | Auditor 2 SVG route | External image position | Prototype verdict |
|---|---|---|---|
| 16:9 panoramic station masters | 12 station master SVG prototypes created or extracted and refined | 12 text free physical scenes remain requested as optional background candidates | PASS FOR IMPLEMENTOR PROTOTYPE USE |
| Supporting panoramic components | D01-B and D02-A SVG prototypes created as controlled components | No separate raster request | PASS FOR IMPLEMENTOR PROTOTYPE USE |
| 4:3 hand routes | 12 pure SVG hand prototypes created | No external image requested for Sprint 1 | PASS AS VECTOR PEN ROUTE PROTOTYPE |
| 1:1 square badges | 12 pure SVG generic motifs created inside the master assets | No external image requested for Sprint 1 | PASS AS SUBSIDIARY VECTOR MOTIF |

The prompt entries in `economy/assets/prompts/IMAGE-PROMPTS-4X3-MAINS-BOXES.md` and `economy/assets/prompts/IMAGE-PROMPTS-1X1-SQUARE-BADGES.md` are retained as optional design references. They should not be sent for raster generation merely to satisfy the Sprint 1 route now that reviewed SVG geometry exists.

## 2. External image request list for the user

External image generation is requested only for the following twelve 16:9 panoramic physical scenes. The controlling copy ready prompts are in `economy/assets/prompts/IMAGE-PROMPTS-16X9-PANORAMIC.md`.

| Image prompt ID | Station | Physical scene requested | Blocking status |
|---|---|---|---|
| `ASSET-ECO-E01-S1-PANORAMA` | E01-S1 | Household, factory, public works, bank and port economy scene | Candidate background, not a blocker to SVG geometry |
| `ASSET-ECO-E01-S2-PANORAMA` | E01-S2 | Village factory, worn machinery, migrant earnings and families scene | Candidate background, not a blocker to SVG geometry |
| `ASSET-ECO-E01-S3-PANORAMA` | E01-S3 | Identical harvest under changing market price conditions | Candidate background, not a blocker to SVG geometry |
| `ASSET-ECO-E01-S4-PANORAMA` | E01-S4 | Registered factory, workshops, vendors, home workers and survey field scene | Candidate background, not a blocker to SVG geometry |
| `ASSET-ECO-E01-S5-PANORAMA` | E01-S5 | Statistical office receiving agricultural, industrial and financial records | Candidate background, not a blocker to SVG geometry |
| `ASSET-ECO-E01-S6-PANORAMA` | E01-S6 | Madhya Pradesh farm, industrial corridor, city services and district administration scene | Candidate background, not a blocker to SVG geometry |
| `ASSET-ECO-E02-S1-PANORAMA` | E02-S1 | Rural and urban household consumption and market scene | Candidate background, not a blocker to SVG geometry |
| `ASSET-ECO-E02-S2-PANORAMA` | E02-S2 | Farm or mine through factory and wholesale market to retail shop | Candidate background, not a blocker to SVG geometry |
| `ASSET-ECO-E02-S3-PANORAMA` | E02-S3 | Mine, factory and power plant production scene | Candidate background, not a blocker to SVG geometry |
| `ASSET-ECO-E02-S4-PANORAMA` | E02-S4 | Food market, fuel supply and household services inflation scene | Candidate background, not a blocker to SVG geometry |
| `ASSET-ECO-E02-S5-PANORAMA` | E02-S5 | Generic abstract monetary policy committee chamber | Candidate background, not a blocker to SVG geometry |
| `ASSET-ECO-E02-S6-PANORAMA` | E02-S6 | Central policy district, credit, consumption and investment scene | Candidate background, not a blocker to SVG geometry |

No external image is requested for the twelve Sprint 1 hand assets. No external image is requested for the twelve Sprint 1 badge motifs.

## 3. What Auditor 2 created or refined

### 3.1 Existing blueprint SVG plates

The ten existing 1200 by 675 blueprint SVG plates were extracted into standalone files with explicit width, height, controlled asset identity and `data-prototype-status="AUDITOR2_REVIEWED_NOT_SERVED"`.

The extraction was not treated as automatic acceptance. Four plates required geometry correction after labelled rendering:

| Plate | Defect found by rendering | Correction in the prototype |
|---|---|---|
| D01-A | Flow labels clipped or crossed boxes, and three measurement arrows appeared to run from institutions rather than from the three measurement doors | Labels moved into clear gaps and the lower arrows rerouted from Production, Income and Expenditure to the SAME GDP pill |
| D01-B | Table headers crowded in a fallback font | Header columns respaced |
| D01-C | GDP to GVA operation text overlapped, and the population instruction overflowed the final box | Operation labels moved to two clear rows and the final label placed on two lines |
| D01-E | The COMPARE label overlapped its arrow and revision labels crowded the LATER REVISED box | Arrow moved below the label and the later revised text repositioned |

### 3.2 New panoramic masters

Auditor 2 created the following missing 16:9 master prototypes:

| File | Teaching mechanism |
|---|---|
| `AST-E01-S4-MASTER-prototype.svg` | Formal, informal and unorganised lenses with a producer population, survey frame, benchmark and indicator pipeline |
| `AST-E01-S6-MASTER-prototype.svg` | Madhya Pradesh GSDP to district allocation and per capita income with matched period, prices, base, vintage and boundary |
| `AST-E02-S2-MASTER-prototype.svg` | Farm or mine, factory gate, wholesale and retail gates with deflator, PPI, WPI and CPI lenses |
| `AST-E02-S4-MASTER-prototype.svg` | Headline contribution bars beside an item breadth panel and the contribution formula |

### 3.3 Hand prototypes

Twelve 800 by 600 SVG files now define candidate three minute pen routes for the Sprint 1 Mains boxes. Each file uses three to six semantic nodes, one reading direction and one conclusion. Long node labels use declared text fitting so fallback fonts do not clip words such as Population, Benchmark, Provisional and Contributions.

These files are vector prototypes only. The later Answer Lab still requires genuine ink answers, scans, transcripts and examiner treatment. A vector prototype must never be described as a student's handwritten answer.

### 3.4 Badge prototypes

Twelve 600 by 600 SVG files now define the square motif and label band for each station. Every source states that the motif is generic and not an official emblem. The motifs remain subsidiary layers of the twelve controlled master assets and do not increase the asset ledger beyond 936 rows.

## 4. Mechanical and visual review completed

Auditor 2 completed the following checks on the standalone files:

| Check | Result |
|---|---|
| File count | 38 SVG files: 14 panoramic, 12 hand and 12 badge |
| XML parse | 38 of 38 passed |
| ViewBox and dimensions | 1200 by 675, 800 by 600 and 600 by 600 matched the assigned aspect ratio |
| Controlled asset identity | Every `data-controlled-asset` value resolves in the 936 row asset ledger |
| Accessibility metadata | Every file carries one title, one description, `role="img"` and a title reference |
| External dependencies | Zero scripts, zero embedded raster image elements and zero external links |
| Source font floors | Panoramic 19 px, hand 20 px and badge 24 px before scaling |
| Desktop reading scale | Panoramic 19 px at source width 1200 becomes about 11.7 px at controlled reading width 739 px |
| Full rendering | Every file rendered at its full source size with DejaVu Sans regular and bold |
| Phone rendering | Every file rendered at 390 px wide, or 300 px for badges, to expose clipping and reading order defects |
| Grayscale rendering | Panoramic, hand and badge contact sheets remained readable without depending on colour alone |
| Forbidden dash scan | Zero em dashes and zero en dashes in the SVG sources |

The phone render is a defect finding proof, not the final served layout. In production, Kilo Code must restack or split wide masters and provide the HTML data twin rather than relying on a miniature 1200 px plate inside a 390 px viewport.

## 5. Data and fact limits that remain binding

A passed SVG prototype does not settle the facts inside it. Kilo Code must close the following before any figure is served:

1. D01-B, D01-D and D02-B use teaching examples. Their HTML captions and number registration must state that status plainly.
2. D02-A base statements must be checked against the deposited official basket, scope and linking notes for CPI, WPI, PPI and National Accounts.
3. D02-C must name the official IIP item basket, sector weights, use based weights and revision rule after the official IIP deposit is located.
4. The CPI path in D02-D is schematic. Only deposited official observations may replace it. The inflation target failure statement must be checked against the current statutory and Reserve Bank of India material.
5. E01-S6 uses schematic district slots. A sourced district boundary layer must replace those slots before any district comparison is served.
6. E02-S4 contribution bar widths are schematic. Official weights and group inflation values must generate the final widths from a deposited data twin.
7. Every served number requires a `data-number-id`, source locator and data twin according to the Economy gates.
8. The prototype files must not be counted as `BUILT` or `SERVED` assets. The controlled ledger changes only after chapter placement and the asset proof close.

## 6. Instructions to Kilo Code

1. Start the Sprint 1 D3 visual work from the prototype matched to the controlled asset ID in the index.
2. Preserve the reading order, title, description and arrow direction unless a documented D1 fact requires a change.
3. When adapting a prototype into chapter HTML, record the prototype path, controlled asset ID, data twin path, source IDs and phone treatment in the asset completion evidence.
4. Do not convert SVG labels to raster pixels.
5. Do not let a panoramic scene cover the chart field. Crop, mute, move or retire the scene when it weakens computation.
6. Keep the hand SVG as the pen route specification and complete the genuine ink requirement separately.
7. Keep square badges as master motifs. Do not create a 937th asset row without a controlled architecture amendment.
8. Record every prototype adaptation in `economy/work/PROGRESS-REPORT.md` under the relevant return. `DEV_DONE` remains unavailable until the served chapter figure and its data proof close.

## 7. Auditor verdict

The 38 files are **PASS FOR IMPLEMENTOR PROTOTYPE USE**.

They are not final book figures, not evidence deposits and not accepted Economy assets. No Economy display becomes `ACCEPTED` through this prototype review.
