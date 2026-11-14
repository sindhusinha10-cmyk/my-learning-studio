# 06. Templates and schemas

## 1. Template rule

Templates carry structure.

They do not carry subject facts.

Every subject fills the same fields.

The subject adapter supplies its own evidence types.

## 2. Book charter

| Field | Required entry |
|---|---|
| `book_id` | Stable short id |
| `book_title` | Public title |
| `exams` | UPSC, MPPSC or both |
| `papers` | Paper and section coverage |
| `languages` | English, Hindi or both |
| `subject_planner` | Accountable planner role |
| `subject_auditor` | Accountable auditor role |
| `production_branch` | Assigned implementor branch |
| `source_lock` | Commit for every input branch |
| `completion_claim` | Exact public claim allowed |

## 3. Shelf manifest

Use the Polity fields as the common base.

Add subject specific edition fields in the adapter.

Required identity proof is a title page.

Required duplicate proof is a SHA 256 hash.

Required text status is born digital, OCR, partial OCR or image only.

## 4. Chapter blueprint

| Field | Required entry |
|---|---|
| `display_chapter` | Public chapter number |
| `chapter_title` | Public title |
| `source_files` | Production file names |
| `syllabus_rows` | UPSC and MPPSC phrases served |
| `station_map` | Station id and learning job |
| `source_blocks` | Research rows assigned |
| `current_rows` | Current ledger rows assigned |
| `visual_rows` | Plate and image rows assigned |
| `link_rows` | Older and cross subject rows |
| `exam_rows` | Prelims and Mains rows |
| `blocked_rows` | Missing source or ruling |

## 5. Research block

Every post 2020 block needs date discipline.

Required fields are `STATUS`, `AS_OF` and `REVIEW_BY`.

Statutes also need `COMMENCED`.

Judgments also need `LATER_STATUS`.

Bills also need `STAGE`.

People in office need a short review cycle.

Every block needs one primary home.

## 6. Current event registry

| Field | Required entry |
|---|---|
| `event_id` | Shared stable id |
| `event_date` | Date or period |
| `status` | Controlled status word |
| `primary_subject` | First subject home |
| `routed_subjects` | Other affected books |
| `older_context` | Predecessor rule or event |
| `source_opened` | Primary source |
| `review_by` | Expiry date |
| `Madhya Pradesh_angle` | State consequence or explicit none |

## 7. Representation map

| Field | Required entry |
|---|---|
| `fact_id` | Stable station fact id |
| `old_location` | File and station |
| `fact` | Short factual statement |
| `source` | Opened source and locator |
| `destination` | Visual, table, prose, link or gap |
| `figure_slug` | Station plus figure identity |
| `generator_call` | Tool call or manual source |
| `words_before` | Station count before |
| `words_after` | Station count after |
| `audit_status` | Pending, accepted or returned |

## 8. Exam ledgers

### Prelims

Every item needs service, year, paper and question number.

Every item needs all options.

Every item needs an opened official key.

Every wrong option needs one deciding sentence.

### Mains

Every question needs source status.

Practice and previous year labels must differ.

Every model needs marks, word band and diagram count.

Every Hindi model needs a language review row.

## 9. Checker family

| Checker duty | Common failure caught |
|---|---|
| Station checker | Teaching unit above its split threshold |
| Figure checker | Text below rendered floor |
| Representation checker | Fact removed without destination |
| Current checker | Expired, unplaced or wrong status row |
| Link checker | Broken or one way required target |
| Source checker | Claim without an opened locator |
| Exam checker | PYQ or key status invented |
| Font checker | Missing font or unreplaced asset token |
| Facsimile checker | Word band or diagram count failure |
| Status generator | Completion claim not reproducible |

Every checker needs one broken fixture.

A checker without a failing fixture is not proved.

## 10. Release report

The release report must be generated.

It must state the measured commit.

It must state chapters, stations and figures.

It must state current rows by status.

It must state blocked rows by severity.

It must state the public claim allowed.

It must not blend counts from different tools.
