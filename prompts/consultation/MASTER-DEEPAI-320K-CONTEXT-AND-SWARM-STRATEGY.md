# Master Operational Consultation: Scaling DeepAI Multi-Agent Pipeline Under 320k Context Window

**Document ID**: `prompts/consultation/MASTER-DEEPAI-320K-CONTEXT-AND-SWARM-STRATEGY.md`  
**Participants**: Editorial Director, Researcher 1 (Curriculum Lead), Researcher 2 (Knowledge Base Engine), DeepAI Lead Architect  
**Branch Baseline**: `arena/f3417d95-mp` (Commit `6e1e897`)  
**Scope Invariants**: Strictly ZERO em-dashes and ZERO en-dashes. Canonical citations only. No hallucinated fallback page math.

---

## 1. Executive Problem Statement: The 320k Context Limit Trap

DeepAI Code runs unmetered frontier models (DeepSeek V4.1 Flash, Qwen 3.8 Flash, GLM 5.3 Flash) with an active context limit of **320,000 tokens**. 

While 320k is large for normal code tasks, in our multi-subject textbook project:
1. Attempting to feed an entire 600-page book PDF (e.g. Laxmikanth, Grover, or Ramesh Singh) burns 400k to 800k tokens instantly, blowing past the 320k ceiling and crashing the model session.
2. Accumulating multiple rounds of chat history, long git diffs, and multiple subagent outputs in one session causes rapid context degradation, leading models to forget the Zero-Dash rule or begin hallucinating page citations.

Therefore, we cannot treat DeepAI as a "dump whole books into one chat" model. We must design a **Sovereign Chunk-and-Relay Protocol** that guarantees no single subagent ever sees more than 40k to 60k tokens per turn.

---

## 2. The 4-Tier Context Management Architecture

To keep DeepAI Code permanently blazing fast, accurate, and far below the 320k threshold, the pipeline is divided into 4 bounded tiers:

### Tier 1: Zero-Context Raw Scanning (Local Python Extraction)
- **Engine**: Local Python scripts (`PyMuPDF` / `fitz`) running outside the LLM context.
- **Rule**: Never feed a raw 500-page PDF to an LLM.
- **Mechanism**: The Python extractor reads the book on disk, locates specific chapters, and outputs an atomic Markdown file containing only the target 10 to 20 pages (e.g. `history-1858-raw-pages.md`, ~15k tokens).
- **Token footprint in LLM**: 0 tokens.

### Tier 2: Atomic Topic Knowledge Packs (Researcher 2 Pod)
- **Input**: The 15k-token raw chapter extract from Tier 1.
- **Role**: Subagent (Researcher 2 using Qwen 3.8 Flash / DeepSeek V4.1).
- **Task**: Extract 15 to 20 verified evidence units with exact PDF and printed page numbers, verbatim quotes, and institutional facts.
- **Output**: Bounded Topic Knowledge Pack (`01-evidence-register.md`, `02-fact-sheet.md`, `03-visual-spec.md`, `04-audit-probes.md`).
- **Token footprint**: ~25k tokens total. (Leaves 295k tokens of headroom!).

### Tier 3: Isolated Single-Topic Drafting (Implementor Pod)
- **Input**: Only the Topic Knowledge Pack from Tier 2 + Chapter Design Blueprint from Researcher 1.
- **Role**: Subagent (Implementor using Nemotron 3 Ultra / DeepSeek V4.1).
- **Task**: Write the final static HTML chapter module with inline SVG and `<div class="sr-only visual-twin">`.
- **Output**: Pure static HTML file (`book/<subject>/<topic-slug>.html`).
- **Token footprint**: ~35k tokens total.

### Tier 4: Ephemeral Verification & Audit (Auditor Pod)
- **Input**: The drafted HTML + the 8 changed-fact transfer questions.
- **Role**: Subagent (Auditor using Gemma 4 31B / GLM 5.3 Flash).
- **Task**: Run `python tools/nodash.py`, audit page numbers against source, and test accessibility.
- **Token footprint**: ~15k tokens.

Each subagent runs in its own clean, isolated scratch turn. Context never bleeds across topics!

---

## 3. Dedicated Factory Repository & Mirror Strategy

To prevent polluting our primary working tree:
1. **Target Working Directory**: `F:\Code by Akshat\mppsc deepai`
2. **Canonical Branch**: Cloned directly from `https://github.com/sindhusinha10-cmyk/mp.git` on branch `arena/f3417d95-mp`.
3. **Dedicated Working Branch**: `arena/deepai-master-factory`
4. **Reference Books Storage**:
   - The large textbook PDFs reside in `F:\Code by Akshat\mppsc\{polity,economy,history,geography,language}/resource/`.
   - Large binary PDFs are linked or mirrored into `F:\Code by Akshat\mppsc deepai` but are strictly listed in `.gitignore` to prevent exceeding GitHub's 100MB commit limit.

---

## 4. Consultation Questions for Researcher 1 and Researcher 2

We submit the following 3 specific architectural questions to Researcher 1 and Researcher 2:

### Question 1: For Researcher 1 (Curriculum & Pedagogical Scope)
- To keep the context window under 40k tokens per drafting turn, do you agree to strictly enforce the **1 Subtopic = 1 Atomic Pack** constraint (~550 words of prose + 1 inline SVG visual twin)?
- How should the 5 POC topics be scheduled so that downstream subjects (Polity Chapter 02, Economy Display 02, History Ancient) queue seamlessly without context bloat?

### Question 2: For Researcher 2 (Knowledge Base Engine)
- Topic 1 (Crown Rule 1858 at commit `ef0c2082`) demonstrated that a 13-file pack takes only 1,166 lines of text (~12k tokens). This proved that bounded topic packs fit effortlessly within DeepAI's 320k window.
- Can you confirm that for Topic 2 (Polity: Article 136) and Topic 3 (Economy: RBI Monetary Policy), you will follow the identical bounded 10-page slice methodology so that raw PDF bulk never enters the prompt?

### Question 3: For Webapp AI & Kilo
- How will the webapp consume these discrete topic packages? Confirm that `webapp/src/lib/subjectPocData.ts` will load topic dossiers modularly without bundling all subjects into a single monolithic bundle that strains client memory.

---

## 5. Next Immediate Action

Once Researcher 1 and Researcher 2 review this strategy:
1. DeepAI initializes `F:\Code by Akshat\mppsc deepai` on branch `arena/deepai-master-factory`.
2. Researcher 2's Topic 1 pack is handed to Implementor 1 in DeepAI to compile the production Crown Rule 1858 chapter.
3. Researcher 2 begins extracting the bounded Topic 2 pack (Polity Article 136).
