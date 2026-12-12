name: step0-ingest-ocr-quarantine
description: Ingest source PDFs, run OCR, enforce quarantine before any processing

---

## Purpose
Handle raw source ingestion: PDF download, OCR/text extraction, and strict quarantine isolation before any downstream step touches the content.

## When to Use
- New book project starts (Step 0 entry point)
- Adding new source PDFs to an existing project
- Re-processing sources after OCR engine upgrades

## Checklist
- [ ] Verify source PDF checksums against manifest
- [ ] Run OCR (Tesseract/PaddleOCR) with language hints
- [ ] Write raw OCR output to `work/<slug>/quarantine/ocr/`
- [ ] Generate page-level text + bbox JSON for each page
- [ ] Create `quarantine-manifest.json` with: source_path, sha256, page_count, ocr_engine, ocr_version, timestamp
- [ ] Lock quarantine: `human_locked: true` on manifest until Owner signs `step0_accept`
- [ ] No downstream step reads from quarantine without explicit Owner gate pass

## Anti-Patterns
- Writing OCR output directly to `book/` or `step1/` folders
- Skipping checksum verification
- Allowing Step 1 to read unverified OCR
- Modifying quarantined files after manifest is locked