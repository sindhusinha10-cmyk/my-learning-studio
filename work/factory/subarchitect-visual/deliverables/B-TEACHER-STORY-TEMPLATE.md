# Deliverable B1: Teacher-Story Template

Status: `PROPOSED`. Method artifact. It approves nothing and closes no gate.
Lane: Sub-Architect for Visual and Teaching, teacher-story line.
Basis: `work/factory/VISUAL-AND-TEACHING-POD-PLAN-2026-11-18.md` (teacher-story contract), `KNOWLEDGE-TRANSFER-MASTER-2026-11-18.md` section 10, `AGENTS.md` sections 1 to 3.
Companion: `03-TEACHING-CONTRACT.md` holds the contract; this file is the fill-in form a writer uses.
Worked example: `B-WORKED-EXAMPLE-1858.md`.

## 0. What this template is for

A chapter section written with this form should read like one teacher thinking aloud in front of a learner: a question the learner can feel, a case, the machinery, the assumption that fails, what changed, what the evidence will not say, and then the learner doing the explaining.

The template does not reduce the facts. It forces selection with a reason. The target is every load-bearing fact, traceable, and no decoration.

## 1. Pre-write block (fill before writing a sentence)

```yaml
topic_id:
charter_ref:
slice_statement:            # the one bounded change this section explains
learner_puzzle:             # verbatim from the charter
claim_ids_available:        # the committed packet only
claims_rejected_and_why:    # each available claim you chose not to use
out_of_scope_reminders:     # copied from the charter, not paraphrased
may_not_claim:              # forbidden statements for this section
misconception_targets:      # M-ids this section will attack
outcomes_addressed:         # O-ids this section serves
visual_needed_at_point:     # the exact sentence where prose stops working
visual_id:                  # from the approved visual plan, or TEXT_ONLY with a reason
probe_items_bound:          # T-ids mapped to this section
authority_ceiling:
evidence_revision:          # the exact packet revision this section may cite
```

Rule: no visual work and no prose starts without this block filled. An empty `claim_ids_available` is a stop condition, not a licence to write from memory.

## 2. The eight beats

### Beat 1: Puzzle

| Field | Content |
|---|---|
| Writer question | What single thing does the learner currently believe that stops working here? |
| Allowed evidence | The charter `learner_puzzle`, plus the claims that create the tension. |
| Failure mode | A rhetorical question with no content, or a quiz tone ("Do you know that...?"). |
| Permitted phrasing | "In <year> <one plain fact>. That is the easy half. The harder question is <what actually moved>." |

### Beat 2: Stakes

| Field | Content |
|---|---|
| Writer question | Why does the answer change how they read the rest of the topic? |
| Allowed evidence | Context claims in the packet, marked as context where they are context. |
| Failure mode | Modern-value commentary, or importing a later period to make it feel urgent. |
| Permitted phrasing | "If this is wrong, then <the neighbouring chapter topic> reads wrong too, because ..." |

### Beat 3: Concrete case

| Field | Content |
|---|---|
| Writer question | Which named office, event, document, or decision can the learner hold onto? |
| Allowed evidence | Only a case the packet asserts, with its claim ID and its qualifier. |
| Failure mode | A scene. A mood. Weather, crowd, clothing, tone of voice, a quotation nobody opened. |
| Permitted phrasing | "<Named body or document> is the case the accounts here support: <what it says>, as <source class> states." |

### Beat 4: Mechanism

| Field | Content |
|---|---|
| Writer question | How did it actually work, step by step, with which body doing what? |
| Allowed evidence | Mechanism claims. Reported practice stays labelled as reported. |
| Failure mode | Turning a description into a statutory rule, or an advisory function into a veto. |
| Permitted phrasing | "The route was <A> to <B> to <C>. The accounts describe this; they do not quote a clause." |

### Beat 5: Turn (the misconception)

| Field | Content |
|---|---|
| Writer question | Which common assumption fails here, and what exactly is wrong about it? |
| Allowed evidence | A charter `misconception_target`, corrected with packet claims only. |
| Failure mode | A straw misconception, or a "trap" heading that the exam does not actually test. |
| Permitted phrasing | "It is easy to say <wrong statement>. That fails because <one reason carried by a claim ID>." |

### Beat 6: Consequence

| Field | Content |
|---|---|
| Writer question | What changed, and for whom? |
| Allowed evidence | Outcome claims. Continuity claims sit here too, not only change claims. |
| Failure mode | Saying "this ended colonial rule" or "this began self-government" because it sounds decisive. |
| Permitted phrasing | "<Authority> moved to <body>. <Who> did not gain <X>, and the accounts here do not support <X>." |

### Beat 7: Boundary

| Field | Content |
|---|---|
| Writer question | What does the evidence not let us say, in the section's own words? |
| Allowed evidence | The charter `out_of_scope`, the gap register, the `may_not_claim` list. |
| Failure mode | Denying source content instead of scoping the packet. Never "the sources are silent"; say "the committed packet does not assert". |
| Permitted phrasing | "One question stays open here: <question>. Answering it needs <what is missing>, which this evidence does not carry." |

### Beat 8: Retrieval

| Field | Content |
|---|---|
| Writer question | What will the learner say back, in their own words, in about 60 seconds? |
| Allowed evidence | The causal chain the section just built, and nothing new. |
| Failure mode | A summary paragraph that does the retrieval for the learner, or a bullet list of dates. |
| Permitted phrasing | "Say it back: name the two bodies, say which one answered to whom, and say what the <instrument> did not do." |

## 3. Sentence-level rules

1. Any sentence carrying a fact ends with its claim ID. In HTML form the ID goes in `data-claim`; in a working file it goes in brackets.
2. A qualifier travels with the sentence it qualifies. Never park a qualifier in a footnote three screens away.
3. One idea per sentence. If a sentence needs "which" twice, split it.
4. Explain a term at first use, in the same sentence or the next, using packet wording only.
5. "Because", "but", "therefore", "for example" are permitted only when the relation is asserted by a claim, not felt by the writer.
6. Cause and consequence before chronology. Dates appear when the date is load-bearing, and carry their source class.
7. One concrete example before the general rule, not after.
8. The visual sits at the point of confusion, never at the end as decoration.
9. Inference is labelled in the sentence that contains it: "reading E07 beside E15, the accounts suggest ...".
10. Uncertainty is stated, not smoothed. "Not established in this packet" beats a confident hedge.
11. Zero em dashes and zero en dashes. Use commas, colons, brackets, or a new sentence.
12. No coaching handle, no tutoring channel, no model memory, no exam-compile site as authority.

## 4. Fact discipline

| Class | Definition | Allowed wording | Forbidden wording |
|---|---|---|---|
| STATUTE | Official text opened with a locator. | "Section X of the Act provides ..." | only reachable after A1 closes |
| REPORTED ASSURANCE | A promise the accounts describe. | "The accounts report a promise of ..." | "The Constitution guaranteed", "the Proclamation gave" |
| MECHANISM | How a body actually operated. | "Policy ran through ..." | inferring a rule from a general advisory description |
| TEXTBOOK DESCRIPTION | Institutional description at textbook ceiling. | "The textbooks describe a council of fifteen" | "The Act required fifteen" |
| SINGLE-SECONDARY | One source states it, no second. | "One textbook states this; no second source in this packet" | any phrasing that implies corroboration |
| INFERENCE | Drawn across sources by the author. | "Reading these two together suggests ..." | presenting it as copied from either |
| INTERPRETATION (CAUSAL) | Framing from secondary accounts. | "These accounts connect ... to ..." | "This was caused by ..." |
| BOUNDARY | The packet does not assert it. | "The committed packet does not assert ..." | "Nothing changed", "the sources are silent" |
| LATER EVENT | Outside the slice. | "belonging to <later year>, outside this slice" | folding it into the slice |

## 5. Misconception design

For each turn:

1. Quote the wrong belief in the form a learner would actually write.
2. Name which part is wrong: instrument, sequence, actor, scope, or date.
3. Give the correction as one sentence with a claim ID.
4. Give the discriminating test the learner can apply to a new case ("ask which document created the office").
5. Bind it to a probe item and record the binding as `MAPPED_NOT_ADMINISTERED`.
6. Record what the turn must not imply. Correcting "the Company was dissolved" must not imply the Company kept governing India.

## 6. Retrieval and transfer

| Kind | Rule |
|---|---|
| Retrieval | Two-part minimum: the mechanism and the boundary. Phrased as an instruction to speak or write, not as a question with the answer inside it. |
| Transfer | A case outside the packet. The learner applies the relation, not the fact. The transfer case may not be sourced from a coaching compilation, and may not become a fact claim. |
| Falsification | Present a wrong version; the learner finds the error. Only items that are inside the evidence boundary at the current revision are administrable; the rest stay `REVIEW ONLY` or `INSPECTION ONLY` pending owner disposition. |
| Scoring | Correct, partly correct, wrong, and "cannot tell from the page", with the last one recorded as a page defect, not a learner failure. |
| Evidence | Only a non-author-administered run with captured responses counts. `NOT_RUN` until then. |

## 7. Blank skeleton

```markdown
## <Section title, an assertion, not a label>
Beat 1 puzzle:      [claim IDs]
Beat 2 stakes:      [claim IDs]
Beat 3 case:        [claim ID + qualifier]
Beat 4 mechanism:   [claim IDs]
INSERT FIGURE HERE: [visual_id + reason]
Beat 5 turn:        [M-id + correcting claim IDs]
Beat 6 consequence: [claim IDs]
Beat 7 boundary:    [gap IDs or nearest accounts]
Beat 8 retrieval:   [probe IDs]
Transfer question:  [new case, no new authority]
```

## 8. Pre-submission self-check (the writer runs it, an outsider signs it)

1. Every factual sentence has a claim ID that exists in the packet at the named revision.
2. No claim outside the packet appears anywhere, including in an example.
3. Every single-secondary, textbook-described, and inference qualifier sits in the same sentence or the same block as its fact.
4. No forbidden statement from the `may_not_claim` list appears in any wording, even negated twice.
5. No invented dialogue, scene, uniform, weather, motive, or date.
6. No quotation of the Act or the Proclamation.
7. Instrument confusion is impossible in the text: one document, one issuer, one job per mention.
8. The visual sits at the confusion point and has a twin.
9. At least one open question is admitted in the section's own words.
10. Retrieval and transfer exist as learner actions; no summary paragraph replaces them.
11. Python dash scan: zero U+2014, zero U+2013.
12. No coaching or tutoring channel name anywhere.
13. Nothing in the section says `PASS`, `APPROVED`, or `RELEASED` about itself.
14. A reader who is not the author can retell the causal chain in 60 seconds: `NOT_RUN` until a real reader does it.

## 9. Independence note

The producer of a story cannot accept it. The writer signs `AUTHORED`; a critic outside the authoring task signs `CHANGES_REQUESTED` or `ACCEPT_FOR_TEACHING_REVIEW`; only the teaching lane plus gates can move A2, and only a non-author run makes an A2 claim real. This template is `PROPOSED` until the owner accepts the teaching contract.
