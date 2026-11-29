# Step 3 Teacher Writing Specification

Status: PROPOSED, PLAN-ONLY. Owner approval is required before any Step 3 implementation code.
Phase: 09-step3-teacher-writing. Branch: arena/deepai-master-factory.
Planning methods: GSD wave planning plus Speckit Specify, Clarify and Tasks traceability.
Acceptance authority: R2-065 Stage 3 criteria and the existing Owner gate. GSD and Speckit labels do not replace R2-065 verdicts.

## 1. Purpose

Turn Owner-accepted Step 2 (Station 2) source placement assets into final teacher prose. Step 3 answers one question for every accepted chapter: what does the teacher say, in four fixed pedagogical phases, grounded only in the approved source spans.

Step 3 is a writing stage built on accepted evidence. It must not re-place blocks, invent dates, names or numbers, harmonize Step 2 conflicts, repair OCR, choose a conflict winner, or accept its own output. Step 4 remains held until an actual non-author review and the Owner accept an exact Step 3 artifact hash.

## 2. Scope

### In scope

- 3A: accept only an Owner-accepted Step 2 handoff whose is_accepted field is true and whose our_data.json hash matches the Owner acceptance record.
- 3B: map each accepted level-1 chapter's placed blocks into teaching units, one unit per coherent passage claim or closely related claim cluster.
- 3C: write each teaching unit in the fixed four-phase order: Trigger, Mechanism, Outcome, Exam Trap, with the phase word counts in section 7.
- 3D: cite every passage claim by block_id and source SHA-256 from the accepted Step 2 placement ledger.
- 3E: carry every open Step 2 conflict and omission into the chapter as an explicit exam trap or unresolved callout; never silently resolve a conflict.
- 3F: produce chapter Markdown whose authored prose contains zero U+2014 and zero U+2013; verbatim source quotes are the only exception and are reported separately.
- 3G: expose /api/step3/* routes and the active '3 Teacher writing' tab, advisory until Owner acceptance.
- 3H: require R2-065 producer checks, a non-author validation return, an independent improvement critique and Owner acceptance before Step 4.
- 3I: tests, security checks, dash checks for authored text and a live accepted-handoff smoke test.

### Out of scope

- Step 4 exam paper generation, image generation, final layout or publication claims.
- Auto-accepting Step 2, Step 3 or Step 4.
- Re-placing blocks, rewriting source text, paraphrasing, summarizing, sanitizing or translating source.
- Sending restricted source text to an external model without explicit per-run Owner permission.
- Paid models, paid fallback, quota bypass, credential rotation or model keys in the repository or browser.
- Mutating Step 0 originals, Step 1 packets, Step 2 accepted artifacts, runtime job evidence or accepted artifact hashes.
- A new database, authentication redesign, remote hosting or production deployment.
- Any Step 3 code in this planning phase.

## 3. Definitions

- **Accepted Step 2 handoff**: an immutable Step 2 artifact copy whose our_data.json has is_accepted true, acceptance_status ACCEPTED_M4 (or the Step 3 acceptance variant), bound by an Owner acceptance record to the exact our_data.json hash, placement manifest, conflicts.json hash and omissions.json hash.
- **Chapter**: one final teacher-written Markdown file for one accepted level-1 Step 1 node, containing one or more teaching units plus provenance and unresolved-callout sections.
- **Passage claim**: one exact claim span drawn from an accepted Step 2 placement block. It is never paraphrased and is never AI text; it is cited by block_id, book_id, sheet range and source SHA-256.
- **Teaching unit**: the atomic prose block of one chapter, organized as Trigger-Mechanism-Outcome-Exam-Trap, built from one or more passage claims about a single sub-topic.
- **Trigger**: the opening phase, 45-60 words, stating the problem, question or phenomenon the unit teaches.
- **Mechanism**: the explanation phase, 130-190 words, stating cause, process, relationship or sequence with cited evidence.
- **Outcome**: the closure phase, 40-55 words, stating what the learner can now explain or do.
- **Exam Trap**: the warning phase, 40-55 words, naming one specific wrong answer pattern (wrong date, wrong territory, reversed causality, dropped negation, misread figure) and why it fails.
- **Exam trap type**: date swap, territory confusion, causality reversal, negation drop, figure misread or number transposition, each tied to an exact source reading.
- **Approved asset**: a Step 2 artifact accepted by the Owner with an exact hash record; the sole input to Step 3 prose.
- **Unresolved callout**: a chapter section that records an open Step 2 conflict or omission without choosing a winner or filling a gap.
- **Producer validation**: deterministic checks run by the Step 3 writer. It is not independent acceptance.
- **Non-author validator**: a distinct actual session or person that inspects the exact artifacts and returns PASS, FAIL, BLOCKED, NOT_RUN or PENDING with hashes.
- **Improvement critic**: a second distinct actual session or person that proposes improvements and objections. A critic is not the validator and cannot accept the artifact.

## 4. Inputs and hard gate

### 4.1 Accepted Step 2 handoff

Step 3 must read an accepted handoff directory with four immutable files:

```text
runtime/step2/accepted/<accepted_sha256>/
  our_data.json
  acceptance.json
  manifest.json          # the original Step 2 export manifest
  placements/            # chapter placement Markdown files referenced by the manifest
```

Required acceptance.json fields:

```json
{
  "schema_version": "step2.acceptance.v1",
  "acceptance_status": "ACCEPTED_M4",
  "is_accepted": true,
  "accepted_by": "Owner",
  "accepted_at": "2026-11-29T00:00:00Z",
  "source_manifest_sha256": "<sha256 of the original Step 2 manifest.json>",
  "source_ourdata_sha256": "<sha256 of the original Step 2 our_data.json>",
  "accepted_ourdata_sha256": "<sha256 of the accepted our_data.json copy>",
  "conflicts_sha256": "<sha256 of conflicts.json>",
  "omissions_sha256": "<sha256 of omissions.json>",
  "placement_manifest_sha256": "<sha256 of the placement manifest>"
}
```

The accepted our_data.json copy must contain is_accepted true, acceptance_status ACCEPTED_M4 and the same placement manifest hash. The original Step 2 packet is never edited. Acceptance creates a new immutable copy and record.

Step 3 is blocked when any of these are true:

- acceptance.json is absent or not owned by Owner.
- our_data.is_accepted is not the JSON boolean true.
- acceptance_status is not ACCEPTED_M4.
- the original manifest, original our_data.json, accepted copy, conflicts hash, omissions hash or placement manifest hash does not match.
- a file is a symlink, outside the allowed accepted directory, or changed after acceptance.
- the accepted Step 2 data contains an unresolved HELD_STEP3 marker with no Owner acceptance.

Current Step 2 intentionally leaves is_accepted false and step3_status HELD_STEP3 until the Owner accepts. Step 3 must not flip those fields, and no query parameter, environment variable or CLI flag may bypass the gate. If Step 2 has no Owner-only acceptance mechanism, Wave 0 must add that mechanism before Step 3 code starts. It must require an explicit Owner action and must record the exact hashes; an AI or subagent cannot perform it.

### 4.2 Step 2 evidence

For each chapter to write, resolve the accepted our_data.json and its placement entries from the recorded manifest, not from a newest-file guess. Require:

- our_data.json, placement chapter Markdown, conflicts.json and omissions.json under the resolved accepted directory.
- our_data.json SHA-256 equals acceptance.json source_ourdata_sha256 and accepted_ourdata_sha256.
- every placement block_id cited by a teaching unit exists in the accepted placement ledger with matching source_text_sha256.
- every figure token cited by a unit links to a verified page render in the accepted figures ledger.
- the run directory is inside the project runtime root and contains no symlink escape.

### 4.3 Rejection codes

Use typed errors, never a generic success with empty data:

| Code | Meaning |
| --- | --- |
| S3-GATE-HELD | no Owner-accepted Step 2 handoff |
| S3-STEP2-HASH-MISMATCH | acceptance or artifact hash mismatch |
| S3-MANIFEST-MISMATCH | original manifest does not bind the packet |
| S3-PLACEMENT-MISSING | cited placement chapter or block is absent |
| S3-BLOCK-UNRESOLVED | a cited block is UNRESOLVED or EXCLUDED_WITH_REASON |
| S3-FIGURE-RENDER-MISSING | cited figure token has no verified page render |
| S3-WORD-COUNT-BREACH | a phase falls outside its word band |
| S3-DASH-VIOLATION | authored text contains U+2013 or U+2014 |
| S3-INVENTED-CLAIM | a claim span matches no accepted block |
| S3-NON-AUTHOR-PENDING | independent validation is absent |
| S3-STEP4-HELD | Step 4 remains blocked |

## 5. Data contracts

### 5.1 Teaching unit contract

Each teaching unit is represented as:

```json
{
  "unit_id": "unit-<24 hex>",
  "chapter_id": "<accepted level-1 node id>",
  "book_id": "<book_id>",
  "phase_order": ["Trigger", "Mechanism", "Outcome", "Exam Trap"],
  "trigger": {"words": 52, "text": "<45-60 authored words>"},
  "mechanism": {"words": 164, "text": "<130-190 authored words>"},
  "outcome": {"words": 48, "text": "<40-55 authored words>"},
  "exam_trap": {"words": 46, "text": "<40-55 authored words>"},
  "claims": [{"block_id": "blk-...", "book_id": "...", "sheet_start": 12, "sheet_end": 12, "source_text_sha256": "<sha256>", "span_sha256": "<sha256 of the quoted span>"}],
  "word_count_total": 310,
  "trap_type": "date swap|territory confusion|causality reversal|negation drop|figure misread|number transposition",
  "source_only": true,
  "generated_at": "<UTC>"
}
```

trigger.words, mechanism.words, outcome.words and exam_trap.words are deterministic word counts of the phase text. The total must equal the sum of the four phase counts. A unit must not drop a phase to meet a band; if the Mechanism needs more than 190 words, split the unit into two units at a claim boundary.

Words are counted on authored prose including short quoted source spans. Hyphenated compounds count as one word. The counter is fixed for the build; two runs over identical bytes with fixed time produce identical counts and identical chapter bytes except generated_at.

### 5.2 Chapter Markdown

For each accepted level-1 chapter, write one chapter/<chapter_id>.md with:

- a title and acceptance banner that clearly says PENDING_M4_REVIEW until Step 3 acceptance.
- provenance rows for chapter_id, accepted Step 2 hash, our_data.json SHA-256, placement manifest hash, book IDs and sheet ranges.
- teaching units in node order, each under `## Teaching unit N` with `### Trigger`, `### Mechanism`, `### Outcome` and `### Exam Trap` sub-headings.
- each passage claim quoted inside its phase, cited by block_id and sheet range immediately after the quote.
- an Unresolved Callouts section listing every open Step 2 conflict and omission touching this chapter, with typed reasons and no harmonized conclusion.
- table and figure references adjacent to their source blocks, with page-render filenames and verified SHA-256.

The Markdown is the teacher prose surface. our_data.json and the placement ledger remain authoritative for losslessness. A source quotation may contain a source U+2013 or U+2014; it is exact evidence, not authored copy. No heading, label, wrapper or generated sentence may contain those characters.

### 5.3 Validation, critique and registers

Each review artifact has schema_version, reviewer identity or session, reviewed artifact SHA-256, verdict, timestamp, findings and NOT_RUN items. Valid verdicts are PASS, FAIL, BLOCKED, NOT_RUN and PENDING. A high score cannot override a critical factual error or a missing source.

conflicts.json and omissions.json from Step 2 are carried forward into the chapter callouts; Step 3 adds no new conflicts and suppresses none. Every carried conflict records both exact readings, source locators, status OPEN and no harmonized conclusion.

## 6. Falsifiable requirements

### 6.1 Gate and input

| ID | Requirement | Verification |
| --- | --- | --- |
| S3-A1 | Step 3 refuses any handoff whose is_accepted is not the JSON boolean true. | unit test false, missing, string true and integer 1 all reject with S3-GATE-HELD |
| S3-A2 | Acceptance is bound to the exact manifest, our_data.json, conflicts and omissions by SHA-256 values. | tamper test for each hash rejects |
| S3-A3 | Every cited placement block exists in the accepted ledger with matching source SHA-256. | fixture with missing block, wrong hash or excluded block fails with typed errors |
| S3-A4 | No accepted input or Step 2 evidence is modified by a build. | before/after hash equality on all inputs |
| S3-A5 | UNRESOLVED and EXCLUDED_WITH_REASON blocks never receive a passage claim. | fixture yields S3-BLOCK-UNRESOLVED and no unit text |
| S3-A6 | The only bypass is an Owner acceptance record; no query, environment flag or role label bypasses the gate. | security test enumerates bypass attempts |

### 6.2 Four-phase pedagogy

| ID | Requirement | Verification |
| --- | --- | --- |
| S3-B1 | Every unit has exactly four phases in order: Trigger, Mechanism, Outcome, Exam Trap. | schema test asserts phase_order and heading sequence |
| S3-B2 | Trigger is 45-60 words, Mechanism 130-190 words, Outcome 40-55 words, Exam Trap 40-55 words. | word-count fixture for each band including boundary values |
| S3-B3 | No phase is truncated to fit a band; overshoot splits into a new unit at a claim boundary. | overshoot fixture asserts two units and no lost claim |
| S3-B4 | Every passage claim quotes an exact accepted block span and cites block_id plus SHA-256. | byte-equality of quoted span against block raw_text |
| S3-B5 | No claim introduces a date, name, number, territory or negation absent from the accepted spans. | invention detector compares every claim token set |
| S3-B6 | Every open Step 2 conflict touching the chapter appears in Unresolved Callouts or as an Exam Trap; none is silently resolved. | conflict carry-forward test asserts OPEN status preserved |
| S3-B7 | The Exam Trap names a specific wrong pattern from the source, not generic advice. | trap-type fixture maps each trap to an exact source reading |
| S3-B8 | Word counts are deterministic; double run over identical bytes is byte-identical except generated_at. | double-run diff |

### 6.3 Zero-dash compliance

| ID | Requirement | Verification |
| --- | --- | --- |
| S3-C1 | No authored chapter text, heading, label, banner or fence contains U+2013 or U+2014. | dash scan over authored scopes fails the build on any hit |
| S3-C2 | Verbatim source quotes may contain source dashes; they are reported separately and never edited. | scope report lists verbatim dash occurrences by block_id |
| S3-C3 | The build fails when an authored dash is found, even a single character. | single-dash fixture fails with S3-DASH-VIOLATION |
| S3-C4 | Word counters and hash computations treat source dashes as ordinary bytes; no normalization removes them. | byte comparison of a Devanagari-plus-dash fixture |

### 6.4 Review gates

| ID | Requirement | Verification |
| --- | --- | --- |
| S3-E1 | Producer checks and non-author validation are separate artifacts. | producer JSON and non-author JSON have different schema and identities |
| S3-E2 | A non-author review is PENDING when no distinct actual session returned; a role alias does not count. | absent-review test retains PENDING and blocks Step 4 |
| S3-E3 | The independent improvement critic is separate from validator and producer. | identity and artifact hash checks reject same-session reuse |
| S3-E4 | Step 4 is blocked until the Owner accepts the exact chapter hash bundle. | state test rejects missing, stale or mismatched Owner acceptance |
| S3-E5 | Acceptance cannot be performed by the producer, reviewer, critic or AI. | authorization test |
| S3-E6 | C3-01 through C3-12 each has a PASS, FAIL, BLOCKED, NOT_RUN or PENDING return. | criteria completeness test |
| S3-E7 | A changed chapter invalidates prior review and returns the gate to PENDING. | hash mutation test |

### 6.5 API, UI and security

| ID | Requirement | Verification |
| --- | --- | --- |
| S3-F1 | All routes require auth(), X-Step0-Token and same-origin Origin checks. | 403 missing token, wrong origin and no-cookie tests |
| S3-F2 | Every file route uses an allowlist and rejects traversal and absolute paths. | traversal fixtures return 404 |
| S3-F3 | State responses expose hashes, counts and status but not full source text or absolute paths. | payload scan |
| S3-F4 | Unit responses are paginated and bounded. | limit/offset and oversize tests |
| S3-F5 | The UI uses textContent or DOM builders only; no innerHTML with source content. | source scan and DOM review |
| S3-F6 | The '3 Teacher writing' tab is disabled with a reason when Step 2 is not accepted. | UI state test |
| S3-F7 | Source text cannot execute as HTML, SVG or JavaScript. | injection fixture renders literal text |
| S3-F8 | No authored Step 3 file contains U+2013 or U+2014; verbatim source quotations are the only exception and are marked. | dash scan with scope report |

## 7. Four-phase pedagogical model

Each teaching unit is written in the fixed order Trigger-Mechanism-Outcome-Exam Trap. The phases are not optional and must not be merged or truncated.

- **Trigger (45-60 words)**: opens with the problem, question or phenomenon. It states why the sub-topic matters and what question the unit answers. It cites the opening passage claim. It does not explain causes yet.
- **Mechanism (130-190 words)**: explains cause, process, relationship or sequence. Every step is tied to a cited passage claim. It preserves dates, names, numbers and negation exactly as in the source. It does not choose between conflicting readings.
- **Outcome (40-55 words)**: states what the learner can now explain, distinguish or compute. It refers only to taught claims. It does not promise exam marks.
- **Exam Trap (40-55 words)**: names one specific wrong answer pattern grounded in an accepted conflict or omission: wrong date, wrong territory, reversed causality, dropped negation, transposed number or misread figure. It states why the pattern fails using the exact source reading. It is not generic encouragement.

Word count bands are minimums and maximums, not targets to game. If a phase cannot say what it needs within its band, the unit is split at a claim boundary into two units, each with four phases. Architecture maintenance: the four-phase order and every word band survive edits, refactors and re-runs without truncation; the build enforces bands before export.

## 8. Zero Em-Dash and Zero En-Dash enforcement

Authored Step 3 prose uses only the ASCII hyphen (-). U+2014 (em-dash) and U+2013 (en-dash) are forbidden in headings, banners, labels, prose, fences, route strings, UI text and tests.

Exception: verbatim source quotations inside a fenced quote block may contain source dashes as exact evidence. Each occurrence is reported in the dash scope report with block_id and offset, and is never normalized or removed by the writer.

Enforcement:

1. A build-time dash scanner runs over all authored scopes and fails with S3-DASH-VIOLATION on the first hit.
2. CI runs the same scanner over committed Step 3 files.
3. Reviewers verify the scope report separates authored zero-dash prose from verbatim source exceptions.
4. Word counts and SHA-256 values are computed before any dash check; a dash failure does not silently trim text.

## 9. R2-065 Stage 3 gates

Step 3 closes only when all of the following exist:

1. Deterministic producer validation with artifact hashes and C3-01 to C3-12 checks.
2. Actual non-author validation of the exact revision, with PASS, FAIL, BLOCKED, NOT_RUN and PENDING recorded, not left blank.
3. Independent improvement critique from a distinct actual session or person, with objections and optional suggestions.
4. Carried-forward conflicts and omissions appear in every chapter's Unresolved Callouts, including empty declarations.
5. Owner acceptance of the exact chapter Markdown hash bundle, separate from technical success.
6. Explicit HELD_STEP4 marker until that acceptance.

Build success, HTTP 200, valid JSON and a present filename are technical signals only. They do not close Stage 3.

## 10. API contract

All routes are local only and use the existing auth(), X-Step0-Token and Origin enforcement.

| Method | Route | Purpose |
| --- | --- | --- |
| GET | /api/step3/state | gate status, artifact hashes, unit counts, conflicts and omissions summary |
| GET | /api/step3/tree | accepted chapters, coverage badges and open callout IDs |
| GET | /api/step3/chapter/{id} | paginated teaching units with phase word counts and claim citations |
| POST | /api/step3/write-unit | deterministic four-phase unit write for one accepted chapter |
| GET | /api/step3/unit/{id} | unit JSON with claims, word counts and source SHA-256 references |
| POST | /api/step3/export | write chapter Markdown, manifest and callout registers |
| GET | /api/step3/file?name=... | allowlisted packet file |

Errors: 400 typed input/gate error, 403 auth or origin, 404 unknown chapter/file, 409 build/export lock, 413 oversized body. No 200 response may carry accepted true or Step 4 open.

## 11. UI contract

Activate the existing '3 Teacher writing' nav tab only after an accepted Step 2 handoff exists. When the gate is missing, show the exact blocker and disable write controls.

Desktop layout:

- Left: accepted chapter tree with COVERED, conflict and open-omission badges. Selecting a chapter loads its units.
- Center: unit list with phase word counts, claim citations, trap types and lossless status.
- Right: producer, non-author and critic status; conflict and omission counts; export links; dash-scan scope report.

Controls: Write unit, Re-run word-count validation, Export packet, View source placement. Owner acceptance is not a control on this tab. The UI must show PENDING and HELD_STEP4 without an accept shortcut.

Mobile: one column, same data, no horizontal page scroll. No external assets or fonts.

## 12. Speckit scenarios

### Scenario A - happy path

Given an Owner-accepted Step 2 handoff with valid hashes,
when a chapter's units are written,
then every unit has four phases in order, every phase is inside its word band, every claim cites an accepted block, and the artifact remains PENDING_M4_REVIEW.

### Scenario B - missing acceptance

Given a Step 2 handoff with is_accepted false,
when write-unit is requested,
then the API returns S3-GATE-HELD, writes no unit and does not enable the Step 3 tab.

### Scenario C - word count breach

Given a drafted Mechanism of 210 words,
when export is requested,
then the build fails with S3-WORD-COUNT-BREACH and writes no chapter Markdown.

### Scenario D - authored dash

Given chapter prose containing one U+2014,
when the dash scanner runs,
then the build fails with S3-DASH-VIOLATION and the verbatim-source exception report is empty.

### Scenario E - invented claim

Given a unit quoting a date absent from every accepted block,
when the invention detector runs,
then the build fails with S3-INVENTED-CLAIM and names the block_id it expected.

### Scenario F - conflict carried forward

Given an open Step 2 conflict on a chapter's date,
when the chapter is written,
then the conflict appears in Unresolved Callouts with both exact readings and no chosen winner.

## 13. Ambiguity register

| Ambiguity | Recommended choice | Weight |
| --- | --- | --- |
| Accepted Step 2 location and acceptance actor | Immutable runtime/step2/accepted packet, Owner-only action, exact hash binding | 0.04 |
| Unit granularity | One unit per coherent claim cluster; split on band overshoot | 0.03 |
| Word counting | Authored prose plus short quoted spans; fixed counter; hyphenated compound is one word | 0.03 |
| Conflict treatment | Carry forward as Unresolved Callout or Exam Trap; never harmonize | 0.02 |
| External source disclosure | Default off; per-run acknowledgement; Lane B preferred for full text | 0.03 |
| AI draft role | Advisory unit sketches only; deterministic source copy; explicit apply; independent review | 0.02 |
| Source dashes | Preserve verbatim evidence; authored wrappers remain zero-dash; report exceptions separately | 0.02 |
| **Weighted total** | | **0.19** |

Critical open items before Wave 1: Owner accepts the accepted-handoff location and the external-disclosure rule. If either is unresolved, do not implement.

## 14. Acceptance checklist

- [ ] Owner approves this specification and the weighted ambiguity register.
- [ ] Step 2 has an Owner-only acceptance mechanism or the Owner supplies a valid accepted packet.
- [ ] All Step 3 requirements S3-A1 through S3-F8 have automated tests or documented manual checks.
- [ ] pytest step3/tests -q passes offline.
- [ ] py_compile passes for every Step 3 module.
- [ ] node --check passes for the Step 3 UI script.
- [ ] Auth, origin, traversal, payload, secret and DOM checks pass.
- [ ] Zero U+2013 and U+2014 in authored Step 3 files; verbatim source exception reported separately.
- [ ] A live accepted-handoff smoke test produces a hashed chapter bundle with PENDING_M4_REVIEW, PENDING non-author review and HELD_STEP4.
- [ ] An actual non-author validator and a distinct improvement critic have returned, or the gate remains PENDING.
- [ ] Owner accepts the exact chapter hash bundle before Step 4.

## 15. Stop gate

After 09-SPEC.md and 09-PLAN.md are committed, STOP. Do not create the step3 package, routes, UI or tests until the Owner approves this spec and plan. Do not accept Step 2, restart the live server during active Step 2 jobs, or write Step 4 content.
