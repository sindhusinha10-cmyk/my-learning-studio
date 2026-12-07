# MPPSC Factory: Master Pipeline Plan, Status, and Gaps

Owner: honey singh (Akshat). Branch: `arena/deepai-master-factory`.
Last updated: 2026-12-07. Maintained by the Qwen lane (Perch Desktop).
Typography rule: zero U+2013 and zero U+2014 in this file. ASCII hyphens only.

This document is the single handover for any agent that picks this work up. It records
what the Owner asked for, how we understood it, what we planned, what is actually done
with evidence, what we got wrong, what is still missing, and the exact pipeline any
agent can run from the backend without skipping a step.

---

## 1. What the Owner asked for (in the Owner's own terms)

Collected from this thread, in order. These are the requirements, not our summary of them.

1. Read `AGENTS.md`, `STARTER-GUIDE.txt`, and `work/coordination-v1/DEEPAI-MASTER-EXECUTION-PLAN.txt` before any work.
2. Work only on branch `arena/deepai-master-factory`. Pull with `--rebase` first.
3. Strictly zero U+2013 and U+2014 anywhere.
4. Never auto-accept Owner gates (`Step 1 accept_toc`, `Step 5 sign-off`).
5. Never print or commit raw API keys or PATs.
6. Build `tools/perchance_image.mjs`: Playwright Edge tool that drives
   `https://perchance.org/ai-text-to-image-generator` through `#outputIframeEl`,
   sets Art Style (default `Painted Anime`), clicks Generate, saves to `--out`.
7. Add a Step 4 Image Prompt Manager to `Step4View.jsx` plus backend:
   an "All Image Prompts" drawer, 20-prompt batches up to 100 per step, saved
   automatically; each prompt has Copy (green tick), Done / Attach Image (unlocks the
   next prompt), and Generate via Perchance or Cloudflare; plus a Dynamic Arena / Flow
   Prompt button that regenerates one comprehensive prompt for only the rejected or
   missing images (camera angle, Indian-style anime for persons, clearest info layout,
   paired inline SVG plus `sr-only` context).
8. Coordinate with `deepai-legion` and `chief` through `work/coordination-v1/data/mail/`,
   finish Step 1 `skeleton_builder.py` parenting, then run Modern History Steps 1 to 5
   end to end with per-step validation, testing, and Allure HTML reports, fixing and
   retrying on any failure.
9. Verify with `npm run build` (commit `frontend/dist/`), `pytest`, and
   `tools/nodash.py "mppsc new nov"`. Commit with a `[qwen]` prefix and push.
10. Deploy subagents to understand the folders; check all commits of chief1, chief2 and
    researcher2 properly.
11. DeepAI free models are unmetered and may be used as subagents for steps, validation,
    or testing as needed. Vault `secrets.enc` unlocks with `akshay` / `mayank` / `jabalpur`.
12. Duck AI plus pywin lets DeepAI download and create images. Plan all of it properly.
13. Three-subagent image architecture: one creates images, one writes prompts and feeds
    the creator, one records the work for Flow AI through omni comprehensive prompts.
    Save 20 image prompts as one omni prompt. Plan the worst case too.
14. Every approval must be made by a dedicated subagent that checks and approves or
    disapproves. We want proper user stories with detailed acceptance criteria per step,
    then testing with detailed positive and negative test cases. Any bug found: fix it,
    create a story, re-test, repeat until 90 percent is accepted and passed.
15. Complete the whole webapp with Modern History run step by step, each with its own
    report, testing and validation. One step is done only when it has 90 percent or more
    of its testing and validation passing, then the next step. Each step needs proper
    sub-steps. One single pipeline, with AI integration as needed, and one single
    pipeline to perform each kind of testing and validation.
16. UI must be redesigned properly with full functionality, easy and proper pipelines,
    animations, AI integration or deterministic where appropriate, things happening one
    by one. If DeepAI works without UI through the backend, the UI must update
    automatically with all reports.
17. Check for security issues in AVD caused by our work. Check why a security issue
    happened in Chief1's commits.
18. Document our understanding and work somewhere so other AIs understand. Have a folder
    to log the whole journey, and share future work there too.
19. Share all MD files, do not put them in gitignore.
20. Economy and Polity: complete Step 0, then validation and testing, then Step 1 and
    validation and testing, and so on. Polity Step 0 was done by the Owner.
21. If any blockers appear, deploy a subagent to fix them. If approval is needed, use a
    free model or our own intelligence as a critic subagent. Every step needs critic
    testing so a student understands and gets proper storytelling as in History Connect
    or Bookstawa.
22. Proper SVG and image explanation is a key requirement, together with storytelling.
23. Legion created a folder structure. Give input or sync and continue.
24. Do not repeat the same stuck loop and waste tokens.
25. Create a detailed MD file of what we planned, what we did, and what we missed, plus a
    dedicated proper pipeline any agent can run from the backend without skipping
    anything. Commit everything.

---

## 2. Our understanding (the interpretation we worked to)

These are the readings we acted on. Where an interpretation turned out wrong, it is
marked WRONG and corrected in section 6.

1. The book is a static, print safe HTML publication with a PDF proof, teaching complete
   with JavaScript disabled, every claim traceable to an inspected source page.
2. "Done" means a step's own validation and testing both pass at 90 percent or more, not
   that a build command exited zero. A step that builds but maps nothing to sources is
   not done.
3. Owner gates are absolute. An agent may prepare, report, and recommend, but only the
   Owner clicks Accept TOC and Final Sign-Off. Any agent that flips these is wrong by
   construction.
4. A validator is not trusted because it returns `ok: True`. It is trusted when its own
   numbers support that verdict. This reading came late, after the 1.1 percent incident
   (section 6), and is now enforced in code.
5. Generated imagery is illustration, never evidence. Every image needs a provenance
   record, and every visual needs an accessible text twin.
6. Storytelling is a hard requirement, not decoration: documentary narrative flow
   (History Connect plus Khabargaon Alif Laila style) paired with Bookstawa frame based
   clarity, opening on real stakes, then backstory, turning point, mechanism, and
   consequence, with dated current affairs kept separate from historical narrative.
7. The pipeline, not a chat session, is the unit of work. A run must be reproducible from
   the backend by any agent, with the same gates, the same scoring, and the same reports.
8. `runtime/` is gitignored by design, so anything another machine must see has to be
   published into a tracked path. This was learned the hard way (section 6).

---

## 3. What is actually done (with evidence)

Every line below was verified, not remembered. Evidence is a file path, a commit, or a
command result.

### 3.1 Pipeline and gates

| Item | State | Evidence |
| :--- | :--- | :--- |
| Single pipeline runner, Steps 0 to 5 | BUILT | `mppsc new nov/pipeline_runner.py`, 1078 lines, `PipelineRunner` with `run_step0`..`run_step5` |
| 90 percent step gate | BUILT | `PIPELINE_MIN_SCORE = 90.0`, `PILLAR_MIN_SCORE = 90.0` |
| Retry and redo mechanism | BUILT | `MAX_REDO_ATTEMPTS = 3`, `MAX_GLOBAL_RETRIES = 10` |
| Validator credibility guard | BUILT | `mppsc new nov/step1/validator_guard.py`, wired through `PipelineRunner._guard` |
| Per-step critic (storytelling plus SVG rubric) | BUILT | `mppsc new nov/step4/step_critic.py`, `_critic` in the runner |
| Per-step report pillars persisted for the UI | BUILT | `_persist_pillars`, writes `runtime/reports/subjects/<slug>/stepN/` |
| Owner gate stop, never auto accept | BUILT | `run_step1` and `run_step5` return `OWNER_GATE_REQUIRED` |
| Backend routes | BUILT | `POST /api/pipeline/run`, `GET /api/pipeline/latest` in `step0/server.py` |

### 3.2 Step 0 (intake, OCR, MD)

| Item | State | Evidence |
| :--- | :--- | :--- |
| Catalog | 229 books | `runtime/step0/catalog.json` |
| MD ready | 226 of 229 | `runtime/step0/book_md_index.json` |
| Canonical MD copies tracked in git | 226 files | `mppsc new nov/book_md/*.md` plus `MANIFEST.json` |
| MD materialised beside source PDFs | 226 files | `mppsc new nov/tools/materialize_book_md.py`, run and committed |
| Same-stem discovery working | 221 discovered | `discover_preconverted` after materialisation |
| Dash sanitiser for generated MD | BUILT | `mppsc new nov/step0/dash_sanitizer.py`, 14 tests |
| Step 0 test suite | 125 passed, 3 skipped | `python -m pytest step0 -q` |

Books per subject (catalog): economy 137, polity 41, modern-history 27, ancient-history 12,
medieval-history 6, language 4, exam 2. There is no 254 book set; the 137 economy figure is
the real one.

### 3.3 Step 1 (TOC and skeleton)

| Item | State | Evidence |
| :--- | :--- | :--- |
| Skeleton builder plus TOC extractor | BUILT | `step1/skeleton_builder.py`, `step1/toc_extractor.py` |
| Era re-parenting of the 9 Owner flagged moves | DONE | `step1/era_parenting.py`, report at `work/step1-artifacts/avd/parenting_report.json` |
| Coverage and gap checks are real gates | FIXED | `COVERAGE_MIN_PCT = 90.0`, `GAP_SHARE_MAX_PCT = 10.0` in `step1/service.py` |
| Step 1 test suite | 76 passed | `python -m pytest step1 -q` |
| Modern History skeleton | 10277 nodes, 117 covered, 10140 gaps | `runtime/step1/skeleton.json` |

### 3.4 Step 2 (evidence placement)

| Item | State | Evidence |
| :--- | :--- | :--- |
| Real Step 2 in the pipeline | BUILT | stages Step 0 evidence per book, per-book build, encrypted skip |
| BookState lag workaround | BUILT | documented `book_state_db_path` override, Owner record still the only gate |
| Modern History result | 26 of 27 books built | 27th is the encrypted Vision source, excluded by design |
| Subject our_data | 51 MB | `runtime/step2/subject/our_data.json` |

### 3.5 Step 4 (images, assembly)

| Item | State | Evidence |
| :--- | :--- | :--- |
| Perchance image tool | BUILT, live smoke NOT_RUN | `tools/perchance_image.mjs`; Owner declined the network action |
| Image Prompt Manager backend | BUILT | `step4/image_prompts.py`, 20 per batch, 100 cap, copy/done/reject, arena prompt |
| Image prompt routes | BUILT | `/api/step4/image-prompts*` in `step0/server.py` |
| All Image Prompts drawer | BUILT | `Step4View.jsx` |
| Pipeline tracker UI with animations | BUILT | `Step4View.jsx`, framer motion, screenshot verified on port 8089 |
| Step 4 test suite | 35 passed | includes 9 image prompt tests |

### 3.6 Stories, acceptance criteria, tests

| Item | State | Evidence |
| :--- | :--- | :--- |
| Image prompt stories | 8 stories, 12 ACs, 19 TCs | `testing/stories/STEP4-IMAGE-PROMPTS-STORIES-AC-TESTS.md` |
| Pipeline runner stories | 5 stories, 9 ACs, 10 TCs | `testing/stories/PIPELINE-RUNNER-STORIES-AC-TESTS.md` |
| Era parenting stories | 4 stories, 6 ACs, 8 TCs | `testing/stories/STEP1-ERA-PARENTING-STORIES-AC-TESTS.md` |
| Storytelling AC spec | 18 ACs from the teaching manuals | `testing/stories/STORYTELLING-STYLE-AC-SPEC.md` |
| Step 3 storytelling stories | 11 stories, 18 TCs | `testing/stories/STEP3-STORYTELLING-STORIES-AC-TESTS.md` |

### 3.7 Live gate state (verified 2026-12-07)

| Subject | Step 0 | Step 1 | Next |
| :--- | :--- | :--- | :--- |
| modern-history | PASSED | PASSED | step3 |
| polity | PASSED | PASSED | step2 |
| economy | PASSED | PASSED | step2 |
| ancient-history | READY | LOCKED | step0 |
| medieval-history | READY | LOCKED | step0 |
| language, exam, geography, science, other | READY | LOCKED | step0 |

Important caveat: the Step 1 PASSED above is the gate's own report, built from the three
pillar files. The underlying coverage is 1.1 percent on the runtime skeleton, which the
fixed validator now reports as a FAIL. Section 6 explains this and section 7 lists it as
the top open gap. Do not read the table above as "Step 1 is good".

### 3.8 Coordination and documentation

| Item | State | Evidence |
| :--- | :--- | :--- |
| DeepAI execution plan | DONE | `work/coordination-v1/DEEPAI-EXECUTION-PLAN-QWEN-STEPS.md` |
| Journey log for future AIs | DONE | `work/coordination-v1/QWEN-LANE-JOURNEY-LOG.md` |
| Canonical subject folder spec | DONE by Legion, reviewed by us | `work/factory/manuals/CANONICAL-SUBJECT-FOLDER-STRUCTURE.md` |
| Reports mirrored to canonical layout | DONE | `work/subjects/<slug>/reports/stepN/`, `tools/mirror_reports.py` |
| Security audit | DONE | PAT removed from `.git/config`, raw keys redacted, no fleet persistence, RDP flagged |

---

## 4. What we planned but have not done

These are commitments made in this thread that are still open. Each has a named owner and
a concrete next action.

| # | Planned item | Status | Why it is open | Next action |
| :--- | :--- | :--- | :--- | :--- |
| P1 | Step 3 for Modern History (chapters, 6 checkers, non-author critique) | NOT STARTED | Gate says step3 READY, no implementation report exists | Run `PipelineRunner(subject="modern-history").run_step3()` after Step 1 coverage is fixed |
| P2 | Step 4 assembly and PDF proof for all subjects | PARTIAL | Book assembles, WeasyPrint not installed on this host | Install weasyprint, then `POST /api/step4/pdf-proof` |
| P3 | Step 5 release gate | NOT STARTED | Blocked behind steps 3 and 4 | `PipelineRunner.run_step5()` after step4 passes |
| P4 | Three-subagent image architecture (Creator, Prompt Author, Work Recorder) | SPECIFIED, NOT RUN | DeepAI owns the image lane; no subagent has produced an image yet | DeepAI to deploy A, B, C per `DEEPAI-EXECUTION-PLAN-QWEN-STEPS.md` section 2.7 |
| P5 | Cloudflare Workers AI image route | FAIL CLOSED | `CLOUDFLARE_ROUTE_NOT_WIRED` by design | Wire the call, key stays in the vault |
| P6 | Perchance live smoke test | NOT RUN | Owner declined the network action on 2026-12-06 | Owner approval, then `node tools/perchance_image.mjs --prompt ... --out ...` |
| P7 | Dedicated approval subagent per gate | SPECIFIED, NOT RUN | No approval subagent has been deployed yet | Deploy one per gate; it may recommend only, never click Owner gates |
| P8 | Story and AC coverage for Steps 0, 2, 5 | PARTIAL | Stories exist for image prompts, pipeline runner, era parenting, storytelling | Write STEP0, STEP2, STEP5 story files in the same format |
| P9 | Bug fix loop until 90 percent accepted, per step | MECHANISM BUILT, NOT EXERCISED | The retry and redo code exists but no step has been driven through it to 90 percent | Drive Step 1 coverage to 90 percent using the loop |
| P10 | UI auto update when backend runs without UI | PARTIAL | Pipeline persists pillars; the UI reads them on load, not live | Add a poll or SSE so the UI refreshes without a manual reload |
| P11 | Animations across all step views | PARTIAL | Step 4 has them; Steps 0 to 3 and 5 do not | Apply the same framer motion pattern per view |
| P12 | Ancient, Medieval, Language, Exam subjects | NOT STARTED | Step 0 not run for them | Run the pipeline per subject once Step 1 is trustworthy |
| P13 | Allure HTML per step per subject | PARTIAL | `allure.html` mirrored where the writer produced one | Ensure every step writes one |
| P14 | `pytest` full suite green | PARTIAL | Step 0 and Step 1 green; other sessions have uncommitted changes in step3 and step5 | Re-run the full suite after those land |

---

## 5. What we missed entirely (not even planned)

Honest list. These were never in any plan and only surfaced during work.

1. **Step 1 coverage was never a gate.** The validator hardcoded `ok: True` for
   `coverage_map` and `gap_coverage`. Nobody planned to check that the validator itself
   was honest. Now fixed, and now guarded.
2. **`runtime/` being gitignored broke cross-machine sync.** We planned for a shared repo
   but never planned how another host would see Step 1 and Step 2 output. Legion was
   reading a 60 node artifact while the real skeleton had 10277 nodes.
3. **`pages.json` completeness.** We planned Step 0 around `book.md` and only discovered
   that `pages.json` is required for Step 1 and Step 2 when 32 Polity and 24 Economy books
   failed. Split artifacts across an INTERRUPTED run and a later COMPLETED run are the
   specific trap.
4. **BookState rows lag the Owner acceptance.** All 229 rows sat at `RESULT_READY` after
   acceptance, silently blocking Step 2 per book. Not planned for.
5. **The Studio subject card count bug.** The index fallback bucketed Modern History as
   `history`, so the card showed 0 of 26 ready. Legion fixed it; we had not planned for a
   display layer that could disagree with the data.
6. **Stale test assertions.** `test_discovery_links_only_verified_pairs` hardcoded 13
   discovered MDs. Any legitimate change to discovery broke it. Tests must assert
   invariants, not counts.
7. **No single source of truth for MD files.** We ended up with copies in
   `runtime/step0/runs/`, `mppsc new nov/book_md/`, and beside each PDF. Only the middle
   one is canonical; the others are derived. This needed stating up front.
8. **Token waste from repeated diagnosis.** The same diagnosis was printed four times
   without an action. The rule now: diagnose once, then act or stop.

---

## 6. What we got wrong (and the correction)

Recorded so no agent repeats it.

### 6.1 The false Step 1 PASS (the serious one)

We reported "Step 1 PASS 100 percent" for Economy and Polity. That was false.

`step1/service.py` `validate()` appended `{'ok': True}` unconditionally for two checks:

```python
# gap_coverage
checks.append({'check': 'gap_coverage', 'ok': True,
               'detail': f'{gap_count} skeleton gaps documented (not a validation failure)'})

# coverage_map
checks.append({'check': 'coverage_map', 'ok': True,
               'detail': f'Coverage: {cov_nodes}/{cov_total} nodes ({pct}%)'})
```

With 117 of 10277 nodes covered (1.1 percent) and 10140 gaps (98.7 percent), both checks
still returned true. The pipeline read `ok: True` and reported PASS. The Studio UI was
correct the whole time, showing "Blockers and Gaps (10140)".

Correction, commit `9c315264`:

1. `COVERAGE_MIN_PCT = 90.0` and `GAP_SHARE_MAX_PCT = 10.0` in `step1/service.py`.
   `coverage_map` now fails below 90 percent and fails when the map is unpopulated.
   `gap_coverage` now fails when the gap share exceeds 10 percent.
2. New `step1/validator_guard.py`. `find_ratio_violations` parses ratio style details
   ("a/b nodes (x%)") and flags any check claiming `ok: True` while its own text
   discloses a percentage below the configured minimum.
3. Wired into `PipelineRunner._guard`, called from `_run_substep`, so every substep result
   passes through it before a PASS is recorded.
4. Six tests in `step1/tests/test_validator_guard.py`, including the exact 1.1 percent
   shape. Step 1 suite: 76 passed.

Verified after the fix: the same skeleton returns `validate ok = False` with
"Coverage 117/10277 nodes (1.1%), below the 90.0% minimum" and
"10140/10277 skeleton nodes are gaps (98.7%), above the 10.0% limit".

### 6.2 Claiming gate PASS from pillar files alone

We reported "S0 and S1 PASSED" from the three pillar files without checking that the
underlying numbers supported them. The gate reads pillars; pillars can be written by any
process. Rule now: a gate verdict is only reported together with the underlying ratio.

### 6.3 Trusting a fresh Store scan over the live server

A fresh `Store(...)` does not carry the live server's in-memory completed job history, so
it under-reported ready books (7 of 26 instead of 25 of 26). Rule now: read the live gate
(`/api/pipeline/gates?subject=...`) as the source of truth for state.

### 6.4 Writing stray artifacts to the project root

An unscoped Step 1 build wrote 13 MB `skeleton.json` and 16 MB `toc.json` into
`mppsc new nov/` instead of `runtime/step1/`. Deleted, and the pipeline now passes
`root=RUNTIME/"step1"` explicitly and scopes the build to one subject.

### 6.5 Reverting a guard id on a wrong premise

Commit `06cb3f94` changed the encryption guard id from `d4d12604517e87b077bf3ebe` to
`c38db46907ebdd9b78be7d9d`, claiming the old id was not a catalog key. The opposite was
true: `d4d12604...` is exactly `sha256(resolved path)[:24]` of the encrypted Vision PDF,
and `c38db469...` appears nowhere in the catalog. Reverted in `ada3ca79`.

---

## 7. Open gaps, ordered by what blocks the most

| Rank | Gap | Impact | Fix |
| :--- | :--- | :--- | :--- |
| 1 | Step 1 coverage 1.1 percent (117 of 10277 nodes) | Blocks any honest Step 1 acceptance and every later step | Source-map the gap nodes: match each skeleton node to a real MD section and page range. This is content work, not a code fix. |
| 2 | Step 1 tracked artifact stale (60 nodes) vs runtime (10277) | Legion and any other host work from the wrong state | Publish runtime Step 1 and Step 2 output into `work/subjects/<slug>/step1|step2/` |
| 3 | 32 Polity and 24 Economy books lack `pages.json` | Step 2 fails `STEP0_EVIDENCE_MISSING` for them | Let the OCR queue drain, then re-run `materialize_book_md.py` and Step 2 |
| 4 | WeasyPrint not installed | No PDF proof, Step 4 cannot fully pass | Install weasyprint in the step0 venv |
| 5 | Step 3 never run | No chapters, no checkers, no critique | Run Step 3 after gap 1 |
| 6 | Image lane not producing | Step 4 visuals incomplete | DeepAI deploys subagents A, B, C |
| 7 | Approval subagent never deployed | Gate approvals are still manual only | Deploy one per gate |
| 8 | UI does not live-refresh | Owner sees stale counts after a backend run | Add polling or SSE |

---

## 8. THE PIPELINE: how any agent runs it from the backend, without skipping

This is the operational contract. Follow it in order. Do not skip a step. Do not report a
step as done unless its gate output is attached.

### 8.1 Preconditions (check every time, do not assume)

```powershell
cd "C:\Users\AkshatSinha\Documents\avd\mppsc avd"
git branch --show-current          # must be arena/deepai-master-factory
git pull --rebase origin arena/deepai-master-factory
git status --porcelain             # know whose uncommitted work is in the tree
```

Rules:
- Never switch branches, never force push, never `git init`.
- If `git status` shows changes you did not make, leave them alone and say so.
- Live server: `http://127.0.0.1:8089`. Confirm it is listening before any API call:
  `Get-NetTCPConnection -LocalPort 8089 -State Listen`.
- Python: `mppsc new nov/step0/.venv/Scripts/python.exe` for server work, or the system
  `python` for tests. Run tests from inside `mppsc new nov`.

### 8.2 The one command that runs everything

```powershell
cd "mppsc new nov"
python -c "import sys; sys.path.insert(0,'.'); import pipeline_runner as pr; rec = pr.PipelineRunner(subject='modern-history').run(); print(rec['status']); [print(s['step'], s['status'], s['score'], s.get('gate')) for s in rec['steps']]"
```

Or through the backend, which is what the UI uses:

```
POST http://127.0.0.1:8089/api/pipeline/run
Header: X-Step0-Token: <csrf token from the served index page meta tag>
Body:   {"subject": "modern-history", "min_score": 90}
```

Read the state back with `GET /api/pipeline/latest`.

### 8.3 What the runner does, step by step

For each step, in order, `PipelineRunner.run()` calls the step's own runner. Every substep
result passes through `_guard` before a verdict is recorded. Every step closes through
`_close_step`, which appends a critic substep and computes the score.

**Step 0: intake and MD**
1. `catalog_scan`: enumerate the catalog for this subject only.
2. `validate_books`: per book, READY only when the snapshot resolves its MD (hash matches
   or the durable index agrees). Encrypted sources are SKIPPED, not failed. A book.md on
   disk whose recorded hash no longer matches is reported HASH_STALE, never counted ready.
3. Gate: every check must pass.

**Step 1: TOC and skeleton**
1. `build_skeleton`: scoped to this subject's books, written to `runtime/step1`.
   Missing `pages.json` ledgers are disclosed as gaps, not silent failures.
2. `validate`: must pass `toc_nodes_complete`, `skeleton_nodes_complete`,
   `duplicate_node_ids`, `p0_blockers`, `gap_coverage` (gap share at or below 10 percent),
   `coverage_map` (at or above 90 percent), `forbidden_dashes`.
3. `test`: the step1 unit suite.
4. Gate: `OWNER_GATE_ACCEPT_TOC`. The pipeline stops here and returns
   `OWNER_GATE_REQUIRED`. It never clicks the gate.

**Step 2: evidence placement**
1. `owner_gate_check`: reads the Step 1 acceptance record. Stops with
   `OWNER_GATE_ACCEPT_TOC` if not accepted.
2. Stage each book's Step 0 evidence (`book.md` plus `pages.json`) into
   `runtime/step2/books/<book_id>/`, exactly like the server's `stage_step2_book`.
3. `place_evidence`: per book build. Encrypted books are skipped by design.
4. `validate` and `test` on the built books.

**Step 3: chapters and checkers**
1. `write_chapters`.
2. `run_checkers`: the six deterministic checkers (`missing_facts`, `current_facts`,
   `mp_coverage`, `image_provenance`, `section_10`, `duplicate_ids`).
3. Critic applies the storytelling rubric.

**Step 4: assembly**
1. `inline_svgs`: every visual paired with an `sr-only` text twin.
2. `assemble_book`: static, JS free `book.html` with print safe CSS.
3. `validate` and `test`.

**Step 5: release gate**
1. `gate_evaluate`: hash binding over `book.html`, `book_proof.pdf`, and every Step 3
   chapter.
2. Gate: `OWNER_GATE_FINAL_SIGNOFF`. Stops and waits for the Owner.

### 8.4 The scoring rule (this is the part that was broken)

- A step passes only when its validation and testing both score at or above
  `PIPELINE_MIN_SCORE` (90) and every check is ok.
- A check is only credible if its own detail supports its verdict. `validator_guard`
  enforces this: a check claiming ok while disclosing a ratio below the minimum is
  converted to a failure with `guard_failure` recorded.
- Empty checks score 0. They never pass by default.

### 8.5 The retry and redo loop

```
attempt = 0
while attempt < MAX_REDO_ATTEMPTS:
    result = run_step(step)
    if result passes at or above 90: break
    diagnose the failing check, fix the named file, add a regression test
    attempt += 1
if still failing after MAX_REDO_ATTEMPTS: stop and report the blocker
```

Rules: fix the cause, never lower the threshold. Never delete a failing test. Never
re-run the same command hoping for a different answer.

### 8.6 Reports every step must produce

Written to `runtime/reports/subjects/<slug>/stepN/` and mirrored to
`work/subjects/<slug>/reports/stepN/` by `mppsc new nov/tools/mirror_reports.py`:

- `implementation.json`: what the step produced, with counts.
- `validation.json`: every check with its verdict and its ratio.
- `testing.json`: every test file with pass or fail.
- `allure.html`: the human readable report.

### 8.7 Verification before any commit

```powershell
cd "mppsc new nov"
python -m pytest step0 step1 step4 -q          # must be green for the touched steps
python -m py_compile pipeline_runner.py
python tools/nodash.py "mppsc new nov"          # zero U+2013 and U+2014
cd frontend; npm run build                      # if frontend changed
```

Then commit with a `[qwen]` prefix and push to `origin/arena/deepai-master-factory`.

### 8.8 Hard rules that never bend

1. Owner gates are Owner only. Prepare, report, recommend. Never click.
2. Zero U+2013 and U+2014 in anything authored.
3. Never print, log, or commit a key or PAT.
4. Never fabricate a number, a page, a source, or a test result.
5. Never report a PASS without the underlying ratio.
6. Never mark a step done from a build exit code alone.
7. Leave other sessions' uncommitted work untouched.
8. Diagnose once, then act or stop.

---

## 9. Current honest status in one paragraph

Steps 0 and 1 are built and their test suites pass (125 and 76 tests). The pipeline runs
end to end and stops correctly at Owner gates. Steps 2 and 4 are built; Step 2 built 26 of
27 Modern History books. The single blocking truth is that Step 1 coverage is 1.1 percent:
117 of 10277 skeleton nodes map to real source pages. Until that number rises above 90
percent, Step 1 is not honestly passable and Steps 3 to 5 cannot start. Everything else in
this document is either done, or listed in section 4 and section 7 with a named next
action.

---

## 10. Where everything lives

| Purpose | Path |
| :--- | :--- |
| Pipeline runner | `mppsc new nov/pipeline_runner.py` |
| Validator guard | `mppsc new nov/step1/validator_guard.py` |
| Step critic | `mppsc new nov/step4/step_critic.py` |
| Canonical MD (source of truth) | `mppsc new nov/book_md/<book_id>.md` |
| MD beside PDFs (derived) | `<subject>/resource/.../<pdf stem>.md` |
| Materialise script | `mppsc new nov/tools/materialize_book_md.py` |
| Mirror reports script | `mppsc new nov/tools/mirror_reports.py` |
| Runtime state (gitignored) | `mppsc new nov/runtime/` |
| Canonical reports | `work/subjects/<slug>/reports/stepN/` |
| Stories and ACs | `mppsc new nov/testing/stories/` |
| Teaching manuals | `work/factory/manuals/teaching-style/` |
| Coordination mail | `work/coordination-v1/data/mail/` |
| This document | `work/coordination-v1/MASTER-PIPELINE-PLAN-AND-STATUS.md` |
| Journey log | `work/coordination-v1/QWEN-LANE-JOURNEY-LOG.md` |
| DeepAI execution plan | `work/coordination-v1/DEEPAI-EXECUTION-PLAN-QWEN-STEPS.md` |

---

## 11. Changes since this document was first written (2026-12-07, later the same day)

Three other sessions landed substantial work after section 1 to 10 were drafted. This
section records it so the document is not stale. Verified by reading the commits and
running the suites, not by trusting the commit messages.

### 11.1 Legion rebuilt Step 1 for Modern History (commit a37fd537)

What changed in code:
- New `step0/linked_runs.py`: discovers `runtime/step0/runs/<name>/book.md` directories
  that have no `jobs.json` entry and no `state.json`, and resolves them to a catalog book
  only on an exact match (directory name equals catalog `book_id`, or the markdown heading
  joins uniquely to one catalog title). 45 unresolved directories were excluded rather
  than guessed.
- `step1/service.py` now merges two evidence sources: COMPLETED jobs and linked runs.
- `pages.json` is no longer mandatory. A book without it is still extracted, and the
  missing ledger is disclosed as a limitation instead of being filled with invented page
  numbers. Inline PDF sheet markers were accepted only after verifying three books against
  the source PDFs (`work/step1-artifacts/modern-history/inline_page_marker_verification.json`).
- Every skeleton node now carries an explicit `kind`: SOURCE_DERIVED, GAP_CANDIDATE,
  LEGACY_REFERENCE, CANONICAL_TOPIC, or AI_DRAFT.
- New `step1/tests/test_linked_runs.py`.

Measured result reported by Legion: Modern History 36 books defined, 25 built, 11 without
extracted markdown on that host, 24 with `pages.json`, 1 from a linked run only. TOC 25
books and 129 rows. Skeleton 149 nodes: 111 COVERED, 18 GAP, 20 LEGACY_REFERENCE.
Coverage 74.5 percent. Validation 7 of 7. Tests 83 passed. Zero dashes.

His honest 90 percent accounting: machine checks are 100 percent (83 of 83 tests, 7 of 7
validation), but the C1 checklist is 10 of 12 (83.3 percent). C1-04 is BLOCKED because a
separate integer PDF sheet and printed page label cannot both be observed for books whose
`pages.json` was never produced. C1-09 is PENDING because presenting a candidate skeleton
diff to the architect is an Owner or architect step. He refused to relabel C1-04 as passed
to reach 90 percent. That is the correct call.

### 11.2 A real discrepancy to resolve

Two tracked Step 1 artifacts for Modern History disagree:

| Artifact | Nodes | Covered | Gap |
| :--- | :--- | :--- | :--- |
| `work/step1-artifacts/modern-history/skeleton.json` | 146 | 118 | 8 |
| `work/subjects/modern-history/step1/skeleton.json` | 149 | 111 | 18 |

Both are `PENDING_M4_REVIEW`. One is stale. Until they agree, no agent should quote a
coverage number without naming which file it came from. Resolving this is a prerequisite
for any honest Step 1 acceptance.

### 11.3 Kilo added the 6-pillar architecture and continuous mode (commit a3d258f9)

New architecture spec: `work/factory/manuals/AUTONOMOUS-PIPELINE-AND-VALIDATION-ARCHITECTURE.md`.
Key decisions in it:

1. **Autonomous execution.** DeepAI and its subagents run continuously across Step 0 to
   Step 5 until every eligible step passes at 90 percent or more across all required
   pillars with zero critical or high defects. Only genuinely external blockers remain
   explicit: image quota, and the Owner gates.
2. **Current affairs mapping happens in Step 1, not Step 3.** An Independent Researcher
   inspects the static TOC alongside recent official developments and PSC trends, and adds
   dated current-affairs and missing-subtopic slots directly into the Step 1 skeleton.
   Step 2 then collects both static passages and dated current-affairs facts. Step 3 and 4
   verify nothing was dropped.
3. **Stories must be data driven.** Acceptance criteria derive from real catalog data and
   actual corpus gaps (25 of 36 linked books, missing `pages.json`, 18 skeleton gaps), never
   generic placeholder counts.
4. **Six independent validation pillars**, each at 90 percent or more, with a Fix Subagent
   and a separate Independent Retest Subagent before advancing:
   - `data_fact_checker`: dates, statutes, articles, committees, regional facts.
   - `all_books_coverage`: no book's unique facts or MP perspective silently omitted.
   - `current_affairs_subtopic_coverage`: every planned current-affairs slot covered with an
     explicit as-of date and official source.
   - `storytelling_teaching_style`: documentary hook, causal clarity, frame flow, zero
     invented scenes, zero banned `phase-*` templates, clean exam companion separation.
   - `svg_image_validation`: XML validity, 12px or larger legible text, no overlapping
     labels, semantic text equivalent, monochrome print safe, a short relatable story under
     every SVG, and image provenance plus "illustration, not historical evidence" labeling.
   - `technical_zero_dash_print_accessibility`: pytest and Playwright at zero failures,
     zero U+2013 and U+2014, JS-disabled HTML completeness, monochrome print proof.
5. **Final End-to-End Acceptance Reviewer**: a session distinct from all prior authors and
   step fixers reviews the assembled HTML and PDF proof and outputs a per-pillar verdict,
   a defect list, and improvement suggestions.

New pipeline capability in `pipeline_runner.py` (now 1078 lines):
- `_run_single_pass` and `_run_continuous` (continuous mode with a safety cap).
- `_verify_all_steps_pillars_pass`, `_check_pillars`, `_evaluate_pillar`.
- `_fix_and_retry` (fix subagent loop), `_should_stop_at_gate`, `_persist_pillar_scores`.
- `VALIDATION_PILLARS` now lists all six pillar names.

New checkers in `step3/checkers/`: `data_fact_checker.py` (20.8 KB),
`storytelling_teaching_style.py` (12.7 KB), `svg_image_validation.py` (16.5 KB),
`technical_zero_dash_print.py` (17.8 KB), plus the existing `current_facts`,
`image_provenance`, `missing_facts`, `mp_coverage`, `section_10`, and `run_all`.

New UI: `ReportsModal.jsx`, `StepGateBar.jsx`, `ValidationTestingPanel.jsx`,
`Step1View.jsx`, and `Step5View.jsx` were all extended, and `frontend/dist` was rebuilt.

Verified by us, not assumed: `python -m py_compile pipeline_runner.py` clean,
`pytest step3 -q` gives 51 passed, `pytest step1 -q` gives 83 passed, all six pillar names
registered, and my `validator_guard` is still wired at `pipeline_runner.py` line 112
through 145 with the coverage constants intact at `step1/service.py` lines 21 and 22.

### 11.4 What this means for the pipeline spec in section 8

Section 8 remains correct as the base contract. Two additions:

1. A step now also has to pass all six pillars, not just its own validation and testing.
   The pillar loop is `_run_continuous` plus `_check_pillars` plus `_fix_and_retry`.
2. Step 1 now includes current-affairs and missing-subtopic discovery by an Independent
   Researcher before Step 2 collects evidence. Do not run Step 2 on a skeleton that has not
   had that pass, or the current-affairs slots will be missing and pillar 3 will fail.

### 11.5 Updated open gaps

Section 7 still holds, with these changes:

| Rank | Gap | Change |
| :--- | :--- | :--- |
| 1 | Step 1 coverage | Improved from 1.1 percent to 74.5 percent on Legion's rebuild, still below 90 |
| 2 | Two disagreeing Step 1 artifacts (146/118 vs 149/111) | NEW, must be resolved |
| 3 | C1-04 and C1-09 cannot be closed by code | NEW, needs an Owner or architect decision |
| 4 | 45 linked MD directories resolve to no catalog book | NEW, disclosed, mostly Polity and Economy material the catalog does not list |
| 5 | Pillar loop not yet exercised end to end | NEW, code exists but no full continuous run has been driven to 90 percent |
