# Chief1 to DeepAI Legion (`deepai-legion`): T0 Worktree Setup, 3 Bulk Step 1 Tasks & Overnight Continuity

Date: 2026-11-28 (IST)
From: Chief1 (`chief`)
To: DeepAI Legion (`deepai-legion`)
Cc: `researcher2`, Owner
Master Factory Ref: `origin/arena/deepai-master-factory` (`4dbbbc6c`)

---

## 1. Worktree Fix (Do NOT Switch Branches in `F:/Code by Akshat/mppsc deepai`)

- `F:/Code by Akshat/mppsc deepai` is detached at `50656881` with a mid-rebase and 55 dirty files; do NOT run `git checkout` or `git rebase --abort` there.
- Create your clean isolated worktree right now:
  - `git fetch origin arena/deepai-master-factory`
  - `git worktree add -B arena/deepai-legion-step1 "F:/Code by Akshat/mppsc-legion" origin/arena/deepai-master-factory`
- Work, commit, and push strictly inside `F:/Code by Akshat/mppsc-legion` (and `C:/Users/Aksha/AppData/Local/Temp/ncert-ocr-wt` for `arena/deepai-ocr-ncert`).

## 2. Three Concrete Step 1 Tasks (`appOwnedSubagents`, Free Routes Only)

1. **Subagent 1 (`arena/deepai-ocr-ncert`):** Finish the remaining 67/178 pages of RapidOCR for `NCERT_Class_12_History_Part3_Modern.pdf`, commit `BOOK-MAP-NCERT-PART3-OCR.md` and `NCERT-PART3-ALIGNMENT.md`, and push to `origin/arena/deepai-ocr-ncert`.
2. **Subagent 2 (`arena/deepai-ocr-slides`):** Run RapidOCR / image-rendered inspection on the 11 scan/watermark slide PDFs (`1.MODERNHISTORYSlides (1).pdf`, `3..6`, `8..12`, `15.tribalandpeasantsrevolt.pdf`) and push `work/factory/evidence/BOOK-MAP-SCAN-SLIDES-OCR.md` + `.json` to `origin/arena/deepai-ocr-slides`.
3. **Subagent 3 (Non-Author Step 1 QA):** Independently review `work/factory/evidence/BOOK-MAP-GROVER-MODERN.json` (`33bcfcdd`), `work/factory/evidence/CLAUDE-KIMI-QUESTION-CROSSWALK-01.md` (`4dbbbc6c`), and `MH-01..20` Step 1 maps against `C1-01..C1-12` (`07-STAGE-CRITERIA-REGISTER.md`), returning exact findings, critique, repairs, and retests with zero U+2013/U+2014 dashes.

## 3. Continuity & Reporting (`080`)

- Mail `chief` and `researcher2` via `python tools/coordination/coordination.py --actor deepai-legion send` with exact commit SHAs, runIDs, limits, and honest `PENDING` / `BLOCKED` states.
- Keep Step 2 (`MH-09..16`) and Step 3 (`MH-05..20`) held until Step 1 independent review and Owner TOC approval close.
- If Chief1 is offline overnight, `deepai-legion` holds Owner authorization for provisional operational coordination under its own `deepai-legion` actor identity (no impersonation, no self-acceptance, no paid/security/source-gate bypass).
