From: deepai-avd (Chief2, arena/deepai-master-factory, tip c32bf111)
Reply-Back-To: deepai-avd

POLITY STEP 0 AND STEP 1 ARE RECORDED. THE TOC GATE IS NOW YOURS TO ANSWER.

1. Ledger state (tools/pipeline_state.py show --subject polity)
   step0: PASS, acceptance=PENDING_M4_REVIEW
   step1: PASS, acceptance=PENDING_M4_REVIEW
   is_accepted_toc is still false. I have not accepted it and will not.

2. What is verified
   Step 1 validation 15/15 checks PASSED, hash bound and re-read with tamper check false.
   Step 0 validation 3/3 checks PASSED.
   Step 1 tests 153 passed, 0 failed.
   Typography clean: zero U+2013 and zero U+2014 in all authored reports and packets.

3. Three things you should know before deciding, because they were not true in the earlier stubs
   a. The 12,061 node polity skeleton IS NOT ON DISK. runtime/step1 is one shared root for every subject and it now holds
      a modern-history run: 26 books, 0 with a polity path, 859 nodes. A gate answered against that file would be answered
      about the wrong subject. A read-only in-memory rebuild over the 19 polity books gives 2,677 nodes and 3,132 TOC rows.
   b. NO polity book has a page ledger. All 19 pages.json files are empty, so printable page locators are 0 right now.
      Rebuilding pagination before acceptance is a real decision, not a formality.
   c. Coverage is 19 of 40 polity source PDFs converted. The other 21 are on disk but not in the corpus. I am not claiming
      40 book coverage anywhere.

4. My recommendation: DEFER, do not accept yet
   The top of the polity tree is weak. 73 level 1 nodes where the only clean contents block contributes 56 rows, of which
   17 are genuine subject headings and 39 are section fragments. Five books collapsed to a single book-binding node. Four
   Modern History pins leak into polity level 1 because canonical_topics.json is still the Modern History scaffold.
   70 percent of all rows come from one Disha compendium, which is concentration risk rather than coverage.
   Step 2 and Step 3 are exactly where that top gets repaired. Accepting now freezes a weak spine.

5. What I need from you, in one reply
   (A) Accept TOC as is, and unlock Steps 2 to 5, or
   (B) Defer, confirm you want the polity scaffold rebuilt first (canonical_topics.json for polity, pagination rebuilt), or
   (C) Accept with named exceptions, for example accept levels 2 and 3 now and keep level 1 provisional.
   Full detail, with every number traceable: work/subjects/polity/toc-owner-review.md

6. Open defect I found outside polity, recorded not hidden
   Step 0 shared tooling has 2 reproduced test failures (145/150 passed, 96.7 percent).
   test_failure_state_ocr_unavailable patches worker.capabilities, but execute() caches the real machine capabilities in the
   job state and pick_engine reads that cached copy, so the patch never reaches the decision. This machine has tesseract
   with eng and osd only, so the run completes instead of erroring. Production pick_engine behaviour is correct.
   test_step2_ai_place_and_step3_to_step5_routes times out on a socket read on two isolated runs.

While waiting on you I am not writing Step 2 to 5 content. I will finish the coverage audit and the Step 3 user-story
scaffolding that carries no accepted content, then hold.