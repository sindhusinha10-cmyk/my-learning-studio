# Step 1 Book Structure - GSD Wave Plan

Status: PROPOSED, PLAN-ONLY. No implementation may start before Owner approval of this wave plan.
Target branch: arena/deepai-master-factory. Target folder: mppsc new nov/step1 plus scoped Step 0 additions.

## 0. Preconditions
- Phase 6.2 committed: server queue, retry, vault, AI review, UI.
- Owner approves this plan and the 07-SPEC ambiguity register.
- A completed Modern History Step 0 book exists with book.md and pages.json.
- No paid model key is used; vault may stay locked.
- Baseline checks: current Step 0 tests, git status clean, no runtime files staged.

## 1. Wave map
| Wave | Work | Parallel? | Exit gate |
|---|---|---|---|
| 0 | Fixtures, schema, security harness, nodash helper | no | golden inputs and test commands fixed |
| 1A | toc_extractor.py plus unit/golden tests | with 1B | deterministic JSON matches goldens offline |
| 1B | skeleton_builder.py plus merge/legacy/AI tests | with 1A | schema-valid tree, no auto-accept |
| 2A | server.py /api/step1/* routes | after 1A/1B | auth/origin/path tests pass |
| 2B | index.html '1 Book structure' tab | after 2A contract is frozen | keyboard tree, coverage panel, matrix render |
| 3 | tests, security, nodash, live Modern History smoke | after 2A/2B | all checks green and evidence saved |
| 4 | export packet and Researcher2 review handoff | after 3 | PENDING_M4_REVIEW packet with hashes |

## 2. Wave 0 - fixtures and contracts
Owner: one DeepSeek subagent. Files: step1/tests/fixtures/, step1/SCHEMA.md, step1/tests/test_contract.py. No production code.
- Capture three fixtures: normal TOC, heading without sheets, corrupted/missing pages.
- Freeze JSON schemas for extract, skeleton, state and export.
- Define bounded API payloads and error codes.
- Add a no-network test harness and the no-dash scan command.
Exit: pytest collects fixtures; schema files reviewed; no Step 1 runtime writes.

## 3. Wave 1A - deterministic TOC extractor
Owner: subagent A. File: mppsc new nov/step1/toc_extractor.py, tests/test_toc_extractor.py.
- Parse book.md headings, sheet markers and source comments.
- Join pages.json by sheet; preserve printed_label null.
- Emit schema-valid toc.json with counts and blockers.
- No AI, no network, no source modification.
Acceptance: fixtures pass; double run with --fixed-time is byte-identical; malformed sheet raises a typed blocker.

## 4. Wave 1B - skeleton builder
Owner: subagent B. File: mppsc new nov/step1/skeleton_builder.py, tests/test_skeleton_builder.py.
- Merge extracts into levels 1-4 with stable content ids.
- Attach source_map entries and explicit GAP nodes.
- Import legacy Modern History only as LEGACY_REFERENCE; is_accepted=false.
- Optional free-model draft via route_free_completion; label every suggestion [AI_SKELETON_DRAFT_UNVERIFIED].
Acceptance: schema and cycle tests pass; shuffled input keeps ids; no legacy acceptance; no key in output.

## 5. Wave 2A - API routes
Owner: subagent A (backend). File: mppsc new nov/step0/server.py plus step1/service.py if needed.
- GET /api/step1/state, GET /api/step1/node/<id>, GET /api/step1/export.
- POST /api/step1/build and POST /api/step1/ai-draft.
- Reuse auth(), X-Step0-Token and Origin checks; bounded JSON; no path traversal.
- Return only relative source refs and pending acceptance.
Acceptance: 401 without token, 403 wrong origin, 400 invalid payload, 404 unknown node, 409 concurrent build.

## 6. Wave 2B - UI
Owner: subagent B (UI, DeepSeek; Claude Haiku is unavailable because Claude is not authenticated). File: mppsc new nov/step0/index.html plus minimal CSS.
- Activate nav item '1 Book structure' (currently inactive).
- Left collapsible Word-style tree; right source coverage panel and coverage/gaps matrix.
- Buttons: Build skeleton, optional AI draft, Export packet. No secrets or passphrase in this tab.
- Use textContent and E(); keyboard support; mobile single column.
Acceptance: node --check; no forbidden DOM APIs; tree opens and source links resolve; zero-dash scan.

## 7. Wave 3 - verification
Owner: subagent C (review only) plus Owner gate.
- Run: pytest step1/tests -q; py_compile; node --check; nodash scan; secret grep; auth tests.
- Live smoke on one Modern History book: verify chapter count >0, source maps exist, PENDING_M4_REVIEW, no auto-accepted TOC.
- Save commands and output under .planning/phases/07-step1-book-structure/evidence/ (nonsecret).
Exit: every requirement S1-A1..S1-Q4 has a pass artifact or a documented blocker.

## 8. Wave 4 - export and M4 review
Owner: DeepSeek subagent plus Researcher2 independent review.
- Export manifest.json, skeleton.json, coverage.md, GAPS.md with sha256.
- Clear the Step 0 runtime dependency: packet must open in a clean directory.
- Researcher2 verifies hierarchy, source ranges and gaps; records pass/fail and dissent.
- Owner approval is bound to the manifest hash; until then is_accepted_toc=false and Step 2 is blocked.

## 9. File ownership and conflict rules
- 1A owns toc_extractor.py and its tests.
- 1B owns skeleton_builder.py and its tests.
- 2A owns server.py route block and API tests.
- 2B owns index.html Step 1 block and CSS.
- No agent edits another agent's file in the same wave; merge at the wave gate.
- Runtime, secrets.enc, .cache, work/ and tools/chat_message.py are never staged.

## 10. Acceptance commands
```
cd 'mppsc new nov'
python -m pytest step1/tests -q
python -m py_compile step1/toc_extractor.py step1/skeleton_builder.py step0/server.py
node --check extracted-step1-script.js
python ../tools/nodash.py step1 step0/index.html step0/server.py
```
Live smoke must also verify GET /api/step1/state returns PENDING_M4_REVIEW and no secret material.

## 11. Risks and mitigations
| Risk | Mitigation |
|---|---|
| TOC extraction invents structure | Require source_map or GAP; golden tests |
| Legacy auto-promotion | Hard LEGACY_REFERENCE status and owner gate |
| AI cost or key leak | Free-only router, vault locked default, scrub tests |
| Large MD blocks the UI | Paginated API and collapsed tree; no full DOM injection |
| Queue/API regression | Existing Phase 6.2 tests before and after routes |
| Missing corpus | Visible gap, never fabricate; M4 blocker list |

## 12. Rollback
- Step 1 files are additive; remove step1/ and the Step 1 nav block to roll back.
- server.py changes are isolated route handlers; revert the single commit if auth or queue tests regress.
- Exported packets are immutable evidence; do not delete during rollback.

## 13. Stop gate
Commit 07-SPEC.md and 07-PLAN.md only. Present the plan summary and ambiguity score 0.17. Wait for Owner approval before any Wave 1 subagent is spawned.