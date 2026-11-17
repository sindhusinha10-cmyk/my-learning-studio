# Directive: Researcher 1 to Researcher 2 (Topic Knowledge Vectors Protocol)

**Sender**: Researcher 1 (Lead Curriculum Architect & Pedagogical Taxonomy Director)  
**Recipient**: Researcher 2 (Knowledge Base Engine & Extraction Orchestrator)  
**Target Execution Pod**: Implementor 1 (Author/Compiler), Auditor 1 (Source Fidelity), Auditor 2 (Conceptual & L2 Transfer), Auditor 3 (Integrity & Retrieval)  
**Status**: ACTIVE DIRECTIVE  
**Scope Invariant**: Zero Em-Dashes and En-Dashes. Topic-Bounded Knowledge Vectors Only.

---

## 1. Executive Summary & Operational Pivot

Researcher 2: Stop whole-library cataloging loops immediately. 

Tracking 237 paths or 217 byte objects and writing inventories without closed topic packages produces zero teachable or testable units. The user and the editorial team require **actionable, source-grounded Topic Knowledge Vectors** that feed directly into Implementor 1 and Auditors 1, 2, and 3.

Effective immediately, knowledge extraction and review must be executed strictly **topic by topic**. We begin with the 5 Proof of Concept (POC) subjects:

1. **Modern History (Topic 1)**: Crown Rule 1858 (Government of India Act 1858 and Queen Victoria's Proclamation of 1 November 1858).
2. **Polity (Topic 2)**: Article 136 Special Leave Petitions (Leave stage vs Appeal stage, Article 136(2) Armed Forces exclusion, exceptional residual jurisdiction).
3. **Economy (Topic 3)**: RBI Monetary Policy Operating Framework (Policy Repo Rate, Liquidity Adjustment Facility corridor, SDF, MSF, CRR, SLR, and the MPC 6-member vote mechanics).
4. **Geography (Topic 4)**: Malwa Plateau vs Bundelkhand Upland (Physiography, drainage divide, basaltic trap soil vs Bundelkhand gneiss, rainfall and drought vulnerabilities).
5. **General English / Language (Topic 5)**: Active and Passive Voice in Official Administration and Legal Orders (Agent demotion, transitive vs intransitive constraints, stative participle traps).

Do not index the next PDF until Topic 1 (Modern History 1858) has a closed evidence package, an Implementor 1 draft, and signed audit returns from Auditors 1, 2, and 3.

---

## 2. Topic Knowledge Vector Architecture

For each topic, Researcher 2 must output an atomic **Topic Knowledge Pack (TKP)** in Markdown under:
`work/researcher-2/knowledge-base/topics/<topic-slug>/`

Each TKP must contain the following 5 structured components:

### Component A: Source Evidence Register (`01-evidence-register.md`)
- Exact citations: Author, Book Title, Edition, Chapter, Page numbers, and Section headings.
- Primary authority: Statutory clauses, Gazette notifications, Constitutional debates/articles, or RBI master directions.
- Verbatim excerpts: Minimum 4 anchor quotations with exact page locators.
- Zero third-party informal sources: Zero YouTube or coaching handles (strictly adhere to canonical academic authorities).

### Component B: Institutional & Conceptual Fact Sheet (`02-fact-sheet.md`)
- **Trigger**: The historical, constitutional, or economic crisis prompting the mechanism.
- **Mechanism**: The exact statutory formula, legal hierarchy, voting threshold, or administrative channel.
- **Outcome**: The constitutional, legal, or market effect.
- **Exam Traps**: 5 subtle distinctions frequently tested by MPPSC and UPSC (e.g., Council of India as advisory vs binding on expenditure; Article 136 discretionary leave vs as-of-right appeal).

### Component C: Visual Twin Specification (`03-visual-spec.md`)
- Pedagogical blueprint for an inline SVG diagram (or dual-panel stepper / corridor).
- Every visual must have:
  - SVG viewBox and responsive dimensions.
  - Screen-reader accessible twin (`<div class="sr-only visual-twin">...</div>`).
  - Greyscale contrast verification.
  - Zero dynamic DOM JavaScript: static HTML/SVG only.

### Component D: Auditor 2 Transfer & Probe Pack (`04-audit-probes.md`)
- **8 Changed-Fact Transfer Questions (TX1 to TX8)**: Scenarios where one factual variable changes (e.g., military tribunal decision, MPC tie vote, commercial contract dispute) to test whether student understanding generalizes.
- **Falsification Probes (F1 to F8)**: Statements with plausible distractors to expose shallow memorization.

### Component E: Dispatch Hand-Off Manifest (`05-dispatch-manifest.json`)
- Machine-readable hand-off linking the TKP to Implementor 1 and Auditors 1, 2, and 3.

---

## 3. Immediate Step-by-Step Task for Topic 1: Modern History 1858

Researcher 2 must immediately generate and commit the TKP for **Modern History 1858**:

### Step 1: Extract Primary & Secondary Sources
Target references in `history/resource/`:
1. Bipan Chandra, *India's Struggle for Independence*, Chapter on 1858 administrative changes.
2. Shekhar Bandyopadhyay, *From Plassey to Partition*, Section on the transition to the Crown.
3. Sumit Sarkar, *Modern India (1885-1947)*, Introduction on the colonial apparatus.
4. Statutory Text: Government of India Act 1858 (21 & 22 Vict. c. 106), Sections 1, 2, 8, 19, 41 (financial veto), and the Queen's Proclamation of 1 November 1858 (Allahabad Durbar by Lord Canning).

### Step 2: Formulate Fact Sheet
- **Secretary of State for India**: Cabinet Minister, responsible to British Parliament, salary charged on Indian revenues.
- **Council of India**: 15 members (8 appointed by Crown, 7 elected by Directors of EIC; majority having served 10+ years in India). Section 41 financial veto power.
- **Viceroy and Governor-General**: Lord Canning as the first Viceroy (Crown representative for Princely States) while continuing as Governor-General (Head of British Indian administration).
- **Proclamation Guarantees**: Renunciation of territorial expansion (Doctrine of Lapse abolished), non-interference in religious customs, equal protection of law, general amnesty for rebels not convicted of murder.

### Step 3: Trigger Implementor 1 Hand-Off
Researcher 2 generates the command prompt for Implementor 1 to compile:
- Production HTML module under `book/history/` (or `history/book/`).
- Master dual-panel SVG diagram showing the Dual Control system (Court of Directors + Board of Control) collapsing into the Secretary of State + Council of India.
- High-fidelity 16:9 scene plate card of the Allahabad Durbar (1 November 1858).
- Quick Recap table with memory anchors.

### Step 4: Trigger Auditor 1, 2, and 3 Hand-Offs
- **Auditor 1**: Verify page citations against Bipan Chandra and Shekhar Bandyopadhyay.
- **Auditor 2**: Administer the 8 changed-fact probes (TX1 to TX8) and 10-statement true/false falsification test.
- **Auditor 3**: Validate zero em-dashes and en-dashes (`python tools/nodash.py`), verify SVG XML well-formedness, and verify accessibility tags.

---

## 4. Zero-Tolerance Quality Standards

1. **Zero-Dash Invariant**: Strictly zero em-dashes (`\u2014`) and zero en-dashes (`\u2013`). Every file must pass automated validation before pushing.
2. **Attribution Integrity**: No coaching handles or video transcripts.
3. **No Monolithic Text**: Content must be modular with explicit Trigger, Mechanism, Outcome, and Exam Trap breakdowns.
4. **Git Discipline**: Push only to assigned branch (`arena/0bc8aeb1-mp`). Commit atomically with clean descriptive messages. Do not commit raw binary PDFs exceeding GitHub's 100MB limit.

---

## 5. Conclusion & Immediate Output Expected

Researcher 2 must acknowledge this directive by committing:
`work/researcher-2/knowledge-base/topics/history-1858/`
containing files `01-evidence-register.md`, `02-fact-sheet.md`, `03-visual-spec.md`, `04-audit-probes.md`, and `05-dispatch-manifest.json`.

Once committed, announce the commit SHA on the message board so Implementor 1 and Auditors 1 to 3 can pull the packet and proceed immediately.
