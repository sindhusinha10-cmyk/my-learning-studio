# Step 3 Teacher Writing - GSD Wave Plan and Speckit Tasks

Status: PROPOSED, PLAN-ONLY. No Step 3 implementation may start before Owner approval of 09-SPEC.md and this plan.
Target branch: arena/deepai-master-factory. Target folder: mppsc new nov/step3 plus scoped server and UI integration.
Planning authority: R2-065 Stage 3 criteria and the existing Owner gate remain authoritative. GSD waves and Speckit traceability are planning aids, not acceptance.

## 0. Preconditions

- Owner approves 09-SPEC.md, including the accepted-handoff location, external-disclosure rule and weighted ambiguity score 0.19.
- An Owner-accepted Step 2 handoff exists with our_data.is_accepted true, acceptance_status ACCEPTED_M4 and valid hash binding.
- At least one accepted chapter has placement blocks, figure renders and verified source SHA-256.
- Remaining Step 2 jobs are allowed to finish. Do not stop, restart or reconfigure port 8089 while /api/jobs reports active or queued work. Any deployment restart waits for active=0 and a recorded reason.
- Baseline checks pass: current Step 2 tests, py_compile, Node syntax check, auth/origin smoke and zero-dash scan.
- Unrelated worktree edits are not bundled into Step 3. Current step0/index.html and step0/server.py edits must be reconciled or preserved separately before route or UI work.
- No paid model key, paid fallback, source upload without consent, or Step 4 content is permitted.

## 1. Wave map

| Wave | Work | Parallel? | Exit gate |
| --- | --- | --- | --- |
| 0 | Owner acceptance contract, schemas, fixtures, fake routers, security harness | no | gate and payloads frozen; no production code |
| 1A | passage_to_chapter_writer.py and mapping tests | with 1B | exact placement-to-unit mapping and typed blockers pass |
| 1B | four_phase_author.py, unit schema, export and tests | with 1A | four-phase units, word bands and claim citations pass |
| 1C | outcome_exam_trap_auditor.py and conflict-carry tests | after 1A/1B schema | trap grounding, conflict carry and omission callouts pass |
| 2 | word-count validation, architecture check, dash scanner and tests | after 1C | deterministic counts, dash fail-fast and byte-identical reruns pass |
| 3 | Producer validation, non-author validation, improvement critic, callout registers, live smoke | after 2 | actual independent returns or explicit PENDING |
| 4 | Owner acceptance of exact hash bundle and Step 4 handoff | after 3 | Owner record accepted; Step 4 unblocked only by Owner |

Execution order: Wave 0, then 1A and 1B in parallel, then 1C after the 1A/1B schemas are frozen, then 2, then 3, then 4. No later wave may edit an earlier wave's frozen contract without a recorded Owner decision.

## 2. Wave 0 - gate, contracts and fixtures

Owner: contract implementer. Reviewer: Owner for the acceptance rule only. No Step 3 pipeline code.

### 0.1 Accepted Step 2 handoff

- If Step 2 lacks an Owner-only acceptance mechanism, add the smallest possible local acceptance action before Step 3 work. It must require an explicit Owner confirmation, write an immutable accepted our_data.json, placement manifest, acceptance.json, conflicts.json and omissions.json, and bind the original manifest, original our_data.json, accepted copy, conflicts and omissions by SHA-256.
- The action must not flip fields in the original Step 2 packet and must not be callable by an AI, a role alias or an unauthenticated request.
- Define runtime/step2/accepted/<accepted_sha256>/ as the only Step 3 input location. Reject symlinks, relative traversal and files outside it.
- Test false, missing, string true, integer 1, tampered manifest, tampered our_data.json, stale accepted copy and a same-size hash change.

### 0.2 Schemas and failure codes

- Freeze `step3.unit.v1`, `step3.chapter.v1`, `step3.acceptance.v1`, `step3.validation.v1` and `step3.critique.v1`.
- Freeze the typed errors from 09-SPEC.md, especially S3-GATE-HELD, S3-WORD-COUNT-BREACH, S3-DASH-VIOLATION, S3-INVENTED-CLAIM and S3-STEP4-HELD.
- Freeze the chapter Markdown header, phase heading order and provenance block. No source text is altered by the writer.

### 0.3 Fixtures

- Accepted Step 2 fixture with a COVERED level 1 to level 4 chain, one open conflict, one omission and one UNRESOLVED block.
- Rejected handoff fixtures for every gate failure.
- Step 2 placement fixture with exact Devanagari text, a table block, a figure token, a null printed label, a missing page and a page render.
- Word-count fixture at every band boundary (44, 45, 60, 61, 129, 130, 190, 191, 39, 40, 55, 56).
- Dash fixture: authored U+2013/U+2014 built with chr() in tests so the fixture file stays zero-dash; a verbatim-source quote with a source dash reported separately.
- Long-unit and prompt-injection fixtures.

### 0.4 Harness

- Fake model router returning canned four-phase unit sketches and never opening a network socket.
- Fake chat_message.py that records args and returns a controlled target list.
- Auth/origin/traversal harness reused from Step 2 tests.
- Dash scanner with separate authored and verbatim-source scopes.
- Performance fixture for a 20-chapter book and a bounded unit response.

Exit: all fixtures parse; the rejected fixtures fail for the intended typed reason; no production step3 module exists yet.

## 3. Wave 1A - passage-to-chapter mapping writer

Owner: implementation agent A. Files: `step3/passage_to_chapter_writer.py`, `step3/tests/test_passage_to_chapter_writer.py`, fixtures.

Tasks:

1. Implement accepted-source resolution from the Step 2 manifest to the exact accepted our_data.json and placement ledger.
2. Verify our_data.json, placement chapter Markdown, conflicts.json and omissions.json identity and hashes.
3. Group accepted PLACED blocks into coherent claim clusters per level-1 chapter, ordered by sheet range.
4. Reject UNRESOLVED and EXCLUDED_WITH_REASON blocks with S3-BLOCK-UNRESOLVED.
5. Emit one unit skeleton per claim cluster with unit_id, chapter_id, book_id, claims list and claim citations.
6. Preserve block boundaries; never merge blocks across sheets without a citation.
7. Return typed blockers for missing evidence, missing render, ambiguous range and unsupported structure.

Acceptance:

- Every cited block exists in the accepted ledger with matching source SHA-256.
- Devanagari, negation, digits and source dashes survive byte comparison.
- No AI, network, subprocess or source mutation occurs.
- Double run with fixed time is byte-identical except generated_at.

## 4. Wave 1B - four-phase pedagogical author

Owner: implementation agent B. Files: `step3/four_phase_author.py`, `step3/tests/test_four_phase_author.py`, schema fixtures.

Tasks:

1. Write each unit skeleton in the fixed order Trigger, Mechanism, Outcome, Exam Trap.
2. Enforce word bands: Trigger 45-60, Mechanism 130-190, Outcome 40-55, Exam Trap 40-55 words.
3. Never truncate a phase to fit; split overshoot units at a claim boundary.
4. Quote exact passage spans and cite block_id, sheet range and source SHA-256 after every quote.
5. Preserve dates, names, numbers, Devanagari and negation exactly; never paraphrase.
6. Generate the unit JSON contract with deterministic word counts and a fixed word counter.
7. Reject any invented claim, unknown block ID, missing citation or hash mismatch.
8. Provide a deterministic export writer using atomic writes and an allowlisted packet.

Acceptance:

- Every unit has exactly four phases in order with phases inside their bands.
- Every claim quotes byte-identical accepted source and cites a real block_id.
- Multi-book evidence stays separate.
- A tampered source or manifest fails closed.

## 5. Wave 1C - outcome/exam-trap auditor

Owner: implementation agent C. Files: `step3/outcome_exam_trap_auditor.py`, `step3/tests/test_outcome_exam_trap_auditor.py`, conflict fixtures.

Tasks:

1. Ground each Outcome in taught claims only; no promises of exam marks.
2. Ground each Exam Trap in an accepted Step 2 conflict or omission: date swap, territory confusion, causality reversal, negation drop, figure misread or number transposition.
3. Record trap_type and the exact source reading that makes the trap fail.
4. Carry every open Step 2 conflict touching the chapter into Unresolved Callouts with both exact readings and OPEN status.
5. Carry every omission into Unresolved Callouts with a typed reason; no silent omission.
6. Map conflicts to exam traps where a specific wrong pattern exists; otherwise record as unresolved callout only.
7. Reject any harmonized conclusion or chosen conflict winner.

Acceptance:

- Every open conflict appears as an exam trap or unresolved callout; none is silently resolved.
- Every trap maps to an exact source reading and a trap type.
- Every omission has a typed reason and evidence locator.
- Conflict and omission registers are mandatory, including empty declarations.

## 6. Wave 2 - word-count validation and architecture check

Owner: implementation agent D. Files: `step3/word_count_validator.py`, `step3/dash_scanner.py`, `step3/architecture_check.py`, tests.

Tasks:

1. Implement the fixed word counter: authored prose plus short quoted spans, hyphenated compound is one word.
2. Validate every phase band before export; fail with S3-WORD-COUNT-BREACH.
3. Implement the dash scanner: fail with S3-DASH-VIOLATION on any authored U+2013 or U+2014.
4. Report verbatim source dash occurrences separately by block_id and offset.
5. Verify four-phase order and phase completeness for every unit.
6. Verify byte-identical reruns over identical inputs except generated_at.
7. Wire validation into the export POST so no chapter is written on breach.

Acceptance:

- Boundary fixtures fail or pass exactly at 44/45/60/61, 129/130/190/191, 39/40/55/56.
- Single authored dash fails the build even when all else passes.
- Verbatim source exceptions appear in the scope report and do not fail the build.
- No innerHTML, outerHTML, insertAdjacentHTML or document.write in UI code.

## 7. Wave 3 - Independent validation and critique

Owner: producer runs producer checks; actual non-author validator and separate improvement critic inspect the exact artifacts. The producer cannot fill in either return.

1. Producer writes `validation/producer.json` with C3-01 to C3-12 verdicts, artifact hashes and NOT_RUN items.
2. A distinct actual session or person writes `validation/non_author.json` after inspecting the exact hashes. Role aliases and same-session reuse do not count.
3. A second distinct session or person writes `validation/improvement_critic.json` with objections and optional improvements. It cannot accept.
4. The producer records every disagreement and repair request. No silent edits.
5. Conflicts and omissions from Step 2 are carried into every chapter's Unresolved Callouts, including empty declarations.
6. Live smoke uses an Owner-accepted Step 2 handoff and a completed chapter. If no accepted handoff exists, record BLOCKED or NOT_RUN, not a pass.
7. Verify no Step 4 content was created.
8. Do not stop port 8089 while Step 2 jobs are active. Schedule any server deployment restart only after /api/jobs reports active=0 and queued=0.

Exit: every C3 criterion has an explicit verdict, every critical finding is reconciled or open, and the Step 4 gate remains held.

## 8. Wave 4 - Owner acceptance and Step 4 handoff

- Write the exact final hashes for chapter Markdown, unit JSON bundle, conflicts carry-forward and omissions carry-forward.
- Owner reviews the accepted artifact and writes `owner_acceptance.json` with accepted_by Owner, accepted_at, artifact SHA-256 and scope.
- Only after that record may state expose `owner_acceptance: ACCEPTED` and prepare a Step 4 handoff.
- Step 4 handoff names the exact JSON hash and explicitly lists unresolved conflicts, omissions and limitations. Do not claim factual completeness.
- No Step 4 writing occurs in this phase.

## 9. Speckit traceability

| Speckit requirement | GSD wave | Primary tests |
| --- | --- | --- |
| S3-A1 to S3-A6 accepted gate | 0, 3 | gate tamper, auth, bypass, input immutability |
| S3-B1 to S3-B8 four-phase pedagogy | 1A, 1B, 1C, 2 | phase order, word bands, quote byte-equality, invention detection, conflict carry |
| S3-C1 to S3-C4 zero-dash | 2 | dash scanner, scope report, fail-fast, byte preservation |
| S3-E1 to S3-E7 R2-065 gates | 3 | producer/non-author split, critic independence, C3 matrix, step hold |
| S3-F1 to S3-F8 API/UI/security | 3 | 403, 404, 409, 413, DOM, injection, dash scan |

Every requirement must map to one or more tests or a documented manual check before Wave 3 closes.

## 10. File ownership

| Owner | Files | Rule |
| --- | --- | --- |
| Acceptance contract | scoped Step 2 acceptance addition and tests | no Step 3 code; exact Owner action only |
| A | `step3/passage_to_chapter_writer.py`, its tests | no network, no AI, no edits to B files |
| B | `step3/four_phase_author.py`, its tests | no server or UI edits |
| C | `step3/outcome_exam_trap_auditor.py`, its tests | no final text writes; no secrets |
| D | `step3/word_count_validator.py`, dash scanner, architecture check, tests | no author edits; validation only |
| Validator | review artifacts only | read-only; no producer edits |
| Critic | critique artifact only | read-only; no acceptance |

No two writers edit the same file in one wave. Merge only at a wave gate.

## 11. Verification commands

```text
cd 'mppsc new nov'
python -m pytest step3/tests -q
python -m py_compile step3/passage_to_chapter_writer.py step3/four_phase_author.py step3/outcome_exam_trap_auditor.py step3/word_count_validator.py step3/dash_scanner.py step3/architecture_check.py step0/server.py
node --check extracted-step3-script.js
```

Additional checks:

- Auth 403 with no token or wrong Origin; valid token and origin 200.
- Traversal `..%2F` and absolute packet names 404.
- Word counts must be integers; boundary values 44, 45, 60, 61, 129, 130, 190, 191, 39, 40, 55, 56 tested.
- No secret, key, vault plaintext or absolute path in API, logs or UI.
- Zero U+2013 and U+2014 in authored Step 3 files; report verbatim source occurrences separately.
- No innerHTML, outerHTML, insertAdjacentHTML or document.write.
- Live smoke on one accepted handoff: hashes verify, acceptance remains PENDING_M4_REVIEW, non-author PENDING, Step 4 HELD.

## 12. Stage gates

| Gate | Required evidence | Stop condition |
| --- | --- | --- |
| G0 accepted Step 2 | accepted our_data.json, acceptance.json, manifest and hash match | absent or false means BLOCKED |
| G1 deterministic author | four-phase order, word bands, claim citations, conflict carry | any truncated phase or invented claim fails |
| G2 validation and dash | word-count bands, dash scanner fail-fast, byte-identical rerun | any authored dash or band breach fails |
| G3 non-author | distinct actual reviewer, exact artifact hash, C3-01 to C3-12 verdicts | absent means PENDING, not pass |
| G4 independent critic | distinct actual critic and hash | absent means PENDING, not pass |
| G5 Owner | owner_acceptance.json with exact hash bundle | absent keeps HELD_STEP4 |

Technical success cannot advance a gate. A high score cannot offset a critical source error or missing review.

## 13. Risks and mitigations

| Risk | Mitigation |
| --- | --- |
| Step 2 cannot emit is_accepted true | Wave 0 Owner-only acceptance contract; no Step 3 bypass |
| Writer paraphrases or invents source claims | byte-identical quote checks, invention detector, independent review |
| Phase truncation to meet word bands | split-on-overshoot rule; build fails before export |
| Authored em-dash or en-dash slips in | dash scanner fail-fast; verbatim exceptions reported separately |
| Conflict silently resolved in prose | Unresolved Callouts mandatory; trap must map to exact source reading |
| Huge chapter Markdown blocks the UI | paginated unit API; bounded excerpts; local file remains authoritative |
| Source dashes break the global invariant | preserve verbatim evidence and report separately; wrappers remain zero-dash |
| Review is self-attested by a role label | require distinct actual session and exact-hash evidence; PENDING otherwise |
| Restart during active Step 2 jobs | do not stop or restart 8089 until active=0; record deployment reason |
| Unrelated uncommitted edits are overwritten | preserve them; isolate Step 3 commits; reconcile before route/UI work |
| Path or secret leak | allowlists, resolved symlinks, output scrub, no raw prompt logs |

## 14. Rollback

- Step 3 files are additive. Remove `step3/` and the Step 3 nav block to roll back.
- Server changes are a single scoped route block; revert that block if auth, queue or Step 2 behavior regresses.
- Runtime Step 3 artifacts are evidence and are not deleted during rollback.
- Accepted Step 2 packets and Owner acceptance records are immutable; never roll them back by mutation.
- No rollback may reopen Step 4 without a new Owner decision.

## 15. Stop gate

Commit 09-SPEC.md and 09-PLAN.md only, together with the inspected tracking context. Present the plan, the accepted-handoff dependency and the ambiguity score 0.19. Wait for Owner approval before creating any `step3/` package, route, UI block or test. Do not stop port 8089 while Step 2 work is active.
