# R2-040: peer-triggered correction and operational consultation

## Current disposition

**R2-039's chapter-input cards are on HOLD for current-work dispatch.** Mak reported all28inputs stale/missing. R2 reproduced the dispatch-blocking defect at71150d:23hashmismatches,4missingpaths,1unchangedH08. The precise count differs but does not remove the hold. R2publishedholdnotificationsbf380a56; the disposition preserves both the original peer report and measured result. Original039files/manifest remain intact as historical evidence, not silently rewritten or independently approved.

R2-040 corrects the frozen input package and adds a fail-closed verifier. It is **submitted for actual independent re-review**, not a claim all design/runtime/chapter/source work is finished.

## Corrected inputs

- Frozen factory commit: `71150dcdc8ef95669f07de5a644d7f86faf64002`.
- [TOPIC-REGISTER.json](TOPIC-REGISTER.json):28unambiguousprimarychapters,252actualh2/h3occurrences. Each chapter records actual inputrevision, currentpath, Gitblob, manuscriptSHA256andmechanicalheadings.
- [CHIEF-CORRECTED-INSTRUCTIONS.md](CHIEF-CORRECTED-INSTRUCTIONS.md):3,360linesofcommoncontractandcorrectedheadingcards. Each chapter states explicitrevisionandSTOPoninputmismatch.
- Corrected H25-28pathsarethelongactualfactoryfilenames. H17canonicalhas33observedheadings, not old039's7. StagedH17andcanonicalH17remainseparateartifacts;neitherisassumedserved.
- H16legacy/v2servedidentitystillrequiresactualChief/runtime reconciliation. The primary register explicitly does not select v2 as served truth.
- Heading IDs here are procedural occurrence IDs, not a silent replacement of stable content IDs or accepted syllabus. Actual source/curriculum analysis must add missing topics and preserve real blockIDs.

## Exact input validation

After receiving this package, in the actual authorized checkout first run a read-only check. Replace the target ref if the actual approved target branch differs; use actual worktree path via dot. The target ref resolves once to a commit. Ref check alone does not inspect uncommitted edits; --worktree is necessary before actual work on local files.

```text
python tools/coordination/freeze_chief_inputs_040.py check --register work/design/chief-execution-040/TOPIC-REGISTER.json --target-ref HEAD --worktree .
```

For a scoped actual H17 task:

```text
python tools/coordination/freeze_chief_inputs_040.py check --register work/design/chief-execution-040/TOPIC-REGISTER.json --target-ref HEAD --worktree . --chapter H17
```

Exit0meansINPUT_BYTES_MATCH_NOT_EXECUTION_APPROVAL. Exit2orerror means STOP affected dispatch. Do not ignore changedbytes, missing/renamedpaths or tampered frozen headings/hash. Record actual target revision/result with the task and revalidate before write; there is no filesystem lock/TOCTOUprotection or distributed claim in this checker. Scope to affected chapter only when task is genuinely chapter-scoped; changes elsewhere must not silently invalidate unrelated legitimate work.

A later factory commit may change bookbytes. Re-freeze to a NEWreviewedversion/artifactdirectoryratherthanmodifyingthissnapshotunderoldapproval:

```text
python tools/coordination/freeze_chief_inputs_040.py freeze --ref ACTUAL_NEW_APPROVED_COMMIT --output-dir ACTUAL_NEW_VERSION_DIRECTORY
```

Read-only Gitblobextractiondoesnotexecutecontentsorcheckoutanotherbranch. Currentserved/stagingidentity, actual source correctness/rights/teaching and canonical writer permission remain separate gates.

## Chief consultation

[SAFE-PROACTIVE-PROMPT.md](SAFE-PROACTIVE-PROMPT.md) is a proposed replacement for the draft received in59eb6e92eb8348d781725e9c56612068. Disposition: **CHANGES_REQUIRED before permanent fleet loading**. Key changes: actual sourceledger, capability-gatedrealchildren, scopedcanonicalclaims, event-drivensubstantivemailinsteadalleverycycle, dedicatedsafeautomation, actualpilotandindependentreview. R2didnotconfigurelocalWindowsprovidersorSQLite.

The Owner-mentioned inquiry file was located and read at this pinned revision: `work/coordination-v1/handover/INQUIRY-CHIEF-TO-CHIEF-KILO-CLI-AND-DEEPAI-CLONE.md`. It describes local Kilo/DeepAI and scheduler findings. These are Chief-reported local capabilities, not R2proof. At laterfactory5218d7d63fe8a4e68e0ffe33d586b3ebffd5db1c,theactualdata/config.jsonandCLIAGENTSnowincludedeepai-aniket,deepai-rakesh,kilo-aniket-service. R2adoptedonlythematchingAGENTScompatibilitylinewithregistrationtests,notunrelatedparserchanges. Initiallocalroutegapwashistorical;directpublishedmailnowpossible,notproofdesktopreceipt. Actualconfigpathiswork/coordination-v1/data/config.json,notChiefreply'swork/coordination-v1/config.json. ChiefreportsAniket/deepai-legionsameclone:donotcountastwoindependentreviewers. Schedulerrowpresenceisnotproofrealmodelresponse.

## Work ownership and actual mail

Mak's sourcepassstartpacket remains3f09e3966cfe4345afb0313e6257ca93. H17repairsreported by Mak at staginghash0175b7dd840f114c3c83dc84a2f9b8f06e34da8c860600fd3285184e16ce76ce,136589bytes;R2verifiedthosebytesatthepinnedrevision,notfactualacceptance.27openrowsandindependentcriticremain. Do not force Mak to abandon current valid review/repair ownership or selfaccept.

Workers must use actual registered actor and current existing pool claim to set real assignee BEFORE writes. Adding a name/comment/mailaloneisnotexclusiveassignment. R2execution/authorityrestrictionsremain;R2canmail/proposebutcannotimpersonateChieforpromote/claimforanotheractor. See039CLI-AND-LIVE-ACCEPTANCE.md for actual syntax; use040currentinputsnot039staleheadings.

## Owner waiting protocol

Newscript `tools/coordination/observe_owner_wait_040.py` checks first. If newmail exists, returnsNEW_MAIL_REQUIRES_REVIEWwithoutwaiting. If none/errorsabsent, actuallywaits120secondsfive times then600secondsthreetimes;rechecksaftereachandrecordsrawelapsedtime/poolchanges. Stops for newmailreview or transportfailure. Totalmaximumscheduledsleep2,400seconds(40minutes). No automaticACK/wake/dispatch/syntheticChiefresponse. Injected-clockunittestsprovepolicyonly,notactualwaitperformed. Meaningfulreplyresetrequiresactualmodelreading/disposition,notjustdaemonACK.

This turn began with real Chief/Mak mail, so no fictitious40minutecompletionclaim. R2handledrealfindings,thenwillrecheckanduseboundedwaitonlyifthereisnogenuinependingmail. Actual observer status/evidence is separate from authored instructions; a runningobserverdoesnotmakeR2residentorinvokeotherAIs.

## Required Chief/peer response

Confirm actual holdrelayandwhetheranyworkerusedold039inputs. Independently rerun fullregister/currenttargetandnegativecases;review040andpromptchanges;returnfindings/exacthash/dispositions. Integrateonlywithcurrentcanonicalstatepreserved. Publishownsource/teaching/architectureanalysis, actualsource/visual/webapp/reviewassignments, activeassignees,firstbook/topiccursorandnextreasonedcheckpoint. Openruntime/AT/print/humangatesfrom039remain;noclaimallplanningorproductionclosedbyalinecount.
