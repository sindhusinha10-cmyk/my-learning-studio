# Chapter 02 Decomposition and Paragraph Unlocking Specification

**Chapter:** Chapter 02, Making of the Constitution, with files 03a, 03b and 03c

**Prepared by:** Auditor 2 on `arena/861081c9-mp`

**Auditor branch:** https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp

**Measured production branch:** `arena/fee-master` at `2ac78a7e83ea094bf29483325ad0861baa9984a7`

**Measured served files:**

1. `polity/02-making-of-constitution.html`
2. `polity/03a-the-assembly.html`
3. `polity/03b-the-charges.html`
4. `polity/03c-the-legacy.html`

**Authored source twins:** the same four slugs under `polity/book/src/`

**Status:** forensic specification only. No production HTML is edited by this file.

## 1. Executive finding

Chapter 02 does not suffer from excess knowledge. It suffers from facts stored in the wrong container.

Dates, seat counts, committee memberships, article lists and division results are trapped inside narrative paragraphs. The remedy is structural representation. Argument remains in prose. Repeatable facts move into tables, ladders, rulers, tiles, flows and ledgers.

No fact is to be deleted for brevity. A paragraph may be retired only after every fact atom inside it has a named new home.

## 2. Count reconciliation and frozen measurement

The operational mandate gives an opening count of 159 paragraphs above 45 words and 61 paragraphs above 90 words. That count is not reproduced by the frozen Chapter 02 house method.

The house method is `polity/audit/prototypes/clarity_scan.py`. It measures prose paragraphs inside `main`, excludes figures and tables from paragraph measurement, and preserves true line numbers.

At fee-master `2ac78a7`, the reproducible count is:

| File | Stations | Paragraphs | Above 45 words | Above 90 words | Longest paragraph | Sentences above 45 | Inventory sentences |
|---|---:|---:|---:|---:|---:|---:|---:|
| 02 Making of the Constitution | 19 | 71 | 63 | 27 | 136 | 2 | 2 |
| 03a The Assembly | 9 | 36 | 25 | 8 | 178 | 3 | 4 |
| 03b The Charges | 11 | 70 | 45 | 10 | 219 | 4 | 4 |
| 03c The Legacy | 7 | 52 | 23 | 2 | 133 | 3 | 2 |
| **Total** | **46** | **229** | **156** | **47** | **219** | **12** | **12** |

The same 156 and 47 counts are obtained from the four authored source twins.

**Acceptance ruling:** until another counting script is deposited, 156 and 47 are the auditable baseline. A return may not claim closure against 159 and 61 unless it also deposits the method that produced those numbers.

The scan also records 68 first use gloss warnings, zero forbidden dash codepoints and zero coaching attributions on fee-master. Decomposition must not worsen any of those counts.

## 3. The paragraph law

The repaired chapter must meet all five rules together.

1. An ordinary prose paragraph contains no more than 45 words.
2. A sentence contains no more than 45 words.
3. A list of parallel facts does not remain inside a sentence.
4. A table cell contains no more than 18 words unless it quotes a source.
5. Verdict prose may remain prose, but its evidence must sit in a visible carrier.

A direct quotation is not broken merely to satisfy a count. It is set as a quotation block, introduced by a short prose paragraph and followed by its consequence.

## 4. The no fact loss protocol

Every paragraph in Appendix A receives an atom map before rewriting.

| Field | Required entry |
|---|---|
| Paragraph ID | D001 to D156 from Appendix A |
| Atom ID | Paragraph ID plus A01, A02 and so on |
| Actor | Person, body, court, committee or state |
| Date or period | Exact date where the source gives one |
| Action | Verb in plain words |
| Object | Article, seat, draft, amendment, person or place |
| Quantity | Number with denominator and unit |
| Qualifier | Estimate, variant, claim, verdict or settled record |
| Source locator | CAD, Constitution, official record or approved authority |
| New home | Prose, table row, ladder rung, ruler segment, tile, caption or data twin |
| Check | Present after rebuild, yes or no |

The implementor return must state the atom count before and after conversion for every station. A fall in atom count is a defect unless the missing atom is proved false from an opened source.

Where a fact moves into an SVG, the same fact must also occur in the HTML caption or data twin. Search, accessibility, Hindi conversion and audit cannot depend on pixels.

## 5. The six unlocking operations

| Code | Operation | Use it when | Output |
|---|---|---|---|
| U1 | Split | One paragraph contains two or three sound prose moves | Two or three short paragraphs |
| U2 | Lift | Numbers or dates interrupt the argument | Number board, ruler or date rail |
| U3 | Tabulate | Items answer the same columns | Matrix or ledger |
| U4 | Tile | Persons or clauses carry parallel dossiers | Tile set with fixed fields |
| U5 | Sequence | Order creates the meaning | Flow or ladder |
| U6 | Protect verdict | The paragraph judges evidence | Evidence carrier first, verdict prose after it |

The normal repaired station follows this order:

1. Claim paragraph, maximum 45 words.
2. Evidence carrier.
3. Consequence paragraph, maximum 45 words.
4. Exam line or error line where the station needs one.

## 6. Station execution map

The station map below is the production order. P0 stations are built first because they carry the longest walls or the highest fact loss risk.

| Station | File | Paragraphs | Over 45 | Over 90 | Carrier | Priority | Required conversion |
|---|---|---:|---:|---:|---|---:|---|
| s2-0 | 02 | 4 | 4 | 2 | Ladder | P1 | Add a four rung date Ladder: 16 May 1946 instrument, 26 November 1949 text, 24 January 1950 original, 26 January 1950 law. Keep Figure 1 five stage chain. |
| s2-1 | 02 | 3 | 3 | 2 | Ladder | P0 | Build a twelve rung demand Ladder from 1895 to 1946 with one line per rung (actor, demand, British response). Prose then explains only the three turning points. |
| s2-2 | 02 | 4 | 4 | 2 | Ruler | P0 | Keep Figures 2 and 3. Add a community sub Ruler inside the 292 segment showing General 210, Muslim 78, Sikh 4, plus 4 Chief Commissioners seats. |
| s2-3 | 02 | 3 | 3 | 1 | Ruler | P1 | Add result Ruler 208, 73, 15 of 296 with absent 73 shown hatched, and a two branch Fork for the League two decisions (joined cabinet, boycotted Assembly). |
| s2-4 | 02 | 3 | 3 | 0 | Tile | P0 | Officer Tile set: Sinha, Anthony, Prasad, Mookherjee, V. T. Krishnamachari, Rau, each with role and date. Add stat tiles 207 present and 9 women. |
| s2-5 | 02 | 4 | 4 | 1 | Matrix | P0 | Clause destination Matrix with columns: 1946 clause, promise in plain words, 1950 home (Preamble line or Part and Article). Add missing union and world peace rows. Keep Figure 4. |
| s2-6 | 02 | 5 | 5 | 2 | Ruler | P1 | Keep Figures 5 and 6. Convert the smaller and more homogeneous paragraph into the attrition Ruler annotation: minus Pakistan provinces, minus League, plus acceding states equals 299. |
| s2-7 | 02 | 4 | 4 | 3 | Matrix | P0 | Committees Matrix: committee, chair, mandate in eight words, output that entered the draft. Add Drafting seven Tile row with two replacement arrows (Mitter to Rau, Khaitan to Krishnamachari) and reasons. |
| s2-8 | 02 | 3 | 3 | 2 | Flow | P1 | Keep Figure 8 Flow and insert the missing October 1948 second draft node between comments and first reading. |
| s2-9 | 02 | 3 | 3 | 2 | Ladder | P0 | Readings Ladder exists as Figure 9. Add stat Tile strip: 165 days, 114 on draft, 141 drafting days, 7,635 tabled, 2,473 debated, about 64 lakh rupees. |
| s2-10 | 02 | 3 | 3 | 2 | Fork | P0 | Dual function Fork: constituent sittings under Prasad against legislative sittings under Mavalankar, with three functions listed under each branch and the 1950 to 1952 continuation note. |
| s2-11 | 02 | 3 | 3 | 0 | Flow | P0 | Keep Figure 10 Flow. Add last sitting Tile strip for 24 January 1950: signatures 284, first President elected, Jana Gana Mana adopted, Vande Mataram given equal status. |
| s2-12 | 02 | 3 | 3 | 2 | Fork | P2 | Fork panel: Shah 1948 words against Ambedkar refusal, with the 1976 outcome as the merged stem. Keep both quotations in prose. |
| s2-13 | 02 | 2 | 2 | 1 | Tile | P0 | Originals Tile set: Raizada, Vaidya, Bose, Sinha, sheet size, page count, helium case home. Follow with one short paragraph on Article 394A authority. |
| s2-14 | 02 | 3 | 3 | 2 | Tile | P1 | Dossier Tiles: frame Nehru, settlements Patel, procedure Prasad, text Ambedkar, first draft Rau, language pair Munshi and Ayyangar, judiciary Alladi, dissenters Kamath and Karimuddin. |
| s2-15 | 02 | 3 | 3 | 2 | Matrix | P2 | Question forms Matrix: form, standard error pair, correct pairing, where the record sits (station link). |
| s2-16 | 02 | 5 | 4 | 0 | Matrix | P0 | Delegation Matrix: person, base town or unit, Assembly intervention, MPPSC hook. Add unit strength row for Central Provinces and Berar. Correct the Bhopal row to princely state then Part C in 1949. |
| s2-17 | 02 | 3 | 3 | 1 | Ladder | P2 | Timeline Ladder 2015 to 2025 with instrument on each rung. Keep the one sentence state application in prose. |
| s2-18 | 02 | 9 | 2 | 0 | Tile | P2 | Convert card facts to six stat Tiles and keep only the three verdict sentences as prose. |
| s3a-0 | 03a | 4 | 4 | 0 | Ladder | P2 | Retain spine Ladder and add rungs for 22 July 1947 flag and 24 January 1950 anthem decisions. |
| s3a-1 | 03a | 4 | 4 | 2 | Ruler | P1 | Keep Figure 2 Ruler, annotate the 296 segment with the 210, 78, 4 split so 03a becomes the single evidence home for arithmetic. |
| s3a-2 | 03a | 4 | 3 | 1 | Flow | P1 | Keep two filter Flow. Add electorate Ruler with three bars: about 30 million 1937, about 41 million 1946, about 173 million 1951 to 1952. |
| s3a-3 | 03a | 3 | 3 | 1 | Tile | P0 | Women members Tile grid of fifteen: name, province or seat, one recorded intervention each. Keep the 207 dot figure. |
| s3a-4 | 03a | 3 | 2 | 1 | Section Cut | P0 | Committee machinery Section Cut: House, eight majors, Advisory Committee opened to show four sub committees with chairs Kripalani, Mookherjee, Bardoloi, Thakkar. |
| s3a-5 | 03a | 3 | 3 | 1 | Ladder | P0 | Rebuild sessions Ladder separating adoption 26 November 1949 from signature 24 January 1950, and show first six sessions against last five. |
| s3a-6 | 03a | 3 | 2 | 1 | Section Cut | P0 | Drafting room Section Cut: Rau desk (first draft), seven member table, Mukherjee drafting desk, Iengar secretariat, then publication door to the House. |
| s3a-7 | 03a | 3 | 3 | 1 | Fork | P2 | Keep Figure 8 Fork. Trim prose to the corollary paragraph only. |
| s3a-8 | 03a | 8 | 0 | 0 | Tile | P2 | Six number Tiles: 389 to 299, 208-73-15, 207 and 9, 165 and 114, 284, 7,635 and 2,473. |
| s3b-0 | 03b | 2 | 2 | 0 | Matrix | P2 | Keep Figure 1 as the chapter exemplar. No conversion. |
| s3b-1 | 03b | 7 | 6 | 1 | Ledger | P1 | Ledger panel: debit column franchise facts (one in six, indirect, 93 nominated), credit column Article 326 and 173 million, verdict line below. |
| s3b-2 | 03b | 7 | 5 | 2 | Matrix | P0 | In station evidence Matrix summarising due process, language and God rows ( mover, date, division, result), full table remains at s3b-7. Split the 98 word sentence first. |
| s3b-3 | 03b | 5 | 4 | 1 | Ledger | P1 | Ledger: pleader form entries (length, remedies, property) against social content entries (Articles 17, 15(2), 23, 24), closing balance line. |
| s3b-4 | 03b | 6 | 4 | 1 | Matrix set | P0 | Build the four layer set in `CH02-BORROWED-FEATURES-SPEC.md`: source Matrix, Passport Tiles, due process Flow and verdict Ledger. |
| s3b-5 | 03b | 5 | 3 | 2 | Fork | P1 | Fork: legitimacy lost branch against text gained branch (Articles 325, 25 to 30), merging into the cuts both ways verdict. |
| s3b-6 | 03b | 7 | 5 | 1 | Ledger | P1 | Ledger of the deferred: land, property, uniform civil code, panchayats, each with 1950 position and later repair year. Adds Article 44 to the chapter. |
| s3b-7 | 03b | 5 | 2 | 0 | Matrix | P2 | Keep table and Figures 3 to 5. Cite as the conversion standard for all other stations. |
| s3b-8 | 03b | 7 | 6 | 2 | Tile | P1 | Convert the four article paragraphs into Tiles with three lines each: text promise, who pays, exam sentence. Keep the property counterweight as one Ledger strip below. |
| s3b-9 | 03b | 5 | 4 | 0 | Tile | P1 | Failure Tiles: emergency, Article 356, privacy, land. Each tile carries failure year and repair (44th Amendment, Bommai, Puttaswamy, First Amendment). |
| s3b-10 | 03b | 13 | 4 | 0 | Ledger | P2 | Verdict Ledger: authorship column against purpose column, paired Austin sentences as the balance line. Keep Ambedkar closing quotation in prose. |
| s3c-0 | 03c | 6 | 6 | 0 | Ladder | P1 | Keep Figure 1 Ladder and add a pending rung for Article 44 marked not completed, so completions and abandonment gain a third state. |
| s3c-1 | 03c | 8 | 4 | 1 | Flow | P1 | Answer Flow with marks on each step: state charge 3, counter evidence 4, defeated amendments 3, verdict 3, conclusion 2. Model text follows the Flow. |
| s3c-2 | 03c | 7 | 1 | 0 | Matrix | P1 | Extend Matrix with rows for Article 343, amendments 7,635 and 2,473, Mavalankar, and the 210, 78, 4 split. |
| s3c-3 | 03c | 10 | 5 | 0 | Tile | P0 | Split into three Tile groups: people (eight tiles with interventions), state formation (four unit tiles with years), institutions today (assembly and court tiles with numbers). |
| s3c-4 | 03c | 6 | 3 | 1 | Matrix | P2 | Standardise both tables to one Matrix grammar: date, instrument, proposition proved. No new panel. |
| s3c-5 | 03c | 3 | 2 | 0 | Ladder | P1 | Rebuild the three passes as three short Ladders: dates ladder, numbers ladder, sentences ladder. Removes the SENT45 breach. |
| s3c-6 | 03c | 11 | 2 | 0 | Ledger | P2 | Keep. Add one row after remediation for the 29-missed-facts register as a course source. |

## 7. Worked decomposition prototypes

### Prototype 1: D004, station s2-0, source line 29, 136 words

**Structural defect:** one paragraph asks the chapter question and then stores four separate authority arguments.

**Residual prose before the carrier:**

> The question is narrower than how the Constitution was made. It asks how a body nobody elected directly could bind everybody.

**Carrier: Authority Matrix**

| Authority link | Record | What it proves | Limit to state |
|---|---|---|---|
| Accepted plan | British and Indian parties accepted the creating plan | The Assembly began from a negotiated instrument | Acceptance was not adult election |
| Indirect election | Election used a wider franchise than any earlier Indian electorate | A representative link existed | The link remained indirect and restricted |
| Public contest | Public debate continued for two years and eleven months | The House could lose arguments | Public contest does not erase party dominance |
| Constitutional recognition | The Constitution gave the Assembly text legal force | The finished text could bind the Republic | Later recognition cannot rewrite the origin |

**Residual prose after the carrier:**

> Authority is cumulative. No single link answers the charge.

### Prototype 2: D006 and D007, station s2-1, source lines 46 and 55

**Structural defect:** the demand lineage and the wartime turning points are compressed into two paragraphs of 113 and 129 words.

**Carrier: Demand Ladder**

| Year | Actor | Demand or event | Response or consequence |
|---|---|---|---|
| 1934 | M. N. Roy | Proposed a constituent assembly | The idea entered Indian politics |
| 1935 | Indian National Congress | Adopted the demand | The demand became Congress policy |
| 1938 | Jawaharlal Nehru | Asked for election by adult franchise without outside interference | The surviving form of the demand was fixed |
| 1939 to 1945 | British Crown and Congress ministries | War service continued while ministries resigned | Constitutional concession became a wartime necessity |
| 1942 | Cripps Mission | Offered a postwar constitution making body | The offer failed on the right to refuse the Union |
| 16 May 1946 | Cabinet Mission | Published the composition of the Assembly | Parties now contested seats, not the principle |

The full twelve rung ladder required by the station map may add earlier lineage rows only from opened sources. Those rows are research additions, not atoms recovered from D006 or D007.

**Residual prose:**

> The demand was Indian in origin. The timetable became British only when war changed the price of refusal.

### Prototype 3: D009 and D011, station s2-2, source lines 71 and 82

**Structural defect:** seat arithmetic and the indirect election mechanism occupy the same narrative stream.

**Carrier A: Seat Ruler**

| Block | Seats | Rule |
|---|---:|---|
| Planned Assembly | 389 | Total designed strength |
| British India | 296 | Elected through provincial assemblies |
| Princely states | 93 | Nominated through rulers |
| Governors Provinces | 292 | Main British Indian block |
| Chief Commissioners Provinces | 4 | Delhi, Ajmer Merwara, Coorg and British Baluchistan |

**Carrier B: Two Filter Flow**

| Step | Actor | Act | Representation defect |
|---|---|---|---|
| 1 | Voter | Chooses a provincial assembly | Franchise is restricted |
| 2 | Provincial legislators | Choose Assembly members by community | The citizen link is replaced by a communal college |
| 3 | Constituent Assembly | Writes the Constitution | Two filters stand between people and text |

**Residual prose:**

> The arithmetic made a population map. The election method then broke direct representation.

### Prototype 4: station s2-7, source line 226, 117 words

**Structural defect:** seven drafting seats, two replacements and one analytical verdict share one paragraph.

**Carrier: Drafting Committee Seat Table**

| Seat | First holder | Served to the end | Replacement | Reason recorded |
|---|---|---|---|---|
| Chairman | B. R. Ambedkar | Yes | None | Not applicable |
| Member | N. Gopalaswami Ayyangar | Yes | None | Not applicable |
| Member | Alladi Krishnaswamy Ayyar | Yes | None | Not applicable |
| Member | K. M. Munshi | Yes | None | Not applicable |
| Member | Syed Mohammad Saadulla | Yes | None | Not applicable |
| Member | B. L. Mitter | No | N. Madhava Rau | Resigned |
| Member | D. P. Khaitan | No | T. T. Krishnamachari | Died in 1948 |

**Residual prose:**

> The Committee always had seven seats. Nine men served because two seats changed hands.

The final sentence in the source paragraph, on the chairman losing floor arguments, remains a separate analytical paragraph after the table.

### Prototype 5: station s2-8, source line 243, 120 words

**Structural defect:** production chronology, public comment and the meaning of publication are fused.

**Carrier: Draft Production Flow**

| Date | Producer | Output | Public function |
|---|---|---|---|
| October 1947 | B. N. Rau | First working draft | Gave the Committee a complete text |
| Winter 1947 to 1948 | Drafting Committee | Reworked draft | Converted advice into committee text |
| February 1948 | Constituent Assembly | Published draft | Invited public comment |
| During 1948 | Associations, courts, universities, chambers and lawyers | Written comments | Returned outside criticism to the House |
| October 1948 | Drafting Committee | Revised second draft | Carried comment into the second reading |
| Whole exercise | Drafting Committee | 141 recorded sitting days | Measures committee labour |

**Residual prose:**

> Publication changed the constitutional method. The country was asked to answer before the House finished deciding.

### Prototype 6: station s3a-3, source lines 107 and 115

**Structural defect:** fifteen names form an inventory sentence. The next paragraph mixes a data boundary with occupational argument.

**Carrier A: Women Members Tile Register**

The fifteen names become fifteen tiles in this order: Ammu Swaminathan; Annie Mascarene; Begum Aizaz Rasul; Dakshayani Velayudhan; Durgabai Deshmukh; Hansa Mehta; Kamla Chaudhri; Leela Roy; Malati Choudhury; Purnima Banerji; Rajkumari Amrit Kaur; Renuka Ray; Sarojini Naidu; Sucheta Kripalani; and Vijayalakshmi Pandit.

Each tile has four fields only: name, seat or province, one recorded intervention, and CAD locator. Seat and intervention fields remain blank in the build file until the register supplies them. No generic biography is permitted.

**Carrier B: Evidence Boundary Table**

| Question | Measured position | Permitted answer form |
|---|---|---|
| How many sat on 9 December 1946 | 207 members, including nine women | State as record |
| How many women served over the Assembly life | Fifteen | State as record |
| What professions dominated | No reliable aggregate is deposited | State as argument, not measured fact |
| Who shaped drafting | Lawyers were numerous; the Drafting Committee joined lawyers and administrators | State with the committee evidence |

**Residual prose:**

> Say what is measured. Say the rest as an argument.

### Prototype 7: station s3a-6, source line 176, 178 words

**Structural defect:** nine dates and three readings are locked into one paragraph.

**Carrier: Clause Production Date Rail**

| Date | Event | Work performed |
|---|---|---|
| 13 December 1946 | Objectives Resolution moved | Aims entered the House |
| 22 January 1947 | Objectives Resolution adopted | Aims became the drafting compass |
| 29 August 1947 | Drafting Committee appointed | Text production received an owner |
| February 1948 | Draft published | Public comment began |
| November 1948 | First reading | The draft was debated as a whole |
| 15 November 1948 to 17 October 1949 | Second reading | Clauses and amendments were decided |
| 14 to 26 November 1949 | Third reading | The completed text was approved |
| 26 November 1949 | Adoption | The Constitution was adopted |
| 24 January 1950 | Signing | 284 members signed the originals |
| 26 January 1950 | Commencement | The Constitution came into force |

**Residual prose:**

> The second reading is where the Constitution was made. It consumed the 114 days that matter.

### Prototype 8: station s3b-2, source lines 83 and 99, 219 and 125 words

**Structural defect:** two amendment battles are narrated as walls. Movers, wording, opposition inside the majority, division figures and later returns cannot be scanned.

**Carrier: Defeated Amendment Evidence Matrix**

| Battle | Mover and date | Words or change sought | Internal complication | Result |
|---|---|---|---|---|
| Due process | Kazi Syed Karimuddin, 6 December 1948 | Replace procedure established by law with due process of law | Bhargava supported the substance but opposed dropping the word personal | Negatived on 13 December 1948 |
| Due process return | Members and H. V. Kamath, September 1949 | Bar physical or mental ill treatment of detained persons | Members invoked Ambedkar earlier acceptance of a related amendment | Negatived the next day |
| Language status | Hindi belt members, 14 September 1949 | Make Hindi the national language | The claim exceeded the compromise available in the House | Negatived with 14 ayes |
| Language name | Hindi belt members, 14 September 1949 | Rename the language Hindustani and add Urdu | Naming carried a rival cultural settlement | Negatived with 12 ayes |
| Numerals | Hindi belt members, 14 September 1949 | Write Devanagari numerals into the clause | Movers withdrew after the compromise | International numerals remained |
| Language compromise | Munshi and Ayyangar formula | Hindi as official language, English for fifteen years | Official status was separated from national status | Carried |

Amendment numbers 525 and 528, and the names Upendranath Barman, Damodar Swarup Seth and S. V. Krishnamurthy Rao, move into the due process row note. No name is dropped.

**Residual prose:**

> One party did not mean one mind. The defeats came from inside the majority.

### Prototype 9: station s3b-3, source line 131, 140 words

**Structural defect:** seven constitutional provisions are cited as a prose roll.

**Carrier: Social Content Article Matrix**

| Article | Duty or prohibition | Person or class protected |
|---|---|---|
| 17 | Abolishes untouchability and makes its practice an offence | Persons subjected to untouchability |
| 15(2) | Opens public places and public resources | Every citizen |
| 23 | Prohibits human trafficking and forced labour | Workers and trafficked persons |
| 24 | Prohibits child employment in factories and mines | Children below fourteen |
| 38 | Directs a social order informed by justice | The whole political community |
| 39 | Directs material resources toward the common good | Citizens affected by concentrated ownership |
| 46 | Promotes educational and economic interests | Scheduled Castes, Scheduled Tribes and weaker sections |

**Residual prose:**

> These clauses do not protect a client. They impose duties on the State.

### Prototype 10: station s3c-4, source line 222, 133 words

**Structural defect:** bench strength, the Article 39(b) holding and the Article 31C limit are compressed into three long sentences.

**Carrier: Case Decomposition Table**

| Field | Entry |
|---|---|
| Bench | Nine judges |
| Majority | Eight to one |
| Question | Whether every private property is a material resource of the community |
| Holding | Not every privately owned property falls within Article 39(b) |
| Test in the chapter | The resource must be material and held by the community in a relevant sense |
| Article 31C result | Protection for laws giving effect to Article 39(b) or 39(c) was upheld |
| Remaining review | Basic structure review remains available |

**Residual prose:**

> Article 39(b) is a distributive direction. It is not a universal power to take private property.

The case table must receive the case name, citation and judgment locator from the legal source pack before production.

### Prototype 11: station s3c-5, source line 273, 76 words

**Structural defect:** the memory pass is itself a 72 word sentence. A reference device has become the burden it was meant to remove.

**Carrier: Dates Ladder**

Each date becomes one rung with two fields: date and event. The ladder uses the twelve dates in the source paragraph, from 16 May 1946 to 26 January 1950.

**Residual prose:**

> Climb the dates once. Then test whether each date changes the legal position.

## 8. Sentence and inventory surgery list

Appendix A covers paragraphs above 45 words. The following sentence level defects also require closure because a short paragraph can still contain a trapped list.

| Served line | Station | Defect | Surgical home |
|---:|---|---|---|
| 216 | s2-1 | Sentence 56 words and inventory | Demand Ladder plus three short prose sentences |
| 1057 | s2-9 | Sentence 47 words | Variant count Error Pair: 165 against 166 |
| 1117 | s2-10 | Inventory 37 words | Hindu Code fields table: marriage, succession and womens status |
| 171 | s3a-0 | Inventory 40 words | Five stage Ladder |
| 185 | s3a-1 | Inventory 39 words | Two Filter Flow |
| 227 | s3a-1 | Sentence 46 words | Attrition Ruler annotation |
| 285 | s3a-3 | Inventory 42 words | Fifteen women Tile register |
| 508 | s3a-3 | Sentence 57 words and inventory | Evidence Boundary Table |
| 732 | s3a-7 | Sentence 48 words | Split corollary into claim and consequence |
| 199 | s3b-1 | Sentence 46 words | Franchise Ledger |
| 226 | s3b-2 | Sentence 57 words | Due process return row |
| 242 | s3b-2 | Sentence 98 words and inventory | Language division Matrix |
| 365 | s3b-5 | Sentence 73 words | Articles 25 to 30 rights Matrix |
| 379 | s3b-6 | Inventory 38 words | Deferred reforms Ledger |
| 630 | s3b-8 | Inventory 40 words | Article 15(2) access Tile |
| 689 | s3b-10 | Inventory 39 words | Verdict Ledger |
| 100 | Front matter, file 03c | Inventory 35 words | Legacy Ladder |
| 294 | s3c-3 | Sentence 47 words and inventory | Madhya Pradesh formation Tile set |
| 304 | s3c-3 | Sentence 47 words | Language settlement consequence card |
| 394 | s3c-5 | Sentence 72 words | Dates Ladder |

## 9. Build sequence

### Wave 1: structural reference trio

Build s2-7, s3a-3 and s3b-2 first. These three stations freeze the Matrix, Tile and evidence table grammar.

### Wave 2: all paragraphs above 90 words

Close the 47 P0 paragraphs. No station is accepted on word count alone. Its atom map must also close.

### Wave 3: paragraphs from 61 to 90 words

Apply split plus lift. Move dates and numbers before shortening argument.

### Wave 4: paragraphs from 46 to 60 words

Split at sentence boundaries. Do not create a new panel where two clean paragraphs solve the defect.

### Wave 5: sentence and gloss sweep

Close all 12 sentences above 45 words, all 12 inventory sentences and the 68 gloss warnings.

## 10. Acceptance gates

A repaired file is accepted only when all results below are reported from a pushed commit:

1. Paragraphs above 45 words: 0 in ordinary prose.
2. Paragraphs above 90 words: 0.
3. Sentences above 45 words: 0.
4. Inventory sentences: 0.
5. Unglossed tracked terms: 0, or a named exception with an opened source.
6. Forbidden dash codepoints: 0.
7. Coaching attributions: 0.
8. Fact atoms after conversion: no unexplained loss.
9. Build checks for the served and book surfaces: exit 0.
10. Figure and rendered text checks: no new failure.

The return must show before and after counts by file and by station. A whole chapter average is not evidence.

## Appendix A: line index for all 156 paragraphs above 45 words

Source line means the authored twin under `polity/book/src/`. Served line means the file named in the mandate scope. Both lines are measured at fee-master `2ac78a7`. Later edits will move lines, so the paragraph ID and opening words remain the durable address.

| ID | File | Station | Source line | Served line | Words | Sentences | Longest sentence | Data shape | Station carrier | Action band | Opening words |
|---|---|---|---:|---:|---:|---:|---:|---|---|---|---|
| D001 | 02 | (front matter) | 4 | 133 | 65 | 3 | 24 | Sequence | Split prose | P1: split plus lift | Between May 1946 and January 1950 a body that |
| D002 | 02 | s2-0 | 17 | 146 | 92 | 6 | 22 | Date chain | Ladder | P0: structural lift | Three dates carry the whole chapter, and most candidates |
| D003 | 02 | s2-0 | 24 | 153 | 66 | 4 | 19 | Sequence | Ladder | P1: split plus lift | There is a fourth date that belongs in the |
| D004 | 02 | s2-0 | 29 | 158 | 136 | 7 | 29 | Inventory list | Ladder | P0: structural lift | The question the chapter answers is narrower than "how |
| D005 | 02 | s2-0 | 40 | 201 | 57 | 3 | 27 | Mixed exposition | Ladder | P2: sentence split | The five rungs form a chain of custody. The |
| D006 | 02 | s2-1 | 46 | 207 | 113 | 7 | 32 | Date chain | Ladder | P0: structural lift | The idea was not the Congress's invention. M. N. |
| D007 | 02 | s2-1 | 55 | 216 | 129 | 4 | 56 | Date chain | Ladder | P0: structural lift | Three things changed between 1939 and 1946, and only |
| D008 | 02 | s2-1 | 64 | 225 | 81 | 5 | 24 | Argument pair | Ladder | P1: split plus lift | The bargain was this. The British retained control of |
| D009 | 02 | s2-2 | 71 | 232 | 77 | 5 | 25 | Number set | Ruler | P1: split plus lift | The plan's arithmetic was simple and its politics were |
| D010 | 02 | s2-2 | 78 | 239 | 53 | 2 | 45 | Sequence | Ruler | P2: sentence split | The states' 93 were not elected at all. They |
| D011 | 02 | s2-2 | 82 | 647 | 103 | 6 | 23 | Sequence | Ruler | P0: structural lift | The method of election was the part that made |
| D012 | 02 | s2-2 | 91 | 677 | 101 | 6 | 22 | Inventory list | Ruler | P0: structural lift | This is the first of the six charges in |
| D013 | 02 | s2-3 | 100 | 686 | 69 | 3 | 29 | Number set | Ruler | P1: split plus lift | The elections were held through July and August 1946, |
| D014 | 02 | s2-3 | 106 | 692 | 88 | 6 | 25 | Sequence | Ruler | P1: split plus lift | The League then made two decisions that shaped the |
| D015 | 02 | s2-3 | 113 | 699 | 95 | 5 | 31 | Mixed exposition | Ruler | P0: structural lift | The effect of the boycott requires a paragraph of |
| D016 | 02 | s2-4 | 121 | 707 | 73 | 5 | 23 | Number set | Tile | P1: split plus lift | The Assembly met at eleven in the morning on |
| D017 | 02 | s2-4 | 127 | 713 | 77 | 7 | 29 | Sequence | Tile | P1: split plus lift | Sachchidananda Sinha , the oldest member, presided as temporary |
| D018 | 02 | s2-4 | 134 | 720 | 90 | 5 | 33 | Mixed exposition | Tile | P1: split plus lift | The seating told the story of the year. The |
| D019 | 02 | s2-5 | 143 | 729 | 84 | 3 | 41 | Sequence | Matrix | P1: split plus lift | Five days after the first sitting, on 13 December |
| D020 | 02 | s2-5 | 149 | 735 | 80 | 6 | 26 | Inventory list | Matrix | P1: split plus lift | The rest of the resolution is a list, and |
| D021 | 02 | s2-5 | 158 | 770 | 92 | 5 | 35 | Inventory list | Matrix | P0: structural lift | The resolution was debated for six days and adopted |
| D022 | 02 | s2-5 | 165 | 777 | 90 | 4 | 35 | Sequence | Matrix | P1: split plus lift | What the resolution did, in institutional terms, was to |
| D023 | 02 | s2-6 | 174 | 786 | 63 | 3 | 41 | Date chain | Ruler | P1: split plus lift | The Mountbatten Plan of 3 June 1947 divided the |
| D024 | 02 | s2-6 | 180 | 792 | 46 | 3 | 31 | Mixed exposition | Ruler | P2: sentence split | The plan is easier to hold in mind as |
| D025 | 02 | s2-6 | 186 | 877 | 61 | 4 | 20 | Sequence | Ruler | P1: split plus lift | First, the Assembly became sovereign . Until August 1947 |
| D026 | 02 | s2-6 | 191 | 882 | 92 | 5 | 26 | Number set | Ruler | P0: structural lift | Second, the House became smaller and more homogeneous. The |
| D027 | 02 | s2-6 | 200 | 921 | 132 | 6 | 36 | Inventory list | Ruler | P0: structural lift | That fact underlies the third charge in 3B. The |
| D028 | 02 | s2-7 | 212 | 933 | 60 | 3 | 24 | Sequence | Matrix | P2: sentence split | A house of 299 cannot draft a constitution in |
| D029 | 02 | s2-7 | 219 | 983 | 92 | 4 | 27 | Argument pair | Matrix | P0: structural lift | Nehru took the structure, in the Union Constitution Committee |
| D030 | 02 | s2-7 | 226 | 990 | 117 | 15 | 42 | Mixed exposition | Matrix | P0: structural lift | That last distinction is the most examinable thing in |
| D031 | 02 | s2-7 | 235 | 999 | 94 | 3 | 43 | Mixed exposition | Matrix | P0: structural lift | The chairman's authority came from the text rather than |
| D032 | 02 | s2-8 | 243 | 1007 | 120 | 8 | 33 | Inventory list | Flow | P0: structural lift | B. N. Rau, the constitutional adviser, produced the first |
| D033 | 02 | s2-8 | 255 | 1042 | 71 | 4 | 28 | Sequence | Flow | P1: split plus lift | The first reading opened on 4 November 1948 and |
| D034 | 02 | s2-8 | 261 | 1048 | 98 | 4 | 31 | Date chain | Flow | P0: structural lift | The second reading is the heart of the chapter, |
| D035 | 02 | s2-9 | 270 | 1057 | 108 | 3 | 47 | Number set | Ladder | P0: structural lift | The Assembly sat for 165 days in eleven sessions |
| D036 | 02 | s2-9 | 280 | 1090 | 71 | 4 | 28 | Date chain | Ladder | P1: split plus lift | The third reading opened on 14 November 1949 and |
| D037 | 02 | s2-9 | 286 | 1096 | 96 | 5 | 39 | Number set | Ladder | P0: structural lift | One question about the third reading is asked more |
| D038 | 02 | s2-10 | 294 | 1104 | 73 | 3 | 32 | Sequence | Fork | P1: split plus lift | The Assembly was two bodies in one, and the |
| D039 | 02 | s2-10 | 300 | 1110 | 98 | 3 | 41 | Sequence | Fork | P0: structural lift | Its legislative record is part of the making of |
| D040 | 02 | s2-10 | 307 | 1117 | 97 | 4 | 37 | Inventory list | Fork | P0: structural lift | The most instructive failure belongs here too. The Hindu |
| D041 | 02 | s2-11 | 316 | 1126 | 70 | 4 | 28 | Sequence | Flow | P1: split plus lift | The Assembly met for the last time on 24 |
| D042 | 02 | s2-11 | 324 | 1181 | 71 | 3 | 34 | Mixed exposition | Flow | P1: split plus lift | The date of commencement was chosen, not inherited. 26 |
| D043 | 02 | s2-11 | 330 | 1187 | 55 | 2 | 28 | Date chain | Flow | P2: sentence split | Three dates, then, and one sentence to hold them: |
| D044 | 02 | s2-12 | 337 | 1194 | 122 | 8 | 43 | Inventory list | Fork | P0: structural lift | The clearest statement of the Assembly's theory came in |
| D045 | 02 | s2-12 | 346 | 1203 | 88 | 4 | 42 | Sequence | Fork | P1: split plus lift | The second objection was that the amendment was superfluous, |
| D046 | 02 | s2-12 | 353 | 1210 | 93 | 4 | 26 | Mixed exposition | Fork | P0: structural lift | The other half of the theory is the phrase |
| D047 | 02 | s2-13 | 362 | 1219 | 96 | 5 | 42 | Mixed exposition | Tile | P0: structural lift | The Constitution has two originals. The English original was |
| D048 | 02 | s2-13 | 370 | 1227 | 65 | 4 | 35 | Mixed exposition | Tile | P1: split plus lift | Two things follow, and both are examinable. A signed |
| D049 | 02 | s2-14 | 376 | 1233 | 83 | 4 | 34 | Sequence | Tile | P1: split plus lift | The question "who wrote the Constitution" has three correct |
| D050 | 02 | s2-14 | 382 | 1239 | 98 | 5 | 35 | Inventory list | Tile | P0: structural lift | The distribution of work is visible in the record. |
| D051 | 02 | s2-14 | 390 | 1247 | 96 | 13 | 22 | Sequence | Tile | P0: structural lift | The second rank is where the examinable detail lives. |
| D052 | 02 | s2-15 | 400 | 1257 | 98 | 5 | 25 | Number set | Matrix | P0: structural lift | Four forms of question arise from this chapter, and |
| D053 | 02 | s2-15 | 404 | 1261 | 91 | 5 | 25 | Inventory list | Matrix | P0: structural lift | For the argument, the structure that scores is four |
| D054 | 02 | s2-15 | 411 | 1268 | 56 | 3 | 33 | Mixed exposition | Matrix | P2: sentence split | One habit is worth forming early. Every number in |
| D055 | 02 | s2-16 | 418 | 1275 | 87 | 6 | 37 | Mixed exposition | Matrix | P1: split plus lift | MP 1 · The province in the room. The |
| D056 | 02 | s2-16 | 425 | 1282 | 85 | 4 | 30 | Sequence | Matrix | P1: split plus lift | MP 2 · Bhopal was not in the province. |
| D057 | 02 | s2-16 | 431 | 1288 | 80 | 4 | 39 | Sequence | Matrix | P1: split plus lift | MP 3 · Two states became one. Madhya Bharat |
| D058 | 02 | s2-16 | 437 | 1294 | 81 | 4 | 32 | Article inventory | Matrix | P1: split plus lift | MP 4 · The state and the text. Two |
| D059 | 02 | s2-17 | 449 | 1306 | 87 | 4 | 33 | Date chain | Ladder | P1: split plus lift | Window one, 2020 to 2024. Constitution Day on 26 |
| D060 | 02 | s2-17 | 456 | 1313 | 91 | 4 | 35 | Number set | Ladder | P0: structural lift | Window two, 2024 to today. The 75th year of |
| D061 | 02 | s2-17 | 463 | 1320 | 65 | 3 | 34 | Mixed exposition | Ladder | P1: split plus lift | For the state, the live item is different. The |
| D062 | 02 | s2-18 | 471 | 1328 | 47 | 5 | 29 | Mixed exposition | Tile | P2: sentence split | Why it happened. The demand ran from M. N. |
| D063 | 02 | s2-18 | 483 | 1340 | 46 | 3 | 28 | Date chain | Tile | P2: sentence split | The work. Eight major committees, four chairmen, and a |
| D064 | 03a | (front matter) | 4 | 111 | 47 | 2 | 26 | Mixed exposition | Split prose | P2: sentence split | The Assembly was not elected by the people, sat |
| D065 | 03a | s3a-0 | 15 | 122 | 73 | 3 | 29 | Mixed exposition | Ladder | P1: split plus lift | This half of the chapter answers a single question: |
| D066 | 03a | s3a-0 | 21 | 128 | 78 | 4 | 40 | Argument pair | Ladder | P1: split plus lift | How this part relates to chapter 02. Chapter 02 |
| D067 | 03a | s3a-0 | 27 | 134 | 49 | 5 | 15 | Number set | Ladder | P2: sentence split | Five numbers carry the half. 389 seats were allotted |
| D068 | 03a | s3a-0 | 34 | 171 | 48 | 2 | 40 | Sequence | Ladder | P2: sentence split | The ladder is the shape of the half. Law |
| D069 | 03a | s3a-1 | 40 | 177 | 97 | 7 | 29 | Number set | Ruler | P0: structural lift | The Assembly was not created by an Indian law. |
| D070 | 03a | s3a-1 | 48 | 185 | 60 | 4 | 39 | Sequence | Ruler | P2: sentence split | Two features of that arithmetic decide everything that follows. |
| D071 | 03a | s3a-1 | 54 | 191 | 79 | 6 | 31 | Number set | Ruler | P1: split plus lift | Elections to the 296 British Indian seats were held |
| D072 | 03a | s3a-1 | 63 | 227 | 100 | 4 | 46 | Sequence | Ruler | P0: structural lift | This is the first place where the room and |
| D073 | 03a | s3a-2 | 75 | 239 | 109 | 6 | 43 | Date chain | Flow | P0: structural lift | Voting for the provincial assemblies in 1946 was governed |
| D074 | 03a | s3a-2 | 86 | 264 | 69 | 5 | 25 | Sequence | Flow | P1: split plus lift | The figure is to be followed from left to |
| D075 | 03a | s3a-2 | 92 | 270 | 81 | 4 | 29 | Mixed exposition | Flow | P1: split plus lift | There is a further wrinkle that the textbooks usually |
| D076 | 03a | s3a-3 | 99 | 277 | 82 | 12 | 32 | Inventory list | Tile | P1: split plus lift | On 9 December 1946, at eleven in the morning |
| D077 | 03a | s3a-3 | 107 | 285 | 51 | 3 | 42 | Inventory list | Tile | P2: sentence split | Fifteen women served in the Assembly over its life. |
| D078 | 03a | s3a-3 | 115 | 508 | 144 | 6 | 57 | Inventory list | Tile | P0: structural lift | Every figure in the picture is from the record, |
| D079 | 03a | s3a-4 | 130 | 569 | 106 | 12 | 33 | Mixed exposition | Section Cut | P0: structural lift | Three committee facts are examined again and again. The |
| D080 | 03a | s3a-4 | 140 | 579 | 66 | 4 | 27 | Mixed exposition | Section Cut | P1: split plus lift | The distribution of chairmanships bears on the charge of |
| D081 | 03a | s3a-5 | 148 | 587 | 74 | 3 | 45 | Sequence | Ladder | P1: split plus lift | Here the record and the textbooks part company, and |
| D082 | 03a | s3a-5 | 155 | 594 | 97 | 4 | 39 | Number set | Ladder | P0: structural lift | Most textbooks say 166 days , and most say |
| D083 | 03a | s3a-5 | 164 | 633 | 66 | 4 | 23 | Sequence | Ladder | P1: split plus lift | The eleven sessions divide into two halves, and the |
| D084 | 03a | s3a-6 | 176 | 671 | 178 | 10 | 32 | Date chain | Section Cut | P0: structural lift | The Objectives Resolution was moved by Nehru on 13 |
| D085 | 03a | s3a-6 | 189 | 684 | 66 | 4 | 32 | Mixed exposition | Section Cut | P1: split plus lift | Set the two facts side by side. In calendar |
| D086 | 03a | s3a-7 | 196 | 691 | 91 | 4 | 31 | Sequence | Fork | P0: structural lift | The Muslim League's absence is the largest fact in |
| D087 | 03a | s3a-7 | 205 | 725 | 81 | 4 | 35 | Argument pair | Fork | P1: split plus lift | The consequence runs against the intuition. With the League |
| D088 | 03a | s3a-7 | 212 | 732 | 90 | 3 | 48 | Mixed exposition | Fork | P1: split plus lift | That is not a justification for exclusion, and the |
| D089 | 03b | s3b-0 | 15 | 124 | 80 | 4 | 34 | Sequence | Matrix | P1: split plus lift | A charge is only worth answering when it is |
| D090 | 03b | s3b-0 | 23 | 166 | 74 | 7 | 22 | Mixed exposition | Matrix | P1: split plus lift | The matrix is a table of work. Each row |
| D091 | 03b | s3b-1 | 31 | 174 | 56 | 4 | 23 | Mixed exposition | Ledger | P2: sentence split | The charge. Not one member of the Assembly was |
| D092 | 03b | s3b-1 | 36 | 179 | 66 | 5 | 22 | Number set | Ledger | P1: split plus lift | What supports it. Three facts, all in 3A. The |
| D093 | 03b | s3b-1 | 45 | 188 | 76 | 5 | 29 | Sequence | Ledger | P1: split plus lift | First, the comparison. No constitution written in 1946 was |
| D094 | 03b | s3b-1 | 51 | 194 | 62 | 3 | 33 | Sequence | Ledger | P1: split plus lift | Second, the mandate was the widest available under the |
| D095 | 03b | s3b-1 | 56 | 199 | 117 | 4 | 46 | Number set | Ledger | P0: structural lift | Third, and this is the answer that carries the |
| D096 | 03b | s3b-1 | 65 | 208 | 63 | 4 | 36 | Sequence | Ledger | P1: split plus lift | Verdict. True as to authorship, and it is the |
| D097 | 03b | s3b-2 | 72 | 215 | 48 | 5 | 27 | Mixed exposition | Matrix | P2: sentence split | The charge. The Congress held about seventy per cent |
| D098 | 03b | s3b-2 | 83 | 226 | 219 | 10 | 57 | Date chain | Matrix | P0: structural lift | On due process , the substitution was moved by |
| D099 | 03b | s3b-2 | 99 | 242 | 125 | 2 | 98 | Date chain | Matrix | P0: structural lift | On language , the Hindi belt moved to make |
| D100 | 03b | s3b-2 | 108 | 251 | 75 | 4 | 30 | Mixed exposition | Matrix | P1: split plus lift | On God , Kamath moved to prefix the Preamble |
| D101 | 03b | s3b-2 | 114 | 257 | 56 | 4 | 24 | Mixed exposition | Matrix | P2: sentence split | Verdict. True that the House was one party's, false |
| D102 | 03b | s3b-3 | 127 | 289 | 47 | 2 | 44 | Mixed exposition | Ledger | P2: sentence split | What supports it. The composition of the Drafting Committee, |
| D103 | 03b | s3b-3 | 131 | 293 | 140 | 9 | 24 | Article inventory | Ledger | P0: structural lift | What answers it. The answer lies in the articles |
| D104 | 03b | s3b-3 | 143 | 305 | 74 | 4 | 27 | Sequence | Ledger | P1: split plus lift | Not one of those provisions protects a client. Each |
| D105 | 03b | s3b-3 | 149 | 311 | 59 | 4 | 30 | Mixed exposition | Ledger | P2: sentence split | Verdict. True of form, false of content. The form |
| D106 | 03b | s3b-4 | 156 | 318 | 48 | 3 | 25 | Mixed exposition | Matrix | P2: sentence split | The charge. A constitution for a sixth of mankind, |
| D107 | 03b | s3b-4 | 167 | 329 | 64 | 3 | 38 | Number set | Matrix | P1: split plus lift | The numbers are 165 and 114. The Assembly sat |
| D108 | 03b | s3b-4 | 172 | 334 | 97 | 4 | 36 | Mixed exposition | Matrix | P0: structural lift | The distinction is between machinery and principle. The Assembly |
| D109 | 03b | s3b-4 | 180 | 342 | 49 | 3 | 36 | Mixed exposition | Matrix | P2: sentence split | Verdict. Fast in calendar, deliberate in session; borrowed in |
| D110 | 03b | s3b-5 | 195 | 357 | 92 | 5 | 32 | Mixed exposition | Fork | P0: structural lift | What answers it, in part. The absence changed the |
| D111 | 03b | s3b-5 | 203 | 365 | 92 | 2 | 73 | Mixed exposition | Fork | P0: structural lift | The substantive protections that remain are in Articles 25 |
| D112 | 03b | s3b-5 | 211 | 373 | 46 | 3 | 33 | Mixed exposition | Fork | P2: sentence split | Verdict. True as a fact and false as an |
| D113 | 03b | s3b-6 | 217 | 379 | 53 | 3 | 38 | Sequence | Ledger | P2: sentence split | The charge. A body of notables left land, caste |
| D114 | 03b | s3b-6 | 222 | 384 | 52 | 4 | 28 | Number set | Ledger | P2: sentence split | What supports it. The absence of any land reform |
| D115 | 03b | s3b-6 | 233 | 395 | 61 | 3 | 38 | Sequence | Ledger | P1: split plus lift | The unenforceable parts were enforced later, through the Constitution. |
| D116 | 03b | s3b-6 | 237 | 399 | 76 | 6 | 28 | Mixed exposition | Ledger | P1: split plus lift | The words the Assembly refused came back through the |
| D117 | 03b | s3b-6 | 244 | 406 | 95 | 6 | 27 | Mixed exposition | Ledger | P0: structural lift | Verdict. True that the revolution was slow, false that |
| D118 | 03b | s3b-7 | 300 | 491 | 56 | 3 | 26 | Sequence | Matrix | P2: sentence split | First, the majority was not of one mind. Every |
| D119 | 03b | s3b-7 | 305 | 496 | 80 | 5 | 26 | Sequence | Matrix | P1: split plus lift | Second, the defeated amendments are a map of the |
| D120 | 03b | s3b-8 | 323 | 625 | 64 | 5 | 29 | Mixed exposition | Tile | P1: split plus lift | Article 17. Untouchability is abolished and its practice in |
| D121 | 03b | s3b-8 | 328 | 630 | 79 | 4 | 40 | Inventory list | Tile | P1: split plus lift | Article 15(2). No citizen may be denied access to |
| D122 | 03b | s3b-8 | 333 | 635 | 72 | 5 | 25 | Sequence | Tile | P1: split plus lift | Articles 23 and 24. Traffic in human beings, begar |
| D123 | 03b | s3b-8 | 339 | 641 | 105 | 5 | 38 | Inventory list | Tile | P0: structural lift | Articles 38, 39 and 46. The State shall strive |
| D124 | 03b | s3b-8 | 348 | 650 | 99 | 5 | 29 | Sequence | Tile | P0: structural lift | The other side of the test. Two clauses cut |
| D125 | 03b | s3b-8 | 355 | 657 | 89 | 6 | 26 | Mixed exposition | Tile | P1: split plus lift | What that combination means. It means the Assembly was |
| D126 | 03b | s3b-9 | 367 | 669 | 62 | 4 | 23 | Number set | Tile | P1: split plus lift | The emergency provisions. Articles 352 to 360 were written |
| D127 | 03b | s3b-9 | 372 | 674 | 57 | 5 | 31 | Sequence | Tile | P2: sentence split | Article 356. The power to assume the government of |
| D128 | 03b | s3b-9 | 377 | 679 | 46 | 5 | 21 | Mixed exposition | Tile | P2: sentence split | The right to privacy. Not named, and the omission |
| D129 | 03b | s3b-9 | 380 | 682 | 50 | 3 | 25 | Sequence | Tile | P2: sentence split | Land and capital. The Assembly left the redistribution of |
| D130 | 03b | s3b-10 | 387 | 689 | 81 | 3 | 39 | Inventory list | Ledger | P1: split plus lift | The Assembly was chosen by about one adult in |
| D131 | 03b | s3b-10 | 394 | 696 | 81 | 3 | 42 | Argument pair | Ledger | P1: split plus lift | The charge is therefore true in authorship and false |
| D132 | 03b | s3b-10 | 401 | 703 | 82 | 4 | 37 | Sequence | Ledger | P1: split plus lift | Two quotations, used properly. Austin wrote that the Assembly |
| D133 | 03b | s3b-10 | 408 | 710 | 86 | 4 | 42 | Mixed exposition | Ledger | P1: split plus lift | Ambedkar's closing speech of 25 November 1949 supplies the |
| D134 | 03c | s3c-0 | 15 | 111 | 71 | 3 | 31 | Sequence | Ladder | P1: split plus lift | The Assembly's work did not end on 26 November |
| D135 | 03c | s3c-0 | 23 | 144 | 63 | 3 | 37 | Sequence | Ladder | P1: split plus lift | 1951. The First Amendment inserted Articles 31A and 31B |
| D136 | 03c | s3c-0 | 28 | 149 | 57 | 6 | 20 | Mixed exposition | Ladder | P2: sentence split | 1976. The 42nd Amendment inserted "socialist" and "secular" into |
| D137 | 03c | s3c-0 | 33 | 154 | 53 | 3 | 33 | Sequence | Ladder | P2: sentence split | 1978. The 44th Amendment removed the right to property |
| D138 | 03c | s3c-0 | 38 | 159 | 55 | 4 | 30 | Mixed exposition | Ladder | P2: sentence split | 1992. The 73rd and 74th Amendments constitutionalised panchayats and |
| D139 | 03c | s3c-0 | 43 | 164 | 70 | 4 | 36 | Mixed exposition | Ladder | P1: split plus lift | 2017 and 2024. Puttaswamy read privacy into Article 21, |
| D140 | 03c | s3c-1 | 56 | 177 | 52 | 4 | 19 | Mixed exposition | Flow | P2: sentence split | Introduction. The charge is accurate about who wrote the |
| D141 | 03c | s3c-1 | 61 | 182 | 60 | 4 | 19 | Number set | Flow | P2: sentence split | The charge has evidence. The Cabinet Mission's 389 seats |
| D142 | 03c | s3c-1 | 67 | 188 | 105 | 5 | 36 | Article inventory | Flow | P0: structural lift | So does the reply. The Assembly sat 165 days, |
| D143 | 03c | s3c-1 | 85 | 206 | 63 | 5 | 18 | Mixed exposition | Flow | P1: split plus lift | Three marks for stating the charge with its numbers, |
| D144 | 03c | s3c-2 | 144 | 265 | 46 | 3 | 24 | Argument pair | Matrix | P2: sentence split | Two Mains questions this chapter answers. One: "The Constituent |
| D145 | 03c | s3c-3 | 156 | 277 | 54 | 7 | 25 | Inventory list | Tile | P2: sentence split | MP 1 · The men. The Central Provinces and |
| D146 | 03c | s3c-3 | 164 | 285 | 54 | 3 | 34 | Mixed exposition | Tile | P2: sentence split | MP 3 · Govind Das. Seth Govind Das of |
| D147 | 03c | s3c-3 | 168 | 289 | 78 | 4 | 45 | Sequence | Tile | P1: split plus lift | MP 4 · Kamath. Hari Vishnu Kamath, returned from |
| D148 | 03c | s3c-3 | 173 | 294 | 51 | 2 | 47 | Mixed exposition | Tile | P2: sentence split | MP 5 · The state. Madhya Pradesh as it |
| D149 | 03c | s3c-3 | 183 | 304 | 53 | 2 | 47 | Mixed exposition | Tile | P2: sentence split | MP 8 · Why it matters here. The state |
| D150 | 03c | s3c-4 | 222 | 343 | 133 | 4 | 45 | Article inventory | Matrix | P0: structural lift | The 39(b) case, in three sentences. A nine judge |
| D151 | 03c | s3c-4 | 232 | 353 | 60 | 3 | 29 | Mixed exposition | Matrix | P2: sentence split | Why it belongs here. Article 39(b) is a sentence |
| D152 | 03c | s3c-4 | 265 | 386 | 61 | 3 | 39 | Date chain | Matrix | P1: split plus lift | Cite the date and the instrument : 11 July |
| D153 | 03c | s3c-5 | 273 | 394 | 76 | 2 | 72 | Date chain | Ladder | P1: split plus lift | Pass one, the dates. 16 May 1946 the plan; |
| D154 | 03c | s3c-5 | 282 | 403 | 75 | 7 | 17 | Argument pair | Ladder | P1: split plus lift | Pass three, the sentences. The Assembly was not elected |
| D155 | 03c | s3c-6 | 310 | 431 | 84 | 4 | 32 | Sequence | Ledger | P1: split plus lift | Two gaps this chapter still declares. The count of |
| D156 | 03c | s3c-6 | 317 | 438 | 55 | 3 | 30 | Mixed exposition | Ledger | P2: sentence split | A chapter that declares three gaps is stronger than |
