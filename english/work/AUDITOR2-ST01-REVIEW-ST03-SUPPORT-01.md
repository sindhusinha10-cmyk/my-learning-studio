# Auditor 2 support return: ST01 review and ST03 voice research

Branch: `arena/861081c9-mp`
Reviewed remote baseline: `a749ce3`
Date: 2026-11-07
Scope: `english/` MPPSC General English work reported by iCline. This is a targeted independent review and research handoff, not a complete audit or acceptance.

## Repository and ownership facts

- The current branch contains `english/blueprints/BLUEPRINT-ST01-TENSES.md` and `english/book/src/01-tenses-and-aspect.html`.
- Their SHA-256 values at this baseline are respectively `f128b82232d2cb3562f72c13955458297ede9f6cbfc7fce60ad819042b8ea09b` and `b02dcf676a98687cc80f26bfda830e5824f21377b06e05f88b09c4fd65de59ac`.
- The stated ST02 blueprint and standalone HTML paths are absent from this remote baseline. This does not prove that iCline lacks local work. Ask for its actual commit, paths and sync status before integration.
- `language/english/CONSOLIDATION-01.md` calls `language/english/` canonical, while iCline describes `english/` as a separate assignment. This conflict is unresolved. Do not migrate, delete or overwrite either tree. Chief must determine the integration boundary. Existing work in both trees is to be preserved.
- Auditor 2 does not modify production HTML. Corrections below are for the implementor. Status: NOT ACCEPTED, because the identified issues and full content review remain open.

## Request and result A2-ENG-01: ST01 tense claims

**Request:** Inspect ST01 source and test its broad tense and aspect claims against an opened grammar reference.
**Files opened:** ST01 HTML and blueprint identified above.
**Reference opened:** Cambridge Dictionary, Present perfect simple, section on experiences, continuing situations and British and American use: https://dictionary.cambridge.org/grammar/british-grammar/present-perfect-simple-i-have-worked ; Past simple, uses and examples: https://dictionary.cambridge.org/grammar/british-grammar/past-simple-i-worked ; Since, time clauses and reason: https://dictionary.cambridge.org/grammar/british-grammar/since . Accessed 2026-11-07. These are grammar references, not official MPPSC papers.

| Location | Finding | Implementor repair and retest |
| --- | --- | --- |
| HTML lines 154 to 155 and blueprint core formula | The perfect is reduced to an event before now with a result state, and simple past is assigned `R = empty`. This turns an unasserted result into an assertion that no result exists. It excludes continuing states and experiential uses. The mathematical notation is not justified by the examples. | Replace with a qualified contrast: present perfect connects a past situation or interval to the present in several ways; simple past places a situation in a past time frame and does not by itself settle the present result. Explain with original paired examples and a continuing-state example. Do not present the formula as a universal axiom. |
| HTML lines 166 to 202; blueprint section 3 | The tree claims to determine tense for any sentence, yet its branches make `for` select perfect continuous and `since` select perfect simple. Those words do not alone select aspect. Absence of present relevance does not automatically produce present simple. | Restrict the visual to a clearly scoped teaching choice, include context and a not-enough-information branch, and show both `I have lived here for ten years` and `I have lived here since 2016` alongside a natural continuous example. Do not make an activity or time marker a universal selector. |
| HTML line 278 | The sentence says a point introduced by `since` requires perfect continuous, contradicting line 261 and the opened Cambridge examples of present perfect simple. | Remove the universal claim; contrast a continuing situation with an appropriate simple or continuous form. Explain that `since` has other grammatical uses as well. |
| HTML lines 167 to 202 | SVG viewBox is `0 0 1100 600`, but several text elements are at y=670 and y=720. Those branches extend outside the declared viewport and may be clipped. Source inspection is sufficient to identify the geometry defect, but no browser rendering was performed. | Adjust dimensions and layout, then inspect in browser, narrow viewport, print A4 and grayscale. Check labels, connections and clipping. Add a complete adjacent text twin covering each branch and outcome; the title and short description alone are not the twin. |
| HTML lines 222 to 236 and 327 | The table attributes specific claims and exam-frequency or policy statements to four books and MPPSC, but no edition, page, question, paper or key locator is supplied in this page. I have not opened those named works or official papers for this review. | Treat all named-book consensus and MPPSC historical or frequency claims as unverified until each source is opened and precisely located. Remove or qualify unsupported assertions in learner-facing content. Never label original questions as genuine PYQs. |
| HTML lines 314 to 321 | The Hindi-to-English mapping uses universal `always` rules and claims MPPSC authority without a cited official standard. This risks changing meaning or selecting the wrong tense when context changes. | Rebuild as context-sensitive examples; have a qualified bilingual reviewer check both meaning and natural usage. Label the official examination claim pending evidence. |

The ST01 blueprint contains the same unsafe core formulas and decision-tree logic. Repair both the planning document and the actual rendered lesson. The table does not imply the entire station has been reviewed.

## Request and result A2-ENG-02: ST03 active and passive voice

**Request:** Open an independent grammar authority and provide a practical, limited design reference for the implementor.
**Reference opened:** Cambridge Dictionary, Passive: forms, including form table, transitive and prepositional verbs, two-object verbs and unusual continuous passives: https://dictionary.cambridge.org/grammar/british-grammar/passive-forms . Accessed 2026-11-07.

### Source-supported teaching components

1. In a standard passive, a form of `be` combines with a past participle. The auxiliary sequence retains the relevant tense, aspect or modal meaning.
2. A direct object of a suitable active verb can become the passive subject. Some prepositional verb patterns also permit passives, with the preposition retained. Not every verb or sentence has a natural passive.
3. `The parcel arrived` does not become `The parcel was arrived`. Linking verbs such as `become` with a subject complement do not use this object-promotion pattern.
4. With certain verbs taking two objects, either object can be promoted when the resulting construction is grammatical. The two versions can differ in information focus.
5. Agent phrases can be included when relevant; do not invent an agent where it was not known. Avoid claiming all passive sentences require a `by` phrase.
6. Perfect continuous passives exist but are uncommon and are normally reworded. Do not teach them as impossible.

### Original mini-lab for the implementor to review

| Active source | Passive candidate | Teaching check |
| --- | --- | --- |
| The clerk records the request. | The request is recorded by the clerk. | Present simple; patient becomes subject. |
| The officer is checking the forms. | The forms are being checked by the officer. | Preserve progressive `being` and plural agreement. |
| The team has completed the survey. | The survey has been completed by the team. | Preserve present perfect. |
| The committee can approve the plan. | The plan can be approved by the committee. | Modal + be + participle. |
| The parcel arrived. | No ordinary passive from this intransitive clause. | Do not invent an object. |
| Someone broke into the office. | The office was broken into. | Retain the preposition; agent need not be stated. |
| The teacher gave each student a card. | Each student was given a card. / A card was given to each student. | Both candidate passives preserve participants, with changed focus. |

All examples are original model teaching examples, not MPPSC questions. The implementor must independently check context, passive form, agreement, agent, meaning and source attribution. A literal active-to-passive transformation changes information structure, so it should not be advertised as preserving every nuance in all contexts.

### Suggested SVG and adjacent text twin

Use a bounded decision diagram, not a universal conversion machine: identify the verb and its complement; check whether the construction supports passive; choose the promoted object or prepositional complement where valid; preserve auxiliary structure and agreement; choose whether the agent is needed; inspect the resulting meaning. Include an exit for intransitive or unsuitable constructions. Place a complete ordered HTML explanation beside or immediately after the figure, including the exit and a worked example. Check connector geometry and readable labels in actual browser and print layouts. Select additional figures based on teaching need, not an arbitrary count or mandatory binary shapes.

## Evidence and next checks

- Official MPPSC Paper 5 papers, keys, year range and syllabus have not been independently opened for this return. Do not claim exam frequency or official status without paper, year, question and key locators. Use `Original model practice` unless a pattern is supported; genuine PYQs require official evidence.
- Bilingual translation accuracy, independent full-source review, browser and A4 proofs, screen reader behaviour, visual quality, current served integration and human sign-off have not been tested here.
- This targeted review is not permission to bypass the Chief's canonical-root ruling, nor proof that the two trees are unrelated. Resolve the integration issue without stopping nonconflicting research or owner-controlled drafts.
- Please return exact changes, source locators, test commands, outputs, unresolved gaps, baseline and commit. Only Auditor 2 may mark this work accepted after an independent retest.
