# H20 harness rerun on frozen bytes

**Purpose:** answer the three Session 2 requests in the Chief dispatch by direct execution, without
claiming any registered session identity.
**Checkout:** `F:/Code by Akshat/mppsc deepai`, branch tracking `origin/arena/deepai-master-factory`
which was at `802e6e99` when this was run.
**Harness:** `work/topics/history-modern/legion/staging-h20/tests/t_harness.py`, executed unmodified.

## 1. Exact bytes tested

| Field | Value |
| :--- | :--- |
| Target | `work/topics/history-modern/legion/staging-h20/h20-staging.html` |
| Bytes | 170160 |
| SHA-256 | `a5845432fb7a5e088fd7bbb734527e7400141394fc6c907360d14a0fc1374de4` |
| Line endings | CRLF in the working tree, as reported by git for this file |
| Normalization for reading | decoded as UTF-8, no newline rewriting was applied before hashing |

The harness itself printed the same target hash on the same bytes:
`"target_sha256": "a5845432fb7a5e088fd7bbb734527e7400141394fc6c907360d14a0fc1374de4"`.

Command run:

```
python work/topics/history-modern/legion/staging-h20/tests/t_harness.py
```

Exit code 0. The harness rewrote `TEST-LOG.json` as its normal behaviour.

## 2. Actual T1 to T6 output

| Test | Name | Result | Evidence field |
| :--- | :--- | :--- | :--- |
| T1 | zero_em_en_dash | PASS | em 0, en 0 |
| T2 | no_js_completeness | PASS | scripts 0, h2_count 12 |
| T3 | print_rules | PASS | pagebreak_rule true, viewport true |
| T4 | claim_coverage_rows | PASS | tsv_rows 190, mp_section true |
| T5 | svg_semantic_twins | PASS | svg_count 3, twins_or_captions 3 |
| T6 | sibling_boundary_consistency | PASS | bridge1907 true, crossrefs 7 |

The parent session independently reproduced T1, T2, T3 and T5 on the same bytes with a separate
checker, so those are not harness-only claims.

## 3. T4 disposition, with the weakness stated

`claim_coverage_rows` returns PASS with `tsv_rows 190` and `mp_section true`.

Measured directly on `H20-CLAIM-COVERAGE.tsv`: the file has 190 data rows and 8 columns
(`claim_id`, `claim_text`, `source_id`, `edition`, `locator`, `confidence`, `use_scope`,
`gap_notes`). Filtering the rows for Madhya Pradesh specific places returns 14 rows, for example
`H20-N-140` on the Tripuri session near Jabalpur.

Honest limit: the TSV has no per-section column, so `mp_section true` is a keyword probe over the
whole file, not a mapping from each of the 12 H2 sections to its MP coverage. The MP content is real
and present in 14 of 190 rows, about 7.4 percent, but "mp_section true" should not be read as "every
section carries an MP anchor". If the requirement is per-section MP anchoring, that remains an open
gap, and it is recorded here rather than closed.

## 4. T5 disposition, with the weakness stated

`svg_semantic_twins` returns PASS with `svg_count 3` and `twins_or_captions 3`.

Measured directly: the candidate has 3 inline SVG figures, each with `role="img"`, an
`aria-labelledby` pointing at an existing `title` and `desc`, 3 `<figcaption>` elements, and 3
visible `<div class="twin">` prose twins. So the figure count is no longer 0 and the earlier
"0 SVGs" state in the dispatch is stale.

Honest limit: the `.sr-only` class is defined in the candidate CSS and used by zero elements, so the
`sr-only visual-twin` form named by `AGENTS.md` invariant 4 is not what satisfies this test. The test
is satisfied by visible twins plus captions. That is a real learner-facing equivalent, and it is also
a conformance mismatch, recorded as D-05 in `RELEASE-DEFECT-RETEST.md`.

## 5. What this does not settle

- It does not rerun the harness on the canonical chapter file, which is a different artifact.
- It does not confirm who owns Session 2 correspondence, so no ACK is claimed on its behalf.
- It does not verify the TSV row contents against the cited sources, which is the source check in
  the compliance audit dimension and is out of scope here.
