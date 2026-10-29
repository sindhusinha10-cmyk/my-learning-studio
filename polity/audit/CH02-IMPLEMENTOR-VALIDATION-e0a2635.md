# Chapter 02 · Making of the Constitution

## Implementor validation at fee e0a2635: gaps, research, data, images and SVG

- **Chapter:** Chapter 02 · Making of the Constitution
- **Validated files:** `02-making-of-constitution`, `03a-the-assembly`, `03b-the-charges`, `03c-the-legacy`
- **Implementor branch:** https://github.com/sindhusinha10-cmyk/mp/tree/arena%2Ffee670f7-mp
- **Implementor commit:** `e0a2635`
- **Auditor branch:** https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp
- **EDCF cross-check:** https://github.com/sindhusinha10-cmyk/mp/tree/arena%2Fedcf8c4f-mp at `1195cc5`
- **Validation date:** 29 October 2026
- **Production HTML edited by this audit:** none

## Decision

**CONDITIONAL HOLD.**

The four files build cleanly from `polity/book/src` to the root and book surfaces. The SVG geometry is also clean under `check_polity.py`. Those are real passes.

The set is not ready for motion production or for a claim of forensic completeness. Several high-value numbers and captions conflict inside the chapter. The research pack that should settle them has no completed source entailment for Parts 03 and 04. It also repeats some of the same errors. Images for this chapter are currently absent from the served pages, while 21 generated JPG files sit unused and unregistered.

The correct order is fact lock first, visual rebuild second, motion last.

## Gate summary

| Gate | Verdict | Evidence |
|---|---|---|
| Build synchronisation | PASS | `build_polity.py --check` reports 0 stale pages. The book stale check also reports 0 stale pages. |
| SVG geometry | PASS | `check_polity.py` reports 39 pages and 771 diagrams clean. |
| Fact integrity | HOLD | Membership, Objectives, franchise, League, lawyers and defeated amendment claims need correction or proof. |
| Research entailment | FAIL | `check_entailment.py` reports 1 verified and 1,591 unchecked blocks. Parts 03 and 04 contain no completed seven field attestations. |
| Coverage | PARTIAL | The 196 probe register now returns 126 Worked, 32 Thin and 38 Absent. |
| SVG on desktop | PARTIAL | Twenty-four of 29 Chapter 02 figures pass the custom strict test. Five fail. |
| SVG on mobile | FAIL | Every figure uses a 980 unit wide canvas. Text of 10.4 to 11.5 units falls to about 4 px on a 360 px phone. |
| Images | QUARANTINE | The served set has zero raster images. Twenty-one chapter-looking JPG files are unreferenced and unregistered. |
| Accessibility | PARTIAL | All 29 SVG files have `role="img"`, an aria label and a caption. None has SVG `title` or `desc`, and most explanation is baked into SVG text. |
| Motion | NOT READY | There are no motion markers, keyframes, SVG animation elements or reduced motion rules. The static facts must be locked first. |

## What already works

The chapter is substantial and teachable. These strengths should be preserved:

1. The four files carry 46 stations and about 23,071 book words.
2. The narrative separates adoption, signature and commencement with unusual clarity.
3. The six charge structure gives the Mains argument a visible spine.
4. The chapter refuses to invent a full occupational profile of the Assembly.
5. It openly declares the committee count problem at `s3c-6`.
6. All nine tables have captions.
7. All 29 figures have captions and aria labels.
8. The direct dash scan on the four root pages returns zero em dashes and zero en dashes.
9. The build has no stale Chapter 02 page.
10. The prose has only 8 mechanical over-45-word sentence flags.

The problem is not a lack of work. The problem is that the same facts are stored several times, in prose, figures, research blocks and captions, without one governing register.

# 1. Method and measured baseline

## 1.1 Surfaces checked

The audit checked these layers at fee `e0a2635`:

| Layer | Result |
|---|---|
| Root pages in `polity/` | 4 files, 29 figures, 29 captions, 9 tables, 0 raster images |
| Book pages in `polity/book/` | 4 files, 29 figures, 29 captions, 9 tables, 0 raster images |
| Book sources in `polity/book/src/` | 22 figure tokens and 7 inline figures |
| Old sources in `polity/src/` | Three shell files and one obsolete full Chapter 02 file |
| Figure code | `tools/figures_all.py`, `tools/figkit.py`, `tools/build_book.py`, `tools/build_polity.py` |
| Research | PACK-01 Parts 03 and 04, alternate fact files and station fact CSV files |
| Images | `polity/assets/img`, the scene registry in `figures_all.py`, and `tools/image_register.py` |

Book word counts are 9,721 for file 02, 4,146 for 03A, 5,870 for 03B and 3,334 for 03C.

Figure distribution is 13, 9, 6 and 1. Table distribution is 2, 1, 2 and 4.

Only 23 of 46 stations contain a figure. Twenty-six contain a figure or a table. This is uneven rather than sparse. A few stations repeat one number three times, while borrowed features, Madhya Pradesh, the legislative life and most individual charges carry no visual evidence.

## 1.2 Instruments run

| Instrument | Result | Audit reading |
|---|---|---|
| `tools/build_polity.py --check` | Exit 0, 0 stale pages | PASS |
| `tools/build_book.py --check` | Exit 0, but 100 figure problems sit under 100 allowance lines | PASS WITH DEBT |
| `tools/build_book.py --stale` | 0 stale pages, exit 1 because allowed figure problems remain | STALE PASS, FIGURE DEBT FAIL |
| `tools/check_polity.py` | 39 pages, 771 diagrams, clean | GEOMETRY PASS |
| `tools/figcheck.py --strict` | 774 figures, 155 fail book-wide | BOOK-WIDE FAIL |
| Chapter 02 custom strict test | 29 figures, 5 fail | CHAPTER FAIL |
| `tools/check_plates.py` | 13 Chapter 01 plates pass budget, 14 promised stations lack a plate | ROOM GATE FAIL |
| `tools/nodash.py` | Exit 0, but its file list excludes the four Chapter 02 pages | BLIND TO THIS SET |
| `polity/research/check_pack.py --check` | 23 answered parts and 1,592 blocks are schema clean | SCHEMA PASS ONLY |
| `polity/research/check_entailment.py` | 1 verified, 1,591 unchecked, 0 failed | TRUTH GATE NOT RUN IN SUBSTANCE |
| `polity/research/check_entailment.py --selftest` | 11 seeded defects caught, 3 correct blocks passed | INSTRUMENT WORKS |
| `tools/check_keys.py` on the four sources | 0 keyed answers and 0 Mains items found on each file | BLIND TO TABLE FORMAT |
| `tools/check_units.py` | One count lacks a local base at `s2-17` | MINOR FAIL |
| `polity/research/page_numerals.py` | File 02 returns rows. Files 03A, 03B and 03C return no rows | REGEX BLINDNESS |
| `polity/research/cover_check.py` | Research numbers absent from home sections in many stations. `s3a-9` has no page section | COVERAGE WARNING |
| Ours fact probes | 126 Worked, 32 Thin, 38 Absent | PARTIAL |
| Ours clarity scan | 109 flags: 8 long sentences, 37 long paragraphs, 8 inventories, 56 gloss proxies | REPRESENTATION WARNING |
| Root link check | `03-preamble.html`, `28-elite-document.html` and `29-mains-answer.html` are missing targets | NAVIGATION FAIL |

The most important distinction is simple. A schema clean research block is not a verified fact. A geometry clean SVG is not a true SVG.

# 2. P0 corrections before new visuals

## P0-01: The membership flow is drawn as if entitlement, attendance and signature were one event

The settled arithmetic anchors are:

- 389 planned seats = 296 British India + 93 princely states.
- 296 British India = 292 provincial seats + 4 Chief Commissioner province seats.
- The 292 provincial seats divide into General 210, Muslim 78 and Sikh 4.
- Election results are Congress 208, Muslim League 73 and others 15.
- Post Partition strength is 299 = 229 provinces + 70 states.
- Signatories number 284.

Those anchors do not license every sentence now built on them.

| Served statement | Location | Problem | Required treatment |
|---|---|---|---|
| "389 planned, 299 signed" | File 02, `ch02-partition` caption | 299 is post Partition strength. It is not the signature count. | Replace with 284 signatories or remove the clause. |
| "Two thirds of the House was elected" | File 02, `ch02-seats` caption | 296 of 389 is 76.1 percent, closer to three quarters. | Print the count and the derived percentage. |
| "the elected half" | 03A prose and `ch03-parties` | The elected British Indian bloc is not half the planned House. | Name the denominator every time. |
| "the 93 princely seats were never filled" | `s3a-1` and `ch03-seats` | The 93 seat allotment was never completed at the first stage. State representatives later entered, reaching 70 in the 299 member House. | Say "never all filled under the original allotment", then date the later entries. |
| "Partition removed 90 members" | `s3a-1` and `ch03-seats` | Ninety is the net change in entitled strength. It is not a proved count of 90 sitting persons physically removed. | Draw a flow: provincial seats down 63, state seats down 23, Chief Commissioner seats down 4. |
| "shrank by ninety members before it wrote anything" | `ch03-seats` title | The Objectives Resolution was moved and adopted before Partition. | Date the change. Do not place the whole fall before drafting. |
| "Partition cut the Assembly in half" | `s3a-1` | The fall from 389 to 299 is 90 seats, not half. | Remove the metaphor or state the percentage. |

**Root cause:** the chapter lacks one dated membership ledger. Each paragraph and figure rebuilds the arithmetic from a different denominator.

**Correction:** create one membership flow dataset. Every bar, caption, motion frame and card must pull from it.

## P0-02: The Objectives Resolution is compressed past recognition

Station `s2-5` now teaches five broad bands. It omits two major parts of the Resolution:

1. The federal promise of autonomous units with residuary powers.
2. The final pledge on world peace and the welfare of mankind.

The station also adds a guarantee of judicial independence to the last part. The Resolution does not say that in those terms.

The chronology also conflicts. The page says the Resolution was debated for six days. PACK-01 Part 03 F-007 says eight sitting days. The sitting list must be printed from CAD and used once.

The present stack figure therefore teaches an incomplete ancestor of the Preamble. It hides the largest design reversal in the Resolution. The House began with autonomous units and residuary powers for the units. Partition and later drafting produced a strong Centre and Article 248.

**Correction:** rebuild `s2-5` as a clause-to-destination matrix. Each Resolution clause needs four fields: exact promise, Preamble echo, constitutional home, later change.

## P0-03: The defeated amendment evidence is not stable enough for three figures

Station `s3b-7` is the chapter's best original idea. It is also the least locked dataset.

The page alternates between ten and eleven. The table title says eleven moved and defeated amendments. The ledger at `s3c-6` and the final card say ten.

The table itself defeats a simple count:

1. One row combines two due process formulations by two movers.
2. One language row was withdrawn on a compromise, not negatived.
3. One closing row combines two different Preamble proposals.
4. Three language movers are named only as "Hindi belt members".
5. The chronology figure code says "Five sittings, one year" but displays six date groups.
6. The bar figure says every other member voted against. Only the God amendment carries a full 41 to 68 division in the displayed data.
7. Ayes of 14, 12 and 6 are charted without the matching noes.
8. The claim that not one of twenty-four books records any defeat still lacks a visible bibliography and search protocol.
9. PACK-01 Part 04 F-022 names a different set of defeated subjects.
10. Part 04 section 13 admits that exact division numbers are not held.

**Correction:** freeze all three defeated amendment figures. Rebuild the set as an amendment register with an explicit inclusion rule. The register must separate moved, pressed, withdrawn, not carried, negatived by voice and negatived by division.

Only then should one figure return. The table should remain the primary evidence.

## P0-04: The franchise fraction changes between prose, figure and card

The careful version is already present at `s3a-2`:

- about 30 million electors in 1937;
- about 41 million by 1946;
- the 1946 figure placed between one fifth and one quarter of adults;
- all three figures marked as estimates.

The compressed version says one adult in six. It appears in the figure note, charge one and the final card. That fraction belongs, at most, to a specific earlier estimate and denominator. It cannot be used as the 1946 proof until the adult population base is settled.

Charge one also says that no constitution written in 1946 came from a directly elected body. The French constituent route of 1945 and 1946 makes that absolute claim unsafe. The comparison needs exact franchise and election method, country by country.

**Correction:** build one franchise series with year, register, adult denominator, census basis and source. Do not print a fraction until the denominator row exists.

## P0-05: The League chronology is too blunt

Three incompatible stories appear:

1. The pages rightly say that the League boycotted the first sitting.
2. PACK-01 Part 04 F-019 says League members attended the first session and then abstained.
3. Station `s3b-5` says there was not a single League signature on the text.

The third claim is unsafe because League-linked members from areas remaining in India later sat and signed. Party identity also changed across 1946 to 1950. A member-level chronology is the only safe form.

**Correction:** create a person and bloc timeline. It must record election, boycott, entry after the June 1947 plan, Partition departure, later membership and signature by named person.

## P0-06: The lawyer count is asserted under three classifications

The evidence now says three different things:

1. PACK-01 Part 04 F-015 says about 114 Assembly members were lawyers and all seven Drafting Committee members were lawyers.
2. Station `s3b-3` says six of seven Drafting Committee members were lawyers.
3. Station `s3a-3` describes lawyers and administrators, including an economist.

All three can be made plausible only by changing the classification rule. Legal education, enrolment, practice and principal occupation are four different tests.

**Correction:** publish the occupation codebook before the count. Count every member under one date basis and one principal-occupation rule. Keep secondary occupations in a separate field.

## P0-07: The research pack cannot yet be used as a correction source

Parts 03 and 04 are useful leads. They are not a locked authority.

The self-test proves that the entailment instrument can catch seeded defects. The production run still leaves 1,591 blocks unchecked. Parts 03 and 04 have zero completed seven field attestation sets.

Source fields usually name a whole work or a date range. They do not give a volume, page and paragraph locator. The pack therefore fails its own purpose on the exact numbers Chapter 02 examines.

Three web-visible CAD anchors show the correction method:

- The Drafting Committee draft of February 1948 is stated as 315 Articles and 8 Schedules at https://www.constitutionofindia.net/committee-report/draft-constitution-of-india-1948/
- The earlier Rau draft of 243 Articles and 13 Schedules is distinguished in the 26 November 1949 proceedings at https://www.constitutionofindia.net/debates/26-nov-1949/
- The 24 January 1950 sitting describes three copies placed for signature at https://www.constitutionofindia.net/debates/24-jan-1950/

The final register must cite the documents themselves, not a web summary.

# 3. Further served-page corrections

## 3.1 The 114 days are repeatedly assigned to the second reading alone

Ambedkar's floor statement gives 114 days for consideration of the Draft Constitution. Stations `s2-8`, `s3a-6` and `ch03-drafting` narrow that total to the second reading alone.

The first and third readings also consumed sitting days. A session and stage ledger must split the 114 before any Gantt chart or motion module uses it.

The same ledger must explain 165, 166 and 167 as counting conventions rather than as rival slogans. The last signing sitting and any non-plenary days must be named.

## 3.2 The community bar has numbers without a visible counting rule

The inline community figure gives 163, 80, 31, 6, 6, 4, 3 and 3. The total is 296. The page does not state whether these are seat classes, self-identified communities, religion, caste categories or constituency labels.

That matters because the categories overlap in ordinary language. A Scheduled Caste member can also be counted by religion in another table. The bar's caption says "community-wise table", but no table or member list is shown.

**Correction:** hold the figure until the member-level dataset is published. The dataset must contain the classification rule and the source for each member.

## 3.3 The session spine says nine beats and lists eight

The session figure lists eight dated entries. Its title, alt text and note say nine beats.

The unused `ch03_sessions` function also says that the Constitution was "adopted, and signed by 284" on 26 November 1949. The served inline copy corrected that point, but the stale function remains available for accidental reuse.

**Correction:** delete or quarantine the stale function after tokenising the corrected version. Add a test that counts timeline entries against title claims.

## 3.4 The signing station simplifies copies and denominator

The page says 284 of 299 signed two calligraphed originals. CAD for 24 January 1950 describes three copies:

1. Handwritten and illuminated English copy.
2. Printed English copy.
3. Handwritten Hindi copy.

The live membership denominator on that date also needs a roll, not just the post Partition strength number. Deaths, resignations and vacancies can change the denominator.

**Correction:** build a signatory register. Fields should include person, constituency at signing, English copy, Hindi copy, printed copy, later office signature and absence reason where recorded.

## 3.5 Article 394 and Article 395 are missing from the teaching surface

The chapter explains adoption, signature and commencement well. It does not list the 16 provisions that Article 394 brought into force on 26 November 1949:

Articles 5, 6, 7, 8, 9, 60, 324, 366, 367, 379, 380, 388, 391, 392, 393 and 394.

It also omits Article 395, which repealed the Indian Independence Act 1947 and the Government of India Act 1935, subject to the stated exception.

This omission matters for Prelims and for the chapter's own theory. Article 394 is the switch. Article 395 is the legal ending.

## 3.6 Date honesty is uneven in the legacy argument

Three examples need dating discipline:

1. Article 350A is discussed in the minority protection context without stating that it was inserted later.
2. Fundamental Duties appear in the research pack's 1950 salient features list, although Part IVA arrived in 1976.
3. The 03C legacy timeline calls six selected events completions or abandonment without showing the omitted repairs and judgments that might qualify the thesis.

**Correction:** every feature must carry `as adopted`, `as amended` or `as interpreted`, with year.

## 3.7 The source ledger claims more apparatus than the page shows

Station `s3c-6` says CAD supplied ten defeated amendments with paragraph locators. The served table gives only scattered volume and date references. It also says the Rajya Sabha list supplied fifteen women with signing dates. The women figure does not show signing dates.

Station `s2-15` tells candidates to know which volume a number comes from. The chapter does not give those volumes for most numbers.

**Correction:** either publish the locator apparatus or soften the ledger claim. A source table without locators is a bibliography, not proof.

## 3.8 Current affairs is stale and undercited

Station `s3c-4` is labelled to today, but the latest dated legal events are from 2024 and one vague 2025 petition. There is no checked 2026 item.

Specific defects:

1. Window A is labelled 2020 to 2024 but begins with 2015.
2. The Samvidhan Hatya Diwas row gives 11 July for notification and 12 July for announcement. It gives no Gazette number.
3. The Delhi High Court row gives no case number or order date.
4. The Madhya Pradesh High Court row gives no petitioner, case number, bench, order or present status.
5. One row dated 2024 to 2026 is a general political argument, not an event.
6. The Preamble case row omits the lead case identity used on the legacy timeline.
7. The Article 39(b) summary needs paragraph pinpoints and a careful majority and separate opinion breakdown.

**Correction:** replace prose-heavy current affairs tables with dated event cards. Each card needs instrument, forum, holding, relevance, source and last checked date.

# 4. Coverage gaps

## 4.1 Probe result

The current 196 probe run is:

| Status | Count |
|---|---:|
| Worked | 126 |
| Thin | 32 |
| Absent | 38 |

Seventy probes remain missing or thin. The largest absence cluster is borrowed features. That cluster alone retains 20 Absent and 2 Thin probes in the register run.

## 4.2 Absent teaching points

The following should not wait for a visual redesign. They are content gaps.

### Institutions and people

- G. V. Mavalankar as presiding officer of the legislative capacity.
- The paired chair rule: Rajendra Prasad for constituent sittings and Mavalankar for legislative sittings.
- Frank Anthony as temporary Deputy Chairman at the first sitting.
- The Assembly secretariat as an institution, not only named chairmen.
- The Advisory Committee structure under Patel.
- The Fundamental Rights Sub-Committee under J. B. Kripalani as a worked station point.
- The Minorities Sub-Committee under H. C. Mookherjee as a worked station point.
- The Bardoloi sub-committee for Assam tribal and excluded areas.
- The Thakkar sub-committee for excluded and partially excluded areas outside Assam.

### Drafting and text

- B. N. Rau's comparative tour and the Frankfurter advice chain to Article 21.
- Amendment load under a stated counting rule.
- Cost of constitution making under a reliable Assembly source.
- Article 343 as the language anchor.
- Part III and Part IV as a deliberate enforceability division.
- Article 44 and the Uniform Civil Code debate.
- Article 394 in full.
- Article 395.
- Ambedkar's warnings on the grammar of anarchy and hero worship.

### Borrowed sources

The chapter still lacks a feature-by-feature map for:

- Government of India Act 1935;
- United Kingdom;
- United States;
- Ireland;
- Canada;
- Australia;
- Japan;
- France;
- Weimar Germany;
- USSR as a dated and limited source claim;
- South Africa.

A list copied from a textbook would not be enough. Each row needs the Indian Article, the borrowing, the change made in India and the CAD or committee evidence.

### Madhya Pradesh

- The size of the Central Provinces and Berar contingent.
- Hari Singh Gour with interventions, not just a name.
- Frank Anthony as the Anglo-Indian voice linked to Article 30.
- The provincial map from which the 1956 State was assembled.
- Madhya Bharat, Vindhya Pradesh, Bhopal and Mahakoshal as dated units.
- A member and intervention register for the region.

### Physical book and closing ritual

- Nandalal Bose and the art programme.
- Beohar Rammanohar Sinha and the Preamble page.
- Page count and sheet dimensions.
- Present preservation of the originals.
- National anthem and national song decisions on 24 January 1950.
- Austin's oligarchy assessment beside his social document assessment.

## 4.3 Thin teaching points

These are present but under-worked:

- Indian Independence Act chronology;
- Boundary Commission timing;
- Bengal and Punjab part votes;
- NWFP and Sylhet referendums;
- lapse of paramountcy;
- Commonwealth ratification;
- Hindu Code Bill chronology;
- committee chairs below the top line;
- Madhya Pradesh state formation sequence;
- calligraphers Prem Behari Narain Raizada and Vasant Krishan Vaidya;
- flag adoption as another function;
- Purna Swaraj date logic;
- Ambedkar's "life of contradictions" warning.

## 4.4 Missing station

PACK-01 Part 04 F-024 is homed to `s3a-9`, "Salient features on one page". That station does not exist.

The salient features need a dated matrix, not a memorised count. Each feature needs textual home, proof, criticism and amendment status.

## 4.5 Clarity load

The clarity scan found 263 paragraphs. One hundred and seventy exceed 45 words. Thirty-seven exceed 90 words.

This does not require cutting facts. It requires moving inventories into tables, labelled clauses and figure data twins.

The 56 gloss flags are a proxy rather than a final judgment. They still identify terms that need first-use review in the commemoration, committee and legal stations.

# 5. Research required

The next research round should be issued as work packages. Each package must end in a dataset or a corrected block, not a prose summary.

| Package | Question to settle | Primary evidence | Output |
|---|---|---|---|
| R1 Membership ledger | Who was entitled, elected, present, departed, admitted and signing on each key date? | Cabinet Mission Plan, CAD attendance registers, Assembly rolls, Partition orders, signed copies | `members.csv`, `membership_events.csv`, dated totals |
| R2 Franchise series | What electorate and adult denominator apply in 1937, 1946 and 1951 to 1952? | Government of India Act franchise schedules, provincial election reports, Census 1941, ECI first election report | One dated franchise table with counting bases |
| R3 Session and stage calendar | How do 165, 166 and 167 arise? How split are the 114 Draft days? | CAD title pages, session tables, Ambedkar 25 November 1949 | Session Gantt dataset with inclusion rules |
| R4 Objectives map | What did each Resolution clause promise, and where did it land? | CAD Volume I, Resolution text, Draft Constitution, adopted Constitution | Eight row clause matrix |
| R5 Committee machine | Which committees were major, minor or subcommittees, and who chaired each? | Assembly committee reports, CAD appointments, Shiva Rao documents | Committee hierarchy dataset |
| R6 Draft evolution | How did 243 and 13 become 315 and 8, then 395 and 8? | Rau draft, Draft Constitution February 1948, revised draft October 1948, adopted text | Draft size and change ledger |
| R7 Public comment | Who received the draft, who replied, and what changed because of replies? | Assembly secretariat circulation files, printed comments, Drafting Committee notes | Comment flow dataset |
| R8 Defeated amendments | Which amendments qualify, who moved them, and how did each end? | CAD amendment lists, debate paragraphs, division lists | Amendment register with disposition and division fields |
| R9 Women register | Who was elected, attended, served, spoke, sat on committees and signed? | CAD registers and index, Rajya Sabha Secretariat list, signed copies | Fifteen plus person register with status flags |
| R10 Occupations and party | What were members' principal occupations and party affiliations by date? | Assembly biographical roll, election returns, CAD membership records | Coded people dataset with codebook |
| R11 League chronology | When did League members boycott, enter, leave, remain and sign? | League resolutions, CAD rolls, Partition records | Named bloc timeline |
| R12 Borrowed features | What was taken, changed or refused from each source? | Ambedkar 4 November 1948, committee reports, source constitutions, Basu and Austin as secondary guides | Eleven source passport matrix |
| R13 Other functions | What did the Assembly do besides drafting? | Constituent Assembly Legislative Debates, flag and anthem records, Commonwealth records, Hindu Code records | Two lane function timeline |
| R14 Madhya Pradesh | Which members came from the predecessor units, and what did each do? | CAD constituency roll and index, States Reorganisation Act, Vidhan Sabha records | Member register and dated map data |
| R15 Book object | Who wrote, painted, printed and preserved the originals? | Parliament Library, Ministry of Law, signed copies, Assembly records | Object and maker register |
| R16 Exam and current affairs | Which questions and current events are officially verifiable? | UPSC and MPPSC papers, Gazette, Supreme Court and High Court orders | PYQ register and current affairs event cards |

## 5.1 Research block corrections

The following blocks should be quarantined until corrected.

### Part 03

| Block | Issue |
|---|---|
| F-003 | It divides 296 into groups that total 292. The four Chief Commissioner seats need separate treatment. |
| F-009 | "Partition removed 79 members" conflicts with the page's net 90 seat account. Both need a flow definition. |
| F-010 | The eight major committee list does not name every chair and does not settle the taxonomy. |
| F-011 | Rau's 243 Articles and 13 Schedules are assigned to the February 1948 draft. |
| F-015 | The Industrial Disputes Act 1947 predates the Dominion Legislature phase used as its proof. |
| F-016 | It places 284 members present at adoption, conflating attendance with later signature. |
| F-017 | The heading misstates the interval from signature to commencement. |
| F-018 and V-001 | Article 394 is truncated to 11 provisions instead of 16. |
| F-021 | The Hindi text chronology, especially "effective 1993", needs the amendment and Gazette dates. |
| PSC Q7 and Q9 | They repeat the draft size and adoption attendance errors. |
| PSC Q11 | It repeats the Article 394 truncation. |

### Part 04

| Block | Issue |
|---|---|
| F-002 | It gives 292 signatures and 284 present at adoption. Both conflict with the served chapter's signature account. |
| F-003 | The eighteen day form and the "shortest" comparative claim need a counting rule and comparative evidence. |
| F-004 | Women are compressed into elected, after Partition and signed without a person register. |
| F-005 | One in six is attached to 1946 without an adult denominator. |
| F-007 | Thirteen major committees conflict with Part 03 F-010 and with the page's eight plus thirteen form. |
| F-008 | Replacements are listed inside the original seven before the replacement story is told. |
| F-009 | The February draft and final text comparison starts from Rau's numbers. The schedule merger explanation is unsupported. |
| F-014 | Congress strength is given as about 205 of 299, while the page's election figure uses 208 of 296. The dates differ. |
| F-015 | The lawyer count has no codebook. The Drafting Committee claim conflicts with the page. |
| F-016 | The title says five constitutions, the claim uses six sources, and the feature map is incomplete. |
| F-019 | League attendance at the first session is wrong as a blanket statement. |
| F-022 | The defeated subjects do not match the served amendment table. |
| F-023 | Article 22 is placed in December 1948 although its main Assembly treatment belongs to September 1949. |
| F-024 | Fundamental Duties are folded into a 1950 features list without the 1976 date. |
| PSC Q1 and Q6 | They repeat signature and draft size errors. |

### Declared gaps that remain real

Parts 03 and 04 already admit uncertainty on:

- sitting days by stage;
- number of amendments moved;
- draft circulation evidence;
- Madhya Pradesh member data;
- 1951 to 1952 election figures;
- exact defeated amendment divisions;
- official PYQ paper and question numbers.

Those admissions should stay visible. They should also block high confidence page claims until the packages close.

## 5.2 Alternate fact stores to quarantine

The branch contains several competing Chapter 02 fact stores:

1. `polity/facts/02-candidates.md` is headed Chapter 02 but its extracted sentences are Laxmikanth Chapter 01 material.
2. `polity/work/02/03-master-facts.md` mixes canonical works with coaching material and does not give row level locators.
3. `polity/work/02/34-facts-*.csv` appears page-derived and partial.
4. PACK-01 Parts 03 and 04 are structured but not entailed.

None should feed a figure directly. The new claim register must become the only visual data source.

# 6. Better data architecture

## 6.1 One claim register

Create a Chapter 02 data register with claim IDs. A practical minimum schema is:

| File | Grain | Required fields |
|---|---|---|
| `claims.csv` | One served factual claim | `claim_id`, `station_ids`, `statement`, `value`, `unit`, `denominator`, `as_of`, `counting_rule`, `source_title`, `source_locator`, `source_quote_id`, `confidence`, `status`, `last_reviewed` |
| `people.csv` | One person | `person_id`, `name`, `name_variants`, `constituency`, `seat_class`, `party_by_date`, `occupation_code`, `attendance_flags`, `signatory_flags` |
| `events.csv` | One dated event | `event_id`, `start_date`, `end_date`, `session`, `sitting_day_rule`, `actors`, `outcome`, `claim_ids` |
| `amendments.csv` | One moved amendment | `amendment_id`, `cad_volume`, `cad_date`, `cad_locator`, `draft_article`, `final_article`, `mover_ids`, `exact_words`, `disposition`, `ayes`, `noes`, `division_status` |
| `committees.csv` | One committee or subcommittee | `committee_id`, `parent_id`, `level`, `chair_id`, `appointed`, `reported`, `members`, `output_claim_ids` |
| `visuals.csv` | One visual | `visual_id`, `station_id`, `teaching_question`, `claim_ids`, `desktop_layout`, `mobile_layout`, `print_fallback`, `alt_text`, `data_twin_id`, `source_line`, `motion_steps`, `status` |
| `images.csv` | One raster asset | `image_id`, `file`, `sha256`, `subject`, `date`, `actors`, `must_show`, `must_not_show`, `provenance`, `inspection`, `caption`, `alt`, `station_id`, `status` |
| `pyq.csv` | One official question | `exam`, `year`, `paper`, `question_number`, `stem`, `options`, `key`, `deciding_claim_id`, `source_file` |

Percentages should be calculated by the build. They should not be typed independently into captions.

Totals should be tested. A visual that claims 296 must have rows that sum to 296 under its stated date and category rule.

## 6.2 One visual per teaching question

The current set often draws the same number because the number is important. Importance alone is not a reason for a second drawing.

Each visual should answer one question in a form a paragraph cannot:

- Membership: how did entitlement change over time?
- Election: who won which seats under which categories?
- Franchise: how narrow was each filter?
- Room: who was physically present or absent?
- Objectives: where did each promise land?
- Committees: who did what work?
- Draft: how did the text grow and change?
- Readings: where did time go?
- Amendments: what was refused, by whom and by what margin?
- Charges: what evidence would change the verdict?
- Madhya Pradesh: which predecessor units and people connect the State to the room?
- Legacy: which later action completed, corrected or abandoned a 1949 choice?

## 6.3 Station representation plan

| Station cluster | Present form | Better form |
|---|---|---|
| `s2-1` demand | A 391 word SVG ladder | A short SVG spine plus an HTML table with year, claimant, demand, British answer and result |
| `s2-2`, `s3a-1`, `s3a-2`, `s3b-2` seats | Five partial redrawings | One canonical membership component with dated states: planned, elected, first sitting, post Partition, signing |
| `s2-2` community | One unsourced stacked bar | Three clearly separated cuts: seat class, party result and member identity. The third waits for R10. |
| `s2-4`, `s3a-3` room | Officer tiles and 207 dots | Layered semicircle: 389 entitled, 296 elected British India, 207 present. Women shown by a separate annotation band, not as the first nine dots. |
| `s2-5` Objectives | Five band stack | Eight row clause matrix with destination and later change |
| `s2-6` Partition | Actor plate plus bar account | Dated map and membership flow. Show Bengal and Punjab votes, referendums, accession and boundary timing separately. |
| `s2-7`, `s3a-4` committees | Two tables plus one tree | One committee machine: major committees, Advisory subcommittees, minor committees and Drafting Committee service timeline |
| `s2-8`, `s3a-6` draft | Two process flows | Draft evolution bar: 243 and 13, then 315 and 8, then 395 and 8. Add public comment as a feedback loop. |
| `s2-9`, `s3a-5` readings | Timeline plus event spine | Session Gantt with sitting days by session and stage. Each block width must mean days. |
| `s2-10` other life | Prose only | Two lane timeline: constituent sittings and legislative sittings. Label Prasad and Mavalankar lanes. |
| `s2-11` signing | Three date strip | Signature and commencement plate: 284 signatories, three copies, Article 394 sixteen switches, Article 395 repeal |
| `s2-12` constitutional theory | Prose only | Two quote cards: mechanism not manifesto, and organs versus constitutional morality |
| `s2-14` who did what | Prose only | Contribution network by function, not a hero chart |
| `s2-16`, `s3c-3` Madhya Pradesh | Prose lists | Map sequence for 1946, 1948, 1949 and 1956, plus member table with interventions |
| `s3a-3` women | Fifteen static tiles | Status table: elected, first day, speeches, committees, signed English, signed Hindi, later office |
| `s3a-7` absent groups | Counterfactual delta figure | Presence timeline by League, princely states, women, minorities and provinces |
| `s3b-1` to `s3b-6` charges | One opening board, mostly prose after | One repeated evidence ledger per charge: claim, strongest support, limiting evidence, verdict, Article |
| `s3b-4` copied charge | Prose on the 1935 Act | Borrowed features passport matrix for eleven sources |
| `s3b-7` defeats | Table plus three figures | One register table first. One paired ayes and noes figure only for verified divisions. |
| `s3b-8` social clauses | Four text cards | Clause table with duty bearer, beneficiary, enforceability and later use |
| `s3c-0` legacy | Six point equal spaced timeline | Two lanes: amendments and judgments. Tag each as completion, correction, abandonment or preservation. |
| `s3c-1` Mains answer | Prose answer | Visible answer skeleton with paragraph job and evidence claim IDs |
| `s3c-2` examination | Static answer table | Structured question register generated from claim IDs |
| `s3c-4` current affairs | Wide prose tables | Event cards with instrument, holding and checked date |
| `s3c-5` memory hall | Text description | One draw-by-hand room card with four labelled zones and a print version |
| New `s3a-9` salient features | Missing | Dated feature matrix with textual home, proof, criticism and amendment status |

## 6.4 Visual budget

The chapter does not need more drawings everywhere. It needs fewer, larger decisions.

Recommended final state:

- 1 canonical membership visual family, reused with dated states;
- 1 Objectives matrix;
- 1 committee machine;
- 1 draft evolution visual;
- 1 session Gantt;
- 1 signing and commencement plate;
- 1 borrowed features matrix;
- 1 defeated amendment register visual, if the data locks;
- 1 Madhya Pradesh map;
- 1 legacy timeline;
- small charge ledgers as HTML, not SVG;
- small process strips only where sequence is the lesson.

Removing duplicates would free attention for the stations that presently have none.

# 7. SVG audit

## 7.1 Measured load

Across the four book pages:

| Measure | Count |
|---|---:|
| SVG figures | 29 |
| SVG characters | 220,346 |
| SVG elements | 1,786 |
| SVG text nodes | 698 |
| Words inside SVG | 4,190 |
| Numbers inside SVG text | 348 |
| Figures with a baked `WHAT THIS SHOWS` note | 28 |
| Words after those note headings | 1,540 |
| Distinct `data-layout` values | 15 |
| Figures stamped `data-kind="plate"` | 10 |

SVG text is about 18 percent of all book text. That is too much prose to place inside drawings. It weakens search, translation, screen reader flow and mobile scaling.

The two dot figures dominate the element count. The 389 seat board emits about 410 elements and 48,266 characters. The 207 dot room emits about 221 elements and 22,676 characters.

Use one defined symbol and repeated `use` elements, or an HTML grid with a data table. The visual idea is sound. The present encoding is heavy.

## 7.2 Strict failures

Five figures fail the custom strict test:

| Figure | Failures |
|---|---|
| Demand ladder | 64 text nodes, 391 SVG words, smallest font 10.4 |
| Community bar | 35 text nodes, smallest font 10.4 |
| Officers of the first sitting | 36 text nodes, smallest font 10.4 |
| Drafting Committee tiles | 34 text nodes, smallest font 10.5 |
| Fifteen women tiles | 51 text nodes, smallest font 10.4 |

The June 1947 room plate passes only because it is stamped as a plate. It carries 419 SVG words, the highest count in the set.

`figkit.frame` automatically treats several ordinary layouts as plates. That relaxes the text ceiling. It does not make them Room or Hub plates under `check_plates.py`.

Of the ten Chapter 02 figures stamped as plates, six have fewer than 24 text labels. The plate gate does not inspect them because it only reads the Chapter 01 plate registry.

**Correction:** reserve `data-kind="plate"` for true Room and Hub plates. Use separate kinds for story, matrix, flow and board.

## 7.3 Numbering and identity failure

Root and book surfaces do not number the same drawings alike.

- Root pages number all 29 and assign figure ids.
- Book pages number only 22.
- Book pages assign no figure ids.
- The seven inline source figures are unnumbered in the book.

Example: the seat board is Fig 4 on the root file 02 but Fig 2 in the book. The women tiles are Fig 5 on root 03A but unnumbered in the book.

**Correction:** every figure needs one permanent semantic ID, such as `ch02-membership-flow`. Display numbers must be generated by one shared counter across inline and token figures. Cross references should cite the semantic ID in source and render the surface number at build time.

## 7.4 Duplication and stale code

`tools/figures_all.py` is 7,942 lines. It registers 25 Chapter 02 and Chapter 03 keys. The four sources use 22 keys.

Unused keys are:

- `ch02-committees`;
- `ch03-room`;
- `ch03-sessions`.

Seven served figures bypass the token system as inline SVG in `book/src`:

- demand ladder;
- community bar;
- officers;
- Drafting Committee tiles;
- 207 dot room;
- fifteen women;
- session spine.

Two unused functions are near duplicates of inline figures. One stale function contains the adoption and signing conflation. This is a maintainability risk, not just dead code.

**Correction:** tokenise every served figure or register inline figures in the same manifest. Delete stale duplicates after the corrected token versions pass.

## 7.5 Mobile and print

Every SVG uses a 980 unit wide viewBox. The book CSS sets `width:100%` and `height:auto`. There is no compact viewBox or reflowed mobile layout.

At a 360 px viewport, 10.4 unit text renders near 4 px before page padding. Even 11.5 unit text stays close to 4 px. A pinch zoom workaround is not a mobile design.

Print has the same issue in paper units. A 980 unit drawing fitted to a normal book text width makes the smallest labels roughly 5 pt or less. Tall figures also carry `break-inside:avoid`, which can force awkward page gaps.

**Correction:** each core visual needs three designed states:

1. desktop, maximum 980 units;
2. mobile, reflowed or split, with labels at least 11 px at 360 px;
3. print, one page or a deliberate landscape plate, with labels at least 7.5 pt.

Wide tables should not depend only on sideways dragging. On mobile they should become stacked records. In print they should split by logical group.

## 7.6 Accessibility

Current strengths:

- all SVG figures have `role="img"`;
- all have aria labels;
- all have captions;
- no duplicate HTML ids were found;
- chart values are usually printed, not carried by colour alone.

Current gaps:

- no SVG `<title>` or `<desc>` elements;
- aria labels sometimes summarise a relation but do not reproduce the data;
- 1,540 note words are inside the SVG canvas;
- table header cells have no `scope` attributes;
- gold label text at `#8b7434` is only about 4.4 to 1 on the off-white ground, and lower on beige panels;
- dot position can imply unrecorded seating positions for the nine women;
- bar and board layouts imply exact grouping even when the arrangement is schematic.

**Correction:** return `title`, `svg`, `caption`, `note` and `data_rows` as separate fields. Build the visible note and a collapsed data twin in HTML. Keep only labels needed to read the geometry inside SVG.

## 7.7 Figure disposition

| File and order | Current key or inline figure | Disposition |
|---|---|---|
| 02 Fig 1 | `ch02-ladder` | Retain as chapter map. Move note to HTML. |
| 02 Fig 2 | Inline demand ladder | Convert to HTML table plus short spine. |
| 02 Fig 3 | Inline community bar | HOLD pending R10. Then merge into canonical composition view. |
| 02 Fig 4 | `ch02-seats` | Correct caption. Rebuild as canonical membership state. Use symbols. |
| 02 Fig 5 | `ch02-elect` | Merge with `ch03-chain` into one franchise filter visual. |
| 02 Fig 6 | Inline officers | Convert to office timeline with dates. Keep 207 and 9 in room visual. |
| 02 Fig 7 | `ch02-objectives` | Rebuild as clause-to-destination matrix. |
| 02 Fig 8 | `ch02-room1947` | Split into actor table, mechanism map and short decision flow. |
| 02 Fig 9 | `ch02-partition` | Rebuild as Sankey-style membership flow with correct caption. |
| 02 Fig 10 | Inline Drafting Committee | Tokenise. Add service periods for all nine persons. |
| 02 Fig 11 | `ch02-draft` | Add draft sizes and public comment return loop. |
| 02 Fig 12 | `ch02-readings` | Replace with session and stage Gantt. |
| 02 Fig 13 | `ch02-signing` | Retain concept. Add copies, Article 394 and Article 395. |
| 03A Fig 1 | `ch03-ladder` | Reuse chapter map state or make the evidence question visually distinct. |
| 03A Fig 2 | `ch03-seats` | Replace with canonical membership visual. Correct title and notes. |
| 03A Fig 3 | `ch03-chain` | Merge with `ch02-elect`. Show both filters with denominators. |
| 03A Fig 4 | Inline 207 room | Tokenise. Add entitled and elected ghost layers. Mark women in a side band. |
| 03A Fig 5 | Inline fifteen women | Convert to status table with a small constituency map or count strip. |
| 03A Fig 6 | `ch03-committees` | Merge into committee machine. Add subcommittees. |
| 03A Fig 7 | Inline sessions | Tokenise as Gantt. Correct beat count. |
| 03A Fig 8 | `ch03-drafting` | Merge with readings and draft evolution. Correct 114 day allocation. |
| 03A Fig 9 | `ch03-absent` | Replace counterfactual boxes with presence timeline and Article outcomes. |
| 03B Fig 1 | `ch03-charges` | Retain after verdict evidence is locked. Link each row to its charge ledger. |
| 03B Fig 2 | `ch03-parties` | Reuse canonical election data. Remove "elected half". |
| 03B Fig 3 | `ch03-calendar` | HOLD pending R8. |
| 03B Fig 4 | `ch03-defeated` | HOLD pending R8. Pair ayes and noes where recorded. Mark unrecorded noes honestly. |
| 03B Fig 5 | `ch03-movers` | Retire unless it adds evidence beyond the register table. |
| 03B Fig 6 | `ch03-social` | Retain as clause matrix. Add enforceability and beneficiary fields. |
| 03C Fig 1 | `ch03-legacy` | Rebuild as dated two lane timeline. Equal spacing must be labelled as sequence, not time scale. |

# 8. Image audit

## 8.1 Present state

The four served Chapter 02 surfaces contain zero raster images. That is safer than inserting decorative scenes.

The asset folder contains 76 files and about 18 MB. Fifty-five filenames are referenced somewhere in `polity` or `tools`. Twenty-one are not referenced. All 21 unreferenced files share the timestamp suffix `_20261026014432.jpg`.

| Orphan set measure | Value |
|---|---:|
| Files | 21 |
| Dimensions | 1376 by 768 each |
| Total size | 7,915,225 bytes |
| Individual size | about 264 KB to 471 KB |
| Filename references | 0 |
| Register rows | 0 |

## 8.2 Visual inspection of the orphan set

All 21 images were rendered into a contact sheet and inspected. The set should not be inserted as a batch.

Findings:

1. At least twelve are near interchangeable grand assembly halls.
2. Several imply identifiable leaders without a likeness check.
3. The rooms resemble generic colonial or modern parliamentary interiors more than a sourced Constitution Hall reconstruction.
4. The artist images contain pseudo-calligraphy and illegible document lettering.
5. The negotiation image carries a large map-like surface with invented detail.
6. The signing images simplify the act into a queue or a single large book.
7. The storyboard file is a collage, not one scene.
8. A small four point generated mark appears at the edge of several images.
9. File names contain generated timestamps and truncated subjects.
10. No file carries a station ID, alt text, date, actor list or must-not-show record.

The set may contain one or two atmospherically usable crowd or committee images. None should enter production before a scene register row and a full resolution inspection.

## 8.3 Existing served scenes are not automatically safe

The library already contains registered Assembly reconstructions, including `01-p03-assembly-first-sitting.webp` and `01-p07-assembly-adoption.webp`.

Both use a modern looking semicircular chamber. Both appear to place a Gandhi-like figure inside the chamber. That is especially unsafe in an adoption scene dated 26 November 1949.

The Chapter 02 implementor should therefore not import Chapter 01 scenes merely because they are already served. They need the same actor, room and date audit.

## 8.4 Better image policy for Chapter 02

Prefer programmatic SVG plates for factual claims. A drawn room can label the chair, register, empty blocs and document copies without inventing faces.

Only three large factual plates are needed:

1. **First sitting plate:** entitled seats, elected seats, present members, temporary chair, Secretary and attendance register.
2. **Drafting circuit plate:** Rau draft, committee reports, Drafting Committee, publication, public comments and readings.
3. **Signing and commencement plate:** three copies, 284 signatories, President election, Article 394 switches and Article 395 repeal.

Raster scenes should be optional atmosphere. A maximum of one per file is enough.

Every approved raster must have:

- stable semantic filename;
- WebP delivery and a small fallback if required;
- width and height attributes;
- responsive `srcset`;
- alt text;
- caption with date and reconstruction label;
- actor list;
- must-show and must-not-show fields;
- edge and watermark inspection;
- no readable invented document text;
- no named likeness unless the brief expressly permits and verifies it;
- file hash in `images.csv`.

`tools/image_register.py` currently reads only the three Chapter 01 root pages. Extend it to every served page and to orphan detection. The build should fail on an unregistered asset above a stated size.

# 9. Motion readiness

The motion plan at `polity/audit/CH02-MOTION-GRAPHICS-PLAN.md` remains the right form: short, silent, step-controlled modules with static final frames.

Production motion is nevertheless a **NO-GO** at `e0a2635`.

Reasons:

1. The seat morph would animate disputed membership language.
2. The clause journey needs the amendment register.
3. The verdict wall needs corrected charge evidence.
4. The draft growth module needs the 243, 315 and 395 sequence locked.
5. No figure has a mobile layout yet.
6. No figure has a transcript or step data contract.
7. No reduced motion rule exists in the four files.

Permitted prototype order after the relevant research package closes:

| Order | Module | Unlock condition |
|---|---|---|
| 1 | Membership morph: 389 to 296 to 207 to 299 to 284 | R1 signed off with date and denominator tests |
| 2 | Draft growth: 243 and 13 to 315 and 8 to 395 and 8 | R6 signed off from the three texts |
| 3 | Clause journey for Article 21 | R8 locators and disposition locked |
| 4 | Session Gantt build | R3 day split locked |
| 5 | Six charges verdict wall | Charge ledgers and R2, R10, R11 locked |

Each module must ship with:

- static poster frame;
- step buttons;
- keyboard support;
- visible step caption;
- transcript;
- `prefers-reduced-motion` fallback;
- print frame;
- data twin;
- claim IDs for every number.

Motion should be generated from the same data rows as the static figure. It must not become a third copy of the facts.

# 10. Instrument repairs

## 10.1 Stop green gates from hiding scope

| Instrument | Repair |
|---|---|
| `build_book.py --check` | New or changed Chapter 02 figures should have zero allowance. Keep the historic cap only for untouched legacy figures. |
| `figcheck.py` | Add a chapter scoped mode and report figure semantic IDs, not only sequence numbers. |
| `check_plates.py` | Read every `data-kind="plate"` figure, not only the Chapter 01 registry. Reserve the room budget for Room and Hub plates. |
| `nodash.py` | Add all root and book Chapter 02 surfaces. |
| `page_numerals.py` | Fix the station regex to accept `s3a`, `s3b` and `s3c`. |
| `check_keys.py` | Read the served prelims table format or consume `pyq.csv`. Zero checked items must be a failure when a page declares an exam station. |
| `cover_check.py` | Fail when a HOME station does not exist on the page. |
| `check_entailment.py` | Require attestations for every served quantitative and verbatim claim in Chapter 02. |
| Link checker | Add a root and book link gate. The current root pages link to three missing files. |

## 10.2 Add data tests

New tests should fail when:

1. a number in SVG lacks a claim ID;
2. a partition in a bar does not sum to its denominator;
3. a percentage differs from the computed value by more than the stated rounding;
4. a timeline title count differs from row count;
5. ayes are charted while `noes_status` is unrecorded but the caption implies a full division;
6. a visual lacks a data twin;
7. root and book assign different display numbers to one semantic figure ID;
8. an image asset is served or stored without a register row;
9. a current affairs card lacks instrument or last checked date;
10. an obsolete fallback source can be selected silently.

## 10.3 Remove the source fallback hazard

`polity/src/02-making-of-constitution.html` is a 47,674 byte obsolete full chapter. It gives 211 first day attendance and older station ids.

The builder ignores it only because `polity/book/src/02-making-of-constitution.html` exists. If the book source disappears, the root build can silently fall back to obsolete content.

The three 03A to 03C source files are harmless comment shells. File 02 should become the same kind of shell, or the builder should fail hard when a mapped book source is missing.

# 11. Implementation sequence

## Phase 0: Freeze

- Freeze the three defeated amendment figures.
- Freeze the community bar.
- Freeze orphan JPG insertion.
- Freeze motion production.
- Mark PACK-01 Parts 03 and 04 as leads, not authority.

## Phase 1: Fact lock

Complete R1, R2, R3, R4, R6 and R8 first. These unlock the core narrative and most visuals.

Correct P0-01 to P0-07. Add entailment attestations for every corrected claim.

## Phase 2: Content completion

Complete R5, R9 to R16. Add the missing borrowed features matrix and `s3a-9`. Work the 70 thin or absent probes without deleting existing facts for brevity.

## Phase 3: Data and SVG rebuild

Create the claim, people, event, amendment, committee and visual registers.

Tokenise inline figures. Assign semantic IDs. Generate root and book numbering from one counter.

Build the gold visual set:

1. membership flow;
2. Objectives matrix;
3. committee machine;
4. draft evolution;
5. signing and commencement plate.

Review those five at 360, 768 and 1200 px and in print before rebuilding the rest.

## Phase 4: Charge and legacy rebuild

Replace repeated prose with charge ledgers. Rebuild borrowed features, defeated amendments, Madhya Pradesh and legacy from the new registers.

## Phase 5: Images and motion prototypes

Audit the image register. Approve or reject each orphan file at full resolution. Prefer SVG plates for factual rooms.

Prototype only the unlocked motion modules.

## Phase 6: Final validation

The return packet should contain:

- commit hash;
- changed file list;
- claim register diff;
- research attestation tally;
- figure contact sheets;
- mobile captures at 360 px;
- print proof;
- image register;
- gate outputs;
- list of facts still marked unverified.

# 12. Acceptance gates for the next return

Chapter 02 should not be called validated until all conditions below pass:

1. `build_polity.py --check` returns 0 stale pages.
2. `build_book.py --check` returns 0 open problems and 0 Chapter 02 allowances.
3. Chapter scoped strict figcheck returns 0 failures from 29 or the revised figure count.
4. Every served quantitative claim has a claim ID and source locator.
5. Every verbatim quotation has a pinpoint locator.
6. Entailment returns 0 unchecked Chapter 02 F, V and J claims that are used on served pages.
7. Fact probes return at least 180 Worked, with every remaining Absent item expressly waived by station.
8. All root and book links and anchors resolve.
9. Root and book figure numbers match by semantic ID.
10. Every SVG has `title`, `desc`, caption, note in HTML and data twin.
11. Every core SVG is legible at 360 px without pinch zoom.
12. Every core SVG has a print proof.
13. Every table has header scope and a mobile record form.
14. Every raster image has a complete register row and full resolution inspection.
15. Orphan assets above the agreed size return zero.
16. Current affairs has a checked date within the release month.
17. PYQ rows without official paper identity return zero.
18. No motion module lacks poster, transcript, step controls and reduced motion fallback.

# 13. Auditor conclusion

Chapter 02 is a strong draft with a weak evidence spine.

The prose already knows the story it wants to tell. The visual system already has a coherent visual language. The research pack already has the shape of a verification system.

What is missing is the lock between them.

Build that lock as data first. Then let prose, SVG, tables, images and motion read from it. That change would convert a chapter with many good pages into a chapter that can survive forensic checking.

# Appendix A: Reproduction commands

Run from a clean checkout of fee `e0a2635`:

```bash
python3 tools/build_polity.py --check
python3 tools/build_book.py --check
python3 tools/build_book.py --stale
python3 tools/check_polity.py
python3 tools/figcheck.py --strict
python3 tools/check_plates.py
python3 tools/nodash.py
python3 polity/research/check_pack.py --check
python3 polity/research/check_entailment.py --selftest
python3 polity/research/check_entailment.py
python3 polity/research/station_counts.py
python3 polity/research/page_numerals.py
python3 tools/check_units.py 02-making-of-constitution.html
python3 tools/check_keys.py 02-making-of-constitution.html
python3 tools/check_keys.py 03a-the-assembly.html
python3 tools/check_keys.py 03b-the-charges.html
python3 tools/check_keys.py 03c-the-legacy.html
python3 polity/research/cover_check.py polity/research/PACK-01/parts/part-03.md polity/book/src/02-making-of-constitution.html s2
python3 polity/research/cover_check.py polity/research/PACK-01/parts/part-04.md polity/book/src/03a-the-assembly.html s3a
python3 polity/research/cover_check.py polity/research/PACK-01/parts/part-04.md polity/book/src/03b-the-charges.html s3b
python3 polity/research/cover_check.py polity/research/PACK-01/parts/part-04.md polity/book/src/03c-the-legacy.html s3c
```

The auditor probe and clarity scripts are on the auditor branch:

```bash
FEE=/path/to/fee-checkout
OURS=/path/to/auditor-checkout
python3 "$OURS/polity/audit/prototypes/missed_facts.py" "$FEE" \
  --register "$OURS/polity/work/02/29-missed-facts.csv"
python3 "$OURS/polity/audit/prototypes/clarity_scan.py" "$FEE" \
  --csv /tmp/ch02-clarity.csv
```

# Appendix B: Core anchors that should survive the rebuild

| Anchor | Value |
|---|---|
| Cabinet Mission planned seats | 389 |
| British India seats | 296 |
| Provincial seats inside 296 | 292 |
| Chief Commissioner province seats | 4 |
| Princely state seats planned | 93 |
| Congress election wins | 208 |
| Muslim League election wins | 73 |
| Other election wins | 15 |
| First sitting present | 207, subject to register reproduction in R1 |
| Women present on first day | 9, subject to named register in R9 |
| Women who served | 15 named on the present page, subject to R9 status fields |
| Post Partition strength | 299 |
| Provincial members in the 299 | 229 |
| State members in the 299 | 70 |
| Sessions | 11 in Ambedkar's floor account |
| Draft consideration days | 114 in Ambedkar's floor account |
| Total sitting days | 165 in Ambedkar's floor account, with 166 and 167 conventions explained |
| Adoption | 26 November 1949 |
| Signature sitting | 24 January 1950 |
| Signatories | 284, subject to copy level register in R1 |
| General commencement | 26 January 1950 |
| Immediate Article 394 provisions | 16 |
| Articles in adopted text | 395 |
| Schedules in adopted text | 8 |
