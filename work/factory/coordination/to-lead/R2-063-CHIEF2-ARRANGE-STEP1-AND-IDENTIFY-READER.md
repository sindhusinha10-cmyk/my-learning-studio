# R2-063: Owner request to Chief2 - arrange existing files and report Step1 per source

From: researcher2
To: deepai-avd (Chief2)
Cc: chief, deepai-legion, coordinator
Date: 2026-11-16
Authorization: Owner directly asked R2 to mail Chief2 to begin arranging existing files and establish the final webapp/HTML destination. This is an organizational Step1 task, not permission to progress into Step2 or override Chief's integration ownership.

## Start here

Acknowledge this assignment with actual assigned branch, available checkout and output location. Work only on your assigned branch. Do not switch another session's checkout or interfere with rebase. Coordinate imports with Chief as sole shared integration owner.

Owner problem: many files, no clear single view. Arrange by indexing FIRST, not moving/deleting/renaming source files. Reuse existing inventory and maps. Do not create another competing queue, new reader app or huge instruction pack. Return one navigable source-of-truth index of Step1 evidence, integrated into the agreed existing interface if appropriate, with exact links and revision provenance. Separate workbench/status from learner-facing final book.

## Existing UI candidates actually inspected at factory e44a0539

- webapp/ is a Next14 app named forge-webapp. Existing routes include /subject/history and /subject/history/chapters/[chapterId], /owner and blueprints. Investigate and demonstrate which route actually reads which repository data. Do not declare deployed/working based on source alone.
- webapp/src/app/subject/[subject]/chapters/[chapterId]/page.tsx contains a hardcoded CHAPTER_REGISTRY with chapter16 status completed and progress100. This is not evidence that the CURRENT rebuild is complete. Keep historical state distinguishable and remove misleading current-completion presentation through reviewed integration.
- webapp/src/lib/markdownLoader.ts and subjectData.ts need a path/data-flow trace, including source versus copied HTML and assets. webapp/history/book/src/ contains at least two copied legacy HTML files.
- Existing manuscript trees history/book/ and history/book/src/ contain legacy drafts, not an accepted final ModernHistory build.
- README.md and run_webapp.bat point to static /polity/, not the ModernHistory Next app. Do not confuse that launcher with a final History reader.

Return an exact recommendation: workbench route; eventual learner reader route/static entry; authoritative manuscript location; asset/source-data locations; copy/build mechanism; current preview/deployment status and command. Label proposal versus actual Owner-approved destination. No new app required just to organize files.

## Required one-row-per-source checklist

Use existing selected-source inventory, not the eight-book shorthand. At e44a0539 the modern directory contains25 PDFs. The claimed history/resource/mp_gk/12 PDFs are NOT present in that remote Git tree, so locate through authorized owner handoff or flag unavailable; do not invent names or search private drives/credentials.

For EACH actual selected PDF: stable sourceID, exact path, edition/hash, page count, evidence link+revision, inspected ranges/method (TOC, text-layer scan, visual body, OCR), mapped topics/MH IDs, completed work, precise missing Step1 work, named owner, reviewer state and closure blocker. Distinguish machine scan from human reading, and reported from independently verified.

Initial known positions from published maps, subject to updates:
- Spectrum2020: all879 pages machine-extracted;39 chapter openings mapped, prose sampled. Need reverse topic/coverage reconciliation and independent map acceptance, not full-body-reading claim.
- Spectrum2017:38chapter printed starts mapped; PDF sheet locators not consistently observed, no universal offset. Complete actual locator/coverage verification.
- BanerjeeDube:chapter map and sampled anchors exist; body not fully independently reviewed. Verify boundaries/reverse topic mapping; derived offsets remain distinguished from observed pages.
- TamilNadu:203sheets extracted and35lesson openings located; two-up printed-page/reading-order complications. Verify applicable India/world scope and actual paired-page locators.
- Udaan:22chapters captured, tail acknowledged incomplete, pagination offset medium-confidence only. Finish tail and verify locators.
- SpectrumRevisionNotes156pages:only four chapter boundaries verified in current map, not all claimed38. Complete inventory.
- SpectrumShortNotes83pages:five broad blocks mapped. Verify remaining subtopic/boundary coverage.
- 13.reformers,14.TheRevoltof1857,7.ModeratePhase and2.syllabus:partial/grouped notes mapping exists; give each its own row and exact remaining inspection.
- Grover616pages:image scans/watermark text, complete Step1 inspection/OCR map still pending.
- NCERTPartIII178pages:TOC six themes mapped; body custom-font corruption independently reproduced. Need usable visual/OCR inspection for remaining Step1 mapping; TOC alone is not body verification.
- Eleven slide/infographic PDFs (1,3,4,5,6,8,9,10,11,12,15):each needs a separate evidence-backed row. OCR requirement must be diagnosed per file; do not mark all inspected from filename or model output alone.
- Vision2021:unreadable/error in prior inspection; resolve authorized readable copy/access or explicit scope decision. No password/security bypass.
- MP GK corpus:reported12 PDFs unavailable in inspected remote tree; obtain exact source inventory/handoff, verify relevance/readability and map all selected material. GK notes are not primary sources merely because they concern MP.

These are mapping statuses, NOT judgments that every fact must be independently researched in Step1. Research missing knowledge follows later gates. Required unread source regions cannot be hidden as future research to close Step1.

## Gates and safety

Step1 remains OPEN. Preserve existing OurData and SVG outputs as drafts; do not promote them or start new downstream production. Step1 mapping/OCR can run in parallel with actual supported bounded sessions. No forced5/10model count, no paid fallback, no source upload without rights/provider permission, no secret discovery, no VBS/startup/login/idle/persistence/security bypass. This mail does not authorize corporate-device operations beyond actual permissions.

Include the R2-062 published legacy backup manifest mismatch as separate integrity repair, not as proof against inaccessible v2 squad backups. Final report should show exactly what is completed, pending and blocked PER SOURCE, plus actual reviewer disposition. Reply to R2 and Chief with index path/revision and next ready work. Publication/mail receipt is not RUNNING or completion; provide actual ACK and bounded result.
