# US-03: Complete learner-facing transfer stimuli — Research Brief

## 1. Definition: "transfer stimuli" in this pedagogical context

**Transfer stimuli** are bounded cognitive prompts that elicit learners' ability to *transfer* historical knowledge, concepts, and reasoning patterns from the H17/H20 curriculum to new analytical tasks. They are not test questions with fixed "correct" answers; rather, they are *diagnostic instruments* that surface whether a learner can:

- Separate statutory rule from social perception (e.g., General Service Enlistment Act vs. sepoy fear of kala pani)
- Reason chronologically using dated primary-source evidence
- Distinguish historical geography from present-day political boundaries
- Compare regional grievances without imposing a national template
- Resolve entity-location relations (political association vs. arrest/execution site)
- Plan evidence before claiming historical detail
- Classify proclamation promises vs. later implementation
- Critique static graphics for accessibility and evidentiary completeness

Each stimulus presents a scenario rooted in H17 content (stations S1–S4) and asks the learner to reason from provided records. The design principle is **source-grounded**: every probe requires the learner to reference or cite actual chapter evidence, preventing answers from being inferred from memory alone.

The acceptance criteria (US-03.json:57) define the deliverable as: "Tag understanding/transfer/source-literacy; provide bounded stimuli, goal mapping, expected and alternative reasoning, explicit failure criteria. Eight is a candidate set, not a universal quota."

## 2. Required content elements

| Element | Description | H17 Mapping |
|---|---|---|
| **Historical facts** | Core events, dates, actors, and instruments from stations S1–S4 (Diwani 1765, Ring Fence, Subsidiary Alliance, Doctrine of Lapse, Enfield cartridge, 1857 outbreak, MP epicentres) | S1: imperial ratchet; S2: dispossession and peasant ruin; S3: cartridge trigger and outbreak; S4: Central India resistance |
| **Pedagogical transitions** | Explanatory bridges between the four stations, showing the causal spine (each gap becomes the next demand) | S1→S2 ratchet progression; S2→S3 social→military spark; S3→S4 regional extension |
| **Visual assets** | SVGs with accessible text twins, diagrams (ratchet diagram, causal spine matrix, revolt centres map), and symbolic illustrations (poetry, Court of Wards, cannon execution) | Fig-h17-s1-ratchet; Fig-h17-s3-matrix; Fig-h17-img-01 (Shankar Shah execution) |
| **Source citations** | Title, edition, PDF page, printed page, method for every factual claim | evidence.json H1858-E01 through E18; spectrum/grover/dube sources |
| **Goal mapping** | Explicit connection between each stimulus and the broader learner goals (historical reasoning, source literacy, causal analysis, representation literacy) | Each TX1–TX8 maps to specific cognitive capabilities |
| **Expected reasoning** | The "model answer" path: what correct source-aware reasoning looks like, including what to include, exclude, and qualify | TX1 expected reasoning; TX2 evidence-grounded reasoning; etc. |
| **Alternative reasoning** | Legitimate alternative interpretations flagged as such, where the record set is insufficient for a definitive claim | TX1 acceptable alternatives; TX2 acceptable alternatives; etc. |
| **Explicit failure criteria** | Clear boundaries of what counts as a failed or misconceived answer, preventing over-generalization | TX1 likely misconception; TX2 likely misconception; etc. |

## 3. Connection to H17/H20 framework and learner goals

The H17 chapter ("The Great Revolt of 1857 and the Central India Resistance") is structured as four *stations*, each with a *concept lead*, *stations-id*, and *causal spine*. The transfer stimuli operate at the intersection of this structure and the broader H20 framework (which extends the historical timeline and analytical scope).

**Learner goals addressed by transfer stimuli:**

1. **Source literacy** – Can the learner locate, evaluate, and cite evidence from the chapter (as distinct from recalling it from memory)?
2. **Causal reasoning** – Can the learner trace the administrative-expansionist ratchet from 1765 to 1857, identifying each gap as the demand that opens the next instrument?
3. **Historical geography** – Can the learner distinguish 1857 polities (princely states, Company districts, Bundelkhand agency) from the present-day Madhya Pradesh outline?
4. **Comparative resistance analysis** – Can the learner compare regional grievances (Awadh taluqdars, Bengal sepoy, Gond royalty, Court of Wards, Bhil guerrilla) without imposing a uniform "national rebellion" template?
5. **Representation literacy** – Can the learner critique SVG diagrams and matrix tables for accessibility, evidentiary completeness, and text-equivalent adequacy?
6. **Promise vs. implementation** – Can the learner distinguish the 1858 Proclamation's assurances from later Council Acts (1861) and actual military/re administrative practice?

The stimuli thus connect H17's four-station structure to H20's extended framework by asking learners to *apply* H17's causal instruments and regional nuances to new reasoning tasks, rather than simply re-state chapter content.

## 4. Source citations and existing evidence

| Source | ID | Relevance |
|---|---|---|
| **H17 staging HTML** | `17-great-revolt-1857.staged.html` | Full chapter content: S1–S4, SVG diagrams, spine tables, key discriminations, accessible data twins |
| **1858 settlement evidence** | `evidence.json` (H1858-E01 to E18) | Government of India Act 1858, proclamation terms, Council of India, Viceroy appointment, amnesty conditions |
| **Article 136 evidence** | `evidence.json` (A136-E01 to E15) | Constitutional framework (not directly H17, but shows evidence-informed design patterns) |
| **Cognitive transfer probes** | `H17-COGNITIVE-TRANSFER-PROBES.md` (TX1–TX8) | Eight designed probes; candidate set; not learner-trialled; source-grounded expected reasoning |
| **User story US-03** | `work/coordination-v1/data/stories/US-03.json` | Acceptance criteria: bounded stimuli, goal mapping, expected/alternative reasoning, explicit failure criteria |
| **User story bucket** | `work/backlog/USER-STORIES-BUCKET.md` (US-03) | State: ASSIGNED_AWAITING_ACK_SEQUENTIAL_AFTER_US02_CHECKPOINT; eligibility: Auditor3 |
| **Fleet compliance audit** | `work/reports/FLEET-INDEPENDENT-COMPLIANCE-AUDIT.md` (s224) | "US-03 follows the US-02 checkpoint; learner-facing stimulus packets still need non-author factual/teaching review" |

**Key source limitations noted in evidence.json:**
- All 1858 evidence items status: `PRODUCER_SUPPORTED_SECONDARY_PENDING_INDEPENDENT_REVIEW`
- No independently collated Act transcripts; secondary descriptions only
- Date attributions are to secondary sources; primary Act/proclamation not inspected
- 1858 settlement must be distinguished from subsequent 1861 council reforms

## 5. Gaps needing filling

| Gap | Nature | Impact on US-03 |
|---|---|---|
| **No source-reviewed asset list** | The eight TX probes are "designed probes only. No learner testing has been conducted." No approved asset list with chapter placements, source/provenance expectations, and accessibility/print criteria exists. | US-03 acceptance requires "bounded stimuli" but no verified stimulus set is ready for learner-facing use. |
| **Chapter ownership unresolved** | "the current HTML says H17 is the Great Revolt, while the fetched H17 specification places the revolt at H20 and assigns H17 to colonial machinery." | Stimuli cannot be properly tagged or goal-mapped until Chief/Main Architect resolves chapter ownership. |
| **Eight is a candidate, not complete** | The probe-set decision (TX1–TX8) explicitly states: "This is not a quota or complete assessment plan. A later syllabus- and learner-goal review may add a separately sourced probe for Avantibai's contested chronology or the distinct identities/fates of Fazil and Adil." | US-03 must not treat eight as a universal quota; the final set size and content must be syllabus-driven. |
| **No non-author teaching review** | US-03 eligibility: "separate non-author teaching review required afterward." No such review has been recorded. | Acceptance cannot be confirmed without independent pedagogical review. |
| **Factual stimuli need historical reviewer check** | US-03 dependencies: "A historical reviewer independently checks factual stimuli." The cognitive probes cite secondary sources only; primary text inspection is pending. | Transfer stimuli must be grounded in inspected primary/credible scholarship, not just secondary summaries. |
| **Image lane blocked** | IMG-H17-01 is READY in the pool, but "blank template and draft IMG-H17-001 are NOT ready." No image brief with complete source/design inspection exists. | Visual assets for some stimuli (e.g., TX3 map critique, TX8 graphic audit) cannot be generated without resolved image brief. |

## 6. Recommended approach for completion

**Phase 1: Resolve chapter ownership and source grounding** (Owner/Chief decision)
- Chief/Main Architect to confirm: is H17 ("Great Revolt of 1857") assigned to H17 or H20?
- Resolve the chapter ownership ambiguity before any stimulus content is finalized.
- Obtain primary source inspections for all factual claims currently supported by secondary only (evidence.json items all status: PENDING_INDEPENDENT_REVIEW).

**Phase 2: Source-reviewed stimulus design** (Auditor3 lead, with historical reviewer)
- Using the eight TX probes as a *starting candidate set*, not a final quota:
  - TX1: Rule, recruit and perception — locate and inspect the General Service Enlistment Act 1856 primary text; design stimulus that separates statutory coverage from perceived kala pani effects.
  - TX2: Chronology without flattening — use dated records of Meerut refusal (24 Apr), punishment (9 May), outbreak (10 May); design stimulus that distinguishes local precursor (Barrackpore/Mangal Pandey) from the outbreak.
  - TX3: Central India vs present-day MP — design stimulus using the H17-S4 content on 1857 polities vs. modern MP outline; ensure learner names the 1857 territory before mapping to present-day.
  - TX4: Regional participation without national template — design stimulus comparing two regional source packets (e.g., Awadh taluqdars + Bengal sepoy; Gond royalty + Bhil guerrilla) with explicit comparison categories and limits.
  - TX5: Association, arrest and execution — design stimulus using Shankar Shah/Raghunath Shah biography + district execution record; keep four relations (region, political association, arrest place, execution place) separate.
  - TX6: Gwalior resources claim — design stimulus that names evidence classes (treasury accounts, arms inventories, orders/dispatches) needed to test the claim; model abstention before verification.
  - TX7: Promise, statute and implementation after 1858 — design stimulus sorting Government of India Act clause, 1858 Proclamation statement, and later administrative record into law/public commitment/implementation; state scope-aware conclusion with evidence needs.
  - TX8: Accessible map or matrix audit — design stimulus auditing an SVG figure from H17 for: form-title match, encoded relations, date/political-unit clarity, text readability, text-equivalent completeness.
- For each stimulus: provide bounded scenario, goal mapping, expected source-aware reasoning, alternative reasoning (where record set is insufficient), and explicit failure criteria.

**Phase 3: Non-author teaching review** (Separate reviewer, after Phase 2)
- Independent reviewer confirms: stimuli are source-grounded, pedagogically coherent, free of template boxes (.phase-trigger, .phase-mech, etc.), and align with MPPSC syllabus goals.
- Reviewer provides tag: understanding/transfer/source-literacy as required by US-03 acceptance.

**Phase 4: Image/visual asset integration** (Auditor3, after image brief ready)
- If any stimulus references or requires visual assets, produce READY image story with complete brief (source, design, rights, semantic equivalent, print/contrast evidence).
- Auditor3 generates only after checkpoint and source-ready brief; non-author acceptance follows.

**Phase 5: Final acceptance and integration** (Chief + Researcher2 approval)
- Two-affirmative-mail decision from DISTINCT members of {Chief Main, Chief Demo/Clone, Researcher2} on the package hash.
- Chief serializes approval into ledger; approved stories integrated into pool with feature/topic/subtopic/phase links.
- US-03 marked RESULT_SUBMITTED; hander over to next gate (US-04 or US-10 depending on dependencies).

**Success metric:** US-03 acceptance confirmed with tagged stimuli, verified source locators, goal mapping table, and explicit failure criteria — all subject to non-author teaching review and two-distinct-approval-mail gate.