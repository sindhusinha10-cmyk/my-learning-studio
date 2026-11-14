# StudyForge AI Coworker System: Model Selection & Parameter Optimization Guide

**Milestone:** Enterprise AI Coworker Architecture & Runtime Configuration  
**Status:** Certified Operating Specification  
**Standard:** Strict Zero-Dash Invariant (`python tools/nodash.py` verified)  
**Applicability:** In-Studio AI Assistant, Multi-Agent Arena Pipelines, Automated RAG Services  

---

## 1. Executive Summary & Routing Philosophy

In complex pedagogical publishing (UPSC/MPPSC textbooks and interactive vector graphics), no single AI model excels at every task. Deploying a single model across research, code generation, fact-checking, and creative storytelling leads to either high latency, massive hallucination, syntax errors, or degraded prose.

The StudyForge AI Coworker System employs **Task-Specific Model Routing**: dynamically pairing each distinct workflow station with the ideal foundational LLM and tuned inference parameters.

```
[Raw Sources / PDF Dossiers]
           │
           ▼
[Station 1: Fact Extraction & Audit]  ──> DeepSeek-R1 / Claude 3.7 Sonnet (Temp: 0.0 - 0.1)
           │
           ▼
[Station 2: Pedagogical Blueprints]   ──> Gemini 2.5 Pro / Claude 3.7 Sonnet (Temp: 0.3)
           │
           ▼
[Station 3: Live Vector SVG Code]     ──> Claude 3.7 Sonnet / Qwen 2.5 Coder 32B (Temp: 0.15)
           │
           ▼
[Station 4: 16:9 Historical Art]      ──> Imagen 4.0 / Midjourney v6 (Aspect: 16:9, Zero Text)
           │
           ▼
[Station 5: Studio Live Coworker]     ──> Gemini 2.5 Flash / Gemini 3 Flash (Temp: 0.2, Fast)
```

---

## 2. Model Selection Matrix by Task & Role

| Workflow Role | Primary Recommended Model | Secondary / Fallback Model | Why This Model Excels | Key Vulnerability to Guard Against |
|---|---|---|---|---|
| **Auditor 1 / Forensic Fact Verifier** | **DeepSeek-R1** (Reasoning) | **Gemini 2.5 Pro** | Peerless at multi-step deductive cross-examination; catches dates, article misquotes, and false assertions without confirmation bias. | Over-verbosity; needs strict token bounds. |
| **Researcher (Deep Constitutional & MP State)** | **Claude 3.7 Sonnet** | **Gemini 2.5 Pro** | Superior academic nuance; understands legal terminology (CAD volumes, Austin, D.D. Basu); zero-dash adherence. | Web browsing cut-offs; supply local PDF text excerpts. |
| **Blueprint & Pedagogical Architect** | **Claude 3.7 Sonnet** | **Gemini 2.5 Pro** | Outstanding structural decomposition; creates balanced 4-pillar scaffolding and logical subtopic taxonomies without formulaic repetition. | May truncate long outputs unless prompted for full completeness. |
| **Technical Visual Artist (Live Vector SVG)** | **Claude 3.7 Sonnet** | **Qwen 2.5 Coder 32B** | Outstanding spatial reasoning; calculates exact viewBox coordinates, path arcs, and typography alignments without overlapping cards. | Tendency to add CSS animations unless asked for clean, static inline vector SVG. |
| **Historical Scene Illustrator (Raster Art)** | **Imagen 4.0 (Generate-001)** | **Midjourney v6** | Flawless vintage 16:9 fine-art steel engraving aesthetics; excellent rendering of period garments and architectural depth. | Hallucinated letters/text; strictly enforce "zero typography" negative prompts. |
| **Production HTML & CSS Assembler** | **Claude 3.7 Sonnet** | **Gemini 2.5 Flash** | Strict adherence to semantic HTML5, accessible ARIA attributes, print CSS media queries, and strict zero-dash rules. | Accidental introduction of external JS/Canvas scripts. |
| **Studio Live AI Coworker (Floating Chat)** | **Gemini 2.5 Flash** | **Gemini 3 Flash Preview** | Ultra-low latency (sub-second responses); context-aware over large document tokens; smooth interactive UX in browser UI. | Hallucination under loose prompts; anchor with active screen context. |

---

## 3. Exact Parameter Configurations by Task

### A. Forensic Auditing & Fact Verification (Auditor 1)
- **Goal:** Zero hallucination, strict adherence to sources, ruthless detection of inaccuracies.
- **Parameters:**
  ```json
  {
    "model": "deepseek-r1" or "gemini-2.5-pro",
    "temperature": 0.05,
    "top_p": 0.85,
    "top_k": 30,
    "maxOutputTokens": 8192,
    "responseMimeType": "text/markdown",
    "frequency_penalty": 0.0,
    "presence_penalty": 0.0
  }
  ```
- **Why these parameters:** Near-zero temperature forces greedy/deterministic decoding, eliminating speculative inventions and ensuring every statutory claim is strictly verified against the text.

---

### B. Technical Visual Artist: Live Vector SVG Generation
- **Goal:** Syntactically perfect SVG code, crisp coordinate math, responsive viewBox, zero overlapping text, accessible `<text>` elements.
- **Parameters:**
  ```json
  {
    "model": "claude-3-7-sonnet" or "gemini-2.5-pro",
    "temperature": 0.15,
    "top_p": 0.90,
    "top_k": 40,
    "maxOutputTokens": 8192,
    "responseMimeType": "text/plain",
    "frequency_penalty": 0.1,
    "presence_penalty": 0.0
  }
  ```
- **Why these parameters:** Code generation requires tight predictability (low temperature) so XML tags close properly and coordinate math stays aligned, with a slight degree of freedom (0.15) to allow creative layout design.

---

### C. Master Pedagogical Blueprinting & Storytelling
- **Goal:** Engaging narrative tension (*Why It Happened* and *How It Happened*), elegant academic prose, unconstrained creative metaphors (Roman Keystone Arch, Optical Prism).
- **Parameters:**
  ```json
  {
    "model": "claude-3-7-sonnet" or "gemini-2.5-pro",
    "temperature": 0.40,
    "top_p": 0.95,
    "top_k": 64,
    "maxOutputTokens": 12288,
    "responseMimeType": "text/markdown",
    "frequency_penalty": 0.15,
    "presence_penalty": 0.10
  }
  ```
- **Why these parameters:** Moderate temperature (0.40) and high top_p (0.95) allow the model to explore vivid metaphors, deep historical storytelling, and varied sentence structures without drifting away from legal facts.

---

### D. Historical Scene Plate Generation (Raster Underlays)
- **Goal:** Period-accurate visual underlays for composite SVG plates with vintage steel engraving aesthetic.
- **Parameters:**
  ```json
  {
    "model": "imagen-4.0-generate-001",
    "parameters": {
      "sampleCount": 1,
      "aspectRatio": "16:9",
      "negativePrompt": "text, words, typography, letters, watermarks, modern clothing, bright neon colors, photographic realism, anime, cartoon, 3d render"
    }
  }
  ```
- **Prompt Mandate:** "Vintage 19th century political cartoon steel engraving, fine etched linework, cross-hatching, monochrome sepia wash, period-accurate garments, zero typography".

---

### E. In-Studio Live AI Coworker (Floating Assistant UI)
- **Goal:** Instant interactive guidance, screen-aware assistance, fast split-and-merge suggestions, quick command execution.
- **Parameters:**
  ```json
  {
    "model": "gemini-2.5-flash",
    "temperature": 0.20,
    "top_p": 0.90,
    "top_k": 40,
    "maxOutputTokens": 4096,
    "responseMimeType": "text/plain",
    "system_instruction": "You are the StudyForge AI Coworker. Give crisp, direct, highly actionable advice anchored to the user's active screen and document state. Never output em-dashes or en-dashes."
  }
  ```
- **Why these parameters:** Fast time-to-first-token (under 400ms), low memory footprint, responsive user experience.

---

## 4. Provider-by-Provider Capability Comparison

### 1. Anthropic (Claude 3.7 Sonnet & 3.5 Sonnet)
- **Best For:** Master architectural blueprints, nuanced constitutional storytelling, clean SVG generation, zero-dash punctuation compliance.
- **Strengths:** Follows negative instructions with extreme fidelity (never uses em-dashes when forbidden); writes publishable academic prose; generates bug-free vector code.
- **Optimal Settings:** Temperature 0.2 to 0.4; Max tokens 8k to 16k.

### 2. Google (Gemini 2.5 Pro & 2.5 Flash)
- **Best For:** Massive document context ingestion (up to 2 million tokens); scanning whole CAD volumes and entire textbook chapters in one pass; high-speed interactive UI coworker.
- **Strengths:** Ingests entire books without retrieval fragmentation; Flash provides lightning-fast UI responses.
- **Optimal Settings:** Temperature 0.1 (Extraction) to 0.3 (Blueprints); Top-p 0.95.

### 3. DeepSeek (DeepSeek-R1 & DeepSeek-V3)
- **Best For:** Rigorous adversarial auditing, fact-checking, mathematical formulas, economic curves, chain-of-thought verification.
- **Strengths:** Relentless logical decomposition; exposes hidden assumptions, inconsistencies, and date errors.
- **Optimal Settings:** Temperature 0.0 to 0.2 (strict reasoning); Top-p 0.85.

### 4. Qwen (Qwen 2.5 Coder 32B / 72B)
- **Best For:** Local offline vector graphics generation, SVG coordinate math, automated test scripts.
- **Strengths:** Excellent code completion and SVG tag hierarchy; runs efficiently on local hardware or cheap cloud inference.
- **Optimal Settings:** Temperature 0.1; Top-p 0.9.

---

## 5. Implementation in StudyForge Studio UI

In `tools/studyforge.html`, the AI Coworker automatically adapts its backend engine and parameters according to the active workflow screen:

1. **Screen 1 & 2 (Document Ingestion & Extraction):**
   - Routes to: `gemini-2.5-flash` or `gemini-2.5-pro` with `temperature: 0.1` and `responseMimeType: "application/json"` for structured taxonomy extraction.
2. **Screen 3 & 4 (Topic Discovery & Atom Splitting):**
   - Routes to: `gemini-2.5-pro` with `temperature: 0.25` for coherent topic clustering.
3. **Screen 5 (Master Blueprinting & Visual Planning):**
   - Routes to: `claude-3-7-sonnet` (via API bridge) or `gemini-2.5-pro` with `temperature: 0.35` for rich narrative storytelling and SVG coordinate architecture.
4. **Screen 6 (Production Generation & SVG Build):**
   - Routes to: `claude-3-7-sonnet` or `gemini-2.5-flash` with `temperature: 0.15` for clean, valid static vector code.
5. **Screen 7 (Audit & Quality Gate Verification):**
   - Routes to: `deepseek-r1` or `gemini-2.5-pro` with `temperature: 0.05` for ruthless zero-dash and fact-checking audits.
