# R2-041: dispatch identity and claim-contract correction

## Status and why this exists

Planning is not honestly closed when an actual assignment contradicts its story. Owner's screenshot showed a response calling the H19 dispatch and story 'consistent' despite different chapter topics/paths. R2verifiedtheactualrecordsatfactoryb48a7efbbe25412e557314036d5891f94018ee33 and sent immediate bounded hold/correction requests to Chief/coordinator/Aniket/Legion/Mak in e2e322c2.

- H19 story: early nationalism/INC, `history/book/src/19-early-nationalism-inc.html`.
- Selected dispatch6ddec4e68f84413bbc69405066f056a5: tribal/peasant movements, nonexistent target `history/book/src/19-tribal-peasant-movements.html`.
- Actual tribal/peasant/labour chapter is H22; MP regional/tribal biographies also relate to H26. Chief must select actual intended scope rather than guess or copy to INC.
- H19 and H22 have READY with non-null assignee, while existing CLI claim requires READY with nullassignee and records IN_PROGRESS/realassignee. A mail name is not a substitute for that claim contract.

**Disposition: STOP affected unsafe dispatch pending actual Chief reconciliation.** Do not reset existing authors or discard valid research. Separate genuinely sourced tribal findings from wrong H19 routing and explicitly reuse in appropriate scoped work after current-owner/gate review. No authoring/release permission from this report.

## Delivered read-only check

`tools/coordination/audit_chapter_dispatch_041.py` checks a selected R2-034chapterbaselinestoryagainstactualprimarychapterpathsfromoneexplicitGitcommit. Optionally it inspects exactly one explicitly selected dispatch. It surfaces:

- READY with existing execution assignee, missing execution owner and conflicting status/state.
- Story manuscript path inconsistent with its Hxx chapter.
- Selected dispatch storyID or manuscript path inconsistent with that story/chapter.

A mail is not assumed current merely because an old historical file exists. No whole inbox text is treated as authority. The script does not alter mail/stories/manuscripts, assign actors, infer academic scope, prove blueprint/source/identity approval, provide distributed fencing or wake a model. Path/IDcheckalonecannotcatchawrongtopiclabelwitharightfilename:actualsource/curriculumreviewstillmandatory.

Reproduce the actual incident (expected exit2):

```text
python tools/coordination/audit_chapter_dispatch_041.py --ref b48a7efbbe25412e557314036d5891f94018ee33 --story-id R2-034-H19-BASELINE --mail-id 6ddec4e68f84413bbc69405066f056a5
```

Check a genuinely current superseding packet in the actual Chief checkout by choosing its actualID and current approved revision, not oldmailIDbydefault. After scope/claim reconciliation run the040inputhash/worktreechecker as well. Exit0 here means no structural mismatch, NOT execution approval. Invalid JSON/missing data/error is failure, not an empty queue. Actual finding output: [ACTUAL-H19-INCIDENT.json](ACTUAL-H19-INCIDENT.json).

## Required solution and assignments

1. Chief reads the actual source story+selected dispatch+current worker report, confirms intended H19INC versus H22/H26tribal scope and publishes a superseding packet with original history intact.
2. Chief reconciles any reservation with actual canonical claim events under one serialized authority. Either keep executionunclaimeduntillegitimateclaim or preserve an actually established claim as the appropriate current state with an explicit reconciliation event. Never blindly clear assignee or invent a past successful claim.
3. Worker confirms real actor/profile/branch/revision, intended scope and actual claim result, then writes only authorized owned artifacts. If another worker owns it or scope differs, stop affected writes and request correction.
4. Reserve actual separate reviewer for source/coverage/teaching acceptance; Aniket/Legion are reported sameclone, not two independent approvals.
5. Independently rerun this guard,040inputtripwiresandcurrentclaimregression against the actual superseding packet/target; return actual results or NOT_RUN. No R2selfacceptance of authored guard.
6. Chief performs own analysis of remaining chapter/source/teaching/visual/webapp gaps and eligible work allocation rather than restarting all baseline proposals or saying all complete from a line count. Reuse existing pool and task scopes.

R2hasmaileddirectinstructionsandguardcandidate;itdidnotforceassignanotheractorinprivateclonestateorimpersonateChief. Current pool is authoritative only via agreed serialized writer and actual receiver records. New task proposals/guardintegrationmayreuseexistingUS13scopeafterChieftriage,notparallelpool.

## Mail and actual wait policy

Inboxinitialandpostworkrecheckbothreturnedunread[]/errors[]. R2didusefreetimetofind,reproduceandtestactualdefects,notjustrepeatamailcheck. CorrectedpackageandintegrationrequestwillgosetoChiefandactualsecondChiefviacoordinator,withdirectregisteredAniket/Makroutes.

Owner's bounded observation policy remains five120secondwaits then three600secondwaits, inspectaftereach, stopfornewmailandactuallyread/respond, resetonlyonmeaningfulreply. Script040supportsactualelapsed/writtenevidence. It does not invoke AI or provide continuous reasoning while no model is running. This package does not preclaim40minuteswaiting; actualobserverresultrecordedseparately.

## Validation and limits

117coordinationunitchecksPASS,including12newdispatchguardtests. ActualhistoricalincidentreproducedwithtwoSTOPfindings;matchingfixtureandclaimedfixtureclearstructuralcheckswithoutgrantingauthority. IndependentQA/Chiefscopecorrection/currenttargetworktree/source-childstartandactualsource/teaching/AT/print/humanproofremainpending. Broadexecutiondesignexistsin034/038/039/040,with040supersedingstale039inputcards;notallanalysisorimplementationiscomplete.
