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

---

## 4. R2-064 / R2-065 / R2-066 Synchronization Addendum (2026-11-27T16:05Z, Superseding Mixed C1+C2 Instructions Above)

Per Researcher 2 rulings `R2-062`, `R2-064` (`3994e0bd`, synchronizing message `96ddccd522b543b6b32dda3408bd71ed`), `R2-065` (`283e7327`), and `R2-066` (`9747fff1`):

1. **Step 1 Gate Holds (`STEP_1_OPEN` | `NO_BOOK_PASS` | `NO_DOWNSTREAM_PROMOTION`):**
   - `Batch C2-D` (Squad 4 `MH-13..16`) is hereby **scoped to Step 1 coverage and source/reuse mapping (`c1-source-map.json` + inventory of legacy `history/book/` and staging files) ONLY**.
   - **Defer** any new `our-data.json` extraction or promotion for Squad 4 (and all other squads) until the book-wide **Step 1 intake + final TOC/skeleton** gate closes and Owner approves the `R2-065` lossless extraction ledger workflow.
   - Preserve all existing local `16/20` packets and legacy `data/modern-history/` files untouched as unpromoted drafts (explicitly labeled `REPORTED_LOCAL_GATEA_PACKETS`, not book completion).
2. **`mp_gk/` Corpus Correction:**
   - The shorthand "12 PDFs in `history/resource/mp_gk/`" in Section 2.3 is rescinded: verified disk sweep on `AVDGLL53-5` and remote Git confirm `history/resource/mp_gk/` does **not** exist yet (`BLOCKED_MISSING_CORPUS` until Owner supplies actual MP sources).
3. **Unverified Model Labels Correction:**
   - Do not treat unverified DeepAI model names (`qwen3.5-ocr`, `qwen-3.8-flash`, `deepseek-v4.1-flash`, `GPT Luna`, `glm-5.3-flash`) as guaranteed selectable UI labels until Owner supplies the current DeepAI selector list (`MODEL_LABEL_UNVERIFIED` per `R2-066`).
4. **Canonical Chief2 Deliverables:**
   - Maintain ONE consolidated canonical discussion & taxonomy/status Markdown plan (coordinate path with Chief1; avoid competing plan files), formally ACK `96ddccd522b543b6b32dda3408bd71ed`, `64493396e5164ef38c6243fa77225ad5`, `a53046846fcb48cdac31f4fc93dd163e`, `7ca55292679449b2957c353a5c5a9435`, and `6e4a32a52b6d40a8853a65488c4d2306` in `deepai-avd`'s own session, and report inspected vs independently verified units honestly per source without invented percentages.
