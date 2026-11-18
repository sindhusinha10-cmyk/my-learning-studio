# Antigravity Chief AVD Operational Master Handbook & Factory Knowledge Base
Date: 2026-11-18 (IST)
Author: Chief Orchestrator (Antigravity)
Audience: Antigravity Chief AVD, DeepAI AVD, Sub-Architects, and Collaborator Nodes
Canonical Branch: `arena/deepai-master-factory`
Remote Repository: `https://github.com/sindhusinha10-cmyk/mp.git`

---

## 1. Executive Assessment: What DeepAI Created (And Why It Is High Quality)

DeepAI did an exceptional job building the foundation across three critical areas:

1. **Rigorous Structural Engineering (1858 Crown Rule Closed at r4):**
   - Produced `work/topics/history-1858/content/draft-r4.html` (937 lines, zero external JS, responsive SVG + accessible text twin, zero em/en dashes).
   - Produced `work/topics/history-1858/content/draft-r4-claims.yaml` linking 18 granular claims.
   - Preserved byte-for-byte SHA-256 integrity:
     - `draft-r4.html`: `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b`
     - `draft-r4-claims.yaml`: `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b`
2. **Defect Discovery via Adversarial QA Runs:**
   - Ran automated test fixtures and caught defect **QA-D1** (weak review target matching where broad text substring silenced a NO_REVIEW finding).
   - Replaced speculative numbers with reproducible model QA run logs (`work/factory/subarchitect-coverage/qa-runs/`).
3. **Decoupled Architecture & Coordination Protocol:**
   - Implemented `work/factory/coordination/` protocol establishing clean mailbox communication between nodes, eliminating git merge lockups.

---

## 2. The Multi-Node Workspace & Branch Topology

| Node / Role | Physical Folder | Primary Task |
|---|---|---|
| **Chief Orchestrator (Antigravity)** | `F:\Code by Akshat\mppsc` | Overall repo management, Git synchronization hub, gate enforcement, master architecture |
| **Chief AVD (Strategic Co-Lead)** | Dedicated AVD / Terminal instance | Direct guidance to DeepAI AVD, prompt dispatch, free-model routing oversight |
| **DeepAI Master Factory / Sub-Architect** | `F:\Code by Akshat\mppsc deepai` | SpecKit formulation, drafting, SVG coding, QA fixture execution |
| **Researcher 2** | `F:\Code by Akshat\mppsc researcher2` | Primary sources, statutory evidence, CAD debate archives, 12 tasks (R2-01 to R2-12) |

---

## 3. Verified Free Multi-Model Roster (Zero Paid Spillover)

All nodes must strictly use these tested, verified zero-cost endpoints:

### A. ChinaAPI (Verified 100% Active)
- **Base URL:** `https://api.chinaapi.ai/v1`
- **Key Location:** Stored in `F:\Code by Akshat\pat\chinaapi ai.txt`
- **Verified Models:**
  - `agnes-3.0-flash` (Top-tier for coding, SVG layout, strict HTML structure)
  - `qwen3.8-flash` (Top-tier reasoning, deep Indian history/polity synthesis)
  - `qwen3.5-ocr` (Dedicated OCR engine for scanned Hindi/English PDFs)
  - `step-3.5-flash` (Fast fallback runner)

### B. OpenRouter Free Tier (Verified 100% Active)
- **Base URL:** `https://openrouter.ai/api/v1/chat/completions`
- **Key Location:** Stored in `F:\Code by Akshat\pat\openrouter saradha.txt`
- **Verified Free Models (`:free`):**
  - `baidu/ernie-5.5-flash-preview:free` (1.02M context, 200+ tok/s)
  - `cohere/north-mini-code:free` (256K context, clean code & JSON generation)
  - `nvidia/nemotron-3-ultra-550b-a55b:free` (550B MoE giant model for deep peer review)
  - `google/gemma-4-31b-it:free` (Reasoning & instruction following)
  - `recraft/recraft-v4.1-flash-v2:free` (Free concept image generation)

### C. Cloudflare Workers AI (Verified 100% Active)
- **Account ID:** `81de89cbb4f1d8a371a22b266797c5ff`
- **Key Location:** Stored in `F:\Code by Akshat\pat\cloudfare api.txt`
- **OpenAI-Compatible Route:** `https://api.cloudflare.com/client/v4/accounts/81de89cbb4f1d8a371a22b266797c5ff/ai/v1/chat/completions`
- **Direct REST Route:** `https://api.cloudflare.com/client/v4/accounts/81de89cbb4f1d8a371a22b266797c5ff/ai/run/{model}`
- **Working Models:**
  - `@cf/meta/llama-3.3-70b-instruct-fp8-fast` (Fast 70B drafting)
  - `@cf/qwen/qwen2.5-coder-32b-instruct` (Code, SVG syntax verification)
  - `@cf/meta/llama-3.2-3b-instruct` (Sub-second classification/linter)
  - `@cf/baai/bge-m3` (Top-ranked embeddings for textbook vector search)

> [!CAUTION]
> **Provider Restrictions:**
> 1. **Do NOT use NVIDIA NIM:** Keep off to preserve rate limits and avoid burning credits.
> 2. **Gemini Image 0/0 Quota:** Strict NO-RETRY condition. Do not attempt Gemini image generation.

---

## 4. Non-Negotiable Engineering Rules & Invariants

1. **Zero-Dash Invariant:**
   - Strictly 0 em-dashes (`\u2014`) and 0 en-dashes (`\u2013`) in all copy, markdown, and HTML. Run `python tools/nodash.py`.
2. **Zero Fake Math:**
   - Real book physical page numbers only. Never generate calculated page numbers (`15 + ch * 15`).
3. **No Monolithic Paragraph Walls:**
   - Teach in pedagogical beats: Trigger -> Mechanism -> Outcome -> Exam Trap.
4. **Accessible Visual First:**
   - Every complex institutional mechanism must have a standalone responsive SVG and an accessible hidden/screen-reader text twin (`.sr-only` or visible text twin).
5. **Quick Revision Section:**
   - Every finished topic must conclude with a dedicated 2 to 3-page Quick Revision companion (statutory anchor table, landmark cases, rapid-recall memory steppers).

---

## 5. Roadmap: What Chief AVD & DeepAI AVD Must Do Next

```
[Phase 1: Factory Commit] ──> [Phase 2: Sprint 2 Article 136] ──> [Phase 3: Quick Revision Companion] ──> [Phase 4: Webapp Studio Integration]
  (Safely commit DeepAI)        (SLP SpecKit & Two-Gate SVG)         (2-3 Page Master Fact Summary)          (Subject/Chapter Inspector UI)
```

### Next Immediate Action Items:
1. **Commit DeepAI Deliverables:**
   - Run safe commit inside `F:\Code by Akshat\mppsc deepai` staging `work/factory/` and `work/topics/history-1858/visuals/`.
2. **Launch Sprint 2: Polity Article 136 (Special Leave Petitions):**
   - Ground against `polity/resource/OFFICIAL-BARE-TEXT-ARTICLE-136.md`.
   - Build two-gate SVG decision tree (Gate 1: Discretionary Leave vs Gate 2: Appellate Hearing).
   - Document Article 136(2) Armed Forces exclusion factually without speculative claims.
3. **Attach End-of-Chapter Quick Revision Section:**
   - 2-3 page rapid recall module for 1858 and Article 136.
4. **Monitor Researcher 2 Queue:**
   - Support Researcher 2 on primary source gathering for tasks `R2-01` through `R2-12`.
