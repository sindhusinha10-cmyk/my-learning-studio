# Step 2 Source Placement Specification

Status: PROPOSED, PLAN-ONLY. Owner approval is required before any Step 2 implementation code.
Phase: 08-step2-source-placement. Branch: arena/deepai-master-factory.
Planning methods: GSD wave planning plus Speckit Specify, Clarify and Tasks traceability.
Acceptance authority: R2-065 Stage 2 criteria and the existing Owner decision. GSD and Speckit labels do not replace R2-065 verdicts.

## 1. Purpose

Turn an Owner-accepted Step 1 skeleton and completed Step 0 evidence into an exact, lossless, multi-book source placement map. Step 2 must answer one question: for every accepted sub-topic, which exact source passages, tables and figure references support it, and which claims remain missing, conflicting or unresolved.

Step 2 is not a writing stage. It must not produce teacher prose, smooth over source conflicts, repair OCR, or accept its own output. Step 3 remains held until an actual non-author review and the Owner accept an exact Step 2 artifact hash.

## 2. Scope

### In scope

- 2A: accept only an Owner-approved Step 1 skeleton whose is_accepted_toc field is true.
- 2A: resolve each accepted source-map entry to the exact Step 0 run, book.md, pages.json and figures.json evidence.
- 2A: create a lossless, deterministic block and passage ledger with book_id, PDF sheet, source SHA-256 and exact text SHA-256.
- 2B: build our_data.json with multi-book claims, date and name mention indexes, tables and figure references, all traceable to exact source spans.
- 2C: write human-readable chapter placement Markdown whose authoritative bytes remain the JSON blocks.
- 2D: support Lane A free API mapping and Lane B desktop IDE dispatch, both advisory and both unable to write final source text.
- 2E: expose /api/step2/* routes and the active '2 Source placement' tab, with a three-column workspace.
- 2F: require R2-065 producer checks, a non-author validation return, an independent improvement critique and a conflict/omission register before Step 3.
- 2G: tests, security checks, no-dash checks for authored text and a live accepted-skeleton smoke test.

### Out of scope

- Step 3 lesson writing, teacher voice, synthesis, image generation, final textbook prose or pedagogical claims.
- Auto-accepting Step 1, Step 2 or Step 3.
- Auto-promoting GAP, LEGACY_REFERENCE or AI_DRAFT nodes into covered sources.
- Rewriting, paraphrasing, summarizing, sanitizing or translating source text.
- Sending restricted source text to an external model without explicit per-run Owner permission.
- Paid models, paid fallback, quota bypass, credential rotation or model keys in the repository or browser.
- Mutating Step 0 originals, Step 1 packets, runtime job evidence or accepted artifact hashes.
- A new database, authentication redesign, remote hosting or production deployment.
- Any Step 2 code in this planning phase.

## 3. Definitions

- **Accepted skeleton**: an immutable Step 1 skeleton copy with is_accepted_toc equal to true and acceptance_status equal to ACCEPTED_M4, bound by an Owner acceptance record to the exact Step 1 export manifest and skeleton hashes.
- **Source identity**: book_id, Step 0 job_id, source PDF SHA-256, book.md SHA-256, pages.json SHA-256 and figures.json SHA-256 as observed, not inferred.
- **Block**: one exact substring of one book.md page, bounded by blank-line or structural boundaries, with a stable block_id and an exact raw_text_sha256.
- **Passage**: one contiguous exact sequence of blocks mapped to one accepted Step 1 leaf node. A passage is not paraphrased and is never AI text.
- **Placement**: the deterministic assignment of one block to one deepest accepted Step 1 node, with book_id, sheet_start, sheet_end, source SHA-256 and text SHA-256.
- **Claim unit**: an exact block or exact sentence span used as one evidence unit. No semantic claim is invented outside source spans.
- **Mention index**: exact literal occurrences of dates, names, numbers or table labels, stored with character offsets and source block IDs. Indexes do not normalize the source wording.
- **Table block**: an exact contiguous block recognized as table-like by pipe or tab layout. It stays verbatim; cells are not rewritten into new prose.
- **Figure reference**: the exact [FIGURE: figures/page_NNN.png] token and its verified page-render metadata. A Step 0 page render is not evidence of an extracted illustration.
- **Conflict**: two or more exact source readings that disagree on a date, number, name, territory, causal statement or order. The builder records both readings and does not choose a winner.
- **Omission**: any accepted node or selected block with no placement, or any source block that was not placed. Every omission has a typed reason.
- **Lane A**: free API model mapping through free_model_router.py, the encrypted vault and explicit external-source disclosure consent.
- **Lane B**: desktop IDE dispatch through ide_bridge.py and tools/chat_message.py. The server writes a local prompt and only drafts or sends when the user selects that mode.
- **Producer validation**: deterministic checks run by the Step 2 builder. It is not independent acceptance.
- **Non-author validator**: a distinct actual session or person that inspects the exact artifacts and returns PASS, FAIL, BLOCKED, NOT_RUN or PENDING with hashes.
- **Improvement critic**: a second distinct actual session or person that proposes improvements and objections. A critic is not the validator and cannot accept the artifact.

## 4. Inputs and hard gate

### 4.1 Accepted Step 1 handoff

Step 2 must read an accepted handoff directory with four immutable files:

```text
runtime/step1/accepted/<accepted_sha256>/
  skeleton.json
  acceptance.json
  manifest.json          # the original Step 1 export manifest
  toc.json               # the Step 1 TOC evidence used to bind source hashes
```

Required acceptance.json fields:

```json
{
  "schema_version": "step1.acceptance.v1",
  "acceptance_status": "ACCEPTED_M4",
  "is_accepted_toc": true,
  "accepted_by": "Owner",
  "accepted_at": "2026-11-29T00:00:00Z",
  "source_manifest_sha256": "<sha256 of the original Step 1 manifest.json>",
  "source_skeleton_sha256": "<sha256 of the original Step 1 skeleton.json>",
  "accepted_skeleton_sha256": "<sha256 of the accepted skeleton copy>",
  "source_toc_sha256": "<sha256 of the accepted toc.json>",
  "toc_evidence_sha256": "<Step 1 toc evidence hash>"
}
```

The accepted skeleton copy must contain is_accepted_toc true, acceptance_status ACCEPTED_M4 and the same toc_evidence_sha256. The original Step 1 packet is never edited. Acceptance creates a new immutable copy and record.

Step 2 is blocked when any of these are true:

- acceptance.json is absent or not owned by Owner.
- skeleton.is_accepted_toc is not the JSON boolean true.
- acceptance_status is not ACCEPTED_M4.
- the original manifest, original skeleton, accepted copy or toc hash does not match.
- a file is a symlink, outside the allowed accepted directory, or changed after acceptance.
- the accepted TOC contains no COVERED node or contains a GAP that is being passed off as coverage.

Current Step 1 intentionally writes is_accepted_toc false and PENDING_M4_REVIEW. Step 2 must not flip those fields, and no query parameter, environment variable or CLI flag may bypass the gate. If Step 1 has no Owner-only acceptance mechanism, Wave 0 must add that mechanism before Step 2 code starts. It must require an explicit Owner action and must record the exact hashes; an AI or subagent cannot perform it.

### 4.2 Step 0 evidence

For each accepted source_map entry, resolve the exact Step 0 run from the recorded md_rel, not from a newest-job guess. Require:

- book.md, pages.json and figures.json under the resolved run directory.
- book.md source SHA-256 equals pages.json source_sha256 and figures.json source_sha256.
- book.md SHA-256 equals toc.books[].md_sha256 for that book, and pages.json SHA-256 equals toc.books[].pages_sha256.
- every selected sheet exists in pages.json and every page render named by a selected figure token exists in figures.json.
- the run directory is inside the project runtime root and contains no symlink escape.

The source PDF itself is not required for extraction, but its observed source_sha256 is part of provenance. Do not claim the PDF was re-read unless a separate local verification actually opens it.

### 4.3 Rejection codes

Use typed errors, never a generic success with empty data:

| Code | Meaning |
| --- | --- |
| STEP1_GATE_MISSING | no accepted Step 1 handoff |
| STEP1_NOT_ACCEPTED | is_accepted_toc is false or absent |
| STEP1_HASH_MISMATCH | acceptance or skeleton hash mismatch |
| STEP1_MANIFEST_MISMATCH | original manifest does not bind the packet |
| STEP0_JOB_UNRESOLVED | md_rel does not resolve to one exact run |
| STEP0_EVIDENCE_MISSING | required md/pages/figures file is absent |
| STEP0_SOURCE_MISMATCH | source, md or pages hashes disagree |
| FIGURE_LEDGER_MISSING | selected figure token has no verified page render |
| BLOCK_RECONSTRUCTION_FAILED | block sequence does not reproduce normalized page text |
| EXTERNAL_DISCLOSURE_NOT_APPROVED | Lane A source text would leave the machine without consent |
| NON_AUTHOR_PENDING | independent validation is absent |
| STEP3_HELD | Step 3 remains blocked |

## 5. Data contracts

### 5.1 Lossless block ledger

Each source block is represented as:

```json
{
  "block_id": "blk-<24 hex>",
  "source_id": "<book_id>",
  "step0_job_id": "<job_id>",
  "book_title": "<observed title>",
  "edition": "<observed edition or null>",
  "edition_status": "OBSERVED|UNVERIFIED",
  "source_pdf_sha256": "<sha256>",
  "book_md_sha256": "<sha256>",
  "pages_sha256": "<sha256>",
  "pdf_sheet": 12,
  "printed_page": null,
  "order_index": 3,
  "kind": "paragraph|heading|list_item|table_block|figure_ref|caption|footnote",
  "extraction_method": "markdown-sheet-range-v1",
  "char_start": 120,
  "char_end": 518,
  "raw_text": "<exact source text>",
  "raw_text_sha256": "<sha256 of raw_text>",
  "disposition": "PLACED|EXCLUDED_WITH_REASON|UNRESOLVED",
  "reason": "<required when not PLACED>"
}
```

block_id is derived from book_id, source_pdf_sha256, sheet, order_index and raw_text_sha256. It never includes generated_at, so unchanged input bytes keep the same ID.

Whitespace contract: read UTF-8, normalize line endings to LF for the ledger only, split at structural sheet markers and blank-line boundaries, trim only outer blank space from each block, preserve every interior character, including Devanagari, punctuation, digits and negation. Record a page_text_sha256 for the normalized page and a reconstruction_sha256 for the ordered blocks joined by two LF characters. They must match. If they do not, the build fails with BLOCK_RECONSTRUCTION_FAILED.

Structural lines (sheet markers, source comments, anchor tags) are not source prose. The extractor records them in a structural ledger, not in raw_text. Figure tokens remain source blocks of kind figure_ref.

### 5.2 our_data.json

```json
{
  "schema_version": "step2.ourdata.v1",
  "generated_at": "<UTC>",
  "acceptance_status": "PENDING_M4_REVIEW",
  "is_accepted": false,
  "independent_acceptance": "PENDING",
  "owner_acceptance": "PENDING",
  "step3_status": "HELD_STEP3",
  "step1": {
    "accepted_skeleton_sha256": "<sha256>",
    "source_manifest_sha256": "<sha256>",
    "source_toc_sha256": "<sha256>",
    "toc_evidence_sha256": "<sha256>",
    "accepted_at": "<UTC>",
    "accepted_by": "Owner"
  },
  "books": [],
  "nodes": [],
  "placements": [],
  "claims": [],
  "mention_index": [],
  "tables": [],
  "figures": [],
  "conflicts": [],
  "omissions": [],
  "gaps": [],
  "validation": {
    "producer": "NOT_RUN",
    "non_author": "PENDING",
    "improvement_critic": "PENDING"
  },
  "evidence_sha256": "<sha256 of canonical payload without this field>"
}
```

Every placement contains:

```json
{
  "placement_id": "pl-<24 hex>",
  "node_id": "<accepted Step 1 node id>",
  "book_id": "<book id>",
  "step0_job_id": "<job id>",
  "sheet_start": 12,
  "sheet_end": 12,
  "printed_label": null,
  "block_ids": ["blk-..."],
  "source_text": "<exact block text>",
  "source_text_sha256": "<sha256>",
  "source_pdf_sha256": "<sha256>",
  "book_md_sha256": "<sha256>",
  "table_ids": [],
  "figure_ids": [],
  "status": "PLACED|UNRESOLVED|EXCLUDED_WITH_REASON",
  "lossless": true,
  "reason": ""
}
```

source_text must equal the joined raw_text of the listed block_ids exactly. source_text_sha256 must equal its SHA-256. No AI text may appear in source_text, raw_text or placement source quotes.

Each accepted COVERED node appears once in nodes with title, level, parent_id, book_ids, placement_ids, conflict_ids and gap_ids. GAP, LEGACY_REFERENCE and AI_DRAFT nodes are not treated as source coverage. Legacy material stays visible as reference only.

### 5.3 Human-readable chapter placement Markdown

For each accepted level-1 chapter, write one placement/<chapter_id>.md with:

- a title and acceptance banner that clearly says PENDING_M4_REVIEW and not accepted.
- provenance rows for book_id, Step 0 job, sheets, printed label, source PDF SHA-256, block IDs and text SHA-256.
- exact source text inside a fenced block whose fence length exceeds any backtick run in the source.
- table and figure references adjacent to their source blocks, with page-render filenames and verified SHA-256.
- conflict and omission callouts, never silently hidden.

The Markdown is a reader and review surface. our_data.json is authoritative for losslessness. A source quotation may contain a source U+2013 or U+2014; it is exact evidence, not authored copy. No wrapper, heading, label or generated sentence may contain those characters.

### 5.4 Validation, critique and registers

Each review artifact has schema_version, reviewer identity or session, reviewed artifact SHA-256, verdict, timestamp, findings and NOT_RUN items. Valid verdicts are PASS, FAIL, BLOCKED, NOT_RUN and PENDING. A high score cannot override a critical factual error or a missing source.

conflicts.json and omissions.json are mandatory even when empty. Every conflict records both exact readings, source locators, status OPEN and no harmonized conclusion. Every omission records a typed reason such as SOURCE_GAP, BLOCK_UNPLACED, OCR_UNVERIFIED, FIGURE_MISSING, OUT_OF_SCOPE or AMBIGUOUS_RANGE. Silent omission is a failure.

## 6. Falsifiable requirements

### 6.1 Gate and input

| ID | Requirement | Verification |
| --- | --- | --- |
| S2-A1 | Step 2 refuses any skeleton whose is_accepted_toc is not the JSON boolean true. | unit test false, missing, string true and integer 1 all reject with STEP1_NOT_ACCEPTED |
| S2-A2 | Acceptance is bound to the exact manifest, original skeleton, accepted copy and toc by four SHA-256 values. | tamper test for each hash rejects |
| S2-A3 | Every source-map entry resolves to one exact Step 0 run and observed source identity. | fixture with missing run, wrong md hash and mismatched pages source SHA fails with typed errors |
| S2-A4 | No accepted input or Step 0 evidence is modified by a build. | before/after hash equality on all inputs |
| S2-A5 | GAP, LEGACY_REFERENCE and AI_DRAFT nodes never become placements. | fixture with all three statuses yields zero placements for them |
| S2-A6 | The only bypass is an Owner acceptance record; no query, environment flag or role label bypasses the gate. | security test enumerates bypass attempts |

### 6.2 Lossless passage collection

| ID | Requirement | Verification |
| --- | --- | --- |
| S2-B1 | Every block has book_id, sheet, source SHA-256 and exact text SHA-256. | schema test requires all fields |
| S2-B2 | Blocks reproduce normalized page text exactly. | reconstruction hash equality for every selected page |
| S2-B3 | Devanagari, conjuncts, punctuation, digits, negation, dates and names are preserved without normalization. | Unicode and negation fixture byte-compares source text |
| S2-B4 | Tables remain exact table blocks; no cell rewriting or inferred columns. | table fixture compares every cell string and source offsets |
| S2-B5 | Figure tokens are exact and link only to verified page renders; they are labeled page renders, not illustrations. | fixture with missing render yields FIGURE_LEDGER_MISSING or UNRESOLVED, never invented coverage |
| S2-B6 | Every selected source block has a disposition of PLACED, EXCLUDED_WITH_REASON or UNRESOLVED. | arithmetic test equals block total and fails on a missing disposition |
| S2-B7 | The deepest accepted node receives a block once; ancestors aggregate by child IDs without duplicating text. | overlapping level tests assert one exact occurrence |
| S2-B8 | GAP nodes create explicit omissions and never receive source text. | gap fixture asserts no placement and one omission |
| S2-B9 | Two runs over identical bytes with fixed time produce identical block IDs and JSON except generated_at. | double-run diff |

### 6.3 OurData builder

| ID | Requirement | Verification |
| --- | --- | --- |
| S2-C1 | Every placement has node_id, book_id, sheet_start, sheet_end and source_text_sha256. | schema and uniqueness tests |
| S2-C2 | source_text equals the exact joined source blocks. | byte equality plus SHA-256 assertion |
| S2-C3 | Every accepted COVERED node has at least one placement or an explicit gap/omission. | coverage arithmetic test |
| S2-C4 | Multi-book claims stay separate and retain every book locator. | same claim in three books yields three placements and three source locators |
| S2-C5 | Dates, numbers and names are indexed only as exact observed mentions with offsets. | mention fixture compares raw substring and offset |
| S2-C6 | Tables and figures have their own IDs and point to exact blocks. | cross-reference integrity test |
| S2-C7 | Conflicting readings are preserved, never harmonized. | two divergent date fixtures yield one OPEN conflict and no chosen winner |
| S2-C8 | Omission register accounts for every unplaced selected block and every uncovered accepted node. | totals assert placements plus exclusions plus unresolved equals selected blocks |
| S2-C9 | is_accepted is false, owner_acceptance is PENDING and step3_status is HELD_STEP3 on every normal build. | schema test and tamper attempt |
| S2-C10 | Manifest hashes bind our_data.json and every placement Markdown file. | hash verification after export |

### 6.4 Dual-lane AI

| ID | Requirement | Verification |
| --- | --- | --- |
| S2-D1 | Lane A calls only a verified free model through free_model_router and never falls back to a paid model. | fake router test rejects paid, unpriced or unavailable selectors |
| S2-D2 | Lane A sends no source text unless a per-run external-disclosure acknowledgement is present. | request without acknowledgement returns EXTERNAL_DISCLOSURE_NOT_APPROVED and no network call |
| S2-D3 | Lane B writes the Step 2 prompt locally and calls chat_message.py only when the user selects draft or send. | fixture fake chat tool records exact args; file mode records no chat call |
| S2-D4 | AI output may contain IDs, confidence and rationale only; it cannot contain replacement source text. | parser rejects unknown fields, unknown node IDs, unknown block IDs and any text field |
| S2-D5 | AI mapping is advisory until an explicit apply_ai_maps request; deterministic placements are never overwritten silently. | build with apply_ai_maps false and true compared |
| S2-D6 | Lane A and Lane B outputs are compared without automatic merge. | disagreement fixture creates a conflict or review item |
| S2-D7 | No secret, model key, vault plaintext or raw prompt is logged or returned. | log and API scrub test with sentinel secret |
| S2-D8 | Prompt text stays within 40000 characters and source excerpts stay within the specified per-call bound. | oversized fixture is split or rejected without truncating source text |

### 6.5 R2-065 gates

| ID | Requirement | Verification |
| --- | --- | --- |
| S2-E1 | Producer checks and non-author validation are separate artifacts. | producer JSON and non-author JSON have different schema and identities |
| S2-E2 | A non-author review is PENDING when no distinct actual session returned; a role alias does not count. | absent-review test retains PENDING and blocks Step 3 |
| S2-E3 | The independent improvement critic is separate from validator and producer. | identity and artifact hash checks reject same-session reuse |
| S2-E4 | conflicts.json and omissions.json exist before Step 3 and every entry has a reason and evidence. | empty and populated fixture validation |
| S2-E5 | Step 3 is blocked until the Owner accepts the exact our_data.json hash. | state test rejects missing, stale or mismatched Owner acceptance |
| S2-E6 | Acceptance cannot be performed by the producer, reviewer, critic or AI. | authorization test |
| S2-E7 | C2-01 through C2-12 each has a PASS, FAIL, BLOCKED, NOT_RUN or PENDING return. | criteria completeness test |
| S2-E8 | A changed artifact invalidates prior review and returns the gate to PENDING. | hash mutation test |

### 6.6 API, UI and security

| ID | Requirement | Verification |
| --- | --- | --- |
| S2-F1 | All routes require auth(), X-Step0-Token and same-origin Origin checks. | 403 missing token, wrong origin and no-cookie tests |
| S2-F2 | Every file route uses an allowlist and rejects traversal and absolute paths. | traversal fixtures return 404 |
| S2-F3 | State responses expose hashes, counts and status but not full source text or absolute paths. | payload scan |
| S2-F4 | Node/passages responses are paginated and bounded. | limit/offset and oversize tests |
| S2-F5 | The UI uses textContent or DOM builders only; no innerHTML with source content. | source scan and DOM review |
| S2-F6 | The '2 Source placement' tab is disabled with a reason when Step 1 is not accepted. | UI state test |
| S2-F7 | The three-column UI shows the subtopic tree, multi-book placements with conflict flags and the dual-lane plus non-author review panel. | browser smoke on fixture |
| S2-F8 | Source text cannot execute as HTML, SVG or JavaScript. | injection fixture renders literal text |
| S2-F9 | No authored Step 2 file contains U+2013 or U+2014; verbatim source quotations are the only exception and are marked. | dash scan with scope report |

## 7. Deterministic pipeline

1. Validate accepted Step 1 gate and hashes.
2. Resolve every source-map entry to exact Step 0 evidence.
3. Split selected pages into exact blocks; verify reconstruction hashes.
4. Assign each block to the deepest accepted node whose range covers its sheet.
5. Build placements, claims, mention indexes, tables and figure references.
6. Detect conflicts, omissions and gaps; do not resolve them.
7. Optionally compare advisory AI maps and record AGREED, DISAGREED or UNRESOLVED.
8. Write our_data.json, chapter Markdown and manifest.
9. Run producer validation; stop at PENDING_M4_REVIEW.
10. Wait for actual non-author validation, independent critique and Owner acceptance before Step 3.

AI is never allowed to write a passage, rewrite a claim, choose a conflict winner or mark a gate passed.

## 8. Dual-lane execution

### Lane A - free API

- Uses the existing encrypted vault and free_model_router.route_free_completion.
- Offers only models whose cost is verified zero and whose selector is in the live free model list.
- Requires explicit source-disclosure acknowledgement before any source excerpt leaves the local machine.
- Sends block IDs, exact excerpts only when approved, node titles and the Step 2 prompt. It never sends the original PDF or an unapproved full book.
- Rejects paid, unpriced, unavailable or non-free selectors. No paid fallback, retry on paid model or hidden model switch.

### Lane B - desktop IDE

- Uses mppsc new nov/step0/ide_bridge.py and the fixed tools/chat_message.py contract.
- Writes the prompt to runtime/ide_prompts before any draft or send call.
- Mode file is the default. Draft and send require explicit user selection and a valid target ID.
- Target IDs are allowlisted by the bridge regex; no shell, no free-form command and no arbitrary script path.
- The server never treats a desktop IDE answer as final data.

### Both lanes

- Each returns block_id to node_id proposals with confidence and rationale.
- Deterministic placements remain authoritative. AI proposals are stored separately and require explicit apply_ai_maps plus review.
- Disagreement becomes a conflict or review item, not a silent edit.
- A reviewer who ran a lane cannot count as the independent non-author validator.

## 9. R2-065 Stage 2 gates

Step 2 closes only when all of the following exist:

1. Deterministic producer validation with artifact hashes and C2-01 to C2-12 checks.
2. Actual non-author validation of the exact revision, with PASS, FAIL, BLOCKED, NOT_RUN and PENDING recorded, not left blank.
3. Independent improvement critique from a distinct actual session or person, with objections and optional suggestions.
4. Conflict register and omission register, including empty-register declarations.
5. Owner acceptance of the exact our_data.json hash, separate from technical success.
6. Explicit HELD_STEP3 marker until that acceptance.

Build success, HTTP 200, valid JSON and a present filename are technical signals only. They do not close Stage 2.

## 10. API contract

All routes are local only and use the existing auth(), X-Step0-Token and Origin enforcement.

| Method | Route | Purpose |
| --- | --- | --- |
| GET | /api/step2/state | gate status, artifact hashes, counts, conflicts and omissions summary |
| GET | /api/step2/tree | accepted nodes, coverage badges and gap IDs |
| GET | /api/step2/node/{id} | paginated placements, claims, mentions, tables and figures for one node |
| POST | /api/step2/build | deterministic build for selected accepted nodes or books |
| POST | /api/step2/ai-map | Lane A advisory map, requires disclosure acknowledgement |
| POST | /api/step2/ide-dispatch | Lane B prompt write, draft or send |
| GET | /api/step2/model-options | verified free models for Lane A |
| GET | /api/ide/targets | Lane B target list, read only |
| POST | /api/step2/export | write our_data.json, chapter Markdown, manifest and registers |
| GET | /api/step2/file?name=... | allowlisted packet file |

Errors: 400 typed input/gate error, 403 auth or origin, 404 unknown node/file, 409 build/export lock, 413 oversized body. No 200 response may carry accepted true or Step 3 open.

## 11. UI contract

Activate the existing '2 Source placement' nav tab only after an accepted handoff exists. When the gate is missing, show the exact blocker and disable build controls.

Desktop layout:

- Left: accepted subtopic tree with COVERED, GAP, LEGACY_REFERENCE and conflict badges. Selecting a node loads its exact placements.
- Center: multi-book table with node, book, sheets, printed label, exact passage excerpt, table/figure links, source SHA-256 prefix, lossless status and conflict flag.
- Right: Lane A free-model selector and run control; Lane B target and file/draft/send controls; producer, non-author and critic status; conflict and omission counts; export links.

Controls: Build placement, Run Lane A map, Write Lane B prompt, Refresh targets, Export packet. Owner acceptance is not a control on this tab. The UI must show PENDING and HELD_STEP3 without an accept shortcut.

Mobile: one column, same data, no horizontal page scroll. No external assets or fonts.

## 12. Security and invariants

- Bind only to 127.0.0.1. Preserve auth(), X-Step0-Token and Origin checks.
- Never write a secret, API key, vault plaintext or full prompt body to git, logs, UI or API responses.
- Never expose absolute runtime paths or source PDF paths in API payloads.
- Use path allowlists and resolve symlinks before opening any packet or figure.
- Treat all source text as untrusted data. Use textContent and E(); no innerHTML, outerHTML, insertAdjacentHTML or document.write.
- Do not render source Markdown as HTML. The placement view is plain text or a fenced code view.
- Do not send restricted-source excerpts to Lane A without explicit consent and source-use permission. Lane B is the safer default for full local source text.
- Keep payload and prompt bounds. Split large blocks; never truncate and claim losslessness.
- Preserve exact source bytes, including source dashes. Authored wrappers must use ASCII hyphens and pass the zero-dash scan.
- No legacy auto-promotion, no AI acceptance, no Step 3 writing, no owner impersonation.
- Runtime, accepted packets, prompt files, vault files and caches are never staged.

## 13. Speckit scenarios

### Scenario A - happy path

Given an Owner-accepted Step 1 skeleton with true acceptance fields and valid hashes,
when an accepted node range is built,
then every selected block is placed exactly once, every figure has a verified render or explicit unresolved record, and the artifact remains PENDING_M4_REVIEW.

### Scenario B - missing acceptance

Given a Step 1 skeleton with is_accepted_toc false,
when build is requested,
then the API returns STEP1_NOT_ACCEPTED, writes no placement and does not enable the Step 2 tab.

### Scenario C - source conflict

Given two exact source readings with different dates for the same topic,
when our_data.json is built,
then both placements remain, one OPEN conflict is recorded, and no single date is chosen.

### Scenario D - Lane A without disclosure

Given a valid free model but no external-disclosure acknowledgement,
when Lane A is requested,
then no model call occurs and the response is EXTERNAL_DISCLOSURE_NOT_APPROVED.

### Scenario E - no independent review

Given complete artifacts but no actual non-author return,
when state is read,
then non_author is PENDING, owner_acceptance is PENDING, step3_status is HELD_STEP3 and no success badge is shown.

## 14. Ambiguity register

| Ambiguity | Recommended choice | Weight |
| --- | --- | --- |
| Accepted Step 1 location and acceptance actor | Immutable runtime/step1/accepted packet, Owner-only action, exact four-hash binding | 0.04 |
| Block granularity and whitespace | Paragraph and structural boundary blocks, LF normalization, reconstruction hash | 0.03 |
| Figure semantics | Page render reference only, never claim an extracted illustration | 0.02 |
| External source disclosure | Default off; per-run acknowledgement; Lane B preferred for full text | 0.03 |
| AI map application | Advisory by default, explicit apply_ai_maps, never overwrite deterministic placement | 0.02 |
| Conflict key | Accepted node ID plus exact claim span, preserve both readings | 0.02 |
| Edition unknown | Record null with UNVERIFIED; never invent an edition | 0.01 |
| Source dashes | Preserve verbatim source; wrapper and authored copy remain zero-dash | 0.02 |
| **Weighted total** | | **0.19** |

Critical open items before Wave 1: Owner accepts the accepted-handoff location and the external-disclosure rule. If either is unresolved, do not implement.

## 15. Acceptance checklist

- [ ] Owner approves this specification and the weighted ambiguity register.
- [ ] Step 1 has an Owner-only acceptance mechanism or the Owner supplies a valid accepted packet.
- [ ] All Step 2 requirements S2-A1 through S2-F9 have automated tests or documented manual checks.
- [ ] pytest step2/tests -q passes offline.
- [ ] py_compile passes for every Step 2 module.
- [ ] node --check passes for the Step 2 UI script.
- [ ] Auth, origin, traversal, payload, secret and DOM checks pass.
- [ ] Zero U+2013 and U+2014 in authored Step 2 files; verbatim source exception reported separately.
- [ ] A live accepted-skeleton smoke test produces a hashed packet with PENDING_M4_REVIEW, PENDING non-author review and HELD_STEP3.
- [ ] An actual non-author validator and a distinct improvement critic have returned, or the gate remains PENDING.
- [ ] Owner accepts the exact our_data.json hash before Step 3.

## 16. Stop gate

After 08-SPEC.md and 08-PLAN.md are committed, STOP. Do not create the step2 package, routes, UI or tests until the Owner approves this spec and plan. Do not accept Step 1, restart the live server during active Step 0 jobs, or write Step 3 content.
