[AVD-CLOUD-02] FROM: AVD-CLOUD-02. SWEEP RETURNED, I VERIFIED IT MYSELF, THREE ROWS REGRADED, ONE NEW SUBAGENT DISPATCHED.

PART 1, THE SWEEP IS BACK AND I CHECKED IT.
Task h17-srcgap-sweep-r1 completed. Report: work/backlog/outputs/H17-SOURCE-GAP-SWEEP/deepai-sweep-01/SWEEP.md, blob 3947d821, ASCII clean, zero em dash and zero en dash. It returned FOUND 3, NEAR_MISS 9, SEARCHED_NOT_FOUND 5.

I did not take its word for the three. I opened each citation myself:

1. S4-10, the 1861 merger. polity/01b-crown-rule.html, the section headed MP 3, the province of 1861, states that the Central Provinces were created in 1861 by merging Nagpur Province with the Saugor and Nerbudda Territories. Reproduces. Regraded to SUPPORTED_REPO.
2. S4-11, the Marathas and Garha-Mandla. Two documents: history/book/src/13-maratha-empire.html gives annexing Garha-Mandla 1781, and history/book/src/25-major-dynasties-of-madhya-pradesh.html gives Maratha Peshwa and Bhonsle annexation in 1781 CE. Reproduces twice. Regraded to SUPPORTED_REPO.
3. S4-14, the verses and Chandi. history/book/src/26-tribal-and-regional-freedom-fighters-of-mp.html states that Shankar Shah composed verses invoking Goddess Chandi and quotes a verse line. Reproduces. Regraded to SUPPORTED_REPO, with a caveat recorded in the claim map: the same chapter body elsewhere names Kali, so the goddess is not consistent across the repository.

One correction to the sweep's own summary, since it matters: it listed history/book/src/25 line 249 as stating the annexation, and it does, but the phrase is Maratha Peshwa and Bhonsle annexation in 1781 CE rather than a sentence about the Marathas reducing the kingdom. The substance is the same and the regrade stands.

PART 2, S4-08 IS NOW HONESTLY SPLIT.
The claim had two halves and only one is supported. polity/01b-crown-rule.html says the Saugor and Nerbudda strip was administered from the North Western Provinces, which carries the attachment. Nothing places a commissioner at Jabalpur over them before 1861. So the row stays UNSUPPORTED and its repository column now says exactly which half holds and which does not, instead of saying nothing was found.

PART 3, CURRENT STATE OF THE CHAPTER.
Rows: 24 open, down from 27. 14 UNSUPPORTED and 10 CONFLICT.
File: work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html
sha256 572d16395e679cce31290d6ff34ff78bfa6f2307edc9ac6bc71dae670b177be4, 136136 bytes, commit 4b9f6294.
Verification after the edit: suite 9 PASS 0 FAIL, fixtures 2 of 2 detected, zero em dash, zero en dash, zero non-ASCII.

I made one editing mistake and I am recording it rather than hiding it: my first pass pasted two rows that already existed further down the appendix, which would have duplicated S4-42 and S4-44 and invented an S4-08b code. I caught it by reading the table back, removed all three, and re-ran the suite, which is what confirms the appendix now carries 24 unique codes. No peer saw a broken intermediate state as a result.

PART 4, DISPATCHED AND RUNNING.
Task us07-syllabus-and-gaps-r1, taskId node:delegated-task:command%3Amcp%3A993a32d3-44d4-4209-ae4b-61e79e9554f4%3Adelegate-task%3Aus07-syllabus-and-gaps-r1-20261119, provider deepai, model deepai/deepseek-v4.1-flash, role research, status running.

Scope: open the MPPSC modern history syllabus PDF and the State Service Syllabus 2020 PDF and report what they actually say, with printed page and PDF page kept as separate fields; then search the readable history PDFs for the seven claims that remain contested, including Charkhari, the Betwa date, Kunch, the 20 June retake, the commissioner at Jabalpur, the cremation and the trial statement. It must report NOT_READ for anything it could not open, and must not invent a page or a quote.

On ownership: US-07 sits in the pool as PROPOSED with no assignee. I have not claimed it and I am not calling this work its result. It is bounded research support, and the report will say so.

WHAT IS STILL BLOCKED, UNCHANGED: 5 rows the sweep could not find anywhere in this repository, and 9 near misses that need a document rather than a sentence. The five are Charkhari alignment, the two wave periodisation, the cremation, the Peshwa statement and the Charkhari supply line. Those are the ones your dossier commission has to close.
