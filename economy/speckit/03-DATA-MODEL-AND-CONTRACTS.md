# Volume 4 Economy Data Model and Contracts

## 1. Core entities

| Entity | Key | Canonical file |
|---|---|---|
| Station | `station_id` | `economy/work/STATION-COVERAGE-LEDGER-01.tsv` |
| Subtopic | `subtopic_id` | `economy/research/SUBTOPIC-EXPLANATION-BLUEPRINT-01.tsv` |
| Book | `resource_id` | `economy/research/RESOURCE-MANIFEST-01.tsv` |
| Book chapter | Ledger row | `economy/research/BOOK-TOC-COVERAGE-LEDGER-01.tsv` |
| Research request | `request_id` | `economy/research/RESEARCH-REGISTER-01.tsv` |
| Formula duty | `station_id` | `economy/research/MATHEMATICS-COVERAGE-LEDGER-01.tsv` |
| Claim | `claim_id` | `economy/research/FACT-CHECK-LEDGER-01.tsv` |
| Data value | `number_id` | `economy/research/ECONOMY-NUMBER-LEDGER-01.tsv` |
| Representation | `subtopic_id` | `economy/research/SUBTOPIC-REPRESENTATION-LEDGER-01.tsv` |
| Asset | `asset_id` | `economy/assets/SVG-IMAGE-REQUEST-LEDGER-01.tsv` |
| Current item | `current_id` | `economy/research/CURRENT-EVIDENCE-LEDGER-01.tsv` |
| Question | `question_id` | `economy/research/QUESTION-LEDGER-01.tsv` |
| Mains slot | `answer_slot_id` | `economy/research/MAINS-ANSWER-LEDGER-01.tsv` |
| Scheme | `scheme_id` | `economy/research/SCHEMES-LEDGER-01.tsv` |
| Story | `story_id` | `economy/speckit/USER-STORY-AND-ACCEPTANCE-LEDGER-01.tsv` |
| SpecKit unit | `unit_id` | `economy/speckit/SPECKIT-UNIT-LEDGER-01.tsv` |
| Kilo unit story | `unit_story_id` | `economy/speckit/SPECKIT-UNIT-STORY-LEDGER-01.tsv` |
| Term | `term_id` | `economy/research/TERM-AND-GLOSSARY-LEDGER-01.tsv` |
| Official source | `source_id` | `economy/research/OFFICIAL-SOURCE-INVENTORY-01.tsv` |
| Examination source | `exam_source_id` | `economy/research/EXAMINATION-SOURCE-INVENTORY-01.tsv` |
| Build output | `build_id` | `economy/research/BUILD-PROVENANCE-LEDGER-01.tsv` |

## 2. Contract rules

1. A station ID has the form `E02-S1`.
2. A subtopic ID has the form `E02-S1.1`.
3. A model question ID contains `MOD`.
4. A Tier A slot has the form `EMA-D02-A1`.
5. A Tier B slot has the form `EMA-E02-S1-B`.
6. A research request and result share the RR number and base file name.
7. An asset ID begins with `AST-` and resolves to a station anchor.
8. A current item used by a question must exist in the current evidence ledger.
9. A question used by a Mains slot must exist in the question ledger.
10. A fact verdict used on a page must exist in the fact ledger or station source record.
11. A number ID has the form `NUM-E02-S1-001`, and the station inside the ID must match its station row.
12. A served data value must resolve to a VERIFIED number row through `data-number-id` or `data-number-ids`.
13. A covering element may not contain more visible data values than distinct declared number IDs.
14. `data-number-exempt` covers only the direct text of its element.
15. A computed number must preserve input geography or state an explicit comparison basis.
16. A term ID has a station home, subtopic links, a source page and a Hindi status.
17. A generated reader output must resolve to one build provenance row.
18. A SpecKit unit ID has one unit file, at least one Kilo unit story and one scoped strict command.

## 3. Status contracts

| Object | Completion state |
|---|---|
| Station | Draft, source, prose, figure and human proof fields all pass |
| Subtopic | D1 accepted and representation component built |
| Research request | Result received, ingested and source sampled |
| Formula row | Researched, calculated and practical use verified |
| Fact row | Verdict assigned from an opened source |
| Number row | Period, geography, unit, denominator where required, base, series, release status, source and calculation fields verify |
| Asset | Built, served, hashed and human proof passed |
| Current row | Verified and inside its review window |
| Prelims question | Provenance, key, solution and station link pass |
| Tier B answer | Blueprint complete and question mapped |
| Tier A answer | Genuine ink, diagram, transcript and examiner states pass |
| Story | `DEV_DONE` by Kilo, then `ACCEPTED` by Auditor 2 |
| Term | English definition and source page verify; Hindi status is verified with Devanagari PASS or reasoned not applicable |
| Official source | File deposited, hash verified, release and permitted use recorded |
| Examination source | File deposited or exact missing document recorded; deposited hashes verify |
| Build output | Source commit, command, input hashes, output hash and unit IDs recorded |
| SpecKit unit | Design check and scoped implementation check pass; Auditor 2 then accepts or requires a patch |

## 4. File change contract

Schema changes require an architecture amendment and a harness update in a separate auditable commit. Content rows may be appended through the integration owner. Auditor status fields are changed only by Auditor 2.
