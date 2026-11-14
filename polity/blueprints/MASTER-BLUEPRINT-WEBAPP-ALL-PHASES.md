# THE FORGE WEBAPP  -  Complete Pipeline Architecture (All Phases)

**Version:** 1.0  
**Branch:** arena/fee670f7-mp  
**Status:** READY FOR EXECUTION  
**Zero-Dash Compliant:** Yes

---

## FIRST: What's Wrong With The Current Thinking

Before refining, let me fix critical gaps in the pipeline:

```
PROBLEM 1: "One AI reads each book" → Too slow, too expensive
FIX: Chunk books into vector DB ONCE, then every AI queries it

PROBLEM 2: Pipeline is linear → Each phase waits for previous
FIX: Some phases can overlap (research + blueprint can happen together)

PROBLEM 3: No feedback loop → If validation finds gaps, where does it go back?
FIX: Every phase has a "rework" path that feeds back to the right stage

PROBLEM 4: "Images under SVG" is vague
FIX: Define exactly what "image inside SVG" means technically

PROBLEM 5: No user involvement until the end
FIX: User reviews at 3 checkpoints, not just final
```

---

## THE COMPLETE PIPELINE (16 Phases)

```
Phase 0:  PROJECT SETUP (one-time per subject)
Phase 1:  SOURCE INGESTION (books → vector DB)
Phase 1.5: SOURCE VALIDATION (OCR quality, readability) ← NEW
Phase 2:  SYLLABUS CONSTRUCTION (topic tree from syllabus + books + web)
Phase 2.5: SYLLABUS RECONCILIATION (resolve conflicts) ← NEW
Phase 3:  COVERAGE ANALYSIS (what's where across all books)
Phase 4:  VISUAL PLANNING (what SVGs/images/comics needed per topic)
           ├── USER CHECKPOINT 1: Review syllabus + coverage + visual plan
Phase 5:  BLUEPRINT CREATION (detailed spec for each subtopic)
Phase 6:  CONTENT AUTHORING (write the actual content from all sources)
Phase 7:  VISUAL PRODUCTION (build all SVGs, comic panels, diagrams)
           ├── USER CHECKPOINT 2: Review blueprints + drafts + visuals
Phase 7.5: CONTENT CONSOLIDATION (merge multi-AI output) ← NEW
Phase 8:  DEPTH ENHANCEMENT (improve depth, add examples, basic → advanced)
Phase 9:  ARTISTIC REFINEMENT (make it engaging, readable, beautiful)
Phase 10: VALIDATION (fact-check, gap analysis, error detection)
           ├── USER CHECKPOINT 3: Review final product
Phase 10.5: REGRESSION TESTING (cross-chapter check) ← NEW
Phase 11: CROSS-CHAPTER CONSISTENCY SWEEP ← NEW
Phase 12: ACCESSIBILITY + PRINT CHECK ← NEW
Phase 13: FINAL ASSEMBLY (final HTML/PDF assembly)
Phase 14: LIVE DEPLOYMENT (user-facing, review-ready)
Phase 15: USER FEEDBACK LOOP (continuous) ← NEW
Phase 16: QUALITY BENCHMARKING (quarterly) ← NEW
```

---

## DETAILED PHASE BREAKDOWN

### Phase 0: SETUP (One-Time Per Subject)

**What happens:** User provides initial inputs. System creates the workspace.

```
┌─────────────────────────────────────────────────────────┐
│  WEBAPP SCREEN: New Book Setup                          │
│                                                         │
│  Subject Name: [Polity                    ]             │
│  Target Exam:  [MPPSC State Service  ▼]                │
│                                                         │
│  Source Books (Upload PDFs):                            │
│  ┌─────────────────────────────────────────────┐        │
│  │ 📄 Laxmikanth  -  Indian Polity (7th Ed)     │ [×]    │
│  │ 📄 D.D. Basu  -  Constitution of India       │ [×]    │
│  │ 📄 Spectrum  -  Modern India                  │ [×]    │
│  │ 📄 NCERT Class XI  -  Political Science       │ [×]    │
│  │ 📄 Coaching Notes  -  Module 1-5              │ [×]    │
│  │                          [+ Add More PDFs]   │        │
│  └─────────────────────────────────────────────┘        │
│                                                         │
│  Syllabus Document (if available):                      │
│  ┌─────────────────────────────────────────────┐        │
│  │ 📄 MPPSC_Polity_Syllabus_2024.pdf          │ [×]    │
│  └─────────────────────────────────────────────┘        │
│                                                         │
│  AI Configuration:                                      │
│  ┌─────────────────────────────────────────────┐        │
│  │ Provider: [OpenAI ▼] [Anthropic ▼] [Custom] │        │
│  │ API Key:  [sk-***************] [Test ✅]     │        │
│  │ Model:    [gpt-4o ▼] (auto-detected)        │        │
│  │                                              │        │
│  │ OR                                           │        │
│  │                                              │        │
│  │ ☑ Use Arena AI (generate prompts for me)     │        │
│  │   Agent: [implementor1 ▼]                    │        │
│  │   Branch: arena/fee670f7-mp (auto)           │        │
│  │                                              │        │
│  │ OR                                           │        │
│  │                                              │        │
│  │ ☑ Use IDE AI (Kilo/Cline/iCline)            │        │
│  │   Will generate MCP skill files              │        │
│  └─────────────────────────────────────────────┘        │
│                                                         │
│                              [Create Book Project →]    │
└─────────────────────────────────────────────────────────┘
```

**Backend actions:**
- Creates folder structure under `subjects/{name}/`
- Creates `_subject.yaml` with config
- Queues Phase 1 (source ingestion)

---

### Phase 1: SOURCE INGESTION (Books → Searchable Knowledge)

**What happens:** Every PDF is converted into a searchable, queryable knowledge base.

```
┌─────────────────────────────────────────────────────────┐
│  WEBAPP SCREEN: Phase 1  -  Source Ingestion              │
│                                                         │
│  PROGRESS: ██████████░░░░ 68%                           │
│                                                         │
│  ┌─────────────────────────────────────────────┐        │
│  │ Book Processing Status                      │        │
│  │                                              │        │
│  │ ✅ Laxmikanth (480 pages → 1,247 chunks)    │        │
│  │    Topics found: 156 | Facts extracted: 2,340│        │
│  │    [View Chunks] [View Topic Tree]           │        │
│  │                                              │        │
│  │ 🔄 D.D. Basu (620 pages → processing...)    │        │
│  │    Progress: 412/620 pages                   │        │
│  │                                              │        │
│  │ ⏳ Spectrum (350 pages → queued)             │        │
│  │ ⏳ NCERT (200 pages → queued)                │        │
│  │ ⏳ Coaching Notes (150 pages → queued)        │        │
│  └─────────────────────────────────────────────┘        │
│                                                         │
│  ┌─────────────────────────────────────────────┐        │
│  │ Sample Output (Laxmikanth Ch.1, Chunk 7):   │        │
│  │                                              │        │
│  │ Topic: Regulating Act 1773                   │        │
│  │ Pages: 7-8                                   │        │
│  │ Facts Extracted:                             │        │
│  │ • Governor of Bengal → Governor-General       │        │
│  │ • Warren Hastings = first GG                 │        │
│  │ • Supreme Court at Calcutta (1774)           │        │
│  │ • Sir Elijah Impey = first CJ               │        │
│  │ • 4-member council                           │        │
│  │ • Subordination of Bombay + Madras           │        │
│  │                                              │        │
│  │ Related Topics Found:                        │        │
│  │ → Pitt's India Act 1784 (next section)       │        │
│  │ → Bengal Famine 1770 (context)               │        │
│  │ → Warren Hastings impeachment (later chapter)│        │
│  └─────────────────────────────────────────────┘        │
└─────────────────────────────────────────────────────────┘
```

**Technical Pipeline:**

```python
# Phase 1: Source Ingestion Pipeline

class SourceIngestionPipeline:
    """
    Converts PDFs into searchable chunks with metadata.
    
    Input: PDF files
    Output: Vector DB + structured fact database + topic tree per book
    """
    
    def __init__(self, subject_path, ai_config):
        self.subject_path = subject_path
        self.ai_config = ai_config  # API key + provider OR arena prompt mode
        
    def run(self, pdf_paths):
        for pdf_path in pdf_paths:
            # Step 1: Extract text from PDF
            raw_text = self.extract_text(pdf_path)  # PyMuPDF/pdfplumber
            
            # Step 2: Chunk into sections (by chapter/heading)
            chunks = self.smart_chunk(raw_text)
            # Each chunk: {text, book, chapter, pages, headings}
            
            # Step 3: For each chunk, extract structured facts
            # This is where AI is used (API key or prompt generation)
            for chunk in chunks:
                facts = self.extract_facts(chunk)
                # facts = {
                #   "topic": "Regulating Act 1773",
                #   "subtopics": ["provisions", "defects", "significance"],
                #   "facts": [
                #     {"fact": "Governor of Bengal became GG", 
                #      "type": "institutional_change",
                #      "date": "1773", "page": 7},
                #     {"fact": "Supreme Court at Calcutta", 
                #      "type": "judicial",
                #      "date": "1774", "page": 8}
                #   ],
                #   "connections": [
                #     {"to": "Pitt's India Act 1784", "type": "caused_by"},
                #     {"to": "Bengal Famine 1770", "type": "context"}
                #   ]
                # }
            
            # Step 4: Build book-level topic tree
            topic_tree = self.build_topic_tree(chunks)
            # topic_tree = {
            #   "book": "Laxmikanth",
            #   "chapters": [
            #     {"ch": 1, "title": "Historical Background",
            #      "topics": ["Company Rule", "Crown Rule", "Acts"],
            #      "pages": "3-12", "fact_count": 89}
            #   ]
            # }
            
            # Step 5: Embed chunks into vector DB
            self.embed_chunks(chunks)  # ChromaDB / Qdrant / FAISS
            
            # Step 6: Save structured outputs
            self.save_book_profile(pdf_path, topic_tree, facts)
    
    def extract_facts(self, chunk):
        """Uses AI to extract structured facts from text chunk."""
        if self.ai_config.mode == "api":
            # Direct API call
            return self.call_ai_api(chunk, prompt=FACT_EXTRACTION_PROMPT)
        elif self.ai_config.mode == "arena":
            # Generate prompt for arena AI
            prompt = self.generate_arena_prompt(chunk, FACT_EXTRACTION_PROMPT)
            self.save_prompt(prompt, "05-tasks/inbox/")
            return None  # Will be filled when arena responds
        elif self.ai_config.mode == "ide":
            # Generate MCP task for Kilo/Cline
            task = self.generate_mcp_task(chunk, FACT_EXTRACTION_PROMPT)
            self.save_task(task, "05-tasks/inbox/")
            return None
```

**Output Files:**

```
subjects/polity/00-source-maps/
├── rag-index.yaml                    # Master index
├── chunks/
│   ├── laxmikanth/
│   │   ├── ch-01-historical-background.md
│   │   ├── ch-01-facts.json          # Structured facts
│   │   ├── ch-01-topic-tree.yaml     # Topic hierarchy
│   │   └── ch-01-connections.yaml    # Cross-references
│   ├── dd-basu/
│   └── spectrum/
├── book-profiles/
│   ├── laxmikanth-profile.yaml       # What this book covers best
│   ├── dd-basu-profile.yaml
│   └── spectrum-profile.yaml
└── vector-db/                        # ChromaDB persistent storage
    └── polity-sources/
```

---

### Phase 1.5: SOURCE VALIDATION ← NEW

**What happens:** Quality check on ingested sources before proceeding.

```
┌─────────────────────────────────────────────────────────┐
│  WEBAPP SCREEN: Phase 1.5  -  Source Validation           │
│                                                         │
│  ┌─────────────────────────────────────────────┐        │
│  │ QUALITY REPORT PER BOOK                     │        │
│  │                                              │        │
│  │ Laxmikanth: 98% readable, 12 tables OK      │        │
│  │ D.D. Basu: 95% readable, 3 tables need fix  │        │
│  │ Spectrum: 92% readable, 5 tables need fix   │        │
│  │ NCERT: 100% readable, 0 tables              │        │
│  │ Coaching Notes: 88% readable, 8 tables need fix│       │
│  │                                              │        │
│  │ ISSUES:                                     │        │
│  │ ⚠️ D.D. Basu Ch.5: Table split across pages  │        │
│  │ ⚠️ Coaching Notes Module 3: OCR garbled     │        │
│  │                                              │        │
│  │ ACTIONS:                                    │        │
│  │ [Re-process D.D. Basu Ch.5] [Fix Coaching Notes]│    │
│  │ [Accept with Warnings] [Reject & Re-upload] │        │
│  └─────────────────────────────────────────────┘        │
└─────────────────────────────────────────────────────────┘
```

**Validation Rules:**
- OCR readability > 90%
- Table extraction completeness > 95%
- No mid-sentence chunk splits
- All pages accounted for

---

### Phase 2: SYLLABUS CONSTRUCTION

**What happens:** Using syllabus document + book topic trees + web search + AI knowledge, build a comprehensive topic hierarchy.

```
┌─────────────────────────────────────────────────────────────┐
│  WEBAPP SCREEN: Phase 2  -  Syllabus Construction             │
│                                                             │
│  Method: ☑ From Syllabus PDF  ☑ From Books  ☑ Web Search   │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ GENERATED SYLLABUS TREE (Interactive, Expandable)   │    │
│  │                                                     │    │
│  │ 📚 Indian Polity                                    │    │
│  │ ├── Part 1: Constitutional History                  │    │
│  │ │   ├── Ch 01: British Constitutional Development   │    │
│  │ │   │   ├── 01.1: Company Rule (1600-1765)          │    │
│  │ │   │   │   ├── 01.1.1: EIC Charter 1600            │    │
│  │ │   │   │   │   ├── Context: Elizabethan trade      │    │
│  │ │   │   │   │   ├── Provisions: 218 merchants,      │    │
│  │ │   │   │   │   │   68,373 pounds, monopoly          │    │
│  │ │   │   │   │   ├── Significance: First corporate    │    │
│  │ │   │   │   │   │   governance in India               │    │
│  │ │   │   │   │   └── Connections:                     │    │
│  │ │   │   │   │       → History: Mughal Empire context  │    │
│  │ │   │   │   │       → Economics: Mercantilism         │    │
│  │ │   │   │   ├── 01.1.2: Surat Factory (1608-1613)   │    │
│  │ │   │   │   │   ├── Sub-atomic: Hawkins' mission     │    │
│  │ │   │   │   │   ├── Sub-atomic: Battle of Swally     │    │
│  │ │   │   │   │   ├── Sub-atomic: MP Connection -      │    │
│  │ │   │   │   │   │   Sir Thomas Roe via Burhanpur     │    │
│  │ │   │   │   │   └── Before/During/After structure:   │    │
│  │ │   │   │   │       Before: Portuguese monopoly      │    │
│  │ │   │   │   │       During: Naval victory at Swally  │    │
│  │ │   │   │   │       After: Permanent factory rights  │    │
│  │ │   │   │   │       Impact: Foundation of British    │    │
│  │ │   │   │   │              presence in Western India │    │
│  │ │   │   │   └── ... (more sub-atomic topics)        │    │
│  │ │   │   ├── 01.2: Parliamentary Control (1765-1858) │    │
│  │ │   │   └── 01.3: Crown Rule (1858-1947)            │    │
│  │ │   ├── Ch 02: Constituent Assembly                  │    │
│  │ │   └── Ch 03: Salient Features                      │    │
│  │ ├── Part 2: Fundamental Rights & DPSP               │    │
│  │ └── ...                                              │    │
│  │                                                     │    │
│  │ Total: 12 Parts, 32 Chapters, 187 Topics,           │    │
│  │        612 Subtopics, 2,340 Sub-Atomic Topics       │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ TOPIC CONTEXT STRUCTURE (for battles, events, etc.) │    │
│  │                                                     │    │
│  │ Every event-type topic auto-generates:              │    │
│  │ ├── BEFORE: What led to this event                  │    │
│  │ ├── DURING: What happened (facts, players, actions) │    │
│  │ ├── AFTER: Immediate consequences                   │    │
│  │ ├── IMPACT: Long-term significance                  │    │
│  │ ├── CONNECTIONS: Related topics in other chapters   │    │
│  │ └── CURRENT: Modern parallels or relevance          │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                             │
│  [Edit Syllabus] [Add Topic] [Merge Topics] [Approve →]    │
└─────────────────────────────────────────────────────────────┘
```

**How the AI does this:**

```
INPUT:
  - Syllabus PDF (official MPPSC syllabus)
  - Book topic trees from Phase 1
  - AI knowledge + web search

PROCESS:
  1. Parse syllabus PDF → extract official topics
  2. For each official topic, match with book topic trees
  3. Identify sub-topics from books that syllabus doesn't explicitly list
  4. Use AI + web search to identify missing sub-atomic topics
  5. For event-type topics (battles, acts, judgments):
     Auto-create Before/During/After/Impact/Connections structure
  6. For concept-type topics (FR, DPSP, Federalism):
     Auto-create Definition/Features/Comparison/Cases/Exceptions structure
  7. For process-type topics (Amendment, Bill Passage):
     Auto-create Steps/Conditions/Exceptions/Examples structure
  8. Create cross-subject connections:
     "Regulating Act 1773" → History (British Parliament context)
     "Regulating Act 1773" → Economics (East India Company trade)
  9. Present to user for review and approval

OUTPUT:
  subjects/polity/01-parts-and-blueprints/_index.yaml
  (Complete topic tree with 4 levels: Part → Chapter → Topic → Subtopic → Sub-Atomic)
```

---

### Phase 2.5: SYLLABUS RECONCILIATION ← NEW

**What happens:** Resolve conflicts between syllabus and books before proceeding.

```
┌─────────────────────────────────────────────────────────────┐
│  WEBAPP SCREEN: Phase 2.5  -  Syllabus Reconciliation         │
│                                                             │
│  CONFLICTS DETECTED:                                        │
│                                                             │
│  1. "Fundamental Rights" scope:                            │
│    - Syllabus: "Articles 12-35"                            │
│    - Laxmikanth: Split into Ch.7 (12-18) + Ch.8 (19-22)  │
│    - D.D. Basu: Single chapter with all 24 articles        │
│    → DECISION: Use Laxmikanth split for exam focus         │
│                                                             │
│  2. "Emergency Provisions" depth:                          │
│    - Syllabus: 1 line                                      │
│    - Books: 3 chapters each                                │
│    → DECISION: Expand to 3 subtopics per MPPSC PYQs        │
│                                                             │
│  3. Orphan topics in books not in syllabus:                │
│    - "Right to Property (Art 31) historical" → KEEP (PYQ) │
│    - "Minority institutions Art 30" → KEEP (MPPSC asks)    │
│                                                             │
│  [Approve All Decisions] [Modify] [Reject & Redo Phase 2]  │
└─────────────────────────────────────────────────────────────┘
```

---

### Phase 3: COVERAGE ANALYSIS

**What happens:** For every sub-atomic topic, map which book covers it, how deeply, and what's missing.

```
┌──────────────────────────────────────────────────────────────────┐
│  WEBAPP SCREEN: Phase 3  -  Coverage Analysis                      │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐    │
│  │ COVERAGE HEATMAP                                        │    │
│  │                                                         │    │
│  │ Topic              │ Lax │ Basu│ Spec│ NCERT│ Coach│ Web │    │
│  │ ───────────────────┼─────┼─────┼─────┼──────┼──────┼─────│    │
│  │ 01.1.1 EIC Charter │ ██░ │ ███ │ ███ │ ██░  │ █░░  │ ███ │    │
│  │ 01.1.2 Surat       │ ██░ │ █░░ │ ████│ ██░  │ █░░  │ ██░ │    │
│  │ 01.1.3 Farrukhsiyar│ ███ │ ██░ │ ████│ ██░  │ ░░░  │ ██░ │    │
│  │ 01.1.4 Plassey     │ ██░ │ ██░ │ ████│ ███  │ ██░  │ ████│    │
│  │ 01.2.1 Reg. Act    │ ████│ ████│ ███ │ ██░  │ ███  │ ████│    │
│  │ 01.2.2 Pitt's Act  │ ████│ ███ │ ███ │ ██░  │ ███  │ ███ │    │
│  │ ...                                                     │    │
│  │                                                         │    │
│  │ Legend: ████ = Deep (>10 facts)  ███ = Good (5-10)     │    │
│  │         ██░ = Basic (2-5)  █░░ = Mentioned  ░░░ = None │    │
│  └──────────────────────────────────────────────────────────┘    │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐    │
│  │ FACT COVERAGE DETAIL (Click any cell)                    │    │
│  │                                                         │    │
│  │ Topic: 01.2.1 Regulating Act 1773                       │    │
│  │                                                         │    │
│  │ Fact                        │ Lax │ Basu │ Spec │ NCERT │    │
│  │ ───────────────────────────┼─────┼──────┼──────┼───────│    │
│  │ GG of Bengal created       │ p.7 │ p.20 │ p.48 │ p.92  │    │
│  │ Warren Hastings = first GG │ p.7 │ p.21 │ p.49 │   -     │    │
│  │ Supreme Court at Calcutta  │ p.8 │ p.21 │ p.49 │ p.93  │    │
│  │ Sir Elijah Impey = CJ     │   -   │ p.22 │   -    │   -     │    │
│  │ 4-member council names     │   -   │ p.22 │   -    │   -     │    │
│  │ Council: Philip Francis    │   -   │ p.22 │   -    │   -     │    │
│  │ Nand Kumar trial           │   -   │ p.23 │ p.50 │   -     │    │
│  │ Section 7 (SC jurisdiction)│   -   │ p.22 │   -    │   -     │    │
│  │ MP: Sagar territories      │   -   │   -    │   -    │   -     │    │
│  │                                                         │    │
│  │ PRIMARY SOURCE: D.D. Basu (most complete, 9/9 facts)    │    │
│  │ SECONDARY: Spectrum (5/9 facts, best for narrative)     │    │
│  │ GAPS: MP-specific angle not in any book                 │    │
│  │       → [Create Research Task for Arena AI]              │    │
│  └──────────────────────────────────────────────────────────┘    │
│                                                                  │
│  COVERAGE SUMMARY:                                               │
│  ✅ Fully covered (all books): 412/612 subtopics (67%)           │
│  ⚠️ Partially covered: 156/612 subtopics (26%)                  │
│  ❌ Not in any book: 44/612 subtopics (7%) → Need web research   │
│                                                                  │
│  [Export Coverage Report] [Create Research Tasks] [Approve →]    │
└──────────────────────────────────────────────────────────────────┘
```

---

### Phase 4: VISUAL PLANNING

**What happens:** For every topic, plan what visual explanations are needed.

```
┌──────────────────────────────────────────────────────────────────┐
│  WEBAPP SCREEN: Phase 4  -  Visual Planning                        │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐    │
│  │ VISUAL PLAN: 01.2.1 Regulating Act 1773                 │    │
│  │                                                         │    │
│  │ VISUAL 1: Power Shift Swimlane                          │    │
│  │ Type: SVG (informational)                               │    │
│  │ Purpose: Show how power shifted from Company → Parliament│    │
│  │ Elements:                                               │    │
│  │   3 swim lanes: Mughal, Company, Parliament             │    │
│  │   7 events connected with arrows                        │    │
│  │   Each arrow has a fact label (not a question mark)      │    │
│  │ [Preview Sketch]                                        │    │
│  │                                                         │    │
│  │ VISUAL 2: Nand Kumar Trial (Comic Panel)                │    │
│  │ Type: SVG with embedded scene plates                     │    │
│  │ Purpose: Tell the story of judicial power abuse          │    │
│  │ Panels: 5                                               │    │
│  │   Panel 1: Nand Kumar accuses Hastings of corruption    │    │
│  │     [SVG frame + speech bubble: "I accuse the GG       │    │
│  │      of accepting 3.5 lakh rupees from Munni Begum"]    │    │
│  │     [Below: Context: "In 1775, Maharaja Nand Kumar      │    │
│  │      filed formal charges against Warren Hastings in     │    │
│  │      the newly created Supreme Court..."]               │    │
│  │   Panel 2: Hastings retaliates with forgery charge      │    │
│  │     [SVG frame + speech bubble: "I charge Nand Kumar    │    │
│  │      with forging a bond 6 years ago"]                  │    │
│  │     [Below: Context: "Hastings could not defend the     │    │
│  │      corruption charge, so he used the Supreme Court    │    │
│  │       -  which he controlled through CJ Impey..."]       │    │
│  │   Panel 3: Impey sentences death for forgery            │    │
│  │   Panel 4: Execution shocks Bengal                      │    │
│  │   Panel 5: Parliament questions Impey                   │    │
│  │ Scene Plate Prompts: [For each panel, image generation  │    │
│  │   prompt for Omni Flow / Arena AI]                      │    │
│  │                                                         │    │
│  │ VISUAL 3: Comparison Table (Reg Act vs Pitt's Act)      │    │
│  │ Type: SVG (structured comparison)                       │    │
│  │ Columns: Feature | Regulating Act 1773 | Pitt's Act 1784│    │
│  │ Rows: [12 comparison points]                            │    │
│  │                                                         │    │
│  │ VISUAL 4: 45-Second Exam Sketch                         │    │
│  │ Type: SVG (simple, reproducible in exam)                │    │
│  │ Description: "Triangle with Parliament at top,           │    │
│  │   Company at left, Mughals at right. Arrows show        │    │
│  │   regulation flowing downward."                         │    │
│  └──────────────────────────────────────────────────────────┘    │
│                                                                  │
│  Visual Type Distribution:                                       │
│  📊 Timeline SVGs: 23                                           │
│  🏊 Swimlane SVGs: 12                                           │
│  🎭 Comic Panels: 18 (87 individual panels)                    │
│  📋 Comparison Tables: 31                                       │
│  🏛️ Architecture Diagrams: 8                                    │
│  ✏️ 45-Second Exam Sketches: 45                                 │
│  🖼️ Scene Plates (AI images): 87                                │
│  📈 Data Charts: 15                                             │
│  🗺️ Maps: 6                                                     │
│                                                                  │
│  [Edit Visual Plan] [Generate Preview SVGs] [Approve →]         │
└──────────────────────────────────────────────────────────────────┘
```

**The Image-Inside-SVG Architecture:**

```xml
<!-- How images work inside SVGs -->
<svg viewBox="0 0 1200 600" xmlns="http://www.w3.org/2000/svg">
  <!-- Panel 1: Scene Plate (AI-generated image) embedded in SVG frame -->
  <g id="panel-1" transform="translate(20, 20)">
    <!-- Frame border -->
    <rect width="350" height="250" rx="10" fill="#FFF8DC" stroke="#333" stroke-width="2"/>
    
    <!-- AI-generated image embedded (base64 or external link) -->
    <image href="assets/images/nand-kumar-accuses-hastings.png" 
           x="10" y="10" width="330" height="180"/>
    
    <!-- Speech bubble INSIDE the image area (cloud/comic style) -->
    <g id="speech-bubble-1" transform="translate(180, 30)">
      <path d="M0,0 Q-10,-5 -20,0 Q-30,5 -25,15 Q-20,25 -10,20 
               L-5,30 L0,20 Q10,25 15,15 Q20,5 10,0 Z" 
            fill="white" stroke="#333" stroke-width="1"/>
      <text x="-12" y="12" font-size="8" fill="#333" font-weight="bold">
        "I accuse the Governor-
        General of corruption!"
      </text>
    </g>
    
    <!-- Fact label INSIDE image area -->
    <rect x="10" y="195" width="330" height="50" fill="rgba(0,0,0,0.7)" rx="5"/>
    <text x="25" y="215" font-size="10" fill="white">
      Maharaja Nand Kumar, 1775
    </text>
    <text x="25" y="235" font-size="9" fill="#CCC">
      Filed corruption charges in Supreme Court, Calcutta
    </text>
  </g>
  
  <!-- OUTSIDE the image: Context paragraph (rendered as SVG text or HTML below) -->
  <g id="panel-1-context" transform="translate(20, 290)">
    <text font-size="11" fill="#333" font-family="Georgia">
      <tspan x="0" dy="0" font-weight="bold">Context:</tspan>
      <tspan x="0" dy="16">In 1775, Maharaja Nand Kumar, a wealthy Bengali noble,</tspan>
      <tspan x="0" dy="16">filed formal corruption charges against Warren Hastings.</tspan>
      <tspan x="0" dy="16">He alleged that Hastings accepted Rs 3.5 lakh from Munni</tspan>
      <tspan x="0" dy="16">Begum for appointing her son as Nawab. This was the first</tspan>
      <tspan x="0" dy="16">time an Indian used the British judicial system against a</tspan>
      <tspan x="0" dy="16">British official  -  and the system punished HIM for it.</tspan>
    </text>
  </g>
</svg>
```

---

### ✅ USER CHECKPOINT 1

```
┌──────────────────────────────────────────────────────────────────┐
│  WEBAPP SCREEN: Checkpoint 1  -  Review & Approve Foundation       │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐    │
│  │ REVIEW SUMMARY                                          │    │
│  │                                                         │    │
│  │ 📚 Source Books Ingested: 5 (2,847 chunks, 4,200 facts) │    │
│  │ 📋 Syllabus: 12 Parts, 32 Chapters, 612 Subtopics      │    │
│  │ 📊 Coverage: 67% fully covered, 26% partial, 7% gaps   │    │
│  │ 🎨 Visuals Planned: 245 (SVGs, comics, sketches, etc.) │    │
│  │                                                         │    │
│  │ ACTIONS:                                                │    │
│  │ [View Syllabus Tree] [View Coverage Heatmap]            │    │
│  │ [View Visual Plan] [View Research Gaps]                  │    │
│  │                                                         │    │
│  │ DECISION:                                               │    │
│  │ ○ Approve All → Proceed to Phase 5 (Blueprint)          │    │
│  │ ○ Approve with Comments → Add notes, then proceed       │    │
│  │ ○ Revise → Send back to Phase 2/3/4 with feedback       │    │
│  │                                                         │    │
│  │                          [Approve and Continue →]        │    │
│  └──────────────────────────────────────────────────────────┘    │
└──────────────────────────────────────────────────────────────────┘
```

---

### Phase 5: BLUEPRINT CREATION

**What happens:** For every subtopic, create a detailed SpecKit blueprint with all 6 stations specified.

```
PROCESS:
  For each subtopic (612 total):
    1. Query RAG: Pull all relevant chunks from all books
    2. Use coverage map: Know which book covers which facts
    3. Fill SpecKit template:
       - Station 1: Human Catalyst (real incident from books)
       - Station 2: All facts from ALL books combined
       - Station 3: SVG specs from visual plan
       - Station 4: Exam traps (from coaching notes + PYQs)
       - Station 5: CA with context (web search + manual research)
       - Station 6: Model answers (3/5/11 markers)
    4. Tag uncertainties: [VERIFY], [ENHANCE], [RESEARCH]
    5. DO NOT STOP. Complete all 612 blueprints.

EXECUTION:
  - API mode: AI processes in batches (50 subtopics per run)
  - Arena mode: Generate prompt for each chapter (implementor1)
  - IDE mode: Kilo/Cline process chapter by chapter

WEBAPP shows:
  Progress bar: 0/612 subtopics blueprinted
  Current: "Processing Part 1, Ch 01, Subtopic 01.1.3..."
  Preview of each blueprint as it's created
```

---

### Phase 6: CONTENT AUTHORING

**What happens:** Write the actual prose content for every station of every subtopic.

```
PROCESS:
  For each subtopic blueprint:
    1. Read the SpecKit blueprint
    2. Query RAG for exact source text
    3. Write Station 1: Human Catalyst (400-600 words)
       - Real incident, not fictional
       - For polity/history: real cases, real people
       - For economics: real companies (Tata, Reliance, UPI)
       - For CS: real systems (Bitcoin, Linux, Google)
    4. Write Station 2: Fact Engine (800-1200 words)
       - Every fact from every book
       - Cross-referenced and synthesized
       - MP-specific angles
    5. Write Station 5: Contemporary (400-600 words)
       - Current affairs with full context
       - NOT "Electoral Bonds 2024" but 4-sentence paragraph
    6. Write Station 6: Model Answers
       - 3-marker: 15-20 words, full prose
       - 5-marker: 50-60 words, full prose
       - 11-marker: 200 words, full prose

NOTE: Stations 3 (visuals) and 4 (exam traps) are done in Phase 7
```

---

### Phase 7: VISUAL PRODUCTION

**What happens:** Build all SVGs, comic panels, diagrams, and scene plates.

```
PROCESS:
  For each visual in the plan:
    1. Read the visual spec from Phase 4
    2. For SVG (informational): Build with exact viewBox, shapes, labels
    3. For comic panels: 
       a. Create SVG frame with speech bubbles + fact labels
       b. Generate scene plate prompts for AI image generation
       c. Embed generated images into SVG frames
       d. Add context text below each panel
    4. For comparison tables: Build structured SVG with all data
    5. For 45-sec sketches: Create simple, reproducible diagram
    6. For data charts: Build from actual numbers in source books

IMAGE GENERATION:
  - Arena AI: Generate scene plate prompts → send to Omni Flow
  - API mode: DALL-E / Flux / Stable Diffusion via API
  - Manual: Generate prompts, user creates images externally

SVG RULES (ALWAYS):
  - Every element has educational purpose
  - Speech bubbles contain key facts (inside image)
  - Context text explains what's happening (outside image)
  - No question marks, no placeholders
  - Accessible text twin for every SVG
```

---

### Phase 7.5: CONTENT CONSOLIDATION ← NEW

**What happens:** When multiple AIs work on the same chapter, merge their outputs.

```
GSD TASK: "GSD-CONSOLIDATE-{chapter}"
  Assigned to: antigravity (Chief)  -  ONLY Chief can consolidate
  DoD:
    - All subtopic content merged into chapter HTML
    - Transitions between subtopics are smooth
    - No duplicate facts across subtopics
    - Consistent tone and style throughout
    - Cross-references between subtopics work
    - SVGs embedded in correct positions
    - Table of contents generated
    - No merge conflicts remaining

CONFLICT RESOLUTION:
  When 2 AIs wrote overlapping content:
    1. Chief reads both versions
    2. Picks the better version per section
    3. Merges unique facts from the weaker version
    4. Documents decision in merge-log.md
    5. Creates comm log: "Chose Kilo's version for Station 2 
       because it had more precise section numbers. Incorporated 
       Cline's household analogy from Station 1."
```

---

### ✅ USER CHECKPOINT 2

```
┌──────────────────────────────────────────────────────────────────┐
│  WEBAPP SCREEN: Checkpoint 2  -  Review Draft Chapter              │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐    │
│  │ CHAPTER PREVIEW                                         │    │
│  │                                                         │    │
│  │ Chapter: 01B Parliamentary Control                      │    │
│  │ Status: Draft complete, awaiting review                 │    │
│  │                                                         │    │
│  │ [View Full HTML] [View SVG Gallery] [View Model Answers]│    │
│  │                                                         │    │
│  │ COVERAGE REPORT:                                        │    │
│  │ ✅ 100% Laxmikanth facts included                       │    │
│  │ ✅ 95% D.D. Basu facts included                         │    │
│  │ ⚠️ Spectrum: 3 facts missing (dual govt revenue, etc.)  │    │
│  │ ❌ MP-specific: Sagar territories not covered           │    │
│  │                                                         │    │
│  │ DECISION:                                               │    │
│  │ ○ Approve → Proceed to Enhancement                      │    │
│  │ ○ Request Fixes → Send back to Phase 6/7                │    │
│  │ ○ Major Revision → Back to Phase 5                      │    │
│  │                                                         │    │
│  │                    [Approve and Continue →]              │    │
│  └──────────────────────────────────────────────────────────┘    │
└──────────────────────────────────────────────────────────────────┘
```

---

### Phase 8: DEPTH ENHANCEMENT

```
Phase 8: ENHANCEMENT
  For each completed subtopic:
    1. Read the authored content
    2. Check: Is coverage basic → intermediate → advanced?
       If not: Add advanced layer
       - For polity: Constitutional bench analysis, dissenting opinions
       - For economics: Mathematical models, international comparisons
       - For CS: Implementation code, complexity analysis
    3. Check: Are there enough real-life examples?
       If not: Add examples from different contexts
    4. Check: Does the cognitive ladder work?
       If not: Restructure for progressive understanding
    5. Add: Cross-references to related topics in other chapters
```

---

### Phase 9: ARTISTIC REFINEMENT

```
Phase 9: ARTISTIC REFINEMENT
  For each completed subtopic:
    1. Check: Is the opening engaging? Would a student keep reading?
    2. Check: Is the language coaching-teacher-friendly, not bureaucratic?
    3. Check: Are transitions smooth between stations?
    4. Check: Do comic panels tell a compelling story?
    5. Check: Is the visual style consistent across chapters?
    6. Polish: Typography, spacing, color consistency in SVGs
    7. Add: Memory aids, mnemonics, revision hooks
```

---

### Phase 10: VALIDATION (BDD-Driven)

```
┌──────────────────────────────────────────────────────────────────┐
│  WEBAPP SCREEN: Phase 10  -  Validation                            │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐    │
│  │ BDD VALIDATION RESULTS: Chapter 01B                     │    │
│  │                                                         │    │
│  │ FACT CHECK                                              │    │
│  │ ✅ 87/89 facts verified against source books            │    │
│  │ ❌ 2 facts need correction:                             │    │
│  │    - "Supreme Court had 4 judges" → Should be           │    │
│  │      "1 CJ + 3 judges" (D.D. Basu p.22)               │    │
│  │    - "Warren Hastings served until 1785" → Should be    │    │
│  │      "1784" (Laxmikanth p.8)                           │    │
│  │                                                         │    │
│  │ COVERAGE CHECK                                          │    │
│  │ ✅ All facts from Laxmikanth included                   │    │
│  │ ✅ All facts from D.D. Basu included                    │    │
│  │ ⚠️ Spectrum has 3 additional facts not included:        │    │
│  │    - Dual government revenue figures (p.59)             │    │
│  │    - Clive's personal wealth calculation (p.55)         │    │
│  │    - Comparative: French EIC failure at Chandernagore   │    │
│  │                                                         │    │
│  │ SVG VALIDATION                                          │    │
│  │ ✅ All SVGs have viewBox                                │    │
│  │ ✅ All SVGs have accessible text twins                  │    │
│  │ ✅ No question marks in any SVG                         │    │
│  │ ⚠️ SVG 2 (comparison table) missing 2 comparison points│    │
│  │                                                         │    │
│  │ MODEL ANSWER VALIDATION                                 │    │
│  │ ✅ 3-marker: 18 words (within 15-20 range)             │    │
│  │ ✅ 5-marker: 54 words (within 50-60 range)             │    │
│  │ ⚠️ 11-marker: 235 words (over 200-word limit by 35)    │    │
│  │                                                         │    │
│  │ EXAM SCENARIO TESTS                                     │    │
│  │ ✅ 12/14 BDD scenarios PASS                            │    │
│  │ ❌ 2 scenarios FAIL:                                    │    │
│  │    - "Student recalls council member names"             │    │
│  │      → Names mentioned in text but not highlighted      │    │
│  │    - "Student draws 45-second sketch"                   │    │
│  │      → Sketch instructions unclear (says "draw          │    │
│  │        triangle" but doesn't specify labels)            │    │
│  │                                                         │    │
│  │ OVERALL: 87% PASS → Needs minor fixes                  │    │
│  │                                                         │    │
│  │ [Auto-Fix Minor Issues] [Create Fix Tasks] [Override]   │    │
│  └──────────────────────────────────────────────────────────┘    │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐    │
│  │ RESEARCHER CROSS-CHECK                                  │    │
│  │                                                         │    │
│  │ Researcher (Arena AI) verified:                         │    │
│  │ ✅ Regulating Act 1773 provisions: CORRECT              │    │
│  │ ✅ Pitt's India Act 1784 provisions: CORRECT            │    │
│  │ ⚠️ Found additional fact: "The Act originally had       │    │
│  │    40 clauses but Parliament reduced it to 38"         │    │
│  │    Source: British Library archives                     │    │
│  │ ✅ MP-specific content: VERIFIED (Sagar territories)    │    │
│  │                                                         │    │
│  │ [Accept Research Findings] [Add to Chapter]             │    │
│  └──────────────────────────────────────────────────────────┘    │
└──────────────────────────────────────────────────────────────────┘
```

---

### Phase 10.5: REGRESSION TESTING ← NEW

**Why:** When you fix Chapter 5, you might break a cross-reference in Chapter 3 that pointed to Chapter 5.

```
GSD TASK: "GSD-REGRESSION-{chapter}"
  Assigned to: auditor1
  DoD:
    - All cross-references FROM this chapter still work
    - All cross-references TO this chapter still work
    - SVG links not broken
    - Table of contents page numbers correct
    - Index entries still point to right sections
    
BDD:
    Scenario: "Cross-reference integrity"
      Given Chapter 3 references Chapter 5 for "FR exceptions"
      When Chapter 5 content is updated
      Then the reference in Chapter 3 should still be valid
      And the linked section should still exist
```

---

### ✅ USER CHECKPOINT 3

```
┌──────────────────────────────────────────────────────────────────┐
│  WEBAPP SCREEN: Checkpoint 3  -  Final Review                      │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐    │
│  │ FINAL CHAPTER REVIEW                                    │    │
│  │                                                         │    │
│  │ Chapter: 01B Parliamentary Control                      │    │
│  │ Status: All validations passed                          │    │
│  │                                                         │    │
│  │ [View Final HTML] [Download PDF] [View Revision Pack]   │    │
│  │                                                         │    │
│  │ QUALITY SCORE: 94/100                                   │    │
│  │                                                         │    │
│  │ DECISION:                                               │    │
│  │ ○ Approve & Publish → Move to Production Build          │    │
│  │ ○ Minor Polish → Quick fix → Re-approve                 │    │
│  │ ○ Major Issues → Back to Phase 8                        │    │
│  │                                                         │    │
│  │                    [Approve and Deploy →]                │    │
│  └──────────────────────────────────────────────────────────┘    │
└──────────────────────────────────────────────────────────────────┘
```

---

### Phase 11: CROSS-CHAPTER CONSISTENCY SWEEP ← NEW

```
GSD TASK: "GSD-CONSISTENCY-001"
  Assigned to: antigravity + auditor1
  DoD:
    - Terminology consistent across all chapters
      (e.g., don't use "GG" in Ch.1 and "Governor-General" in Ch.3)
    - Date formats consistent (all "1773" not mix of "1773" and "1773 AD")
    - SVG style consistent (same color palette, font sizes)
    - Model answer style consistent (same structure across chapters)
    - Cross-chapter facts don't contradict
      (e.g., Ch.1 says "10 million died" and Ch.3 says "1 crore died"  -  
       pick one format)
    - Index and glossary complete and accurate
```

---

### Phase 12: ACCESSIBILITY + PRINT CHECK ← NEW

```
GSD TASK: "GSD-ACCESS-001"
  Assigned to: kilo (technical) + auditor2 (content)
  DoD:
    - All SVGs have aria-labels and text twins
    - All images have alt text
    - Color contrast meets WCAG AA standards
    - Font sizes readable at 100% zoom
    - Print CSS works (no broken page breaks)
    - PDF generation produces clean output
    - Table of contents has correct page numbers in PDF
    - Hyperlinks work in digital version
    - Mobile responsive (if web version)
```

---

### Phase 13: FINAL ASSEMBLY

```
GSD TASK: "GSD-ASSEMBLE-001"
  Assigned to: kilo + icline
  DoD:
    - All chapters assembled into single HTML book
    - PDF generated (print-ready, A4, margins correct)
    - Revision materials generated:
      * Flashcards (from Station 2 facts)
      * Quick notes (1-page per chapter)
      * Mind maps (SVG, printable)
      * 45-second sketch collection
      * PYQ practice set with model answers
    - Index generated
    - Glossary generated
    - Bibliography generated
    - Version tagged: v1.0
```

---

### Phase 14: DEPLOYMENT

```
GSD TASK: "GSD-DEPLOY-001"
  Assigned to: kilo
  DoD:
    - Book deployed to user-facing URL
    - All assets loading correctly
    - Search functionality working
    - Cross-references clickable
    - PDF downloadable
    - Revision materials accessible
    - User feedback form embedded per chapter
```

---

### Phase 15: USER FEEDBACK LOOP ← NEW (Continuous)

```
THIS PHASE NEVER ENDS. It runs continuously after deployment.

CYCLE:
  1. User reads chapter
  2. User submits feedback: "Section 3.2 is confusing" 
     or "Missing: 2024 SC judgment on X"
  3. Feedback creates GSD task: "GSD-FEEDBACK-{chapter}-{id}"
  4. Chief assigns to appropriate agent
  5. Agent fixes → BDD re-test → Deploy update
  6. User notified: "Chapter 3 updated based on your feedback"
  7. Version bumped: v1.0 → v1.1

FEEDBACK TYPES:
  - Factual error → Priority: CRITICAL → Fix within 24 hrs
  - Missing content → Priority: HIGH → Fix within 1 week
  - Confusing explanation → Priority: MEDIUM → Fix in next sprint
  - Visual improvement → Priority: LOW → Fix in next revision cycle
  - New current affair → Priority: MEDIUM → Add in next CA update
```

---

### Phase 16: QUALITY BENCHMARKING ← NEW (Quarterly)

```
GSD TASK: "GSD-BENCHMARK-001"
  Assigned to: auditor1 + auditor2 + researcher
  DoD:
    - Compare our coverage vs top coaching notes (Vajiram, Vision, etc.)
    - Identify topics where coaching notes are better
    - Generate improvement GSD tasks
    - Update coverage targets for next cycle
```

---

## PART 3: WEBAPP ARCHITECTURE

### Complete Screen Map

```
THE FORGE WEBAPP
│
├── 🏠 Dashboard
│   ├── All subjects with progress
│   ├── Active pipeline phases
│   └── Agent status
│
├── 📚 Subject View (/subject/:name)
│   ├── Pipeline Progress (16 phases, visual)
│   ├── Chapter Board (kanban: Blueprint → Build → Validate → Done)
│   ├── Phase-specific screens (see below)
│   └── Settings (AI config, API keys, source books)
│
├── 🔬 Phase Screens
│   ├── Phase 1: Source Ingestion (progress, chunks, facts)
│   ├── Phase 2: Syllabus Tree (interactive, expandable, editable)
│   ├── Phase 3: Coverage Heatmap (topic × book matrix)
│   ├── Phase 4: Visual Plan (SVG types, comic panels, sketches)
│   ├── Phase 5: Blueprint Editor (SpecKit viewer + editor)
│   ├── Phase 6: Content Preview (rendered HTML preview)
│   ├── Phase 7: Visual Gallery (all SVGs, comics, images)
│   ├── Phase 8-9: Enhancement (diff view: before/after)
│   ├── Phase 10: Validation Dashboard (BDD results, fact-check)
│   ├── Phase 11: Production Preview (full chapter view)
│   └── Phase 12: Published View (user-facing)
│
├── 🤖 Agent Console
│   ├── Agent Registry (all agents, branches, capabilities)
│   ├── Task Board (inbox, active, done)
│   ├── Prompt Generator (generates copy-paste prompts)
│   ├── Communication Log (chronological, filterable)
│   └── Activity Log (who did what when)
│
├── 🔗 Cross-Domain Map
│   ├── Visual graph of topic connections across subjects
│   └── Click topic → see all related content
│
└── ⚙️ Settings
    ├── AI Providers (API keys, models, rate limits)
    ├── Arena Agents (branches, repos)
    ├── IDE Agents (Kilo, Cline, iCline settings)
    └── Export/Import (backup/restore project)
```

### Tech Stack

```
Frontend:
  - Next.js 14 (App Router)
  - React 18
  - TailwindCSS
  - shadcn/ui (component library)
  - D3.js (for heatmaps, topic tree visualization)
  - Monaco Editor (for editing blueprints/specs)
  - React Flow (for cross-domain graph visualization)

Backend:
  - Next.js API Routes (simple, no separate server)
  - File system as database (reads/writes to subjects/ folder)
  - SQLite (for task tracking, activity log  -  lightweight)
  - ChromaDB (for vector DB  -  local, no cloud)

AI Integration:
  - LangChain.js (unified API for OpenAI, Anthropic, Google)
  - PDF processing: pdf-parse + unstructured.io
  - Embedding: sentence-transformers (local) or OpenAI ada-002

Infrastructure:
  - Local development (no cloud deployment needed initially)
  - Docker Compose (optional, for consistent environment)
  - Git integration (for arena agent branch management)
```

### API Structure

```typescript
// src/app/api/ structure

// Subject management
GET    /api/subjects                    // List all subjects
POST   /api/subjects                    // Create new subject
GET    /api/subjects/:name              // Get subject details + progress

// Pipeline management
GET    /api/subjects/:name/pipeline     // Get pipeline status (all 16 phases)
POST   /api/subjects/:name/pipeline/:phase/run    // Run a phase
GET    /api/subjects/:name/pipeline/:phase/status  // Phase progress

// Source ingestion (Phase 1)
POST   /api/subjects/:name/sources      // Upload PDF
GET    /api/subjects/:name/sources      // List ingested sources
GET    /api/subjects/:name/chunks       // Browse chunks

// RAG queries
POST   /api/rag/query                   // Query vector DB
// Body: { subject, query, sources: ["laxmikanth", "dd-basu"], top_k: 5 }

// Syllabus (Phase 2)
GET    /api/subjects/:name/syllabus     // Get topic tree
PUT    /api/subjects/:name/syllabus     // Update topic tree
POST   /api/subjects/:name/syllabus/generate  // AI-generate syllabus

// Coverage (Phase 3)
GET    /api/subjects/:name/coverage     // Get coverage heatmap data
GET    /api/subjects/:name/coverage/:topic  // Get topic-level coverage

// Visual plan (Phase 4)
GET    /api/subjects/:name/visuals      // Get visual plan
PUT    /api/subjects/:name/visuals/:id  // Update visual spec

// Blueprints (Phase 5)
GET    /api/subjects/:name/blueprints           // List all blueprints
GET    /api/subjects/:name/blueprints/:topic    // Get specific blueprint
PUT    /api/subjects/:name/blueprints/:topic    // Update blueprint

// Content (Phase 6)
GET    /api/subjects/:name/content/:chapter     // Get chapter content
PUT    /api/subjects/:name/content/:chapter     // Update content

// Validation (Phase 10)
POST   /api/subjects/:name/validate/:chapter    // Run BDD validation
GET    /api/subjects/:name/validate/:chapter    // Get validation results

// Task management
GET    /api/tasks                       // All tasks across subjects
GET    /api/tasks/inbox/:agent          // Tasks for specific agent
POST   /api/tasks                       // Create task
PUT    /api/tasks/:id                   // Update task status

// Prompt generation
POST   /api/prompts/generate            // Generate agent prompt
// Body: { agent, task_type, subject, chapter }
// Returns: Copy-paste ready prompt

// AI integration
POST   /api/ai/process                  // Process with API key
// Body: { provider, model, prompt, context }
// Returns: AI response

// Activity log
GET    /api/activity                    // Get activity log
POST   /api/activity                    // Append to activity log

// Communication
GET    /api/comms/:subject              // Get comm threads
POST   /api/comms                       // Create comm entry
```

---

## PART 4: ADDITIONAL PIPELINES

### Pipeline 2: "Import Existing Book" (for books already written)

```
For economy/ and history/ which already have HTML chapters:
  
  Phase I-1: Import existing HTML chapters
  Phase I-2: Extract facts into structured format
  Phase I-3: Run coverage analysis against source books
  Phase I-4: Identify gaps (missing facts, missing visuals)
  Phase I-5: Enhancement (fill gaps, improve SVGs)
  Phase I-6: Validation (BDD + fact-check)
```

### Pipeline 3: "Current Affairs Updater" (periodic)

```
Monthly/Quarterly:
  Phase CA-1: Scan for new SC judgments, government notifications
  Phase CA-2: Map new events to existing topics
  Phase CA-3: Generate context paragraphs for each event
  Phase CA-4: Insert into relevant chapters (Station 5)
  Phase CA-5: Validate insertions don't break existing content
```

### Pipeline 4: "Cross-Domain Connector" (when adding new subject)

```
When a new subject is added:
  Phase CD-1: Identify cross-domain topics (blockchain ↔ economics ↔ CS)
  Phase CD-2: Create cross-reference entries
  Phase CD-3: Update existing chapters with "See Also" links
  Phase CD-4: Generate cross-domain comparison content
```

### Pipeline 5: "Revision Material Generator"

```
After a chapter is complete:
  Phase R-1: Generate flashcards from Station 2 facts
  Phase R-2: Generate quick-notes (1-page summary)
  Phase R-3: Generate mind map (SVG, printable)
  Phase R-4: Generate PYQ practice set with answers
  Phase R-5: Generate 45-second sketch collection
```

### Pipeline 6: "Quality Improvement Loop"

```
Continuous (runs after every N chapters):
  Phase Q-1: Compare our coverage vs. top coaching notes
  Phase Q-2: Identify topics where coaching notes are better
  Phase Q-3: Generate improvement plan
  Phase Q-4: Execute improvements
  Phase Q-5: Re-validate
```

---

## PART 5: COMPLETE PIPELINE SUMMARY

```
┌─────────────────────────────────────────────────────────────────────┐
│                    THE FORGE  -  PIPELINE MAP                          │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  PIPELINE 1: CREATE NEW BOOK (Primary)                              │
│  ═══════════════════════════════════════                             │
│  P0 Setup → P1 Ingest → P1.5 Validate → P2 Syllabus → P2.5 Reconcile│
│  → P3 Coverage → P4 Visual Plan                                     │
│                                          │                          │
│                               ┌── USER CHECKPOINT 1 ──┐            │
│                               │                        │            │
│  P5 Blueprint ────────────→ P6 Content → P7 Visuals             │
│                                                   │                 │
│  P7.5 Consolidate ────────────────────────────→ │                 │
│                                                   │                 │
│                               ┌── USER CHECKPOINT 2 ──┐            │
│                               │                        │            │
│  P8 Enhance → P9 Artistic → P10 Validate → P10.5 Regress         │
│       ↑                              │                              │
│       └──────── REWORK ──────────────┘ (if validation fails)        │
│                                      │                              │
│                               ┌── USER CHECKPOINT 3 ──┐            │
│                               │                        │            │
│  P11 Consistency → P12 Accessibility → P13 Assemble → P14 Deploy │
│                                                                     │
│  PIPELINE 2: IMPORT EXISTING BOOK                                   │
│  ═════════════════════════════════                                   │
│  I1 Import → I2 Extract → I3 Coverage → I4 Gaps → I5 Fix → I6 QA  │
│                                                                     │
│  PIPELINE 3: CURRENT AFFAIRS UPDATER (Monthly)                      │
│  ════════════════════════════════════════════════════════════════   │
│  CA1 Scan → CA2 Map → CA3 Write → CA4 Insert → CA5 Validate       │
│                                                                     │
│  PIPELINE 4: CROSS-DOMAIN CONNECTOR (On new subject)               │
│  ══════════════════════════════════════════════════════════════════   │
│  CD1 Identify → CD2 Cross-ref → CD3 Update → CD4 Compare          │
│                                                                     │
│  PIPELINE 5: REVISION MATERIAL GENERATOR (Per chapter)             │
│  ══════════════════════════════════════════════════════════════════   │
│  R1 Flashcards → R2 QuickNotes → R3 MindMap → R4 PYQ → R5 Sketch  │
│                                                                     │
│  PIPELINE 6: QUALITY IMPROVEMENT LOOP (Continuous)                  │
│  ══════════════════════════════════════════════════════════════════   │
│  Q1 Compare → Q2 Identify → Q3 Plan → Q4 Execute → Q5 Validate    │
│       ↑                                                  │          │
│       └──────────────────────────────────────────────────┘          │
└─────────────────────────────────────────────────────────────────────┘
```

---

## PART 6: EXECUTION APPROACH (3 Modes)

### Mode 1: Fully Automated (API Keys)

```
User provides API keys → system runs pipeline automatically
  - Best for: Phase 1 (ingestion), Phase 3 (coverage), Phase 10 (validation)
  - AI processes chunks in batches
  - Progress shown in real-time on webapp
  - User reviews at checkpoints
```

### Mode 2: Arena AI (Prompt Generation)

```
System generates prompts → user copies to Arena AI → pastes response back
  - Best for: Phase 5 (blueprints), Phase 6 (content authoring)
  - Webapp shows: "Copy this prompt for Implementor1" [📋]
  - User pastes response: "Paste Implementor1's output here" [📥]
  - Or: Arena AI commits directly to branch → webapp detects new files
```

### Mode 3: IDE AI (MCP/Skill Files)

```
System generates MCP tasks → Kilo/Cline/iCline execute in VS Code
  - Best for: Phase 7 (SVG production), Phase 9 (artistic refinement)
  - Webapp creates task files in 05-tasks/inbox/
  - IDE AI reads task files, executes, commits
  - Webapp detects commits, updates progress
```

### How User Interacts

```
┌──────────────────────────────────────────────────────────────────┐
│  WEBAPP SCREEN: Pipeline Execution                               │
│                                                                  │
│  Current Phase: Phase 5  -  Blueprint Creation                     │
│  Chapter: 01B  -  Parliamentary Control                            │
│  Progress: ██████░░░░ 60% (4/6 subtopics)                       │
│                                                                  │
│  EXECUTION MODE:                                                 │
│  ○ Auto (API)  -  Using Anthropic Claude-3.5-Sonnet                │
│  ● Arena AI  -  Generating prompts for Implementor1                │
│  ○ IDE AI  -  Creating tasks for Kilo                              │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐    │
│  │ CURRENT TASK: Blueprint for 01B.3 (Charter Acts)        │    │
│  │                                                         │    │
│  │ Generated Prompt for Implementor1:                      │    │
│  │ ┌──────────────────────────────────────────────────┐    │    │
│  │ │ You are Implementor1 on branch arena/fee670f7-mp │    │    │
│  │ │ Read: subjects/polity/00-source-maps/chunks/     │    │    │
│  │ │   laxmikanth/ch-01-historical-background.md      │    │    │
│  │ │   (lines 120-180, covering Charter Acts)         │    │    │
│  │ │ Read: .forge/skills/content-author.yaml          │    │    │
│  │ │ Read: .forge/templates/speckit-chapter.md         │    │    │
│  │ │                                                  │    │    │
│  │ │ Create the SpecKit blueprint for subtopic 01B.3  │    │    │
│  │ │ (Charter Acts 1793, 1813, 1833, 1853)           │    │    │
│  │ │                                                  │    │    │
│  │ │ Fill ALL 6 stations. Include:                    │    │    │
│  │ │ - All facts from Laxmikanth pp.9-12              │    │    │
│  │ │ - All facts from D.D. Basu pp.25-28              │    │    │
│  │ │ - SVG spec: Timeline showing evolution of        │    │    │
│  │ │   Charter Acts (use speckit timeline format)     │    │    │
│  │ │ - Model answers for MPPSC (3/5/11 markers)      │    │    │
│  │ │                                                  │    │    │
│  │ │ DO NOT STOP. Use [VERIFY] tags for uncertainties │    │    │
│  │ │ Write to: subjects/polity/01-parts-and-          │    │    │
│  │ │   blueprints/part-01/ch-01b/subtopics/           │    │    │
│  │ │   01b.3-charter-acts.md                          │    │    │
│  │ │                                                  │    │    │
│  │ │ Commit with message:                             │    │    │
│  │ │ "feat(polity): blueprint 01B.3 charter acts"     │    │    │
│  │ └──────────────────────────────────────────────────┘    │    │
│  │                                          [📋 COPY]      │    │
│  │                                                         │    │
│  │ Paste Response (or auto-detect from git):               │    │
│  │ ┌──────────────────────────────────────────────────┐    │    │
│  │ │ [Paste arena AI response here]                   │    │    │
│  │ │                                                  │    │    │
│  │ │              OR                                  │    │    │
│  │ │                                                  │    │    │
│  │ │ ☑ Auto-detect from branch arena/fee670f7-mp      │    │    │
│  │ │   Last commit: 2 min ago                         │    │    │
│  │ │   "feat(polity): blueprint 01B.3 charter acts"   │    │    │
│  │ │   [Pull & Process]                               │    │    │
│  │ └──────────────────────────────────────────────────┘    │    │
│  │                                          [📥 SUBMIT]    │    │
│  └──────────────────────────────────────────────────────────┘    │
└──────────────────────────────────────────────────────────────────┘
```

---

## THE FINAL PROMISE

```
INPUT:  PDFs + Syllabus + API Keys (or Arena/IDE agents)
OUTPUT: Complete, self-explanatory book where:
        - Every topic is covered basic → advanced
        - Every fact is sourced and verified
        - Every concept has visual explanation (SVG + comic)
        - Every exam angle is covered (traps, model answers, sketches)
        - Every current affair has full context
        - Every cross-domain connection is linked
        - A student can read it and need NOTHING ELSE

The webapp runs the pipeline.
The pipeline produces the book.
The book teaches the student.
No bureaucracy. No stopping. No excuses.
```

**Ready to start building this webapp? I can begin with the project scaffold and Phase 0 + Phase 1 implementation right now.**