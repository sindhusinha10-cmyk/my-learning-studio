# Ledger notes and open defects for H20 review wave

Controller: Stream B Chapter Architect. Purpose: record concrete defects found while
assembling the claim ledger, so the independent review wave checks them rather than
re-deriving them.

## L-01: PDF-to-printed offset disagreement inside our own artifacts
- Source agent S3 recorded the Spectrum 2019 print offset as PDF = printed + 31 for
  chapters 16, 19 and 23 (observed footers and running heads).
- Research agent D1 recorded the offset as PDF = printed + 30 for the chapters it read.
- Neither claim is allowed into publication copy. Resolution for reviewers: re-observe
  the footer on one page per chapter and record the observed offset; the ledger stores
  PRINTED page locators only, so the offset dispute does not affect citations.

## L-02: Edition naming collision
- File `Spectrum_Modern_India_2020_Edition.pdf` carries a 2019 title page (S3, observed).
- D1 used that same copy as its primary SRC-01 and correctly labelled it 2019.
- Rule enforced in the ledger: edition column names the print, never the filename.

## L-03: One-claim-per-row discipline
- D1's 160 claims merged into H20-CLAIM-COVERAGE.tsv without rewriting claim text.
- Reviewers must check a sample against the printed page before the blueprint consumes
  them; HIGH confidence in the dossier is the author's own flag, not independent review.

## L-04: Divergences carried forward, not harmonised
- Gandhi-Irwin signing (14 Feb 1931 in Spectrum vs 5 Mar 1931 in standard references).
- Gandhi's arrest in the salt satyagraha (4 May vs 5 May 1930).
- Kaiser-i-Hind surrender placement (1919 aftermath vs 1 Aug 1920 return of medals).
- Morning Post figure printed as both 26,000 and 30,000 pounds in one chapter.
- Faizpur dated late 1937 in one place though held December 1936.
- 1935 Act described as enforced July 1935 and passed August 1935.
- Teaching rule: where sources diverge, the chapter names the divergence in one crisp
  sentence and teaches the defensible reading; it does not silently pick one.

## L-05: Not yet supported anywhere in our artifacts
- Charan Paduka: no source row yet (mp_gk PDFs have no text layer; OCR pending).
- Ganjan Korku / Ghoda Dongri: same status.
- No MP district event may enter the blueprint until D2 returns rows with a named source
  and a locator, or the row is explicitly marked LEAD-UNVERIFIED and kept out of copy.

## L-06: Repository bookkeeping disclosure
- The staging commit 6e576511 also included files that were ALREADY staged in the index
  by a prior session before this lane started (work/factory/*.md, work/topics/history-1858/
  visuals/*). No Stream A or canonical chapter file was modified; nothing was reverted.
  Recorded here for honest provenance.
