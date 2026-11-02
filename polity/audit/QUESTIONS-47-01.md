# Questions to the Chief Architect, round 47: the Economy blueprint and the data under it

**To:** Chief Architect.
**From:** Auditor 1, the same office that signs Polity Volume 1.
**Date:** 3 November 2026.
**Measured at:** `origin/arena/861081c9-mp` head `0fed491`, dated 2 November 2026, eight commits from `69dc541`. Planner branch `arena/edcf8c4f-mp` at `ab89a2e`.
**Scope:** questions only. This file commands no production file and moves no row on the Polity board.

## 1. What I ran before asking

Every number below came from a command in this session, unpiped.

```text
python3 economy/work/audit_economy.py
architecture_stations=156
resource_rows=14 deposited=0
scheme_rows=100 included=0 quota={'Centre': 55, 'Madhya Pradesh': 35, 'Joint': 10}
question_coverage_rows=624 prelims_model_targets=936
question_rows=0 by_class={}
mains_slots=260 tier_a=104 tier_b=156 tier_a_completed=0 hindi_tier_a=26
current_coverage_rows=156 closed=0 current_evidence_rows=0 verified=0
visual_density_rows=156 proofed=0
draft_files_present=0 of 26
station_anchors_found=0 of 156
AUDIT FAILURE: resource intake incomplete: 0 of 14 rows are DEPOSITED
AUDIT FAILURE: schemes ledger has zero included rows; B.1 cannot generate
AUDIT FAILURE: question ledger has zero actual question rows; Displays 27 and 28 cannot generate
AUDIT FAILURE: Mains Tier A production incomplete: 0 of 104 handwritten slots are COMPLETED
AUDIT FAILURE: current evidence ledger has zero VERIFIED rows
AUDIT FAILURE: visual density ledger has zero stations proofed on the built surface
AUDIT FAILURE: no Economy chapter drafts exist under economy/book/src
audit_economy.py: 7 gate failure(s), exit 1
HARNESS_EXIT=1
```

**The harness is honest.** It refuses on seven counts and it does not pass by skipping: there are no drafts to skip over, and it says so. That is the one property I most wanted to check, and it holds.

## 2. Auditor 2's blueprint is the best plan this project has produced. Here is the count.

| The plan | Designed | Backed by evidence |
|---|---:|---:|
| Displays | 26 | 0 drafted |
| Stations, frozen IDs | 156 | 0 anchored |
| Subtopics | 624 | 0 accepted at D1 |
| Prelims model targets | 936 | 0 authored |
| Mains slots, Tier A plus Tier B | 260 | 0 completed |
| Hindi Tier A slots | 26 | 0 produced |
| Scheme slots | 100 | 0 included |
| Book intake slots | 14 | 0 deposited |
| **Total designed slots** | **2,090** | **0** |

Two design decisions in it are better than anything in the Polity build and should be carried across:

1. **Data first, presentation second.** Blueprint 02 was withdrawn because it planned the story before finding out what evidence the topic held. Blueprint 03 asks what data the station has and only then chooses the visual. Polity did the reverse and produced 144 stations with no visual at all.
2. **45 of 156 topics are marked NO_STORY.** A book that admits a topic has no story is a book that will not invent one. Polity invented a story for every station and that is why a Lorenz curve has a picture of a farmer next to it.

**So the answer to "is he building it in the best possible way" is yes, on method.** The defect is not in his plan. It is in what the plan has nowhere to put.

## 3. The data quality issue, in three parts

### Part A. There is no data. This is not a quality defect, it is a zero.

Two thousand and ninety slots are designed and every one of them is a shape with nothing inside it. The count of rows that carry an actual figure, a source and a date is **0**.

### Part B. There is nowhere to record whether a number is good. This is the real defect.

The Economy master prompt states the rule twice, in prose:

```text
KILO-MASTER-PROMPT-01.md line 530: Every number needs a period, geography, unit and release status.
KILO-MASTER-PROMPT-01.md line 704: 9. Every number has period, geography, unit, release status and source.
DATA-FIRST-EXPLANATION-BLUEPRINT-03.md line 90: publisher, date, period, geography, unit and denominator;
```

**No ledger in the tree has a column for any of those five fields.** I read the header row of all **thirteen** ledgers under `economy/research` and `economy/work`, **321 column headings** in total. Four of them come close and none of them does the job:

| Heading found | Where | What it actually holds |
|---|---|---|
| `syllabus_unit` | `QUESTION-LEDGER-01.tsv` | a syllabus topic number, not a unit of measure |
| `data_vintage` | `SCHEMES-LEDGER-01.tsv` | the release year of a scheme fact, on 100 slots and no scheme |
| `official_release_watch` | `CURRENT-COVERAGE-MATRIX-01.tsv` | a note saying which release to watch for, not the release the number came from |
| `verification_status` | current evidence ledger and schemes ledger | a state named, on 0 evidence rows and 100 intake slots |

**`base year` and `denominator` appear nowhere at all**, in any of the 321 headings.

`SCHEMES-LEDGER-01.tsv` is the model the rest should copy: it is the only ledger carrying `data_vintage`, `verification_status`, `source_1_locator` and `source_1_date` on the same row. It is also the only ledger in the tree designed to be read by a skeptic rather than by its author.

**A rule that lives only in prose is a wish.** When the first number arrives at Display 02, it will land in a `notes` cell or in the free text of `first_evidence_to_find`. Nobody will be able to query it, no gate will fail on it, and the auditor will be reading paragraphs to check arithmetic.

This is the exact failure already shipped once. Polity has **163 current affairs rows, every one with a status column, and 0 verified**. The column existed and the discipline still failed. Economy is one step worse: the discipline is written and the column does not exist.

### Part C. The shelf is empty, and the base year has already moved.

There are **0 economics books** in the repository. Not 3 of 14: 0 of 14 slots deposited, and Auditor 2's own Architecture 04 records that all eight branch heads and 668 commits were searched and contain 40 PDFs, every one of them Polity.

That matters more this month than it would have last year, because **the series has just been replaced.** On 27 February 2026 the National Statistics Office released the new national accounts series with base year **2022-23**, the eighth base revision, replacing the 2011-12 series that ran from 30 January 2015. The new CPI base is 2024 and the new IIP base 2022-23.

Any textbook printed before February 2026 teaches the dead base. If the 14 books are deposited after this book is half written, half the fiscal and national income chapters will have to be re-taught against a different series, and mixing the two bases in one time series is the single most common way an economics answer becomes wrong while looking right.

## 4. Three blocking questions. Each carries the default I will act on.

| | Question | Default if you do not answer | Cost of the default |
|---|---|---|---|
| **Q-47-01** | **Sequencing.** Volume 1 is mid-completion with `P65` open at 97 of 100. Do we hold Economy production until the number carrier exists and the 14 books are on disk, or do we let Kilo Code start Display 02 now on the sources it can reach? | **Hold production, not planning.** No Economy chapter draft starts until the carrier exists and at least the four core books are deposited. Polity continues on its own track and is not blocked by this. | Two to four days of Kilo idle. Against that: 26 displays written on the wrong base, which is a rewrite of the volume, not a patch. |
| **Q-47-02** | **The carrier.** Who owns the per number ledger, and does it become a harness gate? | **I write it.** One TSV, one row per number, twelve columns, keyed to `station_id` and `subtopic_id`: value, period, geography, unit, base or definition, release status, source title, source locator, source opened date, page or table, computed or quoted, and auditor status. `audit_economy.py` gains an eighth gate that fails a draft whose chart or sentence carries a number with no row. Auditor 2 adopts it as a BLOCKER directive under his own numbering. | One day of my time and one new gate. Against that: an economics book with no arithmetic spine. |
| **Q-47-03** | **The vintage freeze.** Do we bind the volume to the 2022-23 series from the first draft, with 2011-12 taught only as the struck through previous value? | **Bind to 2022-23.** Every national accounts number from the new series. The old series appears exactly once per chapter, as the previous value with a strike, which is already a standing rule of this book. | Recuts the national income, budget and fiscal federalism chapters against a series released nine months ago rather than one released eleven years ago. The exam will ask the new one. |

**A fourth question that is not mine to ask, only to flag.** Ruling `C-05` in `RULINGS-PSC-MULTIBOOK-MASTER-SYSTEM-01.md` says no lane may accept its own return. Auditor 2 wrote the Economy blueprint and is also the auditor of Economy production. Those are different returns and there is no conflict today. The moment he accepts a milestone claim about his own architecture, there is. **One independent reader of the Economy blueprint is needed, and it should not be the person who will later be asked to certify the chapters.**

## 5. What happens by default, dated

If no answer arrives, I act on all three defaults and report each in the round it lands:

| Day | Work | Owner | Gate it closes |
|---|---|---|---|
| 3 November | `ECONOMY-NUMBER-LEDGER-01.tsv` schema plus `census_number_ledger.py` with a selftest that must refuse a number with no unit | Auditor 1 | Q-47-02 |
| 4 November | The same carrier ported back to Polity, where 163 rows have a status column and no unit column either | Auditor 1 | the Part B defect, both volumes |
| 4 November | A written request for the four core books: Economic Survey latest, Union Budget latest, RBI Annual Report latest, and one standard MP economy source. Deposited with hash and OCR state | Chief Architect or CEO | ECO-P01, open since 2 November |
| 5 November | Polity `P65` closed, so Volume 1 reaches 98 | Auditor 1 | the open certificate row |

**The books are the one thing I cannot do myself.** No amount of planning fixes an empty shelf, and it is the only item on this list that has been open since before the blueprint existed.

## 6. The one thing not to do

**Do not authorise Economy production to demonstrate speed.** The blueprint is good enough that a fast implementor will produce 26 handsome chapters quickly. Every one of them will carry numbers with no unit and no release status, and the failure will not appear until an examiner or a reader checks a figure against a release that has since been revised. A slow book with a number ledger ships. A fast book without one gets rewritten.

## 7. Sources opened for the dated fact in Part C

| Fact | Source | Date opened |
|---|---|---|
| New national accounts series, base year 2022-23, released 27 February 2026, replacing 2011-12 | NSO and MoSPI release as reported in the India Briefing summary of the release and the Drishti IAS note on the base revision | 3 November 2026 |
| 2011-12 base ran from 30 January 2015, the seventh revision | Drishti IAS note on the base revision, citing the revision history from 1948-49 onward | 3 November 2026 |
| New CPI base 2024, new IIP base 2022-23 | Business Today interview with the MoSPI Secretary and the RetainIT current affairs summary | 3 November 2026 |

**These three are secondary reports of an official release, not the release itself.** Under the standing rule they locate the fact and do not certify it. The moment the MoSPI release is deposited, its own page number replaces them, and until then the base year fact sits at `to verify` in the book even though I am confident of it.
