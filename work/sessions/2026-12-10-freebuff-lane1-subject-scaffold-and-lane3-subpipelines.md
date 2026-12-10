# 2026-12-10 freebuff: Lane 1 subject scaffold and Lane 3 studio sub pipelines

## 1. Who did this work

- Agent name: Buffy (Freebuff).
- System: Freebuff Desktop on Windows, reached through the Freebuff client.
- Profile account: the Owner account on this computer.
- Mail identity: none used. No mail was sent or read in this session.
- Git author identity in use: `Akshat Kumar Sinha <shivuakshat@gmail.com>`, which is the repository default and not an identity of this agent. It was not changed.
- Workspace: `C:\Users\AkshatSinha\Documents\avd\mppsc avd`, branch `arena/deepai-master-factory`.
- Session start commit: `afda6f57`. `git pull --rebase --autostash origin arena/deepai-master-factory` answered `Already up to date`.

## 2. What the Owner discussed with this agent

1. The Owner sent a ready to paste prompt with two lanes of `architecture/FOLDER-AND-TEST-STRUCTURE-PLAN.md` and asked to run the pull, read `AGENTS.md`, `architecture/ARCHITECTURE-LOG.md` and the plan first.
2. Lane 1: build `tools/scaffold_subjects.py` to initialize `subjects/<subject-slug>/` (`sources/`, `pipeline/step0..step5/`, `books/<book-id>/` with `implementation.json`, `user-stories.md`, `acceptance-criteria.md`, and `reports/`) for every subject in `catalog.json`, without breaking the existing `polity/`, `economy/`, `history/` or `runtime/` paths.
3. Lane 3, in `mppsc new nov/frontend/src/`: a visual 4 stage Home Intake sub pipeline (Drop or Paste Source, AI Suggest Subject, Owner Confirm Target, Store and Index) with subject cards still opening `#/stepN?subject=<slug>`; the Step 0 to 5 top bar bound strictly to `subjects[selectedSubject].steps` from `/api/pipeline/subject-status`, never a global aggregate; and nested per step sub pipelines (Implementation, Validation, Testing and Allure, Owner Gate for Step 1 and Step 5 only).
4. Verify and push: zero U+2013 and U+2014, never auto accept `Step 1 accept_toc` or `Step 5 sign-off`, `npm run build` with `dist/` committed, `python tools/nodash.py "mppsc new nov"`, `pytest`, a timestamped UTC log entry, a `[freebuff]` commit and a push to `origin/arena/deepai-master-factory`.
5. The Owner asked to deploy free subagents and work in parallel. Only a web research subagent is available in this client, so no code was delegated; the lanes were done directly and in one pass.

Standing rules carried in from earlier sessions: do not edit `frontend/src/views/Step1View.jsx` (Kilo lane) or `webapp/`, stage only own files, and report measured numbers only.

## 3. What was planned

- Lane 1: one additive, deterministic scaffold. Read `mppsc new nov/runtime/step0/catalog.json` and `book_md_index.json`, classify each book with `subject_pipeline.subject_for_book` from `step0/subject_pipeline.py`, and write three files per book. Write only when bytes change, so a rerun is byte and mtime stable. `--check` reports drift and writes nothing. A test builds a small temporary project so the real tree is never touched.
- Subject set: the backend registry subjects plus any subject a catalog book declares. Legacy `work/subjects` folders that are not subjects are left alone.
- Lane 3: one shared `StepSubPipeline` component rendered inside `StepGateBar`, which every Step view already uses. This gives Step 0 to Step 5 the same nested stages without editing six views, and it keeps `Step1View.jsx` untouched for the Kilo lane.
- Stage rules: a stage with no report is idle, never green. The Owner Gate stage is green only when that step's own `accepted` flag is true; otherwise it says the Owner decides and that no agent may press it.
- Top bar: one subject's step list passed down from `App.jsx`; no aggregate, and an explicit sentence when the backend returns no per subject status.

## 4. What was done

Files created:

- `tools/scaffold_subjects.py`: the scaffold tool. Additive only, no deletes, no rewrites of other layouts. Status per book is `MD_READY`, `SOURCE_ONLY` or `SOURCE_MISSING`. Step 1 row and node counts are read per book id from the subject `toc.json` and `skeleton.json`. Step verdicts are read from `work/subjects/<slug>/pipeline-state.json` and printed as they are.
- `tools/tests/test_scaffold_subjects.py`: 6 tests on a temporary project. Structure for every subject, per book files, second run writes 0 files and keeps mtime and bytes, `--check` writes nothing into a missing scaffold, generated text holds no U+2013 or U+2014, an existing subject file is kept.
- `mppsc new nov/frontend/src/components/StepSubPipeline.jsx`: the nested stage strip with the Allure link on the testing stage and the Owner Gate sentence on Step 1 and Step 5.

Files changed:

- `mppsc new nov/frontend/src/lib/subjects.js`: `SUB_PIPELINE_STAGES`, `OWNER_GATE_STEPS`, `ownerGateLabel`, `subPipelineStages`, `subPipelineView`. A report marked failed while all its checks passed now reads `Marked failed`, so the badge and the words agree.
- `mppsc new nov/frontend/src/components/StepGateBar.jsx`: renders `StepSubPipeline`, so all six views show the stages.
- `mppsc new nov/frontend/src/components/PipelineProgressionBar.jsx`: rewritten to read the selected subject's `steps` instead of a `subject_slug` list, with the per subject gate named as its source.
- `mppsc new nov/frontend/src/App.jsx`: renders the progression bar under the step tabs, fed `selectedSteps` and `selectedSource`.
- `mppsc new nov/frontend/src/views/HomeView.jsx`: the 4 stage intake strip. The Owner stage is green only when the Owner chose a target.
- `mppsc new nov/frontend/dist/`: rebuilt.
- New: `subjects/<slug>/` for 10 subjects, 392 book folders, 1176 per book files, 80 `.gitkeep`.

Commands run and their results:

- `pytest tools/tests/test_scaffold_subjects.py -q`: 6 passed.
- `python tools/scaffold_subjects.py`: 10 subjects, 392 book folders, 1176 files written, drift 0.
  Subjects and book counts: ancient-history 43, economy 154, exam 2, geography 36, language 4, medieval-history 7, modern-history 78, other 0, polity 65, science 3.
- Second run: files written 0.
- `python tools/scaffold_subjects.py --check`: exit 0, drift 0.
- `npm run build` in `mppsc new nov/frontend`: exit 0. Bundle 585.93 kB, one chunk size warning.
- `pytest "mppsc new nov/step1/tests" -q`: 435 passed, 2 skipped, 1 failed.
  The failure is `test_story_builder.py::test_real_modern_history_skeleton_builds_one_segment_per_supported_topic`, the same failure measured on the tree before this session.
- `pytest "mppsc new nov" -q`: interrupted at collection by `mppsc new nov/test_full.py` and `test_full_workflow.py` with `NotADirectoryError` at `subprocess._execute_child`. Both files are untouched by this session.
- `pytest tools/tests/test_h17_staging_verification.py -q` alone: 2 failed, 19 passed. Untouched content invariants.
- `pytest tools/tests/test_free_model_router.py -q` alone: 9 passed. The same file fails only in a combined run, so the failure is order or environment dependent and not caused here.
- `python tools/nodash.py "mppsc new nov"`: no dashes on the served surfaces, exit 0.
- Targeted scan of the 8 changed source files: 0 U+2013 and 0 U+2014.
- Browser check on the running studio, dev server `127.0.0.1:5173` against the Step 0 server on `127.0.0.1:8089`:
  - Home: the 4 stage intake strip renders with all four stages idle, because no source was added.
  - `#/step0?subject=polity`: progression bar `S0 passed, S1 failed, S2 to S5 locked`; nested stages `Implementation Passed 2 of 3`, `Validation Passed 41 of 41`, `Testing and Allure Passed 41 of 41`, no Owner stage.
  - `#/step1?subject=polity`: 4 stages, the fourth `Owner Gate` shows `Held for the Owner` and `Accept TOC: the Owner decides in this screen. No agent may press it.`
  - `#/step5?subject=polity`: 4 stages, the fourth shows `Held for the Owner` and `Sign off`; Step 5 stays locked behind Step 4.
  - Console and network logs: no errors. `/api/catalog`, `/api/state`, `/api/ai/status` and `/api/pipeline/subject-status` answered 200.

Owner gate state after this work: `Step 1 accept_toc` for Polity is still `PENDING_M4_REVIEW`. `Step 5 sign-off` is still absent. No gate was accepted, pressed or simulated.

## 5. What the Owner decided in this session

- The Owner asked for Lane 1 and Lane 3 as written in the plan and for a commit and push. No new gate decision was given. Any statement in this record that a step passes is a report measurement, not an Owner acceptance.
- No decision was made about the two pre-existing failing files named above.

## 6. Open items

- Two files block a bare `pytest` collection of the tree: `mppsc new nov/test_full.py` and `mppsc new nov/test_full_workflow.py`. They raise `NotADirectoryError` before any test runs. They belong to no lane in this session and were not changed.
- `tools/tests/test_h17_staging_verification.py` has 2 failing content invariants. Pre-existing, untouched.
- The scaffold writes the new folders and the per book deliverables only. The live readers in `step0/server.py` and `pipeline_runner.py` still use `runtime/` and the top level subject folders, so nothing reads the new `subjects/<slug>/pipeline/` paths yet. That fallback resolver is the plan's Lane 3 in the plan document, which the Owner's prompt replaced with the studio lane.
- A book whose source path is empty in the catalog is written as `SOURCE_MISSING` rather than skipped, so the gap is visible.
