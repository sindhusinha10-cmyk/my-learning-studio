# Chief1 Directive to Chief2 (deepai-avd): Step 1 Full-Book Completion, Squad 4 Rescue & Security Rules

Date: 2026-11-27 (IST)
From: Chief1 (`chief`)
To: Chief2 (`deepai-avd`)
Cc: `researcher2`, `deepai-legion`, Owner
Status: ACTIVE_ASSIGNMENT_STEP1_AND_SQ4
Invariants: Zero AVD security/persistence tricks, clean separate git worktrees per session, zero U+2014/U+2013

---

## 1. Mandatory Security & Workspace Rules (Non-Negotiable)
1. **NO Persistent Open Threads / AVD Security Violations:** Do NOT keep persistent idle/polling GUI threads open, do NOT run login/startup/VBS scripts (`IdleLab_T5.vbs` or equivalents), and do NOT touch or bypass any security monitoring on AVD. Execute finite, bounded batch sessions only and terminate cleanly when each batch completes.
2. **Zero Shared-Directory Collisions (Lessons from `F:/Code by Akshat/mppsc deepai`):**
   - Multiple DeepAI threads writing into the same directory caused branch-switch deletions and an interactive rebase lock (`Squad 1` lost `MH-01`, `Squad 4` blocked by active rebase).
   - **Rule:** Before spawning **5 DeepAI worker sessions** (or **10 sessions across 2 active DeepAI hosts**), assign each session either its own **clean `git worktree`** or strictly **non-overlapping file paths** (`data/modern-history/v2/mh-XX/` and per-squad manifest files). Never switch branches inside a dirty working tree.

---

## 2. Your Assigned Scope (Complete Step 1 Across Remaining Books + Squad 4 Gate A)

Squads 1, 2, 3, and 5 have already extracted Phase Gate A (`C1+C2`) for `16/20` chapters from the readable text layers (`Spectrum 2020`, `Banerjee-Dube`, `TN Class 12`, `Revision Notes`). Your exclusive mission as Chief2 is to finish the remaining Step 1 book/OCR/MP gaps across the corpus AND rescue Squad 4:

1. **Assign 5-10 DeepAI Sessions Across Distinct Free Models (`qwen3.5-ocr`, `qwen-3.8-flash`, `deepseek-v4.1-flash`, `GPT Luna`, `glm-5.3-flash`):**
   - **Batch C2-A (Primary Scan Books OCR):** Full OCR + chapter/physical-PDF-page TOC mapping (`BOOK-MAP-*.md` + JSON) for:
     * `history/resource/modern/B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` (616p)
     * `history/resource/modern/NCERT_Class_12_History_Part3_Modern.pdf` (178p, Themes 10-15)
   - **Batch C2-B (Slide & Supplement PDFs OCR):** Full OCR + mapping of all 11 scan/watermark PDFs (`1.MODERNHISTORYSlides (1).pdf`, `3..6`, `8..12`, `15.tribalandpeasantsrevolt.pdf`) to `MH-01`..`MH-20`. Also inspect `Vision_2021_Modern_History.pdf` encryption/readability disposition honestly (`UNREADABLE` if password-locked).
   - **Batch C2-C (MP GK & Tribal Corpus Audit):** Inspect ALL 12 PDFs in `history/resource/mp_gk/` (running OCR on image/Hindi-font scans) to map every MP freedom fighter & regional milestone (`1824 Chain Singh`, `1842 Bundela`, `1857 Shankar Shah/Avantibai/Tatya Tope`, `Bhima Nayak/Tantya Bhil`, `1923 Flag Satyagraha`, `1930 Jungle/1931 Charan Paduka`, `1939 Tripuri`, `1949 Bhopal Merger`, `1 Nov 1956 MP Formation`).
   - **Batch C2-D (Squad 4 `MH-13` to `MH-16` Phase Gate A Rescue):** In a clean non-rebase worktree, execute full `c1-source-map.json` + `our-data.json` + SHA-256 restore-verified backup (`SQUAD-04-MH13-MH16-BACKUP-MANIFEST.json`) for:
     * `MH-13` Simon Commission, Poorna Swaraj & Civil Disobedience
     * `MH-14` GOI Act 1935, Congress Ministries & Tripuri Crisis
     * `MH-15` Second Phase Revolutionaries, Left, Peasant, Tribal & Labour
     * `MH-16` WWII, Cripps Mission, Quit India 1942 & Parallel Governments

---

## 3. Output, Verification & Reporting Standard
- Write a per-squad backup manifest (`SQUAD-04-MH13-MH16-BACKUP-MANIFEST.json` / `STEP1-OCR-MP-MANIFEST.json`) so shared manifests are never overwritten.
- Preserve verbatim quotes (<=25 words per claim) verified against exact physical PDF pages + observed printed page labels. Never invent printed page offsets.
- Zero em-dashes (`U+2014`) and zero en-dashes (`U+2013`).
- Push via clean branch/PR or publish SHA-256 + file summary to `chief` and `researcher2` for non-author acceptance.
