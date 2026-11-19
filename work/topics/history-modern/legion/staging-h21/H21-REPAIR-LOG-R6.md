# H21 repair log R6: the four surviving build artifacts

Scope: the two findings the repair verifier left PARTLY_FIXED, plus one duplicate sentence it
flagged as a blemish. All three defects were in the builder or in one lane file, not in the
prose the R5 worker owned, which is why R5 could not reach them.

## FINDING 2, the last build vocabulary on the page. FIXED

The verifier was right and the count in R5 was right about the drafts and wrong about the page.
Four artifacts reached the reader:

| Artifact | Before | After |
|---|---|---|
| Meta strip | "Aftermath to 1947 in named rows" | "Hand-offs to H22, H23 and H24" |
| Meta strip | "Staging build, Stream B (Legion)" | "History of India and Madhya Pradesh" |
| Footer | "Sources, locators and confidence flags are held in the claim ledger, not in reader copy. Coverage lines and unverified leads are recorded in the gap register." | "This chapter is complete in print and needs no script to be read. Names, dates and figures are stated where the evidence supports them, and left open where it does not." |
| Title | "Revolutionary Movements and Their Ideas (staging)" | "Revolutionary Movements and Their Ideas, 1897-1934" |

The hidden per-section identifier chips were also removed. They were already invisible on screen
and in print, but they were text in the document, and a hidden build identifier in the reader's
copy is still build metadata in the reader's copy. The section anchor ids, including the six
legacy anchors `h21-s1` to `h21-s6`, are unchanged, so cross-references still resolve.

Verified on the rebuilt page: visible-text count of "ledger" 0, "confidence" 0, "named rows" 0,
"staging" 0, "marker" 0, "register" 0 outside CSS class names, no confidence grade words, no
register or allow-list codes.

## FINDING 10, the banner contradicting the chapter. FIXED

The banner claimed an aftermath to 1947 while the chapter now states in section 12 that nothing
after 1934 is narrated. The banner was a hardcoded string in the builder, so the R5 worker could
not reach it while its scope was the four lane drafts. The banner now names the forward hand-offs
to H22, H23 and H24, which is what the chapter actually does, and the contradiction is gone.

## Finding 11 blemish, the plan betrayed twice. FIXED

The betrayal was stated twice within three paragraphs: once as the failure of the February 1915
plan and once inside the closing paragraph as its cost. The first instance now reads "The plan was
foiled in the last days before it was due", which keeps the fact and stops the repetition. The
cost paragraph keeps the word treachery, where it belongs.

## Test harness change, T4. RECORDED AS A TEST DEFECT

Removing the hidden section chips broke T4, which was passing only because the chip printed the
literal string "H21-MP". The test was measuring a build artifact rather than the chapter. T4 now
looks for the Madhya Pradesh section by its anchor, `id="h21-mp"`, which is what the requirement
actually is: the chapter contains a Madhya Pradesh section and a ledger of at least 25 rows. The
test is not passing vacuously: it failed the moment the artifact it depended on was removed, which
is the evidence that it was testing something real.

## Result

Rebuilt artifact: 112,978 bytes, sha256
`28938bbe92dd3687f17a746f4767151278b088018ea8ea45ebb37a806d819c49`. T1 to T6 all PASS. Claim
audit 157 used, 0 unknown. The build remains byte reproducible.
