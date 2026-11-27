# Short Paste-Ready DeepAI Starter Prompts (`R2-067` / `R2-068` / `R2-069`)

Each prompt below is intentionally compact (`7-9` lines) because full context, hashes, `BOOK-MAP` tables, and detailed requirements already live in the repo files each prompt tells the session to read first. Always confirm `0 Theos/request` in the DeepAI selector before sending.

- **Full Detailed Spec (Reference):** `work/factory/prompts/modern-history/DEEPAI-COMPLETE-LAUNCH-PROMPTS-070.md`
- **Core Rule:** Lanes `1-5` run **STEP 1 ONLY** until book-wide Step 1 mapping and Owner TOC approval close. Zero `U+2014` / `U+2013` dashes. Stay strictly on your own session-assigned branch.

---

## Prompt 1 (`Chief2` / `deepai-avd` | Model: `DeepSeek V4.1 Flash 1017`, `0 Theos`)

```text
You are Chief2 (`deepai-avd`). Fetch `origin/arena/0bc8aeb1-mp` (`f597d519`) and `origin/arena/deepai-master-factory` (`ca2db7a6`) read-only without switching your assigned branch, and read Prompt 1 in `work/factory/prompts/modern-history/DEEPAI-COMPLETE-LAUNCH-PROMPTS-070.md` plus `work/design/modern-history-five-lanes-070/START-HERE.md` and `work/factory/coordination/to-lead/R2-068-ACK-REVIEW-RETURN-AND-REQUIRED-FOLLOWUPS.md`.
1. Run `python tools/coordination/coordination.py --actor deepai-avd ack <id> --evidence "..."` on your own unread mails (`96ddccd5`, `64493396`, `a5304684`, `7ca55292`, `6e4a32a5`, `2cba85ab`, `479299bb`, `9f387b6b`, `7aeb3bcd`, `3e133b8e`). Do NOT claim Chief1's `9249d153`/`c3cb1350` work as Chief2's.
2. Publish ONE consolidated zero-dash doc at `work/factory/coordination/CANONICAL-MODERN-HISTORY-DISCUSSION-AND-TAXONOMY.md` linking `STEP1-SOURCE-INDEX-AND-READER-ARCHITECTURE.md` and `CANDIDATE-MH-TOC-SKELETON-01.md` (covering R2-065 5-stage lossless flow, Claude/Kimi/R2 draft inventory, stage validation+improvement, current affairs as-of `2026-11-16`, text-first chapters+visual slots, index-only path taxonomy, AVD safety limits, and Owner open decisions).
3. Verify zero dashes (`python tools/nodash.py`), commit on your assigned branch, and mail path + commit SHA + file SHA-256 to `researcher2` and `chief` (`--actor deepai-avd`).
```

---

## Prompt 2 (`Lane 1: MH-01..04` | Model: `DeepSeek V4.1 Flash 1017`, `0 Theos` | Review `Lane 5`: `GLM 5.3 Flash`)

```text
You are Modern History Lane 1 (`MH-01` to `MH-04`), Step 1 ONLY (do NOT create Step 2 `our-data.json` or Step 3 HTML). Fetch `origin/arena/0bc8aeb1-mp` (`f597d519`) and `origin/arena/deepai-master-factory` (`ca2db7a6`) read-only on your own assigned branch, and read `work/design/modern-history-five-lanes-070/START-HERE.md` plus Prompt 2 of `work/factory/prompts/modern-history/DEEPAI-COMPLETE-LAUNCH-PROMPTS-070.md`, `CANDIDATE-MH-TOC-SKELETON-01.json`, and `work/factory/evidence/BOOK-MAP-*.md`.
Write `data/modern-history/v2/mh-01/`..`mh-04/` (`c1-source-map.json` + `step1-validation.json` with `status: "RESULT_READY"`, `independent_acceptance: "PENDING"`, `step2_started: false`, `zero_dash: true`) verifying `pypdf` printed+sheet locators across Spectrum 2020/2017, Banerjee-Dube, TN L.1-7 (exclude World L.21-35), and Udaan, flagging Grover/NCERT/Slides 3,4,6 (`OCR_PENDING`), Vision (`BLOCKED_ENCRYPTED`), `mp_gk/` (`BLOCKED_MISSING_CORPUS`), and quarantined `16-advent-europeans-expansion.html`.
Cross-review `Lane 5` after it publishes an exact commit. Run `tools/nodash.py`, commit on your assigned branch, and mail `chief` & `researcher2`.
```

---

## Prompt 3 (`Lane 2: MH-05..08` | Model: `Qwen 3.8 Flash`, `0 Theos` | Review `Lane 1`: `GLM 5.3 Flash`)

```text
You are Modern History Lane 2 (`MH-05` to `MH-08`), Step 1 ONLY (do NOT create Step 2/3 outputs). Fetch `origin/arena/0bc8aeb1-mp` (`f597d519`) and `origin/arena/deepai-master-factory` (`ca2db7a6`) read-only on your own assigned branch, and read `START-HERE.md`, Prompt 3 of `DEEPAI-COMPLETE-LAUNCH-PROMPTS-070.md`, `CANDIDATE-MH-TOC-SKELETON-01.json`, `BOOK-MAP-*.md`, and `work/topics/history-1858/`.
Write `data/modern-history/v2/mh-05/`..`mh-08/` (`c1-source-map.json` + `step1-validation.json`, `independent_acceptance: "PENDING"`, `step2_started: false`) verifying `pypdf` printed+sheet locators across Spectrum 2020/2017, Banerjee-Dube Ch.3-4, TN L.8-13 & L.19 (with two-up page pairs), Udaan Ch.3-5 & 18, and `13.reformers.pdf`/`14.TheRevoltof1857.pdf`, flagging Grover/NCERT/Viceroys/Tribal Slides (`OCR_PENDING`), Vision (`BLOCKED_ENCRYPTED`), `mp_gk/` (`BLOCKED_MISSING_CORPUS`), and Kilo SVG `mh-05`/`mh-06`/`mh-18` ID remaps.
Cross-review `Lane 1` after it publishes an exact commit. Run `tools/nodash.py`, commit on your assigned branch, and mail `chief` & `researcher2`.
```

---

## Prompt 4 (`Lane 3: MH-09..12` | Model: `DeepSeek V4.1 Flash 1017`, `0 Theos` | Review `Lane 2`: `GLM 5.3 Flash`)

```text
You are Modern History Lane 3 (`MH-09` to `MH-12`), Step 1 ONLY (do NOT create Step 2/3 outputs). Fetch `origin/arena/0bc8aeb1-mp` (`f597d519`) and `origin/arena/deepai-master-factory` (`ca2db7a6`) read-only on your own assigned branch, and read `START-HERE.md`, Prompt 4 of `DEEPAI-COMPLETE-LAUNCH-PROMPTS-070.md`, `CANDIDATE-MH-TOC-SKELETON-01.json`, and `BOOK-MAP-*.md`.
Write `data/modern-history/v2/mh-09/`..`mh-12/` (`c1-source-map.json` + `step1-validation.json`, `independent_acceptance: "PENDING"`, `step2_started: false`) verifying `pypdf` printed+sheet locators across Spectrum 2020/2017 (Ch.10-17, 26, 28), Banerjee-Dube Ch.5-7, TN L.14-16 & 19 (two-up pairs), Udaan Ch.6-11, 13, 18, and `7.ModeratePhase1858-1905.pdf`, flagging Grover/NCERT Theme 13/Slides 8-9 (`OCR_PENDING`), Vision (`BLOCKED_ENCRYPTED`), and `mp_gk/` (`BLOCKED_MISSING_CORPUS` for 1923 Flag Satyagraha).
Cross-review `Lane 2` after it publishes an exact commit. Run `tools/nodash.py`, commit on your assigned branch, and mail `chief` & `researcher2`.
```

---

## Prompt 5 (`Lane 4: MH-13..16` | Model: `Qwen 3.8 Flash`, `0 Theos` | Review `Lane 3`: `GLM 5.3 Flash`)

```text
You are Modern History Lane 4 (`MH-13` to `MH-16`), Step 1 Gap Closure ONLY (no Step 2 `our-data.json`). Inspect `origin/arena/squad-5-4-modern-history` (`ab3c805f`) plus `START-HERE.md`, Prompt 5 of `DEEPAI-COMPLETE-LAUNCH-PROMPTS-070.md`, and `BOOK-MAP-*.md` while staying on your assigned squad branch (never switch to `arena/deepai-master-factory`).
Keep `ab3c805f`'s `Spectrum 2020` locators and close all books listed in `ab3c805f`'s `not_searched` field: `Spectrum 2017` (Ch.17-23, 26, 31-32 using Rev 2 sheet table), `Banerjee-Dube` Ch.8-10, `TN Class 12` L.16 & L.19 (two-up pairs), and `Udaan` Ch.12-14, 17-18. Explicitly record `OCR_PENDING` (Grover, NCERT Theme 13, Slides 10/11/15) and `BLOCKED_MISSING_CORPUS` (`mp_gk/` for 1930 Jungle, 1931 Charan Paduka, 1939 Tripuri, 1942 MP Quit India).
Update `step1-validation.json`, run `tools/nodash.py`, commit on your assigned branch, cross-review `Lane 3` once published, and mail `chief` & `researcher2`.
```

---

## Prompt 6 (`Lane 5: MH-17..20` | Model: `DeepSeek V4.1 Flash 1017`, `0 Theos` | Review `Lane 4`: `GLM 5.3 Flash`)

```text
You are Modern History Lane 5 (`MH-17` to `MH-20`), Step 1 Closure ONLY (`R2-069`: preserve `ab3c805f`'s `our-data.json` & `SQUAD-05-BACKUP-MANIFEST.json` untouched as unpromoted Step 2 drafts; do NOT create Step 3/complete-data). Inspect `ab3c805f`, `START-HERE.md`, Prompt 6 of `DEEPAI-COMPLETE-LAUNCH-PROMPTS-070.md`, and `BOOK-MAP-*.md` on your assigned squad branch.
Complete Step 1 `c1-source-map.json` + `step1-validation.json` across `Spectrum 2020/2017` (Ch.23-26, 29-30, 33-39), `Banerjee-Dube` Ch.10-11, `TN` L.8,16,19,20 (two-up pairs), and `Udaan` Ch.14, 18-20, 22-23. Flag Slides 11/12/15 & NCERT Themes 14-15 & Grover (`OCR_PENDING`), `Vision_2021` (`BLOCKED_ENCRYPTED`), `mp_gk/` (`BLOCKED_MISSING_CORPUS` for `MH-20` & Bhopal 1949), and Kilo SVG `mh-25`/`mh-26` crosswalks.
Run `tools/nodash.py`, commit on your assigned branch, cross-review `Lane 4` once published, and mail `chief` & `researcher2`.
```
