# Volume 4 Economy: 16:9 Panoramic Image Prompt Pack

**Status:** Auditor 2 prompt specification pack issued under the Chief Architect hybrid SVG directive dated 3 November 2026. A prompt in this pack may be used to generate an unserved candidate background. Candidate generation is not served release. A candidate enters a chapter only after D1 evidence, D2 route confirmation, SVG overlay completion, data twin verification, licence or creation record closure, hash recording and Auditor 2 desktop, phone and print proof.

**Scope:** Sprint 1 only. Display 01 National Income Aggregates and Display 02 Price Indices and Macro Stability, stations E01-S1 to E01-S6 and E02-S1 to E02-S6, with all 48 subtopics named through the overlay packages.

**Controlled assets:** `economy/assets/SVG-IMAGE-REQUEST-LEDGER-01.tsv`. Prompt IDs in this pack are production layer IDs. They do not replace controlled asset IDs.

**Candidate storage:** Store accepted source candidates under `economy/assets/source/panoramic/` only through `economy/assets/source/IMAGE-CANDIDATE-INTAKE-01.md` and `economy/assets/source/IMAGE-CANDIDATE-MANIFEST-01.tsv`. Store compressed served copies under `economy/assets/served/` only after served release. Do not place an unreviewed batch output in `economy/book/src/` by hand.

**Auditor 2 SVG prototype route update, 3 November 2026:** Twelve station master SVG prototypes and two supporting panoramic component prototypes are issued under `economy/assets/generated/prototypes/panoramic/`. This pack remains the external image request list for twelve text free panoramic scene candidates. A scene is an optional background layer and is not a blocker to Kilo Code adapting the SVG master geometry. See `economy/assets/SVG-PROTOTYPE-REVIEW-D01-D02-01.md`.

**Universal rejection rule:** Reject the candidate when it contains readable or pseudo typography, numerals, an official looking emblem, a logo, a legible brand, an invented map boundary, a named person likeness, a currency denomination, a wrong process or a generic scene that could serve several stations without change.

## Pack purpose

This pack contains one panoramic background or scene specification for each of the twelve Sprint 1 stations in Displays 01 and 02. Each entry is linked to the station master asset in the controlled ledger. The raster layer supplies place, process and recognition. It never supplies a chart value, map boundary, date or conclusion.

Kilo Code assembles the final plate in SVG. The generated image sits on the lowest layer. Kilo then adds editable vector geometry, arrows, callout cards, text, a title, a description and a data twin reference. If D2 finds that the scene weakens a data chart, Kilo must crop it to a side zone, reduce its visual weight inside the SVG or retire it for that station. Retirement is recorded in the asset ledger.

## Hybrid SVG assembly blueprint

- Canvas: viewBox 0 0 1200 675.
- Image layer: x 0, y 0, width 1200, height 675, preserveAspectRatio xMidYMid slice unless the station D2 record requires meet.
- Title safe band: y 24 to 88. Conclusion safe band: y 586 to 652.
- Callout safe zones: x 36 to 330, x 348 to 642, x 660 to 954 and a right rail only where the focal subject remains readable.
- Ordinary SVG labels: 22 units or larger in source coordinates unless a measured phone and print proof authorises a smaller secondary label.

Kilo Code must give the assembled SVG an accessible title and description. The image element must carry the controlled asset ID through a data attribute on the figure or SVG root. Every fact in the overlay must also appear in a table or text data twin.

## Prompt entries

================================================================================
ASSET ID: ASSET-ECO-E01-S1-PANORAMA
CONTROLLED ASSET ID: AST-E01-S1-MASTER
DISPLAY AND STATION: Display 01 / E01-S1 / GDP and GVA by production, income and expenditure / anchor e01-s1
TOPIC: Circular flow of income in a four sector economy
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer through an image element at x 0, y 0, width 1200 and height 675; vector charts, arrows, callout cards and text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: Wide elevated cutaway of an Indian economic landscape arranged as one readable circuit: family homes and a neighbourhood market on the left, wheat fields, a modern factory, repair workshops and service offices in the centre, a plain civic administration building behind them, and a cargo port with one ship on the right. Broad pale flow channels connect the places in a loop. One channel carries sacks, machine parts, food trays and service tools. The opposing channel carries plain round payment tokens with no markings. Three open measuring gates stand over the production area, the payment area and the household purchase area. Keep the upper sky and lower foreground calm and pale for later vector cards.
SVG HYBRID OVERLAY PACKAGE: Title card for the station; four callouts for Production approach and value added, Income approach components, Expenditure approach components, and Taxes subsidies discrepancy and reconciliation; vector Sankey arrows and component stacked bars; HTML data twin for every served value.
DATA AND FACT GATE: NSO National Accounts method and the exact release table used for GVA, taxes less subsidies and expenditure components. No flow width may imply a value until the number ledger row is verified. Served release remains blocked until D1 evidence, D2 route confirmation, completed SVG overlay, accessible description, data twin and Auditor 2 proof are recorded.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements.
COPY-READY OMNI / MIDJOURNEY PROMPT:
Wide elevated cutaway of an Indian economic landscape arranged as one readable circuit: family homes and a neighbourhood market on the left, wheat fields, a modern factory, repair workshops and service offices in the centre, a plain civic administration building behind them, and a cargo port with one ship on the right. Broad pale flow channels connect the places in a loop. One channel carries sacks, machine parts, food trays and service tools. The opposing channel carries plain round payment tokens with no markings. Three open measuring gates stand over the production area, the payment area and the household purchase area. Keep the upper sky and lower foreground calm and pale for later vector cards. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ASSET ID: ASSET-ECO-E01-S2-PANORAMA
CONTROLLED ASSET ID: AST-E01-S2-MASTER
DISPLAY AND STATION: Display 01 / E01-S2 / NDP, NNP and per capita income / anchor e01-s2
TOPIC: Capital wear, residence and population bridge across a producing city
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer through an image element at x 0, y 0, width 1200 and height 675; vector charts, arrows, callout cards and text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: Wide industrial city panorama divided into four connected zones. On the left, a factory receives a new machine while a worn machine is wheeled into a maintenance bay. In the centre, a rail and air travel corridor links Indian workers at home with an overseas workplace shown only as distant plain buildings and a ship. To the right, a market gate separates producer counters from household counters with plain token trays moving in both directions. In the foreground, a diverse line of residents of different ages walks through a wide counting arch with no markings. Keep the sky broad and pale for a vector waterfall.
SVG HYBRID OVERLAY PACKAGE: Accounting waterfall for Depreciation and GDP to NDP, Net factor income and NNP, Market price and factor cost, and Population and per capita income. Every bridge step needs a sign, unit and data twin row.
DATA AND FACT GATE: NSO definitions and the exact aggregate table for depreciation, net factor income from abroad, taxes, subsidies and population denominator. Do not use an official value from a different price basis in the same bridge. Served release remains blocked until D1 evidence, D2 route confirmation, completed SVG overlay, accessible description, data twin and Auditor 2 proof are recorded.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements.
COPY-READY OMNI / MIDJOURNEY PROMPT:
Wide industrial city panorama divided into four connected zones. On the left, a factory receives a new machine while a worn machine is wheeled into a maintenance bay. In the centre, a rail and air travel corridor links Indian workers at home with an overseas workplace shown only as distant plain buildings and a ship. To the right, a market gate separates producer counters from household counters with plain token trays moving in both directions. In the foreground, a diverse line of residents of different ages walks through a wide counting arch with no markings. Keep the sky broad and pale for a vector waterfall. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ASSET ID: ASSET-ECO-E01-S3-PANORAMA
CONTROLLED ASSET ID: AST-E01-S3-MASTER
DISPLAY AND STATION: Display 01 / E01-S3 / Nominal, real, base year and deflator / anchor e01-s3
TOPIC: Same physical output under changing price tags
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer through an image element at x 0, y 0, width 1200 and height 675; vector charts, arrows, callout cards and text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: Long warehouse panorama in three adjoining bays holding nearly identical stacks of grain sacks, steel parts and packaged goods. In the first bay the stacks are modest and the attached tags are small and completely blank. In the second bay the stacks are a little higher and the blank tags are larger. In the third bay the stack height changes only slightly while the blank tags are much larger. Workers move the same style of crates on handcarts. A plain unmarked measuring rod stands upright in each bay. Leave the roof band empty for nominal and real index lines.
SVG HYBRID OVERLAY PACKAGE: Indexed lines and callouts for Nominal values and current prices, Real values and constant prices, Base year and index construction, and Implicit deflator against CPI. Add a clear break marker wherever the official series is not linked.
DATA AND FACT GATE: NSO current price and constant price tables on the 2022-23 base, plus the official back series position. Legacy 2011-12 material may appear only as a bridge or trap with its comparability limit stated. Served release remains blocked until D1 evidence, D2 route confirmation, completed SVG overlay, accessible description, data twin and Auditor 2 proof are recorded.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements.
COPY-READY OMNI / MIDJOURNEY PROMPT:
Long warehouse panorama in three adjoining bays holding nearly identical stacks of grain sacks, steel parts and packaged goods. In the first bay the stacks are modest and the attached tags are small and completely blank. In the second bay the stacks are a little higher and the blank tags are larger. In the third bay the stack height changes only slightly while the blank tags are much larger. Workers move the same style of crates on handcarts. A plain unmarked measuring rod stands upright in each bay. Leave the roof band empty for nominal and real index lines. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ASSET ID: ASSET-ECO-E01-S4-PANORAMA
CONTROLLED ASSET ID: AST-E01-S4-MASTER
DISPLAY AND STATION: Display 01 / E01-S4 / Formal, informal and unorganised measurement / anchor e01-s4
TOPIC: One city economy seen through several survey frames
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer through an image element at x 0, y 0, width 1200 and height 675; vector charts, arrows, callout cards and text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: Expansive Indian city and peri urban panorama moving from a large factory and office block on the left to small workshops, repair lanes, street vendors, home based garment and food production, and farm plots on the right. Survey investigators with blank forms speak respectfully with a factory supervisor, a workshop owner, a woman producing goods at home and a market vendor. Subtle open frames hover around different groups without enclosing them as separate worlds. Keep faces natural and unnamed. Leave a pale band across the top for a coverage frame diagram.
SVG HYBRID OVERLAY PACKAGE: Coverage frame and callouts for Formal and informal sector boundaries, Unorganised enterprise estimation, Household and own account production, and Benchmark extrapolation and survey frames. Add an explicit warning that the three boundary words are not synonyms.
DATA AND FACT GATE: Official National Accounts method and the exact survey or frame source used for each estimate. A share may be served only with concept, population, period, geography and denominator. Served release remains blocked until D1 evidence, D2 route confirmation, completed SVG overlay, accessible description, data twin and Auditor 2 proof are recorded.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements.
COPY-READY OMNI / MIDJOURNEY PROMPT:
Expansive Indian city and peri urban panorama moving from a large factory and office block on the left to small workshops, repair lanes, street vendors, home based garment and food production, and farm plots on the right. Survey investigators with blank forms speak respectfully with a factory supervisor, a workshop owner, a woman producing goods at home and a market vendor. Subtle open frames hover around different groups without enclosing them as separate worlds. Keep faces natural and unnamed. Leave a pale band across the top for a coverage frame diagram. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ASSET ID: ASSET-ECO-E01-S5-PANORAMA
CONTROLLED ASSET ID: AST-E01-S5-MASTER
DISPLAY AND STATION: Display 01 / E01-S5 / Advance, provisional and revised estimates / anchor e01-s5
TOPIC: National accounts control room receiving deeper evidence over time
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer through an image element at x 0, y 0, width 1200 and height 675; vector charts, arrows, callout cards and text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: Wide interior of a calm national statistics control room with four work bays arranged left to right. The first bay has a thin folder and a few incoming trays from farms, factories, banks and public offices. Each later bay has thicker blank folders, more registers and fuller archive shelves. The final bay has a complete wall of tied bundles and checked ledgers. Large display panels remain completely blank. Statisticians pass the same plain folder from bay to bay. Leave a high pale frieze for a vintage ladder.
SVG HYBRID OVERLAY PACKAGE: Vintage ladder and revision bars for Advance estimate method, Provisional estimate update, Revision sources and calendar, and Revision triangle and user caution. Every vintage needs a release date and status in the data twin.
DATA AND FACT GATE: Official release calendar and the exact advance, provisional and revised release files used. Different vintages must never be drawn as one continuous time series. Served release remains blocked until D1 evidence, D2 route confirmation, completed SVG overlay, accessible description, data twin and Auditor 2 proof are recorded.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements.
COPY-READY OMNI / MIDJOURNEY PROMPT:
Wide interior of a calm national statistics control room with four work bays arranged left to right. The first bay has a thin folder and a few incoming trays from farms, factories, banks and public offices. Each later bay has thicker blank folders, more registers and fuller archive shelves. The final bay has a complete wall of tied bundles and checked ledgers. Large display panels remain completely blank. Statisticians pass the same plain folder from bay to bay. Leave a high pale frieze for a vintage ladder. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ASSET ID: ASSET-ECO-E01-S6-PANORAMA
CONTROLLED ASSET ID: AST-E01-S6-MASTER
DISPLAY AND STATION: Display 01 / E01-S6 / GSDP and district income in Madhya Pradesh / anchor e01-s6
TOPIC: Madhya Pradesh district economy from field to town service centre
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer through an image element at x 0, y 0, width 1200 and height 675; vector charts, arrows, callout cards and text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: Sweeping Madhya Pradesh landscape with soybean and wheat fields in the foreground, an irrigation canal and river crossing the middle ground, a grain market and transport yard, a small industrial estate, a forest edge and a district town with schools, a hospital building and public offices. In the lower foreground, district statistics staff stand around a large table holding an abstract mosaic of unlabelled blocks that must not be read as an actual district boundary map. Crop sacks, workshop tools and service counters are placed around the table. Leave the sky and table surface pale for a sourced vector map and rank strip.
SVG HYBRID OVERLAY PACKAGE: Sourced Madhya Pradesh district map drawn only in SVG, with callouts for MP GSDP compilation, Sector and district allocation, District per capita income, and Revision and boundary limitations. Add a table twin with district, period, price basis and release status.
DATA AND FACT GATE: Madhya Pradesh Directorate GSDP and district income release, method note, boundary vintage and table locator. The raster mosaic cannot supply a boundary, rank or district value. Served release remains blocked until D1 evidence, D2 route confirmation, completed SVG overlay, accessible description, data twin and Auditor 2 proof are recorded.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements.
COPY-READY OMNI / MIDJOURNEY PROMPT:
Sweeping Madhya Pradesh landscape with soybean and wheat fields in the foreground, an irrigation canal and river crossing the middle ground, a grain market and transport yard, a small industrial estate, a forest edge and a district town with schools, a hospital building and public offices. In the lower foreground, district statistics staff stand around a large table holding an abstract mosaic of unlabelled blocks that must not be read as an actual district boundary map. Crop sacks, workshop tools and service counters are placed around the table. Leave the sky and table surface pale for a sourced vector map and rank strip. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ASSET ID: ASSET-ECO-E02-S1-PANORAMA
CONTROLLED ASSET ID: AST-E02-S1-MASTER
DISPLAY AND STATION: Display 02 / E02-S1 / Consumer Price Index basket and measurement / anchor e02-s1
TOPIC: Price collection route for one fixed household basket
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer through an image element at x 0, y 0, width 1200 and height 675; vector charts, arrows, callout cards and text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: Bright Indian market panorama following one price investigator who carries the same woven household basket from a vegetable stall to a grain shop, milk booth, fuel outlet, clothing counter, medicine shop and bus stop. The basket contents stay visually consistent. Every price board, packet and sign is completely blank. Rural homes fade into the left background and urban apartment blocks into the right background. Shopkeepers weigh goods, pour milk, fold cloth and serve customers. Leave the upper market awning band pale for basket construction cards.
SVG HYBRID OVERLAY PACKAGE: Basket construction plate for CPI population and consumption basket, Item specification and price collection, Weights, base 2024 and linking, and Headline inflation and household heterogeneity. Weights and price relatives stay in SVG and the HTML table twin.
DATA AND FACT GATE: NSO CPI method and release on base 2024 = 100, including item, weight, rural, urban and combined tables used in the worked example. Served release remains blocked until D1 evidence, D2 route confirmation, completed SVG overlay, accessible description, data twin and Auditor 2 proof are recorded.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements.
COPY-READY OMNI / MIDJOURNEY PROMPT:
Bright Indian market panorama following one price investigator who carries the same woven household basket from a vegetable stall to a grain shop, milk booth, fuel outlet, clothing counter, medicine shop and bus stop. The basket contents stay visually consistent. Every price board, packet and sign is completely blank. Rural homes fade into the left background and urban apartment blocks into the right background. Shopkeepers weigh goods, pour milk, fold cloth and serve customers. Leave the upper market awning band pale for basket construction cards. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ASSET ID: ASSET-ECO-E02-S2-PANORAMA
CONTROLLED ASSET ID: AST-E02-S2-MASTER
DISPLAY AND STATION: Display 02 / E02-S2 / Wholesale Price Index, Producer Price Index and pipeline pressure / anchor e02-s2
TOPIC: Pipeline pressure from farm and mine to factory, wholesale dock and retail counter
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer through an image element at x 0, y 0, width 1200 and height 675; vector charts, arrows, callout cards and text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: Industrial supply chain panorama in four stages: farm produce and a small mine conveyor on the left, a processing factory with input silos and output loading bay in the centre left, a wholesale warehouse with stacked pallets and trucks in the centre right, and a retail market counter on the far right. Large plain pipes and conveyor paths connect the stages. Three oversized pressure gauges with blank faces stand at the factory gate, wholesale dock and retail approach. Workers inspect crates and adjust one large valve wheel. Leave the sky clear for comparison cards.
SVG HYBRID OVERLAY PACKAGE: Pipeline plate for Wholesale transaction prices and WPI scope, Producer output prices and PPI scope, Pipeline transmission from inputs to retail, and WPI PPI CPI and deflator comparison. Use separate coloured gauges and a blocked pass through marker.
DATA AND FACT GATE: Separate official WPI and PPI method and release evidence on the 2022-23 base. The exact transaction stage, product scope, services treatment and weights must be proved separately. Served release remains blocked until D1 evidence, D2 route confirmation, completed SVG overlay, accessible description, data twin and Auditor 2 proof are recorded.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements.
COPY-READY OMNI / MIDJOURNEY PROMPT:
Industrial supply chain panorama in four stages: farm produce and a small mine conveyor on the left, a processing factory with input silos and output loading bay in the centre left, a wholesale warehouse with stacked pallets and trucks in the centre right, and a retail market counter on the far right. Large plain pipes and conveyor paths connect the stages. Three oversized pressure gauges with blank faces stand at the factory gate, wholesale dock and retail approach. Workers inspect crates and adjust one large valve wheel. Leave the sky clear for comparison cards. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ASSET ID: ASSET-ECO-E02-S3-PANORAMA
CONTROLLED ASSET ID: AST-E02-S3-MASTER
DISPLAY AND STATION: Display 02 / E02-S3 / Index of Industrial Production and industrial volume / anchor e02-s3
TOPIC: Industrial production floors counting physical volume
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer through an image element at x 0, y 0, width 1200 and height 675; vector charts, arrows, callout cards and text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: Three lane industrial panorama. The upper lane shows a mine conveyor carrying ore pieces into plain wagons. The middle lane shows a bright factory assembly line producing machine parts, textiles, packaged food and cement bags with blank packaging. The lower lane shows a power station, cooling towers and transmission lines. Workers physically count crates, coils and machine parts beside blank tally boards. Coins, currency and price symbols are absent. Leave a broad pale ceiling band for production relative bars.
SVG HYBRID OVERLAY PACKAGE: IIP construction plate for Production relatives and the volume concept, Mining manufacturing and electricity sectors, Use based classification, and Base 2022-23 revisions and base effects. Weights and contributions remain vector bars tied to the data twin.
DATA AND FACT GATE: NSO IIP method and release on base 2022-23, including sector and use based weights, item relatives and revision status. Served release remains blocked until D1 evidence, D2 route confirmation, completed SVG overlay, accessible description, data twin and Auditor 2 proof are recorded.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements.
COPY-READY OMNI / MIDJOURNEY PROMPT:
Three lane industrial panorama. The upper lane shows a mine conveyor carrying ore pieces into plain wagons. The middle lane shows a bright factory assembly line producing machine parts, textiles, packaged food and cement bags with blank packaging. The lower lane shows a power station, cooling towers and transmission lines. Workers physically count crates, coils and machine parts beside blank tally boards. Coins, currency and price symbols are absent. Leave a broad pale ceiling band for production relative bars. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ASSET ID: ASSET-ECO-E02-S4-PANORAMA
CONTROLLED ASSET ID: AST-E02-S4-MASTER
DISPLAY AND STATION: Display 02 / E02-S4 / Headline, food, fuel and core inflation / anchor e02-s4
TOPIC: One household price shock separated into food, fuel and persistent services
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer through an image element at x 0, y 0, width 1200 and height 675; vector charts, arrows, callout cards and text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: Wide split scene of Indian household consumption under changing prices. On the left, monsoon clouds hang over vegetable fields and a crowded food market. In the centre, a fuel tanker and cooking gas cylinders stand beside a transport depot with every surface blank. On the right, a calm row of housing, education, health and repair services faces a family table. Three soft colour streams move from the food, fuel and service zones toward one household basket in the foreground. Leave the upper sky empty for a contribution waterfall and breadth strip.
SVG HYBRID OVERLAY PACKAGE: Contribution waterfall and breadth heat strip for Headline decomposition and contribution, Food and fuel volatility, Core definitions and persistence, and Breadth diffusion and second round effects. State the exact core exclusion rule in SVG text.
DATA AND FACT GATE: NSO CPI group table and the exact analytical definition of core used. Contribution arithmetic must use matching weights, index levels and reference periods. Served release remains blocked until D1 evidence, D2 route confirmation, completed SVG overlay, accessible description, data twin and Auditor 2 proof are recorded.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements.
COPY-READY OMNI / MIDJOURNEY PROMPT:
Wide split scene of Indian household consumption under changing prices. On the left, monsoon clouds hang over vegetable fields and a crowded food market. In the centre, a fuel tanker and cooking gas cylinders stand beside a transport depot with every surface blank. On the right, a calm row of housing, education, health and repair services faces a family table. Three soft colour streams move from the food, fuel and service zones toward one household basket in the foreground. Leave the upper sky empty for a contribution waterfall and breadth strip. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ASSET ID: ASSET-ECO-E02-S5-PANORAMA
CONTROLLED ASSET ID: AST-E02-S5-MASTER
DISPLAY AND STATION: Display 02 / E02-S5 / Flexible inflation targeting and the Monetary Policy Committee / anchor e02-s5
TOPIC: Inflation targeting committee chamber and central bank operations floor
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer through an image element at x 0, y 0, width 1200 and height 675; vector charts, arrows, callout cards and text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: Dignified wide cutaway of a generic central bank style stone building. On the left, six committee members sit around an oval table facing a large blank dashboard with one broad green central band and narrow red bands above and below. In the centre, a policy operations floor has staff at blank screens, a secure vault door and sealed document trays. On the right, a public notice hall contains an empty podium and rows of chairs. No building inscription, crest, flag lettering, currency denomination or official emblem appears. The scene is an abstract institutional reconstruction, not a portrait of an actual room. Leave the upper wall clear for a target timeline.
SVG HYBRID OVERLAY PACKAGE: Target band timeline and chamber callouts for Legal target and tolerance band, MPC composition vote and resolution, Forecasts accountability and failure test, and Flexible horizon and supply shocks. Exact target, voting and failure language must come from deposited legal and RBI sources.
DATA AND FACT GATE: RBI Act or Gazette target evidence, MPC composition and procedure source, and the latest resolution and minutes used for current policy. The generic room cannot prove an actual meeting or member position. Served release remains blocked until D1 evidence, D2 route confirmation, completed SVG overlay, accessible description, data twin and Auditor 2 proof are recorded.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements.
COPY-READY OMNI / MIDJOURNEY PROMPT:
Dignified wide cutaway of a generic central bank style stone building. On the left, six committee members sit around an oval table facing a large blank dashboard with one broad green central band and narrow red bands above and below. In the centre, a policy operations floor has staff at blank screens, a secure vault door and sealed document trays. On the right, a public notice hall contains an empty podium and rows of chairs. No building inscription, crest, flag lettering, currency denomination or official emblem appears. The scene is an abstract institutional reconstruction, not a portrait of an actual room. Leave the upper wall clear for a target timeline. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ASSET ID: ASSET-ECO-E02-S6-PANORAMA
CONTROLLED ASSET ID: AST-E02-S6-MASTER
DISPLAY AND STATION: Display 02 / E02-S6 / Monetary and fiscal transmission / anchor e02-s6
TOPIC: Policy transmission network through banks, budgets, firms and households
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer through an image element at x 0, y 0, width 1200 and height 675; vector charts, arrows, callout cards and text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: Wide city network panorama with a generic central bank style building at the left, a commercial bank operations floor in the centre, and a provincial town on the right containing a small factory, farm plots, homes, a school construction site and a public works depot. Broad channels link the buildings and pass through visible valve wheels, narrow bridges and plain clock faces with hands but no numerals. A separate ochre channel runs from a plain treasury building to public works and household support counters. Dark monsoon clouds and a damaged crop field at the far right signal a supply shock. Leave the sky pale for a multi channel vector map.
SVG HYBRID OVERLAY PACKAGE: Transmission chain for Interest rate and credit channels, Exchange rate asset price and expectations channels, Fiscal spending tax transfer and debt channels, and Policy coordination and a Madhya Pradesh supply shock case. Mark lags, valves, break points and the separate fiscal route.
DATA AND FACT GATE: RBI monetary policy and transmission evidence, official fiscal documents and a proved Madhya Pradesh application. No fixed lag or multiplier may be served without a source and period. Served release remains blocked until D1 evidence, D2 route confirmation, completed SVG overlay, accessible description, data twin and Auditor 2 proof are recorded.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements.
COPY-READY OMNI / MIDJOURNEY PROMPT:
Wide city network panorama with a generic central bank style building at the left, a commercial bank operations floor in the centre, and a provincial town on the right containing a small factory, farm plots, homes, a school construction site and a public works depot. Broad channels link the buildings and pass through visible valve wheels, narrow bridges and plain clock faces with hands but no numerals. A separate ochre channel runs from a plain treasury building to public works and household support counters. Dark monsoon clouds and a damaged crop field at the far right signal a supply shock. Leave the sky pale for a multi channel vector map. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

## Amendment 01: Whole Economy and English Context Annex, 4 November 2026

**Amendment rule:** The twelve Sprint 1 prompt entries above are preserved exactly as issued. Nothing in this amendment removes, replaces or advances those prompts, their controlled asset IDs or any image candidate state. This annex adds programme text and draft prompt preparation for the rest of Economics, followed by a limited English context annex.

**Status of annex entries:** `ANNEX PROMPT` entries are design preparation only. They are not controlled asset rows, not built assets and not served images. Before generation for production, the responsible unit must add or confirm a controlled row in the applicable ledger, close D1 evidence where facts or data are implied, confirm the D2 representation route, build the SVG or HTML overlay, provide a text twin and pass Auditor 2 review.

**Who creates what:**

- Auditor 2 writes the factual script, chooses table, HTML, SVG, chart or raster route, creates or reviews SVG prototypes, and reviews every candidate.
- The Chief Architect may create or patch raster candidates, especially where authority-side Polity scenes, historical references or local assets help.
- Kilo Code builds production Economy SVG and integrates only approved candidates under the relevant SpecKit unit.
- Cline adapts English mechanisms in inline SVG or native HTML. English raster scenes in this annex are optional context only and never carry grammar labels or rules.
- If Auditor 2 and the Chief cannot produce a proper candidate, Auditor 2 gives the user one exact copy-ready prompt for Omni Flow. The user returns the file as a candidate, not as a served asset.

**Universal candidate review:** Reject or patch when the scene has wrong people, wrong period clothing, wrong tools, wrong geography, anachronistic technology, unreadable composition, no safe overlay zone, weak grayscale contrast, a generic stock feeling, any readable or pseudo writing, any numeral, any logo, any official looking emblem, any invented map boundary or any visual implication of an unverified value.

**How to use this annex:**

1. Start from the display or English context need.
2. Confirm the station teaching object in the relevant unit or story.
3. Lock the factual script and D1 or source gate.
4. Register the asset before production generation.
5. Create the SVG or HTML overlay before judging the raster layer final.
6. Generate through Auditor 2 or Chief route where practical.
7. Use Omni Flow through the user when the first routes are not proper.
8. Record original file, hash, dimensions, prompt ID and creation route.
9. Review desktop, phone, grayscale and print behaviour.
10. Advance state only to the state actually proved.

## Whole Economy annex: Displays 03 to 26

One panoramic scene is prepared for each remaining display. A display scene is an opener or context layer. It does not replace station charts, equations, maps, tables, mechanism SVG, data twins or 4:3 Mains sketches. Station level prompts remain subject to each unit D2 decision.

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D03-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 03 / Growth, Planning and Structural Change
TOPIC: From agrarian production to planned industry and services
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide Indian development landscape moving from left to right in three connected eras without dates or signage: hand worked fields and village workshops on the left, a planned industrial town with a dam, power lines, rail siding and public buildings in the centre, and a modern service district with blank glass offices, logistics vehicles and digital workers on the right. Workers move along a broad road that links the three zones. Keep the sky pale for a structural change timeline.
SVG OR HTML OVERLAY PACKAGE: Vector timeline, sector share bars only from verified series, planning mechanism cards and structural change arrows.
DATA AND FACT GATE: Official national accounts, planning and sector evidence for the exact display stations. The scene alone cannot prove a chronology, share or policy effect.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide Indian development landscape moving from left to right in three connected eras without dates or signage: hand worked fields and village workshops on the left, a planned industrial town with a dam, power lines, rail siding and public buildings in the centre, and a modern service district with blank glass offices, logistics vehicles and digital workers on the right. Workers move along a broad road that links the three zones. Keep the sky pale for a structural change timeline. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D04-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 04 / Poverty, Work and Human Development
TOPIC: Work, care, schooling and household capability
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A compassionate wide panorama of one Indian settlement at morning: women and men leaving for farm, construction and workshop work, children entering a plain school, a small health centre with a queue, a clean water point, and a household courtyard where food, books and tools are being organised. The scene should show effort and dignity, not pity. Leave a calm upper band for capability and deprivation overlays.
SVG OR HTML OVERLAY PACKAGE: Vector capability cards, work status matrix and verified survey charts with data twins.
DATA AND FACT GATE: Official poverty, labour, health, education and human development sources for the exact indicators served. No poverty line, headcount or survey result may be implied by the picture.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A compassionate wide panorama of one Indian settlement at morning: women and men leaving for farm, construction and workshop work, children entering a plain school, a small health centre with a queue, a clean water point, and a household courtyard where food, books and tools are being organised. The scene should show effort and dignity, not pity. Leave a calm upper band for capability and deprivation overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D05-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 05 / Budget, Tax and Public Expenditure
TOPIC: Public money raised, allocated and spent
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide civic finance panorama with households and firms on the left placing plain unmarked tokens into three blank collection channels, a dignified treasury building in the centre, and public works on the right: a school, clinic, road crew, water pipeline and court building, all without inscriptions. Broad channels show collection, allocation and service delivery. Leave the upper sky for a budget flow diagram.
SVG OR HTML OVERLAY PACKAGE: Vector budget flow, tax structure tables, expenditure composition bars and receipt and payment reconciliation.
DATA AND FACT GATE: Official Union and Madhya Pradesh budget documents for the exact year and level of government. Tokens must not imply tax incidence, amount or fairness.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide civic finance panorama with households and firms on the left placing plain unmarked tokens into three blank collection channels, a dignified treasury building in the centre, and public works on the right: a school, clinic, road crew, water pipeline and court building, all without inscriptions. Broad channels show collection, allocation and service delivery. Leave the upper sky for a budget flow diagram. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D06-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 06 / Deficits, Debt and Fiscal Federalism
TOPIC: Borrowing, shared revenues and two levels of government
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide two level civic landscape: a large national treasury building on an upper terrace and a state secretariat style building on a lower terrace, connected by broad revenue channels and a balance bridge. On one side, workers add plain stone blocks to a growing stack that must be supported by a frame; on the other, service buildings receive resources. No flags with lettering, emblems or signs appear. Keep a pale central sky for deficit and debt bridges.
SVG OR HTML OVERLAY PACKAGE: Vector deficit stack, debt dynamics equation, Finance Commission transfer matrix and Centre and State comparison tables.
DATA AND FACT GATE: Official fiscal accounts, debt statistics and Finance Commission evidence. The visual stack must not imply a debt ratio, interest burden or transfer share.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide two level civic landscape: a large national treasury building on an upper terrace and a state secretariat style building on a lower terrace, connected by broad revenue channels and a balance bridge. On one side, workers add plain stone blocks to a growing stack that must be supported by a frame; on the other, service buildings receive resources. No flags with lettering, emblems or signs appear. Keep a pale central sky for deficit and debt bridges. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D07-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 07 / Money, Inflation and the RBI
TOPIC: Money creation, prices and central bank control room
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide institutional cutaway with a generic central bank style building on the left, commercial bank counters in the centre, and a household market on the right. Plain tokens move through lending and payment channels while a household basket of food, fuel and services sits in the foreground. A large blank gauge with a needle but no numbers faces the market. Leave the upper wall for policy rate and inflation overlays.
SVG OR HTML OVERLAY PACKAGE: Vector money multiplier steps, policy corridor, inflation decomposition and transmission valves.
DATA AND FACT GATE: RBI and official price sources for the exact period. The gauge cannot state an inflation rate, target or policy stance.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide institutional cutaway with a generic central bank style building on the left, commercial bank counters in the centre, and a household market on the right. Plain tokens move through lending and payment channels while a household basket of food, fuel and services sits in the foreground. A large blank gauge with a needle but no numbers faces the market. Leave the upper wall for policy rate and inflation overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D08-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 08 / Banking, Markets and Financial Inclusion
TOPIC: A bank branch, market finance and first time account users
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide financial inclusion panorama: a rural bank branch and business correspondent kiosk on the left, small traders and farmers using blank cards and mobile devices in the centre, and a modern market building with blank screens and bond and equity trading desks on the right. A secure bridge connects household savings to enterprise investment. Every screen, card and document is blank. Leave the sky for financial system layers.
SVG OR HTML OVERLAY PACKAGE: Vector financial system map, inclusion funnel, bank balance sheet cards and market instrument tables.
DATA AND FACT GATE: RBI, SEBI, NABARD or official survey evidence according to the station proposition. No return, account count or market movement may be implied visually.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide financial inclusion panorama: a rural bank branch and business correspondent kiosk on the left, small traders and farmers using blank cards and mobile devices in the centre, and a modern market building with blank screens and bond and equity trading desks on the right. A secure bridge connects household savings to enterprise investment. Every screen, card and document is blank. Leave the sky for financial system layers. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D09-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 09 / Land, Agriculture and Climate
TOPIC: Soil, rainfall, heat and farm choices
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide Central Indian farm landscape divided by a changing sky: irrigated green plots and a canal on the left, dry cracked rainfed plots under harsh sun in the centre, and a village adapting with shade trees, a check dam, solar pump and mixed crops on the right. Farmers inspect soil and seedlings. No weather chart, sign or numeral appears. Leave the upper sky for climate risk overlays.
SVG OR HTML OVERLAY PACKAGE: Vector land capability matrix, rainfall and temperature charts from verified data, adaptation decision tree and crop calendar.
DATA AND FACT GATE: Official land, agriculture, meteorological and climate evidence for the exact geography and period. The scene cannot prove climate trend or yield loss.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide Central Indian farm landscape divided by a changing sky: irrigated green plots and a canal on the left, dry cracked rainfed plots under harsh sun in the centre, and a village adapting with shade trees, a check dam, solar pump and mixed crops on the right. Farmers inspect soil and seedlings. No weather chart, sign or numeral appears. Leave the upper sky for climate risk overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D10-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 10 / Farm Inputs, Institutions and Innovation
TOPIC: Seed, water, soil knowledge and farm institutions
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide agricultural innovation panorama: a seed production plot and soil testing table on the left, a cooperative input store with blank sacks and a micro irrigation demonstration in the centre, and farmers observing a weather mast, solar pump and small drone over a trial field on the right. A woman scientist and extension worker examine leaves with farmers. Leave a pale upper zone for input and institution overlays.
SVG OR HTML OVERLAY PACKAGE: Vector input chain, water productivity tables, institutional map and innovation adoption steps.
DATA AND FACT GATE: Official agricultural research, input, irrigation and institutional sources. The scene cannot claim a yield gain, subsidy, water saving or adoption rate.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide agricultural innovation panorama: a seed production plot and soil testing table on the left, a cooperative input store with blank sacks and a micro irrigation demonstration in the centre, and farmers observing a weather mast, solar pump and small drone over a trial field on the right. A woman scientist and extension worker examine leaves with farmers. Leave a pale upper zone for input and institution overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D11-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 11 / Agricultural Markets and Value Chains
TOPIC: From farm gate to processor, cold chain and consumer
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide value chain panorama beginning with harvest crates at a farm gate on the left, a grading yard and weighing platform with blank dial in the centre left, a processing unit and cold storage in the centre right, and a retail market and household table on the far right. Trucks and handcarts move along one road. Packaging is blank. Leave the sky for margin and loss overlays.
SVG OR HTML OVERLAY PACKAGE: Vector value chain, price spread waterfall from registered values, market institution table and loss points.
DATA AND FACT GATE: Official market, price, processing and logistics evidence. Carton size, truck number or queue length must not imply volume, margin or wastage.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide value chain panorama beginning with harvest crates at a farm gate on the left, a grading yard and weighing platform with blank dial in the centre left, a processing unit and cold storage in the centre right, and a retail market and household table on the far right. Trucks and handcarts move along one road. Packaging is blank. Leave the sky for margin and loss overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D12-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 12 / Food Security and Allied Livelihoods
TOPIC: Grain, milk, fish, poultry and household access
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide food system panorama: grain sacks being loaded into a clean warehouse on the left, a fair price style distribution counter with blank cards in the centre, and dairy animals, a fish pond and poultry sheds around a village on the right. A family receives a balanced food basket in the foreground. All sacks, cards and buildings are unmarked. Leave the upper band for availability, access and nutrition overlays.
SVG OR HTML OVERLAY PACKAGE: Vector food balance steps, public distribution flow, nutrition matrix and allied livelihood cards.
DATA AND FACT GATE: Official food, public distribution, livestock, fisheries and nutrition sources. The scene cannot prove entitlement, leakage, stock adequacy or nutrition status.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide food system panorama: grain sacks being loaded into a clean warehouse on the left, a fair price style distribution counter with blank cards in the centre, and dairy animals, a fish pond and poultry sheds around a village on the right. A family receives a balanced food basket in the foreground. All sacks, cards and buildings are unmarked. Leave the upper band for availability, access and nutrition overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D13-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 13 / Industry, MSMEs and Jobs
TOPIC: Large plant, small workshop and worker skill formation
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide industrial employment panorama with a large modern plant on the left, a dense cluster of small workshops producing tools, garments and food products in the centre, and a skill training workshop on the right. Workers of different ages and genders operate machines, inspect quality and load finished goods. All packaging and screens are blank. Leave the sky for industry and employment overlays.
SVG OR HTML OVERLAY PACKAGE: Vector industrial structure, MSME finance and compliance map, employment quality matrix and verified production charts.
DATA AND FACT GATE: Official industry, enterprise and labour evidence. Factory scale and worker count must not imply output, employment elasticity or informality.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide industrial employment panorama with a large modern plant on the left, a dense cluster of small workshops producing tools, garments and food products in the centre, and a skill training workshop on the right. Workers of different ages and genders operate machines, inspect quality and load finished goods. All packaging and screens are blank. Leave the sky for industry and employment overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D14-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 14 / Infrastructure, Energy and Logistics
TOPIC: Roads, rail, power and freight as one network
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide infrastructure panorama at dawn: a highway and rail line crossing farmland on the left, a logistics park with blank containers and cranes in the centre, and a power landscape with transmission towers, solar panels, wind turbines and a substation on the right. Workers maintain track, road and electrical equipment. Leave the sky pale for network and cost overlays.
SVG OR HTML OVERLAY PACKAGE: Vector network map without invented boundaries, energy balance, logistics cost chain and project appraisal table.
DATA AND FACT GATE: Official transport, energy and logistics sources. The scene cannot prove capacity, completion, generation mix or logistics cost.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide infrastructure panorama at dawn: a highway and rail line crossing farmland on the left, a logistics park with blank containers and cranes in the centre, and a power landscape with transmission towers, solar panels, wind turbines and a substation on the right. Workers maintain track, road and electrical equipment. Leave the sky pale for network and cost overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D15-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 15 / Services, Digital Work and Tourism
TOPIC: Care, code, travel and hospitality work
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide services panorama divided into connected workplaces: a hospital and school service zone on the left, digital workers at blank screens and a data support office in the centre, and tourists at a generic Central Indian heritage style sandstone site with guides and craft sellers on the right. No monument is copied exactly and no sign is readable. Leave the sky for services composition overlays.
SVG OR HTML OVERLAY PACKAGE: Vector services taxonomy, digital work value chain, tourism multiplier cautions and employment quality cards.
DATA AND FACT GATE: Official services, digital economy and tourism evidence. Visitor density and screen activity must not imply receipts, productivity or platform work counts.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide services panorama divided into connected workplaces: a hospital and school service zone on the left, digital workers at blank screens and a data support office in the centre, and tourists at a generic Central Indian heritage style sandstone site with guides and craft sellers on the right. No monument is copied exactly and no sign is readable. Leave the sky for services composition overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D16-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 16 / External Sector and the Global Order
TOPIC: Ports, payments, migration and global shocks
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide external sector panorama with an Indian port and cargo ship on the left, an airport freight terminal and software office in the centre, and households receiving support from overseas workers shown only through a distant plain city and travel corridor on the right. Containers and documents are blank. Storm clouds gather beyond the port while a reserve vault building remains calm in the foreground. Leave the sky for balance of payments overlays.
SVG OR HTML OVERLAY PACKAGE: Vector balance of payments identity, trade composition, capital flow valves and exchange rate transmission.
DATA AND FACT GATE: RBI, commerce and official external sector evidence. Ship or container volume must not imply exports, imports, reserves or remittances.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide external sector panorama with an Indian port and cargo ship on the left, an airport freight terminal and software office in the centre, and households receiving support from overseas workers shown only through a distant plain city and travel corridor on the right. Containers and documents are blank. Storm clouds gather beyond the port while a reserve vault building remains calm in the foreground. Leave the sky for balance of payments overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D17-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 17 / Madhya Pradesh Macro Profile
TOPIC: One state economy across farm, town, forest and industry
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide Central Indian state landscape without a map outline: black soil farm plots and a river on the left, a district town with markets, schools and public offices in the centre, and forest edge villages, a small industrial estate and highway on the right. The scene should feel specific through land, crops, stone, forest and settlement patterns while avoiding a copied landmark. Leave the sky for macro profile overlays.
SVG OR HTML OVERLAY PACKAGE: Vector state accounts bridge, sector cards, district comparison only from opened tables and Madhya Pradesh specific traps.
DATA AND FACT GATE: Madhya Pradesh Economic Survey, state accounts and official statistical sources. The landscape cannot prove growth, per capita income or district rank.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide Central Indian state landscape without a map outline: black soil farm plots and a river on the left, a district town with markets, schools and public offices in the centre, and forest edge villages, a small industrial estate and highway on the right. The scene should feel specific through land, crops, stone, forest and settlement patterns while avoiding a copied landmark. Leave the sky for macro profile overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D18-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 18 / Madhya Pradesh Agriculture, Water and Food
TOPIC: Wheat, soybean, pulses, rivers and food access in Madhya Pradesh
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide Madhya Pradesh farm and water panorama: wheat and soybean style fields in the foreground, a canal and farm pond in the centre, a procurement yard with blank grain sacks on the right, and low forested hills in the distance. Farmers inspect crop rows and a pump operator opens a channel gate. Leave the upper sky for crop and water overlays.
SVG OR HTML OVERLAY PACKAGE: Vector crop water matrix, irrigation source bars from verified data, procurement flow and food access cards.
DATA AND FACT GATE: Madhya Pradesh agriculture, water and food official sources. Field colour and water level must not imply yield, irrigation coverage or procurement volume.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide Madhya Pradesh farm and water panorama: wheat and soybean style fields in the foreground, a canal and farm pond in the centre, a procurement yard with blank grain sacks on the right, and low forested hills in the distance. Farmers inspect crop rows and a pump operator opens a channel gate. Leave the upper sky for crop and water overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D19-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 19 / Madhya Pradesh Industry, MSMEs and Investment
TOPIC: Industrial estates, workshops and investment logistics in Madhya Pradesh
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide Madhya Pradesh industry panorama with a food processing unit and engineering workshops on the left, a logistics road and rail siding in the centre, and a new industrial estate with training centre and solar roofs on the right. Workers and entrepreneurs inspect machinery and finished goods with blank packaging. Low hills and farmland frame the estate. Leave the sky for investment and employment overlays.
SVG OR HTML OVERLAY PACKAGE: Vector industrial location factors, MSME ecosystem, investment promise versus grounding table and jobs matrix.
DATA AND FACT GATE: Madhya Pradesh industry and investment official evidence. Buildings and workers must not imply invested capital, grounded projects or jobs created.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide Madhya Pradesh industry panorama with a food processing unit and engineering workshops on the left, a logistics road and rail siding in the centre, and a new industrial estate with training centre and solar roofs on the right. Workers and entrepreneurs inspect machinery and finished goods with blank packaging. Low hills and farmland frame the estate. Leave the sky for investment and employment overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D20-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 20 / Madhya Pradesh Natural Resources
TOPIC: Forests, minerals, rivers and conservation duties
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide natural resource panorama of Central India: sal and teak style forest with forest dwellers collecting minor produce on the left, a river and restored mined slope in the centre, and a carefully fenced mineral excavation with water treatment ponds on the right. Wildlife is distant and generic. No sign, emblem or company marking appears. Leave the sky for resource governance overlays.
SVG OR HTML OVERLAY PACKAGE: Vector resource stock and flow distinctions, rights and royalty chain, restoration steps and conservation conflict matrix.
DATA AND FACT GATE: Official forest, mining, water and environment evidence. The scene cannot prove reserve size, forest cover change, royalty or ecological damage.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide natural resource panorama of Central India: sal and teak style forest with forest dwellers collecting minor produce on the left, a river and restored mined slope in the centre, and a carefully fenced mineral excavation with water treatment ponds on the right. Wildlife is distant and generic. No sign, emblem or company marking appears. Leave the sky for resource governance overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D21-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 21 / Madhya Pradesh Human Development and Skills
TOPIC: Schooling, health, nutrition and work readiness
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide human development panorama in a Madhya Pradesh district town and nearby village: children entering a school, an adolescent skill workshop, a primary health centre, an anganwadi style courtyard with caregivers and a clean drinking water point. Young women and men practise electrical, tailoring, computer and health skills at blank workstations. Leave the upper band for capability overlays.
SVG OR HTML OVERLAY PACKAGE: Vector human development chain, learning and health tables from official surveys, skills pipeline and gender barriers matrix.
DATA AND FACT GATE: Madhya Pradesh education, health, nutrition and skills official evidence. Smiling faces and buildings must not imply learning, mortality, nutrition or placement outcomes.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide human development panorama in a Madhya Pradesh district town and nearby village: children entering a school, an adolescent skill workshop, a primary health centre, an anganwadi style courtyard with caregivers and a clean drinking water point. Young women and men practise electrical, tailoring, computer and health skills at blank workstations. Leave the upper band for capability overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D22-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 22 / Madhya Pradesh Rural, Urban and Tribal Economies
TOPIC: Village livelihoods, city work and tribal resource rights
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A respectful wide panorama linking three Madhya Pradesh living economies: a farm village with livestock and a haat on the left, a forest edge tribal settlement with minor forest produce and a community meeting in the centre, and a growing town with construction, transport and service work on the right. A road and bus connect the settlements without signage. Leave the sky for livelihood and rights overlays.
SVG OR HTML OVERLAY PACKAGE: Vector livelihood portfolios, migration chain, land and forest rights table and urban informal work matrix.
DATA AND FACT GATE: Official Census, survey, tribal, rural and urban sources. Dress and settlement form must not be used as a stereotype or as proof of income and rights status.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A respectful wide panorama linking three Madhya Pradesh living economies: a farm village with livestock and a haat on the left, a forest edge tribal settlement with minor forest produce and a community meeting in the centre, and a growing town with construction, transport and service work on the right. A road and bus connect the settlements without signage. Leave the sky for livelihood and rights overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D23-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 23 / Madhya Pradesh Public Finance and Administration
TOPIC: State revenue, district administration and public service delivery
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide state administration panorama with a treasury style building on the left, a district office courtyard in the centre where citizens use blank service counters, and field delivery on the right: a road inspection, school repair and water scheme maintenance. Files and screens are blank. Broad channels link revenue, allocation and field outcomes. Leave the upper sky for fiscal overlays.
SVG OR HTML OVERLAY PACKAGE: Vector state budget flow, own revenue and transfer tables, administrative delivery chain and fiscal risk cards.
DATA AND FACT GATE: Madhya Pradesh budget, finance accounts, CAG and department sources according to proposition. Office activity must not imply efficiency, leakage or fiscal space.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide state administration panorama with a treasury style building on the left, a district office courtyard in the centre where citizens use blank service counters, and field delivery on the right: a road inspection, school repair and water scheme maintenance. Files and screens are blank. Broad channels link revenue, allocation and field outcomes. Leave the upper sky for fiscal overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D24-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 24 / Statistics and Evidence
TOPIC: Survey fieldwork, records and careful inference
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide evidence production panorama: survey workers speaking with households and farmers on the left using blank tablets and paper forms, a records office with maps pinned as blank shapes in the centre, and analysts comparing blank charts and sample baskets on the right. A large magnifying lens rests over a small group of household objects without labels. Leave the upper wall for sampling and error overlays.
SVG OR HTML OVERLAY PACKAGE: Vector survey lifecycle, sampling and non sampling error table, revision ladder and evidence quality checklist.
DATA AND FACT GATE: Official statistical methodology for the exact survey or index. The scene cannot prove representativeness, response quality or estimate precision.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide evidence production panorama: survey workers speaking with households and farmers on the left using blank tablets and paper forms, a records office with maps pinned as blank shapes in the centre, and analysts comparing blank charts and sample baskets on the right. A large magnifying lens rests over a small group of household objects without labels. Leave the upper wall for sampling and error overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D25-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 25 / Schemes and Delivery Systems
TOPIC: Eligibility, payment, service and grievance in one delivery chain
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide public delivery panorama: a village help desk with blank application forms on the left, a bank and service kiosk in the centre, and completed public goods on the right including a repaired handpump, a house under construction and a student travelling to school. A separate grievance counter with a listening official sits in the foreground. Leave the sky for delivery chain overlays.
SVG OR HTML OVERLAY PACKAGE: Vector eligibility funnel, payment and service chain, exclusion and grievance matrix and outcome evidence table.
DATA AND FACT GATE: Official scheme guidelines, budgets, dashboards only after opening, and evaluations. A completed house or queue must not imply coverage, payment success or outcome.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide public delivery panorama: a village help desk with blank application forms on the left, a bank and service kiosk in the centre, and completed public goods on the right including a repaired handpump, a house under construction and a student travelling to school. A separate grievance counter with a listening official sits in the foreground. Leave the sky for delivery chain overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ANNEX-ECO-D26-PANORAMA-DRAFT
DISPLAY OR CONTEXT: Display 26 / Budgets, Surveys and the Current Economy
TOPIC: Reading current releases without chasing headlines
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: SVG viewBox 0 0 1200 675; bottom raster layer only where the station D2 record approves it; vector charts, arrows, callout cards and editable text above it; minimum raster output 2400 x 1350 px
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide current economy reading room panorama: officials and students at long tables with thick blank budget and survey volumes on the left, a wall of blank charts and release calendars without writing in the centre, and windows opening to farms, factories, markets and a transport hub on the right. A clock face has hands but no numerals. Leave the wall pale for release and vintage overlays.
SVG OR HTML OVERLAY PACKAGE: Vector release calendar, budget document map, vintage comparison, current evidence expiry and headline trap cards.
DATA AND FACT GATE: The exact current budget, survey and release files used in the display. Blank charts must not imply a trend, forecast or market judgement.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide current economy reading room panorama: officials and students at long tables with thick blank budget and survey volumes on the left, a wall of blank charts and release calendars without writing in the centre, and windows opening to farms, factories, markets and a transport hub on the right. A clock face has hands but no numerals. Leave the wall pale for release and vintage overlays. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

## English context annex: optional scenes only

English is primarily a text, table, sentence strip and SVG book. Raster scenes are not required for grammar and must not be used to decorate every station. The entries below are held as optional context preparations for chapter openers or passage setting. They require separate English asset registration, Cline production need, Auditor 2 approval and a complete text twin before generation for served use. The existing sixteen English SVG prototypes remain the primary visual route.

================================================================================
ANNEX PROMPT ID: ENG-CTX-P00-PANORAMA-DRAFT
DISPLAY OR CONTEXT: P00 Sentence Anatomy Primer
TOPIC: A district library where one sentence becomes visible
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: Optional HTML chapter context layer at 16:9; editable SVG or native HTML mechanism remains the teaching surface; minimum raster output 2400 x 1350 px if a registered English asset is later approved
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A calm wide view inside an Indian district library and study room: a young clerk reads a letter at a wooden desk, other candidates read and write at long tables, and a librarian shelves plain books with blank spines. Warm window light creates clear foreground space. No readable page, poster, clock number or sign appears.
SVG OR HTML OVERLAY PACKAGE: Use only as an optional chapter context background. The sentence strip, finite verb, subject, object and text twin remain editable HTML or SVG.
DATA AND FACT GATE: No grammar fact may be taken from the image. Production use requires English asset registration and the approved P00 source row.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A calm wide view inside an Indian district library and study room: a young clerk reads a letter at a wooden desk, other candidates read and write at long tables, and a librarian shelves plain books with blank spines. Warm window light creates clear foreground space. No readable page, poster, clock number or sign appears. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ENG-CTX-G01-PANORAMA-DRAFT
DISPLAY OR CONTEXT: G01 Tenses, Sequence and Conditionals
TOPIC: One office file through a working day
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: Optional HTML chapter context layer at 16:9; editable SVG or native HTML mechanism remains the teaching surface; minimum raster output 2400 x 1350 px if a registered English asset is later approved
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide district office panorama progressing through soft morning, noon and evening light: a clerk receives a file, examines it with colleagues, sends it for signature, and places it in an outgoing tray. Documents and screens are blank and clocks have hands but no numerals. Keep a pale upper band for a timeline.
SVG OR HTML OVERLAY PACKAGE: Use only as optional context behind or beside the editable tense timeline. Time point, aspect and verb assembly remain in SVG and HTML.
DATA AND FACT GATE: No tense rule or sequence may be inferred from clothing, light or file position without the station text and source proof.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide district office panorama progressing through soft morning, noon and evening light: a clerk receives a file, examines it with colleagues, sends it for signature, and places it in an outgoing tray. Documents and screens are blank and clocks have hands but no numerals. Keep a pale upper band for a timeline. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ENG-CTX-G08-PANORAMA-DRAFT
DISPLAY OR CONTEXT: G08 Transformation of Sentences
TOPIC: A long public process with one main route and supporting rooms
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: Optional HTML chapter context layer at 16:9; editable SVG or native HTML mechanism remains the teaching surface; minimum raster output 2400 x 1350 px if a registered English asset is later approved
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide cutaway of a public office building with one clear central corridor and smaller connected rooms for records, inspection, accounts and dispatch. A citizen file carried by a clerk follows the central route while side rooms add checks. All doors, files and boards are blank. Leave the roofline pale for a transformation route overlay.
SVG OR HTML OVERLAY PACKAGE: Use only as a context metaphor if Cline and Auditor review find it helpful. Input form, output form and meaning check labels remain in editable SVG and HTML.
DATA AND FACT GATE: Architecture cannot prove that a transformation preserves meaning. The text twin and sentence evidence control the teaching.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide cutaway of a public office building with one clear central corridor and smaller connected rooms for records, inspection, accounts and dispatch. A citizen file carried by a clerk follows the central route while side rooms add checks. All doors, files and boards are blank. Leave the roofline pale for a transformation route overlay. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ENG-CTX-G14-PASSAGE-DRAFT
DISPLAY OR CONTEXT: G14 Comprehension and Precis
TOPIC: Repairing a town water supply after a breakdown
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: Optional HTML chapter context layer at 16:9; editable SVG or native HTML mechanism remains the teaching surface; minimum raster output 2400 x 1350 px if a registered English asset is later approved
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide small town water repair scene: workers inspect an exposed pipe, a supervisor checks a valve, residents wait with vessels at a temporary tanker, and a repaired standpost begins to serve a queue. Vehicles, boards and uniforms carry no writing. Leave the sky calm for an optional context caption.
SVG OR HTML OVERLAY PACKAGE: Use only to set an original administrative passage scene. Every passage question, precis and key remains original text reviewed by Auditor 2.
DATA AND FACT GATE: The image cannot supply passage facts, answer a question or imply a real scheme, place or date.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide small town water repair scene: workers inspect an exposed pipe, a supervisor checks a valve, residents wait with vessels at a temporary tanker, and a repaired standpost begins to serve a queue. Vehicles, boards and uniforms carry no writing. Leave the sky calm for an optional context caption. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ENG-CTX-G14-PANORAMA-DRAFT
DISPLAY OR CONTEXT: G14 Comprehension and Precis
TOPIC: Reading a public record with care
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: Optional HTML chapter context layer at 16:9; editable SVG or native HTML mechanism remains the teaching surface; minimum raster output 2400 x 1350 px if a registered English asset is later approved
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A wide public library reading room with candidates studying thick blank reports, a librarian helping a reader find a volume, and a long table where one reader compares several open blank pages. Book spines, pages, posters and screens contain no readable or pseudo writing. Leave a pale wall for a reading route overlay.
SVG OR HTML OVERLAY PACKAGE: Use only as a chapter context layer. Passage claims, inference limits, paragraph functions and compression choices remain in the served text and editable overlays.
DATA AND FACT GATE: No answer may be derived from the scene. Every comprehension answer must be anchored in the passage.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A wide public library reading room with candidates studying thick blank reports, a librarian helping a reader find a volume, and a long table where one reader compares several open blank pages. Book spines, pages, posters and screens contain no readable or pseudo writing. Leave a pale wall for a reading route overlay. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

================================================================================
ANNEX PROMPT ID: ENG-CTX-G15-PANORAMA-DRAFT
DISPLAY OR CONTEXT: G15 Translation Between Hindi and English
TOPIC: Two language desks in one district office
STATUS: Draft prompt preparation only. Controlled asset registration, source gate, D2 approval, overlay and Auditor proof remain pending.
TARGET ASPECT RATIO: 16:9
INTENDED CONTAINER: Optional HTML chapter context layer at 16:9; editable SVG or native HTML mechanism remains the teaching surface; minimum raster output 2400 x 1350 px if a registered English asset is later approved
ART STYLE: Academic textbook editorial plate, detailed semi flat lithographic linework, natural Indian settings and proportions, muted navy, teal, amber and green palette, high contrast focal plane, clean off white parchment negative space, print publication quality at 300 DPI.
FOCAL SUBJECT: A respectful wide view of two adjoining district office desks: one officer drafts on blank paper, another compares two blank folders and speaks with a citizen, while a third checks a file before dispatch. The room suggests Hindi and English administrative work through people and workflow only. Every page, screen, stamp and board is blank.
SVG OR HTML OVERLAY PACKAGE: Use only after the G15 official bilingual gate closes. Sentence skeletons, Hindi text, English text and keys remain fully editable in HTML.
DATA AND FACT GATE: The image cannot prove official scope, translation quality or terminology. No production use before the deposited official basis passes audit.
CREATION ROUTE: Auditor 2 prepares the SVG geometry and factual script first. The Chief Architect may create or patch the raster candidate. If neither route produces a proper candidate, Auditor 2 issues this exact prompt to the user for Omni Flow generation. The returned file remains a candidate until controlled intake and review.
CRITICAL RESTRICTION: STRICTLY ZERO TEXT, ZERO LETTERS, ZERO NUMBERS, ZERO READABLE SIGNAGE. Zero pseudo writing, zero logos, zero watermarks and zero official looking emblems. All typography, values, arrows, labels and conclusions will be overlaid by SVG vector elements or supplied in HTML.
COPY-READY OMNI FLOW / IMAGE PROMPT:
A respectful wide view of two adjoining district office desks: one officer drafts on blank paper, another compares two blank folders and speaks with a citizen, while a third checks a file before dispatch. The room suggests Hindi and English administrative work through people and workflow only. Every page, screen, stamp and board is blank. editorial academic textbook illustration, detailed semi flat lithographic linework, natural proportions, cinematic natural lighting, muted architectural colours, clean parchment negative space, high contrast focal plane, no text, no words, no letters, no numbers, no logos, no watermark, no readable signage, print publication quality --ar 16:9 --style raw --v 6.0
================================================================================

## Amendment closing rule

The original twelve Sprint 1 entries remain the only entries in this file tied to the Sprint 1 candidate manifest. Annex entries do not change their status. No annex prompt may be counted as a controlled prompt release, generated candidate, built asset or served image until the responsible Cline or Kilo return registers it and Auditor 2 reviews the resulting candidate and overlay.

When a candidate is not proper, Auditor 2 should issue a repair prompt naming the exact defect: wrong subject, wrong period, wrong clothing, wrong object, pseudo writing, poor crop, weak contrast, generic setting or unsafe factual implication. The Chief Architect may patch the image or supply a better authority-side candidate. If the repaired route still fails, the user should take the exact final prompt to Omni Flow and return the file for controlled intake.

**Amendment verdict:** **TWELVE SPRINT 1 PROMPTS PRESERVED. WHOLE ECONOMY AND LIMITED ENGLISH CONTEXT PREPARATION ADDED. NO NEW IMAGE IS GENERATED, BUILT OR SERVED BY THIS AMENDMENT.**
