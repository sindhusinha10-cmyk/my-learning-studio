# Self-review085: workshop does not satisfy the agreed end-to-end showcase

Verdict: FAIL / REWORK REQUIRED. This is an author self-review, not independent validation. Reviewed current index.html, embedded walkthrough, questions.json and Python save/lock implementation at35dd33f6. No actual browser visual/accessibility review or complete historical source review is claimed.

## Specific findings

| ID | Severity | Finding | Code/content evidence | Required correction |
|---|---|---|---|---|
|R01|Critical|No inspectable complete final book/example deliverable|s7.out is a short LEARNER-VIEW DEMONSTRATION string; draw uses documentCard/pre rather than assembled chapter content|Provide a genuinely assembled, bounded complete example with TOC, all defined headings, full text, captions and actual selected assets. Do not call a partial fixture a final book.|
|R02|Critical|No distinct final data/text acceptance|feedback renders requirement questions; save/lock only persists answers and locks DESIGN responses|Separate output-review records for exact content versions with accept/request changes/reject, comment, history and actual gate eligibility. Do not reinterpret a design answer as content approval.|
|R03|Critical|No actual candidate selection or SVG/image acceptance|s5 shows three planning wireframes; s6 says candidateB/Cnotrendered; no persistent selectedassetID|Show actual rendered alternatives with stable asset revisions, individual review controls, hybrid/rejectall support and selection bound to the assembled preview. Only provided actual assets can be accepted.|
|R04|High|Blueprints are not complete finished alternatives|visualPlans displays schematic rectangles including document/map placeholders|Label sketches as plans; generate or source authorized appropriate finished candidates before presenting a final choice. Images need genuine rights/provenance; absence must remain explicit.|
|R05|Critical|Worked example never reaches a complete successful end state|s3 includes consequential RESEARCH GAP; s7 repeats incompleteness; all reviewfixturesblock|Choose an adequately scoped authorized example, inspect sufficient evidence, complete required research and show every transformation. Preserve a separate failed/repaired example without making the entire end state permanently incomplete.|
|R06|High|Step2text and finalview are not structurally synchronized|s2.out is outline plus selected destinations as appended text; no actual node-bound finalreader|Use one shared hierarchy/source-block/passage/asset model and render stages from versioned snapshots. Every reviewed passage/asset maps to the same nodes.|
|R07|High|Validation is a plan rather than observed findings/repair/retest|gate.out says illustrative and no real independentreview; test lists describe futurechecks|Show actual available test evidence and honestNOT_RUN separately; simulated pedagogyexamples must not stand in for a real independently reviewed artifact.|
|R08|High|Ordinary prose/notes dominate the showcase|documentCard renders all stage.out as preformatted text, with long operationalcards following|Keep a prominent rendered BookReader and actual assetcandidate area. Place comprehensive method below/in expandable sections without substituting it for results.|
|R09|High|Finalapproval chain is missing|lock is only a global design-response lock; no version-bound text/asset/bookreviewstate|Textreview -> assetcandidatechoices/reviews -> assembledexampleinspection -> required independentchecks -> explicit finalOwnerdecision. Changes mark dependent approvals stale and require appropriate retest.|
|R10|High|Tests do not establish user success|test_ui.cjs uses jsdom and mockstate; Python tests save/lock but not content/assetapproval or actual browserreading|Add real browser/layout/keyboard interaction checks and artifactreviewstate tests. Existing passing tests mean only the implemented questionnaire flow works.|

## What does work, without overstating it

- Step/gate navigation and stage-specific operational instructions exist.
- Step2preserves illustrative sourcewording; Step3has been relabelled to teacherwriting as latestOwnerinstructed.
- Understandingquestions and customsuggestions exist.
- Design-response save/export/lock behaviour has temporary/mock tests.
- Blueprint wireframes and one localtimelineSVG exist, labelled as demonstrations.

These do NOT close any critical finding above.

## Repair definition, before another implementation claim

1. Freeze earlier questionnaire answers and state. Do not treat this review as permission to silently replace questions or discard feedback.
2. Model one coherent bounded bookexample: hierarchy, sourceblocks, placedpassages, completedteachertext, sourcebindings, alternatives, selectedassetversions, reviews and releasecandidate. Use actual inspected authorized source evidence; no fabricatedquotes/locators. If only fictionaldata isavailable, label it consistently and allow only demonstrationapproval, not productionacceptance.
3. Implement FinalBookReader with actualTOC/headings/paragraphs/captions/embeddedassets and a clean fullwidthmode. Include an evidenceview and stagecomparison. No '[contentgoeshere]' or incompletebranch presented as completed.
4. Add separate textreview, perSVG/perimagecandidate review, selection, and assembledbookreview. Persist entityID, version/hash, disposition/comment, timestamp and claimedactor. Identity/authentication limitations explicit; do not describe a private-preview button as secure verifiedOwneridentity.
5. Make assetselection update the assembled preview. Keep lastacceptedrevisionhistory; changed content/assets invalidate dependent approval. A selectedcandidate is not automatically factually/a11yaccepted.
6. Show readinessblocking separately from reviewability. Owner can requestchanges anytime. Productionacceptance cannot bypass pending required independenttests, unresolved consequential contentgaps, missingrights or lackofactualartifact.
7. Add real tests for reviewpersistence, revisionbinding/staleness, blockedproductionacceptance, selectionintegration, rejected/missingassets and independentreviewrequirements, plus actualbrowserreading/controls/keyboard/responsivechecks. Authorunitchecks are not independentacceptance.
8. Only report complete when a user can actually inspect the finishedboundedexample, choose among actualvisualalternatives, recordseparatereviewdecisions and see exact finalassembly/readiness. WholeModernHistorycompletion is a different claim.

## State of broader deliverables

No complete productionbook, independentlyacceptedchapter, completedSVG/imagealternativeset, realassetapprovalflow or5,000+substantivelinearchitecture is delivered by084. Do not mask these absences with more cards, labels, manuals or passingquestionnairetests.
