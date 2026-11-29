# Step 2 Source Placement - GSD Wave Plan and Speckit Tasks

Status: PROPOSED, PLAN-ONLY. No Step 2 implementation may start before Owner approval of 08-SPEC.md and this plan.
Target branch: arena/deepai-master-factory. Target folder: mppsc new nov/step2 plus scoped Step 0 server and UI integration.
Planning authority: R2-065 Stage 2 criteria and the existing Owner gate remain authoritative. GSD waves and Speckit traceability are planning aids, not acceptance.

## 0. Preconditions

- Owner approves 08-SPEC.md, including the accepted-handoff location, external-disclosure rule and weighted ambiguity score 0.19.
- An Owner-accepted Step 1 handoff exists with skeleton.is_accepted_toc true, acceptance_status ACCEPTED_M4 and valid four-hash binding.
- At least one Step 0 book has COMPLETED book.md, pages.json and figures.json with matching source SHA-256.
- Remaining Step 0 jobs are allowed to finish. Do not stop, restart or reconfigure port 8089 while /api/jobs reports active or queued work. Any deployment restart waits for active=0 and a recorded reason.
- Baseline checks pass: current Step 1 tests, py_compile, Node syntax check, auth/origin smoke and zero-dash scan.
- Unrelated worktree edits are not bundled into Step 2. Current step0/index.html and step0/server.py edits must be reconciled or preserved separately before route or UI work.
- No paid model key, paid fallback, source upload without consent, or Step 3 content is permitted.

## 1. Wave map

| Wave | Work | Parallel? | Exit gate |
| --- | --- | --- | --- |
| 0 | Owner acceptance contract, schemas, fixtures, fake routers, security harness | no | gate and payloads frozen; no production code |
| 1A | passage_collector.py and lossless tests | with 1B | exact reconstruction and typed blockers pass |
| 1B | ourdata_builder.py, registers, export and tests | with 1A | lossless JSON, conflicts and omissions complete |
| 2A | AI lane service, free API gate and IDE bridge wiring | after 1B schema | advisory-only lane returns tested |
| 2B | Step 2 service and /api/step2/* routes | after 1A/1B | auth, origin, gate, lock and payload tests pass |
| 2C | '2 Source placement' three-column UI | after 2B contract frozen | browser smoke, no forbidden DOM, gate disabled correctly |
| 3 | Producer validation, non-author validation, improvement critic, conflict register, live smoke | after 2B/2C | actual independent returns or explicit PENDING |
| 4 | Owner acceptance of exact hash and Step 3 handoff | after 3 | Owner record accepted; Step 3 unblocked only by Owner |

Execution order: Wave 0, then 1A and 1B in parallel, then 2A after the 1B schema is frozen, then 2B, then 2C, then 3, then 4. No later wave may edit an earlier wave's frozen contract without a recorded Owner decision.

## 2. Wave 0 - gate, contracts and fixtures

Owner: contract implementer. Reviewer: Owner for the acceptance rule only. No Step 2 pipeline code.

### 0.1 Accepted Step 1 handoff

- If Step 1 lacks an Owner-only acceptance mechanism, add the smallest possible local acceptance action before Step 2 work. It must require an explicit Owner confirmation, write an immutable accepted skeleton, toc.json, manifest.json and acceptance.json, and bind the original manifest, original skeleton, accepted copy, toc and toc evidence by SHA-256.
- The action must not flip fields in the original Step 1 packet and must not be callable by an AI, a role alias or an unauthenticated request.
- Define runtime/step1/accepted/<accepted_sha256>/ as the only Step 2 input location. Reject symlinks, relative traversal and files outside it.
- Test false, missing, string true, integer 1, tampered manifest, tampered skeleton, stale accepted copy and a same-size hash change.

### 0.2 Schemas and failure codes

- Freeze `step2.block.v1`, `step2.passage.v1`, `step2.ourdata.v1`, `step2.validation.v1`, `step2.critique.v1` and `step2.acceptance.v1`.
- Freeze the typed errors from 08-SPEC.md, especially STEP1_NOT_ACCEPTED, STEP0_EVIDENCE_MISSING, BLOCK_RECONSTRUCTION_FAILED, EXTERNAL_DISCLOSURE_NOT_APPROVED and STEP3_HELD.
- Freeze the chapter Markdown header and provenance block. No source text is altered by the wrapper.

### 0.3 Fixtures

- Accepted skeleton fixture with a COVERED level 1 to level 4 chain, one GAP, one LEGACY_REFERENCE and one AI_DRAFT.
- Rejected skeleton fixtures for every gate failure.
- Step 0 fixture with sheet markers, exact Devanagari text, a table block, a figure token, a null printed label, a missing page and a page render.
- Conflict fixture with two books giving different dates for one topic.
- Long-block and prompt-injection fixtures. Build forbidden dash characters with chr() in tests so the authored fixture file stays zero-dash.

### 0.4 Harness

- Fake free router that returns canned ID-only maps and never opens a network socket.
- Fake chat_message.py that records args and returns a controlled target list.
- Auth/origin/traversal harness reused from Step 1 tests.
- Dash scanner with separate authored and verbatim-source scopes.
- Performance fixture for a 400-page book and a bounded node response.

Exit: all fixtures parse; the rejected fixtures fail for the intended typed reason; no production step2 module exists yet.

## 3. Wave 1A - deterministic passage collector

Owner: implementation agent A. Files: `step2/passage_collector.py`, `step2/tests/test_passage_collector.py`, fixtures.

Tasks:

1. Implement accepted-source resolution from source_map.md_rel to the exact Step 0 run.
2. Verify source PDF, book.md, pages.json and figures.json identity and hashes.
3. Parse sheet markers, source comments, anchors, figure tokens and text blocks.
4. Classify paragraph, heading, list item, table block, caption and footnote using deterministic local rules only.
5. Assign stable block IDs and exact raw_text_sha256 values.
6. Compute page_text_sha256 and reconstruction_sha256 and fail on mismatch.
7. Attach page-render metadata only from figures.json; label it PAGE_RENDER.
8. Return typed blockers for missing evidence, missing render, ambiguous range and unsupported structure.

Acceptance:

- All selected blocks reconstruct exactly.
- Devanagari, negation, digits and source dashes survive byte comparison.
- A table is one exact table block, not rewritten cells.
- No AI, network, subprocess or source mutation occurs.
- Double run with fixed time is byte-identical except generated_at.

## 4. Wave 1B - OurData builder and registers

Owner: implementation agent B. Files: `step2/ourdata_builder.py`, `step2/tests/test_ourdata_builder.py`, schema fixtures.

Tasks:

1. Map each block to the deepest accepted COVERED node whose sheet range covers it.
2. Build one placement per block; aggregate ancestors by IDs without duplicating text.
3. Build claim IDs, exact mention indexes, table entries and verified figure refs.
4. Detect open conflicts from differing exact readings; never choose a winner.
5. Record every unplaced selected block and every uncovered accepted node in omissions.
6. Write our_data.json with PENDING_M4_REVIEW, is_accepted false, independent_acceptance PENDING, owner_acceptance PENDING and HELD_STEP3.
7. Write chapter placement Markdown and a manifest binding every file.
8. Reject any AI-suggested text field, unknown ID, missing block or hash mismatch.
9. Provide a deterministic export writer using atomic writes and an allowlisted packet.

Acceptance:

- Every selected block is PLACED, EXCLUDED_WITH_REASON or UNRESOLVED exactly once.
- Every COVERED node has a placement or an explicit omission.
- Multi-book evidence stays separate.
- Conflict and omission registers are mandatory, including empty declarations.
- A tampered source or manifest fails closed.

## 5. Wave 2A - Dual-lane AI service

Owner: implementation agent C. Files: `step2/ai_lane.py`, `step2/tests/test_ai_lane.py`, possibly a small scoped addition to `step0/free_model_router.py` only if a Step 2-specific selector field is required.

Lane A:

- Reuse `free_model_router.route_free_completion` and the encrypted vault.
- Accept only verified free selectors. Reject paid, unpriced and dead models without fallback.
- Default to no external source disclosure. Require a per-run acknowledgement before source excerpts are sent.
- Send bounded node/block excerpts and the approved Step 2 prompt; never send the original PDF or full book.
- Record provider, model, cost_verified, latency and a nonsecret status. Never record the key or full prompt.

Lane B:

- Reuse the committed `step0/ide_bridge.py` and the fixed chat tool contract.
- Add a Step 2 dispatch function only after the bridge contract test passes.
- Mode file writes the prompt and stops. Draft and send require a valid target and explicit user mode.
- No shell, arbitrary executable or free-form target.

Parser:

- Accept only `{block_id, node_id, confidence, rationale, lane}` proposals.
- Reject unknown IDs, duplicate IDs, nonnumeric confidence, replacement text, HTML, scripts and oversized output.
- Store proposals separately. No deterministic placement is overwritten without explicit apply_ai_maps true.

Acceptance:

- Fake router verifies no network and correct free-only behavior.
- Missing acknowledgement causes no call.
- Fake chat tool verifies list-targets, draft and send argument arrays.
- Lane disagreement creates a review item, not a silent edit.

## 6. Wave 2B - Step 2 service and API

Owner: implementation agent D. Files: `step2/service.py`, `step2/tests/test_service.py`, `step2/tests/test_server_step2.py`, scoped route block in `step0/server.py`.

Tasks:

1. Add a Step2Service with a non-blocking build/export lock, typed busy error and atomic writes.
2. Add state, tree, node pagination, build, ai-map, ide-dispatch, model-options, target-list, export and packet-file handlers.
3. Reuse the existing auth(), X-Step0-Token and Origin checks without exception.
4. Return only relative hashes, counts and allowlisted names. No absolute paths and no full source text in state.
5. Enforce gate and payload limits before touching evidence.
6. Make export a POST. A GET must not mutate an artifact.
7. Return 400 for typed input/gate errors, 403 for auth/origin, 404 for unknown file/node, 409 for busy and 413 for oversized body.

Acceptance:

- Unauthorized, wrong-origin and traversal requests fail.
- Accepted gate false returns STEP1_NOT_ACCEPTED and writes nothing.
- Build lock concurrency returns 409 without partial files.
- State never leaks source paths or secrets.
- Every API response keeps acceptance false and Step 3 HELD.

## 7. Wave 2C - UI

Owner: implementation agent E. File: `step0/index.html` plus minimal CSS. No new framework, no CDN, no external font.

Tasks:

1. Activate the existing '2 Source placement' nav item only when an accepted handoff exists.
2. Add a three-column desktop layout and a one-column mobile layout.
3. Left: accepted subtopic tree with coverage, gap, legacy and conflict badges.
4. Center: multi-book placement table with exact excerpts, sheet ranges, printed labels, hash prefixes, table/figure links and conflict flags.
5. Right: Lane A model and consent control, Lane B target and mode control, producer/non-author/critic states, conflict and omission counts, export links.
6. Use textContent or DOM builders only. Source text is never inserted as HTML.
7. Show PENDING_M4_REVIEW, PENDING non-author and HELD_STEP3 prominently. Do not add an accept button.
8. Keep the existing Step 0/Step 1 views and styles intact.

Acceptance:

- Gate banner and disabled controls when Step 1 is not accepted.
- Browser fixture shows one placement in two books with a conflict flag.
- Keyboard navigation and mobile layout work.
- No forbidden DOM APIs, no external assets, no secrets.

## 8. Wave 3 - Independent validation and critique

Owner: producer runs producer checks; actual non-author validator and separate improvement critic inspect the exact artifacts. The producer cannot fill in either return.

1. Producer writes `validation/producer.json` with C2-01 to C2-12 verdicts, artifact hashes and NOT_RUN items.
2. A distinct actual session or person writes `validation/non_author.json` after inspecting the exact hashes. Role aliases and same-session reuse do not count.
3. A second distinct session or person writes `validation/improvement_critic.json` with objections and optional improvements. It cannot accept.
4. The producer records every disagreement and repair request. No silent edits.
5. `conflicts.json` and `omissions.json` are populated, including empty declarations.
6. Live smoke uses an Owner-accepted skeleton and a completed Step 0 book. If no accepted skeleton exists, record BLOCKED or NOT_RUN, not a pass.
7. Verify no Step 3 prose, image or SVG was created.
8. Do not stop port 8089 while Step 0 jobs are active. Schedule any server deployment restart only after `/api/jobs` reports active=0 and queued=0.

Exit: every C2 criterion has an explicit verdict, every critical finding is reconciled or open, and the Step 3 gate remains held.

## 9. Wave 4 - Owner acceptance and Step 3 handoff

- Write the exact final hashes for our_data.json, placement Markdown, conflicts.json and omissions.json.
- Owner reviews the accepted artifact and writes `owner_acceptance.json` with accepted_by Owner, accepted_at, artifact SHA-256 and scope.
- Only after that record may state expose `owner_acceptance: ACCEPTED` and prepare a Step 3 handoff.
- Step 3 handoff names the exact JSON hash and explicitly lists unresolved conflicts, omissions and limitations. Do not claim factual completeness.
- No Step 3 writing occurs in this phase.

## 10. Speckit traceability

| Speckit requirement | GSD wave | Primary tests |
| --- | --- | --- |
| S2-A1 to S2-A6 accepted gate | 0, 2B, 3 | gate tamper, auth, bypass, input immutability |
| S2-B1 to S2-B9 lossless collection | 1A | reconstruction, Unicode, table, figure, dispositions, determinism |
| S2-C1 to S2-C10 OurData | 1B | exact text, multi-book, conflicts, omissions, manifest |
| S2-D1 to S2-D8 dual lanes | 2A | fake router, consent, fake chat, parser, no secrets |
| S2-E1 to S2-E8 R2-065 gates | 3 | producer/non-author split, critic independence, C2 matrix, step hold |
| S2-F1 to S2-F9 API/UI/security | 2B, 2C | 403, 404, 409, 413, DOM, injection, dash scan |

Every requirement must map to one or more tests or a documented manual check before Wave 3 closes.

## 11. File ownership

| Owner | Files | Rule |
| --- | --- | --- |
| Acceptance contract | scoped Step 1 acceptance addition and tests | no Step 2 code; exact Owner action only |
| A | `step2/passage_collector.py`, its tests | no network, no AI, no edits to B files |
| B | `step2/ourdata_builder.py`, its tests | no server or UI edits |
| C | `step2/ai_lane.py`, its tests | no final text writes; no secrets |
| D | `step2/service.py`, server route block, API tests | one route block only; preserve unrelated edits |
| E | `index.html` Step 2 block and CSS | no Step 1 logic changes |
| Validator | review artifacts only | read-only; no producer edits |
| Critic | critique artifact only | read-only; no acceptance |

No two writers edit the same file in one wave. Merge only at a wave gate.

## 12. Verification commands

```text
cd 'mppsc new nov'
python -m pytest step2/tests -q
python -m py_compile step2/passage_collector.py step2/ourdata_builder.py step2/ai_lane.py step2/service.py step0/server.py
node --check extracted-step2-script.js
```

Additional checks:

- Auth 403 with no token or wrong Origin; valid token and origin 200.
- Traversal `..%2F` and absolute packet names 404.
- `include_ai` and `apply_ai_maps` must be JSON booleans, not strings.
- No secret, key, vault plaintext or absolute path in API, logs or UI.
- Zero U+2013 and U+2014 in authored Step 2 files; report verbatim source occurrences separately.
- No innerHTML, outerHTML, insertAdjacentHTML or document.write.
- Live smoke on one accepted skeleton: hashes verify, acceptance remains PENDING_M4_REVIEW, non-author PENDING, Step 3 HELD.

## 13. Stage gates

| Gate | Required evidence | Stop condition |
| --- | --- | --- |
| G0 accepted Step 1 | accepted skeleton, toc.json, acceptance.json and manifest four-hash match | absent or false means BLOCKED |
| G1 deterministic producer | reconstruction, placement totals, conflicts, omissions, manifest | any silent drop or hash mismatch fails |
| G2 non-author | distinct actual reviewer, exact artifact hash, C2-01 to C2-12 verdicts | absent means PENDING, not pass |
| G3 independent critic | distinct actual critic and hash | absent means PENDING, not pass |
| G4 Owner | owner_acceptance.json with exact hash | absent keeps HELD_STEP3 |

Technical success cannot advance a gate. A high score cannot offset a critical source error or missing review.

## 14. Risks and mitigations

| Risk | Mitigation |
| --- | --- |
| Step 1 cannot emit is_accepted_toc true | Wave 0 Owner-only acceptance contract; no Step 2 bypass |
| Source text leaks to a free API | Disclosure off by default; per-run acknowledgement; Lane B preferred |
| AI invents or rewrites text | ID-only proposal parser; deterministic source copy; explicit apply; independent review |
| Huge OurData JSON blocks the UI | paginated node API; bounded excerpts; local file remains authoritative |
| Source dashes break the global invariant | preserve verbatim evidence and report it separately; wrappers remain zero-dash |
| Figure tokens are mistaken for illustrations | label page renders; never infer illustration coverage |
| Review is self-attested by a role label | require distinct actual session and exact-hash evidence; PENDING otherwise |
| Restart during active Step 0 jobs | do not stop or restart 8089 until active=0; record deployment reason |
| Unrelated uncommitted edits are overwritten | preserve them; isolate Step 2 commits; reconcile before route/UI work |
| Path or secret leak | allowlists, resolved symlinks, output scrub, no raw prompt logs |

## 15. Rollback

- Step 2 files are additive. Remove `step2/` and the Step 2 nav block to roll back.
- Server changes are a single scoped route block; revert that block if auth, queue or Step 1 behavior regresses.
- Runtime Step 2 artifacts are evidence and are not deleted during rollback.
- Accepted Step 1 packets and Owner acceptance records are immutable; never roll them back by mutation.
- No rollback may reopen Step 3 without a new Owner decision.

## 16. Stop gate

Commit 08-SPEC.md and 08-PLAN.md only, together with the already inspected `ide_bridge.py` tracking fix. Present the plan, the accepted-handoff dependency and the ambiguity score 0.19. Wait for Owner approval before creating any `step2/` package, route, UI block or test. Do not stop port 8089 while Step 0 work is active.
