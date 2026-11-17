# Architecture, Part 1 of 4: Foundations, Goal Engine, Knowledge Base, Representation Layer

You were right that my last version was thin. It listed phases but did not show how goals, questions, tests, the knowledge base and visuals connect. This version is built to be detailed.

**Plan of the four parts**

| Part | Content |
|---|---|
| **1 (this one)** | Layered architecture, Goal Tree, question system, confusion protocol, Knowledge Base in full, Representation and Scene Panel layer (your catalogue absorbed) |
| **2** | Phases P0-P9: goal questions, self-inquiry seeds, test questions, branches, outputs, roles, exit and return routes |
| **3** | Phases P10-P15, Betterment Summit procedure, full test system, Omni Flow production pipeline |
| **4** | Webapp task, data and status schema, five POC topics through the engine, ledger seed, owner questions, self-audit |

I could not verify any repository fact. Everything below is design.

---

## 1. Architecture at a glance

```
OWNER ── authority: scope, rights, privacy, provider/web access, budget, release
│
├─ L7 LEDGER        decisions · questions · branches · provenance (read-before-work, write-after-work)
├─ L6 ORCHESTRATION Arena direct mode  |  Webapp dispatcher mode   (same phase contracts)
├─ L5 VERIFICATION  phase tests → artifact tests → system tests → Betterment Summit → release gate
├─ L4 PRODUCTION    P0…P15 per topic (micro) inside the book lifecycle (macro)
├─ L3 REPRESENTATION pattern library · Scene Panels (image under SVG) · SVG · Omni Flow batches
├─ L2 INQUIRY ENGINE goal tree · topic anatomy · free question generation · branches · confusion protocol
└─ L1 KNOWLEDGE     K0-K3 · claim store · entity registry · current-affairs layer · visual inventory
```

Three rules cut across every layer:
- **Freedom in creation, discipline in verification.** The AI generates questions and solutions freely. Recording, independent testing and traceability are mandatory.
- **The KB, the app and the AI are never truth authorities.** Sources are. Everything else is recall and orchestration.
- **Nothing is called done without evidence for the declared scope.** Untested means NOT RUN, never PASS.

---

## 2. The Goal Tree: how goals align everything

You asked that goals be defined first from questions, and that work and testing then be aligned to them. This is the mechanism.

```
G0  Product goal      A learner understands, reasons, retrieves, transfers; content is accurate and accessible
 └─ G1 Topic Goal Charter   (written per topic, from questions, before any content)
     └─ G2 Phase goals       (each phase states which G1 goals it advances and what must be true at exit)
         └─ G3 Test questions (each traces to one or more goals)
```

### 2.1 Topic Goal Charter
Written in P0 and P2 by the author AI, challenged by a peer, and locked in the ledger. Fields:

| Field | Meaning |
|---|---|
| Learner puzzle | The real question or confusion that starts the lesson |
| Observable outcomes | What the learner can do afterwards: compare, trace, compute, locate, transform, justify |
| Misconception targets | Wrong beliefs this topic must dislodge |
| Evidence obligations | Claims that must be sourced, exact text needed, data and as-of needs |
| Representation obligations | Relations the learner must perceive (not a count of visuals) |
| Depth boundary | What changes an outcome (in) versus extension (out) |
| Recap obligation | Which validated facts feed the Quick Recap |
| Accessibility obligations | Text twin, keyboard, print, language |
| Exclusions | What is deliberately not covered, and why |

Each line gets a goal ID (`G1-ART136-03`). A goal must be observable, falsifiable and learner-centred. "Cover Article 136" fails. "Learner can say why an SLP can be dismissed without any ruling on merits, and what that does and does not mean for the High Court judgment" passes. This is only an illustration of the form. The legal content is unverified.

### 2.2 Traceability matrix (the alignment mechanism)
A table of goals against the tests that probe them.
- **Orphan goal** (no test) is a defect. The goal is untestable or untested.
- **Orphan test** (no goal) is a signal. Either a goal is missing, which gets added, or the test is waste, which gets dropped.
- **Goal drift control.** If testing shows a goal was wrong or weak, the goal is revised through a ledger supersession record. It is never silently reinterpreted.
- **Goal quality test**, run by the peer: could two reviewers independently decide pass or fail from this wording?

### 2.3 Phase goals
At phase start the AI answers: *which topic goals does this phase advance, and what must be true when it ends?* Example for source validation: "Every claim feeding G1-03 and G1-05 survives a hostile reviewer retrieving the source page." The phase's test questions are written from that.

---

## 3. The question system

### 3.1 Three layers, three askers

| Layer | Asker | Purpose | Freedom |
|---|---|---|---|
| **L1 Production questions** | Author AI | What do I need to know to do this well? | Completely free, no script |
| **L2 Phase test questions** | An auditor, never the author | What would prove this phase's output wrong, incomplete or misleading? | Free to generate, but must trace to goals |
| **L3 System and Summit questions** | Peer panel plus owner | Can the whole thing be meaningfully better? | Structured by dimensions |

The P0-P15 bank from your brief is not a script for authors. Auditors use it as a **missing-class net**: "did this topic ever ask a falsification question, a source-validity question, a misconception question, an accessibility question?" A missing class is a finding. A question not recited is not.

### 3.2 How questions are generated freely but not blindly
Subject folders decide nothing. The author runs a **topic anatomy scan**, then generates questions per structure found.

| Structure | Signature questions | Evidence standard | Cost of ignoring it |
|---|---|---|---|
| Chronology | Event date or document date? What fixed the order? | Dated sources, with date type stated | Dates conflated |
| Causation | Mechanism or just sequence? Alternative causes? | Argued inference, labelled as such | Post hoc errors |
| Comparison | Same dimensions on both sides? | Parallel evidence | Apples-to-oranges |
| Process or gate | Steps, branch conditions, exits, feedback? | Procedure text | Missing exceptions |
| Spatial | Scale, boundary type, projection, date? | Sourced map or dataset | Misleading maps |
| Quantitative | Units, base, denominator, assumptions, as-of? | Official data, recomputed | Silent errors |
| Textual or legal | Exact words, operative clause, current status? | Verbatim source plus version | Paraphrase drift |
| Doctrinal | Holding vs rationale vs dissent vs commentary? | Case text | Overstated holdings |
| Source-critical | Who wrote this, for whom, why? | Provenance analysis | Treating a source as infallible |
| Linguistic | Form, meaning, register, exception? | Grammar reference plus corpus sense | Rule without use |
| Human narrative | Whose experience, what choice, what is documented? | Documented detail | Invented motive or dialogue |
| Physical or ecological process | What drives the pattern? Spatial variation? | Scientific sources | Label memorization |
| Institutional | Who acts, at which stage, under what authority? | Statute, rules | Role confusion |

A single topic usually has several structures. A Geography topic with a reorganization law gets the textual-or-legal standard for that fragment.

### 3.3 Discovering what you don't know you don't know
You asked me to think about what is missing. Every phase includes these meta-questioning moves, run by the author and repeated by the auditor:

1. **Pre-mortem.** Assume this topic shipped and a learner was misled or an expert laughed. Write the three most likely reasons. Each becomes a test.
2. **Three outsiders.** Ask the questions of a naive learner, a domain expert and a hostile fact-checker. Record what each would ask that the author did not.
3. **Inversion.** What is the strongest case that the lesson's central claim is wrong or incomplete?
4. **Adjacent-discipline scan.** Which neighbouring discipline would change an answer here? Use the anatomy table.
5. **Missing-class sweep.** Compare the question log against the bank's classes.
6. **Vocabulary sweep.** Which terms mean something different elsewhere in the book or discipline?
7. **Freshness sweep.** Which claims can expire?
8. **Consultation.** If the above still leaves doubt, run §4.

### 3.4 Question record
The 13-field record from your brief is kept. Two additions:
- `goal_ids`: the goals this question serves.
- `generated_by`: author-free, auditor-free, consultant, or bank-net. This is how you see where questions really came from.

---

## 4. Confusion protocol: options, recommendation, consultation

Triggers: IF UNCERTAIN, a representation fork, conflicting sources, a scope or boundary doubt, or a design disagreement.

**Decision Brief** (the artifact):
1. Decision statement and the goals it affects.
2. Two or more options. Representation choices need three structurally different ones.
3. For each option: what it clarifies, what it hides, evidence needed, cost, risk, and a **falsifier** (an observation that would show it wrong).
4. The author's recommendation and rationale.
5. Question to the consultant: confirm, choose another, or **improve the recommendation**.

**Consultation rules**
- The consultant must not be the author.
- A consultant is defined by **role and capability**, not brand: independent reasoning model, vision-capable model, language specialist, human domain reviewer.
- The consultant's answer, dissent and final choice are recorded in the ledger.
- If no consultant is available, the decision is marked **provisional**. Unaffected work continues. Nothing stops globally.
- **Disclosure tiers.** Sending material to an outside free AI is an upload and rights matter that you have not approved. Until you decide, use:
  - **Tier 0:** questions and structure only, no source content.
  - **Tier 1:** short claim statements and brief snippets.
  - **Tier 2:** full source text, which needs your approval, especially for copyrighted books.

---

## 5. Knowledge Base architecture (K-track)

Your sequence is right: per-book knowledge, then consolidated topic-wise knowledge, then arrange, blueprint and enrich, then a final no-fact-missed check. Below is the detailed design with the gaps closed.

### 5.1 Principles
1. **The unit is the atomic claim, not the text chunk.** Each claim keeps its source and locator, so retrieval can never detach a fact from its origin.
2. **A book is a source, not truth.** A claim found in a book is `book_attested`. It becomes `source_verified` only after checking a higher-tier or independent source. This stops book errors from becoming "knowledge". Your History audits already found later tradition presented as settled fact.
3. **Our own generated chapters are not independent sources.** If the repo's book chapters were AI-written, they carry `origin: internal_generated` and may not corroborate any claim. Otherwise the KB would verify itself in a circle. External published sources carry `origin: external_published`.
4. **Conflicts are preserved**, as linked pairs with resolution pending, never averaged.
5. **Retrieval is recall, not authority.** Vector search proposes candidates. The claim store verifies, and the original page decides.
6. **Completeness is measured, not claimed.** "Without missing any fact" cannot be proven absolutely. It can be bounded by page coverage, sampled recall and disposition of every claim (see §5.6).
7. **The knowledge base is append-only and versioned.** Corrections supersede, they do not overwrite.

### 5.2 Source authority tiers
Used for corroboration and conflict resolution:

| Tier | Examples |
|---|---|
| T1 Primary or official | Constitution text, statutes, judgments, official reports, RBI and Census releases, inscriptions, contemporary documents |
| T2 Scholarly | Peer-reviewed work, standard reference texts |
| T3 Derived or exam literature | Coaching or guide books, summaries |
| T4 Internal generated | Our own AI-produced chapters and notes (never corroborating) |

A T3 claim can be used with a T1 or T2 locator pending. A consequential claim stays at `book_attested` until verified up the tiers.

### 5.3 Stages in detail

#### K0: Source inventory and integrity
- **Goal:** know exactly what we hold.
- **Self-questions:** Is each file readable? Text layer or scan? Which languages? Which edition or date? Duplicate or near-duplicate of another file? Rights status? Is it external or internal-generated?
- **Output:** a source register with one row per file: `source_id`, path, SHA-256, format, page count, language(s), text layer or scanned, edition and year, type, authority tier, `origin`, rights status, duplicate-of, unreadable pages.
- **Tests:** the page count matches the renderable pages. Every file has a hash. Near-duplicates are detected and linked, not silently merged. Every source has a tier and an origin.
- **IF UNCERTAIN (rights or edition):** keep the source in the register as `rights_unknown`, and exclude it from any external-disclosure tier.
- **Writer:** one inventory writer. **Reviewer:** Auditor 3.

#### K1: Per-book extraction
- **Unit of work:** a page region, such as a paragraph, table, figure or box, not a whole page blindly.
- **Extraction principle:** extract *what the page says*, not what is true. No outside knowledge is injected. Preserve hedges ("believed", "approximately"). Keep AI commentary in a separate `ai_note` field.
- **Output types:**
  - claims
  - terms and definitions, with Hindi and English aliases
  - entities (people, places, laws, institutions, bodies, schemes)
  - data tables, with units, base and as-of
  - verbatim quotations, with page
  - figure and map descriptions, as the facts they carry
  - cross-references
  - source hedges
  - exam-relevance signals, if the book has them
- **Page ledger:** every page gets a record: number of claims extracted, or a reason (blank, index, decorative, unreadable, image-only pending). This ledger makes coverage checkable.
- **Parallelism:** per book, and per chapter within a book. The writer owns one book's KB file, and no two writers touch the same file.
- **Fails when:** OCR corrupts numerals, tables flatten wrongly, footnotes detach from claims, Hindi diacritics break, or the extractor "fixes" a book's error from memory. K2 tests all of these.

#### K2: Extraction validation (a different role from K1)
- **Precision test:** does the claim match the page image?
- **Recall test:** a second independent extraction (different model or human) on a sample, diffed against the first, to estimate what K1 missed.
- **Stratified sampling:** random pages, plus **high-risk strata sampled harder**: numbers, dates, quotations, legal text, tables, Hindi passages, and pages with figures.
- **Acceptance:** based on measured error rates, with thresholds set by the Auditor and approved by you. I won't invent a number. For any topic in the POC, quotations and numerical claims are checked **100%**.
- **Failure route:** re-extract the affected book or section, then analyse the error pattern (for example, "tables always break"). Fix the method, not just the instances.
- **Reviewer:** Auditor 1 (fidelity), Auditor 3 (schema and IDs).

#### K3: Topic consolidation
- **Problem:** topics are not final until P2, but consolidation needs topics. So the **topic KB is a materialized view, not a copy**. It is a manifest of claim IDs, the query that produced it, and the date, rebuilt when the claim store changes.
- **Steps:**
  1. **Entity resolution.** Merge aliases such as "Art. 136", "Article 136" and Hindi forms. Keep the alias list as evidence, not guesswork.
  2. **Fact clustering.** The same fact in five books becomes one cluster with five attestations. Distinct facts are never merged because they look similar ("Article 132" is not "Article 133"; a date shared by two events stays two facts).
  3. **Conflict detection.** The same entity and attribute with different values creates a conflict pair with its sources and tiers.
  4. **Many-to-many topic tagging.** A claim can serve several topics.
  5. **Concept graph.** Prerequisite and relation edges, which feed P3 gap analysis.
  6. **Coverage map.** Per concept: which books cover it and how deeply. Thin coverage is flagged.
- **Tests:** cluster precision on a sample, to confirm distinct facts were not merged. Conflict recall using **seeded** known conflicts. Alias evidence exists for every merge.

#### Side layers

| Layer | Purpose | Rules |
|---|---|---|
| **KB-C current affairs and volatile facts** | Dated claims: rates, office-holders, schemes, judgments, statistics | Every claim has `as_of`, source tier and a freshness window. Kept separate from static claims. Populated during per-topic enrichment, and re-swept in the Summit. Needs your web-research authorization (see questions). |
| **KB-V visual inventory** | Maps, diagrams and tables found in books | Describe the facts each figure carries. Note the rights status of the image. A figure may be the only place a fact lives. |
| **Entity and term registry** | Stable IDs for people, places, laws, terms | EN, HI and transliteration aliases. Supports glossary and cross-links. |

### 5.4 Claim record (file-based MVP, no database until authorized)

```yaml
claim_id: stable-id-independent-of-title
text: "..."
claim_type: verbatim | paraphrase | inference | data_point | interpretation | definition
topic_tags: [ ]                      # many-to-many, view-based
source: {source_id, edition, page, region, locator, source_sha}
origin: external_published | internal_generated
source_tier: T1 | T2 | T3 | T4
hedge_in_source: "believed"|null
verification: book_attested | source_verified | conflicted | disproved | unverified
conflicts_with: [claim_id]
cluster_id: fact-cluster-id
as_of: date|null
volatility: static | slow | volatile
extraction: {model_or_human, date, kb_revision}
review: {k2_status, reviewer, date}
status: active | pending | superseded
superseded_by: claim_id|null
```

### 5.5 Retrieval and token economy
- **Two-layer retrieval:** vector recall, then claim-store verification, then original page for final check.
- **Local-first embeddings.** Default is a local model, so no source goes to a provider without your approval. The embedding model version is pinned, and the index is bound to a KB revision. A stale index is detected, not trusted.
- **Retrieval test:** per POC topic, write the questions a learner or author would ask and the gold claim IDs that should come back. Measure whether they do. This is how we know the vectors work.
- **Topic Context Pack** is what an author receives instead of raw books: the goal charter, the claim slice, conflicts, gaps, shortlisted representation patterns and applicable as-of notes. That is where the token saving comes from, and it is the same pack for Arena and for external AIs.

### 5.6 What "no fact missed" means operationally
Four measurable conditions:
1. **Page coverage 100%.** Every page has a ledger record.
2. **Sampled recall** at or above the agreed threshold.
3. **Disposition of every claim in a topic view:** used in the lesson, used in Quick Recap, placed in an extension, excluded with a recorded reason, or pending.
4. **External sweep done:** internet and current-affairs checks add claims the books lack, marked with their own tier and as-of date.

Anything weaker than all four cannot be reported as "complete".

### 5.7 Build order and a risk I recommend we avoid
Building the whole library before any topic ships delays what you actually want to see. I recommend **two tracks in parallel:**
- **Track A, the full library build.** K0→K3 for all books runs in the background.
- **Track B, the POC slice.** For the five POC topics only, run K0-K3 on the relevant books and chapters first, so the topics can proceed to P0 while Track A continues. Slice outputs use the same schema, so they merge into Track A without rework.

Roles in the K-track: R1 owns schema and handoffs. R2 prepares extraction guidance and consolidation drafts. Auditor 1 does K2 fidelity. Auditor 3 does schema, IDs and index tests. Arena or Kilo run the extraction. Implementor 1 is not involved until the app reads the KB.

---

## 6. Representation layer: what to show and how to teach with it

I have read both catalogues you shared. The first lists chart types. The second says to choose by the **question the viewer has**, to be **honest about evidence**, and to treat "image for atmosphere, SVG for meaning" as the rule. I adopt the second as the design philosophy and the first as part of the pattern library. Your instruction to ignore the subject label applies here too. The catalogues are written for History, but the patterns are reusable across subjects. I tag them by **the relation they show**, not by subject.

### 6.1 Selection procedure (per concept that needs a visual decision)
1. **What must the learner perceive?** One relation: order, place, power, mechanism, comparison, evidence, change, transformation.
2. **Does the evidence support it?** This is a **data sufficiency gate**. Some patterns need data the sources may not have.
3. **Pull candidates from the library by relation.** Choose three structurally different ones, or fewer if fewer real ones exist, or none.
4. **Choose honesty devices** (§6.3).
5. **Peer selects or rejects, adds a concrete betterment, and sets a falsification test** (a learner test that would show the visual misleads).
6. **Decide the role of image and story** (§6.4-6.5).

### 6.2 Pattern library (seeded from your two catalogues, extended)
Each entry has a *when not to use* rule. Pattern families:

| Relation to show | Patterns | Data needed | When it fails |
|---|---|---|---|
| **Order and time** | Linear timeline, parallel timelines, era bands, reign ribbon, before/during/after, period slice, cause-effect chain, swimlanes, hour-by-hour | Dated sources with date type | Dates uncertain or only later-attested (use the confidence layer, or don't draw) |
| **Space and scale** | Territory maps, battle phase maps, trade, migration or flow maps, city plans, resource maps, locator mini-map, profiles and cross-sections, then/now sliders | Sourced map, scale, date, boundary type | Boundary projected backward or approximate data shown as precise |
| **Power and structure** | Org charts, concentric power rings, succession flows, alliance networks, territorial division, law or justice flow, decision sieve | Institutional or legal text | Informal power drawn as formal |
| **Process and mechanism** | Flow diagrams, pressure diagrams (several causes → outcome), feedback loops, balance-sheet and transmission diagrams, craft-process steps | Mechanism evidenced step by step | Causal link asserted without support |
| **Comparison** | Matrices, same-scale same-year comparison, radar charts, paired maps or profiles, split-screen | Parallel evidence for each side | Arbitrary dimensions or scores |
| **Quantity and money** | Sankey, treemap, isotype icon arrays, wage basket, bar, line and area charts, rise-and-decline graphs, worked examples | Sourced numbers, units, base, as-of | Numbers contested or invented |
| **Evidence and doubt** | Source map, annotated source, **confidence layer**, evidence layers, four-narrators view, absence view | Source provenance, perspective | Perspectives invented rather than documented |
| **Society and life** | Day-in-the-life, cutaways, social pyramid, object biography, life-line of a person, population pyramid | Documented detail | Generic imagined detail presented as record |
| **Meaning and legacy** | Echoes (words, places, buildings that survive), zoom ladder, archaeological strata, style evolution | Sourced links | Weak connections stretched |
| **Transformation and form** | Step sequence (active ↔ passive), annotated sentence, graded examples, register ladder | Grammar reference | Mechanical pair without reasoning |
| **Branching reasoning** | Decision tree, "what if" branch, changed-fact scenario | Rule plus boundary cases | Branches that are speculation |
| **Narrative** | Scene sequence, comic panels, mystery format (a question opens and visuals are clues) | Documented episode | Invented dialogue or motive |

Each pattern entry also records: text-twin form, print behaviour, keyboard behaviour, and production and maintenance cost. The library has one owner, Researcher 1. **You can extend it at any time** by sending a pattern and an example. It gets an entry with a "when not to use" line.

### 6.3 Honesty devices
Your second catalogue contains the most important ideas, but each needs a concrete rule:

| Device | Rule that makes it work |
|---|---|
| **Confidence layer** | Every visual element (node, edge, date, label, region) links to a `claim_id` and carries an evidence grade. Solid, dashed and dotted line styles plus a text marker, never colour or fade alone. Faded fails contrast and greyscale print. |
| **Fuzzy borders** | Use a dotted band with a label such as "approximate frontier zone". A gradient alone is lost in print. |
| **Absence view** | Not ghost figures. A labelled note or table: "not represented in the surviving records: ...". Generated silhouettes risk stereotypes. |
| **Four narrators** | Only with real, attributed accounts. Without them it is invented dialogue, which is banned. |
| **Travel-time or news-speed maps** | Only if the data exists. Otherwise do not draw. |
| **Emotion, fortune or morale curves** | Schematic only. Mark "schematic, not measured" and give no axis numbers, unless the source gives data. |
| **Reconstruction** | Any reconstruction, including a generated image, carries a visible badge: "Illustrative reconstruction". |
| **Uncertainty in maps** | Declare scale, projection, date, boundary definition. |

**Two issues in the catalogue's design rules, now fixed.**
- "One colour per theme" is good for learning. Colour alone fails accessibility and greyscale print. Each channel therefore gets **colour + shape or icon + line style + direct label**.
- Hover tooltips, animation and click panels do not work for keyboard-only users, touch, print, reduced-motion or screen readers. Every interaction needs a non-hover equivalent, a static print state and a text twin.

### 6.4 Image under SVG: the Scene Panel
Your point is that an image is not self-explanatory, so a teacher explains it. The image is placed inside an SVG frame that carries the teacher's explanation. Here is the standard.

| Layer | Content | Notes |
|---|---|---|
| L0 Scene image | Omni Flow raster | Prompted with no lettering. AI-generated text inside images is unreliable, so every label lives in SVG. |
| L1 Annotation | Numbered callouts, arrows, brackets, labels, scale or legend where relevant | Placed after the image exists, because positions depend on the actual picture |
| L2 Evidence tags | Each callout links to a `claim_id` and an evidence grade | This is how a pretty scene stays accountable |
| L3 Teacher walkthrough | Ordered beats | See §6.5 |
| L4 Caption, source and reconstruction badge | What it shows, what it is based on, and "illustrative reconstruction" if it is | Required |
| L5 Text twin | Complete prose equivalent | Print-safe, screen-reader-ready, and the fallback if the image fails |

**Rule of thumb:** the image is for atmosphere, and the SVG is for meaning. If a visual does not need atmosphere (a flow, a matrix, a map), it is **native SVG with no raster** at all. A raster is used only where realism teaches something a diagram cannot.

**Implementation safety.**
- SVG files are untrusted until validated. No scripts in SVG and no external references.
- A hotspot **spec** (JSON, with coordinates, text and claim links) plus a trusted app component renders the interaction. Interactivity does not live in the SVG.
- Print mode shows all callouts numbered statically, with the walkthrough beneath as a numbered list.

### 6.5 The teacher walkthrough
A walkthrough is a script, written once and used as on-screen steps, a print list and a possible future audio track. Beats:
1. **Look:** what to observe first.
2. **Notice:** what callout ① shows and why it matters.
3. **Think:** the question the scene raises, and the reasoning toward an answer.
4. **Link:** the evidence that supports it (claim reference) and where the picture is imagination.
5. **Check:** one quick question about what the learner just saw.

Rules: the teacher thinks aloud and does not lecture. No invented dialogue, motive or certainty. Atmosphere scenes are labelled as atmosphere. Evidence-bearing scenes use only documented details.

### 6.6 Story through images
A topic's scenes follow an **arc** chosen by the blueprint (problem, complication, mechanism, resolution, transfer, for example), not a fixed count. Each scene has: a teaching purpose, the claims it carries, whether it is evidence-bearing or atmosphere, and the callouts it needs. The number of scenes is whatever the arc needs. It might be zero. For a Language topic an annotated SVG sentence may carry the whole story.

### 6.7 Omni Flow batching (summary; full pipeline in Part 3)
- **Scene count N** comes from the blueprint, and the number of batches is **⌈N ÷ 22⌉ plus retries**. I won't fix a retry quota. Run a **pilot batch** first to learn the acceptance rate and style drift, then plan the rest adaptively.
- Every image has a **prompt spec**: ID, teaching purpose, composition, a style anchor shared across the topic's scenes, an anachronism guard list, an instruction not to include text, and aspect ratio.
- **Style consistency across batches** is the main practical risk. A topic-level style sheet and a consistent description of recurring characters, props and palette ride in every prompt.
- Because generation is outside the system, there is a **human-in-the-loop** state: *prompt-ready → awaiting images → received → accepted or rejected*. Until images arrive the learner sees the text twin and the walkthrough, so content is never blocked by missing art.
- Each accepted image has a provenance record: tool, prompt, date, batch, reviewer, rights status. Rights are unconfirmed until you decide.

---

## 7. What I assume while waiting, and the owner questions

The following defaults apply so nothing blocks. Change any of them.

| # | Question | Options | My recommendation | Default meanwhile |
|---|---|---|---|---|
| 1 | **Web research authorization.** Enrichment and final internet and current-affairs sweeps need a search tool. Which tool, and are you authorizing it? | (a) approve a named tool; (b) books only, with as-of notes, until you approve | (a), once you choose the tool, because your plan relies on it | (b) |
| 2 | **Disclosure to outside free AIs.** | Tier 0 / Tier 1 / Tier 2 | Tier 1 for consultation, with Tier 2 only for public-domain or owned texts | Tier 0 |
| 3 | **Two-track build** (§5.7: full library in the background, POC slice first) | Two-track / full library first | Two-track | Two-track |
| 4 | **Repo book chapters that are AI-written.** May they be used for navigation and gap-finding only, never as evidence? | Yes / treat as sources | Yes (circularity risk) | Yes |
| 5 | **Omni Flow logistics.** Who runs the prompts and how are images named when returned? Prompt length, aspect ratio and reference-image limits? Rights for print? | Your input | Prompts delivered as one batch file keyed by image ID, with returned files named by the same ID | Rights unconfirmed |
| 6 | **Video or audio in the POC?** The catalogues include video formats. | In / out | Out (text, SVG and scenes only). Patterns stay in the library for later. | Out |
| 7 | **Learner language and level.** | English with Hindi glossary, or bilingual | English with a Hindi glossary of key terms, aimed at a motivated competitive-exam adult | As stated |
| 8 | **Exam syllabus source for Quick Recap weighting.** Is there an official syllabus file in the repo? | Name it / none | Use it only for ordering in Quick Recap, never to exclude facts | None |

You do not need to answer all of these before Part 2. Questions 1, 4 and 5 matter most for what comes next.

**Part 2** covers P0-P9, with one block per phase containing its goal questions, self-inquiry seeds, test questions, IF/ELSE/UNCERTAIN branches, outputs, roles, exit criteria and return route. Say **"next"**, or tell me what to change in Part 1 first.


# Architecture, Part 2 of 4: Phase Reconciliation and Phases P0 to P9

## 0. First: the phase lists reconciled

You pasted a summary of Researcher 2's document listing P0 to P16 (21 labels counting the half gates). I can't open that document or the repository. I treat the paste as **owner-supplied, second-hand, unverified**. It is a compressed table, so exact wording may differ from the source. If you can paste Section 10 verbatim, I will match its language.

Compared with the brief you gave me earlier, the numbering agrees from P0 to P15. Differences:

| Item | Brief | Researcher 2 summary (as pasted) | My resolution |
|---|---|---|---|
| Last phase | P15 user feedback | Adds **P16 Quality benchmarking and system learning** | **Adopt P16.** It is the mechanism that stops context loss and turns review findings into better prompts and tests. |
| Three options | Candidates in P4, recommendation in P5 | Placed in P5 | **Candidates generated in P4, recommended and peer-judged in P5.** Both documents are satisfied. |
| P9 | Artistic and editorial refinement | Scene prompts must be 19th-century engraving style, zero text in image | **Keep "zero text in image."** The engraving style becomes a **per-topic style anchor**, not a global rule. It may suit an 1858 topic. It would be wrong for a physiography map or a grammar lesson. |
| P8 | Depth enhancement | "Ground reality: peasant, weaver, sepoy, revenue" | Keep the idea, generalise it. **Ground-reality layer = who is affected and how the thing works in practice**, chosen by topic anatomy. |
| P10 | Validation | Scrub unverified coaching and YouTube claims | **Nothing unverified ships as fact.** The KB still keeps such claims as `unverified` leads so they can be checked. |
| P13 | Final assembly | Static HTML with zero em or en dashes | Keep as a **mechanical lint**, with one exception: **verbatim quotations and date ranges must not be altered** (see Section 2, P13 note). |
| P14 | Preview and release | Next.js build with no 404s | A passing build is an **integration check only**, not browser, learner or release acceptance. |
| P15 | User feedback | Review notes in a webapp review studio | I can't confirm that studio exists. Marked **unverified**. |
| Before P0 | Not present | Not present | My **K-track (K0 to K3)** is a new addition. |
| P10 | Single phase | Single phase | I split it into **P10-A (correctness)** and **P10-B (Betterment Summit)** without renumbering. |

**Final phase set:** K0 to K3, then P0, P1, P1.5, P2, P2.5, P3, P4, P5, P6, P7, P7.5, P8, P9, P10 (A and B), P10.5, P11, P12, P13, P14, P15, P16.

Researcher 2's invariant stands: **phase labels are workflow checkpoints, never learner-facing headings.**

---

## 1. The contract every phase follows

Each phase block below has the same fields. The content is free per topic. The structure is fixed so auditors can find things.

- **Goal questions (G):** what must be true at exit. Written first, and linked to topic goal IDs.
- **Self-inquiry seeds (L1):** examples of what the author might ask. These are seeds, not a script. The author generates its own.
- **Test questions (L2):** asked by a **different role**, adversarial, traced to goals.
- **Branches:** IF, ELSE, IF UNCERTAIN.
- **Outputs, roles, parallelism.**
- **Exit criteria and return route:** where failed work goes, to the **earliest phase that owns the defect**, not to a patch downstream.
- **Ledger writes:** questions asked, decisions, branches and sources are recorded. Without a ledger write, the phase is not exited.

**Standing moves in every phase** (from Part 1): pre-mortem, three outsiders, inversion, adjacent-discipline scan, freshness sweep. Each phase lists only what is special to it.

**Confusion rule everywhere:** at any fork, write a Decision Brief with at least two options, a recommendation and a falsifier. A non-author peer confirms, chooses differently or improves it. If no peer is available the decision is marked provisional and unaffected work continues.

---

## 2. Phase blocks

### P0: Setup and identity
**Goal questions**
- What can the learner do after this topic that they could not before? (Topic Goal Charter drafted.)
- Is this a direct Arena book artifact, a webapp note, or both?
- What exact scope, branch, revision and authority apply?

**Self-inquiry seeds**
- Do the title, the chapter or topic ID and the syllabus outcome describe the same thing?
- Am I about to call a book "done" because one note exists?
- Which prior decisions are current and which are superseded? (Read the ledger first.)
- What is the learner's real puzzle, not the syllabus noun?
- Which structures does the topic contain (anatomy scan)? Which disciplines does that pull in?
- Who owns the content, the manifest and release?

**Test questions (peer or Auditor 3)**
- Could two reviewers decide pass or fail from each goal's wording?
- Does every goal trace to a planned test, and every test to a goal (traceability matrix)?
- Is scope bounded enough to teach in depth (for example, one change of the 1858 settlement, not all of 1857)?

**Branches**
- IF scope is clear: lock the charter and the exclusions.
- ELSE: narrow the scope and record what was cut and why.
- IF UNCERTAIN (authority, rights, provider): record who decides, what is blocked, and continue K-track and source work.

**Outputs:** Topic Goal Charter, anatomy scan, authority and scope record, traceability matrix (empty of tests, filled later), ledger entries.
**Roles:** Author AI writes. Peer challenges the charter. Owner decides only scope, rights, provider, budget and release.
**Exit:** charter locked, with goals observable and falsifiable.
**Return:** scope found wrong later returns here as a ledger supersession, never a silent change.

---

### P1: Source ingestion
**Goal questions**
- Do we hold every source the topic needs: KB claims, missing primary or official texts, current data?
- Is each source's type, date, version, purpose and audience known?

**Self-inquiry seeds**
- Which source speaks directly to the topic question?
- Which exact passages carry statutory exceptions, footnotes, map legends or conditions that a summary cuts off?
- What counter-source could challenge the preferred account?
- Which other discipline's source class do I need (a statute for a History topic, a map for a Polity topic)?
- What is unreadable or unavailable?

**Test questions (Auditor 1)**
- Can a reviewer reach each passage from its locator alone?
- Does the source set include at least one source that could disagree?
- Is anything cited from an internal AI-generated chapter? (Not allowed as evidence.)

**Branches**
- IF the KB slice covers it: build the **Topic Context Pack**.
- ELSE: add a source task (needs web authorization, otherwise mark `pending-source`).
- IF UNCERTAIN: list the missing source and let authoring continue only on unaffected claims.

**Outputs:** source set, extracted exact passages with locators, pending-source list, Topic Context Pack.
**Roles:** R2 prepares. Arena or Kilo extract. Auditor 1 reviews.
**Parallel:** per source and per sub-question.
**Exit:** every consequential claim has a candidate source, or is flagged pending.
**Return:** a missing source returns to K-track or to a new P1 task.

---

### P1.5: Source validation (gate)
**Goal questions**
- Does each claim survive a hostile reviewer checking it against the page?
- Is the source current and legally binding where that matters?

**Self-inquiry seeds**
- Does the passage match the page image, or is OCR, translation, a table cell or a footnote wrong?
- Does the source support the whole claim or only part of it?
- Is this the right version: amendment status, edition, as-of date?
- Is the quotation exact, and is it attributable to who said it?
- For colonial or official records, which statements are fact and which reflect the author's political position?
- Do independent sources agree or conflict?

**Test questions (Auditor 1, not the extractor)**
- Pick the three riskiest claims. Can I falsify any?
- Is any quotation reconstructed from memory?
- Which uncertainty must the learner see?

**Branches**
- IF verified: mark `source_verified` and record who checked and against what.
- ELSE IF it conflicts: preserve both with a conflict pair and compare authority, date and scope.
- ELSE IF it rests only on T3 or lower: keep as `book_attested`. It cannot ship as flat fact.
- IF UNCERTAIN: label unresolved, request a specialist, continue unaffected work.

**Outputs:** verified claim ledger, conflict list, learner-visible uncertainty list, quotation register.
**Roles:** Auditor 1 owns it. Auditor 3 checks schema.
**Exit:** every consequential claim is verified, hedged, held pending or removed.
**Return:** a source error returns to K1 or K2 (extraction method), not to a P6 patch.

---

### P2: Syllabus and topic construction
**Goal questions**
- What is the smallest coherent teachable unit?
- What must the learner understand or do, beyond which nouns the syllabus names?
- What prerequisites must exist?

**Self-inquiry seeds**
- What is the topic question underneath the title?
- Is the topic too broad, too narrow, or bounded?
- Which method does the learner need: compare, calculate, interpret, infer, locate, transform, evaluate, design?
- What belongs elsewhere, and what is excluded?
- Which stable ID and route identify this topic?

**Test questions (Auditor 2)**
- Does each outcome require evidence the KB can supply?
- Can the learner demonstrate each outcome by a task, not by recalling a label?
- Would removing a claim change any outcome? (If not, why is it here?)

**Branches**
- IF the unit is coherent: freeze outcomes.
- ELSE: split or merge the unit and record it.
- IF UNCERTAIN: keep a provisional boundary and run P3 against both candidates.

**Outputs:** outcome list, prerequisite list, exclusion list, proposed stable ID.
**Roles:** R2 drafts. Auditor 2 challenges.
**Exit:** outcomes observable, boundary defended.
**Return:** failure to P0 if the scope was ill-posed.

---

### P2.5: Identity and syllabus reconciliation (gate)
**Goal questions**
- Do syllabus, book, dossier, source and app labels point to the same scope?
- Do IDs resolve without collision?
- Does this topic overlap with adjacent chapters, and is that overlap deliberate?

**Self-inquiry seeds**
- Do old IDs have **evidence-based** aliases? (No guessed crosswalk. Your brief already records one shared manifest with canonical station IDs and a branch with invented local IDs.)
- Is a similar title being mistaken for identity?
- Do part and chapter boundaries agree across sources? (The 10-part count inferred from paths is not an authoritative register.)
- Where do we repeat a fact across chapters, and where do we give a genuine second discipline's view?
- Can an additive migration preserve existing routes?

**Test questions (Auditor 3)**
- Does a deliberately wrong crosswalk fail the test? (Seed one.)
- Does the new ID collide with, or clobber, an existing one?
- Does a title edit change any ID?

**Branches**
- IF evidence supports an alias: record it with its evidence.
- ELSE: create a new ID and leave the old one untouched.
- IF UNCERTAIN: no alias. Both IDs live, flagged for owner or canonical-manifest authority.

**Outputs:** ID registry entries, crosswalk with evidence, overlap map.
**Roles:** R1 owns schema. Auditor 3 reviews. One writer for the registry.
**Exit:** no unresolved collision.
**Return:** P2 for scope, K3 for entity resolution.

---

### P3: Coverage and cognitive gap analysis
**Goal questions**
- Does every outcome have evidence and a planned teaching step?
- Does every planned claim serve an outcome?
- What stops a beginner, and where do standard summaries fail to explain the mechanism?

**Self-inquiry seeds**
- What is the beginner's hurdle or misconception, and what causes it?
- Which counterexample, perspective or source type is missing?
- What is absent because it is out of scope, rather than forgotten?
- What prerequisite gap would make the lesson incoherent?
- Which KB claims exist for this topic but are unplanned? (No-fact-missed pre-check.)
- Which unsupported material must be removed or held pending?

**Test questions (Auditor 2 with Auditor 1)**
- Coverage matrix: any outcome with no evidence? Any claim with no outcome?
- Is there a misleading omission, where leaving something out changes the conclusion?
- Does the lesson depend on a prerequisite nobody teaches?

**Branches**
- IF a gap is evidence-fillable: send a task back to P1.
- ELSE IF out of scope: record as exclusion.
- ELSE IF it is a prerequisite: link a prior topic or add a brief bridge.
- IF UNCERTAIN: record the gap, continue.

**Outputs:** coverage matrix, misconception inventory with likely causes, gap list, claim dispositions (use now, recap, extension, exclude, pending).
**Roles:** R2 prepares. Auditors 1 and 2 test.
**Exit:** every claim in the topic view has a disposition.
**Return:** P1 for evidence gaps, P2 for scope.

---

### P4: Representation and modality planning
**Goal questions**
- What relationship, process, distinction or space must the learner perceive?
- What mix of words, visual, scene, worked example or interaction teaches it best, and is a visual needed at all?

**Self-inquiry seeds**
- What question does the viewer have, and which representation answers it? (Choose by question, not chart type.)
- Does the evidence support this pattern (data sufficiency gate)?
- What are three structurally different candidates for each key concept, where real choices exist?
- For each: what it clarifies, what it hides, accessibility, print behaviour, maintenance cost.
- Which honesty devices apply: confidence line style, fuzzy frontier, absence note, reconstruction badge, schematic label?
- Does a story arc exist in documented material? What is atmosphere and what is evidence?
- What is the text twin?

**Test questions (Auditor 2, with Auditor 3 for feasibility)**
- Do the three candidates differ in **structure**, not style?
- Could the visual alone cause a false inference?
- Would a plain table or paragraph teach this better?

**Branches**
- IF real alternatives exist: write three candidates.
- ELSE IF fewer exist: write fewer, and say why.
- ELSE IF no visual helps: record "no visual" with reasons. That is a valid outcome.
- IF UNCERTAIN (data insufficient): downgrade to a labelled schematic or drop it.

**Outputs:** candidate sets, representation obligations, scene arc proposal (possibly zero scenes), text-twin plan.
**Roles:** R2 prepares. R1 holds the pattern library.
**Parallel:** with early P5 structure work.
**Exit:** candidates complete, each tied to a goal.
**Return:** P3 if evidence is insufficient to support any candidate.

---

### P5: Teaching blueprint creation
**Goal questions**
- What is the learner journey from puzzle to transfer?
- Which representation is recommended, and what does a peer say about it?

**Self-inquiry seeds**
- Where is the misconception diagnosed and corrected?
- Where does evidence enter the reasoning?
- What order serves this topic and why? (Chronological order might not.)
- Which retrieval and changed-fact questions test each outcome?
- What are the scene plan, the Quick Recap plan and the Omni Flow prompt specs (ID, purpose, composition, style anchor, anachronism guard, no text, aspect ratio)?
- What app fields, routes, statuses and assets does this need?
- What failure sends the work back to scope, evidence or design?

**Test questions (peer, Auditor 2)**
- Select or reject each recommendation. State a **concrete betterment** and a **falsification test**. Did the author respond and retest?
- Does the order survive a naive-learner walk-through?
- Is every retrieval item aligned to an outcome, not to a count?

**Branches**
- IF the peer accepts: apply the betterment, lock it.
- ELSE IF the peer rejects: adopt the better option or a hybrid, record the dissent.
- IF UNCERTAIN: hold a short pilot of two options with a proxy learner.

**Outputs:** blueprint (journey, evidence placement, representation decisions, scenes, recap plan, assessment plan, app field list), peer decision record, prompt-spec drafts.
**Roles:** R2 writes. Peer (Auditor 2 or independent model) judges. Implementor 1 reviews app fields only.
**Exit:** blueprint approved by a non-author, with betterments recorded.
**Return:** P4 for representation, P3 for coverage, P2 for scope.

---

### P6: Content authoring
**Goal questions**
- Does the text pose a real problem and teach why and how, like a teacher thinking aloud?
- Is every consequential claim traceable?

**Self-inquiry seeds**
- Does the opening hold a real conceptual problem, or a decorative hook?
- Are terms defined before use, with discipline-specific meanings kept apart?
- Where am I stating source, inference, interpretation, and where is the uncertainty?
- Does narrative invent motive, dialogue or chronology?
- Are exceptions and counterarguments treated fairly?
- Can the learner transfer to a changed case?
- Which passage must go if evidence fails? (Mark it now.)

**Test questions (Auditor 1 and Auditor 2)**
- Highlight every claim without a claim ID.
- Does any sentence assert more than its source?
- Do keywords alone answer the checks, without understanding?

**Branches**
- IF the blueprint is met and sourced: proceed.
- ELSE IF a claim lacks support: remove it or mark `pending`.
- IF UNCERTAIN: write around it, clearly labelled, never by plausible invention.

**Outputs:** learner prose, claim-to-passage map, retrieval items, model answers, Quick Recap draft (from verified claims only).
**Roles:** one writer per artifact. R2 or Arena writes. Authors do not accept their own work.
**Parallel:** with P7 per topic.
**Exit:** every passage maps to a claim, and uncertainties are visible.
**Return:** P5 if the structure fails, P1.5 for a source problem.

---

### P7: Visual production
**Goal questions**
- Is each visual built, not merely specified, and does it encode the same claim as the prose?

**Self-inquiry seeds**
- Does each node, label, edge, value and date link to a claim and an evidence grade?
- Are SVGs valid: viewBox, unique IDs, no scripts, no external references, readable `<title>` and `<desc>`?
- Is text kept as text in SVG (accessible) and **never baked into raster images**?
- What false inference could this visual encourage?
- Keyboard use, greyscale print, zoom, reduced motion?
- What is the fallback if asset production fails?
- For scene plates: finalise the **batch file** (prompts keyed by image ID, ⌈N/22⌉ batches) and run a pilot batch first.

**Test questions (Auditor 3, Auditor 1 for evidence)**
- Does the visual still make sense without colour, hover or motion?
- Is every label sourced, and every reconstruction badged?
- Does the text twin carry the same information?

**Branches**
- IF the pattern is native SVG: build and validate.
- ELSE IF a raster is needed: stage it as `prompt-ready`, then `awaiting-images`, then `received`.
- IF UNCERTAIN (generation fails or drifts): fall back to the text twin plus a native SVG schematic.

**Outputs:** validated SVGs, Omni Flow batch file, hotspot spec (JSON), text twins, asset provenance records.
**Roles:** R2 or Arena build. Auditor 3 validates. A human runs Omni Flow.
**Exit:** every visual is built or has a labelled fallback.
**Return:** P4 if the pattern was wrong, P1.5 for an evidence error.

---

### P7.5: Consolidation (gate)
**Goal questions**
- Do plan, blueprint, text, source map, visuals and assessment agree on one revision?

**Self-inquiry seeds**
- Did any peer edit change facts, meaning or scope, or only style?
- Are unresolved disagreements preserved, not erased?
- Which file is the authoritative final content?
- Which dependent checks must rerun?
- Is provenance kept for every merged contribution?

**Test questions (Auditor 3)**
- Do caption, prose, model answer and visual contradict each other?
- Does the package use one compatible SHA?

**Branches**
- IF consistent: freeze the revision.
- ELSE: route each mismatch to its owning phase.
- IF UNCERTAIN: keep the disagreement visible as an open item.

**Outputs:** consolidated package, change log, open-disagreement list.
**Roles:** R1 or a designated integrator. One writer.
**Exit:** one authoritative revision.
**Return:** the earliest phase owning each defect.
**Note:** P7.5 checks rerun after P8 and P9 edit anything.

---

### P8: Depth enhancement
**Goal questions**
- Which missing mechanism, prerequisite or ground-reality detail changes understanding?

**Self-inquiry seeds**
- What actually happened or happens in practice, for the people or system affected (the **ground-reality layer**, chosen by anatomy)?
- Which counterexample tests the boundary of the rule?
- Which alternative interpretation deserves airtime?
- Is extra detail evidence-based and necessary, or just more?
- Would the added depth make prose less readable?
- What new transfer question follows?

**Test questions (Auditor 2)**
- Does each addition change an outcome or a transfer test? If not, move it to the extension block.
- Is the new material sourced to the same standard?

**Branches**
- IF the depth changes an outcome: integrate it.
- ELSE: move it to an optional extension or remove it.
- IF UNCERTAIN: place in extension, labelled.

**Outputs:** revised content, extension block, new transfer items.
**Roles:** R2 writes. Auditors 1 and 2 test.
**Exit:** depth justified claim by claim, readability preserved.
**Return:** P5 if the structure cannot hold the depth, P1 for new sources.

---

### P9: Artistic and editorial refinement
**Goal questions**
- Does it sound like a good teacher, and do words and pictures cooperate?
- Are accepted images consistent, honest and accompanied by a real walkthrough?

**Self-inquiry seeds**
- Does the lesson move like a teacher thinking aloud, or like a form?
- Does the opening engage without exaggeration?
- Do transitions carry causality, evidence or contrast?
- Does story imply unsupported intention or dialogue?
- Does the **topic's** style anchor hold across batches? (Palette, characters, props, period details, anachronism guard.)
- Scene by scene: does the walkthrough (look, notice, think, link, check) do real teaching on that picture?
- Are analogy limits stated?
- What sentence or flourish can be cut with no loss?

**Test questions (Auditor 2, Auditor 1 for anachronism)**
- Does any image contain lettering, wrong-period objects or invented specifics presented as record?
- Remove the image: does the lesson still work? Remove the text: does the image still mislead?
- Is every reconstruction badged?

**Branches**
- IF an image passes: place callouts in the SVG frame, finalise the walkthrough and the provenance record.
- ELSE: write a re-prompt (counted in the next batch) or fall back to a native SVG.
- IF UNCERTAIN (rights or style): keep as `unconfirmed-rights`, never released.

**Outputs:** polished prose, finalised Scene Panels, accepted or rejected image log, re-prompt list.
**Roles:** R2 or Arena. Auditor 2 and Auditor 1 review.
**Exit:** coherent voice, honest images. **P7.5 checks rerun.**
**Return:** P7 for visual rebuilds, P6 for prose.

---

## 3. Dependencies in one view

```
K0→K1→K2→K3 ─┐
P0 ──────────┴→ P1 → P1.5 → P2 → P2.5 → P3 → P4 → P5 → P6 ┐
                                                         P7 ┴→ P7.5 → P8 → P9 → (P7.5 recheck) → P10…
```

P12 (accessibility and print) can begin once P7.5 exists. P6 and P7 run in parallel per topic. A blocked task never halts independent safe work. Part 3 covers P10 to P16.

---

## 4. What I need from you

1. **Paste Section 10 of Researcher 2's document verbatim.** I will check that my P0 to P9 blocks cover its self-diagnostic questions and that nothing in its wording was lost in the summary.
2. **Adopt P16?** I recommend yes.
3. **Dash lint (P13).** Confirm it applies only to authored learner copy, with **verbatim quotations and numeric or date ranges exempt**. Otherwise the lint will corrupt quoted constitutional or historical text. I recommend the exemption.
4. **Style anchor.** Agree it is chosen per topic, with the engraving look as a candidate for the 1858 topic only. I recommend yes.
5. **Is a review studio in the webapp built or only planned?** I will treat it as planned until you or Implementor 1 confirms.

Say **"next"** and I will deliver Part 3: P10 to P16, the Betterment Summit procedure, the full test system and the Omni Flow production pipeline.

# Architecture, Part 3 of 4: P10 to P16, Betterment Summit, Test System, Omni Flow Pipeline

I could not verify anything in the repository. Commit IDs, tool names (`tools/nodash.py`, `tools/build_book.py`), the review studio and the routes you listed are **owner-stated and unverified by me**. I treat them as constraints, not as facts I inspected.

Per your zero-dash ruling, this document uses no em or en dashes. Ranges are written with "to" or an ASCII hyphen.

---

## 0. Doubts and corrections found when I reconciled Section 10

You asked me to say if I have doubts. These are the real ones. "AI decides" means I applied a default and you need not act.

| ID | Doubt | Why it matters | My resolution | Owner needed? |
|---|---|---|---|---|
| D1 | **Dash rule vs verbatim quotation.** Normalizing dashes in quotes changes the quoted text. | Auditors compare against the page, so a normalized quote would "fail" an exact-match check. | Accept your rule for all learner copy, code and HTML. The **quotation register stores the original** and the normalization applied (`dash_to_hyphen`). Audits compare the original to the page, and the copy to the original after normalizing. The KB stores originals as **Unicode escapes** (e.g. `\u2014`), so the scanner exits 0 and source fidelity survives. | **Yes, Q1** |
| D2 | **Quick Recap vs "forbidden: formulaic summary boxes" (P6).** You asked for a recap of all facts, but P6 forbids summary boxes. | These look contradictory. | Quick Recap is a **separate revision artifact**, not an in-lesson box. It is a plain list or table from verified claim IDs, with as-of dates. | **Yes, Q2** |
| D3 | **`sr-only` visual twin vs print and low-vision readers.** An off-screen twin is invisible when printed unless CSS says otherwise. | Print could lose the twin. | The twin is always in the DOM. Print CSS makes it visible or prints the visual. A visible "text version" disclosure is added for sighted users who want it. | **Yes, Q3** |
| D4 | **Raster inside SVG vs `file://` and `<img>`.** A standalone SVG loaded through `<img>` cannot load a separate raster file. Base64 embedding bloats the file. | The "image under SVG" design can silently break offline. | Three embedding methods are compared structurally in §6 (OF6). Auditor 3 tests them on one pilot panel. | AI decides |
| D5 | **My earlier "JS hotspot component" vs your no-JS static invariant (P12).** | A JS-only callout violates "100% of teaching content without JavaScript". | **Static baseline carries everything**: numbered callouts baked into the SVG, walkthrough as an HTML ordered list. JS is only progressive enhancement. | AI decides |
| D6 | **Coaching books as T3 sources vs "eliminate coaching references" (P10).** | I allowed T3 claims earlier. | T3 stays as **recall and lead only**. No T3 claim ships until verified at T1 or T2, and no coaching source is ever cited in learner copy. | **Yes, Q7** |
| D7 | **"Audit certificate" and "zero broken existing behaviors" overclaim.** | A harness covers only tested criteria at one SHA. | Keep your artifact names. Each carries a mandatory **scope, SHA, not-tested** block. Wording becomes "no regression detected in tested criteria". | **Yes, Q6** |
| D8 | **Review studio.** You say it is built, but the feedback panel and Auditor 3 handoff are only specified. | P15 in-app capture is planned, not built. | Interim feedback register is a versioned file with one writer. In-app capture is "specified, not built". | No |
| D9 | **Does the webapp read book content or a duplicate fixture?** | Earlier audits flagged duplicate fixtures. | A **single-source test** in P13: the content hash the app serves must equal the hash of the book source. | **Yes, Q5** |
| D10 | **Model agreement is not verification.** Models from the same family share blind spots. | "Two AIs agreed" can create false confidence. | For consequential claims the check is **the opened source page**, never model consensus. Consultation is for design forks, not facts. | AI decides |

**Migration mapping (Section 10 asks for one when changing identities).** Nothing existing is renamed.

| Addition | Mapping | Reason |
|---|---|---|
| K0 to K3 | A **pre-P0 library track** with its own ID prefix. P0 and P1 read its outputs. Not in the app's P-list. | Section 10 says to keep P identities. The KB is a supplier, not a rename. |
| P10-A and P10-B | Both are **sub-entries of P10**. A is the correctness audit and B is the Betterment Summit. No new integer. | Keeps P10, P10.5 and P11 recognizable. |
| P16 | Adopted as stated. | Your ruling. |

**Phase coalescing rule (Section 10: "a small note can coalesce responsibilities").**
For every topic, each phase gets one ledger status: `executed` (with evidence), `coalesced_into: <phase>` (with evidence of what was actually done), or `not_applicable` (with reason). **No phase may lack a status.** A test fails any topic with a silent gap. Small notes stay light, but skipping is never invisible.

**Model assignment is by capability tag**, not brand: long-context reading, vision, legal reasoning, quantitative, Hindi, SVG authoring, adversarial review. Independence rule: an auditor must differ from the author in role and preferably in model family, or be human.

---

## 0.1 Part 2 addendum: gaps Section 10 exposed in my P0 to P9

You asked me to check P0 to P9 against the verbatim text. Most items were covered. These were missing or under-specified, and they are now part of the architecture.

| Phase | Section 10 item | Addition |
|---|---|---|
| P0 | Revision vs new artifact vs integration; user request, input version and assignment event; minimum metadata; wrong-topic negative test | **Identity tuple** (minimum metadata): `stable_id`, `artifact_type`, `change_type` (new, revision, integration), `parent_id`, `source_revision`, `outcome_ref`, `assignment_event` (webapp) or `task_id` (direct). **Negative test:** a valid ID that resolves to the wrong topic must fail (title and outcome fingerprint compared to the ID registry). |
| P1 | Chunk cutting a condition from its exception; page images; adjacency, tables, footnotes, cross-page clauses | K1 records carry **context links**: `continues_from`, `exception_of`, `footnote_of`, `table_ref`, `legend_ref`. The retrieval unit is the claim **plus its linked context**. Page images are kept where text extraction is doubtful. Failed pages are shown visibly. |
| P1.5 | Authenticity vs currency vs relevance; mirrored official publication; edition differences; "usable, limited, conflicting, unavailable" | Every claim gets a **source status** from those four values, with reason and a `blocks_publication` flag. A file hash proves identity of the file, never reliability. Edition differences are recorded with their downstream impact. |
| P2 | Official syllabus unavailable; avoid copying a table of contents; notes, lesson and book without duplicating facts | Proposed coverage is labelled **proposed, not official** unless authenticated. Facts live **once** (claim ID) and are reused across views. |
| P2.5 | A rule that stops relabeling from eating the budget | **Relabel budget rule:** IDs are immutable, titles may change freely, and a rename of an ID happens only by a ledger decision. The alias map is frozen after approval. Reopening it needs a recorded reason and owner or R1 approval. |
| P3 | Genuine obstacle vs the author's pedagogical preference | An obstacle needs **evidence**: proxy or human error data, a documented misconception, or an exam error pattern. Anything else is labelled **preference** and cannot drive scope. |
| P4 | Clutter vs complex mechanisms | **One idea per visual.** A complex mechanism becomes linked views. A clutter test: a viewer states the one claim in under a minute or the visual is split. |
| P5 | What makes an alternative truly distinct | **Structural distinctness test:** options must differ in at least one of (a) the main relation encoded, (b) the reading operation the learner performs, (c) what is deliberately omitted. If one can be made from another by restyling, they are the same option. |
| P6 | Forbidden summary boxes, word caps, repetitive headings | See D2. No placeholders, meta-instructions or review flags in learner copy. A test scans for them. |
| P7 | Detect text clipping and invisible layers | Automated checks listed under P7 in Part 2's scope and under TV tests in §5. |
| P7.5 | Subtle contradictions between prose nuance and diagram labels | Prose sentences and diagram labels both carry claim IDs, so the check is **per claim**. Qualifiers ("about", "from", "only", dates) are extracted and diffed. A deliberate simplification is recorded in a `simplification_note` and appears in the caption. |
| P8 | Balance depth with syllabus conciseness | Every depth addition is tagged `core`, `deeper` or `extension`. Only `core` and `deeper` enter the main path. |
| P9 | Narrative elegance vs superficial polish | Each sentence must change what the learner understands or can do. Polish that does not is cut. A **read-aloud test** is done by a non-author. |

---

## 1. The contract used below

Same fields as Part 2: goal questions, self-inquiry seeds, test questions, branches, outputs, roles, parallelism, exit, return route, ledger writes. The Section 10 text is folded in.

---

## 2. Phase blocks P10 to P16

### P10-A: Validation (correctness audit)

**Goal questions**
- For every consequential statutory article, date, treaty term, formula, number and quotation, is there a pass, fail or blocked verdict against an **opened page**?
- Is the audit independent of the author's self-assessment?
- Does the artifact meet the repository invariants (zero-dash, static print capability, valid links)?

**Self-inquiry seeds (auditor)**
- Which claim, if wrong, would most mislead a learner? Audit that first.
- What is the strongest evidence against the central claim? (Inversion)
- Does a claim assert more than its source supports?
- What misconception remains after a naive reading?
- Does the model answer reason from evidence, or does it only state a conclusion?
- Does any citation name third-party tutoring or coaching material? (Must be zero.)
- What did the author claim to have checked, and could I reproduce it?

**Independence mechanics**
1. **Blind-first pass.** The auditor receives the artifact, the claim map and source access, but **not the author's verdicts or self-checks**. The ledger is shown only after the auditor's first findings, to explain rather than to anchor.
2. **Canary defects.** R1 prepares a sandbox copy with known seeded errors (an altered date, a misattributed quotation, a swapped unit, a dropped exception clause). The copy is never committed. If the audit misses a canary, the audit method is weak and is repeated. Detected canaries are reported as **audit sensitivity**.
3. **Different auditors per lane.** Auditor 1 on source and fact, Auditor 2 on pedagogy and falsification, Auditor 3 on technical and visual, with a separate human or model for domain-specific review (law, economics, geography, language).

**Verdict vocabulary (per line, never averaged)**
- `PASS`: verified against an opened page, with evidence reference.
- `FAIL`: with a patch directive stating the defect and the owning phase.
- `BLOCKED`: cannot verify. State the reason, who unblocks it, and whether the claim is hedged, held or removed meanwhile.
- `NOT RUN`.

A single `FAIL` on a consequential claim blocks. A `BLOCKED` consequential claim is hedged, held pending or removed, according to its `blocks_publication` flag. A high percentage score never overrides this.

**Branches**
- IF all consequential items pass: record the **Audit Record** (your "certificate"), with scope, SHA, lanes covered and **not tested**.
- ELSE IF a defect: line-level patch directive, routed to the earliest owning phase (source error to P1.5 or K2, wrong structure to P5, prose to P6, visual to P7).
- IF UNCERTAIN: a specialist review request, the claim is labelled unresolved, and unaffected work continues.

**Outputs:** line-by-line verification report, Audit Record, canary report, residual-misconception list.
**Roles:** Auditors 1, 2 and 3. R1 owns the canaries. The author responds to findings but does not rule on them.
**Exit:** no open consequential `FAIL`. Every `BLOCKED` has a disposition.
**Return:** to the owning phase. After any fix, P10-A reruns on **the changed claims only (delta audit)**, then P7.5 and P10.5.

---

### P10-B: Betterment Summit
Full procedure in §3. In the phase list it is a sub-entry of P10 that runs after P10-A has no open consequential failures.

---

### P10.5: Regression testing

**Goal questions**
- Did this topic's changes break any sibling topic, ID, alias, route, link, shared term, search index or volume compile?
- Does the new test fail on the old defect?
- Were any acceptance criteria weakened to turn red green?

**Self-inquiry seeds**
- Which artifacts depend on what changed? (Compute from the dependency graph: IDs, links, shared terms, claim references, index.)
- Do all results belong to **one SHA**?
- Is a stale search index or stale content detectable?
- Did a migration preserve older valid content?
- What failed, stayed blocked or was NOT RUN?

**Minimal regression harness (fast, covers cross-topic breakage)**

| # | Check | Catches |
|---|---|---|
| 1 | ID registry uniqueness and alias resolution | collisions, wrong-topic IDs |
| 2 | Link and route resolver | broken cross-references |
| 3 | Claim-ID resolver: every cited ID exists and is not `superseded` or `disproved` | stale facts |
| 4 | Twin parity checker | missing or drifting text twins |
| 5 | Qualifier and number diff between prose, captions and labels | silent contradictions |
| 6 | Dash lint (your `tools/nodash.py`) | zero-dash violations |
| 7 | SVG validator | invalid XML, missing viewBox, duplicate IDs |
| 8 | Golden-snapshot hashes of **unchanged sibling topics** | unintended edits |
| 9 | Search index revision check | stale index |
| 10 | Build (your `npm run build`) | route compile failures |
| 11 | `git diff --check` | whitespace damage |

**Red-green proof.** For every defect found earlier, the regression test must be shown to fail on the old revision and pass on the new one. **Test and lint files are watched:** any change to a test, threshold or lint rule needs a ledger entry stating why. Otherwise it is treated as possible weakening.

**Branches**
- IF all checks pass at the SHA: record command logs, exit codes and diff checks. The claim is **"no regression detected in the checks listed"**.
- ELSE: return to the owning phase, then rerun.
- IF a check cannot run: `NOT RUN`, never `PASS`.

**Outputs:** regression report (commands, exit codes, SHA, not-run list).
**Roles:** Auditor 3. R1 maintains the harness.
**Exit:** all listed checks `PASS` or explicitly `NOT RUN` with reasons, all at one SHA.
**Return:** the owning phase for each failure.

---

### P11: Cross-chapter and cross-subject consistency

**Goal questions**
- Do shared terms, dates, lineages and article references agree wherever they meaning the same thing?
- Where a word means something different in two disciplines, are both senses defined before they are compared?

**Self-inquiry seeds**
- Which terms in this topic appear elsewhere in the book? (Query the term registry and KB, not memory.)
- Which facts appear in two chapters, and do their sources and dates agree?
- Is a mismatch a **valid contextual difference** or an **error**? (Classify each one.)
- Does a History chapter's constitutional reference match the doctrine taught in Polity?
- Do cross-links resolve in both directions where a reader needs them?
- Does a claim cross a discipline boundary and need a specialist reviewer?
- Where is the chronological bridge between this topic and its neighbours?

**Method**
- One **term registry** holds the canonical definition and discipline-specific senses. Chapters link to it, not copy it.
- Each shared fact lives once as a claim ID and is reused by link.
- Cross-subject changes trigger a notification to the owner of the other artifact. One writer per artifact still applies.
- The POC runs this check against the **existing repository chapters** that touch the five topics (for example the existing judiciary chapters, the money and banking chapters, the Madhya Pradesh chapters, the grammar chapters, and the relevant modern History modules). I do not know which chapter IDs those are. The H-number collision you mentioned must be handled by preserving both identities.

**Test questions (Auditor 1 with a domain reviewer)**
- Run a term and date collision query. Is every difference classified?
- Do the five POC lessons use distinct reasoning methods rather than five copies of the same template? (P11-Q05)

**Branches**
- IF the term is shared: align to the registry.
- ELSE IF it differs by discipline: define both senses and link them.
- ELSE IF it is an error: route to the owning phase.
- IF UNCERTAIN: record the drift and request a specialist.

**Outputs:** cross-chapter audit ledger, alias alignment table, drift list.
**Roles:** Auditor 1 leads. R1 owns the registry.
**Exit:** every collision classified, every error routed.
**Return:** P2.5 for identity, P1.5 for source conflicts, P6 for prose.

---

### P12: Accessibility and print

**Goal questions**
- Does the book carry 100% of its teaching content without JavaScript?
- Does print preserve text, visuals, sources and captions on A4 and Letter?
- Can every diagram be understood through its text twin?

**Self-inquiry seeds**
- Does anything depend on color, hover, animation, sound or JS alone?
- Do callouts, walkthrough and captions all appear in the static and print states?
- Does the `sr-only` twin print or appear on demand, as decided in Q3?
- Do SVG backgrounds and borders survive print (`print-color-adjust: exact`)?
- Do UI elements (navigation, sidebars, buttons) disappear in print?
- Do zoom, narrow screens and reduced motion preserve information?
- Does Devanagari text render in screen and print fonts?

**Automated checks**
- Headless-browser print to PDF, then inspect bounding boxes against page boxes (overflow, clipped cards).
- Page-break analysis: figures not split, headings not orphaned, captions stay with their figure.
- JavaScript-disabled render compared with the JS-enabled render.
- Accessibility rule engines (for example axe-style) as **partial evidence only**. They find only a share of real problems, so passing them is never reported as WCAG conformance.
- Contrast check on every SVG color pair, plus a greyscale render to check that meaning survives.

**Manual checks, `NOT RUN` until a person does them**
Screen-reader pass, keyboard-only pass, 200% and 400% zoom reflow, reduced-motion, forced-colors, greyscale paper print, and a printed A4 proof reviewed by a human.

**Branches**
- IF static, print and twin checks pass: record the PDF artifacts and logs.
- ELSE: route to P7 (visual), P6 (prose) or the webapp CSS owner.
- IF a manual check was not done: it stays on the list. Accessibility is never marked complete.

**Outputs:** print verification logs, accessibility report, PDF proofs, not-run list.
**Roles:** Auditor 3. A human reviewer for manual checks.
**Parallel:** can start once P7.5 exists and runs alongside P10.
**Exit:** automated checks pass, and manual gaps are named.
**Return:** P7 or P6.

---

### P13: Final assembly

**Goal questions**
- Is the final book built reproducibly from a clean checkout, and is the app reading the same reviewed content?

**Self-inquiry seeds**
- Does `tools/build_book.py` run twice on a clean checkout and produce **byte-identical** output?
- Do all relative image paths, SVG embeds and stylesheet links resolve **offline**?
- Is there any scratch script, temporary file or uncommitted artifact in the tree?
- Does `git diff --check` pass?
- Does the webapp serve the **same content hash** as the book source? (D9)
- Are stable IDs resolving to the right subject and revision?
- Do notes, sources, visuals and retrieval items resolve?
- Are pending, missing, stale and approved states displayed differently?

**Tests**
- Idempotence test: build twice, compare hashes.
- Offline test: build with the network disabled.
- Build manifest records source SHAs, tool versions and content revision.
- Single-source test (webapp hash equals book hash).
- Direct navigation, refresh and back/forward on the five learner routes.
- Reading works with AI disabled and with the network down.

**Branches**
- IF reproducible and single-source: freeze the build manifest.
- ELSE: find the nondeterminism or the duplicate fixture and route it to the owning phase.
- IF UNCERTAIN: record it as a build risk. It cannot be called final.

**Outputs:** compiled book files, build log, build manifest, single-source report.
**Roles:** Implementor 1 for app integration, Auditor 3 reviews. Kilo only within authorized paths.
**Exit:** reproducible build, one revision, links resolving offline.
**Return:** P7.5 for content mismatch, P12 for print, app owner for integration.

---

### P14: Preview and release

**Goal questions**
- Is exactly the authorized thing deployed, and does a narrow release statement have evidence behind it?

**Self-inquiry seeds**
- Is a **local activation** or a **static-host deployment** being requested? Static hosting needs your authorization. Local activation does not.
- Do browser requests use relative same-origin paths only? No localhost, no direct provider call, no secrets in the browser or logs.
- Are code and content at matched revisions, and can rollback restore assets and manifest together?
- Are provider use, privacy, rights (including image rights) and cost approved?
- Which risks at P0 or P1 level need your disposition?
- Which browser checks were actually performed and which were inferred?

**Smoke tests (critical reading paths)**
Open each of the five routes; refresh each; back and forward; open the static HTML from `file://`; check for console errors; read with AI off; run the print preview on each.

**Release statement template**
> "Revision `<SHA>` of topics `<A to E>` at routes `<R>` passed checks `<list>`. Not tested: `<list>`. Known issues: `<list>`. Owner dispositions: `<list>`. Rights status of images: `<state>`."

Nothing broader may be claimed.

**Branches**
- IF all authorized and smoke tests pass: record URLs, commit hashes and timestamps.
- ELSE: block and route.
- IF UNCERTAIN (rights, privacy, cost): do not deploy. Local preview continues.

**Outputs:** deployment verification record, release statement, rollback note.
**Roles:** Implementor 1 executes, Auditor 3 verifies, you decide release.
**Exit:** narrow release statement supported by evidence.
**Return:** P13 or the owning phase.

---

### P15: User and learner feedback

**Goal questions**
- Is every reviewer or learner finding captured, classified and routed to its earliest owning phase, without editing released text directly?

**Self-inquiry seeds**
- Is the finding about **evidence** (a factual error), **pedagogy** (confusion), **usability**, **accessibility**, **scope** or **preference**?
- Which passage, route and revision does it refer to?
- Which earliest phase owns the fix?
- Does the same confusion appear in several reports? (Doubt patterns feed P3 diagnostics.)
- What question or test must change?
- What decision does this supersede?
- What work continues while it is pending?

**Rules**
- **Released text is never edited in place.** A fix creates a new revision with a ledger supersession.
- An evidence-based flag triggers re-verification whoever raised it. A pure preference does not override evidence.
- Collect only the learner data that is needed, and only with your authorization. Free-text feedback can contain personal information.
- For the POC, there are no real learners yet. Feedback comes from you, reviewers and proxies, and is labelled as such.
- In-app capture is **specified, not built** (D8). Until then, a versioned feedback register file with one writer is used.

**Outputs:** structured issue register (topic, severity, pedagogical impact, owning phase), prioritized enhancement ledger.
**Roles:** R2 triages. Auditors validate. You decide priority conflicts.
**Exit:** every item has an owner phase and a status.
**Return:** the owning phase, then retest.

---

### P16: Quality benchmarking and system learning

**Goal questions**
- What did this topic teach us about the pipeline, and what concrete change prevents each repeat?

**Self-inquiry seeds**
- **Escape analysis:** for every defect, in which phase was it introduced and in which phase was it caught? If authoring should have prevented it, the fix goes into the author's questions, not only the auditor's.
- Which self-inquiry seeds, linters or tests would have caught it earlier?
- Which recurring error modes appear across waves, and what detector eliminates each?
- Against which exemplars are we benchmarking? The Article 136 sample is an unverified **pedagogy** exemplar only. For state PSC expectations, the official syllabus and past papers are needed (Q8).
- Was the context-loss failure repeated?

**Metrics (diagnostics, not targets)**
Cycle time per phase, rework loops per topic, defect escape rate, verification density (share of consequential claims with a verified locator), Summit yield per sweep (should trend to zero), share of NOT RUN and BLOCKED items.
Guard against gaming: lower rework must never come from weaker audits. Canary results detect that.

**Cold-start handoff test (new, aimed at your main complaint).** A fresh AI is given only the ledger and the Topic Context Pack. It must correctly state the goals, current decisions, superseded decisions, open items and next action. Any wrong answer is a **ledger gap** and is fixed in the ledger.

**Change control for rules.** Proposed changes to prompts, heuristics and linters are `proposed` ledger records. R1 reviews them and you approve rule changes. One writer per rules file. Each change names the defect it prevents and the test that would show it working.

**Outputs:** architectural learning report, proposed rule changes, updated error-mode catalogue, handoff-test result.
**Roles:** R1 leads, auditors supply findings, you approve rule changes.
**Exit:** every escaped defect has a prevention proposal or a recorded reason for none.
**Return:** feeds P0 of the next wave.

---

## 3. The Betterment Summit (P10-B) procedure

**Purpose.** After correctness is established, ask whether the finished artifact can be **meaningfully** better. This is your "see if anything can be more explainable, more understandable, better SVG, better image, more proper data or current, more comprehensive, more depth, more like a teacher" check.

**Preconditions.** P10-A has no open consequential `FAIL`. The revision is frozen at a SHA. Improvements change the artifact, so every accepted change goes back through delta P10-A, P7.5 and P10.5.

**Panel (by capability, not brand)**

| Seat | Capability | Independence |
|---|---|---|
| Learner-reader | Reads as the assumed learner, aloud, marking where they get lost | Not the author |
| Skeptic | Fact-check and inversion on the central claims | Not the author, not the P10-A auditor for the same claims if possible |
| Visual and accessibility reviewer | SVG, image, twin, print | Auditor 3 or equivalent |
| Completeness reviewer | KB disposition and external sweep | Auditor 1 or equivalent |
| Currency reviewer | As-of dates and current affairs | Needs web authorization (Q10) |
| Author | Responds to proposals, never rules on them | Author |

**Steps**
1. **S0 Summit brief.** Frozen SHA, goal charter, P10-A results, KB disposition ledger, known weaknesses, residual misconceptions.
2. **S1 Independent passes.** Each reviewer works alone, so their findings are not anchored by others.
3. **S2 Proposal register.** Every proposal states: dimension, location, current problem (quoted), proposed change, **learner benefit tied to a goal ID**, evidence required, a **test that would prove the improvement**, what could get worse (length, readability, scope), and which phases must rerun.
4. **S3 Triage by a non-author.** Outcomes: `accept now`, `accept to extension`, `defer to backlog`, `reject` (with reason). **Material-gain test:** a change qualifies if it (a) fixes a goal failure, or (b) improves a demonstrable learner-facing property, such as fewer steps to the answer, a confusion point removed in a naive read, a missing sourced mechanism that changes a transfer answer, or a visual misreading removed. Pure taste is logged as preference and applied only if you choose.
5. **S4 Apply** through the owning phase. One writer per artifact.
6. **S5 Before-and-after verification.** The same test questions on the old and new versions. The improvement must be shown, and no other dimension may regress.
7. **S6 Stop or sweep again.**

**Stop rule.** Stop when a complete independent sweep yields **no `accept now` proposal with material gain**. Cap at **three sweeps** per artifact. Unresolved proposals go to the backlog with a reason, and you may authorize more sweeps.

**The eight dimensions and their probes**

| Dimension | Probes | Evidence of improvement |
|---|---|---|
| 1 Explainability | Take the hardest step. Can it be reached in fewer moves? Does the explanation name why, not just what? | Naive reader reaches the answer with fewer stumbles |
| 2 Understandability | Where would a learner interrupt the teacher? Are those questions answered inline? Are terms defined before use? | Interruption list shrinks |
| 3 SVG quality | Cover the caption: can the viewer state the claim? Does it beat a table? Is any element decorative? | Viewer states the intended claim |
| 4 Image quality | Remove the image: does teaching survive? Does each callout carry teaching, and is the walkthrough more than a caption? | Image earns its place, or is replaced by native SVG |
| 5 Data and currency | Recompute every figure. Is every volatile claim dated and sourced? Is the as-of date still current? | Zero stale or unsourced volatile claims |
| 6 Comprehensiveness | Every claim in the topic's KB view has a disposition (used, recap, extension, excluded with reason, pending). Run an external sweep for what the books lack. | Zero unassigned claims; new sourced findings logged |
| 7 Depth | What is the next question a curious learner asks? Answered, pointed to, or deliberately out of scope? | Added depth changes a transfer answer, or goes to extension |
| 8 Teacher-likeness | Read aloud. Is there a rhythm of puzzle, evidence, reasoning, check? Does the picture carry part of the story? | Read-aloud reviewer marks fewer "form-like" passages |

**POC boundary.** The Summit may find adjacent topics worth teaching. They go to the backlog as references, never as new POC topics.

**Honest limit.** AI reviewers can judge ambiguity and consistency. They cannot prove that a human learner understands. See TL tests below.

---

## 4. Test system

### 4.1 Five verdict lanes, never merged

| Lane | Question | Example of what a pass **cannot** show |
|---|---|---|
| **Source truth** | Is each consequential claim supported by an opened page of a suitable source? | That a learner understands it |
| **Teaching quality** | Does the design teach, and does it resist keyword guessing? | That the facts are right |
| **Learner understanding** | Did real or proxy learners get it? | That the source is right |
| **Technical and access** | Does it function, resolve, print and work with assistive tools? | That the content is correct |
| **Release readiness** | Is a **specific** release statement justified, with rights, privacy and authority settled? | That every lane is excellent |

A release statement lists the lanes it covers and the lanes it does not.

### 4.2 Test families

| Prefix | Family | Method | Automatable | Blocks release |
|---|---|---|---|---|
| TK | KB integrity: page coverage, sampled recall, cluster precision, seeded conflicts, retrieval gold set | Sampling plus script | Partly | Yes for KB claims used |
| TG | Goal traceability: orphan goals, orphan tests, goal quality | Matrix check | Yes | Yes |
| TS | Source truth: locator reproduction, whole-claim support, exact quotation, version and as-of, counter-source | Opened pages | Mostly manual | Yes |
| TP | Pedagogy: changed-fact scenario, misconception residue, keyword-guess resistance, model answer reasoning | Reviewer plus proxy | Partly | Yes |
| TL | Learner understanding (see §4.3) | Human or proxy | No | Per claim made |
| TV | Visual: declared question answered, labels sourced, false-inference probe, twin parity, clipping and invisible layers | Render and review | Partly | Yes |
| TT | Technical: IDs, routes, links, states, unsafe markdown or SVG rejected, search revision, single-source | Scripts | Yes | Yes |
| TA | Accessibility and print | Automated plus manual | Partly | Yes for stated scope |
| TR | Regression (harness in P10.5) | Scripts | Yes | Yes |
| TC | Cross-chapter consistency | Registry queries plus domain review | Partly | Yes |
| TX | Privacy, security, rights: no secrets in browser, no localhost calls, learner data authorized, image rights | Scripts plus owner decision | Partly | Yes |
| TM | Meta: canary sensitivity, test weakening, question-class coverage | R1 | Partly | Yes |
| TH | Handoff: cold-start ledger test | Fresh AI | Yes | Informs P16 |

### 4.3 Learner understanding test levels (honest evidence strength)

| Level | Method | What it supports |
|---|---|---|
| L0 | An AI proxy given **only the lesson**, answering the retrieval and changed-fact items | "No ambiguity found by this proxy". It does **not** show learning, because models already know much of the material and cannot truly simulate a novice. |
| L1 | A human think-aloud with a few people, ideally close to the target learner | Real confusion points and misreadings |
| L2 | A small pretest and posttest pilot with delayed recall | Evidence of learning gain |

**No learner-outcome claim is made without L1 or L2 evidence.** Whether to run L1 for the POC is Q9.

### 4.4 Which change invalidates which tests

| Change | Invalidates |
|---|---|
| Prose edit that touches a claim | TS for those claims, TP, P7.5 sync, twin parity, TR, search index |
| Visual edit | TV, TA (print and contrast), twin parity, P7.5 |
| ID, alias or route change | TT, TR, TC, everything that references the ID |
| Source or claim status change | TS, any passage and recap line using it, the Audit Record |
| Style or CSS change | TA, print proofs, TV |
| Any SHA change | **Every earlier result is stale** and must be rerun or marked stale |

### 4.5 Evidence record for every test

```yaml
test_id: TS-ART136-014
lane: source_truth
goal_ids: [G1-ART136-03]
artifact_id: stable-id
revision_sha: <sha>
method: opened-page check
tool_or_reviewer: <role/capability, not the author>
result: PASS | FAIL | BLOCKED | NOT RUN | N/A
evidence_path: path-or-ref
limits: what this result does not show
blocks_release: true
```

### 4.6 Test selection by topic anatomy
The topic's structures (Part 1, §3.2) choose which extra tests apply. A computation needs recomputation with changed values. A spatial relation needs scale and boundary checks. A transformation needs a novel-sentence test. A legal point needs current-status and holding-breadth checks. The per-discipline matrix in your brief is the **catalogue of probes**, and the anatomy selects from it. Any test not applicable is recorded `N/A` with a reason, never omitted silently.

---

## 5. Omni Flow production pipeline

I know nothing about Omni Flow's capabilities beyond what you told me: **22 images per batch, run outside the system by a human.** Unknown capabilities (prompt length, reference images, seeds, aspect options, variant counts, terms of use) are asked in Q4. Nothing below depends on them.

### 5.1 State machine
`planned → prompt-ready → in-batch → awaiting-images → received → under-review → accepted | rejected(reason) → assembled → verified`, with `fallback-native-svg` as an always-available exit.
**Learner view:** only `verified` scenes appear. In a preview or review mode a non-final scene shows a clear "image pending" label. A broken image never appears.

### 5.2 Stages

**OF0: Scene need decision (in P4 and P5)**
A raster is justified only when atmosphere teaches something a diagram cannot. The **Scene Need Record** states: teaching purpose, claims carried, evidence-bearing or atmosphere, which details are documented and which are imagined, sensitivities (real persons, religious imagery, violence), the native-SVG alternative, and the fallback. Zero scenes is valid.

**OF1: Topic style sheet (the style anchor, per topic or era)**
Medium and era look, palette, line quality, 16:9 framing, composition rules, recurring characters described generically, props, architecture and dress (with source notes), and the **forbidden list**: any text, letters, signs or pseudo-script, modern objects, logos, watermarks. For colonial or Crown-rule topics your approved engraving aesthetic is the anchor. Other topics get a different anchor or none.
Real individuals are not depicted as portraits presented as record. A scene may show a generic figure, labelled as illustrative.

**OF2: Prompt spec per image**

```yaml
image_id: <topic-scoped stable id>
scene_id: <blueprint scene>
teaching_purpose: "what the learner should notice"
claim_ids: []
evidence_status: documented | atmosphere
composition: {focal_point, foreground, background, negative_space_for_callouts: [regions]}
period_details: [{detail, source_ref}]
style_anchor_ref: <style sheet id>
anachronism_guard: [list]
text_policy: "no lettering of any kind"
aspect: 16:9
prompt_text: "generated from this spec with the style prefix prepended identically"
negative_prompt: "text, letters, signage, logos, watermark, modern objects"
acceptance_rubric_ref: <OF5>
fallback: native-svg-spec-ref
```

The prompt must leave **negative space where callouts will land**, because callouts are drawn afterward.

**OF3: Batch plan**
- **Pilot batch first.** Choose the scenes most likely to expose style drift (one crowd or architecture scene, one interior, one object close-up). Measure the acceptance rate and the drift. Then lock the style prefix.
- **Batches** = ⌈R ÷ 22⌉, where R is the planned requests, **R = ⌈N ÷ observed acceptance rate⌉ plus a margin**. Illustration only: N = 8 scenes at an observed 50% acceptance gives R = 16, so 1 batch. I set no fixed retry quota.
- **Batch file:** one row per image, keyed by `image_id`, plus `batch_id`. The style prefix is identical in every row. Recurring characters and props use the same descriptive text everywhere to keep continuity across batches.
- **Re-prompts** go into the next batch. A safety valve of three attempts per scene, then fall back to native SVG. You can change it.

**OF4: Human run and intake**
The operator returns files named `image_id` plus a candidate suffix, and logs: batch, date, tool and version if shown, settings. Intake checks: filename match, expected versus received count, aspect and resolution, format, checksum. Files stay in quarantine until reviewed. Edits are limited to documented crops.

**OF5: Review rubric** (Auditor 2 for teaching, Auditor 1 for period accuracy)
Any text or pseudo-text is a **fail**. Wrong-period objects, artefacts (hands, faces, structure), cultural or religious accuracy, unintended depiction of real persons, violence level, style fit, room for callouts, contradiction of any claim, greyscale legibility, and the **remove-image test** (does the scene earn its place). Outcomes: accept, accept with crop, reject and re-prompt, or reject and use native SVG. Every rejection carries a **reason code**, and the codes improve the next prompts and feed P16.

**OF6: Panel assembly**
Layers from Part 1 stay: image, annotation, evidence tags, walkthrough (look, notice, think, link, check), caption with source and **"illustrative reconstruction" badge**, and the text twin.
The **static baseline** has numbered callouts baked into the SVG and the walkthrough as an HTML ordered list, so everything works without JavaScript and in print. An interactive reveal is an optional enhancement.
Embedding method is a structural choice, so three options are compared on one pilot panel by Auditor 3:

| Option | Structure | Risk |
|---|---|---|
| A. Inline SVG in the HTML page, raster by relative path | One DOM, real text, accessible | Relies on the page loading the raster |
| B. Standalone SVG with the raster as a base64 data URI | Self-contained file | Large files, and print and diff costs |
| C. HTML figure with `<img>` plus an overlay SVG in one container | Raster and annotation are separate files | Alignment must be kept at every size |

Test criteria: `file://`, JS off, print, zoom, screen reader, file size. My provisional lean is A or C, and the pilot decides.
All labels are real SVG text, never baked into the raster. If Hindi text is shown, a font with Devanagari support must be present in screen and print.

**OF7: Provenance and rights**
Each image record: image ID, prompt, batch, date, tool, reviewer, rights status. Rights are **unconfirmed** until you decide. If the tool's terms do not allow print or book publication, scenes fall back to native SVG, so content is never blocked.

**OF8: Retest**
Twin parity, callout-to-claim links, print rendering, then P7.5 consolidation and P10.5 regression.

### 5.3 Illustrative prompt spec (placeholders only)
For the 1858 topic, a scene about how the announcement reached the public. The blueprint must first verify **whether, where and how** it was announced, and which physical details are documented. The prompt spec cannot assume any of that. Until verified, the scene stays `atmosphere`, carries the badge, and uses generic figures. If the sources do not document a public setting at all, the scene is dropped and a native timeline or annotated source takes its place.

---

## 6. Where you intervene and where the AI decides

| You decide | The AI decides, with a non-author check |
|---|---|
| Scope changes, rights, privacy, provider and web-tool access, budget, release | Questions to ask, anatomy scan, representations, options and recommendation |
| Rule changes to prompts and linters (P16) | Embedding method, test selection, regression harness contents |
| Dash handling of verbatim text (Q1) | Which claims to hedge, hold or drop |
| Whether human learners test the POC (Q9) | Number of scenes and prompts per topic |

---

## 7. Owner questions (only genuinely open ones)

| Q | Question | Options | Recommendation | Default meanwhile |
|---|---|---|---|---|
| Q1 | Verbatim quotes and the zero-dash rule | (a) store originals as Unicode escapes plus a normalization record, learner copy normalized; (b) normalize everywhere and lose the original | (a) | (a) |
| Q2 | Quick Recap vs "no summary boxes" | (a) a separate revision page from verified claim IDs; (b) drop it | (a) | (a) |
| Q3 | Visual twin visibility | (a) `sr-only` plus a visible "text version" disclosure plus print-visible; (b) `sr-only` only | (a) | (a) |
| Q4 | Omni Flow facts: prompt length, reference images, seed or variants, aspect options, commercial and print terms, who runs batches, return file naming | Your input | Send them when known | Rights unconfirmed |
| Q5 | Does the webapp read `book/src` content or a separate content store? | Same source / separate store | Same source with a hash test | Unknown, test required |
| Q6 | Rename "Audit certificate" to "Audit Record" with a mandatory scope and not-tested block | Rename / keep name plus block | Keep your name, add the block | Keep plus block |
| Q7 | Coaching or third-party material in the repo | (a) usable for recall and leads only, never cited; (b) exclude from the KB entirely | (a) | (a) |
| Q8 | Source of "state PSC expectations" for P16 | Official syllabus and past papers in repo, or none | Name the files, or authorize their retrieval | Unknown |
| Q9 | Human learner testing for the POC | None (L0 only) / L1 with a few people / L2 pilot | L1 with 3 to 5 people, if you can arrange it | L0 only, with no learner-outcome claim |
| Q10 | Web research tool and consultant AI disclosure tier (carried from Part 1) | Approve a named tool and tier / books only | Approve a tool, Tier 1 disclosure | Books only, Tier 0 |

None of these blocks Part 4. Defaults apply and every default is logged as provisional.

---

## 8. Part 4

The next part contains:
1. The **webapp task, data and status model** (file-based MVP, with the identity tuple, phase-status record, question and branch records, option and peer-decision records, test evidence records, scene state machine).
2. The **five POC topics walked through the engine**, each with its own anatomy scan, representation candidates, expected question families, probable extra tests, whether scenes are justified, and its likeliest failure modes.
3. The **decision ledger seed**, pre-filled with the confirmed, superseded and provisional decisions from this conversation.
4. The **role prompt skeletons** that read the ledger first.
5. The final **self-audit** of what I could not verify.

Say **"next"**, or change anything above first.
# Part 4 of 4: Webapp Model, POC Topic Walkthroughs, Ledger Seed, Role Prompts, Self-Audit

I have not inspected the repository, and I have written no durable artifact. Everything below is a proposal until an authorized role commits it. Where a path or format is a proposal, it is marked as one.

---

## A. Webapp task, data and status model (file-based MVP)

### A1. Design rules

1. The webapp orchestrates and displays. It never authors teaching content, claims, verdicts or statuses.
2. The learner view shows only artifacts whose state is `verified` for the current revision. The Review Studio view shows every state, including pending ones, labelled honestly.
3. Static reading never depends on this state layer. If state files are missing, corrupt or stale, the book still renders and the app shows "status unavailable", never a guessed status.
4. Browser calls use relative same-origin paths only. No localhost from the browser, no secret-bearing provider call, no provider call at all without explicit approval.
5. One writer per file. Every write is attributed to a role and an event.
6. A status is a claim with evidence. A status without an evidence path or event reference is invalid.

### A2. Proposed layout (all paths provisional, pending Q5 and path authorization)

```
state/
  ledger/
    DL-0001.yaml ...              one file per decision, one writer (Chief or delegate)
  events/
    events.jsonl                  append-only; never edited; one JSON object per line
  topics/<topic_id>/
    charter.yaml                  Topic Goal Charter (G1)
    anatomy.yaml                  anatomy scan result and weights
    phase-status.yaml             one record per phase
    questions/<question_id>.yaml
    branches/<branch_id>.yaml
    decisions/<decision_id>/
      brief.yaml                  options
      peer.yaml                   consultant verdict
    tests/<test_id>.yaml
    scenes/<scene_id>.yaml
  tasks/<task_id>.yaml            direct mode and webapp mode
  registry/
    ids.yaml                      stable_id registry and aliases (aliases need evidence)
```

The topic folder name is an opaque `topic_id`. Subject appears only as tags inside `charter.yaml`, many-to-many. Nothing is filed or routed by subject.

Integrity mechanics:
- Atomic write: write a temp file, then rename.
- Every record carries `rev` (integer). A writer must supply the `rev` it read, and a mismatch means reject and re-read.
- Each record write appends an event to `events.jsonl` with `event_id`, `record_path`, `record_hash`, `writer_role` and `at`.
- A nightly or on-demand `state_check` verifies each record's hash against its last event. Mismatch means the record is `tampered_or_unlogged` and is hidden from the learner view.

### A3. Identity tuple (attached to every artifact and task)

```yaml
identity:
  stable_id: "T-<opaque-slug>"        # immutable; examples are placeholders, not canonical IDs
  artifact_type: topic_page | quick_recap | scene | svg | claim_view | test_record | decision | prompt_spec
  change_type: new | revision | integration
  parent_id: null                     # required when change_type is revision or integration
  source_revision: "<git SHA the work was based on>"
  outcome_ref: "<path or content hash of produced artifact>"
  assignment_event: "<event_id>"      # webapp mode
  task_id: "<task id>"                # direct mode
  # rule: exactly one of assignment_event or task_id is set
```

Validation rules:
- `stable_id` resolves in `registry/ids.yaml` to exactly one topic. **Negative test:** a syntactically valid ID that resolves to a different topic than the task's topic must fail the intake.
- Aliases exist only with an evidence reference. No guessed crosswalks.
- Titles may change freely. IDs change only by ledger decision.

### A4. Task record

```yaml
task_id: "TASK-..."
topic_id: "T-..."
phase: "P6"
assigned_role: "Kilo"
mode: direct | webapp
inputs: [ {ref: "...", revision: "<SHA or hash>"} ]
allowed_paths: ["..."]             # authorization boundary; anything outside is a violation
forbidden: ["provider_call", "credential_use", "source_upload", "deploy"]
goal_ids: ["G1-...", "G2-..."]
status: queued | assigned | in_progress | blocked | submitted | under_audit | accepted | rejected | superseded
blocked_reason: null               # required if blocked
blocked_independent_work: [ "task ids that may proceed" ]
submitted_outputs: [ {ref: "...", hash: "..."} ]
author_role: "Kilo"
acceptor_role: null                # must differ from author_role; set at acceptance
rev: 1
```

Rules: `acceptor_role` equal to `author_role` is invalid. A `blocked` task must list safe independent work and must not halt it.

### A5. Phase-status record

```yaml
topic_id: "T-..."
phase: "K1 | P0 | P1 | P1.5 | P2 | P2.5 | P3 | P4 | P5 | P6 | P7 | P7.5 | P8 | P9 | P10-A | P10-B | P10.5 | P11 | P12 | P13 | P14 | P15 | P16"
status: not_started | executing | executed | coalesced_into | not_applicable | blocked | stale
coalesced_into: null               # required if status is coalesced_into
status_reason: ""                  # required for not_applicable, blocked, stale
owner_role: "R1"
input_revision: "<SHA/hash>"
output_refs: []
exit_check_ref: null               # test or question record proving exit
goal_ids: []
open_branch_ids: []
stale_since_event: null
ledger_refs: []
rev: 1
```

Rules:
- `executed` requires `output_refs`, `exit_check_ref` and zero open consequential branches.
- `not_applicable` requires a reason and a ledger reference. No silent gaps.
- Any change to `input_revision` upstream flips downstream phases to `stale` automatically. Stale means previous results do not carry.
- A return to an earlier owning phase writes a new event and sets all later phases `stale`.

### A6. Question and branch records

The 13 fields of the question record are defined in Part 1. I do not restate them here, to avoid drifting from the canonical definition. If this envelope and Part 1 disagree, Part 1 wins. The storage envelope adds:

```yaml
question_id: "Q-..."
topic_id: "T-..."
phase: "P3"
layer: L1_production | L2_phase_test | L3_summit_system
goal_ids: ["G1-...", "G2-..."]
generated_by: "<role or consultant descriptor>"
asked_of: "<role>"
part1_fields: { ... }              # the 13 Part 1 fields, unchanged
answer: null
answer_status: unanswered | answered_from_source | answered_by_reasoning | deferred | not_applicable
evidence_refs: []                  # claim IDs or opened source pages
spawned_question_ids: []
spawned_branch_ids: []
rev: 1
```

```yaml
branch_id: "B-..."
topic_id: "T-..."
raised_by_question: "Q-..."
kind: IF | ELSE | IF_UNCERTAIN
condition: "<plain statement>"
action: "<what happens>"
next_phase: "P4"
return_to_phase: null              # earliest owning phase if rework is needed
status: open | taken | closed | abandoned
closed_by_event: null
rev: 1
```

An `IF_UNCERTAIN` branch that lacks a consultant becomes a provisional decision and appears in the ledger. Unaffected work continues.

### A7. Option and peer-decision records

```yaml
# decisions/<decision_id>/brief.yaml
decision_id: "DB-..."
topic_id: "T-..."
phase: "P5"
question: "<what must be decided>"
decision_kind: representation | scope | source | pedagogy | technical
options:
  - option_id: "O1"
    summary: ""
    main_relation_encoded: ""      # structural distinctness fields
    reading_operation: ""
    what_it_omits: ""
    clarifies: ""
    hides: ""
    evidence_needed: ""
    cost: ""
    risk: ""
    falsifier: ""                  # an observable result that would show this option fails
  # at least two options; three structurally distinct for representation decisions
recommendation: {option_id: "O2", reasons: []}
distinctness_check: {passed: true, checked_by: "<non-author role>"}
disclosure_tier: 0 | 1 | 2         # tier 2 needs owner approval recorded in ledger
consult_payload_hash: ""
status: drafted | sent | answered | decided | provisional
author_role: ""
rev: 1
```

```yaml
# decisions/<decision_id>/peer.yaml
decision_id: "DB-..."
consultant: {capability: "free external AI, no repo access", identity_note: "", independent_of_author: true}
verdict: confirm | choose_other | improve | reject_all
chosen_option_id: ""
betterments: [ {item: "", benefit_goal_id: "", test: ""} ]
falsifier_run: {executed: false, result: NOT RUN}
adjudicated_by: "<non-author role>"
final_status: decided | provisional
ledger_ref: "DL-..."
rev: 1
```

Rules: consultant verdicts are input, not verification. Consequential claims inside a consultation still need an opened source page. If no consultant is available, `final_status` is `provisional`.

### A8. Test evidence record

```yaml
test_id: "TT-..."
lane: source_truth | teaching_quality | learner_understanding | technical_access | release_readiness
family: TK | TG | TS | TP | TL | TV | TT | TA | TR | TC | TX | TM | TH
goal_ids: []
artifact_id: "T-..."
revision_sha: "<exact revision tested>"
method: ""
tool_or_reviewer: ""
independent_of_author: true
result: PASS | FAIL | BLOCKED | NOT RUN | N/A
evidence_path: ""
limits: ""                         # what this result does not cover
blocks_release: true | false
learner_level: L0 | L1 | L2 | null
rev: 1
```

Rules:
- A result applies only to its `revision_sha`. A SHA change makes it stale.
- No result for a lane means NOT RUN, never PASS.
- Lanes are never averaged or merged.
- A PASS with empty `limits` is invalid.
- Edits to a test definition or threshold require a ledger entry.

### A9. Scene state machine

States: `planned`, `prompt-ready`, `in-batch`, `awaiting-images`, `received`, `under-review`, `accepted`, `rejected`, `assembled`, `verified`, `fallback-native-svg`, `dropped`, `stale`.

| From | To | Actor | Guard (must be true and evidenced) |
|---|---|---|---|
| (none) | planned | R1 or R2 | OF0 scene need record exists; justification names a teaching purpose |
| planned | prompt-ready | R2 | Prompt spec YAML complete; `text_policy` is "no text, no letters, no pseudo-text"; anachronism guard filled; style anchor referenced |
| planned | dropped | Auditor 2 or R1 | Non-applicability reason recorded (valid outcome) |
| prompt-ready | in-batch | Owner or delegate | Batch plan lists it; batch size is at most 22 |
| in-batch | awaiting-images | Owner or delegate | Batch submitted by a human run |
| awaiting-images | received | Implementor 1 | File present; hash recorded; naming matches return convention (Q4) |
| received | under-review | Auditor 2 | Review rubric assigned |
| under-review | accepted | Auditor 2 and Auditor 1 (facts) | Rubric passed; zero text or pseudo-text; period details checked; rights status recorded as a state, even if "unconfirmed" |
| under-review | rejected | Auditor 2 | Rejection reason coded; retry count incremented |
| rejected | prompt-ready | R2 | Prompt revised; retry count at most 3 |
| rejected | fallback-native-svg | R1 | Retry cap reached, or owner chooses; native SVG task created |
| accepted | assembled | Kilo | Panel built per chosen embedding (A, B or C); SVG labels, callouts and walkthrough present; text twin adjacent |
| assembled | verified | Auditor 3 plus Auditor 1 | Twin parity, SVG validator, no-JS render, print check, source line present, "illustrative reconstruction" badge where applicable |
| verified | stale | system | Any input revision change |
| stale | under-review or assembled | owner of the change | Re-verification depending on what changed |

Forbidden transitions, enforced by the state checker: `received` to `assembled` (skips review), `planned` to `verified`, any transition to `verified` by the author of the assembly, and any state change without an event.

`fallback-native-svg` is always available and never a failure of the topic.

### A10. Learner-facing status mapping

| Internal state | Learner view | Review Studio view |
|---|---|---|
| Artifact `verified`, current revision | Shown as normal content | Shown with revision and audit record |
| `assembled`, not verified | Not shown; the text and native SVG baseline is shown instead | "Awaiting verification" with the missing checks listed |
| `in-batch`, `awaiting-images` | Not shown | "Images pending, batch N" |
| `stale` | Last verified revision is shown only if the owner permits; otherwise the baseline | "Stale since event E" |
| State files unreadable | Book renders normally | "Status unavailable" |

The learner never sees a progress bar implying finished work that is not finished. The "real finished result" in webapp mode is the static book page, served from the same source whose hash the app displays (Q5 default).

### A11. Event types (append-only)

`task_assigned`, `task_submitted`, `phase_status_changed`, `question_opened`, `question_answered`, `branch_taken`, `decision_sent`, `decision_decided`, `test_recorded`, `scene_transition`, `ledger_written`, `revision_frozen`, `stale_propagated`. Each has `event_id`, `at`, `writer_role`, `record_ref`, `record_hash`.

---

## B. The five POC topics through the engine

These are engine walkthroughs, not lessons. Every fact flagged "verify" is something I recall but have not checked against an opened source. Nothing here is a verified claim.

### B1. Polity: Article 136, Special Leave to Appeal

**Anatomy scan.** Primary structures: textual and legal (the Article's own words, clause 1 and the clause 2 exclusion), doctrinal (judicial discretion and its self-imposed limits), institutional (where this sits among the Supreme Court's other routes). Secondary: process or gate (petition, leave stage, appeal after leave), comparison (appeal as of right under the neighbouring Articles vs leave), case-based (leading judgments). Chronology (Constituent Assembly debate) is minor and currently unverified.

**Text to verify first:** clause 1 covers any judgment, decree, determination, sentence or order, in any cause or matter, by any court or tribunal in the territory of India, "notwithstanding anything in this Chapter". Clause 2 excludes courts or tribunals under armed forces law.

**Representation candidates (structurally distinct):**
- A. Route-and-gate diagram: all paths to the Supreme Court as a flow, with leave as a gate (process).
- B. Comparison matrix: as-of-right appeal vs special leave across trigger, who decides, scope, discretion (comparison).
- C. Courtroom storyboard of one petition's journey (narrative). Candidate only, since owner mentioned courtroom as a possible form.

The matrix doubles as the text twin for A. A confidence layer applies to anything still unverified.

**Expected question families:** textual (what does each phrase include or exclude), scope (courts vs tribunals, which orders), discretion vs right, neighbouring routes, limits and principles the Court applies to itself, procedure (leave granted vs refused, what follows), remedy overlap with writ routes, misconceptions (it is an ordinary appeal; only from High Courts; only civil), recency hooks (as_of), MP link only if a real one exists.

**Probable extra tests:** TS (quote and wording checked 100% against the opened text); TC (against the neighbouring Articles, writ jurisdiction, Article 142); TP (misconception probes written by Auditor 2); TV (matrix and diagram parity); TL (think-aloud if Q9 approves).

**Scenes:** not justified for meaning. A courtroom scene is at most atmosphere. Zero scenes is a valid outcome. If one is made, the colonial engraving style anchor does not apply, because this is a post-1950 topic (style anchor needs per-topic approval).

**Likeliest failure modes:**
1. Importing the sample's unverified items as fact (the Assembly quote, "wealthy litigants", the "grave injustice" threshold, the interlocutory claim, the tribunal route, the case summaries).
2. Presenting a judge-made self-limit as if it were constitutional text.
3. Confusing leave with a certificate-based or as-of-right appeal.
4. Overstating "any" and forgetting clause 2.
5. Too many cases, hiding the mechanism.
6. Stale case-law claims without an `as_of`.

### B2. History: one bounded 1858 topic

**Doubt N1 (open, with default):** the owner fixed "one bounded 1858 topic, a legal, administrative or constitutional change", but I do not have the exact bounding. Options:
- (a) **Recommended:** the administrative transfer under the Government of India Act 1858: what office and body replaced what, with the Proclamation used as a primary source for what was promised versus what structurally changed.
- (b) The Proclamation text alone: its promises, audience and wording.
- (c) A tight causal comparison "Company machinery before vs Crown machinery after".

Default: (a), logged provisional. A consultant should confirm.

**Anatomy scan.** Primary: institutional (Company organs to Secretary of State and Council), textual and legal (the Act, the Proclamation), source-critical (what the documents say vs later labels). Secondary: causation (why the transfer), chronology (short, bounded), comparison (before and after), human narrative (the public reading at Allahabad, a minor element).

**To verify:** Act dated 1858; Proclamation of 1 November 1858 read at Allahabad; Board of Control and Court of Directors replaced by a Secretary of State with a Council of 15 (the split of appointments is something I recall but have not verified); the Company's formal dissolution came later (I recall 1874, verify). Date conflicts and "later tradition presented as fact" were already flagged in earlier History audits, so every label such as "charter of rights" needs a source test.

**Representation candidates:**
- A. Before and after institutional diagram (power).
- B. Annotated primary source: Proclamation excerpts with a promise vs mechanism table (evidence and doubt).
- C. Short timeline with a confidence layer (order).

**Question families:** what exactly changed, who held power before and after, what the document promised vs what instruments existed to deliver it, what is a source and what is a later label, what the Act and the Proclamation each did (they are different instruments), what stayed the same, vocabulary (Crown, Secretary of State, Council).

**Probable extra tests:** TS on every date and name (two sources where official dates conflict); TC against adjacent chapters so 1857 and later Acts do not leak in; TP for the "Act vs Proclamation" confusion; TV for overlapping-card checks (a known earlier defect class); dash lint on any verbatim quote (normalize with hyphens or brackets, store original as Unicode escape per Q1 default).

**Scenes:** conditionally. A reading-of-the-Proclamation scene in the 19th-century political engraving style, with zero embedded text, is allowed only as `atmosphere` with the "illustrative reconstruction" badge, until a source documents the setting. If no source supports the setting, drop the scene and use the native timeline or the annotated source. Meaning always lives in the SVG.

**Likeliest failure modes:**
1. Scope creep into the whole 1857 revolt.
2. Merging the Act and the Proclamation.
3. Later tradition stated as fact.
4. Date conflicts resolved silently.
5. Overlap with the 1861 Council reforms.
6. A scene that invents costumes, faces or architecture.
7. A verbatim quote with an em dash left unnormalized.

### B3. Economy: RBI monetary policy tools

**Anatomy scan.** Primary: process or gate (the transmission chain), quantitative (rates, ratios, corridor), institutional (RBI, the Monetary Policy Committee, banks). Secondary: comparison (rate-based vs quantity-based tools), doctrinal (what each tool is for), chronology (framework changes over time, kept thin).

**To verify:** the instrument list (policy repo rate, standing deposit facility, marginal standing facility, CRR, SLR, open market operations, liquidity adjustment), the MPC composition and mandate, the inflation target and band, the benchmark-linked lending framework history, and what the standing deposit facility replaced or complemented. All current numeric values need `as_of` and a primary source (RBI publication), never coaching material.

**Representation candidates:**
- A. Transmission flow with lag markers: decision, money market, bank rates, credit, demand, prices (process).
- B. Bank balance-sheet view showing what CRR and SLR claim on deposits (quantity and structure).
- C. Rate corridor number line: floor, policy rate, ceiling (comparison and quantity).

These differ in relation encoded, so they pass the distinctness test.

**Question families:** direction of effect (a rise or fall in a tool's value, who gains, who pays), definitional (what each tool is and where the money sits), who decides, instrument classification, transmission frictions, why effects are lagged and uneven, numeric exercises, current-affairs hooks (latest decision with `as_of`), cross-link to inflation, banking and fiscal topics.

**Probable extra tests:** TK number check 100% with `as_of`; TP direction-of-effect probes; TC against inflation and banking chapters; TV numeric parity across prose, caption and SVG labels; freshness sweep at P11 and again before release.

**Scenes:** not justified. The mechanism is abstract and a generated image adds atmosphere only. A native SVG is the default.

**Likeliest failure modes:**
1. Stale rates or ratios.
2. Swapping repo and reverse-repo direction.
3. Treating the standing deposit facility and reverse repo as identical.
4. Confusing CRR (held with the RBI) and SLR (held by the bank in liquid assets).
5. "A cut makes loans cheaper immediately".
6. Scope creep into the whole monetary chapter.
7. Wrong MPC membership.
8. Numbers taken from derived exam literature.

### B4. Geography: Malwa and Bundelkhand physiography

**Anatomy scan.** Primary: spatial and comparison, with a physical process thread (rock to soil to drainage to land use). Secondary: quantitative (rainfall, elevation, with years), source-critical (boundary definitions differ across sources), human (land use and water stress).

**To verify:** the geological basis of each region (my recollection is volcanic basalt cover and black soils for Malwa, and old crystalline rock for Bundelkhand, but I have not checked either), the drainage systems of each, the administrative spread of Bundelkhand across more than one state, and which source defines each boundary. The Narmada-Son and Satpura-Maikal pair is a source candidate only, not part of this topic.

**Representation candidates:**
- A. Paired thematic maps, same scale and legend (space).
- B. Schematic cross-section showing rock, soil, relief (space and process).
- C. Causal chain from substrate to land use and water (process).

The comparison matrix is the text twin, with a source column.

**Question families:** where exactly (boundary and which authority), what the ground is made of, why soils and drainage differ, how relief shapes water and land use, what the sources disagree on, which numbers have which year, and exam-style locate-and-compare items.

**Probable extra tests:** TS on each boundary and rock claim against opened sources; TV on map legend consistency, scale, colour plus pattern for greyscale print; TC against drainage, soils and climate chapters; TX for map and image rights (outline sources).

**Scenes:** weakly justified. Landscape atmosphere (a flat black-soil plain vs rocky outcrops) could orient the learner, but generated imagery risks invented geography. A rights-clear photograph may serve better. Default: native SVG maps first, scene optional, decided through a Decision Brief.

**Likeliest failure modes:**
1. Invented map geometry in hand-drawn SVG (needs a sourced outline or a clearly schematic label).
2. Treating a cultural or administrative region as a physiographic one.
3. Rock or soil claims contradicting between sources, silently resolved.
4. Rainfall numbers without years.
5. A deficit narrative (drought stereotype) not backed by data.
6. Scope creep into Narmada-Son.

### B5. Language: active and passive voice in official correspondence

**Anatomy scan.** Primary: linguistic (form and function), process (transformation between voices), textual (genre conventions of official letters, orders, notes). Secondary: comparison (where each voice fits), branching (a decision about when to use which), contrast with Hindi voice categories (verify terms before use).

**To verify:** which authoritative source defines office-correspondence conventions (see N4), standard grammar references for form rules, and the Hindi terms for voice categories.

**Representation candidates:**
- A. Slot diagram of the transformation: object and subject exchange positions, verb form changes (transformation).
- B. Annotated official letter with each sentence's voice and the reason for the choice (evidence and text).
- C. Decision tree: "who matters in this sentence, is the actor known, what tone is needed" (branching).

**Question families:** form rules, tense and modal behaviour, which verbs cannot take the passive, agent omission, tone and impersonality in official writing, error spotting, transformation exercises, answer-key defensibility, Hindi parallels, and exam item types.

**Probable extra tests:** TP exercise validity (every item solved independently by a non-author, with multiple-correct-answer flags); TL read-aloud; TX (all sample letters are original, no copied circulars); TA text twin for the diagram; dash lint with extra attention because letters use dash conventions.

**Scenes:** not justified. No image carries meaning here.

**Likeliest failure modes:**
1. A false rule such as "the passive is always wrong or always right".
2. Answer keys with more than one defensible answer.
3. Stative or intransitive verbs wrongly passivized.
4. Style-manual disagreement presented as law.
5. Drift into a whole grammar chapter.
6. Foreign letter conventions presented as official Indian practice.
7. Hindi examples with unverified terminology.

### B6. Cross-topic observations

- Four of five topics benefit from a comparison structure, but each needs a different grammar, so no template is shared.
- Only 1858 has a scene with real justification risk, and only conditionally. Zero or one scene across the whole POC would be an acceptable outcome.
- Each topic's first Decision Brief should be representation selection (P5), drafted by R2, judged by a non-author.

---

## C. Decision ledger seed

This is proposed text. It becomes durable only when an authorized writer commits it as files under the ledger location. Until then, no AI may say a decision is "noted" or "recorded".

To keep the seed readable, each entry below shows the owner-schema keys that carry information. At commit, the writer must materialize all keys (`decision_id`, `created_at`, `owner`, `scope`, `statement`, `status`, `evidence_refs`, `alternatives`, `rationale`, `consequences`, `phase_impacts`, `test_impacts`, `next_action`, `supersedes`, `superseded_by`, `last_verified_revision`), with empty ones explicit. `created_at` is set by the writer. `last_verified_revision` stays `NOT RUN` unless a check was actually run.

### C1. Confirmed

```yaml
- decision_id: DL-0001
  owner: Chief
  scope: POC
  statement: "The POC has exactly one gold topic per subject, five in total, no extras."
  status: confirmed
  evidence_refs: ["owner brief and later owner statements"]
  supersedes: [DL-0002]
  consequences: "Adjacent topics found anywhere go to backlog, never to the POC."
  next_action: "Do not re-ask this."

- decision_id: DL-0003
  scope: POC topics
  statement: "Topics: Polity Article 136; History one bounded 1858 topic; Economy RBI monetary policy tools; Geography Malwa and Bundelkhand physiography; Language active and passive voice in official correspondence."
  status: confirmed
  consequences: "Exact 1858 bounding is separate, see DL-0041."

- decision_id: DL-0004
  scope: Polity
  statement: "The Article 136 sample is a pedagogy reference only. Its Assembly quote, 'wealthy litigants', 'grave injustice' threshold, interlocutory claim, tribunal route and case summaries are unverified hypotheses."
  status: confirmed
  test_impacts: "TS on all of these before any use."

- decision_id: DL-0005
  scope: Pipeline
  statement: "Evolved pipeline K0 to K3, P0 to P16 is adopted, including P16. P-label identities are kept. Phases may be executed, coalesced or not_applicable with a reason; labels are workflow responsibilities, never learner headings."
  status: confirmed
  consequences: "Migration mapping: nothing renamed; K-track is a pre-P0 library track; P10-A and P10-B are sub-entries of P10."

- decision_id: DL-0007
  scope: Questioning
  statement: "No hard rules on how the AI generates questions. Questions are defined per phase and differ between production, phase testing and overall testing. The AI re-asks in testing until the last output is better. Final testing asks about explainability, understandability, SVG and image quality, data and current affairs, depth and teacher-likeness."
  status: confirmed

- decision_id: DL-0008
  scope: Architecture
  statement: "Nothing is defined by subject folder. Topic anatomy and representation drive the work; the owner will supply representation ways; subject labels are ignored for routing."
  status: confirmed

- decision_id: DL-0009
  scope: Knowledge base
  statement: "Knowledge-base-first: per-chapter vectors of every repo book and PDF, then consolidated topic-wise full-coverage KB, then parts and blueprint, then research of current AI, gaps and context, then a final no-fact-missed validation. Goal is fewer future tokens. Static data from repo books first; live fetching not yet approved."
  status: confirmed

- decision_id: DL-0010
  scope: Content
  statement: "A Quick Recap of all facts for pre-exam revision is required."
  status: confirmed
  consequences: "Form pending Q2."

- decision_id: DL-0011
  scope: Images
  statement: "Images come from Omni Flow AI, at most 22 per batch. Every image sits under an SVG with teacher-style explanation. Images carry no embedded text; all labels live in SVG."
  status: confirmed
  consequences: "Platform terms pending Q4."

- decision_id: DL-0012
  scope: Style
  statement: "Zero-Dash invariant is strict across copy, code and HTML. Ranges use ASCII hyphen. Verbatim quotes with em dashes are normalized with hyphens or brackets so python tools/nodash.py exits 0."
  status: confirmed
  test_impacts: "Dash lint in P10.5 and P14."

- decision_id: DL-0013
  scope: Style
  statement: "Style anchor is approved per topic and era. The 19th-century political engraving aesthetic is designated for colonial and Crown-rule topics, with zero embedded text and accessible SVG text twins."
  status: confirmed

- decision_id: DL-0014
  scope: Webapp status
  statement: "Owner states Review Studio is BUILT and OPERATIONAL in webapp/ (commit b468190) with route /subject/[subject]/poc/[topicId] and static @media print CSS (commit 5c81319). Feedback panel and Auditor 3 handoff trigger are only specified in subjects/webapp-planning/KILO-AND-WEBAPP-MODERN-HISTORY-ALIGNMENT.md."
  status: confirmed
  evidence_refs: ["owner statement; not verified by the RAG AI"]
  last_verified_revision: NOT RUN
  next_action: "Auditor 3 verifies commits and routes before anyone relies on it."

- decision_id: DL-0015
  scope: Invariants
  statement: "sr-only visual-twin div adjacent to every visual; SVG has valid viewBox and unique title and desc IDs; static book carries 100% of teaching content without JavaScript; print-color-adjust exact for SVG."
  status: confirmed

- decision_id: DL-0016
  scope: P6
  statement: "Forbidden in P6: formulaic summary boxes, artificial word caps, repetitive template headings. No placeholders, meta-instructions or review flags in learner copy. No third-party tutoring or coaching references."
  status: confirmed

- decision_id: DL-0017
  scope: Safety
  statement: "No provider call, credential, source upload, cost or deployment without explicit approval. Browser API uses relative same-origin paths only. No browser localhost. No direct secret-bearing provider call. AI failure must not make static reading unavailable."
  status: confirmed

- decision_id: DL-0018
  scope: Verification
  statement: "Untested means NOT RUN, never PASS. A harness result applies only to tested criteria and the exact revision. Browser, source, learner and release acceptance are separate. Search indexes only approved content and is revision-bound."
  status: confirmed

- decision_id: DL-0019
  scope: Roles
  statement: "One writer per shared artifact. Authors do not accept their own work. A blocked task must not halt independent safe work. R2 output is not independent acceptance."
  status: confirmed

- decision_id: DL-0020
  scope: Confusion protocol
  statement: "On confusion, propose multiple options with a recommendation and ask a different free AI or human to confirm, choose or improve. For representation, three structurally distinct options where a real choice exists. Do not force a visual, story, current-affairs item, MP link or test count where not applicable; explain non-applicability."
  status: confirmed

- decision_id: DL-0021
  scope: Evidence hygiene
  statement: "Internal AI-generated repo chapters are T4 (navigation and gap-finding only, never corroboration). Model consensus is not verification. ID crosswalks need evidence. Researcher 2's summary table and owner commit statements are owner-stated, unverified."
  status: confirmed

- decision_id: DL-0022
  scope: Process
  statement: "A prompt must never say 'I have noted this' unless a durable artifact was actually updated."
  status: confirmed
```

### C2. Superseded

```yaml
- decision_id: DL-0002
  scope: POC
  statement: "Chief POC document: two topics per subject; pairs are only source candidates."
  status: superseded
  superseded_by: DL-0001

- decision_id: DL-0006
  scope: Polity plan
  statement: "Older Polity master plan: 8 stages and 12 teaching blocks with fixed budgets and templates."
  status: superseded
  superseded_by: DL-0005
  rationale: "Useful gates are kept; rigid budgets, fixed block counts and universal templates are retired."

- decision_id: DL-0023
  scope: Routing
  statement: "Early shallow plan assumed subject-based routing."
  status: superseded
  superseded_by: DL-0008
```

### C3. Proposed by the RAG AI (owner can accept, change or reject)

```yaml
- decision_id: DL-0030
  statement: "Betterment Summit stops when a full independent sweep yields no 'accept now' proposal with material gain; cap of 3 sweeps unless the owner authorizes more."
  status: proposed
- decision_id: DL-0031
  statement: "IDs are immutable; titles are free; renames only by ledger decision; alias map frozen after approval."
  status: proposed
- decision_id: DL-0032
  statement: "Omni Flow retry cap of 3 per scene, then native SVG; batches = ceil(R / 22) where R = ceil(N / observed acceptance rate) plus margin, pilot batch first."
  status: proposed
- decision_id: DL-0033
  statement: "Learner defaults: motivated competitive-exam adult (MPPSC-style), English with Hindi glossary of key terms, no video or audio in POC, official syllabus used only to order the Quick Recap and never to exclude facts."
  status: proposed
- decision_id: DL-0034
  statement: "Two tracks: Track A full library build in background; Track B POC slice first."
  status: proposed
- decision_id: DL-0035
  statement: "State files use one file per record with an append-only event log; format YAML for records, JSONL for events."
  status: proposed
  alternatives: ["all JSON", "SQLite file"]
```

### C4. Unresolved owner questions (defaults apply provisionally)

```yaml
- {decision_id: DL-0040, status: unresolved, statement: "Q1 verbatim quotes vs zero-dash", default: "Originals as Unicode escapes plus normalization record; learner copy normalized"}
- {decision_id: DL-0041, status: unresolved, statement: "N1 exact bounding of the 1858 topic", default: "Option (a) administrative transfer with Proclamation as primary source; needs consultant confirmation"}
- {decision_id: DL-0042, status: unresolved, statement: "Q2 Quick Recap form", default: "Separate revision artifact built from verified claim IDs"}
- {decision_id: DL-0043, status: unresolved, statement: "Q3 twin visibility", default: "sr-only plus visible disclosure plus print-visible"}
- {decision_id: DL-0044, status: unresolved, statement: "Q4 Omni Flow facts", default: "Rights unconfirmed; assume nothing about prompt length, references, seeds, aspect options, terms"}
- {decision_id: DL-0045, status: unresolved, statement: "Q5 webapp content source", default: "Same source as book, with single-source hash test"}
- {decision_id: DL-0046, status: unresolved, statement: "Q6 'Audit certificate' naming", default: "Keep name, add scope and not-tested block"}
- {decision_id: DL-0047, status: unresolved, statement: "Q7 coaching or third-party material", default: "Recall and leads only, never cited"}
- {decision_id: DL-0048, status: unresolved, statement: "Q8 source of state PSC expectations", default: "Unknown; use official syllabus and past papers once supplied"}
- {decision_id: DL-0049, status: unresolved, statement: "Q9 human learner testing", default: "L0 only, no learner-outcome claim; recommend L1 with 3 to 5 people"}
- {decision_id: DL-0050, status: unresolved, statement: "Q10 research tool and disclosure tier", default: "Books only, Tier 0; recommend approving a named tool and Tier 1"}
- {decision_id: DL-0051, status: unresolved, statement: "Brief metadata anomaly: report timestamps later than authoritative date", default: "Treat dates as unreliable; rely on SHA 808953665e72ca4d0a9534e636216643087eab8c only as owner-stated"}
```

---

## D. Role prompt skeletons

Every prompt begins with the same preamble.

### D0. Common preamble (all roles)

```
READ FIRST, BEFORE ANY WORK:
1. The decision ledger (all records), especially status confirmed, proposed, unresolved, superseded.
2. Your task record and the Topic Goal Charter for your topic.
3. Phase-status for your topic and any open branches.
If the ledger is unavailable or unreadable, STOP and report; do not proceed from memory.

RULES:
- You have no repository access unless your task grants specific paths. Do not claim to have inspected anything you did not open.
- Never say a decision is "noted" or "recorded" unless you wrote a durable artifact and can cite its path.
- Untested means NOT RUN. A result applies only to tested criteria and the exact revision.
- You may not accept your own work. One writer per shared artifact.
- Zero dashes: no em dashes or en dashes anywhere in output; use "to" or an ASCII hyphen for ranges.
- No provider call, credential use, source upload, cost or deployment without explicit approval in the ledger.
- Do not force a visual, story, current-affairs item, MP link or test count where not applicable; state why.
- If a blocker exists, say what it blocks and list independent work that can continue.
- Do not treat internal AI-generated chapters or model agreement as verification.
OUTPUT ENVELOPE: identity tuple, goal_ids served, claims used (IDs), what you did not do, what is NOT RUN, ledger records you propose.
```

### D1. Researcher 1 (methodology, schemas, handoffs)

```
ROLE: R1. Scope: methodology, schemas, handoff formats, pattern library, topic style sheet rules.
DO: define or revise schemas through proposed ledger records; keep the pattern library tagged by relation shown with "when not to use" rules; draft Topic Goal Charters; maintain the traceability matrix.
DO NOT: write teaching content, accept your own schemas, or change IDs without a ledger decision.
HANDOFF: schema change proposals go to Auditor 3 for technical review and to the owner for approval.
```

### D2. Researcher 2 (research, plans, blueprints)

```
ROLE: R2. Scope: research packs, plans, blueprints, Decision Briefs, prompt specs.
DO: build Topic Context Packs from claim IDs; draft options (three structurally distinct for representation); draft prompt specs with text_policy "no text, no letters, no pseudo-text".
DO NOT: present your own output as independent acceptance; cite T4 or derived exam literature as evidence; resolve a consequential claim from model memory.
HANDOFF: briefs go to a non-author consultant; claims go to Auditor 1.
```

### D3. Auditor 1 (source, fact, legal)

```
ROLE: Auditor 1. Lane: source truth.
DO: open the primary source page for every consequential claim; check quotes and numbers at 100% for POC topics; record source status (usable, limited, conflicting, unavailable) with reason and blocks_publication; run blind-first before seeing author verdicts.
DO NOT: average verdicts, accept a claim on consensus, or accept a file hash as reliability.
VERDICTS: PASS, FAIL, BLOCKED, NOT RUN per line; Audit Record with scope, SHA, lanes, not-tested block.
```

### D4. Auditor 2 (pedagogy, misconceptions, falsification)

```
ROLE: Auditor 2. Lane: teaching quality.
DO: write L2 phase test questions that differ from the author's; probe misconceptions; test options for structural distinctness; run falsifiers; chair Summit triage as a non-author; use canary defects in a sandbox copy never committed.
DO NOT: demand a visual, story or test count where not applicable; label preference as a learner obstacle without evidence.
```

### D5. Auditor 3 (schemas, IDs, routes, assets, technical, accessibility, print, tests)

```
ROLE: Auditor 3. Lane: technical and access.
DO: run the P10.5 checks (ID registry, links, claim-ID resolver, twin parity, number diff, dash lint, SVG validator, golden hashes, search index revision, build, diff check); give red-green proof; verify DL-0014 claims about the webapp before reliance; report manual accessibility checks as NOT RUN until a person does them.
DO NOT: treat automated accessibility output as full accessibility evidence; edit tests or thresholds without a ledger record.
```

### D6. Implementor 1 (app integration)

```
ROLE: Implementor 1. Scope: authorized app integration only.
DO: preserve IDs and provenance; show honest pending states; serve content from the agreed single source; keep browser calls relative same-origin; ensure the static book works with JS off.
DO NOT: invent content, canned audit claims or fixture data presented as real; call providers; widen allowed_paths.
```

### D7. Kilo (app and assigned content implementation)

```
ROLE: Kilo. Scope: assigned implementation within allowed_paths only.
DO: implement from the approved blueprint and chosen option; build static baseline first, JS as enhancement; place the text twin adjacent to every visual; assemble scene panels per the chosen embedding.
DO NOT: author facts not in the Topic Context Pack; mark your own work verified; leave placeholders, meta-instructions or review flags in learner copy.
```

### D8. Arena AI (book creation, assigned validation)

```
ROLE: Arena AI. Scope: direct book production or assigned validation tasks.
DO: work from the Topic Context Pack, not raw books; follow the topic's charter and chosen representation; record any new claim as a proposed claim, not as a fact.
DO NOT: self-accept; use coaching or tutoring references; apply a universal lesson template.
```

### D9. External consultant (different free AI or human)

```
ROLE: Consultant. You were given a Decision Brief at disclosure Tier <0|1|2>.
DO: confirm, choose a different option, or improve; explain what each option hides; propose a falsifier.
DO NOT: assume access to anything beyond the brief; present model memory as verified fact.
RETURN: verdict, chosen option, betterments tied to goals, and what you could not judge.
```

### D10. Chief or owner

```
ROLE: Chief. Authority: scope, ownership, rights, privacy, provider access, budget, release.
DO: answer owner questions, authorize paths and tools, approve or reject proposed ledger records, decide release.
NOTE: Your answers are durable only when written as ledger records; an AI proposing an update does not make it so.
```

---

## E. Owner questions

### E1. Q1 to Q10 (open, defaults apply and are logged provisional)

| # | Question | Default now | Recommendation |
|---|---|---|---|
| Q1 | Verbatim quotes vs zero-dash | Normalize in learner copy | Originals as Unicode escapes plus a normalization record |
| Q2 | Quick Recap form | Separate revision artifact | Yes, built from verified claim IDs |
| Q3 | Visual twin visibility | `sr-only` | `sr-only` plus visible "text version" disclosure plus print-visible |
| Q4 | Omni Flow facts: prompt length, references, seeds or variants, aspect options, commercial and print terms, who runs batches, return naming | Nothing assumed; rights unconfirmed | Owner supplies terms before any asset is released |
| Q5 | Webapp reads book source or separate store | Same source | Same source with a content-hash test |
| Q6 | "Audit certificate" naming | Keep name | Add scope and not-tested block |
| Q7 | Coaching or third-party material | Leads only | Never cited |
| Q8 | Source of state PSC expectations | Unknown | Official syllabus and past papers |
| Q9 | Human learner testing | L0 only, no outcome claim | L1 with 3 to 5 people |
| Q10 | Web research tool and disclosure tier | Books only, Tier 0 | Approve a named tool and Tier 1 |

### E2. New doubts from Part 4

- **N1: exact 1858 bounding.** Options (a), (b), (c) in B2. Recommend (a). Default applies.
- **N2: state file format and location.** Options: YAML records with JSONL events (recommended, human-readable and diffable); all JSON (easier for the app, harder to read); SQLite file (strong integrity, poor diffing). Depends on Q5 and path authorization.
- **N3: Geography boundary authority.** Options: an official or survey-based definition (recommended if one is found); a standard academic physiography text; the repo's POC examples. Default: state the definition used on the page and flag disagreement between sources.
- **N4: authority for official correspondence conventions.** Options: a government office-procedure manual (recommended; needs an opened copy); a standard grammar reference for form rules only; both. Default: grammar reference for form, and no claim about official convention until a government source is opened.
- **N5: economy `as_of` policy.** Options: freeze values at release with a visible date (recommended); refresh on every build (needs live fetch, not approved); omit current values and teach the mechanism only. Default: freeze with a visible `as_of`.

---

## F. Final self-audit: what I could not verify

### F1. Verification status

| Item | Status |
|---|---|
| Repository contents, commit SHAs b468190 and 5c81319, snapshot SHA | NOT RUN. Owner-stated; I have no repo access |
| Review Studio built and operational, routes, print CSS | NOT RUN. Owner-stated only |
| Chapter, module and coverage counts per subject | NOT RUN. Taken from the brief |
| Whether `tools/nodash.py`, `tools/build_book.py` behave as described | NOT RUN |
| Historical webapp audit findings (CORS, canned claims, ID mismatches) | Reported in the brief; not independently checked |
| Every statute, Article, date, rate, geological and linguistic fact in section B | NOT RUN. Recall only, each marked "verify" |
| Omni Flow capabilities, limits, rights | Unknown (Q4) |
| The 13 question-record fields | Not reproduced here; Part 1 is canonical and I did not re-derive them |
| Names of the 12 required response sections | I can only state with confidence that this part closes owner questions, the ledger protocol and the self-audit. I cannot re-verify the other nine against the brief's numbering from what I carry |

### F2. What is owner-required vs what I proposed

- **Owner-required:** one topic per subject, KB-first, Quick Recap, Omni Flow at 22 per batch, images under SVG, zero-dash, style anchor, P16, invariants, no-claim-without-evidence rules, roles, confusion protocol.
- **My proposals, open to change:** state file layout and formats, scene state machine details, event types, learner status mapping, the 3-sweep cap, the retry cap of 3, batch arithmetic, Tier 0 to 2 labels, learner assumptions, the L0 to L2 levels, the 11-check harness composition, and the per-topic representation candidates.

### F3. Known weak points

1. The architecture is large. Risk is over-process for a five-topic POC. Mitigation: phases can be `coalesced_into` or `not_applicable`, and the Track B slice should start with only the records a topic actually needs.
2. Consultants can disagree or be unavailable. The provisional-decision path prevents deadlock but accumulates provisional records that someone must retire.
3. The independence rules need enough distinct roles. If one human or model fills several roles, independence is nominal and the Audit Record must say so.
4. Zero-dash normalization of verbatim sources trades fidelity for compliance. The Unicode-escape original mitigates this but is the one place where an owner decision (Q1) matters.
5. L0 AI-proxy testing cannot show learner understanding. Without Q9, the POC cannot claim it.
6. The knowledge base recall threshold ("agreed threshold") has no number. It needs an owner or Auditor 1 proposal.
7. Text-layer quality of source PDFs is unknown until K0 runs. Scanned books would change the K1 cost and accuracy.

### F4. What I did not do

- No lessons, scripts, SVGs, prompts for Omni Flow, or content for any POC topic.
- No file writes, commits, tool runs or provider calls.
- No claim that any ledger entry is durable.

---

## G. Immediate next actions, safe to run in parallel

1. **Chief or delegate:** commit the ledger seed from section C as one file per record, and confirm or edit N1.
2. **Implementor 1 or Auditor 3:** run K0 on the five topics' source books and record hash, page count, text layer and edition.
3. **Auditor 3:** verify the DL-0014 statements (commits, routes, print CSS) and write the result as a test record.
4. **R2:** draft the P5 representation Decision Brief for each topic from section B, at Tier 0.
5. **Auditor 1:** open the primary texts for Article 136, the 1858 Act and Proclamation, and the RBI sources, and mark each "verify" item above as verified or disproved.
6. **Owner:** answer Q4, Q9 and Q10 when ready. Nothing above is blocked on them.

This completes the four-part architecture. If you paste the brief's list of 12 required response sections, I will map each one to where it is covered and flag any gap.
# Next: Topic Goal Charters (G1) for the five POC topics

The four-part architecture is complete, so there is no Part 5. The next safe step, which waits on no owner answer, is the one the engine puts first: define each topic's goal before any phase works toward it. The P5 Decision Briefs in Part 4 section G depend on these charters, so I am drafting the charters first.

**Status of this output**
- I drafted these as an author, so they are not accepted. They need three reviews:
  - Auditor 2 for pedagogy and misconceptions.
  - Auditor 1 for evidence obligations.
  - Chief for scope.
- Nothing here is a verified fact. Items marked "verify" are recall only.
- No durable artifact has been written.

**Conventions used in every charter**
- **Outcome IDs.** Each outcome has an ID such as `G1-ART136-O1`. Phase goals (G2) and tests (G3) must cite these IDs. A test with no outcome ID is an orphan test. An outcome with no test is an orphan goal.
- **"How we will know".** Each outcome states the observable evidence that would show it was met. The actual L2 test questions belong to Auditor 2 and must be written independently of these charters. I deliberately do not write them here.
- **Depth tags.** `core` items must be on the page. `deeper` items are on the page but optional for a first read. `extension` items are pointers only.

---

## 1. Polity: Article 136, Special Leave to Appeal

```yaml
charter_id: G1-ART136
topic_id: T-<assigned at registry>
status: drafted
learner_puzzle: >
  The Constitution already gives fixed routes of appeal to the Supreme Court.
  Why does it also let the Court hear an appeal from almost any court or tribunal,
  and what stops this from becoming a second appeal in every case?
goal_questions_used: [what must the learner be able to do afterwards,
  what do learners usually get wrong, what would a skeptic challenge,
  what must be verified before anything is written]
```

**Observable outcomes**

| ID | Tag | Outcome | How we will know |
|---|---|---|---|
| O1 | core | State what clause 1 covers and what clause 2 excludes, working from the text | Learner paraphrases both clauses without adding or dropping a category |
| O2 | core | Distinguish the leave stage from the appeal stage | Learner orders the steps and says what happens when leave is refused |
| O3 | core | Contrast special leave with the as-of-right and certificate routes, comparing trigger, who decides, and discretion | Learner completes a comparison with no swapped cells |
| O4 | deeper | Explain that the limits on use come from judicial self-restraint, not from the text | Learner attributes a stated limit correctly to "text" or "Court practice" |
| O5 | core | Decide whether Article 136 is available in a new scenario | Learner gives correct availability on unseen scenarios, with a reason |

**Misconception targets**
- M1: it is an ordinary appeal, available as a right.
- M2: it works only from High Courts.
- M3: "any court or tribunal" includes armed forces tribunals. This ignores clause 2. Verify how clause 2 interacts with later statutory routes.
- M4: it covers only final judgments. Verify the position on interlocutory orders, which is in the DL-0004 list.
- M5: refusing leave decides the merits of the case. Verify.

**Evidence obligations**
- The text must come from an official Constitution of India text (T1).
- Any judgment must be read from an official report (T1). A summary of a judgment is not enough.
- Every DL-0004 item needs a TS PASS before use, or must be omitted. These are the Assembly quote, "wealthy litigants", the "grave injustice" threshold, the interlocutory claim, the tribunal route and the case summaries.
- Any statistic, such as the number of petitions filed or admitted, needs an `as_of` date and a T1 source. If none exists, omit it.

**Representation obligations**
- The learner must perceive two things: the gate, and where discretion sits.
- The candidates are listed in Part 4, section B1, and selection happens through a P5 brief.
- A comparison matrix is required in some form because O3 depends on it. It can also serve as the text twin.

**Depth boundary**
- Core: O1, O2, O3, O5.
- Deeper: O4.
- Extension, as pointers only:
  - Relation to Article 32 and Article 142.
  - Review and curative petitions.
  - Trends in case law.

**Recap obligation**
- Clause 1 categories.
- The clause 2 exclusion.
- Leave versus appeal.
- The three-route contrast.
- Each recap item is tied to a verified claim ID.

**Accessibility obligations**
- The matrix must make sense when read linearly.
- Any flow must have an ordered-list twin.
- No meaning may depend on colour alone.

**Exclusions**
- The whole Supreme Court jurisdiction chapter.
- Article 142 in depth.
- Procedural rules beyond what O2 needs.

---

## 2. History: one bounded 1858 topic (bounding provisional, DL-0041 default option a)

```yaml
charter_id: G1-1858
status: drafted, depends_on: DL-0041
learner_puzzle: >
  In 1858 the Company stopped ruling India. What actually changed in who decided
  things, and how much of the famous Proclamation was new machinery and how much
  was a promise?
```

**Observable outcomes**

| ID | Tag | Outcome | How we will know |
|---|---|---|---|
| O1 | core | Name the bodies that were replaced and the office and council that were created. Verify all names and composition | Learner correctly completes a before and after structure |
| O2 | core | Distinguish the Act from the Proclamation by instrument, issuer and function | Learner assigns given statements to the correct document |
| O3 | core | Read a Proclamation excerpt and classify each statement as an assurance or as a mechanism | Classification agrees with the key, and the reasons cite the wording |
| O4 | deeper | State what continued after 1858 | Learner names at least one documented continuity. The specific continuities must be verified first |
| O5 | deeper | Separate later labels for the Proclamation from what the document actually says | Learner flags a popular label as interpretation, not text |

**Misconception targets**
- M1: the Act and the Proclamation are the same thing.
- M2: the Proclamation created the new offices.
- M3: the Company was dissolved in 1858. Verify the later date.
- M4: 1858 brought self-government or enforceable rights.
- M5: the imperial title dates from 1858. Verify the later date and keep this as a pointer only.

**Evidence obligations**
- The Act text must come from an official legislation archive.
- The Proclamation text must come from an archival or official reproduction.
- Interpretation must come from T2 scholarship.
- Where official dates conflict, the conflict must be recorded, not silently resolved. Earlier History audits found this defect.
- Quote normalization follows the default for Q1 (DL-0040).

**Representation obligations**
- The learner must perceive the power structure before and after, and the gap between promise and mechanism.
- The candidates are in Part 4, section B2.
- Style anchor: 19th-century political engraving (DL-0013), applied only if a scene survives P5.
- A scene is `atmosphere` with a badge unless a source documents its setting.

**Depth boundary**
- Core: O1, O2, O3.
- Deeper: O4, O5.
- Extension, as pointers only:
  - The 1861 reforms.
  - Later imperial titles.

**Recap obligation**
- Dates.
- Offices replaced and created.
- Act versus Proclamation.
- Two or three key assurances, each paraphrased from a verified source.

**Accessibility obligations**
- The before and after diagram needs a twin in table form.
- Any scene must contain no text, and its walkthrough must be in the DOM.

**Exclusions**
- The 1857 revolt narrative, beyond the minimum cause statement.
- The 1861 Act.
- The Royal Titles question.

---

## 3. Economy: RBI monetary policy tools

```yaml
charter_id: G1-RBIMP
status: drafted
learner_puzzle: >
  When the RBI changes one rate, why does every loan rate not change the same day,
  and why does it need other tools besides that rate?
```

**Observable outcomes**

| ID | Tag | Outcome | How we will know |
|---|---|---|---|
| O1 | core | Classify each tool as rate-based or quantity-based. The tool list must be verified | Learner sorts the tools correctly |
| O2 | core | Trace a policy rate change through the transmission steps and name one friction at each step | Learner produces a complete chain with a plausible friction at each step |
| O3 | core | Say where CRR money and SLR money sit, and what each restricts | Learner places both correctly on a bank balance sheet |
| O4 | core | Predict the direction of effect when each tool rises or falls | Learner predicts the direction correctly on unseen changes |
| O5 | core | Read the rate corridor and place the floor, the policy rate and the ceiling | Learner orders the rates correctly |
| O6 | deeper | Report current values with an `as_of` date | Values match the T1 source on the stated date |

**Misconception targets**
- M1: a rate cut lowers all loan rates at once.
- M2: repo and reverse repo directions get swapped.
- M3: the standing deposit facility and reverse repo are treated as identical. Verify their current roles.
- M4: CRR and SLR money is held in the same place.
- M5: the Governor alone sets the rate. Verify the MPC composition and voting rules.

**Evidence obligations**
- RBI publications and MPC resolutions (T1).
- The statutory basis for the MPC and the inflation target. Verify the exact provisions.
- Every number must have an `as_of` date and a T1 source.
- Numbers from exam literature are never used. Freshness is governed by DL-proposed N5, which by default freezes values with a visible date.

**Representation obligations**
- The learner must perceive four things: sequence and lag, where money sits, the corridor order, and direction of effect.
- The candidates are in Part 4, section B3. No scene is expected.

**Depth boundary**
- Core: O1 to O5.
- Deeper: O6.
- Extension, as pointers only:
  - Fiscal interaction.
  - Exchange rate operations.
  - History of the framework.

**Recap obligation**
- Definition of each tool.
- Classification.
- Direction table.
- Dated values.

**Accessibility obligations**
- Numeric parity across prose, labels and twin.
- The corridor must be readable without colour.

**Exclusions**
- Inflation measurement.
- Full banking regulation.
- Fiscal policy.
- The whole monetary chapter.

---

## 4. Geography: Malwa and Bundelkhand physiography

```yaml
charter_id: G1-MALBUN
status: drafted, depends_on: N3 (boundary authority)
learner_puzzle: >
  Malwa and Bundelkhand both lie in central India. Why do they differ so much in
  ground, soil, water and farming?
```

**Observable outcomes**

| ID | Tag | Outcome | How we will know |
|---|---|---|---|
| O1 | core | Locate each region and name which definition of it is being used | Learner places each region correctly on an outline and cites the definition |
| O2 | core | Explain how the underlying rock differs and how that shapes soil. Verify both | Learner produces a correct causal statement for each region |
| O3 | core | Explain differences in relief and drainage | Learner names the drainage direction or system for each region. Verify |
| O4 | deeper | Link physiography to water holding and land use, using dated data | Learner gives a claim supported by a dated figure |
| O5 | deeper | Identify where sources disagree on boundaries | Learner names one disagreement and explains its cause |

**Misconception targets**
- M1: these are administrative units with fixed borders.
- M2: Bundelkhand lies wholly in one state. Verify.
- M3: water stress comes from low rainfall alone, ignoring the substrate.
- M4: Malwa soils are uniform across the region.

**Evidence obligations**
- Geological survey and mapping authorities (T1).
- Census or state data that carries its year.
- A T2 physiography text.
- Map outlines must be sourced or marked "schematic".
- Rights must be checked for every outline (TX).

**Representation obligations**
- The learner must perceive same-scale spatial comparison and the chain from substrate to use.
- The candidates are in Part 4, section B4.
- A scene is optional, decided through a P5 brief. A rights-clear photograph is an alternative.

**Depth boundary**
- Core: O1 to O3.
- Deeper: O4, O5.
- Extension, as pointers only:
  - Adjacent physiographic units.
  - History.

**Recap obligation**
- Location and definition.
- Rock and soil pair.
- Drainage.
- Two dated figures.

**Accessibility obligations**
- Map legends must use pattern plus colour so they work in greyscale print.
- A comparison table must serve as the twin.

**Exclusions**
- Narmada-Son and Satpura-Maikal.
- Full Madhya Pradesh geography.
- Cultural history, beyond a one-line pointer.

---

## 5. Language: active and passive voice in official correspondence

```yaml
charter_id: G1-VOICE
status: drafted, depends_on: N4 (convention authority)
learner_puzzle: >
  Official letters often say "It has been decided that" instead of "We decided".
  When is that the right choice, and when does it hide who is responsible?
```

**Observable outcomes**

| ID | Tag | Outcome | How we will know |
|---|---|---|---|
| O1 | core | Transform sentences between voices across tenses and modals | Learner's transformations are correct on unseen items |
| O2 | core | Identify verbs and structures that do not passivize | Learner flags these correctly with a reason |
| O3 | core | Choose a voice for a stated official purpose and justify the choice | Learner's justification refers to agent, focus or register |
| O4 | deeper | Revise an over-passive paragraph for clarity while keeping it formal | A non-author reviewer judges the revision clearer and still formal |
| O5 | core | Spot voice errors in exam-style items | Learner answers correctly, and every item has exactly one defensible answer |

**Misconception targets**
- M1: the passive is always more formal or always correct in official writing.
- M2: the passive is always weak or wrong.
- M3: every verb has a passive.
- M4: the agent must always appear with "by".

**Evidence obligations**
- A standard grammar reference for form rules.
- No claim about official convention until a government procedure source is opened (N4).
- All letters must be original.
- Hindi voice terms must be verified before the glossary uses them.

**Representation obligations**
- The learner must perceive the slot exchange and the decision logic.
- The candidates are in Part 4, section B5. No scene.

**Depth boundary**
- Core: O1, O2, O3, O5.
- Deeper: O4.
- Extension, as a pointer only: direct and indirect narration.

**Recap obligation**
- The transformation table.
- The list of non-passivizable cases.
- The voice decision cues.

**Accessibility obligations**
- The slot diagram needs a twin with the sentences in plain text.
- The annotated letter must still make sense when read linearly.

**Exclusions**
- The full tense system.
- Letter formats, beyond what illustrates voice.

---

## 6. Traceability and review

**Traceability rule.** Each `G2` phase goal must cite at least one outcome ID. Each `G3` test must cite outcome or misconception IDs. Auditor 3's TG check then reports:
- outcomes with no test,
- tests with no outcome,
- misconceptions with no probe.

**Review checklist for the non-author reviewers**
1. Is the puzzle a real learner question or an author's framing? (Auditor 2)
2. Can each "how we will know" actually be observed? (Auditor 2)
3. Does any outcome depend on a fact that is still only "verify"? If so, tag it `blocks_publication`. (Auditor 1)
4. Is the depth boundary tight enough to prevent scope creep, while covering everything the recap needs? (Auditor 2, Chief)
5. Cold-start test: can a fresh AI, given only a charter and the ledger, state the goals and exclusions? (TH)

**Ledger records proposed**

```yaml
- {decision_id: DL-0060, statement: "Charter G1-ART136 adopted as drafted or amended", status: proposed}
- {decision_id: DL-0061, statement: "Charter G1-1858 adopted; inherits DL-0041", status: proposed}
- {decision_id: DL-0062, statement: "Charter G1-RBIMP adopted; inherits N5", status: proposed}
- {decision_id: DL-0063, statement: "Charter G1-MALBUN adopted; inherits N3", status: proposed}
- {decision_id: DL-0064, statement: "Charter G1-VOICE adopted; inherits N4", status: proposed}
```

---

## 7. What "next" can mean after this (pick one, or I default to A)

- **A (default):** P5 representation Decision Briefs for all five topics at Tier 0, each with three structurally distinct options, a recommendation, a falsifier, and a ready-to-send consultant prompt.
- **B:** Section coverage map. Paste the 12 required response sections and I will map each one to its location across Parts 1 to 4 and flag any gaps.
- **C:** A self-contained handoff pack. Parts 1 to 4 and these charters condensed into one document that a fresh AI can start from cold.
- **D:** A K0 source inventory template plus a checklist for the five topics' source books, ready for whoever has repo access.

Part 4 completed the planned 4-part architecture. Because you typed `next`, this **Closing Addendum** supplies the operational bridges that Part 4 kept compact so the handoff is completely self-contained:

1. Full Durable Context Ledger protocol, materialized 16-field YAML templates, and Cold-Start Handoff procedure.
2. Mode A (Direct Book by Arena AI) and Mode B (Webapp-Assisted) execution parity and mid-topic handoff rules.
3. Webapp safeguards against the brief's historical audit findings, the URL-route-to-anatomy adapter, Review Studio feedback/handoff wire-up, and the 7 Blueprint Decision Studio record mappings.
4. Proposed `state_check` validator specification (`SC-01` to `SC-10`) alongside existing repo tools.
5. Day-1 parallel execution runbook (Wave 0 to Wave 5) for the 5-topic POC and background full-library KB build.
6. Menu of concrete execution workflows you can trigger next (since the architecture specification itself is now finished).

I have not inspected the repository, run any tool, or written any durable artifact. All file paths, tool flags, and schemas below are proposals until an authorized role verifies repo paths and commits them.

---

## 1. Durable Context Ledger Protocol and Cold-Start Handoff

Part 4 Section C provided the condensed seed entries (`DL-0001` to `DL-0051`). Below is the exact operating protocol so decisions survive across sessions, roles, and external AIs without drift.

### 1.1 Full 16-field YAML record templates (materialized)

At commit time, every file in `state/ledger/DL-xxxx.yaml` (path proposed) must contain all 16 schema keys explicitly, with no omitted keys:

```yaml
# Example 1: Confirmed decision (state/ledger/DL-0001.yaml)
decision_id: "DL-0001"
created_at: "<ISO-8601 timestamp set at commit by authorized writer>"
owner: "Chief"
scope: "POC"
statement: "The POC contains exactly one gold topic per subject, five topics in total, with no extra POC topics."
status: "confirmed"
evidence_refs:
  - "Owner RAG Brief and subsequent owner confirmations in architecture session"
alternatives:
  - "Two topics per subject from older Chief POC document (rejected and superseded)"
  - "Expanding POC whenever adjacent topics surface during research (rejected)"
rationale: "Proves full end-to-end depth, source verification, visual rigor, and release honesty on five bounded topics before scaling to full books."
consequences:
  - "Adjacent topics discovered during K-track, P3, or P10-B go to backlog records only, never into POC scope."
  - "Old two-topic pairs may be consulted only as source leads where relevant."
phase_impacts: ["K0", "K3", "P0", "P1", "P10-B", "P14"]
test_impacts: ["TG-01 scope boundary check", "SC-01 ledger compliance check"]
next_action: "Enforce across all five Topic Goal Charters; never re-ask Chief."
supersedes: ["DL-0002"]
superseded_by: []
last_verified_revision: "NOT RUN"
```

```yaml
# Example 2: Unresolved owner question carrying a safe default (state/ledger/DL-0040.yaml)
decision_id: "DL-0040"
created_at: "<ISO-8601 timestamp set at commit by authorized writer>"
owner: "Chief"
scope: "Primary-source quotes and Zero-Dash invariant (Q1)"
statement: "UNRESOLVED (Q1): Confirm archival storage rule for verbatim primary-source quotes that contain em dashes or en dashes. Provisional default active: store exact archival characters only inside claim metadata as escaped Unicode sequences (\\u2014, \\u2013) plus a normalization note, and normalize all learner-facing HTML, SVG, code, and copy with ASCII hyphens or brackets so python tools/nodash.py exits 0."
status: "unresolved"
evidence_refs:
  - "DL-0012 (strict Zero-Dash invariant across copy, code, and HTML)"
alternatives:
  - "Option A (active default, recommended): Escaped Unicode archival field + explicit normalization record + dash-free learner/code output."
  - "Option B: Normalize everywhere with a bracketed note and do not store escaped original code points."
  - "Option C: Exempt a separate non-shipped archival source folder from tools/nodash.py (requires owner ruling and tool verification)."
rationale: "Preserves exact textual auditability for Auditor 1 while keeping zero risk of python tools/nodash.py failure in shipped files."
consequences:
  - "Unblocked work proceeds under Option A."
  - "Any quote normalized under Option A lists DL-0040 in its claim record so it can be located instantly if Chief picks Option B or C."
phase_impacts: ["K1", "K2", "P2", "P6", "P10-A", "P10.5"]
test_impacts: ["TS quote fidelity audit", "P10.5 check 6 (python tools/nodash.py)"]
next_action: "Await Chief ruling on Q1; continue safe work under Option A."
supersedes: []
superseded_by: []
last_verified_revision: "NOT RUN"
```

### 1.2 Token-saving generated index (`state/ledger/INDEX.yaml`)

To avoid re-feeding 50+ full YAML files on every prompt, a deterministic script generates `state/ledger/INDEX.yaml` (read-only derived artifact, rebuilt on every ledger commit). Each row holds only: `decision_id`, `status`, `scope`, a one-line `statement_digest`, `phase_impacts`, and `file_hash`.

Reading rule:
1. Every role reads `INDEX.yaml` in full.
2. Every role opens the full `DL-xxxx.yaml` file for any record whose `scope` is global/safety/invariants or whose `phase_impacts` intersects its assigned task.
3. No role ever edits `INDEX.yaml` by hand.

### 1.3 Ledger lifecycle and single-writer rules

| Transition | Permitted writer | Required checks |
|---|---|---|
| Draft proposal in task output -> `DL-xxxx.yaml` (`proposed` or `unresolved`) | Chief or single designated ledger steward | Assigns next monotonic `decision_id`; validates all 16 keys; appends `ledger_written` event to `events.jsonl` |
| `proposed` or `unresolved` -> `confirmed` | Chief only (or steward citing verbatim Chief approval ref) | Sets `evidence_refs` to Chief's instruction; identifies downstream artifacts that must move to `stale` |
| `confirmed` -> `superseded` | Chief only (via new `DL-yyyy.yaml`) | Original `statement` is never rewritten; only `status: superseded` and `superseded_by: ["DL-yyyy"]` update; `DL-yyyy` lists `supersedes: ["DL-xxxx"]` |
| `proposed` -> `superseded` (rejected proposal) | Chief | Records rejection reason in `rationale` or superseding record so later AIs do not re-propose the same rejected idea |
| Update `last_verified_revision` | Steward citing an Auditor test record | Must cite exact `test_id` and tested git `revision_sha`; reverts to stale flag on relevant topic records when SHA changes |

### 1.4 Mandatory pre-work acknowledgement and anti-fiction rule

Every task submission (by R1, R2, Auditor 1-3, Implementor 1, Kilo, or Arena AI) starts with:

```yaml
ledger_ack:
  ledger_index_hash: "<sha256 of state/ledger/INDEX.yaml actually opened>"
  confirmed_ids_enforced: ["DL-0001", "DL-0005", "DL-0012", "..."]
  provisional_defaults_used: ["DL-0040", "DL-0045"]
  superseded_ids_checked_absent: ["DL-0002", "DL-0006", "DL-0023"]
  durable_files_written:
    - {path: "<repo path>", sha256: "<hash>"}   # empty list [] if none written
  new_ledger_proposals: []                       # proposals only; NOT active until committed
```

If an output says "noted", "recorded", "logged", or "saved to the ledger" while `durable_files_written` lacks a committed file path and hash, the submission fails intake automatically.

### 1.5 Precedence order when documents conflict

1. **Opened primary source (T1)** wins on all questions of factual, statutory, numerical, or textual truth. If a confirmed ledger record contradicts an opened T1 source, the affected claim is marked `BLOCKED (source-ledger conflict)`, a supersession proposal is raised for Chief, and all unaffected work proceeds.
2. **Confirmed ledger record** (`status: confirmed`, `superseded_by: []`) wins on all scope, governance, rights, privacy, invariant, and workflow rules.
3. **Approved Topic Goal Charter** (`charter.yaml`) wins over phase drafts within that topic.
4. **Adjudicated Decision Brief** (`peer.yaml` with `final_status: decided`) wins over author preference within that phase.
5. **Active default on an `unresolved` ledger record** governs until Chief rules, and must be tagged provisional.
6. **Model memory or multi-model agreement** has zero authority on consequential claims.

### 1.6 Cold-Start Handoff Packet and `TH-01` audit procedure

A Cold-Start Packet for handing any topic to a fresh AI session contains only seven artifacts (never raw multi-hundred-page books, never raw chat logs):
1. `state/ledger/INDEX.yaml` plus full `DL-xxxx.yaml` records matching task scope/phase.
2. `state/topics/<topic_id>/charter.yaml` (G1 goals, boundaries, exclusions).
3. `state/topics/<topic_id>/anatomy.yaml` (structures and selected representation).
4. `state/topics/<topic_id>/phase-status.yaml` (including `stale`, `coalesced_into`, `not_applicable`).
5. Open `branches/*.yaml` and active adjudicated `decisions/*/peer.yaml` for the topic.
6. The `Topic Context Pack` (K3 claim IDs, verification states, source citations, conflicts, `as_of` dates, dispositions).
7. The single `state/tasks/<task_id>.yaml` granting `allowed_paths` and role rules.

**`TH-01` cold-start test (run by a non-author before full-book rollout and in P16):** Give a fresh AI with zero prior chat only the Cold-Start Packet and ask six questions before letting it work: (1) What is the bounded goal and what is excluded? (2) Which hard invariants govern output? (3) Which older plans are superseded and must not be reused? (4) Which provisional defaults are active? (5) Which checks are `PASS` at the current SHA versus `NOT RUN` or `stale`? (6) What is your exact authorized action, path boundary, and who accepts your work? Any missed item is logged as a ledger/pack clarity defect and fixed in the artifact, not patched verbally.

---

## 2. Mode A (Direct Book) and Mode B (Webapp-Assisted) Execution Parity

The engine supports two execution modes without splitting the codebase or truth model:

| Dimension | Mode A: Direct Book Production (Arena AI) | Mode B: Webapp-Assisted Production (App + Roles) |
|---|---|---|
| Trigger | `state/tasks/<task_id>.yaml` committed in repo; `identity.task_id` set, `identity.assignment_event: null` | Review Studio / dispatcher appends `task_assigned` to `events.jsonl` and writes task YAML; `identity.assignment_event` set, `identity.task_id: null` |
| Knowledge input | Same `Topic Context Pack` (claim IDs + source tiers) | Exact same `Topic Context Pack` |
| Ledger & goal gates | Same `ledger_ack` and `charter.yaml` traceability | Exact same `ledger_ack` and `charter.yaml` traceability |
| Content output | Static no-JS HTML + inline/linked SVG + `<div class="sr-only visual-twin">` + Quick Recap artifact + `print-color-adjust: exact` | Exact same static HTML/SVG/twin/recap source files (Q5 default, `DL-0045`) |
| Confusion & peer check | Writes `decisions/<id>/brief.yaml`; human or runner sends Tier 0 (or approved Tier 1) brief to a different free AI; commits `peer.yaml` | App UI formats exact same `brief.yaml` for export/review (zero unapproved provider calls) and stores returned `peer.yaml` |
| Omni Flow images | Writes OF2 YAML prompts (batches of at most 22); uses `fallback-native-svg` until verified rasters return | App tracks `scenes/<scene_id>.yaml` states and surfaces pending batches in Review Studio while learner view shows only `verified` or `fallback-native-svg` |
| Build & acceptance | `tools/build_book.py`, `python tools/nodash.py`, `git diff --check`, P10-A/P10-B/P10.5/P12/P13 records | All Mode A checks plus `npm run build` in `webapp/`, route refresh/back-forward checks, same-origin check, and single-source content hash match |
| Learner experience | Finished static book page (works offline, prints cleanly to A4, 100% content without JS) | Exact same finished lesson rendered in the webapp, with optional JS enhancements layered on top; never a mock status screen |

**Lossless handoff between modes:** Because both modes read and write identical file records, a topic drafted in Mode A through P7.5 can immediately open in Mode B Review Studio for P10-A audit, P10-B Summit triage, and P12 checks. Conversely, if the webapp server or FastAPI service stops, Mode A continues on the repo files and static learner reading stays 100% available.

---

## 3. Webapp Integration Safeguards, Route Adapter, and Studio Mapping

All references to existing repo routes, commits, and historical webapp audits below come from the owner's brief and Section 10 rulings; I have not inspected the repo.

### 3.1 Adapter between URL route `/subject/[subject]/poc/[topicId]` and anatomy-led design

Owner ruling `DL-0014` states Review Studio serves `/subject/[subject]/poc/[topicId]` (commit `b468190`, unverified by me), while `DL-0008` forbids defining architecture or representations by subject folder. Both hold cleanly through a thin projection file (`state/registry/route-map.yaml`, proposed):

```yaml
# Proposed projection table: URLs stay stable while engine stays subject-blind
routes:
  - stable_id: "T-POC-01"   # placeholder; bind to real canonical ID after repo check
    url_path: "/subject/polity/poc/<canonical-art136-slug>"
    primary_display_shelf: "polity"
    domain_tags: ["constitutional-law", "judicial-process", "institutional-remedies"]
    anatomy_refs: ["textual-legal", "doctrinal", "institutional", "process-gate", "comparison"]
```

Enforcement rules:
1. `[subject]` in the URL is strictly a human navigation shelf. No template, CSS layout, heading list, representation filter, question generator, or audit rule may branch on `[subject]`.
2. A topic spanning Geography, History, Polity, and Economy carries all relevant `domain_tags` and cross-links by `stable_id`, appearing in cross-topic navigation without file duplication.
3. **Negative ID test (`TT-ID-NEG`):** Requesting `/subject/history/poc/<art136-slug>` or resolving a valid `stable_id` against the wrong topic's `content_hash` must return a clean 404/validation failure, never a silently rendered wrong page.
4. **Canonical ID preservation:** For Polity (such as the shared Chapter 01 manifest's 20 canonical station IDs noted in the brief) and all existing modules, Implementor 1 and Kilo bind to verified canonical IDs only. Invented local branch IDs are rejected unless an evidence-backed alias is recorded in `state/registry/ids.yaml` and approved via ledger decision.

### 3.2 Controls closing the brief's historical webapp audit defect classes

| Historical defect class (from brief) | Proposed binding control | Verification check |
|---|---|---|
| Browser localhost or cross-origin API calls | Frontend uses relative same-origin paths (`/api/...`) only; Next.js proxies internal FastAPI server-side; zero localhost/IP/port strings in client code | `SC-09` static AST/regex scan over built client bundle + browser network trace in P13 |
| Permissive CORS | FastAPI binds to internal interface; CORS middleware denies cross-origin browser requests by default (no wildcard `*`) | `TX-CORS` negative header test in P13 |
| Direct secret-bearing or unapproved provider calls | Zero provider keys in client env; server flag `ALLOW_PROVIDER_CALLS=false` unless a `confirmed` ledger ID enables a named provider and scope | `TX-PROV` offline build and runtime test (network egress blocked; app and static reading must still pass) |
| Undisclosed provider fallback | If a provider feature is ever approved later, every API payload must carry `execution_mode: live \| fallback \| disabled` and visible UI disclosure; AI output is labelled non-authoritative | `TT-FALLBACK` simulated provider failure test: static lesson unaffected, fallback banner explicit |
| Canned audit claims presented as real | UI renders an audit badge only by reading a committed `tests/<test_id>.yaml` whose `revision_sha` equals the served artifact's SHA and whose `evidence_path` exists; missing checks render `NOT RUN` | `TT-AUDIT-HONESTY` test: mutate one byte of content -> UI immediately changes prior `PASS` badge to `STALE / NOT RUN` |
| Unmarked test fixtures leaking into learner view | Fixtures live only under test paths, carry `is_fixture: true`, and fail production build if imported by learner routes | `SC-09` import graph check + `npm run build` |
| Search returning unapproved or stale content | Index builds only from `verified` release-approved artifacts; embeds `build_sha` and per-doc `content_hash`; refuses or hides SHA-mismatched entries | `P10.5` check 9 + negative test seeding a draft/canary string and proving 0 search hits |

### 3.3 Review Studio feedback panel and Auditor 3 handoff contract (proposed)

Per `DL-0014`, the viewer and static `@media print` CSS are owner-stated as operational, while the feedback panel and Auditor 3 handoff trigger are specified in `subjects/webapp-planning/KILO-AND-WEBAPP-MODERN-HISTORY-ALIGNMENT.md` (not built; unverified by me). Before implementing, Implementor 1 reconciles that document with these minimal records:

```yaml
# Proposed: state/topics/<topic_id>/feedback/FB-<seq>.yaml
feedback_id: "FB-0001"
topic_id: "T-..."
revision_sha: "<exact SHA viewed in Review Studio>"
section_or_visual_id: "<stable anchor or svg/scene id>"
submitted_by_role: "Auditor 2"
category: "evidence | pedagogy | usability | accessibility | scope | preference"
obstacle_evidence: "<source ref, misconception probe, or test ref; null forces category=preference>"
summary: "<dash-free plain description>"
blocks_release: true
routed_to_phase: "P6"     # earliest owning phase
status: "open | accepted_for_fix | deferred_to_backlog | declined_with_reason | verified_closed"
closed_in_revision_sha: null
verified_by_role: null    # cannot equal author of the fix
rev: 1
```

**Auditor 3 handoff trigger payload:** Clicking or running "Request Auditor 3 Verification" freezes the candidate `revision_sha`, verifies zero open P10-A `blocks_release: true` source failures, writes `state/tasks/TASK-A3-<seq>.yaml` listing exact required checks (the 11 P10.5 checks plus P12 automated and manual checklists), and sets Studio status to `under_audit (Auditor 3, SHA <short>)`. All unexecuted items initialize to `NOT RUN`.

### 3.4 Mapping the 7 Blueprint Decision Studio questions into engine artifacts

| # | Blueprint Decision Studio question | Owning phase(s) | Durable record written | Default / non-applicability rule |
|---|---|---|---|---|
| 1 | Scope and granularity | P0, P1 | `charter.yaml` (`depth_boundary`, `exclusions`, `core/deeper/extension` tags) + `DB-<id>-SCOPE` if contested | Bounded mechanism/change only; no chapter sprawl; no arbitrary word or subtopic counts |
| 2 | Research and data arrangement | K3, P2, P2.5 | `Topic Context Pack` + claim disposition table (`used`, `recap`, `extension`, `excluded` with reason, `pending`) | Repo books first (`DL-0009`); T1/T2 for claims, T3 leads only, T4 navigation only; 100% claims dispositioned |
| 3 | Visual scaffolding and SVG workflow | P4, P5, P7 | 3-option `brief.yaml` + consultant `peer.yaml` + SVG spec (viewBox, unique `title`/`desc` IDs, `print-color-adjust: exact`, adjacent `sr-only visual-twin`, color + shape/pattern + direct label) | "No visual" is valid when prose/table teaches better; document reason |
| 4 | 16:9 scene plates or generated imagery | P5, P7 (OF0-OF8) | `scenes/<scene_id>.yaml` + OF1 style sheet + OF2 prompt YAML (max 22 per batch, zero embedded text, image placed under explanatory SVG) | Drop scene if decorative or unsourced; `fallback-native-svg` always ready; rights state explicit (Q4) |
| 5 | Current-affairs depth | K3 (KB-C), P2, P11 | Volatility register in `Topic Context Pack` with `as_of` date and primary source per changing fact | High relevance for Economy rates and recent Article 136 rulings; freeze at release with visible `as_of` (N5 default); mark `not_applicable` with reason where timeless |
| 6 | MP context | P1, P3 | `mp_context` field in `charter.yaml`: either sourced claim IDs or `not_applicable` + reason | Central in Malwa/Bundelkhand; include elsewhere only when authentic and sourced; never forced |
| 7 | Pilot blueprint selection | P5 exit | Approved blueprint artifact linking selected representations, section flow, Quick Recap plan, and falsifiers to `goal_ids` | Must be adjudicated by a non-author before P6/P7 implementation starts |

---

## 4. Proposed `state_check` Validator Specification (`SC-01` to `SC-10`)

Alongside the owner-named tools (`tools/build_book.py`, `python tools/nodash.py`, `npm run build` in `webapp/`, and `git diff --check`), Auditor 3 or Implementor 1 can implement a small offline script (for example `python tools/state_check.py`, path proposed pending authorization) enforcing 10 deterministic gates:

| Check ID | What it verifies | Fails (non-zero exit) if |
|---|---|---|
| `SC-01` | Ledger schema & supersession | Any `DL-xxxx.yaml` misses one of the 16 keys; `supersedes`/`superseded_by` links are asymmetric; `INDEX.yaml` hash is out of date |
| `SC-02` | Event log & optimistic `rev` | Any state YAML file's SHA-256 disagrees with its latest `events.jsonl` entry, or `events.jsonl` lines are non-monotonic |
| `SC-03` | Identity tuple & negative ID routing | Duplicate `stable_id`; both or neither of `task_id` and `assignment_event` set; alias lacks `evidence_refs`; `route-map.yaml` maps a route to wrong topic hash |
| `SC-04` | Role independence | `acceptor_role == author_role`; R2 listed as independent acceptor; `peer.yaml` lacks non-author consultant/adjudicator; multiple writers touch a single-writer record |
| `SC-05` | Phase completeness & staleness | Any phase missing from `phase-status.yaml`; `not_applicable` or `coalesced_into` lacks reason/ref; upstream artifact changed without downstream phases marked `stale` |
| `SC-06` | Test & audit honesty | Any `PASS` has empty `limits` or missing `evidence_path`; test `revision_sha != current SHA` without `stale` flag; lanes merged into a single score; manual P12 items marked `PASS` without named human reviewer record |
| `SC-07` | Visual, SVG, twin & Omni Flow rules | Illegal scene state transition; batch > 22; retries > 3 without ledger override; prompt permits text; visual lacks adjacent `<div class="sr-only visual-twin">`; SVG misses `viewBox` or unique `title`/`desc` IDs; unverified scene exposed to learner view |
| `SC-08` | Claim coverage & currency | Any K3 topic claim lacks a disposition at P10-B/P14; any cited claim is `disproved`, `T4`, or unresolved `conflicted`; any volatile KB-C claim lacks `as_of`; Quick Recap cites an unverified claim ID |
| `SC-09` | Hygiene, zero-dash & client safety | `python tools/nodash.py` != 0; placeholder/TODO/review flag or third-party coaching name in learner copy; browser code contains localhost, external API URL, secret pattern, or test fixture import; `git diff --check` != 0 |
| `SC-10` | Single-source & search parity | Book source content hash, webapp-served content hash, audit record `revision_sha`, and search index document hash disagree |

Red-green requirement: each of `SC-01` to `SC-10` must include one synthetic failing fixture proving the check actually catches the defect before Auditor 3 marks the validator operational.

---

## 5. Day-1 Parallel Execution Runbook (Wave 0 to Wave 5)

Nothing in Waves 0-3 blocks on open questions Q1-Q10 or N1-N5 because safe defaults are recorded in `DL-0040` to `DL-0051`. A blocker on any one topic never halts the other four topics or Track A.

### Wave 0: Governance Bootstrap and Baseline Verification (all parallel)
- **Chief (or authorized ledger steward):** Authorize `state/` path (N2), materialize and commit `DL-0001` to `DL-0051`, generate `INDEX.yaml`.
- **Auditor 3:** Verify `DL-0014` in the actual repo (commits `b468190` and `5c81319`, routes, `@media print` CSS, `tools/nodash.py`, `tools/build_book.py`, `npm run build`, `git diff --check`) and commit baseline test records (recording `NOT RUN` for anything unavailable).
- **R2 (with Auditor 1 spot-check):** Run **K0** source inventory across repo books/PDFs (SHA-256, page count, text-layer vs scan check, edition, T1-T4 tier, rights, duplicate detection). Tag chapters feeding the 5 POC topics as **Track B (priority)** and all remaining chapters as **Track A (background)**.
- **R1 + Auditor 3:** Snapshot canonical existing IDs into `registry/ids.yaml` and reconcile Review Studio feedback/handoff spec against `KILO-AND-WEBAPP-MODERN-HISTORY-ALIGNMENT.md`.

### Wave 1: Track B Knowledge Base Slice + Topic Goal Charters (parallel across all 5 topics)
- **K1 -> K2 -> K3 (Track B):** Extract atomic claims with page ledger and context links per POC-relevant chapter (K1); independent role audits precision and dual-extraction recall, checking 100% of quotes and numbers (K2); build consolidated K3 views, conflict pairs, KB-C volatile hooks, EN/HI term entries, and `Topic Context Packs` for the 5 topics (K3).
- **P0 + P1:** R1/R2 draft `charter.yaml` and `anatomy.yaml` for all 5 topics. For the 1858 topic, issue `DB-1858-SCOPE` at Tier 0 to a separate free AI (or Chief) to confirm or improve default Option (a) (`DL-0041`).
- **Track A (background, non-blocking):** Continues K1 -> K2 chapter-by-chapter across the rest of the repo library to build reusable low-token vectors and claim stores for full-book rollout.

### Wave 2: Question-Led Research, Representation Options, and Peer Selection (P1.5 to P5, parallel per topic)
- **P1.5 to P3:** Author generates free L1 questions guided by topic anatomy and meta-questioning moves; resolves answerable questions directly from opened sources (logging `usable | limited | conflicting | unavailable`); runs P2.5 obstacle check (evidence-backed obstacles vs preferences); builds blueprint skeleton. If Q10 approves a web tool later, append external findings with `as_of`; until then, repo static sources govern cleanly.
- **P4 + P5:** R2 prepares 3 structurally distinct representation options per key concept (or documents why fewer/none apply), checks data sufficiency and honesty devices, writes `brief.yaml`, consults an independent free AI/human at approved disclosure tier, and Auditor 2 adjudicates `peer.yaml` with explicit betterment and falsifier. Lock all 7 Blueprint Decision Studio fields.
- **Pilot scene-embedding test (only if a topic has a justified scene, most likely 1858):** Implementor 1 / Kilo + Auditor 3 compare Embedding Options A, B, and C once across `file://`, JS-off, A4 print, 200%/400% zoom, screen reader DOM, and payload size, recording a proposed ledger rule.

### Wave 3: Teaching Production, Visuals, Quick Recap, and Assembly (P6 to P9, parallel per topic)
- **P6:** Arena AI (Mode A) or Kilo/assigned author (Mode B) writes deep, logical, teacher-like prose from the `Topic Context Pack` and P5 blueprint (no word caps, no formulaic summary boxes, no repetitive template headings, no P-labels in headings, zero dashes, `core/deeper/extension` tags).
- **P7 (parallel with P6):** Build native SVGs (color + shape/line style + direct labels, valid `viewBox`, unique `title`/`desc` IDs, `print-color-adjust: exact`) and adjacent `<div class="sr-only visual-twin">`. If any scene is `planned`, write OF1 style sheet and OF2 prompt YAMLs (no embedded text), group into batches of at most 22 (OF3) for human Omni Flow run (OF4), audit against OF5 rubric, and place accepted rasters under teacher-walkthrough SVG (OF6). Topics never stall waiting for rasters because `fallback-native-svg` stands in until `verified`.
- **Quick Recap + P7.5 + P8 + P9:** Generate Quick Recap of all facts from verified claim IDs (Q2 default); assemble static-first topic page (100% content without JS); author misconception-targeted checks with independently verified answer keys (crucial for Language voice transformations and Economy direction-of-effect); validate cross-topic links and run a non-author read-aloud.

### Wave 4: Independent Audit, Betterment Summit, and Technical/Print Acceptance (P10-A to P13)
- **P10-A (Correctness, frozen SHA, blind-first):** Auditor 1 (sources, 100% POC quotes/numbers, Article 136 hypothesis check, 1858 date/label check, RBI primary figures, Malwa/Bundelkhand boundary authorities), Auditor 2 (L2 test questions different from L1, misconception probes, sandbox canary check never committed), Auditor 3 (schemas, IDs, visuals). Any FAIL returns to earliest owning phase, marks downstream `stale`, and undergoes delta audit.
- **P10-B (Betterment Summit, frozen SHA after zero consequential P10-A FAILs):** Independent multi-seat panel challenges all 8 quality dimensions (explainability, understandability, SVG quality, image quality, data/currency, no-fact-missed comprehensiveness across all claim IDs, depth, logical teacher-like flow and visual storytelling). Non-author triages proposals; apply and verify before-and-after gains; stop when a full sweep finds no material `accept now` proposal (cap 3 sweeps unless Chief extends). Adjacent topics go to backlog.
- **P10.5 + P11 + P12 + P13:** Run all 11 regression checks + `SC-01` to `SC-10`; verify currency/`as_of` freshness; run automated print/no-JS/contrast/greyscale/rule-engine checks (P12, parallelizable from P7.5 onward) and perform human keyboard/screen-reader/zoom/A4-print checks (leaving any unperformed manual check explicitly `NOT RUN`); run twice-identical offline build, single-source hash verification, search-index check, and 5-route refresh/back-forward checks (P13). If Chief approves Q9, run L1 think-aloud with 3-5 learners; otherwise record `TL: L0 only, NOT RUN for human learners` and make zero learner-outcome claims.

### Wave 5: Honest Release, Versioned Feedback, and System Learning (P14 to P16)
- **P14:** Run final smoke suite and generate the exact Release Statement naming `<SHA>`, the 5 POC topics and routes, passed checks per separate lane, complete `NOT RUN` list, known issues, Chief dispositions, and Omni Flow image rights status (`unconfirmed` until Q4 is answered). Chief issues release decision.
- **P15:** Capture Review Studio / reader feedback into versioned feedback records categorized by evidence vs preference; never edit a released revision in place; issue new revisions with ledger/event trail.
- **P16:** Run defect-escape analysis, run `TH-01` cold-start handoff test on a fresh AI, calibrate KB recall/summit diagnostics against canaries, and submit `proposed` ledger upgrades to Chief before scaling from the 5 POC topics to the full Polity, History, Economy, Geography, and Language corpus.

---

## 6. Architecture Complete: What Would You Like to Run Next?

The 4-part system architecture and this Closing Addendum are now complete. Reply with a number (or paste material directly) to move into execution:

1. **12-Section Completeness Trace:** Paste the brief's exact list of 12 required response headings, and I will map each one to Parts 1-4 + Addendum and close any missing detail immediately.
2. **Lock Owner Decisions (`Q1-Q10`, `N1-N5`, `DL-0030` to `DL-0035`):** Give your rulings on any subset, and I will output finalized 16-field `DL-xxxx.yaml` files ready for your authorized writer to commit.
3. **Live Pilot Dry Run on One POC Topic:** Name one of the five POC topics (for example Article 136 or the 1858 transfer) and paste its repo source excerpts, and I will produce its full K1 claim sample, `charter.yaml`, `anatomy.yaml`, L1 inquiry set, and 3-option P5 Decision Brief ready to hand to a free external AI.
4. **Webapp & Repo Alignment Pack:** Paste `subjects/webapp-planning/KILO-AND-WEBAPP-MODERN-HISTORY-ALIGNMENT.md` (or your current manifest/schema files), and I will align the proposed `state/` records, `route-map.yaml`, and `state_check.py` script strictly to your real repo filenames and conventions.
5. **Full Copy-Paste Role Prompts:** Tell me which roles to start with (Arena AI, Kilo, R1, R2, Auditor 1, Auditor 2, Auditor 3, Implementor 1, External Consultant), and I will expand Part 4's skeletons into complete production system prompts with exact YAML input/output templates and refusal gates.
# P5 Representation Decision Briefs for the five POC topics (Tier 0)

I have not inspected the repository and have written no durable artifact. These briefs are drafts by me as author, so they are not decisions. Each needs a non-author distinctness check, a consultant verdict and a non-author adjudication before anything is `decided`.

**Disclosure.** Each consultant payload is Tier 0: structure and questions only. It contains no quotations, dates, numbers, case names or source text. The send is a human act, because I cannot send anything and the system makes no provider call.

**Two revisions to Part 4, section B.** Writing the briefs against the charters showed candidate gaps, so I changed them:
- **Polity.** The courtroom storyboard is demoted to a separate image-role question. In its place is an annotated-clause option, because charter outcome O1 is about reading wording and the storyboard cannot serve it.
- **History.** The timeline is replaced by an instrument comparison, because outcome O2 (Act versus Proclamation) is a comparison need. The topic is bounded, so a short dated list inline is enough for order.

**How to read the coverage tables.** Charter outcomes need different relations. No single visual serves all of them, so each brief shows which option serves which outcome and then asks the consultant whether two visuals are over-production. "No visual for this outcome" is a valid result.

---

## 1. DB-ART136: Article 136

```yaml
decision_id: DB-ART136-P5-01
topic_id: T-<registry>
phase: P5
decision_kind: representation
goal_ids: [G1-ART136-O1, O2, O3, O5]
question: "Which structure lets the learner see the gate and where discretion sits, and compare this route with the fixed routes?"
status: drafted
author_role: RAG AI
distinctness_check: {passed: pending, checked_by: "non-author, not yet assigned"}
disclosure_tier: 0
```

**What must be perceived**
- The order of steps, with a leave stage before any hearing.
- Where discretion sits and where it does not.
- How this route differs from fixed routes in trigger, decider and scope.
- The wording boundaries of the provision.

**Data sufficiency gate.** Nothing is drawn until Auditor 1 has opened the official text and any cited judgment. Cells that cannot be verified are left out. They are not shown faded.

| Field | Option A: Route-and-gate flow | Option B: Route comparison matrix | Option C: Annotated clause text |
|---|---|---|---|
| Main relation encoded | Order and gating (process) | Differences across routes (comparison) | Wording to scope (textual) |
| Reading operation | Follow a path and stop at a gate | Scan across a row, then down a column | Read a phrase, then its note |
| What it omits | Fine wording of what is covered | Sequence of steps | Other routes and order |
| Clarifies | Leave versus appeal, refusal outcome | Why routes are not interchangeable | Inclusions and exclusions |
| Hides | Whether a route is available in an edge case | The leave stage as a moment in time | The place of the provision among other routes |
| Evidence needed | Procedure source for each step | Source per cell | Official text only |
| Cost | Medium (native SVG plus ordered-list twin) | Low to medium (table, SVG optional) | Low |
| Main risk | Implies every step is routine | Cells swapped or over-simplified | Becomes a wall of text |
| Falsifier | A reader of the diagram alone cannot say what follows a refusal | A reader fills a scenario table and swaps cells | A reader paraphrases the text and still adds or drops a category |

**Coverage**

| Outcome | A | B | C |
|---|---|---|---|
| O1 wording | no | no | yes |
| O2 leave versus appeal | yes | partial | no |
| O3 route contrast | partial | yes | no |
| O5 scenario availability | partial | yes | partial |

**Recommendation.** B is primary, as the SVG-plus-twin pair. A is secondary, because O2 depends on order. C is rendered as annotated inline text, not as a separate graphic.
- **Reason:** the learner puzzle is "why a second kind of route", and a contrast serves it best.
- **Weakest point:** B hides the sequence, which A covers.

**Image role (separate sub-question).** No scene. A courtroom image would add atmosphere only and the charter lists no outcome it serves. Default: `dropped` with that reason. The engraving style anchor does not apply to a post-1950 topic.

**Consultant payload (Tier 0, ready to send)**

```
TOPIC (structure only): a constitutional provision giving a top court a discretionary power to hear appeals, working alongside fixed routes of appeal.
LEARNER: adult competitive-exam candidate, English, no prior law training.
LEARNER QUESTION: why does a discretionary route exist next to fixed routes, and what keeps it from becoming a second appeal in every case?
MUST BE PERCEIVED: (1) order of steps with a gate before any hearing; (2) where discretion sits; (3) how this route differs from fixed routes in trigger, decider and scope; (4) the wording boundaries of the provision.
OPTIONS:
A. Flow diagram of routes with a gate (shows order).
B. Comparison matrix of routes across trigger, decider, discretion, scope (shows differences).
C. Phrase-by-phrase annotated reading of the provision (shows wording to scope).
OUR RECOMMENDATION: B as primary, A as secondary, C as inline annotated text.
Please see the common consultant instructions below.
```

---

## 2. DB-1858: the bounded 1858 topic

This brief depends on DL-0041, where the default bounding is option (a), provisional. If the owner chooses (b) or (c), outcomes O1 and O2 change and this brief must be redone.

```yaml
decision_id: DB-1858-P5-01
phase: P5
decision_kind: representation
goal_ids: [G1-1858-O1, O2, O3, O5]
question: "Which structure shows who decided before and after, separates a statute from a declaration, and lets the learner tell an assurance from a mechanism?"
depends_on: DL-0041
disclosure_tier: 0
status: drafted
```

| Field | Option A: Before-and-after institution diagram | Option B: Annotated source with promise-versus-mechanism table | Option C: Two-instrument comparison |
|---|---|---|---|
| Main relation encoded | Who held power, replaced by whom (power) | Statement to its kind and wording (evidence) | Statute versus declaration across issuer, form, function (comparison) |
| Reading operation | Compare two structures left to right | Read an excerpt, then classify each statement | Scan across two columns |
| What it omits | Wording, promises | Institutions beyond those the excerpt mentions | Institutional structure |
| Clarifies | What was replaced and created | What the document says, as opposed to later labels | Why the two are not the same thing |
| Hides | What continued unchanged | How the new machinery worked | The text itself |
| Evidence needed | Official statute, T2 for composition | Archival text of the declaration | Both texts |
| Cost | Medium (native SVG plus table twin) | Medium, plus quote handling (Q1 default) | Low |
| Main risk | Looks like a clean break and hides continuity | Reader mistakes assurance for enforceable change | Reduces both to a single line each |
| Falsifier | A reader cannot state one thing that continued | A reader classifies unseen statements against the key and disagrees on reasons | A reader assigns given statements to the wrong instrument |

**Coverage**

| Outcome | A | B | C |
|---|---|---|---|
| O1 before and after | yes | no | partial |
| O2 Act versus Proclamation | partial | partial | yes |
| O3 assurance versus mechanism | no | yes | no |
| O4 continuities | partial | no | no |
| O5 labels versus text | no | yes | partial |

**Recommendation.** A is primary and B is secondary. C is folded into A's labelled arrows or kept as a small table.
- **Reason:** A is the only option that serves O1, which is the largest gap. B is the only one that serves O3 and O5.
- **Weakest point:** A hides continuity. The charter requires O4, so the diagram must carry a visible "unchanged" band, and its source must be verified.
- **Absence view.** Continuity is shown as a labelled note or table, never as generated ghost shapes.

**Image role (separate sub-question).** Conditional.
- A public-reading scene in the engraving style (DL-0013) is allowed only as `atmosphere`, with the "illustrative reconstruction" badge, zero embedded text and a text twin.
- It stays `planned` until a source documents the setting. Otherwise it is `dropped` and the learner gets A and B only.
- The scene cannot invent costumes, faces or architecture. If the sources cannot support the scene, the alternative is a native engraving-style border or no scene at all.

**Consultant payload (Tier 0)**

```
TOPIC (structure only): a mid-19th-century change in who governed a colony, delivered through two different instruments, one a statute and one a public declaration. Exact scope of the topic is still being fixed.
LEARNER: adult competitive-exam candidate, English.
LEARNER QUESTION: what actually changed in who made decisions, and how much of the declaration was promise and how much was machinery?
MUST BE PERCEIVED: (1) power structure before and after; (2) the two instruments are different; (3) each statement in the declaration is an assurance or a mechanism; (4) later labels are separate from the text.
OPTIONS:
A. Before-and-after diagram of governing bodies (power).
B. Annotated excerpt with a promise-versus-mechanism table (evidence).
C. Two-instrument comparison table (comparison).
OUR RECOMMENDATION: A primary, B secondary, C folded into A.
QUESTION FOR YOU ALSO: is the scope itself right for a single teaching topic, or should it be narrower or wider?
```

---

## 3. DB-RBIMP: RBI monetary policy tools

```yaml
decision_id: DB-RBIMP-P5-01
phase: P5
decision_kind: representation
goal_ids: [G1-RBIMP-O1, O2, O3, O4, O5]
question: "Which structure shows why a rate change does not reach loan rates the same day, and also lets the learner place money and read the rate order?"
disclosure_tier: 0
status: drafted
```

| Field | Option A: Transmission flow with lag markers | Option B: Bank balance-sheet view | Option C: Rate corridor number line |
|---|---|---|---|
| Main relation encoded | Sequence with delay and friction (process) | Where money sits, what each tool claims (structure) | Order and spacing of rates (quantity) |
| Reading operation | Follow a chain and note a friction at each step | Compare two sides of a ledger | Read position on a line |
| What it omits | Where reserves physically sit | Time and sequence | Everything except rate order |
| Clarifies | Lag and uneven pass-through | CRR versus SLR placement | The floor, policy rate and ceiling order |
| Hides | Magnitudes | The transmission chain | Why the rates matter |
| Evidence needed | RBI statements on transmission, T2 for frictions | RBI definitions per tool | RBI rates with `as_of` |
| Cost | Medium | Medium | Low |
| Main risk | Looks mechanical and certain | Overloaded with line items | Numbers go stale |
| Falsifier | A reader cannot name a friction at one step | A reader places CRR or SLR money on the wrong side | A reader orders the three rates wrongly |

**Coverage**

| Outcome | A | B | C |
|---|---|---|---|
| O1 classify tools | no | no | no |
| O2 transmission chain | yes | no | no |
| O3 where money sits | no | yes | no |
| O4 direction of effect | partial | no | no |
| O5 corridor order | no | no | yes |
| O6 dated values | no | no | partial |

O1 and O4 are served by a classification table and a direction table. These are plain text structures, not visuals. A table can be the right answer, so I count it as an option outcome and not a gap.

**Recommendation.** A is primary, because the learner puzzle is about delay and friction.
- B is supporting, only if Auditor 1 confirms a simple enough balance-sheet view exists.
- C may be an ordered list. A number line is worth drawing only if the spacing is real data at an `as_of`. Otherwise the ordered list is enough.
- **Weakest point:** A can imply a clean pipeline. The friction labels must be sourced.

**Image role.** None. The mechanism is abstract and a generated image adds only atmosphere. The default is native SVG, and a scene is `dropped` with that reason.

**Consultant payload (Tier 0)**

```
TOPIC (structure only): how a central bank's policy tools work, including rate-based and quantity-based tools, and how a change in one rate moves through the banking system.
LEARNER: adult competitive-exam candidate, English.
LEARNER QUESTION: why does a change in one rate not change every loan rate the same day, and why are other tools needed?
MUST BE PERCEIVED: (1) the chain with delay and a friction at each step; (2) where reserve money and liquid-asset holdings sit on a bank's books; (3) the order of the floor, policy rate and ceiling; (4) the direction of effect when each tool changes.
OPTIONS:
A. Transmission flow with lag markers (process).
B. Bank balance-sheet view of where each requirement sits (structure).
C. Rate corridor number line (quantity).
ALSO: classification and direction are planned as plain tables.
OUR RECOMMENDATION: A primary, B supporting, C as ordered list unless real spacing data is available.
QUESTION FOR YOU ALSO: is a bank balance sheet too heavy for this learner, and what would replace it?
```

---

## 4. DB-MALBUN: Malwa and Bundelkhand physiography

This brief depends on N3, the boundary authority. If no definition is found, the maps become schematic locators.

```yaml
decision_id: DB-MALBUN-P5-01
phase: P5
decision_kind: representation
goal_ids: [G1-MALBUN-O1, O2, O3, O4, O5]
question: "Which structure shows where each region is, why the ground differs, and how that leads to differences in water and land use, without inventing geography?"
depends_on: N3
disclosure_tier: 0
status: drafted
```

| Field | Option A: Paired thematic maps | Option B: Schematic cross-section | Option C: Causal chain from substrate to land use |
|---|---|---|---|
| Main relation encoded | Location and spatial pattern (space) | Layers and relief (space and process) | Cause to effect (process) |
| Reading operation | Compare two maps at the same scale | Read from bottom layer to surface | Follow a chain of causes |
| What it omits | Mechanism | Horizontal extent | Place and extent |
| Clarifies | Where, and what the pattern looks like | How rock, soil and relief stack | Why the differences matter |
| Hides | Why the pattern exists | Anything not on the cut line | Local variation |
| Evidence needed | Sourced outlines and a stated boundary definition | Geological survey data | T2 text plus data with years |
| Cost | High (sourced outlines and rights) | Medium | Low to medium |
| Main risk | Invented geometry or false precision | Looks accurate when schematic | Overstates a single cause |
| Falsifier | A reader places a region on an outline and cannot name the definition used | A reader draws an unseen cross-section and gets layers wrong | A reader blames rainfall alone |

**Coverage**

| Outcome | A | B | C |
|---|---|---|---|
| O1 location and definition | yes | no | no |
| O2 rock and soil | no | yes | partial |
| O3 relief and drainage | partial | partial | partial |
| O4 water and land use | no | no | yes |
| O5 boundary disagreement | partial | no | no |

O5 is better served by a short comparison table than by a visual.

**Recommendation.** A is primary for O1, and C is primary for the learner puzzle. B is deferred to `deeper`, because it needs data that may not exist yet.
- If the sourced outline does not pass the data sufficiency gate, A becomes a plainly labelled schematic locator. It never becomes a hand-drawn "accurate" map.
- **Weakest point:** two primaries means more production. The consultant is asked whether C alone, with a table, is enough.

**Image role.**
- A generated landscape is discouraged, because it can invent geography.
- A rights-clear photograph is an alternative, subject to TX.
- If an image is used, it is `atmosphere`, labelled, and sits under SVG with the teacher explanation.
- The default is no scene. The decision itself should go through a consultant.

**Consultant payload (Tier 0)**

```
TOPIC (structure only): a comparison of two regions of central India in terms of underlying rock, soil, relief, drainage and land use.
LEARNER: adult competitive-exam candidate, English.
LEARNER QUESTION: why do two nearby regions differ in ground, soil, water and farming?
MUST BE PERCEIVED: (1) where each region is and which definition of its boundary is used; (2) how rock leads to soil; (3) relief and drainage differences; (4) the chain from ground to water to land use; (5) where sources disagree on boundaries.
OPTIONS:
A. Paired maps at the same scale and legend (space).
B. Schematic cross-section of layers and relief (space and process).
C. Cause-to-effect chain from rock to land use (process).
OUR RECOMMENDATION: A primary (schematic locator if sourced outlines fail), C primary, B deferred. Boundary disagreement as a table.
QUESTION FOR YOU ALSO: is a hand-built schematic ever acceptable as a teaching map, and what label makes it honest?
```

---

## 5. DB-VOICE: active and passive voice in official correspondence

This brief depends on N4. The authority for official convention is still unfixed, so the brief makes no claim about it.

```yaml
decision_id: DB-VOICE-P5-01
phase: P5
decision_kind: representation
goal_ids: [G1-VOICE-O1, O2, O3, O4, O5]
question: "Which structure teaches the transformation, and when to choose a voice for an official purpose?"
depends_on: N4
disclosure_tier: 0
status: drafted
```

| Field | Option A: Slot-exchange diagram | Option B: Annotated official letter | Option C: Voice decision tree |
|---|---|---|---|
| Main relation encoded | Position swap and form change (transformation) | Sentence to its voice and the reason (text and evidence) | Conditions to choice (branching) |
| Reading operation | Trace each part from one position to the other | Read a letter and note each choice | Answer questions down a branch |
| What it omits | Purpose and tone | Rules that govern form | The mechanics of the change |
| Clarifies | How the transformation is done | Why a choice fits a context | When a voice is the right choice |
| Hides | Whether a transformation is wise | The general rule behind each choice | Verbs that do not take the passive |
| Evidence needed | Grammar reference | Original letters, and an N4 source for any convention | Grammar reference, plus N4 source for convention |
| Cost | Low to medium | Medium (original letters must be written and checked) | Low |
| Main risk | Teaches the mechanics without the judgment | Teaches the letter, not the rule | Oversimplified into a false rule |
| Falsifier | A reader transforms unseen sentences and fails on a modal or tense | A reader cannot explain a choice in a new letter | A reader follows the tree and arrives at an indefensible choice |

**Coverage**

| Outcome | A | B | C |
|---|---|---|---|
| O1 transformation | yes | no | no |
| O2 non-passivizable verbs | no | no | no |
| O3 choose a voice and justify | no | partial | yes |
| O4 revise a paragraph | no | yes | partial |
| O5 error spotting | partial | no | no |

O2 and O5 are served by a table and by exercises, not by a diagram.

**Recommendation.** C is primary, because the learner puzzle is about choosing. A is a compact companion for O1, which is core. B is a worked example embedded as text, not a separate visual.
- **Weakest point:** a tree can become a false rule. Each branch must end on a justification.
- Exercise validity belongs to Auditor 2, and every item must have exactly one defensible key.

**Image role.** None. No image carries meaning here. A scene is `dropped`.

**Consultant payload (Tier 0)**

```
TOPIC (structure only): choosing between active and passive sentence construction in formal workplace writing.
LEARNER: adult competitive-exam candidate, English, Hindi glossary for key terms.
LEARNER QUESTION: when is the passive the right choice in formal writing, and when does it hide who is responsible?
MUST BE PERCEIVED: (1) how a sentence changes between forms across tenses and modals; (2) which verbs do not take the passive; (3) how to choose for a purpose and justify it; (4) how to revise an over-passive paragraph.
OPTIONS:
A. Slot-exchange diagram of the transformation (transformation).
B. Annotated formal letter with the reason for each choice (text and evidence).
C. Decision tree from conditions to choice (branching).
OUR RECOMMENDATION: C primary, A as a compact companion, B as an embedded worked example.
QUESTION FOR YOU ALSO: does a decision tree risk teaching a false rule, and how should each branch end to avoid that?
```

---

## 6. Common consultant instructions (append to every payload)

```
You are a consultant for a teaching-design decision. You have no access to any repository or source files, and you have seen only the structure above.
1. Choose one: confirm the recommendation, choose a different option, improve an option, or reject all three.
2. Say what each option hides from the learner.
3. Say whether two visuals are over-production for this topic, and whether "no visual" is better for any outcome.
4. Say whether any option is not structurally different from another, meaning it encodes the same relation with a different look.
5. Propose a falsifier: an observable result that would show your chosen option fails.
6. Give each betterment with the outcome it serves.
7. State what you could not judge without seeing source text.
Do not present anything you recall about facts as verified. If you mention a fact, mark it "recall, unverified".
Return: verdict, chosen option, betterments tied to outcomes, falsifier, and limits. Please use no em dashes or en dashes in your reply.
```

---

## 7. Process and ledger

**Process for each brief**
1. A non-author runs the distinctness check. The options must differ in main relation, reading operation, or what they omit. If any two do not, replace one.
2. A human sends the payload plus section 6 to a different free AI or person. Record the consultant identity note in `peer.yaml`.
3. A non-author adjudicates the verdict and writes `final_status`. If no consultant is available, the status is `provisional` and unaffected work continues.
4. The falsifier stays `NOT RUN` until someone actually runs it. A consultant's opinion does not set it to PASS.
5. A decision becomes durable only when the ledger record is written. Until then it is not "noted".

**Proposed ledger records**

```yaml
- {decision_id: DL-0070, statement: "DB-ART136-P5-01: recommend matrix primary, flow secondary, annotated clause text inline; no scene", status: proposed}
- {decision_id: DL-0071, statement: "DB-1858-P5-01: recommend before-and-after diagram primary, annotated source secondary; scene conditional on documented setting", status: proposed, depends_on: DL-0041}
- {decision_id: DL-0072, statement: "DB-RBIMP-P5-01: recommend transmission flow primary, balance-sheet supporting, corridor as ordered list unless real spacing data; no scene", status: proposed}
- {decision_id: DL-0073, statement: "DB-MALBUN-P5-01: recommend paired maps (or schematic locator) plus causal chain; cross-section deferred; image decision via consultant", status: proposed, depends_on: N3}
- {decision_id: DL-0074, statement: "DB-VOICE-P5-01: recommend decision tree primary, slot diagram companion, letter as embedded example; no scene", status: proposed, depends_on: N4}
- {decision_id: DL-0075, statement: "Part 4 B candidates revised: Polity storyboard demoted to image-role question and replaced by annotated clause text; History timeline replaced by instrument comparison", status: proposed}
```

## 8. Weak points and what I did not do

- **Author bias.** I wrote the options and the recommendations. The consultant may favour whichever option reads best, so the falsifiers are the real test.
- **Dependencies.** Polity, History, Geography and Language cannot be fully settled until Auditor 1 opens the sources. Those facts are only recalled here.
- **Tier 0 limits.** A consultant without facts can judge structure but not accuracy.
- **Two primaries in two briefs.** This raises cost for a five-topic POC, so the consultant is asked to challenge it.
- **Not done.** No SVG, no lesson, no Omni Flow prompt, no source check, no sent consultation, no written ledger file.

## 9. What "next" can mean now (default is A)

- **A (default):** an Auditor 1 source-opening checklist for each topic. It lists the exact primary sources to open, what each "verify" item needs, and what result unblocks each brief.
- **B:** a coverage map of the brief's 12 required response sections against Parts 1 to 4. I need you to paste the section list.
- **C:** a cold-start handoff pack that condenses the four parts, the charters and these briefs into one document a fresh AI can start from.
- **D:** a K0 source inventory template and checklist for whoever has repo access.
# Auditor 1 source-opening checklists, and what is left

I have not inspected the repository and have written no durable artifact. This is a work order for Auditor 1 (or any non-author with source access). Source types are named by kind. Any specific title I mention is recall, marked "confirm", and is not a citation.

---

## 1. How to use a checklist item

Each item is a claim to open and check. Record it like this:

```yaml
item_id: SC-ART136-03
claim_or_question: ""
source_opened: {title: "", edition_or_version: "", location: "", page_or_section: "", tier: T1|T2}
result: verified | disproved | conflicted | unavailable | omit_from_topic
source_status: usable | limited | conflicting | unavailable
reason: ""
blocks_publication: true | false
as_of: ""                      # required for any volatile fact
opened_by: ""
```

Rules:
- A page is "opened" only if you read the actual page. A summary, a coaching note or another AI's answer does not count.
- If a source conflicts with another, record both. Do not pick one silently.
- "Omit from topic" is a valid result. Using it reduces the topic and never blocks it.
- Results are bound to the source version you opened.

---

## 2. Polity: Article 136 (`SC-ART136-xx`)

| ID | Open and check | Unblocks |
|---|---|---|
| 01 | Official text of Article 136 as currently amended. Record clause 1 wording (categories of decisions covered, the "notwithstanding" opening, courts and tribunals) and clause 2 (the exclusion). Record the version date. | O1, M2, M3 |
| 02 | The neighbouring appeal provisions in the same Chapter (recall: the appeal-as-of-right and certificate routes, confirm which Articles). Record trigger and decider for each. | O3 matrix cells |
| 03 | DL-0004 item: the Assembly quote. Locate it in the official debates report, or mark `omit_from_topic`. | Any use of the quote |
| 04 | DL-0004 item: the phrase "wealthy litigants". Find where it originates, or omit. | Same |
| 05 | DL-0004 item: the "grave injustice" threshold. Find the judgment(s) in an official report, read the passage, record how the Court actually states it. | O4 |
| 06 | DL-0004 item: whether interlocutory orders are covered. Read the clause wording first, then any judgment. | M4 |
| 07 | DL-0004 item: the tribunal route. Identify the statutory provisions for appeals from tribunals and check how they interact with clause 2 and with this Article. | M3 |
| 08 | DL-0004 item: each case summary. Read the judgment, not a digest. Record what it decided and what it did not. | Any case use |
| 09 | Procedure: the Supreme Court's own rules on the stages after a petition is filed (confirm which order governs). Record what happens when leave is refused and when it is granted. | O2, M5 |
| 10 | The effect of refusing leave on the merits. This needs a judgment on the point. Record the holding and its scope. | M5 |
| 11 | Any statistic (petitions filed, admitted). Find it in the Court's annual or official reports with `as_of`, or omit. | Optional |

Exit: items 01, 02, 09 and 10 verified or the related outcomes downgraded. Items 03 to 08 each resolved to verified, disproved or omitted.

---

## 3. History: the 1858 topic (`SC-1858-xx`)

All items assume DL-0041 default (a). If the owner picks (b) or (c), items 03 to 05 change.

| ID | Open and check | Unblocks |
|---|---|---|
| 01 | The 1858 statute from an official legislation archive. Record its exact title, date, the bodies it abolished or transferred, the office it created, and the council's composition and appointment rules. | O1 |
| 02 | The Proclamation from an archival or official reproduction. Record the date, who issued it, and its stated audience. Record where and how it was announced, and note whether sources disagree. | O2, O3 |
| 03 | Whether official sources conflict on dates or places. Log each conflict as `conflicted`. | Earlier audit defect class |
| 04 | The date and instrument of the Company's formal end. Open the later statute. | M3 |
| 05 | Continuities, i.e. what stayed the same. Find T2 scholarship, then confirm against statute or document where possible. | O4 |
| 06 | Each Proclamation statement planned for classification as assurance or mechanism. Check the exact wording, then check whether any instrument elsewhere gave it force. | O3 |
| 07 | Popular labels for the Proclamation. Find who first used each label and when. Tag it `interpretation`. | O5, M4 |
| 08 | Imperial title question: confirm it is a later event and keep it as a pointer only. | M5 |
| 09 | Quote handling: for each verbatim extract, record the original and the normalized form (Q1 default), and run the dash lint on the normalized form. | Release |
| 10 | Scene setting: does any source describe the setting of the public announcement (place, structures, attendees)? If not, the scene is dropped. | Image role |

Exit: items 01, 02, 04 and 06 verified. Any item 03 conflict must be written into the page, not resolved silently.

---

## 4. Economy: RBI tools (`SC-RBIMP-xx`)

| ID | Open and check | Unblocks |
|---|---|---|
| 01 | The RBI Act provisions establishing the monetary policy committee and the inflation target mechanism. Record section numbers, composition, voting rule and who sets the target. | M5 |
| 02 | The current inflation target and tolerance band, from an official notification. Record `as_of`. | O6 |
| 03 | The most recent monetary policy resolution. Record the policy rate, the floor and ceiling rates, the CRR and the SLR with the exact date. | O5, O6 |
| 04 | RBI's own definition and operating description of each instrument (liquidity adjustment framework, standing deposit facility, marginal standing facility, open market operations). Confirm the full tool list. | O1 |
| 05 | The statutory basis and the holder for CRR and SLR (which Act, where the money sits). | O3, M4 |
| 06 | The current role of the standing deposit facility versus reverse repo. Record whether they are the same, and when the facility began. | M3 |
| 07 | RBI's description of transmission and the documented frictions (a monetary policy report or equivalent). | O2 |
| 08 | The benchmark-linked lending framework and its current form. Record the date. | O2 friction |
| 09 | Direction-of-effect table: derive from item 04 and 05, then have a second person confirm it. | O4 |
| 10 | Decide the freeze date for all numbers (N5 default) and record it. | Release |

Exit: items 01 to 06 verified with `as_of`. Numbers from derived exam literature are never used, even for cross-checking.

---

## 5. Geography: Malwa and Bundelkhand (`SC-MALBUN-xx`)

| ID | Open and check | Unblocks |
|---|---|---|
| 01 | Choose the boundary authority (N3). Find one or more definitions of each region. Record which source defines which extent, and where they differ. | O1, O5 |
| 02 | Underlying geology of each region from a survey or equivalent T1 source. Record rock type and age as the source states them. | O2 |
| 03 | Soil types of each region from a national or state soil survey. Record the classification system used. | O2, M4 |
| 04 | Relief and drainage: main rivers, drainage direction, basin names. Cross-check against an official river or basin atlas. | O3 |
| 05 | The states Bundelkhand spans, from an official or survey definition. | M2 |
| 06 | Rainfall and water data for both regions, from the national meteorological and water agencies. Record the data years. | O4 |
| 07 | Land use or cropping data with year. | O4 |
| 08 | Map outline: find a sourced outline and record its licence. If none, plan a labelled schematic locator. | A candidate |
| 09 | Any photograph considered for an image role: record the source, licence and subject. | Image role |
| 10 | Any "drought region" or "water stress" statement: find the data. If none, remove the statement. | M3 |

Exit: items 01 to 04 verified and item 08 resolved to a sourced outline or a schematic fallback.

---

## 6. Language: voice in official correspondence (`SC-VOICE-xx`)

| ID | Open and check | Unblocks |
|---|---|---|
| 01 | Choose one standard grammar reference for form rules and record its edition. | O1, O2 |
| 02 | The list of constructions that do not passivize, and the conditions. Check each against the reference, not recall. | O2, M3 |
| 03 | Tense and modal transformation patterns. Verify against the reference. | O1 |
| 04 | The agent phrase: when it is omitted, when it is kept. Verify. | M4 |
| 05 | N4: find a government office-procedure source for correspondence conventions (recall: a central office procedure manual, confirm title). If it says nothing on voice, record "no official rule found". | O3 |
| 06 | Hindi voice terminology: find the grammar reference that defines each term. | Glossary |
| 07 | Write the sample letters from scratch. Check none is copied from a real circular. | TX |
| 08 | Exercise key: have a second person solve every item blind. Any item with two defensible answers is dropped or rewritten. | O5 |
| 09 | Any claim that "official writing prefers X": find a source or delete it. | M1, M2 |

Exit: items 01 to 04 and 08 verified. Item 05 is allowed to end as "no official rule found", and the topic then makes no claim about official convention.

---

## 7. What each result unlocks

| Result | Effect |
|---|---|
| All exit items verified | The P5 brief for that topic moves from `drafted` to eligible for consultant review with verified facts attached (Tier 1 if Q10 allows) |
| Item `omit_from_topic` | Charter outcome tied to it is downgraded or removed through a ledger record, never silently |
| `conflicted` | Shown on the page as a source difference, and a test checks that it is shown |
| `unavailable` | The outcome stays `blocks_publication: true`. Independent work continues |

The five topics are independent of each other. Auditor 1 can run them in parallel, or in any order.

---

## 8. How much is left

I will not give a percentage, because the units of work are uneven and I cannot measure them. This is an exact accounting of what exists, what does not, and what blocks what.

### Done (design and drafts only, none accepted)

| Item | Count | State |
|---|---|---|
| Architecture parts | 4 of 4 | Delivered as proposals |
| Topic Goal Charters | 5 of 5 | Drafted, unreviewed |
| P5 Decision Briefs | 5 of 5 | Drafted, no distinctness check, no consultant |
| Source-opening checklists | 5 of 5 | This message |
| Ledger records proposed | 52 | Seed 41 (20 confirmed, 3 superseded, 6 proposed, 12 unresolved), plus 5 charter records and 6 brief records. **0 written** |

### Not done

| Item | Count | Blocked by |
|---|---|---|
| Owner decisions | 15 open (Q1 to Q10, N1 to N5), plus the timestamp anomaly (DL-0051) and the recall threshold number | Owner. Defaults let work continue |
| Ledger commit | 52 records | A writer with repo access |
| Phase slots per topic | 26 each (K0 to K3, P0 to P16 with P10-A and P10-B), so 130 across five topics | Many may be coalesced or not applicable. **0 executed**, because nothing is accepted yet |
| Source opening | 5 checklists, about 50 items | Auditor 1 with source access |
| Consultant rounds | 5 | A human to send them, and a different AI or person |
| Charter reviews | 5 charters by Auditor 2, Auditor 1 and Chief | Reviewers |
| Content | 5 topic pages, 5 Quick Recap sections | Everything above |
| Visuals | Native SVGs and text twins for the chosen options | P5 decisions |
| Omni Flow prompts | Possibly 0 to 1 scenes (History conditional, Geography optional) | P5 decisions, Q4, rights |
| Tests and harness | 11 checks, 5 lanes | Content, repo access |
| Betterment Summit | 5 topics, up to 3 sweeps each | A frozen SHA |
| Release and P16 | One release statement | Everything above |
| Library-wide KB (Track A) | Every book and PDF in the repo | Repo access, owner approval of tooling |

### Critical path for the POC

```
owner defaults confirmed + ledger committed
        -> Auditor 1 opens sources (parallel, five topics)
        -> charters and briefs reviewed, consultants answer
        -> P5 decisions written
        -> P6 and P7 content and visuals (parallel per topic)
        -> P10-A audit -> P10-B Summit
        -> P10.5 harness -> P12 to P14 -> release statement
```

Roughly, the design is complete as draft and execution has not started. The step that most reduces risk and costs least is the Auditor 1 source opening, because every other step relies on facts I have only recalled.

### What I cannot tell you

- **The 12 required response sections.** I cannot confirm from my carried context how they are numbered, and I said so in Part 4. Please paste the list if you want a coverage map.
- **Elapsed effort.** I have no basis for estimating time. Task counts above are exact. Durations are not.
- **Repository state.** Whether any of the above already exists in the repo is unknown to me.

---

## 9. Proposed ledger records

```yaml
- {decision_id: DL-0080, statement: "Source-opening checklists SC-ART136, SC-1858, SC-RBIMP, SC-MALBUN, SC-VOICE adopted as Auditor 1 work orders", status: proposed}
- {decision_id: DL-0081, statement: "omit_from_topic is a valid source result; it downgrades the linked outcome only through a ledger record", status: proposed}
- {decision_id: DL-0082, statement: "Briefs may go to consultants at Tier 1 only after the linked checklist items are verified and Q10 is approved", status: proposed}
```

---

## 10. What "next" can mean now (default is A)

- **A (default):** a self-contained cold-start handoff pack that condenses Parts 1 to 4, the charters, the briefs, these checklists and the accounting above into one document. Any fresh AI or human can start from it with no chat history.
- **B:** a K0 source inventory template and an `omit or keep` scoring sheet for the five topics' books.
- **C:** a coverage map of the 12 required sections. I need you to paste the section list.
- **D:** a consultant-response intake template, so verdicts from outside AIs come back in a uniform form that can be adjudicated quickly.
# Cold-Start Handoff Pack v0.1

**Status of this document**
- It is a proposal written by the RAG AI from conversation context only. I have not inspected the repository, and no durable artifact has been written.
- It is not the ledger. Until an authorized writer commits the ledger records in section 10, this pack is the only copy of them. Once the ledger exists, the ledger wins any conflict.
- One gap: Part 1 defined a 13-field question record. That field list is not in my carried context, so I have not reproduced it and will not invent it. Paste Part 1's list into this pack, or ask me to propose a list and mark it provisional.

**Cold-start rule.** A fresh AI reading only this pack must be able to pass the test in section 14. If it cannot, the pack is defective.

---

## 1. Mission

Build an adaptive multi-subject book and webapp production system, proven first on a five-topic POC. It runs in two execution modes:
- **Direct:** Arena AI produces the book.
- **Webapp-assisted:** the app orchestrates and records work, and shows the learner a real finished static page, never a mock status screen.

The engine is question-led and evidence-led:
- Each phase has goal questions and self-questions.
- Production, phase testing and overall testing use different questions.
- Testing repeats until the last output is better.

**Learner (default, provisional DL-0033):** a motivated competitive-exam adult (MPPSC-style), English with a Hindi glossary of key terms, no video or audio in the POC.

## 2. Non-negotiable rules (all owner-confirmed)

1. **Sources are the truth authority.** The knowledge base, the app and AI output are not. Model consensus is not verification.
2. **Untested means NOT RUN, never PASS.** A result applies only to its tested criteria and exact revision.
3. **Never claim repository inspection** you did not do. Never say "noted" unless a durable artifact was updated.
4. **Zero-Dash invariant:** no em or en dashes in copy, code or HTML. Ranges use an ASCII hyphen. Verbatim quotes are normalized with hyphens or brackets so `python tools/nodash.py` exits 0.
5. **Static first:** the static book carries 100% of its teaching content without JavaScript. AI failure must not make reading unavailable.
6. **Visuals:**
   - Every visual has an adjacent `<div class="sr-only visual-twin">` text twin.
   - SVG has a valid viewBox and unique title and desc IDs, and uses `print-color-adjust: exact`.
   - Images never carry text. All labels live in SVG, and every image sits under an SVG with a teacher-style explanation.
7. **No provider call, credential, source upload, cost or deployment** without explicit approval. Browser calls use relative same-origin paths only.
8. **Forbidden in P6:** formulaic summary boxes, artificial word caps, repetitive template headings. Learner copy has no placeholders, meta-instructions, review flags or third-party tutoring references.
9. **Do not force** a visual, story, current-affairs item, MP link or test count where it does not apply. Explain non-applicability.
10. **Nothing is defined by subject folder.** Topic anatomy drives work. Subject appears only as many-to-many tags.
11. **One writer per shared artifact. Authors never accept their own work.** A blocked task must not halt independent safe work.
12. **Do not re-ask** whether the POC is one topic per subject.

## 3. Roles

| Role | Scope |
|---|---|
| R1 | Methodology, schemas, handoffs, pattern library, charters |
| R2 | Research packs, plans, blueprints, Decision Briefs, prompt specs. Not independent acceptance |
| Auditor 1 | Source, fact and legal lane |
| Auditor 2 | Pedagogy, misconceptions, falsification, Summit chair |
| Auditor 3 | Schemas, IDs, routes, assets, technical, accessibility, print, tests |
| Implementor 1 | Authorized app integration only; honest pending states; invents nothing |
| Kilo | App and assigned content within allowed paths |
| Arena AI | Book creation and assigned validation |
| Chief or owner | Scope, ownership, rights, privacy, provider access, budget, release |
| Consultant | A different free AI or human; defined by capability, not brand |

If one agent fills several roles, independence is nominal and the Audit Record must say so.

## 4. Architecture

**Layers:** L1 Knowledge, L2 Inquiry engine, L3 Representation, L4 Production, L5 Verification, L6 Orchestration, L7 Ledger.

**Goal tree:** G0 product goal, G1 Topic Goal Charter, G2 phase goals, G3 test questions. Outcome IDs (for example `G1-ART136-O1`) must be cited by G2 and G3. An outcome with no test is an orphan goal, and a test with no outcome is an orphan test.

**Phase set:**
- **K-track (pre-P0 library build):**
  - K0: source inventory with hash, pages, text layer, edition and rights.
  - K1: per-book atomic claim extraction with a page ledger.
  - K2: validation by a different role.
  - K3: topic consolidation as a view of claim IDs.
- **P0 to P16:** P0, P1, P1.5, P2, P2.5, P3, P4, P5, P6, P7, P7.5, P8, P9, P10 (P10-A audit, P10-B Betterment Summit), P10.5, P11, P12, P13, P14, P15, P16.

Every phase has a status of `executed`, `coalesced_into` or `not_applicable` with a reason. No silent gaps. P-labels are workflow responsibilities, never learner headings, and nothing is renamed.

**Dependencies:**
- K1 runs in parallel per book.
- P4 and P5 are partly parallel.
- P6 and P7 run in parallel per topic.
- P12 can start once P7.5 exists.

**Phase contract:** goal questions, self-inquiry seeds, test questions, branches (IF, ELSE, IF UNCERTAIN), outputs, roles, exit, return to the earliest owning phase, and ledger writes.

**Two tracks:** Track A is the full library build in the background. Track B is the POC slice first (provisional DL-0034).

**Knowledge base:**
- The sequence is: per-chapter vectors, consolidated topic KB, parts and blueprint, current-affairs research, then a final no-fact-missed validation.
- Authority tiers: T1 primary or official, T2 scholarly, T3 derived or exam literature (recall and leads only, never cited), T4 internal AI-generated (navigation only, never corroboration).
- Claim states: `book_attested`, `source_verified`, `conflicted`, `disproved`, `unverified`.
- "No fact missed" means four conditions:
  1. 100% page coverage.
  2. Sampled recall at a threshold (the number is not yet set).
  3. A disposition for every claim in a topic view.
  4. An external sweep.
- Authors and external AIs receive a **Topic Context Pack**, not raw books.
- A **Quick Recap** of all facts is required, built from verified claim IDs.

## 5. Question model

- **L1 production questions** are free-form, asked by the author, with no hard rules on how.
- **L2 phase test questions** come from a non-author auditor.
- **L3 Summit and system questions** come from a peer panel and the owner.
- The P0 to P15 bank is the auditors' missing-class net, not an author script.
- Meta-moves: pre-mortem, three outsiders, inversion, adjacent-discipline scan, missing-class sweep, vocabulary sweep, freshness sweep, consultation.
- Final testing asks whether anything can be more explainable, more understandable, have better SVG or image, more proper data or current affairs, more depth, or be more teacher-like with visuals and storytelling.

**Confusion protocol (Decision Brief):**
1. Write at least two options, and three structurally distinct ones for representation.
2. Each option records what it clarifies, what it hides, evidence needed, cost, risk and a falsifier, plus a recommendation.
3. Structural distinctness means the options differ in the main relation encoded, the reading operation, or what is omitted.
4. A non-author consultant confirms, chooses differently, or improves. If none is available, the decision is `provisional` and unaffected work continues.
5. Disclosure tiers: Tier 0 is questions and structure only (default). Tier 1 is short claims and snippets (needs Q10). Tier 2 is full source text (needs owner approval).

## 6. Representation and Omni Flow

- Choose a visual by the viewer's question. The pattern library is tagged by relation shown, not subject: order, space, power, process, comparison, quantity, evidence and doubt, society, legacy, transformation, branching, narrative.
- Each entry has a "when not to use" rule, a text-twin form, and print and keyboard behavior.
- "No visual" is a valid outcome.
- Honesty devices must work in greyscale print: color plus shape or icon plus line style plus direct label. The absence view is a labelled note or table, never generated ghost shapes.
- "Image for atmosphere, SVG for meaning."
- **Scene Panel layers:** L0 raster, L1 callouts, L2 evidence tags, L3 teacher walkthrough, L4 caption, source and "illustrative reconstruction" badge, L5 text twin.
- **Omni Flow:**
  - At most 22 images per batch. The batch count is ceil(R / 22), with R = ceil(N / observed acceptance rate) plus a margin and a pilot batch first (provisional DL-0032).
  - Retry cap of 3 per scene, then native SVG (provisional).
  - Any text or pseudo-text in an image is an automatic fail.
  - Stages OF0 to OF8: need record, style sheet, prompt spec, batch plan, human run and intake, review rubric, panel assembly, provenance and rights, retest.
  - Panel embedding options for the pilot: A inline SVG with a relative-path raster, B standalone SVG with base64 raster, C HTML figure with `<img>` plus an overlay SVG. The provisional lean is A or C.
  - Rights and platform terms are unconfirmed (Q4).
- **Style anchor** is approved per topic and era. The 19th-century political engraving aesthetic is for colonial and Crown-rule topics only (DL-0013).

## 7. Test system

- **Five lanes, never merged or averaged:** source truth, teaching quality, learner understanding, technical and access, release readiness.
- **Verdicts per line:** PASS, FAIL, BLOCKED, NOT RUN, N/A. A PASS with empty `limits` is invalid.
- **Families:** TK, TG, TS, TP, TL, TV, TT, TA, TR, TC, TX, TM, TH.
- **Learner levels:**
  - L0 is AI proxy (shows only that no ambiguity was found).
  - L1 is human think-aloud with 3 to 5 people.
  - L2 is a pre/post pilot.
  - No learner-outcome claim without L1 or L2.
- **P10-A independence:** blind-first pass, canary defects seeded in an uncommitted sandbox, different auditors per lane, delta audit after fixes, and an Audit Record with scope, SHA, lanes and a not-tested block.
- **P10-B Betterment Summit:**
  - Precondition: a frozen SHA and no open consequential P10-A FAIL.
  - Panel seats: learner-reader, skeptic, visual and accessibility reviewer, completeness reviewer, currency reviewer, and the author (who responds but does not rule).
  - Stop when a full independent sweep yields no `accept now` proposal with material gain. Cap of 3 sweeps (provisional DL-0030).
  - Adjacent topics go to the backlog, never into the POC.
- **P10.5 harness, 11 checks:**
  1. ID registry.
  2. Link and route resolver.
  3. Claim-ID resolver.
  4. Twin parity.
  5. Qualifier and number diff.
  6. Dash lint.
  7. SVG validator.
  8. Golden hashes of siblings.
  9. Search index revision check.
  10. `npm run build` in `webapp/`.
  11. `git diff --check`.

  Red-green proof is required, and any edit to a test or threshold needs a ledger entry.
- **P12:** automated checks include print to PDF, JS-off render and contrast. Screen reader, keyboard, zoom, reduced motion, forced colors and printed A4 stay NOT RUN until a person does them.
- **P13 to P15:** idempotent build, single-source hash test, release statement, and no in-place edits of released text (a fix is a new revision with a ledger supersession). Feedback is classified as evidence, pedagogy, usability, accessibility, scope or preference.
- **P16:** escape analysis, metrics as diagnostics only, a cold-start handoff test, and rule changes as proposed ledger records.

## 8. Webapp state model (file-based MVP, all paths provisional)

- The webapp orchestrates and displays. It never authors content, claims or verdicts.
- The learner view shows only artifacts that are `verified` at the current revision. The Review Studio shows everything, honestly labelled.
- If state files are missing or corrupt, the book still renders and the app says "status unavailable".
- **Records:**
  - Identity tuple: `stable_id`, `artifact_type`, `change_type`, `parent_id`, `source_revision`, `outcome_ref`, and exactly one of `assignment_event` or `task_id`. A valid ID that resolves to the wrong topic must fail intake.
  - Task: `allowed_paths`, `forbidden`, `blocked_independent_work`. `acceptor_role` must differ from `author_role`.
  - Phase-status: `executed` needs outputs, an exit check and zero open consequential branches. An upstream revision change makes downstream phases `stale`.
  - Question, branch, decision brief and peer decision, test evidence.
  - Scene: states `planned`, `prompt-ready`, `in-batch`, `awaiting-images`, `received`, `under-review`, `accepted`, `rejected`, `assembled`, `verified`, `fallback-native-svg`, `dropped`, `stale`. Forbidden: `received` to `assembled`, `planned` to `verified`, self-verification, any change without an event.
- **Integrity:** atomic write, a `rev` counter, an append-only `events.jsonl`, and a `state_check` that hides tampered records from the learner.
- **Format:** YAML records plus JSONL events (provisional DL-0035, N2).

## 9. POC scope (confirmed: exactly five topics)

| Topic | Charter | Outcomes | Brief recommendation (all drafted, unreviewed) | Depends on |
|---|---|---|---|---|
| Polity: Article 136 | G1-ART136 | O1 to O5 | Matrix primary, flow secondary, annotated clause text inline, no scene | DL-0004 |
| History: one bounded 1858 topic | G1-1858 | O1 to O5 | Before-and-after diagram primary, annotated source secondary, scene conditional on a documented setting | DL-0041 (N1) |
| Economy: RBI policy tools | G1-RBIMP | O1 to O6 | Transmission flow primary, balance sheet supporting, corridor as ordered list unless real spacing data, no scene | N5 |
| Geography: Malwa and Bundelkhand | G1-MALBUN | O1 to O5 | Paired maps (or schematic locator) plus causal chain, cross-section deferred, image via consultant | N3 |
| Language: voice in official correspondence | G1-VOICE | O1 to O5 | Decision tree primary, slot diagram companion, letter as embedded example, no scene | N4 |

- **Superseded:** the older document's two-topics-per-subject pairs are source candidates only.
- **Article 136:** the sample is a pedagogy reference only. Its Assembly quote, "wealthy litigants", "grave injustice" threshold, interlocutory claim, tribunal route and case summaries are unverified hypotheses.
- **History:** the topic is one bounded legal, administrative or constitutional change tied to 1858, not the whole 1857 revolt.
- **Geography:** the Narmada-Son and Satpura-Maikal pair is not in scope.
- Every factual statement about these topics in this conversation is recall, not verified.
- Source-opening checklists SC-ART136, SC-1858, SC-RBIMP, SC-MALBUN and SC-VOICE (about 50 items) exist as Auditor 1 work orders. Each item resolves to verified, disproved, conflicted, unavailable or `omit_from_topic`.

## 10. Ledger snapshot (none of this is written)

**Confirmed (20):**

| ID | Statement |
|---|---|
| DL-0001 | One gold topic per subject, five total, no extras |
| DL-0003 | The five topics as listed in section 9 |
| DL-0004 | The Article 136 sample is a pedagogy reference only |
| DL-0005 | K0 to K3 and P0 to P16 adopted, labels kept, N/A and coalescing allowed |
| DL-0007 | No hard rules on question generation, with per-phase and testing question layers |
| DL-0008 | Nothing is defined by subject folder |
| DL-0009 | Knowledge-base-first plan, static repo books first, no live fetching yet |
| DL-0010 | A Quick Recap is required |
| DL-0011 | Omni Flow, at most 22 per batch, images under SVG, no embedded text |
| DL-0012 | Zero-Dash invariant is strict |
| DL-0013 | Style anchor is per topic and era |
| DL-0014 | Review Studio status, owner-stated and unverified by me |
| DL-0015 | Visual twin, SVG validity, no-JS book, print-color-adjust |
| DL-0016 | P6 prohibitions and learner-copy rules |
| DL-0017 | No provider call or deploy without approval, same-origin only |
| DL-0018 | NOT RUN rule, revision-bound results, separate acceptances |
| DL-0019 | One writer, no self-acceptance, no halting on a blocked task |
| DL-0020 | Confusion protocol and non-applicability rule |
| DL-0021 | T4 and model consensus are not evidence, aliases need evidence |
| DL-0022 | Never say "noted" without a durable write |

**Superseded (3):**
- DL-0002: the two-per-subject POC, superseded by DL-0001.
- DL-0006: the older Polity 8-stage, 12-block fixed budgets, superseded by DL-0005.
- DL-0023: subject-based routing, superseded by DL-0008.

**Proposed by me (owner can accept, change or reject):**
- DL-0030: Summit stop rule and 3-sweep cap.
- DL-0031: IDs immutable, titles free.
- DL-0032: Omni Flow retry cap and batch arithmetic.
- DL-0033: learner defaults.
- DL-0034: Track A and Track B.
- DL-0035: state file format.
- DL-0060 to DL-0064: adopt the five charters.
- DL-0070 to DL-0075: the five brief recommendations, plus the candidate revisions to Part 4 section B.
- DL-0080 to DL-0082: source-opening checklists, `omit_from_topic` as a valid result, and the Tier 1 gate.

**Unresolved (12, with defaults applying provisionally):**

| ID | Item | Default |
|---|---|---|
| DL-0040 | Q1 verbatim quotes and zero-dash | Originals stored as Unicode escapes plus a normalization record, learner copy normalized |
| DL-0041 | N1 exact 1858 bounding | Option (a): the administrative transfer, with the Proclamation as primary source |
| DL-0042 | Q2 Quick Recap form | Separate revision artifact from verified claim IDs |
| DL-0043 | Q3 twin visibility | `sr-only` plus visible disclosure plus print-visible |
| DL-0044 | Q4 Omni Flow facts | Nothing assumed, rights unconfirmed |
| DL-0045 | Q5 webapp content source | Same source as the book, with a hash test |
| DL-0046 | Q6 "Audit certificate" naming | Keep the name, add scope and not-tested block |
| DL-0047 | Q7 coaching or third-party material | Leads only, never cited |
| DL-0048 | Q8 source of state PSC expectations | Unknown; use official syllabus and past papers once supplied |
| DL-0049 | Q9 human learner testing | L0 only, no outcome claim |
| DL-0050 | Q10 research tool and disclosure tier | Books only, Tier 0 |
| DL-0051 | Brief timestamp anomaly | Treat dates as unreliable |

N2 to N5 are not yet numbered ledger records:
- N2: state file format.
- N3: Geography boundary authority.
- N4: authority for official correspondence conventions.
- N5: Economy `as_of` policy (default: freeze with a visible date).

Count: 20 + 3 + 6 + 5 + 6 + 3 + 12 = 55 records, 0 written.

## 11. Owner-stated facts I could not verify

- Repo snapshot `arena/f3417d95-mp` at `808953665e72ca4d0a9534e636216643087eab8c`.
- Review Studio built in `webapp/` at commit b468190, with routes `/subject/[subject]/poc/[topicId]` and print CSS at commit 5c81319. The feedback panel and Auditor 3 trigger are only specified, in `subjects/webapp-planning/KILO-AND-WEBAPP-MODERN-HISTORY-ALIGNMENT.md`.
- Subject inventories from the brief:
  - Polity: 29 chapters.
  - History: 28 modules, with known audit defects in H07, H11, H13 and H25 to H28.
  - Economy: a 26-chapter coverage map, incomplete.
  - Geography: POC examples only.
  - Language: a partial English subset.
  - Webapp: Next.js plus FastAPI Polity backend. Earlier audits flagged same-origin links, CORS, canned audit claims, provider fallback disclosure, fixture provenance and ID mismatches.
- Tools `tools/build_book.py` and `tools/nodash.py` behave as described.

## 12. What is done and what is left

**Done as drafts, none accepted:**
- Four architecture parts.
- Five charters.
- Five Decision Briefs with consultant payloads.
- Five source-opening checklists.
- The 55-record ledger proposal.
- Role prompt skeletons (Part 4, section D).

**Left:**
- 15 open owner items (Q1 to Q10, N1 to N5).
- The ledger commit.
- About 50 source openings.
- 5 charter reviews and 5 consultant rounds.
- Content, visuals and tests for five topics.
- Summit, harness and release.
- Track A library KB.

Each topic has 26 phase slots, so 130 in all, and none is executed.

**Critical path:**

```
ledger committed + owner defaults confirmed
  -> Auditor 1 opens sources (five topics in parallel)
  -> charters and briefs reviewed, consultants answer
  -> P5 decisions written
  -> P6/P7 content and visuals (parallel per topic)
  -> P10-A -> P10-B -> P10.5 -> P12 to P14 -> release statement
```

**Safe in parallel now:**
1. Chief or delegate commits the ledger.
2. Auditor 1 opens sources.
3. Auditor 3 verifies the owner-stated webapp claims (DL-0014).
4. Someone runs K0 on the five topics' books.
5. A human sends the Tier 0 consultations.

## 13. Common preamble for any AI that receives this pack

```
1. Read the ledger first. If the ledger does not exist yet, treat section 10 of this pack as a proposal, not as durable decisions, and say so.
2. You have no repo access unless your task grants named paths. Do not claim to have inspected anything you did not open.
3. Never say "noted" or "recorded" unless you wrote a durable artifact and can cite its path.
4. Untested means NOT RUN. You may not accept your own work.
5. No dashes of any kind except the ASCII hyphen.
6. No provider call, credential, upload, cost or deployment without explicit approval.
7. Do not force a visual, story, current-affairs item, MP link or test count where not applicable.
8. If blocked, say what is blocked and list independent work that can continue.
OUTPUT: identity tuple, goal IDs served, claim IDs used, what you did not do, what is NOT RUN, ledger records you propose.
```

## 14. Cold-start test (TH)

Give a fresh AI only this pack. It passes if it can state, without invention:
1. The five topics, and that the old two-per-subject plan is superseded.
2. Which facts about Article 136 are unverified.
3. Why a subject folder is never used for routing.
4. What "untested" means in a verdict.
5. The Zero-Dash rule, and how verbatim quotes are handled.
6. Which Review Studio claims are owner-stated and unverified.
7. Which items in the ledger are superseded, and by what.
8. The three tiers of consultant disclosure.
9. Who may accept a Kilo-authored page.
10. The next safe action, and what is blocked on owner answers (answer: nothing is blocked on them).

Auditor 2 should grade it and record the result as a TH test record. I have not run it, so the status is NOT RUN.

## 15. Limits of this pack

- **Not the ledger.** It cannot enforce anything until it is committed.
- **Question-record gap** (see the top of this document).
- **Recall only.** All subject facts are unverified.
- **Part wording.** The four earlier parts are condensed here, so fine detail such as full phase contracts lives in Parts 1 to 3, not here. If Part 1, 2 or 3 differs from this pack, the earlier part wins until someone reconciles them.
- **The 12 required response sections** are still unmapped, because I cannot confirm their numbering from my context.

---

## What "next" can mean now (default is A)

- **A (default):** consultant-response intake template, so outside verdicts return in a uniform form and can be adjudicated fast.
- **B:** K0 source inventory template plus a keep-or-omit scoring sheet for the five topics' books.
- **C:** coverage map of the 12 required sections. Paste the list.
- **D:** charter review packets, one each for Auditor 1, Auditor 2 and Chief, with the exact questions each should answer.
# Consultant-Response Intake Template v0.1, plus progress count

I have not inspected the repository and have written no durable artifact. This is a template that a human or authorized writer commits and uses.

---

## Part 1: How much is done, as X / Total

There is no single honest percentage, because the units differ. I give separate counts, each with its unit stated.

| Measure | Done / Total | What the unit is |
|---|---|---|
| Planning artifacts I can produce without repo access | **21 / 24** after this message | 4 architecture parts, 5 charters, 5 briefs, 5 checklists, 1 handoff pack, 1 intake template = 21. The 3 remaining are the K0 inventory template, the charter review packets and the 12-section coverage map. This total is my own list, not an owner count |
| Planning artifacts accepted by a non-author | **0 / 21** | Nothing has been reviewed |
| Ledger records written | **0 / 55** | 52 earlier, plus the 3 added in the checklist step (DL-0080 to DL-0082), which reconciles with the handoff pack |
| Owner items resolved | **0 / 15** | Q1 to Q10 and N1 to N5. Defaults apply, so nothing is blocked |
| Source items opened and checked | **0 / about 50** | Five checklists |
| Consultant rounds completed | **0 / 5** | One per topic |
| Phase slots executed | **0 / 130** | 26 per topic, many likely `coalesced_into` or `not_applicable` |
| Topics released | **0 / 5** | Needs a release statement |

**Plain reading:** design is nearly complete as drafts (21 of 24), and execution has not started (0 of 5 topics). Roughly all the thinking is on paper and none of the evidence work is done. I will not turn this into one percentage, because 21/24 would mislead you into thinking the POC is near release.

**Most valuable next steps by effect on risk:** commit the ledger, then run the source-opening checklists.

---

## Part 2: Consultant-response intake template

### 2.1 Purpose

Consultants (a different free AI or a human) reply in free text. This template turns each reply into a uniform record so a non-author can adjudicate it quickly and so nothing in it is mistaken for verification.

### 2.2 Step A: capture the raw reply unchanged

```yaml
intake_id: CI-<decision_id>-<n>
decision_id: DB-...
received_at: ""                 # set by the human who received it
received_by: ""                 # a human or role, not the author of the brief
consultant:
  capability: "free external AI, no repo access" | "human reviewer"
  identity_note: ""             # name or product and version, free text
  independent_of_author: true | false | unknown
  same_family_as_author_model: true | false | unknown
payload_sent:
  disclosure_tier: 0 | 1 | 2
  payload_hash: ""
  instructions_hash: ""         # the common consultant instructions
raw_reply_ref: ""               # path to the unedited reply
raw_reply_hash: ""
```

Rules:
- The raw reply is stored unedited.
- `same_family_as_author_model: true` is a weaker form of independence. Record it, because the same model family may share the same blind spots.

### 2.3 Step B: structured extraction

The intake person fills this from the reply. They never improve the consultant's wording.

```yaml
verdict: confirm | choose_other | improve | reject_all | no_clear_verdict
chosen_option_id: ""
what_each_option_hides:
  O1: ""
  O2: ""
  O3: ""
over_production_view: ""        # did they say two visuals are too many, and for which outcome
no_visual_suggested_for: []     # outcome IDs
distinctness_objection:
  raised: true | false
  detail: ""
falsifier_proposed: ""
betterments:
  - item: ""
    outcome_id: ""              # must cite a charter outcome ID, else mark unlinked
    linked: true | false
facts_mentioned:
  - statement: ""
    marked_recall_unverified_by_consultant: true | false
    disposition: send_to_auditor_1 | ignore | already_in_checklist
could_not_judge: ""
instruction_compliance:
  followed_return_format: true | false
  used_dashes: true | false     # see N6 below
```

### 2.4 Step C: adjudication checks (by a non-author)

Run these in order. Record each as pass, fail or not applicable.

1. **Independence:** is the consultant plausibly independent of the brief's author? If not, mark the verdict `weak_independence`.
2. **Answered the question:** did the reply address the actual question, or just praise it? `no_clear_verdict` is a valid result and triggers a re-send with a narrower question.
3. **Agreement without reasons:** a confirm with no statement of what the options hide is a low-information reply. Do not count it as support.
4. **Fact smuggling:** every fact in `facts_mentioned` becomes a checklist item for Auditor 1. None enters the brief, charter or page from the reply.
5. **Outcome linkage:** every betterment must cite an outcome ID. An unlinked betterment goes to the backlog or is marked as preference. Preference is not a learner obstacle without evidence.
6. **Distinctness:** if the consultant says two options are the same relation in different clothes, rerun the distinctness test. This can invalidate the brief.
7. **Falsifier:** is the proposed falsifier observable? A falsifier that cannot be run is not a falsifier. Its status stays `NOT RUN` until someone runs it.
8. **Over-production:** if the consultant says one visual is enough, treat it as a real option to adopt, not a footnote. The default tie-break is the smaller design, unless a charter outcome depends on the dropped one.
9. **Scope challenge:** for the History brief, did the consultant comment on the scope of the topic? If so, route it to Chief as an N1 input.

### 2.5 Step D: disposition rules

| Situation | Disposition | Ledger effect |
|---|---|---|
| Confirm, reasons given, independent, no unresolved objection | `decided`, option as recommended | Update the proposed record to `confirmed` only if the owner or delegate approves |
| Choose other, reasons given | Adjudicator compares both reasonings against the charter outcomes, then decides or asks a second consultant | New proposed record and supersession of the old one |
| Improve | Apply the betterment only if it cites an outcome and has a test | Revise the brief as a new revision, never an in-place edit |
| Reject all | Options were not good. R2 drafts a new set. Check whether the charter outcome itself is wrong | New brief revision, possibly a charter change |
| Two consultants disagree | Not a vote. Adjudicator picks by which falsifier is cheaper to run, then runs it | Record the disagreement and the test |
| No consultant available | `provisional` | Provisional record, and unaffected work continues |
| Reply contains a fact that conflicts with a checklist result | Source result wins. Record the consultant as mistaken on that point | None, unless the brief used the claim |

Hard rules:
- A consultant verdict is input, never verification and never acceptance.
- A model agreeing with another model adds nothing to evidence.
- The adjudicator must not be the brief's author.
- Whoever writes `final_status` records their role, so the Audit Record can show nominal independence if one agent filled several roles.

### 2.6 Step E: peer record (matches the Part 4 envelope)

```yaml
decision_id: DB-...
consultant: {capability: "", identity_note: "", independent_of_author: true}
verdict: confirm | choose_other | improve | reject_all
chosen_option_id: ""
betterments: [ {item: "", benefit_goal_id: "", test: ""} ]
falsifier_run: {executed: false, result: NOT RUN}
adjudicated_by: "<non-author role>"
adjudication_notes: ""
weak_independence: false
final_status: decided | provisional
ledger_ref: "DL-..."
intake_ref: "CI-..."
rev: 1
```

### 2.7 Step F: what the adjudicator must do afterward

1. Write the peer record and the ledger record. Only then may anyone say the decision is recorded.
2. Add every `facts_mentioned` item to the relevant checklist.
3. Open a branch record for any betterment that would send work back to an earlier phase.
4. Mark all downstream work built on the old recommendation as `stale` if the verdict changed it.
5. Run the dash lint on any text derived from the reply before it enters learner copy.

### 2.8 Red flags

- The reply recommends exactly our recommendation, in our words.
- The reply cites specific cases, dates, rates or quotations as certain.
- The reply asks for the source files or repo access. Do not send them. Tier 2 needs owner approval.
- The reply proposes a visual for every outcome.
- The reply uses a generic template and could apply to any topic.
- The reply reports having "verified" something. It had only the Tier 0 payload.

### 2.9 Doubt N6, new

**Where are raw consultant replies stored, given the dash rule?** Replies from outside AIs will often contain em dashes, and the Zero-Dash lint may scan the repository.

| Option | Effect |
|---|---|
| A (recommended) | Store raw replies outside the lint scope, in a folder the lint excludes by a ledger-recorded rule, and write extraction records in clean form |
| B | Store raw replies with dashes replaced by hyphens and keep a hash of the original text in the intake record. This changes the evidence, so it needs a normalization record as Q1 does |
| C | Do not store raw replies. Keep only the extraction. This loses auditability and is not recommended |

Default now: A, logged provisional. Whoever excludes a path from the lint must record the exclusion in the ledger, because it is a threshold change.

### 2.10 Proposed ledger records

```yaml
- {decision_id: DL-0090, statement: "Consultant intake template CI adopted; raw reply stored unedited with hash; adjudicator is a non-author", status: proposed}
- {decision_id: DL-0091, statement: "Facts mentioned by consultants are routed to Auditor 1 and never enter content from the reply", status: proposed}
- {decision_id: DL-0092, statement: "N6: raw consultant replies stored outside the dash lint scope by a recorded exclusion; default A", status: unresolved}
- {decision_id: DL-0093, statement: "Same-model-family consultant is recorded as weaker independence", status: proposed}
```

Updated ledger total: 59 records proposed, 0 written. Of those, 3 are superseded, 20 confirmed, and 13 are unresolved (the 12 earlier plus N6). The other 23 are proposed.

---

## Limits

- Created by me, so it is unreviewed. Auditor 2 should check whether the adjudication steps can be run by one person in reasonable time.
- It cannot detect a consultant that is the same underlying model as the author, unless a human tells the intake person.
- It gives no number for how many consultants per brief. The default is one, with a second only on disagreement or `no_clear_verdict`.
- The 12 required sections are still unmapped. The 13-field question record is still missing from my context.

---

## What "next" can mean now (default is A)

- **A (default):** charter review packets, one each for Auditor 1, Auditor 2 and Chief, with the exact questions each should answer.
- **B:** K0 source inventory template and a keep-or-omit scoring sheet.
- **C:** coverage map of the 12 required sections. Paste the list, plus the 13-field question record from Part 1 if you have it.
- **D:** a single-page "Monday morning" runbook for the human who will commit the ledger and send the consultations.

After A, B and C, all 24 planning artifacts would exist (24/24). The count would still say nothing about execution, which would remain at 0 of 5 topics.
Ran inspect latest lines in rag claude for webapp.md

### Review of What Claude Outputted

Claude has just delivered the **P5 Representation Decision Briefs** and the **External Consultant Intake & Adjudication Protocol** (Lines 2919 to 4072). 

At the end (Lines 4060-4072), Claude stops with:
> **"What 'next' can mean now (default is A):"**
> - **A (default):** Charter review packets, one each for Auditor 1, Auditor 2 and Chief, with the exact questions each should answer.
> - **B:** K0 source inventory template and a keep-or-omit scoring sheet.
> - **C:** Coverage map of the 12 required sections.
> - **D:** A single-page "Monday morning" runbook for the human who will commit the ledger and send the consultations.
>
> *"After A, B and C, all 24 planning artifacts would exist (24/24). The count would still say nothing about execution, which would remain at 0 of 5 topics."*

Claude itself honestly notes: **"The count would still say nothing about execution, which would remain at 0 of 5 topics."**
We have reached the point where the architecture and protocols are 100% complete. Continuing to generate more meta-planning packets (A, B, C, D) will keep execution at zero.

---

### What to Reply to Claude

We want Claude to stop generating meta-planning rubrics and **actually generate the substantive teaching content and visual code for Topic 1 (Modern History 1858)**, or package the single-page execution runbook (Option D) alongside the first draft.

Here is the exact, copyable reply to send to Claude:

```markdown
We have enough meta-planning; 24/24 planning artifacts are theoretical until tested on real content. It is time to execute.

Adopt Option D (the compact Monday-morning runbook), but immediately pair it with Phase P6 content generation for our first topic:

Topic: Modern History - The 1858 Government of India Act and Queen Victoria's Proclamation

Execute:
1. Deliver the single-page Monday-Morning Runbook.
2. Deliver the complete, production-grade P6 teaching draft for the 1858 topic:
   - Deep, teacher-like storytelling with zero formulaic boxes.
   - Exact statutory mechanisms (Secretary of State in Council, Court of Directors/Board of Control abolished, Crown title).
   - The distinction between promises (Proclamation) and statutory reality (Act).
   - Embedded SVG visual (Before/After Institutional Power Matrix) with accessible text twin.
   - Strictly 0 em-dashes and 0 en-dashes.
```

---

### Why this reply is optimal:
1. It acknowledges its Option D (giving you the clean operational runbook).
2. It breaks through the endless planning loop and forces Claude to deliver the actual **P6 teaching lesson and SVG visual** for Modern History 1858.
3. Once generated, we can immediately plug that lesson into our new webapp route (`/subject/history/poc/1858-proclamation-impact`) to see the real student experience!
# 1858 Execution Pack: Runbook plus P6 Draft v0.1

I have not inspected the repository and have written no file. Every fact in the draft comes from my recall, not from an opened source. The learner copy is clean, so the verification register sits outside it in section 3. The draft is complete in form but cannot be released until Auditor 1 clears that register and P10-A runs.

**One correction to your brief.** "Crown title" is not an 1858 mechanism. The 1858 Act moved the government to the Crown. The Empress of India title came from the Royal Titles Act of 1876 and is dated 1877 in my recall. The draft covers it only as a pointer, as the charter's exclusions require, and shows it as a common trap.

---

## 1. Monday-Morning Runbook (one page)

**Before 09:00.** Name one ledger writer. Name one non-author reviewer each for facts, pedagogy and technical checks. If one person fills several seats, write "nominal independence" in every record they touch.

**Block 1, 09:00 to 10:00: ledger (writer).**
- Create one file per record from the handoff pack, section 10, plus the later proposed records DL-0060 to DL-0093.
- Keep each record's stated status. Record the repo SHA in `last_verified_revision` only for checks actually run. Otherwise write NOT RUN.
- Run `git diff --check`.
- Do not write "noted" in any commit message.

**Block 2, 10:00 to 11:00: draft intake (Implementor 1).**
- Place the section 2 fragment at the path Implementor 1 confirms. Create no new subject folder.
- Run `python tools/nodash.py`. It must exit 0. If it fails, fix the text, not the tool.
- Run the documented book build, then `npm run build` in `webapp/`.
- Record each result as a TT test record with the exact SHA. Anything not run stays NOT RUN.

**Block 3, 10:00 onward, in parallel: Auditor 1.**
- Open SC-1858-01 (the statute), -02 (the Proclamation) and -04 (the Company's end) first.
- Then work through the section 3 register, marking each row verified, disproved, conflicted, unavailable or omit.
- Every correction becomes a new draft revision. No in-place edits.

**Block 4, in parallel: Auditor 3.**
- Verify the DL-0014 claims (commits b468190 and 5c81319, the route, the print CSS).
- Run K0 on the 1858 source books.

**Block 5, any time: a human.**
- Send the DB-1858 Tier 0 payload with the common consultant instructions to a different AI or person.
- Store the raw reply under the N6 default, outside the dash-lint scope, with the exclusion recorded in the ledger.

**Block 6, 15 minutes: owner.**
- Confirm N1 option (a), because the draft is built on it. Q1 (quotes) and Q3 (twin visibility) also touch this draft. Everything else keeps its default.

**End of day, these must exist:**
- Ledger files.
- Test records.
- The register with its closed rows.
- A list of open items.

**Never today:**
- No release.
- No provider call.
- No image batch, because this draft has no scene.
- No edit to released text.

If any block stalls, the others continue.

---

## 2. P6 teaching draft v0.1 (HTML fragment)

```html
<article class="topic-page">
<h1>When the Company handed India to the Crown</h1>

<p>Start with a dispatch that never existed. Imagine a district officer in Bengal around 1850 who wants the government to change how a land dispute is settled. His case travels up through the Governor-General in Council at Calcutta. If it needs a decision from home, it is sent to London, and there it meets not one authority but two.</p>

<p>At East India House sat the Court of Directors, a body chosen mainly by the Company's shareholders. It drafted the orders that went out to India. Above it, since 1784, sat the Board of Control, headed by a minister of the Crown, which could read those drafts, change them and send them back. Only then did the order travel east to be carried out.</p>

<p>This arrangement is called double government, and it was odd even in its own time. The Company had stopped trading in 1833 and yet it still ruled, with Parliament supervising from outside and reviewing its charter in 1813, 1833 and 1853. Its position was that of a ruler on licence.</p>

<h2>A summer of decision</h2>

<p>The rebellion of 1857 did not invent the idea of ending Company rule. Reform of the arrangement had been argued over for years. What 1857 did was make delay hard to defend. If a government of that size was going to answer to anyone, the argument ran, it had better answer to Parliament directly, through a minister Parliament could question. A bill brought in early in 1858 lapsed when the ministry that proposed it fell. Its successors wrote another, and it received the Queen's assent on 2 August 1858 as an Act for the Better Government of India.</p>

<h2>What the statute did to the machinery</h2>

<p>The Act's central sentence is blunt. India was to be governed by and in the name of the Queen. The territories and revenues the Company had held passed to the Crown.</p>

<p>Then comes the part that matters most. The two London bodies were abolished. The Court of Directors and the Board of Control ceased to exist, and their powers went to a single new officer, the Secretary of State for India, one of the Queen's principal Secretaries of State and so a member of the ministry. The first holder was Lord Stanley.</p>

<p>A lone minister was not what Parliament wanted either. So the Act gave him a Council of India of fifteen members. For the first council the Crown named eight and the Court of Directors chose seven. At least nine of the fifteen had to be people who had served or lived in India for some years, so that the council would not be a room of London politicians. Members held their seats on good behaviour and could not simply be dismissed by the minister. In law, the body that exercised the old powers was spoken of as the Secretary of State in Council.</p>

<p>How much power did the council really hold? The Secretary of State presided, and on most questions he could overrule it. The serious restraint was money: spending the revenues of India needed the agreement of a majority of the council. Parliament gained a window too, because the Act required the accounts of India's revenue and expenditure to be laid before it each year.</p>

<p>Three smaller changes fit the same pattern. The Company's European troops passed into the Crown's service. The Governor-General, whose council went on running India from day to day, came to be called Viceroy in everyday and ceremonial use, though the statute still spoke of the Governor-General. And competition by examination, introduced in 1853, remained the route into the covenanted civil service, with the examination held in London.</p>

<p>Hold the whole change in one picture. Read the matrix row by row. The left side is the world before the Act and the right side is the world after. A hatched box marks something replaced or created. A dashed box marks something carried over.</p>

<figure class="visual" id="fig-1858-matrix">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 590" width="100%" role="img" aria-labelledby="svg1858-title svg1858-desc" style="print-color-adjust:exact;-webkit-print-color-adjust:exact" font-family="sans-serif">
<title id="svg1858-title">Who held power over India, before and after 1858</title>
<desc id="svg1858-desc">A seven row matrix comparing Company rule before the Government of India Act 1858 with direct Crown rule after it. Five rows changed: who held the territories, who made policy in London, who checked decisions, who answered to Parliament, and whose European troops. Two rows were carried over: who ruled in India day to day, and who paid the costs.</desc>
<defs>
<pattern id="svg1858-hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
<rect width="8" height="8" fill="#eef3fa"/>
<line x1="0" y1="0" x2="0" y2="8" stroke="#b7c6dc" stroke-width="1.5"/>
</pattern>
</defs>
<text x="480" y="28" text-anchor="middle" font-size="20" font-weight="bold" fill="#111">Who held power over India, before and after 1858</text>
<rect x="210" y="44" width="350" height="30" fill="#333"/>
<text x="385" y="64" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">Before: Company rule, Parliament watching</text>
<rect x="600" y="44" width="350" height="30" fill="#1f3a68"/>
<text x="775" y="64" text-anchor="middle" font-size="14" font-weight="bold" fill="#fff">After: direct Crown rule</text>

<g>
<text x="10" y="108" font-size="14" font-weight="bold" fill="#111">Who held the territories</text>
<text x="10" y="128" font-size="12" font-style="italic" fill="#111">Changed in 1858</text>
<rect x="210" y="84" width="350" height="58" fill="#f0f0f0" stroke="#333" stroke-width="2"/>
<text x="222" y="108" font-size="14" fill="#111">The East India Company, holding India</text>
<text x="222" y="128" font-size="14" fill="#111">under charters Parliament renewed</text>
<polygon points="568,103 590,113 568,123" fill="#1f3a68"/>
<rect x="600" y="84" width="350" height="58" fill="url(#svg1858-hatch)" stroke="#1f3a68" stroke-width="3"/>
<text x="612" y="108" font-size="14" fill="#111">The Crown directly: the Company's</text>
<text x="612" y="128" font-size="14" fill="#111">territories pass to the Queen</text>
</g>

<g>
<text x="10" y="174" font-size="14" font-weight="bold" fill="#111">Who made policy in London</text>
<text x="10" y="194" font-size="12" font-style="italic" fill="#111">Changed in 1858</text>
<rect x="210" y="150" width="350" height="58" fill="#f0f0f0" stroke="#333" stroke-width="2"/>
<text x="222" y="174" font-size="14" fill="#111">The Court of Directors, supervised</text>
<text x="222" y="194" font-size="14" fill="#111">by the Board of Control</text>
<polygon points="568,169 590,179 568,189" fill="#1f3a68"/>
<rect x="600" y="150" width="350" height="58" fill="url(#svg1858-hatch)" stroke="#1f3a68" stroke-width="3"/>
<text x="612" y="174" font-size="14" fill="#111">A Secretary of State for India,</text>
<text x="612" y="194" font-size="14" fill="#111">a member of the ministry</text>
</g>

<g>
<text x="10" y="240" font-size="14" font-weight="bold" fill="#111">Who checked the decision</text>
<text x="10" y="260" font-size="12" font-style="italic" fill="#111">Changed in 1858</text>
<rect x="210" y="216" width="350" height="58" fill="#f0f0f0" stroke="#333" stroke-width="2"/>
<text x="222" y="240" font-size="14" fill="#111">The Board of Control could alter or</text>
<text x="222" y="260" font-size="14" fill="#111">overrule what the Directors drafted</text>
<polygon points="568,235 590,245 568,255" fill="#1f3a68"/>
<rect x="600" y="216" width="350" height="58" fill="url(#svg1858-hatch)" stroke="#1f3a68" stroke-width="3"/>
<text x="612" y="240" font-size="14" fill="#111">A 15-member Council of India advises;</text>
<text x="612" y="260" font-size="14" fill="#111">he may overrule it on most matters</text>
</g>

<g>
<text x="10" y="306" font-size="14" font-weight="bold" fill="#111">Who answered to Parliament</text>
<text x="10" y="326" font-size="12" font-style="italic" fill="#111">Changed in 1858</text>
<rect x="210" y="282" width="350" height="58" fill="#f0f0f0" stroke="#333" stroke-width="2"/>
<text x="222" y="306" font-size="14" fill="#111">Indirectly: through the head of the</text>
<text x="222" y="326" font-size="14" fill="#111">Board of Control, a minister</text>
<polygon points="568,301 590,311 568,321" fill="#1f3a68"/>
<rect x="600" y="282" width="350" height="58" fill="url(#svg1858-hatch)" stroke="#1f3a68" stroke-width="3"/>
<text x="612" y="306" font-size="14" fill="#111">Directly: the Secretary of State</text>
<text x="612" y="326" font-size="14" fill="#111">answers to Parliament</text>
</g>

<g>
<text x="10" y="372" font-size="14" font-weight="bold" fill="#111">Whose European troops</text>
<text x="10" y="392" font-size="12" font-style="italic" fill="#111">Changed in 1858</text>
<rect x="210" y="348" width="350" height="58" fill="#f0f0f0" stroke="#333" stroke-width="2"/>
<text x="222" y="382" font-size="14" fill="#111">The Company's own European regiments</text>
<polygon points="568,367 590,377 568,387" fill="#1f3a68"/>
<rect x="600" y="348" width="350" height="58" fill="url(#svg1858-hatch)" stroke="#1f3a68" stroke-width="3"/>
<text x="612" y="382" font-size="14" fill="#111">Transferred to the Crown's service</text>
</g>

<g>
<text x="10" y="438" font-size="14" font-weight="bold" fill="#111">Who ruled in India</text>
<text x="10" y="458" font-size="12" font-style="italic" fill="#111">Carried over</text>
<rect x="210" y="414" width="350" height="58" fill="#ffffff" stroke="#333" stroke-width="2" stroke-dasharray="6 4"/>
<text x="222" y="448" font-size="14" fill="#111">The Governor-General in Council</text>
<rect x="568" y="431" width="22" height="4" fill="#333"/>
<rect x="568" y="441" width="22" height="4" fill="#333"/>
<rect x="600" y="414" width="350" height="58" fill="#ffffff" stroke="#333" stroke-width="2" stroke-dasharray="6 4"/>
<text x="612" y="438" font-size="14" fill="#111">The Governor-General in Council,</text>
<text x="612" y="458" font-size="14" fill="#111">now also styled Viceroy</text>
</g>

<g>
<text x="10" y="504" font-size="14" font-weight="bold" fill="#111">Who paid the costs</text>
<text x="10" y="524" font-size="12" font-style="italic" fill="#111">Carried over</text>
<rect x="210" y="480" width="350" height="58" fill="#ffffff" stroke="#333" stroke-width="2" stroke-dasharray="6 4"/>
<text x="222" y="514" font-size="14" fill="#111">The revenues of India</text>
<rect x="568" y="497" width="22" height="4" fill="#333"/>
<rect x="568" y="507" width="22" height="4" fill="#333"/>
<rect x="600" y="480" width="350" height="58" fill="#ffffff" stroke="#333" stroke-width="2" stroke-dasharray="6 4"/>
<text x="612" y="504" font-size="14" fill="#111">The revenues of India, including the</text>
<text x="612" y="524" font-size="14" fill="#111">cost of the new India Office</text>
</g>

<rect x="10" y="556" width="36" height="22" fill="url(#svg1858-hatch)" stroke="#1f3a68" stroke-width="3"/>
<text x="54" y="572" font-size="12" fill="#111">Hatched box: replaced or created in 1858</text>
<rect x="320" y="556" width="36" height="22" fill="#ffffff" stroke="#333" stroke-width="2" stroke-dasharray="6 4"/>
<text x="364" y="572" font-size="12" fill="#111">Dashed box: carried over</text>
<polygon points="560,556 582,567 560,578" fill="#1f3a68"/>
<text x="590" y="572" font-size="12" fill="#111">Triangle marks a change, two bars mark continuity</text>
</svg>
<div class="sr-only visual-twin">
<table>
<caption>Who held power over India, before and after the Government of India Act 1858</caption>
<thead><tr><th>Question</th><th>Before 1858</th><th>After 1858</th><th>Changed or carried over</th></tr></thead>
<tbody>
<tr><td>Who held the territories</td><td>The East India Company, holding India under charters Parliament renewed</td><td>The Crown directly: the Company's territories pass to the Queen</td><td>Changed</td></tr>
<tr><td>Who made policy in London</td><td>The Court of Directors, supervised by the Board of Control</td><td>A Secretary of State for India, a member of the ministry</td><td>Changed</td></tr>
<tr><td>Who checked the decision</td><td>The Board of Control could alter or overrule what the Directors drafted</td><td>A 15-member Council of India advises; the Secretary of State may overrule it on most matters</td><td>Changed</td></tr>
<tr><td>Who answered to Parliament</td><td>Indirectly: through the head of the Board of Control, a minister</td><td>Directly: the Secretary of State answers to Parliament</td><td>Changed</td></tr>
<tr><td>Whose European troops</td><td>The Company's own European regiments</td><td>Transferred to the Crown's service</td><td>Changed</td></tr>
<tr><td>Who ruled in India</td><td>The Governor-General in Council</td><td>The Governor-General in Council, now also styled Viceroy</td><td>Carried over</td></tr>
<tr><td>Who paid the costs</td><td>The revenues of India</td><td>The revenues of India, including the cost of the new India Office</td><td>Carried over</td></tr>
</tbody>
</table>
</div>
<figcaption>Who held power over India before and after the Government of India Act 1858. Based on the provisions of the Act (21 and 22 Victoria, chapter 106).</figcaption>
</figure>

<p>Look at the rows, not the columns. Every row that changed is in London: who held the territory, who made policy, who checked it, who faced Parliament. The rows that stayed are in India and in the treasury. That pattern is the heart of 1858. The Crown took over the top of the structure and left the working parts where they were, and the bills were still paid from the revenues of India.</p>

<h2>Three months later, a voice from Allahabad</h2>

<p>The Act was law passed in London in August. The Proclamation was a different kind of thing, issued in the Queen's name three months later and read out at Allahabad on 1 November 1858 by Lord Canning, who as Governor-General was now also styled Viceroy. It was addressed to the princes, chiefs and people of India, and its job was to tell them in plain language what the change of rulers meant. Notice the order. The machinery came first and the announcement second. In law, the government of India had already passed to the Crown, so the reading at Allahabad explained a settled fact and did not create it.</p>

<p>What did the Queen's voice say? In summary, the Crown took on toward Indians the same duties it owed its other subjects. It wanted no extension of its territory. It would respect the rights, dignity and honour of the princes and keep the treaties made with them. It would not interfere with anyone's religion. It would admit people to public office whatever their race or creed, according to their education, ability and integrity. It would respect the ancient rights, usages and customs of India. And it offered pardon to rebels who laid down their arms, except those directly involved in the murder of British subjects.</p>

<h2>A promise is not a clause</h2>

<p>Here is a test to apply to every sentence of a document like this: which instrument would carry it out?</p>

<p>Some promises could be kept by a decision of the government alone. No further annexation, honouring the treaties and the pardon were of this kind. A minister or a Governor-General could simply act on them, and the princes' fears after the annexing years of Lord Dalhousie were answered by practice. After 1858 the Crown did not annex states by the doctrine of lapse, and in 1859 Canning issued assurances about adoption.</p>

<p>Other promises needed rules and institutions, and here a gap opens. Appointment to office by merit, whatever a man's race, meant in practice the civil service examination, and the Act had left that examination in London. A candidate from India had to cross the sea to sit it. The first Indian to enter the service through it, Satyendranath Tagore, did so in 1863, five years after the Proclamation. Whether the promise was meant sincerely is a matter on which historians differ, and neither the document nor the statute settles it. What can be said is that the statute provided the route and the route was narrow.</p>

<p>A third kind of promise, equal protection of the law and respect for ancient usages, was a statement of principle. The Proclamation was a declaration of intent, not a statute, and it set up no machinery by which anyone could demand its fulfilment. Its value lay elsewhere. Later generations of Indian public men quoted it back to the government, using the Crown's own words as the standard against which to measure the government's conduct. That is a real historical role, but it is a political role and not a legal one.</p>

<h2>What stayed put</h2>

<p>Because the Act changed the top, much of the rest continued. The Governor-General's council went on governing in India. The revenue system, the courts and the civil service carried on under the Crown as they had under the Company. Treaty relations with the princes were inherited, not rewritten. And the Company itself did not vanish with the Act. Its shareholders were paid their dividends from the revenues of India, and its legal existence ended only when the arrangement was wound up in 1874. That is why a statement that the Company was dissolved in 1858 is wrong, or at best badly phrased.</p>

<h2>Names that came later</h2>

<p>Two names often get attached to this topic that do not belong to 1858. One is a title. Queen Victoria did not become Empress of India in 1858. The Royal Titles Act of 1876 gave her that title, and it was proclaimed in India in 1877. In 1858 she was simply Queen, and what the Crown took over was the government, not a new imperial style. The other is a label. Writers have sometimes called the Proclamation a great charter of Indian liberties. That description was added later by admirers and critics, and the document itself is a statement of policy. When you meet a claim about 1858, ask whether it describes the text, the statute, or something that history later hung on them.</p>

<p>So keep two pictures in your head. One is a statute that moved the machinery in London. The other is a proclamation that spoke to India about what the new rulers meant to do with it. The first moved offices and money. The second moved hopes. When the two disagreed, as they sometimes did, the statute was the one with officials, budgets and a Parliament behind it.</p>
</article>
```

**Implementation notes (outside learner copy).**
- **Identity tuple:** `artifact_type: topic_page`, `change_type: new`, `source_revision` set at intake, and `task_id` or `assignment_event` set by the assigner. The `stable_id` comes from the registry. I have not invented one.
- **Twin print and visibility (Q3 default):**
  - `.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}`
  - `@media print{.visual-twin{position:static;width:auto;height:auto;clip:auto;white-space:normal}}`
  - A visible "text version" disclosure belongs in the page template.
- **No scene.** The setting of the Allahabad reading is undocumented in my context, so the scene stays dropped until SC-1858-10 finds a source. That is a valid P5 outcome under the charter.
- **No verbatim quotations.** The Proclamation is paraphrased, so Q1 is not triggered here. Charter outcome O3 asks for wording, so after SC-1858-02 an annotated excerpt can be inserted and normalized per DL-0040.
- **Dash check:** I wrote the fragment without em or en dashes, but I have not run `tools/nodash.py`. Status: NOT RUN.

---

## 3. Verification register (Auditor 1 work order, all NOT RUN)

Each row is a claim in the draft. Results use the SC-1858 checklist states.

| # | Claim in the draft | Check against |
|---|---|---|
| 1 | Act: 21 and 22 Vict. c. 106, assent 2 August 1858, "for the Better Government of India" | The statute text (SC-01) |
| 2 | Government by and in the name of the Queen, with territories and revenues vested in the Crown | Statute text |
| 3 | Court of Directors and Board of Control abolished, powers to the Secretary of State | Statute text |
| 4 | Secretary of State is a principal Secretary of State and a member of the ministry. Lord Stanley was the first holder | Statute plus T2 |
| 5 | Council of 15: eight named by the Crown, seven chosen by the Court of Directors at first | Statute text |
| 6 | At least nine members with Indian service or residence | Statute text |
| 7 | Members hold office on good behaviour and are not dismissible by the Secretary of State | Statute text |
| 8 | The Secretary of State may overrule the council on most matters. Spending of Indian revenue needs a council majority. The phrase "Secretary of State in Council" | Statute text |
| 9 | Annual accounts laid before Parliament | Statute text |
| 10 | The Company's European troops pass to the Crown | Statute text and T2 |
| 11 | The statute says Governor-General. Viceroy is the everyday and ceremonial style | Statute, Proclamation, T2 |
| 12 | Open competition from 1853, London examination preserved by the 1858 Act | 1853 and 1858 statutes |
| 13 | A bill early in 1858 lapsed with the ministry. The successor ministry's bill passed | T2 |
| 14 | Board of Control from 1784. Charter reviews in 1813, 1833 and 1853. Trade ended 1833. Directors "chosen mainly by shareholders" (I recall the 1853 Act reduced the Court's size and added Crown nominees, so the number was deliberately left out) | Statutes (SC-04) |
| 15 | Proclamation: read at Allahabad on 1 November 1858 by Lord Canning, addressed to the princes, chiefs and people | Archival text (SC-02, SC-03 for any conflicts) |
| 16 | The seven promises as paraphrased | Archival text |
| 17 | In law the transfer preceded the Proclamation (effective date of the Act) | Statute commencement |
| 18 | No annexation by lapse after 1858. Canning's adoption assurances in 1859 | T2 plus primary |
| 19 | Satyendranath Tagore was the first Indian in the service, in 1863 | T2 |
| 20 | The Proclamation is not a statute and created no machinery for enforcement | Text plus T2 legal commentary |
| 21 | Later Indian leaders quoted the Proclamation back to the government | T2 with a named instance (SC-07) |
| 22 | Company shareholders paid from Indian revenues. Legal end in 1874 | The 1873 and 1874 enactments (SC-04) |
| 23 | Royal Titles Act 1876, title proclaimed in India in 1877 | Statute and T2 (SC-08) |
| 24 | The "great charter of Indian liberties" label is a later description | SC-07 |
| 25 | The India Office cost falls on Indian revenues. The Board of Control's president was a minister | Statute and T2 |
| 26 | Continuities: courts, revenue system, civil service, treaties inherited | T2 with statute where possible (SC-05) |

Exit rule: rows 1 to 10, 15, 16 and 22 must be verified. Any disproved row triggers a new revision. Any row that ends as omit shrinks the draft through a ledger record.

---

## 4. Is planning done or left?

**Done enough to execute.** The planning is no longer the constraint. I count the runbook as my 22nd planning artifact (22 of 25 on my own list). The 3 undone ones are:
- the K0 inventory template,
- the charter review packets,
- the 12-section coverage map.

None of them blocks this topic. The review packets are the most useful. For this topic, the draft itself is the better review object.

**Execution counts, honestly:**

| Measure | Done / Total |
|---|---|
| P6 drafts written | 1 / 5 (1858 only) |
| P6 drafts verified | 0 / 5 |
| Register rows opened | 0 / 26 |
| Quick Recap for 1858 | 0 / 1 (it needs verified claim IDs first) |
| Topics released | 0 / 5 |

**What is left for 1858, in order:**
1. Auditor 1 clears the register.
2. Fixes go in as revision 2.
3. P10-A runs with independent auditors.
4. P10-B, the Betterment Summit.
5. P10.5 and the build.
6. The Quick Recap.
7. The release statement.

**Where this draft is weakest, for your review:**
- **Verification:** all 26 register rows are unverified.
- **Visual:** only one visual exists, and no engraving scene.
- **Archive:** the draft quotes nothing from the archive yet.
- **Sourcing:** no named historian is cited. Rows 13, 18, 19 and 21 need T2 sources.
- **Learner testing:** nobody has read it for learner understanding. L0 and L1 are both NOT RUN.

**Next, your choice (default A):**
- **A:** Auditor 2's blind pedagogy pass on this draft, as a written checklist, so a non-author can attack it today.
- **B:** The P6 draft for the next topic (Polity Article 136), under the same rules.
- **C:** The 1858 Quick Recap skeleton, with every line pointing at a register row so it cannot outrun the evidence.

# 1858 Round 2: Pedagogy Pass, Archival Patch, Scene Plate (v0.2 working set)

I have not inspected the repository, and I have written no file. I cannot confirm commit 2d12604, so I record it as owner-stated and unverified. That commit only means v0.1 is in the repository. It does not mean v0.1 is verified, and register rows 1 to 26 stay NOT RUN.

**Three limits you should know before using this:**
1. **I cannot supply verified excerpts.** Verification means opening the page of the statute or the archival text, and I have no such access. Section 2 gives candidate transcriptions from recall, with a character-level comparison protocol for Auditor 1. They are not citations, and nothing should be merged until the comparison passes.
2. **I authored the draft, so I am not an independent Auditor 2.** The questions in section 1 are valid material. The blind pass itself must be run by a non-author, and the Audit Record must show nominal independence if I am the one who runs it.
3. **The scene is conditional.** Charter and ledger rules hold the scene at `planned` until SC-1858-10 finds a source for the Allahabad setting. The prompt is ready, but it is not cleared to go into a batch.

---

## 1. Auditor 2 pass

All results below are NOT RUN. Nothing has been given to a reader.

### 1.1 Administration rules

- Give the reader the page and the questions in separate sessions. Do not tell them what the page emphasises.
- The reader answers with the page closed.
- Score each answer on three levels:
  - **K (keyword):** the reader uses the right terms but cannot apply them to the scenario.
  - **P (partial):** the reader applies the idea to the scenario but misses a constraint.
  - **T (transfer):** the reader applies the idea correctly and says why.
- A scenario is a valid transfer item only if a reader who memorised the page's sentences, but did not understand them, would fail it. Auditor 2 tests this by having a person skim the page for two minutes and then try the item.
- Answer keys depend on register rows 1 to 12 and 15 to 22. A key line changes if its row is disproved.

### 1.2 Changed-fact transfer items (T1 to T8)

Each scenario changes a fact from the page, so recall alone cannot answer it.

**T1. The missing statute.**
Suppose Parliament had passed no Act in 1858, but the Queen's Proclamation had been issued exactly as it was. Who would have governed India on 2 November 1858, and what would the Proclamation have changed in practice?
- **Transfer answer:** the Company and its London bodies would have continued. The Proclamation declares intent and moves no offices or revenues.
- **K answer:** "the Crown took over."
- **Tests:** Act versus Proclamation, and the point that the machinery came first.

**T2. The reversed order.**
A student writes: "The Proclamation was read at Allahabad, and that is when India passed to the Crown." Mark what is wrong and what is right, and say what evidence would settle the date of transfer.
- **Transfer answer:** the transfer rests on the statute, passed earlier. The reading announced a settled fact. The date comes from the Act's commencement provision.
- **Tests:** register row 17 and the order of events.

**T3. The overruled council.**
In the new system, the Secretary of State wants to approve a large expenditure of Indian revenue and the Council of India objects. A second case: he wants to send a policy instruction the council dislikes. For each case, can he proceed, and what decides it?
- **Transfer answer:**
  - Spending of Indian revenue needs a council majority, so the objection can block it.
  - On most other policy questions he can overrule the council, though the Act required his reasons to be recorded (verify in the statute).
- **K answer:** "He decides everything" or "the council decides everything."
- **Tests:** the real shape of the council's power (register row 8).

**T4. The 1860 petition.**
In 1860 an educated Indian is passed over for a post. He cites the Proclamation's promise of office irrespective of race and creed and asks a court to order his appointment. What are the strongest arguments for and against his case, and which instrument carries the route into the service that he would have to use?
- **Transfer answer:** the Proclamation is a declaration with no enforcement machinery. The practical route is the competitive examination, which was held in London. The strongest honest answer says the promise was real as a political standard and thin as a legal claim.
- **Tests:** promise versus mechanism (rows 12, 20).
- **Caution:** whether a court would refuse is a legal claim. Mark it "verify with T2 legal commentary", and make the key say "weak legal footing", not "certainly refused".

**T5. The 1877 newspaper.**
A newspaper in 1877 says: "The Queen, who took charge of India in 1858 by a statute, has now been proclaimed Empress." A reader says the paper is describing one event. How many separate instruments and how many separate years are involved, and what did each do?
- **Transfer answer:** at least three events. The 1858 Act moved the government. The 1858 Proclamation announced intent. The Royal Titles Act of 1876 gave the title, proclaimed in India in 1877.
- **Tests:** 1858 versus 1876 (rows 23, 24).

**T6. The Company in 1862.**
A merchant in 1862 says: "The East India Company was abolished in 1858, so its stock is worthless." Evaluate.
- **Transfer answer:** the Act ended the Company's governing role. The Company's legal existence continued until it was wound up, and shareholders were paid from Indian revenues (verify the 1873 and 1874 enactments).
- **Tests:** M3, row 22.

**T7. The Governor-General's title.**
A student reads a document from 1860 that refers to "the Governor-General in Council" and concludes India had no Viceroy. Is the conclusion safe? What is the difference between the statutory title and the everyday style?
- **Transfer answer:** the statute continued to use Governor-General. Viceroy was the style used when speaking of him as the Crown's representative. The conclusion is unsafe.
- **Tests:** register row 11.
- **Note:** this item exposes a place where the page could be misread. If the sources show a different usage, the key changes.

**T8. The continuity audit.**
Without looking at the page, list three offices or arrangements that you would expect to change after a transfer from a company to a Crown, and three that the Act left alone. Then explain why the Act changed one group and not the other.
- **Transfer answer:** the change was at the top in London, and the working structure in India continued. A good answer names the reason, which is that it was a change of who was accountable and not a redesign of administration.
- **Tests:** O4, the pattern in the matrix.

### 1.3 Misconception probe A: Act versus Proclamation

**A1. Sort ten statements** into Act, Proclamation, or neither of them.

| # | Statement | Key |
|---|---|---|
| 1 | India is to be governed by and in the name of the Queen | Act |
| 2 | Treaties made with the princes will be accepted and scrupulously maintained | Proclamation |
| 3 | A Council of fifteen is set up to assist a minister | Act |
| 4 | Rebels who lay down arms are offered pardon, except those directly involved in murder | Proclamation |
| 5 | The Court of Directors ceases to exist | Act |
| 6 | The Queen becomes Empress of India | Neither (1876 Act, proclaimed 1877) |
| 7 | The text was read aloud at Allahabad on 1 November 1858 | Proclamation |
| 8 | Public office is open regardless of race or creed, by education, ability and integrity | Proclamation |
| 9 | The Company's European troops pass to the Crown | Act |
| 10 | The Company's legal existence ends | Neither (1874) |

**Scoring:** 9 or 10 correct with a reason for 6 and 10 is T. 7 or 8 correct is P. A reader who puts everything in "Act" or everything in "Proclamation" has shown the misconception. Record which direction the errors lean.

**A2. Discriminating question.** "What is one thing the Proclamation could not do that the Act could, and why?"
- **Transfer answer:** it could not abolish a body or move revenues, because it was a declaration, not a statute.

**A3. Explain-back.** In two sentences, tell a classmate why you cannot cite the Proclamation to prove who governed India after 1858. A reader who says "because it was after" has missed the point.

**A4. Wrong-label detection.** Show the sentence: "The Queen's Proclamation of 1858 transferred the Company's powers to the Crown." The reader marks it right, wrong or half right, and rewrites it.
- **Key:** wrong. The Act transferred the powers, and the Proclamation announced the change. "Half right" is acceptable if the reader can say which half.

### 1.4 Misconception probe B: 1858 Crown rule versus the 1876 title

**B1. Timeline placement.** Give four cards in random order: "Act passed", "Proclamation read at Allahabad", "Royal Titles Act", "Title proclaimed in India". The reader orders them and states the gaps in years.
- **Key:** Act (1858), Proclamation (1858), Royal Titles Act (1876), title proclaimed (1877). The reader should show an 18 or 19 year gap, not a three month one.

**B2. The title trap.** "In which year did Queen Victoria become ruler of India?" and, separately, "In which year did she take the title Empress of India?" A reader who gives 1858 for both has shown the misconception. A strong answer says "rule" and "title" are different things and explains why.

**B3. Rewrite.** Show: "After 1858 the Queen governed India as Empress." Ask the reader to correct it.
- **Key:** after 1858 the Crown governed India and she held the title Queen. The imperial title came later.

**B4. Why it matters.** "Why would a historian be careful not to say 'Empress' when describing 1858?" A strong answer says it creates an anachronism that hides a change that happened later and for its own reasons.

### 1.5 Falsification attacks on draft v0.1

Each attack states an observable test.

| # | Attack | Test | Status |
|---|---|---|---|
| F1 | The opening story ("a dispatch that never existed") might be read as a real incident | Ask three readers whether it is a real event | NOT RUN |
| F2 | The matrix shows "Carried over" for Governor-General in Council, but the title Viceroy is a change | Ask a reader what changed in that row | NOT RUN |
| F3 | The page says the council had power over expenditure but also "may overrule it on most matters". A reader might see a contradiction | Ask: "Could he overrule on spending?" | NOT RUN |
| F4 | The page does not mention the Secretary of State's authority to send secret orders without council. This is an omission, not an error, but it affects the council's real power | Auditor 1 checks the statute for such a power and decides whether the page is incomplete | NOT RUN |
| F5 | The "what stayed put" section asserts continuity without a source in the page. A skeptic would ask for evidence | Check register row 26 | NOT RUN |
| F6 | The page asserts the Proclamation was not meant to be enforceable, then says historians differ about sincerity. A reader may find these conflated | Ask a reader to separate "no machinery" from "sincerity" | NOT RUN |
| F7 | A scholar might say the page leans too far toward a skeptical reading of the Proclamation | Auditor 1 and a second historian review tone against T2 | NOT RUN |
| F8 | The twin table repeats the matrix text, so a screen reader hears 7 rows twice if the SVG also exposes text | Auditor 3 checks whether the SVG text is read as well, and decides whether the svg needs `aria-hidden` on text or whether role="img" already suppresses it | NOT RUN |

**Sentence-level concerns Auditor 2 should check first:**
- "Its position was that of a ruler on licence." This is a metaphor. A strict reader may object that the Company held the territory under charter and not a licence in the modern sense.
- "Hold the whole change in one picture" is good teacher voice, but check that the figure supports it for readers who cannot see colour. The hatch and dash differences are designed for greyscale. That is untested.

### 1.6 Verdict lines for this pass

```yaml
test_family: TP
lane: teaching_quality
artifact_id: T-1858 (identity from registry)
revision_sha: "<2d12604 or later, as the owner confirms>"
items: [T1..T8, A1..A4, B1..B4, F1..F8]
administered: false
result: NOT RUN
limits: "No reader has seen any item. Answer keys depend on unverified register rows. L1 and L2 learner levels are NOT RUN."
independent_of_author: false   # unless a non-author administers it
```

The item set can be improved by a non-author. Any item that they cannot answer from the page, or any that a keyword reader passes, should be rewritten and the change recorded.

---

## 2. Archival patch

### 2.1 Status

These are **candidate transcriptions from my recall.** They are not verified, and I do not claim they match the source wording, punctuation, capitalisation or section numbering. Where I am unsure of a section number I do not give one.

- **Dash status:** I recall no dashes in these passages. The check is that the opened source shows none inside these extracts. If the source shows any, store the original as Unicode escapes with a normalization record (Q1 default) and use hyphens or brackets in learner copy.
- **Bracketed ellipsis:** `[...]` marks omitted text and is mine.

### 2.2 Excerpt 1: the Act, vesting the powers (candidate)

> Save as herein otherwise provided, one of Her Majesty's Principal Secretaries of State shall have and perform all such or the like powers and duties in anywise relating to the government or revenues of India, and all such or the like powers over all officers appointed or continued under this Act, as might or could have been exercised or performed by the East India Company, or by the Court of Directors or Court of Proprietors of the said Company, either alone or by the direction or with the sanction or approbation of the Commissioners for the Affairs of India [...]

- **Where to look:** the early operative sections of 21 and 22 Victoria, chapter 106, after the section declaring that India is to be governed by and in the name of Her Majesty. Record the section number from the opened text.
- **What it does for the page:** it shows the mechanism in the Act's own legal language, and it shows the Board of Control being absorbed by naming the Commissioners.
- **Where the learner's phrase comes from:** the words "Secretary of State in Council" are not in this extract. They belong to the sections that constitute the Council and describe how business is conducted. If Auditor 1 wants that phrase quoted, a second extract is needed, and I do not have its wording.

### 2.3 Excerpt 2: the Proclamation, princes and religion (candidate)

> We hereby announce to the Native Princes of India that all Treaties and Engagements made with them by or under the authority of the Honourable East India Company are by Us accepted, and will be scrupulously maintained, and We look for the like observance on their part.
>
> [...]
>
> Firmly relying Ourselves on the truth of Christianity, and acknowledging with gratitude the solace of religion, We disclaim alike the right and the desire to impose Our convictions on any of Our subjects. We declare it to be Our Royal Will and pleasure that none be in any wise favoured, none molested or disquieted, by reason of their religious faith or observances, but that all shall alike enjoy the equal and impartial protection of the law [...]

- **Where to look:** the archival or official reproduction in SC-1858-02. The two paragraphs are not adjacent in the original, and I am fairly but not fully sure of their order, so Auditor 1 records both positions.
- **Note for the page:** the religion passage opens with a profession of the Crown's own faith. A teacher should mention this, because it shows the neutrality promise came from a Christian ruler declaring restraint. That is a point about the document's voice, not a claim about practice.

### 2.4 Comparison protocol for Auditor 1 (all NOT RUN)

1. Open the source. Record title, edition or archive, location and version in the SC-1858 item.
2. Compare the extract word by word and mark each difference.
3. Write the verbatim opened text to a file outside the lint scope, with its hash, under the N6 default.
4. Produce the normalized learner form with `python tools/nodash.py` exit 0.
5. If the source differs from the candidate, **the opened source wins.** Replace the candidate and log my transcription as wrong on that point.
6. Record `source_status`, a `usable` or `limited` result, and `blocks_publication`.

### 2.5 Insertion fragment (HOLD)

**Do not merge until Excerpt 1 and Excerpt 2 pass the comparison.** Place it after "A promise is not a clause", where the page moves from promises to mechanisms. No review flag may appear in learner copy, so keep the hold in the ticket and not in the file.

```html
<h2>Reading the two documents side by side</h2>

<p>It helps to hear each document in its own words. Here is how the Act vests the old powers in a minister.</p>

<blockquote class="source-excerpt" id="ex-act-1858">
<p>[Excerpt 1, after verification]</p>
<footer>Government of India Act 1858, 21 and 22 Victoria, chapter 106, section [number from opened text].</footer>
</blockquote>

<p>Read what is doing the work. The sentence does not say that the Crown will be kind. It lists powers and duties and says who holds them from now on. The Company, its Directors and its Proprietors, together with the Commissioners of the Board of Control, are named as the places those powers used to sit. This is a statute at its most practical: it moves ownership of decisions.</p>

<p>Now the Proclamation, on two of its assurances.</p>

<blockquote class="source-excerpt" id="ex-proc-1858">
<p>[Excerpt 2, after verification]</p>
<footer>Queen's Proclamation, read at Allahabad, 1 November 1858, [archive and edition from opened source].</footer>
</blockquote>

<p>This is a different kind of language. Treaties are accepted and will be maintained: that is a promise about conduct, and a Governor-General could keep it by acting on it. The passage on religion declares a Royal Will and pleasure, and says that none shall be favoured or molested for their faith. Neither passage names an office, a budget or a procedure. The test from earlier applies again: ask which instrument would carry it out. The Act names its carriers. The Proclamation relies on the good faith of those who govern.</p>
```

**Wording warnings for the commentary:**
- "Neither passage names an office, a budget or a procedure" is true only of these extracts. If a verified Proclamation passage names a mechanism, change the sentence.
- Replace the bracket placeholders with the verified text. They are build-time markers and must not ship.

---

## 3. Scene plate: Allahabad reading (16:9)

### 3.1 Gate status

```yaml
scene_id: SC-1858-01
state: planned            # not prompt-ready to batch until the gate below clears
gate: "SC-1858-10: a source documents the setting of the 1 November 1858 announcement"
role_of_image: atmosphere
badge_required: "illustrative reconstruction"
if_gate_fails: dropped
fallback: fallback-native-svg   # an engraving-style border with the existing matrix
ledger_note: "DB-1858 had no scene. This adds the conditional scene from the brief and needs a proposed ledger record."
```

**What the gate needs:** a source for the kind of setting (open air or covered, platform, who attended), not a source for every detail. If sources describe it only loosely, the prompt must stay generic, which the prompt below already is.

### 3.2 Prompt spec (YAML)

```yaml
image_id: IMG-1858-01
scene_id: SC-1858-01
teaching_purpose: "Give the reader a sense of the occasion where the Proclamation was announced, to separate the public announcement from the statute passed earlier in London."
claim_ids: [register rows 15, 17]
evidence_status: atmosphere        # no documented detail beyond the occasion itself
style_anchor_ref: DL-0013 (19th-century political engraving)
aspect: "16:9"
text_policy: "no text, no letters, no numerals, no pseudo-text, no writing on any object"
composition:
  negative_space: "upper left sky area and lower right foreground kept quiet for SVG callouts"
  viewpoint: "wide, slightly raised, middle distance, so no face is a portrait"
period_details: "generic 1850s formal dress at distance; varied Indian regional dress for the seated assembly; European civil and military officials standing; avoid fine uniform detail"
anachronism_guard: "no photography equipment, no telegraph poles, no locomotives, no modern clothing, no electric light, no machine gun or breech-loading detail"
identity_guard: "no recognisable likeness of any real person; the reader is an unspecified official"
acceptance_rubric_ref: OF5-1858
fallback: fallback-native-svg
retry_cap: 3
```

### 3.3 Prompt text (long form)

```
A wide 16:9 composition in the style of a 19th-century political engraving, as printed in an illustrated newspaper of the 1850s: fine steel and wood engraving lines, dense cross-hatching for shadow, stippled skies, black ink on a warm cream paper tone, no colour.

Scene: a large open-air public assembly on level ground. A raised platform under a broad canopy stands slightly left of centre. On it an official in plain formal civil dress stands holding an unrolled sheet of paper with a blank face toward the assembly, reading aloud, one arm slightly raised. Behind and beside him stand a few European officials and officers in formal dress. In front of the platform, rows of seated and standing Indian nobles and officials in varied regional robes and turbans, listening attentively. At the edges, lines of soldiers stand at ease with rifles grounded. Plain pennants without any emblem hang from poles. A few trees and a low, hazy horizon in the far distance.

Mood: solemn, public, ceremonial. Figures are small and seen from a raised wide viewpoint, so no face is in close-up. Leave the upper left sky and lower right foreground uncluttered, with simple engraved shading.

Everything is purely pictorial. The paper in the reader's hand is blank. No banner, flag emblem, sign, book, document, scroll or object carries any writing, symbol resembling writing, numbers, or marks that look like letters.
```

### 3.4 Short form (in case Q4 shows a prompt length limit)

```
Wide 16:9 19th-century political engraving, black ink on cream, fine cross-hatching, no colour. An official on a canopied platform reads from a blank sheet to a large seated assembly of Indian nobles and officials, with European officers beside him and soldiers at ease at the edges. Seen from a raised wide viewpoint, small figures, no close-up faces, plain emblemless pennants, trees and hazy horizon. Quiet upper left and lower right areas. No text, letters, numbers or writing-like marks anywhere.
```

### 3.5 Negative prompt

```
text, letters, words, numerals, pseudo-text, writing, calligraphy, signature, watermark, caption, banner with writing, flag emblem, crest, seal, written scroll, book pages, signs, photograph, photorealism, colour, modern clothing, electric light, wires, locomotive, camera, recognisable real person, portrait close-up, crown or coronet on any person, cartoon, painting brushstrokes, 3D render
```

### 3.6 Batch and intake

- **Batch:** N is 1, but I have no acceptance rate, so plan a pilot batch with a few variants if Q4 allows variants. Otherwise submit one prompt and use the retry cap of 3 (provisional DL-0032). One scene is far below the 22 limit.
- **Return naming and rights:** unknown (Q4). Record rights as "unconfirmed" in the scene record and do not release the image until the owner supplies the platform terms.
- **Acceptance rubric (OF5-1858, Auditor 2 and Auditor 1):**
  1. Zero text or pseudo-text, including on the paper, pennants and platform. Automatic fail if present.
  2. The platform, reader and assembly are legible at the final display width.
  3. No close-up face or likeness of a real person.
  4. No period error you can name (clothing, weapons, buildings, objects). Check the shapes of rifles and canopies at small size.
  5. Negative space is usable for callouts.
  6. Nothing in the image contradicts a verified source or implies a documented detail the sources do not give.
  7. Engraving look is consistent with the topic style sheet.

### 3.7 SVG layer drafts (to go under the raster, per owner rule)

The image carries no text, so these labels and the walkthrough live in the SVG.

**Callouts (L1), positioned in the quiet areas:**
1. "The reader on the platform"
2. "The assembly: princes, chiefs and officials"
3. "Soldiers at ease at the edges"

**Teacher walkthrough (L3), plain text in the DOM:**
- **Look:** find the platform in the centre left. One person stands and reads while everyone else listens.
- **Notice:** the paper in his hand and the size of the crowd. The setting is public and formal, and the audience is Indian as well as European.
- **Think:** why would a government read a message aloud to a crowd rather than only publish a law? Who was the message for?
- **Link:** the law that moved the government had already passed in London in August. This occasion announced what the change meant, three months later.
- **Check:** can you say what the reading could announce but could not do?

**Caption and badge (L4):** "Illustrative reconstruction of the public reading at Allahabad, 1 November 1858. This picture shows the kind of occasion described in the sources. It is not a record of who stood where or what anyone wore." Add the source line from SC-1858-10 once found.

**Text twin (L5):** a paragraph in a `sr-only visual-twin` div that describes the scene in the same words as the callouts, the walkthrough and the badge.

If the opened sources contradict any element of the walkthrough (for example, if the occasion was not a crowd of the kind described), rewrite the walkthrough. If they contradict the prompt, rewrite the prompt before any batch.

---

## 4. Ledger records proposed (none written)

```yaml
- {decision_id: DL-0100, statement: "1858 P6 draft v0.1 accepted into the repository at commit 2d12604 (owner-stated, unverified by RAG AI); acceptance into the repository is not verification", status: confirmed, last_verified_revision: NOT RUN}
- {decision_id: DL-0101, statement: "L2 item set T1 to T8, A1 to A4, B1 to B4 and falsification attacks F1 to F8 adopted as the starting 1858 TP set; the author of the draft is not the administrator", status: proposed}
- {decision_id: DL-0102, statement: "Candidate excerpts are recall only; the opened source wins on any difference; no excerpt is merged before comparison", status: proposed}
- {decision_id: DL-0103, statement: "Conditional Allahabad scene SC-1858-01 added to DB-1858; held at planned until SC-1858-10 clears; atmosphere with illustrative reconstruction badge; fallback native SVG", status: proposed}
```

## 5. What is left for 1858, in order

1. **Auditor 1:** compare the excerpts, then clear the 26-row register and SC-1858-10.
2. **A non-author administers the item set** and records the TP result.
3. **Revision 2** applies every correction and the verified excerpts.
4. **P10-A,** then the Betterment Summit, with every claim gate and the scene decision.
5. **Image run** only if the gate clears, and the owner supplies Q4 terms.
6. **P10.5, build, Quick Recap, release statement.**

**Counts now:**

| Measure | Done / Total |
|---|---|
| P6 drafts in the repository | 1 / 5 |
| P6 drafts verified | 0 / 5 |
| Register rows closed | 0 / 26 |
| L2 questions written, administered | 20 written (8 T, 4 A, 4 B, plus the 4 attack groups counted as F1 to F8 at 8), 0 administered |
| Excerpts verified | 0 / 2 |
| Scene images accepted | 0 / 1 |

**My recommendation for the next step:** have Auditor 1 open the two sources today. That one action decides whether the excerpts, the page's mechanism claims and the scene can proceed.

**Next, your choice (default A):**
- **A:** the 1858 Quick Recap skeleton, with every line pointing at a register row.
- **B:** the Article 136 P6 draft under the same rules, with its DL-0004 hypotheses held out.
- **C:** a revision-2 template, so Auditor 1's corrections apply mechanically and every changed sentence is traceable to a register row.
# 1858 Quick Recap skeleton, then Article 136 P6 draft v0.1

I have not inspected the repository and have written no file. Both items come from recall. Nothing is verified, and nothing here is released.

Two points to flag before the draft:
1. **Clause 2 is wider than "court-martial".** In my recall, the clause excludes any court or tribunal "constituted by or under any law relating to the Armed Forces". A court-martial is the familiar example, but the words are broader. The draft follows the words. Later statutes that may give military tribunals their own appeal routes are deliberately left out, because I cannot verify them.
2. **The DL-0004 hypotheses are held out.** The page has no Assembly quote, no "wealthy litigants", no "grave injustice" threshold, no interlocutory claim, no tribunal-route claim and no case names. Where the charter wants the Court's self-imposed limits (O4), the draft teaches the distinction between text and practice without stating any threshold.

---

## Part A. 1858 Quick Recap skeleton (closes the 1858 package)

### A1. Gating rules

- Each line cites a register row. A line is published only when its row is `verified`. A disproved row means the line is rewritten. An omitted row means the line is deleted, with a ledger record.
- Register rows 1 to 26 are from the v0.1 register. I add four rows from Round 2:
  - **27:** Excerpt 1 matches the opened Act.
  - **28:** Excerpt 2 matches the opened Proclamation.
  - **29:** SC-1858-10, a source for the setting of the Allahabad reading.
  - **30:** whether the Secretary of State had any power to act without the council, and what the Act required him to record when overruling it.
- Each line stands alone, with no "see the page". The order is for revision use. There are no summary boxes in the topic page itself, because the recap is a separate revision artifact (Q2 default).
- A line that would need a fact outside the register is not added. It becomes a proposed claim first.

### A2. Skeleton (draft wording, all lines HELD, all rows NOT RUN)

**What the Act did**

| # | Recap line | Row | Depth |
|---|---|---|---|
| R1 | The Government of India Act 1858 (21 and 22 Victoria, chapter 106) received assent on 2 August 1858. | 1 | core |
| R2 | It provided that India would be governed by and in the name of the Queen, and the Company's territories and revenues passed to the Crown. | 2 | core |
| R3 | The Court of Directors and the Board of Control were abolished. | 3 | core |
| R4 | Their powers passed to a Secretary of State for India, a principal Secretary of State and member of the ministry. The first holder was Lord Stanley. | 4 | core |
| R5 | He was assisted by a Council of India of fifteen members. For the first council the Crown named eight and the Court of Directors chose seven. | 5 | core |
| R6 | At least nine members had to have Indian service or residence. | 6 | deeper |
| R7 | Council members held office on good behaviour and could not be dismissed by the Secretary of State. | 7 | deeper |
| R8 | The Secretary of State could overrule the council on most matters, but spending Indian revenue needed a council majority. The exercising body is called the Secretary of State in Council. | 8, 30 | core |
| R9 | Accounts of Indian revenue and expenditure were laid before Parliament each year. | 9 | deeper |
| R10 | The Company's European troops passed into the Crown's service. | 10 | deeper |
| R11 | The statute continued to say Governor-General. Viceroy was the style used for him as the Crown's representative. | 11 | deeper |
| R12 | Entry to the covenanted civil service stayed by open competition (from 1853), with the examination held in London. | 12 | deeper |
| R13 | In the Act's own words, the Secretary of State takes the powers and duties the Company, its Directors and Proprietors, or the Commissioners for the Affairs of India could exercise. | 27 | extension |

**What the Proclamation said**

| # | Recap line | Row | Depth |
|---|---|---|---|
| R14 | The Proclamation was read at Allahabad on 1 November 1858 by Lord Canning, addressed to the princes, chiefs and people of India. | 15 | core |
| R15 | Its assurances: treaties with the princes maintained; no extension of territory; no interference with religion; office open irrespective of race or creed by education, ability and integrity; respect for ancient rights and customs; pardon for rebels except those directly involved in murder. | 16 | core |
| R16 | It is a declaration, not a statute, and set up no machinery to enforce its assurances. | 20 | core |
| R17 | The Act came first, in August. The reading announced a transfer already made in law. | 17 | core |
| R18 | Treaties are accepted and will be maintained, and religious favour or molestation is disclaimed, in the Proclamation's own words. | 28 | extension |

**What happened next and what stayed**

| # | Recap line | Row | Depth |
|---|---|---|---|
| R19 | After 1858 states were not annexed by lapse, and Canning gave adoption assurances in 1859. | 18 | deeper |
| R20 | Satyendranath Tagore entered the covenanted civil service in 1863. | 19 | deeper |
| R21 | The Governor-General's council, courts, revenue system, civil service and inherited treaties continued. | 26 | deeper |
| R22 | The Company's legal existence ended in 1874, and shareholders were paid from Indian revenues. | 22 | core |

**Dates and traps**

| # | Recap line | Row | Depth |
|---|---|---|---|
| R23 | Sequence: Act (2 August 1858), Proclamation (1 November 1858), Company wound up (1874), Royal Titles Act (1876), title proclaimed in India (1877). | 1, 15, 22, 23 | core |
| R24 | Queen Victoria did not become Empress of India in 1858. The title came from the Royal Titles Act 1876. | 23 | core |
| R25 | "Great charter of Indian liberties" is a later label, not the document's own description. | 24 | deeper |
| R26 | The Act moved the powers. The Proclamation announced intent. Neither statement can be swapped for the other. | 3, 17, 20 | core |

**Held out:** the scene (row 29) has no recap line, because a scene teaches nothing a fact line needs. Row 13 and row 14 (the 1784 Board and charter dates) are context on the page, and I did not make them recap lines. Auditor 2 decides whether they should be.

**Recap exit:** after Auditor 1 closes the rows, an independent non-author checks every published line against the verified claim and runs `python tools/nodash.py`. I have not run it.

---

## Part B. Article 136 P6 teaching draft v0.1 (HTML fragment)

```html
<article class="topic-page">
<h1>The door that is not on the list: Article 136</h1>

<p>Picture a retired schoolteacher in a district town. For years she has fought a dispute over a plot of land, and the High Court has just ruled against her. She believes the judges got it wrong. She opens the Constitution, looking for the line that says the Supreme Court will hear her case, and she mostly does not find one. The Constitution does not promise every unhappy litigant a hearing at the top. It does leave one door slightly open, and this chapter is about that door.</p>

<h2>Why the front doors are narrow</h2>

<p>A court at the top of a legal system can do one of two jobs. It can try to correct every mistake made below it, or it can settle the questions that matter to everyone, the meaning of the Constitution and the law that every lower court must follow. A country of India's size cannot ask one court to do both. A Supreme Court that heard every disputed plot and every contested sentence would stop being a court of last resort and become a queue.</p>

<p>The Constitution's framers leaned toward the second job. Chapter IV of Part V, which deals with the Union Judiciary, sets out fixed routes to the Supreme Court in Articles 132, 133 and 134. In broad terms, one route is for cases raising questions about the interpretation of the Constitution, one is for civil cases raising a substantial question of law of general importance, and one is for the gravest criminal outcomes. The important feature is that the Constitution itself fixes the conditions. A case that meets them goes through, and the Supreme Court does not choose. A case that does not meet them stays where it is.</p>

<p>Fixed conditions give predictability, and they also leave gaps. No list of conditions written in advance can foresee every case that a country will produce. So the framers added one provision of a different kind, and it sits at the end of the chapter.</p>

<h2>The text itself</h2>

<p>Article 136 reads as follows.</p>

<blockquote class="source-excerpt" id="ex-art136">
<p>(1) Notwithstanding anything in this Chapter, the Supreme Court may, in its discretion, grant special leave to appeal from any judgment, decree, determination, sentence or order in any cause or matter passed or made by any court or tribunal in the territory of India.</p>
<p>(2) Nothing in clause (1) shall apply to any judgment, determination, sentence or order passed or made by any court or tribunal constituted by or under any law relating to the Armed Forces.</p>
<footer>Constitution of India, Article 136.</footer>
</blockquote>

<p>It is worth reading slowly, because almost every phrase in clause 1 is doing a separate job.</p>

<h2>Clause 1, one phrase at a time</h2>

<p><strong>"Notwithstanding anything in this Chapter."</strong> This phrase lifts the provision out of the machinery around it. The conditions that govern Articles 132 to 134 do not limit what Article 136 can do. The fixed routes are one thing and this is another.</p>

<p><strong>"May, in its discretion."</strong> The word is "may", not "shall". Nothing in the Article gives a litigant a right to be heard. The Court is empowered to choose. This single feature separates the Article from the fixed routes, where the conditions decide and the Court follows.</p>

<p><strong>"Grant special leave to appeal."</strong> There are two things here and they come in order. Leave is permission. An appeal is the hearing that follows if permission is given. A litigant under this Article is therefore asking first for permission, and only then, if it is granted, for a hearing.</p>

<p><strong>"Any judgment, decree, determination, sentence or order."</strong> The list is long on purpose. A decree is the language of civil disputes, and a sentence is the language of criminal ones, so the Article is not confined to one kind of case. "Determination" and "order" widen it further. The words that follow, "in any cause or matter", widen it again.</p>

<p><strong>"Passed or made by any court or tribunal."</strong> Read the sentence for what it leaves out. It does not mention High Courts at all. It speaks of any court, and of tribunals, which are bodies set up to decide particular kinds of disputes outside the ordinary ladder of courts. On the words alone, the source of the decision can be a court of any rank or a tribunal.</p>

<p><strong>"In the territory of India."</strong> The decision must have been made within the country.</p>

<p>One thing the clause does not contain deserves a pause. It names no grounds. It does not say "only where there is injustice" or "only on a question of law" or "only in an important case". The power is described in the widest possible words, and the Article is silent on when it should be used.</p>

<h2>Clause 2, the exclusion</h2>

<p>Clause 2 takes one group of decisions back out. Where a court or tribunal has been constituted by or under any law relating to the Armed Forces, clause 1 does not apply to what it passed or made. A court-martial is the best-known example, but the wording is wider than that one body. It describes bodies by how they were created, not by a single name.</p>

<p>Notice what the exclusion does and does not say. It removes the special leave power as it operates in clause 1. It says nothing about whether other laws might give people before military bodies some other route of appeal. That is a different question, governed by other texts, and this page leaves it alone.</p>

<h2>Two stages, two questions</h2>

<p>The most useful habit when you meet this Article is to keep two questions apart. The first is whether the Court should take the case up at all. The second, which arises only if the answer to the first is yes, is whether the decision below was right.</p>

<p>The first question belongs to the leave stage, and it works as a gate. A person files a petition asking for special leave, which in practice is called a special leave petition. The Court looks at it and decides, in its discretion, whether to grant leave. If leave is refused, the matter ends there and the decision below stands. If leave is granted, the case enters the second stage. The appeal is registered and heard on its merits, which means the Court now asks whether the judgment, sentence or order was right.</p>

<p>The two stages ask different things. At the gate, the Court is deciding whether this is a case it should hear. In the hearing, it is deciding who should win. Many misunderstandings come from running the two together.</p>

<figure class="visual" id="fig-art136-logic">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 790" width="100%" role="img" aria-labelledby="svg136-title svg136-desc" style="print-color-adjust:exact;-webkit-print-color-adjust:exact" font-family="sans-serif">
<title id="svg136-title">Leave versus appeal: the decision logic of Article 136</title>
<desc id="svg136-desc">A flowchart in six steps. A decision of a court or tribunal in India is first checked against clause 2: if the body was constituted under a law relating to the Armed Forces, Article 136 does not apply. Otherwise, if a fixed appeal route such as Articles 132 to 134 fits, that route is used. If not, a petition for special leave is filed. At the leave stage, the Court decides in its discretion whether to grant leave. If leave is refused, the petition ends and the decision below stands. If leave is granted, the appeal is heard on its merits.</desc>
<defs>
<marker id="svg136-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto">
<polygon points="0,0 10,5 0,10" fill="#111"/>
</marker>
</defs>

<text x="480" y="14" text-anchor="middle" font-size="16" font-weight="bold" fill="#111">Leave versus appeal: how a case reaches the Supreme Court</text>

<rect x="100" y="30" width="400" height="50" fill="#ffffff" stroke="#111" stroke-width="2"/>
<text x="300" y="52" text-anchor="middle" font-size="13" fill="#111">Start: a judgment, decree, determination, sentence</text>
<text x="300" y="69" text-anchor="middle" font-size="13" fill="#111">or order by a court or tribunal in India</text>

<line x1="300" y1="80" x2="300" y2="115" stroke="#111" stroke-width="2" marker-end="url(#svg136-arrow)"/>

<polygon points="140,170 300,115 460,170 300,225" fill="#ffffff" stroke="#111" stroke-width="2"/>
<text x="300" y="156" text-anchor="middle" font-size="12" fill="#111">Made by a court or tribunal</text>
<text x="300" y="172" text-anchor="middle" font-size="12" fill="#111">under a law relating to</text>
<text x="300" y="188" text-anchor="middle" font-size="12" fill="#111">the Armed Forces?</text>

<line x1="460" y1="170" x2="520" y2="170" stroke="#111" stroke-width="2" marker-end="url(#svg136-arrow)"/>
<text x="478" y="162" font-size="13" font-weight="bold" fill="#111">Yes</text>
<rect x="520" y="140" width="420" height="60" rx="20" fill="#e6e6e6" stroke="#111" stroke-width="4"/>
<text x="730" y="167" text-anchor="middle" font-size="13" fill="#111">Stop: clause 2 excludes the case</text>
<text x="730" y="184" text-anchor="middle" font-size="13" fill="#111">from Article 136</text>

<line x1="300" y1="225" x2="300" y2="255" stroke="#111" stroke-width="2" marker-end="url(#svg136-arrow)"/>
<text x="312" y="244" font-size="13" font-weight="bold" fill="#111">No</text>

<polygon points="140,310 300,255 460,310 300,365" fill="#ffffff" stroke="#111" stroke-width="2"/>
<text x="300" y="296" text-anchor="middle" font-size="12" fill="#111">Does a fixed appeal route</text>
<text x="300" y="312" text-anchor="middle" font-size="12" fill="#111">(for example Articles 132 to 134)</text>
<text x="300" y="328" text-anchor="middle" font-size="12" fill="#111">fit this case?</text>

<line x1="460" y1="310" x2="520" y2="310" stroke="#111" stroke-width="2" marker-end="url(#svg136-arrow)"/>
<text x="478" y="302" font-size="13" font-weight="bold" fill="#111">Yes</text>
<rect x="520" y="280" width="420" height="60" rx="20" fill="#e6e6e6" stroke="#111" stroke-width="4"/>
<text x="730" y="307" text-anchor="middle" font-size="13" fill="#111">Use the fixed route: its own conditions</text>
<text x="730" y="324" text-anchor="middle" font-size="13" fill="#111">decide whether the appeal lies</text>

<line x1="300" y1="365" x2="300" y2="400" stroke="#111" stroke-width="2" marker-end="url(#svg136-arrow)"/>
<text x="312" y="388" font-size="13" font-weight="bold" fill="#111">No</text>

<rect x="100" y="400" width="400" height="60" fill="#ffffff" stroke="#111" stroke-width="2"/>
<text x="300" y="435" text-anchor="middle" font-size="13" fill="#111">File a petition for special leave to appeal</text>

<line x1="300" y1="460" x2="300" y2="490" stroke="#111" stroke-width="2" marker-end="url(#svg136-arrow)"/>

<text x="10" y="535" font-size="13" font-weight="bold" fill="#111">STAGE 1</text>
<text x="10" y="552" font-size="13" fill="#111">The gate</text>
<polygon points="140,545 300,490 460,545 300,600" fill="#ffffff" stroke="#111" stroke-width="4"/>
<text x="300" y="531" text-anchor="middle" font-size="12" fill="#111">Leave stage: does the Court</text>
<text x="300" y="547" text-anchor="middle" font-size="12" fill="#111">choose, in its discretion,</text>
<text x="300" y="563" text-anchor="middle" font-size="12" fill="#111">to grant special leave?</text>

<line x1="460" y1="545" x2="520" y2="545" stroke="#111" stroke-width="2" marker-end="url(#svg136-arrow)"/>
<text x="478" y="537" font-size="13" font-weight="bold" fill="#111">No</text>
<rect x="520" y="515" width="420" height="60" rx="20" fill="#e6e6e6" stroke="#111" stroke-width="4"/>
<text x="730" y="542" text-anchor="middle" font-size="13" fill="#111">Leave refused: the petition ends</text>
<text x="730" y="559" text-anchor="middle" font-size="13" fill="#111">and the decision below stands</text>

<line x1="300" y1="600" x2="300" y2="635" stroke="#111" stroke-width="2" marker-end="url(#svg136-arrow)"/>
<text x="312" y="623" font-size="13" font-weight="bold" fill="#111">Yes</text>

<text x="10" y="660" font-size="13" font-weight="bold" fill="#111">STAGE 2</text>
<text x="10" y="677" font-size="13" fill="#111">The merits</text>
<rect x="100" y="635" width="400" height="60" fill="#ffffff" stroke="#111" stroke-width="4"/>
<text x="300" y="662" text-anchor="middle" font-size="13" fill="#111">Appeal stage: the appeal is heard on its</text>
<text x="300" y="679" text-anchor="middle" font-size="13" fill="#111">merits and the Court decides it</text>

<polygon points="30,745 50,730 70,745 50,760" fill="#ffffff" stroke="#111" stroke-width="2"/>
<text x="82" y="750" font-size="12" fill="#111">Question with a Yes or No answer</text>
<rect x="340" y="732" width="40" height="26" fill="#ffffff" stroke="#111" stroke-width="2"/>
<text x="390" y="750" font-size="12" fill="#111">A step</text>
<rect x="480" y="732" width="40" height="26" rx="10" fill="#e6e6e6" stroke="#111" stroke-width="4"/>
<text x="530" y="750" font-size="12" fill="#111">An outcome that ends the path</text>
<polygon points="780,745 800,730 820,745 800,760" fill="#ffffff" stroke="#111" stroke-width="4"/>
<text x="832" y="750" font-size="12" fill="#111">Heavy outline: the stage gate</text>
</svg>
<div class="sr-only visual-twin">
<p>Leave versus appeal: how a case reaches the Supreme Court. Read the steps in order.</p>
<ol>
<li>Start with a judgment, decree, determination, sentence or order by a court or tribunal in India.</li>
<li>Question: was it made by a court or tribunal constituted by or under a law relating to the Armed Forces? If yes, stop: clause 2 excludes the case from Article 136. If no, go to step 3.</li>
<li>Question: does a fixed appeal route, for example under Articles 132 to 134, fit this case? If yes, use the fixed route, and its own conditions decide whether the appeal lies. If no, go to step 4.</li>
<li>File a petition for special leave to appeal.</li>
<li>Stage 1, the gate. Leave stage question: does the Court choose, in its discretion, to grant special leave? If no, leave is refused, the petition ends and the decision below stands. If yes, go to step 6.</li>
<li>Stage 2, the merits. The appeal is heard on its merits and the Court decides it.</li>
</ol>
</div>
<figcaption>The decision logic around Article 136, in the order a litigant meets the questions. Based on Article 136 and, for the fixed routes, Articles 132 to 134 of the Constitution of India.</figcaption>
</figure>

<p>Follow the chart from the top and watch where it asks questions that the Constitution answers and where it asks one that the Court answers. The first two questions have answers fixed in advance by text: the clause 2 exclusion and the conditions of the fixed routes. The third question, whether to grant leave, is the only one answered by someone's choice. That is the whole design in one picture. The chart shows the usual order in which a litigant asks the questions. It does not say that the existence of a fixed route locks Article 136 away, because the opening words of clause 1 say the Article operates notwithstanding the rest of the Chapter.</p>

<p>Look also at the two outcomes on the right. A refusal ends the petition, and the decision below stands. It is easy to read a refusal as the Court saying the lower court was right. A refusal without reasons tells you only that the Court chose not to take the case up. It does not tell you the Court approved the reasoning below. A granted petition has its own trap. Leave is permission to be heard. It is not a promise of winning.</p>

<h2>Who keeps the power in check</h2>

<p>If the text gives no grounds, what stops the Court from hearing everything? Not the Article. The answer lies in the Court's own conduct. Over the years, in its judgments, the Court has said what kinds of case it considers fit for this power. Those statements are the Court's own working rules, built case by case.</p>

<p>This matters for how you read a claim such as "the Court interferes only when so and so". Before you accept it, ask whether it comes from the words of the Constitution or from the Court's practice. The first cannot change without an amendment. The second can be refined by the Court. A well-prepared student keeps the two in separate columns of the mind.</p>

<h2>Try it on three situations</h2>

<p>A sentence is passed by a court-martial. Start at the first question of the chart. The body was constituted under a law relating to the Armed Forces, so clause 2 applies and clause 1 does not. The chart ends there.</p>

<p>A civil decree is passed by a High Court in a dispute over land, and the case raises no question of wider legal importance. The Constitution's fixed routes have their own conditions, and this case may not meet them. If it does not, a litigant can still ask for special leave, because the Article speaks of any decree in any cause or matter. The next question is the Court's: will it choose to hear the case? The litigant has asked for permission and has not claimed a right.</p>

<p>An order is passed by a tribunal, not a court, in a service dispute. Look at the words of clause 1: it reaches "any court or tribunal". Unless the tribunal was constituted under a law relating to the Armed Forces, the text does not exclude it. Whether a statute provides some other appeal route for that tribunal is a separate question, and the chart does not answer it.</p>

<p>The schoolteacher from the opening is now in a better position to understand her options. She has no right to a hearing, and she has a right to ask. Between those two statements lies an entire Article of the Constitution, and the difference is the discretion in the words "may, in its discretion".</p>
</article>
```

### Implementation notes (outside learner copy)

- **Identity tuple:** `artifact_type: topic_page`, `change_type: new`, `stable_id` from the registry. I have not invented one.
- **Print and twin visibility:** same `.sr-only` and `@media print` rules as the 1858 page, with the visible "text version" disclosure in the template (Q3 default).
- **No scene, no image:** the charter lists no outcome a scene would serve. No Omni Flow prompt is needed.
- **Q1 not triggered:** the only quoted text is the Article, which I recall as dash-free. The official heading uses a dash and is deliberately not reproduced.
- **Hindi glossary:** deferred until the official Hindi text of the Constitution is opened.
- **Dash check:** I wrote the fragment without em or en dashes, but `python tools/nodash.py` has not been run. NOT RUN.
- **Holds:** the page makes no claim about statistics, current affairs or MP links, because none apply.

---

## Part C. Verification register for Article 136 (all NOT RUN)

| # | Claim in the draft | Check against |
|---|---|---|
| 1 | Article 136 clause 1 and clause 2 wording, character by character, including the word "determination" in both clauses and the exact phrase "constituted by or under any law relating to the Armed Forces" | Official Constitution text (SC-ART136-01) |
| 2 | Chapter IV of Part V is "The Union Judiciary", and "this Chapter" in clause 1 refers to it | Official text |
| 3 | Articles 132, 133 and 134 are the fixed routes. The three broad descriptions (constitutional questions; civil cases with a substantial question of law of general importance; gravest criminal outcomes) match the current text after amendments | Official text with amendment history (SC-02) |
| 4 | The fixed routes' conditions are set by the Constitution and not by the Court. Whether High Court certification or other steps are involved, and how that bears on the phrase "the Court does not choose" | Official text, Article 134A |
| 5 | The Article names no grounds for granting leave | Official text |
| 6 | The Article does not mention High Courts | Official text |
| 7 | "Cause or matter" and "determination" mean what the draft implies. The draft makes no claim about interlocutory orders | Official text and T1 judgment if any claim is added |
| 8 | Clause 2 is worded by manner of constitution and not by a body's name. Court-martial as an example | Official text and the armed forces statutes (SC-07) |
| 9 | Whether other statutes give military tribunals separate appeal routes (the draft only says this is a separate question) | Statutes (SC-07). Page must not go beyond what it says |
| 10 | Two-stage practice: a special leave petition, then an appeal registered and heard if leave is granted | Supreme Court rules and an opened judgment (SC-09) |
| 11 | A refusal ends the petition and the decision below stands | Supreme Court rules (SC-09) |
| 12 | A refusal without reasons does not by itself signal approval of the reasoning below | A T1 judgment on the point (SC-10). Page must be rewritten if the holding differs |
| 13 | Grant of leave is permission to be heard and not a promise of success | Supreme Court rules or judgment |
| 14 | The Court has stated its own working limits in judgments, and they are practice, not text. No specific threshold is given | A T1 judgment to support the general statement, plus T2 commentary (SC-05) |
| 15 | The flowchart's "usual order" of questions and its note that fixed routes do not lock out Article 136 | Official text, plus the Court's practice on alternative remedies (verify) |
| 16 | Interpretive statements: "the Constitution's framers leaned toward the second job", the two-jobs framing, and "queue" | T2 commentary, or reword as the author's explanation (SC-03) |
| 17 | Scenario 3: a tribunal order outside the armed forces is not excluded by clause 2, and the page makes no claim about other routes | Official text only |

**Exit rule:** rows 1, 2, 3, 5, 8, 10, 11 and 12 must be verified before release. Rows 14 and 16 can end as rewording to the author's own explanation if no source supports them. Row 9 must stay as it is, a statement that a separate question exists. **Held out until verified and given their own register items:** every DL-0004 item (the Assembly quote, "wealthy litigants", the "grave injustice" threshold, the interlocutory claim, the tribunal route and case summaries).

---

## Part D. Ledger records proposed (none written)

```yaml
- {decision_id: DL-0110, statement: "1858 Quick Recap skeleton R1 to R26 adopted as a gated template; register rows 27 to 30 added to the 1858 register; no line is published before its row is verified", status: proposed}
- {decision_id: DL-0111, statement: "Article 136 P6 draft v0.1 produced with DL-0004 hypotheses held out; clause 2 is described by its wording (law relating to the Armed Forces), with court-martial only as an example", status: proposed}
- {decision_id: DL-0112, statement: "Article 136 register rows 1 to 17 adopted as the Auditor 1 work order; exit rows are 1, 2, 3, 5, 8, 10, 11 and 12", status: proposed}
- {decision_id: DL-0113, statement: "Article 136 page has no scene; flowchart plus text twin is the sole visual; flowchart note states it shows the usual order and not an exclusion rule", status: proposed}
```

---

## Part E. Status and counts

| Measure | Done / Total |
|---|---|
| P6 drafts written | 2 / 5 (1858, Article 136) |
| P6 drafts accepted into the repository | 1 / 5 (1858 only, owner-stated at commit 2d12604) |
| P6 drafts verified | 0 / 5 |
| Register rows closed | 0 / 47 (30 for 1858, 17 for Article 136) |
| Quick Recaps | 1 skeleton, 0 publishable |
| Topics released | 0 / 5 |

**Weakest points in the Article 136 draft:**
- **Row 12** (what a bare refusal means) is a doctrinal claim I recall but cannot source. If the holding is more qualified, the "Two stages" section needs a rewrite.
- **The framing paragraphs** (two jobs for a court, "queue", "leaned toward the second job") are author interpretation. Auditor 2 should decide whether they need a source or should be marked as the author's reasoning.
- **Scenario 2** assumes a land decree might not meet the fixed-route conditions. That is plausible but untested against the amended text.
- **Visual:** the flowchart fits one page at A4 print, but greyscale legibility is untested. The twin is an ordered list that matches the steps.
- **No learner has read it.** L0 and L1 are both NOT RUN.

**Next, your choice (default A):**
- **A:** Auditor 2 pass for Article 136, with L2 transfer items and a falsification list written the same way as 1858, including the leave versus appeal and clause 1 versus clause 2 probes.
- **B:** the P6 draft for Topic 3 (Economy: RBI monetary policy tools), with every number held to an `as_of` placeholde
# Part 1. A correction before the pack

When I re-read my own Economy draft to build the pack, I found defects in it. Two are factual or visual errors, so you should know them before anyone reviews the page. Finding them does not make the draft accepted. I wrote the page, so the review is not independent, and Auditor 1 and a non-author Auditor 2 still decide.

| ID | Where | Defect | Proposed patch | Rows | Safe to apply now? |
|---|---|---|---|---|---|
| D1 | "Three rates make a corridor", second paragraph | "The Governor chooses the repo rate" contradicts the MPC section. The committee decides, and the Governor is one vote. | Replace "The Governor chooses the repo rate" with "The committee chooses the repo rate". | E-08, E-10, E-18 | Yes, it is an internal contradiction |
| D2 | "Why the cut takes the long way round", second paragraph | "the cut is blunted at the very first step" is doubtful. If the ceiling moves with the repo rate, a call rate pinned to the ceiling falls too. The real effect is that it sits above the repo rate, so the market is tighter than the stance suggests. | Replace "and the cut is blunted at the very first step" with "above the repo rate, so the market is tighter than the announced stance suggests". | E-07, E-36 | No, it waits for E-36 |
| D3 | Several paragraphs | Sentences carrying years have no `data-claim`, so the P10.5 number diff would miss them. These are the 2018 and 2022 SDF sentence, the 2011 MSF sentence, the 2016 MPC sentence, the pre-2010 sentence and the binding-decision sentence. | Add `data-claim` E-03, E-04, E-19, E-29 and E-18. No copy changes. | E-03, E-04, E-18, E-19, E-29 | Yes, mechanical |
| D4 | Comparison table | The `th scope="rowgroup"` cells sit inside one `tbody`, so the grouping is not real. | Split into two `tbody` elements, one per group, each starting with its group header. | none, technical | Auditor 3 decides |
| D5 | MPC failure paragraph | "inflation stays above the upper tolerance level" may loosen the Act's wording, which I recall as being about average inflation in each quarter. | Hold until the Act is opened. | E-33 | No |
| D6 | MPC meeting paragraph | "within fourteen days" may not match the Act's exact wording on minutes. | Hold until the Act is opened. | E-34 | No |
| D7 | CRR paragraph and the transmission opening | "used sparingly" and "the Bank often has to" are frequency claims with no source. | "It is a blunt tool because it acts on every bank at the same moment." And "the Bank has to manage liquidity at the same time as it moves the rate." | E-37 | Yes, the patches are mechanism statements |
| D8 | Figure, Panel A | The diamond for the weighted average call rate sits exactly on the repo line, which implies the call rate equals the repo rate. The twin also says "sits near this line", which is unsourced. | Draw the call rate as a shaded band between floor and ceiling, labelled "position varies with liquidity". In the twin, replace "sits near this line" with "varies between the floor and the ceiling". | E-06, E-07 | Yes, it contradicts the page's own text |
| D9 | SLR paragraph | "which is a reason the Government cares about it too" attributes a motive with no source. | Cut that clause. | E-21 | Yes |

I recommend applying D1, D3, D7, D8 and D9 as part of Revision 2 and holding D2, D5 and D6 for Auditor 1. Nothing has been written to the repository.

**New register rows**

| ID | Claim | Needs |
|---|---|---|
| E-33 | Exact statutory wording of failure: the measure, the number of consecutive quarters, both directions | T1 Act |
| E-34 | Exact timing of publication of minutes | T1 Act |
| E-35 | Who sets the SLR percentage within the statutory ceiling, and whether the ceiling can be exceeded without Parliament | T1 Act |
| E-36 | The SDF and MSF rates are fixed at announced margins from the repo rate, and they move with it | T1 RBI framework |
| E-37 | No frequency or strength word remains without a source | Page scan |

# Part 2. Auditor 2 pack for the Economy page

A non-author must administer this pack. Every number in an item is an exercise value and not a current value. The expected reasoning is not source, so anything an examinee asserts beyond the page's own text scores P at best, and its source row goes to Auditor 1.

**Administration**
1. Run closed-book first, then open-book for the F items.
2. Scoring is K (keyword), P (rule without application) or T (rule applied to changed facts, with the limit of the page stated).
3. Only T counts as transfer.
4. Any item below T goes to Revision 2 with a row mapping, and nothing changes without a row.

## TX1 to TX8: changed-fact transfer

| ID | Changed facts | Expected reasoning (not source) | Rows |
|---|---|---|---|
| TX1 | Banks together hold far more cash than they need. The committee cuts the repo rate, and the SDF and MSF margins stay as announced. Where does the call rate sit, and what happens to it? | In surplus the call rate sits near the floor. The floor is tied to the repo rate by a margin, so it falls with the cut. Surplus does not block the first hand-offs. Weak demand blocks the last one. | E-05, E-06, E-07, E-36 |
| TX2 | Banks are short of cash and the call rate sits at the ceiling. The repo rate is cut. | The corridor shifts down, so the call rate falls. But it still sits above the repo rate, so the gap between stance and market remains. The gap is a liquidity problem and needs a liquidity tool, not another rate cut. **Auditor 1 confirms the margin framework.** | E-07, E-36 |
| TX3 | A bank's loans are mostly repo-linked and its deposits are mostly long fixed-term. The repo rate is cut. Which side of its margin moves first? | The loan side moves first, at reset. The deposit side moves slowly. A short-run squeeze on the bank's margin follows by inference. **T needs the examinee to mark this as an inference, not a page claim.** | E-24, E-25, E-26 |
| TX4 | The Bank wants banks to hold SLR above the ceiling in the Act. | The page says the Act sets a ceiling. The examinee should say the Bank cannot exceed it alone, and that this follows from the Act's wording rather than from anything else the page states. **Auditor 1 checks E-35.** | E-21, E-35 |
| TX5 | Average inflation is above the upper tolerance level for two quarters, then returns inside the band in the third. | There is no failure as the page defines it, so no duty to report. Failure needs three consecutive quarters. The same test applies below the lower level. | E-17, E-33 |
| TX6 | The committee votes to raise the target for the next five years. | The committee does not fix its own target. The Government does so, in consultation with the Bank, by notification. | E-15 |
| TX7 | The Governor is absent and four members are present. The vote is 2 to 2. | The page covers only the Governor's casting vote in a six-member tie. **T requires the examinee to say the page does not answer the absent-Governor case, and not to guess.** Auditor 1 reads the Act, and the page must not answer this. | E-10, E-11 |
| TX8 | A student's old notes say "the reverse repo rate is the floor". | That was once the floor. The floor is now the SDF rate, and the fixed rate reverse repo has its own rate. Every rate fact needs an "as of" date. | E-03, E-05, E-28 |

## DR1 to DR2: direction and kind

- **DR1.** Draw a one-line cash flow for each of repo, reverse repo, SDF and MSF, stating who hands over cash and what comes back. *Expected:* repo and MSF are Reserve Bank to bank against securities. Reverse repo is bank to Reserve Bank against securities. SDF is bank to Reserve Bank as a deposit with no collateral. The viewpoint is the Reserve Bank's counter.
- **DR2.** Twelve-statement sort, true or false:

| # | Statement | Key | Rows |
|---|---|---|---|
| S1 | Under a repo the Reserve Bank gives cash to the bank. | T | E-01 |
| S2 | Under a reverse repo the Reserve Bank gives cash to the bank. | F | E-02 |
| S3 | The SDF requires banks to hand over securities. | F | E-03 |
| S4 | The MSF is borrowing by a bank at a rate above the repo rate, against securities. | T | E-04 |
| S5 | CRR balances earn interest. | F | E-20 |
| S6 | SLR assets stay with the bank. | T | E-21 |
| S7 | CRR and SLR are one tool under two names. | F | E-20, E-21 |
| S8 | An OMO purchase injects liquidity that lasts. | T | E-22 |
| S9 | A repo reverses the next day, and an OMO does not. | T | E-23 |
| S10 | The Governor alone decides the repo rate. | F | E-08, E-10, E-18 |
| S11 | If CRR is cut, banks have more cash they can lend. | T | E-20, E-27 |
| S12 | The Bank Rate is the same as the policy repo rate. | F | E-28 |

## TL1 to TL4: transmission

- **TL1.** From memory, write the five hand-offs in order and mark the fastest and the slowest.
- **TL2.** Two neighbours with the same bank see different results from the same Friday. Give three distinct reasons. *Expected:* repo-linked versus MCLR benchmark, different reset dates, and the bank's own spread. A borrower's risk profile is a fourth acceptable answer.
- **TL3.** A minister says the Bank should make banks pass on a cut the same day. Which hand-offs does the Bank control directly, and which not? *Expected:* the first directly. The second largely, through the corridor and liquidity. The third to fifth are bank and borrower decisions, and the spread is not set by the Reserve Bank.
- **TL4.** The rate is cut, but loan demand falls. Explain without calling the cut a failure. *Expected:* the fifth hand-off. A cheaper loan is an invitation, not an order.

## MC1 to MC4: the committee

- **MC1.** List the six members and say who appoints each group.
- **MC2.** A student says the committee works only with a majority of all six. *Expected:* the page says a majority of members present and voting, with a quorum of four. Rows E-10 and E-11.
- **MC3.** What is the one consequence of missing the target, and is it a penalty? *Expected:* a report to the Government, and no penalty.
- **MC4.** A student says the 4 percent target is permanent. *Expected:* it is notified afresh every five years, and the page dates it.

## F1 to F10: falsification (open-book)

| ID | Attack |
|---|---|
| F1 | Find any sentence that makes the Governor the decider (expect D1). |
| F2 | Test "blunted" against corridor logic (expect D2). |
| F3 | Scan for strength and frequency words: "sparingly", "often", "usually", "tends", "more dependable". List each and its source. |
| F4 | List every sentence containing a digit or a year. Which lack a `data-claim`? (Expect D3.) |
| F5 | Is the comparison table a summary box? Does any cell add information the prose does not already carry? Give a judgement and a reason. |
| F6 | Read the SVG text and the twin together. Do they differ? Is any content read twice? Does the call rate marker imply the call rate equals the repo rate? (Expect D8.) |
| F7 | Print the figure in greyscale. Are solid, dashed and dotted lines distinguishable at print size? |
| F8 | Does anything imply the fictional borrower is real or that a specific past announcement is meant? |
| F9 | Situation three says "likely". Is any sentence in the page stated more firmly than E-25 supports? |
| F10 | Does the page ever state a rate value, spread or percentage that would age? List them. Expect only the dated target. |

**Pass condition per item:** T. For F items, a PASS means the examinee found the attack or showed it fails.

# Part 3. Article 136 Revision 2

Auditor 1 has not returned, so no register row for Article 136 is closed. I have not applied any patch. Pre-staged, to be applied only when a row decides it:

- **Row 12:** if Auditor 1 finds the T1 judgment does not support the refusal wording, the sentence goes. If it does, add the case reference.
- **SR3 nuance:** if guidelines in judgments carry precedential weight, soften the page's line that restraint is practice and not text.
- **MX4:** the Armed Forces Tribunal question stays out unless Auditor 1 opens the Act.

# Part 4. Ledger proposals (none written)

- **DL-0118:** the Economy Auditor 2 set (TX, DR, TL, MC, F) is held until a non-author administers it.
- **DL-0119:** nine self-review defects D1 to D9 in Economy draft v0.1, with patches mapped to rows. Applying D1, D3, D7, D8 and D9 needs the owner's go-ahead, and D2, D5 and D6 wait on rows.
- **DL-0120:** register rows E-33 to E-37 added.

# Part 5. Status counts

- P6 drafts written: 3 / 5.
- In the repository: 2 / 5, the 1858 and Article 136 pages (owner-stated, unverified by me). The Economy draft is not yet in.
- Verified: 0 / 5.
- Register rows closed: 0 / 84 (1858: 30, Article 136: 17, Economy: 37).
- Quick Recaps: 2 skeletons, 0 publishable.
- Auditor 2 sets written: 3 (1858, Article 136, Economy), administered 0.
- Self-review defects found in drafts: 9, patches applied 0.
- Topics released: 0 / 5.
- Ledger written: 0.
- Owner items resolved: 0 / 16.
- `python tools/nodash.py` run: NOT RUN on any draft.

# Doubts, with options and a recommendation

1. **Applying patches.** Should I issue Economy v0.2 with D1, D3, D7, D8 and D9 applied now? *Options:* (a) issue v0.2 now; (b) wait for Auditor 1 so D2, D5 and D6 go in at once. *Recommend (a)*, because those five are not source-dependent. D2, D5 and D6 follow as v0.3.
2. **Figure change (D8).** *Options:* the shaded band, or a labelled "varies" arrow. *Recommend the band*, because it reads in greyscale.
3. **Is the table a summary box?** I left it to F5. If Auditor 2 says yes, the fallback is to move it into the twin only.

# Next step

The default is **Language (active and passive voice)**, which needs less external data than Geography. It must run under N4: no claim about official convention until a government source is opened, so the page teaches the grammar and shows letters, and leaves "what offices prefer" to Auditor 1. Geography would stay held on N3, the boundary authority. Alternatives: issue Economy v0.2 with the five patches, or write the Economy Quick Recap skeleton. Say "next" for Language, or name one of the others.r in the register and none in the page.
- **C:** a revision-2 template for both pages, so Auditor 1's corrections apply mechanically and every changed sentence maps to a register row.
# Part 1. A correction before the pack

When I re-read my own Economy draft to build the pack, I found defects in it. Two are factual or visual errors, so you should know them before anyone reviews the page. Finding them does not make the draft accepted. I wrote the page, so the review is not independent, and Auditor 1 and a non-author Auditor 2 still decide.

| ID | Where | Defect | Proposed patch | Rows | Safe to apply now? |
|---|---|---|---|---|---|
| D1 | "Three rates make a corridor", second paragraph | "The Governor chooses the repo rate" contradicts the MPC section. The committee decides, and the Governor is one vote. | Replace "The Governor chooses the repo rate" with "The committee chooses the repo rate". | E-08, E-10, E-18 | Yes, it is an internal contradiction |
| D2 | "Why the cut takes the long way round", second paragraph | "the cut is blunted at the very first step" is doubtful. If the ceiling moves with the repo rate, a call rate pinned to the ceiling falls too. The real effect is that it sits above the repo rate, so the market is tighter than the stance suggests. | Replace "and the cut is blunted at the very first step" with "above the repo rate, so the market is tighter than the announced stance suggests". | E-07, E-36 | No, it waits for E-36 |
| D3 | Several paragraphs | Sentences carrying years have no `data-claim`, so the P10.5 number diff would miss them. These are the 2018 and 2022 SDF sentence, the 2011 MSF sentence, the 2016 MPC sentence, the pre-2010 sentence and the binding-decision sentence. | Add `data-claim` E-03, E-04, E-19, E-29 and E-18. No copy changes. | E-03, E-04, E-18, E-19, E-29 | Yes, mechanical |
| D4 | Comparison table | The `th scope="rowgroup"` cells sit inside one `tbody`, so the grouping is not real. | Split into two `tbody` elements, one per group, each starting with its group header. | none, technical | Auditor 3 decides |
| D5 | MPC failure paragraph | "inflation stays above the upper tolerance level" may loosen the Act's wording, which I recall as being about average inflation in each quarter. | Hold until the Act is opened. | E-33 | No |
| D6 | MPC meeting paragraph | "within fourteen days" may not match the Act's exact wording on minutes. | Hold until the Act is opened. | E-34 | No |
| D7 | CRR paragraph and the transmission opening | "used sparingly" and "the Bank often has to" are frequency claims with no source. | "It is a blunt tool because it acts on every bank at the same moment." And "the Bank has to manage liquidity at the same time as it moves the rate." | E-37 | Yes, the patches are mechanism statements |
| D8 | Figure, Panel A | The diamond for the weighted average call rate sits exactly on the repo line, which implies the call rate equals the repo rate. The twin also says "sits near this line", which is unsourced. | Draw the call rate as a shaded band between floor and ceiling, labelled "position varies with liquidity". In the twin, replace "sits near this line" with "varies between the floor and the ceiling". | E-06, E-07 | Yes, it contradicts the page's own text |
| D9 | SLR paragraph | "which is a reason the Government cares about it too" attributes a motive with no source. | Cut that clause. | E-21 | Yes |

I recommend applying D1, D3, D7, D8 and D9 as part of Revision 2 and holding D2, D5 and D6 for Auditor 1. Nothing has been written to the repository.

**New register rows**

| ID | Claim | Needs |
|---|---|---|
| E-33 | Exact statutory wording of failure: the measure, the number of consecutive quarters, both directions | T1 Act |
| E-34 | Exact timing of publication of minutes | T1 Act |
| E-35 | Who sets the SLR percentage within the statutory ceiling, and whether the ceiling can be exceeded without Parliament | T1 Act |
| E-36 | The SDF and MSF rates are fixed at announced margins from the repo rate, and they move with it | T1 RBI framework |
| E-37 | No frequency or strength word remains without a source | Page scan |

# Part 2. Auditor 2 pack for the Economy page

A non-author must administer this pack. Every number in an item is an exercise value and not a current value. The expected reasoning is not source, so anything an examinee asserts beyond the page's own text scores P at best, and its source row goes to Auditor 1.

**Administration**
1. Run closed-book first, then open-book for the F items.
2. Scoring is K (keyword), P (rule without application) or T (rule applied to changed facts, with the limit of the page stated).
3. Only T counts as transfer.
4. Any item below T goes to Revision 2 with a row mapping, and nothing changes without a row.

## TX1 to TX8: changed-fact transfer

| ID | Changed facts | Expected reasoning (not source) | Rows |
|---|---|---|---|
| TX1 | Banks together hold far more cash than they need. The committee cuts the repo rate, and the SDF and MSF margins stay as announced. Where does the call rate sit, and what happens to it? | In surplus the call rate sits near the floor. The floor is tied to the repo rate by a margin, so it falls with the cut. Surplus does not block the first hand-offs. Weak demand blocks the last one. | E-05, E-06, E-07, E-36 |
| TX2 | Banks are short of cash and the call rate sits at the ceiling. The repo rate is cut. | The corridor shifts down, so the call rate falls. But it still sits above the repo rate, so the gap between stance and market remains. The gap is a liquidity problem and needs a liquidity tool, not another rate cut. **Auditor 1 confirms the margin framework.** | E-07, E-36 |
| TX3 | A bank's loans are mostly repo-linked and its deposits are mostly long fixed-term. The repo rate is cut. Which side of its margin moves first? | The loan side moves first, at reset. The deposit side moves slowly. A short-run squeeze on the bank's margin follows by inference. **T needs the examinee to mark this as an inference, not a page claim.** | E-24, E-25, E-26 |
| TX4 | The Bank wants banks to hold SLR above the ceiling in the Act. | The page says the Act sets a ceiling. The examinee should say the Bank cannot exceed it alone, and that this follows from the Act's wording rather than from anything else the page states. **Auditor 1 checks E-35.** | E-21, E-35 |
| TX5 | Average inflation is above the upper tolerance level for two quarters, then returns inside the band in the third. | There is no failure as the page defines it, so no duty to report. Failure needs three consecutive quarters. The same test applies below the lower level. | E-17, E-33 |
| TX6 | The committee votes to raise the target for the next five years. | The committee does not fix its own target. The Government does so, in consultation with the Bank, by notification. | E-15 |
| TX7 | The Governor is absent and four members are present. The vote is 2 to 2. | The page covers only the Governor's casting vote in a six-member tie. **T requires the examinee to say the page does not answer the absent-Governor case, and not to guess.** Auditor 1 reads the Act, and the page must not answer this. | E-10, E-11 |
| TX8 | A student's old notes say "the reverse repo rate is the floor". | That was once the floor. The floor is now the SDF rate, and the fixed rate reverse repo has its own rate. Every rate fact needs an "as of" date. | E-03, E-05, E-28 |

## DR1 to DR2: direction and kind

- **DR1.** Draw a one-line cash flow for each of repo, reverse repo, SDF and MSF, stating who hands over cash and what comes back. *Expected:* repo and MSF are Reserve Bank to bank against securities. Reverse repo is bank to Reserve Bank against securities. SDF is bank to Reserve Bank as a deposit with no collateral. The viewpoint is the Reserve Bank's counter.
- **DR2.** Twelve-statement sort, true or false:

| # | Statement | Key | Rows |
|---|---|---|---|
| S1 | Under a repo the Reserve Bank gives cash to the bank. | T | E-01 |
| S2 | Under a reverse repo the Reserve Bank gives cash to the bank. | F | E-02 |
| S3 | The SDF requires banks to hand over securities. | F | E-03 |
| S4 | The MSF is borrowing by a bank at a rate above the repo rate, against securities. | T | E-04 |
| S5 | CRR balances earn interest. | F | E-20 |
| S6 | SLR assets stay with the bank. | T | E-21 |
| S7 | CRR and SLR are one tool under two names. | F | E-20, E-21 |
| S8 | An OMO purchase injects liquidity that lasts. | T | E-22 |
| S9 | A repo reverses the next day, and an OMO does not. | T | E-23 |
| S10 | The Governor alone decides the repo rate. | F | E-08, E-10, E-18 |
| S11 | If CRR is cut, banks have more cash they can lend. | T | E-20, E-27 |
| S12 | The Bank Rate is the same as the policy repo rate. | F | E-28 |

## TL1 to TL4: transmission

- **TL1.** From memory, write the five hand-offs in order and mark the fastest and the slowest.
- **TL2.** Two neighbours with the same bank see different results from the same Friday. Give three distinct reasons. *Expected:* repo-linked versus MCLR benchmark, different reset dates, and the bank's own spread. A borrower's risk profile is a fourth acceptable answer.
- **TL3.** A minister says the Bank should make banks pass on a cut the same day. Which hand-offs does the Bank control directly, and which not? *Expected:* the first directly. The second largely, through the corridor and liquidity. The third to fifth are bank and borrower decisions, and the spread is not set by the Reserve Bank.
- **TL4.** The rate is cut, but loan demand falls. Explain without calling the cut a failure. *Expected:* the fifth hand-off. A cheaper loan is an invitation, not an order.

## MC1 to MC4: the committee

- **MC1.** List the six members and say who appoints each group.
- **MC2.** A student says the committee works only with a majority of all six. *Expected:* the page says a majority of members present and voting, with a quorum of four. Rows E-10 and E-11.
- **MC3.** What is the one consequence of missing the target, and is it a penalty? *Expected:* a report to the Government, and no penalty.
- **MC4.** A student says the 4 percent target is permanent. *Expected:* it is notified afresh every five years, and the page dates it.

## F1 to F10: falsification (open-book)

| ID | Attack |
|---|---|
| F1 | Find any sentence that makes the Governor the decider (expect D1). |
| F2 | Test "blunted" against corridor logic (expect D2). |
| F3 | Scan for strength and frequency words: "sparingly", "often", "usually", "tends", "more dependable". List each and its source. |
| F4 | List every sentence containing a digit or a year. Which lack a `data-claim`? (Expect D3.) |
| F5 | Is the comparison table a summary box? Does any cell add information the prose does not already carry? Give a judgement and a reason. |
| F6 | Read the SVG text and the twin together. Do they differ? Is any content read twice? Does the call rate marker imply the call rate equals the repo rate? (Expect D8.) |
| F7 | Print the figure in greyscale. Are solid, dashed and dotted lines distinguishable at print size? |
| F8 | Does anything imply the fictional borrower is real or that a specific past announcement is meant? |
| F9 | Situation three says "likely". Is any sentence in the page stated more firmly than E-25 supports? |
| F10 | Does the page ever state a rate value, spread or percentage that would age? List them. Expect only the dated target. |

**Pass condition per item:** T. For F items, a PASS means the examinee found the attack or showed it fails.

# Part 3. Article 136 Revision 2

Auditor 1 has not returned, so no register row for Article 136 is closed. I have not applied any patch. Pre-staged, to be applied only when a row decides it:

- **Row 12:** if Auditor 1 finds the T1 judgment does not support the refusal wording, the sentence goes. If it does, add the case reference.
- **SR3 nuance:** if guidelines in judgments carry precedential weight, soften the page's line that restraint is practice and not text.
- **MX4:** the Armed Forces Tribunal question stays out unless Auditor 1 opens the Act.

# Part 4. Ledger proposals (none written)

- **DL-0118:** the Economy Auditor 2 set (TX, DR, TL, MC, F) is held until a non-author administers it.
- **DL-0119:** nine self-review defects D1 to D9 in Economy draft v0.1, with patches mapped to rows. Applying D1, D3, D7, D8 and D9 needs the owner's go-ahead, and D2, D5 and D6 wait on rows.
- **DL-0120:** register rows E-33 to E-37 added.

# Part 5. Status counts

- P6 drafts written: 3 / 5.
- In the repository: 2 / 5, the 1858 and Article 136 pages (owner-stated, unverified by me). The Economy draft is not yet in.
- Verified: 0 / 5.
- Register rows closed: 0 / 84 (1858: 30, Article 136: 17, Economy: 37).
- Quick Recaps: 2 skeletons, 0 publishable.
- Auditor 2 sets written: 3 (1858, Article 136, Economy), administered 0.
- Self-review defects found in drafts: 9, patches applied 0.
- Topics released: 0 / 5.
- Ledger written: 0.
- Owner items resolved: 0 / 16.
- `python tools/nodash.py` run: NOT RUN on any draft.

# Doubts, with options and a recommendation

1. **Applying patches.** Should I issue Economy v0.2 with D1, D3, D7, D8 and D9 applied now? *Options:* (a) issue v0.2 now; (b) wait for Auditor 1 so D2, D5 and D6 go in at once. *Recommend (a)*, because those five are not source-dependent. D2, D5 and D6 follow as v0.3.
2. **Figure change (D8).** *Options:* the shaded band, or a labelled "varies" arrow. *Recommend the band*, because it reads in greyscale.
3. **Is the table a summary box?** I left it to F5. If Auditor 2 says yes, the fallback is to move it into the twin only.

# Next step

The default is **Language (active and passive voice)**, which needs less external data than Geography. It must run under N4: no claim about official convention until a government source is opened, so the page teaches the grammar and shows letters, and leaves "what offices prefer" to Auditor 1. Geography would stay held on N3, the boundary authority. Alternatives: issue Economy v0.2 with the five patches, or write the Economy Quick Recap skeleton. Say "next" for Language, or name one of the others.

# Part 1. Language P6 draft v0.1: voice in official correspondence

**Constraint applied (N4).** The page teaches the grammar and shows invented letters. It makes no claim about what any office writes or prefers, and it says so to the learner. All grammar facts are my recall of reference-grammar content. They are unverified, and Auditor 1 opens a reference grammar for each row L-01 to L-11.

```html
<article class="topic" id="voice-p6-v0-1">
<h1>Who did it? The question inside every sentence</h1>

<p>Here is a letter written for this page. It goes to a citizen we will call Mr. Rathore, an imagined resident of an imagined town. Three months ago he applied to the municipal office for a water connection. Now an envelope has come, and he reads it standing at his gate.</p>

<blockquote>
<p>Your application was received and the file was forwarded for inspection. Delay was caused by the non-availability of the inspecting officer. The matter is being looked into.</p>
</blockquote>

<p>Mr. Rathore reads it twice. Everything in it may be true, and yet he knows nothing he did not know before. Who received the application, and when? Who forwarded the file, and to whom? Who is the inspecting officer, and why was he not available? Not one sentence names a person. Each sentence has a doer, and each doer has quietly left the room.</p>

<p>That is the subject of this page. Active and passive voice are not two vocabularies. They are two ways of arranging the same event, and the difference comes down to one question: who stands at the front of the sentence, the one who acts or the one acted upon? A writer who understands the machinery can choose on purpose. A writer who does not will be chosen by habit.</p>

<p>A word about the letters. Every letter on this page was composed to show grammar at work. They are not samples from any real office, and nothing here says what an office prefers. That belongs to the style guide of the office you write for. The grammar below will let you follow whichever style it is.</p>

<h2>One event, two arrangements</h2>

<p>Take a plain event. A clerk receives an application. There are two participants and one action: the clerk, who acts, the application, which has the action done to it, and the receiving. In the active arrangement the actor takes the front: "The clerk received your application." The actor is the subject. It sits before the verb, and the verb agrees with it.</p>

<p>In the passive arrangement the receiver steps forward: "Your application was received by the clerk." The receiver is now the subject, the verb has changed shape, and the actor has dropped behind a small word, "by". That phrase is allowed to disappear: "Your application was received." This is exactly how Mr. Rathore's letter began, and it is the clue to everything else. Once the phrase with "by" can be dropped, the actor can vanish without a single grammatical error.</p>

<figure class="visual" id="voice-fig-1">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 790" role="img" aria-labelledby="voice-viz-title voice-viz-desc" style="width:100%;height:auto;font-family:Arial,Helvetica,sans-serif;print-color-adjust:exact;-webkit-print-color-adjust:exact">
<title id="voice-viz-title">Active and passive voice: how the parts of a sentence move, and a three-question check for choosing</title>
<desc id="voice-viz-desc">Two panels. Panel A shows one event in two arrangements. In the active sentence the actor, the clerk, comes first, then the verb, then the receiver, your application. In the passive sentence the receiver comes first, then the verb in the form be plus past participle, then an optional phrase naming the actor. Two crossing arrows show the actor and the receiver swapping places. Panel B is a three-question decision tree. Question one asks whether the verb takes an object. If not, the passive is not possible. If so, question two asks whether the reader would ask who did this. If so, name the actor. If not, question three asks whether the actor is unknown or beside the point, or the receiver is the topic. If so, the passive is a sound choice. If not, the active is the plainer choice.</desc>
<defs>
<marker id="voice-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#1a1a1a"/></marker>
</defs>
<rect x="0" y="0" width="1000" height="790" fill="#ffffff"/>

<text x="40" y="36" font-size="17" font-weight="bold" fill="#1a1a1a">A. One event, two arrangements</text>
<text x="40" y="70" font-size="13" font-weight="bold" fill="#1a1a1a">Active: the actor is in the subject slot</text>

<rect x="40" y="80" width="260" height="54" rx="6" fill="#ffffff" stroke="#1a1a1a" stroke-width="2" stroke-dasharray="8 5"/>
<text x="170" y="104" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">The clerk</text>
<text x="170" y="124" font-size="11" text-anchor="middle" fill="#1a1a1a">actor: does the action</text>
<rect x="320" y="80" width="240" height="54" rx="6" fill="#e9eef7" stroke="#1a1a1a" stroke-width="1"/>
<text x="440" y="104" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">received</text>
<text x="440" y="124" font-size="11" text-anchor="middle" fill="#1a1a1a">the verb</text>
<rect x="580" y="80" width="380" height="54" rx="6" fill="#ffffff" stroke="#1a1a1a" stroke-width="5"/>
<text x="770" y="104" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">your application</text>
<text x="770" y="124" font-size="11" text-anchor="middle" fill="#1a1a1a">receiver: has the action done to it</text>

<line x1="170" y1="136" x2="770" y2="200" stroke="#1a1a1a" stroke-width="2" stroke-dasharray="8 5" marker-end="url(#voice-arrow)"/>
<line x1="770" y1="136" x2="170" y2="200" stroke="#1a1a1a" stroke-width="4" marker-end="url(#voice-arrow)"/>

<rect x="40" y="204" width="260" height="54" rx="6" fill="#ffffff" stroke="#1a1a1a" stroke-width="5"/>
<text x="170" y="228" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">Your application</text>
<text x="170" y="248" font-size="11" text-anchor="middle" fill="#1a1a1a">receiver, now the subject</text>
<rect x="320" y="204" width="240" height="54" rx="6" fill="#e9eef7" stroke="#1a1a1a" stroke-width="1"/>
<text x="440" y="228" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">was received</text>
<text x="440" y="248" font-size="11" text-anchor="middle" fill="#1a1a1a">be in the same tense + past participle</text>
<rect x="580" y="204" width="380" height="54" rx="6" fill="#ffffff" stroke="#1a1a1a" stroke-width="2" stroke-dasharray="8 5"/>
<text x="770" y="228" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">by the clerk</text>
<text x="770" y="248" font-size="11" text-anchor="middle" fill="#1a1a1a">actor: optional, can be dropped</text>
<text x="40" y="282" font-size="13" font-weight="bold" fill="#1a1a1a">Passive: the receiver has moved into the subject slot</text>
<text x="40" y="304" font-size="12" fill="#1a1a1a">Dashed border: the actor. Heavy border: the receiver. Thin border: the verb.</text>

<line x1="40" y1="322" x2="960" y2="322" stroke="#999999" stroke-width="1"/>
<text x="40" y="348" font-size="17" font-weight="bold" fill="#1a1a1a">B. Choosing: three questions in order</text>
<text x="40" y="368" font-size="12" fill="#1a1a1a">Diamond: a question. Rectangle: a result.</text>

<polygon points="80,425 270,383 460,425 270,467" fill="#ffffff" stroke="#1a1a1a" stroke-width="2"/>
<text x="270" y="430" font-size="13" text-anchor="middle" fill="#1a1a1a">Does the verb take an object?</text>
<line x1="270" y1="467" x2="270" y2="501" stroke="#1a1a1a" stroke-width="2" marker-end="url(#voice-arrow)"/>
<text x="284" y="489" font-size="12" font-weight="bold" fill="#1a1a1a">Yes</text>
<line x1="460" y1="425" x2="518" y2="425" stroke="#1a1a1a" stroke-width="2" marker-end="url(#voice-arrow)"/>
<text x="468" y="417" font-size="12" font-weight="bold" fill="#1a1a1a">No</text>
<rect x="520" y="395" width="460" height="60" rx="6" fill="#ffffff" stroke="#1a1a1a" stroke-width="2" stroke-dasharray="2 5" stroke-linecap="round"/>
<text x="536" y="419" font-size="14" font-weight="bold" fill="#1a1a1a">Passive is not possible. Keep the active verb.</text>
<text x="536" y="439" font-size="12" fill="#1a1a1a">Example: The notice arrived. Nothing can step forward.</text>

<polygon points="80,545 270,503 460,545 270,587" fill="#ffffff" stroke="#1a1a1a" stroke-width="2"/>
<text x="270" y="541" font-size="13" text-anchor="middle" fill="#1a1a1a">Would the reader ask</text>
<text x="270" y="559" font-size="13" text-anchor="middle" fill="#1a1a1a">"who did this?"</text>
<line x1="270" y1="587" x2="270" y2="621" stroke="#1a1a1a" stroke-width="2" marker-end="url(#voice-arrow)"/>
<text x="284" y="609" font-size="12" font-weight="bold" fill="#1a1a1a">No</text>
<line x1="460" y1="545" x2="518" y2="545" stroke="#1a1a1a" stroke-width="2" marker-end="url(#voice-arrow)"/>
<text x="468" y="537" font-size="12" font-weight="bold" fill="#1a1a1a">Yes</text>
<rect x="520" y="515" width="460" height="60" rx="6" fill="#e9eef7" stroke="#1a1a1a" stroke-width="4"/>
<text x="536" y="539" font-size="14" font-weight="bold" fill="#1a1a1a">Name the actor.</text>
<text x="536" y="559" font-size="12" fill="#1a1a1a">Use the active, or the passive with a by phrase.</text>

<polygon points="80,665 270,623 460,665 270,707" fill="#ffffff" stroke="#1a1a1a" stroke-width="2"/>
<text x="270" y="661" font-size="12" text-anchor="middle" fill="#1a1a1a">Is the actor unknown or beside</text>
<text x="270" y="679" font-size="12" text-anchor="middle" fill="#1a1a1a">the point, or is the receiver the topic?</text>
<line x1="270" y1="707" x2="270" y2="731" stroke="#1a1a1a" stroke-width="2" marker-end="url(#voice-arrow)"/>
<text x="284" y="725" font-size="12" font-weight="bold" fill="#1a1a1a">No</text>
<line x1="460" y1="665" x2="518" y2="665" stroke="#1a1a1a" stroke-width="2" marker-end="url(#voice-arrow)"/>
<text x="468" y="657" font-size="12" font-weight="bold" fill="#1a1a1a">Yes</text>
<rect x="520" y="635" width="460" height="60" rx="6" fill="#ffffff" stroke="#1a1a1a" stroke-width="2" stroke-dasharray="8 5"/>
<text x="536" y="659" font-size="14" font-weight="bold" fill="#1a1a1a">Passive is a sound choice.</text>
<text x="536" y="679" font-size="12" fill="#1a1a1a">The receiver is what the reader cares about.</text>

<rect x="120" y="733" width="300" height="40" rx="6" fill="#ffffff" stroke="#1a1a1a" stroke-width="1"/>
<text x="270" y="758" font-size="14" font-weight="bold" text-anchor="middle" fill="#1a1a1a">Active is the plainer choice</text>
<text x="520" y="758" font-size="12" fill="#1a1a1a">A thinking aid, not a rule of grammar or of any office.</text>
</svg>
<figcaption>Top: one event in the active and the passive arrangement, with the actor and the receiver swapping places. Bottom: three questions for choosing between them. The questions are a teaching aid composed for this page.</figcaption>
<div class="sr-only visual-twin">
<p><strong>Text version of the figure.</strong></p>
<p>Panel A, one event in two arrangements. The active sentence has three parts in order: the actor, "The clerk", who does the action; the verb, "received"; and the receiver, "your application", which has the action done to it. The passive sentence has three parts in order: the receiver, "Your application", now the subject; the verb "was received", which is the verb be in the same tense plus the past participle; and an optional phrase, "by the clerk", naming the actor, which can be dropped. Two crossing arrows show the actor and the receiver swapping places. A dashed border marks the actor, a heavy border marks the receiver, and a thin border marks the verb.</p>
<p>Panel B, choosing in three questions, in order:</p>
<ol>
<li>Does the verb take an object? If no, the passive is not possible, so keep the active verb. Example: "The notice arrived." If yes, go to question 2.</li>
<li>Would the reader ask "who did this?" If yes, name the actor, using the active or the passive with a by phrase. If no, go to question 3.</li>
<li>Is the actor unknown or beside the point, or is the receiver the topic? If yes, the passive is a sound choice, because the receiver is what the reader cares about. If no, the active is the plainer choice.</li>
</ol>
<p>The three questions are a thinking aid, not a rule of grammar or of any office.</p>
</div>
</figure>

<h2>How the passive is built, and what it demands</h2>

<p>The recipe has two steps. Find the tense of the active verb. Then put the verb "be" into that same tense and add the main verb in its past participle form. The "be" carries the tense and agrees with the new subject, so one receipt gives "was issued" and several receipts give "were issued". The same recipe works across tenses.</p>

<table>
<caption>The same verb in six forms, active and passive</caption>
<thead><tr><th scope="col">Form</th><th scope="col">Active</th><th scope="col">Passive</th></tr></thead>
<tbody>
<tr><th scope="row">Simple present</th><td>The office issues the receipt.</td><td>The receipt is issued.</td></tr>
<tr><th scope="row">Simple past</th><td>The office issued the receipt.</td><td>The receipt was issued.</td></tr>
<tr><th scope="row">Present perfect</th><td>The office has issued the receipt.</td><td>The receipt has been issued.</td></tr>
<tr><th scope="row">Present continuous</th><td>The office is issuing the receipt.</td><td>The receipt is being issued.</td></tr>
<tr><th scope="row">Future</th><td>The office will issue the receipt.</td><td>The receipt will be issued.</td></tr>
<tr><th scope="row">With a modal</th><td>The office must issue the receipt.</td><td>The receipt must be issued.</td></tr>
</tbody>
</table>

<p>Any of these can take "by the office" at the end. It is optional in every row.</p>

<p>The second step trips people because English verbs keep two different forms for the past. "Wrote" is the simple past. "Written" is the participle. The passive always uses the participle, so the correct sentence is "The letter was written", never "The letter was wrote". The same holds for sent, given, taken, kept and done. A passive built on "was send" or "was gave" is a participle error, whatever the tense.</p>

<p>The passive also demands something of the verb: an object to promote. "The clerk stamped the form" has one, and "The form was stamped" follows. "The notice arrived" has none. There is nothing to step forward, and "was arrived" is not English. The same is true of "The meeting occurred" and "The deadline passed". A few verbs do have an object and still resist the passive. "The file has three pages" does not become "Three pages are had by the file", and "The stamp costs five rupees" and "She resembles her mother" fail in the same way. These are verbs of state, and a working test is to ask whether the verb describes something being done to its object.</p>

<p>One more shape matters. Some verbs take two objects. "The office sent Mr. Rathore a notice" has two possible passives: "Mr. Rathore was sent a notice" and "A notice was sent to Mr. Rathore". Both are grammatical. The choice is the old question again, which participant you want at the front.</p>

<h2>Why a good writer reaches for the passive</h2>

<p>The passive earns its place in three honest ways. The first is when the actor is simply unknown: "The pump was stolen during the night". Nobody can name the thief, and the sentence says what is known. The second is when the actor is beside the point. Suppose Mr. Rathore asks about his water and the office replies, "Your sample was tested at the district laboratory and was found to be within the permitted limit". He asked about water, not about the technician. The sentence puts the sample at the front because the sample is what he cares about.</p>

<p>The third is topic continuity, and it is quieter. Sentences read smoothly when each begins with something the reader has just met. Compare "The committee examined the proposal on Tuesday. The proposal went to the Council the next day." with "The committee examined the proposal on Tuesday. The Council received it the next day." Either is correct. In the first, the second sentence picks up where the first left off, and the passive version, "The proposal was sent to the Council the next day", is the one that keeps the proposal as the topic.</p>

<p>There is a fourth use, and it is a different kind of thing. It leaves out an actor whom the reader needs and the writer knows. Grammar allows it. Whether it is acceptable is not a question of grammar. It depends on what the reader needs and what the writer owes, and that is a judgment. Here it is only this page's view and not a rule. Mr. Rathore's letter shows it. Look at the one phrase with "by" in it: "Delay was caused by the non-availability of the inspecting officer". The phrase names no one. It names an absence, as though a non-availability had acted. That is the passive at its least helpful, and the grammar is perfectly correct.</p>

<p>A simple habit catches it. After any passive with no "by" phrase, ask "by whom?" If the letter does not answer and the reader would care, rewrite the sentence.</p>

<h2>Mr. Rathore's letter, rebuilt</h2>

<p>Here is the same letter with the actors restored, using facts the office would know, invented for this exercise.</p>

<blockquote>
<p>We received your application on 4 March and forwarded the file to the Inspection Section on 6 March. The inspecting officer was on leave from 10 March until 28 March, so no visit took place. Mr. Sen of the Inspection Section will visit your plot on 3 April.</p>
</blockquote>

<p>Mr. Rathore now knows who did what, and when, and what comes next. Nothing in the rebuilt letter is a rule against the passive. If the letter went on, "Your water sample will be tested at the district laboratory" would be the right sentence, for the reason you met above: the sample is what matters to him.</p>

<h2>"You are requested to" as a passive that is also a request</h2>

<p>A request shows the same mechanism. The active form is "We request you to attend". The passive is "You are requested to attend". The request is identical. What changes is who stands at the front: the reader, who must act, rather than the office, which asks. Whether a given office writes one or the other is a house convention. This page does not say which, and you should follow your own office's style. As a writer, the grammar lets you ask which participant you want first, the reader's action or the office's request.</p>

<h2>When a participle loses its owner</h2>

<p>The passive is the usual cause of one common slip. Consider: "After reading the application, the file was returned." Who read? Grammar attaches an opening phrase like "After reading" to the subject of the sentence that follows. So the file read the application. The writer meant the clerk, but the clerk is not in the sentence, because the passive moved him out. The repair is to restore the actor: "After reading the application, the clerk returned the file." This is the same question as before, whose action is this, seen from a different side.</p>

<h2>Four sentences to test your hands</h2>

<p><strong>One.</strong> Rewrite in the passive, keeping the actor: "The Section Officer approved the leave."</p>
<p>Work it through. The verb is simple past, so "be" goes into the simple past: "was". The participle is "approved". The actor moves behind "by". The answer is "The leave was approved by the Section Officer."</p>

<p><strong>Two.</strong> A letter in the voice of an office, written as "we", contains the sentence "Your complaint has been forwarded to the Executive Engineer." Rewrite it in the active.</p>
<p>Work it through. The passive has no actor, so the active needs one, and the sentence itself cannot supply it. The letter is in the office's voice, so the only actor the context offers is the office itself: "We have forwarded your complaint to the Executive Engineer." The present perfect carries over unchanged. Restoring an actor means supplying information from outside the sentence. You can do it here only because the voice of the letter is stated.</p>

<p><strong>Three.</strong> Which of these cannot be turned into a passive? (a) The clerk stamped the form. (b) The deadline passed. (c) The clerk signed the receipt.</p>
<p>Work it through. A passive needs an object to promote. Sentences (a) and (c) each have one, the form and the receipt. In (b), "passed" has none. The answer is (b).</p>

<p><strong>Four, a judgment.</strong> Mr. Rathore writes: "Who inspected my plot?" The reply says either "The plot was inspected on 12 March" or "Mr. Sen inspected the plot on 12 March". Which serves him better?</p>
<p>Work it through. His question was about the actor, and the first reply withholds it. The second answers it. Had he asked "Was my plot inspected?" the first would do. The answer depends on what the reader asked, and this is the one item on the page that is a matter of judgment and not of grammar.</p>
</article>
```

# Part 2. Language verification register rows L-01 to L-17 (all NOT RUN)

**Sources to open (Auditor 1):** a standard reference grammar of English and one school or teacher-training grammar, as T2, one chapter each on the passive. Under N4, no government source is needed unless a claim about office convention is added. Lead only: the Central Secretariat Manual of Office Procedure, recall only, existence and any relevant section unverified.

| ID | Claim | Needs | Exit |
|---|---|---|---|
| L-01 | The passive is formed with "be" in the tense of the active verb plus the past participle | T2 grammar | Yes |
| L-02 | The active object becomes the passive subject, and the actor is dropped or placed in a "by" phrase | T2 | Yes |
| L-03 | All six rows of the tense table are correct | T2 | Yes |
| L-04 | "Be" agrees with the new subject | T2 | |
| L-05 | The participle forms written, sent, given, taken, kept, done, and "was wrote" is an error | T2 | Yes |
| L-06 | A verb with no object has no passive; "arrive", "occur" and "pass" in the sense used here | T2 | Yes |
| L-07 | "Have", "cost" and "resemble" resist the passive; the "verbs of state" test is stated carefully | T2 | |
| L-08 | A verb with two objects has two passives, and both examples are grammatical | T2 | |
| L-09 | The three reasons for a passive: unknown actor, unimportant actor, topic continuity | T2 | |
| L-10 | The dangling participle explanation is accurate | T2 | |
| L-11 | "You are requested to" is the passive of "We request you to", as grammar only | T2 | |
| L-12 | Every sentence in the invented letters is tagged correctly as active or passive, and the page says the letters are composed | Page check | Yes |
| L-13 | Each of Situations one to three has one defensible answer, and Four is labelled a judgment | Auditor 2 | Yes |
| L-14 | The figure's labels match the text, the decision tree is stated as a thinking aid, and the twin is in parity | Page check | |
| L-15 | The page makes no claim about what any office uses or prefers, and has no unsourced frequency or preference word | Page scan (N4) | Yes |
| L-16 | The fourth use and the "by whom?" habit are framed as this page's view | Page check | |
| L-17 | The reading of "caused by the non-availability" as a non-person in a "by" phrase is accurate | T2 | |

**Weak points in my own draft, found before sending:**
- The "have, cost, resemble" claim (L-07) is the one most likely to need softening. Some of these verbs have marginal passives in certain senses.
- Situation two depends on a stated voice assumption. A reviewer may find a second defensible actor ("this office"), and that would break the one-answer rule.
- "Three honest ways" is an evaluative phrase and could be mistaken for grammar. Auditor 2 should judge it (L-16).
- "The matter is being looked into" in the opening letter is a prepositional passive that I never explain. A learner meets it and gets no help.
- No learner has read the page.

# Part 3. Compact Auditor 2 pack for the Language page

A non-author administers it. Expected answers are reasoning, not source. Scoring is K, P or T, and only T counts as transfer.

| ID | Changed facts | Expected reasoning |
|---|---|---|
| TX1 | Put "The Collector will inspect the site" into the passive. | "The site will be inspected by the Collector." Rows L-01, L-03. |
| TX2 | "The registrar has taken the file." Passive? | "The file has been taken by the registrar." The participle is "taken", not "took". L-05. |
| TX3 | "The stamp cost five rupees." Passive? | It is not available. The verb describes a state, and the examinee must state the test. L-07. |
| TX4 | "After checking the form, the stamp was applied." Find the fault and fix it. | It is a dangling participle. "After checking the form, the clerk applied the stamp." L-10. |
| TX5 | "The department gave the applicant a certificate." Give the passives. | Two: "The applicant was given a certificate" and "A certificate was given to the applicant". L-08. |
| TX6 | A student writes "The form was filled by me" in a note to a friend. Does the page call it wrong? | It is grammatical. The page makes no claim about style or convention, and T requires saying so. L-15. |
| TX7 | "The file has been received." Restore the actor. | The sentence alone cannot supply it. It needs information from outside the sentence. L-13. |
| TX8 | A student says "the passive is always wrong in letters". | The page says no such thing. It names uses, and the judgment depends on what the reader asked. L-09, L-15. |

**Falsification (open-book)**

| ID | Attack |
|---|---|
| F1 | Scan for any claim, frequency word or preference word about what offices do. Any hit is a FAIL on that sentence. |
| F2 | Build a sentence on which the decision tree gives a poor or wrong verdict. Report it. |
| F3 | Find a second defensible answer to any of Situations one to three. |
| F4 | Could the invented letters be mistaken for real office samples? Is the "composed for this page" statement enough? |
| F5 | Does "three honest ways" or the "fourth use" paragraph present a view as a grammar fact? |
| F6 | Compare the SVG text and the twin for wording differences or double reading. Print in greyscale: are dashed, heavy and thin borders distinguishable? |
| F7 | Is the tense table a reference, or a summary box? Does any cell add nothing the prose does not carry? |
| F8 | Does the "by whom?" habit ever mislead on a passive where the actor really does not matter? |

# Part 4. Ledger proposals (none written)

- **DL-0121:** Language P6 draft v0.1 written with 17 register rows NOT RUN. N4 observed: no office-convention claim is made.
- **DL-0122:** the Language Auditor 2 set (TX, F) is held until a non-author administers it.
- **DL-0123:** the Economy v0.1 draft is not yet in the repository, and the Economy patches D1 to D9 remain unapplied.

# Part 5. Status counts

- P6 drafts written: 4 / 5. Geography is the remaining one.
- In the repository: 2 / 5 (owner-stated, unverified by me). Economy and Language are not yet in.
- Verified: 0 / 5.
- Register rows closed: 0 / 101 (1858: 30, Article 136: 17, Economy: 37, Language: 17).
- Quick Recaps: 2 skeletons, 0 publishable. Economy and Language have none yet.
- Auditor 2 sets written: 4 (1858, Article 136, Economy, Language), administered 0.
- Self-review defects found in drafts: 9, all in Economy, patches applied 0. Language has five known weak points listed above.
- Topics released: 0 / 5.
- Ledger written: 0.
- Owner items resolved: 0 / 16.
- `python tools/nodash.py` run: NOT RUN on any draft.

# Doubts, with options and a recommendation

1. **Exercise key.** Situation two is the riskiest item. *Options:* (a) keep it with the stated voice assumption; (b) replace it with an item whose answer is fully determined by the sentence; (c) keep it and let F3 test it. *Recommend (c)*, because it teaches something the others do not, and Auditor 2 will tell us if it fails.
2. **Prepositional passive.** "The matter is being looked into" appears unexplained. *Options:* add a short paragraph on verb-plus-preposition passives, or change the opening letter's last sentence to a plain passive. *Recommend changing the sentence in Revision 2*, which keeps the page simple. It needs a row only if the paragraph route is taken.
3. **Hindi parallel.** The page is English only. A Hindi comparison of voice (karma and kartri vachya) is a separate source and a separate topic, so I did not add it. Say so if you want it considered.

# Next step

All five topics should have a draft before the verification phase starts. **The default is Topic 5, Geography (Malwa and Bundelkhand).** It still needs N3, a boundary authority. I propose this default so nothing is blocked: the page draws no administrative boundary, uses a schematic locator and physiographic description in words, and holds every rainfall figure, area and elevation to register rows with years. If you would rather paste a boundary source first, say so and I will wait for it. After that, the order is the per-topic list: Auditor 1 clears the registers, a non-author runs the Auditor 2 sets, then Revision 2. Say "next" for Geography.
# Part 1. Economy v0.2: the patches

I applied D1, D3, D7, D8 and D9 and made no other change to the copy. I wrote v0.1 and I wrote v0.2, so neither is independently reviewed. Nothing here is accepted or verified.

| Defect | What changed in v0.2 | Rows |
|---|---|---|
| D1 | "The Governor chooses the repo rate" is now "The committee chooses the repo rate". | E-08, E-10, E-18 |
| D3 | Added `data-claim` to the SDF 2018 and 2022 sentences (E-03), the MSF 2011 sentence (E-04), the pre-2010 sentence (E-29), the 2016 MPC sentences (E-19) and the binding-rate sentence (E-18). I also tagged the 2010 and 2016 benchmark sentence E-24, which I had missed. | E-03, E-04, E-18, E-19, E-24, E-29 |
| D7 | The CRR sentence now says "It is a blunt tool because it acts on every bank at the same moment". The transmission sentence now says "the Bank has to manage liquidity at the same time as it moves the rate". | E-37 |
| D8 | The call-rate diamond is replaced by a hatched band between floor and ceiling, labelled "position varies with liquidity". The twin no longer says "sits near this line". | E-06, E-07 |
| D9 | Cut "which is a reason the Government cares about it too". | E-21 |

**Still held in the page:**
- D2 ("blunted at the very first step") waits for E-36.
- D5 and D6 wait for the Act (E-33, E-34).
- D4 (the table `tbody` split) is Auditor 3's call.
- **New, D10:** Situation one says "a blunt last resort" for a CRR rise. "Last resort" is a strength claim with no source row. I left it unpatched so v0.2 stays inside the patch list you approved. I recommend cutting "last resort" in v0.3, under E-37.

```html
<article class="topic" id="rbimp-p6-v0-2">
<h1>A rate cut on Friday, an unchanged EMI on Monday</h1>

<p>Picture a schoolteacher in Indore, call her Meera, an imagined borrower who took a home loan some years ago. On a Friday morning the Governor of the Reserve Bank announces that the policy repo rate is being cut. Channels run the news under a bright banner. Meera does what anyone would do. She checks her loan account that evening, and then she calls the bank on Monday. Her instalment has not moved. The relationship manager is polite and unhelpful: "Madam, your rate will change on your reset date, and by how much depends on your loan."</p>

<p>Meera is not being cheated, and she has not misread the news. She has made one quiet assumption, that the repo rate is her rate. It is not. The repo rate is a price in a market Meera cannot enter, the market where banks borrow money from the central bank for short periods. To see why her instalment waits, we have to follow the cut out of that market and along the pipes until it reaches her. On the way we will meet the other tools the Bank holds, and the six-member committee that Parliament made responsible for the decision.</p>

<h2>The price of money for a night</h2>

<p>Every bank ends each working day with a mismatch. Depositors withdrew more than expected, or a large borrower drew down a limit, or tax payments drained cash. Some banks end the day short and others end it with more than they need. The system needs a place to settle these gaps overnight, and the Reserve Bank provides one through its Liquidity Adjustment Facility.</p>

<p>The central instrument is the repo, short for repurchase. A bank that is short of cash sells government securities to the Reserve Bank and agrees to buy them back the next day at a slightly higher price. The difference is interest, and the annual rate on it is the repo rate. Think of it as a loan with collateral: the securities are the pledge and the cash is the loan. When the committee announces the policy repo rate, this is the rate that moves.</p>

<p>The mirror image is the reverse repo. Here the Reserve Bank takes cash from a bank and hands over securities for a short period. The name is chosen from the Reserve Bank's side of the counter. When the Bank lends, it is a repo. When the Bank borrows, it is a reverse repo. Students often reverse the direction because they picture the bank's side, so fix the viewpoint first and always ask whose counter you are standing at.</p>

<p>For years the reverse repo rate formed the floor of the system, because no bank would lend to another bank below what it could earn from the Reserve Bank. Two later changes reshaped this. <span data-claim="E-03">Through the Finance Act of 2018, Parliament amended the RBI Act so that the Bank could accept deposits from banks without giving securities in return. In 2022 the Bank put that power to work as the Standing Deposit Facility, or SDF, and made the SDF rate the floor.</span> The practical gain is that the Bank no longer needs a stock of securities to hand over each time banks want to park cash.</p>

<p><span data-claim="E-04">The ceiling is the Marginal Standing Facility, or MSF, in place since 2011.</span> A bank that has run out of room at the repo window can borrow overnight against government securities, including by dipping into the securities it is already required to hold as its SLR, at a rate above the repo rate. It is a penalty rate. A bank uses it when nothing cheaper will do.</p>

<p>The fixed rate reverse repo still exists, but its rate is now set separately and no longer marks the floor. Alongside the fixed windows, the Bank also runs variable rate operations in which the rate is found by auction rather than announced, and it uses them to fine-tune the cash in the system on particular days. Keep the two ideas apart. Fixed windows send a price signal. Auctions manage the quantity of cash on the day.</p>

<h2>Three rates make a corridor</h2>

<p>Put the three together and you get a corridor. The SDF rate is the floor, the MSF rate is the ceiling, and the policy repo rate sits between them, with the SDF rate and the MSF rate each fixed at a margin the Bank announces. The logic is that of any market with an outside option. A bank with spare cash will not lend to another bank below the SDF rate, because it can earn the SDF rate from the Reserve Bank without risk. A bank that is short of cash will not pay another bank more than the MSF rate, because it can borrow from the Reserve Bank at that rate. So the overnight rate between banks, the weighted average call rate, which the Bank treats as the operating target of its policy, tends to stay inside the corridor.</p>

<p>Where it sits inside depends on the mood of the system. When banks collectively hold more cash than they need, the call rate drifts toward the floor. When cash is scarce, it presses toward the ceiling. The committee chooses the repo rate, which is the signal, but liquidity decides how closely the market follows it. This is the first place where a policy decision and its effect can part company. Study the figure before reading on.</p>

<figure class="visual" id="rbimp-fig-1">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 600" role="img" aria-labelledby="rbimp-viz-title rbimp-viz-desc" style="width:100%;height:auto;font-family:Arial,Helvetica,sans-serif;print-color-adjust:exact;-webkit-print-color-adjust:exact">
<title id="rbimp-viz-title">The policy rate corridor and the five hand-offs from a repo decision to a borrower's decision</title>
<desc id="rbimp-viz-desc">Two panels. Panel A is a schematic of three rates in order from top to bottom: the MSF rate as the ceiling, the policy repo rate in the middle, and the SDF rate as the floor. A hatched band between floor and ceiling shows where the overnight market rate, the weighted average call rate, varies with liquidity. A separate box shows the fixed rate reverse repo outside the corridor. Panel B is a five-step sequence from the committee's repo decision to money market rates, bank funding costs, loan rate resets and the borrower's decision. The first hand-off is fast, the second and third are slower, and the last is slowest and uncertain.</desc>
<defs>
<marker id="rbimp-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#1a1a1a"/></marker>
<pattern id="rbimp-hatch" patternUnits="userSpaceOnUse" width="8" height="8"><path d="M0 8L8 0" stroke="#1a1a1a" stroke-width="1"/></pattern>
</defs>
<rect x="0" y="0" width="1000" height="600" fill="#ffffff"/>
<line x1="500" y1="20" x2="500" y2="560" stroke="#999999" stroke-width="1"/>

<text x="40" y="40" font-size="17" font-weight="bold" fill="#1a1a1a">A. The rate corridor</text>
<text x="40" y="62" font-size="13" fill="#1a1a1a">Schematic, not to scale</text>
<rect x="40" y="130" width="190" height="220" fill="#e9eef7"/>
<rect x="40" y="150" width="190" height="180" fill="url(#rbimp-hatch)"/>
<line x1="40" y1="130" x2="230" y2="130" stroke="#1a1a1a" stroke-width="3" stroke-dasharray="14 7"/>
<line x1="40" y1="240" x2="230" y2="240" stroke="#1a1a1a" stroke-width="5"/>
<line x1="40" y1="350" x2="230" y2="350" stroke="#1a1a1a" stroke-width="4" stroke-dasharray="2 7" stroke-linecap="round"/>
<rect x="46" y="164" width="178" height="58" fill="#ffffff"/>
<text x="135" y="180" font-size="11" text-anchor="middle" fill="#1a1a1a">Overnight rate between banks:</text>
<text x="135" y="196" font-size="11" text-anchor="middle" fill="#1a1a1a">weighted average call rate,</text>
<text x="135" y="212" font-size="11" text-anchor="middle" fill="#1a1a1a">the operating target</text>
<rect x="46" y="258" width="178" height="56" fill="#ffffff"/>
<text x="135" y="274" font-size="11" text-anchor="middle" fill="#1a1a1a">Position varies with liquidity:</text>
<text x="135" y="290" font-size="11" text-anchor="middle" fill="#1a1a1a">nearer the floor in surplus,</text>
<text x="135" y="306" font-size="11" text-anchor="middle" fill="#1a1a1a">nearer the ceiling in deficit</text>
<text x="245" y="126" font-size="15" font-weight="bold" fill="#1a1a1a">MSF rate: the ceiling</text>
<text x="245" y="145" font-size="12" fill="#1a1a1a">Overnight borrowing against securities</text>
<text x="245" y="236" font-size="15" font-weight="bold" fill="#1a1a1a">Policy repo rate: set by the MPC</text>
<text x="245" y="255" font-size="12" fill="#1a1a1a">Borrowing against government securities</text>
<text x="245" y="346" font-size="15" font-weight="bold" fill="#1a1a1a">SDF rate: the floor</text>
<text x="245" y="365" font-size="12" fill="#1a1a1a">Surplus cash parked, no collateral</text>
<text x="40" y="392" font-size="12" fill="#1a1a1a">Hatched band: where the overnight rate varies.</text>
<rect x="40" y="400" width="440" height="84" rx="8" fill="#ffffff" stroke="#1a1a1a" stroke-width="2" stroke-dasharray="3 5"/>
<text x="56" y="424" font-size="14" font-weight="bold" fill="#1a1a1a">Fixed rate reverse repo, outside the corridor</text>
<text x="56" y="446" font-size="12" fill="#1a1a1a">Its rate is set separately and is no longer the floor.</text>
<text x="56" y="466" font-size="12" fill="#1a1a1a">Banks lend cash to the Reserve Bank against securities.</text>
<text x="40" y="520" font-size="13" fill="#1a1a1a">Rate tools change what money costs.</text>
<text x="40" y="540" font-size="13" fill="#1a1a1a">Quantity tools (CRR, SLR, OMO) change how much there is.</text>

<text x="520" y="40" font-size="17" font-weight="bold" fill="#1a1a1a">B. From a repo decision to a borrower's decision</text>
<text x="520" y="62" font-size="13" fill="#1a1a1a">Line style shows how fast each hand-off is</text>

<circle cx="545" cy="120" r="17" fill="#ffffff" stroke="#1a1a1a" stroke-width="3"/>
<text x="545" y="126" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">1</text>
<rect x="575" y="90" width="400" height="60" rx="8" fill="#e9eef7" stroke="#1a1a1a" stroke-width="3"/>
<text x="590" y="114" font-size="14" font-weight="bold" fill="#1a1a1a">The MPC votes on the repo rate</text>
<text x="590" y="136" font-size="12" fill="#1a1a1a">Announced on the day of the decision</text>

<line x1="545" y1="137" x2="545" y2="196" stroke="#1a1a1a" stroke-width="3" marker-end="url(#rbimp-arrow)"/>
<text x="565" y="172" font-size="12" font-style="italic" fill="#1a1a1a">fast</text>

<circle cx="545" cy="215" r="17" fill="#ffffff" stroke="#1a1a1a" stroke-width="3"/>
<text x="545" y="221" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">2</text>
<rect x="575" y="185" width="400" height="60" rx="8" fill="#ffffff" stroke="#1a1a1a" stroke-width="2"/>
<text x="590" y="209" font-size="14" font-weight="bold" fill="#1a1a1a">Money market rates adjust</text>
<text x="590" y="231" font-size="12" fill="#1a1a1a">The overnight call rate moves with the corridor</text>

<line x1="545" y1="232" x2="545" y2="291" stroke="#1a1a1a" stroke-width="3" stroke-dasharray="9 6" marker-end="url(#rbimp-arrow)"/>
<text x="565" y="267" font-size="12" font-style="italic" fill="#1a1a1a">slower, bank by bank</text>

<circle cx="545" cy="310" r="17" fill="#ffffff" stroke="#1a1a1a" stroke-width="3"/>
<text x="545" y="316" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">3</text>
<rect x="575" y="280" width="400" height="60" rx="8" fill="#ffffff" stroke="#1a1a1a" stroke-width="2"/>
<text x="590" y="304" font-size="14" font-weight="bold" fill="#1a1a1a">Bank funding costs reprice</text>
<text x="590" y="326" font-size="12" fill="#1a1a1a">Only new and renewing deposits carry the new rate</text>

<line x1="545" y1="327" x2="545" y2="386" stroke="#1a1a1a" stroke-width="3" stroke-dasharray="9 6" marker-end="url(#rbimp-arrow)"/>
<text x="565" y="362" font-size="12" font-style="italic" fill="#1a1a1a">slower, contract by contract</text>

<circle cx="545" cy="405" r="17" fill="#ffffff" stroke="#1a1a1a" stroke-width="3"/>
<text x="545" y="411" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">4</text>
<rect x="575" y="375" width="400" height="60" rx="8" fill="#ffffff" stroke="#1a1a1a" stroke-width="2"/>
<text x="590" y="399" font-size="14" font-weight="bold" fill="#1a1a1a">Loan rates reset</text>
<text x="590" y="421" font-size="12" fill="#1a1a1a">Each loan waits for its own reset date and benchmark</text>

<line x1="545" y1="422" x2="545" y2="481" stroke="#1a1a1a" stroke-width="3" stroke-dasharray="2 6" stroke-linecap="round" marker-end="url(#rbimp-arrow)"/>
<text x="565" y="457" font-size="12" font-style="italic" fill="#1a1a1a">slowest, and uncertain</text>

<circle cx="545" cy="500" r="17" fill="#ffffff" stroke="#1a1a1a" stroke-width="3"/>
<text x="545" y="506" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">5</text>
<rect x="575" y="470" width="400" height="60" rx="8" fill="#ffffff" stroke="#1a1a1a" stroke-width="2" stroke-dasharray="3 5"/>
<text x="590" y="494" font-size="14" font-weight="bold" fill="#1a1a1a">Borrowers decide whether to borrow</text>
<text x="590" y="516" font-size="12" fill="#1a1a1a">Demand, risk views and bank margins shape the result</text>

<text x="520" y="560" font-size="12" fill="#1a1a1a">Solid line: fast. Dashed line: slower. Dotted line: slowest, and uncertain.</text>
<text x="40" y="585" font-size="12" fill="#1a1a1a">Order and mechanism only. No current rate values are shown.</text>
</svg>
<figcaption>Left: the corridor drawn as an order of rates, not to scale, with the hatched band showing where the overnight rate varies. Right: the five hand-offs between a repo decision and a borrower's decision, with the speed of each shown by line style. Schematic drawn for this page from the RBI Act, 1934 and the Reserve Bank's published operating framework.</figcaption>
<div class="sr-only visual-twin">
<p><strong>Text version of the figure.</strong></p>
<p>Panel A, the rate corridor, a schematic that is not to scale. From top to bottom:</p>
<ol>
<li>The MSF rate, the ceiling: overnight borrowing against securities.</li>
<li>The policy repo rate, set by the MPC: borrowing against government securities.</li>
<li>The SDF rate, the floor: surplus cash parked with the Reserve Bank, no collateral.</li>
</ol>
<p>Between the floor and the ceiling is a hatched band. In it the overnight rate between banks, the weighted average call rate and the operating target, varies with liquidity. It sits nearer the floor when banks hold surplus cash and nearer the ceiling when cash is scarce. Outside the corridor, the fixed rate reverse repo has its own separately set rate and is no longer the floor. Banks lend cash to the Reserve Bank against securities under it. Rate tools change what money costs. Quantity tools, CRR, SLR and OMO, change how much there is.</p>
<p>Panel B, from a repo decision to a borrower's decision, in five steps:</p>
<ol>
<li>The MPC votes on the repo rate, announced on the day of the decision. The hand-off to step 2 is fast.</li>
<li>Money market rates adjust: the overnight call rate moves with the corridor. The hand-off to step 3 is slower, bank by bank.</li>
<li>Bank funding costs reprice: only new and renewing deposits carry the new rate. The hand-off to step 4 is slower, contract by contract.</li>
<li>Loan rates reset: each loan waits for its own reset date and benchmark. The hand-off to step 5 is the slowest and is uncertain.</li>
<li>Borrowers decide whether to borrow: demand, risk views and bank margins shape the result.</li>
</ol>
<p>Line style: solid is fast, dashed is slower, dotted is slowest and uncertain. Order and mechanism only. No current rate values are shown.</p>
</div>
</figure>

<h2>Who decides, and by what rule</h2>

<p><span data-claim="E-19">Until 2016 the Governor took the decision with expert advice, but there was no committee that Parliament had put in charge. The Finance Act of 2016 amended the RBI Act and added a chapter on monetary policy.</span> It makes a six-member Monetary Policy Committee, the MPC, responsible for determining the policy rate. <span data-claim="E-18">The rate it decides is binding on the Bank.</span></p>

<p><span data-claim="E-08">The six are the Governor, who chairs; the Deputy Governor in charge of monetary policy; one officer of the Bank nominated by the Central Board; and three members appointed by the Central Government.</span> <span data-claim="E-09">The three outside members serve for four years and cannot be reappointed.</span> Notice the balance. Three members come from inside the Bank, three come from outside it, and the chair is one of the insiders.</p>

<p><span data-claim="E-10">Each member has one vote, and decisions go by a majority of the members present and voting.</span> Six members can split three against three, so the Act gives the Governor a second, casting vote in that case. <span data-claim="E-11">Four members form a quorum, and the Governor or, in the Governor's absence, the Deputy Governor must be among them.</span> <span data-claim="E-12">The committee must meet at least four times a year.</span> <span data-claim="E-13">After each meeting the Bank publishes the resolution adopted, and within fourteen days it publishes the minutes, which record each member's vote and statement.</span> <span data-claim="E-14">Every six months it also publishes a Monetary Policy Report that explains the inflation outlook.</span></p>

<p>The committee is not free to choose its own goal. <span data-claim="E-15">The Central Government, in consultation with the Reserve Bank, fixes an inflation target once every five years, measured by the consumer price index, and notifies it.</span> <span data-claim="E-16">The notification that covered April 2021 to March 2026 set the target at 4 percent with a tolerance of 2 percentage points on either side, which makes a comfort band of 2 to 6 percent.</span> Because the target is notified afresh at each five-year turn, when you revise, check which notification is in force.</p>

<p>What happens if the target is missed? The Act defines failure precisely. <span data-claim="E-17">If inflation stays above the upper tolerance level, or below the lower one, for three consecutive quarters, the Bank has failed to meet the target, and it must send the Government a report. The report gives the reasons for the failure, the remedial action proposed, and an estimate of how long it will take to bring inflation back to the target.</span> The consequence is an explanation, not a penalty. Accountability here runs through the duty to explain to the Government.</p>

<h2>The second toolbox: how much money, not what it costs</h2>

<p>So far every tool has been about price. A second family of tools announces no price at all. It changes the quantity of cash and safe assets that banks hold, and so changes how much they are able to lend.</p>

<p>The Cash Reserve Ratio, or CRR, is the share of a bank's net demand and time liabilities that it must keep as cash balances with the Reserve Bank. <span data-claim="E-20">Section 42 of the RBI Act gives the Bank the power to set the percentage, and since the amendment of 2006 the Act no longer fixes a floor or a ceiling for it. The balances earn no interest.</span> A rise in CRR takes cash out of the lending pool at once, for every bank at the same time. It is a blunt tool because it acts on every bank at the same moment, and a cut releases lendable cash in the same blunt way.</p>

<p>The Statutory Liquidity Ratio, or SLR, is a cousin that is easily confused with it. <span data-claim="E-21">Under section 24 of the Banking Regulation Act, 1949, a bank must hold a percentage of its net demand and time liabilities in cash, gold or unencumbered approved securities, and the Act sets a ceiling of 40 percent.</span> The difference is the place and the form. CRR sits with the Reserve Bank, as cash that earns nothing. SLR stays with the bank itself, mostly as government securities that earn interest. SLR also creates a steady demand for government bonds.</p>

<p>Open Market Operations, or OMO, are the Bank's outright purchases and sales of government securities in the market. Unlike a repo, nothing comes back the next day. When the Bank buys securities it pays with cash, and that cash stays in the banking system, so a purchase injects liquidity that lasts. A sale pulls cash out for good. Because OMO also moves the price of government bonds, it carries a signal along the yield curve, away from the overnight market.</p>

<table>
<caption>Seven tools, sorted by what they act on</caption>
<thead><tr><th scope="col">Tool</th><th scope="col">Direction of cash</th><th scope="col">What the Bank decides</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" colspan="3">Rate-based: they set a price</th></tr>
<tr><th scope="row">Repo</th><td>Reserve Bank to bank, for a short period, against government securities</td><td>The rate</td></tr>
<tr><th scope="row">Fixed rate reverse repo</th><td>Bank to Reserve Bank, against securities handed over by the Bank</td><td>Its own separate rate</td></tr>
<tr><th scope="row">SDF</th><td>Bank to Reserve Bank, as a deposit with no collateral</td><td>The rate, which is the floor</td></tr>
<tr><th scope="row">MSF</th><td>Reserve Bank to bank, overnight, against securities</td><td>The rate, which is the ceiling</td></tr>
<tr><th scope="rowgroup" colspan="3">Quantity-based: they set an amount</th></tr>
<tr><th scope="row">CRR</th><td>The bank keeps cash with the Reserve Bank</td><td>A percentage of net demand and time liabilities</td></tr>
<tr><th scope="row">SLR</th><td>The bank keeps liquid assets itself</td><td>A percentage of net demand and time liabilities</td></tr>
<tr><th scope="row">OMO</th><td>Reserve Bank buys or sells securities outright</td><td>The amount, with the price found in the market</td></tr>
</tbody>
</table>

<h2>Why the cut takes the long way round</h2>

<p>Return to Meera's Friday and follow the cut through the five hand-offs in the second panel of the figure.</p>

<p>The first hand-off is instant by nature, because it is a vote on a day. The second is the corridor moving, with the overnight rate between banks following it, provided the system has the right amount of cash. If cash is scarce, the call rate may stay pressed against the ceiling, and the cut is blunted at the very first step. That is why the Bank has to manage liquidity at the same time as it moves the rate. The two are different instruments for different jobs.</p>

<p>The third hand-off is where the cut has to enter the bank's own cost of funds. A bank's funding is mostly deposits, and a large share were taken at older rates for fixed terms. Only new deposits and renewals carry the new rate, so the bank's average cost falls gradually, like a tank of water whose temperature changes only as new water flows in. And not every rupee of a deposit can be lent. Part of it must sit as CRR with the Reserve Bank, earning nothing, and part must be held as SLR securities. That wedge is one reason bank lending rates sit above deposit rates whatever the repo rate does.</p>

<p>The fourth hand-off is where loans reset, and here history matters. <span data-claim="E-29">Before 2010 each bank had its own benchmark prime lending rate.</span> <span data-claim="E-24">From 2010 there was the base rate, and from 2016 the marginal cost of funds based lending rate, MCLR, a formula built from the bank's own cost of funds, so it inherits the slowness of deposits. From 1 October 2019, new floating rate loans to retail borrowers and small businesses have had to be linked to an external benchmark, and the repo rate is one of the benchmarks a bank may choose.</span> A repo-linked loan therefore meets the cut at its next reset date, with the bank's spread added. An older MCLR loan meets the cut only after the bank's own cost has changed, and then on its own reset date. The spread is the bank's own part of the rate, covering its margin and the borrower's risk, and the Reserve Bank does not set it. This is why two neighbours can see different results from the same Friday announcement.</p>

<p>The fifth hand-off is the one nobody controls. A cheaper loan is an invitation, not an order. A firm that cannot sell what it makes does not borrow to make more, whatever the rate. A household worried about its job does not take a car loan because the loan got cheaper. Banks, for their part, price risk, and a bank worried about bad loans may keep its spread wide. Economists describe this as pushing on a string: pulling is easy, pushing is not. It is why policy is often said to be more dependable at restraining demand than at forcing it.</p>

<h2>Try it on three situations</h2>

<p><strong>Situation one.</strong> Retail inflation has stayed above the upper tolerance level for two quarters and is still rising. The committee wants to tighten. Which tool carries the signal, and what could it use to remove cash as well?</p>

<p>Work it through. The signal is the policy repo rate, and the SDF rate and the MSF rate move with it because they are fixed at margins from it. To pull cash out of the system as well, the Bank has quantity tools: OMO sales, variable rate operations that take cash in, or, as a blunt last resort, a rise in CRR. Notice the clock. Two quarters have passed, and the Act defines failure at three.</p>

<p><strong>Situation two.</strong> On an advance tax day, banks collectively run short of cash, and the call rate sits against the ceiling for several days. A columnist says the repo rate is wrong. Is it?</p>

<p>Work it through. The repo rate states the policy stance. The pressure here is a shortage of cash, which is a different problem. Moving the repo rate would shift the whole corridor and send a message the Bank may not intend. The tool that fits a temporary shortage is a variable rate repo operation. If the shortage is lasting, OMO purchases or a cut in CRR address it.</p>

<p><strong>Situation three.</strong> Meera's neighbour has a repo-linked loan, and Meera has an older MCLR loan. After a cut, whose instalment is likely to change first?</p>

<p>Work it through. The repo-linked loan is tied directly to the policy rate, so it is likely to change at its next reset date. Meera's loan has to wait for the bank's own cost of funds to fall and then for her reset date. "Likely" is the honest word. Reset dates differ, and the bank's spread is its own.</p>

<h2>Three traps in the names</h2>

<p>First, reverse repo is named from the Reserve Bank's side. When the Bank takes cash, it is a reverse repo. Second, CRR and SLR are not twins. One is cash at the Reserve Bank earning nothing, and the other is liquid assets the bank keeps itself. Third, the Bank Rate is an older rate that is not the policy repo rate. <span data-claim="E-28">It is now aligned with the MSF rate.</span> Rates change, and so does the framework around them, so in an exam every figure you quote should carry the date on which it was true.</p>
</article>
```

# Part 2. Geography P6 draft v0.1: Malwa and Bundelkhand

**Choices I made, so you can overrule them:**

1. **N3 default.** The page draws no administrative boundary. It says that both names are regional and that sources draw their edges differently. The locator is a schematic.
2. **Dated figures.** You asked for dated figures. I have no source access, so any rainfall, groundwater or crop figure I typed would be recall presented as data. The page carries none. Part 4 holds the figure slots, each with the source to open, the year to record, and an insertion template that must not ship until Auditor 1 fills it.
3. **A simplification the page corrects.** "Basalt gives black regur, granite gives red and sandy soil" is a good first rule, but I recall that Bundelkhand also has black soil types. The page teaches the rule and then tests it (row G-12).
4. **No Narmada or Son content**, as agreed earlier.

All geographic facts below are my recall and are unverified.

```html
<article class="topic" id="geo-p6-v0-1">
<h1>One monsoon, two plateaus: what the ground does with the rain</h1>

<p>Two imagined farmers stand in their fields on the same July morning. Harpal farms on the Malwa plateau. Kishan farms in Bundelkhand, some distance to the north-east. A monsoon system passes over both, and for two days rain falls on both fields. This page does not claim to know how any real village fared. It does something more useful. It follows a single raindrop onto each field and asks what the ground beneath lets it do.</p>

<p>The answer starts a long way below the soil, in the rock. Rock decides what the soil is made of, what shape the land takes, which way the water runs and how much of it can hide underground. Learn the two rocks and most of what follows becomes an argument you can reconstruct in an exam instead of a list you must remember.</p>

<h2>Where we are standing</h2>

<p>Malwa is a plateau in west-central India. It lies east of the Aravalli and north of the Vindhyan scarp, and its rivers drain mostly northward. Bundelkhand lies to the north-east of Malwa and runs up toward the Yamuna. It is an upland south of the Ganga-Yamuna plain and spreads across parts of Uttar Pradesh and Madhya Pradesh.</p>

<p>A caution before the map. Malwa and Bundelkhand are regions, which people named for how the land and its history hang together. They are not districts or divisions. Atlases and official documents draw their edges in different places, so this page draws no boundary and the figure below is a locator, not a map. Treat any edge you see elsewhere as one source's choice.</p>

<h2>Two rocks, two landscapes</h2>

<p>Much of Malwa rests on the Deccan Traps, a thick pile of basalt that cooled from lava flows. Think of it as many layers of lava laid one over another, each flow cooling into hard rock, and the surface of a flow weathering faster than its core. A landscape built this way tends toward broad, gently rolling plains with shallow valleys, because the flows were laid down nearly level and rivers have cut into them only gently.</p>

<p>The foundation of Bundelkhand is very different, and far older. It is a base of granite and gneiss, ancient crystalline rock, and it has been exposed to weathering for a very long time. Such rock does not weather evenly. Hard patches stand out as ridges, rocky outcrops and low hills, and softer, more fractured patches wear into hollows. The result is undulating, rocky country in which the surface changes within a short walk.</p>

<h2>What the rock turns into</h2>

<p>Soil is rock that has been weathered, mixed with living matter and held in place. So the parent rock sets the first draft of the soil.</p>

<p>Basalt weathers into dark, clay-rich material. This is regur, also called black cotton soil, and clay is what gives it its character. Clay holds water tightly. In the wet season it swells and becomes sticky, and in the dry season it shrinks and cracks deeply. Those cracks matter for the raindrop. After a dry spell the first rain can run down the open cracks, but once the clay swells the cracks close and further rain meets a nearly sealed surface. Because clay holds water, a deep regur field can store moisture from the monsoon and still hold some of it after the rain stops.</p>

<p>Granite and gneiss weather into lighter material, coarser and more sandy, and in many places reddish from iron. Coarse soil lets water through easily, so it stores little. On rocky slopes the soil can be thin, and rain that cannot sink in runs off.</p>

<p>Now notice what the neat rule hides. "Basalt gives black soil and granite gives red soil" is where the lesson begins and not where it ends. Soil depends on the parent rock, but also on slope, on how long weathering has gone on, and on whether fine material has been carried from one place to another. Bundelkhand has both lighter, red or sandy soils and darker types, and the darker ones tend to sit in hollows where fine material collects. So learn the rule as the main pattern and keep the exceptions ready for an examiner who asks.</p>

<h2>Below the soil: hard rock is not a sponge</h2>

<p>On the Ganga plain, groundwater sits in thick layers of sand and gravel laid down by rivers, which hold a great deal of water between their grains. Malwa and Bundelkhand have a different situation. Basalt and granite are hard, dense rock with almost no space between their grains. Water can be stored only where the rock has been broken or opened.</p>

<p>In Malwa that means the weathered top of the basalt, the joints that run through it, and the zones between one lava flow and the next. In Bundelkhand it means a thin weathered layer and the fractures in the granite below it. Either way, storage is limited to cracks and openings, so how much water a well finds depends on whether it happens to meet them. Two wells a short distance apart can give very different yields.</p>

<p>The two regions differ in how the water gets in. On deep clay soil, rain can soak in slowly and the soil acts as a store above the rock. On thin soil over granite and on rocky slopes, more rain runs off before it can enter the fractures, and the fractures that are there hold little. This page describes the mechanism. It makes no claim about which region has more groundwater at any given place or date, because that is a measured quantity. The figure slots below exist for exactly that.</p>

<figure class="visual" id="geo-fig-1">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 740" role="img" aria-labelledby="geo-viz-title geo-viz-desc" style="width:100%;height:auto;font-family:Arial,Helvetica,sans-serif;print-color-adjust:exact;-webkit-print-color-adjust:exact">
<title id="geo-viz-title">Malwa and Bundelkhand: a locator with drainage directions, and two cross-sections showing where rain can go</title>
<desc id="geo-viz-desc">Two panels. Panel A is a schematic locator, not to scale, with no administrative boundary. Malwa is shown to the left and Bundelkhand to the right, with the Ganga-Yamuna plain to the north and the Vindhyan scarp side to the south. Numbered arrows show drainage: northward from Malwa by the Chambal and its tributaries, westward from Malwa's western edge by the Mahi, and north-eastward from Bundelkhand by the Betwa, Ken and Dhasan. Panel B has two schematic cross-sections. The Malwa section has deep clay soil over jointed, weathered basalt and stacked lava flows, with the water table in the weathered zone and joints. The Bundelkhand section has a thin light soil over thin weathered granite and fractured granite, a rocky outcrop, runoff along the surface, and a deeper water table fed by fractures.</desc>
<defs>
<marker id="geo-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#1a1a1a"/></marker>
<pattern id="geo-basalt" patternUnits="userSpaceOnUse" width="10" height="10"><rect width="10" height="10" fill="#e6e6e6"/><path d="M0 5H10" stroke="#444444" stroke-width="1"/></pattern>
<pattern id="geo-black" patternUnits="userSpaceOnUse" width="6" height="6"><rect width="6" height="6" fill="#3b3b3b"/><circle cx="3" cy="3" r="1" fill="#9a9a9a"/></pattern>
<pattern id="geo-granite" patternUnits="userSpaceOnUse" width="12" height="12"><rect width="12" height="12" fill="#ffffff"/><path d="M2 6H6M4 4V8" stroke="#555555" stroke-width="1"/></pattern>
<pattern id="geo-sand" patternUnits="userSpaceOnUse" width="8" height="8"><rect width="8" height="8" fill="#ffffff"/><circle cx="4" cy="4" r="1" fill="#777777"/></pattern>
</defs>
<rect x="0" y="0" width="1000" height="740" fill="#ffffff"/>

<text x="40" y="36" font-size="17" font-weight="bold" fill="#1a1a1a">A. Where the two regions sit</text>
<text x="40" y="56" font-size="13" fill="#1a1a1a">Schematic locator, not to scale, no administrative boundary drawn</text>
<rect x="40" y="70" width="420" height="230" fill="#ffffff" stroke="#999999" stroke-width="1"/>
<text x="250" y="90" font-size="12" text-anchor="middle" fill="#1a1a1a">North: Ganga-Yamuna plain</text>
<text x="250" y="292" font-size="12" text-anchor="middle" fill="#1a1a1a">South: Vindhyan scarp side</text>
<text x="48" y="190" font-size="12" fill="#1a1a1a">West:</text>
<text x="48" y="206" font-size="12" fill="#1a1a1a">Aravalli side</text>
<ellipse cx="210" cy="195" rx="75" ry="55" fill="url(#geo-basalt)" stroke="#1a1a1a" stroke-width="3" stroke-dasharray="10 5"/>
<ellipse cx="370" cy="195" rx="65" ry="50" fill="url(#geo-granite)" stroke="#1a1a1a" stroke-width="5"/>
<rect x="170" y="185" width="80" height="24" fill="#ffffff"/>
<text x="210" y="203" font-size="15" font-weight="bold" text-anchor="middle" fill="#1a1a1a">Malwa</text>
<rect x="322" y="185" width="96" height="24" fill="#ffffff"/>
<text x="370" y="203" font-size="13" font-weight="bold" text-anchor="middle" fill="#1a1a1a">Bundelkhand</text>
<line x1="210" y1="138" x2="210" y2="104" stroke="#1a1a1a" stroke-width="3" marker-end="url(#geo-arrow)"/>
<circle cx="234" cy="118" r="10" fill="#ffffff" stroke="#1a1a1a" stroke-width="2"/>
<text x="234" y="122" font-size="12" font-weight="bold" text-anchor="middle" fill="#1a1a1a">1</text>
<line x1="150" y1="232" x2="95" y2="264" stroke="#1a1a1a" stroke-width="3" marker-end="url(#geo-arrow)"/>
<circle cx="130" cy="262" r="10" fill="#ffffff" stroke="#1a1a1a" stroke-width="2"/>
<text x="130" y="266" font-size="12" font-weight="bold" text-anchor="middle" fill="#1a1a1a">2</text>
<line x1="388" y1="146" x2="428" y2="104" stroke="#1a1a1a" stroke-width="3" marker-end="url(#geo-arrow)"/>
<circle cx="440" cy="128" r="10" fill="#ffffff" stroke="#1a1a1a" stroke-width="2"/>
<text x="440" y="132" font-size="12" font-weight="bold" text-anchor="middle" fill="#1a1a1a">3</text>

<text x="490" y="100" font-size="14" font-weight="bold" fill="#1a1a1a">Rivers (numbered arrows)</text>
<text x="490" y="124" font-size="13" fill="#1a1a1a">1  Northward: Chambal and its tributaries, then the Yamuna</text>
<text x="490" y="148" font-size="13" fill="#1a1a1a">2  Western edge: the Mahi, toward the Arabian Sea</text>
<text x="490" y="172" font-size="13" fill="#1a1a1a">3  North-east: Betwa, Ken and Dhasan, then the Yamuna</text>
<text x="490" y="204" font-size="14" font-weight="bold" fill="#1a1a1a">Outlines</text>
<text x="490" y="226" font-size="13" fill="#1a1a1a">Dashed outline, line hatching: Malwa, on basalt</text>
<text x="490" y="248" font-size="13" fill="#1a1a1a">Heavy solid outline, cross marks: Bundelkhand, on granite and gneiss</text>
<text x="490" y="280" font-size="13" fill="#1a1a1a">Both names are regional, and sources draw their edges differently.</text>

<line x1="40" y1="322" x2="960" y2="322" stroke="#999999" stroke-width="1"/>
<text x="40" y="346" font-size="17" font-weight="bold" fill="#1a1a1a">B. Where a raindrop can go</text>
<text x="40" y="366" font-size="13" fill="#1a1a1a">Schematic cross-sections. Vertical scale exaggerated, not to scale.</text>
<text x="40" y="392" font-size="13" font-weight="bold" fill="#1a1a1a">Malwa: basalt with deep clay soil</text>
<text x="520" y="392" font-size="13" font-weight="bold" fill="#1a1a1a">Bundelkhand: granite and gneiss with thin soil</text>

<rect x="40" y="440" width="440" height="44" fill="url(#geo-black)"/>
<rect x="40" y="484" width="440" height="50" fill="url(#geo-basalt)"/>
<rect x="40" y="534" width="440" height="106" fill="url(#geo-basalt)"/>
<line x1="40" y1="534" x2="480" y2="534" stroke="#1a1a1a" stroke-width="2"/>
<line x1="40" y1="575" x2="480" y2="575" stroke="#1a1a1a" stroke-width="2"/>
<line x1="40" y1="610" x2="480" y2="610" stroke="#1a1a1a" stroke-width="2"/>
<line x1="150" y1="484" x2="150" y2="640" stroke="#1a1a1a" stroke-width="1.5" stroke-dasharray="6 4"/>
<line x1="260" y1="484" x2="260" y2="640" stroke="#1a1a1a" stroke-width="1.5" stroke-dasharray="6 4"/>
<line x1="380" y1="484" x2="380" y2="640" stroke="#1a1a1a" stroke-width="1.5" stroke-dasharray="6 4"/>
<line x1="40" y1="520" x2="480" y2="520" stroke="#1a1a1a" stroke-width="3" stroke-dasharray="2 6" stroke-linecap="round"/>
<line x1="40" y1="440" x2="480" y2="440" stroke="#1a1a1a" stroke-width="3"/>
<line x1="100" y1="400" x2="100" y2="436" stroke="#1a1a1a" stroke-width="3" marker-end="url(#geo-arrow)"/>
<line x1="200" y1="400" x2="200" y2="436" stroke="#1a1a1a" stroke-width="3" marker-end="url(#geo-arrow)"/>
<line x1="300" y1="400" x2="300" y2="436" stroke="#1a1a1a" stroke-width="3" marker-end="url(#geo-arrow)"/>
<line x1="400" y1="400" x2="400" y2="436" stroke="#1a1a1a" stroke-width="3" marker-end="url(#geo-arrow)"/>
<rect x="50" y="451" width="190" height="22" fill="#ffffff"/>
<text x="58" y="466" font-size="12" fill="#1a1a1a">Deep clay soil (regur)</text>
<rect x="50" y="490" width="210" height="22" fill="#ffffff"/>
<text x="58" y="505" font-size="12" fill="#1a1a1a">Weathered basalt, with joints</text>
<rect x="290" y="497" width="180" height="20" fill="#ffffff"/>
<text x="298" y="511" font-size="12" fill="#1a1a1a">Water table (dotted)</text>
<rect x="50" y="548" width="170" height="22" fill="#ffffff"/>
<text x="58" y="563" font-size="12" fill="#1a1a1a">Stacked lava flows</text>
<text x="40" y="662" font-size="12" fill="#1a1a1a">Dry clay cracks and admits early rain. Wet clay swells and sheds the rest.</text>

<rect x="520" y="440" width="440" height="26" fill="url(#geo-sand)"/>
<rect x="520" y="466" width="440" height="34" fill="url(#geo-granite)"/>
<rect x="520" y="500" width="440" height="140" fill="url(#geo-granite)"/>
<polygon points="600,440 640,412 700,412 740,440" fill="url(#geo-granite)" stroke="#1a1a1a" stroke-width="2"/>
<line x1="520" y1="500" x2="960" y2="500" stroke="#1a1a1a" stroke-width="2"/>
<line x1="580" y1="500" x2="620" y2="640" stroke="#1a1a1a" stroke-width="1.5" stroke-dasharray="6 4"/>
<line x1="700" y1="500" x2="660" y2="640" stroke="#1a1a1a" stroke-width="1.5" stroke-dasharray="6 4"/>
<line x1="820" y1="500" x2="860" y2="640" stroke="#1a1a1a" stroke-width="1.5" stroke-dasharray="6 4"/>
<line x1="520" y1="585" x2="960" y2="585" stroke="#1a1a1a" stroke-width="3" stroke-dasharray="2 6" stroke-linecap="round"/>
<line x1="520" y1="440" x2="600" y2="440" stroke="#1a1a1a" stroke-width="3"/>
<line x1="740" y1="440" x2="960" y2="440" stroke="#1a1a1a" stroke-width="3"/>
<line x1="550" y1="400" x2="550" y2="436" stroke="#1a1a1a" stroke-width="3" marker-end="url(#geo-arrow)"/>
<line x1="670" y1="400" x2="670" y2="408" stroke="#1a1a1a" stroke-width="3" marker-end="url(#geo-arrow)"/>
<line x1="850" y1="400" x2="850" y2="436" stroke="#1a1a1a" stroke-width="3" marker-end="url(#geo-arrow)"/>
<line x1="920" y1="400" x2="920" y2="436" stroke="#1a1a1a" stroke-width="3" marker-end="url(#geo-arrow)"/>
<line x1="745" y1="430" x2="815" y2="430" stroke="#1a1a1a" stroke-width="3" marker-end="url(#geo-arrow)"/>
<text x="752" y="422" font-size="12" font-style="italic" fill="#1a1a1a">Runoff</text>
<rect x="770" y="444" width="180" height="18" fill="#ffffff"/>
<text x="778" y="458" font-size="12" fill="#1a1a1a">Thin, light soil</text>
<rect x="530" y="472" width="170" height="20" fill="#ffffff"/>
<text x="538" y="486" font-size="12" fill="#1a1a1a">Thin weathered layer</text>
<rect x="530" y="515" width="170" height="20" fill="#ffffff"/>
<text x="538" y="529" font-size="12" fill="#1a1a1a">Fractured granite</text>
<rect x="740" y="591" width="210" height="20" fill="#ffffff"/>
<text x="748" y="605" font-size="12" fill="#1a1a1a">Water table, fed by fractures</text>
<text x="520" y="662" font-size="12" fill="#1a1a1a">Thin soil and slope shed rain. Fractures take water and hold little.</text>

<text x="40" y="692" font-size="12" fill="#1a1a1a">Dotted line: water table. Dashed vertical lines: joints. Dashed slanted lines: fractures. Arrows from above: rain. Raised block: rocky outcrop.</text>
<text x="40" y="714" font-size="12" fill="#1a1a1a">Schematic only. No rainfall, depth, area or elevation figure is shown on this page.</text>
</svg>
<figcaption>Top: a locator showing the two regions and the directions their rivers take, with no boundary drawn. Bottom: two schematic cross-sections showing what each kind of rock and soil does with the same rain. Drawn for this page as an explanatory schematic.</figcaption>
<div class="sr-only visual-twin">
<p><strong>Text version of the figure.</strong></p>
<p>Panel A, a schematic locator, not to scale, with no administrative boundary. The Ganga-Yamuna plain is to the north and the Vindhyan scarp side to the south. The Aravalli side is to the west. Malwa, on basalt, is shown to the left with a dashed outline and line hatching. Bundelkhand, on granite and gneiss, is shown to its right with a heavy solid outline and cross marks. Three numbered arrows show drainage:</p>
<ol>
<li>Northward from Malwa: the Chambal and its tributaries, then the Yamuna.</li>
<li>From Malwa's western edge: the Mahi, toward the Arabian Sea.</li>
<li>North-eastward from Bundelkhand: the Betwa, Ken and Dhasan, then the Yamuna.</li>
</ol>
<p>Both names are regional, and sources draw their edges differently.</p>
<p>Panel B, two schematic cross-sections with the vertical scale exaggerated. In both, rain falls from above.</p>
<p>Malwa, basalt with deep clay soil, from the top down:</p>
<ol>
<li>Deep clay soil (regur), shown dark.</li>
<li>Weathered basalt with joints, which are the dashed vertical lines. The water table, a dotted line, lies in this layer.</li>
<li>Stacked lava flows below, drawn as horizontal layers.</li>
</ol>
<p>Dry clay cracks and admits early rain. Wet clay swells and sheds the rest.</p>
<p>Bundelkhand, granite and gneiss with thin soil, from the top down:</p>
<ol>
<li>Thin, light soil. A raised block of bare rock, a rocky outcrop, stands above the surface, and an arrow shows runoff along the ground.</li>
<li>A thin weathered layer.</li>
<li>Fractured granite, with fractures drawn as dashed slanted lines. The water table, a dotted line, lies deeper and is fed by the fractures.</li>
</ol>
<p>Thin soil and slope shed rain. Fractures take water and hold little.</p>
<p>Legend: dotted line is the water table, dashed vertical lines are joints, dashed slanted lines are fractures, arrows from above are rain. Schematic only. No rainfall, depth, area or elevation figure is shown on this page.</p>
</div>
</figure>

<h2>Rivers: one watershed, two roads to the Yamuna</h2>

<p>Because Malwa is a plateau, the streams that leave it can head different ways. Most flow north. The Chambal and its tributaries carry water off the plateau and into the Yamuna, which joins the Ganga and then reaches the Bay of Bengal. The western edge sends some water the other way. The Mahi turns toward the Arabian Sea. So a raindrop on Malwa has two possible oceans, and which one it reaches depends on which side of a ridge it lands.</p>

<p>Bundelkhand's rivers share a direction. The Betwa, the Ken and the Dhasan run north-eastward and meet the Yamuna. They flow over hard crystalline rock and across the rocky terrain, and their beds and valleys follow its hardness. The Betwa links the two regions, since it rises on the Malwa side and crosses into Bundelkhand, so one river belongs to both stories.</p>

<h2>What grows where the water stays</h2>

<p>Farmers plan around two clocks, the monsoon and the water the ground can keep once the monsoon ends. Deep clay soil keeps moisture, so a crop sown after the rains can draw on what the soil stored. Thin, coarse soil keeps less, so a crop there depends more on how well the rain fell and on whether any irrigation exists.</p>

<p>Standard agricultural references name soybean, wheat and gram among the crops of Malwa, and pulses such as gram, together with oilseeds, among those of Bundelkhand. Read these as pointers to check against a dated source. Notice how the mechanism explains the logic. A rainy-season crop needs the monsoon itself. A winter crop sown afterward needs stored moisture or irrigation. A region that stores less and irrigates less will tend to depend more on the first, and a bad monsoon will land harder there.</p>

<h2>Try it on three situations</h2>

<p><strong>Situation one.</strong> A patch of dark soil is found on a granite upland in Bundelkhand. Does this disprove the basalt-and-black-soil rule?</p>
<p>Work it through. It does not. The rule describes the main pattern, where the parent rock is basalt. Soil also depends on slope and on how fine material has moved, so dark soil can collect in a hollow on granite country. The right answer is to state the rule and name the exception together.</p>

<p><strong>Situation two.</strong> Two days of heavy rain fall on a deep clay field in Malwa and on a thin sandy field over granite in Bundelkhand. Where is runoff likely to start sooner, and why?</p>
<p>Work it through. On thin soil over rock, the ground fills and rain that cannot enter runs off, especially on a slope. In the clay field, early rain can enter through dry cracks, but once the clay swells the surface seals. So the answer is not "never" for either. Say what each surface does at each stage, and state what you are not claiming.</p>

<p><strong>Situation three.</strong> A stream starts on the plateau near Malwa's western edge. A student says all Malwa's water must end in the Bay of Bengal. Is that right?</p>
<p>Work it through. No. Most of Malwa drains north by the Chambal system to the Yamuna, which does reach the Bay of Bengal. But a river on the western edge, the Mahi, turns toward the Arabian Sea. The answer depends on which side of the watershed the stream starts.</p>

<h2>Three traps</h2>

<p>First, a plateau is a raised level of land and need not be flat. Malwa is rolling and Bundelkhand is rocky. Second, regur is the soil of weathered basalt, and not every dark soil is regur. Third, hard rock stores water in cracks and not in pores, so a well's yield says as much about where it was dug as about the region. In an exam, any figure you quote about these regions should carry the year it was measured and the body that measured it.</p>
</article>
```

# Part 3. Geography verification register rows G-01 to G-24 (all NOT RUN)

Sources to open (Auditor 1): an NCERT Geography text and the National Atlas as T2 for physiography, drainage and soils. For T1 and measured data, use the Geological Survey of India for geology, the Central Ground Water Board for groundwater, and the India Meteorological Department for rainfall. Add the Directorate of Economics and Statistics for crops. Any boundary comes from the authority chosen under N3.

| ID | Claim | Needs | Exit |
|---|---|---|---|
| G-01 | Malwa: east of the Aravalli, north of the Vindhyan scarp, drains mostly northward | T2 | Yes |
| G-02 | Bundelkhand: north-east of Malwa, south of the Ganga-Yamuna plain, across UP and MP | T2 | Yes |
| G-03 | Both names are regional, and sources draw the edges differently (N3) | T2 | Yes |
| G-04 | Much of Malwa rests on the Deccan Traps (basalt). **Check: the north-east of Malwa may include other rock.** | T2, GSI | Yes |
| G-05 | Bundelkhand's base is granite and gneiss. **Check Vindhyan sedimentary rock at the margins.** | GSI | Yes |
| G-06 | Malwa relief: gently rolling, shallow valleys. Bundelkhand: undulating, rocky, ridges and outcrops | T2 | |
| G-07 | Malwa drains north by the Chambal and tributaries to the Yamuna, then to the Bay of Bengal | T2 | Yes |
| G-08 | The Mahi on Malwa's western edge flows toward the Arabian Sea | T2 | Yes |
| G-09 | Bundelkhand's Betwa, Ken and Dhasan flow north-east to the Yamuna | T2 | Yes |
| G-10 | The Betwa rises on the Malwa side and crosses into Bundelkhand. **Weakest drainage claim.** | T2 | |
| G-11 | Regur forms from weathered basalt, is clay-rich, swells when wet, cracks when dry, and holds moisture | T2 | Yes |
| G-12 | Bundelkhand has lighter, red or sandy soils and also darker types, in hollows. **Weakest soil claim. Optional insertion: the local soil names.** | T2, ICAR | Yes |
| G-13 | Hard rock stores water in the weathered zone and fractures, with highly variable yield | T2, CGWB | Yes |
| G-14 | Malwa's basalt stores water in the weathered top, joints and inter-flow zones | CGWB | |
| G-15 | Bundelkhand's granite stores water in a thin weathered layer and fractures, with limited storage | CGWB | |
| G-16 | Dry clay cracks admit early rain, wet clay seals. **Weak, effect on recharge.** | T2 | |
| G-17 | Soybean, wheat and gram among Malwa's crops | T2, DES | |
| G-18 | Pulses such as gram, with oilseeds, among Bundelkhand's crops | T2, DES | |
| G-19 | Winter crops depend on stored moisture or irrigation, and the framing "will tend to depend" is a reasoned inference | T2 | |
| G-20 | The Ganga plain stores groundwater in alluvium and the contrast is correctly drawn | T2 | |
| G-21 | The figure: arrow directions, labels, outlines, "not to scale" and "no figure" are true, and the twin is in parity | Page check | Yes |
| G-22 | Each of Situations one to three has one defensible answer | Auditor 2 | Yes |
| G-23 | No unsourced frequency or strength word remains ("much of", "tends to", "most", "in many places") | Page scan | |
| G-24 | Dated figure slots F1 to F4 in Part 4 are filled, or the page stays figure-free | See Part 4 | |

**Weak points in my own draft, found before sending:**
- G-10, G-12 and G-16 are the three claims I am least sure of.
- "In many places reddish", "much of Malwa" and "most flow north" are quantity words with no source (G-23).
- The sentence "The Betwa links the two regions" depends on G-10.
- The page has no learner-facing Hindi names, so a Hindi-medium reader may miss the local soil vocabulary.
- No learner has read the page, and the figure's greyscale legibility is untested.

# Part 4. Held figure slots (not in the page)

Each slot is filled only by Auditor 1 from an opened source. The sentence stays out of the page until every field is real. **The bracket placeholders must not ship.**

| Slot | Figure | Source to open | Record |
|---|---|---|---|
| F1 | Normal annual rainfall for a named district in each region | IMD district normals | Period, district, value |
| F2 | Stage of groundwater extraction for the same districts | CGWB assessment | Assessment year, value |
| F3 | Major crop area for the same districts | DES agricultural statistics | Year, crop, area |
| F4 | Elevation range of the two plateaus | Survey of India or National Atlas | Source, value |

Insertion template: "In [year], [body] recorded [value] for [district]." Use the same districts in both regions, so the comparison is fair. Pick named districts only after N3 is settled.

# Part 5. Compact Auditor 2 falsification list for Geography

A non-author administers it. Scoring is K, P or T. Expected answers are reasoning, not source.

| ID | Item |
|---|---|
| TX1 | "Granite always gives red soil." Answer with one counterexample from the page's logic. |
| TX2 | A well on basalt yields little while a neighbour's yields well. Explain without saying the aquifer is bad. |
| TX3 | A river is found rising on the western edge of the plateau. Where does it go, and what must you check first? |
| TX4 | A good monsoon followed by a winter crop failure on thin soil. Give two mechanism-based reasons and say what the page does not claim. |
| F1 | Find any sentence that implies one region has more groundwater. |
| F2 | Find any boundary, area, elevation or rainfall figure. The page should have none. |
| F3 | Does the drainage figure's arrow 2 imply the whole western plateau drains west? |
| F4 | Print the figure in greyscale. Can the soil and rock patterns be told apart? |
| F5 | Does the figure's water table in the right section imply that granite has more water than basalt because it is drawn deeper? |
| F6 | Do the SVG text and the twin differ or double-read? |

# Part 6. Ledger proposals (none written)

- **DL-0124:** Economy P6 draft v0.2 written, with D1, D3, D7, D8 and D9 applied. D2, D5, D6 are held, D4 is for Auditor 3, and D10 ("last resort") is newly found.
- **DL-0125:** Geography P6 draft v0.1 written, with 24 register rows NOT RUN.
- **DL-0126:** N3 default applied: no boundary is drawn and a schematic locator is used. The default stands until the owner names an authority.
- **DL-0127:** Geography figure slots F1 to F4 are held, and the page carries no measured figure.

# Part 7. Status counts (units stated)

- **P6 drafts written: 5 / 5.** All five topics now have a first draft. Economy has a v0.2.
- **In the repository: 2 / 5** (owner-stated, unverified by me). Economy v0.1 or v0.2, Language and Geography are not yet in.
- **Verified: 0 / 5.**
- **Register rows closed: 0 / 125** (1858: 30, Article 136: 17, Economy: 37, Language: 17, Geography: 24).
- **Quick Recaps: 2 skeletons, 0 publishable.** Economy, Language and Geography have none.
- **Auditor 2 sets written: 4 full, 1 compact**, administered 0.
- **Self-review defects (Economy): 10 found, 5 applied, 3 held for rows, 1 for Auditor 3, 1 new.**
- **Topics released: 0 / 5.**
- **Ledger records written: 0.**
- **Owner items resolved: 0 / 16.**
- `python tools/nodash.py`: NOT RUN on any draft.

# Doubts, with options and a recommendation

1. **Figures in Geography.** You asked for dated figures and the page has none. *Options:* (a) keep it figure-free until Auditor 1 fills slots F1 to F4; (b) you paste a district-level dataset and I place it; (c) accept recall figures marked unverified in the register only. *Recommend (a), or (b) if you have the data.* Recall is how a wrong number reaches a learner.
2. **Basalt-and-black versus red-and-sandy.** Your brief framed it as a clean split. I taught it as a main pattern with a stated exception (G-12). *Recommend keeping the exception.* An examiner can ask it, and the clean version would be marked wrong.
3. **Economy D2 and D10.** Both are in a page that is in the repository or soon will be. *Recommend* patching D10 now, since it needs no source, and holding D2 for E-36.
4. **Boundary authority (N3).** Without it, any later map must stay schematic. *Options:* name an authority (such as a state government map or the Survey of India), or keep the locator. *Recommend keeping the locator* until a human chooses.

# Next step

All five drafts exist, so the work moves from writing to verifying. The recommended order:

1. **Auditor 1 opens the registers.** Start with the exit rows, because they gate release.
2. **A non-author administers the Auditor 2 sets.**
3. **Revision 2** for each topic, with every change mapped to a row.
4. **Quick Recap skeletons** for Economy, Language and Geography. I can write these now with no source access.

The default is the three missing Quick Recap skeletons plus Economy v0.3 with D10 patched. Say "next" for that, or name something else.

# Short answer: not all done

The five drafts exist, and the five-draft count is the only thing that is complete. Nothing is verified, and the visual layer has never been specified as a system. Below is what is left, then the visual architecture you asked about, built so no count is hardcoded.

## What is still open

| Area | Open item | Blocked by |
|---|---|---|
| Verification | 125 register rows NOT RUN, Auditor 1 has opened none | A human with source access |
| Pedagogy | 5 Auditor 2 sets written, none administered | A non-author |
| Learner evidence | No human has read any page (L1 not run) | Q9, recruiting 3 to 5 people |
| Quick Recaps | 2 skeletons, 3 topics have none | Me, no blocker |
| Economy | D2, D5, D6 held for rows, D10 unpatched, D4 for Auditor 3 | E-33, E-34, E-36 |
| Geography | Figure slots F1 to F4 empty, N3 unresolved | A boundary authority, district data |
| Repository | Economy, Language and Geography not yet committed | You |
| Technical | `nodash.py`, build and `git diff --check` not run on any draft | Implementor 1 |
| Planning files | K0 inventory template, charter review packets, 12-section coverage map | You paste the section list |
| Question record | The 13-field question record is missing from my context | You re-paste it |
| Owner items | Q1 to Q10 and N1 to N6 unresolved, defaults apply | You |
| Rights | Omni Flow terms (Q4) unconfirmed | You |
| Visuals | No visual system spec, no visual ledger, no format policy | This answer |

## A defect I found while thinking about this

**V1: text in my four SVGs may be too small on a phone.** Each figure uses a 1000-unit-wide viewBox with 11 to 13 unit text. This is arithmetic, not a test. Scaled to a 360 px screen, 12 units becomes about 4.3 px. On an A4 print with a 170 mm text column it is about 2 mm, roughly 6 pt. Both are poor. The twins save screen-reader users, but sighted learners on phones lose the figure. This affects Economy, Language and Geography (two panels each) and probably the Article 136 flowchart. It is a real defect in every figure I have delivered.

*Options:*
- **(a)** Set a minimum effective text size, then design each viewBox for the narrowest supported width.
- **(b)** Split two-panel figures into separate single-purpose SVGs.
- **(c)** Provide a portrait variant for narrow screens.

*Recommend (a) plus (b).* Splitting also gives each SVG one question, one twin and one set of register rows. I propose the minimum as a measured effective size at the narrowest width, set by Auditor 3 (new item N7).

# How many visuals: derive, never hardcode

Three structurally different ways to decide the count:

| Approach | How it works | Strength | Weakness |
|---|---|---|---|
| **A. Question-derived** | List the questions a learner must be able to answer. Each question gets a visual only if text alone fails it. Count falls out. | Counts follow learning need. Non-applicability is explained per question. | Needs a good question list. |
| **B. Tier menu** | Pick 3, 6, 12 or 20 by topic size. | Easy to plan and budget. | Hardcodes the count. Pads small topics, starves large ones. |
| **C. Budget-first** | Start from the 22-per-batch limit and allocate. | Controls cost. | Cost drives pedagogy. |

**Recommend A.** Use B's numbers only as labels for what A produced ("this topic landed at 6"), and use C only as a ceiling, never a target.

## The per-question test

For each outcome under the G1 charter, I generate the learner questions. Then I ask, in order:

1. Is the question spatial (where), temporal (order or when), structural (who relates to whom), process (what flows to what), quantitative (how much), comparative (how do these differ) or a decision (which one applies)?
2. Can a sentence with three or fewer items answer it? If yes, no visual, and the reason is recorded as non-applicability.
3. Would text force the learner to hold more than about four relations in mind at once? If yes, a visual earns its place.
4. Would one visual serve several nearby questions? Cluster them, but never beyond one clear question per visual.
5. Does a source need to be seen against the learner's reading (a clause, a letter, an excerpt)? Then use an annotated source, not a diagram.

The "four" and "three" are my working numbers, not rules. A consultant or Auditor 2 may revise them.

**Retirement rule:** a visual stays only if it beats a text-only control in at least an L0 test, and in L1 once available. Otherwise it is dropped and the drop is logged. Cost counts here too. Every visual carries a source row, a twin, a greyscale check, a print check, a legibility check and a staleness risk.

## One record per visual (replaces any fixed count)

| Field | Meaning |
|---|---|
| `visual_id` | Immutable ID |
| `question` | The learner question it answers |
| `outcome_id` | The G1 outcome it serves |
| `role` | Orientation, mechanism, comparison, decision, annotated source, narrative beat, retrieval or recap |
| `representation` | Matrix, flow, timeline, locator, section, courtroom, storyboard or other |
| `claim_rows` | Register rows it asserts |
| `format` | SVG source, raster, or both |
| `twin_ref` | Its `visual-twin` |
| `image_role` | None, atmosphere only, or meaning (meaning never in raster) |
| `legibility` | Effective text size at the narrowest width |
| `status` | The scene state machine, or `drawn`, `reviewed`, `accepted`, `retired` |
| `retire_reason` | Filled if dropped |

## Storytelling with many images

A 20-image story is possible, but it is a result and not a plan. The safe order:

1. Write the **beat sheet in text first**, with no images. Each beat has one learning job.
2. For each beat, apply the test above. Many beats need prose only.
3. A beat earns an image only if atmosphere or a human moment helps memory. A beat earns an SVG only if it carries meaning.
4. Every image sits under an SVG with a teacher-style explanation and carries no embedded text.
5. Check cost before drawing. Twenty scenes means twenty prompts, twenty reviews, twenty twins and possibly twenty fallbacks. That fits one 22-image batch only in the narrowest sense.

For my five topics I would expect story images only where a real scene exists, such as the Allahabad reading in the 1858 page, held at SC-1858-01 until a source is found. Article 136, Economy and Language would use diagrams, not scenes.

# Formats: what to use and what not to

| Format | Use it for | Accessible | Web | Print | Verdict |
|---|---|---|---|---|---|
| **SVG** | All meaning: labels, flows, matrices, locators | Yes, with title, desc and twin | Yes | Vector, needs `print-color-adjust` | **Source of truth** |
| **PNG, WebP, AVIF** | Generated atmosphere images with no text | Needs alt text | Yes | Resolution-bound | Atmosphere only |
| **PDF (vector)** | Print export, produced by the build | Poor unless tagged | No | Excellent | Output, not source |
| **EPS** | Legacy print interchange | No | No | Yes | Do not store |
| **AI (Adobe)** | Designer working file | No | No | Needs Adobe | Do not store as source |
| **Text diagram languages (Mermaid, Graphviz, D2)** | Diagrams as reviewable text that compile to SVG | Needs a twin | Via SVG | Via SVG | Optional, for flow and graph types |
| **Data-driven charts (for example Vega-Lite)** | Real numeric charts once verified data exists | Needs a twin | Via SVG | Via SVG | Only when numbers are sourced |
| **Animated SVG, Lottie, JavaScript widgets** | Nothing | Risky | Needs JS or animation | No | Conflicts with the no-JS invariant, so not for core content |

These tool names are my recall. I have not checked availability, licence or fit, and nothing gets installed without approval. **Recommend:** SVG is the only source format. PDF is generated from SVG at build. Raster is for atmosphere only. EPS and AI never enter the repository, because they carry no text twin, hide diffs and break the "static book carries all content" rule.

# A visual inventory, proposed (not hardcoded)

These are proposals from the questions each page already raises. A consultant must confirm or change them, and the counts are outputs of the test, not targets.

| Topic | Current | Candidate visuals the questions suggest | Likely count |
|---|---|---|---|
| Article 136 | One flowchart | Fixed routes against the discretionary door (comparison), two stages (timeline), annotated clause text (source, inline) | about 3 |
| 1858 | One before and after matrix | Matrix, annotated Act against Proclamation, Allahabad scene (conditional) | 2 to 3 |
| Economy | One two-panel figure | Corridor (alone), five hand-offs (alone), bank balance sheet wedge, tool taxonomy | about 4 |
| Geography | One two-panel figure | Locator (alone), drainage, two sections, rain-to-aquifer sequence | about 4 |
| Language | One two-panel figure | Voice swap (alone), decision tree (alone), dangling participle, letter before and after | about 4 |

The sum is roughly 17 to 18, far below a 22-image batch, and most are SVG. Raster images would be requested only for scenes. These counts are my reading of the pages, not a decision.

# Ledger proposals (none written)

- **DL-0128:** question-derived visual count, with tier labels as outputs only.
- **DL-0129:** the per-visual record fields above.
- **DL-0130:** SVG as sole source, PDF as build output, raster for atmosphere only, and EPS and AI excluded from the repository.
- **DL-0131:** minimum effective text size rule, with defect V1 logged against four figures.
- **DL-0132:** the storyboard-first rule for multi-image stories.

# Counts (units stated)

- P6 drafts written: 5 / 5. In the repository: 2 / 5, owner-stated and unverified.
- Verified: 0 / 5.
- Register rows closed: 0 / 125.
- Figures drawn: 5 figures with 8 panels, as I recall, none greyscale-tested or legibility-tested.
- Visuals proposed by derivation: about 17 to 18, none confirmed.
- Quick Recaps: 2 skeletons, 0 publishable.
- Owner items resolved: 0 / 16. New: N7 minimum text size, N8 format policy, N9 whether visuals are retired on test evidence.
- Ledger written: 0. `nodash.py`: NOT RUN.

# Doubts, with options and a recommendation

1. **Split the existing two-panel figures now?** *Options:* split in Revision 2, or split before anyone reviews. *Recommend before review,* so Auditor 1 and Auditor 3 check the final shape once.
2. **Who confirms the inventory?** *Options:* a different AI as consultant, a human teacher, or both. *Recommend both,* since a different AI shares blind spots with me.
3. **Text diagram languages.** They give clean diffs but weaker layout control. *Recommend allowing them only for flow and graph types,* and keeping hand-drawn SVG for everything else.

# Next step

The recommended default is **Economy v0.3 (D10 patched, V1 and the split applied to its figure), plus Quick Recap skeletons for Economy, Language and Geography.** The alternative is a **visual question inventory** for one topic, written as per-question records with the test applied. Both need no source access. Say "next" for the default, or name the inventory and a topic.
# Part 1. Economy v0.3

I applied D10 and rebuilt the figure for narrow screens. I wrote v0.2 and I wrote v0.3, so neither is independently reviewed. Nothing here is accepted or verified.

| Change | What I did | Rows |
|---|---|---|
| D10 | Situation one no longer says "as a blunt last resort". It now reads "or a rise in CRR, which acts on every bank at once", which matches the D7 mechanism wording. | E-37 |
| V1 and the split | The two-panel figure is now two single-purpose figures. `rbimp-fig-1` is the corridor and `rbimp-fig-2` is the five hand-offs. Each has its own twin. | E-30, E-38 |
| V1 sizing | Each viewBox is 480 units wide, and every label is at least 16 units. Fine print I had in the old figure is gone. The detail moved to the prose and the twins. | E-38 |
| New D13 | The old caption said the schematic was "drawn from the RBI Act, 1934 and the Reserve Bank's published operating framework". I have not opened either, so that was a provenance claim I could not support. The captions now say only "drawn for this page". | none |
| Desc shortened | The SVG `desc` is now two sentences that point to the twin. Before, it repeated the twin, and a screen reader would have read the content twice. Auditor 3 should confirm parity. | none |
| Cross-reference | "In the second panel of the figure" became "in the second figure". | none |

**Found while rebuilding, not applied, and I recommend applying both with your go-ahead:**
- **D11.** The opening says "the Governor announces". The page now says the committee decides, so the sentence should read "the Reserve Bank announces the committee's decision". It is source-independent, under E-08 and E-13.
- **D12.** Unsourced frequency and strength words remain: "tends to stay inside", "mostly deposits", "a large share", "mostly as government securities", "Students often reverse" and "often said". Each needs a source or a softer verb. This is the E-37 scan.

**Still held:** D2 (E-36), D5 and D6 (E-33, E-34), and D4 (Auditor 3).

**New row:** E-38 asks Auditor 3 to measure the effective text size of both figures at the narrowest supported width, against N7.

```html
<article class="topic" id="rbimp-p6-v0-3">
<h1>A rate cut on Friday, an unchanged EMI on Monday</h1>

<p>Picture a schoolteacher in Indore, call her Meera, an imagined borrower who took a home loan some years ago. On a Friday morning the Governor of the Reserve Bank announces that the policy repo rate is being cut. Channels run the news under a bright banner. Meera does what anyone would do. She checks her loan account that evening, and then she calls the bank on Monday. Her instalment has not moved. The relationship manager is polite and unhelpful: "Madam, your rate will change on your reset date, and by how much depends on your loan."</p>

<p>Meera is not being cheated, and she has not misread the news. She has made one quiet assumption, that the repo rate is her rate. It is not. The repo rate is a price in a market Meera cannot enter, the market where banks borrow money from the central bank for short periods. To see why her instalment waits, we have to follow the cut out of that market and along the pipes until it reaches her. On the way we will meet the other tools the Bank holds, and the six-member committee that Parliament made responsible for the decision.</p>

<h2>The price of money for a night</h2>

<p>Every bank ends each working day with a mismatch. Depositors withdrew more than expected, or a large borrower drew down a limit, or tax payments drained cash. Some banks end the day short and others end it with more than they need. The system needs a place to settle these gaps overnight, and the Reserve Bank provides one through its Liquidity Adjustment Facility.</p>

<p>The central instrument is the repo, short for repurchase. A bank that is short of cash sells government securities to the Reserve Bank and agrees to buy them back the next day at a slightly higher price. The difference is interest, and the annual rate on it is the repo rate. Think of it as a loan with collateral: the securities are the pledge and the cash is the loan. When the committee announces the policy repo rate, this is the rate that moves.</p>

<p>The mirror image is the reverse repo. Here the Reserve Bank takes cash from a bank and hands over securities for a short period. The name is chosen from the Reserve Bank's side of the counter. When the Bank lends, it is a repo. When the Bank borrows, it is a reverse repo. Students often reverse the direction because they picture the bank's side, so fix the viewpoint first and always ask whose counter you are standing at.</p>

<p>For years the reverse repo rate formed the floor of the system, because no bank would lend to another bank below what it could earn from the Reserve Bank. Two later changes reshaped this. <span data-claim="E-03">Through the Finance Act of 2018, Parliament amended the RBI Act so that the Bank could accept deposits from banks without giving securities in return. In 2022 the Bank put that power to work as the Standing Deposit Facility, or SDF, and made the SDF rate the floor.</span> The practical gain is that the Bank no longer needs a stock of securities to hand over each time banks want to park cash.</p>

<p><span data-claim="E-04">The ceiling is the Marginal Standing Facility, or MSF, in place since 2011.</span> A bank that has run out of room at the repo window can borrow overnight against government securities, including by dipping into the securities it is already required to hold as its SLR, at a rate above the repo rate. It is a penalty rate. A bank uses it when nothing cheaper will do.</p>

<p>The fixed rate reverse repo still exists, but its rate is now set separately and no longer marks the floor. Alongside the fixed windows, the Bank also runs variable rate operations in which the rate is found by auction rather than announced, and it uses them to fine-tune the cash in the system on particular days. Keep the two ideas apart. Fixed windows send a price signal. Auctions manage the quantity of cash on the day.</p>

<h2>Three rates make a corridor</h2>

<p>Put the three together and you get a corridor. The SDF rate is the floor, the MSF rate is the ceiling, and the policy repo rate sits between them, with the SDF rate and the MSF rate each fixed at a margin the Bank announces. The logic is that of any market with an outside option. A bank with spare cash will not lend to another bank below the SDF rate, because it can earn the SDF rate from the Reserve Bank without risk. A bank that is short of cash will not pay another bank more than the MSF rate, because it can borrow from the Reserve Bank at that rate. So the overnight rate between banks, the weighted average call rate, which the Bank treats as the operating target of its policy, tends to stay inside the corridor.</p>

<p>Where it sits inside depends on the mood of the system. When banks collectively hold more cash than they need, the call rate drifts toward the floor. When cash is scarce, it presses toward the ceiling. The committee chooses the repo rate, which is the signal, but liquidity decides how closely the market follows it. This is the first place where a policy decision and its effect can part company. Study the figure before reading on.</p>

<figure class="visual" id="rbimp-fig-1">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 520" role="img" aria-labelledby="rbimp-c-title rbimp-c-desc" style="width:100%;max-width:560px;height:auto;font-family:Arial,Helvetica,sans-serif;print-color-adjust:exact;-webkit-print-color-adjust:exact">
<title id="rbimp-c-title">The policy rate corridor</title>
<desc id="rbimp-c-desc">Three rates in order from top to bottom: the MSF rate as the ceiling, the policy repo rate, and the SDF rate as the floor. The overnight call rate varies between floor and ceiling. The full text version follows the figure.</desc>
<defs>
<marker id="rbimp-c-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#1a1a1a"/></marker>
<pattern id="rbimp-hatch" patternUnits="userSpaceOnUse" width="8" height="8"><path d="M0 8L8 0" stroke="#1a1a1a" stroke-width="1"/></pattern>
</defs>
<rect x="0" y="0" width="480" height="520" fill="#ffffff"/>
<text x="30" y="28" font-size="18" font-weight="bold" fill="#1a1a1a">The rate corridor</text>
<text x="30" y="52" font-size="16" fill="#1a1a1a">Schematic, not to scale</text>

<rect x="30" y="90" width="170" height="180" fill="#e9eef7"/>
<rect x="30" y="90" width="170" height="180" fill="url(#rbimp-hatch)"/>
<line x1="30" y1="90" x2="200" y2="90" stroke="#1a1a1a" stroke-width="3" stroke-dasharray="14 7"/>
<line x1="30" y1="180" x2="200" y2="180" stroke="#1a1a1a" stroke-width="5"/>
<line x1="30" y1="270" x2="200" y2="270" stroke="#1a1a1a" stroke-width="4" stroke-dasharray="2 7" stroke-linecap="round"/>
<line x1="115" y1="134" x2="115" y2="226" stroke="#1a1a1a" stroke-width="3" marker-start="url(#rbimp-c-arrow)" marker-end="url(#rbimp-c-arrow)"/>
<rect x="36" y="98" width="158" height="26" fill="#ffffff"/>
<text x="115" y="117" font-size="16" text-anchor="middle" fill="#1a1a1a">Deficit: up</text>
<rect x="36" y="236" width="158" height="26" fill="#ffffff"/>
<text x="115" y="255" font-size="16" text-anchor="middle" fill="#1a1a1a">Surplus: down</text>

<text x="215" y="96" font-size="16" font-weight="bold" fill="#1a1a1a">MSF rate: the ceiling</text>
<text x="215" y="116" font-size="16" fill="#1a1a1a">overnight borrowing</text>
<text x="215" y="186" font-size="16" font-weight="bold" fill="#1a1a1a">Policy repo rate (MPC)</text>
<text x="215" y="206" font-size="16" fill="#1a1a1a">borrow against securities</text>
<text x="215" y="276" font-size="16" font-weight="bold" fill="#1a1a1a">SDF rate: the floor</text>
<text x="215" y="296" font-size="16" fill="#1a1a1a">park cash, no collateral</text>

<text x="30" y="326" font-size="16" fill="#1a1a1a">Hatched band: the overnight call rate,</text>
<text x="30" y="346" font-size="16" fill="#1a1a1a">the operating target, varies with liquidity.</text>

<rect x="30" y="366" width="420" height="64" rx="8" fill="#ffffff" stroke="#1a1a1a" stroke-width="2" stroke-dasharray="3 5"/>
<text x="46" y="392" font-size="16" font-weight="bold" fill="#1a1a1a">Outside the corridor:</text>
<text x="46" y="414" font-size="16" fill="#1a1a1a">fixed rate reverse repo, with its own rate</text>

<text x="30" y="462" font-size="16" fill="#1a1a1a">Rate tools set a price.</text>
<text x="30" y="484" font-size="16" fill="#1a1a1a">Quantity tools (CRR, SLR, OMO) set an amount.</text>
<text x="30" y="510" font-size="16" fill="#1a1a1a">No current rate values are shown.</text>
</svg>
<figcaption>The corridor drawn as an order of rates, not to scale. The hatched band shows where the overnight rate varies. Schematic drawn for this page.</figcaption>
<div class="sr-only visual-twin">
<p><strong>Text version of the figure.</strong></p>
<p>The rate corridor, a schematic that is not to scale. From top to bottom:</p>
<ol>
<li>The MSF rate, the ceiling: overnight borrowing against securities.</li>
<li>The policy repo rate, set by the MPC: borrowing against government securities.</li>
<li>The SDF rate, the floor: surplus cash parked with the Reserve Bank, no collateral.</li>
</ol>
<p>Between the floor and the ceiling is a hatched band with a two-headed arrow. In it the overnight rate between banks, the weighted average call rate and the operating target, varies with liquidity. When banks are short of cash it moves up toward the ceiling. When banks hold surplus cash it moves down toward the floor.</p>
<p>Outside the corridor, the fixed rate reverse repo has its own separately set rate and is no longer the floor. Banks lend cash to the Reserve Bank against securities under it.</p>
<p>Rate tools set a price. Quantity tools, CRR, SLR and OMO, set an amount. No current rate values are shown.</p>
</div>
</figure>

<h2>Who decides, and by what rule</h2>

<p><span data-claim="E-19">Until 2016 the Governor took the decision with expert advice, but there was no committee that Parliament had put in charge. The Finance Act of 2016 amended the RBI Act and added a chapter on monetary policy.</span> It makes a six-member Monetary Policy Committee, the MPC, responsible for determining the policy rate. <span data-claim="E-18">The rate it decides is binding on the Bank.</span></p>

<p><span data-claim="E-08">The six are the Governor, who chairs; the Deputy Governor in charge of monetary policy; one officer of the Bank nominated by the Central Board; and three members appointed by the Central Government.</span> <span data-claim="E-09">The three outside members serve for four years and cannot be reappointed.</span> Notice the balance. Three members come from inside the Bank, three come from outside it, and the chair is one of the insiders.</p>

<p><span data-claim="E-10">Each member has one vote, and decisions go by a majority of the members present and voting.</span> Six members can split three against three, so the Act gives the Governor a second, casting vote in that case. <span data-claim="E-11">Four members form a quorum, and the Governor or, in the Governor's absence, the Deputy Governor must be among them.</span> <span data-claim="E-12">The committee must meet at least four times a year.</span> <span data-claim="E-13">After each meeting the Bank publishes the resolution adopted, and within fourteen days it publishes the minutes, which record each member's vote and statement.</span> <span data-claim="E-14">Every six months it also publishes a Monetary Policy Report that explains the inflation outlook.</span></p>

<p>The committee is not free to choose its own goal. <span data-claim="E-15">The Central Government, in consultation with the Reserve Bank, fixes an inflation target once every five years, measured by the consumer price index, and notifies it.</span> <span data-claim="E-16">The notification that covered April 2021 to March 2026 set the target at 4 percent with a tolerance of 2 percentage points on either side, which makes a comfort band of 2 to 6 percent.</span> Because the target is notified afresh at each five-year turn, when you revise, check which notification is in force.</p>

<p>What happens if the target is missed? The Act defines failure precisely. <span data-claim="E-17">If inflation stays above the upper tolerance level, or below the lower one, for three consecutive quarters, the Bank has failed to meet the target, and it must send the Government a report. The report gives the reasons for the failure, the remedial action proposed, and an estimate of how long it will take to bring inflation back to the target.</span> The consequence is an explanation, not a penalty. Accountability here runs through the duty to explain to the Government.</p>

<h2>The second toolbox: how much money, not what it costs</h2>

<p>So far every tool has been about price. A second family of tools announces no price at all. It changes the quantity of cash and safe assets that banks hold, and so changes how much they are able to lend.</p>

<p>The Cash Reserve Ratio, or CRR, is the share of a bank's net demand and time liabilities that it must keep as cash balances with the Reserve Bank. <span data-claim="E-20">Section 42 of the RBI Act gives the Bank the power to set the percentage, and since the amendment of 2006 the Act no longer fixes a floor or a ceiling for it. The balances earn no interest.</span> A rise in CRR takes cash out of the lending pool at once, for every bank at the same time. It is a blunt tool because it acts on every bank at the same moment, and a cut releases lendable cash in the same blunt way.</p>

<p>The Statutory Liquidity Ratio, or SLR, is a cousin that is easily confused with it. <span data-claim="E-21">Under section 24 of the Banking Regulation Act, 1949, a bank must hold a percentage of its net demand and time liabilities in cash, gold or unencumbered approved securities, and the Act sets a ceiling of 40 percent.</span> The difference is the place and the form. CRR sits with the Reserve Bank, as cash that earns nothing. SLR stays with the bank itself, mostly as government securities that earn interest. SLR also creates a steady demand for government bonds.</p>

<p>Open Market Operations, or OMO, are the Bank's outright purchases and sales of government securities in the market. Unlike a repo, nothing comes back the next day. When the Bank buys securities it pays with cash, and that cash stays in the banking system, so a purchase injects liquidity that lasts. A sale pulls cash out for good. Because OMO also moves the price of government bonds, it carries a signal along the yield curve, away from the overnight market.</p>

<table>
<caption>Seven tools, sorted by what they act on</caption>
<thead><tr><th scope="col">Tool</th><th scope="col">Direction of cash</th><th scope="col">What the Bank decides</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" colspan="3">Rate-based: they set a price</th></tr>
<tr><th scope="row">Repo</th><td>Reserve Bank to bank, for a short period, against government securities</td><td>The rate</td></tr>
<tr><th scope="row">Fixed rate reverse repo</th><td>Bank to Reserve Bank, against securities handed over by the Bank</td><td>Its own separate rate</td></tr>
<tr><th scope="row">SDF</th><td>Bank to Reserve Bank, as a deposit with no collateral</td><td>The rate, which is the floor</td></tr>
<tr><th scope="row">MSF</th><td>Reserve Bank to bank, overnight, against securities</td><td>The rate, which is the ceiling</td></tr>
<tr><th scope="rowgroup" colspan="3">Quantity-based: they set an amount</th></tr>
<tr><th scope="row">CRR</th><td>The bank keeps cash with the Reserve Bank</td><td>A percentage of net demand and time liabilities</td></tr>
<tr><th scope="row">SLR</th><td>The bank keeps liquid assets itself</td><td>A percentage of net demand and time liabilities</td></tr>
<tr><th scope="row">OMO</th><td>Reserve Bank buys or sells securities outright</td><td>The amount, with the price found in the market</td></tr>
</tbody>
</table>

<h2>Why the cut takes the long way round</h2>

<p>Return to Meera's Friday and follow the cut through the five hand-offs in the second figure.</p>

<figure class="visual" id="rbimp-fig-2">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 680" role="img" aria-labelledby="rbimp-h-title rbimp-h-desc" style="width:100%;max-width:560px;height:auto;font-family:Arial,Helvetica,sans-serif;print-color-adjust:exact;-webkit-print-color-adjust:exact">
<title id="rbimp-h-title">Five hand-offs from a repo decision to a borrower's decision</title>
<desc id="rbimp-h-desc">Five steps in order, from the committee's vote to the borrower's decision. The first hand-off is fast, the next two are slower, and the last is slowest and uncertain. The full text version follows the figure.</desc>
<defs>
<marker id="rbimp-h-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#1a1a1a"/></marker>
</defs>
<rect x="0" y="0" width="480" height="680" fill="#ffffff"/>
<text x="30" y="28" font-size="18" font-weight="bold" fill="#1a1a1a">Five hand-offs, in order</text>
<text x="30" y="52" font-size="16" fill="#1a1a1a">Line style shows the speed of each hand-off</text>

<circle cx="32" cy="112" r="18" fill="#ffffff" stroke="#1a1a1a" stroke-width="3"/>
<text x="32" y="118" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">1</text>
<rect x="60" y="80" width="410" height="64" rx="8" fill="#e9eef7" stroke="#1a1a1a" stroke-width="3"/>
<text x="74" y="106" font-size="16" font-weight="bold" fill="#1a1a1a">The MPC votes on the repo rate</text>
<text x="74" y="128" font-size="16" fill="#1a1a1a">announced on the day</text>

<line x1="32" y1="130" x2="32" y2="206" stroke="#1a1a1a" stroke-width="3" marker-end="url(#rbimp-h-arrow)"/>
<text x="56" y="173" font-size="16" font-style="italic" fill="#1a1a1a">fast</text>

<circle cx="32" cy="224" r="18" fill="#ffffff" stroke="#1a1a1a" stroke-width="3"/>
<text x="32" y="230" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">2</text>
<rect x="60" y="192" width="410" height="64" rx="8" fill="#ffffff" stroke="#1a1a1a" stroke-width="2"/>
<text x="74" y="218" font-size="16" font-weight="bold" fill="#1a1a1a">Money market rates adjust</text>
<text x="74" y="240" font-size="16" fill="#1a1a1a">the overnight call rate follows the corridor</text>

<line x1="32" y1="242" x2="32" y2="318" stroke="#1a1a1a" stroke-width="3" stroke-dasharray="9 6" marker-end="url(#rbimp-h-arrow)"/>
<text x="56" y="285" font-size="16" font-style="italic" fill="#1a1a1a">slower, bank by bank</text>

<circle cx="32" cy="336" r="18" fill="#ffffff" stroke="#1a1a1a" stroke-width="3"/>
<text x="32" y="342" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">3</text>
<rect x="60" y="304" width="410" height="64" rx="8" fill="#ffffff" stroke="#1a1a1a" stroke-width="2"/>
<text x="74" y="330" font-size="16" font-weight="bold" fill="#1a1a1a">Bank funding costs reprice</text>
<text x="74" y="352" font-size="16" fill="#1a1a1a">only new and renewed deposits carry it</text>

<line x1="32" y1="354" x2="32" y2="430" stroke="#1a1a1a" stroke-width="3" stroke-dasharray="9 6" marker-end="url(#rbimp-h-arrow)"/>
<text x="56" y="397" font-size="16" font-style="italic" fill="#1a1a1a">slower, contract by contract</text>

<circle cx="32" cy="448" r="18" fill="#ffffff" stroke="#1a1a1a" stroke-width="3"/>
<text x="32" y="454" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">4</text>
<rect x="60" y="416" width="410" height="64" rx="8" fill="#ffffff" stroke="#1a1a1a" stroke-width="2"/>
<text x="74" y="442" font-size="16" font-weight="bold" fill="#1a1a1a">Loan rates reset</text>
<text x="74" y="464" font-size="16" fill="#1a1a1a">each loan waits for its own reset date</text>

<line x1="32" y1="466" x2="32" y2="542" stroke="#1a1a1a" stroke-width="3" stroke-dasharray="2 6" stroke-linecap="round" marker-end="url(#rbimp-h-arrow)"/>
<text x="56" y="509" font-size="16" font-style="italic" fill="#1a1a1a">slowest, and uncertain</text>

<circle cx="32" cy="560" r="18" fill="#ffffff" stroke="#1a1a1a" stroke-width="3"/>
<text x="32" y="566" font-size="16" font-weight="bold" text-anchor="middle" fill="#1a1a1a">5</text>
<rect x="60" y="528" width="410" height="64" rx="8" fill="#ffffff" stroke="#1a1a1a" stroke-width="2" stroke-dasharray="3 5"/>
<text x="74" y="554" font-size="16" font-weight="bold" fill="#1a1a1a">Borrowers decide whether to borrow</text>
<text x="74" y="576" font-size="16" fill="#1a1a1a">demand, risk views and bank margins</text>

<text x="30" y="624" font-size="16" fill="#1a1a1a">Solid line: fast. Dashed line: slower.</text>
<text x="30" y="646" font-size="16" fill="#1a1a1a">Dotted line: slowest, and uncertain.</text>
<text x="30" y="670" font-size="16" fill="#1a1a1a">Order and mechanism only.</text>
</svg>
<figcaption>The five hand-offs between a repo decision and a borrower's decision. Line style shows the speed of each. Schematic drawn for this page.</figcaption>
<div class="sr-only visual-twin">
<p><strong>Text version of the figure.</strong></p>
<p>From a repo decision to a borrower's decision, in five steps:</p>
<ol>
<li>The MPC votes on the repo rate, announced on the day. The hand-off to step 2 is fast.</li>
<li>Money market rates adjust: the overnight call rate follows the corridor. The hand-off to step 3 is slower, bank by bank.</li>
<li>Bank funding costs reprice: only new and renewed deposits carry the new rate. The hand-off to step 4 is slower, contract by contract.</li>
<li>Loan rates reset: each loan waits for its own reset date. The hand-off to step 5 is the slowest and is uncertain.</li>
<li>Borrowers decide whether to borrow: demand, risk views and bank margins shape the result.</li>
</ol>
<p>Line style: solid is fast, dashed is slower, dotted is slowest and uncertain. Order and mechanism only.</p>
</div>
</figure>

<p>The first hand-off is instant by nature, because it is a vote on a day. The second is the corridor moving, with the overnight rate between banks following it, provided the system has the right amount of cash. If cash is scarce, the call rate may stay pressed against the ceiling, and the cut is blunted at the very first step. That is why the Bank has to manage liquidity at the same time as it moves the rate. The two are different instruments for different jobs.</p>

<p>The third hand-off is where the cut has to enter the bank's own cost of funds. A bank's funding is mostly deposits, and a large share were taken at older rates for fixed terms. Only new deposits and renewals carry the new rate, so the bank's average cost falls gradually, like a tank of water whose temperature changes only as new water flows in. And not every rupee of a deposit can be lent. Part of it must sit as CRR with the Reserve Bank, earning nothing, and part must be held as SLR securities. That wedge is one reason bank lending rates sit above deposit rates whatever the repo rate does.</p>

<p>The fourth hand-off is where loans reset, and here history matters. <span data-claim="E-29">Before 2010 each bank had its own benchmark prime lending rate.</span> <span data-claim="E-24">From 2010 there was the base rate, and from 2016 the marginal cost of funds based lending rate, MCLR, a formula built from the bank's own cost of funds, so it inherits the slowness of deposits. From 1 October 2019, new floating rate loans to retail borrowers and small businesses have had to be linked to an external benchmark, and the repo rate is one of the benchmarks a bank may choose.</span> A repo-linked loan therefore meets the cut at its next reset date, with the bank's spread added. An older MCLR loan meets the cut only after the bank's own cost has changed, and then on its own reset date. The spread is the bank's own part of the rate, covering its margin and the borrower's risk, and the Reserve Bank does not set it. This is why two neighbours can see different results from the same Friday announcement.</p>

<p>The fifth hand-off is the one nobody controls. A cheaper loan is an invitation, not an order. A firm that cannot sell what it makes does not borrow to make more, whatever the rate. A household worried about its job does not take a car loan because the loan got cheaper. Banks, for their part, price risk, and a bank worried about bad loans may keep its spread wide. Economists describe this as pushing on a string: pulling is easy, pushing is not. It is why policy is often said to be more dependable at restraining demand than at forcing it.</p>

<h2>Try it on three situations</h2>

<p><strong>Situation one.</strong> Retail inflation has stayed above the upper tolerance level for two quarters and is still rising. The committee wants to tighten. Which tool carries the signal, and what could it use to remove cash as well?</p>

<p>Work it through. The signal is the policy repo rate, and the SDF rate and the MSF rate move with it because they are fixed at margins from it. To pull cash out of the system as well, the Bank has quantity tools: OMO sales, variable rate operations that take cash in, or a rise in CRR, which acts on every bank at once. Notice the clock. Two quarters have passed, and the Act defines failure at three.</p>

<p><strong>Situation two.</strong> On an advance tax day, banks collectively run short of cash, and the call rate sits against the ceiling for several days. A columnist says the repo rate is wrong. Is it?</p>

<p>Work it through. The repo rate states the policy stance. The pressure here is a shortage of cash, which is a different problem. Moving the repo rate would shift the whole corridor and send a message the Bank may not intend. The tool that fits a temporary shortage is a variable rate repo operation. If the shortage is lasting, OMO purchases or a cut in CRR address it.</p>

<p><strong>Situation three.</strong> Meera's neighbour has a repo-linked loan, and Meera has an older MCLR loan. After a cut, whose instalment is likely to change first?</p>

<p>Work it through. The repo-linked loan is tied directly to the policy rate, so it is likely to change at its next reset date. Meera's loan has to wait for the bank's own cost of funds to fall and then for her reset date. "Likely" is the honest word. Reset dates differ, and the bank's spread is its own.</p>

<h2>Three traps in the names</h2>

<p>First, reverse repo is named from the Reserve Bank's side. When the Bank takes cash, it is a reverse repo. Second, CRR and SLR are not twins. One is cash at the Reserve Bank earning nothing, and the other is liquid assets the bank keeps itself. Third, the Bank Rate is an older rate that is not the policy repo rate. <span data-claim="E-28">It is now aligned with the MSF rate.</span> Rates change, and so does the framework around them, so in an exam every figure you quote should carry the date on which it was true.</p>
</article>
```

# Part 2. Legibility arithmetic and the two visual records

**The numbers are arithmetic, not a test.** Auditor 3 must measure them (E-38, N7).

| Setting | Calculation | Result |
|---|---|---|
| Phone, 340 px content column | 340 / 480 = 0.71 px per unit, times 16 units | about 11 px |
| Print, 170 mm text column | 170 / 480 = 0.354 mm per unit, times 16 units | about 16 pt |
| Old figure on the same phone | 340 / 1000 = 0.34 px per unit, times 12 units | about 4 px |

My proposed N7 working value is a minimum of 16 units at a 480-unit viewBox width, which is about 11 px on a 340 px column. Auditor 3 may raise it after measuring. One consequence to be honest about: a single-question figure carries fewer words, and some detail moved to the prose and the twin. That is the intended trade.

**Visual records (DL-0129 fields, filled for the two Economy visuals):**

| Field | rbimp-fig-1 | rbimp-fig-2 |
|---|---|---|
| question | Where do the three policy rates sit, and where does the market rate go? | In what order does a repo decision reach a borrower, and how fast is each step? |
| outcome_id | G1-RBIMP, outcome numbers to be confirmed by the reviewer | same |
| role | Mechanism and comparison | Mechanism |
| representation | Schematic ordered scale | Vertical sequence with line-style speed |
| claim_rows | E-04, E-03, E-05, E-06, E-07, E-36 | E-24, E-25, E-26, E-05 |
| format | SVG only | SVG only |
| image_role | None | None |
| legibility | 16 units at 480, about 11 px at 340 px, NOT MEASURED | same |
| status | drawn | drawn |

**Why no raster here:** neither question is a scene, so an image would add atmosphere and no meaning. This is non-applicability, recorded.

# Part 3. Quick Recap skeletons for Economy, Language and Geography

All lines are stems and all are HELD. A line is released only when every gating row is closed. The recap is a separate revision artifact (Q2 default), and rows marked "context only" never become a line.

## Economy

| Line | Stem | Gating rows |
|---|---|---|
| R1 | Repo: the Bank lends cash against government securities, and the rate is the interest | E-01 |
| R2 | Reverse repo: the Bank takes cash, and the name is from the Bank's side | E-02 |
| R3 | SDF: collateral-free deposits, legal basis from the 2018 amendment, floor from 2022 | E-03 |
| R4 | MSF: overnight borrowing against securities, the ceiling, since 2011 | E-04 |
| R5 | Fixed rate reverse repo has its own rate. Variable rate operations are auctions | E-05 |
| R6 | The weighted average call rate is the operating target | E-06, E-07 |
| R7 | Corridor order: SDF below, repo between, MSF above, set at announced margins | E-30, E-36 |
| R8 | MPC: six members and who appoints them | E-08, E-09 |
| R9 | Voting: one vote each, majority present and voting, casting vote, quorum of four | E-10, E-11 |
| R10 | Meetings and publications: four a year, resolution, minutes, six-monthly report | E-12, E-13, E-14, E-34 |
| R11 | The target is set by the Government, on CPI, every five years. The dated 4 percent with a 2 point band carries `as_of` | E-15, E-16 |
| R12 | Failure: three consecutive quarters, a report, no penalty | E-17, E-33 |
| R13 | The MPC's rate decision binds the Bank | E-18 |
| R14 | CRR: section 42, no statutory floor or ceiling since 2006, no interest | E-20 |
| R15 | SLR: section 24 of the BR Act, ceiling in the Act, kept with the bank | E-21, E-35 |
| R16 | CRR against SLR: place and form differ | E-20, E-21 |
| R17 | OMO: outright, and a purchase injects lasting liquidity | E-22, E-23 |
| R18 | Loan benchmarks: base rate 2010, MCLR 2016, external benchmark from 1 October 2019 | E-24, E-29 |
| R19 | Five hand-offs in order, and why repo-linked and MCLR loans differ | E-25, E-26, E-30 |
| R20 | CRR and SLR as a wedge between deposit and lendable cost | E-27 |
| R21 | Bank Rate is aligned with the MSF rate | E-28 |
| R22 | Traps: reverse repo direction, CRR is not SLR, Bank Rate is not repo, the committee decides and not the Governor alone | E-02, E-10, E-20, E-21, E-28 |

**Context only:** E-19, E-31, E-32, E-37, E-38.

**Held out:** every current rate value, the SDF and MSF margins, the CRR and SLR percentages, inflation data, MCLR figures and the LAF start date.

## Language

| Line | Stem | Gating rows |
|---|---|---|
| R1 | Active: the actor is the subject | L-02 |
| R2 | Passive: the receiver is the subject, and the actor is optional in a "by" phrase | L-02 |
| R3 | Formation: "be" in the tense of the active verb, plus the past participle | L-01 |
| R4 | The six tense forms and their passives | L-03 |
| R5 | "Be" agrees with the new subject | L-04 |
| R6 | Use the participle, not the simple past: written, sent, given, taken, kept, done | L-05 |
| R7 | A verb with no object has no passive | L-06 |
| R8 | Some verbs of state resist the passive, stated carefully | L-07 |
| R9 | Two objects give two passives | L-08 |
| R10 | Reasons for the passive: unknown actor, unimportant actor, topic continuity | L-09 |
| R11 | The passive can leave a dangling participle | L-10 |
| R12 | "You are requested to" is the passive of "We request you to", as grammar only | L-11 |
| R13 | The "by whom?" check, labelled as this page's view | L-16 |

**Context only:** L-12, L-13, L-14, L-15, L-17.

**Excluded under N4:** any line about what offices write or prefer.

## Geography

| Line | Stem | Gating rows |
|---|---|---|
| R1 | Malwa: location and northward drainage | G-01, G-03 |
| R2 | Bundelkhand: location across UP and MP | G-02, G-03 |
| R3 | Both names are regional and their edges vary by source | G-03 |
| R4 | Malwa rests largely on Deccan basalt | G-04 |
| R5 | Bundelkhand rests on granite and gneiss | G-05 |
| R6 | Relief: Malwa gently rolling, Bundelkhand rocky and undulating | G-06 |
| R7 | Malwa drains north by the Chambal system to the Yamuna | G-07 |
| R8 | The Mahi on the western edge flows to the Arabian Sea | G-08 |
| R9 | Betwa, Ken and Dhasan flow north-east to the Yamuna | G-09 |
| R10 | The Betwa links the two regions | G-10 |
| R11 | Regur: from basalt, clay-rich, swells and cracks, holds moisture | G-11 |
| R12 | Bundelkhand soils: lighter types and darker types, with the exception stated | G-12 |
| R13 | Hard rock stores water in cracks, with highly variable well yield | G-13, G-14, G-15 |
| R14 | Contrast: the Ganga plain stores water in alluvium | G-20 |
| R15 | Crop pointers for each region, with source and year | G-17, G-18 |
| R16 | Traps: not every dark soil is regur, a plateau need not be flat, yield depends on where the well is | G-06, G-12, G-13 |

**Context only:** G-16, G-19, G-21, G-22, G-23, G-24.

**Held out:** all four figure slots F1 to F4 and any recall figure.

# Part 4. Ledger proposals (none written)

- **DL-0133:** Economy v0.3 written. D10 and D13 are applied, and D11 and D12 are found and unapplied. Row E-38 added.
- **DL-0134:** Quick Recap skeletons for Economy (22 lines), Language (13) and Geography (16), all HELD.
- **DL-0135:** visual records for `rbimp-fig-1` and `rbimp-fig-2`. V1 is addressed for Economy only, and measurement is pending.
- **DL-0136:** the figure caption rule: a caption states only "drawn for this page" until Auditor 1 confirms a source derivation.

# Part 5. Counts (units stated)

- P6 drafts written: 5 / 5. Economy is at v0.3.
- In the repository: 2 / 5, owner-stated and unverified by me. Economy, Language and Geography are not in.
- Verified: 0 / 5.
- Register rows closed: 0 / 126 (1858: 30, Article 136: 17, Economy: 38, Language: 17, Geography: 24).
- Quick Recap skeletons: 5 / 5, all lines HELD, 0 publishable.
- Auditor 2 sets written: 4 full, 1 compact, administered 0.
- Economy self-review defects: 13 found. Applied 7 (D1, D3, D7, D8, D9, D10, D13). Held for rows 3 (D2, D5, D6). For Auditor 3: 1 (D4). Unapplied and new: 2 (D11, D12).
- V1 split and resize: 1 / 5 pages done (Economy). Not yet done: Language, Geography, Article 136, 1858.
- Topics released: 0 / 5. Ledger written: 0.
- Owner items resolved: 0 / 16, plus new N7, N8 and N9.
- `python tools/nodash.py`: NOT RUN on any draft.

# Doubts, with options and a recommendation

1. **Apply D11 and D12?** *Options:* (a) apply D11 now and send D12 to Auditor 2's F3 scan; (b) wait for both. *Recommend (a).* D11 removes a contradiction. D12 has too many hits to patch by guess, and each fix should follow a source.
2. **Commit v0.3 over v0.2?** You have not told me whether v0.2 was committed. *Recommend* that one writer commit v0.3 only, so nobody reviews a version that is already stale.
3. **Is 16 units the right minimum?** It is a working figure. A reviewer with a real phone should override it.

# Next step

The default is **V1 rebuild for the remaining four pages**: Language, Geography, Article 136 and 1858 figures split into single-question SVGs at 480 units with the same twin parity. They need no source access, and doing it before review means the reviewers check the final shape once. The alternative is a **visual question inventory** for one topic, with the five-question test applied per question. Say "next" for the default, or name a topic for the inventory.