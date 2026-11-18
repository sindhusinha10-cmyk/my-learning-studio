# H16 Task Breakdown

**Prepared by:** H16-CA-01, Chapter Architect
**For:** CTO, as the scheduling document for the H16 chapter
**Companions:** `work/topics/history-modern/h16/CHAPTER-PLAN.md` (design authority for scope and station questions), `history/speckit/SPEC-HIS-H16-advent-europeans.md` (approved topic scope), `work/topics/history-modern/TEACHING-STANDARD-02.md` (teaching authority)
**Recorded:** 2026-11-18
**Zero dash status:** 0 em dashes, 0 en dashes in this file.

---

## 1. How this breakdown is built

Three constraints shape every assignment below.

1. **One writer per artifact, no exceptions.** Every task owns exactly one output path. No path appears twice in this document except the production HTML, which has exactly one permitted writer.
2. **Authors do not write HTML.** Station authors produce station manuscripts in markdown under `work/topics/history-modern/h16/stations/`. A single integrator composes those manuscripts into the one production file. This is what makes six authoring tasks parallel-safe, and it is also what makes the evidence markers checkable before integration rather than after.
3. **No producer accepts its own work.** Every authoring task is reviewed by a worker that did not write it. The CTO registry records the independent review route as a different model family from the authoring route. That is family-level independence and it is nominal, not proven. This document does not upgrade it.

**Evidence rule binding all authoring tasks.** No date, name, treaty clause or figure may be asserted in a manuscript unless the manuscript cites the row of a `FACT-VALIDATION-*` record that covers it, or marks the claim `UNVERIFIED` and says what would verify it. A claim inherited from the specification is not validated by the specification.

---

## 2. Wave 1: authoring and design support

Eleven tasks. Order matters only where stated.

### T1. H16-SA-VER-01, source verification archivist

- **Single question:** Which of the specification's claims for H16-S2 to H16-S6 can be located in a repository source, on which PDF page, and which cannot?
- **Role:** verification archivist, not an author. Writes no prose for the chapter.
- **Bounded inputs:**
  - `history/speckit/SPEC-HIS-H16-advent-europeans.md` (claim inventory, stations 2 to 6)
  - `work/topics/history-modern/FACT-VALIDATION-H16-S1.md` (mandatory output format to copy)
  - `history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf`, bounded page ranges only. Start from the pages already named in the S1 record (54 to 59, 61 to 74, 84, 87 to 89) and extend only as far as each claim requires. Record the range opened.
  - `history/resource/modern/NCERT_Class_12_History_Part3_Modern.pdf`, bounded page ranges only.
  - `history/resource/modern/6.ModernHistory-EuropeanExpansionbefore1857supM (1).pdf`, bounded ranges, only if the two canonical sources fail a claim.
- **Owned output:** `work/topics/history-modern/FACT-VALIDATION-H16-S2-S6.md`
- **Independent reviewer:** H16-RV-SRC-01
- **Parallel-safe:** yes, disjoint path. But it is the **content gate** for T4 to T9: an author may draft structure while it runs, and must leave a `[VERIFY: claim]` marker until the row lands.

### T2. H16-SA-COV-01, coverage and cognitive-gap sub-architect

- **Single question:** What essential material is missing or misleading for these learners, and what in the repository actually supports each gap?
- **Role:** coverage analyst.
- **Bounded inputs:** `history/speckit/SPEC-HIS-H16-advent-europeans.md`, `history/book/src/16-advent-europeans-expansion-v2.html`, `work/topics/history-modern/FACT-VALIDATION-H16-S1.md`, `work/topics/history-modern/TEACHING-STANDARD-02.md`, `work/topics/history-modern/h16/CHAPTER-PLAN.md`, and a directory listing of `history/resource/modern/`.
- **Owned output:** `work/topics/history-modern/h16/COVERAGE-GAPS.md`
- **Independent reviewer:** H16-RV-TEACH-01
- **Parallel-safe:** yes.
- **Status:** already dispatched under the same ID in the CTO registry. Peer notification received while this breakdown was being written. Do not dispatch a second instance.

### T3. H16-SA-VIS-01, representation sub-architect

- **Single question:** For which relationships in this chapter is a visual the efficient representation, and what exactly must each visual assert?
- **Role:** visual architect. Decides form from the relationship, per the standard's "no visual quotas" rule. Reads T2's output if it has landed, and is not blocked by it.
- **Bounded inputs:** `work/topics/history-modern/h16/CHAPTER-PLAN.md` sections 2, 5 and 6.2; `history/speckit/SPEC-HIS-H16-advent-europeans.md` section 3; the two existing SVG blocks in `history/book/src/16-advent-europeans-expansion-v2.html` as the house pattern; `work/topics/history-modern/TEACHING-STANDARD-02.md` section 7.
- **Owned output:** `work/topics/history-modern/h16/VISUAL-PLAN.md`
- **Independent reviewer:** H16-RV-TECH-01
- **Parallel-safe:** yes.
- **Status:** already dispatched under the same ID in the CTO registry.

### T4. H16-AU-S1-01, station S1 repair author

- **Single question:** Does S1 state the conditions that made the permit system work, define each term at first use, and stop asserting every claim the source reviewer marked unsupported, contradicted or overstated?
- **Role:** author, repair. Rewrites, does not patch in place. The current file is 2,920 words for one of six stations, so the task includes a decision to compress the 1600 to 1740 milestone block and record which milestones survive, per unresolved question U4 in the plan.
- **Bounded inputs:**
  - `work/topics/history-modern/h16/CHAPTER-PLAN.md` sections 2.1, 3 and 5
  - `history/book/src/16-advent-europeans-expansion-v2.html` (current text, read only)
  - `work/topics/history-modern/audits/R1-SOURCE-FIDELITY-REVIEW.md` (all 90 rows; each must be closed, kept with a fence, or escalated)
  - `work/topics/history-modern/audits/R2-LEARNER-TRANSFER-REVIEW.md` (the fifteen undefined terms)
  - `work/topics/history-modern/FACT-VALIDATION-H16-S1.md`
  - `work/topics/history-modern/h16/COVERAGE-GAPS.md` if it has landed
- **Owned output:** `work/topics/history-modern/h16/stations/H16-S1.md`
- **Independent reviewer:** H16-RV-MSV-01 (manuscript gate), then H16-RV-SRC-01 on the integrated HTML
- **Parallel-safe:** yes.
- **Source gap flag:** a subset of R1's open rows cannot be closed from Spectrum or NCERT as far as the repository records show. The return multiple, Chaul 1508 and Diu 1509, Kappad, Fort Geldria, Fort Gustavus, Fort Louis, Serampore 1676, Swally, and the escort product each need either a second source that is not in `history/resource/modern/` or removal from the chapter. This task may remove them. It may not invent a witness.

### T5. H16-AU-S2-01, station S2 author

- **Single question:** Why does the Carnatic contest leave the French without political power even though their troops won the early battles?
- **Role:** author, new content (first draft).
- **Bounded inputs:** `work/topics/history-modern/h16/CHAPTER-PLAN.md` sections 2.2 and 5 (links C2 and C3); `history/speckit/SPEC-HIS-H16-advent-europeans.md` station 2; `work/topics/history-modern/FACT-VALIDATION-H16-S2-S6.md` once T1 lands; `history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf` bounded pages only, as cited by T1.
- **Owned output:** `work/topics/history-modern/h16/stations/H16-S2.md`
- **Independent reviewer:** H16-RV-MSV-01, then H16-RV-SRC-01
- **Parallel-safe:** yes, and specifically safe against T6 to T9 because links are specified in the plan rather than negotiated between authors.

### T6. H16-AU-S3-01, station S3 author

- **Single question:** Why is 1765, and not 1757, the date the Company became a revenue power?
- **Role:** author, new content. This is the hinge station and the highest-risk task in the chapter.
- **Bounded inputs:** `work/topics/history-modern/h16/CHAPTER-PLAN.md` sections 2.3 and 5 (links C1, C2, C5, C10); specification station 3; `work/topics/history-modern/FACT-VALIDATION-H16-S2-S6.md` once T1 lands; bounded source pages as cited by T1.
- **Owned output:** `work/topics/history-modern/h16/stations/H16-S3.md`
- **Independent reviewer:** H16-RV-MSV-01, then H16-RV-SRC-01
- **Parallel-safe:** yes.
- **Scope boundary:** the task must not import H17 machinery (Regulating Act, 1772 abolition, Permanent Settlement) beyond one closing clause, and must not evaluate the drain thesis, which is H18. Also must not assert dastak abuse as fact: R1 row 83 records no supporting page, and this is the one claim most likely to be copied forward from the S1 draft.

### T7. H16-AU-S4-01, station S4 author

- **Single question:** How did the Company defeat two powers that had matched it in artillery, cavalry and military reform?
- **Role:** author, new content.
- **Bounded inputs:** `work/topics/history-modern/h16/CHAPTER-PLAN.md` sections 2.4 and 5 (links C3, C4, C5, C6, C7, C8); specification station 4; `work/topics/history-modern/FACT-VALIDATION-H16-S2-S6.md` once T1 lands; bounded source pages as cited by T1.
- **Owned output:** `work/topics/history-modern/h16/stations/H16-S4.md`
- **Independent reviewer:** H16-RV-MSV-01, then H16-RV-SRC-01
- **Parallel-safe:** yes.
- **Source gap flag:** two causal links in this station are structural claims that no record in the repository supports. C3, that French military skill remained available to Mysore after 1763, and C4, that Bengal revenue paid for the Deccan wars, both need a locator. If T1 cannot supply one, the task must write them as marked inference in the same way the current S1 does for its condition four, not as established fact.

### T8. H16-AU-S5-01, station S5 author

- **Single question:** What changed between the Treaty of Lahore in 1846 and annexation in March 1849?
- **Role:** author, new content.
- **Bounded inputs:** `work/topics/history-modern/h16/CHAPTER-PLAN.md` sections 2.5 and 5 (links C8, C9); specification station 5; `work/topics/history-modern/FACT-VALIDATION-H16-S2-S6.md` once T1 lands; bounded source pages as cited by T1.
- **Owned output:** `work/topics/history-modern/h16/stations/H16-S5.md`
- **Independent reviewer:** H16-RV-MSV-01, then H16-RV-SRC-01
- **Parallel-safe:** yes.
- **Source gap flag:** the Sikh wars may have no canonical witness in the repository. `history/resource/modern/6.ModernHistory-EuropeanExpansionbefore1857supM (1).pdf` is a plausible candidate and has not been opened by anyone in this task chain. If T1 fails to locate the battles of Mudki, Ferozeshah, Aliwal, Sobraon, Chillianwala and Gujarat, this station cannot be written to the standard and the CTO must obtain a source before authoring starts.

### T9. H16-AU-S6-01, Madhya Pradesh, PYQ and model-answer specialist

- **Single question:** Which H16 events occurred in Madhya Pradesh, and what does a scoring answer actually do with them?
- **Role:** author, new content, with local-history and answer-writing responsibility.
- **Bounded inputs:** `work/topics/history-modern/h16/CHAPTER-PLAN.md` sections 2.6 and 5 (links C6, C7); specification station 6; `work/topics/history-modern/h16/stations/H16-S3.md` and `H16-S4.md` once they land, for the facts the model answers must reuse; `work/topics/history-modern/FACT-VALIDATION-H16-S2-S6.md` once T1 lands.
- **Owned output:** `work/topics/history-modern/h16/stations/H16-S6.md`
- **Independent reviewer:** H16-RV-MSV-01, then H16-RV-CONT-01 on the integrated HTML
- **Parallel-safe:** yes as a file, but its model answers depend on S3 and S4 prose being settled. It may draft in parallel and must reconcile at the manuscript gate.
- **Source gap flag, blocking:** there is no Madhya Pradesh local-history source anywhere in `history/resource/modern/`. `ls history/resource/modern/` returns nineteen titles, none MP-specific. The four flashpoints this station exists to teach, Mahidpur 1817, Mandasor 1818, Gwalior 1817 and Asirgarh 1819, are asserted by the specification alone. **This task cannot be completed honestly without a source that is not in the repository.** The CTO must supply one or accept a scope reduction.

### T10. H16-AU-QR-01, quick revision companion author

- **Single question:** Can the whole chapter be compressed into one recall surface without adding a single fact?
- **Role:** author, compression only. Adds no content.
- **Bounded inputs:** `work/topics/history-modern/h16/stations/H16-S1.md` through `H16-S6.md`, all six, in final manuscript state; `work/topics/history-modern/h16/CHAPTER-PLAN.md` section 6.3; `work/topics/polity-art136/content/quick-revision.md` as the format precedent, not as a content source.
- **Owned output:** `work/topics/history-modern/h16/stations/H16-QR.md`
- **Independent reviewer:** H16-RV-CONT-01
- **Parallel-safe:** **no, must be serial.** It cannot start until T4 to T9 are complete, because its first rule is that it introduces no fact. Running it earlier guarantees invented content.

### T11. H16-IN-01, integrator, the only permitted writer of the production file

- **Single question:** Does the integrated file reproduce every station manuscript without adding, dropping or altering a claim, and does it expose the six station anchors and the companion link?
- **Role:** integrator. Specifically the implementor named in the specification as **Implementor 3 (Arena History Swarm)**. The CTO must bind exactly one worker to this task ID.
- **Bounded inputs:** `work/topics/history-modern/h16/stations/H16-S1.md` through `H16-QR.md`; `work/topics/history-modern/h16/VISUAL-PLAN.md`; the existing file `history/book/src/16-advent-europeans-expansion-v2.html` for its CSS block and its figure, twin and walkthrough pattern, which are already to house style; `history/speckit/SPEC-HIS-H16-advent-europeans.md` section 4 for the anchors.
- **Owned output:** `history/book/src/16-advent-europeans-expansion-v2.html`
- **Independent reviewer:** H16-RV-TECH-01, H16-RV-SRC-01, H16-RV-TEACH-01, H16-RV-CONT-01, all four, on the integrated revision
- **Parallel-safe:** **no. This task runs alone and last in wave 1.**

> **Integrator monopoly, stated for the record.** H16-IN-01 is the only task in this breakdown permitted to write `history/book/src/16-advent-europeans-expansion-v2.html`. No other task, reviewer, architect or the CTO may write, patch or revert that file. A reviewer that finds an error reports it; it does not fix it. If the integrator task fails, the file is left at its last revision and the CTO re-binds the task ID rather than letting a second worker edit in place.

### Wave 1 close: the manuscript gate

**T12. H16-RV-MSV-01, manuscript source check**

- **Single question:** Does every consequential claim in the six station manuscripts have a validation row or an explicit UNVERIFIED marker, before anyone spends a serial integration pass on them?
- **Role:** independent source reviewer for manuscripts.
- **Bounded inputs:** `work/topics/history-modern/h16/stations/*.md` (all six), `work/topics/history-modern/FACT-VALIDATION-H16-S1.md`, `work/topics/history-modern/FACT-VALIDATION-H16-S2-S6.md`, `work/topics/history-modern/audits/R1-SOURCE-FIDELITY-REVIEW.md` as the standard of rigour to apply.
- **Owned output:** `work/topics/history-modern/audits/H16-MANUSCRIPT-SOURCE-GATE.md`
- **Independent reviewer:** none. It is a review.
- **Parallel-safe:** yes against other reviews, but it must run **before** T11 and T11 is blocked until it reports.
- **Why it sits inside wave 1 and not in wave 2:** integration is the only serial step in the wave, and it is expensive. Gating manuscripts before it is cheaper than reviewing the HTML four times over a defect present in six manuscripts. This is the one review that runs early, and its verdict is a gate, not a pass.

---

## 3. Wave 2: independent review of the integrated chapter

All four run against the same integrated HTML revision, read only, with disjoint output paths, so all four are parallel-safe with each other. None may be staffed by a worker who wrote any part of the chapter, including the manuscripts.

| Task | Role | Single question | Owned output | Reviewing |
| --- | --- | --- | --- | --- |
| H16-RV-SRC-01 | independent source fidelity reviewer | Is every consequential claim in the integrated chapter located in a named source at a named page, and is every unresolvable claim marked as unresolved? | `work/topics/history-modern/audits/H16-RV-SRC-CHAPTER.md` | T11 output |
| H16-RV-TEACH-01 | independent teaching and transfer reviewer | Reading it once with no source open, can a first-time candidate answer an unseen question that the chapter's material supports? | `work/topics/history-modern/audits/H16-RV-TEACH-CHAPTER.md` | T11 output, plus T2's gap record |
| H16-RV-TECH-01 | independent technical reviewer | Are the six station anchors present, the file static, the SVGs well formed, the twins present and truthful, and is there any figure asserting what its own station denies? | `work/topics/history-modern/audits/H16-RV-TECH-CHAPTER.md` | T11 output |
| H16-RV-CONT-01 | independent continuity and companion reviewer | Does every cross-station link in the plan survive into the chapter, and does the companion contain a fact that no station states? | `work/topics/history-modern/audits/H16-RV-CONTINUITY.md` | T11 output |

**Deliberately not assigned to any tool.** Station anchors are checked by H16-RV-TECH-01 by name, because no script in `tools/` tests them. `tools/verify_topic_acceptance.py` tests static scope on its AC-2, not anchors, and it passes the current single-station file that has zero anchors. A green tool run is recorded as necessary and is never recorded as a pass.

---

## 4. Dispatch summary for the CTO

| Order | Task | Owns | Runs | Blocked by |
| --- | --- | --- | --- | --- |
| 1 | H16-SA-VER-01 | `FACT-VALIDATION-H16-S2-S6.md` | parallel | nothing. Content gate for 5 to 9 |
| 1 | H16-SA-COV-01 | `h16/COVERAGE-GAPS.md` | parallel | already dispatched |
| 1 | H16-SA-VIS-01 | `h16/VISUAL-PLAN.md` | parallel | already dispatched |
| 1 | H16-AU-S1-01 | `h16/stations/H16-S1.md` | parallel | T1 rows for its open claims |
| 1 | H16-AU-S2-01 | `h16/stations/H16-S2.md` | parallel | T1 rows |
| 1 | H16-AU-S3-01 | `h16/stations/H16-S3.md` | parallel | T1 rows |
| 1 | H16-AU-S4-01 | `h16/stations/H16-S4.md` | parallel | T1 rows |
| 1 | H16-AU-S5-01 | `h16/stations/H16-S5.md` | parallel | T1 rows, and a Sikh wars source or a scope ruling |
| 1 | H16-AU-S6-01 | `h16/stations/H16-S6.md` | parallel | T1 rows, and an MP source or a scope ruling |
| 2 | H16-AU-QR-01 | `h16/stations/H16-QR.md` | **serial** | all six manuscripts complete |
| 3 | H16-RV-MSV-01 | `audits/H16-MANUSCRIPT-SOURCE-GATE.md` | **serial gate** | all six manuscripts complete |
| 4 | H16-IN-01 | `history/book/src/16-advent-europeans-expansion-v2.html` | **serial, alone** | manuscript gate reported |
| 5 | H16-RV-SRC-01 | `audits/H16-RV-SRC-CHAPTER.md` | parallel | integration complete |
| 5 | H16-RV-TEACH-01 | `audits/H16-RV-TEACH-CHAPTER.md` | parallel | integration complete |
| 5 | H16-RV-TECH-01 | `audits/H16-RV-TECH-CHAPTER.md` | parallel | integration complete |
| 5 | H16-RV-CONT-01 | `audits/H16-RV-CONTINUITY.md` | parallel | integration complete |

**Parallel-safe groups.** Group A, tasks 1: eight tasks, eight distinct files, no shared path. Group B, wave 2: four tasks, four distinct files, all read-only against one HTML revision. Nothing else in this breakdown is parallel-safe.

**Serial chain.** Six manuscripts to the companion to the manuscript gate to integration to the four reviews. Four serial steps, and only the companion and integration are single-writer constraints on a shared artifact. The companion is serial because it may add no fact; integration is serial because one file has one writer.

**Rebinding rule.** If a task fails, the CTO re-binds that task ID to a fresh worker with the same output path. No two workers ever hold the same output path, and the HTML is never edited in place by a second worker to repair a first worker's revision.

---

## 5. Tasks that need a source I cannot see in the repository

| Task | What is missing | What would close it | Consequence if it is not closed |
| --- | --- | --- | --- |
| H16-AU-S6-01 | Any Madhya Pradesh local-history source. `history/resource/modern/` holds nineteen titles and none is MP-specific | An MP state-service manual or equivalent, added to the resource directory and page-validated | S6 loses its local-history spine and becomes a general Maratha-war recap. This station exists for MPPSC local marks, so the loss is the chapter's main differentiator |
| H16-AU-S5-01 | A witness for the Sikh wars. The specification lists eight battle names and two treaties, and no repository record covers any of them | A bounded check of `history/resource/modern/6.ModernHistory-EuropeanExpansionbefore1857supM (1).pdf`, which exists and has not been opened, or a new source | S5 cannot be written to standard. It would be a list of battles with no causation |
| H16-AU-S1-01 | A witness for roughly nine specific S1 claims that R1 could not find in either canonical source | A second source, or deletion of the claim | The claims stay either unsupported or removed. Removal is honest and is the default |
| H16-AU-S4-01 | A locator for two causal links, French military service in Mysore after 1763, and Bengal revenue financing the Deccan wars | Spectrum or NCERT page locators from T1 | Both links must be written as marked inference, which weakens the chapter's central claim from causal to structural |
| H16-SA-VER-01 | It may discover that several specification dates have no witness at all. The specification itself records at least two claims already known to be wrong in the form written | Its own bounded searches, and the CTO's ruling on what to do with an unwitnessed specification date | Authoring stalls on those claims |

**One further gap, not a source.** The 3,200 word ceiling in the specification, the six-station scope, and the teaching standard's withdrawal of word counts cannot all hold. S1 alone is 2,920 words. T4 and T11 both need a ruling on unresolved question U1 before they can size their work. This breakdown assumes the ruling will favour scope over the ceiling, and says so rather than quietly assuming it.

---

## 6. What this breakdown does not authorise

It does not start any task. Under `TEACHING-STANDARD-02.md` section 4, steps 4 to 6 have not run: no specialist challenge, no phase architect recommendation, no Main Architect approval. No authoring may begin until the Main Architect decides.

It does not review its own design. H16-CA-01 authored the plan and this breakdown and issues no verdict on either.
