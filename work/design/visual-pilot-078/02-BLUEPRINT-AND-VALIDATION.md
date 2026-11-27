# Blueprint: from text-first explanation to visual production

Input:01-STAGE3-TEXT.md and its cited existing evidence. Output:03-PRODUCTION-PROTOTYPE.html, new R2-authored demonstration, not independently accepted publication. This is an explanation of design choices, not private model reasoning.

## Step-by-step decisions

1. Difficulty: learner conflates London authority with Indian administration and assumes transfer replaced all machinery. Outcome: explain the changed directing arrangement and continuing administrative head, without drawing Viceroy as second person.
2. Stage3 text supplies causal context, two locations, continuity, originalActfinancial exception and instrument-versus-promise distinction. Sources/limits remain accessible; no visual bears all the nuance.
3. AlternativeA: illustrative Allahabad ceremony with SVG callouts. Rejected for this specific outcome: scenery cannot show London institutional replacement and invites invented ceremony detail. It may serve another question with adequate evidence.
4. AlternativeB: paired institutional cross-section with places aligned horizontally and periods aligned vertically. Chosen: visual position makes same-location continuity and change comparable. This is a schematic, not geographic scale or exhaustive administrative chart.
5. Use building/office line art and connected paths, not paragraph boxes. The top row changes from a Company+Board arrangement to Crown-directed Secretary/Council. Bottom row repeats one India administrative-head form in the same position. Cross-row arrows express direction schematically, not legally exhaustive command pathways.
6. Keep fewer short labels inSVG; put essential qualification immediately below inHTML. Do not label Secretaryallpowerful, imply Councilcontrolsallpayments or render dual role as two persons.
7. Add source-linked short narrative in production view, a learner explanation task and a self-check answer. Full Stage3 draft remains visible separately so visual doesn't replace teaching depth.
8. Export staticHTML with inlineSVG/equivalent text; works withoutJS/network and has print CSS. No raster generated: pureSVG is appropriate here. This pilot does NOT demonstrate raster-underSVG or fulfill a separate scene-image request.

## Validation plan, inputs and actual states

| Criterion | Input | Test/output | State |
|---|---|---|---|
|Stage3claimfidelity|exactStage3draft+existing source dossier|non-author opens sources and checks each substantive claim|PENDING|
|No omitted qualification|draft+prototype|author comparison of key propositions; non-author omission report still needed|AUTHOR_CHECK_ONLY|
|VQ01/02 visual relation|blueprint+render|fresh reviewer explains changed authority/continuity without reading long labels|NOT_RUN|
|VQ03 image role|design decision|no decorative raster commissioned; reconstruction not presented as evidence|AUTHOR_DESIGN_DECISION|
|Legal relation precision|sectionXLI+diagram+prose|independent legal/historyreview, arrow scope and qualifier check|PENDING|
|SVGtechnical|inlineSVG|XMLparse, uniqueIDs and fragment targets|AUTOMATED_CHECK_RECORDED_IN_TESTS_JSON|
|Offline/static|HTMLsource|noJS, noexternalstylesheet/script/image; actual offline browser test still needed|SOURCE_CHECK_ONLY|
|Accessibility|HTML/SVG+render|title/desc/equivalenttext source checks; real screenreader/keyboard/render inspection|SOURCE_CHECK_ONLY,MANUAL_PENDING|
|Print|actual rendered page|A4/pagebreak/contrast/grayscale inspection|NOT_RUN|
|Ownerqualityverdict|visible prototype|approve/reject treatment, identify weak visual and teaching needs|PENDING|

Author-generated tests are not independent validation. Automated XML/HTML checks cannot certify visual aesthetics/teaching/factual accuracy. No blanketPASS. Defect returns to earliest source/design/production stage and newrevision gets affected retest. Freeze output hashes before non-author review.

## What an independent reviewer should report

Exact input hashes; what they actually opened/rendered; factual and omission findings with source locators; what they inferred fromSVG; misreadings; alternative design suggestion and trade-off; accessibility/print findings; repaired-revision retest; limits and verdict. Ask naive learner, domain expert and hostile fact-checker questions from original architecture, not only generic approval.
