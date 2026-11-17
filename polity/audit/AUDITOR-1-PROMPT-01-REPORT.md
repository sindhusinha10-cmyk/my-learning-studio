# Auditor 1, prompt 01: Polity representation, fact, mathematics, research and image remediation

**Audit date** 3 November 2026. **Scope** Polity only. **Officer** Auditor 1, this office.
**One sentence** the book's facts are well sourced and its drawings are numerous, and it still cannot be answered from, because six thousand paragraphs of prose carry almost no arithmetic, no lists, no interactive layer, and thirty nine of forty two displays never show the reader a photograph.

---

## 1. Branch heads and files opened

| Surface | Branch | Commit | Read |
|---|---|---|---|
| Planner policy | `arena/edcf8c4f-mp` | **`c51852b`** | `polity/blueprints/STATION-PATTERN.md`, `INTERACTIVE-SVG-SPEC-01.md`, `SPECKIT-OPERATING-MANUAL-01.md`, `polity/research/README.md`, `polity/speckit/*` |
| Built Polity book | `arena/fee670f7-mp` | **`d3d5d79`** | extracted to `/tmp/a1`; all 46 built html under `polity/book`, 13 back matter pages under `polity/book/back`, `polity/assets/img` (76 files), `polity/research/PACK-01/*` |
| Project authority | `arena/fee-master` | **`2ac78a7`** | read for decisions, nothing copied from it |
| Economy control model | `arena/861081c9-mp` | **`abc6b75`** | read for adaptation pattern only; no economics content enters Polity |

**Every count below was produced by a command in this report, run against `/tmp/a1`, which is `d3d5d79` unpacked. Nothing here is a claim about a branch this office did not open.**

---

## 2. Built surface census, and the method

**Method.** The reader surface is the built html, never the source fragments and never the figure tokens. `polity/book/*.html` holds 46 files. Four are excluded and named: `index.html`, `read.html`, and two redirect stubs (`01a-historical-background.html`, `01b-crown-rule.html`). That leaves **42 teaching displays**, plus 13 back matter pages under `polity/book/back`.

**Reconciliation with Auditor 2.** Auditor 2 counted 44 files, 3,148 paragraphs, 400 figures, 416 SVGs and 7 rasters. Those four counts match this office exactly once the two redirect stubs are added: 42 plus 2 is 44, and 3,143 plus the 5 stub paragraphs is 3,148. On paragraphs over 45 words the two rulers differ by 29 (Auditor 2 at 2,061, this office at 2,032) and this office cannot account for the difference, so **2,032 is the number used here and 2,061 is not**. Median paragraph 63 words by this ruler, 62 by Auditor 2's.

| Measure | Value | Command |
|---|---:|---|
| Teaching displays | 42 | `representation_audit.py --root /tmp/a1` |
| Words of body prose | 209,934 | same |
| Paragraphs | 3,143 | same |
| Median paragraph | 63 words | same |
| Paragraphs over 45 words | **2,032** (65 per cent) | `--check RP01` |
| Longest single paragraph | **416 words** | same |
| Unordered lists | 123 | census table |
| Ordered lists | 51 | census table |
| Displays with no unordered list | **37 of 42** | census table |
| Displays with neither list type | **37 of 42** | census table |
| Tables | 224 | census table |
| Displays with no table | 4 | census table |
| Figures | 400 | `--check RP09` |
| SVG | 416 | census table |
| Raster images served | **7** | `asset_register.py` |
| Displays serving no raster | **39 of 42** | `--check RP07` |
| `details`, `button`, `input`, `canvas` | **0, 0, 0, 0** | `--check RP08` |
| Stations | 436 | census table |

**Advisory findings, exit 1, by check:** RP01 2,032 · RP02 29 · RP03 1 · RP04 27 · RP05 98 · RP06 17 · RP07 39 · RP08 42 · RP09 40.

**The point of these numbers.** Polity does not lack diagrams. 416 SVGs against 42 displays is ten drawings a chapter, and the layout census shows real variety: room 27, room_plate 15, flow 33, tree 25, timeline 24, bars 22, matrix 18, ladder 17, cascade 16, stack 15, sketch 12, bench 11, fork 7, ruler 6, map 2. The defects are paragraph load, sparse semantic list structure, weak explicit fact treatment, no built interactive layer, and low raster use. This report keeps to those five.

---

## 3. Policy to implementation gap table

Each row names policy, what is built, and the measurement. "Built" means on the served page in `d3d5d79`.

| # | Policy says | Built | Measured verdict |
|---|---|---|---|
| 1 | `STATION-PATTERN.md`: Answer in 20 seconds, text first, how it works, worked example, trap pair, mains ingredient, prelims self check | answer line present 116 times; trap present 122 times; worked example present at 7 stations out of 111 that need one | **PART BUILT.** The station skeleton is real. The arithmetic limb is largely absent. |
| 2 | The arithmetic rule: no majority, threshold, fund, quorum, bench or clock taught by definition alone | 111 stations carry a countable rule; 13 hold a sum shaped sentence; **7 survive reading** | **MOSTLY UNBUILT**, 104 open duties |
| 3 | Three layers per important station: room scene, SmartArt, by hand strip | room and room_plate 42, flow 33, tree 25, timeline 24, matrix 18, ladder 17, sketch 12 | **BUILT** for layers 1 and 2; by hand strips 12 against 42 room scenes |
| 4 | `INTERACTIVE-SVG-SPEC-01.md`: three patterns, each with a no-script twin | **zero** details, buttons, inputs | **NOT BUILT.** Prototype exists at `polity/audit/prototypes/scene-nandakumar.html` on the planner branch; no pattern is served |
| 5 | All 41 scenes gain an annotation layer | 7 scene figures, 0 overlay, 0 legend | **NOT BUILT** |
| 6 | A photograph identifies a building, a person, an object; never evidence for a rule | 7 rasters, all on displays 01a, 01b, 01c | **BARELY BUILT.** 48 webp assets on disk unused |
| 7 | Research intake: numbered requests, matching results, ingestion to ledgers | `PACK-01` with 5 part files and 1 incoming result; result headings preserved | **PART BUILT**, see section 6.6 |
| 8 | Fact check and myth treatment | `myth` 1 use, `fact check` 0, `misconception` 0, `correction` 33, `trap` 122 | **PART BUILT**, 17 displays with no marker at all |
| 9 | Official PYQ separated from authored model questions | 30 authored items, **0 official items**, ledger says authored for this book | **UNBUILT** as a labelling practice |
| 10 | Facsimile described as ink and hand, or as typeset and transcribed | 12 answers in Kalam with 12 hand drawn SVG sketches | **BUILT AS FACSIMILE**, but it is a font on real text and must be called that |
| 11 | A gate may not be edited in the commit that turns it green | the twelve gate suite exits 0 at `d3d5d79`; this round added instruments and did not edit any of the twelve | **HELD** |
| 12 | Story, task, failing test, AC rerun, auditor tick | 281 stories in the ledger; 2 DONE | **STARTED**, now 492 with this round's wave |

---

## 4. Station level representation defects

Named, with the carrier that fails, the facts at stake, and the test. Ten stations, chosen because each is either the worst in its class or the most examinable.

| Station | Page | Defect | Facts at stake | Acceptance test |
|---|---|---|---|---|
| `s23-*` (whole display) | `24-non-constitutional-bodies.html` | **124 paragraphs over the ceiling**, 11,270 words, zero lists, 4 tables, no raster | the bodies an examiner asks by name, each of which is a list in his head and a wall of prose here | `representation_audit.py --check RP01 --page 24-non-constitutional-bodies.html` must exit 0 |
| `s18-*` (whole display) | `19-centre-state-relations.html` | 95 over the ceiling, zero lists, no raster | the money route, the Article 249 and 312 routes, the inter State council | same command on that page |
| `s11-*` (whole display) | `12-union-executive.html` | 92 over the ceiling, zero lists | the pleasure doctrine, the 15 per cent cap, the vote value | same command |
| `s12-5` | `13-union-legislature.html` | two figures that carry no Article and no number: "Three ways a sitting ends", "What survives a dissolution" | Article 85, the six month rule, prorogation against dissolution | `--check RP04` exit 0 |
| `p1-s1`, `p1-s2`, `p3-s20`, `p3-s31` | `01a`, `01c` | the same drawing four times, "Margin sketch, four eras on one line" | four eras and the statute that ends each | `--check RP04` catches the reused label set today |
| `s9-1` | `10-amendment-basic-structure.html` | figure misstates the Article 368(2) majority as "a majority of the House and two thirds of those voting" | the special majority, which is the most examined arithmetic in GS II | new check RP10, section 6 below |
| `s2-1` to `p2-s2` (history) | `01b-company-rule.html` | 45 over the ceiling, 157 paragraphs, but the page is also the best structured in the book with 40 lists and 20 tables | the Charter Acts, each with a section number and a number of seats | `--check RP02` already clean here; use as the model |
| `s3a-1` | `03a-the-assembly.html` | "The mandate and the arithmetic" carries 132 digits and **no sum** | the 1946 election arithmetic the title promises | `--check RP05` names it |
| `s10-7`, `s10-8` | `11-system-of-government.html` | worked sums exist and are correct (15 per cent of 230 is 34) but the Article 164(1A) floor of 12 is missing | the ministry size rule, both limbs | `build_math_duty.py` row `s10-8`, duty OPEN for the floor |
| `s20-3` | `21-local-government.html` | a count is asserted (29 subjects) with no table or figure behind it | the Eleventh Schedule, which is a list of 29 and is examinable as a list | RP03 and RP05 rows |

**What each defect costs the reader.** A paragraph over 45 words carries a rule, an exception and a consequence in one breath, so a candidate cannot answer in one line. A drawing with no Article and no number can be moved to another station by changing its title, so a reader learns to skip drawings. A count with no sum behind it is the exact item an examiner writes.

---

## 5. The station level mathematics duty

**The duty, as a rule.** Every station that teaches a majority, a quorum, a reservation rotation, a delimitation, a finance share, an amendment threshold, an election count, a tenure, a deadline or a composition ratio carries seven things: the rule in words, the rule in symbols or counts, the derivation or counting sequence, one worked example, its practical examination use, its limit, and the common error. A station with no countable rule is recorded as not applicable **with the reason in the station's own words**, so silence is never mistaken for compliance.

**The register** `polity/audit/MATH-DUTY-01.tsv`, generated by `tools/build_math_duty.py`, 436 rows, one per station:

| Duty | Stations |
|---|---:|
| money share | 43 |
| majority | 28 |
| seat share and reservation | 21 |
| tenure and clock | 8 |
| election counting | 4 |
| composition ratio | 4 |
| quorum | 3 |
| **countable rule, sum missing (OPEN)** | **98** |
| sum shaped sentence already present | 13 |
| not applicable, reason recorded | 325 |

**The thirteen were read, not counted.** Seven hold a genuine derivation: `s10-8` (15 per cent of 230 is 34), `s10-7` (the same rule from the exam side), `s11-2` (Article 55(2) vote value, population by members by 1000), `s11-11` (230 plus 29 is the college), `s16-12` (40 plus 13 is 53), `s14-1` (one member per 3.5 lakh), `p3-s10` (30 of 104 seats is 28.8 per cent). Six are false positives of a lexical ruler and are named as such: `p3-s5`, `p3-s9`, `p3-s21`, `s18-7`, `s20-3`, `s21-1`. **So the working number is 7 of 111, not 13 of 111.**

**Three worked duties, written out, so the standard is concrete and not a policy restatement.** These are duties for the author, not facts asserted by this office.

1. **`s10-8`, ministry size.** Rule: not more than 15 per cent of the total members of the Assembly, and never fewer than 12, under Article 164(1A). Symbols: M members, cap C equals the greatest whole number not above 0.15 M, subject to C at least 12. Derivation: 230 members gives 34.5, so 34. Example: Madhya Pradesh, 230. Limit: the floor of 12 binds small States, so a 60 member Assembly gets 12 and not 9. Common error: quoting 35, from rounding up.
2. **`s11-2`, the value of a vote.** Rule: Article 55(2), population on the 1971 census divided by the number of elected members of the Assembly, then divided by 1000. Derivation shown line by line for one State and one Member of Parliament. Limit: the 1971 census is frozen by the 42nd Amendment and a new census does not move it without a further amendment. Common error: using the current census.
3. **`s12-6`, the four majorities.** Rule: four bases and four thresholds, one table. Derivation: 543 seats, 3 vacancies, 400 present and voting gives 201 simple, 271 effective, 272 absolute, and Article 368 needs 272. Limit: a special majority under Article 368(2) is two tests, not one. Common error: counting a special majority on members present and voting for the first limb.

**Why the duty is station level and not chapter level.** A chapter card saying "arithmetic covered" is exactly the kind of summary this project has been burned by. The unit is the station, the row is generated, and the row closes only when the sum is on the page.

---

## 6. The fact ledger and the myth method

### 6.1 The ledger

`polity/audit/FACT-LEDGER-01.tsv`, ten columns: claim as printed, page, station, verdict, evidence, source, locator, source date, correction route. **Twelve rows this round**, chosen as the claims most likely to be wrong and most costly if wrong.

| Verdict | Rows |
|---|---:|
| UNVERIFIED, source named and not opened | 8 |
| ARITHMETIC CONSISTENT, source unopened | 2 |
| **SUSPECT, contradicted by the same page** | **1** |
| CONFIRMED DEFECT, internal identifier only | 1 |

### 6.2 The one suspect claim, with its proof

`10-amendment-basic-structure.html`, station `s9-1`, figure label:

> "Special majority Article 368(2): a majority of the House and two thirds of those voting"

The same page, at `s9-3`, reads:

> "the majority means a majority of the total membership of the House and two thirds of the members present and voting"

The figure is wrong twice. It drops **total membership** for the first limb and it says **those voting** where the article says **present and voting**. A candidate who revises from the drawing learns a rule the article does not contain. This is a station level defect with a one line fix and a test that did not exist until this round.

### 6.3 Why eight rows are unverified, stated plainly

This office could not open a single source of record for this audit. The sandbox reaches `github.com`, `codeload.github.com`, `api.github.com`, `registry.npmjs.org`, `pypi.org` and `files.pythonhosted.org`, and nothing else. The consolidated Constitution on `legislative.gov.in`, the Supreme Court reports, the Election Commission's records and the PIB archive are all outside it. **A third party repository is not a source of record, and this office will not certify constitutional text from one.** So each row carries the locator to open and the verdict it currently holds, and the ledger is honest about the difference between "consistent with what this office knows" and "verified".

### 6.4 The myth method, for reader facing traps

1. A trap enters a page only when a candidate is documented to fall for it: a repeated examiner option, a published correction, or a case that turned on the misreading.
2. The trap is written in the pattern's two lines: "Not X. Y, because Article or case." Never one line.
3. The correction carries its own source and locator in the ledger, and the ledger row names the station.
4. A trap with no source is cut, not softened.
5. The five classes this book must cover, in order: an article number moved by an amendment; a threshold counted on the wrong base; a commencement date confused with an enactment date; an office's power confused with the office holder's practice; a judgment's holding confused with its obiter.
6. `myth` appears once in 209,934 words and `fact check` never. That is not a stylistic preference, it is the missing carrier, and section 9 gives it a unit.

### 6.5 The examination remediation, and the words that must change

- **Official PYQs on the built surface: zero.** 28b, 28c and 28d serve 30 authored items, and their own ledger page 28e says **"authored for this book"**. So the items are honest at ledger level and unlabelled at item level, which is the defect.
- **The ladder of 24 unlabelled items** counted by the census is the same defect counted per row.
- **The facsimiles are real work and must be described correctly.** Twelve answers in Kalam with twelve hand drawn SVG margin sketches, measured independently at 213, 216, 156, 207, 148, 212, 141, 207, 209, 221, 142 and 135 words, every one inside its marks band, and the counts agree with the book's own ledger table. **They are a typeface on real text with a drawn sketch. They are not photographs of ink.** The phrase "original handwritten answer" may not be used for them. Tier A, if the publisher wants true ink, needs a hand written original, a scan at 300 dpi, the typed transcript, and the examiner's margin detail, and that is a production order, not a build task.
- **Current affairs registers** on the planner and implementor branches were not reconciled this round because the implementor branch holds the served register and the planner branch holds policy. That reconciliation is P92 and is listed as unproven.

### 6.6 Research intake

`polity/research/` at `d3d5d79` holds `PACK-01` with five part files and one incoming result, `ch16-raw-external-2026-10-28.md`, plus `sources/register.json` and seven scripts. The intake rule holds in the parts: each part preserves its own headings and the ingestion maps rows to chapter, station, claim and question. What is **not** yet true is the numbered request against numbered result pairing across the whole pack: one result file serves one chapter's part set here, so the pairing is by pack and not by request number. That is the gap, and it is work unit P92.

---

## 7. The asset register, and what makes a drawing non generic

### 7.1 The register

`polity/audit/ASSET-REGISTER-01.tsv`, generated by `tools/asset_register.py`, 76 rows, columns: asset, bytes, width, height, aspect, route, served page, stations, alt count, caption, licence, baked text, verdict.

| Class | Count | Note |
|---|---:|---|
| Source assets on disk | **76** | 18 MB |
| Served on a built page | **7** | all on displays 01a, 01b, 01c |
| WebP, generated route, unserved | 48 | 1200 by 669 or 1280 by 714, aspect 1.79 |
| JPEG, stock or unknown route, unserved | **21** | **licence UNKNOWN for all 21** |
| Served with alt text | 7 | 0 served without alt |
| Licence recorded anywhere in the tree | **0 of 76** | the register's licence column reads UNKNOWN for every row |

**Two consequences, both uncomfortable.** First, the book has 76 pictures and shows 7, so the raster gap is not an asset shortage, it is a placement and licensing failure. Second, 21 JPEGs with no recorded source may not be served at all until a licence is recorded, which is why the register refuses them by name rather than by policy.

### 7.2 The rule for a non generic drawing, as a test rather than a preference

A drawing is station specific when it carries **at least one of**: an Article, section or case reference; **and** at least two numbers with their base named; **and** at least two actors or places named in the station's own text. It fails when its label set appears, verbatim, on another station.

`RP04` implements exactly that and returns 27 findings: 18 are a label set reused verbatim, and 9 are drawings in constitutional chapters with no article and fewer than two numbers. `RP09` adds 40 drawings at six labels or fewer, which is a titled box.

**The sentence this office will not accept again:** "improve the visuals". The register and the two checks make the next drawing answerable to a command.

---

## 8. User stories and negative tests

Eight stories, `polity/work/stories/A1-S-01` to `A1-S-08`, indexed in `polity/work/stories/00-INDEX-AUDITOR-1.md`. Each carries persona, need, benefit, specification, acceptance criteria that are commands, a negative test, dependencies and two states: the implementor writes `DEV_DONE`, and **only this office writes `ACCEPTED`, after running the commands on a fresh unpack.**

| Story | What it fixes | Acceptance | Negative test |
|---|---|---|---|
| `A1-S-01` | the Article 368 figure contradiction | new check RP10 exit 0; RP04 clean on the page | RP10 must catch the printed phrase in a fixture |
| `A1-S-02` | 2,032 over-long paragraphs, worst pages first | `--check RP01 --page X` exit 0, word count not down more than 5 per cent | a 46 word paragraph must fire |
| `A1-S-03` | 98 open arithmetic duties | `build_math_duty.py --check` regenerates with fewer OPEN rows | deleting a sum returns the row to OPEN |
| `A1-S-04` | 18 duplicated and 9 article-less drawings | `--check RP04` exit 0 | copying a figure into a second station must fail |
| `A1-S-05` | zero interactive elements | `--check RP08` falls to pages named in writing | a fact that lives only in a panel is refused |
| `A1-S-06` | 17 pages with no trap or correction | `--check RP06` exit 0, every trap in the ledger | a trap with no source is refused by name |
| `A1-S-07` | 39 displays with no raster, 21 unlicensed files | `asset_register.py --check` current, served count up, no UNKNOWN licence served | serving an unlicensed stock file must fail |
| `A1-S-08` | zero official PYQs, 30 unlabelled items | census QP01 exit 0 with a label on every row | a PYQ label with no year is refused |

**The unit test that backs the new instruments:** `tools/tests/test_representation_audit.py`, **10 cases, 0 failures**, covering the ceiling edge at 44 and 46 words, a bare figure against a sourced one, a copied figure, a rule with and without a sum, a tree with no book returning exit 2 from all three tools, the math duty marking one station OPEN and another not applicable, and the asset register refusing an unknown licence. Plus `tools/tests/test_story_framework.py`, **8 cases, 0 failures**, and `tools/tests/test_census_built_surface.py`, **19 cases, 0 failures**.

---

## 9. Bounded work units, in priority order

Nine units. Each names the station class, the carrier, the facts, the source obligation, the asset route and the acceptance command. Rows are added to `polity/blueprints/WORK-UNITS-01.tsv` as P84 to P92, and the story ledger now carries **492 rows, 2 DONE, 490 open**, of which **211 are a new wave W8** generated from the nine new checks.

| Order | Unit | Station or page | Carrier | Facts | Source | Asset route | Acceptance |
|---:|---|---|---|---|---|---|---|
| 1 | **P84** | `s9-1`, `10-amendment-basic-structure.html` | corrected figure label and a new RP10 check | the Article 368(2) majority, both limbs | Article 368(2) opened | none, label fix | `--check RP10` exit 0, and it must fire on the old phrase |
| 2 | **P85** | 24-non-constitutional-bodies, 19-centre-state-relations, 12-union-executive | sentence split, then native lists | the bodies, the money route, the executive's limits | existing page sources | none | `--check RP01 --page X` exit 0, word count kept |
| 3 | **P86** | the 28 majority stations first, then the 43 money share stations | worked sum in a sheet, beside the existing figure | base, operation, result, limit, common error | articles already cited on the pages | none | `build_math_duty.py --check` OPEN count falls; `--check RP05` falls |
| 4 | **P87** | the 18 reused drawings, then the 9 article-less ones | a redrawn station specific SVG | the mechanism, the article, two numbers | station's own text | none, SVG | `--check RP04` exit 0 and no shared label set |
| 5 | **P88** | the 30 authored exam items, then the 12 Mains questions | `details` and `summary` expandable rows | the key, the reason, the wrong option | existing ledger rows | none | `--check RP08` falls; no-script run keeps every fact |
| 6 | **P89** | 17 displays with no trap, `02` and `05` first | trap pair plus a ledger row | one documented trap per station | source per trap, opened | none | `--check RP06` exit 0 and ledger rows carry locators |
| 7 | **P90** | the seven scene plates, then the institutional chapters | raster plus annotation overlay, legend of three | the three facts the picture cannot say | caption and licence recorded | generated webp only, 1200 by 669 minimum | `asset_register.py --check` current, 0 UNKNOWN licences served |
| 8 | **P91** | 28b, 28c, 28d, 29c | provenance label on every row | year, paper, question number, key provenance | the paper itself, opened | none | `census --check QP01` exit 0 |
| 9 | **P92** | `polity/research` | numbered request against numbered result, mapped to four ledgers | chapter, station, claim, question | pack sources | none | intake check exits 0 with every request matched, and the current affairs registers reconciled |

**Why this order.** A wrong rule first, because it teaches the wrong thing. Then the pages a reader cannot get through. Then the arithmetic the examiner actually asks. Then the drawings that could be moved, then the interaction, then the traps, then the photographs, then the labels, then the intake. Nothing here is a preference dressed as priority: units 1 to 4 change what a candidate can answer, and 5 to 9 change how easily.

---

## 10. Counts that remain unproven, and what would prove them

| # | Unproven | Why it stays unproven | What proves it |
|---:|---|---|---|
| 1 | Any fact ledger claim marked UNVERIFIED, 8 rows | the source hosts are outside this sandbox's allowlist | open the named article or Act and record the source date |
| 2 | 2,061 paragraphs over the ceiling, Auditor 2's figure | this office measures 2,032 and cannot account for 29 | the two rulers run on the same extracted tree, printed side by side |
| 3 | Whether the 13 sum shaped sentences are real sums, beyond the 7 read here | reading a sample is not reading 13 | a person reads all 13 and signs each by slug |
| 4 | Whether every one of the 416 SVGs renders above the 11.00 px floor at 739.0 px | the `figures` gate reports 0 fail on the built tree, and this office did not re-measure per drawing | per figure render at 739 and at 390, signed by slug |
| 5 | Whether any raster carries baked text | the register records "assume none, unverified by reading" | a person reads each of the 7 served rasters at full size |
| 6 | Licence for all 76 assets | no licence line exists anywhere in the tree | a source and licence per asset, recorded in the register |
| 7 | The true count of works in the four eras of the duplicated margin sketch | the drawing repeats four times and this office has not decided which station owns it | a ruling on the station that keeps the era strip |
| 8 | Whether the 30 authored items are well built, as opposed to labelled | labelling is measurable and quality is not | a subject read of all 30 with key and reason checked against an opened source |
| 9 | Current affairs coverage | the planner and implementor registers are on different branches and were not reconciled | the two registers diffed row by row on one tree |
| 10 | Whether the Mains facsimiles would be accepted as an answer by an examiner | no examiner has read them | an external reader scores three answers blind |

**And one number this office will not sign.** The book is not finished, the volume is not certifiable, and no sentence in this report says otherwise. What this report certifies is narrower and it is measured: the surface is at **492 stories, 2 DONE, 490 open**, and nine of the ten defects above now have a command that fails while they stand.

---

## Commands run, unpiped, against `/tmp/a1` at `d3d5d79`

```text
python3 tools/representation_audit.py --root /tmp/a1        EXIT 1   42 displays, 2,032 over the ceiling, 9 checks
python3 tools/asset_register.py --root /tmp/a1 --check ...    EXIT 0   76 source assets, 7 served
python3 tools/build_math_duty.py --root /tmp/a1 ...           EXIT 0   436 stations, 98 OPEN, 13 sum shaped
python3 tools/build_polity_stories.py --root /tmp/a1          EXIT 0   492 rows, sha 418c0be0b376
python3 tools/build_polity_stories.py --root /tmp/a1 --check  EXIT 0   ledger current
python3 tools/next_work.py --status                           EXIT 0   492 stories, 2 done, 490 open
python3 tools/tests/test_representation_audit.py              EXIT 0   10 cases, 0 failures
python3 tools/tests/test_story_framework.py                   EXIT 0   8 cases, 0 failures
python3 tools/tests/test_census_built_surface.py              EXIT 0   19 cases, 0 failures
python3 tools/nodash.py                                       EXIT 0   no dashes on the served surfaces
```
