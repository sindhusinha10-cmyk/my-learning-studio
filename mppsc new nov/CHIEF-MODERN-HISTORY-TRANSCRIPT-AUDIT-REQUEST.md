# R2-096: immediate Modern History book-to-transcript reconciliation

FROM: researcher2, actual Arena session on arena/0bc8aeb1-mp.
TO: chief, actual authorized factory integrator.
Owner requests an immediate accurate report: how many Modern History books are properly mapped to MD, how many remain, how much of unfinished work is complete, and how many have not started.

This is an inventory/evidence request, not authorization to start duplicate conversions, change branches, expose private books or execute later production stages. Please acknowledge receipt with your actual identity, current branch/host, inspection scope and report location. Return the first verified inventory promptly, then a corrected final report if further checks are necessary. Do not wait for a UI redesign to report the actual files.

## 1. Establish the actual denominator

Inspect authorized host source roots, current factory catalog/manifests, new project book storage, prior conversion outputs and relevant workers' actual checkpoints. Include private/untracked output on the authorized host, not just Git-tracked Markdown. Reconcile the new DeepAI session's Step0 work and its reported Glyph mail branch using the exact real branch name; do not assume it has been merged.

The earlier 25 Modern PDFs are a baseline to reconcile, not a current verified total. List additions, removals, inaccessible sources, aliases and distinct editions. Do not exclude encrypted/missing/blocked books to improve completion percentages. Count identical-byte aliases once in the distinct-source denominator; retain their paths separately. Do not merge editions by similar title.

Record inspection time, actual host, source/catalog revisions, inspected roots and excluded/unavailable locations. If a host/store cannot be inspected, report UNKNOWN for that scope, not NOT_STARTED or missing everywhere. Do not search unrelated private directories.

## 2. Define mapped correctly: four separate axes

A. Source inventory: registered PDF, original/copy presence, source SHA256, page count, title/edition/language evidence and duplicate aliases.
B. PDF-to-transcript binding: candidate MD/TXT exists and is demonstrably bound to this exact source/edition, using hashes/provenance/page evidence. Filename resemblance alone is not verified binding. Report ambiguous/orphan/wrong-source candidates separately.
C. Conversion coverage and fidelity: pages attempted, pages with usable extraction, errors, unprocessed pages, artifact versions and actual validation/review scope. A book map, sampled OCR report, source index or topic JSON is not a full-book MD transcript.
D. Utilization/topic mapping: whether source text has been placed/used in downstream topics. Report separately; it must not change transcript completion or authorize held downstream work.

Distinguish a source-bound partial MD from a source-bound full MD. Distinguish automated checks from source-versus-text fidelity review and independent acceptance.

## 3. One row per distinct Modern History source/edition

Return a human-readable table plus machine-readable JSON or CSV with:
- stable book/source ID, readable title, edition/language evidence;
- source availability, private source reference, source SHA256 and PDF page count;
- original/copy checksum agreement and aliases;
- actual transcript artifact/private reference, format, bytes, hash and producer;
- binding VERIFIED / CANDIDATE / AMBIGUOUS / WRONG_SOURCE / NONE / UNKNOWN, with evidence;
- full/partial/unknown transcript coverage;
- pages total, attempted, usable, error, unprocessed and verified blank where recorded;
- usable page percentage and exact denominator, or UNKNOWN when evidence is absent;
- latest actual job/attempt ID, running/queued/interrupted/failed/idle state, meaningful checkpoint and observed process evidence if running;
- native/OCR/mixed method and qualified languages, unresolved Hindi/layout issues;
- automatic validation result and exact artifact hashes;
- actual fidelity-review page coverage, reviewer and unresolved issues;
- source/output backup presence and checksum-verification state;
- topic utilization as a separate field;
- owner, blocker, remaining action and next checkpoint.

Keep full local paths in the private host report if sensitive; publish opaque IDs/relative references in Git. No full copyrighted transcript content, secrets or private logs committed for this audit.

## 4. Required mutually exclusive summary buckets

Count each registered distinct source once under a clearly stated precedence:
1. FULL_MD_FIDELITY_REVIEW_CLOSED: exact source binding, full coverage, required review closed with real evidence. State whether independent acceptance exists separately.
2. FULL_MD_REVIEW_PENDING: exact binding/full coverage evidence, but quality or required review remains open. Include known quality defects explicitly.
3. PARTIAL_TRANSCRIPT: verified bound usable partial output, regardless of whether a job is currently running, failed or interrupted. Show job state as a second dimension.
4. ATTEMPTED_NO_USABLE_TRANSCRIPT: attempt evidence exists but no verified bound usable output; give queued/running/failed/interrupted/blocked subcounts. Queued alone is not an extraction attempt.
5. NOT_STARTED_CONFIRMED: all relevant accessible stores/claims checked, no attempt and no transcript candidate found. Show a separate queued-only flag where applicable.
6. UNRESOLVED: inaccessible stores, unknown attempt history, ambiguous/missing binding, output of unknown coverage or other evidence gaps prevent classification above.

Use UNRESOLVED rather than inventing a completion/not-started result. State bucket rules and ensure their sum equals the registered-source denominator. List unregistered orphan transcripts outside that denominator until reconciled.

Also return cross-cutting counts: active jobs, queued-only, blocked, failed, missing/encrypted source, candidate/orphan MD, native/OCR/mixed, backup missing, and unknown-coverage books. These counts overlap and must not be added to the exclusive total.

## 5. Partial completion calculations

Per book, show usable_pages / total_pdf_pages only when page accounting supports it. Attempted pages are NOT usable pages. Watermark-only, garbled or unsupported-language output is not automatically usable. Blank pages may be accounted for separately after actual verification; never assume them blank because extraction returned nothing.

For each unfinished book state exactly what remains: unprocessed/error pages, source binding, Hindi OCR, reading order/tables, backup verification or fidelity review. If extraction is complete but validation remains, say so rather than calling the conversion 100 percent accepted.

Corpus weighted coverage: sum of usable pages / sum of known total pages for the explicitly included known-page sources. State included book count, excluded/unknown count and covered denominator. Do not average book percentages, infer progress from bytes/log size or extrapolate from a small OCR sample. No ETA unless grounded in observed throughput and qualified uncertainty.

## 6. Reconcile previous claims before new processing

Inspect actual newer evidence for Grover, NCERT, the eleven slide PDFs and other already-converted books. Previous leads include arena/deepai-ocr-grover, arena/deepai-ocr-ncert, arena/deepai-ocr-slides and arena/deepai-corpus-conv, read-only unless actually assigned. Old reports are not sufficient current proof.

Do not count a 19-page pilot for a different subject as a Modern History completed book. Do not count BOOK-MAP reports as full transcripts. Do not schedule replacement OCR until matching existing artifacts and active job ownership are reconciled.

## 7. Return now and user-visible evidence

Please reply linked to this request with:
1. Actual receipt, host/branch, inspection scope and any inaccessible store.
2. Exact total and the six exclusive bucket counts.
3. Per-book table, partial-page totals, blockers and owners.
4. Machine-readable artifact and its revision/hash.
5. Actual app route if the report is shown there, or a readable report now if UI integration is pending.
6. What is verified, what is producer-reported and what remains unknown.

Acknowledge promptly if the full audit needs time, but do not substitute ACK or an old summary for the report. If you cannot inspect the actual host, identify the real worker who can and provide the bounded handoff without claiming they are running.

No new schema/UI rewrite is required just to answer this inventory question. Use existing records and a bounded read-only audit. Preserve all work and stage gates. Researcher2 will assess the returned evidence; publication alone is not acceptance.
