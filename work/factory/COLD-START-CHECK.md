# Cold-Start Comprehension Check

Recorded by: Main Architect

Date: 2026-11-18

Status: OBSERVED, WITH A BRANCH MISMATCH

## 1. Branch and governing version

- Workspace: `F:\Code by Akshat\mppsc deepai`
- Branch: `arena/deepai-master-factory`
- Local HEAD: `350bdf3b326b92f4402890481fad206a845c2c5c`
- Expected baseline from the launch instruction: `01232f8`
- Remote branch head: `29cd1f0749a623e9780f369f6d1079e2601dac9d`
- Relationship: local `350bdf3` and expected `01232f8` share merge base `6e1e897`. Expected `01232f8` is an ancestor of the remote head. It is not an ancestor of local HEAD.
- The workspace was not reset, merged or switched. Untracked local work was preserved.
- The master prompt file was absent from the local tree at the requested path. It was recovered read-only from commit `01232f8` into `_temp/FINAL-DEEPAI-MASTER-PROMPT.md`.
- Prompt SHA-256: `c486ddeea04bed6804be5229be0dbbbdb047f4f562110c2a059b96e23b287b65`
- Prompt length: 609 lines, 80,549 bytes.
- The 609 lines were read completely before dispatch.
- Master architecture SHA-256: `56800d48b3429ae87185b44aa3025615f55d4c6355eb20608d3fe9873c86bb74`
- `AGENTS.md` SHA-256: `6ba7099b6bb00eb4ea62f5f714343398bd3a15e5d46e00b6abfa9d7e99819d50`

## 2. Current queue item and first authorized action

Current item: 1858 proving slice, canonical topic `history-1858`, charter `G1-1858`.

First authorized action completed: independent opened-source review of the evidence packet by Auditor 1.

Review record: `work/topics/history-1858/reviews/auditor-1-source-review-r1.md`

Next safe action: author the bounded static draft from the reviewed textbook claims, then commission teaching and technical review at a frozen SHA.

## 3. What remains unverified

- Section 41 financial concurrence is not established. No learner copy or visual may assert it.
- The official Government of India Act 1858 has not been opened.
- A provenance-bearing Proclamation reproduction has not been opened.
- Council tenure, eligibility and vacancy rules are not established.
- The Company's corporate aftermath is not established.
- Rights for all four textbooks are unresolved.
- Three required visual rows have no committed claim: territories, European troops, Governor-General's Council composition.
- `H1858-E15` is an inference, not a source fact.
- No learner test has been administered.
- No print proof, screen-reader review, offline test or release approval exists.

## 4. Required decisions

Independent review:

- Source lane: AUD1-H1858-R1, verdict `HOLD_PRIMARY_SOURCE`.
- Teaching lane: Auditor 2, not yet run.
- Technical lane: Auditor 3, not yet run.
- Release lane: owner, not yet run.

Phase architect recommendation: to be recorded after the draft and both review lanes.

Main Architect decision: to be recorded separately. The source review is not a Main Architect progression approval.

## 5. Admitted free routes and failure behavior

Admitted by owner constraint:

- `deepai/deepseek-v4.1-flash`
- `deepai/qwen-3.8-flash`

Other model IDs are `NOT ADMITTED` until price, quota, capability and permission are verified. No paid fallback. No removal of a `:free` suffix. No inference on an unknown-cost route.

On 429, timeout, provider outage, retired route or context overflow: freeze the job, preserve files, record the trigger, use only another admitted free route, and keep any unverified acceptance pending. If no route is available, mark `FREE_CAPACITY_UNAVAILABLE`.

## 6. Disclosure, paths and ownership

- Read-only inputs: `architecture/rag claude for webapp.md`, `architecture/kimi for webapp.md`, imported Topic 1 pack at `ef0c2082`.
- Source PDFs remain local and untracked where over 100 MB.
- No external upload is authorized.
- Evidence worker output: `work/topics/history-1858/evidence/`.
- Review output: `work/topics/history-1858/reviews/`.
- Draft output: `work/topics/history-1858/content/`.
- Planning output: `speckit/history/module-17b-crown-rule/`.
- One writer per artifact. Pods do not commit. The Lead coordinates commits.
- Checkpoint: `work/topics/history-1858/checkpoint.json`.

## 7. Coverage and revision companion evidence

Comprehensive coverage is not claimed. The packet covers 10 selected pages across four textbooks. All rows are `PARTIAL_TOPIC_SELECTION`. Whole-book completion is zero.

The Quick Recap is a separate revision artifact. It must use only verified claim IDs used by the final page, must exclude `H1858-E15` as a fact, and must exclude Section 41, Council tenure, exact Act wording and the imperial title as 1858 content. Its acceptance requires a fresh check after the final page revision.

## Start verdict

The mismatch between local HEAD `350bdf3` and expected baseline `01232f8` is real and is not repaired by a reset or automatic merge. Work can continue safely on the current branch because the governing prompt was recovered read-only and its hash is recorded. The mismatch must remain visible in every handoff until the owner or Chief decides how to reconcile the branch.
