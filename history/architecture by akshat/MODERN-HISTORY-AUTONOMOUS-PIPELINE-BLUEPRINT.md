# Modern History Comprehensive Autonomous Book Factory Architecture
**Owner Blueprint & Cross-Fleet Execution Mandate**

## 1. High-Level Vision & Objectives
We are creating a high-grade, visual, engaging, reader-first textbook and live web experience for Modern History (MPPSC / UPSC). Rather than static plain markdown, we build modern semantic HTML/TSX interactive reader surfaces. The explanations will combine deep factual rigor with narrative storytelling (like a thriller movie: context, what happened, strategy, turning points, Bhagat Singh, Jallianwala Bagh, Gandhi, Nehru, Tilak, regional MP heroes) accompanied by rich SVG diagrams and generated/curated historical imagery.

---

## 2. Multi-Agent Pipeline Roles & Workflow

```
[ PDF Extraction & Fact Scraping ]
              |
              v
[ Topic / Subtopic Gap & Missing-Fact Research Agent (Subagents / Free APIs) ]
              |
              v
[ Explanation & Narrative Structuring (Facts + Thriller Storytelling) ]
              |
              v
[ Visual & Diagram Architect (SVGs + Detailed Image Omni-Prompts) ]
              |
              v
[ Independent Critic & Pedagogy Quality Gate (Reviewer Agent) ]
              |
              v
[ Assembly & User Suggestion / Approval UI (Webapp / FastAPI Backend) ]
              |
              v
[ Chief Autonomous Dispatcher -> Worker Assignment (DeepAI / Kilo / Cline) ]
```

### Detailed Agent Roles:

### A. Fact Scraping & Data Extraction Agent (Worker 1)
- Scrapes raw factual data, dates, events, entities, and primary source excerpts from approved curriculum PDFs.
- Organizes the extracted facts under specific topic and subtopic candidates across all 28 chapters.

### B. Gap Analysis & Deep Research Agent (Worker 2)
- Inspects the structured topics and identifies missing dimensions, regional MP perspectives, and unverified claims.
- Uses parallel subagents and free search/research APIs (such as Gemma/DeepSeek/Groq) to gather missing facts.
- Runs continuously without sitting idle until all 28 chapters have complete factual coverage.

### C. Narrative Explanation & Storytelling Architect (Worker 3)
- Synthesizes facts into compelling, reader-first prose.
- Incorporates cause, machinery, historical turning points, strategy shifts, and conclusions without forced boilerplate boxes.
- Bridges dry historical facts into vivid educational narratives.

### D. Visual, SVG & Image Prompt Planner (Kilo / Worker 4)
- Designs clear semantic SVGs to explain complex movements, timelines, and structures.
- Formulates rich historical prompts for image generation (using available free API keys or detailed fallback prompts).
- Embeds prompt text, captions, and text-twins directly into the manuscript so the user can inspect, approve, or refine them.

### E. Independent Pedagogical Critic & Gate Reviewer (Researcher 2 / Worker 5)
- Evaluates the assembled draft against source truth, readability, zero-dash compliance, and accessibility.
- Checks whether data vs. visual ratio is balanced.
- Flags gaps, unsupported claims, and structural regressions.

### F. Interactive Factory Studio & UI Console (FastAPI / Next.js Webapp)
- Live visual overview of all 28 chapters and the 21 pipeline phases (P0 to P16).
- Allows the user to inspect any section, click "Enhance with AI", suggest adjustments via feedback textboxes, and click "Approve".
- When an adjustment is submitted, the note is automatically dispatched to Chief, who delegates the work to an available free DeepAI or Kilo worker.

---

## 3. Autonomous Windows Session Supervisor Integration
- Windows desktop workers (DeepAI Code, Kilo, Cline, Antigravity) are orchestrated via `tools/chat_message.py` and `tools/session_supervisor_daemon.py`.
- Automated dispatch can deliver prompts, wake idle workers, check inbox queues, and assign next tasks without manual intervention or wasted tokens.

---

## 4. Preservation & Compliance Mandates
- **Strict Zero-Dash Invariant:** Zero U+2014 and zero U+2013 across all authored content.
- **Strict Evidence Standards:** Factual claims backed by primary/standard sources; contested claims hedged.
- **Non-Bypassable Review:** Autonomous generation is paired with independent peer verification before release.
