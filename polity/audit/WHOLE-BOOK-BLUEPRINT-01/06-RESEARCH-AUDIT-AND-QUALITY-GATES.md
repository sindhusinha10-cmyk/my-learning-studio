# Whole Book Blueprint 01: research, audit and quality gates

## 1. Quality problem to solve

The book has three different kinds of confidence that must not be conflated:

1. **Schema confidence:** a research block has the required fields.
2. **Source confidence:** the claim follows from an opened source.
3. **Teaching confidence:** the page presents the claim with the right scope, example and limit.

A block can pass the first and fail the other two. The improvement programme must raise all three.

## 2. Canonical source hierarchy

Use sources in this order for served claims:

| Rank | Source class | Examples |
|---:|---|---|
| 1 | Constitutional and statutory text | Constitution, Gazette Acts, rules, notifications |
| 2 | Primary institutional record | Constituent Assembly Debates, parliamentary records, commission reports, court judgments |
| 3 | Official examination record | UPSC and MPPSC papers, notices and keys |
| 4 | Official data | Court, Election Commission, Finance Commission, ministry and State publications |
| 5 | Canonical scholarship and standard texts | Granville Austin, Basu, Pandey, Laxmikanth and comparable authorities |
| 6 | Current reputable reporting | Only to locate a primary record or mark a development `to verify` |

No coaching compilation, video channel or unattributed question bank should be named as authority on a served page.

## 3. Research block lifecycle

Every block should be able to move through these states:

```text
drafted -> schema clean -> source registered -> entailment checked -> page built -> page audited -> current
```

A separate state is required for time sensitive material:

```text
current -> review due -> rechecked or superseded
```

### Minimum entailment fields

Retain the existing seven field discipline:

- `SOURCE_ID`
- `LOCATOR`
- `ENTAILS`
- `SOURCE_HASH`
- `VERIFIED_BY`
- `VERIFIED_ON`
- `REVIEW_BY` where the claim is current, judgment dependent or otherwise perishable

## 4. Entailment enrolment plan

Do not enrol 1,500 plus blocks in page order. Enrol by risk. Planner amendment WB-D15 opens E1 with facts already printed: the 105 served `to verify` marks and the four R-38 orphan facts (the Penal Code as submitted in 1837; March 1931; the Karachi ratification of the Gandhi-Irwin Pact; Patel as Congress president in 1931). A wrong printed number is worse than an unchecked block.

### Wave E1: numbers and legal absolutes

- counts, shares, majorities, strengths, vacancies and seats;
- dates of commencement, assent, adoption and appointment;
- sentences containing all, every, no, never, only, first and largest;
- case bench sizes, holdings and citations;
- current office holders.

### Wave E2: mechanisms

- appointment and removal;
- assent and ordinance routes;
- amendment and money bill routes;
- disqualification;
- emergency approvals;
- tribunal appeals;
- fiscal transfers.

### Wave E3: people and events

- named actors on plates;
- movement leaders and results;
- committee chairs and outputs;
- State specific firsts.

### Wave E4: interpretation

- scholar attributions and quotations;
- borrowed feature claims;
- evaluations of success or failure;
- current affairs synthesis.

Each wave should close with a generated report: blocks enrolled, verified, failed, corrected and still unchecked.

## 5. Canonical counters

Planner decision WB-D05 names the counters. `tools/station_words.py` governs station words. `tools/check_render.py` will govern rendered type. `tools/book_status.py` must generate `polity/audit/GENERATED-STATUS-01.md`, committed and never hand edited, with the measured commit printed. It should carry:

- research parts and blocks;
- entailment states;
- chapters, pages and stations;
- figures by slug;
- allowance lines by slug;
- scenes and images;
- questions and models;
- `to verify` items;
- perishables due for review.

Human reports may interpret the output. They should not maintain a second hand count.

## 6. Figure identity reform

The figure allowance ledger should migrate from figure ordinal to a stable identity.

Planner adopted identity, WB-D04:

```text
station + figure slug, with generator call recorded; built ordinal is a report field only
```

Migration requirements:

1. Preserve every current line and reason.
2. Until migration lands, every renumber carries a row diff. The migration report prints old ordinal, station, figure slug, generator call and problem side by side.
3. Prove that deleting or inserting a figure does not repoint another allowance.
4. Keep the cap rule: the ledger may only shrink unless the planner issues a written exception.
5. Treat a stale allowance as a build failure.

## 7. Checker suite

### Existing instruments to retain

- build and stale checks;
- numbering checker;
- unit and denominator checker;
- figure structural checker;
- polity page checker;
- station word counter;
- no dash checker;
- Pack and entailment instruments.

### Instruments to complete

Status at `bfe37cd`: `tools/check_plate_context.py` exists and reports 234 plates, 8 declared and 226 not declared. In R3 it is used in `--strict` for new plates only; the undeclared set is R8 backfill. `tools/check_markers.py`, `tools/check_render.py`, `tools/check_annot.py` and `tools/book_status.py` are R3 items. Exam and facsimile checkers follow their product rounds.

| Tool | Must prove | Deliberate failure sample |
|---|---|---|
| `tools/check_render.py` | Rendered font at 980, plus overlap and frame checks at smaller widths | Label at 10.99 rendered px and overlapping labels |
| `tools/check_plate_context.py` | Entries declare WHAT, WHO, PRODUCED, NUMBER and WHY where required | Plate with names and years only |
| `tools/check_annot.py` | Pins, sources, key coverage, no script twin and image href | Pin missing RESULT and pin absent from key |
| `tools/check_exam_items.py` | Official source, options, key status and live station link | Item with missing key and invented station |
| `tools/check_facsimile.py` | Word budget, typed twin, diagram slot and page structure | Model 20 words over budget with no typed twin |
| `tools/check_markers.py` | No unexpanded `<!--PLATE:-->` marker reaches a built page | One marker left in source |
| Image register consistency | Every file in `REPORT-IMAGES-01.md` has one of the four statuses and a current sha256 | Changed file bytes without a register update |

A checker that has never failed a broken sample is a report generator, not a gate.

## 8. Visual asset register

Planner amendment WB-D06 rejects a second register. The maintained register is the implementor file:

`polity/audit/REPORT-IMAGES-01.md`

At `bfe37cd` it reconciles 76 files as 7 served, 34 retired and 35 unused. When next maintained it gains a fourth status value so the set becomes `served`, `held: <round>, <station>`, `retired`, `deleted`; the sha256 of each file; and the sha256 of the named plate for retired rows where a plate is the reason. No further image work is authorised inside R3.

The register should preserve these fields or their existing equivalents:

- image ID;
- display chapter and station;
- title;
- kind: photograph, generated reconstruction, drawn map or other;
- served file;
- raw or master file;
- dimensions and bytes;
- prompt or archive source;
- rights or licence;
- people and place depicted;
- must show and must not show;
- caption fact;
- alt text;
- source blocks;
- verification state;
- annotation status;
- quarantine status;
- last visual inspection date.

Existing Chapter 01 registration remains supporting detail and must not become a second whole book source of truth. IDs must not be lost when rows are maintained.

## 9. Perishables register

Create one register for claims that can expire:

`polity/work/facts/perishables.csv`

Fields:

- claim ID;
- chapter and station;
- printed claim;
- source;
- as of date;
- review trigger;
- review by date if a date is appropriate;
- owner;
- last checked;
- current state.

Trigger examples:

- appointment, resignation or retirement;
- court judgment or listing outcome;
- election or by election;
- Finance Commission award change;
- vacancy update;
- commission reconstitution;
- amendment or notification.

## 10. Audit types

| Audit | Question |
|---|---|
| Fact audit | Is the claim true and current? |
| Entailment audit | Does the cited source actually support it? |
| Pedagogy audit | Can a first time reader learn and apply it? |
| Visual audit | Does the plate teach without the prose? |
| Exam audit | Does the station produce Prelims elimination and Mains material? |
| MP audit | Is Madhya Pradesh evidence specific and dated? |
| Accessibility audit | Can keyboard, screen reader, print and phone users reach the same facts? |
| Build audit | Can the served book be rebuilt cleanly from source? |
| Regression audit | Did the change move counts, links or allowance lines unexpectedly? |

## 11. Chapter acceptance scorecard

A chapter is ready for planner acceptance only when the report states pass or fail on each line.

| Gate | Requirement |
|---|---|
| Stations | Blueprint station count met or variance explained |
| Research | All assigned blocks have a home or a recorded exclusion |
| Facts | No unmarked unsupported high risk claim |
| Numbers | Denominators and dates present |
| Prose | Station classes and word bands satisfied or excepted |
| Visuals | No SVG below rendered floor without an allowance decision |
| Context | Teaching plates pass the five slot rule |
| Images | Every raster file registered and inspected |
| MP | State station or explicit State treatment present |
| Current | Perishables have as of dates |
| Exam | Retrieval and Mains routes present |
| Build | Clean rebuild and checker exits reported |
| Ledger | Allowance does not rise |
| Audit | Independent verdict against a named commit |

## 12. Risk register

| Risk | Early warning | Control |
|---|---|---|
| Bulk visual conversion deletes facts | Word count falls faster than plate facts rise | Fact placement table for every conversion |
| AI generated scenes invent history | Named faces or readable signs appear | Generation brief and visual audit |
| Question bank imports wrong keys | Ledger grows faster than source registration | Official source gate before solution writing |
| Facsimile becomes decoration | Models look handwritten but exceed budget | Word and time checker plus typed twin |
| Chapter 01 consumes the programme | Repeated local fixes without structural closure | Separate Chapter 01 rebalance round |
| Counts drift again | Reports disagree on stations or blocks | Generated status source |
| Current affairs rot | Office and vacancy pages age silently | Perishables register |
| New layouts multiply | Each chapter asks for a bespoke drawing engine | Existing layout first and Q10 style gate |
| Accessibility is deferred | Facts exist only in SVG or click panels | Static twin in acceptance |

## 13. Researcher queue

The researcher owns source closure, not page design. The queue should be issued as named research items with:

- claim;
- current page location;
- required source class;
- exact decision needed;
- whether the page may print `to verify` meanwhile;
- whether final chapter acceptance is blocked.

Existing Chapter 02 items R-29 and R-32 remain examples of the form. Whole book priority should be generated from unentailed high risk claims and perishables, not from memory.
