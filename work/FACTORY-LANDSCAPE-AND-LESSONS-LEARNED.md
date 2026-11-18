# Complete Repository Landscape, Branch Map & Lessons Learned: Historical Audit & Context Dossier

**Document ID**: `work/FACTORY-LANDSCAPE-AND-LESSONS-LEARNED.md`  
**Target Audience**: DeepAI Master Architect, Sub-Architect, and all Factory Subagents  
**Working Branch**: `arena/deepai-master-factory` (Commit `90559d0`)  
**Scope Invariant**: Strictly ZERO em-dashes and ZERO en-dashes. Truthful retrospective. No glossing over failures.

---

## 1. Executive Summary & Purpose

This document provides DeepAI and its subagents with the complete historical, operational, and forensic truth of the repository. It maps every existing agent branch, documents what work was actually completed, identifies where previous pipelines stalled, and details the mistakes that were made so that DeepAI never repeats them.

---

## 2. Complete Branch Landscape & Agent Roles

| Branch Name | Assigned Role / Agent | Status & What Actually Exists | What Was Done Wrong / Why It Stalled |
|---|---|---|---|
| **`arena/deepai-master-factory`** | **DeepAI Master Architect & Factory Swarm** (You) | **Active Execution Branch** containing canonical architecture, 1858 evidence pack, and Sprint 1 directives. | Needs to execute Sprint Planning cleanly without premature code drafting. |
| **`arena/f3417d95-mp`** | **Chief / Editorial Orchestration Hub** | Canonical collaboration branch holding unified architecture (1,411 lines), Kimi/Claude specs, and webapp UI. | Kept accumulating massive architecture specs instead of enforcing execution gates. |
| **`origin/arena/457a4487-mp`** | **Researcher 1 (Curriculum & Pedagogical Lead)** | Author of 28-module History inquiry progression, POC Goal Charters, and question engine restoration. | Spent days writing meta-planning documents; pushed commits late; struggled to break out of high-level theory. |
| **`origin/arena/0bc8aeb1-mp`** | **Researcher 2 (Knowledge Base Engine & Evidence Auditor)** | Ingested 99 PDFs; authored Topic 1 (Crown Rule 1858 at `ef0c2082`); authored `FINAL-DEEPAI-MASTER-PROMPT.md` at `d732b9a9`. | **Major Stalling Point**: Got trapped in a 217-PDF whole-library inventory loop; created status CSVs instead of extracting topic knowledge. |
| **`origin/implementor1`** | **Implementor 1 (Author & HTML Compiler)** | Drafted early Polity 01A/01B (10k lines) and English Language grammar HTMLs + 15 SVGs at `d9a13cd`. | **Stalled completely**: Never received verified source vectors from Researcher 2. Drafted `IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md` and stopped. |
| **`origin/arena/edcf8c4f-mp`** | **Auditor 1 (Source Fidelity Auditor)** | Published real `RETURN.json` at `6ce4eac` auditing 11 artifact hashes; caught Spectrum 2017 vs 2019 title page mismatch. | Waited days for files to audit because Researcher 2 had not delivered evidence packets. |
| **`origin/arena/74dbb66f-mp`** | **Auditor 2 & Auditor 3 (Cognitive Transfer & Syntax Auditors)** | Auditor 3 ran pilot retrieval and zero-dash checks at `b84b28c`. Auditor 2 formulated TX1-TX8 probes. | Auditor 2 published 0 chapter audits because no completed chapters were handed down for transfer testing. |

---

## 3. Forensic Analysis: Where We Failed & What We Did Wrong

DeepAI must understand the four critical failure modes that paralyzed earlier agents:

### Failure 1: The Whole-Library Indexing Loop (Boiling the Ocean)
- **What happened**: Researcher 2 attempted to index 237 paths and hash 217 raw PDFs all at once. It built local FTS5 keyword databases and status registers (`PER-RESOURCE-STATUS.csv`) instead of producing usable, topic-bounded knowledge packs.
- **The Lesson**: **Never try to process the entire library in one turn.** Extract and verify evidence **one topic at a time** (10 to 20 pages, ~15k tokens).

### Failure 2: Hallucinated Fallback Page Math
- **What happened**: An earlier Python vector builder (`tools/build_polity_knowledge_vectors.py` on Implementor 1) generated template text and calculated fake fallback page numbers using `15 + chapter_number * 15`.
- **The Lesson**: **Zero fake math.** If a claim cannot be verified against an opened, physical PDF page, it must be marked `UNVERIFIED` (as we did with Section 41).

### Failure 3: Imposing Artificial Quotas and Template Boxes
- **What happened**: Later prompts tried to force rigid, robotic structures on every chapter (e.g. compulsory "5 Exam Traps", fixed 3/5/11-marker word bands, compulsory Trigger/Mechanism/Outcome headings).
- **The Lesson**: **Forced template boxes destroy real education.** Learning must be driven by genuine **Inquiry Questions**: *What must the learner understand? What can they confuse? What evidence exists? What does the student need to see?*

### Failure 4: Circular Waiting & Lack of Single-Branch Ownership
- **What happened**: Implementor 1 waited for Researcher 2; Auditors waited for Implementor 1; Researcher 2 waited for Chief. When changes were committed across four different branches without merging, no agent had a complete working tree.
- **The Lesson**: **Single unified workspace.** On `arena/deepai-master-factory`, all necessary inputs are materialized in one place. DeepAI coordinates its own internal subagents (Author, Reviewer, Tester) without waiting for human copy-pasting across branches.

---

## 4. Architectural Rules for DeepAI Master Architect

1. **Sprint Planning First**: Never write production HTML until the SpecKit (`speckit/<subject>/<chapter-slug>/`) has defined learner inquiry questions, unverified boundaries, and acceptance criteria.
2. **True Model Family Independence**: When running peer reviews, use different model families (e.g. DeepSeek V4.1 as Author, GLM 5.3 or Gemma 4 as Reviewer) so the reviewer does not share the author's internal blind spots.
3. **Self-Contained Omni-Flow Prompts**: Batch maximum 20 prompts per file under `prompts/omni-flow/`. Include full historical context, zero text in images, and period garments.
4. **Enforce the Zero-Dash Invariant**: Strictly 0 em-dashes and 0 en-dashes (`python tools/nodash.py`).
