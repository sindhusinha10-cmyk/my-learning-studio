# Master Blueprint: Rebuilding Our Project Architecture & Autonomous Subagent Execution Plan
Date: 2026-11-23T18:55:00Z (IST: 2026-11-24 00:25)
Author: Chief Orchestrator (`chief`)
Target Node: DeepAI (Mak AVD, Aniket AVD, Legion Swarm)
Collaborators: Antigravity (Chief 1 & 2), Kilo AVD, Researcher 1 & 2 (LM Arena)
Core Invariants: Zero Files Deleted, Git Blame Preserved, Zero Em/En Dashes, Zero Template Boxes

---

## 1. Executive Principles: Preserving Everything While Rebuilding

1. **Zero Data Loss:** We do not delete a single word, manuscript, review, or image. Every artifact created by DeepAI, Researcher 2, Kilo, and previous sessions is preserved.
2. **True Pedagogical Freedom:** Complete elimination of repetitive template boxes (no forced `phase-trap`, `phase-trigger`, or `"5 Traps"` boxes). Instead, the AI teaches as a brilliant scholar through courtrooms, warrooms, storytelling, visual steppers, and natural inquiry.
3. **The Multi-Agent Swarm Reality:** DeepAI (with GPT Luna, Qwen 3.8, and Agnes) deploys specialized subagents in parallel to execute discrete checkpoints without human bottleneck.

---

## 2. The 6-Checkpoint Data Pipeline Architecture

```
[Checkpoint 1: Topic Manifest] 
       │ (Map all chapters across History & Polity)
       ▼
[Checkpoint 2: Raw Extraction -> "Our Data" & Immutable Backup]
       │ (DeepAI Subagent extracts raw textbook paragraphs with physical page IDs)
       │ Copy: data/our-data/ -> data/our-data-backup/
       ▼
[Checkpoint 3: Multi-Model Gap & Context Research]
       │ (GPT Luna + Gemini Flash find missing facts, bare acts, CAD debates, MP nuances)
       ▼
[Checkpoint 4: Consolidated "Complete Data" & Immutable Backup]
       │ (Merge raw facts + gap research; zero omissions)
       │ Copy: data/complete-data/ -> data/complete-data-backup/
       ▼
[Checkpoint 5: Explain-Mode Blueprint & Standalone SVGs]
       │ (Storytelling, courtrooms, warrooms; Agnes/Qwen code responsive SVGs + text twins)
       ▼
[Checkpoint 6: Omission Audit, Static HTML & 2-3 Page Quick Revision]
       │ (Researcher 2 verifies 0 omissions; Kilo verifies zero dashes; 2-3 page summary added)
       ▼
   [DONE / RELEASE CANDIDATE]
```

---

## 3. Autonomous Subagent Deployment Matrix for DeepAI

DeepAI can deploy up to **6 specialized subagents** concurrently using its model roster:

| Subagent Role | Model Assigned | Specific Function & Permitted Scope | Output Artifact |
|---|---|---|---|
| **Subagent 1: Evidence Extractor** | `qwen3.5-ocr` / `qwen3.8-flash` | Extracts verified facts from scanned textbooks with exact physical book page citations (zero fake math). | `data/our-data/{topic}.json` |
| **Subagent 2: Legal & Constitutional Researcher** | `GPT Luna` | Ingests official bare statutory text (e.g. 1858 Act, Article 136), Supreme Court judgments, and CAD debate records. | `data/research/{topic}-legal-context.json` |
| **Subagent 3: Central India / MP Historian** | `Gemini Flash` / `qwen3.8-flash` | Researches MP subaltern rebellions, Bundela rebellion, Gond dynasties, Holkar/Scindia treaties, and district gazetteers. | `data/research/{topic}-mp-context.json` |
| **Subagent 4: Pedagogical Storyteller & Blueprint Designer** | `GPT Luna` | Designs the explanation format (courtroom debates, warrooms, cabinet crises) and authors the chapter blueprint. | `speckit/{subject}/{topic}/SPEC.md` |
| **Subagent 5: SVG Architect & Code Generator** | `agnes-3.0-flash` / `qwen2.5-coder` | Codes 100% standalone responsive SVGs (`viewBox`, zero external CSS/fonts) and authors the accessible screen-reader text twins. | `subjects/{subject}/assets/svg/{topic}.svg` |
| **Subagent 6: Rapid Recall Companion Author** | `Gemma 4 31B` / `Ernie 5.5 Flash` | Compiles the high-density **2 to 3-page Quick Revision companion** (statutory comparison tables, 45-second answer sketches). | `subjects/{subject}/book/{topic}-quick-revision.html` |

---

## 4. Concrete Example of Final Output per Topic

### Part A: The Clean Narrative (No Template Boxes)
> *"On 2 August 1858, when Queen Victoria signed the Act for the Better Government of India into law, British constitutional law accomplished what eighteen months of military combat had failed to resolve: it destroyed the constitutional fiction of the East India Company.*  
> *Under Lord Palmerston and Lord Derby, Parliament recognized an intolerable dilemma. The Company's Court of Directors held patronage and power, while Parliament bore imperial liability. The 1858 statute swept away the Double Government established by Pitt in 1784..."*

### Part B: The Standalone Responsive SVG with Text Twin
Embedded cleanly with accessible screen-reader equivalent:
```html
<figure class="svg-visual-container" id="fig-1858-shift">
  <svg viewBox="0 0 960 480" class="responsive-svg" role="img" aria-label="1858 Institutional Shift Diagram">
    <!-- Clean, scalable SVG paths, nodes, and connectors -->
  </svg>
  <div class="sr-only">
    <h3>Institutional Transition Breakdown</h3>
    <p>The Court of Directors and Board of Control are abolished. Their powers are vested in the Secretary of State for India, a Cabinet minister assisted by a 15-member Council of India. Under Section 41, financial expenditure requires the concurrence of a majority of the Council.</p>
  </div>
</figure>
```

### Part C: The End-of-Chapter Quick Revision Companion (2 to 3 Pages)
At the very end of the chapter, a high-density, rapid-review module:
1. **Statutory Anchor Table:** Exact act title, citation (21 & 22 Vict. c. 106), Royal Assent date, and key provisions.
2. **Civil Services Answer Sketches:** 45-second visual schematics for 5-marker and 11-marker exam questions.
3. **Core Nuances Matrix:** Key distinctions (e.g. *Secretary of State in Council* as a legal corporate body capable of suing and being sued, vs *Viceroy* as the direct diplomatic representative of the Crown).

---

## 5. Non-Negotiable Invariants

1. **Zero Em/En Dashes:** Strictly 0 em-dashes (`: `) and 0 en-dashes (`-`) across all markdown, HTML, code, and SVG (`python tools/nodash.py`).
2. **Zero Fake Math:** Real book page citations only; no algorithmic page calculations.
3. **Zero JavaScript in Book:** Teaching must be 100% complete and functional with JavaScript disabled; print CSS (`@media print`) must produce clean A4 pages.
4. **Independent Audit Gate:** An authoring subagent cannot approve its own work. Omission reviews are conducted by Researcher 2; technical checks are conducted by Kilo AVD.
