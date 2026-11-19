# Sub-Architect Charter: Content and Research

Status: `DESIGN_CONTRACT_NOT_ACCEPTED`
Owner of this file: Sub-Architect for Content and Research
Date: 2026-11-18 (IST)
Workspace: `F:\Code by Akshat\mppsc deepai`
Basis: working tree at local HEAD `0ffc7bf3f2a118628b56f22e9a2dc50c2347442d`
Model route used to produce this charter: `deepai/deepseek-v4.1-flash` (inherited free route)

This charter is a design contract. It is not an approval. Nothing in this directory authorises a chapter, a release, a commit, a push, or a branch change.

## 1. Mission of this workstream

Produce the research and content substrate that a chapter needs before prose is written:

1. A source inventory that records what exists locally, what is hashed, what is registered, and what is merely present.
2. Topic research that tests claim candidates against opened pages instead of asserting them.
3. A claim ledger and a gap ledger for each topic, in which every row has a status.
4. A chapter design packet that fixes the learner question, the scope, the exclusions, the claim IDs, and the gate state.
5. An authoring handoff that a writer can execute without inventing evidence.

This workstream ends at the handoff. It does not write chapter prose, does not build visuals, does not run teaching probes, and does not approve anything.

## 2. In scope

1. Source inventory for History and Polity: path, byte size, SHA-256, page count, text-layer class, edition evidence, rights state, registration state.
2. Page discovery and page opening records, with the physical PDF page index and the observed printed label recorded as a pair.
3. Claim candidates, claim tests, and claim dispositions, one row per bounded statement.
4. Gap ledgers that preserve what is missing instead of filling it.
5. Chapter design packets in the `speckit/<subject>/<chapter-slug>/` shape named in the master handoff.
6. Authoring handoff notes: what the writer may say, what the writer may not say, and which claim IDs carry each permitted statement.
7. Bounded plans for H16, H17, the 1858 primary source acquisition, and the Polity Display 01 duplicate identity question.

## 3. Out of scope and excluded explicitly

1. Chapter prose, learner copy, HTML authoring, CSS, print proofs, PDF generation.
2. SVG design, SVG build, visual coverage, accessibility testing.
3. Teaching probe administration, learner trials, misconception measurement.
4. Git operations of any kind, including commit, push, merge, rebase, stash, branch creation, branch switch, branch reset, tag, and remote configuration.
5. Release approval, rights clearance as a decision, and owner sign-off.
6. Editing the frozen r4 pair:
   - `work/topics/history-1858/content/draft-r4.html`
   - `work/topics/history-1858/content/draft-r4-claims.yaml`
7. Editing any file under `work/topics/history-1858/`, `decisions/`, or any frozen register.
8. Any paid model route, automatic spillover, or unknown-charge call.
9. Any statement that a gate has passed, that a chapter is approved, or that a source is authenticated.
10. Bulk catalogue work. Whole-library cataloguing is forbidden by the knowledge base audit; work proceeds by bounded topic pack only.

## 4. Decision rights

### 4.1 This workstream may decide without asking

1. The internal structure of its own ledgers and packets.
2. Which claim candidates to test first inside an already authorised topic.
3. Which page windows are worth opening, provided the window is recorded as `PROPOSED_WINDOW` and no citation is produced from it.
4. The status vocabulary applied to its own rows, using only the statuses defined in section 5.
5. Whether a bounded deliverable is complete enough to hand over.

### 4.2 This workstream may not decide

1. Whether a source is authenticated, licensed, or free to quote.
2. Whether a claim is `SOURCE_VERIFIED`. Only an independent reviewer at the same evidence revision may promote a row.
3. Whether the History chapter list is authorised. `INV-HIS-VOL` says it is not.
4. Whether the Polity chapter count is 29, 39, or 42.
5. Which Polity Display 01 file family is canonical. This workstream may recommend `PROPOSED` only.
6. Whether the seven-row 1858 visual contract is amended.
7. Whether the History and Polity boundary for the 1858 settlement moves.
8. Whether any artifact is released.

### 4.3 Who decides

| Decision class | Decider | Record |
|---|---|---|
| Catalog authorisation | Owner | `04-DECISIONS-NEEDED.md` |
| Rights and quotation policy | Owner with release reviewer | `04-DECISIONS-NEEDED.md` |
| Primary source acquisition route | Owner or Chief | `07-H1858-PRIMARY-SOURCE-ACQUISITION-DOSSIER.md` |
| Claim promotion | Independent source reviewer, not the researcher | claim ledger row |
| Canonical file family | Owner | `06-POLITY-DISPLAY-01-IDENTITY-MEMO.md` |
| Gate state | Gate owner, not the producer | gate table |

## 5. Evidence standard

### 5.1 Every claim row carries all of these, or it is not a claim row

1. Claim ID.
2. Bounded statement.
3. Source ID.
4. Repository path.
5. File SHA-256.
6. Physical PDF page index.
7. Observed printed page label.
8. Extraction method, from the allowed list in section 5.3.
9. Authority tier.
10. Rights state.
11. Claim status.
12. Review reference, or `NONE`.

### 5.2 Status vocabulary

Only these tokens are permitted in this directory:

| Token | Meaning |
|---|---|
| `PROPOSED` | A design or title that has no authorisation |
| `PROPOSED_WINDOW` | A page range suggested for opening, not yet opened for a claim |
| `ELIGIBLE_HASHED` | Registered in `source-register.yaml` with a matching local hash |
| `NOT_REGISTERED` | Present locally but absent from any source register |
| `CLAIM_CANDIDATE_UNTESTED` | A statement worth testing, not yet tested |
| `TEXT_LAYER_RUNNING_HEAD` | A printed label read from extracted running head text, not yet seen visually |
| `UNCONFIRMED_VISUAL` | The page has not been seen by a human or a visual check |
| `OPENED_VISUAL` | A human recorded the page image and its printed label |
| `SOURCE_VERIFIED` | Independently reviewed at the exact evidence revision |
| `PENDING_SOURCE` | Sourced nothing yet |
| `NO_CLAIM` | Quarantined: no knowledge base row may be cited |
| `NOT_RUN` | A check that was not administered |
| `BLOCKED` | Cannot proceed without an owner decision, a source, or rights |
| `HOLD` | Work may continue below the gate, but the gate does not close |

### 5.3 Allowed extraction methods

1. `OPENED_VISUAL`: a person opened the page image and recorded the printed label.
2. `TEXT_LAYER_RUNNING_HEAD`: printed label read from the extracted running head of that physical page. Not a citation until visually confirmed.
3. `TEXT_LAYER_BODY`: body text extracted from a readable text layer.
4. `NOT_RUN`.

A page citation in learner copy requires method `OPENED_VISUAL`. Method 2 and 3 may appear in research ledgers only, and only with `UNCONFIRMED_VISUAL` attached.

### 5.4 Prohibitions that bind every row

1. No page number may be computed from a chapter number, a multiplier, an edition offset, or a neighbouring page. The observation is the label printed on the page, or the row does not exist.
2. A hash proves local byte identity only. It does not prove publisher authenticity, edition correctness, rights, or factual truth.
3. Two textbooks agreeing is not independent verification.
4. A knowledge base row from `subjects/polity/00-source-vault/knowledge_vectors.sqlite` is `NO_CLAIM`. No page number, case holding, amendment number, or date from that store may enter a ledger or learner copy.
5. A general advisory description cannot prove a statutory exception in either direction.
6. A reported promise is not evidence of implementation.
7. An inference stays labelled an inference. It is never promoted by repetition.
8. If a source was not opened, say `NOT_RUN`. Never claim to have opened it.

## 6. Independence rules

1. A researcher may not review its own claim row.
2. A reviewer may not rewrite the artifact it reviews.
3. A memo that recommends a canonical file must be produced or checked by a second measurement, not by the same pass that recommends it.
4. A sub-architect designs and sequences. It does not accept its own design.
5. Every pod writes a decision record, a task packet, or a report. Invisible work does not exist.

## 7. What this directory is not

1. It is not a source of truth about sources. `work/topics/history-1858/evidence/source-register.yaml` and the frozen artifact register are.
2. It is not a chapter plan. It is input to a chapter plan that the owner must authorise.
3. It is not a status board for the factory. `work/factory/MASTER-FACTORY-STATUS-2026-11-18.md` is.
4. It is not evidence of anything it did not observe in this workspace.
