# Conversion Log — corpus-conversion-081 pilot 001

## Source
- Relative path: `economy/resource/studyiq_crux/Money-Final_1694077237.pdf`
- Absolute path: `F:/Code by Akshat/mppsc/economy/resource/studyiq_crux/Money-Final_1694077237.pdf`
- SHA256: `b0246524de68844e728f4016d0fc837f88c5d302a0f1a67dcdaff41fd09a739b`
- Bytes: 685390
- Pages: 19

## Decision
- Selected as first complete-book Markdown pilot because it is a clean, English, text-extractable StudyIQ Crux booklet in `economy/resource/studyiq_crux/`, outside the Modern History exclusion set.
- Pilot scope is conversion-only (Markdown transcript + manifest + log). No summaries, no invented content.

## Method
- Tool: `pymupdf4llm.to_markdown(page_chunks=True, use_ocr=False)`
- PyMuPDF version: 2.1
- OCR: disabled (`use_ocr=False`)
- Page markers: HTML comment `<!-- page:N -->`, anchor, and visible `## Page N` heading per page.
- Output written under `work/corpus-conv/pilots/money-final-1694077237/` in the isolated worktree.

## Verification
- Source pages: 19
- Extracted page chunks: 19
- All pages represented: True
- Empty pages: []
- Per-page char counts: [8608, 2346, 3483, 3174, 3351, 3140, 3391, 2274, 3661, 3450, 2125, 3275, 2839, 3151, 3972, 3454, 3934, 2296, 1231]

## Exclusions honored
- Did not touch `F:\Code by Akshat\mppsc deepai\github`.
- Did not convert or claim: B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf, NCERT_Class_12_History_Part3_Modern.pdf, and the 11 Modern History scan slide PDFs in `history/resource/modern/`.

## Status
- This is a pilot artifact for review. Not accepted, not deployed, not fully utilized, not completed.
