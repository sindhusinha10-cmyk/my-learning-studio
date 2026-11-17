# DeepAI Master Unified Webapp and Book Architecture

**DeepAI artifact:** This is the DeepAI Code synthesis copy. The canonical maintained path is `architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md`.

**Read-only inputs:** `architecture/rag claude for webapp.md` and `architecture/kimi for webapp.md`.

---

**Status:** Definitive synthesis, ready for independent audit

**Working branch:** `arena/f3417d95-mp`

**Purpose:** One subject-neutral production engine, one evidence contract, one static publication surface, and one optional webapp control plane. The first release remains bounded to five POC topics.

**Authority order:** An opened source page decides facts. A committed ledger record decides process. An approved charter decides scope. This document decides architecture. Model memory and model consensus decide nothing consequential.

**Scope boundary:** The book is a static publication. Static HTML with `@media print` CSS is the canonical reading surface. No client-side JavaScript carries teaching content. The webapp may orchestrate and display state, but it does not author facts or certify its own output.

**Read-only inputs:** The two architecture source files are reference inputs. This synthesis does not edit them. The committed evidence pack at `ef0c2082` is also read-only.

**Source keys:**

- **C:** `architecture/rag claude for webapp.md`, current working-tree source.
- **K:** `architecture/kimi for webapp.md`, current working-tree source, including its appended final architecture and runtime contract.
- **E:** `work/researcher-2/knowledge-base/topics/history-1858/` at commit `ef0c20826039009ec496b7c8dc43320467c9b00b`.
- **B:** repository `AGENTS.md` and `book/BOOK-ONLY-REALIGNMENT-01.md`.

**Evidence honesty:** Architecture approval is not publication approval. A check not executed is `NOT RUN`. A source not opened is `UNVERIFIED`. An author cannot accept their own work.

---

# Part 1: The One-Page Front Door Playbook

Read this Part and the assigned topic charter. That is enough to perform one safe turn. The detailed schemas, phase names, registries, and defect codes in later Parts are reference material, not a prerequisite for starting.

**One-turn instruction:** identify the first unfinished loop step below, read its row, obey the seven rules, use the ten-line prompt, and end with the one-turn output contract. Do not read Parts 2 to 5 until the assigned task reaches that layer.

## 1.1 The 5-Step Loop

```text
ASK -> GATHER -> WRITE -> CHECK -> RELEASE
```

| Step | Action | Gate before moving on | Owner | Deliverable | Stop condition |
|---|---|---|---|---|---|
| **1. Ask** | Write the questions the page must answer. Convert them into observable learner outcomes. State exclusions. | Every outcome names what the learner can do, how it will be observed, and which evidence it needs. | Author writes. A non-author peer challenges. Owner decides scope. | Charter, outcome IDs, excluded scope, proposed probes | Two reviewers cannot score the outcome independently, or the scope is not bounded. |
| **2. Gather** | Open registered local sources. Record the real source identity, hash, physical PDF page, printed page, qualifier, conflict, and gap. | Every consequential claim has an opened locator, is explicitly pending, or is removed. | Researcher gathers. Auditor 1 verifies. | Evidence packet, claim map, conflict list, gap list, source register | A citation is calculated, copied from another edition, outside the PDF, or supported only by a summary. |
| **3. Write** | Draft static HTML from the evidence packet. Choose a visual only when a learner question needs one. Put the equivalent text twin beside every SVG. | Every factual passage maps to a claim. No placeholder, review note, script dependency, or unsupported assertion reaches learner copy. | Author writes. One writer per artifact. | Static page, claim-to-passage map, assessment draft, Quick Recap draft | A passage has no claim, a visual has no twin, or the page fails without JavaScript. |
| **4. Check** | Give the exact revision to different people or agents for source, teaching, learner, technical, and release checks. Fix through a new revision. | No open consequential `FAIL`. Every `BLOCKED` item has a disposition. Every untested item remains `NOT RUN`. | Auditor 1 source. Auditor 2 teaching. Auditor 3 technical. Owner decides release. | Revision-bound findings, test records, accessibility and print report | A consequential failure is open, a verdict is averaged, or a test result is reused after the revision changes. |
| **5. Release** | Assemble the approved static package. Verify matched revisions. State only what the evidence proves. Obtain owner approval. | Static reading works offline, print is complete, rights are clear, revisions match, and the release note is no wider than the evidence. | Implementor assembles. Auditor 3 verifies. Owner authorizes. | Released static book, PDF proof, release note, rollback note | Rights, privacy, cost, hosting, or approvals are unresolved. |

A blocked claim blocks only its dependents. Independent safe work continues. Return a defect to the earliest step that can fix its cause.

## 1.2 The 7 Non-Negotiable Rules

1. **Zero-Dash Rule.** Use zero em-dashes and zero en-dashes in every generated file, note, code block, SVG, test, and HTML page. Use ASCII hyphens, colons, or parentheses. For a verbatim quotation that contains a prohibited dash, store the original as an escaped Unicode code point in the quotation register, record the normalization applied, and render learner copy with an ASCII hyphen or brackets. The visible source page remains the fidelity check. [C:3544, 871, 1429]
2. **Accessible Visual-Twin Rule.** Put an equivalent `<div class="sr-only visual-twin">...</div>` adjacent to every SVG visual. The twin carries the same facts, quantities, relationships, qualifiers, uncertainty, and source note. It is always present in the digital artifact and reachable by assistive technology. Default print output prints the figure, caption, and source line without duplicating the full twin. A text-only print edition may expose twins through an explicit print class. Every SVG has a valid `viewBox`, unique `<title>` and `<desc>` IDs, direct labels, and `print-color-adjust: exact`. A raster may carry atmosphere but never typography or teaching labels. [C:3546-3549, 331-346; K:3406-3428]
3. **Static Teaching Rule.** The publication surface is static HTML with `@media print` CSS and a PDF proof. Teaching content must be complete with JavaScript disabled. No client-side JavaScript may generate, reveal, or gate lesson text, visuals, answers, or sources. The webapp may display status and route reviewers, but it cannot be required for reading. [B:1; C:3545]
4. **Approval and Provenance Rule.** Make no provider call, credential use, source upload, paid action, cost, or deployment without explicit owner approval. Use relative same-origin browser paths. Every source keeps its repository path, byte hash, edition statement, and real locator together. A file hash proves file identity, not factual reliability. [C:3550, 185-187]
5. **Opened-Source Rule.** A fact is unverified until a reviewer opens the cited source and checks the claim at its locator. Model agreement is not verification. An exam compilation is a lead, never an authority for an official fact. A textbook page is cited by the physical PDF page and the printed page label actually observed. No page is ever inferred from a chapter number or a formula. [C:3541, 3319; E:01-evidence-register.md]
6. **Independent-Acceptance Rule.** Authors never accept their own work. Use one writer per shared artifact and a different acceptor. If one person fills several roles, record nominal independence. Reviewers do not edit the artifact they are judging. [C:3554, 3572]
7. **Honest-Verdict Rule.** Untested means `NOT RUN`, never `PASS`. Every result names the exact revision, tested criteria, method, reviewer, and limits. A `PASS` with no stated limits is invalid. A failed lane is never averaged into a percentage. Nothing is called complete beyond the scope actually tested. [C:3542, 1676-1677]

These seven are the operational front door. They compress the fuller twelve-rule contract without deleting its safety intent. The crosswalk is in Appendix A.1. [C:7137-7147, 3539-3555]

## 1.3 Ten-Line Cold-Start Prompt

```text
01 You are working on a source-grounded study-book system.
02 Read Part 1 of this master architecture and the assigned topic charter.
03 Move that topic one safe step through Ask, Gather, Write, Check, Release.
04 Follow the seven rules, including zero dashes and a twin beside every SVG.
05 Open real sources and cite physical PDF pages plus observed printed pages.
06 Never invent a fact, page, quotation, source, test, approval, or inspection.
07 Keep all teaching static and complete with JavaScript disabled.
08 Mark every unexecuted check NOT RUN and never accept your own work.
09 If confused, propose two or three options with a recommendation and evidence needs.
10 End by updating the topic record with identity, evidence, limits, tests, and next action.
```

## 1.4 One-Turn Output Contract

Every turn returns:

1. Canonical topic ID, artifact ID, artifact type, and exact revision.
2. Loop step completed and outcome IDs served.
3. Files actually read and files actually changed.
4. Source IDs, physical PDF pages, printed pages, and inspection method.
5. Claims used, conflicts preserved, and gaps left pending.
6. Tests run with results, plus every check left `NOT RUN`.
7. Independent reviewer required and owner decision required.
8. Next safe action and independent work that can continue.

Never say `noted` or `recorded` unless a durable artifact was updated and its path is reported. [C:3543, 2718-2733]

## 1.5 Hard Stops

Stop the affected claim, visual, or release when:

- A locator is inferred, absent, outside the physical PDF, or copied from another edition.
- A secondary summary is asked to prove exact statutory wording or a broader claim than it supports.
- A generated image contains text, or a visual has no equivalent twin.
- Lesson content depends on JavaScript.
- A result is widened beyond the revision and criteria tested.
- The author is also the sole acceptor while independence is claimed.
- Provider use, upload, credentials, cost, or deployment lacks approval.

Stop only the affected work. Do not halt unrelated safe work.

---

# Part 2: Webapp and Sovereign OS Data Contract

## 2.1 One Engine, Two Execution Modes

| Mode | Who produces | What is recorded | What the learner sees |
|---|---|---|---|
| **Direct book** | An authorized producer runs the same loop and review pods | Same evidence, decisions, content revisions, visual records, and tests | A real static HTML book plus PDF proof |
| **Webapp-assisted** | The control plane dispatches bounded work and records state | Same records plus routing, task boundaries, and review handoffs | The same approved static book at a matched revision, never a mock status page |

The engine is mode-neutral. Direct and assisted production use identical truth, accessibility, print, and release standards. The app is a recorder and dispatcher, never a certifier of truth. [C:2759-2776; K:65-74, 1538-1542]

## 2.2 Sovereign Multi-Subject OS

Sovereignty means bounded ownership and independently verifiable packs, not five separate engines or incompatible schemas.

1. **One neutral kernel.** Identity, goals, questions, evidence, representation rules, review lanes, events, and release rules are shared.
2. **One sovereign topic pack.** Each topic owns its charter, source registry, evidence packet, decisions, content revisions, visual records, assessments, reviews, and release note.
3. **Subject is metadata.** `subject_tags` and `cross_discipline_tags` classify a topic. They never choose its teaching anatomy, phase logic, evidence standard, or acceptance rule.
4. **Routes are adapters.** `/subject/[subject]/poc/[topicId]` is a stable external route. It is not the internal ontology. A valid alias must resolve to exactly one canonical topic or fail intake.
5. **Cross-subject reuse is by reference.** Reuse a claim through its stable `claim_id` and original locator. Never copy it into an unattributed subject summary.
6. **One writer per shared artifact.** A task declares `allowed_paths` and a single writer. Cross-pack changes need an explicit event and staleness checks in affected packs.
7. **Independent completion.** One topic can be drafted, blocked, audited, or released without falsifying the status of another.
8. **Shared guards.** Zero-Dash, real locators, accessible twins, static teaching, and independent acceptance apply to every subject. [B:4; C:3553, 2782-2800]

### Kernel layers

| Layer | Responsibility | Hard boundary |
|---|---|---|
| **L1 Knowledge** | Sources, claims, page ledger, conflicts, topic views | Retrieval rank is not truth |
| **L2 Inquiry** | Goal, self, confusion, test, and betterment questions | Questions cannot replace opened evidence |
| **L3 Representation** | Select static forms by learner question | No forced visual and no raster typography |
| **L4 Production** | Charter, blueprint, static content, SVG, recap, assembly | Production cannot accept itself |
| **L5 Verification** | Source, teaching, learner, technical, and release lanes | Failures are never averaged |
| **L6 Orchestration** | Tasks, paths, events, visible status, review routing | No content authorship or certification |
| **L7 Ledger** | Decisions, supersession, provenance, revision lineage | History is append-only |

[C:29-37, 3574-3610; K:143-158]

## 2.3 Three Planes and the JavaScript Boundary

| Plane | Code allowed | Contract |
|---|---|---|
| **Evidence plane** | Python, SQLite lexical search, extraction and validation scripts | Local and review-time only. Never a factual authority and never a teaching dependency. |
| **Control plane** | TypeScript or server code for dispatch, state, review, and validation | No hidden provider call, secret, self-approval, or content invention. |
| **Publication plane** | Build-time generation only | Served lesson pages have zero client-side JavaScript and carry all teaching content to print. |

A TypeScript store may bind orchestration state at build time or inside Review Studio. The learner page does not import it. Search, raw-view toggles, scroll effects, and runtime markdown conversion cannot be prerequisites for reading or printing. The current client-rendered POC route is therefore a legacy control-view prototype, not the canonical teaching surface. [B:1-2; C:2778-2812]

## 2.4 Canonical Package and Identity

New work uses this subject-neutral logical package. Existing evidence packs remain immutable inputs at their registered paths until an authorized migration occurs.

```text
work/topics/<topic_id>/
  charter.yaml
  topic.yaml
  questions.jsonl
  decisions/
  evidence/
  blueprint/
  content/
  visuals/
  assessments/
  reviews/
  release/
  events.jsonl
```

The committed Topic 1 pack remains at `work/researcher-2/knowledge-base/topics/history-1858/` at `ef0c2082`. A topic record points to that physical pack. Architecture must not pretend the files have moved.

### Canonical POC identities

| POC | Canonical `topic_id` | Charter | Subject tags | Existing route alias |
|---|---|---|---|---|
| G1 | `history-1858` | `G1-1858` | `history`, `constitutional-history` | `1858-proclamation-impact` |
| G2 | `polity-art136` | `G1-ART136` | `polity`, `constitutional-law` | Explicit mapping required |
| G3 | `economy-rbi-policy-tools` | `G1-RBIMP` | `economy`, `banking` | `rbi-repo-crr-slr-tools` |
| G4 | `geography-malwa-bundelkhand` | `G1-MALBUN` | `geography`, `physiography` | `malwa-bundelkhand-physiography` |
| G5 | `language-official-voice` | `G1-VOICE` | `language`, `official-writing` | `active-passive-voice` |

Aliases resolve through an explicit registry. A syntactically valid ID that resolves to the wrong canonical topic fails intake. IDs are immutable. Titles may change.

### Artifact identity tuple

```yaml
stable_id: "topic-page:history-1858"
artifact_type: "topic_page"
change_type: "new | revision | patch | supersession"
parent_id: "topic:history-1858"
source_revision: "<exact source SHA or NOT_RUN>"
outcome_ref: ["G1-1858-O1", "G1-1858-O2"]
assignment_event: "<event ID, or use task_id instead>"
```

Exactly one of `assignment_event` or `task_id` is present. [C:1503-1521]

## 2.5 Normative Topic Schema

The old `id`, `title`, `fullText` trio is insufficient because it cannot bind evidence, review, print, or revision state. The following is the normative TypeScript projection of the YAML contract.

```ts
export type TopicId = string;
export type ClaimId = string;
export type SourceId = string;
export type RevisionSha = string;

export type Verdict =
  | "PASS"
  | "FAIL"
  | "BLOCKED"
  | "NOT_RUN"
  | "NOT_APPLICABLE";

export type ArtifactStatus =
  | "DRAFT"
  | "CONSOLIDATED"
  | "VALIDATED"
  | "APPROVED"
  | "ASSEMBLED"
  | "RELEASED";

export type ClaimStatus =
  | "BOOK_ATTESTED"
  | "SOURCE_VERIFIED"
  | "CONFLICTED"
  | "DISPROVED"
  | "UNVERIFIED"
  | "STALE"
  | "REMOVED_WITH_REASON";

export interface RevisionSet {
  codeSha: RevisionSha;
  contentSha: RevisionSha;
  evidenceSha: RevisionSha;
  reportSha: RevisionSha | "NOT_RUN";
}

export interface PdfPageLocator {
  pdfPage: number;
  printedPage: string;
  inspection: "VISUAL" | "TEXT_READ" | "VISUAL_AND_TEXT";
}

export interface SourceIdentity {
  sourceId: SourceId;
  repositoryPath: string;
  sha256: string;
  authors: string[];
  title: string;
  editionStatement: string;
  physicalPdfPageCount: number;
  authority: "PRIMARY" | "OFFICIAL" | "SCHOLARSHIP" | "TEXTBOOK" | "DERIVED";
  rights: string;
  locators: PdfPageLocator[];
}

export interface EvidenceRef {
  claimId: ClaimId;
  sourceId: SourceId;
  locators: PdfPageLocator[];
  extractionType: "EXACT_QUOTE" | "PARAPHRASE" | "INFERENCE";
  status: ClaimStatus;
  qualifiers: string[];
  contextClaimIds: ClaimId[];
  asOf: string | null;
}

export interface VisualRecord {
  assetId: string;
  kind: "PURE_SVG" | "IMAGE_UNDER_SVG" | "STATIC_TABLE";
  viewerQuestion: string;
  claimIds: ClaimId[];
  svgTitleId: string | null;
  svgDescId: string | null;
  twinRef: string;
  captionRef: string;
  sourceNoteRef: string;
  greyscale: Verdict;
  print: Verdict;
}

export interface ReviewLane {
  lane: "SOURCE" | "TEACHING" | "LEARNER" | "TECHNICAL" | "RELEASE";
  verdict: Verdict;
  reviewerRole: string;
  artifactRevision: RevisionSha;
  limits: string[];
  reportRef: string | "NOT_RUN";
}

export interface TopicRecord {
  topicId: TopicId;
  displayTitle: string;
  subjectTags: string[];
  crossDisciplineTags: string[];
  charterRef: string;
  revisions: RevisionSet;
  sourceIds: SourceId[];
  evidenceRefs: EvidenceRef[];
  blueprintRef: string;
  staticContentRef: string;
  quickRecapRef: string;
  visuals: VisualRecord[];
  assessmentRef: string;
  reviews: ReviewLane[];
  canonicalRoute: string;
  routeAliases: string[];
  artifactStatus: ArtifactStatus;
  nextAction: string;
}
```

### Validation invariants

- `pdfPage` is an integer from 1 through `physicalPdfPageCount`.
- `printedPage` is observed from that physical page. It is never calculated.
- A source identity travels with its repository path, byte hash, edition statement, and real locator.
- `SOURCE_VERIFIED` requires an independent opened-source record at the same evidence revision.
- `CONFLICTED` retains both claims and cannot feed an unqualified learner assertion.
- A released topic has no open consequential `FAIL`, no unauthorized pending claim in learner copy, and all five review lanes recorded.
- `PASS` with an empty `limits` array is invalid.
- `NOT_RUN` never contributes to a pass count.
- `quickRecapRef` resolves only to verified claim IDs used by the final page.
- Every SVG has a `twinRef`, and the built HTML contains the adjacent inline twin, not only an external reference.

## 2.6 Store Binding and UI State

The store is a read-only projection for build and review. It never holds a second handwritten copy of the lesson.

```ts
export type LoadState =
  | "IDLE"
  | "LOADING"
  | "READY"
  | "UNAVAILABLE"
  | "STALE";

export interface TopicUiState {
  canonicalTopicId: TopicId | null;
  requestedAlias: string | null;
  loadState: LoadState;
  statusAvailability: "AVAILABLE" | "UNAVAILABLE";
  record: TopicRecord | null;
  staticContentPath: string | null;
  visibleReviewStates: Verdict[];
  offlineReadingAvailable: boolean;
}

export interface TopicStore {
  getSnapshot(): Readonly<TopicUiState>;
  resolveAlias(subject: string, alias: string): TopicId | null;
  selectStaticPublication(topicId: TopicId): string | null;
  selectReviewLanes(topicId: TopicId): readonly ReviewLane[];
}

export function createTopicStore(
  records: ReadonlyMap<TopicId, TopicRecord>,
  aliasRegistry: ReadonlyMap<string, TopicId>
): TopicStore;
```

Binding rules:

1. Parse YAML or JSON at build time or in an authorized control-plane process.
2. Validate the full `TopicRecord` before it enters the store.
3. Select published static HTML by canonical ID and exact content SHA, never by a duplicate `fullText` fixture.
4. A missing or corrupt orchestration record sets `statusAvailability: "UNAVAILABLE"`. It does not block the static page.
5. A stale index or mismatched SHA fails closed for release and remains visible in Review Studio.
6. Progress counters are not mastery and never become learner-outcome evidence.
7. Review Studio may show drafts and failures with explicit labels. The learner route exposes only the approved static package at its matched revision.
8. No client bundle receives credentials, restricted source text, or private review material.

[C:3679-3691; K:1614-1681]

## 2.7 Static P6 Teaching Structure

P6 is an authoring responsibility, never a learner-facing heading. A topic page uses semantic static HTML and this adaptable sequence:

```html
<article class="topic-page" data-topic="history-1858" data-revision="EXACT_SHA">
  <h1>Question-driven title</h1>
  <p class="syllabus-anchor">Verified syllabus anchor</p>

  <section aria-labelledby="foundation">
    <h2 id="foundation">Foundational core</h2>
    <!-- Trigger, Mechanism, Outcome, and Exam Trap as the subject requires. -->
  </section>

  <section aria-labelledby="worked">
    <h2 id="worked">Worked treatment</h2>
    <!-- Comparison, derivation, transformation, or mechanism trace. -->
  </section>

  <figure class="visual" id="fig-01">
    <!-- One static SVG, then its adjacent sr-only visual twin. -->
  </figure>

  <section aria-labelledby="precision">
    <h2 id="precision">Precision checks</h2>
    <!-- Source-labelled practice, not unsupported quiz claims. -->
  </section>

  <section aria-labelledby="recap">
    <h2 id="recap">Quick Recap</h2>
    <!-- Built only from verified claim IDs used on this page. -->
  </section>

  <footer class="source-register">
    <!-- Source, edition, physical PDF page, printed page, qualifier, and rights. -->
  </footer>
</article>
```

Build rules:

- Complex legal or historical phases use Trigger, Mechanism, Outcome, and Exam Trap subdivisions where they serve learning. Do not create paragraph walls.
- Every factual paragraph, row, label, and number maps to claim IDs through `data-claim` attributes or a companion claim-to-passage map.
- Placeholders, author comments, verification flags, review scores, and workflow labels stay outside learner copy.
- Quick Recap is a separate revision artifact derived after verification. It is not a formulaic summary box and adds no new fact.
- Visual count is derived from viewer questions. Zero visuals and native SVG fallback are valid outcomes.
- Raster scenes contain no typography. Labels, callouts, sources, caveats, and explanations live in HTML or SVG.
- A generated scene is labelled as an illustrative reconstruction and never treated as documentary proof.
- Learner copy contains no third-party tutoring references and no provider branding.

The old P6 drafts in C are structural references only. Their recall-based content and `NOT RUN` registers do not become accepted facts through this architecture. [C:685-715, 4122-4370]

## 2.8 Accessible SVG and Visual-Twin Contract

```html
<figure class="visual" id="fig-example">
  <svg xmlns="http://www.w3.org/2000/svg"
       viewBox="0 0 960 540"
       role="img"
       aria-labelledby="fig-example-title fig-example-desc"
       style="print-color-adjust:exact;-webkit-print-color-adjust:exact">
    <title id="fig-example-title">Specific relation taught by this figure</title>
    <desc id="fig-example-desc">Complete concise description of the visual relation</desc>
    <!-- Static vector geometry, direct labels, patterns, and annotations. -->
  </svg>

  <div class="sr-only visual-twin">
    <table>
      <caption>Equivalent text version of the figure</caption>
      <thead>
        <tr><th>Relation</th><th>From</th><th>To</th><th>Qualifier</th></tr>
      </thead>
      <tbody>
        <tr><td>Example relation</td><td>Observed item</td><td>Observed item</td><td>Observed limit</td></tr>
      </tbody>
    </table>
  </div>

  <figcaption>
    Caption, source note, and reconstruction badge where applicable.
  </figcaption>
</figure>
```

The twin is an equivalent, not a summary. It carries every fact, number, label, relationship, qualifier, and uncertainty encoded by the visual. It remains available to assistive technology in the digital artifact. Default print output prints the figure, caption, and source line. A text-only print edition may expose the twins through `body.print-text-twin`. The SVG must make sense without colour: use shape, pattern, line style, and direct labels. An absence is shown as a labelled note or table, never as an invented ghost region. [C:313-346, 3546-3549; K:3406-3428]

### Required print and screen-reader CSS

```css
.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}

.visual-twin {
  margin-block: 1rem;
  border: 1px solid #444;
}

@media print {
  @page {
    size: A4;
    margin: 1.5cm;
  }

  html,
  body {
    background: #ffffff !important;
    color: #111111 !important;
    font-size: 11pt;
    line-height: 1.45;
  }

  nav,
  header nav,
  aside,
  button,
  .no-print {
    display: none !important;
  }

  main,
  article {
    width: 100% !important;
    margin: 0 !important;
    padding: 0 !important;
  }

  h1,
  h2,
  h3,
  figure,
  table,
  .visual,
  .visual-twin,
  .exam-trap,
  .source-register {
    break-inside: avoid !important;
    page-break-inside: avoid !important;
  }

  h1,
  h2,
  h3 {
    break-after: avoid !important;
    page-break-after: avoid !important;
  }

  .sr-only,
  .visual-twin {
    position: absolute !important;
    width: 1px !important;
    height: 1px !important;
    overflow: hidden !important;
    clip: rect(0, 0, 0, 0) !important;
    white-space: nowrap !important;
  }

  body.print-text-twin .visual-twin {
    position: static !important;
    width: auto !important;
    height: auto !important;
    margin: 0.75rem 0 !important;
    overflow: visible !important;
    clip: auto !important;
    white-space: normal !important;
  }

  body.print-text-twin .visual-twin::before {
    content: "Text version of the visual";
    display: block;
    font-weight: 700;
    margin-block-end: 0.35rem;
  }

  svg {
    max-width: 100% !important;
    height: auto !important;
    print-color-adjust: exact !important;
    -webkit-print-color-adjust: exact !important;
  }

  a[href]::after {
    content: " (" attr(href) ")";
    font-size: 9pt;
    word-break: break-all;
  }

  * {
    print-color-adjust: exact !important;
    -webkit-print-color-adjust: exact !important;
  }
}

@media (forced-colors: active) {
  .visual svg {
    forced-color-adjust: auto;
  }
}
```

Print acceptance requires an actual PDF or paper inspection page by page. A stylesheet review is not a print test. Greyscale print must preserve every distinction through pattern, line style, shape, and direct label. Default print keeps the twin screen-reader-only; the figure, caption, and source line carry the visible print content. [C:762-792, 1073-1079; B:4; K:3416-3428]

## 2.9 Webapp Review Studio Boundary

The Review Studio is a control surface. It may show all artifact states with honest labels, collect reviewer findings, and link to the exact revision. It may not:

- Author or rewrite lesson facts.
- Turn a draft into `SOURCE_VERIFIED`.
- Hide a `FAIL` or `NOT RUN`.
- Serve a fixture as the learner page.
- Call a provider without approval.
- Treat a progress count as mastery.

The learner route serves only the approved static artifact at the stated SHA. If orchestration state is missing, the static page still opens and the status panel says `status unavailable`. [C:2814-2835; K:1669-1681]

---

# Part 3: Dual-Layer RAG Pipeline

## 3.1 What the Two Layers Are

The pipeline has two distinct layers with different authority.

| Layer | Name | Job | Authority |
|---|---|---|---|
| **A** | Recall layer | Find candidate passages and claim IDs from local sources | Discovery only. A high score is not evidence. |
| **B** | Verification layer | Resolve each candidate to a source identity, a real locator, an evidence packet, and an opened-page review | The only layer allowed to supply a publishable citation |

A third stage, synthesis, consumes Layer B packets. It never reads directly from Layer A. This prevents a lexical or vector match from becoming a fact without an opened source. [C:155-177, 255-261; K:208-225]

```text
local sources
  -> source registry with hashes and page counts
  -> page-by-page extraction
  -> atomic claim records with real locators
  -> recall index (Layer A)
  -> candidate retrieval
  -> claim and locator verification (Layer B)
  -> bounded evidence packet
  -> static drafting and review
```

## 3.2 Layer 0: Source Intake

Every source is registered before extraction. The minimum record is:

```yaml
source_id: "SRC-..."
sha256: "..."
repository_path: "history/resource/modern/...pdf"
authors: ["..."]
title: "..."
edition_statement: "Observed edition and printing"
physical_pdf_page_count: 616
text_layer: "READABLE | IMAGE_BACKED | CORRUPT_MAPPING | PARTIAL"
rights: "CLEARED | QUOTATION_ONLY | UNRESOLVED"
opened_pages:
  - pdf_page: 230
    printed_page: "200"
    method: "VISUAL"
    note: "Relevant body read from page image"
```

Intake rules:

- The file hash and repository path are recorded together.
- The edition statement is observed from the file, not inferred from its filename.
- Physical PDF page count is measured from the file.
- A printed page label is recorded only when that physical page has been opened.
- Image-backed, corrupt-text, and unreadable pages are marked honestly.
- A source may be retained for a bounded topic slice while whole-book coverage remains zero.
- Rights status never improves because a file is locally present.

[C:181-205; K:208-237; E:sources.json]

## 3.3 Layer 0.5: Page Ledger and Chunking

The extraction unit is the page region, not an arbitrary character window. A paragraph, table, figure, footnote, proviso, or box is a candidate unit. Every page gets a ledger row even when no claim is extracted.

```yaml
page_ledger:
  source_id: "SRC-..."
  pdf_page: 230
  printed_page: "200"
  disposition: "EXTRACTED | BLANK | INDEX | DECORATIVE | UNREADABLE | IMAGE_ONLY_PENDING"
  claim_ids: ["H1858-E05", "H1858-E06"]
  omissions: "Bounded topic selection, not a whole-page census"
```

Chunking rules:

1. Never cut a condition, exception, proviso, footnote, table legend, or cross-page clause away from the claim it limits.
2. Attach context links: `continues_from`, `exception_of`, `footnote_of`, `table_ref`, and `legend_ref`.
3. Keep the exact source locator on every chunk.
4. Preserve conflicts as separate claim records. Never average them into a consensus sentence.
5. Keep an inference typed as inference. It cannot inherit the source status of the passage that inspired it.
6. Retain a page image or visual-inspection note where text extraction is doubtful.
7. A failed or unreadable page is visible in the ledger. It is not silently treated as empty.

[C:189-213, 904-906; K:210-223]

## 3.4 Layer A: Recall Index

Layer A may use lexical search, SQLite FTS5, embeddings, or another local index. The current Topic 1 pack uses a portable SQLite FTS5 lexical index, not semantic embeddings. That choice is valid because recall quality is tested separately from authority.

Each indexed candidate carries:

```yaml
candidate:
  claim_id: "H1858-E05"
  source_id: "SRC-..."
  pdf_page: 230
  printed_page: "200"
  chunk_text: "Authored paraphrase or permitted extract"
  query: "council initial selection"
  rank: 1
  method: "LEXICAL_FTS5 | VECTOR | HYBRID"
```

Layer A rules:

- Rank orders candidates for review. It does not establish truth.
- Search output is labelled `unreviewed candidate discovery` until Layer B accepts it.
- A query hit without a claim ID and locator is not usable in drafting.
- Retrieval tests use a gold set of questions and expected claim IDs per POC topic.
- A search index is pinned to an evidence revision. A stale index cannot support release.
- The index never stores restricted raw text beyond the rights decision.

[C:255-259; K:145-151; E:README.md]

## 3.5 Layer B: Verification and Evidence Packet

Layer B resolves a candidate to a publishable evidence unit.

```yaml
evidence_packet:
  packet_id: "EP-H1858-01"
  topic_id: "history-1858"
  claim_id: "H1858-E05"
  claim_text: "Concise authored paraphrase"
  extraction_type: "PARAPHRASE"
  claim_type: "FACT | DATE | DEFINITION | DOCTRINE | INTERPRETATION | DATA | QUOTATION"
  source:
    source_id: "SRC-..."
    repository_path: "history/resource/modern/...pdf"
    sha256: "..."
    edition_statement: "..."
    pdf_page: 230
    printed_page: "200"
    inspection: "VISUAL"
  authority: "PRIMARY | OFFICIAL | SCHOLARSHIP | TEXTBOOK | DERIVED"
  qualifiers:
    - "Single secondary-source statement"
    - "Primary Act not opened"
  context_claim_ids: []
  conflicts: []
  status: "SOURCE_VERIFIED | CONFLICTED | UNVERIFIED | DISPROVED | STALE"
  reviewed_by: "Auditor 1 role"
  review_revision: "<evidence SHA>"
  limits:
    - "Not a whole-page census"
```

A packet is publishable only when:

- The source identity and file hash match the registry.
- The physical page exists within the measured PDF.
- The printed-page label was observed on that page.
- The claim does not assert more than the page supports.
- Conditions and exceptions travel with the claim.
- The review is independent of the extractor.
- The limits field is populated.
- Any conflict is retained, not resolved by model preference.

[C:167-177, 206-212, 235-253; K:1546-1597]

## 3.6 Context Injection Contract

A drafting agent receives a bounded packet, never the whole library and never raw retrieval output.

```yaml
topic_context_pack:
  topic_id: "history-1858"
  charter_ref: "G1-1858"
  evidence_revision: "<SHA>"
  packets: ["EP-H1858-01", "EP-H1858-02"]
  conflicts: ["..."]
  gaps: ["Exact Section 41 wording not established"]
  source_register_ref: "..."
  prohibited:
    - "Do not infer a page from a chapter number"
    - "Do not treat a secondary summary as statutory text"
    - "Do not fill a gap from memory"
```

Injection rules:

1. Inject only packets at the current evidence revision.
2. Include conflicts and gaps, not only supporting claims.
3. Include the qualifier text that must appear in learner copy.
4. Exclude unrelated book text and private reviewer discussion.
5. If the packet is insufficient, return a gap. Do not invite a plausible guess.
6. If a conflict affects the learner claim, the draft must show the uncertainty or omit the claim.
7. A model may propose wording. It cannot upgrade a claim status.

[C:487, 881-915; K:1598-1613]

## 3.7 Real Page Citation Rule

This rule is absolute.

- Cite a textbook by `source_id`, physical PDF page, and observed printed page.
- Cite a statute, judgment, or official release by its official identifier and opened locator.
- Never derive a page with arithmetic or any chapter-number multiplier. The banned fallback class is recorded in Appendix A.3.
- Never transfer a page offset from one edition to another, even when the titles match.
- Never cite a page for a fact that came only from a summary, a search snippet, or model memory.
- If the page was not opened, the status is `UNVERIFIED` and the page field is absent.

The historical fallback defect is recorded at `work/researcher-2/knowledge-base/CHIEF-RECONCILIATION-AND-INPUT-REQUEST.md` line 34. It describes a missing source section fabricating a page through a chapter-number multiplier, and states that sampled rows citing page 30 by that route are not verified. This architecture prohibits that class completely. [E:CHIEF-RECONCILIATION-AND-INPUT-REQUEST.md:34]

## 3.8 Completeness Without False Claims

"No fact missed" is a bounded operational claim, not a slogan. It requires all four:

1. A page ledger disposition for every physical page in the declared scope.
2. Sampled recall at a published threshold with the sample method stated.
3. A disposition for every claim in the topic view: use, recap, extension, exclude, or pending.
4. An external sweep for omissions, with results recorded.

A bounded topic slice can use selected pages and still be useful. It cannot claim whole-book completion. The Topic 1 pack explicitly marks all ten selected page rows `PARTIAL_TOPIC_SELECTION` and states that whole-book completion remains zero. [C:261-268; E:coverage.json, README.md]

## 3.9 Retrieval Failure Behavior

| Failure | Required behavior |
|---|---|
| No candidate found | Record a verified-absent gap after a documented search. Do not invent a source. |
| Candidate has no locator | Reject from drafting. Return to extraction. |
| Locator outside PDF | Reject and flag the source record. |
| Printed page missing | Mark `UNVERIFIED`; do not calculate. |
| Conflicting sources | Preserve both, define the conflict, and keep the learner claim qualified or pending. |
| Text layer corrupt | Use visual inspection if possible; record the method. |
| Rights unresolved | Quote only within the allowed limit or omit. Do not export raw text. |
| Index stale | Fail release and rebuild against the current evidence revision. |

## 3.10 Retrieval Evaluation

Each POC topic needs a small gold set before release:

```yaml
retrieval_test:
  query: "What did the 1858 settlement change in London?"
  expected_claim_ids: ["H1858-E01", "H1858-E03", "H1858-E06"]
  must_not_return: ["claims about 1861 reform as if enacted in 1858"]
  evidence_revision: "<SHA>"
  result: "PASS | FAIL | NOT_RUN"
  limits: ["Bounded to selected pages"]
```

Retrieval precision is necessary but not sufficient. A perfect hit still goes through Layer B. [C:259, 1282]

---

# Part 4: The Five POC Topic Charters

## 4.0 Common Charter Contract

Every charter uses the same anatomy:

1. Learner puzzle.
2. Observable outcomes with IDs.
3. Misconception targets.
4. Evidence obligations and exclusions.
5. Representation choice and visual-twin requirement.
6. Depth boundary and recap obligation.
7. Assessment and acceptance gates.

Every `G2` goal cites at least one outcome ID. Every `G3` test cites an outcome or misconception ID. An outcome with no test is an orphan goal. A test with no outcome is an orphan test. [C:2262-2276, 2596-2599]

All five charters below remain design contracts. None is a verified lesson. No topic is publication-approved.

## 4.1 G1: Crown Rule 1858

**Charter:** `G1-1858`

**Canonical topic:** `history-1858`

**Bounding:** One bounded legal and administrative change associated with 1858, with the Proclamation as a primary-source target. Bounding inherits the provisional DL-0041 option (a). [C:2347-2352]

**Learner puzzle:** In 1858 the Company stopped governing India. What actually changed in who decided things, and how much of the famous Proclamation was new machinery versus a promise? [C:2354-2357]

### Observable outcomes

| ID | Depth | Learner can | Evidence of success |
|---|---|---|---|
| `G1-1858-O1` | core | Name the bodies replaced and the office and council created, with composition qualified | Correct before-and-after structure, with a visible limit where a fact is secondary-only |
| `G1-1858-O2` | core | Distinguish the Act from the Proclamation by instrument, issuer, and function | Assigns statements to the correct instrument and explains why |
| `G1-1858-O3` | core | Classify Proclamation statements as assurance or mechanism | Classification cites wording or a verified paraphrase and separates promise from implementation |
| `G1-1858-O4` | deeper | State what continued after 1858 | Names a documented continuity and attributes it to an opened source |
| `G1-1858-O5` | deeper | Separate later labels from what the 1858 documents say | Flags a later title or later reform as outside 1858 |

### Misconception targets

- M1: the Act and the Proclamation are one instrument.
- M2: the Proclamation created the new offices.
- M3: the Company was legally dissolved in 1858.
- M4: 1858 brought self-government or enforceable individual rights.
- M5: the imperial title dates from 1858. It does not. The Royal Titles Act is later, and the title was proclaimed later still. [C:2368-2372, 4126]

### Evidence packet

The committed pack at `ef0c2082` contains four secondary textbook sources. They are evidence for a bounded institutional explanation, not primary statute. The real locator pairs are:

| Evidence | Claim | Grover PDF / printed | Spectrum PDF / printed | Dube PDF / printed | NCERT PDF / printed |
|---|---|---|---|---|---|
| `H1858-E01` | Company government transferred to the Crown; colonial rule did not end | 233 / 203 | 229 / 200; 612 / 589 | none | none |
| `H1858-E02` | The 1857 crisis is connected to the transfer | 233 / 203 | 229 / 200 | none | none |
| `H1858-E03` | Secretary of State was a cabinet minister with responsibility described to Parliament | none | 612 / 589 | 152 / 136 | none |
| `H1858-E04` | Council of India in London had fifteen members and must not be confused with the Governor-General's council in India | 233 / 203 | 612 / 589 | 152 / 136 | none |
| `H1858-E05` | Initial Council selection is described as eight Crown nominees and seven chosen by the Court of Directors; later replacement by co-option | 230 / 200 | none | none | none |
| `H1858-E06` | The earlier Company and Board of Control arrangement ended; metropolitan direction concentrated in Crown government | 230 / 200 | 592 / 569; 612 / 589 | none | none |
| `H1858-E07` | Governor-General continued to head government in India; Viceroy expressed Crown representation | 234 / 204 | 612 / 589 | 152 / 136 | none |
| `H1858-E08` | Canning is identified as first Viceroy; the Allahabad announcement is associated with him | 233 / 203 | 229 / 200 | none | none |
| `H1858-E09` | Act passage on 2 August 1858 and Proclamation announcement on 1 November 1858 are distinct events | none | 229 / 200 | none | none |
| `H1858-E10` | Proclamation account rejects further territorial expansion, respects princes' rights, and asserts Crown paramountcy | 230 / 200 | 230 / 201 | none | none |
| `H1858-E11` | Proclamation account promises religious freedom without official interference | none | 230 / 201 | none | none |
| `H1858-E12` | Proclamation promises impartial law and service access; later recruitment practice restricted access | 230 / 200 | 230 / 201 | none | none |
| `H1858-E13` | Amnesty account excludes persons convicted of directly participating in murder of British subjects | 230 / 200 | none | none | none |
| `H1858-E14` | India Office salaries, pensions, and establishment charges were paid from Indian revenues | 234 / 204 | none | none | none |
| `H1858-E15` | Administrative continuity can coexist with a change in sovereign authority | 230 / 200 | none | 152 / 136 | none |
| `H1858-E16` | Repression and differentiated treatment of landholders belong to the context | none | none | none | 52 / 306 |
| `H1858-E17` | Surviving records and pictures are uneven and carry viewpoint | none | none | none | 53 / 307 |
| `H1858-E18` | 1858 must be separated from later council and legislative reforms | none | none | 152 / 136 | none |

Every row above is a real physical-page citation from the pack. These are secondary textbook descriptions. The exact wording and legal operation of Act sections, including Section 41 financial concurrence, are not established. Council eligibility detail, the Proclamation's exact text, rights clearance, and independent review also remain open. [E:01-evidence-register.md, sources.json, coverage.json]

### Evidence rules for this charter

- Use the official Act text and an archival or official Proclamation reproduction before any clause-level claim.
- Keep the four textbooks at `TEXTBOOK` authority. They cannot settle exact statutory wording.
- Do not transfer page offsets between the 2017 Spectrum file and the separate 2019 or 2020 files.
- Do not present the imperial title as an 1858 event.
- Record conflicting official dates rather than silently choosing one.
- Keep the 1861 reforms as a pointer outside the bounded topic.

### Visual and twin: institutional before-and-after matrix

**Viewer question:** Who acquired authority in London, who continued to govern in India, and which parts were continuity rather than redesign?

**Visual form:** A static two-column matrix with seven rows. Use hatched fill for replaced or created bodies and dashed borders for continuity. Use a triangle marker for change and two bars for continuity. Do not rely on colour.

**SVG title:** `Who held authority over India before and after the 1858 settlement`

**SVG desc:** `A seven row comparison of metropolitan authority, Indian administration, accountability, and financing before and after the 1858 transfer, distinguishing changed institutions from continuities.`

**Twin columns:** Question, Before, After, Changed or carried over, Source IDs, Qualifier.

**Required twin rows:** territories; London policy authority; checking council; parliamentary accountability; European troops; Governor-General in Council; payment from Indian revenues.

**Source mapping:** E01, E03 to E07, E14, and E15. The twin must mark E05 as a single secondary-source statement and must not invent a Section 41 financial rule. [C:4205-4331; E:01-evidence-register.md]

**Scene decision:** No documentary scene is approved. A generated Allahabad scene would be atmosphere only, must contain no typography, must carry an illustrative-reconstruction badge, and cannot authenticate the ceremony. If no documented setting exists, omit the scene.

### Assessment and acceptance

The Auditor 2 pack uses changed-fact probes T1 to T8: missing statute, reversed order, overruled council, 1860 petition, 1877 newspaper, Company in 1862, Governor-General title, and continuity audit. All remain `NOT RUN` until a non-author administers them. Acceptance needs the source rows for Act, Proclamation, and Company end to pass Auditor 1. [C:4373-4406, 4476-4598]

## 4.2 G2: Article 136, Special Leave to Appeal

**Charter:** `G1-ART136`

**Canonical topic:** `polity-art136`

**Learner puzzle:** The Constitution already gives fixed appeal routes to the Supreme Court. Why does it also allow a discretionary route from almost any court or tribunal, and what stops it from becoming a second appeal in every case? [C:2281-2285]

### Observable outcomes

| ID | Depth | Learner can | Evidence of success |
|---|---|---|---|
| `G1-ART136-O1` | core | State what clause 1 covers and clause 2 excludes from the constitutional text | Paraphrases both clauses without adding or dropping a category |
| `G1-ART136-O2` | core | Distinguish the leave stage from the appeal stage | Orders the steps and states what refusal of leave does |
| `G1-ART136-O3` | core | Contrast special leave with as-of-right and certificate routes | Completes a comparison of trigger, decider, and discretion without swapped cells |
| `G1-ART136-O4` | deeper | Explain that limits on use come from judicial self-restraint, not the text | Correctly attributes a stated limit to text or Court practice |
| `G1-ART136-O5` | core | Decide availability on unseen scenarios | Gives correct availability and a reason on new fact patterns |

### Evidence rules

- The constitutional text comes from an official Constitution of India source.
- Every judgment proposition is read from an official report, never a coaching summary.
- The DL-0004 sample items remain unverified hypotheses: the Assembly quotation, "wealthy litigants", the "grave injustice" threshold, the interlocutory claim, the tribunal route, and the case summaries.
- A statistic needs a dated official source or is omitted.
- No textbook page is cited unless that physical page is opened and registered.

[C:2311-2313, 3782-3790]

### Visual and twin

**Visual:** A three-route comparison matrix, with an optional ordered flow of leave to appeal to disposal.

**Rows:** constitutional source; trigger; who decides; discretion; exclusion; typical limit.

**Twin:** A linear-readable table with the same six rows. Any flow gets an ordered-list twin. The twin must state that refusal of leave and the merits of the appeal are different questions only if an opened source supports that wording. [C:2317-2318, 2337-2338]

**Scene:** None.

### Assessment

Probe types: clause boundary, gate versus room, route classification, discretion attribution, and unseen availability. The promised independent L2 set is not written in C, so status is `NOT RUN`. [C:5117-5127]

## 4.3 G3: RBI Monetary Policy Tools

**Charter:** `G1-RBIMP`

**Canonical topic:** `economy-rbi-policy-tools`

**Learner puzzle:** When the RBI changes one rate, why does every loan rate not change the same day, and why does it need tools other than that rate? [C:2418-2421]

### Observable outcomes

| ID | Depth | Learner can | Evidence of success |
|---|---|---|---|
| `G1-RBIMP-O1` | core | Classify each tool as rate-based or quantity-based | Sorts the verified tool list correctly |
| `G1-RBIMP-O2` | core | Trace a policy rate change through transmission and name a friction at each step | Produces the chain with a plausible friction per hand-off |
| `G1-RBIMP-O3` | core | State where CRR money and SLR money sit and what each restricts | Places both correctly on a bank balance sheet |
| `G1-RBIMP-O4` | core | Predict the direction of effect when a tool rises or falls | Predicts correctly on unseen changes |
| `G1-RBIMP-O5` | core | Read the corridor and order its floor, policy rate, and ceiling | Orders the rates correctly |
| `G1-RBIMP-O6` | deeper | Report a current value with an `as_of` date | Value matches a primary official source on that date |

### Evidence rules

- RBI publications and Monetary Policy Committee resolutions are primary official sources.
- The statutory basis for the committee and inflation target must be verified from the governing Act.
- Every number carries an `as_of` date and a primary source.
- Exam literature and model memory never supply a rate value.
- The Economy verification register in C is incomplete: E-01 to E-32 are cited but not catalogued, while E-33 to E-38 are the only defined rows. No claim of 38 closed rows is allowed. [C:5151-5155, 5171-5178, 6744]
- No textbook page is cited until opened and registered.

### Visual and twin

**Visual A:** A static corridor diagram with SDF as floor, repo as policy rate, MSF as ceiling, and a shaded band for the overnight call rate. Use hatching and direct labels, not colour alone.

**Visual B:** A five-step transmission chain from policy decision to market rate, bank funding, loan reset, borrower decision, and demand.

**Twin A:** Ordered list of every boundary, each labelled with its role and the source claim ID. State that the market rate varies between floor and ceiling. Do not state that it equals the repo rate.

**Twin B:** Ordered list with one friction per hand-off and a qualifier marking inference where the source only supports mechanism.

**Scene:** None.

### Assessment

The reference Auditor 2 pack defines TX1 to TX8 for changed-fact transfer. Those keys are provisional until Auditor 1 closes the source rows. A page must not answer an absent-Governor case that its evidence cannot settle. [C:5159-5178, 5229]

## 4.4 G4: Malwa and Bundelkhand Physiography

**Charter:** `G1-MALBUN`

**Canonical topic:** `geography-malwa-bundelkhand`

**Learner puzzle:** Malwa and Bundelkhand both lie in central India, so why do they differ so much in ground, soil, water, and farming? [C:2482-2485]

### Observable outcomes

| ID | Depth | Learner can | Evidence of success |
|---|---|---|---|
| `G1-MALBUN-O1` | core | Locate each region and name the definition being used | Places each region on an outline and cites the boundary authority |
| `G1-MALBUN-O2` | core | Explain how rock differs and how it shapes soil | Produces a sourced causal statement for each region |
| `G1-MALBUN-O3` | core | Explain differences in relief and drainage | Names the drainage system or direction with a source |
| `G1-MALBUN-O4` | deeper | Link physiography to water holding and land use with dated data | Gives a claim supported by a dated figure |
| `G1-MALBUN-O5` | deeper | Identify where sources disagree on boundaries | Names a disagreement and its cause |

### Evidence rules

- Geological survey and mapping authorities are primary official sources.
- Water and land-use figures carry a year and a measuring authority.
- Map outlines are sourced or visibly marked `schematic`.
- Rights are checked for every outline and image.
- The Narmada-Son and Satpura-Maikal pair is outside this charter.
- No textbook page is cited until opened and registered.

### Visual and twin

**Visual:** Paired same-scale schematic locator maps plus a substrate-to-soil-to-water-to-use causal chain. Use pattern fills and labelled boundaries. Do not invent precise boundaries where the authority is unresolved.

**Twin:** A comparison table with region, definition, rock, soil, drainage, storage, land-use implication, source, and dated limit. The chain is repeated as an ordered list.

**Scene:** Optional and rights-dependent. A generated landscape is discouraged because it can invent geography. A rights-clear photograph is preferable to a synthetic scene.

### Assessment

Probe types: boundary definition, rock and soil causality, drainage direction, dated-data use, and source disagreement. All are `NOT RUN` until source rows and a non-author pack exist. The pack's F2 probe should confirm the draft contains no unsupported boundary, area, elevation, or rainfall figure. [C:6124-6188]

## 4.5 G5: Active and Passive Voice in Official Correspondence

**Charter:** `G1-VOICE`

**Canonical topic:** `language-official-voice`

**Learner puzzle:** Official letters often say "It has been decided that" instead of "We decided". When is that the right choice, and when does it hide responsibility? [C:2544-2547]

### Observable outcomes

| ID | Depth | Learner can | Evidence of success |
|---|---|---|---|
| `G1-VOICE-O1` | core | Transform sentences between voices across tenses and modals | Transformations are correct on unseen items |
| `G1-VOICE-O2` | core | Identify verbs and structures that do not passivize | Flags them with a reason |
| `G1-VOICE-O3` | core | Choose a voice for a stated official purpose and justify it | Justification refers to agent, focus, or register |
| `G1-VOICE-O4` | deeper | Revise an over-passive paragraph while keeping it formal | A non-author judges the revision clearer and still formal |
| `G1-VOICE-O5` | core | Spot voice errors in exam-style items | Every item has exactly one defensible answer |

### Evidence rules

- A standard grammar reference supports form rules.
- No claim about official drafting convention until a government procedure source is opened.
- All practice letters are original.
- Hindi voice terms are verified before glossary use.
- No textbook page is cited until opened and registered.

### Visual and twin

**Visual:** A slot-exchange diagram for subject, verb, object, and optional agent, followed by a small decision tree for choosing voice by purpose.

**Twin:** Sentence pairs in plain text, a non-passivizable verb list, and an ordered decision rule. The twin must preserve the exact example sentences and the purpose justification.

**Scene:** None.

### Assessment

Probe types: tense-preserving transformation, non-passivizable verbs, agent restoration, dangling modifier, and a purpose-based voice choice. The Language draft self-flags a possible "three ways" versus "fourth use" mismatch, so no count is canonical until Auditor 1 and Auditor 2 resolve it. [C:5551-5650]

---

# Part 5: Quality Assurance and Review Pods

## 5.1 Independence Model

Review pods are defined by capability, not branding.

| Role | Owns | Cannot do |
|---|---|---|
| **Researcher 1** | Methodology, schemas, handoffs, charters, continuity | Accept content |
| **Researcher 2** | Research, evidence packets, plans, blueprints, visual specs, drafts | Accept own work |
| **Auditor 1** | Source, fact, legal, chronology, locator fidelity | Author the content audited |
| **Auditor 2** | Pedagogy, misconceptions, transfer, falsification, Summit chair | Author the content audited |
| **Auditor 3** | Schemas, IDs, routes, assets, accessibility, print, tests | Author the content audited |
| **Implementor** | Authorized integration and static assembly | Invent facts, hide pending states, certify content |
| **Owner** | Scope, rights, privacy, provider access, budget, release | Outsource accountability for release |
| **Consultant** | Advisory peer opinion | Count as evidence or acceptance |

If one agent fills several roles, independence is nominal and every affected record must say so. [C:3559-3572]

A blind-first review is required. The reviewer forms an independent source map before reading the author's reasoning. Canary defects may be seeded in an uncommitted sandbox to test whether the audit detects them. Different lanes use different reviewers where possible. [C:943-946]

## 5.2 Auditor 1: Source and Locator Fidelity

Auditor 1 checks the exact revision and reports per claim.

Required checks:

1. Open the source, not a summary.
2. Match source identity, hash, edition, and physical PDF page count.
3. Confirm the physical page exists and the printed-page label was observed.
4. Compare a quotation at character level with the opened page.
5. Test whether the source supports the entire claim, not part of it.
6. Preserve conditions, provisos, exceptions, footnotes, and table legends.
7. Counter-source the highest-risk claims.
8. Classify each result as `SOURCE_VERIFIED`, `DISPROVED`, `CONFLICTED`, `UNVERIFIED`, or `REMOVED_WITH_REASON`.
9. Record limits, including inspected pages and unread pages.
10. Reject any calculated page, transferred edition offset, or secondary summary used as statutory text.

A file hash is identity evidence only. It is never proof that the content is correct. [C:206-212, 3315-3333; K:2972-2995]

## 5.3 Auditor 2: Transfer and Falsification Probes

Auditor 2 does not ask the learner to repeat the page. A valid transfer item changes a fact so that memorization without understanding fails. The reference scoring is:

- **K:** keyword only; cannot apply it.
- **P:** partial application; misses a constraint.
- **T:** transfer; applies the relation to changed facts and states the limit.

Only `T` counts as transfer. A non-author administers the probe. Closed-book comes first. Falsification items may be open-book. [C:4465-4474, 5159-5165]

### Reference TX1 to TX8 framework

This is the Economy reference pack. Its expected reasoning is not a source and its keys are provisional until Auditor 1 closes the relevant rows. Other topics must define their own probes and must not reuse these keys.

| ID | Changed fact | Expected transfer behavior | Hidden trap | Row dependency |
|---|---|---|---|---|
| **TX1** | Banks hold surplus cash; policy rate is cut; corridor margins stay as announced | Place the call rate near the floor and explain that the floor moves with the policy rate; surplus does not block the early hand-offs, weak demand blocks the last | Reciting "a cut lowers all rates" | E-05, E-06, E-07, E-36 |
| **TX2** | Banks are short of cash; call rate sits at the ceiling; policy rate is cut | The corridor shifts down, but the market rate can remain above the policy rate, so the stance and market gap is a liquidity problem | Treating the policy cut as automatically closing the gap | E-07, E-36 |
| **TX3** | Loans reprice quickly; deposits are long and fixed; policy rate is cut | The loan side moves first at reset, deposits lag, and a short-run margin squeeze follows as an inference, not a page fact | Presenting an inference as a sourced claim | E-24, E-25, E-26 |
| **TX4** | A bank wants to hold SLR above the statutory ceiling | The bank cannot exceed the ceiling alone; the answer comes from the governing Act, not from the page's general description | Guessing that the regulator may do anything | E-21, E-35 |
| **TX5** | Inflation is above the upper band for two quarters, then returns inside on the third | No failure under a three-consecutive-quarter rule; the same logic applies below the lower band | Counting any single breach as failure | E-17, E-33 |
| **TX6** | The committee votes to raise its own target | The committee does not set its own target; the Government does, in consultation, by notification | Confusing instrument and target | E-15 |
| **TX7** | The Governor is absent, four members are present, and the vote is tied | The page must say it cannot answer the absent-Governor case; the learner must not guess | Inventing a casting vote that the evidence does not establish | E-10, E-11 |
| **TX8** | Old notes call the reverse repo rate the floor | The floor role changed; the fixed-rate reverse repo has its own rate; every rate fact needs an `as_of` date | Using stale rate architecture | E-03, E-05, E-28 |

[C:5167-5178, 5229]

### Supporting probe families

- **Direction and kind:** trace cash and collateral for repo, reverse repo, SDF, and MSF.
- **Transmission:** order the hand-offs, name the fastest and slowest, and explain a break without calling it a policy failure.
- **Institution:** identify committee composition, appointment, quorum, voting, and the consequence of missing the target.
- **Falsification:** search for contradictory sentences, stale values, invented motives, double-read visuals, greyscale failures, and unsupported strength words.

### Probe failure handling

- A result below `T` returns the item to a new revision with a row mapping.
- A probe with no result is `NOT RUN`.
- A result is valid only at the tested SHA.
- A changed fact that the page cannot answer is a valid probe of the page's stated limit.
- An answer key changes when its source row is disproved.
- A test or threshold edit needs a ledger record; otherwise it is potential test weakening.

[C:5165, 1310-1315, 1676]

## 5.4 Auditor 3: Technical, Print, and Accessibility

Auditor 3 checks the built artifact, not the source prose.

| Check | Pass evidence |
|---|---|
| Identity and routes | Canonical IDs resolve; aliases resolve once; wrong-topic resolution fails |
| Claim resolver | Every `data-claim` or claim-map entry resolves at the current revision |
| Visual parity | Every SVG has a title, desc, viewBox, direct labels, and an equivalent twin |
| Zero-Dash | Em-dash count 0 and en-dash count 0 |
| Static reading | Full lesson readable with JavaScript disabled |
| Print | Actual A4 PDF or paper proof preserves text, figures, twins, captions, and sources |
| Greyscale | Shape, pattern, line style, and direct labels preserve meaning |
| Keyboard | Every control is reachable and operable with visible focus |
| Screen reader | Reading order and twin behavior verified by a person or recorded `NOT RUN` |
| Contrast | Text and meaningful graphic boundaries meet the chosen standard |
| Offline | Static page opens without network or AI |
| Single source | Learner page derives from the approved content SHA, not a fixture |
| Search | Index contains approved content only and is revision-bound |
| Build | Documented build completes; no unresolved 404 or console failure |

Manual accessibility checks remain `NOT RUN` until a person performs them. [C:762-792, 983-995; K:762-792]

## 5.5 Five Review Lanes

Never merge or average these lanes:

1. **Source truth:** locators, claim support, conflicts, currency.
2. **Teaching quality:** explanation, sequence, misconceptions, transfer.
3. **Learner understanding:** human evidence only; an AI proxy is L0 and cannot prove learning.
4. **Technical and access:** static build, keyboard, screen reader, zoom, print, greyscale.
5. **Release readiness:** rights, privacy, revisions, rollback, owner approval.

Each lane reports `PASS`, `FAIL`, `BLOCKED`, `NOT RUN`, or `N/A`. A single consequential `FAIL` blocks release regardless of other scores. A `PASS` with empty limits is invalid. [C:948-954, 1266-1331]

## 5.6 Betterment and Stop Rule

A Betterment Summit may run only on a frozen SHA with no open consequential audit failure.

Panel seats: learner-reader, skeptic, visual and accessibility reviewer, completeness reviewer, currency reviewer, and the author as responder, not ruler.

A proposal is accepted only when it names learner benefit, evidence, and a test. Stop when a full independent sweep finds no material gain. Cap at three sweeps unless the owner overrides. [C:1217-1260]

Adjacent topics go to the backlog. They do not enter the POC to satisfy an improvement impulse.

## 5.7 Release Gate

Release requires all of the following:

- Owner authorization.
- Matched code, content, evidence, and report revisions.
- Static reading with JavaScript disabled.
- Actual A4 print proof reviewed page by page.
- Rights, privacy, and cost resolved.
- No open consequential `FAIL`.
- All `NOT RUN` items visible in the release note.
- Rollback path tested or explicitly `NOT RUN` with a blocker.
- Release statement no wider than the evidence.

A green build proves only the build criteria at that SHA. It does not prove facts, teaching, learning, accessibility, or print quality. [C:1129-1157]

---

# Appendix A: Reference Registries and Historical Defects

This appendix is reference material. It is not the front door and should not be memorized before starting a topic.

## A.1 Seven-Rule Crosswalk to the Fuller Contract

| Front-door rule | Fuller constraints preserved |
|---|---|
| 1. Zero-Dash | Quotes stored with escaped original code points and a normalization record |
| 2. Visual twin | Valid viewBox, unique title and desc, no raster text, print-visible twin |
| 3. Static teaching | No phase label in learner headings; no script-dependent content |
| 4. Approval and provenance | Same-origin calls; no secrets; no provider fallback without disclosure |
| 5. Opened source | Tiered authority; conflicts preserved; no T3 or T4 corroboration |
| 6. Independent acceptance | One writer; blocked work does not halt independent work |
| 7. Honest verdicts | Revision-bound results; empty limits invalid; no averaged lanes |

Additional binding constraints from the fuller twelve-rule set:

- No formulaic summary boxes, artificial word caps, repetitive template headings, placeholders, meta-instructions, review flags, or third-party tutoring references in learner copy.
- Do not force a visual, story, current-affairs item, local link, or test count where it does not apply. Explain non-applicability.
- Nothing is defined by subject folder. Subject is a tag.
- Every phase has a status: executed, coalesced with a reason, or not applicable with a reason.
- A result, threshold, or lint change needs a durable record.

[C:3539-3555, 7137-7147]

## A.2 Registries

| Registry | Minimum fields |
|---|---|
| Source register | `source_id`, path, SHA-256, format, physical pages, edition, authority tier, rights, text-layer quality, opened pages |
| Page ledger | Source, physical page, printed page, disposition, claim IDs, omissions |
| Claim record | Claim ID, source, locator, type, text, conditions, `as_of`, status, reviewer |
| Topic view | Claim sets marked agreement, conflict, or complement; cross-subject tags; rebuild query |
| Gap record | Topic, missing evidence, search evidence, scope, owner phase |
| Decision ledger | Decision ID, statement, status, supersedes, superseded by, evidence, revision |
| Test record | Test ID, lane, outcome IDs, revision, method, reviewer, result, limits |
| Visual record | Asset ID, viewer question, claim IDs, SVG IDs, twin, caption, source note, greyscale, print |
| Event log | Append-only event ID, actor, task, artifact, from-state, to-state, timestamp |
| Release note | Scope, four revisions, test register, known limits, rollback |

[C:185-253, 1317-1331, 1655-1724; K:1546-1613]

## A.3 Historical Defect Log

| Defect | Evidence | Permanent guard |
|---|---|---|
| Fallback page formula `15 + chapter_number * 15` fabricated citations | `work/researcher-2/knowledge-base/CHIEF-RECONCILIATION-AND-INPUT-REQUEST.md` line 34 | Reject calculated pages; require opened physical and printed page pair |
| 140-line duplicated block and garbled splice in C | C:5129-5408 | Canonical section IDs and duplicate scan before release |
| Economy register claims 38 rows while E-01 to E-32 are uncatalogued | C:5151-5178, 6744 | Row-count reconciliation; no acceptance until every cited row exists |
| Visual legibility fix applied unevenly | C:6251-6259, 6381-6383, 7092-7102 | Measured print and screen legibility at the minimum text size |
| Review Studio claims wider than verified | C:1960-1966, 2814-2817 | Label owner-stated, built, specified, and `NOT RUN` separately |
| Economy draft has internal rate-authority contradiction | C:6388-6399 | Contradiction scan and Auditor 2 falsification |
| Table grouping semantics unverified | C:6503-6511 | Auditor 3 table-header and reading-order test |
| Generated scene could be mistaken for documentary evidence | C:4671-4687 | Illustrative badge, no typography, scene omitted without documented setting |
| Current client-rendered POC route is not static teaching | `webapp/src/app/subject/[subject]/poc/[topicId]/page.tsx` uses client state and runtime markdown | Migrate teaching content to static HTML; keep webapp as control plane |
| No whole-book coverage | E:coverage.json, README.md | Mark selected pages `PARTIAL_TOPIC_SELECTION`; never report complete coverage |

## A.4 Diagnostic Checklist

Before a topic leaves `DRAFT`:

- [ ] Charter approved and outcomes observable.
- [ ] Every source registered with hash, edition, physical page count, and rights.
- [ ] Every quoted or paraphrased page opened by a reviewer.
- [ ] Physical page and printed page recorded as a pair.
- [ ] No calculated page or transferred edition offset.
- [ ] Conflicts preserved and gaps visible.
- [ ] Every learner assertion maps to a claim ID.
- [ ] Every visual answers a learner question.
- [ ] Every SVG has a valid viewBox, unique title and desc, and direct labels.
- [ ] Every SVG has an adjacent equivalent `sr-only visual-twin`.
- [ ] No raster contains text.
- [ ] Static page works with JavaScript disabled.
- [ ] Print CSS avoids page breaks inside figures and tables.
- [ ] Print preserves the figure, caption, source line, and page tracing.
- [ ] If a text-only print edition is claimed, `body.print-text-twin` exposes every twin.
- [ ] Greyscale preserves all distinctions.
- [ ] Em-dash count is 0 and en-dash count is 0.
- [ ] No placeholder, review flag, or workflow label in learner copy.
- [ ] Quick Recap derives from verified claims only.
- [ ] Auditor 1, Auditor 2, and Auditor 3 results exist at the exact revision.
- [ ] Every untested item is `NOT RUN` with a blocker and owner.
- [ ] Release authorizes only what the evidence proves.

## A.5 Zero-Dash Audit Commands

Run from the repository root after any edit:

```bash
python - <<'PY'
from pathlib import Path
p = Path("prompts/deepai/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md")
s = p.read_text(encoding="utf-8")
em = s.count("\u2014")
en = s.count("\u2013")
print(f"em_dash={em} en_dash={en}")
raise SystemExit(0 if em == 0 and en == 0 else 1)
PY
```

A shell scan can corroborate the Python result:

```bash
grep -nP '[\x{2014}\x{2013}]' prompts/deepai/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md || true
grep -cP '[\x{2014}\x{2013}]' prompts/deepai/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md
```

The second command must print `0`. Store the command, output, file SHA, and timestamp in the technical review record. [C:983-995]

## A.6 Current Open Issues

These are not architecture ambiguities. They are known evidence or implementation gaps that block publication claims.

1. Primary Act and Proclamation texts for 1858 are not opened in the committed pack.
2. Section 41 financial concurrence is not established.
3. Council initial selection is a single secondary-source statement.
4. Source rights clearance is unresolved.
5. No human learner tests are run.
6. Economy rows E-01 to E-32 are cited but not catalogued.
7. The five POC charters remain drafts, not accepted charters.
8. The current webapp POC route is a control-view prototype, not the static teaching surface.
9. Visual legibility and greyscale results are not measured for all topics.
10. Print proofs and screen-reader reviews remain `NOT RUN` until performed.

## A.7 Doubts Protocol

If an agent finds conflicting instructions, a missing path, an unreadable source, or an ambiguous claim:

1. Do not guess.
2. Do not invent a page, source, fact, test, approval, or repository inspection.
3. Write two or three options.
4. State the evidence each option needs.
5. Recommend one option.
6. Mark the affected work `BLOCKED` only if it cannot safely continue.
7. Continue independent safe work.

Escalate to the owner as: **What to ask Researcher 1?** followed by numbered, specific questions.

---

**End of master architecture.**

This document is complete as architecture. Its claims about repository state are limited to paths and facts checked during synthesis. Its claims about topics are limited to the charters and evidence cited. No topic is certified for publication by this document.

