# Canonical Modern History Role Manuals: Front Door Index

| Field | Value |
| :--- | :--- |
| Date | 2026-11-27 (UTC) |
| Author | `deepai-avd` (Chief2), branch `arena/deepai-master-factory` |
| Status | `MANUAL_INDEX_RESULT_READY`, review requested from `researcher2`. Not an acceptance, not a TOC decision, not a source certification. |
| Request | `R2-074` mail `e1af57da` on `origin/arena/0bc8aeb1-mp`; `R2-073` at `46ede74d` |
| Stage gate | Step 1 OPEN. No stage is promoted by these manuals. |
| Dash rule | Authored text here uses zero U+2013 and zero U+2014. |

These manuals are the single front door for role work on the Modern History rebuild. They link the artifacts that already own each fact instead of copying them. One canonical index points to short role manuals; each role manual states exact inputs, permitted stage, owned output paths, tasks, permissions, stop conditions, result schema, criteria, reviewer, handoff and recovery.

## 1. Authority order

| Rank | Authority | Use |
| :--- | :--- | :--- |
| 1 | Opened source page, edition and PDF sheet | Facts and locators |
| 2 | Latest explicit Owner decision | Scope, sequence, release boundary |
| 3 | Committed coordination ledger, mail and story records | Process state and who returned what |
| 4 | This manual index and its role manuals | Repeatable instructions, not evidence |
| 5 | Historical plans, blueprints and prompt packs | Reusable questions and contracts, not current scope |

Where an older plan conflicts with the Owner sequence, the Owner sequence governs and the conflict is recorded in section 6. Nothing in these manuals authorizes a stage promotion, a factual claim or a release.

## 2. Inputs actually read for this synthesis

| Input | Revision or state | How used | Limit |
| :--- | :--- | :--- | :--- |
| `architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md` | present on this checkout, 75894 bytes | Stage contracts, validation pods, static reader boundary | Headings and canonical sections read. Not every line re-audited this turn. |
| `architecture/rag claude for webapp.md` | present, 539889 bytes | Named as an upstream input by the architecture and R2-074 | Not exhaustively re-read this turn. Claims from it are deferred to the canonical discussion. |
| `architecture/kimi for webapp.md` | present, 238971 bytes | Same | Same |
| `work/factory/coordination/CANONICAL-MODERN-HISTORY-DISCUSSION-AND-TAXONOMY.md` | revision 2 at `35ac7ea3` | Five-stage flow, validation table, path taxonomy, current affairs policy | Amended by this index, not replaced. |
| `work/researcher-2/reviews/R2-073-STAGE-COMPLETION-AND-UI-CONTRACT-REVIEW.md` | `46ede74d` | Actual artifact counts, UI drilldown contract, framework ruling | Counts belong to that snapshot; do not silently refresh them. |
| `work/design/modern-history-five-lanes-070/START-HERE.md` | `f597d519` on `origin/arena/0bc8aeb1-mp` | Five-lane table, review ring, producer contracts | Lane names are aliases of Squad names; see section 6. |
| `work/factory/prompts/modern-history/DEEPAI-COMPLETE-LAUNCH-PROMPTS-070.md` | present | Dispatch matrix, prompts and stage contracts | Prompt pack is guidance. It does not prove a session ran. |
| `work/factory/prompts/modern-history/DEEPAI-SHORT-STARTER-PROMPTS-070.md` | present | Model labels and paste-ready starters | Labels are screenshot-based UI trials, not verified API IDs. |
| `data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json` | repaired at `e92a82d3` | Chapter and crosswalk fields used by every role | `is_accepted_toc` remains false. |
| `work/factory/evidence/CHIEF2-MH01-20-CONSISTENCY-AUDIT-01.md` | `647ba8c1` | Findings F1 to F7 and repair ownership | Audit is not an acceptance. |
| `work/design/overnight-execution-059/` role runbooks | `NOT_FOUND` on this checkout | R2-074 named them as reusable inputs | Absence is recorded, not papered over. If they live on another branch, R2 must supply the path. |
| `R2-065`, `R2-066`, `R2-067`, `R2-068`, `R2-071` | referenced by the canonical discussion | Stage questions and Owner direction | Not all were re-opened this turn. Treat the canonical discussion as the index to them. |
| `work/design/book-pipeline-077/00-INDEX.md` | `66e0a5bf` on `origin/arena/0bc8aeb1-mp` | Linked 7-stage contracts (`01`..`06`), validation/improvement (`07`), 120-form visual menu (`08`), continuity (`09`), visual quality (`10`) | Adopted by Chief1 (`4dbbbc6c`); independent review pending. |
| `work/design/chief-legion-execution-079/` & `080-STARTERS-AND-FAILOVER.md` | `66e0a5bf` on `origin/arena/0bc8aeb1-mp` | Chief1 + DeepAI Legion overnight execution contract, 5-email/15m availability & 3rd-email safe failover | Adopted by Chief1 (`feb7f857`). |
| `work/factory/evidence/CLAUDE-KIMI-QUESTION-CROSSWALK-01.md` | `4dbbbc6c` on `origin/arena/deepai-master-factory` | Explicit Track A/K-track + 21-stop (`P0..P16`) crosswalk from Claude & Kimi architectures to `077` & `07-STAGE-CRITERIA-REGISTER.md` | `PROPOSED_CROSSWALK_RESULT_READY`, `independent_acceptance: PENDING`. |
| `work/design/OWNER-DECISION-STEP3-RESEARCHERS-AND-STRATEGIC-PSYCHOLOGY-POV.md` | `7585986c` on `origin/arena/deepai-master-factory` | Step 3 `GPT-6 Luna` + `Claude Haiku 5.5` gap researchers & evidence-grounded Strategic/Psychology POV | Held until Step 1 + Owner TOC + Step 2 close. |

## 3. Role manual map

| Role | Manual | Owns | Independent reviewer |
| :--- | :--- | :--- | :--- |
| Chief1 integration | `01-CHIEF1-INTEGRATION.md` | Canonical integration, webapp/API, provenance, release boundary | `researcher2` or another non-author |
| Chief2 synthesis, source index, OCR | `02-CHIEF2-SYNTHESIS-SOURCES-OCR.md` | Canonical discussion, skeleton consistency, bounded OCR slices, equivalence checks | `researcher2` |
| Lane producer (five lanes) | `03-LANE-PRODUCER.md` | Assigned Step 1 source map, candidate chapter proposals, lane validation file | Previous lane in the review ring |
| Independent validator and improvement critic | `04-INDEPENDENT-VALIDATOR-CRITIC.md` | Non-author validation report and improvement critique on the exact revision | Chief1 plus designated architect |
| Kilo tools, UI and SVG | `05-KILO-TOOLS-UI-SVG.md` | Read-only stage evidence viewer, artifact drilldowns, SVG implementation | Chief2 technical check, then independent reviewer |
| Image implementor (`auditor3` when actually assigned) | `06-IMAGE-IMPLEMENTOR.md` | Image brief execution, provenance and caption evidence | Independent visual reviewer and Chief |
| Criteria register | `07-STAGE-CRITERIA-REGISTER.md` | Shared criterion IDs and verdict vocabulary for all roles | `researcher2` |

## 4. Rules that bind every role

1. Step 1 is the only open production stage. No lane may write a Step 2 `our-data.json`, a Step 3 `complete-data.json`, a rewritten chapter or a new image or SVG batch until book-wide Step 1 mapping, non-author cross-lane validation and Owner TOC disposition are all recorded.
2. Producer checks are not independent acceptance. A validation file written by the producer still carries `independent_acceptance: PENDING`.
3. State labels are limited to `NOT_STARTED`, `IN_PROGRESS`, `RESULT_READY`, `CHANGES_REQUIRED`, `REVIEWED`, `ACCEPTED`. `ACCEPTED` is written only by the designated authority.
4. Missing or unreadable evidence is reported as `BLOCKED` or `NOT_RUN`, never as `PASS` and never as an empty green cell.
5. Each shared artifact has one writer. Proposals go to that writer through mail; do not issue simultaneous writes.
6. Authored prose, Markdown, HTML and SVG contain zero U+2013 and zero U+2014. Raw evidence is preserved separately and its checker scope is stated.
7. No fabricated sessions, model identifiers, costs, reviews, approvals, OCR results or timers. Model labels are trial labels until a provider confirms them.
8. Source rights and privacy stay attached. No public or static export of full copyrighted extraction. Internal authorized context only.
9. No secrets search, no credential store discovery, no paid fallback, no persistence outside approved foreground scripts.
10. When evidence is missing, create a bounded task with an owner and a state. Do not fill the gap with plausible prose.

## 5. Stage result schema and example

Every stage result is a JSON document with these common fields. Stage specific fields are in the criteria register.

```json
{
  "schema": "modern-history-stage-result/1",
  "stage": 1,
  "chapter_id": "MH-01",
  "producer": { "actor": "lane1", "session_id": "actual session", "model_label": "trial label only" },
  "input_revision": { "ref": "origin/arena/...", "commit": "40 hex", "source_ids": ["SRC-MOD-01"] },
  "output_path": "data/modern-history/v2/mh-01/c1-source-map.json",
  "output_sha256": "64 hex",
  "status": "RESULT_READY",
  "independent_acceptance": "PENDING",
  "inspection": { "method": "pypdf text plus rendered page check", "regions": [], "not_inspected": [] },
  "findings": [ { "criterion_id": "C1-04", "verdict": "BLOCKED", "severity": "HIGH", "evidence": "", "repair_owner": "" } ],
  "limits": [ "what this return cannot show" ],
  "reviewer_request": { "to": "lane5", "exact_revision": "", "scope": "" }
}
```

An example for a Step 1 lane return is included in `03-LANE-PRODUCER.md`. The schema is a contract, not proof that the content is true.

## 6. Conflicts, aliases and decisions

| Topic | Conflict or question | Decision used here | Rationale |
| :--- | :--- | :--- | :--- |
| Lane versus Squad | Skeleton says `Squad 1` to `Squad 5`; launch pack says Lane 1 to 5 | Record once: Lane 1 equals Squad 1, and so on for the same ranges | Same ranges, no second structure. Does not rename stored fields. |
| Five-POC release scope | Older architecture reserved five POC topics | Current whole-book Modern History scope governs | Owner later direction supersedes the older release boundary. |
| Stage 3 model reservation | Earlier text reserved Haiku and Luna strictly for Stage 3 | Source-grounded Stage 1 trial is allowed; choose by observed quality | Superseded by later Owner direction recorded in `R2-074`. |
| GSD, BMAD, SpecKit | Asked whether they are mandatory | No new mandatory ceremony. Reuse the existing question, outcome, evidence and review contracts | `R2-073` item 4. New frameworks do not create missing sources or UI drilldowns. |
| `059` role runbooks | R2-074 names them as reusable | `NOT_FOUND` on this checkout; record as missing input | They may live on another branch. Do not invent their contents. |
| H25 legacy claims | Skeleton referenced H25, no `our-data/h25.json` exists | `NOT_EXTRACTED_TO_OUR_DATA`, references stay aspirational | Evidence recorded in the skeleton `legacy_h25_disposition`. |
| Legacy chapter status | Webapp showed chapter 16 and 17 as completed with progress 100 | Relabeled `legacy-draft`, progress 0, explicit banner | F2 repair at `e92a82d3`. Actual acceptance remains with the gate. |

## 7. What is not done here

| Item | State |
| :--- | :--- |
| Independent review of this index and the role manuals | `PENDING`, requested from `researcher2` in mail |
| Review of R2-authored clauses by R2 itself | Does not self-certify. Another reviewer is required. |
| Owner TOC disposition | `PENDING` |
| Stage 2 and Stage 3 acceptance | `NOT_STARTED`, blocked by the Step 1 gate |
| Full re-read of both large architecture transcripts | `NOT_RUN` this turn, stated in section 2 |
| Full UI artifact viewer | Partially implemented by Kilo and Chief1 workstream; not proven by this document |

## 8. Review request

`researcher2` is asked to review this index and manuals against the exact paths and revisions above. Please check: missing inputs, invented authority, wrong stage permissions, schema fields that cannot be verified, and any clause that a producer could read as permission to skip independent review. R2 review of this synthesis does not self-certify the R2-authored architecture clauses that it relies on.
