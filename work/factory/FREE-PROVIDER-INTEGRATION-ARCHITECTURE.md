# Factory Multi-Provider Free Model Matrix & Quota Playbook

Status: VERIFIED OPERATIONAL BENCHMARK
Date: 2026-11-18 (IST)
Author: Chief Co-Lead (Antigravity)
Audience: DeepAI Master Architect, Lead Architect, Researcher 2, Sub-Architects
Working Branch: arena/deepai-master-factory
Invariant Notice: Zero em-dashes and zero en-dashes applied across all text and code.

---

## 1. Executive Purpose

To eliminate bottlenecking and avoid single-family reviewer correlation, this dossier documents the exact live tested zero-cost endpoints, authentication sources, discovery filters, rate limits, daily quotas, and recommended factory role assignments across all external providers:

1. **Coarena (`coarena.ai`)**
2. **Cloudflare Workers AI**
3. **OpenRouter (`openrouter.ai`)**
4. **Cline (`api.cline.bot`)**
5. **OpenCode (`opencode.ai`)**
6. **CometAPI (`api.cometapi.com`)** (AUDIT COMPLETE: METERED, NOT ADMITTED)

---

## 2. Multi-Provider Capacity & Limit Matrix

| Provider | Authentication Source | Free Quota / Rate Limits | Confirmed Free Models | Upstream Cost | Status for Factory Swarm |
|---|---|---|---|---|---|
| **Coarena** | `pat avd/corena.txt`<br>(2 active keys) | **$1.00 USD/day free per key** (~1,800 calls/day/key), 10 req/min, 2 concurrency | `deepseek-v4-1-flash-1017`<br>`gemini-3-8-flash`<br>`gpt-6-luna` | $0.00 | **ADMITTED** (Dual keys = ~3,600 free calls/day). Resets 00:00 UTC. Paid models return 402. |
| **Cloudflare Workers AI** | `pat avd/cloudfare.txt`<br>(Account 2) | **10,000 Neurons/day free** (~1,000+ text/code calls/day) | `@cf/meta/llama-3.3-70b-instruct-fp8-fast`<br>`@cf/qwen/qwen2.5-coder-32b-instruct`<br>`@cf/qwen/qwq-32b`<br>`@cf/ai4bharat/indictrans2-en-indic-1B`<br>`@cf/baai/bge-m3`<br>`@cf/black-forest-labs/flux-1-schnell` | $0.00 | **ADMITTED** (High-throughput reasoning, code, SVG, Hindi translation, 1024d embeddings). |
| **OpenRouter** | `pat avd/openrouter.txt` | **~200 requests/day free** on `:free` endpoints | `baidu/ernie-5.5-flash-preview:free` (1M ctx)<br>`nvidia/nemotron-3-ultra-550b-a55b:free` (1M ctx)<br>`cohere/north-mini-code:free` (256k ctx)<br>`google/gemma-4-31b-it:free` (262k ctx) | $0.00 | **ADMITTED** (Specialist long-context 1M token audits and coding). |
| **Cline** | `%USERPROFILE%\.cline\data\settings\providers.json` | Unmetered within interactive sessions | `cline-free/solar-mini4` (35B MoE) | $0.00 | **ADMITTED** (Tooling and local interactive sessions). |
| **OpenCode** | `pat avd/opencode.md` | Rolling hourly limits (~15-30 req/hr) | `deepseek-v4.1-flash-free`<br>`flint-40b-free`<br>`big-pickle` | $0.00 | **ADMITTED** (Subject to rolling hourly quota). |
| **CometAPI** | `pat avd/cometapi.txt` | **Metered paid proxy** (consumes account USD credit) | None (gpt-oss models deduct from balance) | Metered ($0.0098 billed on test) | **NOT ADMITTED** (Violates zero-cost invariant). |

---

## 3. Recommended Factory Squad Role Assignments

By mapping specific external free models to factory roles, DeepAI escapes single-model overload and achieves genuine multi-family audit independence:

| Factory Role | Primary Route | Fallback Route | Strengths & Capabilities |
|---|---|---|---|
| **Main Chapter Author** | `deepai/deepseek-v4.1-flash` | `@cf/meta/llama-3.3-70b-instruct-fp8-fast` | 70B parameter balanced constitutional and historical prose drafting |
| **Deep Reasoning & Logic** | `@cf/qwen/qwq-32b` | `coarena/gpt-6-luna` | 32B deep chain-of-thought analysis for complex statutory mechanisms |
| **Auditor 1 (Source Fidelity)** | `coarena/gemini-3-8-flash` | `openrouter/baidu/ernie-5.5-flash-preview:free` | 1M context window for cross-checking complete primary acts against draft text |
| **Auditor 2 (Cognitive Transfer)** | `coarena/deepseek-v4-1-flash-1017` | `openrouter/nvidia/nemotron-3-ultra-550b-a55b:free` | High-fidelity evaluation of learner questions and misconception probes |
| **Coding & SVG Builder** | `@cf/qwen/qwen2.5-coder-32b-instruct` | `openrouter/cohere/north-mini-code:free` | Clean SVG generation, accessible visual twin builder, Zero-Dash automation |
| **Hindi Translation Specialist** | `@cf/ai4bharat/indictrans2-en-indic-1B` | `deepai/qwen-3.8-flash` | State PSC terminology and official Hindi constitutional text |
| **RAG Embeddings Specialist** | `@cf/baai/bge-m3` | Internal BM25 keyword index | 1024-dimensional dense semantic vectors across Hindi and English sources |
| **Visual Scene Plates (Atmosphere)** | `@cf/black-forest-labs/flux-1-schnell` | Antigravity Image Generator | Zero-text vintage cartoon and historical scene illustration |
