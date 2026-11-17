# Auditor 3 — failures, repairs, and retests

| Event | Observed failure | Action / retest | Remaining limit |
|---|---|---|---|
| Pilot-source restoration, first pass | Two excluded-cache PDFs were missing (`MISSING_REACQUISITION_NEEDED`). | Used the supplied explicit pinned `restore_pilot_sources.py --fetch`; both bytes returned `HASH_MATCH`. Rebuilt pilot in isolated run. | Third-party mirror provenance remains unauthenticated against official hosts; no rights/currentness clearance. |
| Pilot build, first pass | `ModuleNotFoundError: pymupdf`. | Installed PyMuPDF only to `/tmp/r2audit-deps`; reran with `PYTHONPATH=/tmp/r2audit-deps`; 15 evidence units, 15 partial page rows and five packets produced. | Environment dependency is external to repo; rebuild needs that dependency or equivalent. |
| Producer synthetic-validator test invocation | First run from repository root failed because test fixture creation assumes run-root working directory. | Reran in corrected environment; 12/12 tests passed. Auditor added six independent tests, all passing. | Original script's working-directory assumption remains; producer file not patched. |
| Retrieval producer harness with rebuilt pilot only | Fails before completing because it also probes discovery and `.cache/.../discovery.sqlite` does not exist (`Rebuild required`). | Correctly treated as unavailable—not fabricated a discovery result. Producer pilot FTS index exists and was queried separately using Auditor 3's `run_independent_retrieval.py`. | Full-corpus discovery retrieval remains untested; run only if the discovery index is explicitly rebuilt with source-scan limits and cache identities recorded. |
| Independent retrieval Q01–Q09, initial draft | Four query strings contained punctuation not accepted by the raw FTS5 query grammar; observed `OperationalError: fts5: syntax error near "?"`. | Changed Q04–Q07 to punctuation-free natural questions and reran. | This adjusted set does not erase the interface's raw FTS query-grammar exposure. |
| Independent retrieval Q10 | `Forty-second Amendment, section 2?` produced `OperationalError: no such column: second`; this is an FTS syntax/tokenization error, not a no-result response. | Recorded as `QUERY_ERROR` in final result set; producer search implementation was not changed. | Robust query normalization/escaping and safe user-facing error behavior remain unimplemented. |
| Independent retrieval, Q04/Q05/Q07 | Queries found expected evidence but also returned unrelated extra evidence IDs under OR-token fallback. | Runner repaired to distinguish `NOISY_EXTRA_HITS` from strict pass; retained full returned IDs, rank, statements and qualifiers. Final counts: 6 clean passes, 3 noisy extra-hit cases, 0 misses, 1 query error (10 total). | OR fallback boosts recall but dilutes precision; relevance is not calibrated. No relevance-grade or confidence claim. |
| Validator negative fixtures | Producer validator accepted missing SHA, extra out-of-scope page, page ID/location mismatch with backlinks updated, and included coverage with nonexistent claim destination. | Auditor-owned strict checks catch each; all six tests pass including manifest drift on a disposable copy. | No producer validator patch made. The validator still cannot establish content completeness or semantics. |
| Omission demonstration | Removing one mapping is detected; removing a fact and all its links can remain structurally valid. | Recorded as a tool limitation; independent source-forward review is required. | Not resolved by schema or cross-reference validation. |

## Commands / repeatability

From repository root, with the current run environment:

```sh
. work/knowledge-base/auditor-3/RUN-ENV.sh
PYTHONPATH=/tmp/r2audit-deps python "$R2_KB_ROOT/tools/build_pilot.py"
PYTHONPATH=/tmp/r2audit-deps python "$R2_KB_ROOT/tools/validate_slice.py" "$R2_KB_ROOT/prepared/pilot-v1/slice.json"
PYTHONPATH=/tmp/r2audit-deps python "$R2_KB_ROOT/tools/test_validate_slice.py"
PYTHONPATH=/tmp/r2audit-deps python work/knowledge-base/auditor-3/review/tools/audit_integrity.py
PYTHONPATH=/tmp/r2audit-deps python work/knowledge-base/auditor-3/review/tools/test_integrity_findings.py
python work/knowledge-base/auditor-3/review/tools/run_independent_retrieval.py
```

`/tmp/r2audit-deps` is ephemeral and not a deliverable; use an environment with compatible PyMuPDF if repeating after sandbox reset. The harness's attempted discovery query was a documented failure, not a benchmark result. No original producer artifacts were patched.
