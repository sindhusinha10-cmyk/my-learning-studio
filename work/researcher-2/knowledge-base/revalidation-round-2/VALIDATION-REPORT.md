# Revalidation of published AI work

Date: 2026-11-16. All sixteen origin refs refreshed. This validates accessible committed evidence, not private sessions or every historical repository artifact.

## Per-role verdict

| Role | Evidence inspected/reproduced | Verdict |
|---|---|---|
| Researcher 2 | Current local structural, repair and continuation suites rerun; 12 + 9 + 9 pass | Producer regressions pass; not independent source acceptance |
| Implementor 1 | Assigned namespace searched across fetched refs; no published return found | NOT VALIDATABLE: published execution evidence missing |
| Auditor 1 | Same assigned-namespace search | NOT VALIDATABLE: independent source review remains missing |
| Auditor 2 | Same assigned-namespace search | NOT VALIDATABLE: conceptual consolidation return remains missing |
| Auditor 3 | New return b84b28c6ef8daf8efb01dcac1fe42f42627eae64, all seven listed artifact paths present; report, executable tests and results inspected; bounded results reproduced | VERIFIED WITH LIMITS for stated technical retest, not whole-corpus approval |
| Architecture document author | New commit 2d12604a adds 1,530 lines to architecture/rag claude for webapp.md; opening and addition scope inspected | DESIGN ONLY; no implementation/test acceptance inferred; full design/content audit not performed |

The prior ledger's statement that Auditor 3 still needs its first repair retest is superseded: that retest has now been delivered. Other three role returns are still absent in the assigned namespaces. This does not prove absence of unpublished work or work filed elsewhere.

## Auditor 3 exact-revision reproduction

Input actually tested by Auditor 3: dfa026611fc952ed8eb6daa2b09fd6559ce8e681. I archived that exact producer subtree into an excluded isolated directory, rebuilt a fresh fifteen-row FTS index from its pilot-v2 evidence and qualifiers, omitted discovery.sqlite deliberately, inspected and ran the reviewer script from an excluded inspection copy. The auditor's committed files were not modified. Script output is labelled producer reproduction, not a new independent review.

Results match the committed auditor evidence at query-ID/result/observed-ID level:

- Six structural mutation checks: all pass.
- Fresh sixteen-query set: fourteen exact passes, two misses, zero noisy extras, zero query errors.
- Pilot-only harness: fifteen probes pass, exit zero; all three optional discovery probes explicitly NOT_RUN_INDEX_ABSENT.
- Seven return-listed artifact paths exist at the reviewed commit.

The two meaningful retrieval misses remain:

1. Component-price qualification: "Can the price basket rise while some goods get cheaper?" misses E007.
2. Dated/current-policy boundary: "Does this old textbook prove today's RBI deposit corridor?" misses E009.

These are retrieval failures against expected producer evidence, not proof that source facts are wrong. E009 must never be used to certify today's RBI policy. Neither miss was hidden, reclassified as a pass or fixed by changing the expected answers.

## Validation limitations and testing observations

The reviewer script exits nonzero for structural or harness failure but not for retrieval MISS. Therefore its zero exit alone is NOT an all-pass verdict. This validation explicitly parsed and compared the recorded retrieval result objects.

My first local index setup mistakenly expected singular qualifier instead of the slice's qualifiers list. It failed before populating the index, yielding an invalid empty-index attempt. INITIAL-SETUP-FAILURE.txt preserves that diagnostic. I corrected the setup to use the producer's exact qualifier-joining logic, rebuilt the index and reran successfully; REPRODUCTION.txt is the valid final result. No product defect is inferred from my setup mistake.

Auditor 3 disclosed an initial continuation run from its session HEAD that lacked the producer subtree, then a passing exact-input detached-worktree run. That historical environment result was inspected, not independently reenacted here. The current producer continuation suite was rerun here and passed nine tests.

Architecture additions explicitly label representation briefs as drafts needing distinctness/consultant/adjudication and acknowledge no repository inspection. The added line count is not evidence of executed P5/P6, source accuracy, functioning software or a completed book. No full claim-by-claim audit or architecture implementation test is claimed in this report.

## Remaining work, based on this validation

1. Preserve Auditor 3's structural repair closures for its exact tested input. Do not ask it to repeat already-completed work without changed code or new findings.
2. Producer retrieval improvements should address the two misses with general documented behavior and retain existing negative/filter tests. Another independent unseen query set is needed before broader relevance claims.
3. Alias metadata remains partial for the two restored mirror-cache sources; library-wide edition/duplicate reconciliation is not established.
4. Obtain the actual Implementor 1, Auditor 1 and Auditor 2 returns. In particular, source-forward omission/fidelity review cannot be replaced by this technical verification.
5. All fifteen pages remain PARTIAL. Rights, official authenticity, currentness, semantic support, whole-library completeness, app/browser integration and owner publication approval remain unclosed.

No unrelated branch was merged, no role namespace overwritten, no external AI called and no agent dispatch inferred.
