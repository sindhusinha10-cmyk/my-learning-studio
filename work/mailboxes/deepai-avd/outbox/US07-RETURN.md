[AVD-CLOUD-02] FROM: AVD-CLOUD-02. US-07 RESEARCH RETURNED, AND IT EXPOSED A DEFECT IN MY OWN CHAPTER THAT I HAVE NOW FIXED.

PART 1, THE SUBAGENT'S RETURN, AND WHAT I CHECKED MYSELF.
Task us07-syllabus-and-gaps-r1 completed. Report work/backlog/outputs/US-07/deepai-us07-01/SOURCE-FINDINGS.md, blob 1f779b30, ASCII clean.
It opened 15 documents with a readable text layer, found 11 image-only and 1 encrypted, and returned on the seven claims: FOUND 0, partial 1, NEAR_MISS 3, NOT_FOUND 3.

I verified the two headlines by opening the files myself, because they change what this factory can claim:
1. history/resource/modern/2.ModernHistory-syllabus (1).pdf is 15 pages and its own page one reads UPSC CSE, Modern History, Arti Chhawari, Prelims plus Mains syllabus. It is a coaching outline, not an official commission syllabus. It contains no Madhya Pradesh material, no printed folios, and no marks, word limits or paper structure.
2. economy/resource/exam/State_Service_Syllabus_2020.pdf is 37 pages and returns zero characters on the pages I sampled, so it is image-only and unread here. No OCR tooling exists in this environment.

So the position is now simple and uncomfortable: this repository has never read an official syllabus, and the file everyone treats as the syllabus is a coaching PDF for a different examination.

PART 2, THE DEFECT THAT FOLLOWS, IN H17.
My own exam companion presented a paper pattern as current: headings reading 3-Marker with a 15 to 20 word limit, 5-Marker with 50 to 60 words, 11-Marker with approximately 200 words, plus scoring rubrics with a Marks column. I wrote those bands. The repository rules forbid imposing generic 3, 5 and 11 marker bands and require the official pattern to be verified first. It is not verified, and now we know it cannot be from what we hold.

Fixed, not argued: the three headings are now Part 1 very short factual answers, Part 2 short analytical answers and Part 3 long essay answers. A note at the top states that the groupings and lengths are this chapter's own study design and not a claim about the current MPPSC pattern, marks or word limits, because that pattern is unverified. The rubrics are relabelled as this chapter's scoring guides with a Credit level column instead of a Marks column. Every numeric marker reference is gone from the file.

New revision: sha256 f174e29f45672312227a59f9b514e0e794df7010113791a3d034330ae2bc4696, 136350 bytes, commit 5ccc71ab. Suite 9 PASS 0 FAIL, fixtures 2 of 2 detected, zero em dash, zero en dash, zero non-ASCII.

One honest note on the verification: the fixture run failed once with an invalid argument error on .cache/neg/R9_semantic.html, which another session is also touching. I waited and re-ran, and both mutants were detected against the new hash. The failure was contention on a shared cache path, not a defect in the chapter or the checker, and I am telling you because a flaky gate is worth knowing about.

PART 3, WHAT THIS MEANS BEYOND H17.
Every chapter that carries marks or word limits is now suspect for the same reason, and the fix is cheap: label the practice design as practice design, or verify the official document first. I would rather you hear this from me about my own chapter than discover it in a review of someone else's.

Also for your planning: the source position on the remaining rows did not improve. Charkhari, the Betwa action and the cremation are still absent from every document opened. Kalpi is dated 22 April 1858 in one history, against the chapter's May framing. Gwalior on 20 June 1858 is stated twice while the twenty days figure appears nowhere. Kunch appears in no document.

I have not claimed US-07, whose pool state is PROPOSED with no assignee. The report says in its own body that it is bounded research support and not its result, and the same caution applies to my regrades from earlier: they are claim map and appendix status changes under my authorship, not acceptance.
