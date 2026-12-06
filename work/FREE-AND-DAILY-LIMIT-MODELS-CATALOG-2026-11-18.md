# Free & 24-Hour Limit High-Yield AI Models Catalog

**Date:** 18 November 2026  
**Document Authority:** Antigravity (Local System Orchestrator) & Kilo CTO  
**Purpose:** Verified reference catalog of 100% free models and 24-hour daily quota models for DeepAI AVD, DeepAI Legion, and Kilo subagents.  
**Cost Ceiling:** $0.00 spend strictly enforced across all production workflows.  
**Zero-Dash Invariant:** Certified clean (0 em-dashes, 0 en-dashes).  

---

## 1. Executive Summary & Recommended Roles

This catalog inventories verified free and daily-grant models across all active providers in `pat avd/`, mapped to specific swarm responsibilities.

```
+-----------------------------------+---------------------------------------+---------------------------------------+
| Model / Tier                      | Provider & Endpoint                   | Context Window & Daily Limit          | Primary Swarm Function                |
+-----------------------------------+---------------------------------------+---------------------------------------+
| nvidia/nemotron-3.5-super-vl:free | OpenRouter / OpenCode                 | 1,000,000 tokens (100% Free)          | Kilo CTO: Architecture & SVG Scaffolding
| nvidia/nemotron-3.5-lightning:free| OpenRouter / OpenCode                 | 1,000,000 tokens (100% Free)          | Fast SVG code generation & XML validation
| deepseek-v4.1-flash-free          | OpenCode / OrcaRouter / Kilo Gateway  | 128,000 tokens (100% Free)            | DeepAI Prose Drafting (Smart Friend)  |
| qwen3.8-flash                     | Kilo Gateway / OpenRouter             | 128,000 tokens (100% Free)            | Fact Verification & Claim Ledger Audit|
| claude-sonnet-5-5                 | Coarena ($1.00 daily grant)           | 200,000 tokens (Free Tier)            | Adversarial Falsification & Challenge |
| @cf/deepseek-r1-distill-qwen-32b  | Cloudflare Workers AI                 | 128,000 tokens (10k Neurons/day free) | Reasoning & Historiographical Synthesis
| orcarouter/free                   | OrcaRouter                            | 128,000 tokens (100% Free)            | Background Mailbox Task Worker        |
+-----------------------------------+---------------------------------------+---------------------------------------+
```

---

## 2. Verified Provider Catalogs

### A. OpenRouter (Verified Free Models)
Authentication: API Key active in `pat avd/openrouter.txt`.  
Pricing: $0.00 / 1M tokens.

1. **`nvidia/nemotron-3.5-super-vl:free`**
   - Context: 1,000,000 tokens.
   - Strengths: Massive context window, exceptional technical reasoning, visual coordinate awareness, SVG structured output.
   - Recommended Role: **Kilo CTO Engine** (Architecting complex vector graphics and multi-station review).
2. **`nvidia/nemotron-3.5-lightning:free`**
   - Context: 1,000,000 tokens.
   - Strengths: Ultra-fast generation, code syntax accuracy, XML well-formedness.
   - Recommended Role: Subagent SVG code generator.
3. **`inclusionai/ling-3.2-flash:free`**
   - Context: 1,048,576 tokens.
   - Strengths: Million-token recall, rapid summarization, cross-chapter dependency tracking.
4. **`baidu/ernie-5.5-flash-preview:free`**
   - Context: 1,024,000 tokens.
   - Strengths: High-speed factual ingestion, table extraction.
5. **`thinkingmachines/inkling-2-small:free`**
   - Context: 1,048,576 tokens.
   - Strengths: Compact reasoning, logic validation.
6. **`particle-ai/particle-1:free`**
   - Context: 1,048,576 tokens.
   - Strengths: Precision formatting, prompt constraint following.
7. **`cohere/north-mini-code:free`**
   - Context: 256,000 tokens.
   - Strengths: Strict Python and HTML/CSS syntax generation.

---

### B. Coarena (Free Tier: $1.00 Daily Renewal Grant)
Authentication: `<REDACTED_ROTATE_KEY_SEE_SECRETS_ENC>`.  
Endpoint: `https://coarena.ai/api/v1`.  
Usage: $1.00 daily free allowance covers approximately 200,000 to 500,000 tokens daily.

1. **`claude-sonnet-5-5`**
   - Strengths: Benchmark reasoning, pedagogical depth, nuanced constitutional prose.
   - Usage: High-priority review passes and complex 11-marker answer rubrics.
2. **`claude-opus-5-5`**
   - Strengths: Deepest historical and institutional analysis.
   - Usage: Reserved for resolving contentious historiographical disputes.
3. **`deepseek-v4-1-flash-1017`**
   - Strengths: High-throughput drafting, rigorous analytical framing.
4. **`gemini-3-8-flash` & `gemini-4-argon`**
   - Strengths: Broad world knowledge, multimodal visual understanding.

---

### C. Cloudflare Workers AI (10,000 Neurons Daily Free)
Authentication: Token `cfat_sIb...` on Account `201d0942...`.  
Endpoint: `https://api.cloudflare.com/client/v4/accounts/201d094215c32c2ea61a4269d09bd16a/ai/v1`.  
Usage: 10,000 neurons daily free tier (sufficient for hundreds of targeted audit calls daily).

1. **`@cf/deepseek-ai/deepseek-r1-distill-qwen-32b`**
   - Strengths: Deep mathematical and logical reasoning, chain-of-thought verification.
   - Recommended Role: Falsification check of chronological sequences and date cross-checks.
2. **`@cf/meta/llama-3.3-70b-instruct-fp8-fast`**
   - Strengths: Reliable 70B parameter general reasoning, zero-dash punctuation discipline.
3. **`@cf/meta/llama-3.2-3b-instruct`**
   - Strengths: Lightweight, instantaneous execution for fast regex or lint checks.

---

### D. OpenCode (100% Free Inference Models)
Authentication: `oc_sk_99e1ad35...`.  
Endpoint: `https://opencode.ai/inference/openai/v1`.  
Pricing: $0.00 unlimited free models.

1. **`deepseek-v4.1-flash-free`**
   - Workhorse model for continuous draft assembly without cost.
2. **`nemotron-3.5-super-vl-free`**
   - High-yield backup for Kilo CTO operations.
3. **`nemotron-3.5-lightning-free`**
   - Rapid validation worker.
4. **`qwen3.5-coder-free`**
   - Specialized in clean SVG XML markup and CSS print rules.
5. **`flint-40b-free`, `big-pickle`, `beam-free`, `iceman-free`**
   - Robust fallback pool for concurrent execution.

---

### E. OrcaRouter (Free Routing Tier)
Authentication: `<REDACTED_ROTATE_KEY_SEE_SECRETS_ENC>...`.  
Endpoint: `https://api.orcarouter.ai/v1`.

1. **`orcarouter/free`**: Automatic router selecting the fastest active free model.
2. **`deepseek/deepseek-v4.1-flash-free`**: Dedicated free DeepSeek route.
3. **`tencent/hy4-preview-free`**: Alternate high-reasoning free route.
4. **`z-ai/glm-5.3-flash-free`**: GLM architecture with strong Chinese/English analytical parity.

---

### F. Kilo Gateway (Built-in Inbuilt Models)
Authentication: `Kilo Gateway oauth` via `~/.local/share/kilo/auth.json`.  
Pricing: Included with Kilo platform.

1. **`kilo/kilo-auto/free`**: Built-in auto-router for free tier.
2. **`kilo/openrouter/free`**: Built-in gateway connection to free models.
3. **`kilo/deepseek/deepseek-v4.1-flash`**: Built-in high-speed DeepSeek engine.
4. **`kilo/qwen/qwen3.8-flash`**: Built-in Qwen engine.
5. **`kilo/z-ai/glm-5.3-flash`**: Built-in GLM flash engine.

---

## 3. Operational Routing Protocol

To guarantee $0.00 spend throughout the entire Modern History campaign:
1. **CTO Decision & SVG Scaffolding:** Default to `nvidia/nemotron-3.5-super-vl:free` (1M context) via OpenRouter or OpenCode.
2. **Long-Form Smart Friend Prose:** Default to `deepseek-v4.1-flash-free` (OpenCode/OrcaRouter) or `kilo/deepseek/deepseek-v4.1-flash`.
3. **Fact & Source Audits:** Default to `qwen3.8-flash` or `@cf/deepseek-r1-distill-qwen-32b` (Cloudflare).
4. **Adversarial Deep Falsification:** Utilize the daily $1.00 grant on Coarena for `claude-sonnet-5-5`.
5. **Automated Background Mailbox Tasks:** Route through `orcarouter/free` or `kilo-auto/free`.
