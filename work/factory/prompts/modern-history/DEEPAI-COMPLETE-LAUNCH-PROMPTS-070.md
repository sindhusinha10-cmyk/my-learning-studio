# Comprehensive DeepAI Execution Prompt Pack (`R2-067` / `R2-068` / `R2-069` Reconciled)

- **Date:** 2026-11-27 (UTC)
- **Prepared on:** `arena/deepai-master-factory` (reconciling `c3cb1350`, `1f187533`, `f597d519` / `START-HERE.md`, and `origin/arena/squad-5-4-modern-history` @ `ab3c805f`)
- **Total DeepAI Prompts Needed Right Now:** **6 Core Prompts** (`1` Chief2 Canonical Discussion + `5` Bounded Step-1 Chapter Lanes) + **`1` Optional Book-Wide Text-Map Gap Closer** (`7` max).
- **Critical Stage Gate (`R2-069`):** All Chapter Lanes run **STEP 1 ONLY** until book-wide Step 1 mapping completes, non-author cross-lane validation finishes, and Owner approves the candidate TOC (`CANDIDATE-MH-TOC-SKELETON-01`). Do **NOT** start Step 2 (`our-data.json`) or Step 3 (`complete-data.json` / teaching HTML) prematurely!

---

## 0. Quick Dispatch Matrix (Which Chat Gets What & Which `0 Theos` Model to Select)

| Chat # | Role / Lane | Chapters / Scope | Primary UI Model (`0 Theos`, `R2-067`) | Review UI Model (`0 Theos`) | Current Remote Status | Priority |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Chat 1** | **`Chief2` (`deepai-avd`)** | Own `deepai-avd` ACKs + Single Canonical Merged Discussion MD + Old/New Taxonomy Index | `DeepSeek V4.1 Flash 1017` (or best strong reading `0 Theos` slot) | `researcher2` (external) | **`NOT_STARTED_ON_REMOTE`** (zero distinct `deepai-avd` ACK/doc yet) | **P0 (Launch First)** |
| **Chat 2** | **`Lane 1` (Squad 1)** | `MH-01`..`MH-04` Step 1 + Cross-review `Lane 5` | `DeepSeek V4.1 Flash 1017` | `GLM 5.3 Flash` (when reviewing Lane 5) | **`NOT_STARTED`** (`0` v2 files) | **P0 (Launch Immediately)** |
| **Chat 3** | **`Lane 2` (Squad 2)** | `MH-05`..`MH-08` Step 1 + Cross-review `Lane 1` | `Qwen 3.8 Flash` (text only; OCR unverified) | `GLM 5.3 Flash` (when reviewing Lane 1) | **`NOT_STARTED`** (`0` v2 files) | **P0 (Launch Immediately)** |
| **Chat 4** | **`Lane 3` (Squad 3)** | `MH-09`..`MH-12` Step 1 + Cross-review `Lane 2` | `DeepSeek V4.1 Flash 1017` | `GLM 5.3 Flash` (when reviewing Lane 2) | **`NOT_STARTED`** (`0` v2 files) | **P0 (Launch Immediately)** |
| **Chat 5** | **`Lane 4` (Squad 4)** | `MH-13`..`MH-16` Step 1 Gap Closure (`Spec 2017`, `BD`, `TN`, `Udaan`, `SupM`) + Cross-review `Lane 3` | `Qwen 3.8 Flash` | `GLM 5.3 Flash` (when reviewing Lane 3) | **`PARTIAL_DRAFT`** (`ab3c805f` searched `Spectrum 2020` only; `not_searched`: Spec 2017, BD, TN, MP) | **P1 (Close Missing Books)** |
| **Chat 6** | **`Lane 5` (Squad 5)** | `MH-17`..`MH-20` Step 1 Closure (`Spec 2017`, `BD`, `TN`, `Vision`, `mp_gk/` blockers; hold Step 2 draft) + Cross-review `Lane 4` | `DeepSeek V4.1 Flash 1017` | `GLM 5.3 Flash` (when reviewing Lane 4) | **`PARTIAL_DRAFT`** (`ab3c805f` has `c1` + premature unreviewed Step 2 draft) | **P1 (Verify Step 1, Hold Step 2)** |
| **Chat 7 (Opt.)** | **`Common-Book Gap Closer`** | Finish common readable book-map tails (`Spectrum Revision Notes` 34 boundaries, `Spectrum Short Notes` subtopics, `Banerjee-Dube` 11 openings/subsections, `TN` L.1-20 subtopics) | `DeepSeek V4.1 Flash 1017` | `GLM 5.3 Flash` or `researcher2` | `Partial` (`Chief1` closed `Spec 2017` 38 sheets, `Udaan` Ch 23, `SRC-MOD-11..14`) | **Optional (Frees Lanes 1-5)** |

### Shared Non-Negotiable Context (Embedded Rules for Every DeepAI Chat)
1. **Model Cost Rule (`R2-067`):** Always verify `0 Theos/request` in the DeepAI selector before sending (`DeepSeek V4.1 Flash 1017`, `Qwen 3.8 Flash`, `GLM 5.3 Flash`, `MiniMax M3.1 Flash`, `MiMo 2.6 Flash/Pro`). NEVER select nonzero-Theos models (`MiniMax M3`, `Kimi K3/K3.1 Pro`, `GLM 5.3` non-Flash, `GPT-6.1 Terra/Sol`, `MuseSpark 1.3`, `Gemini 4 Hydrogen/Carbon/Argon`). `UI zero-Theos` does NOT prove vision/OCR capability (`Qwen 3.8 Flash` is text-only until verified).
2. **Branch & Workspace Rule (`R2-068` Point 3):** Stay strictly on YOUR session-assigned branch (`deepai-avd` / `deepai-legion` / `arena/squad-*`). Never switch to `arena/deepai-master-factory`, run `git reset`, or edit another lane's owned files. Write ONLY inside your explicitly owned file paths.
3. **Accurate Source Reality (`c3cb1350`):**
   - **Text-Extractable (`pypdf` verified, 11 files):** `Spectrum_Modern_India_2020_Edition.pdf` (879p, `sheet = printed + 31`), `Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf` (805p, 2017 ed., all 38 opening sheets mapped in `BOOK-MAP-SPECTRUM-2017-MODERN.md` Rev 2, drift `+31` to `+22`), `Ishita_Banerjee_Dube_History_of_Modern_India.pdf` (481p, `sheet = printed + 16`), `Tamil_Nadu_Board_Class_12_History_Modern.pdf` (203p, two-up Lessons 1-20 India ONLY; 21-35 World excluded), `Udaan_Modern_History_2021.pdf` (104p, full Ch 1-23 verified in Rev 2, `+4`), `Spectrum_Revision_Notes_Ch1_to_Ch38.pdf` (156p), `Spectrum_Short_Notes.pdf` (83p), `2.ModernHistory-syllabus (1).pdf` (15p), `7.ModeratePhase1858-1905.pdf` (11p), `13.reformers.pdf` (8p), `14.TheRevoltof1857.pdf` (7p).
   - **OCR Blocked (`OCR_PENDING`, 13 files):** `B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` (616p watermark-only scan), `NCERT_Class_12_History_Part3_Modern.pdf` (178p readable headers only; body CFF font garbled), and 11 slide/infographic PDFs (`1`, `3..6`, `8..12`, `15.tribalandpeasantsrevolt.pdf`). Do NOT pretend `pypdf` read their body text!
   - **Encrypted (`BLOCKED_ENCRYPTED`, 1 file):** `Vision_2021_Modern_History.pdf` (AES-128 password-locked).
   - **Missing Corpus (`BLOCKED_MISSING_CORPUS`):** `history/resource/mp_gk/` does **NOT** exist in `history/resource/` or Git (`0` files). Flag `BLOCKED_MISSING_CORPUS` wherever MP regional sources are required; never hallucinate `"12 mp_gk PDFs"`!
4. **Security & Formatting Invariants:** Zero `U+2014` em-dashes and zero `U+2013` en-dashes (`python tools/nodash.py`). Zero VBS/wscript/Startup/Registry/Task-Scheduler scripts. Zero secret-store (`cfa/`, `.env.keys`, `pat avd/`) reads. Zero `.phase-trigger` / `.phase-mech` / `.phase-outcome` / `.phase-trap` templates. Zero external textbook uploads.

---

## Prompt 1: `Chief2` (`deepai-avd`): Distinct `deepai-avd` ACKs & Single Consolidated Canonical Discussion MD (P0)

**Recommended DeepAI Model (`0 Theos`):** `DeepSeek V4.1 Flash 1017` (check `0 Theos` before dispatch)  
**Target Host:** Clone01 (`DeepAI Code (Clone 01).lnk`) or Primary (`HWND: 262410`)

```text
You are Chief2 (registered coordination actor: deepai-avd), operating in a bounded session on your assigned branch/worktree (NEVER impersonate actor `chief` or push directly onto another worker's dirty checkout).

First, fetch `origin/arena/0bc8aeb1-mp` (`f597d519`) and `origin/arena/deepai-master-factory` (`c3cb1350`) read-only WITHOUT switching away from your assigned branch, and read:
1. `work/factory/coordination/to-lead/R2-064-CHIEF2-MERGE-ASSIGNMENTS-AND-PROGRESS-DENOMINATORS.md`
2. `work/factory/coordination/to-lead/R2-065-OWNER-REVISED-EXTRACTION-TO-BOOK-PLAN.md`
3. `work/factory/coordination/to-lead/R2-066-COMPREHENSIVE-CHIEF-START-AND-INDEPENDENT-REVIEW.md`
4. `work/factory/coordination/to-lead/R2-067-DEEPAI-SCREENSHOT-MODELS-AND-AVD-SAFETY.md`
5. `work/factory/coordination/to-lead/R2-068-ACK-REVIEW-RETURN-AND-REQUIRED-FOLLOWUPS.md`
6. `work/design/modern-history-five-lanes-070/START-HERE.md`
7. `work/factory/evidence/STEP1-SOURCE-INDEX-AND-READER-ARCHITECTURE.md`
8. `data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json` & `.md`
9. `work/factory/evidence/MODEL-PROVIDER-CAPABILITY-REGISTER-01.md`
10. `work/factory/coordination/to-chief2/CHIEF1-TO-CHIEF2-STEP1-AND-SQUAD4-DIRECTIVE.md` (including Section 4 `R2-064..066` Sync Addendum).

Your mandatory bounded deliverables (NOT another readiness-only reply):
1. Run `coordination.py --actor deepai-avd ack` in your OWN session for your unread inbound mails (`96ddccd522b543b6b32dda3408bd71ed`, `64493396e5164ef38c6243fa77225ad5`, `a53046846fcb48cdac31f4fc93dd163e`, `7ca55292679449b2957c353a5c5a9435`, `6e4a32a52b6d40a8853a65488c4d2306`, `2cba85ab9b114c5297b7bf656e5fb1f0`, `479299bbf61b45a488a576e251e017a4`, `9f387b6b1a5c4676b772c69830ec5e34`, `7aeb3bcd68f9463e9d4d7404a3c49efa`, and `3e133b8e51ac47cba367ee6cac0f8c89`). Clarify cleanly that Chief1 (`chief`, `AVDGLL53-5`) authored `9249d153`/`ba3f91e4`/`0ed6b228`/`c3cb1350`, and do NOT double-count those as Chief2 output.
2. Publish ONE consolidated canonical discussion & taxonomy Markdown file at `work/factory/coordination/CANONICAL-MODERN-HISTORY-DISCUSSION-AND-TAXONOMY.md` (do NOT create a competing second source index; link Chief1's `STEP1-SOURCE-INDEX-AND-READER-ARCHITECTURE.md` and `CANDIDATE-MH-TOC-SKELETON-01` directly). It must integrate:
   - Owner's 5-stage lossless workflow (`R2-065`): TOC+skeleton -> immutable per-book extraction + `block_id` placement ledger -> CompleteData/Gap research -> reason-first teacher synthesis -> pure-SVG / image-in-SVG visuals -> pilot chapter in `webapp/` + static `subjects/history/book/` reader.
   - Inventory of actual Claude, Kimi (`8bdb25dc`/`45c53bca`), and R2 prior drafts/artifacts (`history/book/`, `work/topics/`, `data/modern-history/our-data/` + `BACKUP-MANIFEST-V2.json`): exact paths, provenance, useful ideas, defects (`16-advent` quarantine, `.phase-*` boxes, missing `.twin.html`), and unaccepted draft status (flag any inaccessible input as `MISSING_INPUT`, never invent contents).
   - Non-author validation + independent improvement critic policy at every stage (`Step 1`..`Pilot`).
   - Current-affairs policy (`as_of: 2026-11-16` runtime/developer anchor or explicit cited 2026 sources, distinction from historical events, expiry/uncertainty, no token boxes).
   - Text-first chapter architecture + visual slot schema (`purpose`, `svg_type`, `image_needed`, `standalone_prompt`, `alternative`, `rights`, `equivalent_text`).
   - Index-first old/new directory taxonomy proposal (no mass file moves or deletes!) + explicit bounded AVD compliance limits (actions actually performed, no device security assurance claim, no broad disk scans, no `cfa`/secret reads, no VBS/Startup/Task-Scheduler persistence) + pending Owner decisions (`mp_gk/` handoff, `Vision_2021`, final TOC & UI/reader split).
3. Verify zero `U+2014` and zero `U+2013` dashes (`python tools/nodash.py`), commit on your assigned branch, and send `READ_ACK` + file path + commit SHA + SHA-256 to `researcher2` and `chief` via `coordination.py --actor deepai-avd send`.
```

---

## Prompt 2: `Lane 1` (`MH-01` to `MH-04` Step 1 + Reviews `Lane 5`) (P0)

**Recommended DeepAI Model (`0 Theos`):** `DeepSeek V4.1 Flash 1017` (cross-review `Lane 5` using `GLM 5.3 Flash`)  
**Owned Output Files:** `data/modern-history/v2/mh-01/c1-source-map.json`, `data/modern-history/v2/mh-01/step1-validation.json` .. through `mh-04/`

```text
You are Modern History Lane 1 (Chapters MH-01 to MH-04: 1498-1856), an independent bounded Step 1 session. Stay strictly on your session-assigned branch and clean worktree (never switch to `arena/deepai-master-factory`, and never write outside `data/modern-history/v2/mh-01/`..`mh-04/`).

First fetch `origin/arena/0bc8aeb1-mp` (`f597d519`) and `origin/arena/deepai-master-factory` (`c3cb1350`) read-only and read:
- `work/design/modern-history-five-lanes-070/START-HERE.md`
- `work/factory/evidence/STEP1-SOURCE-INDEX-AND-READER-ARCHITECTURE.md`
- `data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json` & `.md`
- `work/factory/evidence/BOOK-MAP-SPECTRUM-2020-MODERN.md`, `BOOK-MAP-SPECTRUM-2017-MODERN.md`, `BOOK-MAP-BANERJEE-DUBE-MODERN.md`, `BOOK-MAP-TAMIL-NADU-CLASS12-MODERN.md`, `BOOK-MAP-UDAAN-2021-MODERN.md`, `BOOK-MAP-NCERT-CLASS12-PART3-MODERN.md`, `BOOK-MAP-SHORT-NOTES-AND-LECTURES.md`, `BOOK-MAP-CROSS-BOOK-TOPIC-MAP.md`
- `work/factory/evidence/BOOK-REUSE-AUDIT-HISTORY-BOOK.md` and `work/topics/history-modern/h16/H16-TRACK-A-CLAIM-KB.md`

STAGE GATE (`R2-069`): Execute STEP 1 ONLY. Do NOT create `our-data.json`, `complete-data.json`, or teaching HTML chapters. Do NOT start Step 2 or Step 3 until book-wide Step 1 and Owner TOC approval close.

Your Exact Step 1 Scope (`MH-01`..`MH-04`):
1. `MH-01`: Historiography, Sources & Advent of Europeans (1498-1740s)
2. `MH-02`: Decline of Mughals, 18th Century Regional Polities & Early MP States
3. `MH-03`: British Conquest of Bengal, Mysore & the Marathas (1757-1818)
4. `MH-04`: Expansionist Machinery, Land Revenue & Economic Transformation (1773-1856)

For EACH chapter (`mh-01`..`mh-04`), write TWO valid zero-dash JSON files:
A. `c1-source-map.json`:
   - Verify exact physical PDF sheet AND observed printed page separately across ALL readable books using `pypdf` (`Spectrum 2020` Ch.1-5 & 26-28, `Spectrum 2017` Ch.1-5 & 26-28 using Rev 2 sheet table, `Banerjee-Dube` Ch.1-2 internal subsections, `TN Class 12` Lessons 1-7 internal subtopics avoiding World Lessons 21-35, `Udaan` Ch.1-2, 15-16, 18, `2.ModernHistory-syllabus` p.3-6). Never compute pages from an assumed offset!
   - Explicitly list OCR-pending / missing blockers without fabricating content: `B_L_Grover` (`OCR_PENDING`), `NCERT Part 3` Theme 10 body (`OCR_PENDING`, headers pr.257/sh.3 only), `3.Governors1773-1828infographic.pdf` (`OCR_PENDING`), `4.GGofIndia1833-1856infographics.pdf` (`OCR_PENDING`), `6.ModernHistory-EuropeanExpansionbefore1857supM (1).pdf` (`OCR_PENDING`), `Vision_2021` (`BLOCKED_ENCRYPTED`), and `history/resource/mp_gk/` (`BLOCKED_MISSING_CORPUS`, absent from disk/Git).
   - Separate `step1_skeleton.source_derived_topics` vs `step1_skeleton.proposed_gap_candidates` (such as Malwa/Holkar/Scindia/Bhopal/Mahidpur/Saugor-Nerbudda links needing missing MP sources) + conceptual questions.
   - Catalog reusable draft assets (`history/book/16-advent-europeans-expansion-v2.html` ONLY; explicitly flag quarantined `16-advent-europeans-expansion.html` as DO_NOT_USE!; `work/topics/history-modern/h16/H16-TRACK-A-CLAIM-KB.md`; `image repo/` matching JPGs; Kilo draft SVGs `mh-01..04` noting `mh-01..03` filename remapping needed).
B. `step1-validation.json`:
   - Record `"step": "STEP1"`, `"status": "RESULT_READY"`, `"independent_acceptance": "PENDING"`, exact inspected ranges & method (`pypdf`), `not_searched` / `ocr_pending`, `"step2_started": false`, `"zero_dash": true`, `"schema_valid": true`, and model used (`DeepSeek V4.1 Flash 1017`, `0 Theos` UI check).

Cross-Review Assignment (`R2-069`): After `Lane 5` (`MH-17..20`) publishes an exact commit/output path, inspect it as a separate non-author reviewer (ideally with `GLM 5.3 Flash`) and return findings without self-accepting.

Checks & Return: Run `python tools/nodash.py` (and JSON parse) on all 8 files, commit on your assigned branch, and send `READ_ACK`, branch, commit SHA, exact file SHA-256s, and blockers to `chief` and `researcher2` via `coordination.py`. Never touch secrets, `cfa/`, broad disk sweeps, or persistence scripts.
```

---

## Prompt 3: `Lane 2` (`MH-05` to `MH-08` Step 1 + Reviews `Lane 1`) (P0)

**Recommended DeepAI Model (`0 Theos`):** `Qwen 3.8 Flash` (text inspection only; vision/OCR NOT verified; cross-review `Lane 1` via `GLM 5.3 Flash`)  
**Owned Output Files:** `data/modern-history/v2/mh-05/c1-source-map.json`, `step1-validation.json` .. through `mh-08/`

```text
You are Modern History Lane 2 (Chapters MH-05 to MH-08: 1757-1905), an independent bounded Step 1 session. Stay strictly on your session-assigned branch and clean worktree (never switch to `arena/deepai-master-factory`, and write ONLY inside `data/modern-history/v2/mh-05/`..`mh-08/`).

First fetch `origin/arena/0bc8aeb1-mp` (`f597d519`) and `origin/arena/deepai-master-factory` (`c3cb1350`) read-only and read:
- `work/design/modern-history-five-lanes-070/START-HERE.md`
- `work/factory/evidence/STEP1-SOURCE-INDEX-AND-READER-ARCHITECTURE.md`
- `data/modern-history/CANDIDATE-MH-TOC-SKELETON-01.json` & `.md`
- `work/factory/evidence/BOOK-MAP-*.md` (all 8 files, including Chief1 Rev 2 addendums on `Spectrum 2017` and `SRC-MOD-11..14`)
- `work/topics/history-1858/` (including R2's GOI Act 1858 Section 41 & 11 dossier at `1acc9fb0`) and `work/topics/history-modern/` (`staging-h17`)

STAGE GATE (`R2-069`): Execute STEP 1 ONLY. Do NOT create `our-data.json` or teaching HTML chapters. Do NOT start Step 2 or Step 3 until book-wide Step 1 and Owner TOC approval close.

Your Exact Step 1 Scope (`MH-05`..`MH-08`):
1. `MH-05`: Pre-1857 People's Resistance & Early Uprisings (1763-1856)
2. `MH-06`: The Great Revolt of 1857 (Pan-India & Madhya Pradesh Epicenters)
3. `MH-07`: The 1858 Settlement & Crown Administrative Evolution (1858-1905)
4. `MH-08`: Socio-Religious & Cultural Reform Movements (19th Century)

Notice `BOOK-MAP-CROSS-BOOK-TOPIC-MAP.md` specifically proposed `Spectrum 2020 Ch.7` vs `TN Class 12 L.11` vs `Banerjee-Dube Ch.3` as a high-value cross-book comparison for `MH-06`, so record every chapter + internal subsection locator carefully using `pypdf` (`Spectrum 2020` Ch.6-9 & 26-27, `Spectrum 2017` Ch.6-9 & 26-27 with Rev 2 sheets, `Banerjee-Dube` Ch.3-4 subsections, `TN Class 12` Lessons 8-13 & 19 internal two-up printed pairs, `Udaan` Ch.3-5 & 18, `13.reformers.pdf` sh.1-8, `14.TheRevoltof1857.pdf` sh.1-7).

Explicitly log blockers instead of pretending OCR ran: `B_L_Grover` (`OCR_PENDING`), `NCERT Part 3` Theme 11 (`OCR_PENDING`), `5.Viceroys1856-1948infographics.pdf` (`OCR_PENDING`), `15.tribalandpeasantsrevolt.pdf` (`OCR_PENDING`), `Vision_2021` (`BLOCKED_ENCRYPTED`), and `history/resource/mp_gk/` (`BLOCKED_MISSING_CORPUS` for Chain Singh 1824, Bundela 1842, Garha-Mandla, Avantibai, Indore/Mhow, Central Provinces 1861).

Also record SVG/asset crosswalk notes inside `reusable_assets` (do NOT regenerate images/SVGs now): Kilo draft `mh-05-revolt-1857` actually maps to `MH-06`; `mh-06-santhal-assembly` maps to `MH-05`; `mh-18-socio-religious-reform` maps to `MH-08`; `mh-07` & `h1858-institutional-shift.svg` map to `MH-07`; `mh-08-ilbert-bill-protest` straddles `MH-07`/`MH-09`. Preserve legacy `history/book/17..19*.html` purely as unpromoted draft inventory (noting `.phase-*` box stripping required later).

Write `c1-source-map.json` + `step1-validation.json` (`status: "RESULT_READY"`, `independent_acceptance: "PENDING"`, `step2_started: false`, `zero_dash: true`) under `data/modern-history/v2/mh-05/`..`mh-08/`, verify via `tools/nodash.py`, commit on your assigned branch, and cross-review `Lane 1` (`MH-01..04`) only once `Lane 1` publishes its exact commit. Send `READ_ACK` + paths + hashes to `chief` and `researcher2`.
```

---

## Prompt 4: `Lane 3` (`MH-09` to `MH-12` Step 1 + Reviews `Lane 2`) (P0)

**Recommended DeepAI Model (`0 Theos`):** `DeepSeek V4.1 Flash 1017` (cross-review `Lane 2` via `GLM 5.3 Flash`)  
**Owned Output Files:** `data/modern-history/v2/mh-09/c1-source-map.json`, `step1-validation.json` .. through `mh-12/`

```text
You are Modern History Lane 3 (Chapters MH-09 to MH-12: 1885-1927), an independent bounded Step 1 session. Stay strictly on your session-assigned branch and clean worktree (never switch to `arena/deepai-master-factory`, and write ONLY inside `data/modern-history/v2/mh-09/`..`mh-12/`).

First fetch `origin/arena/0bc8aeb1-mp` (`f597d519`) and `origin/arena/deepai-master-factory` (`c3cb1350`) read-only and read `START-HERE.md`, `STEP1-SOURCE-INDEX-AND-READER-ARCHITECTURE.md`, `CANDIDATE-MH-TOC-SKELETON-01.json/.md`, all `BOOK-MAP-*.md` files, and legacy staging in `work/topics/history-modern/` (`staging-h20` / `h19..h21` references).

STAGE GATE (`R2-069`): Execute STEP 1 ONLY. Do NOT create `our-data.json` or teaching HTML chapters until book-wide Step 1 and Owner TOC approval close.

Your Exact Step 1 Scope (`MH-09`..`MH-12`):
1. `MH-09`: Birth of Indian Nationalism & the Moderate Phase (1885-1905)
2. `MH-10`: Militant Nationalism, Swadeshi Movement & Morley-Minto (1905-1909)
3. `MH-11`: First Phase Revolutionary Activities & Home Rule League (1907-1918)
4. `MH-12`: Emergence of Gandhi, Montford 1919 & Khilafat-Non-Cooperation (1915-1927)

Map exact subtopics, physical PDF sheets, and observed printed pages via `pypdf` across `Spectrum 2020` (Ch.10-17, 26, 28), `Spectrum 2017` (Ch.10-17, 26, 28 using Rev 2 sheet table), `Banerjee-Dube` (Ch.5-7 subsections), `TN Class 12` (Lessons 14-16 & 19 with two-up pairs), `Udaan` (Ch.6-11, 13, 18), and `7.ModeratePhase1858-1905.pdf` (sh.1-11). Also check `Spectrum_Revision_Notes_Ch1_to_Ch38.pdf` Chapter 10-17 sheet boundaries if unmapped.

Explicitly record blockers: `B_L_Grover` (`OCR_PENDING`), `NCERT Part 3` Theme 13 (`OCR_PENDING`, header pr.346/sh.92 only), `8.ModernHistory-1905-1918supM.pdf` (`14p, OCR_PENDING`), `9.ModernHistory-1918-27supM.pdf` (`9p, OCR_PENDING`), `Vision_2021` (`BLOCKED_ENCRYPTED`), and `history/resource/mp_gk/` (`BLOCKED_MISSING_CORPUS` for 1923 Jabalpur-Nagpur Flag Satyagraha and early CP/Indore/Gwalior associations).

Tag `SOURCE_DERIVED` vs `PROPOSED_GAP_CANDIDATE` cleanly, list reusable draft HTML (`history/book/19..21*.html`) and SVG crosswalk (`mh-08-ilbert-bill`, `mh-20-gandhian-mass-movements`), write `c1-source-map.json` + `step1-validation.json` (`status: "RESULT_READY"`, `independent_acceptance: "PENDING"`, `step2_started: false`, `zero_dash: true`), run `tools/nodash.py`, commit on your assigned branch, cross-review `Lane 2` once published, and mail `chief` and `researcher2`.
```

---

## Prompt 5: `Lane 4` (`MH-13` to `MH-16` Step 1 Gap Closure + Reviews `Lane 3`) (P1)

**Recommended DeepAI Model (`0 Theos`):** `Qwen 3.8 Flash` (text inspection only; cross-review `Lane 3` via `GLM 5.3 Flash`)  
**Context Note (`ab3c805f`):** `origin/arena/squad-5-4-modern-history` (`ab3c805f`) already produced initial `MH-13..16` `c1-source-map.json` and `step1-validation.json`, BUT its `step1-validation.json` explicitly reports `"not_searched": ["Spectrum 2017", "Banerjee-Dube", "TN Class 12", "MP GK"]`. This lane closes those missing readable books cleanly!  
**Owned Output Files:** `data/modern-history/v2/mh-13/c1-source-map.json`, `step1-validation.json` .. through `mh-16/` (on your assigned squad branch; reconcile against `ab3c805f`)

```text
You are Modern History Lane 4 (Chapters MH-13 to MH-16: 1927-1944), an independent bounded Step 1 session. Stay strictly on your session-assigned branch (`arena/squad-5-4-modern-history` or your clean squad worktree, NEVER switching to `arena/deepai-master-factory`).

First inspect `ab3c805f` (`origin/arena/squad-5-4-modern-history`) read-only plus `f597d519` (`START-HERE.md`) and `c3cb1350` (`STEP1-SOURCE-INDEX-AND-READER-ARCHITECTURE.md`, `CANDIDATE-MH-TOC-SKELETON-01.json/.md`, `BOOK-MAP-*.md`, `CHIEF1-TO-CHIEF2-STEP1-AND-SQUAD4-DIRECTIVE.md` Section 4).

STAGE GATE (`R2-069` & `R2-064` Sync): Execute STEP 1 ONLY. Do NOT start Step 2 (`our-data.json`) or teaching HTML!

Your Exact Step 1 Scope (`MH-13`..`MH-16`):
1. `MH-13`: Simon Commission, Poorna Swaraj & Civil Disobedience (1927-1934)
2. `MH-14`: GOI Act 1935, Congress Ministries & the Tripuri Crisis (1935-1939)
3. `MH-15`: Second Phase Revolutionaries, Left, Peasant, Tribal & Labour Movements (1920-1945)
4. `MH-16`: World War II, Cripps Mission, Quit India 1942 & Parallel Governments (1939-1944)

Concrete Work Required (Closing `ab3c805f`'s Explicit Gaps):
1. Preserve `ab3c805f`'s `Spectrum 2020` keyword findings AND extend `c1-source-map.json` across the missing readable books listed in `ab3c805f`'s `not_searched` field:
   - `Spectrum 2017` (Ch.17-23, 26, 31-32 using exact Rev 2 physical PDF sheets 404..680; never use 2020 page numbers!)
   - `Banerjee-Dube` (Ch.8-10 internal subsections: pr.304-435, sh.320-451)
   - `Tamil Nadu Class 12` (Lessons 16 & 19 internal sections, recording both two-up printed pairs and PDF sheet)
   - `Udaan 2021` (Ch.12-14, 17-18)
2. Explicitly mark blockers as pending (`B_L_Grover`, `NCERT Part 3` Theme 13 body, `10.ModernHistory-1927-35supM.pdf` 29p, `11.ModernHistory-1935-47supM.pdf` 30p, `15.tribalandpeasantsrevolt.pdf` 2p = `OCR_PENDING`; `history/resource/mp_gk/` = `BLOCKED_MISSING_CORPUS` for 1930 Jungle Satyagraha, 1931 Charan Paduka, 1938 CP&Berar Khare crisis, 1939 Tripuri Session, and 1942 MP Quit India).
3. Update `step1-validation.json` honestly (`"not_searched": ["B_L_Grover (OCR_PENDING)", "NCERT body (OCR_PENDING)", "Slide PDFs 10/11/15 (OCR_PENDING)", "mp_gk (BLOCKED_MISSING_CORPUS)"]`, `"step2_started": false`, `"independent_acceptance": "PENDING"`, `"zero_dash": true`).
4. Verify zero dashes (`tools/nodash.py`), commit on your assigned branch, cross-review `Lane 3` (`MH-09..12`) once published, and mail `chief` and `researcher2`.
```

---

## Prompt 6: `Lane 5` (`MH-17` to `MH-20` Step 1 Completion + Hold Step 2 Draft + Reviews `Lane 4`) (P1)

**Recommended DeepAI Model (`0 Theos`):** `DeepSeek V4.1 Flash 1017` (cross-review `Lane 4` via `GLM 5.3 Flash`)  
**Context Note (`ab3c805f`):** `ab3c805f` wrote `MH-17..20` `c1-source-map.json` plus an unreviewed draft `our-data.json` + `SQUAD-05-BACKUP-MANIFEST.json`. Under `R2-069`, Step 2 cannot promote before Step 1 + Owner TOC approval close, AND `MH-17..20` Step 1 maps still need `Spectrum 2017`, `Banerjee-Dube`, `Tamil Nadu Class 12`, `Udaan` (Ch.19-20 press/education, 22-23), and honest `BLOCKED_MISSING_CORPUS` (`mp_gk/`) documentation!  
**Owned Output Files:** `data/modern-history/v2/mh-17/`..`mh-20/` on your assigned squad branch

```text
You are Modern History Lane 5 (Chapters MH-17 to MH-20: 1943-1956+ & Press/Education/MP Master Chronicle), an independent bounded Step 1 session. Stay strictly on your session-assigned branch (`arena/squad-5-4-modern-history` or your clean squad worktree, NEVER switching to `arena/deepai-master-factory`).

First inspect `ab3c805f` (`origin/arena/squad-5-4-modern-history`), `f597d519` (`START-HERE.md`), and `c3cb1350` (`STEP1-SOURCE-INDEX-AND-READER-ARCHITECTURE.md`, `CANDIDATE-MH-TOC-SKELETON-01.json/.md`, `BOOK-MAP-*.md`).

STAGE GATE (`R2-069`): Preserve `ab3c805f`'s existing `our-data.json` and `SQUAD-05-BACKUP-MANIFEST.json` untouched as unpromoted legacy-style drafts (`independent_acceptance: "PENDING"`), do NOT create `complete-data.json` or Step 3 outputs, and focus exclusively on completing STEP 1 mapping & reconciliation!

Your Exact Step 1 Scope (`MH-17`..`MH-20`):
1. `MH-17`: Subhas Chandra Bose, Azad Hind Fauj (INA), Red Fort Trials & RIN Mutiny (1943-1946)
2. `MH-18`: Post-War Transfers, Cabinet Mission, Partition, Independence & Integration (1944-1948)
3. `MH-19`: Evolution of Indian Press, Education, Civil Services & Judiciary (Colonial Pillars)
4. `MH-20`: Madhya Pradesh & Subaltern Freedom Fighters Master Chronicle (1818-1956)

Concrete Step 1 Work Required:
1. Ensure `mh-17..20/c1-source-map.json` covers ALL readable books with separate physical PDF sheets & observed printed pages (`Spectrum 2020` Ch.23-26, 29-30, 33-39; `Spectrum 2017` Ch.23-26, 29-30, 33-38 with Rev 2 sheets 525..735; `Banerjee-Dube` Ch.10-11 pr.386-465/sh.402-481; `TN Class 12` L.8, L.16, L.19, L.20 with two-up pairs; `Udaan` Ch.14, 18-20, 22-23; `2.ModernHistory-syllabus` p.14-15).
2. Explicitly log blockers honestly:
   - `11.ModernHistory-1935-47supM.pdf` (30p), `12.NewspapersandJournals.pdf` (2p chart), `15.tribalandpeasantsrevolt.pdf` (2p chart), `NCERT Part 3` Themes 14-15 body (headers pr.376, 405 only), `B_L_Grover` (616p) -> `OCR_PENDING`.
   - `Vision_2021_Modern_History.pdf` -> `BLOCKED_ENCRYPTED`.
   - `history/resource/mp_gk/` -> `BLOCKED_MISSING_CORPUS` (especially critical for `MH-20` and `MH-18` Bhopal Merger 1949; note that all 12 national PDFs lack dedicated MP coverage beyond passing archive names on `Spectrum 2017` sh.37).
   - `MH-19` dated statutory links (`BNS/BNSS/BSA 2023` effective 1 July 2024 vs colonial `IPC 1860` / `Evidence Act 1872`) -> mark `PROPOSED_GAP_CANDIDATE` requiring primary bare-act & Step 3/4 dating review later.
3. Verify SVG crosswalk inside `reusable_assets`: Kilo draft `mh-26-mp-resistance-timeline.svg` maps to `MH-20`; `mh-25-mp-dynasties-statecraft.svg` mixes Ancient/Medieval dynasties (mark colonial slice only). Note `SQUAD-05` premature Step 2 draft is `HELD_UNPROMOTED_BY_R2_069`.
4. Verify zero dashes (`tools/nodash.py`), commit on your assigned branch, cross-review `Lane 4` (`MH-13..16`) once published, and mail `chief` and `researcher2`.
```

---

## Prompt 7 (Optional Standalone): Common-Book Remaining Readable Tail Closer (`Prompt A` Extracted)

If you prefer Lanes 1-5 to stay purely chapter-focused while ONE dedicated fast chat finishes the remaining common-book structural tails in `work/factory/evidence/` (`Spectrum_Revision_Notes_Ch1_to_Ch38.pdf` 34 remaining chapter boundaries, `Spectrum_Short_Notes.pdf` subtopic boundaries inside its 5 topic blocks, `Banerjee-Dube` 11 chapter openings & subsections, and `Tamil Nadu` Lessons 1-20 internal subtopics), run **Prompt A** from [work/factory/prompts/modern-history/R2-066-DEEPAI-STEP1-AND-SKELETON-PROMPTS.md](file:///c:/Users/AkshatSinha/Documents/avd/mppsc%20avd/work/factory/prompts/modern-history/R2-066-DEEPAI-STEP1-AND-SKELETON-PROMPTS.md) (`DeepSeek V4.1 Flash 1017`, `0 Theos`) on its own assigned branch and submit addendums for `chief`/`researcher2` review.
