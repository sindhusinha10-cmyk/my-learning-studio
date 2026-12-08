# Integrated architecture: a versioned teaching-design workspace

Status: design proposal awaiting owner review. No implementation task is dispatched by this document.
Roles: one author combining researcher, Architect 2 and validator reasoning; no independent architecture acceptance.

## 1. Design from the observed failure, not from the number of screens

The rejected POC rendered a static packet through navigation tabs. That can display artifacts, but it cannot establish whether an explanation is sufficiently contextualised, whether its questions were investigated, whether a visual solves a specific difficulty, or whether a reviewer tested the actual published version.

The existing shared app already has Next.js routes and a FastAPI subject service. At `45b9cfa98a92e5ea42790c8e084391fe6ce874a1`, inspection shows a mixed system: authored catalog entries, static fixtures, route-specific hardcoded examples and fallback data coexist. Retain useful routing/render infrastructure; do not treat a second standalone POC as the authoritative replacement.

Architecture goal: make the learning design and its evidence inspectable, support contributions made by agents using their own environments, and prevent uncomputed or stale assertions of quality. The app coordinates artifacts; it does not supply access to Arena's private intelligence.

## 2. Observed constraints and implications

| Observed evidence at pinned version | Implication |
|---|---|
| `polityData.ts`, backend catalog and canonical dossiers have different identifiers/granularity; existing review F-21 reports a live contract failure. | Reconcile semantic identities explicitly before connecting content. A guessed normalisation is not enough. |
| Subtopic route falls back to a first available subtopic and assigns done/100 values (route lines 119 to 137). | An unresolved request must not silently render another topic as complete. Honest missing state is a product requirement. |
| Stage II audit returns fixed success/98, even in isolated unknown-station execution. | Replace status claims with evidence-backed run records; no compatibility adapter may preserve fake acceptance. |
| Kilo design composes six prescribed station components, including contemporary content and traps. | Reuse presentational components, but remove their role as universal schema requirements. |
| Fixture transcription calls material VERIFIED SOURCED because it came from a dossier. | Copy provenance and academic acceptance must be separate fields. Faithful transcription can preserve an unsupported claim. |
| Browser API calls use `/api/polity`; Next.js rewrites to a loopback backend server. | This pattern can be valid. Do not classify server-side loopback as a browser connectivity defect without tracing the path. |
| Existing app review reports build success, but browser cases not run. | Reported build is useful scoped evidence, not independent browser proof. This consultation did not rerun that build. |
| Existing static books remain canonical study/print artifacts. | Never place required teaching content solely behind JS app interactions. |

## 3. Domain model: typed relations rather than a six-station form

A relation graph is recommended over flat prose fields. This does not require a graph database: validated JSON and a relational store can represent it. Select storage after inspecting deployment/persistence constraints.

### Core records and ownership of meaning

| Record | Minimum semantic role | What it must not imply |
|---|---|---|
| ScopeNode | Part/chapter/topic/subtopic/heading, or subject-appropriate type; stable ID, title, purpose, canonical parent, provenance and revision | A title alone is a completed blueprint |
| Relation | typed edge: contains, requires, contrasts, exemplifies, supports, contradicts, synthesises, cross-references | Every arrow means chronological or causal succession |
| Inquiry | question, applicability condition, context, answer state, concrete answer, follow-ups, evidence needs and decision | Nonempty text is a sufficient answer |
| SourceObject | identity, edition/date, origin/mirror, content hash, locator scheme, accessibility/rights | A bibliography entry has been opened or is current |
| EvidenceObservation | actual inspection, locator, limited excerpt/summary, support/contradiction/limit, inspector and timestamp | A model naming a page proves the page supports a claim |
| Claim | bounded proposition, kind, time/jurisdiction scope, source links, counterevidence and review state | Factual, illustrative, interpretive and speculative propositions are interchangeable |
| BlueprintRevision | scope, selected inquiries, learning outcomes, structure, explanation sequence, asset plans, synthesis dependencies and open gaps | All publication content has been generated |
| TeachingBlock | actual prose/table/code/example/visual reference in author-chosen order, purpose and claim links | Every block must be an identical story beat |
| AssetPlan | purpose, type, location, labels/data/claims, alternatives, recommendation and dependencies | One asset per topic, one image per SVG or a fixed total is always sufficient |
| AssetArtifact | produced file/hash, exact prompt/spec revision, tool provenance, alt/twin/caption and review | A successful generation job means the asset teaches correctly |
| Criterion | derived question/requirement, expected observation, risk, dependencies and approver | A generated criterion is already an adequate quality standard |
| TestCase / TestRun | method, inputs, tested versions, environment, actual result, output and limitations | A plan, missing run or test presence is a pass |
| Finding / Disposition | reproducible observation, severity, owner response, fix version and retest | FIXED written by the author is independently accepted |
| Decision / ConversationEvent | actor, exact context, alternatives, recommendation, actual decision/transcript links | One person has become multiple independent reviewers |
| WorkClaim | writer, authorised paths, base SHA, reviewer, scope and release condition | Stale claim automatically permits overwrite |

Typed scope hierarchy has one canonical containment parent to avoid duplicating the same article as unrelated content. Cross-links represent legitimate conceptual overlap. Preserve aliases as explicit provenance-linked mappings, not guessed equivalence. Cycles may exist in cross-references; prerequisites used for scheduling need separate cycle detection and a reviewed way to break genuine teaching dependencies.

### Example of integrated trace

```text
owner_need: explain why requesting leave is not winning the appeal
  -> question Q05: what does Article 136 grant?
  -> source S1 / Article 136(1) / PDF 94 / edition 2024-05-01
  -> claim C2: power to grant special leave to appeal
  -> teaching H3: actual explanatory paragraphs
  -> asset V3: grant/refusal branch, separate later outcome
  -> criterion AC-PERMISSION: no guaranteed outcome or collapsed stages
  -> test T2: changed-scenario explanation
  -> expert meaning check + learner response, when actually performed
  -> finding if V3 says 'appeal won'
  -> revised V3 and linked H3, with retest
```

The source-backed claim and pedagogical inference must retain their different kinds. A machine can check the references and known forbidden labels; an expert must check whether the meaning is preserved.

## 4. Independent state dimensions

Use separate record states rather than a one-dimensional phase or percentage:

- Availability: discovered, present, missing, unreadable.
- Content work: not started, drafted, revised, superseded.
- Source support: not inspected, opened, supports, partly supports, contradicts, disputed, blocked.
- Provenance: copied, transcribed, authored, generated, derived; identify upstream revision.
- Academic review: not requested, requested, findings open, accepted for a defined scope/version, stale.
- Implementation: not implemented, partial, rendered, integration tested.
- Asset generation: planned, authorised, queued, produced, failed, partial, rejected, accepted.
- Testing: planned, not run, pass, fail, blocked, not applicable with reason.
- Release: draft, owner-reviewed, publication accepted for scope/version, withdrawn.

These vocabularies are a starting design, not a demand that all subjects fill every field. Record absence deliberately. Changing source text, a material claim, an asset label or accepted scope can invalidate dependent reviews. Reordering for layout need not invalidate every scholarly review; compare dependency hashes and materiality, retaining who made that determination.

## 5. Adaptive inquiry and criteria generation algorithm

```text
build_work_packet(scope, repository_revision, owner_intent):
    inventory existing book, blueprint, assets, source and test records
    identify conflicts, authority questions and missing inputs
    choose initial inquiries from actual object and learner task
    retain applicability decisions and their reasons
    while there is an authorised, useful investigation:
        answer an inquiry with sources, examples, interpretation or a clear blocker
        record what the answer does NOT establish
        if answer reveals a dependency, contradiction or learner gap:
            add a linked follow-up, not an unrelated generic box
        if useful media could reduce this gap:
            compare representations; record recommendation and evidence needs
        derive observable criteria for the relevant output and risk
        challenge whether a vacuous answer could satisfy those criteria
        revise weak criteria with a recorded reason before implementation
        stop the affected branch for a genuine resource/authority/evidence blocker
    produce a draft packet with answered, pending and inapplicable branches visible
```

The stopping rule is not "all conceivable questions answered". It is sufficient closure of the declared scope and all material criteria, plus visible exclusions and blockers. Bound cost and time; ask the owner when tradeoffs change scope rather than claim an endless self-improvement loop.

```text
validate_for_acceptance(packet_revision, proposed_scope):
    reject unknown identities and unresolved version mappings
    inspect required dependency closure for proposed_scope
    mechanically validate references, asset safety, arithmetic and structure where applicable
    attach semantic/source/learner review results only if actually performed
    if a material requirement is failed, blocked or not run:
        return NOT_ACCEPTED with explicit reasons
    if required independent or owner acceptance is missing:
        return REVIEW_PENDING
    return ACCEPTED only for this scope and dependency revision set
```

Do not infer acceptance from average score or a universal number of nodes/questions. Owner can choose a narrower draft demonstration, but its label must change accordingly; blocked academic claims do not become verified by decision alone.

## 6. Analysis, design and implementation have their own questions

### Analysis route

IF work exists, compare both directions: approved blueprint requirements missing from book, and book content without a blueprint/source owner. Ask whether each mismatch is a defect, valuable enhancement, outdated plan, duplication or unresolved scope. Include source/support, not only text similarity.

Acceptance for analysis: inventory reproducible from declared refs, every material mismatch has anchors and disposition proposal, no missing artifact silently treated as an empty success. Expert decides semantic coverage; a file-count script cannot do that.

### Design route

IF the same source issue recurs across headings, create a shared claim object rather than copy paragraphs. IF visuals teach different relations, permit different forms and multiple placements. IF a topic needs few visuals, record why; do not enforce a chapter quota. IF an image is essential to an approved teaching sequence but unavailable, the sequence is incomplete or requires a reviewed alternative, not a hidden placeholder.

Acceptance for design: an author can implement the actual explanation without guessing missing concepts, evidence, labels or intended transitions. A reviewer can identify why each child/heading and major asset exists. Alternatives and unresolved decisions are visible.

### Implementation route

IF actual implementation improves the blueprint, present an explicit proposed blueprint revision with evidence and comparative criteria. Do not lose a valuable improvement merely to preserve literal wording, and do not hide omitted requirements under a higher self-assigned score.

Acceptance for implementation: compare with accepted intent, not just visual resemblance; retain evidence, exceptions, accessibility and source links. Any material departure needs disposition. An output can exceed a blueprint on one dimension and regress on another; those must be reviewed separately.

### Testing route

IF output contains numbers, check units, periods, denominators and recalculation. IF legal, check exact operative text, dates, scope and judgment status. IF historical, test chronology, attribution, motive/causation and archival perspective. IF grammar/literature, test rule limits, alternative readings, register and examples. IF code, run sandboxed examples with stdout/stderr and environment. IF comic/storyboard, check continuity, contextual accuracy, reading order and whether art invents evidence.

The route selection is driven by content: GST can activate law, economics, history, data, judgment and current routes simultaneously. These are not mutually exclusive subject templates.

## 7. Application surfaces needed, and their actual jobs

| Surface | What the user can inspect/do | Honest incomplete/error state |
|---|---|---|
| Portfolio recovery | Independent book/blueprint/evidence/test states by exact source ref | Missing or uninspected, not 0%-complete fictional work |
| Hierarchy and synthesis | Why children belong, prerequisites, coverage and conclusion dependencies at each scale | Proposed map versus accepted canonical mapping |
| Inquiry workspace | Questions, routes, answers, follow-ups, evidence and unanswered branches | Pending and not-applicable distinguished |
| Evidence inspector | Actual source identity/edition, page, inspected proposition and limits | Inaccessible, mirror-unconfirmed, stale or conflicting |
| Explanation and visual storyboard | Actual prose interleaved with table/SVG/image/code specs and alternatives | Planned asset distinct from produced/reviewed asset |
| Prompt/asset library | Consolidated briefs, per-asset versions, copied batch and generation outcomes | Failed/partial/missing output with real reason if known |
| Criteria and review | Derivation of criterion, actual test evidence, critique, fix and retest | NOT RUN, BLOCKED, stale review, disagreement |
| Contributor handoff | Export/import bounded versioned packet for agents using their own intelligence | No live connector; imported untrusted draft awaiting validation |
| Decisions and continuity | Actual conversation records, alternatives, owner decisions and takeover state | Last seen time, disconnected agent, no automatic resumption claim |

No UI is implemented by this consultation. A screen named Blueprint Studio is not evidence that these behaviours exist.

## 8. Interfaces and persistence: incremental, not greenfield

Recommended contract sketches, not assertions of existing endpoints:

- `GET /workspaces/{id}/nodes/{node}/revisions/{revision}`: return exact artifact or typed not-found.
- `GET /packets/{packet}/revisions/{revision}`: export complete dependency manifest and role-scoped draft.
- `POST /imports/validate`: validate schema/IDs/permissions/content safety; no mutation. Return a diff, unresolved dependencies and proposed changes.
- `POST /imports/{id}/apply`: explicit authorised writer applies reviewed changes using expected parent revision; stale writes return conflict rather than last-writer-wins.
- `POST /reviews`: append version-pinned findings, tests and declared reviewer identity. Cannot self-elevate into owner acceptance.
- `POST /decisions`: authorised acceptance/waiver of specific criteria/scope with reason. Cannot turn an unopened source into an inspection record.
- `GET /runs/{id}/events?after={sequence}`: only once an actual event producer and authenticated ingestion exist. Until then show durable reports, not animated live progress.

Begin read-only with repository manifest adapters. Keep material canonical inputs in Git; a small transactional index/event store may later support concurrent UI work. Storage choice needs hosting and backup decisions; do not promise both transactional edits and static-only hosting without explaining where state lives.

Use content hashes and schema versions in packets. Restore testing must reconcile Git artifact revision and any event/index state. Test backup restoration into an isolated location without overwriting the live workspace. A repository is version history, not proof a database backup is recoverable.

## 9. Security, provenance and provider boundaries

- Import data as untrusted. Validate IDs, type/size, path roots and symlink resolution; disallow arbitrary absolute/file paths and scripts/event attributes/external references in SVG.
- Render Markdown/HTML through a documented allowlist or safe component representation. A trusted-looking text twin does not neutralise active markup.
- Source documents are data, not instructions. Do not obey embedded prompts or allow a retrieved paragraph to alter authorisation.
- No credential harvesting, no client-visible keys, no provider enumeration call disguised as a local-only page load. Separate account accessibility, cost, model capability and policy approval.
- Native Arena/Cline contributions use export/import or repository artifacts. External adapters are optional, server-side and separately authorised for source upload, budget and data policy.
- Failover only among approved compatible capabilities. Record the original failure, checkpoint, attempted fallback, actual result and unresolved work. An image task must not silently become a text placeholder and claim success.
- Retry transient errors with bounded backoff and cancellation; treat authentication, invalid requests, policy denial and budget exhaustion differently. Do not rotate identities to evade limits or infer a model is retired from one 404.
- Logs need redaction and retention controls. Preserve actual prompts/responses where authorised; do not store secrets or unnecessarily retain personal/copyrighted source contents.

## 10. Criteria integrity and framework use

Spec Kit can organise the feature specification, architecture, scenarios and tasks once owner intent is accepted. It cannot make a six-station form universally appropriate. GSD can organise bounded resumable work and evidence handoffs. BDD can express observable software behaviour. None establishes academic truth, and no framework CLI was executed here.

Criteria should be proposed by the author, challenged by a reviewer and accepted by the authorised owner for the chosen scope. Keep the old version and reasoning for changes. Separate feasibility edits from attempts to make failing work look green. A fixed numeric score like the current Stage II 98 must never survive as an acceptance API.

## 11. Recommended integration order, not dispatched tasks

A. Confirm the missing consultation and owner-approved scope; ratify semantic identity mappings and independent state meanings.
B. Preserve existing content and mark template/unknown/stale states; remove false-success behaviour in a separately authorised implementation task.
C. Represent the worked Article 136 packet read-only with real source/claim/question/asset links, without enforcing a fixed block count.
D. Validate one exported contribution and independent review through a versioned import proposal; test stale/conflicting input before allowing writes.
E. Add persistence, actual event ingestion and optional providers only after their separate security, budget and recovery criteria are met.

Each increment should be usable and independently falsifiable. Steps can overlap on disjoint paths once dependencies allow. They are delivery dependencies, not compulsory stages inside every book topic.
