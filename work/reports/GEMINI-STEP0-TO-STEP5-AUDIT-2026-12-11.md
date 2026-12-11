# Gemini Independent Non-Author Audit: Steps 0 to 5, UI, and Testing (2026-12-11)

- **Auditor:** Google Gemini (independent non-author reviewer; zero production code modified)
- **Target Branch / Sync Root:** `arena/deepai-master-factory` (inspected via synced Google Drive `mppsc` mirror)
- **Verdict Vocabulary:** `PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`, `PENDING`, `NO_EVIDENCE`
- **Owner Gate Status:** `Step 1 accept_toc = PENDING` (all subjects); `Step 5 final sign-off = PENDING` (never auto-accepted)
- **Dash Hygiene:** Verified zero `U+2013` and zero `U+2014` characters in this report.

---

## 1. Executive Summary

This independent audit cross-checked the **Owner End-to-End Vision & Validation Brief** and `paper new nov/testing/stories/` against actual pipeline code (`step0/` through `step5/`), test runners (`testing/`), and tooling (`tools/`) without colliding with **Mak** or **Aniket**'s active editing lanes.

The five highest-impact defects uncovered are:

1. **Silent False-Pass Dash Checker (`tools/nodash.py`):** `main(argv)` ignores CLI arguments completely and only checks two hardcoded Polity HTML files. Commands like `python tools/nodash.py "paper new nov"` report PASS without scanning `paper new nov/` or `architecture/`.
2. **Broken Unified Test Runner (`paper new nov/testing/run_all_suites.py`):** Contains a duplicate `"skipped"` dictionary key bug (integer count clobbers boolean flag), unconditionally passes `--alluredir` without checking if `allure-pytest` is installed (causing pytest exit code 4 when absent), and silently skips `unit` and `ui` kinds because `testing/unit/` and `testing/ui/` do not exist in the synced tree.
3. **Exact Step 1 Root Causes Confirmed (`fiction.py`, `topic_spine.py`, `toc_extractor.py`):**
   - `step1/fiction.py` slices `_topic_id` slugs at `[:48]`, directly producing `topic-formation-reorganisation-and-cultural-heritage-o`.
   - `step1/topic_spine.py` matches only via bare token overlap (`MIN_SHARED_TOKENS = 1`) with no `aliases`/`keywords`, causing `State Executive` (`kids=0`, `fiction_segments=1` in Polity) and `Wars, Treaties, Alliances and Annexations` (`kids=0` in Modern History) to miss existing child nodes.
   - `step1/toc_extractor.py` does not enforce `TRAILING_INCOMPLETE_RE` and NFKC/PUA stripping across all extraction and post-merge paths.
4. **Root Cause of `test_pipeline_e2e_modern.py:183` Failure (`rev["checker_results"]["ok"]`):** The test writes valid Section 10 HTML to disk (lines 153-167), then calls `revisions.revise_chapter()` with raw `chapter_data` from `_chapters_from_our_data()` (lines 170-181), which lacks the curiosity hook and exam companion, overwriting the valid HTML and triggering legitimate Step 3 checker failures. Checkers must NOT be weakened.
5. **Unmet Step 4 Print Palette & Unverified Live PDF Proof:** Per `STEP4-STORIES-AC-TESTS.md` (IQ-S4-02), neither `step4/assemble.py` nor `step4/pdf_proof.py` injects the required monochrome-safe palette (`#FAF8F5` and `#1E293B`), and live PDF generation (`build_proof_pdf`) remains `NOT_RUN` where WeasyPrint/Edge headless is absent.

---

## 2. Stage-by-Stage Findings (Steps 0 to 5, UI, and Tooling)

| Stage / Area | Observed Status | Concrete Defects & Evidence | Routed Owner |
| :--- | :--- | :--- | :--- |
| **Tooling: Dash Gate** | `FAIL` | `tools/nodash.py` ignores `argv` and only scans two hardcoded Polity HTML files. Any directory scan (`tools/nodash.py "paper new nov"`) is a silent false pass. | **Mak** |
| **Step 0: Intake & Corpus** | `PARTIAL` | 7 of 10 subjects lack ingested sources (`ancient-history`, `medieval-history`, `language`, `exam`, `other` are `NO_EVIDENCE` empty placeholders from 2026-12-07; `geography` and `science` are `NOT_RUN` with zero files). Port `8089` unification (`step0/config.py`) pending. | **Mak** (config/port) + **Owner** (corpus sources) |
| **Step 1: TOC & Coverage** | `FAIL` (Quality) / `PENDING` (Gate) | `step1/fiction.py` truncates slugs at 48 chars (`topic-formation-reorganisation-and-cultural-heritage-o`). `step1/topic_spine.py` lacks `aliases`/`keywords`, leaving `State Executive` (Polity, `fiction_segments=1`) and 5 Modern History canonical topics at `kids=0`. `step1/toc_extractor.py` leaks PUA Wingdings (`\uf0b7`, `\uf0a7`), `ffi` ligatures, and truncated body-text sentences. `economy` has 10 true MP-specific source gaps (`77.2%`); `modern-history` is at `72.7%` (12 gap units). | **Mak** (`polity`, `modern-history`, normalizer, 3 validator checks) + **Aniket** (`economy` aliases/audit) + **Owner** (`accept_toc`) |
| **Step 2: Evidence Ledger** | `BLOCKED` (Live) | Unit/story tests run on in-memory fixtures only; live Step 2 execution is properly blocked until Step 1 Owner `accept_toc` is signed. | **Owner** (Step 1 gate) |
| **Step 3: Teaching & Checkers** | `PARTIAL` | `test_tc08_10_11_modern_history_e2e_flow` fails at line 183 because `revise_chapter()` re-renders from raw `_chapters_from_our_data()` without Section 10 hook/companion structure. Several criteria in `STORYTELLING-STYLE-AC-SPEC.md` (e.g., concrete-anchor half of `AC-STORY-01` / `TC-STORY-01b`) remain `TEST_PENDING`. | **Aniket** (fix E2E test handoff without weakening checkers) + **Story/Test Lane** |
| **Step 4: Assembly & Print PDF** | `PARTIAL` | `AC-S4-04` monochrome palette (`#FAF8F5`, `#1E293B`) is not emitted by `step4/assemble.py` or `step4/pdf_proof.py` (IQ-S4-02). Live `build_proof_pdf` is `NOT_RUN` without WeasyPrint/Edge. | **Mak / Step 4 Lane** |
| **Step 5: Acceptance Gate** | `NOT_RUN` (Live) | Fail-closed unit tests pass in isolation, but no live chapter has reached `runtime/step5/`. Owner confirmation is still needed on IQ-S5-01 (`HELD_STEP3` vs `REJECTED` for unsigned-but-complete bundles). | **Owner** (confirm IQ-S5-01 + final sign-off) |
| **UI & E2E Testing** | `PARTIAL` | `testing/e2e/test_ui_e2e.py` targets `127.0.0.1:8089`; `test_tc13` skips when server is down, and `test_tc12` only checks built CSS in `frontend/dist/assets/*.css` if live server is unreachable. | **Mak** (port `8089` alignment) + **Aniket** |
| **Testing Harness & Hygiene** | `FAIL` | 1. `testing/run_all_suites.py` has duplicate `"skipped"` dict key and unguarded `--alluredir`. 2. `testing/unit/` and `testing/ui/` do not exist in synced tree (despite `BUGS-AND-FIXES.md` B-001); stage unit tests remain under `step*/tests/` and are not run by `run_all_suites.py`. 3. 12 loose `.json` artifacts (`economy_*.json`, `polity_*.json`) and unscoped `Step1Service` scripts sit at `testing/` root. 4. `testing/README.md`, `USE-CASES-AND-TEST-CASES.md`, and `testing/stories/*.md` still reference obsolete `mppsc new nov/` paths. | **Aniket** |

---

## 3. Non-Overlapping Action Checklist

### Lane A: Mak
1. Fix `tools/nodash.py` so `main(argv)` actually recurses over CLI path arguments (defaulting to repo text/code/HTML/SVG files) and fails non-zero on any `U+2013`/`U+2014`.
2. Unify port `8089` via `paper new nov/step0/config.py`, `step0/server.py`, `frontend/vite.config.ts`, and `testing/conftest.py`.
3. Fix Step 1 root causes:
   - `step1/fiction.py`: remove blind `[:48]` slug slicing (use full slug or word-boundary truncation + explicit canonical slug override).
   - `step1/topic_spine.py`: support `aliases` and `keywords` from `canonical_topics.<subject>.json` (fixing `State Executive` in Polity and empty canonical topics in Modern History).
   - `step1/legibility.py`, `toc_extractor.py`, `skeleton_builder.py`, `topic_dedup.py`: apply NFKC normalization, PUA bullet stripping, multi-line comma joining, trailing-stopword/prose rejection across all paths, and numbered/unnumbered heading dedup.
   - Add `G-LEG-PUA-NFKC`, `G-LEG-TRUNC`, and `G-CANON-SLUG` checks to `step1/validator_guard.py` and `tools/step1_validate_snapshot.py`.
4. Add `#FAF8F5` and `#1E293B` monochrome print tokens to `step4/assemble.py` / `step4/pdf_proof.py` (closing IQ-S4-02).
5. Scaffold `secrets.env.example`, `db/migrations/001_init.sql`, and `tools/drive_sync.py`.

### Lane B: Aniket
1. Fix `paper new nov/testing/run_all_suites.py`:
   - Resolve the duplicate `"skipped"` key collision (e.g., rename boolean to `"kind_skipped"` or `"suite_skipped"`).
   - Guard `--alluredir` behind `importlib.util.find_spec("allure_pytest")` (matching `run_all_tests.py`) with JUnit XML fallback.
   - Wire `step0/` through `step5/` unit test directories (or populate `testing/unit/` and `testing/ui/` with `.gitkeep`/tests) so `run_all_suites.py` actually runs unit suites instead of silently skipping them.
2. Fix `paper new nov/testing/integration/test_pipeline_e2e_modern.py:183` without weakening any Step 3 checker (ensure `chapter_data` passed to `revisions.revise_chapter()` carries valid Section 10 structure or tests the actual writer-to-revision handoff cleanly).
3. Complete `economy` canonical topic alias audit and `work/subjects/<slug>/` migration per `CANONICAL-FOLDER-AND-INTAKE-PLAN.md`, moving loose `testing/*.json` snapshots out of `testing/` root and updating stale `mppsc new nov/` paths in `testing/README.md` and `USE-CASES-AND-TEST-CASES.md`.

### Lane C: Owner Decisions (Manual Only)
1. Confirm IQ-S5-01: should an unsigned-but-complete Step 5 bundle return `HELD_STEP3` (current behavior) or `REJECTED`?
2. Review and manually sign `Step 1 accept_toc` only after Mak and Aniket rebuild `polity`, `modern-history`, and `economy` with `17/17` validator checks passing.
3. Supply MP-specific economy/history source books (to close true corpus gaps below the 90% G-COV-1 floor) and sources for the 7 remaining subjects when ready.
4. Manually delete the 18 quarantined items inside Drive folder `can_be_deleted/` once satisfied.
