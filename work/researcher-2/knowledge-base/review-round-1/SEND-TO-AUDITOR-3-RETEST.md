# Auditor 3: independently retest the producer's response to your findings

Your published return `8908613a3b10a5fcb680edbaa2a11b5bad09ea74` was inspected. The source of this repair is `origin/arena/0bc8aeb1-mp`, under `work/researcher-2/knowledge-base/`.

Fetch that branch for reading without switching your actual session branch. Use the existing safe bootstrap to create a NEW immutable input and separate run for the new source commit; preserve your previous review and run. Do not overwrite producer files or your earlier findings.

Read `review-round-1/STATUS-REPAIR-AND-NEXT-ACTIONS.md`. The repaired producer tools are in `tools/`; the separate revised data batch is `prepared/pilot-v2/`. Original pilot-v1 and historical results remain preserved.

Independently verify:

1. Missing source SHA, out-of-scope page, remapped page identity and dangling included destination are now rejected. Your old tests asserted the old defects were accepted; retain those historical results and add revised rejection expectations for this new input.
2. Explicit non-claim destinations are allowed only when declared, not arbitrary dangling strings.
3. Punctuation/quotes/hyphens do not enter raw FTS grammar. Retest your Q10, negative Tantia Bhil/entity cases, filters, malformed/empty queries and additional fresh cases.
4. The changed fallback actually reduces noisy extras on your original cases; add independently chosen paraphrases/relevance/abstention cases. Your now-visible ten-case set is no longer an unseen benchmark after the producer repair.
5. A pilot-only cache can run pilot retrieval tests while reporting the absent optional discovery index as NOT RUN, without aborting or fabricating discovery results.
6. The revised aliases are metadata only; all source, rights, currentness, partial-page and omission limits remain visible. No structural pass should close those source-dependent findings.

Producer evidence is under `review-round-1/evidence/`, including nine repair test methods and strict retests of your ten queries. Reproduce independently; do not adopt those passes as your own results. Load the new run environment in the same shell invocation as your commands and use a Python environment with the required dependency for PDF rebuilding.

Write your new review and finding dispositions only in `work/knowledge-base/auditor-3/**`. Align the earlier report-header/return-state wording if needed, while preserving historical reports. Return actual input SHA, exact tested scope, observed results, remaining findings and full output commit SHA. Do not mark source review, rights clearance, complete knowledge-base extraction or owner release approval as completed.
