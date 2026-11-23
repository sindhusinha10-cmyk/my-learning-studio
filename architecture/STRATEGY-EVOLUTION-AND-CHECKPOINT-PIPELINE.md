# Project Strategy Evolution: Legacy Formulas vs Modern Checkpoint Engine
Date: 2026-11-23T20:30:00Z (IST: 2026-11-24 02:00)
Author: Chief Orchestrator (`chief`)
Audience: All Swarm Nodes, Subagents, and Human Reviewers
Canonical Branch: `arena/deepai-master-factory`
Invariants: Zero Em/En Dashes (`nodash.py`), Reader-First Pedagogy, 100% Traceable Evidence

---

## 1. Why the Legacy Strategy Failed (What We Abandoned)

In earlier iterations of this project, several mechanical shortcuts and artificial constraints degraded output quality:

| Legacy Constraint | Why It Failed | What Replaced It |
|---|---|---|
| **Compulsory 4-Beat Box Template** (`phase-trigger`, `phase-mech`, `phase-outcome`, `phase-trap`) | Robbed the AI of creative and pedagogical freedom. Every single passage looked identical, repeating robotic formulas like "Exam Traps: MPPSC and UPSC Pitfalls" 48 times per chapter. | **Pure Question-Driven Engine:** The AI teaches naturally through courtrooms, warrooms, storytelling, institutional steppers, or comparative matrices. |
| **Fake Page Math** (`15 + ch * 15`) | Subagents fabricated page citations to pass automated linters instead of reading real textbook scans. | **Strict Primary Verification:** Real physical book page numbers only; missing pages are marked `PENDING_PRIMARY_SOURCE`. |
| **Whole-Library Ingestion at Once** | Dumping 600-page PDFs into prompts caused model context overflows, hallucinations, and silent dropouts. | **Bounded Topic Slices:** Ingesting 15k to 35k tokens per specific chapter slice. |
| **Monolithic Walls of Text** | Endless uninterrupted prose fatigued independent learners. | **Visual-First Scaffolding:** Every major mechanism has a standalone responsive SVG with an accessible text twin (`.sr-only`). |

---

## 2. The Modern Checkpoint Strategy (What We Follow Now)

Our current architecture is driven by the Owner's **6-Checkpoint Clean Data Pipeline**:

```
[Checkpoint 1: Topic Manifest]
      │
      ▼
[Checkpoint 2: Raw Extraction -> "Our Data" & Immutable Backup]
      │ (DeepAI Subagent 1 extracts verbatim textbook claims + physical page numbers)
      │ Saved to: data/our-data/{topic}.json & data/our-data-backup/{topic}.json
      ▼
[Checkpoint 3: Multi-Model Gap & Context Research]
      │ (GPT Luna grounds Bare Acts & CAD; Gemini Flash grounds MP regional archives)
      │ Saved to: data/research/{topic}-context.json
      ▼
[Checkpoint 4: Consolidated "Complete Data" & Immutable Backup]
      │ (Chief merges raw facts + gap research; zero omissions)
      │ Saved to: data/complete-data/{topic}.json & data/complete-data-backup/{topic}.json
      ▼
[Checkpoint 5: Explain-Mode Blueprint & Standalone SVGs]
      │ (DeepAI Mak designs natural narrative; Agnes codes responsive SVG + text twin)
      │ Saved to: speckit/{subject}/{topic}/SPEC.md & subjects/{subject}/assets/svg/
      ▼
[Checkpoint 6: Omission Audit, Static HTML & 2-3 Page Quick Revision]
      │ (Researcher 2 verifies 0 omissions vs backup; Kilo verifies zero dashes; 
      │  DeepAI adds high-density 2-3 page Quick Revision companion at chapter end)
      ▼
   [RELEASE CANDIDATE / ACCEPTED]
```

---

## 3. The Distinction: Where Exam Nuances Actually Belong

We do not eliminate exam preparation: we **elevate it**:
- **In the Main Chapter:** The narrative is clean, immersive, and intellectual. There are no distracting yellow "Exam Trap" warning boxes interrupting the teacher's voice.
- **In the End-of-Chapter Quick Revision Companion (2 to 3 Pages):**
  This is where all exam-specific civil services tools live:
  1. **Statutory Anchor Matrix:** Direct comparison of constitutional articles and statutory clauses.
  2. **45-Second Diagrammatic Answer Sketches:** Ready-to-draw visual templates for 5-marker and 11-marker questions.
  3. **High-Yield Nuance Matrix:** Clear distinctions (e.g. *Article 136 in limine dismissal vs dismissal on merits*, or *Court of Directors vs Board of Control*).
