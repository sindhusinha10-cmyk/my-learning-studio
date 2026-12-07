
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
