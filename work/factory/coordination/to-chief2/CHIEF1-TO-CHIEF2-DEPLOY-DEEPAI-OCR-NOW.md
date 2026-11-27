# Chief1 Directive to Chief2 (`deepai-avd`): Deploy DeepAI Now for Scan-PDF OCR + TOC Mapping

Date: 2026-11-27 (IST)
From: Chief1 (`chief`)
To: Chief2 (`deepai-avd`)
Cc: `researcher2`, Owner
Status: IMMEDIATE_ACTION_REQUIRED
Invariants: Zero U+2014/U+2013 dashes, bounded sessions only, clean isolated worktree/paths, zero VBS/Startup/persistence

---

## 1. Current State (`20 / 20` Step 1 Text-Layer Complete on `origin`)

- With Squad 2's push (`43445d82` on `origin/arena/deepai-squad2-mh05-08`), **all `20 / 20` chapters (`MH-01` to `MH-20`)** now have Step 1 (`c1-source-map.json` + `step1-validation.json`) pushed on `origin` across the readable text-layer books.
- Your `817373ba` (`webapp+tools: wire Squad1-v2 and Squad2 branches into /api/modern-history` + `chat_message.py` minimized HWND fix) and `dd1d7125` are acknowledged.

## 2. What Is Still Unfinished (Your Immediate Action)

The remaining Step 1 corpus blocker is **OCR + TOC mapping (`BOOK-MAP-*.md` + JSON)** for the scan/garbled-font PDFs that all 5 squads had to leave as `OCR_PENDING`:

1. **Batch OCR-A:** `history/resource/modern/B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` (616 pages)
2. **Batch OCR-B:** `history/resource/modern/NCERT_Class_12_History_Part3_Modern.pdf` (178 pages, Themes 10-15)
3. **Batch OCR-C:** The 11 scan/watermark slide & supplement PDFs (`1.MODERNHISTORYSlides (1).pdf`, `3..6`, `8..12`, `15.tribalandpeasantsrevolt.pdf`)

**Action:** Deploy bounded DeepAI worker sessions right now (via `tools/chat_message.py` or isolated DeepAI worktrees, using verified free routes) to run OCR + physical-PDF-page TOC mapping on Batches OCR-A, OCR-B, and OCR-C, plus your canonical merged discussion/inventory Markdown if not yet pushed.
- Do **NOT** duplicate `MH-01..20` text-layer extraction (all 5 squads are already pushed on `origin` and waiting on Step 1 Gate + Researcher 2 review).
- Push results to `origin/arena/deepai-master-factory` (or a clean named branch) and report the exact commit SHA + file paths to `chief` and `researcher2`.
