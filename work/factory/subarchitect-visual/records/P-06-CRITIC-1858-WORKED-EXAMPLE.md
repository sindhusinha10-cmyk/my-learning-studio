# P-06 Critic Record: Beta Critic Review of the 1858 Teacher-Story Worked Example

Role: R-BETA, Beta Critic, Sub-Architect for Visual and Teaching Systems.
Review class: first independent review of a teaching artifact authored by a different task.
This record does not edit, replace, or restate the artifact, and it closes no gate.

Standards read in full before reading the artifact as a learner: `deliverables/B-TEACHER-STORY-TEMPLATE.md`, `03-TEACHING-CONTRACT.md`, `work/topics/history-1858/charter.yaml`, `work/topics/history-1858/evidence/evidence-packet.yaml`, `work/factory/KNOWLEDGE-TRANSFER-MASTER-2026-11-18.md` sections 5 and 10, `AGENTS.md` sections 1 to 3, `04-TEST-MATRIX.md` section 4.

---

## 1. Artifact identity, measured by me

| Field | Value |
|---|---|
| Path reviewed | `work/factory/subarchitect-visual/deliverables/B-WORKED-EXAMPLE-1858.md` |
| Byte count | 13628 |
| SHA-256 | `6307c8535b83de9d813f1c5372e0fc9c1d072eea759b3951c09e61f4459e700f` |
| Lines | 100 |
| Dash scan of the artifact, run by me | 0 U+2014, 0 U+2013 (the artifact's own dash claim is true at this hash) |

Measurement method: Python `open(path, "rb")`, `len(bytes)`, `hashlib.sha256(bytes).hexdigest()`, then a UTF-8 decode and character count on the same bytes. The hash is local byte identity only, not publisher authenticity and not truth.

Everything below applies to that byte string and to no other.

---

## 2. Findings

### Finding 1
**Quote:** "In 1858 the East India Company stopped governing India."
**Type:** sentence with no claim ID.
**Why it hurts a learner:** it is the first sentence a reader meets, it carries a load-bearing fact, and it is the exact surface on which misconception M3 ("The Company was legally dissolved in 1858") forms. The correction arrives four sections later, and the page's own "Claims wanted and rejected" table rejects a Company-dissolution wording without ever qualifying this sentence.
**Smallest correction:** append the bracketed ID and the one-word limit: "stopped governing India [H1858-E01]" and keep "governing" rather than any word that suggests corporate extinction.

### Finding 2
**Quote:** "The harder question is which decisions actually moved, what machinery was built around the move, and which famous promises this evidence never shows as machinery at all [H1858-E01]."
**Type:** wording beyond the cited packet claim.
**Why it hurts a learner:** H1858-E01 says only that the settlement transferred government and did not end colonial rule. It asserts nothing about promises, machinery, or a promise-versus-machinery gap. A learner who checks the citation finds a claim that does not cover the sentence, which teaches the wrong lesson about what a citation is for. The office/council claims that would carry the third clause are E03, E04 and E09.
**Smallest correction:** split the sentence, keep [H1858-E01] on the transfer clause, and either drop the promise clause or cite the charter `learner_puzzle` as the source of the question rather than a claim ID.

### Finding 3
**Quote:** "not as a tidy redesign dropped into a quiet system [H1858-E02]."
**Type:** overstatement.
**Why it hurts a learner:** E02 asserts that the accounts connect the settlement to the 1857 crisis and do not treat 1858 as an isolated institutional redesign. "Dropped into a quiet system" is an added image, and "quiet" is false to the setting the very next sentence supplies (reconquest, coercion). The reader gets a contradiction inside one paragraph.
**Smallest correction:** delete "dropped into a quiet system" and stop at "not as an isolated institutional redesign", which is E02's own wording.

### Finding 4
**Quote:** "The textbooks call the old arrangement dual control; that is a description, not a statutory term, and the change did not abolish every council or tier."
**Type:** sentence with no claim ID.
**Why it hurts a learner:** both halves are facts carried by E06 and by E06's qualifier ("Do not interpret this as the abolition of every council or tier"), and both are exactly the facts a learner will misquote in an answer. An uncited sentence in a file whose first rule is that every fact ends with its ID teaches the reader that the qualifier is the writer's opinion rather than a packet limit.
**Smallest correction:** add [H1858-E06] after "statutory term" and after "tier", or end the sentence with [H1858-E06] and its qualifier stated as a qualifier.

### Finding 5
**Quote:** "One textbook states this, the accounts do not date when it began, and it is a financing fact, not a statutory clause."
**Type:** sentence with no claim ID.
**Why it hurts a learner:** the sentence carries three facts (single-source, no start date, non-statutory character), one of which the artifact's own map treats as needing a charter source. Nothing on the page tells the learner which claim or which boundary rule each clause rests on, so the sentence reads as commentary.
**Smallest correction:** cite [H1858-E14] and mark the start-date limit as a packet boundary, exactly as the map row already does.

### Finding 6
**Quote:** "How its first members arrived is stated by only one textbook: eight nominated by the Crown and seven initially chosen by the Court of Directors [H1858-E05]."
**Type:** missing qualifier.
**Why it hurts a learner:** the artifact labels this single-secondary but omits the stronger live limit. `conflict_register` CFR-03 records two opened Grover pages describing appointment and tenure in different terms, states that it "blocks: Any learner statement on appointment, tenure, eligibility or vacancy rules", and requires Auditor 1 to open PDF 230 and 233 together "before any composition or tenure detail is taught". This sentence teaches exactly that blocked detail, and the artifact never mentions CFR-03, so a learner reads a contested composition as settled.
**Smallest correction:** add one sentence carrying the CFR-03 limit, and either drop the eight/seven detail or mark it as a blocked-for-teaching detail under CFR-03. No new evidence is needed; the conflict register is already committed.

### Finding 7
**Quote:** "Meanwhile, in India, the Governor-General continued to head government, and the Viceroy designation expressed Crown representation rather than a second separately staffed office [H1858-E07]."
**Type:** missing qualifier.
**Why it hurts a learner:** E07's qualifier is explicit, "Grover explicitly distinguishes customary designation from statutory title", and E08's qualifier is "No inference that Canning first became Governor-General in November 1858." The prose carries only the second. The customary-versus-statutory qualifier appears in the map's "Qualifier that must travel" column, which is precisely the parked-qualifier failure the template forbids ("Never park a qualifier in a footnote three screens away"). The same defect appears in the E04 row, whose map qualifier says "not the Indian council" while the prose sentence never carries it.
**Smallest correction:** add "a customary designation, not a statutory title on these accounts" to the Viceroy clause, and add "not the Governor-General's council in India" to the Council of India sentence.

### Finding 8
**Quote:** "**INSERT THE INSTITUTIONAL MATRIX HERE.** This is the point where prose gets weak: four bodies, two cities, and two of them are councils. A learner who cannot place the Council of India in London and the Governor-General's council in India will write them as one."
**Type:** term used before explanation.
**Why it hurts a learner:** "the Governor-General's council in India" is named here for the first time, in an instruction about a figure, without one prior sentence explaining that such a body existed or how it differed from the London council. The prose has named three bodies (Secretary of State, Council of India, Governor-General), so "four bodies" cannot be resolved from the page: the fourth body is the one never introduced. A learner following the text literally cannot count what the text counts.
**Smallest correction:** add one sentence before the insertion point that names the Governor-General's council in India and distinguishes it from the London body, using the wording already in E04 ("This London body must not be confused with the Governor-General's council operating in India"), then adjust "four bodies" to the bodies actually named.

### Finding 9
**Quote:** "**INSERT THE INSTITUTIONAL MATRIX HERE.**"
**Type:** attention break or re-read point.
**Why it hurts a learner:** the reader is told to expect the one visual that resolves the page's stated weak point and instead meets a production placeholder. Nothing identifies the figure, its title, its rows, or its qualifiers, so the beat where the two councils are supposed to become separable delivers no separation at all. The artifact's own self-check concedes "no visual at this form exists and gate A3 is `BLOCKED`", which means the weak point declared here is never repaired anywhere in the text.
**Smallest correction:** keep the placeholder as a method marker but label it as a production note outside the reading flow, or replace it with the seven-row matrix description already fixed in the charter's `visual_obligations`, and add the sentence that carries the distinction in prose so the page survives without the figure.

### Finding 10
**Quote:** "That fails because the accounts assign different jobs to different instruments: the settlement of government belongs to the Act, and the Proclamation is reported as an announcement of assurances [H1858-E09]."
**Type:** wording beyond the cited packet claim.
**Why it hurts a learner:** E09 claims only that Spectrum gives two dates and that "These are distinct events and instruments." It does not say the settlement of government belongs to the Act, and it does not classify the Proclamation as an announcement of assurances; that classification rests on E10 to E13. A learner checking E09 for this sentence finds an assignment the packet does not make, which is the very instrument-collapse the Turn claims to fix.
**Smallest correction:** split into two cited clauses, [H1858-E01] for "the settlement of government belongs to the Act" and [H1858-E09] plus the assurance IDs for the Proclamation side.

### Finding 11
**Quote:** "None of the accounts used here says the announcement created the Secretary of State or the Council of India."
**Type:** overstatement.
**Why it hurts a learner:** this is a universal negative over four textbooks derived from a partial selection of ten page rows, and the packet's own coverage rule says every row is `PARTIAL_TOPIC_SELECTION` with "whole_book_completion: 0". The sentence claims what the accounts do not say, when what the packet can support is what the committed packet does not assert. It also models the exact boundary form the template forbids ("Never 'the sources are silent'; say 'the committed packet does not assert'").
**Smallest correction:** rewrite as "The committed packet does not assert that the announcement created the Secretary of State or the Council of India", which is true at this revision and needs no new evidence.

### Finding 12
**Quote:** "What did not change was the everyday shape of governing in India, and the colonial relationship itself."
**Type:** overstatement.
**Why it hurts a learner:** E15 supports named continuities (the Governor-General, civil and military services) and E01 supports that colonial rule did not end. "The everyday shape of governing" is a generalization over a selected page set, and the universal frame "What did not change" invites the mirror error M4, that 1858 changed nothing that mattered, which E15's own qualifier forbids ("not an assertion that the change was meaningless"). The sentence also carries no claim ID.
**Smallest correction:** name the continuities the packet names, cite [H1858-E15], and keep "did not end colonial rule" as the [H1858-E01] limit instead of the universal negative.

### Finding 13
**Quote:** "One question stays open on this page: did the new machinery include a financial rule that bound the Secretary of State to his council on spending?"
**Type:** forbidden implication.
**Why it hurts a learner:** no rule is asserted, so the learner is not told the rule existed, but the substance of the out-of-scope Section 41 concurrence rule is placed in front of the learner as a live question about the 1858 machinery. The charter lists "Section 41 financial concurrence or veto" in `out_of_scope`, and `KNOWLEDGE-TRANSFER-MASTER` section 5 states flatly, "No Section 41 label or rule appears in learner copy." A learner who has read this question now has the rule's content and will reproduce it as a fact about the settlement's design, because a question about whether X was included is remembered as X.
**Smallest correction:** state the boundary without the rule's content, for example "The committed packet does not settle how far the council's advice bound the Secretary of State on spending, and this page therefore teaches no spending rule either way." That keeps the honest limit and removes the loaded question.

### Finding 14
**Quote:** "This page therefore teaches no such rule, and the figure draws no such link."
**Type:** unanswerable from the page.
**Why it hurts a learner:** there is no figure in this artifact. The learner is referred to a visual that does not exist at this hash and cannot check a claim about what a missing figure draws. The sentence also points forward to the same absent object as Finding 9.
**Smallest correction:** delete "and the figure draws no such link" until a figure exists at a named hash, or say "the figure required at this point must draw no such link", which is a requirement rather than a description of an artifact.

### Finding 15
**Quote:** "Say it back in about 60 seconds: name the London office and the London body that assisted it, say to whom India policy became answerable, name one thing that carried over in India, and say which 1858 document made promises rather than machinery."
**Type:** weak retrieval prompt.
**Why it hurts a learner:** the template and the contract both require a minimum of two parts, "the mechanism and the boundary". This prompt has four parts, all mechanism, actor and instrument. It never asks what the page refuses to say, so the learner cannot demonstrate outcome O5 or teaching test 8 from the page's own prompt, and the boundary beat stays a paragraph the learner skims rather than a thing they must produce.
**Smallest correction:** add one closing part, for example "and say one thing this page says the evidence cannot settle", which is answerable from the page and adds no fact.

### Finding 16
**Quote:** "A learner is handed a newspaper line from a later year that uses an imperial title for the Crown, and is asked whether it proves an 1858 change of title."
**Type:** transfer item needing a fact outside the packet.
**Why it hurts a learner:** the page never introduces any title of the Crown, so a first-time reader has no anchor for "imperial title" and must supply the fact that a title existed and was adopted later, which is charter M5 material the packet does not carry. The item also presupposes that "an 1858 change of title" is a describable event, which is the out-of-scope framing the charter excludes ("The imperial title as an 1858 event"). The contract says a transfer item "may not require a fact the page does not carry".
**Smallest correction:** re-base the item onto a relation the page does carry, for example a later line that calls the Governor-General a Viceroy and asks whether that proves a new office in 1858, which the page answers with E07 and E08 and no outside fact.

### Finding 17
**Quote:** "Turn targets the charter instrument-collapse misconception; no probe run."
**Type:** missing qualifier.
**Why it hurts a learner:** the whole artifact never names a misconception ID and never names a probe ID. The charter supplies M1 to M5 and T1 to T8 with `MAPPED_NOT_ADMINISTERED` status, and the contract requires the correction to be bound to a probe ID. Without the binding, a downstream writer cannot tell whether the Turn attacks M1 (one instrument), M2 (the Proclamation created the offices), or both, and cannot see that the binding is unadministered rather than absent. The same silence covers the pre-write block, which the template requires before the first sentence and which this file omits entirely, leaving `visual_id`, `probe_items_bound` and `misconception_targets` undeclared.
**Smallest correction:** name the IDs in the Turn heading and in the self-check row, as M1 and M2 mapped to T1 with status `MAPPED_NOT_ADMINISTERED`, and add the template pre-write block with `learner_puzzle` copied verbatim from the charter.

### Finding 18
**Quote:** "Evidence base: the 18 committed units `H1858-E01` to `H1858-E18` at evidence revision `POST_AUDIT_AUD1-H1858-R1`, TEXTBOOK authority ceiling."
**Type:** missing qualifier.
**Why it hurts a learner:** the header presents the eighteen units as one uniform evidence base, while the packet records E15 as `UNVERIFIED` and lists it under `inference_only_claim_ids`, with the note "E15 remains an inference. Do not promote it without evidence." The Consequence beat then uses E15 without that status qualifier in prose, and self-check test 6 offers the map as "verifiable by inspection". A reader inspecting will find one row whose status does not match the header's implication.
**Smallest correction:** add "E15 is an inference and remains UNVERIFIED at this revision" to the header or to the Consequence sentence that carries E15.

### Finding 19
**Quote:** "Lord Canning is identified as the first Viceroy [H1858-E08]"
**Type:** missing qualifier.
**Why it hurts a learner:** the passive voice hides who says it. In E08 the first-Viceroy statement is Grover's alone, while the Allahabad association is Spectrum's, and the artifact is scrupulous about naming single sources elsewhere (E05, E09, E14). A learner revising from this page will carry "Canning was the first Viceroy" with no sense that it is one textbook's identification.
**Smallest correction:** "Grover identifies Lord Canning as the first Viceroy [H1858-E08]", which is E08's own first clause and adds nothing.

**No duplicate beat was found.** Each of the eight beats does distinct work; the Turn restates the Act/Proclamation split from the Case only to attack it as a misconception, which is the Turn's job.

---

## 3. Sentence-by-sentence check of the Sentence-to-claim map

Method: I read every row of the map, located the prose sentence or clause it refers to, and compared that wording against the `claim_text` of the named packet unit at `POST_AUDIT_AUD1-H1858-R1`.

| Map row (beat, claim) | Result of the wording comparison |
|---|---|
| Puzzle, E01 | Beyond. See the detail below. |
| Stakes, E02 | Beyond in one phrase ("quiet system"). See below. |
| Stakes, E16 | Within claim. "break resistance" for "split resistance" is a synonym shift, not an added fact. |
| Case, E01 | Beyond in one word: the prose adds "Parliament's Act", and the issuer comes from E09, not E01. See below. |
| Case, E03 | Within claim. |
| Case, E09 | Within claim, and the single-source limit travels. |
| Mechanism, E06 | Within claim. |
| Mechanism, E04 | Claim text matched, but E04's second sentence is omitted from prose (see Finding 8). Omission, not excess. |
| Mechanism, E05 | Within claim, with the co-option half omitted (a declared selection) and the CFR-03 limit omitted (Finding 6). |
| Mechanism, E07 | Within claim, with the customary/statutory qualifier absent from prose (Finding 7). |
| Mechanism, E08 | Thinner than the claim (source name dropped), not beyond it (Finding 19). |
| Mechanism, E14 | Within claim. |
| Turn, E09 | Beyond. See below. |
| Turn, E10, E11, E13 | Within claim. |
| Turn, E12 | Within claim, with the recruitment-restriction half omitted and declared. |
| Consequence, E15 | Within claim, but E15's `UNVERIFIED` status is not carried (Finding 18). |
| Consequence, E03 | Beyond `claim_text`, inside E03's qualifier. See below. |
| Consequence, E18 | Beyond `claim_text` by one clause that comes from the charter. See below. |
| Boundary, charter prohibited inference | No packet claim, and the row says so. The row is honest; the prose wording is Finding 13. |
| Boundary, E17 | Within claim. |
| Boundary, E14 plus charter `out_of_scope` | Map note says the "not a clause" limit "comes from the charter, not from E14". That is inaccurate: E14's own first qualifier already says "Does not establish a particular statutory clause or the wording of the Secretary's own salary provision." E14 covers this stage of the limit without the charter. This is a map accuracy defect, not a learner-facing excess. |
| Transfer, charter scope plus E08 and E17 | Beyond. See below. |

### Sentences whose wording goes beyond the cited claim, quoted both ways

**Claim H1858-E01, Puzzle.**
Packet: "The 1858 settlement transferred government from the East India Company to the Crown. This changed the governing authority; it did not itself end colonial rule."
Artifact: "The harder question is which decisions actually moved, what machinery was built around the move, and which famous promises this evidence never shows as machinery at all [H1858-E01]."
Excess: the promise-versus-machinery question, and the implied finding that the evidence shows no promise machinery.

**Claim H1858-E02, Stakes.**
Packet: "These accounts connect the administrative settlement to the crisis exposed by the revolt of 1857, rather than treating 1858 as an isolated institutional redesign."
Artifact: "The accounts on this slice treat the settlement as a response to the crisis exposed by the revolt of 1857, not as a tidy redesign dropped into a quiet system [H1858-E02]."
Excess: "tidy" and "dropped into a quiet system", both evaluative additions, the second contradicted by the E16 sentence that follows.

**Claim H1858-E01, Case.**
Packet: "The 1858 settlement transferred government from the East India Company to the Crown."
Artifact: "Parliament's Act transferred government from the Company to the Crown and changed the governing authority; it did not itself end colonial rule [H1858-E01]."
Excess: naming Parliament as the instrument's issuer. E01 does not name Parliament; E09 supplies parliamentary passage. The fix is to cite E09 for "Parliament's" or drop the word.

**Claim H1858-E09, Turn.**
Packet: "Spectrum places parliamentary passage of the Act on 2 August 1858 and the Queen's Proclamation announcement at Allahabad on 1 November 1858. These are distinct events and instruments."
Artifact: "That fails because the accounts assign different jobs to different instruments: the settlement of government belongs to the Act, and the Proclamation is reported as an announcement of assurances [H1858-E09]."
Excess: "the settlement of government belongs to the Act" is an assignment E09 does not make, and "announcement of assurances" is a classification E09 does not make either. Both are supportable from E01 and E10 to E13, so the defect is the citation, not the substance.

**Claim H1858-E03, Consequence.**
Packet: "The Secretary of State for India was a British cabinet minister through whom Crown government of India was conducted, with responsibility to Parliament described by Spectrum."
Artifact: "The new accountability ran to British institutions; it did not create representative control by Indians [H1858-E03]."
Beyond `claim_text`, but carried by E03's first qualifier, "Responsibility to British institutions did not mean representative control by Indians." The map's class of LIMIT and its qualifier column are correct, so this is a citation-form note, not a defect.

**Claim H1858-E18, Consequence.**
Packet: "The settlement of 1858 must be distinguished from subsequent council/legislative reforms: Banerjee-Dube's discussion moves from the new London structure into the separate Councils Act of 1861."
Artifact: "And nothing here belongs to the Councils Act of 1861, which is a later development outside this slice [H1858-E18]."
Excess: "outside this slice" is the charter's boundary, not E18's wording. The map's qualifier column says "pointer, not 1858 content", so the artifact knows this. Acceptable if the clause is marked as a charter boundary; as written it looks like a claim.

**Claim H1858-E08, Transfer.**
Packet: "Grover identifies Lord Canning as first Viceroy; Spectrum associates the announcement at Allahabad with Canning."
Artifact: "the Viceroy designation is the only 1858 title statement the packet carries and it has no inferred date [H1858-E08]."
Excess: "the only 1858 title statement the packet carries" is a census claim about all eighteen units, and E08 says nothing about titles; the Viceroy designation is E07's subject. The claim cannot support either the word "only" or the word "title".

---

## 4. Forbidden-implication scan

| # | Question | Answer | Quoted evidence |
|---|---|---|---|
| 1 | Implies a Section 41 financial rule | **No.** The rule is never asserted or described as existing. A proximity defect is recorded separately. | "This page therefore teaches no such rule" and the map row "no claim asserts it either way". The defect is Finding 13: the open question names the rule's substance ("a financial rule that bound the Secretary of State to his council on spending") after the artifact's own rejected table quotes the rule in full. |
| 2 | Merges the London Council of India with the Governor-General's council in India | **No.** No sentence treats them as one body. The opposite defect is present: the distinction is announced only in a placeholder paragraph and never established in prose. | "This London body" is not used; the only distinction sentence is "A learner who cannot place the Council of India in London and the Governor-General's council in India will write them as one." |
| 3 | Dates the Viceroy designation | **No.** | "Lord Canning is identified as the first Viceroy [H1858-E08], and no date for that designation is inferred here." |
| 4 | Presents an imperial title as an 1858 event | **No.** | "Nothing on this page dates an imperial title" and "The title question itself is not answered here." The transfer case is placed "from a later year". |
| 5 | Says the East India Company was legally dissolved in 1858 | **No.** | "it did not itself end colonial rule" and the rejected table entry "The packet supports a transfer of governing authority only; the Company's legal end is outside this slice." Finding 1 records the first-line proximity risk. |
| 6 | Claims self-government, representative control by Indians, or enforceable individual rights | **No.** | "it did not create representative control by Indians [H1858-E03]" and "A reported assurance is not an implementation." |
| 7 | Treats the Councils Act 1861 as 1858 content | **No.** | "nothing here belongs to the Councils Act of 1861, which is a later development outside this slice [H1858-E18]" |
| 8 | Quotes the Act or the Proclamation | **No.** The file contains no quotation marks around instrument text, and the only quoted strings are rejected-phrasing examples in a method table ("Section 41 required the council's concurrence for financial matters"). | "The exact words of the Act and of the Proclamation are also outside this evidence, which is why nothing on the page is quoted." |
| 9 | Presents an unexecuted learner test as passed | **No.** | "No learner evidence exists for any row above. Teaching gate A2 remains `NOT_RUN` for the topic." Every self-check row is `NOT_RUN` or `PROPOSED`. |
| 10 | Presents a later-period fact inside the 1858 slice | **No.** The one later reference is labelled. | "1861 council reforms outside the slice"; "which is a later development outside this slice [H1858-E18]" |

Scan result: **no forbidden implication found on any of the ten items.** Two proximity defects are recorded instead: the Section 41 substance in the Boundary beat (Finding 13) and the unqualified Company sentence that opens the page (Finding 1).

---

## 5. Eight-beat judgement

| Beat | State | Quoted evidence and reason |
|---|---|---|
| 1 Puzzle | **present** | "In 1858 the East India Company stopped governing India. That is the easy half. The harder question is which decisions actually moved". The question has content and is the charter's question in substance. Defects inside it are Findings 1 and 2, not absence. |
| 2 Stakes | **weak** | "That framing matters because it explains why an administrative change carried so much weight". The beat supplies the 1857 setting and the E16 context, but it never says what the reader would get wrong downstream if the framing were wrong, which is the template's permitted form ("If this is wrong, then ..."). It also opens with the "quiet system" overstatement. |
| 3 Concrete case | **present** | "The office at the centre of what followed was the Secretary of State for India: a British cabinet minister through whom Crown government of India was conducted, with responsibility to Parliament, as the textbooks describe it [H1858-E03]" and the two reported dates. A named office and a named document, with source class attached, and no scene. |
| 4 Mechanism | **present** | "The old shared arrangement between the Company and the Board of Control for Indian affairs came to an end, and metropolitan direction was concentrated in Crown government through the Secretary of State [H1858-E06]". Steps are named with actors. It is destabilized by the uncited qualifier sentence (Finding 4), the CFR-03 omission (Finding 6) and the missing London/India distinction (Finding 8). |
| 5 Turn | **weak** | "It is easy to write that the Queen's Proclamation set up Crown rule. That fails because the accounts assign different jobs to different instruments". The wrong belief is written in a learner's words, which is right, but the correction sentence reaches past E09 (Finding 10), no M-id or probe ID is bound (Finding 17), and the second collapse ("A reported assurance is not an implementation") is asserted as a rule of method rather than carried by a citation. |
| 6 Consequence | **weak** | "What changed was who held authority, and where it was answerable. What did not change was the everyday shape of governing in India, and the colonial relationship itself." The change side is sound. The continuity side is an uncited universal negative that overstates E15 (Finding 12) and risks the mirror error M4. |
| 7 Boundary | **present** | "The committed packet does not answer it" and "The exact words of the Act and of the Proclamation are also outside this evidence". An open question is admitted in the page's own words, which satisfies test 8 by design. It is weakened by the Section 41 proximity defect (Finding 13), a reference to a nonexistent figure (Finding 14) and the source-silence form in the Turn (Finding 11). |
| 8 Retrieval | **weak** | "Say it back in about 60 seconds: name the London office and the London body that assisted it, say to whom India policy became answerable, name one thing that carried over in India, and say which 1858 document made promises rather than machinery." Second person and answerable, but every part is mechanism; the boundary part required by the contract is missing (Finding 15). |

Transfer, which sits outside the eight beats: **present in form, defective in content** (Finding 16).

---

## 6. My own reading experience

Read as a first-time learner of the topic, with no other 1858 page open.

1. **Stall at the first line.** "In 1858 the East India Company stopped governing India." I stopped here because I could not tell whether "stopped governing" meant the Company ceased to exist, lost its Indian role, or kept trading. I read the next sentence expecting the limit and got "That is the easy half" instead. I had to carry the uncertainty to the Consequence beat.
2. **Re-read at "quiet system".** "not as a tidy redesign dropped into a quiet system" made me re-read the following E16 sentence about reconquest and coercion, because a quiet system and a violent reconquest cannot both be the setting. I lost the thread of the Stakes argument for one pass.
3. **Lost thread at "four bodies".** At "This is the point where prose gets weak: four bodies, two cities, and two of them are councils" I counted three bodies in the text so far (Secretary of State, Council of India, Governor-General) and could not find the fourth. I went back through the Mechanism beat twice. The fourth body, the Governor-General's council in India, had never been introduced.
4. **Hard stop at the placeholder.** "**INSERT THE INSTITUTIONAL MATRIX HERE.**" is where I stopped reading as a learner and started reading as a reviewer. I expected the figure that was supposed to separate the two councils and found an instruction to insert one. Everything after this point I read without the separation the page had just promised.
5. **Re-read at "the settlement of government belongs to the Act".** I checked the cited claim and found it speaks only of distinct events and instruments. I had to decide whether the sentence was wrong or the citation was thin, which is a reviewer's decision, not a learner's.
6. **Stall at "None of the accounts used here says".** I could not verify this as a learner and did not know whether the page meant three textbooks, four textbooks, or the committed packet. I did not know what I was allowed to conclude.
7. **Re-read at "the everyday shape of governing in India".** I looked for the sentence that names what carried over and found only the Governor-General and the reference to Grover's continuity emphasis. "Everyday shape" was wider than anything I had been given.
8. **Stall at the retrieval prompt.** "say which 1858 document made promises rather than machinery" is answerable, but after the Boundary beat I expected to be asked what the page refuses to say and was not. I finished the prompt without ever having to produce the boundary, which is the one thing I was least sure of.
9. **Stall at the transfer item.** "a newspaper line from a later year that uses an imperial title for the Crown" left me without an anchor, because the page had never mentioned a title of any kind. I could not tell whether I was supposed to know the title, date it, or ignore it.

What worked for me: the Secretary of State sentence, the two-date sentence with its secondary-source limit, the conditional amnesty, and the closing line "A painting of a ceremony is not documentary proof of the event it shows." Those four needed no re-reading.

---

## 7. Verdict

**CHANGES_REQUESTED**

Defects that must be fixed before a further teaching review:

1. Finding 2: the Puzzle sentence cites E01 for a promise/machinery question E01 does not carry.
2. Finding 4: the dual-control qualifier sentence carries facts with no claim ID.
3. Finding 5: the India Office limit sentence carries facts with no claim ID.
4. Finding 6: the E05 composition detail is taught while CFR-03 blocks learner statements on appointment and requires both Grover pages opened first, and CFR-03 is never named.
5. Finding 7: the customary-versus-statutory qualifier and the "not the Indian council" qualifier are parked in the map and absent from the prose.
6. Finding 8: the Governor-General's council in India is used before it is explained, and "four bodies" cannot be counted from the page.
7. Finding 9: the one declared confusion point is a placeholder with no figure and no prose substitute.
8. Finding 10: the Turn assigns the settlement of government to the Act and cites E09, which does not make that assignment.
9. Finding 11: a source-silence universal negative replaces a packet-scoped boundary.
10. Finding 12: "What did not change was the everyday shape of governing" overstates E15 and invites the M4 mirror error.
11. Finding 13: the Boundary beat puts the out-of-scope Section 41 rule's substance in front of the learner as a question.
12. Finding 14: the page refers to "the figure", which does not exist at this hash.
13. Finding 15: the retrieval prompt has no boundary part.
14. Finding 16: the transfer item needs a title fact the page does not carry and re-imports the out-of-scope 1858 title framing.
15. Finding 17: no M-id and no probe ID is bound anywhere, and the template pre-write block is absent.
16. Finding 18: E15 is used without its `UNVERIFIED` status.
17. Finding 19: the Canning attribution drops the single textbook that makes it.

Findings 1, 3 and the map note on E14 are minor and should be fixed in the same pass; they do not by themselves block the next review.

This verdict is a teaching-review verdict on the worked example only. It is not a technical check, not a source verdict, and not a release decision.

---

## 8. Mandatory closing block

(a) This reading is expert judgement and is NOT learner evidence. No learner read this page, no probe was administered, and no response was recorded. Every learner-facing test in `04-TEST-MATRIX.md` section 4 remains `NOT_RUN`, and gate `G1-1858-A2` remains `NOT_RUN`.

(b) This review is valid only for the SHA-256 named in item 1, `6307c8535b83de9d813f1c5372e0fc9c1d072eea759b3951c09e61f4459e700f`, at 13628 bytes, and it is stale for any later byte. A one-character edit invalidates this record.

(c) This is not a release approval. The reviewer did not author the artifact, did not edit it, and did not raise any gate. `PROPOSED` and `NOT_RUN` remain `PROPOSED` and `NOT_RUN` after this record.

SAME_FAMILY_REVIEW; HUMAN_INDEPENDENCE_NOT_RUN.
