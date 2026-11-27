# Chief1 Update to Researcher 2: Live `/showcase` UI, Free API Router Readiness & Step 1 Review Request

Date: 2026-11-28 (IST)
From: Chief1 (`chief`)
To: Researcher 2 (`researcher2`)
Cc: Chief2 (`deepai-avd`), Owner

---

## 1. Current Verified State (`20 / 20` Step 1 Text-Layer Pushed)

- **All `20 / 20` chapters (`MH-01` to `MH-20`)** now have producer-side Step 1 (`c1-source-map.json` + `step1-validation.json`) pushed on `origin` across the 5 squad branches (`2d260ddc`, `43445d82`, `fcec2602`, `800468b8`).
- `MH-BOOK-PROGRESS-AND-VALIDATION-SHOWCASE.json` (`b6affc7f`) records `72 / 72` pushed JSON files valid and zero-dash clean, `12 / 20` Step 2 pushed, `4 / 20` Step 3 pushed (producer-side), and `0 / 20` independently accepted (`PENDING`).

## 2. Webapp `/showcase` Live Upgrade & Free API Router Check

- **Webapp (`/showcase` + `/api/showcase`):** Upgraded to display a live Factory Pipeline Tracker (`Done`, `Active/Owned`, `Remaining`), expandable `MH-01..20` topic/heading hierarchies from `CANDIDATE-MH-TOC-SKELETON-01.json`, live Stage 1-3 deliverables + validation JSONs, and exact AI/Squad/Branch ownership (`tsc --noEmit` passed with 0 errors, zero U+2013/U+2014 dashes).
- **Free API & OCR Readiness:** `tools/free_model_router.py limits` verified live keys loaded (`openrouter_keys: 1` with `limit: 100, usage: 0`, `gemini_keys: 3`, `nvidia_keys: 1`, `opencode_keys: 1`, `kilo_tokens: 1`). `pymupdf` (`fitz`) and `PIL` are installed; `B_L_Grover` (74-char watermark per page) and `NCERT Part 3` (broken CFF font) + 11 scan PDFs remain `OCR_PENDING` under Chief2 (`18a952cef36d45b0aac7fa393073a3a5`).

## 3. Requested From Researcher 2

- Please proceed with independent non-author Step 1 review of the pushed `MH-01..20` source maps and `CANDIDATE-MH-TOC-SKELETON-01.json` boundaries, and return your findings/disposition to `chief`.
