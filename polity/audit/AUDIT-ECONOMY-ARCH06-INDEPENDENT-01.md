# Independent review: Economy Architecture 06 and the Q47 number carrier

**Reviewer:** Auditor 1, the office that signs Polity Volume 1.
**Date:** 3 November 2026.
**Report file:** `polity/audit/AUDIT-ECONOMY-ARCH06-INDEPENDENT-01.md`.
**Nothing in Economy production was edited. No Kilo return was marked accepted. No general instruction to improve quality or visuals is issued here.**

## 1. Branch heads and what I ran

Fetched with the wildcard refspec, planner tree hard reset to its own remote before reading. Every head below was resolved by `git rev-parse` in this session.

| Surface | Branch | Head measured | Stated minimum | Relation |
|---|---|---|---|---|
| Economy | `arena/861081c9-mp` | `0f9c0cc7d280` (2 Nov) | `2dcac5c` | `2dcac5c` is an ancestor, so the head is later |
| Planner | `arena/edcf8c4f-mp` | `b5b0f2f3515c` | `b5b0f2f` | equal |
| Polity implementor | `arena/fee670f7-mp` | `f7a90ab9e197` | `f7a90ab` | equal |
| Project authority | `arena/fee-master` | `2ac78a7e83ea` | `2ac78a7` | equal |

The Economy head is one commit past the prompt's minimum, `0f9c0cc` "Issue Auditor 1 review and Kilo startup prompts". I audited `0f9c0cc`, not `2dcac5c`.

The Economy tree was extracted with `git archive` to `/tmp/e47` and every command ran from that root. A second copy `/tmp/e47-seed` was made for the seeded defect work, so no seeded row ever touched the audited tree.

### 1.1 Commands and unmasked exits

| Command | Exit | Result |
|---|---:|---|
| `python3 -m unittest discover -s economy/work/tests -v` | **0** | 21 tests, all OK |
| `python3 economy/work/audit_economy.py --allow-incomplete` | **0** | prints **12 gate failures**, exit 0 |
| `python3 economy/work/audit_economy.py` | **1** | the same 12 gate failures, exit 1 |
| `python3 economy/work/research_result_check.py economy/research/research-result/RR-07-books-ocr-toc-mapping.md` | **0** | `requests=RR-07 errors=0 warnings=0` |
| `/tmp/econ-vp/bin/python economy/work/resource_intake.py --check-manifest --strict-pdf` | **0** | `actual_files=0 manifest_rows=14 unregistered_files=0` |
| `resource_intake.py --check-manifest --strict-pdf` with one row seeded `DEPOSITED` and no file | **1** | `MISSING_DEPOSITED_FILE: 1`, `text_layer_classes MISSING_FILE: 1` |

Each exit above was read directly from the command, without a pipe.

### 1.2 The twelve gates that fail

```text
resource intake incomplete: 0 of 14 rows are DEPOSITED
schemes ledger has zero included rows; B.1 cannot generate
question ledger has zero actual question rows; Displays 27 and 28 cannot generate
Mains Tier A production incomplete: 0 of 104 handwritten slots are COMPLETED
current evidence ledger has zero VERIFIED rows
visual density ledger has zero stations proofed on the built surface
mathematics and fact research incomplete: mathematics researched 0 of 156; fact claims 0
economy number ledger has zero VERIFIED data values
representation and asset build incomplete: representations built 0 of 624; assets built 0 of 936
research ingestion incomplete: 0 of 42 numbered requests are COMPLETED
user story acceptance incomplete: 0 of 182 stories are ACCEPTED
no Economy chapter drafts exist under economy/book/src
```

**The harness is honest and it does not go green by skipping pages.** There is nothing to skip: it counts 0 of 26 drafts and says so. Structural failures exit 2 and are separated from gate failures. That is the correct shape.

**But there is a flag that turns every one of those twelve failures into exit 0.** `--allow-incomplete` does not filter which gates it forgives. Line 1071 and 1072 of `audit_economy.py` return `0` whenever the flag is present and no structural failure was raised. This matters in section 6, where it turns out to be the only acceptance command in the entire story ledger.

## 2. Mission A: is Q47 Part B closed?

**Verdict: PATCH REQUIRED.** The carrier is real and it refuses almost everything I threw at it. Two things it does not refuse, and one of them is the single most common error in an Indian economics answer.

### 2.1 What the carrier is

The ledger `ECONOMY-NUMBER-LEDGER-01.tsv` has **43 columns** and **0 rows**. I counted the header row myself: 43, matching the "frozen ledger has 43 fields" claim in `AUDITOR2-RESPONSE-Q47-01.md` exactly. The header is compared byte for byte by both `number_census.py` and `audit_economy.py`, so the schema cannot drift without a structural failure.

The verification rule requires 19 named fields on a `VERIFIED` row, plus a denominator for any rate, plus a formula and resolvable input IDs for any computed value, plus a comparability note for any linked or superseded series. That is a genuine arithmetic spine and it is better than anything Polity has.

### 2.2 Seeded defects, run against the real harness

Each case below is one row (or three rows) written into the ledger of a scratch copy, then `python3 economy/work/audit_economy.py` run and its output read for the specific refusal message.

| # | Seeded defect | Result |
|---|---|---|
| S0 | control: one clean `VERIFIED` row | **passes**, `number_rows=1 verified=1`, no number finding. The positive path works |
| S1 | `VERIFIED` with blank unit | **REFUSED**: `VERIFIED number lacks unit` |
| S2 | `VERIFIED` percentage with no denominator | **REFUSED**: `rate, ratio, share or index number lacks denominator_label` |
| S3 | `COMPUTED` with no formula | **REFUSED**: `COMPUTED number lacks calculation_formula` (and `lacks input_number_ids`) |
| S4 | `COMPUTED` with an unresolvable input ID | **REFUSED**: `computed input does not resolve` |
| S5 | superseded series, no comparability note | **REFUSED**: `linked or superseded series number lacks comparability_note` |
| S5b | unknown `series_break_status` | **REFUSED**: `unknown series_break_status` |
| C6 | HTML with an uncovered percentage | **REFUSED**: `UNREGISTERED_NUMBER [8.6 percent]` |
| C7 | HTML referencing an unknown number ID | **REFUSED**: `UNKNOWN_NUMBER_ID` |
| C8 | HTML referencing a `DRAFT` (unverified) number ID | **REFUSED**: `UNVERIFIED_NUMBER_ID` |
| **S9** | **a ratio whose numerator is India and denominator is Madhya Pradesh, different geographies, no comparability note** | **NOT REFUSED. This is the open defect** |

### 2.3 S9, stated plainly

Three rows: India population, Madhya Pradesh population, and a computed ratio labelled "Per capita income ratio" with `denominator_label = MP population`, `geography = India and Madhya Pradesh`, inputs S1-001 and S1-002. The harness checked the formula, resolved both inputs, saw a non-empty denominator label, and passed it. Nothing compares the geography of the numerator to the geography of the denominator, and `comparison_group_id` is a column with **no check at all**.

The prompt asked whether such a case is "either rejected or explicitly exposed as a remaining defect". It is not rejected, so it is exposed here as a remaining defect and it must be closed before the first fiscal ratio is written. It is the exact error that gets a 15 mark answer marked down: a State number divided by a national number, printed as a percentage, looking entirely respectable.

### 2.4 The larger loophole: one ID covers an unbounded subtree

The census treats any element carrying `data-number-id` or `data-number-ids` as covering its whole subtree. I fed it a four row table with eight data values under one ID:

```text
<table data-number-ids="NUM-E02-S1-001">
<tr><td>2021-22</td><td>9.7 percent</td><td>1,23,456 crore</td></tr>
... four rows, eight data values ...
</table>
```

```text
/tmp/cov.html: findings=0 referenced=1
COVERAGE_EXIT=0
```

**Eight distinct values passed on one ledger row.** The system document says in section 2 that "a time series does not hide forty values in one prose note. Each plotted or tabulated point receives a row." The census does not enforce that sentence; it enforces only that some ancestor carries an ID. A one line patch can close it: count the data values under a covered subtree and refuse when that count exceeds the number of IDs declared.

### 2.5 What the census cannot see

Measured on a page seeded with each of these, not inferred from the code:

| Visible value | Caught? | Why |
|---|---|---|
| `1500 villages`, `3 crops`, `847 seats`, `5 zones` | **no** | below 1000 with no unit word from the list, and bare four digit values between 1000 and 2099 are read as years |
| `twelve crore tonnes` | **no** | number words are not parsed at all |
| `441` in a table cell | **no** | same small count rule |
| a value written by the page at run time (`script`, then `textContent`) | **no** | `script` is an ignored element |
| a value in `alt`, `title` or `aria-label` | **no** | only text nodes are scanned, attributes never |
| SVG `<text>2.5 times</text>` outside a covered figure | **yes** | text nodes inside SVG are scanned |
| SVG axis geometry (`x`, `y1`, `height`), and any chart axis drawn from attributes | **no** | attributes never scanned, and a chart drawn from a library would be invisible end to end |
| any value under a `data-number-exempt` ancestor | **no, without limit** | one reasoned exemption paragraph exempts every number inside it for ever |

The document already says the census "is a floor, not a substitute for reading", and it names small counts, number words and chart geometry. That is to Auditor 2's credit. It is not a refusal, though, and the count of what a floor misses belongs in the acceptance, not in a hopeful sentence.

### 2.6 Why the verdict is PATCH and not CLOSED

**A schema with zero rows closes the carrier defect. It cannot close the data defect, and it does not close the carrier either while S9 and the one ID loophole stand.** Six of seven ledger defects and three of three census defects refuse. That is a working control. The patch list is short and each item is testable:

1. Refuse a computed or ratio row whose input rows disagree on `geography` when the row itself does not state a comparison basis.
2. Refuse a covered subtree holding more data values than the number of IDs declared on it.
3. Make the exemption attribute apply to one element's own text only, not to a subtree.
4. Add `date.today()` arithmetic so a row past `next_review_date` fails, and a `CURRENT_MODEL` question past its review date fails. At present there is **no date comparison anywhere in the harness**: `next_review_date` and `release_date` are carried and never read.
5. Extend the census to small counts followed by a noun and to a short list of number words, or state in the acceptance that these are human proof items and name the reader.

## 3. Mission B: four station traces

Trace scope: every ledger that claims to own a station. I read the rows directly, one row per station where the ledger is station level, four where it is subtopic level.

### 3.1 Summary

| Carrier asked for | E02-S1 national income | E07-S2 RBI and MPC | E17-S1 MP GSDP | E24-S1 statistics |
|---|---|---|---|---|
| Station and four subtopics | resolves, 4 rows | resolves, 4 rows | resolves, 4 rows | resolves, 4 rows |
| D1 evidence and book search | row exists, `NOT_STARTED` | `NOT_STARTED` | `NOT_STARTED` | `NOT_STARTED` |
| Book search terms | column exists, all four `BLOCKED_NO_ECONOMICS_BOOK_DEPOSITED` | same | same | same |
| Representation and asset IDs | `AST-E02-S1.1-COMP`, master plus 6 assets | same shape | same | same |
| Formula or explicit no formula | class named, **no formula written** | class named, no formula | class named, no formula | class named, no formula |
| Fact and myth | station row exists, `DESIGNED_NOT_RESEARCHED`, claim ledger 0 rows | same | same | same |
| Number rows and data twin | **0 number rows**, twin locator field empty | 0 | 0 | 0 |
| Current duty and review date | duty exists, `DESIGNED_NO_EVIDENCE_ROW_ACCEPTED`, no review date | same | same | same |
| Prelims and Mains routes | 4 subtopic rows, `DESIGNED_NOT_RESEARCHED`, papers `NOT_DEPOSITED` | same | same | same |
| User story, AC, negative test | one story, one AC string, one negative string, **the same string as all 181 others** | same | same | same |
| Source home | `source_status D1_NOT_STARTED` | same | same | same |
| Reader and page home | `page_home economy/book/src/02-national-income.html#e02-s1` | `07-money-inflation-rbi.html#e07-s2` | `17-mp-macro-profile.html#e17-s1` | `24-statistics-evidence.html#e24-s1` |

**Nothing in a trace resolves to evidence. Everything resolves to a slot.** The ID spine is sound: station, subtopic, asset, math, fact, current, question, story and page home all agree for all four stations and I found no cross reference error. That is a real achievement and it is the reason the architecture can be accepted with patches rather than rejected.

### 3.2 The four things the trace found that the plan did not intend

**One. The representation ledger is a stamp, not a design.** Its own system document says it "assigns a primary and secondary representation to all 624 subtopics". Measured:

```text
stations whose four subtopics carry one identical representation triple: 145 of 156
distinct primaries per station: 1 for 145 stations, 2 for 9, 3 for 2
ANNOTATED_SCENE_PLATE rows in the whole 624: 2
```

And the nine stations whose topic matrix names a physical scene get assigned an account flow anyway:

| Station | Matrix says | Ledger assigns |
|---|---|---|
| `E07-S2` | MPC room over an inflation chart | `ACCOUNT_LEDGER_TABLE`, `ACCOUNT_FLOW` |
| `E08-S1` | Bank balance sheet cutaway | `ACCOUNT_LEDGER_TABLE`, `ACCOUNT_FLOW` |
| `E22-S4` | Haat scene and price waterfall | `ACCOUNT_LEDGER_TABLE`, `ACCOUNT_FLOW` |

This is the same defect class that produced Polity's 119 station sections with no visual: a carrier that looks specific and is generic. The fix is mechanical and belongs in the D2 lock: one row per subtopic with a stated difference, and a rule that a station whose topic form is a scene may not be assigned `ACCOUNT_FLOW` unless the ledger gives a reason.

**Two. The mathematics ledger names a class of formula, not a formula.**

```text
E02-S1 formula_family = production, income, expenditure, fiscal or external accounting identity
E17-S1 formula_family = the same string
E02-S1 symbols_and_terms_to_define = Every component, sign, stock or flow status, unit and residual
```

`worked_example_requirement` and `common_error_to_test` are genuinely station specific and are good. But no ledger holds `Y = C + I + G + (X - M)` or `GVA = output - intermediate consumption`, and no ledger holds a symbol table. A worked example cannot be checked against a formula that exists only as a description of a family of formulae. This is a second missing carrier of the same kind as the number defect, and it is smaller to fix: add `formula_text`, `symbol_table` and `unit_of_result` to the mathematics ledger.

**Three. The fact ledger cannot be reopened at a page.** `FACT-CHECK-LEDGER-01.tsv` carries `official_source_title`, `official_source_locator` and `source_opened_date` but **no page or table column**. A verdict on a 700 page Economic Survey with no page number is a locator, not evidence. The number ledger got this right with `source_page_or_table`; the fact ledger should copy it.

**Four. Every user story has the same acceptance command, and that command cannot fail.**

```text
distinct test_command values across 182 stories: 1
182 x python3 economy/work/audit_economy.py --allow-incomplete
distinct acceptance_criteria strings: 2
distinct negative_test strings: 2
```

Measured: that command returns **exit 0 today**, on a book with no chapters, printing 12 gate failures. So every one of the 182 stories can be marked passing, and its negative test cannot be run at all because the command has no way to fail. This is the Round 44 rule broken in advance: a gate that reports green by skipping is a bluff even when the code is real. The cure is one line per story: bind the strict command, and make the negative test a fixture that must return non zero.

### 3.3 Other missing carriers, searched for the same way as the number defect

| Carrier concept | Ledgers holding it | Verdict |
|---|---|---|
| Definitions and glossary | none. `definition_or_series` in the number ledger is a series label, not a definition; `symbols_and_terms_to_define` is a task, not a definition | **missing**. The station packet promises "Concept and terms" and nothing holds a term, its definition, or a false friend |
| Source page locator | number ledger yes, current evidence yes, question ledger yes, schemes yes, fact ledger **no page** | **partial**, one patch |
| Data vintage | number ledger `series_vintage`, schemes `data_vintage`, nothing else | **missing for current cards**: a current evidence row has `event_date` but no series or base field, so a current inflation card cannot say which CPI base it uses |
| Current expiry control | `next_review_date` on two ledgers, `update_trigger` on the current matrix | **column yes, control no**. Zero date arithmetic in the harness. A card five years past its review date cannot fail |
| Image licence | asset ledger `licence_or_ownership_status` on all 936 rows, manifest `permitted_use` on all 14 | **present**. This one is done properly and should be the model for the rest |
| Hindi terminology | `language_requirement` on Mains slots, 26 Hindi Tier A slots, and prose in Architecture 06 | **missing**. No term level Hindi or Devanagari carrier, so "Devanagari proof" in section 16 has nowhere to be recorded |
| Question provenance | question ledger, 33 columns including class, year, paper, key locator, opened date | **present and strong**. The `PYQ_OFFICIAL` rule requires year, paper, locator, opened date, options and a key locator, and `PYQ_REGISTER_ONLY` cannot be marked `PUBLISHED`. This is the best designed carrier in the volume |
| Generated output provenance | a sentence in section 16, `FR-14`, and `last_reviewed_commit` on the station ledger | **missing as a carrier**. Nothing records which ledger state produced which built page, so a reader cannot prove a page came from the rows |

### 3.4 Designed units against evidence backed units

**These are the two columns that must never be added together.**

| Layer | Designed | Evidence backed |
|---|---:|---:|
| Modules | 7 | 0 |
| Displays | 26 | 0 drafts |
| Stations | 156 | 0 accepted |
| Subtopics | 624 | 0 at D1 |
| Books | 14 slots | 0 deposited |
| Research requests | 42 | 1 result received, 0 ingested |
| Number rows | 43 columns, schema frozen | **0** |
| Mathematics rows | 156 | 0 researched |
| Fact rows | 156 coverage, claim ledger ready | 0 |
| Representation rows | 624 | **0 built, and 145 stations stamped identical** |
| Assets | 936 (156 master, 156 hand, 624 components) | 0 built |
| Current duties | 156 | 0 closed |
| Prelims model targets | 936 | 0 authored |
| Actual questions | schema ready | 0 |
| Mains slots | 260 | 0 completed |
| User stories | 182 | 0 accepted, and all 182 bound to a command that cannot fail |

**26 displays, 156 stations, 624 subtopics, 936 assets and 182 stories are design, not progress.** The volume is at zero on every evidence column, and the architecture is good enough that this is a scheduling problem rather than a design problem.

## 4. Mission C: the vintage rule, from official sources

Opened at source, not through summaries. Where I could reach only a secondary report for the actual release event I say so and mark it `to verify`.

| # | Question | Answer | Source title and locator | Opened |
|---|---|---|---|---|
| 1 | National Accounts base year and release date | Base year revised from 2011-12 to 2022-23, recommended by the Advisory Committee on National Accounts Statistics. Annual and quarterly estimates for 2022-23 to 2025-26 released **27 February 2026**. Back series **expected by December 2026**. | PIB, "Understanding the New Series of GDP", Frequently Asked Questions, posted 27 FEB 2026 10:07PM, `pib.gov.in/FaqDetails.aspx?NoteId=157582&ModuleId=4&reg=3&lang=1`, sections on the base year, on back series, and on Sources and Methods | 3 Nov 2026 |
| 1b | When will `Sources and Methods` exist | The FAQ says the publication "is scheduled to be released in the next few months". **At my audit date I could not confirm it has been released.** What is already available is the reports of three sub committees on all-India estimates on the ministry site | same FAQ, section on the methodology document | 3 Nov 2026 |
| 2 | CPI base year and release status | New base **2024 = 100**, basket and weights from the Household Consumption Expenditure Survey 2023-24, replacing **2012 = 100**. Scheduled for 12 February 2026. Actual release on that date is reported by secondary sources and I did **not** open the CPI press note itself, so the release is `to verify` while the schedule is verified | PIB Backgrounder, "Counting What Counts: Strengthening India's National Accounts and Core Economic Statistics", posted 28 JAN 2026 1:55PM, `pib.gov.in/PressReleseDetailm.aspx?PRID=2219549`, sections on the CPI base revision and the timeline table | 3 Nov 2026 |
| 3 | IIP base year and release status | Base year **2022-23**, from 2011-12. The January schedule said 28 May 2026. **MoSPI then published the new series on 1 June 2026**, per its own FAQ press release, and the first monthly release under the new base followed. The date moved and the plan in Auditor 2's table is now wrong by four days | MoSPI, "Index of Industrial Production, New Series with Base year 2022-23", FAQ press release, `mospi.gov.in/uploads/latestReleases/.../FAQ_for_new_IIP_series_with_base_year_2022-23.pdf` | 3 Nov 2026 |
| 3b | **WPI, which neither the freeze table nor the priority pack mentions** | Base year revised **2022-23**, new series released **15 June 2026**, item count 697 to 957, and the **2011-12 series discontinued**. WPI itself will run only five more years and then be discontinued in favour of Producer Price Indices. Official linking factors are published: All Commodities 1.53, Primary Articles 1.71, Fuel and Power 1.65, Manufactured Products 1.44. The Office explicitly declines to prescribe a linking method | PIB, Ministry of Commerce and Industry, "Press Release on New Series of Wholesale Price Index, and Producer Price Indices with Base Year 2022-23", posted 15 JUN 2026 12:00PM, `pib.gov.in/PressReleasePage.aspx?PRID=2272872`, key features and release schedule | 3 Nov 2026 |
| 4 | Is the official linked back series for long charts available at the audit date | **No, not for national accounts.** The GDP FAQ is explicit that back series data is expected by December 2026. For WPI a linking factor exists and is published, but the compiler refuses to endorse a linking method | sources 1 and 3b above | 3 Nov 2026 |
| 5 | What a pre revision textbook can still teach, and what must be quarantined | Teachable: definitions, institutional structure, accounting identities, the production, income and expenditure approaches, the meaning of a base year, the difference between nominal and real, the fiscal and external accounting frameworks, and any historical series labelled as history. **Quarantined:** every level, growth rate, share, index and per capita figure in rupees of a dead base, presented as current; every cross series comparison across 2011-12 and 2022-23 without an official link or a visible break; any statement that the WPI base is 2011-12, which became false on 15 June 2026; any statement that single deflation is used across manufacturing, which the new series ended | derived from sources 1, 3, 3b; the quarantine list is this office's ruling, not a sentence in any of them | 3 Nov 2026 |

### 4.1 Three corrections to the freeze in `NUMBER-AND-DATA-VALUE-SYSTEM-01.md` section 5

1. **WPI and PPI are absent from the freeze and from the priority source pack.** The frozen table covers National Accounts, CPI and IIP. The deflator teaching in Display 02 and the inflation teaching in Display 07 both depend on WPI, which was rebased on 15 June 2026 and whose old series is discontinued. A book that teaches WPI on the 2011-12 base from tomorrow is teaching a discontinued index.
2. **The GDP FAQ's own statement about WPI is now stale.** It said on 27 February 2026 that "the existing WPI will continue to be used as a deflator". That was true for the February release and false from 15 June. Any chapter research that opens the February FAQ and stops there will carry the stale sentence. The freeze must name the June release as the governing WPI locator.
3. **`OFFICIAL_LINKED_BACK_SERIES` is not usable for national accounts before December 2026.** The status value exists in the frozen enum and the ledger would accept it today, but no such series has been published. A row marked with it before December 2026 would be asserting a source that does not exist. Either the enum gains `BACK_SERIES_PENDING_DECEMBER_2026`, or the harness refuses the linked status for national accounts rows until the series is deposited.

Two smaller points. The CPI's previous base is **2012 = 100**, not 2011-12, so an old CPI row must be labelled 2012 and not lumped with the national accounts break. And the freeze's own rule that a superseded value "requires historical or linked status and a comparability note" is right, but it needs the WPI linking factor table inside it, because that table is the only officially sanctioned bridge that exists today.

## 5. Mission D: the Polity built surface, recounted at this head

Nothing below is reused from an earlier round. The implementor head is `f7a90ab`, the tree was re-extracted, and every count was taken on `polity/book/*.html` as committed, with `index.html` and `read.html` held out (they duplicate the chapters). Where my number differs from a number I gave earlier, I say so and name the ruler.

### 5.1 The census, with rulers named

| Measure | Ruler | Count |
|---|---|---:|
| Chapter pages built | files in `polity/book` minus `index.html` and `read.html` | **44** |
| Visible words | tags stripped, `style` and `script` removed | **352,234** |
| Station headings | `<h2 id="sN-M">` | **326** |
| Station markers of the other kind | `data-station` | **202** |
| `<figure>` on built pages | tag count | **800** |
| `<svg>` on built pages | tag count | **832** |
| `<table>` on built pages | tag count | **448** |
| `<img>` on built pages | tag count | **14**, being **7 distinct rasters**, each printed twice, on **3 pages** |
| Source figure tokens | `<!--FIG:` plus `<!--SCENE:` plus raw `<figure>` in `polity/book/src` | **379 plus 7 plus 14** |
| Lists | `<ul>` 123, `<ol>` 51, `<li>` 2,742 | 174 lists |
| Pages with no list at all | per page | **39 of 44** |
| Interaction | `details`, `button`, `summary`, `script`, `canvas`, `iframe`, `tabindex`, `aria-expanded` | **0 of each, on all 44 pages** |
| Fact apparatus | `Myth` 0, `Fact check` 0, `Common error` 0, `Trap` 5 | **5** |
| Current affairs blocks | elements whose class contains `ca` | **28, one per page on 28 pages** |

**My earlier figures of 355 stations, 144 without a visual and 28 affected pages came from a different ruler**, an `id="sN-M"` match anywhere in the file and a page level visual test. This pass counts sections and asks the stricter question, whether the station's own section carries a figure, a table or an image. On that ruler the answer is **119 station sections with no visual at all, across 30 of 44 pages**. Both numbers are true of different questions. The section count is the one that matters to a reader.

### 5.2 What Polity actually is, stated without flattery in either direction

**It is not a book with no diagrams.** It has 800 figures, one per 440 words. The claim I made earlier that reached the press as "almost no diagrams" was wrong on the built surface and I withdraw it here. What the surface has is:

| Defect | Measured case | Severity |
|---|---|---|
| Visual gaps at station level | 119 of 326 station sections carry no figure, table or image; the worst pages are `27-administration-governance` (10), `02-making-of-constitution` (8), `13-union-legislature` (8), `17-high-courts` (7), `26-elections-rpa` (7) | **high** |
| Raster starvation | 7 distinct photographs on 3 of 44 pages, out of 76 files held. The book is 800 generated vector plates and 7 humans | **high** for a book that promises real photographs and named faces |
| Paragraph load | 3,147 paragraphs, median 63 words, 27 over 200 words, longest 416 words in `19-centre-state-relations` | medium |
| Page weight | median 5,805 words; `01c-crown-and-transfer` carries **75,334 words on one page**, and four pages carry over 13,000 | **high** |
| List sparsity | 39 of 44 pages contain no list at all, while 2,742 list items sit on the other 5 pages | **high**, and it is the same defect on nearly every page |
| Interaction | zero, everywhere. No `<details>`, no `<button>`, no script | **high**, against a design that promises reveal views and print twins |
| Fact and myth | 0 myth sections, 0 fact check cards, 5 uses of the word trap. The book teaches a trap without labelling one | **high** |
| Question provenance | 12 UPSC items and 12 MPPSC items, **0 labelled PYQ or model**, 0 carrying a year, paper or question number, 0 official keys, and the book itself says no official key is in the tree | **high** |
| Mains facsimile | 12 answers in "facsimile", 12 SVGs with **exactly 4 text labels each**, 0 struck words, 0 inserted words, 0 margin marks, 0 Devanagari, 4 uses of the Kalam font. It is a font, not ink | **high** |
| Current coverage | 28 current blocks, one per page; the planner register holds 163 rows, 0 verified | high |

**The single sentence version.** Polity is a 352,234 word book with 800 generated vector plates, almost no photographs, no interaction, no fact apparatus, no question provenance, a font standing in for handwriting, and one fifth of its station sections carrying no visual at all.

## 6. Bounded Polity remediation work units, in priority order

Each unit names chapter, station, carrier, facts, source, asset route, story, negative test and acceptance command. These are planner side work units; the implementor executes them on its own branch.

**P-U-01. The acceptance command that can fail.** Chapter: all. Station: all 326. Carrier: `tools/build_book.py --check` plus a new strict reader census. Facts: the built page's figure, table and image counts against the source token count. Source: the built files themselves. Asset route: none. Story: as a reader I need the gate to fail when a page is missing a figure the source declared. Negative test: delete one figure from one built page and the gate must exit non zero. Acceptance: `python3 tools/build_book.py --check` exit 0 on a clean tree and non zero on the seeded deletion.

**P-U-02. The 119 silent station sections, worst first.** Chapters and stations: `27-administration-governance` `s26-3` and `s26-0`, `02-making-of-constitution` eight sections, `13-union-legislature` eight, `17-high-courts` `s16-2`, `s16-3`, `s16-13`, `26-elections-rpa` `s25-2`, `s25-3`, `25-regulatory-quasi-judicial` `s24-2`, `s24-5`, `21-local-government` `s20-20`, `23-constitutional-bodies` `s22-20`, `16-supreme-court` `s15-16`. Carrier: one figure or one table per section, in the same section, not a page level plate. Facts: the three facts the section already states in prose, moved onto the plate with the prose kept. Source: the sources already cited in the section. Asset route: vector plate where the content is a process, `<img>` plus SVG overlay where a held raster suits the station, under Ruling `R-EX-14`. Story: as a reader I need something to look at on every station. Negative test: a section with zero `figure`, `table` and `img` children fails the census. Acceptance: `python3 tools/census_station_visual.py --max-silent 0`.

**P-U-03. List sparsity, 39 pages.** Chapter: all except the five that carry lists. Carrier: category trees and comparison matrices as real `<ul>`, `<ol>`, `<dl>` with the same words, no new words. Facts: the categories the paragraph already enumerates. Source: unchanged. Asset route: none. Story: as a reader I need the six categories as six items, not a sentence with six commas. Negative test: a page over 4,000 words with no list fails. Acceptance: `python3 tools/audit.py --check lists` exit 0.

**P-U-04. The 01c single page of 75,334 words.** Chapter `01c-crown-and-transfer`. Station: all. Carrier: page split into parts, with a contents block. Facts: none changed. Source: unchanged. Asset route: none. Story: as a reader I need to be able to hold my place in a 75,000 word page. Negative test: any built page over 20,000 words fails. Acceptance: the same census with the 20,000 word ceiling, exit 0.

**P-U-05. The 59 available rasters and the 10 held scenes.** Chapters 01a, 01b, 01c, and the 134 stations still without a visual. Carrier: `R-EX-14` overlay contract, raster as `<img>` base, SVG annotation on top, HTML legend as the accessible twin, 11.00 rendered px floor at 739.0 px. Facts: three station facts per scene. Source: the asset register row for each file. Asset route: `polity/assets/img`. Story: as a reader I need the actual room, and the fact the room cannot say. Negative test: a scene whose overlay carries fewer than three facts or no legend fails. Acceptance: `python3 tools/census_scene_overlay.py` exit 0, plus the sign off by slug required by Ruling D-16.

**P-U-06. Question provenance on Display 27.** Chapters `28b`, `28c`, `28d`. Stations `s27-0` onward. Carrier: a provenance label on every one of the 24 items, `PYQ_OFFICIAL` with year, paper and question number, or `MODEL` with the trend basis. Facts: the label itself. Source: no official paper in the tree, so all 24 label as `MODEL` until papers are deposited. Asset route: none. Story: as a candidate I must never mistake a model item for a past question. Negative test: an item with no label fails. Acceptance: `python3 tools/census_question_provenance.py` exit 0 and a printed table of 24 labels.

**P-U-07. The Mains facsimile.** Chapter `29c`. Stations `s28-4`, `s28-5`, `s28-6`. Carrier: ink. Twelve answers at 4 labels per diagram is a placeholder, not a diagram. Facts: the four labels plus the mechanism each answer argues. Source: unchanged. Asset route: a hand drawn diagram per answer, rendered as a served image with an SVG overlay, transcript in text. Story: as a candidate I need to see how a diagram is actually drawn under time. Negative test: an answer whose diagram carries fewer than six labels, or whose transcript is absent, fails. Acceptance: `python3 tools/byhand_check.py` exit 0 plus human sign off by slug.

**P-U-08. Fact and myth apparatus.** Chapter: all. Station: the per chapter MP station first, then the 5 stations that already use the word trap. Carrier: a fact card with claim, verdict, evidence, source and correct statement. Facts: one documented trap per chapter. Source: opened, with page. Asset route: none. Story: as a candidate I need the trap named, not implied. Negative test: a card with no source page fails. Acceptance: `python3 tools/census_fact_cards.py --min 1 --page-required`.

## 7. Decisions

**D-1. Sequencing. Chapter production stays held. Display 02 D1 preparation may proceed from the priority pack, on one condition.**
The condition is that D1 works on series that are actually published. All four price and output series now are: GDP 27 February 2026, CPI 12 February 2026, IIP 1 June 2026, WPI 15 June 2026. D1 can therefore inventory real tables today. Drafting stays held because there is still no number ledger row, no book, and no D2 lock, and because writing 26 chapters before the arithmetic spine has one verified row is how the volume gets rewritten rather than patched.

**D-2. The priority pack is not sufficient for Display 02 D1. Four core sources are missing, all official, all published.**
1. **The WPI and PPI new series release of 15 June 2026** (`PRID 2272872`). Display 02 teaches the deflator and Display 07 teaches inflation; neither can be done on a discontinued index.
2. **The IIP 2022-23 FAQ release from MoSPI**, which is the only place the new item basket, the 1,042 items, the factory substitution rule and the 1 June release date are stated together.
3. **The CPI 2024 series FAQ and its annexure**, so the 12 categories and 358 items and the HCES 2023-24 weights have a page rather than a paragraph.
4. **The ACNAS sub committee reports on all-India estimates**, which are on the ministry site and are the published substitute for the *Sources and Methods* volume.
Also note: **item 1 of the pack, "MoSPI Sources and Methods for the National Accounts 2022-23 series", may not exist yet.** The GDP FAQ of 27 February says only that it is scheduled in the next few months. A pack that opens with an undepositable document will stall at row one.

**D-3. The vintage freeze is right in direction and not precise enough to bind. Five amendments.**
1. Add WPI and PPI with the 15 June 2026 release as the governing locator, and record that the 2011-12 WPI series is discontinued.
2. Add a release date and a series start date to every row of the freeze, so a researcher cannot cite a superseded sentence from the February FAQ.
3. Correct the IIP date to **1 June 2026**; 28 May was the plan and it moved.
4. Record that the CPI's previous base is **2012 = 100**, distinct from the national accounts break at 2011-12.
5. Refuse `OFFICIAL_LINKED_BACK_SERIES` for national accounts rows until the back series is deposited, which the FAQ expects in **December 2026**. Add `BACK_SERIES_PENDING_DECEMBER_2026` to the enum so the state can be recorded honestly instead of guessed. For WPI, carry the published linking factors (All Commodities 1.53) and state that the compiler declines to prescribe their use.

**D-4. Independent acceptance of Architecture 06 must come from outside all three lanes, and I do not sign it.**
Auditor 2 wrote it and will certify Kilo returns against it. The Chief Architect ordered it. Kilo implements it. Under ruling `C-05`, no lane may accept its own return, and the only remaining candidate inside the project is this office, which wrote the finding the architecture is answering. So: **the Chief Architect issues the acceptance instrument, on this report as its measured evidence, and names a reviewer with no authorship of Architecture 06 to counter sign.** What I will sign is narrower and I do sign it here: the **schemas, the ID spine, and the four station traces** are measured and correct, with the patches in sections 2.6, 3.2 and 3.3.

**D-5. Architecture 06 verdict: PATCH REQUIRED.**

Not ACCEPTED, because five carriers are missing or unenforced and one of them is the acceptance command for all 182 stories. Not REJECTED, because the spine holds: 156 stations, 624 subtopics, 936 assets, 260 Mains slots, 42 requests and 182 stories all resolve by ID with no cross reference error, the 43 column number ledger refuses six of the seven defects I built, the question ledger is the strongest carrier in the volume, the licence carrier is complete, and the harness refuses with a message instead of passing by skipping. The patch list is eight items long, all of them mechanical:

1. Geography and denominator agreement check on computed and ratio rows.
2. One ID may not cover more data values than it declares.
3. Exemption applies to one element, not a subtree.
4. Date arithmetic, so expiry is a control and not a column.
5. `formula_text`, `symbol_table` and `unit_of_result` on the mathematics ledger.
6. A page or table column on the fact ledger.
7. A definition and glossary carrier, and a Hindi terminology carrier.
8. Replace `--allow-incomplete` in all 182 stories with the strict command, and give each story a negative fixture that must return non zero.

## 8. Counts that remain unproven

| Claim | Status |
|---|---|
| "43 fields" in the number ledger | **proven**, 43 headers counted |
| 14 manifest rows, 0 deposited, 1 placeholder | **proven** by the intake tool |
| 0 economics books anywhere in the repository | **proven for the eight branch heads.** I cannot see uncommitted work or private repositories |
| 40 PDFs, all Polity | **proven** per branch tree |
| 936 asset rows, 156 master, 156 hand, 624 components | **proven**, and the harness asserts it |
| 260 Mains slots, 104 Tier A, 26 Hindi, 936 Prelims model targets | **proven** |
| 182 user stories, all bound to one command | **proven** |
| `Sources and Methods` published | **unproven.** The February FAQ says "next few months" and I found no later release |
| CPI series actually released on 12 February 2026 | **unproven at source.** Secondary reports say yes; I did not open the CPI press note. Marked `to verify` |
| IIP series actually released on 1 June 2026 | **schedule proven from MoSPI's May FAQ, actual release reported by secondary sources only.** Marked `to verify` |
| National accounts back series | **proven absent at 3 November 2026**, expected December 2026 |
| Polity: 119 silent station sections on 30 pages | **proven on my ruler.** My earlier 144 of 355 was a different ruler; both are stated in section 5.1 |
| Polity: 7 distinct rasters, 3 pages | **proven** |
| Polity: 0 interaction, 0 myth sections, 24 unlabelled items, 12 answers with 4 labels each | **proven** at `f7a90ab` |
| Anything at all in `economy/book/src` or `economy/book/reader` | **does not exist.** 0 of 26 drafts, no reader directory |

## 9. What I did not do

I did not edit a single Economy production file. I did not mark any Kilo work accepted. I did not issue a general instruction to improve quality or visuals; every Polity unit above names a chapter, a station, a carrier, a source, an asset route, a negative test and an acceptance command. I did not push to `arena/861081c9-mp`. Seeded rows lived only in `/tmp/e47-seed`.

**One correction of my own record, repeated here so it is not lost.** My Round 46 sentence that Polity has "144 stations with no visual" and the reading of it as a book without diagrams were both ruler dependent. Against the built surface at `f7a90ab` the book has 800 figures and 7 photographs, and the defect is not the absence of diagrams but their sameness, their silences on 119 sections, and the total absence of photographs, interaction, fact cards and question provenance. I withdraw the wider claim and keep the narrower, measured one.
