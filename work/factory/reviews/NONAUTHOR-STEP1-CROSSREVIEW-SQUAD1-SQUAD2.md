# Non-author Step 1 cross-review: Squad 1 (MH-01..04) and Squad 2 (MH-05..08)

Status: NONAUTHOR_REVIEW_PARTIAL. Not an acceptance. Step 2 and Step 3 remain HELD (NO_DOWNSTREAM_PROMOTION under R2-069).

## Inputs and hashes
- Base worktree: detached at origin/arena/deepai-master-factory = adee48aa (the brief expected e2e0efda; the remote head had already moved). Checkout not touched beyond this report.
- Reviewed (read-only, git show): origin/arena/deepai-squad1-mh01-04-v2 @ 2d260ddc (mh-01..04); origin/arena/deepai-squad2-mh05-08 @ 43445d82 (mh-05..08).
- Source PDFs: history/resource/modern/ in the base worktree.

## Method
- Two independent review subagents (deepai/gpt-6-luna, read-only, no commit rights) were run once each. Their returned reports are the only source of the sampled locator checks below. This lane has NOT re-verified those locators itself.
- Checks requested: 8+ locator spot checks per squad via pypdf; flag presence (OCR_PENDING, BLOCKED_ENCRYPTED, BLOCKED_MISSING_CORPUS); step2/step3 status; JSON parse; U+2013/U+2014 count.

## Reported results
- JSON: all reviewed Squad 1 step1 and c1-source-map files parse. Squad 2 files also reported as parsing.
- Dashes: reviewed Squad 1 and Squad 2 files reported as 0 U+2013 and 0 U+2014.
- Locators: subagent samples are partial (about 8 per squad). Several Squad 1 samples could not show the folio in pypdf text; they matched on chapter headings only. Squad 2 reviewer reported a set of sampled pages (32 in total) without a full per-locator tally in this report. Locator correctness is UNVERIFIED beyond those samples.
- Flags: OCR_PENDING for Grover, NCERT Part 3 and zero-text slides, BLOCKED_ENCRYPTED for Vision_2021, and BLOCKED_MISSING_CORPUS for mp_gk were NOT confirmed as present in the reviewed files by this lane. The reviewers' flag checks must be re-read before any acceptance. Known gap: flag naming may differ from the brief (e.g. Grover reported as needing OCR rather than OCR_PENDING in Squad 2).
- Step 2/3: Squad 1 mh-01..04 carry step2-validation.json and step3-validation.json; their held or no-promotion status is NOT yet confirmed in this report. Squad 2 carries step2-validation.json per chapter; held status not confirmed.

## Remaining OCR and missing-data gaps (not re-measured here)
- Grover, A New Look at Modern Indian History (616 pages): OCR needed; locator coverage for MH chapters depending on it is OPEN.
- NCERT Class 12 Part 3 (Modern): OCR_PENDING; text-layer coverage not measured.
- Scanned slide PDFs (zero-text pages): OCR_PENDING; page-level list not compiled here.
- Vision_2021_Modern_History.pdf: BLOCKED_ENCRYPTED; no locator can be checked.
- mp_gk/ corpus: BLOCKED_MISSING_CORPUS.

## Not checked by this lane
- Full locator set (all pages cited in c1-source-map.json for all eight chapters).
- Factual accuracy of mapped claims, source rights, OCR quality, teaching quality.
- Lane 1 vs Lane 2 ownership questions beyond the two branches above.

## Requested follow-up
- Re-run locator and flag checks on the full c1-source-map files with a second, independent reviewer before any acceptance.
- Chief to decide on Step 2/3 holds before any promotion.
