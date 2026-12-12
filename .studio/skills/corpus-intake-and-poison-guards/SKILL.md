---
name: corpus-intake-and-poison-guards
description: Step 0 forensic intake with 4 hard silent-poisoning guards: zero-page stub, low-density scanned-PDF, broken-CMap gibberish, pre-extraction SHA-256 dedup; subject-relevance sanity; encryption quarantine; series world bibles; read-only shared_inputs mounts.
version: 1.0.0
cluster: A
triggers: corpus intake, PDF ingestion, scanned documents, OCR, encrypted files, deduplication, world bibles
applies_to: step0-intake, corpus-building
---

# Corpus Intake and Poison Guards Skill

Trigger: loading this skill when a task involves ingesting, extracting, or validating source books and PDFs into the Book Studio corpus at Step 0. Skip for pure code work or already-validated Markdown.

Load examples: new PDF drops in intake folder, batch OCR job triggered, encrypted file detected, series bible update needed. Skip examples: editing existing chapters, running verification scripts, webapp development.

## Core Principles & Non-Negotiable Rules

- **Zero-page stub blocker**: hard-block `md_ready=true` and `COMPLETED` when `pages_done == 0`.
- **Low-density scanned-PDF gate**: mark `NEEDS_OCR` when extracted Markdown bytes-per-page < 500.
- **Broken-CMap gibberish gate**: mark `QUARANTINED_BROKEN_CMAP` when ToUnicode CMap missing or invalid script ratio > 0.15.
- **Pre-extraction SHA-256 deduplication**: auto-skip exact byte-identical duplicates before any extraction.
- **Subject-relevance sanity check**: quarantine files with < 0.3 subject-keyword density or wrong-domain classification.
- **Encryption quarantine**: mark `QUARANTINED_ENCRYPTED`; never guess or bypass passwords.
- **Series world bibles**: `series/<series_slug>/world_bible.md` must exist for multi-chapter series.
- **Read-only mounts**: `shared_inputs/` and `code_repos/` mounted read-only; never write to them.
- No `C:\tmp\` scripts created; no port-8089 polling loops.
- Zero U+2013 and U+2014 dashes in any created file; ASCII hyphen only.

## Step-by-Step Execution Workflow

1. Receive candidate book files for Step 0 intake from intake directory or API payload.
2. Compute SHA-256 of each file; check against pre-extraction dedup registry; auto-skip byte-identical duplicates.
3. Attempt Markdown extraction via pdf-to-markdown pipeline; if `pages_done == 0`, apply zero-page stub blocker (`md_ready` true and `COMPLETED` blocked).
4. Compute bytes-per-page from extracted content; if below 500 floor, mark `NEEDS_OCR` for scanned PDF or low density.
5. Check ToUnicode CMap integrity and script ratio; if broken or gibberish, mark `QUARANTINED_BROKEN_CMAP`.
6. Run subject-relevance sanity check against target subject taxonomy; quarantine misclassified files (resumes, bank PDFs, wrong-subject books).
7. If file is encrypted, mark `QUARANTINED_ENCRYPTED`; never guess or bypass passwords.
8. For accepted files: write extracted Markdown to `work/<slug>/sources/`, record SHA-256, page count, bytes-per-page in manifest.
9. For series books: update `series/<series_slug>/` world bible; mount `shared_inputs/` and `code_repos/` as read-only.
10. Log intake decision per file in task report with status, guards triggered, and extraction metrics; never write to `C:\tmp\` or poll port 8089.
11. Verify all created files contain zero U+2013 and U+2014 dashes via automated scan.
12. Emit heartbeat to `POST /api/v2/jobs/events` with intake summary including file count, guard triggers, and processing time.
13. Update intake registry with new SHA-256 entries for future dedup checks.
14. Stage accepted files for Step 1 TOC processing with metadata bundle.
15. Run secondary validation pass on staged files before handoff.

## Concrete Anti-Patterns to Reject

- Marking `md_ready` true or `COMPLETED` for a zero-page stub.
- Skipping SHA-256 dedup and re-extracting byte-identical files.
- Missing `NEEDS_OCR` on low-density scanned PDFs below 500 bytes-per-page.
- Missing `QUARANTINED_BROKEN_CMAP` for destroyed ToUnicode CMaps or script ratio > 0.15.
- Accepting misclassified subject files (resume in polity book folder).
- Guessing or bypassing encrypted file passwords.
- Writing intake scripts to `C:\tmp\`.
- Polling port 8089 in a loop.
- Using U+2013 or U+2014 dashes in any created file.
- Writing to `shared_inputs/` or `code_repos/` read-only mounts.
- Skipping series `world_bible.md` update for multi-chapter series.
- Omitting heartbeat emission to jobs/events API.
- Accepting files without subject-keyword density check.
- Allowing extraction to proceed on encrypted files without quarantine.
- Failing to update dedup registry after processing.
- Missing metadata bundle for downstream Step 1 consumption.
- Skipping secondary validation before handoff.
- Processing files outside the `work/<slug>/` isolation boundary.

## Verification Checklist

- [ ] SHA-256 dedup checked before every extraction
- [ ] Zero-page stub blocker applied (`md_ready` and `COMPLETED` blocked when `pages_done == 0`)
- [ ] `NEEDS_OCR` flagged for low-density scanned PDFs (< 500 bytes-per-page)
- [ ] `QUARANTINED_BROKEN_CMAP` flagged for broken ToUnicode or gibberish (script ratio > 0.15)
- [ ] Subject-relevance sanity check passed (keyword density >= 0.3)
- [ ] Encrypted files quarantined, never password-guessed
- [ ] `shared_inputs/` and `code_repos/` mounted read-only
- [ ] No `C:\tmp\` scripts created
- [ ] No port-8089 polling loops
- [ ] Zero U+2013 and U+2014 dashes in created files
- [ ] Series `world_bible.md` updated for multi-chapter series
- [ ] Heartbeat emitted to `POST /api/v2/jobs/events`
- [ ] Dedup registry updated with new SHA-256 entries
- [ ] Metadata bundle staged for Step 1
- [ ] Secondary validation pass completed
- [ ] All files within `work/<slug>/` isolation
