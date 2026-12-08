# Step0 validation protocol

Status: documented design from the Owner/Researcher2 discussion. Implementation and independent acceptance remain separate. Applies to existing imported transcripts and new deterministic conversions.

## 1. Five separate questions

1. Is the transcript bound to the correct PDF/edition?
2. Is every source page accounted for?
3. Is text faithful, legible and in the correct order?
4. Are originals, outputs and backups intact?
5. Does the app report actual state and recover safely?

A process exit code, hash, automatic quality score or generated MD alone cannot answer all five.

## 2. Methods and limitations

| Method | Required evidence | Limitation |
| --- | --- | --- |
| Binding/integrity | PDF and transcript hashes, edition/provenance, exact versions | Hashes prove bytes, not text fidelity |
| Page accounting | Outcome for every PDF page, reconciled counts | Processed does not mean usable |
| Whole-book heuristics | Empty/short text, encoding, repetition, watermark, script loss, truncation warnings | Thresholds are fallible, evidence must be inspectable |
| Layout inspection | Columns, order, headings, captions, footnotes and table relationships | Difficult layouts need actual visual review |
| Second-method comparison | Targeted second native extractor or qualified local OCR disagreement report | Engines may agree on the same error |
| PDF/text review | Exact source page beside versioned extracted text, actual findings/reviewer | Sample coverage cannot establish full-book fidelity |
| Application tests | Import/download/auth/restart/retry/cancel/status/backups | Workflow correctness is not scholarly fidelity |

Use a combination. Do not enable external AI correction or upload private sources as a hidden validation step.

## 3. Source binding before quality claims

Store stable source/book ID, source SHA256/page count, title/edition/language evidence, transcript hash/version, producer/method and full/partial/unknown coverage. Existing MD without provenance is a candidate. Inspect distinctive beginning/middle/end passages and structure to support edition matching; record uncertainty. A few matching passages do not prove completeness. Preserve original transcripts unchanged; metadata can be sidecar/database records.

## 4. Page ledger

For each source PDF index store method, attempted status, output locator, usable/failed/unknown outcome, warnings, actual blank verification if any and review state. Printed page labels are separate and only recorded when known. Maintain immutable references to source/transcript versions.

Keep ledger in sidecar/database storage alongside readable canonical UTF-8 MD. Account for all pages exactly once. Empty extraction is not a verified blank page; watermark-only text is not usable body text. Partial failures stay visible. Distinguish attempted, usable, error, unprocessed and verified blank, and define whether counts partition or overlap.

## 5. Automatic checks across all pages

Check missing/duplicate page records; empty/unusually short output; malformed UTF-8/replacement characters; watermark/repeated-header dominance; suspicious repeated page text; unexpected script loss against source-language evidence; truncation/missing sections when detected; extraction/OCR errors; hash changes; backup existence and checksums.

Persist PASS / WARNING / FAIL / NOT_CHECKED per check with method, version, thresholds, evidence and uncertainty. No opaque 98-percent quality badge. Blank candidates need visual confirmation. Unsupported Hindi OCR is an explicit blocker, not successful extraction.

## 6. Targeted independent-method comparison

Native-readable PDFs: primary native extraction, compare suspicious/selected pages using another native extractor or qualified local OCR. Scanned PDFs: optional second qualified local OCR where available and authorized. Highlight disagreements in names, dates/numbers, negation, Hindi conjuncts, table cells and reading order. Avoid duplicate whole-corpus OCR by default. Agreement is supporting evidence, never proof of accuracy or a substitute for independent reviewer identity.

## 7. UI review workflow

Validate starts a durable report job for exact source/transcript/settings hashes. Review pages opens rendered PDF page beside corresponding text, with previous/next/go-to and filters for suspicious/unreviewed pages. Support zoom and readable text. Annotations: missing text, wrong order, OCR error, table issue, other; save evidence, disposition and actual trusted reviewer identity.

Review covers the exact transcript version, not a silently edited artifact. Corrections produce a new derived version with provenance and appropriate rerun/review requirements. Do not overwrite the original extraction. Changed source/output invalidates previous validation as current evidence.

Triage selection: beginning/middle/end, method/language changes, chapter transitions, columns/tables/footnotes, poor scans, every flagged page and a recorded random selection from apparently clean pages. Record selection method and actual coverage. This is risk-based sampling, not a whole-book accuracy guarantee. Full-book fidelity closure requires the defined whole-book coverage, closed material findings and required real non-author verification. Owner acceptance remains separate.

## 8. Validate the validator with known ground truth

Fixtures must include: clean native PDF, scans, mixed pages, watermark-only text layer, columns, Hindi/mixed language, missing/duplicated transcript page, wrong edition, modified output, corrupt/encrypted PDF and interrupted conversion. Expected findings must be asserted, not merely absence of crashes.

For authored ground-truth fixtures calculate character/word error rates with documented normalization and retain layout/meaning-sensitive checks separately. Do not invent real-book accuracy percentages without reference truth. Test false positives too, including genuinely blank, short-title and illustration pages.

## 9. Application and safety tests

Existing MD opens without reconversion; Tools and Step0 resolve the same versions; preview/download agree by hash; backups actually verify; restart retains artifacts and does not duplicate jobs; retries retain prior versions; cancellation completes only after actual worker confirmation; traversal/symlink/authorization checks hold; Markdown cannot execute unsafe content. Test Windows-specific artifact writes, worker cleanup and migration rollback. Tests not run stay NOT_RUN with reasons.

## 10. Status and measurements

Show separately:
- Extraction: source-bound full/partial/unknown; usable pages / known total.
- Automatic validation: report version, checks/flags and stale state.
- Fidelity review: actual inspected pages / total and open findings.
- Independent review: identity, exact artifact revision, findings and retest.
- Owner acceptance: explicit eligible artifact decision only.

Example: 420/616 pages usable; 12 flagged; 45/616 source-versus-text inspected; 7 findings open. These are different dimensions, not one completed badge. Do not treat attempted pages as usable or average book percentages into a corpus metric. Expose excluded/unknown denominators.

## 11. Implementation sequence and APIs

First implement source hashes/binding, page ledger and all-page checks. Then persisted validation reports and side-by-side review. Add targeted second-engine comparison after the core flow works. Actual non-author findings, repair/retest and Owner inspection close the relevant gates.

Reuse the agreed backend plan operations: POST book validations, GET validation report, GET pages, GET page image, GET transcript preview, POST review annotations and backup verification. Do not introduce a competing catalog or route set without documented contract reconciliation. Backend worker reports that validation is not implemented yet; this protocol does not change that fact.
