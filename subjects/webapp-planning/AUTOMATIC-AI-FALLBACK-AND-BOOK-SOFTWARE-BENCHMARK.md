# Master Architecture: Automatic AI Model Fallback & Webapp Completion Plan

**Branch**: `arena/f3417d95-mp`  
**Author**: Chief Systems Architect & Orchestrator  
**Status**: Canonical Architecture Directive  
**Zero-Dash Status**: Certified (0 em-dashes, 0 en-dashes)

---

## 1. Automatic AI Model Fallback System (Zero-Downtime Pipeline)

When generating blueprints, conducting audits, or serving live LLM queries, agents must never fail due to a single provider's rate limit or timeout. The backend and Kilo Gateway must implement a transparent cascading fallback router:

```
[Primary Free Model] ──(Rate limit / Timeout)──> [Secondary Free Model] ──(Failure)──> [Tertiary Free Model]
 (Cloudflare LLaMA 3.3)                           (OpenRouter DeepSeek R1)              (Kilo Auto Gateway)
```

### Fallback Execution Circuit:
1. **Tier 1 (High Speed / General Drafting)**:
   - Provider: **Cloudflare Workers AI** (`@cf/meta/llama-3.3-70b-instruct-fp8-fast`)
   - Daily Quota: 10,000 Neurons/day free.
2. **Tier 2 (Deep Reasoning & Audit Verification)**:
   - Provider: **OpenRouter Free Tier** (`deepseek/deepseek-r1:free` or `meta-llama/llama-3.3-70b-instruct:free`).
   - Trigger: If Cloudflare returns HTTP 429 (rate limit) or timeouts > 15s.
3. **Tier 3 (Community Auto-Router Fallback)**:
   - Provider: **Kilo Gateway** (`kilo-auto/free` via `https://ai-gateway.kilo.ai/api/v1`).
   - Trigger: If OpenRouter free queue is congested.
4. **Context Preservation**:
   - The exact prompt payload, system instructions, and prior messages must be forwarded verbatim to the next model in the cascade without losing context.
   - The API payload must disclose: `model_used`, `fallback_chain_depth`, and `execution_latency_ms`.

---

## 2. Competitive Feature Benchmark: Top Book Creation & Publishing Engines

To ensure our webapp matches and exceeds premier book creation systems (such as GitBook, Leanpub, Scrivener, Vellum, and Pressbooks), the following core capabilities are designed into our platform:

| Core Publishing Dimension | Standard Software Benchmark | Our Sovereign Webapp Implementation |
| :--- | :--- | :--- |
| **Hierarchical Structure** | Multi-level outline (Parts, Chapters, Sections) | 4-Tier Blueprint: Curriculum -> Subject -> Blueprint Chapter -> Subtopic Atom. |
| **Visual Scaffolding** | Markdown images or static png attachments | Inline Interactive SVG Models: Flowcharts, radial maps, state tables, and visual twin text. |
| **Print & Digital Dualism** | Separate PDF and web builds | Single-source static HTML + `@media print` CSS engine with zero-runtime JS dependency for reader copy. |
| **Cognitive Diagnostics** | Basic text search | Phase-by-Phase IF-ELSE learning cards, concept crosswalks, and interactive active-recall cards. |
| **Zero-Dash Compliance** | Manual proofreading | Automated CI/CD AST scanner (`tools/nodash.py`) enforcing 0 em-dashes and 0 en-dashes. |

---

## 3. Work Allocation for Agents

1. **Researcher 1 (Master Plan & Design Solution)**:
   - Finalize the complete end-to-end webapp specification, multi-subject content routing, and fallback architecture.
   - Deliver `subjects/webapp-planning/WEBAPP-FINAL-ARCHITECTURE-AND-INTEGRATION-PLAN.md`.
2. **Kilo (API Keys & Fallback Engine Implementation)**:
   - Implement the multi-provider fallback router in the backend (`subjects/polity/app.py`) and UI client adapter (`webapp/src/lib/polityApi.ts`).
   - Use the environment keys stored in `pat/` (Cloudflare, OpenRouter, Kilo).
3. **Cline (GitHub & Benchmark Analysis)**:
   - Analyze open-source book generators on GitHub (e.g. mdBook, GitBook architecture, HonKit) and extract top UI features into `work/next-phase/cline/book-software-analysis.md`.
4. **Chief (Antigravity)**:
   - Audit all code, verify zero-dash compliance, resolve merge conflicts, and commit/push all deliverables.
