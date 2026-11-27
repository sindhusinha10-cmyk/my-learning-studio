# Model, Provider & Local Extraction Capability Register (`MODEL-PROVIDER-CAPABILITY-REGISTER-01`)

- **Date:** 2026-11-27 (UTC)
- **Maintained by:** `chief` (with pending `kilo` gateway findings and Owner DeepAI UI label confirmation per `R2-066`)
- **Security & Cost Invariants:**
  - Zero paid fallback / spillover (`NO_PAID_FALLBACK`).
  - Zero secret reading from `.env.keys`, `pat avd/`, or any `cfa` folder. Key references below record env-var alias names only.
  - UI chat access does NOT prove API access, free tier quota, or image-generation permission.
  - Remote API upload of copyrighted third-party PDFs stays blocked unless `DATA_CLASS_ALLOWED_PROVIDERS` and source rights permit it (`restricted_source` limited to explicitly zero-retention/approved local or internal routes).

---

## 1. Observed Local Python / CLI Extraction Capabilities on `AVDGLL53-5` (Verified `2026-11-27T16:02Z`)

| Component | Platform | Exact Version / Detection | Capability | Privacy / Rights | Status on `AVDGLL53-5` | Suitable Step & Limits |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`pypdf`** | Local Python 3.14 | `importlib.util.find_spec('pypdf') == True` | Text-layer extraction, PDF page counts, encryption metadata | 100% offline/local | **`INSTALLED_VERIFIED`** | Step 1 readable TOC/sheet mapping; fails on CFF font-garbled `NCERT Part 3` and image scans (`Grover`, 11 slides). |
| **`Pillow` (`PIL`)** | Local Python 3.14 | `importlib.util.find_spec('PIL') == True` | Image handling / raster inspection | 100% offline/local | **`INSTALLED_VERIFIED`** | Helper image sizing/cropping only; needs PDF rasterizer (`pypdfium2` / `PyMuPDF` / `pdftoppm`) to render PDF pages. |
| **`Node.js` / `npm`** | Local CLI | `C:\Program Files\nodejs\node.EXE`, `npm.CMD` | `webapp/` Next.js dev & build | 100% offline/local | **`INSTALLED_VERIFIED`** | `webapp/` workbench preview (`/owner`, Step 1 skeleton UI). |
| **`PyMuPDF` (`fitz`)** | Local Python | `find_spec('fitz') == False` | Fast text + bbox blocks + page rendering | 100% offline/local | **`NOT_INSTALLED`** | Candidate for `R2-065` benchmark once approved/installed. Check PyMuPDF AGPL vs commercial licensing before distribution. |
| **`pdfplumber`** | Local Python | `find_spec('pdfplumber') == False` | Table/layout bbox extraction | 100% offline/local | **`NOT_INSTALLED`** | Candidate for table-heavy prose pages in `R2-065` benchmark. |
| **`OCRmyPDF` + `tesseract`** | Local Python + OS binary | `find_spec('ocrmypdf') == False`; `shutil.which('tesseract') is None` | Local OCR layer generation (Eng + Hindi `hin` pack) | 100% offline/local | **`NOT_INSTALLED`** | System Tesseract binary + traineddata missing on host; needs explicit install & Hindi check before scan OCR. |
| **`PaddleOCR` / `Docling` / `Marker`** | Local Python | `find_spec` == `False` for all three | Layout-aware Markdown + tables + OCR | 100% offline/local (after model weights) | **`NOT_INSTALLED`** | Evaluate in bounded 7-page benchmark (`Prompt D`) for hardware/RAM/model-license/Hindi fit before installing. |
| **`kilo` CLI** | Local CLI | `shutil.which('kilo') is None` | Agent coding / SVG composition | N/A | **`NOT_IN_PATH`** | Kilo desktop/extension session runs via existing desktop HWND / assigned branch `origin/arena/f3417d95-mp`. |

---

## 2. Desktop DeepAI UI Model Routes (`R2-067` Screenshot-Observed Evidence, Date `2026-11-27`)

Basis: Four Owner-supplied screenshots transcribed in `work/factory/coordination/to-lead/R2-067-DEEPAI-SCREENSHOT-MODELS-AND-AVD-SAFETY.md`. These show **UI selector labels and displayed Theos/request at screenshot capture ONLY** (`UI_ZERO_THEOS_OBSERVATION_ONLY_NOT_API_OR_VISION_PROOF`). Do NOT map UI aliases directly to external API IDs, and recheck selection cost before dispatch.

### 2.1 Zero-Theos Trial Candidates (`0 Theos/request` Observed in Screenshots)

| Transcribed UI Label | Trial Role Allocation (`R2-067`, Conditional on Trial Quality) | Verified Vision/OCR? | Current Step 1/3 Status |
| :--- | :--- | :--- | :--- |
| `DeepSeek V4.1 Flash 1017` | Primary Step 1 trial: source/topic coverage, structured reasoning, block-to-heading ID mapping | Unverified (`TEXT_TRIAL_ONLY`) | **`TRIAL_ELIGIBLE_STEP1`** (Prompt A/B) |
| `GLM 5.3 Flash` | Independent trial critic of TOC/source omissions, placements, and schema review | Unverified (`TEXT_TRIAL_ONLY`) | **`TRIAL_ELIGIBLE_STEP1`** (Prompt C) |
| `Qwen 3.8 Flash` | Alternate structured extraction/heading classification & multilingual check | **`VISION_OCR_UNVERIFIED`** (name does not prove vision) | **`TRIAL_ELIGIBLE_STEP1_ALT`** (use local OCR for scans) |
| `Claude Haiku 5.5` | Source-grounded Step 1 / 2 / 3 trial (`R2-071` Point 6 supersedes rigid Step 3 restriction; judge by small measured trial) | Unverified (`TEXT_TRIAL_ONLY`) | **`TRIAL_ELIGIBLE_STEP1_TO_3`** |
| `GPT-6 Luna` | Source-grounded Step 1 / 2 / 3 trial or alternate critic (`R2-071` Point 6 supersedes rigid Step 3 restriction) | Unverified (`TEXT_TRIAL_ONLY`) | **`TRIAL_ELIGIBLE_STEP1_TO_3`** |
| `MiniMax M3.1 Flash` | Reserve independent review / coding / organization trial | Unverified | **`RESERVE_TRIAL`** |
| `MiMo 2.6 Flash` | Reserve independent review / coding / organization trial | Unverified | **`RESERVE_TRIAL`** |
| `MiMo 2.6 Pro` | Reserve independent review / coding / organization trial | Unverified | **`RESERVE_TRIAL`** |
| `Muse Ember` | Low-risk formatting / classification trial only (deterministic checks required) | Unverified | **`LOW_RISK_TRIAL_ONLY`** |
| `Solar Mini 4` | Low-risk formatting / classification trial only (deterministic checks required) | Unverified | **`LOW_RISK_TRIAL_ONLY`** |
| `Glyph Cluster` | Low-risk formatting / classification trial only (capabilities unknown) | Unverified | **`LOW_RISK_TRIAL_ONLY`** |
| `Cyber` | Low-risk formatting / classification trial only (capabilities unknown) | Unverified | **`LOW_RISK_TRIAL_ONLY`** |

### 2.2 Excluded Nonzero-Theos UI Labels (Must NOT Auto-Run on Free-Only Plan)

- `MiniMax M3` (~2), `Kimi K3` (~3), `Kimi K3.1 Pro` (~3), `GLM 5.3` non-Flash (~3), `GPT-6.1 Terra` (~5), `MuseSpark 1.3` (~6), `Gemini 4 Hydrogen` (~8), `Gemini 4 Carbon` (~10), `GPT-6.1 Sol` (~10), `Gemini 4 Argon` (~10). Preserved existing Kimi drafts remain candidate inputs without commissioning paid runs.

---

## 3. Configured Router & Producer Probe Reconciliation (`R2-068` Point 6 Fix)

Important separation of evidence levels (zero secret files `.env.keys`, `pat avd/`, or `cfa/` read in this session):
- **Producer-Reported Log Counts (`work/factory/logs/api_router_runs.jsonl`, gitignored local log, timestamps `2026-11-26T02:43Z..03:06Z`, 141 runs):** Shows mixed historical outcomes on `2026-11-26`, NOT blanket 100% reliability (`LIVE_OK` in `CHIEF1-ACK-R2-064-065-066.md` commit `d53504b7` overstated routes that also logged failures).
- **Current Session Independent Verification (`2026-11-27`):** `NOT_INDEPENDENTLY_PROBED_2026_11_27`; `RESTRICTED_SOURCE_DISPATCH_BLOCKED` under `R2-062` safeguard debt. Full copyrighted books must stay offline (`pypdf`/approved local OCR) unless rights/privacy explicitly clear API upload.

| Platform | Provider | Exact Model IDs (`free_model_router.py`) | Data Class Rule (`free_model_router.py`) | Key Alias (No Secret) | Local Log (`2026-11-26`, `api_router_runs.jsonl`) | Live Status (`2026-11-27`) | Limits / Ownership |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| API | Gemini Free Tier | `gemini-3.8-flash`, `gemini-2.5-flash`, `gemini-2.0-flash`, `gemini-2.0-flash-lite`, `gemini-1.5-flash` | `public`, `internal` only | `GEMINI_API_KEY_*` | `gemini-2.5-flash`: `10 OK / 15 FAILED`; `gemini-3.8-flash`: `1 OK / 15 FAILED` (last `03:04Z`) | `NOT_REPROBED_2026_11_27` | Historical claim `LIVE_OK` had `15/16` failures on `3.8-flash`; thinking tokens need `max_tokens >= 2048`. Chief1/Chief2 own discovery. |
| API | OpenRouter (`:free` strict) | `nvidia/nemotron-3-ultra-550b-a55b:free`, `baidu/ernie-5.5-flash-preview:free`, `google/gemma-4-31b-it:free`, `nvidia/nemotron-3.5-super-vl:free` | `public`, `internal` only | `OPENROUTER_API_KEY` | `nemotron-3-ultra`: `6 OK / 24 FAILED`; `ernie-5.5`: `1 OK / 10 FAILED`; `gemma-4-31b`: `0 OK / 25 FAILED` (last `03:06Z`) | `NOT_REPROBED_2026_11_27` | High transient failure/429 rate; verify zero-retention privacy before any textbook slice. Chief1/Chief2 own discovery. |
| API | Cloudflare Workers AI | `@cf/meta/llama-3.3-70b-instruct-fp8-fast`, `@cf/qwen/qwen3.8-27b`, `@cf/moondream/moondream3.1-9B-A2B`, `@cf/black-forest-labs/flux-1-schnell` | `restricted_source` allowed in code | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` | `llama-3.3-70b`: `0 OK / 22 FAILED` (last `03:04Z`) | `BLOCKED_CONFIG_MISSING` | Blocked by missing `CLOUDFLARE_ACCOUNT_ID` noted in `00-MASTER-CONTEXT` and `0/22` log passes. |
| API | Kilo Gateway | `kilo-auto/free` | `public`, `internal` only | `KILO_TOKEN` | `kilo-auto/free`: `0 OK / 12 FAILED` (last `02:48Z`) | `BLOCKED_PENDING_KILO_RETURN` | `00-MASTER-CONTEXT` notes HTTP 401 `INVALID_TOKEN`; Kilo reports approved config gaps on `arena/f3417d95-mp` without secrets. |
| API | Coarena | `deepseek-v4-1-flash-1017`, `gemini-3-8-flash`, `gpt-6-luna` | `public`, `internal` only | `PAT_AVD_DIR` / `.env.keys` | `0` runs recorded in `api_router_runs.jsonl` | `NOT_PROBED_2026_11_27` | No verified probe artifact yet; third-party PDFs blocked. |
| API | NVIDIA NIM | `nvidia/llama-3.1-nemotron-70b-instruct`, `deepseek-ai/deepseek-r1`, `qwen/qwen2.5-coder-32b-instruct` | `public`, `internal` only | `NVIDIA_API_KEY` | `0` runs recorded in `api_router_runs.jsonl` | `NOT_PROBED_2026_11_27` | `meta/llama-3.3-70b-instruct` noted HTTP 410 EOL. |

---

## 4. Operational Dispatch Rule (`R2-067` / `R2-068`)

1. Do **NOT** ask Owner again for DeepAI model selector screenshots (`R2-067` resolved UI labels).
2. Run a tiny non-sensitive common trial set (`1` source-backed topic map, `1` verbatim-ID placement, `1` omission critique, `1` code/schema task) across `DeepSeek V4.1 Flash 1017`, `GLM 5.3 Flash`, and `Qwen 3.8 Flash`, scoring exact adherence and displayed cost (`0 Theos`) before locking allocations.
3. Keep all copyrighted textbook intake offline via `pypdf` or approved local OCR until provider privacy, rights, and non-secret API discovery are independently verified.
