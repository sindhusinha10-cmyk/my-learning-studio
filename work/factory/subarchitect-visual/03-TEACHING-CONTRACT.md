# Teaching Contract

Status: `PROPOSED`. Lane standard from 2026-11-18.
Applies to: every chapter, every recap, every probe, every figure caption, and every visual note that a learner can read.
Sources: `AGENTS.md` sections 1 to 3, `KNOWLEDGE-TRANSFER-MASTER-2026-11-18.md` sections 5, 10, 22, `work/factory/VISUAL-AND-TEACHING-POD-PLAN-2026-11-18.md`.
Companion: `deliverables/B-TEACHER-STORY-TEMPLATE.md` (the fill-in form) and `deliverables/B-WORKED-EXAMPLE-1858.md` (a demonstration).

## 1. What teaching means here

A chapter teaches when a learner who has read it once can:

1. retell the causal chain in about 60 seconds;
2. answer "why did this happen" without reciting a list;
3. separate the mechanism from the outcome;
4. name one wrong belief and correct it;
5. carry the relation to a new case;
6. say which parts of it the evidence cannot settle.

Selection is part of the job. The target is every load-bearing fact, traceable, and nothing decorative.

## 2. Teacher voice

1. Write as a teacher thinking aloud, not as a database returning rows.
2. Cause and consequence before chronology. A date earns its place when the date carries the argument.
3. Use "because", "but", "therefore", "for example" only when the relation is real and sourced.
4. Explain a term the first time it appears, in the same sentence or the next.
5. One concrete case before the general rule.
6. Put the visual at the moment of confusion, never at the end as decoration.
7. Separate reported practice from statutory rule in the wording, not in a footnote.
8. State uncertainty in the sentence that contains it.
9. Prefer plain verbs and named actors. "The Secretary of State" beats "the new authority".
10. Address the learner as a reader who will have to write an answer under time pressure, not as a child.
11. No exam-trap heading unless the exam actually tests that distinction.
12. End with a transfer question, not a summary paragraph.
13. Zero em dashes and zero en dashes anywhere.
14. No coaching handle, tutoring channel, or model memory as authority, ever.

## 3. Story spine (eight beats)

| Beat | Job | Honest failure signal |
|---|---|---|
| 1 Puzzle | A question the learner can feel | Rhetorical question with no content |
| 2 Stakes | Why the answer changes how they read the topic | Value commentary or imported later period |
| 3 Concrete case | A named event, body, or document the packet asserts | A scene, a mood, an invented detail |
| 4 Mechanism | How it actually worked, who did what | A description hardened into a statutory rule |
| 5 Turn | The common assumption that fails | A straw misconception, or one not in the charter |
| 6 Consequence | What changed, for whom, and what stayed | Decisive-sounding overstatement |
| 7 Boundary | What the evidence will not say | Denying source content instead of scoping the packet |
| 8 Retrieval | The learner explains it back | The author summarising for them |

## 4. Fact discipline

1. Every sentence that carries a fact names its claim ID. In HTML that is `data-claim`; in a working file it is a bracketed ID.
2. Claim IDs come only from the topic's committed packet at the named evidence revision. A sentence with no claim ID is either opinion, method, or a defect.
3. Qualifiers travel with their claims: single-secondary, textbook-described, not-quoted, start-not-dated, customary-versus-statutory.
4. Evidence classes are stated, not blurred: statute, reported assurance, mechanism, textbook description, single-secondary, author inference, causal interpretation, boundary, later event.
5. Two textbooks agreeing is not independent verification. Agreement is reported as agreement.
6. An inference across sources is labelled in the same sentence and kept out of the recap.
7. A page number is never calculated. A locator is used only if someone opened it and recorded it.
8. A file hash proves local byte identity, not publisher authenticity and not truth.
9. An assurance is not a mechanism, not implementation, and not an enforceable right.
10. A general advisory description cannot prove or disprove a specific statutory rule.
11. Exact text of an Act or Proclamation is unavailable until the official source is opened. Until then: paraphrase, label, and stop.
12. A recap adds no new fact, uses only verified claim IDs that the final page used, and keeps every qualifier.
13. Prohibited-topic wording from the charter is never taught, not even as a contrast, unless the charter itself permits the negation form.
14. Never present a `NOT_RUN` check as evidence and never present a plan as a result.

## 5. Misconception design

1. Every misconception a chapter attacks must come from the charter's `misconception_targets`.
2. State the wrong belief in the learner's likely words.
3. Name the failure type: instrument, sequence, actor, scope, date, or enforceability.
4. Correct it with committed claims only, in one sentence.
5. Give the learner a reusable test, not a remembered fact. Example pattern: "ask which instrument created the office".
6. Map it to a probe ID and record the mapping as `MAPPED_NOT_ADMINISTERED` until a non-author administers it.
7. State what the correction must not imply. Fixing "the Company was dissolved in 1858" must not create "Company rule continued in India".
8. Where a misconception depends on a fact outside the packet, the chapter teaches the boundary instead, and the probe is re-based to answerable scope.

## 6. Retrieval and transfer

1. Retrieval prompts are second-person and answerable from the page: name, place, distinguish, say which is which.
2. Minimum two parts: the mechanism and the boundary. One-part prompts test memory only.
3. Transfer items place the learner in a new case where the page's fact does not exist and the page's relation does.
4. A transfer item may not require a fact the page does not carry. If it would, the item is re-based or quarantined as `REVIEW_ONLY` pending owner disposition.
5. Falsification items are dispositioned explicitly: `LEARNER_PROBE`, `INSPECTION_ONLY`, `REVIEW_ONLY`, `REASSIGNED_SOURCE_LANE`, `SUPERSEDED`, `AT_TEST`. Only `LEARNER_PROBE` items may be administered.
6. An answer key is never learner evidence.
7. Administration requires a non-author, a frozen instrument hash, a recorded condition, and raw responses. Until then the status is `NOT_RUN` and every associated statement is `PROPOSED`.
8. Scoring is analytic, not numeric alone: correct relation, correct boundary, correct instrument attribution, and one line of the learner's own wording.

## 7. What a teacher-story lane may not do

1. It may not write a chapter for publication without a claim packet.
2. It may not invent dialogue, scene, weather, uniform, motive, or a detail that makes the prose vivid but has no source.
3. It may not raise a gate status. A2 movement requires the teaching lane plus a non-author administration record.
4. It may not accept its own copy.
5. It may not use the Polity vector store, which is quarantined, for any fact, page, or phrase.
6. It may not touch git.

## 8. Teaching quality tests (all `NOT_RUN` until a learner responds)

| # | Test | What counts as evidence |
|---|---|---|
| 1 | Retell the causal chain in 60 seconds | Recorded learner retelling, transcribed |
| 2 | Answer "why" without a list | Recorded answer, scored analytic |
| 3 | Separate mechanism from outcome | Two-item probe with distinct answers |
| 4 | Name and correct one misconception | Written correction naming the failure type |
| 5 | Transfer to a new case | Answer to a transfer item outside the packet |
| 6 | Every factual detail traceable | Sentence-to-claim map, checked by a non-author |
| 7 | The visual clarifies the weak point | Reader locates the figure and states its question |
| 8 | One unresolved question admitted | The chapter's own boundary sentence |

## 9. Repair discipline (added after critic round 2)

A repair is a new claim. When a sentence changes, the unit it cites changes, and the new unit's own
`claim_text`, qualifiers, and limits govern the new wording. Critic round 2 found four defects that existed
only because a round 1 repair moved a sentence's authority without re-checking it:

1. an added clause cited to a London-body unit asserted a governing relationship that unit never drew;
2. a retrieval part was left asking for an assignment the repaired body no longer stated;
3. a transfer item kept an older citation that did not carry the rule it was used for;
4. a boundary sentence reverted to a source-silence form while fixing a different silence problem.

Rules, therefore:

1. After any repair, re-run the wording-beyond-claim check on the changed sentence against the unit it now
   cites, before the artifact goes back for review.
2. When a body sentence changes, re-read every retrieval, transfer, and map row that depends on it in the same
   pass. Retrieval and transfer drift is the most common repair defect and it is invisible to an author who
   reads only the beat they edited.
3. When a repair removes a claim citation, remove or re-base the sentence. Do not leave the sentence standing
   on a citation that no longer supports it.
4. Record the hash of the bytes you repaired and the hash of the bytes you hand back. They must differ, and
   both must be measured.
5. State plainly when a repair was claimed and not made. This lane did that once already, in
   `DISPATCH-LOG.md` correction 2; the artifact on disk was still revision 2 while the records described a
   revision 3 that no file held.
