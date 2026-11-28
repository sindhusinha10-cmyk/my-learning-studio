# Stepwise workshop: current decision revision084

Owner correction after083: Step2 keeps source text as found; Step3 is the full teacher-style storytelling explanation, not merely arranged facts followed by an extra compulsory writing step. Research/reconciliation/arrangement support that writing internally. Latest explicit Owner instruction governs; older discussion was inconsistent and is not silently treated as approved.

## Current UI

18screens:9steps and9intervening validation gates. Source preparation, full empty skeleton, attributed placement, Step3teacherstory, alternative visualblueprints, actualvisualcandidates/Ownerselection, implementation, wholebookrelease and feedback. Detailed separate teaching screen from083removed. This does not eliminate factual/research/omission checks.

27real understanding questions replace generic accept/rework buttons. Questions cover source/final language, review scope, hierarchy appearance/depth, verbatim placement, source labels, Step3endpoint/style, visual alternatives/rasterpolicy/selection, readinglayout/export, releaseauthority/feedback and test sufficiency at EVERYgate. All include custom text. Source questions are not preselected. Latersteps are described in orderedactions and have exampleoutputs and handoffs. The example remains intentionally incomplete/unaccepted because actual research/source evidence is unavailable in the fixture.

Blueprint screen includes THREE actual SVGwireframe sketches: sequence+comparison, three explanatoryscenes, and meaningful multi-image-in-SVGcomposition. These are planning diagrams, not completed candidateartworks. Each needs source/claimbindings, layers/components, labels, alternative/equivalenttext, rights, mobile/print treatment, tests and tradeoffs. Owner may choose/hybrid/requestchange/reject after actual reviewedrenders. CandidateB/Care honestlynotcompleted; no fabricatedimageproviders or historical evidence.

Each stage and validation screen includes specific practical testprotocols: what to compare/run/inspect, exact evidence and failure conditions. AIquestions cover production plus independentfalsification, improvementdispositions, samplinglimits, retest/regression and version-bound signoff. No claim that describedtests ran on realbookmaterial. Methods include PDFfidelity vsblockaccounting, sources↔skeletoncoverage, privateprovenance, teaching/transfer, SVG/render/AT/print, integration/privacy and release/restore checks.

## Running and state

python work/design/book-builder-083/server.py

Directory083is retained for continuity; page says decisionrevision084. Binds0.0.0.0:8088. New defaultstate.cache/book-builder-084/decisions.json. Earlier082/083responses remain untouched; no automaticreinterpretation. BOOK_QNA_STATEoverride requires explicitprivatepath. Download backup: cachedstateis not guaranteedacrossenvironments. Draftsavepartial allowed; lockrequiresallquestions. Lockisdesignonly, not realbookacceptance; no authentication/tamperproofidentity, keepauthorizedpreviewprivate. Never put credentials/privatebookdumps inanswers. Do not run concurrentPythonwriters againstsamefile. Testsonlytemporary/mockstate.

ExistingNextintegration at/book-workshop uses083assets and optionalBOOK_WORKSHOP_084_STATE, defaultprivate084-decisions.json. Previous083/082stateenvvarsare deliberately not reused. Chiefmustdeployassets,setroot/privatepersistencestateasneeded,build/test actualexistingappandlinkit. R2checkoutdoesnotcontainfullfactoryapp; fullNextbuild/actualOwnerlocalhostdeploymentNOTverified. No bypassofpreviewtokenrestrictions. EmbeddedArenapreviewpreviouslyworked; useprovidedpreviewratherthanhardcodedexternalURL.

## Evidence

- PythonHTTPtemporary-statelifecycletestsPASS:invalid/incompletelock,save,staleupdate,lock,lockedwrite,export,history,pathrejection.
- jsdomsimulatedDOMtestsPASS:allrevisedtabs/questionsrender,fullhierarchyvisible,threeSVGblueprintwireframes,perscreenfeedbacksurvivesnavigation,allresponsesmocksave/lock. NoOwnerstatechanged. RunwithapprovedjsdominstallationusingNODE_PATH node test_ui.cjs.
- Actualbrowservisual/keyboard/screenreader/printreview,independentreview,realbooksourceverificationandcompletesetofrenderedvisualalternativesremainNOT_RUN/PENDING. jsdomisnotabrowservisualtest.

walkthrough.jsonisreviewablecontentandisembeddedinindex.html;keepbothconsistentwhenediting. questions.jsondefinesnewdecisionmeaning;newfuturechangesneedversionedanswerreconciliation. EXAMPLE.mdiscurrentfixturetext,notsourcequotations. The5,000+substantivelinearchitectureisstillpendingOwneragreement,notclaimedcompletedbythisworkshop.

## Original Claude and Kimi reference, added after Owner rejection of fixture prose

The initial view now opens "Claude + Kimi original example". It renders the entire archived Claude Economy v0.3 article in a sandboxed, script-disabled iframe, with both original SVGs and equivalent text. A matching unchanged Kimi Economy charter/context/misconception/visual-alternative/verification pack follows. Source revision, line ranges and exact excerpt hashes are recorded in ORIGINAL-REFERENCE-PROVENANCE.json. Raw original punctuation is preserved as source evidence; outer reader styling is added without editing the extracted article.

This reference is not independently verified current financial guidance. Original caveats, held claims, proposed unapplied fixes and pending review remain visible. No schema or Owner answers are changed by the addition. Original-reference discussion prompts are visible; comments can be saved in the existing overall question field.

A concrete mapping distinguishes what the originals actually supply (teacher draft, actual diagrams, charter, alternative briefs and test seeds) from missing whole-book skeleton, actual attributed source extraction, completed alternative renders and independent acceptance. Do not reverse-engineer a hypothetical Step 1/2 and claim those artifacts were actually produced by Claude or Kimi. Do not copy a teacher draft into the source transcript slot. The rejected small history fixture remains only a labelled draft; it is not the accepted teaching standard. Remaining final-book/asset review gaps in SELF-REVIEW-085.md are not closed by this reference addition.

Tests: excerpt hashes match, two original SVGs present, simulated DOM opens the script-disabled reference iframe and existing questionnaire lifecycle still passes. Actual visual/browser/accessibility and non-author factual review remain pending.

## Corrected reference segregation

The original-reference screen now has separate selectable records for the parallel KB track and all21 original stops P0 through P16 (including decimal gates). Each record shows Claude's exact original phase block and Kimi's exact phase block with line locators. These retain each author's goals, production inquiry, validation questions and return routes rather than replacing them with generic text. P10 retains Claude correctness/betterment distinctions.

Matching Economy artifacts are attached only where established: topic charters/context, source-opening checklist and pending verification, misconception hunt, Kimi alternatives, Claude P5 decision brief, actual P6 article, actual P7 figures/text twins, author repair notes, unadministered auditor pack and legibility arithmetic explicitly labelled not a measurement. P13 shows an assembled topic draft, never a full accepted book. Unavailable completed outputs remain explicitly missing. ORIGINAL-PHASE-SEGREGATION.json is the source-located record, embedded in index.html; it does not change the Owner decision schema or any saved answers.

DOM tests check22original records, P6 article view and both P7 SVGs, in addition to earlier lifecycle checks. This is still not a visual/independent source review or implementation of final asset/book acceptance.
