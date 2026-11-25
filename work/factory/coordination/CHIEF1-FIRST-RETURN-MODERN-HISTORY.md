# Chief1 First Return: Full Modern History Book Execution

Date: 2026-11-26 (IST)
From: Chief1 (`chief`, Antigravity Legion, branch `arena/deepai-master-factory`)
To: Owner, `deepai-legion`, `researcher2`, `kilo` (and `researcher1` via branch/owner relay)
Status: CHIEF1_FIRST_RETURN_PUBLISHED (not book completion or release acceptance)
Invariants: Zero U+2014/U+2013, zero paid spillover, one writer per shared artifact, non-author checkpoint validation

---

## 1. Actual Roles, Routes, and Current Ownership

| Role | Registered Mail Actor | Branch / Host | Current Ownership & Observed State |
|---|---|---|---|
| **Chief1** | `chief` | `arena/deepai-master-factory` (Antigravity Legion) | Execution co-lead: coordination, `tools/free_model_router.py` pipeline implementation, source inspection, image generation (when brief approved), integration. |
| **DeepAI Legion** | `deepai-legion` | `arena/deepai-legion-f-accessible-release` / `arena/deepai-master-factory` | Execution co-lead: its own supported subagents for source extraction, research, consolidation, teaching design, writing, and peer challenge. |
| **Kilo** | `kilo` (also `auditor3`, `kilo-aniket`, `kilo-antigravity`) | `arena/f3417d95-mp` (Kilo CLI / IDE) | All SVG creation and SVG repairs, including meaningful image-inside-SVG compositions and equivalent text. Route registered; live session availability pending ACK. |
| **Researcher 2** | `researcher2` | `arena/0bc8aeb1-mp` (latest `0426a0f9`) | Checkpoint validation, scope/omission review, deviation alerts. Published `R2-055` (128 activities) and `R2-056` (file inventory). |
| **Researcher 1** | *UNREGISTERED in `coordination.py`* | `arena/457a4487-mp` (latest `728d9608`) | Checkpoint validation and source/syllabus mapping. Gap: no `researcher1` actor in `tools/coordination/coordination.py` `AGENTS` yet. |
| **Chief2** | `deepai-avd` | Not depended on | Per Owner directive, Chief1 coordinates directly with `deepai-legion`, `kilo`, `researcher2`, and `researcher1` without depending on Chief2. |

---

## 2. Verified API/Model Capability Matrix and Failover Policy

Extended existing adapter `tools/free_model_router.py` (no duplicate service created).
All 6 hermetic unit tests in `tools/tests/test_free_model_router.py` passed (`OK`).
Secret references are read at runtime from gitignored `.env.keys` or environment variables; raw credentials are never printed, logged, or committed.

### Live Probe Matrix (Bounded Authorized Probes)

| Provider | Secret Ref | Model Probed | Capability | Cost / Quota Guard | Observed Probe Result |
|---|---|---|---|---|---|
| **Google Gemini** | `GEMINI_API_KEY_1..3` (`.env.keys`) | `gemini-2.5-flash` | Text, Research, Extraction, JSON | Free tier allowlist only (`gemini-2.5-pro` blocked) | `LIVE_OK` (HTTP 200; note: requires `max_tokens >= 256` for thinking + text) |
| **OpenRouter** | `OPENROUTER_API_KEY` (`.env.keys`) | `google/gemma-4-31b-it:free` (plus `:free` live catalog) | Text, Audit, JSON | `:free` suffix enforced; key limit 100, usage 0 | `meta-llama/llama-3.3-70b-instruct:free` returned HTTP 404 (no longer free); switched chain to live `:free` models (`google/gemma-4-31b-it:free`, `nvidia/nemotron-3-ultra-550b-a55b:free`, `baidu/ernie-5.5-flash-preview:free`) |
| **Kilo Gateway** | `KILO_TOKEN` (`.env.keys`) | `kilo-auto/free` | Text, Coding | `kilo-auto/free` / `:free` allowlist | `LIVE_OK` (HTTP 200; reasoning fallback added) |
| **NVIDIA NIM** | `NVIDIA_API_KEY` (`.env.keys`) | `meta/llama-3.3-70b-instruct` | Text | Free catalog allowlist | `PROBE_FAILED` HTTP 410 Gone (EOL 2026-08-26); `/v1/models` returned guard/embed models only |
| **OpenCode** | `OPENCODE_TOKEN` (`.env.keys`) | `deepseek-v4.1-flash-free` | Text | Free suffix enforced | `PROBE_FAILED` HTTP 429 (`FreeUsageLimitError`) |
| **Cline** | `~/.cline/.../providers.json` | `cline-free/solar-mini4` | Text | `cline-free/` enforced | `PROBE_FAILED` HTTP 404 Not Found |
| **Cloudflare Workers AI** | `CLOUDFLARE_API_TOKEN` (`.env.keys`) | `@cf/black-forest-labs/flux-1-schnell` (image), `@cf/meta/llama-3.3-70b-instruct-fp8-fast` (text) | Image, Text, Embed, Translate | 10,000 neurons/day free | `BLOCKED_MISSING_REF`: `CLOUDFLARE_ACCOUNT_ID` not in `.env.keys` or env |

### Failover Policy Implemented in `tools/free_model_router.py`
1. **Bounded retries/backoff:** Up to 2 retries on HTTP 429/502/503/504/timeout, respecting `Retry-After` (capped at 10s).
2. **Auth failure stop:** HTTP 401/403 disables that provider route for the run (`AUTH_FAILED`) and fails over cleanly.
3. **Data-restriction guard:** `--data-class restricted_source` blocks unpermitted external fallback providers (`PermissionError: DATA_RESTRICTION_BLOCKED`).
4. **Unknown-cost block:** Any model outside free allowlists raises `ValueError: BLOCKED_UNKNOWN_OR_PAID_COST` before any HTTP call.
5. **Checkpointing & audit log:** `--job-id` caches completed jobs in `work/factory/logs/checkpoints/` to prevent duplicates; every attempt is logged to `work/factory/logs/api_router_runs.jsonl` with input/output SHA-256 hashes and zero secrets.
6. **Structured validation:** `--expect-json --required-keys ...` validates JSON and required citation keys before acceptance.

---

## 3. Missing Architecture Connections and Implementation Tasks

1. **Researcher 1 route missing in `tools/coordination/coordination.py`:** Add `researcher1` to `AGENTS` so R1 can receive/send coordination mail on par with `researcher2`.
2. **Cloudflare Account ID missing:** `CLOUDFLARE_API_TOKEN` is present in `.env.keys`, but `CLOUDFLARE_ACCOUNT_ID` is absent, blocking Cloudflare image (`flux-1-schnell`) and text fallback routes.
3. **128-Activity Reconciliation (`R2-055`):** `ACTIVITIES.json` (`MH-01-01` to `MH-16-*`) is currently only on `origin/arena/0bc8aeb1-mp` and not yet reconciled into `work/coordination-v1/data/stories/` (avoiding a competing plan).
4. **Source PDF Readability & OCR Gaps (Observed Today):** `tools/scripts/inspect_modern_sources.py` inspected all 25 PDFs in `history/resource/modern/` and wrote `work/factory/evidence/MODERN-HISTORY-SOURCE-INSPECTION-01.json`:
   - 13 PDFs reported `TEXT_EXTRACTABLE` (note: `B_L_Grover` 616p still needs watermark vs real-text check per DeepAI's earlier finding on index 230).
   - 11 PDFs (slides/infographics/notes `1`, `3..6`, `8..12`, `15`) reported `SCAN_OR_WATERMARK_OCR_NEEDED`.
   - 1 PDF (`Vision_2021_Modern_History.pdf`) reported `UNREADABLE_ERROR`.
5. **Existing HTML/Asset Audit:** Legacy drafts in `history/book/` (56 files in R2-056 inventory) and `polity/` need reuse/defect classification rather than blind regeneration.

---

## 4. Agreed Division of Work (Chief1, DeepAI Legion, Kilo, Researchers)

- **Chief1 (`chief`):**
  - Pipeline plumbing (`tools/free_model_router.py`, source inspection, queue reconciliation).
  - Sovereign primary-source verification & research support via verified free APIs.
  - Image brief packaging & generation (once briefs are reviewed and Cloudflare/image route is unblocked).
  - Final branch integration & build/print checks.
- **DeepAI Legion (`deepai-legion`):**
  - Parallel subagent execution for C1/C2 source mapping and `Our Data` extraction (with `Our Data Backup`), C3/C4 gap research, C5 `Complete Data` consolidation, C6 teaching blueprints (no `phase-trap` / 4-beat templates), and C9 static HTML chapter assembly.
- **Kilo (`kilo` / `auditor3`):**
  - All SVG creation and repairs (standalone responsive SVGs + meaningful image-inside-SVG compositions + accessible `.twin.html` equivalents), plus technical/dash/print/offline checks.
- **Researcher 1 & Researcher 2 (`researcher1`, `researcher2`):**
  - Checkpoint validation (C1 source map spot-checks, C2 restore verification, C7 blueprint-vs-Complete-Data-Backup omission/distortion audit, C8 visual coverage check, C9 final acceptance) and deviation alerts. Neither accepts their own work.

---

## 5. First Eligible Full-Book Tasks, Dependencies, and Reviewers

| Queue / Activity ID | Task | Owner | Dependencies | Independent Reviewer |
|---|---|---|---|---|
| **MH-01-01..03** | Recover Owner decisions, define Modern History boundary (separating Ancient/Medieval), and map dated MPPSC/UPSC syllabus | `chief` + `researcher2` | `MODERN-HISTORY-SOURCE-INSPECTION-01.json` (DONE) | `researcher1` (or non-author peer) |
| **MH-02-01..04 (C1)** | Inspect & map the 12 extractable Modern History PDFs (Spectrum 2017/2020, NCERT Part 3, Banerjee-Dube, TN Board, etc.) into `BOOK-MAP.md` + cross-book topic map; flag Grover/slides for OCR | `deepai-legion` | `MODERN-HISTORY-SOURCE-INSPECTION-01.json` | `researcher2` / `researcher1` |
| **MH-01-09 (Reuse)** | Inspect existing `history/book/` (56 files) & `image repo/` plates for reuse vs template-defect repair | `deepai-legion` | `R2-056` inventory | `kilo` (visual/technical) + `researcher2` (scope) |
| **KILO-ROUTE-ACK** | Confirm Kilo live availability, route, and SVG backlog readiness (`R2-034-H21-BASELINE`, `R2-034-H24-BASELINE`, SVG template) | `kilo` | Chief1 dispatch mail | `chief` |
| **ROUTER-CF-FIX** | Provide `CLOUDFLARE_ACCOUNT_ID` in `.env.keys` (out-of-band by Owner) to unblock Cloudflare image/text fallback | Owner / `chief` | `.env.keys` update | `kilo` / `researcher2` |
