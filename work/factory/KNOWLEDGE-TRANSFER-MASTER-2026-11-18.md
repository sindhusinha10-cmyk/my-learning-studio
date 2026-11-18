# Master Knowledge Transfer

Date: 2026-11-18 (IST)
Status: ACTIVE HANDOFF
Audience: Sub-architects, team leads, specialist pods, future Lead Architect
Workspace: `F:\Code by Akshat\mppsc deepai`
Primary source workspace: `F:\Code by Akshat\mppsc`

This document transfers the working knowledge needed to continue the book factory without replaying the full conversation. Read it before touching any artifact. Then read the specific files named in each section.

## 1. Mission

Build an autonomous, evidence-bound book production factory for MPPSC History and Polity, with a static, print-first web edition.

The factory must produce:

1. A reconciled whole-book blueprint.
2. Source and claim knowledge bases.
3. Chapter packets that pass source, teaching, visual, technical, and release gates.
4. Static HTML lessons with print CSS, no client JavaScript for teaching content, and accessible SVG with adjacent text twins.
5. Review records bound to frozen artifact hashes.

The factory must not produce:

1. Fabricated sources, page numbers, quotations, subagent reports, approvals, screenshots, or tests.
2. Generated imagery presented as historical evidence.
3. A chapter labelled approved or released before the gates are met.
4. A knowledge base that looks like evidence but contains templates.

## 2. Non-negotiable rules

1. ZERO-DASH INVARIANT: no em dash U+2014 and no en dash U+2013 in any generated file or response. Use ASCII hyphens. Verify with Python, not grep.
2. NO HALLUCINATED PAGE MATH: a page citation needs a physical PDF page and an observed printed page, opened and recorded. Never calculate a page from a chapter number or edition offset.
3. STATIC AND PRINT-FIRST: no client JavaScript for teaching content. Every SVG needs an adjacent `sr-only visual-twin`.
4. BOOK ONLY: no Three.js, WebGL, GLB, animation, or video.
5. CANONICAL SOURCES ONLY: official CAD, official Constitution text, Ambedkar, Austin, Basu, Pandey, Laxmikanth 7e or 8e, and permitted standard compilations. No coaching or YouTube handles in learner attribution.
6. UNTESTED IS NOT PASS: use `NOT_RUN` for an unadministered check. A producer cannot accept its own work.
7. PRESERVE GAPS: do not fill an unsupported row with general knowledge. Mark it unsupported or text-only.
8. REVIEWS BIND TO BYTES: a review is valid only for the exact frozen hash it names.
9. NO SUBAGENT COMMITS: pods write their owned files. The Lead coordinates commits.
10. FREE MODELS ONLY: no paid fallback, no automatic spillover. Stop on zero allowance or unknown charge.
11. DO NOT RESET OR SWITCH BRANCHES automatically. Read other branches with `git show`. Report divergence.
12. NEVER PRESENT A PROPOSED AGENT, MODEL CALL, REVIEW, OR TEST AS COMPLETED.

## 3. Repository and branch state

Remote: `https://github.com/sindhusinha10-cmyk/mp.git`

Local workspace HEAD: `0ffc7bf3f2a118628b56f22e9a2dc50c2347442d`

Frozen remote tip: `6f9aedad1808b218cd609968e646167db520bd7d`

Frozen tip is on both:

- `origin/arena/deepai-master-factory`
- `origin/arena/f3417d95-mp`

Base branch: `arena/f3417d95-mp` at `6e1e89773f09faff7bffe54d0dfec0a03f17eac6`

Launch baseline: `01232f8c...`

Branch facts:

1. The local line and the arena line are disjoint after `6e1e8977`. There is no ancestor relation between `0ffc7bf3` and `6f9aeda`.
2. Local `0ffc7bf3` is 4 ahead and 19 behind `origin/arena/deepai-master-factory`.
3. The five `feature/*` branches are ancestors of `origin/main` with zero unique commits.
4. `implementor1` diverged from main and has 219 commits on one side and 563 on the other.
5. Arena branches split at merge bases `728d9608` and `9bb93b63`.
6. `origin/arena/deepai-master-factory` is `f3417d95` plus one commit, `6f9aeda`.
7. Only `6f9aeda`, `305fb84`, and `0ffc7bf3` carry the frozen r4 bytes.

The detailed record is `work/factory/BRANCH-INVENTORY-2026-11-18.md`.

Do not merge or reset until the owner chooses the canonical r4 line.

## 4. Frozen 1858 pilot

Topic: Crown Rule 1858, canonical topic ID `history-1858`.

Frozen files at `6f9aeda`:

| File | Bytes | CRLF | SHA-256 |
|---|---:|---:|---|
| `work/topics/history-1858/content/draft-r4.html` | 53,257 | 937 | `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b` |
| `work/topics/history-1858/content/draft-r4-claims.yaml` | 25,399 | 634 | `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b` |

Same bytes are at local `305fb84`.

Superseded:

- `524885b` serves LF-normalized copies: HTML 52,320 bytes `0fc3ec7d...`; claims 24,765 bytes `a2b13a32...`.
- `f3cb4d16` also serves LF copies.
- Do not relabel `524885b` as the reviewed artifact.

Review provenance caveat:

1. The r4 reviews name local HEAD `350bdf3b`, where the reviewed tree was still untracked.
2. Their hash binding is valid for the frozen bytes.
3. They are not commit-level provenance for `6f9aeda`.
4. This caveat is recorded in `work/factory/FROZEN-ARTIFACT-REGISTER.md`.

Review state:

| Review | Verdict | Meaning |
|---|---|---|
| `AUD1-H1858-R1` | `HOLD_PRIMARY_SOURCE` | 17 of 18 claims SOURCE_VERIFIED at TEXTBOOK authority; E15 inference; CFR-03 conflict quarantined |
| `AUD2-H1858-R4` | `ACCEPT_FOR_SOURCE_AND_TECHNICAL_CLOSE` | Teaching close only, not release |
| `AUD3-H1858-R4` | technical checks pass, screen reader NOT RUN | A4 partial |
| `PA-H1858-R4` | `RECOMMEND_APPROVAL` | Progression only |
| `DR-1858-002` | `TEACHING_AND_TECHNICAL_CLOSED` | Highest honest state |

Gates:

| Gate | Status | Missing |
|---|---|---|
| A1 source | `BLOCKED` | Provenance-bearing Act 1858 and Proclamation; Section 41 and Council questions |
| A2 teaching | `NOT_RUN` | Non-author administration of T1 to T8 and misconception probes |
| A3 visual | `BLOCKED` | Seven-row charter matrix; current page has five rows plus a three-row boundary table |
| A4 technical | `PARTIAL` | Screen-reader run; keyboard not applicable and not tested |
| A5 release | `NOT_RUN` | Rights decision, owner release approval |

Gap state:

- Open blocking: G01, G02, G03, G05, G08, G12, G13.
- Limiting: G04, G06, G11.
- Closed: G07.
- Partial: G09.
- Not run: G10.

## 5. What the 1858 page may and may not claim

May claim at TEXTBOOK authority:

- The transfer of government from the Company to the Crown as described by secondary textbooks.
- The Secretary of State and the London Council of India, with composition qualified.
- Continuation of the Governor-General, with the Viceroy designation as Crown representation.
- The Act and Proclamation as distinct instruments, with reported dates attributed to the secondary source.
- Reported Proclamation assurances, classified as assurance or mechanism.
- Administrative continuity alongside the change in sovereign authority.

May not claim:

- Clause-level Act wording before an official Act is opened.
- Section 41 financial concurrence or veto.
- Exact Proclamation text or a complete list of exceptions.
- Council appointment, tenure, and eligibility as settled statutory fact.
- The imperial title as an 1858 event.
- Self-government, representative control by Indians, or enforceable individual rights in 1858.
- That the Company was legally dissolved in 1858.
- The Councils Act 1861 as 1858 content.
- A documentary Allahabad scene or an authenticated ceremony image.
- Third-party coaching channels or model memory as authority.

E15 remains an inference. Do not promote it without evidence.

No Section 41 label or rule appears in learner copy. The recap has eight items and excludes E15.

## 6. Source and claim discipline

Every claim needs:

1. A claim ID.
2. A bounded statement.
3. A source ID.
4. Repository path.
5. File hash.
6. Physical PDF page.
7. Observed printed page.
8. Extraction method.
9. Authority tier.
10. Rights state.
11. Claim status.
12. Review record.

Evidence promotion happens only after Auditor 1 opens the page. Two textbooks agreeing is not independent verification. A file hash proves local byte identity, not publisher authenticity or factual truth.

The source register pattern to copy is `work/topics/polity-art136/evidence/source-register.yaml`.

Article 136:

1. The local topic is `work/topics/polity-art136/`.
2. All claims are `PENDING_SOURCE`.
3. The remote file `polity/resource/OFFICIAL-BARE-TEXT-ARTICLE-136.md` is marked VERIFIED but has no official URL, page image, hash, or review binding.
4. It cannot be promoted.
5. Acquire an official Constitution or court source before clause-level authoring.

## 7. Polity knowledge base status

File: `subjects/polity/00-source-vault/knowledge_vectors.sqlite`

SHA-256: `0e87cea9427a0c7efff1760ec9f1f90b1c98ed5fbdb601640563fb823a72678e`

Independent audit verdict: quarantine.

Facts:

1. 205 rows, 41 chapters, five chunks per chapter.
2. All 205 texts carry the same boilerplate tail.
3. All 615 fact objects are three templates: `constitutional_text`, `case_law`, `state_nuance`.
4. Every `case_law` object says "Landmark Supreme Court bench holding" even for ancient chapters.
5. Twelve numeric Laxmikanth chapters satisfy `page = (chapter_id + 1) * 15`.
6. No source hash, PDF page versus printed page pair, rights state, review state, or embedding model identity.
7. Non-canonical labels include Physics Wallah Udaan and CivilsDaily Smash Mains.
8. No CAD, official Constitution, Basu, Pandey, Austin, or Ambedkar rows.

One correction to the independent report: there are 43 distinct `(book, page)` pairs, of which 8 are reused; 39 distinct page numbers, of which 9 are reused. The report's "43 of 39" sentence is wrong. The verdict is unchanged.

Quarantine rule:

1. Every row is `NO_CLAIM`.
2. Every page is `UNVERIFIED_PLACEHOLDER`.
3. No citation or page number from this store may enter learner copy.
4. The vault README "Phase 1 Complete" claim must become `STUB`.
5. Rebuild only through the Topic Knowledge Pack pipeline.

Detailed record: `work/factory/KNOWLEDGE-BASE-AUDIT-2026-11-18.md`.

## 8. Blueprint state

History has no authorised chapter list. `INV-HIS-VOL` says `PLANNED` or `NOT_STARTED`. The 28-module architecture is proposed only. Do not invent an approved queue.

Proposed first three Modern History units:

1. H16 Advent of Europeans and British territorial expansion.
2. H17 Great Revolt of 1857 and its repression.
3. 17b Crown Rule 1858 pilot.

Proposed first three Polity units:

1. Display 01 Historical Background, 1600 to 1947.
2. Display 02 Making of the Constitution, 1946 to 1950.
3. Display 03 The Assembly, the Six Charges and the Legacy.

Readiness order:

1. History 1858.
2. Polity Display 01.
3. Polity Display 03.
4. Polity Display 02.
5. History H17.
6. History H16.

Article 136 is outside this list and remains `PENDING_SOURCE`.

Polity count conflict: 29, 39, or 42 chapters. Owner must decide.

Polity Display 01 duplicate surfaces:

- `01a-trading-company.html`, `01b-company-rule.html`, `01c-crown-and-transfer.html`
- `01a-historical-background.html`, `01b-crown-rule.html`

Owner must choose the canonical file family.

Detailed record: `work/factory/BLUEPRINT-RECONCILED-FIRST-THREE-2026-11-18.md`.

## 9. Visual system

The 1858 charter requires one static institutional matrix with seven rows.

Required rows:

1. Territories.
2. London policy authority.
3. Checking council.
4. Parliamentary accountability.
5. European troops.
6. Governor-General in Council.
7. Payment from Indian revenues.

Current page has five matrix rows plus a separate three-row boundary table. This is recorded as a deviation in `DR-1858-001`, not as compliance.

Visual rules:

1. Static inline SVG only.
2. Unique `title` and `desc` IDs.
3. `viewBox` required.
4. Direct labels, not colour-only encoding.
5. Greyscale-safe.
6. Hatching for replaced or created bodies.
7. Dashed borders for continuity.
8. Triangle for change, two bars for continuity.
9. No Section 41 edge.
10. Distinguish the London Council from the Governor-General's council in India.
11. Adjacent `sr-only visual-twin` with six columns: Question, Before, After, Changed or carried over, Source IDs, Qualifier.
12. Unsupported rows must look unsupported, not verified.
13. Generated historical imagery cannot satisfy the SVG requirement.

The visual and teaching pod design is `work/factory/VISUAL-AND-TEACHING-POD-PLAN-2026-11-18.md`.

The coverage auditor brief is `work/factory/WAVE3-COVERAGE-AUDITOR-BRIEF.md`.

## 10. Teaching system

A teacher does not dump every fact. The target is all load-bearing facts, traceable, with selection.

Story spine:

1. Puzzle.
2. Stakes.
3. Concrete case.
4. Mechanism.
5. Turn.
6. Consequence.
7. Boundary.
8. Retrieval.

Voice rules:

1. Cause and consequence over chronology alone.
2. Use because, but, therefore, and for example only when the relation is real.
3. Explain a term at first use.
4. Put the visual at the point of confusion.
5. One concrete example before the general rule.
6. Separate reported practice from statutory rule.
7. State uncertainty plainly.
8. No invented dialogue, scenes, uniforms, weather, or motives.
9. No exam-trap headings unless the exam tests that distinction.
10. End with transfer, not a summary paragraph.

Teaching quality tests:

1. Can a reader retell the causal chain in 60 seconds?
2. Can the reader answer why without reciting a list?
3. Can the reader distinguish mechanism from outcome?
4. Can the reader name and correct one misconception?
5. Can the reader transfer the idea to a new case?
6. Is every factual detail traceable?
7. Does the visual clarify the exact weak point?
8. Does the chapter admit one unresolved question?

## 11. Agent organisation

The user wants a hierarchy, not a flat swarm.

Recommended structure:

```text
Owner
  Lead Architect
    Sub-Architect: Content and Research
      Team Lead: History
        Researcher
        Fact checker
        Gap checker
        Knowledge topper
        Writer
        Reviewer
      Team Lead: Polity
        Researcher
        Fact checker
        Gap checker
        Writer
        Reviewer
    Sub-Architect: Visual and Teaching
      Team Lead: SVG
        SVG planner
        SVG builder
        SVG reviewer
        SVG coverage checker
        SVG enhancer
        Accessibility and print tester
      Team Lead: Teacher Story
        Story author
        Misconception designer
        Learner probe designer
        Beta user tester
        Critic
    Sub-Architect: Engineering and Release
      Team Lead: Platform
        Application designer
        Developer
        Application tester
        QA
        Regression tester
        Accessibility tester
        Feature checker
        Feature enhancer
      Team Lead: Release and Git
        Git operator
        Build verifier
        Coverage checker
        Release gate auditor
    Sub-Architect: Knowledge Base and Sources
      Team Lead: Source acquisition
        Source scout
        Rights checker
        Page opener
        Text extractor
      Team Lead: Knowledge base rebuild
        Schema designer
        Index builder
        Retrieval tester
        Independent auditor
```

Role rules:

1. A sub-architect designs and sequences work, and may delegate to leads. It does not accept its own design.
2. A team lead owns one bounded workstream and may delegate specialist tasks.
3. A developer may edit only its assigned surface.
4. A tester may not fix the defect it finds without a separate review.
5. A reviewer may not rewrite the artifact it reviews.
6. A coverage checker maps claims and questions to outputs.
7. A quality enhancer proposes improvements; the owner of the artifact applies them.
8. A manager coordinates, does not approve.
9. A beta user tester is not evidence of learning unless the protocol is recorded.
10. Every pod writes a decision record, a task packet, or a report. No invisible work.

## 12. Factory workflow

Every chapter moves through:

1. Ask: define the learner question, scope, and exclusions.
2. Gather: source register, opened pages, claim packet, gaps.
3. Write: chapter draft, claim map, visuals, twin, probes.
4. Check: source review, teaching review, visual coverage, technical and accessibility.
5. Release: rights, owner approval, freeze, register.

Two-level approval:

1. Artifact-level: the chapter owner and independent reviewer.
2. Release-level: the release gate and owner.

Reviews must name the exact frozen SHA. A stale target is rejected.

Atomic task packet path:

`speckit/<subject>/<chapter-slug>/`

Files:

1. `01-SPECIFICATION.md`
2. `02-TECHNICAL-PLAN.md`
3. `03-TASKS.md`
4. `04-TEST-PLAN.md`

## 13. Git protocol

Do not run `git reset`, `git checkout` of another branch, or `git merge` without owner instruction.

Read another branch with:

```bash
git show <ref>:<path>
```

Normal `git commit` has hung on a lazy fetch of `85a36d61...` in this partial clone. Use plumbing when needed:

```bash
git write-tree --missing-ok
git commit-tree <tree> -p <parent> -m "<message>"
git update-ref refs/heads/<branch> <new-commit>
```

Rules:

1. `.gitattributes` uses `-text` for frozen artifacts to preserve CRLF.
2. Verify byte count and SHA-256 after any commit.
3. Do not commit PDFs over 100 MB.
4. Do not commit from a pod.
5. Do not push until the canonical line is chosen.
6. Report local and remote divergence, do not hide it.

Git identity: Akshat Kumar Sinha / shivuakshat@gmail.com.

## 14. Model routing and cost

Observed free routes:

DeepAI free:

- `deepai/deepseek-v4.1-flash`: orchestration, authoring, pilot gate.
- `deepai/qwen-3.8-flash`: audit, design, visual planning.
- Other free DeepAI models are listed in the live catalog.

Cline free:

- `cohere/north-mini-code:free` was tested on 2026-11-18 and failed with `Insufficient balance. Your Cline Credits balance is $0.00`.
- `recursive/flint-v1.0:free` completed without an assistant result and wrote no files.
- The `:free` suffix did not prevent a zero-balance rejection on this account.
- Cline is not a usable free extra lane today. Do not retry without a new balance check.
- Many other Cline models are not free. Do not select them.

Antigravity:

- Decision review only, if the owner authorises.
- Do not use it for bulk generation.

Hard cost rules:

1. No paid fallback.
2. No automatic spillover.
3. Stop on zero allowance or unknown charge.
4. Record the model and route in the task record.
5. A catalog entry is not a quota test.

Registers:

- `work/factory/FREE-MODEL-ADMISSION-MATRIX.md`
- `work/factory/OPENROUTER-FREE-MODEL-REGISTER.md`
- `work/factory/OPENCODE-FREE-MODEL-REGISTER.md`

Gemini image quota was observed at 0/0. Do not retry. There is no approved free image generator. Omni is a multimodal input model, not an image generator.

## 15. Important files

Architecture:

- `architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md`
- `prompts/deepai/` copy

Rules:

- `AGENTS.md`
- `_temp/FINAL-DEEPAI-MASTER-PROMPT.md`
- `_temp/OPERATIONAL-FRAMEWORK.md`

Frozen pilot:

- `work/topics/history-1858/charter.yaml`
- `work/topics/history-1858/content/draft-r4.html`
- `work/topics/history-1858/content/draft-r4-claims.yaml`
- `work/topics/history-1858/evidence/`
- `work/topics/history-1858/reviews/`
- `work/topics/history-1858/visuals/`

Decisions:

- `decisions/DR-1858-001-AUTHORITY-AND-DEVIATIONS.md`
- `decisions/DR-1858-002-PROGRESSION-R4.md`

Factory records:

- `work/factory/FROZEN-ARTIFACT-REGISTER.md`
- `work/factory/BRANCH-INVENTORY-2026-11-18.md`
- `work/factory/BLUEPRINT-RECONCILED-FIRST-THREE-2026-11-18.md`
- `work/factory/KNOWLEDGE-BASE-AUDIT-2026-11-18.md`
- `work/factory/MASTER-FACTORY-STATUS-2026-11-18.md`
- `work/factory/VISUAL-AND-TEACHING-POD-PLAN-2026-11-18.md`
- `work/factory/WAVE3-COVERAGE-AUDITOR-BRIEF.md`
- `work/factory/PILOT-GATE-REVIEW-2026-11-18.md`
- `work/factory/RESEARCHER-2-HANDOFF-2026-11-18.md`
- `work/factory/SUBAGENT-DEPLOYMENT-PLAN-2026-11-18.md`
- `work/factory/PRODUCTION-QUEUE.md`
- `work/factory/COLD-START-CHECK.md`

Tools:

- `tools/validate_static_topic.py`
- `tools/nodash.py`

Webapp:

- `webapp/package.json`
- `webapp/src/app/globals.css`

## 16. Decisions already made

1. Print-twin policy: twins are screen-reader-only in default print; a text-only print edition opts in through `body.print-text-twin`.
2. Seven-rule front door compresses the twelve-rule contract; crosswalk in Appendix A.1.
3. Evidence promotion only after Auditor 1 opens pages.
4. Sparse checkout and blob filter avoid the 3.1 GB resource load.
5. Plumbing commits bypass the partial-clone lazy fetch.
6. Non-destructive branch reconciliation: read with `git show`; never reset or switch.
7. Atomic versioned task packets.
8. Live free roster: DeepSeek v4.1 Flash for orchestration and authoring; Qwen 3.8 Flash for review and design. Independence is family-level only.
9. Matrix deviation is recorded, not treated as compliance.
10. Boundary vocabulary: "the committed packet does not assert"; never deny source content.
11. Highest honest state is `TEACHING_AND_TECHNICAL_CLOSED`.
12. `.gitattributes -text` preserves reviewed CRLF hashes.
13. No Section 41 label or rule in learner copy.
14. O3 assessed on paraphrase only; O5 on rejecting the 1858 title origin.
15. The frozen artifact is the hash pair, now carried at `6f9aeda`.
16. SVG remains the production visual path. Generated historical imagery is prohibited as evidence.
17. Omni is not an image generator.
18. Recraft V4.1 Flash V2 is the only observed free image candidate and is unapproved, expiring, with an unconfirmed exact ID.
19. Article 136 cannot be promoted without an official source.
20. History has no authorised chapter list.
21. Cline free coding was tested on 2026-11-18 and is not usable: zero balance on the first route and no result on the second. It is not a free extra lane today.
22. The two-active-subagent limit is enforced by the DeepAI orchestration layer. On 2026-11-18 a third DeepAI child call returned: "Two DeepAI subagents or launched threads are already active." This is a provider limit, not an internal preference. Run two active DeepAI tasks and queue the rest. A child cannot bypass it by spawning more DeepAI children. Cline free and Antigravity may be used only within the owner route policy.

## 17. Open owner decisions

1. Canonical r4 line: local `305fb84` and `0ffc7bf3`, or arena `6f9aeda`.
2. Which Polity chapter count is authorised: 29, 39, or 42.
3. Whether the 28-module History list is authorised.
4. Whether to comply with the seven-row 1858 visual matrix or amend the charter.
5. Rights for Grover, Spectrum, Dube, NCERT, and the z-library-named Polity PDFs.
6. Official Article 136 acquisition route.
7. Canonical Polity Display 01 file family.
8. History and Polity boundary for the 1858 settlement.
9. Four-pillar template versus adaptive teaching.
10. Contaminated `INV-POL` audit text correction.
11. Whether to authorise a new r5 revision for the 1858 visual.

## 18. Blockers

1. Primary Act 1858 and Proclamation absent. A1 and release blocked.
2. Section 41 and Council composition unresolved.
3. Rights unresolved.
4. Seven-row visual gate unmet.
5. No human learner probe. A2 NOT_RUN.
6. No screen-reader run. A4 PARTIAL.
7. History catalog unauthorised.
8. Polity count conflict.
9. Polity Display 01 duplicate surfaces.
10. Polity knowledge base synthetic.
11. Article 136 source absent.
12. No direct Researcher 2 agent or thread discovered.
13. `codex` provider uninstalled.
14. Gemini image quota 0/0.

## 19. Immediate next tasks

Independent of owner decisions:

1. Collect the running pilot gate and visual planner outputs.
2. Dispatch the SVG coverage auditor when a slot is free.
3. Write the Polity Display 01 duplicate identity memo with hashes and diffs.
4. Extract every CAD quotation from Polity chapters 2 and 3 into a `PENDING_CAD` register.
5. Register the 1857 source PDF and open the Grover, Spectrum, and NCERT pages for a bounded H17 pack.
6. Build an H16 page selection pass from hashed sources.
7. Fix `GAP-ENG-01`: the validator must reject a calculated page. Then fix `GAP-ENG-02`: a structural pass must not treat r1 to r4 as equivalent.
8. Prepare the screen-reader and print protocol for a human operator.
9. Create the source identity layer for the Polity rebuild.
10. Draft the sub-architect task packets.

Requires owner:

1. Choose the canonical r4 line.
2. Ratify the History catalog.
3. Authorise the 1858 Act and Proclamation acquisition.
4. Decide rights.
5. Approve the Article 136 route.
6. Choose the Polity file family and count.

## 20. Handoff protocol for a sub-architect

When you receive a sub-architect task:

1. Read this file fully.
2. Read `AGENTS.md`.
3. Read your specific charter and input files.
4. Restate your scope, exclusions, and deliverables.
5. Identify any source or decision blocker before designing.
6. Write a bounded design or task packet.
7. Define the specialist roles you need and what each may touch.
8. Define acceptance tests and evidence for each role.
9. Do not edit frozen artifacts.
10. Do not commit or push.
11. Do not claim a gate is passed.
12. Return the paths, decisions, blockers, and next tasks.

A sub-architect may delegate to leads only within its scope. A lead may delegate to specialists only within its workstream. No agent may expand the mission or permissions on its own.

## 21. Verification commands

Hash check:

```bash
python - <<'PY'
from pathlib import Path
import hashlib
for p in [
    Path('work/topics/history-1858/content/draft-r4.html'),
    Path('work/topics/history-1858/content/draft-r4-claims.yaml'),
]:
    b = p.read_bytes()
    print(p, len(b), hashlib.sha256(b).hexdigest(), b.count(b'\r\n'))
PY
```

Dash check:

```bash
python - <<'PY'
from pathlib import Path
for p in Path('work').rglob('*.md'):
    t = p.read_text(encoding='utf-8')
    if '\u2014' in t or '\u2013' in t:
        print('DASH', p)
PY
```

Build baseline:

```bash
cd webapp && npm run build
```

The baseline Next 14.2.0 build succeeded. Re-run only when the webapp changes.

## 22. What must never happen

1. A generated image used as historical evidence.
2. A page number guessed from a chapter number.
3. A claim promoted because it sounds right.
4. A review accepted on a stale hash.
5. A producer accepting its own work.
6. A pod committing or pushing.
7. A branch reset that erases local work.
8. A learner-facing coaching handle.
9. A visual that implies Section 41.
10. A seven-row requirement silently redefined to five rows.
11. A failed or unrun test called PASS.
12. A paid model used as fallback.
13. A subagent report invented or paraphrased as if observed.
14. A chapter labelled RELEASED before A1 to A5 pass.

## 23. Glossary

- A1 to A5: source, teaching, visual, technical, release gates.
- CAD: Constituent Assembly Debates.
- CFR: conflict and resolution record.
- CRLF: carriage return line feed.
- DR: decision record.
- G: gap.
- INV: inventory record.
- KB: knowledge base.
- M: misconception.
- O: outcome.
- r4: revision four of the 1858 draft.
- T: transfer probe.
- TKP: Topic Knowledge Pack.
- Twin: adjacent screen-reader text equivalent of a visual.

## 24. Current status statement

The factory has a real frozen pilot lesson with review history, a reconciled branch map, a proposed first-three-chapter blueprint, a quarantine verdict on the Polity knowledge base, and a visual and teaching pod design.

The factory does not have an approved book plan, an approved chapter, a release candidate, or a reusable Polity knowledge base. The 1858 pilot remains held on source, rights, visual, learner, and accessibility gates.
