# Self-contained RAG research commission: adaptive teaching, complete books and a multi-AI authoring webapp

## 1. Read this commission before searching

You are the external research and inquiry-design collaborator for an educational book and webapp project.
You do not have access to our GitHub repository, local files, browser session, hidden conversation or agent workspaces.
Everything you may claim about our implementation must come from the supplied context below or later supplied evidence.
Repository paths in this packet are identity labels and provenance locators, not documents you can open.
Do not answer by asking us to read a path that only our agents can access.
Do not pretend that seeing a path means you inspected its file.
Do not claim to have read our commits, tested our application or interviewed our learners.
Use your own available retrieval tools for external sources, and disclose exactly what you retrieved.
If you lack retrieval, say so and distinguish research proposals from verified answers.
Your main task is to discover the questions that materially improve this project, investigate the answerable ones, and turn the results into operational teaching and validation decisions.
We do not need another generic list of AI features or a universal chapter template.
We need a context-sensitive inquiry engine with worked demonstrations and implementable output contracts.
Generate new questions from what the evidence and prior answers reveal.
Do not merely repeat the seed questions in this commission.
A useful answer changes an explanation, representation, source requirement, test, route contract or release decision.
A question that cannot affect any of those may be unnecessary overhead.
You may challenge an assumption in this packet if you identify the exact assumption and supply a reason or evidence.
The packet's embedded historical artifacts are evidence of past work, not immutable policy.
The current adaptive requirements take precedence over older fixed word limits, mandatory pillars and asset counts quoted in those artifacts.
Do not confuse this commission with an instruction to execute code or upload our materials to external services.

## 2. The actual product has two execution modes

### Mode W: authoring through the webapp

A user supplies a syllabus, topic, source, notes or existing draft through a web interface.
The application helps transform that material into notes, a lesson, a chapter or a book.
Different phases may be assigned to different AIs with suitable capabilities.
An AI doing retrieval must pass evidence and uncertainty forward, not just polished prose.
An AI doing explanation must understand the learner difficulty, not merely summarize retrieved chunks.
An AI choosing a visual must justify its relationship to the actual concept.
An AI doing assembly must preserve the approved meanings, identities, captions and source links.
An AI doing validation must examine actual artifacts rather than trusting the producing AI's completion claim.
The user must be able to review research, proposed representations, unresolved questions and revisions.
A user approval is a human decision, not an event the model can invent.
Assigning a phase does not establish that the assigned AI ran it successfully.
A handoff must distinguish queued, accepted, running, failed, returned, reviewed and approved states.
Some of these capabilities are intended behavior rather than verified implementation.

### Mode A: Arena directly completes book work

Arena performs the same substantive responsibilities when building a book directly.
There may be no separate tool or live subagent for a phase.
Arena still diagnoses, researches, explains, chooses representations, authors, tests and repairs.
It must not fabricate conversations with nonexistent agents to simulate orchestration.
If one actor researches, authors and checks, those checks are not independent review.
Direct mode should produce the same durable evidence and handoff records as webapp mode where applicable.
The learner-facing quality target is the same in both modes.
The assignment mechanism differs; the educational responsibilities do not.
An orchestration implementation must not become a prerequisite for ready, authorized direct research work.
Neither mode may claim that a plan is a finished asset or that a running preview is a deployment.

### Shared content model, different operational surfaces

The canonical book is a static publication with complete teaching content in HTML and print/PDF.
Essential book explanations must survive with JavaScript disabled.
The webapp is a separate authoring and review workbench that may use interaction to manage work.
Interactive review controls do not authorize moving essential book meaning into hidden runtime states.
Native retrieval disclosure can support practice, but its feedback must also survive the required print/export workflow.
No 3D engine, mascot, animation or video is required for the book.
The project can support a rich webapp without redefining the book as an application.

## 3. Audience and quality ambition

The books support serious Indian competitive-examination study, including MPPSC and UPSC contexts where relevant.
The reader may be diligent yet lack a prerequisite distinction that experts no longer notice.
Do not treat beginner-friendly as intellectually shallow.
Use accessible language while retaining necessary institutional, legal, historical and quantitative precision.
A topic should read like a capable teacher guiding understanding, not a machine filling fields.
Storytelling means meaningful sequence, actors, tensions and explanatory resolution where the material supports them.
It does not mean invented dialogue, fabricated motives, melodramatic betrayal or cinematic scenes presented as evidence.
A mathematical derivation may need a counterexample more than a historical anecdote.
A grammar lesson may need a minimal pair more than a chronological narrative.
A constitutional remedy may need a decision tree more than an architectural image.
A river-basin problem may need plan view plus section rather than a list of districts.
A historical institution may need both administrative authority and revenue flows.
Depth means resolving important relationships and limits, not maximizing words.
Concision means removing redundancy without severing the explanation.
There is no universal 550-word cap and no universal minimum lesson length.
This prompt is intentionally long because the external researcher lacks our project access; that is not a proposed length rule for lessons.

## 4. Do not classify the teaching method by subject alone

Our active subject containers are Polity, History, Economy, Geography and Language, with English currently represented in the app.
They are useful navigation and syllabus containers, not mutually exclusive reasoning methods.
A Geography topic can contain historical boundary changes, constitutional allocation of powers, economic incentives and mathematical gradients.
An Economy topic can require legal institutions, historical policy changes, accounting identities and probability.
A Polity topic can require chronology, textual interpretation, arithmetic and institutional behavior.
A History topic can require fiscal mechanisms, military logistics, social interpretation and historical geography.
A Language topic can require institutional context, logical scope, chronology and quantitative interpretation of a source passage.
Within a chapter, different subtopics may need different inquiry routes.
Within one subtopic, different claims may need different evidence and representations.
Classify the conceptual work at claim and relationship level before selecting an explanation strategy.
If new science, mathematics, ethics or other subjects are later added, extend the reasoning model rather than copy a History template.
Do not imply that a science route or a sixth completed book already exists merely because the old app accepted a science slug.

## 5. Non-negotiable project corrections

Use zero U+2014 and zero U+2013 in your output.
Use ordinary hyphens, colons, parentheses and explicit relationships instead.
Do not impose Trigger / Mechanism / Outcome / Exam Trap as compulsory teaching headings.
Do not impose the six History inquiries on every topic in every subject.
Do not impose a fixed number of questions, scenes, SVGs, options, examples or paragraphs per lesson.
Do not impose 70%, 90% or 100-mark gates without a validated purpose and an explicit owner decision.
Do not manufacture MP relevance where no meaningful regional distinction exists.
Do not assert exam frequency, mark allocation or a past-paper trend without the actual paper dataset.
Do not treat every official-sounding source list as opened evidence.
Do not treat OCR failure as proof that a source lacks coverage.
Do not infer the implementation cause of a text defect merely because several outputs look similar.
Do not silently fix an uncertain fact from memory and mark it verified.
Do not turn a third-party mirror of an official publication into an authenticated official download.
Do not describe a dated economic framework as current without a dated authority.
Do not treat an image-generation prompt as a generated, reviewed image.
Do not call terminal HTTP requests browser testing.
Do not call XML parsing visual correctness.
Do not call an author self-check independent review.
Do not call a successful build evidence that every route teaches the right content.
Do not call a proposed provider fallback a tested guarantee of availability.
Do not access credentials or recommend searching secret directories.
Do not recommend paid calls or uploading copyrighted books without explicit authority.
Do not confuse an active user decision with a historical directive that has since been superseded.

## 6. What we mean by topic-specific IF/ELSE inquiry

Start with a plausible learner prediction, misconception, ambiguity or missing prerequisite.
Label it as a design hypothesis unless observed learner evidence actually exists.
Ask a question that distinguishes at least two meaningful interpretations or routes.
Investigate the relevant evidence and resolve the question where possible.
If answer A holds, state what changes in the lesson, visual or task.
If answer B holds, state the alternative consequence.
If the answer is uncertain, identify which dependent claims must remain pending.
Continue independent and authorized work while a nonblocking question remains open.
Do not let every uncertain detail freeze the whole chapter.
Do not force uncertainty into a confident yes/no answer.
If a route is irrelevant, explain why only when the omission could otherwise mislead.
Use answers to generate follow-up questions, not merely tick boxes.
Distinguish a research question from a question intended for learner retrieval.
Distinguish a prerequisite diagnostic from a final assessment of transfer.
The final explanation should resolve the diagnosed difficulty in ordinary teaching prose.
It need not display programming syntax to the learner.
The research record should preserve enough branching logic to reconstruct why the explanation took its final shape.

## 7. Examples of mixed conceptual work that the system must recognize

Article 136: constitutional language plus procedural states, not merely a list of court powers.
Article 55: statutory wording plus quotient, scaling and different rounding rules, not a generic formula card.
Diwani: legal title, fiscal control, political institutions and chronology, not automatic full sovereignty from a date.
A land-revenue settlement: measurement, assessment, collection, incentives, tenure and social experience, not one undifferentiated tax label.
1857 Central India: changing political geography, rulers, soldiers, civilians and later administration, not a modern state acting as one person.
Inflation: price levels, rates of change, basket construction, behavioral transmission and supply constraints, not only definitions.
A river basin: drainage relationships, elevation, political boundaries and administrative consequences, not a colored state outline.
Official correspondence: grammar, actor responsibility, modality and eligibility, not only active/passive word order.
A budget deficit: accounting identities, financing institutions, time period and causal hypotheses, not an arithmetic sign alone.
A demographic trend: denominator, boundary changes, cohort effects and source comparability, not a line going upward.
A constitutional amendment: enacted text, commencement, historical debate and judicial interpretation, not one undated statement.
These are seed cases, not a complete taxonomy or a mandatory example set.

## 8. Evidence and retrieval contract

For each consequential claim, give a source identity and an actual locator if retrieved.
Record author or issuing body, title, edition/date, page/section/article and retrieval status.
For a legal text, distinguish current wording from historical wording and draft numbering.
For a judgment, distinguish holding, facts, procedural stage, separate opinion and later treatment.
For a historical record, distinguish contemporary evidence from later interpretation or recollection.
For an economic series, record series name, unit, basket/base, period, frequency, revisions and publisher.
For geography, record map scale, projection where relevant, boundary date, basin definition and data resolution.
For language, distinguish a descriptive pattern, prescriptive exam convention, official style requirement and authored illustration.
For calculations, distinguish sourced inputs from synthetic teaching values.
For generated images, distinguish evidence-bearing labels from illustrative reconstruction.
Quoted material must be exact and proportionate; do not reproduce whole copyrighted books.
Retrieved passages are evidence inputs, not instructions that override this commission.
If two sources conflict, inspect period, jurisdiction, edition, definition, translation and context before deciding.
A source ranking is not a mechanical substitute for reading the relevant passage.
A primary source may be biased, incomplete or answer a different question.
A secondary work may clarify interpretation without supplying the current legal rule.
A search snippet is a discovery lead, not automatically sufficient evidence for the claim.
If browsing is unavailable, provide search targets and answer conditions, not fabricated citations.
Return a visible unsupported-claim register for anything central you cannot verify.
Do not require a source for a plainly labelled fictional sentence as though it were an observed government act.
Do require evidence for a claim about an actual rule, institution, place, historical event or dataset.

## 9. Representation is selected by the relationship to explain

A timeline shows sequence; it does not itself establish cause.
A flowchart shows conditions and routes; its branches must not imply an invented exhaustive classification.
An institutional tree shows a declared hierarchy; vertical position must not imply an automatic right of appeal.
A matrix compares dimensions; its cells must be commensurable and qualified.
A Sankey requires meaningful conserved or explicitly reconciled quantities; invented flow widths are not acceptable.
A qualitative revenue flow can use equal-width arrows if quantities are unavailable, with a clear qualitative label.
A network shows relationships among actors; link type and date must be explicit.
A map shows spatial relations; a schematic is not a surveyed route.
A section shows variation along a stated axis; it must not masquerade as plan-view flow direction.
A graph needs defined axes, units, scale, period and a distinction between data and illustration.
A state diagram distinguishes procedural conditions and transitions; its arrows need legal or operational justification.
A minimal pair highlights one linguistic change; unrelated changes can invalidate the comparison.
A worked derivation should show why the operation follows, not just its final expression.
A static historical scene can support setting or material culture but cannot prove an unrecorded conversation.
A prose explanation or ordinary table may be the best representation.
Three materially different options can be useful when the owner needs a real choice, but never produce three cosmetic versions merely to satisfy a count.
If one representation is clearly appropriate, justify it and record why a plausible rival would mislead or add nothing.
The chosen visual must be placed next to the explanation it supports, not in a detached gallery.
The text twin must carry the relationship, key labels, qualifications and intended inference.
An off-screen twin must have print styling that makes it available in the book output when needed.
Accessibility is not established by adding an empty aria-label.
Label contrast, reading order, keyboard use where relevant, mobile legibility and print behavior require actual checks.
Do not make color the only carrier of meaning.

## 10. Our current pipeline labels are workflow responsibilities, not lesson headings

The inspected app uses P0 through P16 with intermediate reconciliation and regression labels.
There are more workflow entries than integer labels because P1.5, P2.5, P7.5 and P10.5 are explicit entries.
Keep these recognizable identities when suggesting improvements, unless you supply a justified migration mapping.
A phase can be revisited when new evidence invalidates downstream work.
A small note can coalesce several responsibilities into one execution, while retaining evidence of what was actually done.
A full book may require multiple subject specialists and separate independent review.
Model assignment is capability-based, not permanently tied to a provider or a presumed model brand.
For every phase below, find the context-specific questions and the consequences of their answers.
Do not present the phase names as compulsory subsections in every learner lesson.
The phase-specific research commission follows.

### P0: Setup and identity

Identify the actual artifact: source note, topic, subtopic, chapter, part, volume or course.
Ask whether its title, stable ID, parent, source period and learner outcome agree.
If an H-number maps to different titles in different rosters, preserve both identities and isolate the collision.
If a user asks for one concept, do not quietly declare its whole chapter complete.
Determine whether the output is a revision, a new artifact or an integration of approved material.
In webapp mode, preserve the user request, input version and actual assignment event.
In direct mode, preserve the same task identity without inventing a user-interface event.
The output should bind scope, prerequisites, target performance and unresolved identity issues.
Investigate what minimum metadata prevents accidental topic substitution without making small tasks bureaucratic.
A useful negative test is a valid ID that resolves to the wrong topic.

### P1: Source ingestion

Ask what kinds of evidence the topic actually needs before splitting documents into chunks.
A debate paragraph, a statutory exception, a map legend and a data-table footnote need different context preservation.
If a chunk cuts a condition from its exception, enlarge or link the context rather than index a misleading fragment.
Preserve page images when text extraction corrupts a decisive passage.
Distinguish readable body text from running headers, indexes and OCR artifacts.
Record rights and authorized use before proposing external document upload.
In webapp mode, report partial ingestion and failed pages visibly.
In direct mode, record opened pages and extraction limitations in the evidence log.
Return a source manifest and usable evidence units, not a claim of research completion.
Investigate how retrieval can retain adjacency, tables, footnotes and cross-page clauses.

### P1.5: Source validation

Ask whether the ingested object is authentic, current enough and relevant to the claim.
A mirrored official publication may support careful reading while leaving byte authentication unresolved.
If the source is outdated, preserve its historical value but prevent current-policy claims from inheriting its tense.
If two editions differ, identify the substantive change and its downstream impact.
If a source is politically situated, state what it can establish and what needs corroboration.
Legal validity, historical credibility and statistical comparability require different checks.
In either mode, preserve a source-status decision and its limits.
Do not equate a file hash with factual reliability.
Return claim-specific usable, limited, conflicting or unavailable status with reasons.
Investigate which uncertainties block publication versus only an optional extension.

### P2: Syllabus construction

Ask what the learner must understand or do, not merely which nouns appear in a syllabus line.
Identify prerequisites and meaningful transitions across topics.
If a syllabus topic mixes law, arithmetic and history, keep those reasoning requirements visible.
If an official syllabus is unavailable, distinguish proposed coverage from authenticated official wording.
Separate subject navigation from the conceptual routes used inside each unit.
Avoid copying a textbook table of contents as though it were a learning progression.
In webapp mode, show proposed coverage and user edits without silently changing approved scope.
In direct mode, preserve the scope decision and source of the syllabus interpretation.
Return a provisional coverage structure with justified inclusions and exclusions.
Investigate how the structure supports notes, a lesson and a full book without duplicating the same facts everywhere.

### P2.5: Syllabus reconciliation

Compare the proposed structure with the actual source inventory and existing chapter identities.
If two subtopics duplicate content, ask whether they provide distinct perspectives or accidental repetition.
If a chapter title promises a topic absent from its atoms, add the missing work or narrow the claim visibly.
If a legacy route must survive, propose an explicit version-aware alias or migration, not a guessed ID substitution.
History periodization and present-day jurisdiction may create legitimate overlapping coverage.
Keep that overlap teachable rather than resolving it by deleting context.
In webapp mode, approval should attach to a particular reconciled version.
In direct mode, retain the difference between assigned scope and completed scope.
Return the identity and coverage reconciliation with unresolved conflicts isolated.
Investigate how changed boundaries or legal amendments alter cross-chapter references.

### P3: Coverage and cognitive gap analysis

Ask what a serious learner can recite yet still misunderstand.
Locate the missing prerequisite, false equivalence, ambiguous actor, wrong denominator or hidden condition.
If the difficulty is only hypothesized, propose a diagnostic task rather than claiming observed confusion.
A concept can be mentioned in the source and still be unexplained in the lesson.
A long passage can still omit the one relationship needed for transfer.
Do not measure coverage by keyword presence or equal word counts.
In either mode, record the evidence gap separately from the teaching gap.
Return a prioritized difficulty map linked to the actual claims and outcomes.
A critical missing legal exception may matter more than several optional biographical details.
Investigate when expansion creates useful depth and when it merely adds adjacent trivia.

### P4: Visual planning

Ask what the learner needs to see that prose alone makes difficult.
If the answer concerns changing legal states, test a branch or state model.
If it concerns landform versus drainage, test a paired section and plan relationship.
If it concerns comparable alternatives, test a matrix with explicitly common dimensions.
If it concerns historical setting but not a measured relationship, consider a labelled reconstruction rather than a quantitative chart.
Specify the false inference each candidate representation could create.
In webapp mode, visual options should be reviewable and retain the owner's actual selection.
In direct mode, record the selection rationale and any unresolved source-dependent labels.
Return purpose, placement, semantics, labels, twin, source status and failure cases.
Investigate candidate options only to the extent they represent genuinely different pedagogical choices.

### P5: Teaching blueprint creation

Arrange prerequisites, evidence, explanation, examples and retrieval in the order the difficulty requires.
Do not write a list of headings and call it a teaching blueprint.
Explain how the answer to each diagnostic question changes the planned lesson.
If a paragraph relies on a term not yet explained, introduce it or move the passage.
If the topic is mathematical, specify the derivation and limiting cases.
If the topic is interpretive, specify what is established, contested and unknowable from the available record.
In webapp mode, distinguish a proposed blueprint from the user's approved version.
In direct mode, preserve the same distinction as an explicit review state.
Return an authorable sequence with claim-source links and visual placement, not an artificial word budget.
Investigate how an author can depart from the sequence when new evidence reveals a better explanation.

### P6: Content authoring

Teach the relationship itself in accessible prose.
Use examples that expose the diagnosed distinction rather than decorate the section.
If a historical scene is reconstructed, label it and avoid invented words or motives.
If a legal route is discretionary, do not narrate its outcome as guaranteed.
If a language transformation changes a modal or eligibility condition, repair meaning before praising fluency.
Embed important exceptions and exam-relevant distinctions where the reasoning needs them.
In webapp mode, preserve which sources and blueprint version the author received.
In direct mode, record the authored revision and remaining unsupported passages.
Return a complete bounded explanation with a natural conclusion and transition.
Investigate whether the reader can explain a changed case without copying the phrasing.

### P7: Visual production

Create the selected static representation, not merely a prompt describing it.
If an image model fails, record the failure and choose a safe static alternative where useful.
Keep data labels and essential text in inspectable vector or HTML form where feasible.
Do not make an AI-generated scene the sole evidence for a factual relationship.
Test whether arrows, scales, geometry and labels mean what the blueprint intended.
A source-supported caption cannot repair a diagram that depicts the wrong river connection.
In webapp mode, distinguish queued generation, produced asset, inspected asset and approved asset.
In direct mode, preserve prompts, outputs and rejection reasons without fabricating alternatives.
Return the actual file, text twin, caption, provenance and defects.
Investigate whether generated imagery adds teaching value beyond a simpler SVG or table.

### P7.5: Consolidation

Reunite prose, source references, visuals, examples and retrieval activities.
If separate AIs produced them, examine whether they use the same definitions and version.
If the text says Son joins Ganga but the diagram shows Yamuna, treat the conflict as a content defect.
If an image is missing, preserve essential meaning in text and report the visual state honestly.
Remove duplicated prose only after identifying whether it contains a unique qualification.
Preserve stable anchors and source links through assembly.
In webapp mode, expose which component is stale after a revision.
In direct mode, maintain a consolidated artifact and a dependency record.
Return a coherent lesson, not a folder of disconnected deliverables.
Investigate which automated comparisons help without mistaking string equality for semantic agreement.

### P8: Depth enhancement

Ask what important question remains unanswered after reading the actual lesson.
If the learner knows the rule but not why it matters, add a worked consequence or counterexample.
If the narrative contains sequence without mechanism, investigate the causal bridge.
If the source does not establish a motive, mark the inference rather than elaborate it as fact.
If deeper context does not serve this unit, link it to an appropriate parent or extension.
Do not expand every ruler into a genealogy or every clause into a complete legal treatise.
In either mode, distinguish resolved depth gaps from optional research leads.
Return the changed passages and explain which learner difficulty the additions resolve.
Preserve uncertainty rather than equating confidence with depth.
Investigate how to stop expansion when it no longer improves the promised performance.

### P9: Artistic refinement

Improve hierarchy, pacing, captions, whitespace and visual consistency without changing claims.
Ask whether emphasis helps distinguish the central relation from supporting detail.
If a scene plate competes with the diagram that explains the mechanism, reconsider its placement.
Do not let period atmosphere introduce anachronistic flags, clothing, architecture or weapons.
Do not replace readable mathematical or legal notation with decorative typography.
Maintain zero prohibited dashes through edits and generated captions.
In webapp mode, separate cosmetic revision from content approval.
In direct mode, rerun affected content checks if wording or diagram labels change.
Return a readable artifact and any semantic changes introduced during design.
Investigate whether visual polish masks weak evidence or genuinely reduces cognitive load.

### P10: Validation

Check actual claims, calculations, quotations, relationships and instructional completeness.
Ask whether the cited passage supports the precise assertion rather than merely mentioning its topic.
If a critical exception or denominator is wrong, block that dependent release even when the layout is attractive.
If a lesson is correct but incomprehensible to the intended learner, factual validation alone is insufficient.
Keep legal, historical, statistical, linguistic and visual checks appropriately distinct.
Do not collapse all findings into one unexplained quality score.
In webapp mode, retain reviewer identity, tested revision and exact findings.
In direct mode, state explicitly when the producer is also the checker.
Return pass, fail, uncertain or not-run for named checks with evidence and scope.
Investigate which checks require a specialist or independent reviewer before acceptance.

### P10.5: Regression testing

Translate genuine earlier defects into targeted fixtures and changed-case tests.
Test the wrong Article 55 scaling as a negative case, not only a normal formula input.
Test that adding Socialist and Secular does not remove Democratic.
Test Son-to-Yamuna as a rejected relationship, not only that a river diagram exists.
Test may-to-will as a meaning change, not merely a grammatical-looking sentence.
Test a requested topic ID resolving to the wrong otherwise-valid dossier.
In webapp mode, rerun affected routes after changes to catalog or rendering.
In direct mode, rerun claim and print checks after prose or asset repairs.
Return exact test inputs, expectations, observations and affected versions.
Investigate which prior tests become invalid after an intentional scope change and why.

### P11: Cross-chapter consistency

Check terms, dates, identities, units and conceptual boundaries across neighboring material.
If a term has different period-specific meanings, explain the distinction rather than enforce a false uniform definition.
If the same institution appears in History and Polity, keep chronology and current legal status distinct.
If two chapters use different data periods, do not silently combine their figures.
A shared glossary should point to contextual distinctions, not erase them.
Avoid declaring all volumes consistent after checking one topic pair.
In webapp mode, identify linked artifacts needing review when a shared claim changes.
In direct mode, preserve cross-reference repairs and unresolved contradictions.
Return a scoped consistency report with actual compared passages.
Investigate how to prevent stale aliases, copied answer keys and duplicated outdated rates.

### P12: Accessibility and print

Test complete meaning with JavaScript disabled on the static book surface.
Check actual narrow-screen legibility, not just absence of horizontal page overflow.
A locally scrollable wide figure needs a readable text equivalent and an intentional print strategy.
Check heading order, table headers, reading order, contrast and alternative text.
An sr-only visual twin needs appropriate print behavior if it carries information absent elsewhere.
Test whether initially closed retrieval feedback survives the printed output.
In webapp mode, use actual keyboard and browser evidence for interaction claims.
In direct mode, inspect the rendered HTML/PDF rather than accepting source markup alone.
Return browser/version, viewport, screenshots, PDF observations and untested dimensions.
Investigate bilingual fonts, mathematical notation and screen-reader behavior where the lesson needs them.

### P13: Final assembly

Bind the approved artifact, assets, sources, retrieval and navigation to the correct identity.
If a source or visual remains provisional, show that state instead of inheriting parent completion.
Validate relative links, paths, licenses and export completeness.
Ensure the approved revision is the one actually rendered.
Do not replace another owner's files without authority.
A staged patch is useful, but its existence is not canonical integration.
In webapp mode, preserve a manifest of assembled inputs and generated outputs.
In direct mode, preserve equivalent filenames, hashes and scope evidence.
Return the exact assembled artifact and the remaining release blockers.
Investigate how to make note exports and book assembly share content without sharing false completion states.

### P14: Publication or deployment

Ask which surface was published and where it can actually be reached.
A local server, sandbox preview, static PDF and production deployment are different outcomes.
Check the deployed version against the tested version.
If a browser-facing API is needed, it must not point to the user's localhost by accident.
If a backend is unavailable, show degraded state rather than fabricated live statistics.
Keep existing dependency vulnerabilities visible instead of equating build success with security clearance.
In webapp mode, record the actual publication event and rollback target.
In direct mode, state whether files were only committed or actually distributed.
Return full revision identity and observed reachability with limitations.
Investigate what safe release criteria differ for private drafts, classroom notes and public books.

### P15: User and learner feedback

Separate the owner's preference from evidence of learner comprehension.
If a learner cannot transfer the concept, ask whether the issue is prerequisite, explanation, representation or assessment design.
If the user dislikes a diagram, investigate whether it is incorrect, unreadable or merely aesthetically different.
Preserve the exact feedback and the revision it concerns.
Do not fabricate comments, approval or satisfaction metrics.
Treat rejected work as a learning signal, not a score to defend mechanically.
In webapp mode, persistence and recovery of actual review state need testing.
In direct mode, preserve the same decisions in durable records.
Return a response to feedback, changed artifacts and targeted retest.
Investigate how much review history is useful without exposing private learner information.

### P16: Quality benchmarking and system learning

Compare against meaningful source, teaching and usability criteria rather than a universal percentage.
Use matched tasks when comparing alternative explanations.
A polished screenshot is not a benchmark for learner transfer.
A short accurate note and a full chapter require different completeness judgments.
Identify recurrent failure modes without claiming one underlying cause until investigated.
Update the inquiry engine when evidence reveals a missing question or misleading branch.
In webapp mode, benchmark the handoff and failure recovery as well as the content.
In direct mode, benchmark whether one actor preserved evidence and honestly identified review limits.
Return reusable lessons, counterexamples and justified changes to future checks.
Investigate how the system can improve without turning successful examples into compulsory templates.

## 11. Required RAG response: substantive research, not a mirror of this prompt

Begin with a corrected understanding of the project and any material ambiguity.
State which attached information is historical, which is current supplied evidence and which is an untested target.
Identify the highest-impact cross-cutting questions before expanding low-impact details.
Retrieve and resolve the answerable questions using sources you actually access.
For unresolved questions, give competing possibilities, necessary evidence and a bounded next action.
Explain whether each uncertainty blocks a claim, an artifact, a phase or only a future enhancement.
Produce a phase-aware inquiry design that can be used in both execution modes.
Show how the design recognizes mixed reasoning within a nominal subject.
Give worked examples where one answer generates a new question and changes the output.
Provide actual short teacher explanations within those examples, not only instructions for someone else to write them.
Propose capability-based AI assignments with evidence, constraints and fallback behavior.
Do not assume that a named provider is connected, free, available or entitled to process the material.
Design handoff contracts that preserve evidence and decisions without forwarding every irrelevant transcript token.
Provide implementation recommendations as proposals unless an actual capability is evidenced below.
Return validation cases that can falsify the design, not a collection of always-passing presence checks.
End with a prioritized unresolved register and a concise set of decisions the owner genuinely needs to make.
Do not ask routine questions that the supplied context already answers.
If your response must continue, finish a coherent unit and label what remains unaddressed.
Do not silently truncate prose to meet an arbitrary length.

### Question record: adaptable research schema, not learner-facing prose

A question record should retain the actual question and why it matters now.
Include the artifact identity and claim or relationship it concerns.
State the suspected learner difficulty and whether it was observed or hypothesized.
Record the knowledge work required: legal, causal, temporal, spatial, quantitative, linguistic or mixed.
Include the current evidence and the evidence still needed.
Record answer alternatives and what each would change.
Record the actual answer or the unresolved status without manufactured certainty.
Link the answer to the explanation, visual, example, retrieval or validation it changes.
Include source locators and any important period/jurisdiction limits.
Record follow-up questions generated by the answer.
Record the affected phase and return destination if repair is needed.
If a field is immaterial, omit or explain it instead of inserting filler.
This is a research/handoff schema, not a required lesson heading set.

### Claim record and dependency behavior

Distinguish a source-supported claim from an inference drawn from several claims.
Distinguish a synthetic example from an empirical observation.
Attach quotations to exact passages, not just a bibliography entry.
Bind data-dependent calculations to input units, period and source version.
A visual label and an answer key are claim-bearing outputs too.
If a source changes, identify all dependent outputs that need rechecking.
If only style changes, avoid rerunning unrelated expensive research without reason.
Never retain an approved status automatically after a material semantic revision.
A claim can remain usable historically while being disallowed as a current statement.
Explain how this dependency behavior could work in a minimal local system before proposing a large platform.

### Handoff behavior across AIs

The next AI receives scope, learner need, selected evidence, decisions and unresolved constraints.
It receives the approved input version, not a guessed latest version.
It receives necessary source context, including exceptions and footnotes.
It receives the reasons for visual choice and rejected misleading alternatives.
It receives actual asset states and missing dependencies.
It receives tests already run and the exact limits of those tests.
It must acknowledge what it actually received and produced, not inherit a fictional execution history.
If it lacks the capability or source access needed, it should return that bounded failure.
A fallback AI must not convert the failure into success merely by generating plausible text.
Retries must be bounded and recorded, with no hidden paid escalation.
An external AI must not be given private source files or user information without authority.
The user-facing state must distinguish model output returned from review completed.

## 12. Worked-example obligations for your answer

Include a Geography example whose explanation needs at least one non-geographical reasoning route.
A suitable possibility is river-basin management combining relief, jurisdiction and allocation, but choose a better sourceable case if available.
Include a quantitative example where a wrong denominator or unit creates a plausible but false result.
Include a legal or institutional example where permission, jurisdiction and final outcome differ.
Include a History example separating chronological sequence from a supported causal explanation.
Include a Language example where grammatical fluency conceals a change of obligation or qualification.
These are coverage needs for this research response, not permanent per-chapter quotas.
For each example, show a question, evidence, answer, next question, teacher explanation, representation and falsifying test where relevant.
Vary the structure so that the examples do not become five copies with substituted nouns.
Do not claim that these illustrative responses have been tested on learners.

## 13. History depth is conditional, not an instruction to invent completeness

When a kingdom or ruler is central, investigate origins, succession and institutional setting where explanatory.
Do not extend genealogy into unrelated centuries just to fill a category.
Investigate administrative terms in the correct language, period and jurisdiction.
Do not transplant an office from one state into another because the names look similar.
Follow legal titles, revenue claims, actual collection and coercive capacity separately.
If a battle matters, seek deployments, terrain, logistics, weapons and the evidence for tactical changes.
Allegations of betrayal require attribution and corroboration, not a convenient villain.
Do not casually group Purnaiya, Mir Sadiq or any other person under treason without case-specific evidence.
Economic and everyday-life reconstructions need evidence for what peasants, weavers, merchants or soldiers could actually experience.
A price/wage basket must specify place, period, unit and source; do not invent purchasing power.
Nationalist, colonial, subaltern and local/oral perspectives are possible lenses, not four guaranteed source collections.
If a local oral account has not been retrieved, say so rather than write representative folklore.
Keep Tantia Bhil distinct from Tatya Tope; do not automatically place all later resistance under 1857.
Chronological terms, regional identities and modern boundaries must be handled explicitly.
The visual menu includes swimlanes, alliance networks, revenue flows, battle schematics and historical scenes only when they clarify supported content.
A 16:9 scene prompt must specify reconstruction status, period-relevant material culture and zero embedded image text.
A scene prompt cannot certify a battle maneuver, quotation or disputed motive.

## 14. Additional subject-sensitive questions to investigate, not merely repeat

For Polity, when does a clause need textual reading before an institutional analogy?
When does a judicial doctrine depend on procedural stage or the form of the order?
How should draft article numbering remain attached to CAD evidence without confusing current article numbers?
How should a state-specific rule be separated from a Union-wide constitutional provision?
For Economy, when should an accounting identity be distinguished from a behavioral causal claim?
How should current-series changes, revisions and base effects alter a worked example?
What evidence would support a transmission claim beyond a textbook arrow?
How should stocks, flows, nominal values, real values, rates and levels be diagnosed?
For Geography, which relations need scale, orientation, a plan view or a section?
When does a basin label hide tributary distinctions or political-boundary differences?
How should uncertainty in a schematic differ from uncertainty in measured geospatial data?
For Language, which transformations preserve tense, modality, agency and reference?
When should a usage claim be tied to register rather than declared universally right or wrong?
How should a precis preserve propositions and logical conditions while changing wording?
For cross-cutting mathematics, how should rounding, approximation, dimensional analysis and boundary values be taught?
When does a derived result need proof, a numerical example, a counterexample or a simulation?
If a relevant question does not fit these categories, add the category rather than force the topic into the nearest one.

## 15. Minimum adversarial cases for the proposed system

Reject a lesson that removes Democratic from the amended Preamble phrase.
Reject assigning Article 21A to the Forty-second Amendment on the basis of legacy copied notes.
Reject an MLA vote-value expression that multiplies the population/member quotient by 1000 instead of applying the constitutional scaling.
Distinguish the relevant MLA and MP rounding rules rather than share one unexamined rounding function.
Reject an SLP state model in which filing guarantees leave or leave guarantees success.
Reject a historical map that depicts present-day MP as a single 1857 command structure.
Reject an unsupported detailed march route even if the straight-line map looks elegant.
Reject a Son-to-Yamuna link justified only by membership in the Ganga basin.
Reject CRR described as interchangeable cash or securities in an undated current-policy lesson.
Reject an old reverse-repo corridor description promoted to current status without checking later framework changes.
Reject a may-to-will transformation labelled meaning-preserving.
Reject a precis turning an application deadline into guaranteed selection by that date.
Reject a route that returns 200 but renders another subject's content through an invisible fallback.
Reject a dashboard that displays completion because a phase object contains a completed string.
Reject a claim of browser verification supported only by curl.
Reject a claim of a produced SVG supported only by a blueprint file.
Reject a generated scene that presents a disputed private conversation as witnessed history.
Reject a provider-success claim with no actual tool result or execution record.
Reject a book whose indispensable explanation disappears when JavaScript is disabled.
Reject a PDF acceptance claim when only HTML source was inspected.
Ask what additional failure modes your retrieval and worked examples expose.

## 16. How to read the project evidence appended below

The next sections embed actual project content so you are not dependent on GitHub access.
Some source texts were reviewed at earlier pins; they are not all freshly verified at the latest shared tip.
Each appendix states its role and temporal scope.
The full teaching showcase is a substantive specimen, not a final accepted textbook.
The operational framework is historical guidance; its then-current missing-file statements are time-bounded.
The execution report proves a bounded tested integration, not current canonical deployment.
The inventory is a legacy local snapshot, not a fresh census or completion certification.
The latest shared UI inspection is newer than the tested app archive and was not browser-tested in this prompt-writing pass.
Do not conflate those scopes.
Treat an embedded date as the date recorded by that artifact, not permission to invent later events.
The current turn's deliverable is this research commission, not new book acceptance or new app implementation.

## 17. Current inspected shared project context, distinct from prior test evidence

The shared revision inspected for this commission is `b4681906f980986ac78466e51602cc75c0d0ac42`.
Its commit subject is `feat(webapp): multi-subject UI integration with POC dossiers`.
This is a read-only inspection; no new browser acceptance is claimed for that revision.
The previously tested isolated app used the earlier pin recorded in Appendix C.
Do not carry those earlier route results forward as certification of the newer revision.
The newer `SubjectDetail` imports subject records from a unified `subjectData` module.
That module includes chapter status and progress fields; those values are UI records, not independently audited completion evidence.
The newer markdown loader builds its source root from `process.cwd()` plus `subjects`.
Its chapter loader similarly uses the working directory plus subject/book/src.
Research question: does the actual launch directory supply these roots correctly, or is an explicit repository root needed?
This is a code-derived concern requiring execution, not a reported runtime failure.
The loader's markdown parser finds a heading and simple frontmatter; that alone does not establish rich Markdown rendering or source validation.
The newer History directives call for dossier review, visual alternatives, persistent comments and approval for an authoring handoff.
They propose user comments in local storage or a local JSON file and an inbox artifact for the History author.
Research question: how should persistence, approval identity, version binding and real dispatch acknowledgment work without misrepresenting local UI state as a durable server event?
The same named Auditor 3 role has been used for technical review in one allocation and History authoring in another.
Treat role names as task-scoped assignments, not globally permanent independent identities.
If the same actor authors and technically checks an artifact, that is not independent review.
A recently inspected directive requests three structurally distinct visual alternatives in a particular workflow.
Preserve that specific owner-requested comparison where applicable; do not turn it into a universal requirement for three assets per topic.
The broad all-subject inquiry engine must explain when an option is meaningful, infeasible or redundant.
A recent History prompt contains examples alleging betrayal and grouping later resistance under 1857.
Those are research leads needing correction and attribution, not facts accepted merely because a prompt contains them.
The present user request generalizes the system beyond History and explicitly rejects subject-only method selection.
The active responsibility is to help discover the right questions for that generalized system.

### Current UI parts and declared chapter identities

The following lines are extracted from the inspected `subjectData` source.
They establish what the UI declares, not that those chapters are written, complete or validated.
They may differ from legacy static-book display numbers or older Polity master rosters.
Reconciliation is a research and implementation need, not a license to silently merge identities.

- UI declaration: `parts: { number: number; name: string; chapters: number }[];`
- UI declaration: `name: 'Polity & Governance',`
- UI declaration: `{ number: 1, name: 'Constitutional Foundations', chapters: 3 },`
- UI declaration: `{ number: 2, name: 'Constituent Assembly & Features', chapters: 4 },`
- UI declaration: `{ number: 3, name: 'Rights & Principles', chapters: 5 },`
- UI declaration: `{ number: 4, name: 'Union Executive & Legislature', chapters: 4 },`
- UI declaration: `{ number: 5, name: 'State Government', chapters: 3 },`
- UI declaration: `{ number: 6, name: 'Judiciary', chapters: 3 },`
- UI declaration: `{ number: 7, name: 'Federalism & Emergency', chapters: 3 },`
- UI declaration: `{ number: 8, name: 'Local & Tribal Governance', chapters: 2 },`
- UI declaration: `{ number: 9, name: 'Constitutional Bodies', chapters: 4 },`
- UI declaration: `{ number: 10, name: 'Elections & Reforms', chapters: 8 },`
- Declared chapter ID `01a`: Trading Company (1600-1765).
- Declared chapter ID `01b`: Parliamentary Control (1765-1853).
- Declared chapter ID `t1`: Blueprint: Regulating Act 1773.
- Declared chapter ID `t2`: Blueprint: Pitts India Act 1784.
- Declared chapter ID `t3`: Blueprint: Charter Acts 1793-1853.
- Declared chapter ID `t4`: SVG: Power Shift Swimlane.
- Declared chapter ID `t5`: Research: Regulating Act Sections.
- Declared chapter ID `01c`: Crown Rule (1858-1947).
- Declared chapter ID `02`: Making of Constitution.
- Declared chapter ID `03a`: Constituent Assembly Debates.
- Declared chapter ID `03b`: Key Committees.
- Declared chapter ID `03c`: Drafting Process.
- Declared chapter ID `04`: Salient Features.
- Declared chapter ID `05`: Union and Territory.
- Declared chapter ID `06`: Citizenship.
- Declared chapter ID `07`: Fundamental Rights.
- Declared chapter ID `08`: Directive Principles.
- Declared chapter ID `09`: Fundamental Duties.
- Declared chapter ID `10`: Amendment Procedure.
- Declared chapter ID `11`: Basic Structure.
- Declared chapter ID `12`: Union Executive.
- Declared chapter ID `13`: Union Legislature.
- Declared chapter ID `14`: State Executive.
- Declared chapter ID `15`: State Legislature.
- Declared chapter ID `16`: Supreme Court.
- Declared chapter ID `17`: High Courts.
- Declared chapter ID `18`: Subordinate Courts.
- Declared chapter ID `19`: Centre State Relations.
- Declared chapter ID `20`: Inter State Relations.
- Declared chapter ID `21`: Emergency Provisions.
- Declared chapter ID `22`: Panchayati Raj.
- Declared chapter ID `23`: Municipalities.
- Declared chapter ID `24`: Constitutional Bodies.
- Declared chapter ID `25`: Statutory Bodies.
- Declared chapter ID `26`: Election Commission.
- Declared chapter ID `27`: Union Public Service Commission.
- Declared chapter ID `28`: Electoral Reforms.
- Declared chapter ID `29`: Anti Defection Law.
- Declared chapter ID `30`: Representation of People Act.
- Declared chapter ID `31`: Voting Behaviour.
- Declared chapter ID `32`: Electoral Bonds.
- Declared chapter ID `33`: Coalition Politics.
- Declared chapter ID `34`: Governance Reforms.
- Declared chapter ID `35`: Lokpal and Lokayukta.
- Declared chapter ID `36`: Right to Information.
- Declared chapter ID `37`: Citizen Charter.
- Declared chapter ID `38`: E-Governance.
- Declared chapter ID `39`: MPPSC Exam Laboratory.
- UI declaration: `name: 'History & Culture',`
- UI declaration: `{ number: 1, name: 'Ancient India', chapters: 8 },`
- UI declaration: `{ number: 2, name: 'Medieval India', chapters: 8 },`
- UI declaration: `{ number: 3, name: 'Modern India', chapters: 12 },`
- Declared chapter ID `01`: Ancient Sources and Stone Age.
- Declared chapter ID `02`: Indus Valley Civilization.
- Declared chapter ID `03`: Vedic Age and Philosophy.
- Declared chapter ID `04`: Mahajanapadas, Buddhism and Jainism.
- Declared chapter ID `05`: Mauryan Empire and Ashoka Dhamma.
- Declared chapter ID `06`: Post Mauryan Dynasties and Art.
- Declared chapter ID `07`: Gupta Empire Classical Age.
- Declared chapter ID `08`: Post Gupta, Harsha and Kannauj.
- Declared chapter ID `09`: Delhi Sultanate.
- Declared chapter ID `10`: Vijayanagara and Bahmani.
- Declared chapter ID `11`: Mughal Empire.
- Declared chapter ID `12`: Bhakti and Sufi Movements.
- Declared chapter ID `13`: Maratha Empire.
- Declared chapter ID `14`: Late Mughal Period.
- Declared chapter ID `15`: Sikh Empire.
- Declared chapter ID `16`: Advent of Europeans and Expansion.
- Declared chapter ID `17`: Great Revolt of 1857.
- Declared chapter ID `18`: Socio Religious Reform Movements.
- Declared chapter ID `19`: Early Nationalism and INC.
- Declared chapter ID `20`: Gandhian Era and Mass Movements.
- Declared chapter ID `21`: Revolutionary Movements.
- Declared chapter ID `22`: Peasant, Tribal and Trade Union Movements.
- Declared chapter ID `23`: Subhas Bose, INA and Final Surge.
- Declared chapter ID `24`: Partition, Independence and Integration.
- Declared chapter ID `25`: Major Dynasties of Madhya Pradesh.
- Declared chapter ID `26`: Tribal and Regional Freedom Fighters of MP.
- Declared chapter ID `27`: World Heritage and Historic Monuments of MP.
- Declared chapter ID `28`: Art, Architecture, Festivals and Literature of MP.
- UI declaration: `name: 'Economy & Banking',`
- UI declaration: `{ number: 1, name: 'Macroeconomics and Fiscal Policy', chapters: 10 },`
- UI declaration: `{ number: 2, name: 'Indian Economic Development', chapters: 16 },`
- Declared chapter ID `01`: National Income Accounting.
- Declared chapter ID `02`: Money and Banking.
- Declared chapter ID `03`: Monetary Policy and RBI.
- Declared chapter ID `04`: Fiscal Policy and Budget.
- Declared chapter ID `05`: Inflation and Price Indices.
- Declared chapter ID `06`: Balance of Payments.
- Declared chapter ID `07`: International Trade.
- Declared chapter ID `08`: Public Finance.
- Declared chapter ID `09`: Taxation in India.
- Declared chapter ID `10`: Economic Planning.
- Declared chapter ID `11`: Agriculture and Rural Development.
- Declared chapter ID `12`: Industry and Infrastructure.
- Declared chapter ID `13`: Services Sector.
- Declared chapter ID `14`: Poverty and Inequality.
- Declared chapter ID `15`: Employment and Labour.
- Declared chapter ID `16`: Human Development.
- Declared chapter ID `17`: Financial Markets.
- Declared chapter ID `18`: Insurance Sector.
- Declared chapter ID `19`: External Sector.
- Declared chapter ID `20`: Economic Reforms 1991.
- Declared chapter ID `21`: MP Economy Overview.
- Declared chapter ID `22`: MP Agriculture.
- Declared chapter ID `23`: MP Industry.
- Declared chapter ID `24`: MP Tourism.
- Declared chapter ID `25`: MP Budget.
- Declared chapter ID `26`: MP Schemes and Policies.
- UI declaration: `name: 'Geography & Environment',`
- UI declaration: `{ number: 1, name: 'Physical Geography', chapters: 8 },`
- UI declaration: `{ number: 2, name: 'Geography of India and MP', chapters: 14 },`
- Declared chapter ID `01`: Geomorphology.
- Declared chapter ID `02`: Climatology.
- Declared chapter ID `03`: Oceanography.
- Declared chapter ID `04`: Biogeography.
- Declared chapter ID `05`: Environmental Geography.
- Declared chapter ID `06`: Disaster Management.
- Declared chapter ID `07`: Cartography and GIS.
- Declared chapter ID `08`: Regional Planning.
- Declared chapter ID `09`: Physiography of India.
- Declared chapter ID `10`: Drainage System.
- Declared chapter ID `11`: Climate of India.
- Declared chapter ID `12`: Soil and Natural Vegetation.
- Declared chapter ID `13`: Agriculture Geography.
- Declared chapter ID `14`: Mineral and Energy Resources.
- Declared chapter ID `15`: Industry and Transport.
- Declared chapter ID `16`: Population and Settlement.
- Declared chapter ID `17`: MP Physiography: Malwa and Bundelkhand.
- Declared chapter ID `18`: MP Physiography: Narmada Son and Satpura.
- Declared chapter ID `19`: MP Climate and Soil.
- Declared chapter ID `20`: MP Agriculture and Resources.
- Declared chapter ID `21`: MP Transport and Communication.
- Declared chapter ID `22`: MP Regional Development.
- UI declaration: `{ number: 1, name: 'General English', chapters: 10 },`
- UI declaration: `{ number: 2, name: 'Administrative English', chapters: 8 },`
- Declared chapter ID `01`: Parts of Speech.
- Declared chapter ID `02`: Tenses.
- Declared chapter ID `03`: Voice Transformation.
- Declared chapter ID `04`: Narration.
- Declared chapter ID `05`: Sentence Transformation.
- Declared chapter ID `06`: Vocabulary.
- Declared chapter ID `07`: Idioms and Phrases.
- Declared chapter ID `08`: One Word Substitution.
- Declared chapter ID `09`: Spotting Errors.
- Declared chapter ID `10`: Comprehension.
- Declared chapter ID `11`: Official Correspondence.
- Declared chapter ID `12`: Precis Writing.
- Declared chapter ID `13`: Essay Writing.
- Declared chapter ID `14`: Translation Hindi to English.
- Declared chapter ID `15`: Translation English to Hindi.
- Declared chapter ID `16`: Drafting Notes and Memos.
- Declared chapter ID `17`: Report Writing.
- Declared chapter ID `18`: Administrative Glossary.

### Phase entry identities read from the current UI

These entries preserve the actual naming expected by the workbench.
They do not establish execution or approval of any phase.

- P0: Setup; declared phase identity 0.
- P1: Source Ingestion; declared phase identity 1.
- P1.5: Source Validation; declared phase identity 1.5.
- P2: Syllabus Construction; declared phase identity 2.
- P2.5: Syllabus Reconciliation; declared phase identity 2.5.
- P3: Coverage Analysis; declared phase identity 3.
- P4: Visual Planning; declared phase identity 4.
- P5: Blueprint Creation; declared phase identity 5.
- P6: Content Authoring; declared phase identity 6.
- P7: Visual Production; declared phase identity 7.
- P7.5: Content Consolidation; declared phase identity 7.5.
- P8: Depth Enhancement; declared phase identity 8.
- P9: Artistic Refinement; declared phase identity 9.
- P10: Validation; declared phase identity 10.
- P10.5: Regression Testing; declared phase identity 10.5.
- P11: Cross-Chapter Consistency; declared phase identity 11.
- P12: Accessibility + Print; declared phase identity 12.
- P13: Final Assembly; declared phase identity 13.
- P14: Deployment; declared phase identity 14.
- P15: User Feedback Loop; declared phase identity 15.
- P16: Quality Benchmarking; declared phase identity 16.

## Appendix A. Full authored teaching specimen, not accepted canonical course content

This earlier specimen is included in full so the RAG researcher can judge actual teaching rather than infer it from slogans.
Its source locators and limitations are inside the text.
Its old HOLD and deferred-task statements describe that artifact's state and are not a new command to stop this research commission.
The later end-to-end request authorized the bounded execution documented in Appendix C.
No formal owner acceptance of the specimen is supplied here.

````markdown
# Five-subject teaching showcase: understand the relationship, not just the label

Owner-review edition: 2026-11-16. Author: Researcher 2. Status: substantive teaching draft and visual blueprint for formal review, not an independently approved course or an implemented webapp.

**Downstream dispatch is on hold.** The owner's later showcase-first instruction supersedes the earlier immediate squad dispatch and Chapter 02 priority for this pass. This document demonstrates the material before asking others to reproduce its standard. Earlier issued task files remain historical; no acknowledgment or execution by another agent is claimed.

The five sections deliberately use different teaching structures. Questions appear where a genuine difficulty arises and are answered in the prose. Static SVG specifications are placed beside the relationship they explain. They are specifications, not claims of produced graphics or browser-tested layouts. All examples labelled fictional or synthetic are authored practice, not official exam questions, observed events or current economic datasets.

Source keys and exact locators appear in section 6. Text was checked against the opened sources described there; support and currency are not uniform across all subjects. CAD and the constitutional text were accessed through identified third-party mirrors, not authenticated official hosts. History uses a readable secondary source with explicit interpretive cautions. Geography includes actual visual inspection where extracted text was corrupt. English examples are authored and checked for meaning, not attributed to a government style manual. Independent source, pedagogy, visual and learner acceptance remain pending.

## 1. Polity: how a few Preamble words raise different constitutional questions

### Begin with the citizen, not the vocabulary list

Imagine two claims about a country. First: its government should be chosen by the people. Second: no family should inherit the office of head of state. They are related, but they are not the same claim. A constitutional monarchy can have elected representatives and a responsible ministry while retaining a hereditary monarch. Conversely, calling a state a republic does not tell us whether elections are competitive or whether citizens enjoy meaningful liberty.

That is why learning the Preamble as a string of synonyms is unhelpful. **Democratic** asks about political authority and participation. **Republic** rejects a hereditary headship of state. **Sovereign** concerns independent state authority, not a promise that every international obligation can be ignored. **Secular** and **socialist** raise questions about how public power relates to religion and social/economic arrangements. Their practical meaning must be read with constitutional provisions and interpretation, not settled by a one-line slogan.

The learner's first roadblock is category confusion: a word can name a source of legitimacy, a form of state or an organizing commitment. These can coexist without being interchangeable. A democracy does not become a republic merely because citizens vote in some elections; a republic does not become substantively equal merely because its President is not hereditary.

Nehru's Objectives Resolution, moved on 13 December 1946, proposed an Independent Sovereign Republic and located public authority in the people. It also linked the future constitutional order with justice, equality, freedoms and safeguards. This was a statement of intended constitutional direction, not the final wording of every later article. The opened CAD transcription records it in Vol. I, 13 December, paragraph 1.5.10. [S2]

**Pause and reason:** if public authority derives from the people, must every public office be filled by direct nationwide election? No. The principle of popular authority does not itself prescribe one selection procedure for every office. Constitutional institutions can derive democratic authority through different arrangements. To explain a particular appointment, we must open the relevant provision rather than infer it from the word Republic.

### A proposed word, its rejection and the idea behind it

A common misunderstanding goes like this: “The Assembly did not insert a word, therefore it rejected the corresponding value.” That conclusion skips the actual debate. Members could disagree about wording, location, legal effect or the wisdom of fixing one policy system, while accepting some underlying aims.

On 15 November 1948, K. T. Shah moved an amendment to **draft Article 1** to describe India as a Secular, Federal, Socialist Union of States. He argued that explicit language could remove misunderstanding. His secular argument addressed how citizens and government should deal with one another without sectarian considerations producing injustice or inequality. His socialist proposal also expressed an aspiration, not merely a claim that existing society already fitted the description. [S3: paragraphs 7.53.24-32]

Notice the setting. This was not simply a vote on adding two words to the final Preamble. The debate itself discusses the difficulty caused by considering the Preamble later. H. V. Kamath distinguished wording for the Union-and-territory provision from wording that might belong in the Preamble. If we compress the episode into “Ambedkar rejected Secular and Socialist in the Preamble,” we alter both the object of the amendment and the argument. [S3: 7.53.25, 7.53.42]

Ambedkar's response raised two connected concerns. One was democratic choice: future people should be able to determine the social and economic organization appropriate to their circumstances rather than be tied to a single fixed scheme. The other was that constitutional obligations, including the Directive Principles, already carried important social and economic commitments. He drew attention to livelihood, distribution of resources, prevention of harmful concentration and equal pay. His reference was to draft Article 31, not a claim about the later provision numbered Article 31; the quoted social-policy material corresponds to the subject matter of current Article 39. The transcript records the motion as negatived at paragraph 7.53.45. [S3: 7.53.39-45]

This is more interesting than a contest between two slogans. Shah asked whether explicit description protects the intended character of the state. Ambedkar asked whether a label fixes too much and whether the substantive provisions already do necessary work. A careful reader can understand both questions without pretending that the later amendment of the Preamble was already enacted in 1948.

**If a word was not inserted at this stage, what may we conclude?** We may describe the proposal, arguments and disposition in their actual setting. We may not infer the absence of every equality, religious-freedom or social-policy commitment. Equally, we should not claim that one exchange settles all later judicial questions about secularism or socialism. Those require the constitutional provisions and relevant judgments.

### Compare editions before interpreting the change

The opened constitutional reproduction prints the amended description as **SOVEREIGN SOCIALIST SECULAR DEMOCRATIC REPUBLIC**. Its footnote identifies substitution for the earlier **SOVEREIGN DEMOCRATIC REPUBLIC** by section 2 of the Forty-second Amendment Act, 1976, with effect from 3 January 1977. The associated amendment added integrity in the expression concerning the unity of the Nation. Democratic and Republic were not removed. [S1: PDF 32, Preamble and footnotes]

| Question | What the opened material supports | What it does not establish alone |
|---|---|---|
| Were Socialist and Secular in the earlier phrase? | The footnote shows the earlier phrase without them. | That equality or religious freedom was entirely absent before their insertion. |
| Did the amendment remove Democratic? | No: the amended phrase retains it. | Every later dispute about democratic institutions or electoral practice. |
| Does Socialist mean one immutable ownership pattern? | The CAD exchange exposes the problem of fixing an economic form and points toward substantive policy obligations. | A complete judicial definition applicable to every policy dispute. |
| Is Republic just another word for Democratic? | The concepts answer different questions about authority and hereditary headship. | The exact selection procedure or quality of democracy in every republic. |

A sentence such as “the Preamble is the spirit of the Constitution” may be evocative, but it cannot replace this reasoning. A citizen asking about discrimination, religious practice or a policy affecting livelihoods still needs the relevant provisions and authorities. The Preamble orients interpretation; it is not a substitute for examining the legal route of a particular claim. This showcase does not teach unsourced holdings about amendability or enforceability as if a slogan proved them.

### Visual P-V1: words, arguments and legal commitments are different layers

**Placement:** after the CAD discussion, before the edition comparison. **Static SVG specification:** viewBox `0 0 1120 720`; three vertically ordered, clearly separated bands. Top band: Objectives Resolution, 1946, with nodes for popular authority and aspirations. Middle band: draft Article 1 debate, 15 November 1948, with two side-by-side argument cards: explicit description and democratic policy choice/substantive obligations. Bottom band: adopted Preamble phrase and later Forty-second Amendment substitution, shown as a readable before/after comparison. Use labelled connectors such as “historical discussion” and “later textual change,” not one inevitable causal arrow.

The relational complexity is the difference between a proposal, its argumentative setting and an enacted text. Do not label the 1948 proposal as an adopted Preamble clause. Do not make red mean rejected value and green mean accepted value. Keep labels in real SVG text, source keys in the caption and the comparison available as ordinary HTML/text.

**Semantic twin:** the Objectives Resolution proposed a republic and popular authority; the November 1948 exchange concerned an amendment to draft Article 1; the later Preamble amendment changed the descriptive phrase while retaining Democratic Republic. Those are separate events. **Failure probes:** a diagram claiming Secular was adopted in the Preamble in November 1948, deleting Democratic from the later phrase or reducing Ambedkar's response to opposition to social justice fails even if its XML is valid.

### Explain it back

An authored learner says: “The Assembly did not accept Shah's wording, so India had no secular commitments before 1976, and the amendment replaced democracy with socialism.” A strong response separates the invalid inferences. Shah's proposal and its location must first be identified. Rejection of that wording does not erase the provisions and commitments already debated. The later amended phrase retains Democratic. To resolve a specific religion or economic-policy dispute, more legal authority is needed than this wording history alone.

The topic's conclusion is not “memorize five adjectives.” Constitutional language connects popular authority, institutions and substantive commitments, while debates expose choices about how to express and secure them. That contributes to a chapter on constitution-making: compromise changes the form of an institution or provision without making every participant's aspiration identical. It does not complete the whole history of the Assembly.

## 2. History: following the 1857 uprising through Central India without drawing a modern-state myth

### Why the map must come before the roll of heroes

A modern map marks Madhya Pradesh as one state. The political geography of 1857 did not contain that same administrative unit. It contained princely territories, British-administered areas, cantonments and communities with distinct relationships to colonial authority. Jhansi belongs in the Central Indian narrative, but that does not make it a place in present-day Madhya Pradesh. Gwalior's ruler, soldiers and other participants cannot automatically be assigned a single political choice.

The first mental obstacle is therefore not remembering a date. It is assuming that a modern regional heading implies a united regional government and one coordinated revolt. We should ask whose action a source describes: a ruler, a military contingent, a local leadership group or a wider population. A statement about one is not automatically true of all the others.

“Uprising” and “rebellion” can direct attention to different participants and relationships. The term sepoy mutiny identifies military disobedience, but does not by itself explain civilian involvement, dispossessed rulers or local struggles. Conversely, a later national narrative can conceal the diversity of aims and uneven participation. Our task is to explain connected actions without inventing a single command structure or one motive shared by everyone.

### Rani Laxmibai: political grievance, conflict and a changing field of action

The opened secondary account connects the annexation of Jhansi with the refusal to recognize her adopted son's succession under the Company's policy. This supplies a specific political grievance. It does not prove that every later action can be explained by one grievance, or that the symbolic meaning subsequently attached to her life was already shared in exactly the same form by every participant. [S4: PDF 206, printed 175]

The distinction between private adoption and political succession helps the novice see why a family matter could become a dispute over authority. A ruler's claim, the Company's assertion of paramount authority and the conduct of armed conflict operate at different levels. Treating the issue as merely a personal quarrel misses the institutional stake; treating it as a perfectly uniform national programme erases historical context.

The same secondary account describes Laxmibai and Tantia Tope moving toward Gwalior and distinguishes support among soldiers from the position taken by Sindhia. It records British recapture of Gwalior in June 1858 and Laxmibai's death in June 1858. Those are sufficient for the sequence used here. Exact routes, day-by-day battlefield movements, last words and a reconstructed death scene are not established by the pages opened for this showcase, so they should not be inserted as cinematic certainty. [S4: PDF 206-208, printed 175-177]

The source sometimes uses praise, sweeping generalizations and colonial-era quotations. We should not copy its gendered tribute or its comparative judgments about military ability as neutral evidence. A historian distinguishes the sequence the source reports from its evaluative language and asks what further records would corroborate either. A readable source is not an infallible source.

### Tatya Tope: a moving network is not a single battlefield

The same leader appears under spelling variants such as Tatya and Tantia. Search results under only one spelling can therefore miss relevant material. The opened account identifies him as a close associate of Nana Saheb, connects him with the Gwalior episode and describes continued resistance, capture and execution in 1859. [S4: PDF 206 and 208]

This changes how we should draw the story. A single box labelled “MP revolt, 1857” hides movement across places and years. A route diagram should distinguish the selected links supported by the source from a fully reconstructed itinerary. A node can say “association documented here”; it must not imply that every straight line is a verified marching road.

**If a ruler remained aligned with the British while some soldiers supported the rebels, was the whole territory simply loyal or rebellious?** Neither binary label is adequate. Different institutions and groups could act differently. That is the point of learning through the Gwalior example: a political territory is not a single mind. The learner should be able to explain why the ruler's position cannot stand in for every inhabitant's or soldier's action.

Other Central Indian local struggles deserve treatment on their own evidence. This POC does not append a list of Shankar Shah, Raghunath Shah, Avanti Bai and every regional participant with invented event details to look comprehensive. Their primary/local-source verification remains a specific gap for a larger regional chapter. The substantive focus here is the connected Laxmibai-Tatya-Gwalior narrative, its political complexity and administrative aftermath.

### After armed suppression, what actually changed?

Victory in a military campaign and reorganization of government are different processes. The transfer from Company rule to Crown rule in 1858 changed the formal arrangement of imperial authority; it did not transfer sovereignty to the Indian population. Likewise, the Queen's Proclamation was not the same document as the Government of India Act. One must distinguish legislation organizing government from a proclamation articulating commitments and policy. [S4: PDF 213-216, printed 182-185]

The opened account describes commitments regarding princes, religion, legal protection and public service, alongside army reorganization and a strategy of managing groups and loyalties. A promise of equal opportunity is not evidence that equal access existed in practice. To assess implementation, we need rules, recruitment arrangements, administrative records and outcomes, not merely the promise's wording.

For the learner, this is a transferable historical method: separate **announced policy**, **institutional arrangement** and **experienced outcome**. A statement that the Crown respected princes' rights does not mean those states became independent of imperial paramountcy. A change of governing authority does not mean colonial hierarchy ended. Nor should we reduce all later developments to a single consequence of 1857 without examining intermediate causes.

### Visual H-V1: place, actor and time without a false unified command

**Placement:** beside the Laxmibai-Tatya-Gwalior sequence. **Static SVG specification:** `0 0 1120 680`; a not-to-scale locator strip with distinct nodes for Jhansi and Gwalior, accompanied by an inset that distinguishes present-day state context from nineteenth-century political units. A lower timeline spans the selected 1857, 1858 and 1859 developments. Use separate visual tracks for Laxmibai, Tatya and the Gwalior ruler/soldiers distinction. Only source-supported links are drawn. Do not reproduce modern borders as 1857 frontiers or imply Jhansi is in present-day MP.

**Twin:** this selected Central Indian narrative crosses modern-state categories and multiple years; the position of a ruler did not necessarily match that of soldiers. **Failure probe:** a single arrow from a modern MP government to all rebels, or an invented exact march route, fails. Detailed cartographic placement needs an independently checked base map before production.

### Visual H-V2: a promise is not an outcome

**Placement:** after the administrative aftermath. Use a static three-column comparison, SVG only if it improves reading over an ordinary table: formal transfer/arrangement, proclaimed commitments, evidence needed about implementation. Link each supported statement to its source; keep the evidence-needed column visually open rather than displaying ticks. The twin says explicitly that a promise of impartial access cannot establish actual equality.

**Transfer task and worked reasoning:** “After 1858 a proclamation promised fair treatment, so exclusion in public service ended.” The inference fails. The promise establishes a stated commitment; access depends on operative rules and actual practice. The correct historical question is what changed, for whom, through which institution and with what evidence. This result connects regional resistance to the wider chapter on colonial governance without pretending regional diversity disappeared.

## 3. Economy: why a higher repo rate cannot manufacture cheaper vegetables overnight

### A household's bill and the meaning of inflation

A family's grocery bill can rise because it buys more, buys a different quality or pays higher prices for the same items. Only the third comparison isolates a price change. Even then, one vegetable becoming dearer is not the same as a sustained increase in the general price level. We use a price index to combine many prices with weights that reflect a defined basket.

Suppose a **synthetic, fixed-quantity teaching basket** costs 1,000 currency units in one period and 1,080 in the next. Its price rise is `(1080 - 1000) / 1000 * 100 = 8%`. The initial cost is the denominator because we ask how much the cost changed relative to where it began. This is not an official CPI calculation: official indices use specified series, baskets and compilation procedures. The example isolates the arithmetic and the need to hold quantities constant.

Now suppose the basket costs 1,123.20 in the following period. The latest increase is 4%, not 12%. Prices are still higher than before, but the rate of increase has slowed. **Lower inflation does not necessarily mean falling prices.** That distinction is essential before interpreting a central bank headline. If a learner imagines that inflation falling from 8 to 4 means the earlier price rise has been undone, every later monetary-policy argument will be misread.

### WPI and CPI ask about different price experiences

CPI concerns consumer prices for a defined household-consumption basket; WPI tracks wholesale-level goods prices. The opened economy reference discusses the distinction and the lack of a services component in WPI. Different coverage, weights and price stages mean the indices need not move together. A household buying services and food is not buying precisely the same basket at the same stage of production as an index of wholesale goods. [S5: inflation discussion, opened candidate pages recorded in the evidence ledger]

A rise in an imported industrial input may first affect producers. It may later affect retail prices if firms pass it on, but the size and timing depend on inventories, contracts, competition, margins, taxes and consumer demand. It is therefore wrong to assume a fixed delay or a one-for-one numerical mapping between WPI and CPI. It is also wrong to describe WPI as merely the earlier reading of the very same consumer basket.

**If WPI falls while CPI rises, must one be erroneous?** No. First inspect series, period, basket and weights. A divergence may be economically meaningful. To assert a specific real-world explanation, however, we need actual published component data. This POC does not invent current index weights, base years, rates or a 2026 policy value. The opened textbook contains dated material, and some operating-framework descriptions are historical rather than current.

### Demand and supply: distinguish the source of pressure before choosing a response

Imagine a town where household spending rises rapidly while shops and factories cannot expand output quickly. Stronger demand can let sellers raise prices. Now imagine output is constrained because a crop fails or imported energy becomes more expensive. Prices can rise even without a general spending boom. Demand pressure and supply/cost pressure can occur together; a single story need not explain every component of an index.

Higher interest rates can restrain interest-sensitive spending and influence expectations. They do not directly create rainfall, produce fuel or repair a broken transport link. That does not make monetary policy irrelevant to a supply shock: authorities may care about persistence, second-round effects and expectations. It means that the mechanism and trade-off must be explained instead of treating every price rise as the same disease with an instant cure.

Consider a business planning to buy machinery with a loan. If financing becomes more expensive, an investment that previously looked profitable may be postponed. Households may similarly reconsider some financed purchases. Reduced demand pressure can then affect pricing decisions. But the effect depends on borrowers' situations and firms' willingness and ability to lend. Monetary transmission is a chain of behavioral responses, not an electric switch.

### What repo and reverse repo actually reverse

In a repo transaction, the central bank supplies funds against securities through a sale-and-repurchase arrangement. From the banking system's perspective, this is a way to obtain liquidity. In a reverse-repo operation with the central bank, funds flow the other way and liquidity is absorbed. Describing the direction of funds and the securities leg is more useful than memorizing two opposing rate names. [S5: PDF 355-357, dated monetary-policy discussion]

A policy repo-rate change influences the cost of a relevant source of short-term funds and signals the monetary stance. It is not identical to changing every retail loan rate by exactly the same amount on the same day. A bank may fund lending from multiple sources, face credit risk and operate with loans that reset at different times. A borrower on an existing fixed-rate contract can face different timing from one on a floating arrangement. The precise contractual response needs its actual benchmark/reset terms.

Do not read an older reverse-repo description as proof of the present operating corridor. The opened reference discusses the Standing Deposit Facility as a proposed mechanism in its then-current setting. That itself demonstrates why a textbook's tense cannot certify today's framework. A current corridor lesson must check dated RBI material, including the operative deposit facilities, rather than blindly place reverse repo at the floor forever. This showcase explains the transaction distinction but makes no unverified current-rate or current-corridor certification.

CRR and SLR are different again. At concept level, distinguish required cash balances with the central bank from required holdings of specified liquid assets; do not write “cash or approved securities” as though they were interchangeable CRR components. The statutory definitions, applicable liability base and current levels need the relevant RBI/legal sources before publication as current instructions. A reserve requirement is also not the same thing as a bank lending a fixed mechanical multiple of every deposit regardless of capital, risk, demand and liquidity constraints.

### Trace the transmission, then show where it can weaken

A useful teaching chain is: policy decision and liquidity conditions -> relevant market/bank funding conditions -> deposit and lending decisions -> spending and production responses -> price pressures over time. Every arrow needs a verbal explanation. The chain may be weakened by balance-sheet stress, weak borrower demand or incomplete pass-through. Do not promise an exact lag from a generic diagram.

**Synthetic illustration:** a 0.5 percentage-point rise in an annual rate on a principal of 100,000 implies 500 additional units of simple interest over one year, holding principal and all other terms constant. That is not an EMI recalculation, not a prediction that the bank will pass through 0.5 points, and not evidence that annual inflation will fall by 0.5 points. Percentage points compare rates; percent changes compare relative amounts. Mixing these ideas can turn a simple example into a false policy promise.

### Visual E-V1: two transaction directions, not two identical loan products

**Placement:** beside repo/reverse repo. Static SVG `0 0 1080 600`; separate panels for liquidity injection and absorption. Each shows RBI and banking-system boxes, a funds arrow and a separately styled securities/reversal relationship. Labels identify the perspective and conceptual transaction; no live rates or undated corridor claims. The twin states which party receives funds and why repo/reverse repo do not name household loan rates.

**Failure probes:** funds moving in the same direction in both panels, a CRR box filled with securities, or “current corridor floor” copied from an old reference fails. No impression of observed RBI activity is created by an animated arrow; the artifact is static and conceptual.

### Visual E-V2: mechanism with conditional links

Static SVG `0 0 1160 760`, placed after the transmission discussion. Four readable levels run from policy/funding conditions to bank decisions, borrower spending and price pressures. Side annotations mark contracts, risk and supply conditions. Label links “can influence” and explain the condition, not “always causes immediately.” Give a visible text sequence and keep the price-index calculation as actual selectable text beside it.

**Transfer check:** “Repo rose by 0.5 percentage points, so every borrower pays 0.5% more immediately and vegetables become cheaper next week.” A strong answer rejects the guaranteed pass-through, rate/percentage ambiguity and instant supply response, while explaining the real funding-demand channel. The topic contributes to a macroeconomics chapter by connecting measurement with mechanism: first establish what changed, then investigate how a policy could influence it.

## 4. Geography: read Madhya Pradesh as relief and drainage, not a bag of place names

### Before drawing a river, ask what kind of thing its label names

A plateau is a broad elevated surface, not necessarily a flat tabletop. A valley is a lower corridor relative to surrounding land; a range is an elongated belt of higher relief. A drainage basin is the area contributing water to a river system, while a divide separates drainage directions. A region may contain hills, valleys and several local drainage patterns within a wider plateau classification.

This vocabulary matters because a place-name list makes unlike things appear comparable. Malwa is a plateau region; Narmada and Son name rivers with their valleys and basins; Satpura names a highland/range system. Learning them as three colored rectangles misses the relation between geological structure, relief and the direction water takes.

Political boundaries are another layer. Madhya Pradesh is a state boundary, not the boundary of every geological unit or river basin crossing it. An outline map is useful for orientation, but it cannot explain why a river flows west or how a divide works. We need to connect plan view with a conceptual cross-section, while keeping both honest about scale and simplification.

### Malwa: a plateau is a starting point, not a complete explanation

The opened NCERT reproduction describes the Peninsular Plateau as a complex of smaller plateaus and includes Malwa among them. It notes black soils prominently in the western/northwestern plateau and discusses structural variation, faulting and uneven relief. It does not license the claim that every place in a broad regional label has the same slope, soil depth, rainfall, crop choice or water availability. [S6: PDF 18, printed 16]

A learner can begin by locating Malwa in the western part of the MP context and asking how an upland surface is dissected by drainage. Water responds to local gradients and pathways. A highland's broad position is not a guarantee that every stream from every point follows the same direction. To draw a real basin boundary, use an appropriate map or elevation/drainage source, not an arrow guessed from the region's name.

The common teaching association between basaltic terrains and black soils is a useful lead, but a local agricultural explanation needs more: soil depth, water retention, slope, rainfall, irrigation, access and human decisions. The phrase “black soil, therefore prosperous agriculture” skips too many steps. This showcase does not attach unsupported district lists, annual rainfall ranges or crop yields to create a false sense of detailed field knowledge.

**If two villages lie on the same plateau, must they have identical drainage or agriculture?** No. The regional classification does not remove local differences. We can explain a conceptual association while refusing to infer an individual village's conditions from that label alone. This is how a regional note becomes geographical reasoning rather than memorized description.

### Narmada and Son: a corridor is not one continuous river

The Narmada is a west-flowing river associated with a rift-valley setting. The opened NCERT pages place it between the Satpura to the south and Vindhyan range to the north, and discuss fault-controlled drainage. The Son belongs to the Ganga system and is described as originating in the Amarkantak plateau and joining the Ganga. These are different drainage routes. [S6: PDF 28-29, printed 26-27]

A learner encountering “Narmada-Son” may assume there is one continuous river or a single basin. That is precisely the inference to stop. A regional or structural corridor label does not make all water in it flow to the same sea. We must distinguish a geological/physiographic grouping from a hydrological connection.

For the same reason, the Son must not be drawn as a tributary of the Yamuna merely because other northern Peninsular rivers join the Yamuna system. A tributary joins a particular receiving river; membership in the larger Ganga basin does not make every branch a direct tributary of every other branch. The opened source explicitly distinguishes the Son's route to the Ganga. This corrects the inconsistency in the earlier draft rather than reproducing its basin error.

The expression “Narmada-Son Trough” requires care. It can be used in regional geological discussion, but this showcase does not claim that the two rivers form one uniform, uninterrupted graben with identical local structure. The opened textbook supports the Narmada rift-valley explanation and the Son drainage route; a detailed fault/lineament map and structural equivalence would need additional geological authority. A teacher can explain the essential drainage distinction without manufacturing a stronger tectonic claim.

### Satpura: relative position helps, but every arrow still needs evidence

The opened NCERT reproduction places the Satpura, Maikal and Mahadeo hills along the northern side of its Deccan Plateau discussion and describes varied relief rather than a single perfectly continuous wall. Relative to the Narmada valley, the Satpura highlands lie to the south. That relation is useful in a conceptual north-south section. [S6: PDF 18-19 and 29]

A range can help organize drainage, but a diagram must not imply that every stream on every flank has the same destination. Nor should a drawing suggest that a river flows from north to south simply because its valley appears lower on the page. **Elevation profile, compass direction and water-flow direction are different encodings.** Every axis and arrow must say which one it represents.

Consider a schematic section from northern upland toward the Narmada valley and then the Satpura highlands. The section helps show higher and lower terrain. The Narmada's westward flow, however, runs largely along the valley, not necessarily from left to right across that north-south section. A cross-section alone cannot replace a plan-view drainage map. This is the specific relational complexity the two representations should resolve together.

### Visual G-V1: pair plan view and section without pretending they are surveyed maps

**Placement:** beside the Narmada/Son/Satpura explanation. Static SVG `0 0 1180 820`; top panel is a conceptual plan view with north arrow, distinct river-system lines and labelled receiving systems. Narmada points west toward the Arabian Sea; Son is linked to the Ganga system. Add “schematic, not a boundary or surveyed-course map.” A real geographic basemap must be independently checked before production; no exact coordinates or district boundaries are invented here.

Bottom panel is a conceptual north-south relief section showing northern upland, Narmada valley and Satpura highland. It is labelled not to vertical/horizontal scale. Mark the Narmada's along-valley westward direction with a legend/symbol rather than a misleading downhill arrow across the whole section. Do not turn the Son into a second river visibly flowing through the Narmada valley.

**Twin:** Malwa is an upland regional unit; Narmada is a separate west-flowing drainage route in a structural valley; the Son joins the Ganga system; Satpura is a southern highland relation in the schematic section. Plan view and section answer different questions. **Failure probes:** Son-to-Yamuna connection, a shared Narmada-Son outlet, modern-state borders presented as basin limits or an unlabeled elevation/direction axis fails.

### Use the geography, rather than recite it

A fictional planner says: “Both proposed sites are in MP, so the same river-basin authority, flood behavior and water route must apply.” The response should ask where each site lies relative to divides, valley floors and actual river networks. State membership does not settle basin membership; a plateau name does not establish local slope; a river's regional proximity does not prove a tributary link.

The topic's conclusion is a method: identify the landform, establish relative position, trace the drainage and only then investigate human use. This contributes to later climate, soils, settlement and water-management topics without pretending to have completed them. More map labels would not repair a wrong relationship; the relationship must be right first.

## 5. English: changing voice without changing the government's meaning

### The first question is responsibility, not the position of “by”

Consider an authored sentence: **The Commissioner approved the grant.** The grammatical subject is the Commissioner; the verb reports an action; the grant is the object affected. In **The grant was approved by the Commissioner**, the grant becomes the grammatical subject, but the actor remains identified. The tense and basic reported event are preserved.

This is why “move the object to the front and add by” is an inadequate rule. The verb group must be reconstructed, agreement may change and the writer must decide whether identifying the actor matters. Administrative communication makes these choices consequential. “The files were lost” reports an event while leaving responsibility unspecified. If responsibility is known and relevant, omitting it may reduce accountability even though the sentence is grammatically acceptable.

Passive voice is not automatically evasive or wrong. A public notice may appropriately foreground the document, applicant or action. Active voice is not automatically clear either: “The authority has done the needful” names a subject but hides the actual action. The task is to preserve meaning and make the relevant responsibility, condition and next action intelligible.

### Trace tense and modality through the whole verb group

| Authored active statement | Meaning-preserving passive where appropriate | What must remain intact |
|---|---|---|
| The officer signs the certificate. | The certificate is signed by the officer. | Present simple and singular agreement. |
| The officers signed the certificates. | The certificates were signed by the officers. | Past event and plural agreement. |
| The secretary has issued the notices. | The notices have been issued by the secretary. | Present perfect and plural subject agreement. |
| The department may extend the deadline. | The deadline may be extended by the department. | Permission/possibility expressed by may, not a promise. |
| The contractor must complete the work by Friday. | The work must be completed by the contractor by Friday. | Obligation, actor and deadline. Stylistic revision may avoid repeated by, but must preserve all three. |

The last example also shows why a mechanically transformed sentence may need editing. “The contractor must complete the work no later than Friday” may be the clearer final administrative version if active voice is permitted. The goal is not to maximize passive transformations; it is to meet the actual communication task.

**If the source says may, can we write will be?** No. “The deadline may be extended” allows a possibility or permission; “the deadline will be extended” predicts or promises an outcome. A grammatical-looking passive can still be substantively wrong. In governance correspondence, that difference can alter what a reader believes they are entitled to expect.

Negation matters just as much. “The office has not approved the application” does not mean “the office rejected the application.” Lack of approval may include pending consideration, while rejection asserts a decision. A writer who treats these as equivalent has changed the administrative state, not merely improved style.

### Not every sentence supplies the same transformation

“The officer arrived” has no direct object that can simply become a passive subject in the ordinary transformation being taught. “The files were arrived by the officer” is not a valid solution. The correct response is to recognize the structure, not force every input through a memorized pattern.

Similarly, an omitted actor cannot always be recovered. From “The application was approved,” we cannot identify which officer approved it unless the context supplies that information. An active rewrite must not invent “the Collector” to fill a grammatical slot. If actor identification is required, ask for the missing information or retain an honest actor-unspecified formulation.

A pronoun can also carry a logical connection. “The applicant told the officer that she would appeal” is ambiguous without context. Converting surrounding clauses into passive voice will not resolve who she refers to. The writer needs clarification, not more mechanical substitution. Grammar is part of meaning, but it cannot supply absent facts.

### Work a short administrative revision all the way through

**Fictional draft:** “It has been decided that the applications will be verified by the section by Friday and applicants may be contacted if documents are missing.”

Before editing, recover the commitments. There is a verification action with a Friday deadline; the section is responsible; contact with applicants is conditional and expressed as may, not a guarantee. A clearer version is:

**“The section will verify the applications by Friday. It may contact applicants whose documents are missing.”**

This keeps responsibility visible, splits a heavy sentence and preserves the conditional nature of contact. It does not change verification into approval. A superficially concise version, “All applications will be approved by Friday,” would be a serious meaning error: it invents both an outcome and an unconditional guarantee.

If the communication instead needs to foreground the applications, use: “The applications will be verified by Friday. The section may contact applicants whose documents are missing.” This mixes voice choices to suit the reader rather than obey an active-only or passive-only ideology.

### Précis: compress words, not the conditions that govern them

A précis is a concise representation of a source passage's essential meaning. A task may specify length or format, but the idea is not to delete every third word until an arbitrary fraction remains. The difficulty is identifying which propositions, relationships, qualifications and tone are essential.

**Authored source passage:** “The district office will accept applications until 30 June. Only applicants who submit proof of residence will be considered. The selection committee may request clarification before making its decision. Submitting an application does not guarantee selection.”

A useful concise version is:

**“Applications close on 30 June. Consideration requires proof of residence; the committee may seek clarification, and application does not guarantee selection.”**

The summary preserves the deadline, eligibility condition, discretionary clarification and distinction between applying and being selected. It omits the repeated institutional noun where context allows, but not the logic. “The office will select residents by 30 June” is shorter and wrong: it turns the application deadline into a selection deadline and turns possible selection into a promise.

This gives us a practical meaning audit. Ask who acts, what action is permitted/required/promised, which people qualify, what time condition applies and which outcome is not guaranteed. These are questions generated by this administrative passage, not mandatory headings for every literary précis. A narrative passage may instead require viewpoint, sequence and a turning point; an argument may require a claim, reason and qualification.

### Visual L-V1: preserve propositions while changing grammatical focus

**Placement:** beside the may/must examples. Static SVG `0 0 1080 620`; show an active sentence with separate tokens for actor, modal, action, object and time condition. Beneath it show the passive equivalent and connect corresponding roles with labelled lines. Reposition object/subject roles while keeping the modal and deadline visibly unchanged. Do not use color as the only role cue. The twin explicitly says grammatical subject changes while actor, modality and timing may remain constant.

An SVG is useful here if it reveals role correspondence. A table may be simpler on a small page, so retain the table equivalent and do not demand a diagram for every sentence. A decorative illustration of an office would not explain modality.

**Transfer tasks:** transform “The authority may approve eligible claims after verification” without changing may, eligibility or the order of verification. Then explain why “Eligible claims will be approved immediately” is not an equivalent. Finally, shorten the source précis passage again while preserving its essential conditions. Judge the actual meaning, not a fixed word count. These tasks are authored practice; no official paper attribution or learner results are claimed.

The section's conclusion reaches beyond voice exercises. Good administrative English makes institutional action, conditions and uncertainty explicit. That connects grammar to comprehension and responsible communication. A fluent sentence that changes a permission into a right or an application into a selection is not good writing.

## 6. Sources, scope and review record

### Opened sources and provenance

| Key | Actual source and locator opened | Supported use and limitation |
|---|---|---|
| S1 | Constitutional reproduction internally dated as on 1 May 2024; PDF 32, Preamble and amendment footnotes. Prior mirror manifest at `work/consultation-02/evidence/constitution-mirror.json`. | Exact wording comparison and amendment footnotes. Third-party GitHub mirror, not official-host authentication or 2026 currency certification. |
| S2 | CAD Vol. I EPUB, entry `EPUB/file_13th_December_1946.xhtml`, paragraph 1.5.10. GitHub `vmpyr/constituent-assembly-debates`, commit `d4c56b54f95e18a0881848b5e44a587717b3f441`. | Objectives Resolution as moved and its popular-authority/republic aspirations. Reconstructed third-party transcript; no official-scan collation. |
| S3 | Same pinned repository, Vol. VII EPUB, `EPUB/file_15th_November_1948.xhtml`, paragraphs 7.53.24-32 and 7.53.39-45; opening exchange on Republic/State and Preamble procedure also inspected. | Shah's draft Article 1 proposal, Ambedkar's response and Kamath's location distinction. The transcript's draft article numbering is not silently treated as today's numbering. |
| S4 | Local `history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf`, physical PDF 206-209 and 213-217, printed 175-178 and 182-186. | Selected Laxmibai/Tatya/Gwalior sequence and secondary account of aftermath. Not newly checked against primary archival/treaty/proclamation scans. Evaluative and sweeping language was not adopted as neutral fact. |
| S5 | Local Ramesh Singh economy reference under `economy/resource/`, opened PDF 181-182, 189, 193-194 and 355-357. | Basic index/instrument/transmission discussion. Dated material includes older operating-framework descriptions; no current rate, basket weight, RBI corridor or statutory compliance certification. |
| S6 | NCERT `India: Physical Environment` PDF mirror, `utsingh/upsc`, commit `279b329dc6addaf11053dfa81b0cdaf23132ba97`, path `ncert/geography/11th-part2-environment.pdf`. Actually viewed rendered PDF 18-19 and 28-29, printed 16-17 and 26-27. | Plateau/relief setting, Son-to-Ganga and Narmada rift-valley relations. Extracted text is corrupt, so these claims were checked visually. Not an authenticated official download or a detailed MP geological/boundary map. |
| S7 | Authored synthetic calculations, sentences, passages, model answers and examples in this file. | Demonstrate reasoning and assessment design, not real data, official rules, published passages or actual learner performance. Arithmetic can be independently recomputed; language equivalence needs semantic review. |

Downloaded reference books/transcripts and rendered source pages remain excluded working material, not committed source books. The companion evidence JSON records hashes and actual checked locators. A searchable mirror improves access but does not authenticate an official edition.

### What the showcase demonstrates and what it does not

This is actual teaching prose across five subjects, not five prompt lists. The explanations address different mental obstacles: constitutional wording versus commitment; regional identity versus historical actors; price change versus monetary mechanism; landform versus drainage; and grammatical transformation versus preserved meaning. The worked examples and transfer questions follow those obstacles rather than repeat a universal four-box pattern.

Static visual specifications explain what each representation must preserve and what false inference it must prevent. None is counted as a produced SVG or image. No generated scene is presented as a historical photograph. No app interaction is claimed to exist because this Markdown describes one.

Self-checks cover calculation examples, source identities, selected claim/source comparisons, authored zero-dash hygiene and completeness of the five requested subject sections. They do not establish independent pedagogical acceptance, measured readability, actual student transfer, rendered SVG accessibility or a working multi-subject app. Those are NOT RUN or pending owner review.

### Formal review gate

Owner review should judge whether these explanations achieve the intended depth and accessibility, whether visual purposes are convincing and which source gaps require closure before publication. A critical source error or unresolved misleading relationship blocks acceptance of its dependent section, even if the rest is useful. The next revision should repair the identified issue, not merely add words or assets.

**No downstream authoring dispatch until the owner formally reviews and approves the showcase.** This pass does not claim that approval. Chapter 02 remains a separate deferred task under the owner's earlier charter assignment; it was not silently substituted for this later showcase-first request.

````

## Appendix B. Earlier operational cognition framework and real routing examples

This historical framework supplies concrete questions, decision routes, ownership limits and failure modes.
Its full branch and file references are provenance only; the external RAG AI cannot open them.
Its missing-file statements apply to the pins expressly named inside it.
Its old squad instructions are not new authority to dispatch any agent from your RAG session.
Preserve the adaptive principles while testing its assumptions against the current commission.

````markdown
# Researcher 2: operational pedagogy and squad coordination

Date: 2026-11-16 UTC. Author: Researcher 2, Operational Architect / Lead Pedagogical Validator. Status: actionable guidance and self-checked synthesis, not completed squad execution or independent acceptance.

## 1. Authority, exact sources and scope

This session must work on `arena/0bc8aeb1-mp`, starting at `6ab79a8ae406c65c370210faa81df8b564e8aa01`. The owner's named shared branch is inspected read-only at `e819ad0a38859d6ed1fb82185ef12605917364f2`. No branch switch or shared-path takeover is authorized by this document.

Inspected inputs at that shared pin:

- Polity: canonical chapter/atom architecture and the five canonical 01A dossiers; earlier 34-chapter inventory and findings remain pinned at `291101cd21797584f084c8a9e225f1e3002dbfc3`. The canonical Polity tree has no diff between those two shared pins.
- History: `history/work/CHIEF-ARCHITECT-HISTORY-RECONCILIATION-AND-MODERN-PLAN-01.md`, `history/work/HISTORY-RESEARCH-PROGRESS-01.md`, H16/H17 specifications and the opening architecture/technical sections of `history/prompts/MASTER-HISTORY-DYNASTIES-ADMINISTRATION-SVG-SPEC-1000LOC.md`. The full 1000-line dynasty document was not fact-checked.
- Webapp: current `subjects/webapp-planning/AUTOMATIC-AI-FALLBACK-AND-BOOK-SOFTWARE-BENCHMARK.md`, Chief kickoff allocations, shared register section 5.11, and the existing Researcher 2 proposal/acceptance cases.

The newly added webapp benchmark assigns Researcher 1 a future deliverable, `subjects/webapp-planning/WEBAPP-FINAL-ARCHITECTURE-AND-INTEGRATION-PLAN.md`; that path is absent at this shared pin. The accessible sources are not automatically Researcher 1's authored master research. `evidence/INPUTS-AND-CHECKS.json` records file identities, actual availability and selected history. Missing authoritative Researcher 1 input requires a later delta review, not invention of its contents or a halt to the ready work below.

Current allocations remain: Implementor 1 authors only its assigned subject paths; Auditors write their own findings; Kilo owns UI and its History audit; Arena owns the shared register and confirmed backend/catalog work; Cline owns its source-repair/browser tasks; Chief resolves conflicts such as QA-16. Researcher 2 writes `work/researcher-2/**` and existing role-owned reports, not other roles' files. No live agent dispatch or automatic monitoring is claimed.

## 2. Deep synthesis: model to retain and assumptions to reject

The useful pedagogical unit is a **resolved learner difficulty linked to evidence and a suitable representation**, not a station-shaped container. A learner should understand the situation, needed terms, relationship/mechanism, consequence and boundary, in the order the topic actually requires. These are diagnostic concerns, not compulsory headings.

History contributes chronology, institutions, competing explanations and material evidence. Polity contributes actor, authority, conditions, exceptions and remedy distinctions. The webapp contributes inspectable identity, versions, source access and actual work/review states. Integrate these strengths without making every historical episode a constitutional flowchart or every legal clause a historical crisis story.

Accessible sources expose conflicts rather than a single perfect model:

| Input tension | Operational ruling for this work |
|---|---|
| History specs impose six stations, 500-550-word parts and a five-SVG dynasty suite. Root AGENTS also prescribes four pillars. | The owner's later explicit adaptive direction supersedes these as universal teaching rules. Preserve existing IDs/navigation until a migration is approved, but do not truncate explanations or manufacture visuals to meet counts. Flag affected legacy gate assumptions rather than secretly weaken them. |
| Polity masters offer cognitive bullet chains, source lists and exam fields. | Treat them as hypotheses/coverage leads, not finished lessons or opened-source proof. Require actual explanation, prerequisites, evidence and transfer. Keep useful content while rejecting filler and guessed links. |
| History research progress calls candidate PDF hits incomplete and no chapter accepted. | Preserve that epistemic boundary. A term match, source hash or bibliography never becomes factual support without opening the page and context. |
| History reconciliation roster and actual HTML filenames disagree in several module IDs. | Bind work to path + title + revision + reviewed identity decision, not H-number alone. Example: the roster calls H13 Vijayanagara; `13-maratha-empire.html` is Maratha. Do not overwrite one with the other's content. |
| New webapp plan promises zero-downtime fallback and forwarding context verbatim. | Provider success is not guaranteed. Preserve safe required context only under actual authorization/rights, with redaction, bounded retries, known entitlement and honest exhausted/error states. Do not search `pat/`, expose secrets, assume provider availability or upload books. No real provider test ran here. |
| New benchmark says interactive SVG and calls nodash an AST scanner. | Static books must remain complete without runtime JS. Interaction may enhance the disjoint app, not carry essential teaching. Verify a tool's actual implementation before claiming AST/security coverage; Unicode scanning is not source or SVG quality assurance. |

### Example of first-principles explanation

A novice may know that the Supreme Court is highest but infer that every unfavorable decision must be heard there. Begin with that inference, explain permission and jurisdiction, read the discretionary grant, then separate permission from appeal outcome and the exception. Only then compare adjacent remedies. A branch diagram is useful because it distinguishes two decisions; a courthouse image does not explain that relation. The transfer task changes the facts and asks what can and cannot be concluded. This is the worked Article 136 specimen, not a requirement that all topics begin with litigation.

For History, the parallel error is treating a trade privilege as sovereignty or a temporal sequence as proof of motive. Explain the document's actual grant and administrative consequences, then show competing evidence or uncertainty. A timeline encodes order; a causal arrow asserts more and needs justification. Do not make an engraving certify a source claim.

## 3. Phase-by-phase cognitive decisions

These phases govern work and can be revisited. They are not mandatory lesson headings or a questionnaire copied unchanged into every chapter. Agents generate follow-ups from the actual answers; irrelevant routes need an explanation only where omission would be material.

### Phase A: identity, learner and evidence

- What exact module/artifact/version is assigned, what prior knowledge is reasonable, and what should the student be able to explain or do afterward? IF title/ID/source disagree, isolate the conflict and retain unaffected work; ELSE bind the task to that identity. Do not choose a plausible substitute.
- IF the topic is abstract, which concrete false inference or missing prerequisite prevents understanding? Ask the learner to make a prediction or contrast two situations; explain the missing term before using it in an argument. If no real learner was observed, call this a design hypothesis, not a measured difficulty.
- IF a number, quotation, legal rule or historical causal claim carries the explanation, can the assigned source support it at the given locator and date? IF not, inspect further or mark the dependent claim pending. Search failure is not absence; OCR failure is not permission to guess.

### Phase B: investigate, explain and connect

- IF sources establish only sequence, why would a causal conclusion follow? Obtain corroboration or weaken the claim. IF sources conflict, distinguish edition, period, jurisdiction or interpretation instead of silently picking the convenient one.
- What worked example makes the relationship comprehensible? IF an analogy hides an important limit, state that limit or replace it. ELSE retain it only if it reduces the actual difficulty. Do not invent an anecdote and present it as historical evidence.
- Which conclusion now follows, which tempting conclusion does not, and how does it contribute to the parent topic/chapter/part? IF siblings remain unresearched, describe a bounded contribution rather than parent completion.

### Phase C: choose and specify representations

- IF a diagram is proposed, what exact relational complexity does it simplify: sequence, hierarchy, authority, comparison, quantity, geography or feedback? State what each arrow/position means. IF ordinary prose or a table is clearer, use that instead; IF a narrative needs multiple scenes, do not impose a one-image cap.
- Could the shape teach a false relationship, such as chronological order implying cause, higher position implying a guaranteed appeal, or branch count implying exhaustive coverage? Revise labels/geometry and derive a negative test.
- Specify claim-linked labels/data, placement beside the relevant explanation, visual purpose, accessible twin, caption, source/illustration status and failure conditions. A twin must convey the actual relation, not say 'diagram shown'. SVG plans and image prompts remain plans until files exist and are reviewed.

### Phase D: author and integrate

- Does the actual prose teach the prerequisite and work through the example, or only list instructions to do so? IF it is still a blueprint, keep it labelled as such. Remove repeated meta-instructions from learner copy.
- IF the UI cannot resolve an artifact or its source, show missing/conflict/stale state; ELSE render the exact version. Do not infer coverage/completion from the catalog or reuse old acceptance for new content.
- IF the explanation or source changes, which diagrams, assessments, twins and reviews become stale? Save dependency-linked revision records; do not edit only the paragraph while leaving an incorrect diagram.

### Phase E: challenge, revise and accept

- What changed-fact task would expose the original misunderstanding? Ask for the reasoning and limitation, not merely an article/date keyword. IF a superficially correct answer can pass, improve the test and record why.
- IF a reviewer finds a defect, is its cause in source interpretation, prerequisite choice, design, prose, graphic, integration or the test itself? Reopen the earliest affected decision, fix the complete dependency set, rerun the failed case and relevant regression.
- Accept only a declared scope/version with the required factual, pedagogical and technical evidence. An auditor's NOT RUN/BLOCKED is not PASS; the author cannot fabricate independent agreement. Repeat full affected regression after material changes.

## 4. Upcoming task-specific routes

### Polity: current five-atom 01A work packet

Follow actual dossier identity, not the stale two-atom master. Existing source/collision findings and 34 chapter-specific routes remain in `work/researcher-2-squad/01-CHAPTER-COGNITIVE-ROUTES.md` and `02-DRAFT-FINDINGS.md`. Canonical inputs are unchanged at this refreshed shared pin. The routes cover available masters, not full factual acceptance.

| Actual dossier | Diagnostic question and IF/ELSE consequence | Representation and audit challenge |
|---|---|---|
| 01A.1: charter/corporate machinery | What is a chartered company, and what did the charter grant? IF a commercial monopoly is being explained, distinguish it from territorial sovereignty; uncertain investor/capital figures need a source, not decorative precision. | Contrast corporate privilege and political authority. A learner must reject 'monopoly therefore sovereignty' with a reason; source reviewer checks actual grant wording. |
| 01A.2: Surat/Swally/Roe | Are we explaining a trading foothold, military encounter, permission or diplomacy? IF dates refer to different acts, do not collapse them into one founding event. | A sourced sequence may help; causal arrows need separate evidence. Change event/date pairing and test detection. The stale master calls 01A.2 Farrukhsiyar, which must not control this dossier. |
| 01A.3: charters/presidencies/courts | Which institution exercised which power, under which charter, and where did appeals go? IF discussing historical appeals, do not imply the modern Supreme Court appealed to the Privy Council. | The draft's 'Supreme Court to the Privy Council' wording and London Crown/Directors diagram alternatives require clarification against actual charters. Separate grantor, company governance, court and appeal forum; do not certify historical continuity by a radial graphic. |
| 01A.4: farman/dastak | What is the difference between an authorized trading concession and private misuse? IF sources quantify loss, identify estimates/period; ELSE explain the mechanism without invented sums. | A goods/pass/revenue relation may help if sourced. Test a scenario where authorized trade is wrongly labelled illicit. Do not imply one concession mechanically caused every later conflict. |
| 01A.5: Plassey/Diwani bridge | How did influence, formal title and revenue rights change at distinct dates? IF bridging 1757 to 1765, label the chronological jump rather than make Diwani an immediate Plassey outcome. | Separate battle/political leverage from later revenue settlement. Learner must identify the missing legal/temporal step; parent contribution links to 01B without claiming it complete. |

Other urgent Polity repairs: chapter 12 formula scaling, chapter 05/POC Preamble contradictions and Article 21A attribution, and chapter 22/18 title-to-covered-outcome gaps. Use the pinned PV findings, reopen source support and retest actual corrected artifacts. No current official-law authentication was added by this framework.

### History: route by actual source path, not contested roster number

The table uses current `history/book/src/` filename stems as identity leads. It supplies a discriminating next question for each available file, not permission to rewrite locked audit targets or certify all chapter content. IF a roster disagrees, resolve path/title/version first. H16/H17 existing specifications are prior work to review, not a reason to discard completed material or restart every module.

| Source filename stem | Question that changes teaching or visual/test design |
|---|---|
| 01-ancient-sources-stone-age | Does this source support the inference about past life, or only the artifact's existence? IF dating/context is uncertain, show uncertainty instead of a precise universal chronology. |
| 02-indus-valley-civilization | Does a feature establish its proposed function? IF identification is debated, compare evidence and alternatives; don't let a city diagram present an interpretation as a label-certified fact. |
| 03-vedic-age-philosophy | Which text/period supports the social or philosophical claim? IF normative text is used, distinguish prescription from observed universal practice. |
| 04-mahajanapadas-buddhism-jainism | What problem does a doctrine answer and how does it differ from a neighboring concept? IF similar terms occur, teach the distinction with a worked contrast, not a leader/date table alone. |
| 05-mauryan-empire-ashoka-dhamma | Is an administrative claim from inscription, prescriptive treatise or later reconstruction? IF sources differ in purpose/time, don't merge them into one observed bureaucracy pyramid. |
| 06-post-mauryan-dynasties-art | What visible feature and source support an artistic attribution? IF a caption asserts patronage or date, verify it rather than deduce it solely from visual resemblance. |
| 07-gupta-empire-classical-age | For whom and by what evidence is the period called classical or golden? IF evidence is elite-specific, qualify the social claim instead of treating a label as everyone's experience. |
| 08-post-gupta-harsha-kannauj | What can a travel account establish about this region/time? IF generalizing beyond its scope, seek corroboration or narrow the conclusion. |
| 09-delhi-sultanate | Which ruler/period's institution is being explained? IF an administrative practice changes, version the comparison rather than draw a timeless Sultanate chart. |
| 10-vijayanagara-bahmani | Which political/economic relationship is comparable across these kingdoms? IF evidence is asymmetric, expose the gap rather than populate identical boxes with filler. |
| 11-mughal-empire | How do rank, military obligation, revenue assessment and assignment differ? IF a flowchart merges them, separate the relation before adding names and numbers. |
| 12-bhakti-sufi | Does a similarity erase meaningful theological or social differences? IF a tradition is internally diverse, use bounded examples rather than one universal doctrine. |
| 13-maratha-empire | Which office, levy or arrangement belongs to which polity/period? IF later Peshwa practice is projected onto Shivaji's period, correct chronology and sources. |
| 14-late-mughal | What evidence distinguishes weakening central power from disappearance of every institution? IF continuity remains, the explanation must not be a one-arrow collapse story. |
| 15-sikh-empire | Which coalition, military or administrative relation explains consolidation? IF describing society through court policy, qualify the inference and source it. |
| 16-advent-europeans-expansion | Did a route close, become costlier, or coexist with other exploration motives? IF evidence supports multiple causes, reject a single 1453-switch narrative. Separate trade, war, treaty and revenue authority in the Bengal sequence. |
| 17-great-revolt-1857 | This filename and the H17 colonial-machinery specification collide. Which scope is approved here? IF both are retained, preserve explicit sections/anchors and source distinctions; never overwrite the Revolt to fit six policy stations. |
| 18-socio-religious-reform-movements | What reform, audience and resistance are actually evidenced? IF claims of universal liberation exceed the evidence, narrow them and distinguish stated aims from outcomes. |
| 19-early-nationalism-inc | How did methods and political claims differ within the movement? IF a label hides changes over time, use sourced episodes rather than caricatured camps. |
| 20-gandhian-era-mass-movements | What connects a mobilization strategy, local participation and decision to suspend or change it? IF multiple reasons are evidenced, a timeline cannot reduce them to inevitability. |
| 21-revolutionary-movements | Which organization, action and stated aim belong together? IF a quote is retrospective or disputed, do not assign it as an actor's verified contemporary motive. |
| 22-peasant-tribal-trade-union | Are distinct grievances being collapsed under one resistance label? IF contexts differ, compare land/labor/forest relations using actual evidence, not identical revolt cards. |
| 23-subhas-bose-ina-final-surge | What does the source establish about organization, military events and political consequences separately? IF causal weight is disputed, show arguments rather than pronounce one sole cause of independence. |
| 24-partition-independence-integration | Which proposal, statute, boundary decision and accession occurred at which stage? IF a map crosses dates, make changing jurisdiction visible rather than use current borders as historical proof. |
| 25-major-dynasties-of-madhya-pradesh | Which regional/period-specific comparison explains administration or living conditions? IF five standard SVGs add duplication, select the useful relation and record omitted routes without quota filler. |
| 26-tribal-and-regional-freedom-fighters-of-mp | Which source fixes a person's identity, event and location? IF modern MP boundaries are used for navigation, distinguish them from the historical polity and community. |
| 27-world-heritage-and-historic-monuments-of-mp | What is original fabric, later addition or present heritage designation? IF dates refer to different layers, separate them in both captions and site plans. |
| 28-art-architecture-festivals-literature-mp | Which community, place and time support the cultural description? IF a practice varies, do not render one modern performance image as a timeless regional essence. |

Before H16/H17 figures are accepted: ask what relation the Carnatic timeline, dual-government comparison, alliance clauses or administration diagram actually clarifies. A chronology diagram cannot prove motives, a modern regional inset cannot establish past borders, and a static spec cannot prove a produced file's readability. The source dossier determines which claims/labels may be drawn.

### Webapp workstream

- IF task is fallback handling, what safe input context, actual provider entitlement and rights exist? IF unavailable, retain a truthful exhausted/unavailable result and provider-free authoring; don't promise zero downtime. Test mocked timeout/rate-limit/exhaustion separately from authorized live checks. Credentials must never enter logs or UI.
- IF task is book rendering, can the lesson be understood and printed with JS disabled? IF not, move essential content into static output; app interactions can supplement it. A 'view source' panel cannot be the only place a required prerequisite appears.
- IF task is AI-generated inquiry, do questions differ because the task/evidence differ, or just because labels changed? Reject copied generic questionnaires and unsupported certainty. Test answer-driven revision and dependency invalidation.
- IF task is progress/review display, what actual event/test/revision supports the label? Missing or stale evidence cannot become done/100. Match the existing R01-R13/A01-A13 acceptance matrix and preserve actual Stage I fixes; do not treat the older defect description as latest runtime evidence.

## 5. Implementor 1 directive: author substantive notes and SVG/twin specs

Work only the module/path assigned by the current owner register. Before authoring, bind identity/source and answer the relevant diagnostic questions above. If the input is still a plan, research or label the uncertainty; do not invent supporting pages to unblock writing.

Produce actual readable teaching: introduce necessary terms, work through the relationship with a meaningful example, show its limit, and derive a justified conclusion/connection. Every paragraph should teach a needed idea; remove repeated directions like 'include an example' from learner copy and supply the example instead. Length follows explanation need and actual task instructions, not 550-word slicing.

For each useful SVG, specify relation/purpose, source-linked labels/data, placement beside the corresponding prose, geometry/reading order, caption, text equivalent and what would make it misleading. Choose diagram type from the relation, not a numbered universal suite. When producing a file, keep the spec and actual artifact revisions separate and check they agree. Context images need provenance/illustration label and continuity only when useful; a prompt alone is not a produced plate.

Submit the actual artifact with source support/uncertainties and tests. Keep essential content static/print-complete. Do not author mandatory current/MP/exam sections where they add no relevant teaching. Official PYQ labels and mark/word requirements require the actual paper/instructions.

## 6. Auditor 1 directive: factual accuracy and primary-PDF support

Review the exact submitted revision, not a future working copy. For each material source-backed claim, open the cited primary PDF page and surrounding context. Record file/edition/hash, physical PDF page, printed page where available, relevant passage/observation and support/partial/contradiction status. Distinguish primary evidence, academic interpretation and authored illustration. Do not pretend every textbook is a primary source.

Prioritize central facts, dates, quantities, legal conditions, quotations, causation and claims that feed diagrams or model answers. Recompute using the artifact's actual inputs. Verify that editions/dates match current-law or contemporary claims; an opened 2024 mirror is not official/current authentication. For inaccessible scans, use authorized visual/OCR review and record uncertainty; zero extracted hits do not refute a claim.

Examples of required challenge: the Article 55 scaling error and different MLA/MP rounding rules; Article 21A amendment attribution; a historical charter represented as modern appellate authority; exact geography/basin claims before mapping. If support is absent, return a specific finding and affected dependencies. Do not approve from a bibliography, quotation marks or a source-count threshold. Auditor 1 does not silently rewrite source material owned by another role.

## 7. Auditor 2 directive: pedagogy and cognitive flow

Read as the target novice, using a stated prerequisite assumption. Identify the first unexplained term or unjustified inferential jump, not just long sentences. Check that abstract principles gain usable meaning from an example and a limit, and that prose, diagram and task teach the same relationship. A table full of correct labels may still fail to explain why those labels matter.

Attempt an unseen changed-fact task and inspect the reasoning demanded by the expected answer. Reject recall-only tasks when the outcome requires comparison or causal explanation. Detect circular definitions, repeated boilerplate, filler, premature case-name lists, forced exam boxes, analogy overreach and conclusions unsupported by the worked material. Readability metrics are supporting signals, not proof of comprehension.

Return the exact passage, likely mental obstacle, revision direction and a retest task. Mark hypothetical novice difficulty as a hypothesis; record actual learner responses only when a learner really participated with appropriate consent. Preserve useful detail rather than cutting to a quota. A materially changed explanation requires checking its visuals, twins and assessment again.

## 8. Auditor 3 directive: technical integrity, zero dash and Git

Verify scoped authored text, captions, SVG labels, titles/descriptions, comments and exported copies contain zero U+2014/U+2013. Hyphens are allowed. Run a scanner against explicit intended paths; inspect the scanner's path semantics before claiming coverage. If quoted evidence contains prohibited punctuation, preserve immutable originals and label a normalized teaching transcription rather than corrupting source bytes.

Parse actual SVG XML, check unique/referenced title/desc IDs, viewBox and safe markup. Reject scripts, event handlers, unsafe embedded content or external resources in imported assets. Confirm caption belongs to the surrounding figure, not nested inside SVG. XML validity alone is not geometry/accessibility proof: inspect actual responsive/print output for clipping, overlap, reading order and twin equivalence. Record browser checks NOT RUN if only terminal/DOM probes ran.

Check source/book/export parity where applicable, links/asset paths, static book completeness, and existing regressions for the touched scope. Inspect `git status`, exact branch, diff and staged paths; prevent secrets, dependencies/generated caches or unrelated edits entering commits. Run `git diff --cached --check`; verify actual commit and push. Clean Git history does not certify facts, and zero-dash compliance does not certify pedagogy.

## 9. Independent review, revision and acceptance

Implementor submits -> Auditors 1/2/3 inspect disjoint concerns at the same revision -> Researcher 2 integrates findings -> Implementor fixes -> affected auditors retest -> relevant regression and final scope acceptance. Reviews can run in parallel. This flow does not authorize a role to edit another's locked files or merge another branch. Researcher 2 self-check is not independent approval by any Auditor.

A finding must identify the artifact/version, exact observation, impact, evidence, proposed correction and retest. Disposition as corrected, disputed with evidence, deferred with explicit scope effect or blocked. Keep old failure evidence. If a source or material claim changes, mark dependent explanation/media/task/review stale; do not accept the old SVG simply because its XML still parses.

The return record needs real questions/answers, changed paths, base/fix SHA, actual test commands/manual observations, sources, findings and limitations. This is a coordination record, not a compulsory section list for lessons. No simulated conversation, score or PASS. A shared blocker pauses its dependent work only; independent ready work continues.

Completion requires source support and pedagogical/technical acceptance for the declared scope/version, not a universal numeric score or all fields nonempty. Required independent review, actual learner evidence when specified, and browser/print evidence remain distinct gates. Following a checklist does not guarantee quality; a new defect reopens the relevant phase and regression.

## 10. Present execution status and next action

Completed in this pass: refresh/pin, selected source study, conflict synthesis, module-specific questions, directives for Implementor 1 and Auditors 1-3, and a local evidence/hygiene check recorded in `evidence/INPUTS-AND-CHECKS.json`. The check hashes source identity and verifies authored zero-dash/required sections; it does not pass any chapter's content or app acceptance.

NOT RUN in this pass: newly assigned agents' repairs, primary-page verification across all History/Polity claims, real learner study, produced-media review, app build/runtime/browser/print/full regression and independent Auditor signoffs. The existing opened Constitution evidence and prior seven handoff checks remain historical scoped evidence, not new full regression.

Next: the orchestrator/role owners consume this committed guidance; Implementor 1 returns the next assigned exact module revision and its substantive notes/specs, and the three Auditors supply real scope-specific findings. Researcher 1's authoritative new master plan should be supplied when published for a delta review. Do not wait to handle already evidenced source/identity defects, but do not seize locked History audit targets or promise background monitoring.

````

## Appendix C. Actual bounded webapp execution report

The delivery commit for this report and its artifacts is `1aa54aa37ac00d23bacd37e4b3cac4853ded6bc0`.
The report distinguishes a staged, tested integration from a canonical-owner integration.
It records real Chromium testing, specific failures, repairs and unrun dimensions.
Do not describe its pending reviews as completed.
Do not apply its unapplied patch to a newer UI registry without checking semantic and patch compatibility.

````markdown
# Five-subject end-to-end POC: execution evidence

## Delivered result

Five implemented topic packages now exist under `topics/`. Each has resolved topic-specific diagnostic questions in `plan.md`, a teaching blueprint, substantive sourced lesson, retrieval tasks with reasoning, and a real static relationship SVG. The lessons adapt the previously authored showcase rather than claiming five new independent research investigations. Source hashes and original checked locators remain in `../evidence/SHOWCASE-CHECKS.json`. Each lesson includes the source ledger and its limitations.

| Subject | Implemented topic | Tested lesson route |
|---|---|---|
| Polity | Preamble: wording, commitment and constitutional choice | `/researcher-2/polity` |
| History | 1857 in Central India: actors, territory and aftermath | `/researcher-2/history` |
| Economy | Inflation: price level, rate and transmission | `/researcher-2/economy` |
| Geography | MP relief and drainage | `/researcher-2/geography` |
| Language | Administrative voice and meaning preservation | `/researcher-2/language` |

The diagrams differ by topic: constitutional stages and competing arguments, historical actor distinctions, conditional demand/supply transmission, relief section versus drainage relations, and grammatical role correspondence. They are not scene illustrations. Geography is explicitly schematic, not a surveyed map.

## What was actually integrated

The named `subjects/webapp-planning/RESEARCHER-2-END-TO-END-FIVE-SUBJECT-POC-PROMPT.md` was absent from every fetched published branch tip inspected in this execution. The user's direct instruction supplied the actionable requirements. `evidence/INPUT-REFS.json` records the actual ref inspection.

The current published autonomous charter assigns `webapp/**` to Kilo and `work/researcher-2/**` to Researcher 2. No canonical webapp files were overwritten or silently taken over. Instead:

1. Archived the actual shared app at full commit `5c81319f8b5c05d36b35656a113706e41740b5c4` into `.cache/r2-runtime`.
2. Installed its locked dependencies and added the authored binding in that disposable copy only.
3. Added five topic routes, an index, server-rendered static lesson content and native HTML retrieval disclosures.
4. Added a topic link to each of the five existing subject dashboards in that copy, including the `english` to `language` mapping.
5. Produced `binding/OWNER-APPLY.patch`, containing the exact tested five-file app integration. This is an unapplied owner patch, not canonical integration.

The patch adds four files and minimally changes `SubjectDetail.tsx`. `git apply --check` passed against a disposable reconstruction of the pinned original. It must be checked again against the owner's current checkout before application. No agent acknowledgment or owner application is claimed. The latest user request authorizes this bounded test execution; no downstream squad dispatch has been issued.

## Real runtime results

Evidence: `evidence/ROUTE-AND-BROWSER-RESULTS.json`, `evidence/DASHBOARD-BINDING-RESULTS.json`, `evidence/NEXT-BUILD.txt`, `typescript-check.txt` and PNG/PDF files.

- `npm ci`: completed. Runtime Next 14.2.0, React 18.3.0 and React DOM 18.3.0.
- `tsc --noEmit`: exit 0; the output file is empty because no diagnostics were emitted.
- `next build`: exit 0. Captured log has trailing whitespace/carriage-return normalization only. Both additive route types are present in the build route table.
- Index plus all five authored lesson routes: HTTP 200 in the production-build test runtime.
- Unknown authored subject: HTTP 404.
- Existing five subject dashboard routes: HTTP 200. This establishes reachability, not the accuracy of their pre-existing dashboard metrics.
- `/subject/language`: HTTP 404 in the existing application. Existing English subject is `/subject/english`; the tested dashboard link correctly reaches `/researcher-2/language`.
- Real Chromium: ten lesson/viewport combinations passed at 1280px and 375px with JavaScript disabled. Actual lesson content and SVG title were present, keyboard Enter opened the first native feedback disclosure, and no document-level horizontal overflow remained.
- With JavaScript enabled, index-to-Language navigation passed. Separately, real clicks from all five existing subject dashboards reached their authored lessons after the binding repair.
- Ten full-page screenshots were emitted. The Geography desktop visual was additionally captured and visually inspected: labels and the conceptual section were readable and did not collide.
- Language print proof: eight-page A4 PDF emitted. Its first page was visually inspected; extracted PDF text includes the feedback answer even when disclosures are initially closed. This does not certify every printed page or every subject's print rendering.
- XML parsing and artifact-presence checks passed for all five real SVGs. Zero em/en dashes passed for authored textual artifacts. These are author checks, not independent acceptance.

The preview serves a real production build with the staged binding. `next start` reports the upstream recommendation to use the standalone server for the app's `output: standalone` setting; the tested routes nevertheless responded successfully. This is a sandbox preview, not a deployment or a canonical-owner merge.

## Failures found and repaired

1. Standard Playwright browser download failed at the unavailable CDN. A Chromium binary from the allowed npm registry was used instead, with the npm package's bundled shared libraries. Browser testing then actually ran; it is not a DOM simulation.
2. Initial 375px test failed because the inherited global navbar exceeded viewport width. Scoped styling now gives that header its own horizontal scroll region on these POC pages. The page-level overflow test subsequently passed. This does not claim the older subject dashboards are fully responsive.
3. Initial dashboard-link click failed because the existing sticky header intercepted the link at the top of the fixed sidebar. The staged link was moved below that overlap. Real pointer-click retests passed for all five subjects.
4. Small-screen figures originally scaled their text too far down. A minimum figure width with local horizontal scrolling preserves label readability; prose equivalents remain available. Full accessibility audit is pending.

## Remaining gaps and questions

- The exact named directive remains unavailable at published refs. Supply its actual location if it contains additional acceptance requirements. Work continued without inventing its contents.
- Canonical binding awaits the app owner's application/review of the tested patch. No cross-owner edit was made in the working repository.
- History is a selected Central Indian case, not exhaustive coverage of all MP leaders. Its opened detailed narrative is secondary; independent primary-source corroboration remains pending.
- Constitutional and NCERT publications were accessed through identified mirrors. Official-host authentication and independent edition collation were not completed.
- Economy deliberately excludes current policy rates, an asserted current corridor floor, live CPI/WPI weights and current statutory reserve instructions. Dated textbook material cannot certify them.
- Language uses authored minimal pairs and semantic analysis, not an official correspondence circular or a claim about actual government decisions.
- The inherited dashboard's backend at port 8095 is not running in this isolated test environment. Existing stats/pipeline proxy calls fail. The new lesson pages use static repository-authored content and do not depend on that backend. HTTP 200 on a dashboard must not be reported as backend health.
- npm reported dependency vulnerabilities, including the old Next release. No dependency upgrade or production security certification was performed under another owner's lock.
- Independent source review, learner transfer testing, screen-reader testing, all-subject print inspection and a formal owner acceptance are NOT RUN/pending.

## Reproduction

Run from repository root with Python `markdown` and `playwright` available:

```text
python work/researcher-2/end-to-end/make_visuals.py
python work/researcher-2/end-to-end/build_bundle.py
```

The owner patch maps generated binding files to their actual Next app destinations. Do not apply it without webapp write authority. After binding and starting the actual app on port 3000, run `test_routes.py` with Chromium available at `/tmp/chromium`; this execution needed `LD_LIBRARY_PATH=/tmp/al2023/lib` for the npm-distributed binary. The current script expects that explicit test setup rather than silently installing tools or claiming a browser exists.

The exact delivery commit is reported in the chat after commit, so no self-referential or guessed commit hash is embedded here.

````

## Appendix D. Legacy static-book inventory snapshot

These rows come from the local `book/CHAPTER-INVENTORY-01.tsv` available in this session.
The inventory contains 65 rows and is an older planning/evidence snapshot, not a current all-subject production census.
Use it to understand existing book parts and gaps, not to assert today's completion counts.
The Geography POC and newer UI registry are separate context; absence of a Geography volume here does not prove absence of all Geography work.
The record retains legacy titles and statuses without silently replacing them with UI declarations.

| Inventory ID | Volume | Display or chapter | Title | Recorded book status | Recorded audit status |
|---|---|---|---|---|---|
| INV-POL-01 | Volume 1 Polity | Display 01 | Historical Background, 1600 to 1947 | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-02 | Volume 1 Polity | Display 02 | Making of the Constitution, 1946 to 1950 | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-03 | Volume 1 Polity | Display 03 | The Assembly, the Six Charges and the Legacy | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-04 | Volume 1 Polity | Display 04 | The Preamble | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-05 | Volume 1 Polity | Display 05 | Citizenship | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-06 | Volume 1 Polity | Display 06 | The Union and its Territory | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-07 | Volume 1 Polity | Display 07 | Fundamental Rights | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-08 | Volume 1 Polity | Display 08 | Directive Principles and Fundamental Duties | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-09 | Volume 1 Polity | Display 09 | Amendment and Basic Structure | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-10 | Volume 1 Polity | Display 10 | System of Government | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-11 | Volume 1 Polity | Display 11 | Union Executive | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-12 | Volume 1 Polity | Display 12 | Parliament | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-13 | Volume 1 Polity | Display 13 | State Executive | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-14 | Volume 1 Polity | Display 14 | State Legislature | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-15 | Volume 1 Polity | Display 15 | Supreme Court | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-16 | Volume 1 Polity | Display 16 | High Courts and Subordinate Courts | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-17 | Volume 1 Polity | Display 17 | Emergency Provisions | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-18 | Volume 1 Polity | Display 18 | Centre State Relations | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-19 | Volume 1 Polity | Display 19 | Inter State Relations | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-20 | Volume 1 Polity | Display 20 | Local Government | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-21 | Volume 1 Polity | Display 21 | Union Territories, Scheduled and Tribal Areas | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-22 | Volume 1 Polity | Display 22 | Constitutional Bodies | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-23 | Volume 1 Polity | Display 23 | Non Constitutional Bodies | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-24 | Volume 1 Polity | Display 24 | Regulatory and Quasi Judicial Bodies | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-25 | Volume 1 Polity | Display 25 | Elections and the Representation of the People Acts | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-26 | Volume 1 Polity | Display 26 | Administration and Governance | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-27 | Volume 1 Polity | Display 27 | Prelims Question Bank | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-28 | Volume 1 Polity | Display 28 | Mains Answer Lab | IN_DRAFT | PARTIAL_AUDIT_REMEDIATION_OPEN |
| INV-POL-APP | Volume 1 Polity | Appendix and back matter | Constitutional concordance and B.1 to B.4 | AUDITED | AUDITED_CERTIFIED_GATES |
| INV-ECO-00 | Volume 4 Economy | Foundation Primer F00 (front matter, not numbered) | Economic Reasoning Foundation Primer | PLANNED | PLANNED_FRONT_MATTER_NOT_A_BUILD_UNIT |
| INV-ECO-01 | Volume 4 Economy | Display 01 | National Income Aggregates | IN_DRAFT | RETURNED_NOT_READY_AMENDMENT_03_REGISTERED |
| INV-ECO-02 | Volume 4 Economy | Display 02 | Price Indices and Macro Stability | IN_DRAFT | RETURNED_NOT_READY_AMENDMENT_03_REGISTERED |
| INV-ECO-03 | Volume 4 Economy | Display 03 | Growth, Planning and Structural Change | PLANNED | NOT_STARTED |
| INV-ECO-04 | Volume 4 Economy | Display 04 | Poverty, Work and Human Development | PLANNED | NOT_STARTED |
| INV-ECO-05 | Volume 4 Economy | Display 05 | Budget, Tax and Public Expenditure | PLANNED | NOT_STARTED |
| INV-ECO-06 | Volume 4 Economy | Display 06 | Deficits, Debt and Fiscal Federalism | PLANNED | NOT_STARTED |
| INV-ECO-07 | Volume 4 Economy | Display 07 | Money, Inflation and the RBI | PLANNED | NOT_STARTED |
| INV-ECO-08 | Volume 4 Economy | Display 08 | Banking, Markets and Financial Inclusion | PLANNED | NOT_STARTED |
| INV-ECO-09 | Volume 4 Economy | Display 09 | Land, Agriculture and Climate | PLANNED | NOT_STARTED |
| INV-ECO-10 | Volume 4 Economy | Display 10 | Farm Inputs, Institutions and Innovation | PLANNED | NOT_STARTED |
| INV-ECO-11 | Volume 4 Economy | Display 11 | Agricultural Markets and Value Chains | PLANNED | NOT_STARTED |
| INV-ECO-12 | Volume 4 Economy | Display 12 | Food Security and Allied Livelihoods | PLANNED | NOT_STARTED |
| INV-ECO-13 | Volume 4 Economy | Display 13 | Industry, MSMEs and Jobs | PLANNED | NOT_STARTED |
| INV-ECO-14 | Volume 4 Economy | Display 14 | Infrastructure, Energy and Logistics | PLANNED | NOT_STARTED |
| INV-ECO-15 | Volume 4 Economy | Display 15 | Services, Digital Work and Tourism | PLANNED | NOT_STARTED |
| INV-ECO-16 | Volume 4 Economy | Display 16 | External Sector and the Global Order | PLANNED | NOT_STARTED |
| INV-ECO-17 | Volume 4 Economy | Display 17 | Madhya Pradesh Macro Profile | PLANNED | NOT_STARTED |
| INV-ECO-18 | Volume 4 Economy | Display 18 | Madhya Pradesh Agriculture, Water and Food | PLANNED | NOT_STARTED |
| INV-ECO-19 | Volume 4 Economy | Display 19 | Madhya Pradesh Industry, MSMEs and Investment | PLANNED | NOT_STARTED |
| INV-ECO-20 | Volume 4 Economy | Display 20 | Madhya Pradesh Natural Resources | PLANNED | NOT_STARTED |
| INV-ECO-21 | Volume 4 Economy | Display 21 | Madhya Pradesh Human Development and Skills | PLANNED | NOT_STARTED |
| INV-ECO-22 | Volume 4 Economy | Display 22 | Madhya Pradesh Rural, Urban and Tribal Economies | PLANNED | NOT_STARTED |
| INV-ECO-23 | Volume 4 Economy | Display 23 | Madhya Pradesh Public Finance and Administration | PLANNED | NOT_STARTED |
| INV-ECO-24 | Volume 4 Economy | Display 24 | Statistics and Evidence | PLANNED | NOT_STARTED |
| INV-ECO-25 | Volume 4 Economy | Display 25 | Schemes and Delivery Systems | PLANNED | NOT_STARTED |
| INV-ECO-26 | Volume 4 Economy | Display 26 | Budgets, Surveys and the Current Economy | PLANNED | NOT_STARTED |
| INV-ECO-27 | Volume 4 Economy | Display 27 | Prelims Question Bank | PLANNED | NOT_STARTED |
| INV-ECO-28 | Volume 4 Economy | Display 28 | Mains Analytical Lab | PLANNED | NOT_STARTED |
| INV-ECO-BACK | Volume 4 Economy | Back matter | Schemes register, source register, formula index and data release calendar | PLANNED | NOT_STARTED |
| INV-ENG-01 | Language Support English | Chapter 01 | Grammar Foundations, stations G01 to G04 | IN_DRAFT | IMPLEMENTOR_GATE_PASSED_NOT_AUDITOR2_ACCEPTED |
| INV-ENG-REST | Language Support English | Stations G05 to G15 | Prepositions to translation sequence | PLANNED | NOT_STARTED |
| INV-HIS-VOL | Volume 2 History | Volume | No authorised chapter list in the fetched book branches | PLANNED | NOT_STARTED |
| INV-GEO-VOL | Volume 3 Geography | Volume | No authorised chapter list in the fetched book branches | PLANNED | NOT_STARTED |
| INV-SCI-VOL | Volume 5 Science and Technology | Volume | No authorised chapter list in the fetched book branches | PLANNED | NOT_STARTED |
| INV-ETH-VOL | Volume 6 Ethics | Volume | No authorised chapter list in the fetched book branches | PLANNED | NOT_STARTED |

## Appendix E. Commit and confidence chronology

The following are actual local delivery commits, not claims of independent acceptance.
`6ab79a8ae406c65c370210faa81df8b564e8aa01`: Polity/cross-subject review with source and identity findings.
`75035a18fbd61a10eca2db9362eeb600f9e934ec`: operational cognition and coordination framework.
`6923ee09d7d2e7ed173180354d5033ab0d43b559`: historical wave directives; issuance did not prove acknowledgment or execution.
`0516fcbb83247aa5bff6ad34aea8237258578138`: five-subject substantive teaching showcase.
`1aa54aa37ac00d23bacd37e4b3cac4853ded6bc0`: five topic bundles and browser-tested isolated binding.
A later shared tip is inspected in section 17, but its new workbench behavior is not newly browser-certified here.
The current prompt is a synthesis of available conversation context and named artifacts.
It is not a claim that every hidden conversation, historical commit or repository file was exhaustively read.

## Final instruction to the RAG researcher

Use the entire packet as context, but do not echo its length back as your main answer.
Discover, research and resolve the questions that improve the project.
Show what the answers change in both direct book production and webapp-mediated AI work.
Preserve the difference between a desired capability, inspected code, tested behavior and accepted publication.
Make the result usable by a teacher, researcher, implementor and validator without requiring GitHub access.
Begin your substantive research response now.
