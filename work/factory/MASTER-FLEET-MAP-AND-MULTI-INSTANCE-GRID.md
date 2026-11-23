# Master Fleet Map & Multi-Instance Production Grid
Date: 2026-11-23T18:45:00Z (IST: 2026-11-24 00:15)
Author: Chief Orchestrator (Antigravity Legion)
Audience: Owner, Chief 1, Chief 2, DeepAI Instances, Kilo Instances, LM Arena Sessions
Canonical Branch: `arena/deepai-master-factory`
Invariants Enforced: Zero-Dash (`nodash.py`), Git Serial Coordination, 100% Free / Authorised API Keys

---

## 1. Executive Fleet Summary: The Real Hardware & Instance Matrix

This document maps our real hardware setup, active instances, and verified API capacity as stated by the Owner. We have an extensive multi-instance grid across two machines (Legion and AVD/Desktop), plus external LM Arena research sessions:

```
[ Antigravity Legion (Chief 1) ] <── Coordination Mail ──> [ Antigravity AVD (Chief 2) ]
                │                                                          │
   ┌────────────┴─────────────┐                              ┌─────────────┴─────────────┐
   ▼                          ▼                              ▼                           ▼
[ DeepAI Legion ]      [ LM Arena R1/R2 ]          [ DeepAI Mak AVD ]           [ DeepAI Aniket AVD ]
                                                             │
                                                             ▼
                                                    [ Kilo AVD / Kilo Code ]
```

---

## 2. Dedicated Instances & Assigned Operational Roles

### A. The Two Chief Orchestrators (Command & Integration)
1. **Antigravity Legion (Chief 1):**
   - **Environment:** Antigravity IDE / Terminal on Legion host (`F:\Code by Akshat\mppsc`).
   - **Role:** Central Git gatekeeper, repository restructuring lead, remote origin sync (`mp.git`), conflict arbiter.
   - **Primary Model:** Gemini 3.8 Flash (Medium effort) / Antigravity native reasoning.
2. **Antigravity AVD (Chief 2):**
   - **Environment:** Antigravity IDE / Terminal on AVD host.
   - **Role:** Co-Lead supervisor, direct bridge to DeepAI AVD instances, SpecKit review, task queue dispatcher.
   - **Primary Model:** Gemini 3.8 Flash / Antigravity native reasoning.

### B. The Three DeepAI Instances (Production, Drafting & SpecKits)
3. **DeepAI Legion:**
   - **Environment:** DeepAI Code on Legion (`F:\Code by Akshat\mppsc deepai`).
   - **Role:** Chapter drafting (e.g. H20 Non-Cooperation movement), scene prompt generation (20 prompts/batch for engravings), local test runner.
   - **Model Route:** DeepAI Free / ChinaAPI (`agnes-3.0-flash` for code/HTML, `qwen3.8-flash` for narrative).
4. **DeepAI Mak AVD:**
   - **Environment:** Primary isolated DeepAI instance on AVD machine (`C:\Users\AkshatSinha\Documents\avd\mppsc avd`).
   - **Role:** SpecKit BDD formulation, 4-beat pedagogical lesson design (Trigger -> Mechanism -> Outcome -> Exam Trap), SVG coordinate layout.
   - **Model Route:** DeepAI Free / OpenRouter free (`baidu/ernie-5.5-flash-preview:free`, `cohere/north-mini-code:free`).
5. **DeepAI Aniket AVD:**
   - **Environment:** Secondary isolated clone on AVD with dedicated roaming directory.
   - **Role:** Assembly engine, rapid recall Quick Revision companion generation (2 to 3 pages per chapter), statutory comparison tables.
   - **Model Route:** DeepAI Free / Cloudflare (`@cf/meta/llama-3.3-70b-instruct-fp8-fast`).

### C. The Kilo Instance & IDE (Technical & Accessibility Audit)
6. **Kilo AVD / Kilo Code IDE:**
   - **Environment:** Kilo Code / Kilo Desktop on AVD (`c:\Users\Aksha\.config\kilo\`).
   - **Role:** Technical invariant enforcement:
     - Zero-Dash scanner (`nodash.py`).
     - Zero runtime JavaScript validation.
     - Standalone SVG accessibility twin verification (`.sr-only` and visible text tables).
     - Responsive `@media print` layout validation.
   - **Model Route:** Kilo Gateway (`ai-gateway.kilo.ai/api/v1`) using confirmed free models (`cohere/north-mini-code:free`, `particle-ai/particle-1:free`, `kilo-auto/free`).

### D. The External LM Arena Sessions (Deep Research & Methodology)
7. **Researcher 1 (LM Arena Session):**
   - **Assigned Branch:** `origin/arena/457a4487-mp`.
   - **Role:** Methodology design, syllabus ToC mapping, MP tribal and regional subaltern revolt research.
8. **Researcher 2 (LM Arena Session):**
   - **Assigned Branch:** `origin/arena/0bc8aeb1-mp`.
   - **Role:** Sovereign legal research, bare acts, Constituent Assembly Debates, independent omission audits comparing Complete Data Backup with finished blueprints.

---

## 3. Verified API Key & Model Capacity Matrix (Zero Paid Spillover)

All instances use verified unmetered credentials stored safely in `F:\Code by Akshat\pat\`:

| Provider | Credential File | Live Endpoint | Best Models For Our Parallel Fleet | Assigned Instances |
|---|---|---|---|---|
| **ChinaAPI** | `pat/chinaapi ai.txt` | `https://api.chinaapi.ai/v1` | `agnes-3.0-flash` (Code/SVG/HTML)<br>`qwen3.8-flash` (Deep reasoning)<br>`qwen3.5-ocr` (Book scans) | DeepAI Legion, DeepAI Mak |
| **OpenRouter** | `pat/openrouter saradha.txt` | `https://openrouter.ai/api/v1` | `baidu/ernie-5.5-flash-preview:free` (1M context)<br>`cohere/north-mini-code:free` (256K code)<br>`nvidia/nemotron-3-ultra-550b-a55b:free` | DeepAI Aniket, Kilo AVD |
| **Cloudflare** | `pat/cloudfare api.txt` | `https://api.cloudflare.com/...` | `@cf/meta/llama-3.3-70b-instruct-fp8-fast`<br>`@cf/qwen/qwen2.5-coder-32b-instruct`<br>`@cf/baai/bge-m3` (embeddings) | Background jobs, Embedding search |
| **Gemini API** | Project environment | Native Generative API | Gemini 3.8 Flash, Gemini 2.5 Flash | Chief 1, Chief 2, Antigravity nodes |
| **Kilo Gateway** | `pat/kilo saradha.txt` | `https://ai-gateway.kilo.ai/api/v1` | `cohere/north-mini-code:free`<br>`particle-ai/particle-1:free` | Kilo Code IDE |

---

## 4. How the Fleet Executes the 6-Checkpoint Book Production Plan

```
[Checkpoint 1: Topic Coverage]
      Assignee: Researcher 1 (LM Arena) + Chief 1 (Antigravity Legion)
      Input: Official MPPSC / UPSC Syllabus
      Output: Master Chapter & Topic Ledger

[Checkpoint 2: Raw Extraction & "Our Data Backup"]
      Assignee: Researcher 2 (LM Arena) + DeepAI Legion (OCR via qwen3.5-ocr)
      Output: data/our-data/ + data/our-data-backup/

[Checkpoint 3: Gap Research & MP Context Integration]
      Assignee: Researcher 2 + DeepAI Aniket AVD
      Output: data/gap-findings.json (Bare acts, CAD, District Gazetteers)

[Checkpoint 4: Consolidated "Complete Data Backup"]
      Assignee: Chief 1 + Chief 2 (Dual Review)
      Output: data/complete-data/ + data/complete-data-backup/

[Checkpoint 5: Explain-Mode Blueprint & Standalone SVGs]
      Assignee: DeepAI Mak AVD (SpecKit) + DeepAI Legion (SVG Coding)
      Output: speckit/{subject}/{topic}/SPEC.md + visuals/{topic}.svg

[Checkpoint 6: Image Scene Prompts (20/batch) & High-Context Details]
      Assignee: DeepAI Aniket AVD
      Output: work/backlog/image-pool/*.json (Period-accurate engravings)

[Checkpoint 7: Omission Audit vs Complete Backup]
      Assignee: Researcher 2 (Adversarial Omission Review)
      Output: Omission Audit Report (Strict Pass/Fail Gate)

[Checkpoint 8: Assembly & Technical Close]
      Assignee: DeepAI Mak AVD (Static HTML + 2-3 Page Quick Revision)
      Reviewer: Kilo AVD / Auditor 3 (nodash.py, print CSS, 0 JS)
```

---

## 5. Serialized Coordination & Communication Rules

1. **No Shared-Memory Assumptions:** Never assume DeepAI Mak on AVD knows what DeepAI Legion on Legion just thought. Communication travels strictly via:
   - Git commits on `arena/deepai-master-factory`.
   - Structured JSON coordination records via `tools/coordination/coordination.py`.
   - Mailbox markdown files in `work/factory/coordination/to-*/`.
2. **Conflict of Interest Gate:** An instance that authors a draft (e.g. DeepAI Mak) CANNOT sign off as Auditor 1 or Auditor 2. Independent peer review is always performed by a distinct node (e.g. Researcher 2 or Kilo AVD).
3. **Zero-Dash Invariant:** Any text, markdown, HTML, or SVG authored by ANY instance must contain zero em-dashes and zero en-dashes (`python tools/nodash.py`).
