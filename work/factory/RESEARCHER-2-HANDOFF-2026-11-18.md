# Researcher 2 Handoff

Date: 2026-11-18 (IST)
Status: PREPARED, NOT DISPATCHED
Reason: no active Researcher 2 agent or thread was discovered in this environment.

## Addressee

Researcher 2, evidence-pack and knowledge-base review.

## What is being handed over

1. Branch and artifact reconciliation for the researcher, implementor, and auditor branches.
2. A reconciled first-three-chapter blueprint for Modern History and Polity, once the design pod returns it.
3. Source and claim gaps that block chapter production.
4. The frozen 1858 r4 artifact for reference, not for reopening.

## Frozen 1858 reference

Current frozen commit:

`6f9aedad1808b218cd609968e646167db520bd7d`

| File | Bytes | SHA-256 |
|---|---:|---|
| `work/topics/history-1858/content/draft-r4.html` | 53,257 | `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b` |
| `work/topics/history-1858/content/draft-r4-claims.yaml` | 25,399 | `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b` |

Do not treat `524885b` as the frozen artifact. It carries LF-normalized copies.

## Questions for Researcher 2

### Branch and artifact reconciliation

1. Which branch artifacts are genuinely evidence-grade for Modern History and Polity, and which are snapshots, duplicate plans, or superseded drafts?
2. Which review records are bound to a specific SHA and still valid, and which are stale?
3. Where do the 28-chapter History architecture, the 29-chapter Polity plan, and the 39-chapter Polity blueprint suite conflict?
4. Is any branch a credible source for the first three Modern History chapters or the first three Polity chapters?

### Source and claim knowledge base

5. Is `subjects/polity/00-source-vault/knowledge_vectors.sqlite` usable as a locator aid? The sampled rows repeat generic facts and a single page locator, so it is currently treated as NOT EVIDENCE-GRADE.
6. Which source identities, editions, rights states, hashes, and actual page locators must be added before the vector store can be used?
7. What coverage gaps remain for the first three chapters of each subject?

### Article 136

8. Is there a provenance-bearing official Constitution page or official law report that can replace the current `PENDING_SOURCE` state?
9. The file `polity/resource/OFFICIAL-BARE-TEXT-ARTICLE-136.md` is marked VERIFIED but provides no official URL, page image, or source hash. Can it be promoted, or must it stay pending?

### 1858 release gates

10. What primary Act and Proclamation reproductions are available with provenance?
11. Can the Council composition and tenure conflict be resolved without guessing?
12. What rights decision is needed before any quotation or raw export?

## Requested response format

- exact commit or file reference for every finding
- observed fact separated from inference
- explicit NOT RUN items
- actionable repair or acquisition step
- no approval claim without the review record

## Dispatch record

No message was sent to Researcher 2. No reply is claimed. This file is a handoff artifact for the owner or a later channel.
