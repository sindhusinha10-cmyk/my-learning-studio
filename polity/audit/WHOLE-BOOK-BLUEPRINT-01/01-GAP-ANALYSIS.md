# Whole Book Blueprint 01: gap analysis

## 1. Executive verdict

The project does **not** primarily suffer from a lack of plans or research. It suffers from five conversion gaps:

1. **Verification gap:** research exists, but very little has completed source entailment.
2. **Explanation gap:** station density is extremely uneven, from 96 word stubs to a 7,374 word mega station.
3. **Visual information gap:** many SVGs label a topic but do not yet carry the people, mechanism, result and limits that make it understandable.
4. **Product gap:** display Chapters 27 and 28 do not exist, so the book has content without its final examination engine.
5. **Governance gap:** counts, visual registers and specification pins drift because several surfaces count different things.

The right response is not a complete rewrite. The book already has a strong skeleton: 28 blueprints, research for all 26 content chapters, 32 production source pages and 387 stations. The next phase should protect what exists, verify it, rebalance it and convert factual prose into structured explanation.

## 2. Measured baseline

Measured from implementor `aa3dbda3ca2615032b71845f2300229f6b895a03` and planner `8599999037ea1bdfaa96fd36bc6d79e4ccd2afd3`.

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
| Stations under 350 measured prose words | 125 | Thin station risk |
| Stations between 350 and 700 words | 179 | Present target band for core teaching |
| Stations over 700 words | 83 | Split or carrier conversion candidates |
| Stations over 1,000 words | 43 | Reading load is concentrated |
| Median station | 452 words | Centre is healthy |
| Mean station | about 602 words | Mega stations pull the mean upward |
| Largest station | 7,374 words | Chapter 01 requires structural surgery |
| SVG text node profile | 94 under 15 nodes; 211 at 15 to 34; 74 at 35 to 69; 13 at 70 or above | Many figures are structurally thin |

Word counts in this packet count station text in `polity/book/src`, exclude figure tokens and are intended for comparison. Production returns should use the implementor counter named in the prompt and quote its command.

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
- Planner material refers to 41 scenes, while the book source carries 7 scene tokens, the scene prompt registry carries 48 prompts and the Chapter 01 image register carries 51 rows.
- The figure allowance ledger is keyed by figure ordinal, so a renumber can silently repoint a row.

These are not cosmetic disagreements. A prompt built from the wrong denominator creates false acceptance.

**Fill:** one canonical counter for blocks, one slug keyed figure ledger, one visual asset register and one generated status table. Human status prose should quote generated counts, not replace them.

### G03. Missing render and context instruments

At the baseline, the production tree has strong structural checkers but still lacks:

- `tools/check_render.py`;
- `tools/check_plate_context.py`;
- `tools/check_annot.py`;
- `tools/check_exam_items.py`;
- `tools/check_facsimile.py`.

**Fill:** R3 should complete the instruments before a whole book visual sweep. Each checker must be proven on a deliberately broken sample.

### G04. Stale architecture row

The implementor build list still contains a planned `28-elite-document` row. The elite document argument is display Chapter 03. Display Chapter 28 is the Mains Answer Lab. Leaving the row creates a false missing chapter and risks wrong navigation.

**Fill:** planner to confirm removal or redirect treatment in the navigation round. Do not create a second elite document chapter.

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
- 50 to 70 model answers;
- MPPSC and Hindi model set;
- repeat theme ledger;
- last 90 days protocol.

**Fill:** settle one facsimile proof before writing models at scale. A model bank built before the page form is settled would need to be rebuilt.

## 6. Priority one gaps: explanation quality

### G07. Density imbalance

| Pattern | Evidence | Learning harm |
|---|---|---|
| Mega stations | 43 stations over 1,000 words | Working memory overload; weak revision value |
| Thin stations | 125 stations under 350 words | Topic is named but mechanism and example may be absent |
| Chapter concentration | Chapter 01 has 73,692 station words and median 1,301 | One chapter behaves like an archive while others behave like notes |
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

Chapter 01 carries 167 built SVG figures, repeated figure tokens and 73,692 station words. It is both the visual laboratory and the largest maintenance burden.

**Fill:** preserve its best rooms and ladders, merge duplicate figure clusters, template recurring sketches and split archive stations. Do not treat Chapter 01 volume as the target for other chapters.

### G14. Scene system incoherence

At the baseline:

- 55 WebP and 21 JPG files sit in `polity/assets/img/`;
- 54 JPG files sit in `image repo/`;
- the Chapter 01 image register has 51 generated rows;
- the scene prompt registry has 48 prompts;
- the book source has only 7 scene tokens;
- the planner interactive specification speaks of 41 scenes.

The counts refer to different surfaces, but no single register reconciles them.

**Fill:** one whole book visual asset register keyed by image ID, with served file, source prompt or archive, station homes, caption fact, rights or generation status, annotation status and quarantine status.

### G15. Rooms are planned more than built

The planner room map names courtrooms, Parliament, cabinet rooms, counting halls, collectorates, police rooms and session rooms. Most institutional chapters still explain rooms through prose or abstract boxes.

**Fill:** build room plates only where physical position or institutional choreography changes understanding. Every room needs people, object, sequence, authority and outcome.

### G16. Interactive annotation is promising but not production ready

The planner courtroom prototype proves that a scene can carry eight source backed pins at low byte cost. Production still needs:

- a figkit or build level implementation route;
- one page script only;
- static key and print twin;
- keyboard order;
- `check_annot.py`;
- a mobile rule.

**Fill:** one production proof on an existing served scene, audited before any sweep.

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

| Order | Work | Reason |
|---:|---|
| 1 | Canonical counts, slug ledger, missing checkers | Prevents false acceptance |
| 2 | High risk entailment and perishables | Protects truth |
| 3 | Chapter 02 plate audit and sequence | Existing gated proof |
| 4 | Visual rewrites in Chapters 07, 11, 23, 10 and 22 | Largest font and allowance concentration |
| 5 | Chapter 01 structural rebalance | Largest reading load |
| 6 | Room and annotated scene production proof | Settles the visual method |
| 7 | Whole book plate context backfill | Converts thin figures |
| 8 | Chapter 27 ledger and gold proof | Opens Prelims engine safely |
| 9 | Chapter 28 facsimile and gold proof | Opens Mains engine safely |
| 10 | Full question banks and backfill | Scale only after forms are proven |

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
