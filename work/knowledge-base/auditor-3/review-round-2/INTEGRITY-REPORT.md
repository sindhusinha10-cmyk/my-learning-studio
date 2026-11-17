# Auditor 3 follow-up — producer repair retest

**Disposition: COMPLETED_WITH_LIMITS.** This is a new, bounded verification of the producer repair input, not a rewrite or replacement of the earlier round-1 findings. The earlier round-1 artifacts and initial failures remain preserved.

## Exact input and method

- Fetched source branch for reading: `origin/arena/0bc8aeb1-mp`; session branch was not switched.
- Exact materialized producer input: `dfa026611fc952ed8eb6daa2b09fd6559ce8e681`.
- Intake: `INPUTS_MATERIALIZED_NO_AGENT_ACK`; 114 files, immutable snapshot `inputs/r2-dfa026611fc9`, isolated run `runs/baseline-dfa026611fc9`.
- Independently reviewed the round-1 repair status, repaired validator/search implementation, pilot-v2 slice and manifest; created a pilot-only FTS5 SQLite index from pilot-v2's authored evidence in the Auditor 3 cache. `discovery.sqlite` was deliberately absent. No producer or previous round-1 result was edited.
- All test outputs below are Auditor 3 observations. Producer's own nine-test suite was rerun only as a separate corroborating regression suite, not adopted as independent results.

## Finding disposition table

| Earlier finding | Independent round-2 disposition | Observed evidence / limit |
|---|---|---|
| Missing source SHA accepted | **RETESTED — repair effective** | Auditor 3 fixture mutation is rejected by revised validator. Missing SHA now raises a structural error. |
| Out-of-scope page accepted | **RETESTED — repair effective** | Added page outside explicit source/page set is rejected. |
| Page ID could be silently remapped | **RETESTED — repair effective** | Changed page ID with evidence backlinks also changed is still rejected as ID/location mismatch. |
| Included coverage destination could dangle | **RETESTED — repair effective, with declaration rule** | Arbitrary `ARBITRARY` destination rejected; explicit `SECTION-X` declared in `destinations` accepted. |
| Source content hash and ID could disagree | **RETESTED — repair effective** | Changed SHA while retaining source ID is rejected. |
| Raw FTS grammar exposed to punctuation | **RETESTED — repair effective on sampled cases** | Q10, negative entity strings, hyphenated terms, punctuation-only, unclosed quote, operator words, and query punctuation completed without FTS SQL errors. Malformed/empty input returns no hits; query bound is 4096 chars. This is a finite regression sample, not proof for all Unicode/input. |
| Natural-question fallback produced noisy extras | **IMPROVED on original visible 10-query set; broader issue remains** | Retested original round-1 set against pilot-v2: 10/10 strict exact ID sets, no extras/misses. This is now exposed/trained-on data, not an unseen benchmark. In fresh set, 14/16 strict exact; 2 expected paraphrases missed. |
| Producer retrieval harness aborted when discovery absent | **RETESTED — pilot-only behavior works** | Pilot-only cache held 15 authored evidence rows, no discovery index; producer harness exited 0, ran 15/15 pilot probes, and marked all 3 discovery probes `NOT_RUN_INDEX_ABSENT`. No discovery result fabricated. |
| Pilot aliases absent | **PARTIALLY ADDRESSED** | All five pilot sources now have `aliases` list fields; the three tracked sources list their selected path. Two cache sources list only their restored local cache paths, not a verified wider alias set. No global duplicate-path/edition reconciliation follows. |
| Source authenticity, rights, currentness and source-forward omission | **OPEN — unchanged** | All sources remain `NO_RAW_TEXT_EXTERNAL_EXPORT`; authority not independently authenticated; packets keep explicit historical/edition caveats. All 15 pages remain `PARTIAL`. Structural pass cannot detect a fact and all its links removed. |

## Actual observed checks

- Revised pilot-v2 structural validator: `PASS`, no structural errors. Pilot-v2 has 5 sources, 15 evidence units, 15 scoped page rows, all partial, vectors `NOT_BUILT`.
- Six independent structural mutation checks passed (the six named above). The source data fixture uses the producer test's small valid synthetic fixture as a starting object, then makes Auditor 3 mutations and asserts specific revised rejection behavior. No test mutates the producer corpus.
- Producer `test_review_repairs.py`: all 9 tests passed. This is recorded as a producer-authored regression run, distinct from our six independent checks.
- Producer `test_validate_slice.py`: all 12 original synthetic tests passed.
- Our round-1 query set re-run using current repaired search implementation: 10/10 strict exact expected ID sets, no extras and no errors.
- Fresh round-2 retrieval set: 16 queries, 14 strict exact, 0 noisy extras, 2 misses, 0 errors. Misses: (a) “Can the price basket rise while some goods get cheaper?” did not retrieve inflation evidence E007; (b) “Does this old textbook prove today's RBI deposit corridor?” did not retrieve dated SDF evidence E009. Both are valid meaningful misses despite the repaired fallback. They expose lexical token/fallback limitations; do not score as source errors.
- Fresh cases also exercised literal quoted Tantia Bhil negative (no conflation), Tantia-Bhil, Tantia Tope, topic filters, empty/punctuation-only input, unclosed quote, boolean operator words, exact WPI/CPI terms and a literal OR query.
- Discovery-optional harness: pilot index had 15 rows; no `discovery.sqlite`; harness output 15 pilot probes and three explicit `NOT_RUN_INDEX_ABSENT` discovery states, exit 0.

## Continuation suite and environment-dependent retest

The first `test_continuation.py` invocation from the session branch ran 9 tests; 4 errored because it calls `git archive HEAD` and assumes `work/researcher-2/knowledge-base` exists at the session branch HEAD. It does not: the producer tools exist on the fetched input ref. I then created a disposable detached worktree at the exact tested input commit (without switching the session branch), explicitly reacquired the two pinned cache PDFs inside that disposable tree (`HASH_MATCH`), and reran with PyMuPDF available in `/tmp/r2audit-deps`. The exact-input rerun passed **9/9**. The first failure is retained as an environment/ref-selection observation; the corrected isolated retest is the final disposition. Cache mirror provenance remains unauthenticated/rights-limited as previously stated.

## Still unclosed

No source-forward fidelity or omission review, rights decision, official-host byte authentication, title/edition/currentness review, semantic entailment, OCR, full-library discovery/retrieval, vector search, browser/app test, or release approval was done. The two mirror PDFs' hashes identify restored bytes only; no permission or official provenance inferred. Fresh retrieval misses show the fallback remains incomplete; the success on original visible queries is not general semantic-retrieval validation. Technical repair findings above are scoped to exact producer input `dfa026611fc952ed8eb6daa2b09fd6559ce8e681` and its five-subject pilot-v2 batch.
