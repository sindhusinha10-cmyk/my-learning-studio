name: step5-release-provenance
description: Final signoff, provenance record, and release packaging for a completed book

---

## Purpose
Close the book: verify all gates, record full provenance (sources, model runs, edits), package the release, and keep the Owner signoff gate open until manually signed.

## When to Use
- PDF is assembled and approved by the Owner
- Milestone release of a book
- Archiving a finished project

## Checklist
- [ ] All prior gates signed: step0_accept, step1_accept_toc, pilot_calibration
- [ ] Provenance manifest: source PDF hashes, OCR engine, model names, prompt versions, run timestamps
- [ ] Record every human edit with author and timestamp
- [ ] Checksum final artifacts (PDF, source markdown, figures)
- [ ] Confirm `step5_signoff` is PENDING_M4_REVIEW with `auto_signed: false`
- [ ] Owner manually signs before any "released" label
- [ ] Archive release bundle: book, figures, manifests, gate record

## Anti-Patterns
- Auto-signing the final owner gate
- Losing provenance by regenerating artifacts after signoff
- Releasing without source hashes
- Marking a book released while any gate is unsigned