# Whole Book Blueprint 01: gap analysis

## 1. Executive verdict

The project does **not** primarily suffer from a lack of plans or research. It suffers from five conversion gaps:

1. **Verification gap:** research exists, but very little has completed source entailment.
2. **Explanation gap:** station density is extremely uneven, from 86 word stubs to a 7,366 word mega station by the canonical station counter.
3. **Visual information gap:** many SVGs label a topic but do not yet carry the people, mechanism, result and limits that make it understandable.
4. **Product gap:** display Chapters 27 and 28 do not exist, so the book has content without its final examination engine.
5. **Governance gap:** counts, visual registers and specification pins drift because several surfaces count different things.

The right response is not a complete rewrite. The book already has a strong skeleton: 28 blueprints, research for all 26 content chapters, 32 production source pages and 387 stations. The next phase should protect what exists, verify it, rebalance it and convert factual prose into structured explanation.

## 2. Measured baseline

Originally measured from implementor `aa3dbda3ca2615032b71845f2300229f6b895a03` and planner `8599999037ea1bdfaa96fd36bc6d79e4ccd2afd3`, then independently remeasured by the planner at implementor `bfe37cd`. Station word figures below use the canonical `tools/station_words.py --all` station lines at that remeasurement baseline.

| Measure | Current reading | Interpretation |
|---|---:|---|
| Display chapters planned | 28 | Complete architecture exists |
| Chapter blueprints | 28 | Planning coverage is not the main gap |
| Content chapters with research | 26 of 26 | Research coverage exists |
| Research parts answered | 23 | Build and verification now dominate |
| Production source pages for Chapters 01 to 26 | 32 | Chapters 01, 03 and 07 are split |
| Missing display chapters | 2 | Chapters 27 and 28 |
| Stations in production source | 387 | Large teaching surface already exists |
| Built SVG figures on content pages | 392 | Visual volume is high |
| Book source scene tokens | 7 | Scene use in the book build is very low |
| Figure allowance lines | 93 | Ledger remains at its reduced cap |
| SVG figures below 11 rendered px at 980 | 71 | Font floor failure remains material |
| Stations under 350 measured prose words | 131 | Thin station risk |
| Stations between 350 and 700 words | 183 | Present target band for core teaching |
| Stations over 700 words | 73 | Split or carrier conversion candidates |
| Stations over 1,000 words | 43 | Reading load is concentrated |
| Median station | 445 words | Centre is healthy |
| Mean station | 592.4 words | Mega stations pull the mean upward |
| Largest station | 7,366 station body words | `p3-s6` in `01c-crown-and-transfer`, legacy anchor `s1-12c`; the planner reproduced the packet 7,374 count on its heading inclusive split |
| SVG text node profile | 94 under 15 nodes; 211 at 15 to 34; 74 at 35 to 69; 13 at 70 or above | Many figures are structurally thin |

Canonical word rule, adopted in WB-D05: `tools/station_words.py` counts `polity/book/src`, treats an h2 with an id as a station, strips SVG and comments, unescapes entities, excludes the station heading from the station body count and counts the opening block separately. Production returns must quote the exact command.

## 3. The real status by layer

| Layer | Status | Gap |
|---|---|---|
| Architecture | Strong | One stale planned navigation row still names an elite document at display 28 |
| Chapter blueprints | Complete in count | Older station word guidance and newer rounds need one class based band |
| Research blocks | Complete in count | Entailment and source opening are far behind |
| Production pages | Chapters 01 to 26 exist | Quality and density differ sharply by chapter |
| Explanation | Uneven | Some stations are essays, some are outlines, some repeat tables in prose |
| SVG | Extensive | Thin plates, duplicate plates and small type remain |
| Raster scenes | Assets exist | Book, notes, register and prompt surfaces do not yet agree |
| Interactive annotation | One planner prototype | Production layout and checker do not yet exist |
| Madhya Pradesh | Mostly present | Depth and data freshness are uneven; Chapter 22 lacks an explicit MP station heading |
| Current affairs | Present in many chapters | Expiry and review discipline are not uniform |
| Prelims system | Blueprint only | Official papers, ledger and product missing |
| Mains system | Old method ancestor only | Facsimile, bank, models and Hindi models missing |
| Quality instruments | Several strong checkers | Render, plate context, annotation, exam and facsimile checkers still owed |

## 4. Priority zero gaps: truth and trust

### G01. Entailment is the largest hidden gap

The entailment report on the implementor tree covers 359 blocks in five parts. It records:

- 1 entailment verified block;
- 358 unchecked blocks without the seven field attestation;
- 0 failed blocks.

The planner status expresses the same problem at book scale: only one block has been checked against a registered source text. Schema clean research is therefore not yet verified research.

**Fill:** enrol blocks by risk, not by page order. Start with numbers, dates, office holders, case holdings, current affairs and any sentence using all, every, no, never, first, only or largest.

### G02. Count governance is not yet single source

Examples visible at the baseline:

- Planner status reports 1,595 research blocks.
- The pack manifest reports 1,593 blocks in the parts.
- The entailment report covers only 359 blocks.
- Scene surfaces once used different denominators: 41 formerly served, 48 scene prompts and 51 Chapter 01 register rows. `REPORT-IMAGES-01.md` at `bfe37cd` reconciles all 76 files in `polity/assets/img` as 7 served, 34 retired and 35 unused.
- The figure allowance ledger is keyed by figure ordinal, so a renumber can silently repoint a row.

These are not cosmetic disagreements. A prompt built from the wrong denominator creates false acceptance.

**Planner adopted fill:** `tools/station_words.py` is the station counter; `tools/check_render.py` will be the render counter; `tools/book_status.py` must generate `polity/audit/GENERATED-STATUS-01.md`; figure identity migrates to station plus figure slug; `polity/audit/REPORT-IMAGES-01.md` remains the image register. Every report number names its command.

### G03. Missing render and context instruments

At the remeasurement baseline, `tools/check_plate_context.py` exists and reports 234 plates, 8 declared and 226 not declared. Still owed are:

- `tools/check_render.py`;
- `tools/check_markers.py`;
- `tools/check_annot.py`;
- `tools/check_exam_items.py`;
- `tools/check_facsimile.py`;
- `tools/book_status.py`.

**Planner adopted fill:** R3 completes the R3 instruments before a whole book visual sweep. `check_plate_context.py` runs in `--strict` for new plates only until R8 makes it green overall. Each checker must be proven on a deliberately broken sample.

### G04. Stale architecture row

The implementor build lists still contain a planned `28-elite-document` row. The elite document argument is display Chapter 03. Display Chapter 28 is the Mains Answer Lab. Leaving the row creates a false missing chapter and a live navigation bug.

**Planner adopted fill, R3 item 3:** delete the row at `tools/build_book.py:130` and the matching row at `tools/build_polity.py:152`; correct `tools/chapter_data_c.py:197` and `tools/make_prompts.py:54` in the same commit; extend `check_numbering.py` so a planned row cannot hold a display number owned by another chapter.

## 5. Priority zero gaps: missing products

### G05. Chapter 27, Prelims Question Bank, does not exist

Missing objects:

- official paper corpus;
- question ledger;
- UPSC track;
- MPPSC track;
- other State commission ledger;
- disputed key register;
- timed mocks;
- item level links to content stations.

**Fill:** build the ledger and a 20 item gold proof before bulk ingestion. No question may be invented or copied from an unofficial compilation as authority.

### G06. Chapter 28, Mains Answer Lab, does not exist

Missing objects:

- final method stations;
- question bank;
- demand decodes and skeletons;
- handwritten facsimile proof;
- 12 immediate practice facsimile models, with any 50 to 70 set deferred until R-36 lands;
- MPPSC and Hindi model set;
- repeat theme ledger;
- last 90 days protocol.

**Fill:** settle one facsimile proof before writing models at scale. A model bank built before the page form is settled would need to be rebuilt.

## 6. Priority one gaps: explanation quality

### G07. Density imbalance

| Pattern | Evidence | Learning harm |
|---|---|---|
| Mega stations | 43 stations over 1,000 words | Working memory overload; weak revision value |
| Thin stations | 131 stations under 350 words | Topic is named but mechanism and example may be absent |
| Chapter concentration | Chapter 01 has 67,793 station body words and median 1,191 by `station_words.py` | One chapter behaves like an archive while others behave like notes |
| Top heavy new chapters | Chapters 24 to 26 sit near the upper prose band | Little room for updates without exceeding the band |
| All thin chapter | Chapter 09 has all 11 stations under 350 by this packet count | High value doctrine needs richer case and worked layers |

**Fill:** classify stations as core, map, card, ledger or archive. Apply different word rules by class. Split archive stations. Enrich thin core stations through plates and worked examples before adding prose.

### G08. Prose and plate duplication

Many stations still teach a table once in prose and again in a figure, or place a thin figure beside a full paragraph. This creates length without new understanding.

**Fill:** for each conversion, list every fact and assign one primary home: plate, prose, footer, caption or data twin. Prose may interpret a plate fact but should not repeat the whole list.

### G09. Generic paragraph risk

A generic paragraph usually has these marks:

- no article, section, date, person or number;
- broad words such as significant, comprehensive, various and landmark without a test;
- no example;
- no limit or counter case;
- no sentence a candidate can reuse.

**Fill:** apply the claim sentence test in `04-EXPLANATION-AND-VISUAL-INFORMATION-SYSTEM.md`. Every teaching paragraph must contain a proposition, evidence and implication, or be cut.

### G10. Concept before mechanism

Several subject areas need a stronger how layer:

- citizenship status decisions;
- Article 3 consent and reorganisation;
- rights restriction tests;
- amendment and basic structure case movement;
- governor assent;
- emergency clocks;
- fiscal federal transfers;
- tribunal appeals;
- election disqualification;
- district administration and service delivery.

**Fill:** each such station needs one journey, room, clock, bench or switchboard visual with a worked example.

## 7. Priority one gaps: visual information

### G11. Small type remains widespread

71 of 392 built SVG figures fall below 11 rendered px at 980 under the packet calculation. Concentration is highest in:

| Display chapter | Below floor figures |
|---|---:|
| 07 Fundamental Rights | 17 of 17 |
| 11 Union Executive | 13 of 13 |
| 23 Non-Constitutional Bodies | 13 of 16 |
| 10 System of Government | 9 of 10 |
| 01 Historical Background | 7 of 167 |
| 22 Constitutional Bodies | 6 of 6 |

**Fill:** rewrite by chapter clusters that also retire allowance lines. Do not enlarge text mechanically inside the same cramped geometry.

### G12. Thin SVG plates

Node count is not a quality score, but 305 of 392 SVG figures carry fewer than 35 text nodes. Many are legitimate small diagrams. The risk set is the subset that replaced a fact table or names an event without people and result.

**Fill:** whole book plate measurement with a facts carried column. Rank unsupported numbers and small type first, then thin context.

### G13. Chapter 01 duplication and scale

Chapter 01 carries 167 built SVG figures, repeated figure tokens and 67,793 station body words by the canonical counter. It is both the visual laboratory and the largest maintenance burden.

**Planner adopted fill:** split inside the current three files, with no recut. Divide the `p3-s6` mega station first by subject. Renumber station IDs in document order inside each file. Gaps are permitted; lettered suffixes and disorder are forbidden after surgery. Carry the picture register so no plate holding a retired image fact is silently dropped. The surgery is in R8, after R7, and Chapter 01 goes last unless the publisher overrides.

### G14. Scene system incoherence

At the original baseline, different surfaces carried 41 formerly served scenes, 48 scene prompts, 51 Chapter 01 register rows and 7 book scene tokens. At `bfe37cd`, `REPORT-IMAGES-01.md` reconciles all 76 files in `polity/assets/img` as 7 served, 34 retired and 35 unused.

**Planner adopted fill:** do not create a second register. `polity/audit/REPORT-IMAGES-01.md` is the maintained register. When next maintained, it gains four status values (`served`, `held: <round>, <station>`, `retired`, `deleted`), the sha256 of each file and, where a plate is the retirement reason, the sha256 of that named plate. The planner authorises no further image work in R3.

### G15. Rooms are planned more than built

The planner room map names courtrooms, Parliament, cabinet rooms, counting halls, collectorates, police rooms and session rooms. Most institutional chapters still explain rooms through prose or abstract boxes.

**Fill:** build room plates only where physical position or institutional choreography changes understanding. Every room needs people, object, sequence, authority and outcome.

### G16. Interactive annotation is promising but not production ready

The planner courtroom prototype proves that a scene can carry eight source backed pins at low byte cost. Production still needs:

- the accepted production route implemented in the production tree;
- `check_annot.py`;
- one production proof audited on phone, keyboard, print and no script surfaces.

**Planner adopted route:** pin data lives as one `PINS` table in `tools/figures_all.py` beside its figure; one table generates the SVG, page panel and static key inside the same `<figure>`; no script sits in the SVG; one delegated listener in `notes.js` stays under 5 KB. No annotation work is authorised before R3 closes.

## 8. Priority two gaps: learner system

### G17. Learning outcomes and time are implicit

Stations rarely state what the reader should be able to do, how long the station should take or what must be known first.

**Fill:** chapter opener should carry outcomes, route, time budget and prerequisite links. Station level outcome lines should be short and testable.

### G18. Revision is present but not systematised

Cards exist in many chapters. The book still needs one consistent retrieval cycle:

- 20 second answer;
- redraw the plate;
- one Prelims check;
- one Mains skeleton;
- spaced return through Chapters 27 and 28.

**Fill:** complete Chapters 27 and 28 rather than scattering full question banks inside content chapters.

### G19. Madhya Pradesh depth is uneven

Most chapters now carry an MP station heading. The remaining gap is quality: state data must be dated, local institutions named and state examples used to test the general rule. Chapter 22 needs an explicit MP treatment for State constitutional bodies.

**Fill:** one MP evidence standard: institution, legal basis, current office or data as of date, one state example and one MPPSC trap.

### G20. Current affairs expiry

Some chapters use two windows. Others carry dated facts inside ordinary stations. Office holders, vacancies, commission membership and pending cases can expire silently.

**Fill:** perishables register with review trigger events, not only calendar dates.

### G21. Hindi and accessibility

MPPSC needs Hindi where the official paper or model requires it. Across the book, dense SVG needs data twins, keyboard order, focus states, print behaviour and a phone reading rule.

**Fill:** Hindi is a first class requirement in Chapters 27 and 28. Accessibility is part of plate acceptance, not a later polish.

## 9. Chapter cluster diagnosis

| Cluster | Chapters | Main diagnosis | First move |
|---|---|---|---|
| Historical epic | 01 to 03 | Rich but overgrown and duplicated | Split, merge, people and result plates |
| Constitutional identity | 04 to 06 | Compact but several mechanisms thin | Decision journeys, atlas and exact legal flows |
| Rights and amendment | 07 to 09 | Highest exam value; visual floor and case layer gaps | Case ladders, test benches, font rewrites |
| Union government | 10 to 12 | Institutions need rooms and clocks | Parliament and executive choreography |
| State government | 13 to 14 | Mirror chapters risk repetition | Difference first matrices and assent clocks |
| Judiciary | 15 to 16 | Case and hierarchy layers need depth | Bench, jurisdiction and court journey plates |
| Federal system | 17 to 21 | Processes and maps underused | Switchboards, fiscal flows, status atlas |
| Bodies and governance | 22 to 26 | Dossier quality and data freshness vary | Common body anatomy, citizen journeys |
| Exam engine | 27 to 28 | Missing products | Ledger, facsimile proof, then banks |

## 10. What should not be done

1. Do not rewrite all 26 content chapters from scratch.
2. Do not add an SVG to every station by quota.
3. Do not generate raster scenes where an SVG mechanism would teach better.
4. Do not bulk import questions from unofficial compilations.
5. Do not create a new layout for every chapter.
6. Do not use word count alone as a quality target.
7. Do not accept a planner, auditor or implementor count without the command and tree.
8. Do not let interactive features hide facts from print, phone or screen reader users.

## 11. Fill order

The planner compressed the packet waves into six rounds. Priority and build order are related but not identical.

| Build order | Work | Gate |
|---|---|---|
| R3 | Instruments and truth: stale repair, markers, elite row, render checker, slug ledger, annotation checker, strict new plate context, generated status | First and only production wave authorised from this packet |
| R4 | Facsimile proof | No model scale before the proof passes |
| R5 | Mains method | Teaches the reader to use R6 models |
| R6 | Mains models | 12 practice models first; previous year scale only after R-36 |
| R7 | Prelims bank | Ledger and item proofs before scale |
| R8 | Backfill, plates, scenes and Chapter 01 surgery | Chapter 01 last |
| After R8 | Whole book measurement | Generated status and audit closure |

Chapter 02 plate work runs in parallel under its existing programme. Entailment priority remains P0, with E1 opening on the 105 served `to verify` marks and the four R-38 facts.

## 12. Definition of a filled gap

A gap is filled only when all applicable items are true:

- the served page changed on the implementor branch;
- the source blocks are cited in `slug / station / block` form;
- facts before and after are reconciled;
- the relevant checker passes and was proven capable of failing;
- rendered output was inspected at desktop and phone widths;
- the allowance ledger did not rise;
- the auditor verdict is filed against a named commit;
- unresolved facts remain visibly marked `to verify`.
