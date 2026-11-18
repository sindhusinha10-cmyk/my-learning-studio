# Factory Multi-Provider Free Model Matrix & Sub-Agent Data Playbook

Status: VERIFIED OPERATIONAL BENCHMARK & LIVE ROUTER READY
Date: 2026-11-18 (IST)
Author: Chief Co-Lead (Antigravity)
Audience: DeepAI Master Architect, Lead Architect, Researcher 2, Sub-Architects, All Sub-Agents
Working Branch: arena/deepai-master-factory
Executable Router: `tools/free_model_router.py`
Invariant Notice: Zero em-dashes, zero en-dashes, zero raw secrets in git, zero paid spillover.

---

## 1. Security & Local Credential Access (Zero-Secret Git Rule)

Per Handbook Rule 7 and Coordination Protocol Section 1, raw API keys must never be committed to git, mailbox messages, or logs.

All active provider keys are stored locally on the AVD machine outside this repository:
- **Local Key Directory:** `C:\Users\AkshatSinha\Documents\avd\pat avd`
- **Cline WorkOS Session:** `%USERPROFILE%\.cline\data\settings\providers.json`

### Local Credential File Map
| Local File | Provider | Key Count / Active Slot | Status |
|---|---|---|---|
| `pat avd\corena.txt` | Coarena (`coarena.ai`) | 2 active keys (`coa_...`) | ADMITTED (dual-key rotation) |
| `pat avd\cloudfare.txt` | Cloudflare Workers AI | Account 2 (`201d0942...`) active for Workers AI; Account 1 lacks AI execute scope | ADMITTED (Account 2 auto-selected) |
| `pat avd\openrouter.txt` | OpenRouter (`openrouter.ai`) | 3 active keys (`sk-or-v1-...`) | ADMITTED (triple-key rotation) |
| `%USERPROFILE%\.cline\data\settings\providers.json` | Cline (`api.cline.bot`) | Active WorkOS OAuth session (note: `pat avd\cline.txt` returns 401 and is unused) | ADMITTED (fallback) |
| `pat avd\opencode.md` | OpenCode (`opencode.ai`) | 2 keys (`oc_sk_...`) | ADMITTED (burst fallback, hourly quota) |
| `pat avd\cometapi.txt` | CometAPI (`api.cometapi.com`) | Metered paid proxy | BLOCKED / NOT ADMITTED |

If DeepAI runs on another machine (for example `F:\Code by Akshat\mppsc deepai`), copy the local `pat avd` directory (outside git) and set the environment variable:
```powershell
$env:PAT_AVD_DIR = "F:\path\to\pat avd"
```

---

## 2. Verified Free Capacity, Quotas & Cost Matrix

| Provider | Verified Free Quota | Observed Unit Cost | Confirmed Zero-Cost Models | Over-Limit Behavior | Privacy / Disclosure Rule |
|---|---|---|---|---|---|
| **Coarena** | **$1.00 USD/day per key** (~$2.00/day across 2 keys = ~3,600 calls/day), 10 RPM/key, 2 concurrency | ~$0.0005 / short call ($0.00 billed) | `deepseek-v4-1-flash-1017`<br>`gemini-3-8-flash`<br>`gpt-6-luna` | HTTP 429 on quota/RPM; paid models safely return HTTP 402 | Logs prompts for training; never send secrets or restricted scans |
| **Cloudflare Workers AI** | **10,000 Neurons/day free** (resets daily UTC) | ~2.2 neurons (32B code), ~0.31 neurons (Hindi translation), ~0.01 neurons (BGE-M3 embedding) | `@cf/meta/llama-3.3-70b-instruct-fp8-fast`<br>`@cf/qwen/qwen2.5-coder-32b-instruct`<br>`@cf/qwen/qwq-32b`<br>`@cf/qwen/qwen3.8-27b`<br>`@cf/mistralai/mistral-small-3.1-24b-instruct`<br>`@cf/meta/llama-3.1-8b-instruct`<br>`@cf/ai4bharat/indictrans2-en-indic-1B`<br>`@cf/baai/bge-m3`<br>`@cf/moondream/moondream3.1-9B-A2B`<br>`@cf/black-forest-labs/flux-1-schnell`<br>`@cf/openai/whisper` | HTTP 429 when 10k daily neurons are spent; non-free models return HTTP 403 | Enterprise API zero-data retention by default |
| **OpenRouter** | **~200 free req/day per key** (~600 req/day across 3 keys) | $0.00 (`:free` suffix mandatory) | `baidu/ernie-5.5-flash-preview:free` (1M ctx)<br>`inclusionai/ling-3.2-flash:free` (1M ctx)<br>`nvidia/nemotron-3-ultra-550b-a55b:free` (1M ctx)<br>`cohere/north-mini-code:free` (256K ctx)<br>`google/gemma-4-31b-it:free` (262K ctx)<br>`recursive/flint-v1.0:free` (262K ctx)<br>`nvidia/nemotron-3.5-super-vl:free` (1M ctx) | HTTP 429 with reset header | Check provider terms before sending copyrighted book scans |
| **Cline** | Unmetered interactive free pool | $0.00 | `cline-free/solar-mini4` (35B MoE) | Upstream 500 under load | Governed by local Cline account |
| **OpenCode** | Rolling hourly free window (~15-30 req/hr/key) | $0.00 (`-free` or `big-pickle`) | `deepseek-v4.1-flash-free`<br>`flint-40b-free`<br>`big-pickle`<br>`mimo-v2.6-flash-free` | HTTP 429 `FreeUsageLimitError` | Standard console terms |
| **CometAPI** | Metered paid proxy | Debits real USD balance ($0.0098 observed) | NONE ADMITTED | Paid billing | BLOCKED under Zero-Cost Invariant |

---

## 3. Sub-Agent Data-Gathering Playbook (Which Model Gets Which Data)

DeepAI and its sub-agents should invoke `tools/free_model_router.py` so every sub-agent gets the right model family, context window, and modality with automatic key rotation and strict zero-cost allowlists:

### 1. Source Fidelity Auditor (Auditor 1) & Context Finder (`--role source-audit`)
- **Purpose:** Cross-check full constitutional articles, bare acts, CAD debates, and textbook pages against drafted claims (eliminating single-family Qwen correlation).
- **Route Chain:** `coarena/gemini-3-8-flash` -> `openrouter/baidu/ernie-5.5-flash-preview:free` (1M ctx) -> `openrouter/inclusionai/ling-3.2-flash:free` (1M ctx) -> `cloudflare/@cf/meta/llama-3.3-70b-instruct-fp8-fast`.
- **Command:**
```powershell
python tools/free_model_router.py chat --role source-audit --prompt-file work/prompts/audit_claim_packet.txt
```

### 2. Storyteller, Modern Relater & Pedagogy Auditor (Auditor 2) (`--role pedagogy-audit`)
- **Purpose:** Generate accessible teacher explanations, contemporary Indian governance linkages, learner transfer probes (T1-T8), and misconception challenges across diverse model families (OpenAI, NVIDIA, Google, Mistral).
- **Route Chain:** `coarena/gpt-6-luna` -> `openrouter/nvidia/nemotron-3-ultra-550b-a55b:free` -> `openrouter/google/gemma-4-31b-it:free` -> `cloudflare/@cf/mistralai/mistral-small-3.1-24b-instruct`.
- **Command:**
```powershell
python tools/free_model_router.py chat --role pedagogy-audit --prompt "Design 3 transfer probes testing Article 136 discretionary vs appellate jurisdiction."
```

### 3. Missing-Fact Investigator & Statutory Reasoner (`--role reasoning`)
- **Purpose:** Deep step-by-step legal/constitutional reasoning, checking edge-case provisos (such as Article 136(2) Armed Forces Tribunal exclusion or 1858 Act clauses), and identifying missing MP-specific nuances.
- **Route Chain:** `cloudflare/@cf/qwen/qwq-32b` -> `coarena/gpt-6-luna` -> `openrouter/nvidia/nemotron-3.5-lightning:free`.
- **Command:**
```powershell
python tools/free_model_router.py chat --role reasoning --prompt "Compare Article 136(1) and 136(2) boundaries for tribunals."
```

### 4. Chapter Authoring & Synthesis Support (`--role author`)
- **Purpose:** Secondary drafting, Quick Revision 2-3 page distillation, and comparative table structuring when `deepai/deepseek-v4.1-flash` slots are saturated.
- **Route Chain:** `coarena/deepseek-v4-1-flash-1017` -> `cloudflare/@cf/meta/llama-3.3-70b-instruct-fp8-fast` -> `openrouter/baidu/ernie-5.5-flash-preview:free` -> `cline/cline-free/solar-mini4`.
- **Command:**
```powershell
python tools/free_model_router.py chat --role author --prompt-file work/prompts/quick_revision_brief.txt
```

### 5. Coding, SVG Diagrams & Visual-Twin Builder (`--role coder`)
- **Purpose:** Build clean static SVGs (valid `viewBox`, `<title>`, `<desc>`), adjacent `<div class="sr-only visual-twin">`, Python PDF extraction scripts, and Zero-Dash validators.
- **Route Chain:** `cloudflare/@cf/qwen/qwen2.5-coder-32b-instruct` -> `openrouter/cohere/north-mini-code:free` -> `openrouter/recursive/flint-v1.0:free`.
- **Command:**
```powershell
python tools/free_model_router.py chat --role coder --prompt "Generate a static SVG Two-Gate decision tree for Article 136 with an accessible sr-only visual-twin."
```

### 6. Dual-Layer RAG Dense Embeddings (`embed` command)
- **Purpose:** Build 1024-dimensional multilingual (English + Hindi) semantic vector indexes over local textbooks and bare acts (`~0.01` neurons per call = up to 1,000,000 embeddings/day free).
- **Model:** Cloudflare `@cf/baai/bge-m3`.
- **Command:**
```powershell
python tools/free_model_router.py embed --text "Article 136 Special Leave to appeal by the Supreme Court" --preview-only
```

### 7. MPPSC Bilingual Hindi-English Data (`translate` command)
- **Purpose:** Generate accurate official Hindi constitutional terms and MPPSC bilingual glossary cards (`~0.31` neurons per call = ~32,000 translations/day free).
- **Model:** Cloudflare `@cf/ai4bharat/indictrans2-en-indic-1B`.
- **Command:**
```powershell
python tools/free_model_router.py translate --text "Special Leave Petition under Article 136" --src eng_Latn --tgt hin_Deva
```

### 8. Zero-Text Period Historical Scene Plates (`image` command)
- **Purpose:** Generate print-safe vintage engraving atmosphere illustrations (strictly zero text inside images, obeying Book Only Scope Invariant).
- **Model:** Cloudflare `@cf/black-forest-labs/flux-1-schnell`.
- **Command:**
```powershell
python tools/free_model_router.py image --prompt "Vintage 1946 woodcut engraving of Indian Constituent Assembly hall interior, warm archival sepia paper, zero text, no letters" --out work/scratch/scene.png
```

### 9. Live Quota & Health Check (`limits` command)
- **Purpose:** Check remaining Coarena daily USD allowance across both keys and OpenRouter key health before dispatching a batch job.
- **Command:**
```powershell
python tools/free_model_router.py limits
```

---

## 4. Python Import Usage Inside Sub-Agent Scripts

Any sub-agent Python pipeline can import `FreeModelRouter` directly:

```python
from tools.free_model_router import FreeModelRouter

router = FreeModelRouter()

# 1. Source Audit (Google Gemini 3.8 Flash on Coarena, auto-fallback to OpenRouter 1M)
audit = router.call_role("source-audit", "Verify Article 136(2) Armed Forces exclusion.")

# 2. Coding / SVG generation (Cloudflare Qwen 2.5 Coder 32B)
svg = router.call_role("coder", "Build a 2-gate static SVG for SLP admission.")

# 3. Hindi Translation (Cloudflare AI4Bharat IndicTrans2)
hi = router.translate_hindi("Discretionary jurisdiction of the Supreme Court")

# 4. RAG Dense Embedding (Cloudflare BGE-M3 1024-dim)
emb = router.embed("Constituent Assembly Debate Volume VIII")
```

---

## 5. Mandatory Safety & Honesty Rules for Sub-Agents

1. **Zero Paid Spillover:** `tools/free_model_router.py` hard-blocks non-free Coarena models, OpenRouter models without `:free`, and CometAPI. Never bypass these checks.
2. **Model Output Is Not Source Verification:** External free models gather leads, draft prose, translate terms, build SVGs, and run peer challenges, but an opened physical PDF page + printed page label still decides facts.
3. **External Disclosure Check:** Before sending excerpts from any third-party PDF to Coarena or OpenRouter, confirm disclosure permission (use Cloudflare Workers AI or local extraction when zero-retention is needed).
4. **Zero-Dash Post-Check:** Run the repository dash checker on every sub-agent output before committing.
