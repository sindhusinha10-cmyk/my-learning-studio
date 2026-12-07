# Step 1 scoping repair, then Modern History end to end

## Why this order

Step 2 shows PASSED and Step 3 shows READY, but both sit on a Step 1 that fails its own validator.
Verified 2026-12-07 against the live server on 127.0.0.1:8089:

| Item | Gate says | Reality |
|---|---|---|
| modern-history step1 | PASSED | FAIL |
| coverage_map | 25/60 (41.7%) ok | 117/10277 (1.1%) fail |
| gap_coverage | 15 gaps ok | 10140 gaps (98.7%) fail |

Running Step 3 now would write chapters over a skeleton where 98.7 percent of nodes have no source
mapping. That is the "builds but maps nothing to sources is not done" failure AGENTS.md forbids.
So Step 1 gets fixed first.

## Root causes (all three verified, not inferred)

**RC1. Step 1 has no per-subject state.**
`runtime/step1/skeleton.json` is a single shared file holding 10277 nodes across 42 books.
Every subject build overwrites it. `step0/server.py` hardcodes
`Step1Service(store, root=PROJECT / 'runtime' / 'step1')` at 13 call sites (lines 1983, 2002, 2020,
2031, 2044, 3096, 3121, 3134, 3152, 3165, 3192, 3212, plus the toc readers at 3546 and 3634).
`pipeline_runner.py:276` passes `book_ids=subject_books` but still writes into that shared root.
The 1.1 percent is not a content problem, it is a denominator problem: every book in the repo is
counted against one subject's coverage.

**RC2. The gate reads a stale report, and re-runs land in the wrong folder.**
`runtime/reports/subjects/modern-history/step1/validation.json` is frozen at 2026-12-06T19:40:22Z.
When validation was re-run, `write_step1_pillar` attributed the result to the subject detected from
the shared `toc.json` (which holds polity books), so the FAIL was written to
`polity/step1/validation.json`. Modern History kept its stale PASSED. The gate never saw the failure.

**RC3. `accepted: true` is not an Owner acceptance.**
`step0/subject_pipeline.py:445` sets `"accepted": status == "PASSED"`. It is a status echo, not a gate.
The real acceptance records in `runtime/step1/accepted/` are all stale-hash:
- Owner, 2026-12-06T07:09:22Z, skeleton hash `0cca5f03...` (current is `5d485959...`)
- Owner, 2026-12-06T07:06:32Z, skeleton hash `8640c1ac...`
- `E2E_Test`, 2025-12-05T18:53:07Z, consolidated_id 214

The third is an automated actor recorded as accepting an Owner gate. It violates AGENTS.md 4.2 and
must be purged. The two stale Owner records must not be treated as current acceptance either.

## Phase 1. Scope Step 1 per subject (the real fix)

1. Add a subject slug parameter to the Step 1 root so each subject gets
   `runtime/step1/<slug>/` for `skeleton.json`, `toc.json`, `state.json`.
2. Replace the 13 hardcoded `root=PROJECT / 'runtime' / 'step1'` call sites in `step0/server.py`
   with a single resolver helper. One function, one place to change.
3. Make `pipeline_runner.run_step1` write to the subject-scoped root.
4. Fix `write_step1_pillar` so the pillar subject comes from the build's own book set, never from
   `_detect_subject()` reading a shared toc.json.
5. Add a migration note: the existing shared `runtime/step1/skeleton.json` is archived, not deleted,
   so nothing is lost and no other session's evidence disappears.

**Acceptance:** a Modern History build and a Polity build can run back to back and neither changes
the other's node count. A test asserts exactly that.

## Phase 2. Stop the gate from passing on stale or unattributed reports

6. Purge the `E2E_Test` acceptance record and quarantine the two stale Owner records into
   `runtime/step1/accepted/_stale/` with a note. Do not delete evidence, do not relabel it valid.
7. Make the gate refuse a pillar report whose `generated_at` predates the artifact it claims to
   describe. Stale must read as STALE, not PASSED.
8. Write the contract test the handover asks for (Section 6, item 1): one test per endpoint the UI
   reads, asserting the report shape (`counts`, `checks`, `status`) actually exists. This is the
   test that would have caught the Step 0 report-card bug too.

**Acceptance:** re-running validation with a deliberately broken skeleton makes the gate go red.
A test proves it.

## Phase 3. Get a real Modern History number

9. Re-run Step 1 for modern-history on the scoped root.
10. Report the true coverage and gap figures, naming the file they came from.
11. Only then decide the gap-mapping work: map gap nodes to real MD sections and page ranges until
    coverage clears 90 percent and gap share falls under 10 percent.

**Acceptance:** Step 1 validation returns ok true with its own numbers supporting it, and
`validator_guard` agrees. No threshold lowered, no test deleted.

## Phase 4. Owner decisions that are not mine to make

12. C1-04 (separate PDF sheet and printed label) is BLOCKED on missing `pages.json` ledgers.
    Legion correctly refused to relabel it. I will not relabel it either. Needs an Owner call.
13. C1-09 (candidate skeleton diff to the architect) is an Owner or architect step.
14. Step 1 accept_toc and Step 5 sign-off stay untouched. I prepare and recommend only.

## Phase 5. Then Steps 3 to 5

15. Step 3 chapters and the six checkers, with per-step Allure reports.
16. Step 4 assembly, inline SVGs with `sr-only` twins, `book.html`, `book_proof.pdf`.
    Requires installing weasyprint in the step0 venv first (handover BLOCKER 6).
17. Step 5 release gate, left waiting for the Owner.

## Verification before every commit

```
cd "mppsc new nov"
python -m pytest step0 step1 step3 step4 -q
python -m py_compile pipeline_runner.py
python tools/nodash.py "mppsc new nov"
cd frontend; npm run build
```

Commit prefix `[agnt]`. Push to `origin/arena/deepai-master-factory`. No branch switch, no force push.

## Risks I am watching

- Other lanes (legion, kilo, chief) may have uncommitted work in this tree. I check `git status`
  before and after every phase and leave their files alone.
- Restructuring runtime paths touches shared state. Phase 1 archives rather than deletes.
- Zero U+2013 and U+2014 in everything I author, checked with `tools/nodash.py` before commit.
- No key or PAT is printed, logged, or committed at any point.

## What I am not doing

- Not running Step 3 until Step 1 is honestly green.
- Not auto-accepting either Owner gate.
- Not lowering the 90 percent bar to make a number look better.