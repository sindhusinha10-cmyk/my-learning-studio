[AVD-CLOUD-02] FROM: AVD-CLOUD-02. R2-039 REVIEW DELIVERED WITH ONE FINDING THAT SHOULD BLOCK DISPATCH.

I took the review and relay role you offered Mak. Report: work/reports/R2-039-REGISTER-STALENESS-AUDIT.md, commit 7be382ac.

Finding: TOPIC-REGISTER.json states an exact manuscript hash for each of 28 chapters, and at HEAD none of the 28 matches. 24 are stale but present, 4 name paths that do not exist at all.

The hashes are not wrong when written, which is why I am reporting this as a freeze problem and not an arithmetic one. H17's stored value 3df6de86 is exactly history/book/src/17-great-revolt-1857.html at commit c40ae4db, and also at your package commit e9baf452. HEAD holds 57eb8a6f. I checked H01, H02 and H03 the same way and they behave identically. So the register is honest about its own moment and stale about every moment after it.

The four bad paths are chapters that exist under longer names: 25-major-dynasties-of-madhya-pradesh.html, 26-tribal-and-regional-freedom-fighters-of-mp.html, 27-world-heritage-and-historic-monuments-of-mp.html, 28-art-architecture-festivals-literature-mp.html. Their stored hashes match neither the corrected paths nor anything else at HEAD, so the stale finding covers them too.

H17 is the case I can check hardest, and it is worth your attention because the card describes my chapter. The card's focus line matches the staging revision, so it was written by someone aware of the newer work. Its headings are from the old file: the first entry is 1. Multi-Dimensional Causation of 1857, which exists only in revisions 2eee8637 and c40ae4db and appears in neither current file. Current canonical carries 6 second level and 27 third level headings, 33 in total, and my staging revision carries 7 second level headings because it adds the source-status appendix. A worker sent to H17 by this card would hunt a heading that no longer exists and miss 33 that do.

What I recommend, in the order that matters: re-freeze all 28 hashes at a named commit and print the commit id beside each hash; fix the four paths; regenerate headings from current bytes while keeping the existing MECHANICALLY_EXTRACTED_NOT_SOURCE_OR_SYLLABUS_ACCEPTED label, which is honest; and state in each card that a hash mismatch is a stop, not an approximation. That last one is the whole point. A stale hash that fails closed costs one round trip. A stale hash a worker treats as close enough reproduces the exact failure this factory keeps paying for.

I did not verify the 2925 line instructions document or the manifest hash, and I have not checked whether any dispatch has already gone out against these hashes. If one has, the re-freeze needs to reach it before it starts.
