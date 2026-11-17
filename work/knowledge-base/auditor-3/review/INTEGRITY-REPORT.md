# Auditor 3 — integrity and omission review

**Round-1 historical report (input `0f1add97bcaaf56ffe5a38c96f335e110d9ddfb3`): bounded technical review completed with limits; not an acceptance or source-fidelity sign-off.** Round-2 repair retest for input `dfa026611fc952ed8eb6daa2b09fd6559ce8e681` is recorded separately in `review-round-2/INTEGRITY-REPORT.md`; neither report closes source-dependent findings.

## Scope and provenance

The reviewed input is the safely materialized commit `0f1add97bcaaf56ffe5a38c96f335e110d9ddfb3` in the immutable Auditor 3 snapshot, with a separate run copy at `runs/baseline-0f1add97bcaa/`. Producer artifacts are treated as inputs, not independent evidence. The pilot was rebuilt in the run copy using PyMuPDF installed outside the repository under `/tmp/r2audit-deps`; no Researcher 2 or canonical app files were edited. See `INTAKE-MANIFEST.json` for file-level intake identity.

The rebuilt pilot contains 5 sources, 15 explicitly scoped PDF page positions, 15 `PARTIAL` page rows, 15 evidence units, 15 coverage rows, and 15 claims. The 15/15 denominator is **only the declared selected-page set**; it is not whole-book or chapter completeness. All pages are marked partial. Some printed page labels are null. The identity checks found no dangling source/page/evidence/claim/coverage references, no duplicate IDs, no source hash mismatch, no source PDF page-count mismatch, and no batch-manifest hash mismatch in this rebuilt copy. Reproducible detail is in `evidence/INTEGRITY-AUDIT.json` and `tools/audit_integrity.py`.

## Independent test of the starter validator

The inherited 12-test suite passes against synthetic cases, and the rebuilt pilot passes the producer structural validator. Auditor 3 added six tests which explicitly demonstrate what that structural pass does not establish. In disposable in-memory copies, the producer validator accepts: a removed source SHA-256, an extra page outside declared scope, a page ID that no longer encodes source/page location (with links updated), and an `included` coverage row pointing at a nonexistent claim. Auditor-owned supplemental checks reject these. A scratch-copy manifest drift test also detects altered `claims.jsonl` without modifying the pilot. All six supplemental tests pass; run with:

```sh
. work/knowledge-base/auditor-3/RUN-ENV.sh
PYTHONPATH=/tmp/r2audit-deps python work/knowledge-base/auditor-3/review/tools/test_integrity_findings.py
```

A separate producer demonstration shows the deeper omission blind spot: removing a mapping fails, but deleting a fact and every link to it can leave a self-consistent slice that passes. Structural cross-reference checks cannot prove that source content was not omitted.

## Integrity observations and limitations

- Source IDs agree with local SHA-256 values and source page counts for the five rebuilt sources. Two excluded-cache PDFs were reacquired from pinned third-party mirrors with exact hash matches; this authenticates local bytes to the supplied hashes only, not to official-host bytes or rights.
- Producer inventory records 237 tracked PDF/EPUB/DOCX paths, 118 candidate paths, 215 unique present byte objects, and exact duplicate path groups. The pilot's three tracked source objects each map to one candidate path. The two mirrored-cache sources are outside that tracked-candidate inventory. Consequently, the five-source pilot is not an inventory-wide alias/identity audit; duplicate alias preservation and authority/edition review remain separate work.
- All five external-AI packets say raw source text is withheld and provide authored paraphrases plus locators/qualifications. This reduces redistribution exposure but also prevents an external recipient from verifying the claims from the packet alone. Packets state pending authority/edition checks and no independent acceptance. No raw source passage or full PDF should be inferred as rights-cleared.
- Page rows are partial and selected; image/diagram/table/footnote modality review is not complete. No source-forward omission search, semantic entailment review, primary-source corroboration, legal currentness check, or independent pedagogy/linguistic review was performed here.
- Test work identifies structural validator gaps; the producer validator itself was not modified. Any repair to producer files is out of scope.

## Results and owner actions

No hard integrity inconsistency was detected by the Auditor 3 checks in the rebuilt pilot. That result means only that audited local references, selected denominators, byte hashes, and batch hashes reconcile. It does **not** establish truth, completeness, official source identity, legal authority, rights, or acceptance. Keep vectors `NOT_BUILT`; do not claim semantic search. Continue with independent source-forward page review and rights/authority assessment by the designated reviewers, and remedy validator gaps only in an authorized implementation namespace.
