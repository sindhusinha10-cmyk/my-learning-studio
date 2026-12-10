# Step 5 stories, acceptance criteria and tests

Status: AUTHOR DRAFT written by the coordinating session. Authoring is not validation. No verdict in this file is an acceptance decision. The test results quoted here are one observed run on one revision.

## 1. Scope and sources

Scope: Step 5, the fail closed acceptance gate, plus the regression runner that produces the evidence the gate is allowed to read.

Sources inspected (paths relative to the package root `mppsc new nov`):
- `work/factory/manuals/07-STAGE-CRITERIA-REGISTER.md` sections 1 (verdict vocabulary), 5 (cross cutting criteria `X-01` to `X-06`) and 6 (gate rules 1 to 5).
- `step5/acceptance_gate.py`: `ACCEPTED`, `REJECTED`, `HELD_STEP3`, `MANIFEST_REL`, `CHECKER_REL`, `OWNER_REL`, `VERDICT_REL`, `BOOK_REL`, `_check_manifest`, `_check_checkers`, `_check_owner`, `_safe_relative`, `evaluate`.
- `step4/assemble.py` and `step4/pdf_proof.py` for the artifact the gate hashes.
- `testing/run_all_tests.py` for the runner that records counts.
- `runtime/step5/verdict.json` is written by `evaluate` and is not an Owner decision.

Not inspected in depth: the real `runtime/step5/` ledger of any live chapter (none exists in this checkout), the Owner mailbox, and any signed Owner acceptance record.

Test isolation: every test builds its own root under pytest `tmp_path` and writes only there. No network, no subprocess, no live server.

## 2. User stories

- US-S5-01: As the Owner, I need the gate to refuse to say ACCEPTED when the reviewed bytes changed, so approval cannot leak onto a different revision.
- US-S5-02: As the Owner, I need my signature to be the only way to ACCEPTED, so automated success never signs for me.
- US-S5-03: As an auditor, I need a failing checker or a missing checker file to keep the gate closed, so technical evidence cannot be skipped.
- US-S5-04: As a reader of reports, I need one exact verdict vocabulary, so no report invents a softer word.
- US-S5-05: As the security owner, I need manifest paths that escape the root to be refused, so the gate cannot be pointed at arbitrary files.
- US-S5-06: As the operator, I need the gate to run offline on local files only, so acceptance does not depend on a remote service.
- US-S5-07: As a reviewer, I need absent evidence to be rejected rather than treated as passing.
- US-S5-08: As Chief, I need the regression runner to record the real pytest counts, so user stories and acceptance criteria rest on numbers that were actually produced.
- US-S5-09: As a maintainer, I need the story document and the executable index to agree.

## 3. Acceptance criteria

| ID | Criterion question | Maps to | Verdict rule | Evidence source |
| :--- | :--- | :--- | :--- | :--- |
| AC-S5-01 | Is the gate closed when the manifest is absent or the reviewed bytes changed? | X-01, X-06 | PASS only if both the missing manifest case and the tampered bytes case end in REJECTED | TC-S5-01, TC-S5-02 |
| AC-S5-02 | Does ACCEPTED require an Owner signature bound to this exact hash? | X-04, gate rule 5 | PASS only if a missing signature yields HELD_STEP3 and a signature for another hash yields a non ACCEPTED verdict | TC-S5-03, TC-S5-04 |
| AC-S5-03 | Does a failing or absent checker file keep the gate closed, and does complete evidence accept and persist a verdict? | gate rule 4 | PASS only if failing checkers and absent checker files are REJECTED, and complete evidence is ACCEPTED with `runtime/step5/verdict.json` written | TC-S5-05, TC-S5-06 |
| AC-S5-04 | Is the verdict vocabulary exact? | X-05 | PASS only if every value produced belongs to ACCEPTED, REJECTED, HELD_STEP3 | TC-S5-07 |
| AC-S5-05 | Can a manifest entry address a file outside the root? | X-03, X-06 | PASS only if traversal and absolute paths are refused and the verdict is REJECTED | TC-S5-08 |
| AC-S5-06 | Does the gate stay offline? | X-03 | PASS only if the module imports no HTTP client, no socket and no subprocess | TC-S5-09 |
| AC-S5-07 | Is absent evidence rejected rather than counted as passing? | X-01 | PASS only if a missing checker file yields REJECTED with a checker reason | TC-S5-10 |
| AC-S5-08 | Does the regression runner record real counts? | X-01, X-05 | PASS only if the runner keeps JUnit output, records `pytest_rc`, continues past collection errors and degrades gracefully without the Allure plugin | TC-S5-11 |
| AC-S5-09 | Do this document and the executable index agree? | X-02 | PASS only if every indexed test exists, every AC and TC id appears in this file, sections 1 to 7 are present and the file has no forbidden dash | TC-S5-12 |

## 4. Implementation questions

- IQ-S5-01: Does `evaluate` treat an unsigned but otherwise complete chapter as HELD_STEP3 or as REJECTED? Observed: HELD_STEP3. Owner confirmation of that distinction is not recorded.
- IQ-S5-02: Who is allowed to write `runtime/step5/owner_acceptance.json`? The code only reads it. The write path is the Owner UI or a manual Owner action.
- IQ-S5-03: Is the checker set closed? `_normalise_checkers` accepts either a list of objects or a name to ok map, so a new checker name enters without review of the gate.
- IQ-S5-04: Should a stale verdict from a previous revision be deleted when the manifest changes? Observed: `verdict.json` is overwritten on each `evaluate` call only.
- IQ-S5-05: Is the PDF proof run a gate input? Observed: no. The gate reads the manifest and the checkers only, so a missing PDF proof does not close the gate.
- IQ-S5-06: Which runner counts are authoritative when the Allure plugin is absent? Observed: the JUnit XML converted locally; `latest_summary.json` records `allure_plugin: false`.
- IQ-S5-07: Does the gate read the Step 3 checker results of the same revision it hashes? Partly: chapter bindings are checked when present, but a checker file without bindings passes that check.
- IQ-S5-08: Is `HELD_STEP3` the right word when the manifest itself is missing, or should that be REJECTED? Observed: missing manifest is REJECTED.

## 5. Test cases

| TC | Test | What it proves |
| :--- | :--- | :--- |
| TC-S5-01 | `test_tc_s5_01_missing_manifest_is_not_accepted` | Without a manifest the verdict is REJECTED with a manifest reason |
| TC-S5-02 | `test_tc_s5_02_revision_mismatch_is_rejected` | Bytes changed after review produce REJECTED and a sha256 mismatch reason |
| TC-S5-03 | `test_tc_s5_03_missing_owner_signature_holds_step3` | Complete technical evidence without the Owner is HELD_STEP3, never ACCEPTED |
| TC-S5-04 | `test_tc_s5_04_owner_signature_for_other_hash_is_rejected` | An Owner signature for a different revision does not accept this one |
| TC-S5-05 | `test_tc_s5_05_failed_checker_blocks_acceptance` | A failing checker forces REJECTED even with a valid signature |
| TC-S5-06 | `test_tc_s5_06_complete_evidence_accepts_and_writes_verdict` | Complete evidence is ACCEPTED and the verdict is persisted to disk |
| TC-S5-07 | `test_tc_s5_07_verdict_vocabulary_is_exact` | Every produced verdict belongs to the allowed set |
| TC-S5-08 | `test_tc_s5_08_manifest_paths_cannot_escape_root` | Traversal and absolute manifest paths are refused |
| TC-S5-09 | `test_tc_s5_09_gate_is_offline_and_local` | The module contains no HTTP client, socket or subprocess use |
| TC-S5-10 | `test_tc_s5_10_missing_checker_file_is_rejected` | Absent checker evidence is REJECTED, not assumed passing |
| TC-S5-11 | `test_tc_s5_11_runner_records_real_counts` | The runner keeps JUnit output, records `pytest_rc`, continues past collection errors and handles a missing Allure plugin |
| TC-S5-12 | `test_tc_s5_12_story_document_and_index_agree` | This document and `STORY_INDEX` agree, sections 1 to 7 exist, and the file has no U+2013 or U+2014 |

## 6. How to execute

```
python -m pytest "mppsc new nov/step5/tests/test_story_acceptance_s5.py" -v
python "mppsc new nov/testing/score_stories.py" --step 5
```

## 7. BLOCKED, NOT_RUN and known limits

- NOT_RUN: the real Modern History acceptance ledger. No `runtime/step5/manifest.json`, no signed Owner record and no Step 3 checker run for a live chapter exist in this checkout, so the gate has only been exercised on controlled temporary roots.
- NOT_RUN: PDF proof as a gate input (IQ-S5-05). This suite does not assert it, because the gate does not read it.
- BLOCKED: the Owner `sign-off` decision. It is a human decision and stays PENDING regardless of any result here.
- Limit: tests assert the code behaviour on this revision. They do not prove that a signed chapter is factually correct or printable.
- Limit: TC-S5-11 checks that the runner records real counts by inspecting its source contract. It does not prove the numbers in any particular summary file are current.