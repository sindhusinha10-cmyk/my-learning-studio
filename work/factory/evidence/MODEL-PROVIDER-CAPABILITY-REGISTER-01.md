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

## 2. Desktop DeepAI UI Model Routes (`MODEL_LABEL_UNVERIFIED` Until Owner Confirms)

| Platform | Candidate Role | Historical Prompt Name (Unverified) | Verified Selector Label | Capabilities Assumed? | Free Status Verified? | Current Dispatch Status | Required Owner Action |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| DeepAI Code Desktop UI | Vision / OCR inspection | `qwen3.5-ocr` | `MODEL_LABEL_UNVERIFIED` | Unverified (text/vision only check pending) | Unverified | **`BLOCKED_UNVERIFIED_LABEL`** | Supply exact visible model selector names & free indicators (no keys). |
| DeepAI Code Desktop UI | Fast reading / Step 1 maps | `qwen-3.8-flash` / `deepai/qwen-3.8-flash` | `MODEL_LABEL_UNVERIFIED` | Unverified | Unverified | **`BLOCKED_UNVERIFIED_LABEL`** | Confirm visible DeepAI selector label & context cap. |
| DeepAI Code Desktop UI | Coding / schemas / placement JSON | `deepseek-v4.1-flash` / `GPT Luna` | `MODEL_LABEL_UNVERIFIED` | Unverified | Unverified | **`BLOCKED_UNVERIFIED_LABEL`** | Confirm visible DeepAI selector label & free badge. |
| DeepAI Code Desktop UI | Teacher prose synthesis (Step 3, gated) | `Claude Haiku` (Owner mention) | `MODEL_LABEL_UNVERIFIED` | Prose only; not Step 1 | Unverified | **`BLOCKED_UNVERIFIED_LABEL`** | Confirm exact DeepAI label & free availability before Step 3. |

---

## 3. Configured Router Candidates Observed in `tools/free_model_router.py` (Static Code Read; Not Live-Probed Here)

Note: Code read only from [tools/free_model_router.py](file:///c:/Users/AkshatSinha/Documents/avd/mppsc%20avd/tools/free_model_router.py) (`2026-11-27`). No `.env.keys`, `pat avd/`, or `cfa/` secret files were read, and no live API calls were executed in this turn, so all statuses below remain `REQUIRES_LIVE_NONSECRET_PROBE_AND_RIGHTS_CLEARANCE` (and `R2-062` safeguard audit findings on existing router code remain open).

| Platform | Provider | Exact Model IDs in `free_model_router.py` | Configured Role / Capability | Data Class Rule (`free_model_router.py`) | Key Alias (No Secret) | Live Probe Status (`2026-11-27`) | Known Limits / Prior Notes in Repo |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| API | Coarena | `deepseek-v4-1-flash-1017`, `gemini-3-8-flash`, `gpt-6-luna` | `author`, `source-audit` (text) | `public`, `internal` only (blocked for `restricted_source`) | Via `PAT_AVD_DIR` / `.env.keys` | `NOT_PROBED_HERE` | Copyrighted third-party PDFs must NOT be uploaded unless rights-cleared. |
| API | Gemini Free Tier | `gemini-3.8-flash`, `gemini-2.5-flash`, `gemini-2.0-flash`, `gemini-2.0-flash-lite`, `gemini-1.5-flash` | Text / vision (capability probe needed) | `public`, `internal` only | `GEMINI_API_KEY_*` | `NOT_PROBED_HERE` | `00-MASTER-CONTEXT-AND-PIPELINE.md` notes `gemini-2.5-flash` returned HTTP 404 earlier; thinking tokens require `max_tokens >= 2048`. |
| API | OpenRouter (`:free` strict) | `baidu/ernie-5.5-flash-preview:free`, `nvidia/nemotron-3-ultra-550b-a55b:free` (noted in pipeline doc), `google/gemma-4-*`, `nvidia/nemotron-3.5-super-vl:free` | Reasoning, extraction, VL OCR | `public`, `internal` only | `OPENROUTER_API_KEY` | `NOT_PROBED_HERE` | Subject to `:free` daily rate limits / 429; confirm zero-retention privacy before any textbook slice upload. |
| API | Cloudflare Workers AI | `@cf/meta/llama-3.3-70b-instruct-fp8-fast`, `@cf/qwen/qwen3.8-27b`, `@cf/moondream/moondream3.1-9B-A2B` (vision), `@cf/black-forest-labs/flux-1-schnell` (image) | Text / vision / image candidate | Permitted for `restricted_source` in code allowlist (`CLOUDFLARE`) | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` | `NOT_PROBED_HERE` (`00-MASTER-CONTEXT` flagged missing `CLOUDFLARE_ACCOUNT_ID` earlier) | Free daily neuron quota cap; verify `CLOUDFLARE_ACCOUNT_ID` out-of-band before enabling image/vision routes. |
| API | Kilo Gateway / Agent | `kilo-auto/free` (plus `tools/check_kilo_providers.py` targets) | Coding, deterministic tools, SVG | `public`, `internal` only | `KILO_TOKEN` | `BLOCKED_PENDING_KILO_RETURN` (`00-MASTER-CONTEXT` noted HTTP 401 earlier) | Kilo (`origin/arena/f3417d95-mp`) must return own provider/model capability table without exposing secrets. |
| API | NVIDIA NIM | `nvidia/llama-3.1-nemotron-70b-instruct`, `deepseek-ai/deepseek-r1`, `qwen/qwen2.5-coder-32b-instruct` | Reasoning / code | `public`, `internal` only | `NVIDIA_API_KEY` | `NOT_PROBED_HERE` | `meta/llama-3.3-70b-instruct` flagged HTTP 410 EOL in pipeline doc. |

---

## 4. Manual Owner Selection Protocol (Until Automated Discovery Is Verified)

1. Owner supplies a screenshot or plain text list of currently selectable free models in DeepAI Code Desktop UI (e.g., exact label + context limit + whether vision/file attachment is enabled) and confirms any intended free Gemini/Cloudflare setup out-of-band (never pasting raw keys in chat/Git).
2. Chief1 maps each confirmed label into Prompts A-D (`R2-066-DEEPAI-STEP1-AND-SKELETON-PROMPTS.md`) replacing `MODEL_LABEL_UNVERIFIED` with exact `Select: <label>` instructions.
3. Until confirmed, Chief1 and local workers continue zero-cost offline Python (`pypdf`) and `webapp/` inspection/skeleton wiring without waiting on model catalog uncertainty.
