# 14. One prompt master handover system

## 1. Short answer

Yes. We can hand over the whole book in one prompt.

The safe form is one assignment, not one giant unchecked commit.

The implementor receives one master prompt.

That prompt locks every blueprint and audit file by branch and commit.

The implementor then works through internal checkpoints.

No fresh prompt is needed between ordinary checkpoints.

The auditor reviews checkpoint bundles.

Hard stops remain only where a source or ruling is missing.

This gives one handover and still prevents false completion.

## 2. Why separate prompts were used

Separate prompts were a control method.

They were not a technical necessity.

They appeared because several inputs were not settled at the same time.

| Risk | Why staging was used | Control inside the master prompt |
|---|---|---|
| Planner and fee held different halves | Fonts and rules sat on planner, tools sat on fee. | Source lock names the exact transfer files and commits. |
| R3 was not formally accepted | Later work could build on an unclosed base. | CP0 records the R3 verdict as an unlock item. |
| Handwritten design was unproved | Mass models could multiply a broken template. | CP2 proves English and Hindi before model scale. |
| Current affairs move | A long return can go stale while it is built. | Every current row carries status, as of date and review date. |
| Official papers are incomplete | A prompt cannot manufacture official PYQ proof. | R-36 rows stay blocked until papers and keys are opened. |
| Visual method was unproved | A weak plate system could spread across 387 stations. | CP3 pilots the method before chapter batches continue. |
| One giant return is hard to audit | Errors hide and rollback becomes expensive. | Checkpoint commits keep one assignment auditable. |
| Branches have different owners | One branch must not silently overwrite another. | Branch and file ownership are fixed in the source lock. |

The master prompt removes repeated handover delay.

It does not remove dependency order.

A font proof still comes before 12 models.

A visual pilot still comes before whole book conversion.

Official question proof still comes before a PYQ label.

## 3. System design

The system has five layers.

### Layer 1. Source lock

The transmittal names one commit for each branch.

The implementor reads planning only at those commits.

No floating branch tip may change the assignment midway.

A later planner ruling creates a new source lock entry.

### Layer 2. Coverage compiler

The implementor first converts all planning into one execution ledger.

Every requirement receives one stable row.

Duplicate requirements point to one master row.

No requirement may disappear silently.

### Layer 3. Checkpoint engine

The implementor executes CP0 to CP9 in order.

Each checkpoint ends with a commit and a short evidence bundle.

If local gates pass, work continues without a new prompt.

If a hard stop occurs, only the affected rows pause.

Unaffected rows continue.

### Layer 4. Chapter unit of work

Every chapter follows the same twelve step method.

Static facts, current affairs, visuals, links and exam use move together.

The chapter is not rewritten three separate times.

### Layer 5. Final compiler

The final return regenerates status from the ledger and tools.

The book is complete only when P0 and P1 rows close.

Blocked rows produce a limited claim, not a complete claim.

## 4. Source lock

| Input | Branch | Fixed reference |
|---|---|---|
| Repository | All | `sindhusinha10-cmyk/mp` |
| Auditor packet | `arena/861081c9-mp` | Commit named in the transmittal |
| Whole book packet | `arena/861081c9-mp` | `polity/audit/WHOLE-BOOK-BLUEPRINT-01/` |
| Present audit packet | `arena/861081c9-mp` | `polity/audit/HANDWRITTEN-RESOURCE-CURRENT-AFFAIRS-AUDIT-01/` |
| Planner blueprints | `arena/edcf8c4f-mp` | `polity/blueprints/` at the ruling commit |
| Handwritten rule | `arena/edcf8c4f-mp` | `polity/blueprints/chapters/28-handwritten-rule.md` |
| Font decision | `arena/edcf8c4f-mp` | `polity/research/FONT-DECISION-01.md` |
| Tail blueprint | `arena/edcf8c4f-mp` | `polity/blueprints/BLUEPRINT-CH27-28-TAIL.md` |
| Production base | `arena/fee670f7-mp` | `b6328a9ac59c9fbe4a8e01969f550e4a81446180` |
| Production sources | `arena/fee670f7-mp` | `polity/book/src/`, `polity/assets/` and `tools/` |

### Precedence rule

Use this order when sources conflict.

1. Constitution, Gazette, official judgment or official paper.
2. Planner ruling created for this master assignment.
3. Planner blueprint at the locked commit.
4. Auditor packets at the locked commit.
5. Existing fee tools and conventions.
6. Research PACK blocks with opened sources.
7. Shelf books and current affairs finders.

Record every conflict in the execution ledger.

Do not resolve a legal conflict from a finder source.

## 5. Coverage compiler

The first production side artefact is an execution ledger.

Proposed fee path: `polity/work/MASTER-EXECUTION-LEDGER.csv`.

Required columns:

1. `master_id`
2. `source_packet`
3. `source_file`
4. `source_id`
5. `requirement`
6. `display_chapter`
7. `source_file_home`
8. `station_home`
9. `dependency`
10. `primary_source_needed`
11. `primary_source_opened`
12. `checkpoint`
13. `status`
14. `evidence_commit`
15. `checker_output`
16. `auditor_verdict`

Allowed status values:

| Status | Meaning |
|---|---|
| TODO | Not started. |
| IN_PROGRESS | Work has started in the current checkpoint. |
| DONE | Built and locally checked. |
| AUDITED | Auditor accepted the checkpoint bundle. |
| BLOCKED_SOURCE | A primary source is missing. |
| BLOCKED_RULING | A planner decision is missing. |
| BLOCKED_ASSET | A named file has not crossed branches. |
| NOT_APPLICABLE | A written reason proves that the row does not apply. |

The compiler must ingest five requirement sets.

1. File 03 resource and authority rows.
2. File 05 current affairs rows.
3. File 07 chapter gap rows.
4. HW, RS, CA, LC and WB findings.
5. Planner blueprint requirements at the locked commit.

The ledger count becomes the completion denominator.

## 6. Checkpoint engine

| Checkpoint | Work covered | Continue rule |
|---|---|---|
| CP0 | Source lock, baseline counts, execution ledger and conflict list | Continue after ledger counts reconcile. |
| CP1 | Truth repair, manifests and checker instruments | Continue after broken fixtures fail and clean fixtures pass. |
| CP2 | Display Chapter 28 R4 English and Hindi handwritten proofs | Continue after font, word and diagram gates pass. |
| CP3 | Visual pilots in Display Chapters 24 and 12 | Continue after representation maps prove fact transfer. |
| CP4 | Institution and room chapter batch | Continue chapter by chapter inside the same assignment. |
| CP5 | Federal, local, election and administration batch | Continue with dated current sources only. |
| CP6 | Doctrine and rights batch | Continue with ruling chains and older context. |
| CP7 | Historical and founding batch | Preserve separate Chapter 02 plate gates. |
| CP8 | Display Chapter 28 method and starter models | Continue only from the accepted R4 template. |
| CP9 | Display Chapter 27 and whole book measurement | PYQ work waits for R-36 proof. Final claim waits for all gates. |

Checkpoint commits are audit points.

They are not new handovers.

The implementor does not wait for a rewritten prompt after CP0.

The auditor may issue findings against a checkpoint.

The implementor fixes those findings inside the same assignment.

## 7. Chapter unit of work

Apply these twelve steps to every chapter.

1. Read the chapter rows in Files 05, 06, 07 and 08.
2. Inventory every fact in every station.
3. Open the primary source for each new or disputed fact.
4. Choose a representation using File 13.
5. Split every station over 650 words before adding facts.
6. Build the visual explanation with full information.
7. Rewrite prose to solid fact and argument.
8. Place current affairs at the subject home.
9. Add the dated digest link and review date.
10. Add older context and cross subject links.
11. Add or repair the BY HAND drill where a Mains skeleton belongs.
12. Run station, figure, link, source and current checks.

The chapter closes only after screenshots pass.

Phone and print renders are both required.

## 8. Hard stops and continue rules

### Hard stops

Stop the affected row when any condition occurs.

1. A primary source cannot be opened.
2. A PYQ lacks official wording or an official key.
3. A font file in the transfer list is missing.
4. A served page contradicts an opened source.
5. A figure cannot meet the 11 px rendered floor.
6. A station over 650 words has no split decision.
7. A Hindi facsimile has not been read for conjunct shaping.
8. A planner asset differs from the locked commit.

### Continue rules

Continue unaffected rows after a hard stop.

Record the blocked row in the ledger.

Do not fill the gap with plausible prose.

Do not wait for a fresh prompt after an ordinary checker failure.

Fix, rerun and continue inside the checkpoint.

## 9. Handover timing

The master prompt can be issued in locked mode now.

Locked mode allows CP0 ledger and conflict work.

Locked mode does not authorise unsafe served page edits.

Active mode starts when the transmittal names two artefacts.

The first is the planner ruling commit.

The second is the auditor verdict on fee R3.

After active mode starts, no further wave prompt is required.

Architecture AI may expand chapter annexes before active handover.

Those annexes become part of the same source lock.

They do not create a second assignment.

## 10. Master prompt for the implementor

```text
Repository: sindhusinha10-cmyk/mp.
Your branch only: arena/fee670f7-mp.
Planner branch: arena/edcf8c4f-mp.
Auditor branch: arena/861081c9-mp.
Production base: b6328a9ac59c9fbe4a8e01969f550e4a81446180.
Auditor packet commit: named in the transmittal.
Planner ruling commit: named in the transmittal.
Architecture annex files: named in the transmittal.

This is one master assignment for Display Chapters 01 to 28.
Do not wait for separate wave prompts.
Read polity/audit/WHOLE-BOOK-BLUEPRINT-01/ at the auditor commit.
Read polity/audit/HANDWRITTEN-RESOURCE-CURRENT-AFFAIRS-AUDIT-01/ at the auditor commit.
Read polity/blueprints/ at the planner ruling commit.
Read polity/blueprints/chapters/28-handwritten-rule.md.
Read polity/research/FONT-DECISION-01.md.
Read polity/blueprints/BLUEPRINT-CH27-28-TAIL.md.

Start with CP0.
Build polity/work/MASTER-EXECUTION-LEDGER.csv.
Ingest File 03, File 05 and File 07 from the auditor packet.
Ingest HW, RS, CA, LC and WB findings.
Ingest planner blueprint requirements at the locked commit.
Reconcile duplicate requirements to one master row each.
Return baseline station, figure, font and BY HAND counts.
List every conflict and blocked row before served edits.

Then execute CP1 to CP9 from File 14.
Commit after every checkpoint.
Use message prefix MASTER CP0, MASTER CP1 and so on.
Continue after a checkpoint when its local gates pass.
Pause only rows that hit a hard stop in File 14.
Keep working on unaffected rows.

For every chapter, follow the twelve step unit in File 14.
Inventory facts before cutting prose.
Choose the visual form before rewriting.
Use useful images and SVG plates with full explanation.
Every plate answers WHAT, WHO, output, number and why it matters.
Room and proceeding plates show positions, sequence and output.
Struggle plates show grievance, people, method, turning point and result.
Keep prose to thesis, mechanism, exception, consequence and verdict.
Never delete a fact without a representation map destination.
Never shrink SVG text below 11 rendered px at 980 px width.

Place every current item at its subject home.
Use the chapter current affairs station as a dated digest.
State status, event date, commencement, as of date and review date.
Never call a Bill an Act.
Never call a reference a holding.
Never call a practice question a previous year question.

Prove handwriting before scaling it.
Build one English and one Hindi Kalam facsimile in CP2.
Use selectable text and hand drawn body diagrams.
Build tools/check_fonts.py and tools/check_facsimile.py.
Prove each checker with one broken fixture.
Do not build a model batch before CP2 passes.

Build Display Chapter 28 after the proof passes.
Build Display Chapter 27 only after official papers and keys land.
Keep Display Chapter 02 plate work under its separate audit gate.
Preserve 207 + 73 + 16 + 93 = 389.

At every checkpoint return one evidence bundle.
Include branch, commit, files and findings closed.
Include commands and exit codes.
Include before and after station counts.
Include figure floor output for touched pages.
Include representation maps for visual work.
Include phone and print screenshots.
Include blocked rows and the source or ruling needed.

Do not claim the whole book complete at an intermediate checkpoint.
Claim completion only after CP9 and the final ledger count.
If P0 or P1 rows remain blocked, state the limited claim plainly.
```
