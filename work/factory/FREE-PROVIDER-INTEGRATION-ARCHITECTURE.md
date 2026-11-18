# Comprehensive Free-Tier Integration Architecture: Multi-Provider Swarm Expansion

**Document ID**: `work/factory/FREE-PROVIDER-INTEGRATION-ARCHITECTURE.md`  
**Working Branch**: `arena/deepai-master-factory`  
**Purpose**: Integrating high-throughput, completely free (0-cost) model routes across OpenRouter, Cline, Cloudflare Workers AI, Kilo, and OpenCode into the DeepAI Factory Swarm.  
**Strict Invariant**: Zero-cost guarantee. Zero paid spillover. Zero em-dashes and zero en-dashes.

---

## 1. Executive Summary & Why Multi-Provider Expansion Is Essential

DeepAI Code currently admits two primary internal routes:
- `deepai/deepseek-v4.1-flash` (Lead Architect, Developer, Implementor)
- `deepai/qwen-3.8-flash` (Source Reviewer, Auditor 2, Auditor 3)

While these two internal routes are blazing fast and free (0 Theos), relying solely on them means:
1. Reviewers are all in the Qwen family (creating a single-family review correlation).
2. Rate limits or transient timeouts on the local DeepAI engine can pause the production line.
3. Heavy tasks (like scanning 100 pages of PDF text, generating 200 image prompts, or running concurrent audits across 5 chapters) can be fanned out across **external free providers** simultaneously.

---

## 2. Inventory of High-Value Free Endpoints Across Providers

The following external providers offer production-grade, 100% free (0.00 / token) endpoints that can be connected directly to DeepAI Code via `Settings -> Providers` (or via standard OpenAI-compatible API base URLs):

### A. OpenRouter Free Endpoints (`OPENROUTER_API_KEY` in `.env.keys`)
OpenRouter provides permanently free (0-cost) models tagged with the `:free` suffix:
1. **`meta-llama/llama-3.3-70b-instruct:free`** (128k context): High-order reasoning and independent peer challenge. Ideal for Auditor 2 (Cognitive Transfer).
2. **`qwen/qwen-2.5-coder-32b-instruct:free`** (32k-64k context): Superb code synthesis and HTML structure validation.
3. **`mistralai/mistral-small-24b-instruct-2501:free`** (32k context): Excellent syntactic and grammatical compliance auditor.
4. **`deepseek/deepseek-r1:free`** / **`deepseek/deepseek-chat:free`**: Deep reasoning fallback when local DeepSeek hits concurrency limits.

### B. Cline Built-in Free Endpoints (Direct Local Extension)
Cline currently exposes unmetered free models directly inside the editor:
1. **`Gemini 3 Flash Preview (free)`** (1,000,000 context window!): The ultimate tool for ingesting multi-chapter source texts without chunking errors.
2. **`Nemotron 3 Ultra (free)`**: NVIDIA's 70B reasoning powerhouse for pedagogical review.
3. **`Gemma 4 31B (free)`**: Google's open weights model; strict adherence to negative rules (enforces `python tools/nodash.py`).
4. **`North Mini Code (free)`**: Fast script and tool repair.

### C. Cloudflare Workers AI (`CLOUDFLARE_API_TOKEN` & Account ID in `.env.keys`)
Cloudflare offers 10,000 free Neurons per day on Workers AI:
1. **`@cf/meta/llama-3.3-70b-instruct-fp8-fast`**: Ultra-low latency, OpenAI-compatible API (`https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1`).
2. **`@cf/qwen/qwen2.5-coder-32b-instruct`**: Zero cold-start coding specialist.
3. **`@cf/baai/bge-large-en-v1.5`**: 100% free vector embeddings for semantic document search.

### D. Google Gemini API (`GEMINI_API_KEY_1` to `_3` in `.env.keys`)
1. **`gemini-2.0-flash` / `gemini-1.5-flash`**: Free tier offers 15 RPM (Requests Per Minute) and 1,500 RPD (Requests Per Day) with a **1 Million token context window**.
2. **Ideal Task**: Cross-chapter source reconciliation, validating full book coverage, and validating Omni-Flow visual prompts.

---

## 3. The Multi-Model Swarm Matrix: Role Allocations

By integrating these free routes, DeepAI creates genuine, multi-institutional review independence:

| Factory Responsibility | Primary Route (Local) | Free External Secondary | Free Tertiary Fallback |
|---|---|---|---|
| **Master Orchestrator / Scrum Lead** | `deepai/deepseek-v4.1-flash` | `meta-llama/llama-3.3-70b:free` (OpenRouter) | `gemini-2.0-flash` (Gemini API) |
| **Evidence Extraction & Gap Hunting** | `deepai/qwen-3.8-flash` | `Gemini 3 Flash (free)` (Cline / 1M context) | Cloudflare Qwen 2.5 Coder |
| **Chapter Author (Developer)** | `deepai/deepseek-v4.1-flash` | `qwen-2.5-coder-32b:free` (OpenRouter) | `Nemotron 3 Ultra (free)` (Cline) |
| **Auditor 1 (Source Fidelity)** | `deepai/qwen-3.8-flash` | `GLM 5.3 Flash` (DeepAI) | `Gemini 3 Flash` (Cline) |
| **Auditor 2 (Cognitive Transfer TX1-TX8)** | `meta-llama/llama-3.3-70b:free` (OpenRouter) | `Nemotron 3 Ultra` (Cline) | `deepai/deepseek-v4.1-flash` |
| **Auditor 3 (Zero-Dash & Technical)** | `Gemma 4 31B (free)` (Cline) | `python tools/validate_static_topic.py` | `mistral-small:free` (OpenRouter) |
| **Omni-Flow Image Prompt Specialist** | `gemini-2.0-flash` (Google API) | `Nemotron 3.5 Super VL (free)` | `deepai/deepseek-v4.1-flash` |

---

## 4. Safety & Governance Guardrails for External Providers

1. **Strict Cost Zero Rule**: Any API request that incurs billed credits, requires a paid tier upgrade, or has an ambiguous cost is automatically `BLOCKED`.
2. **Secrets Protection**: API keys from `.env.keys` are read securely via local environment variables. Never print, stage, commit, or log raw tokens.
3. **Failover Protocol**:
   - If Provider A hits a 429 (Rate Limit) or timeout:
   - DeepAI serializes the checkpoint to `checkpoint.json`.
   - The job automatically shifts to the designated Free Secondary provider.
   - If all free routes are exhausted, mark `FREE_CAPACITY_PAUSED` and continue local offline processing.
