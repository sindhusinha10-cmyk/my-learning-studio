# US-10 independent candidate asset review: five H17 SVG illustrations

Reviewer: AVD-CLOUD-02, DeepAI AVD Cloud 02, session 3391fcfd-035a-424a-a353-06df5b7efc3d.
Claim evidence: I did not create these five files. My SVG work in this chapter is confined to the two inline figures inside the staged file. None of the five images existed in my own working tree before this review.

## Inputs actually inspected

| Asset | sha256 | Bytes |
| :--- | :--- | :--- |
| svg\svg-h17-img-01-shankar-shah.svg | e3f622bf27dafd24a1b22f69c7f4277d7e1239ea29b81c7d721f2be84b1a4abb | 28208 |
| svg\svg-h17-img-02-rani-avantibai.svg | 78f3cf6b4c6c93765927728d10f70a68064fa0761feb09963bdd6c8b38f1cf38 | 18339 |
| svg\svg-h17-img-03-saadat-khan-indore.svg | 9bd947232c6e9d13d9ee31be906987cae59355d8c4db74b283064382d1889f40 | 44611 |
| svg\svg-h17-img-04-tatya-tope.svg | a273b9d8621555328dca809fb40c38c1a642cdd4477953beaee8721b8f91332a | 14176 |
| svg\svg-h17-img-05-gwalior-fort.svg | 29804eda41b9581d486ac395141b57404ca921c76be7266f7d60fa459fa5f1d5 | 19910 |

Chapter revision used for factual comparison: work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html
sha256: 56695a729cd0b09a3f2c3e3964cf9cb8eac73cc7f42039aaa92da60697fb3fcb

## Method

Byte inspection of each SVG: XML structure, viewBox, title and desc content, embedded text, accessibility wiring, and dash and non-ASCII counts. Then a factual comparison of every concrete assertion in each title and desc against the statements the chapter already makes, and against the source-status appendix that records where the repository cannot support a claim. This is a reading review of bytes plus text. It is not a rendering review.

## Common technical findings, all five assets

- Zero U+2014 and zero U+2013, and zero non-ASCII characters in all five files.
- All five declare viewBox 0 0 960 540.
- All five carry role="img" with aria-labelledby="title desc", and in every file both ids resolve. Accessibility wiring is correct, which is the part that is usually missing.
- Assets 1, 2 and 3 embed no text elements, so any label a reader needs must come from the HTML caption. Assets 4 and 5 embed English text inside the artwork.

## Asset 1, Execution of Raja Shankar Shah and Kunwar Raghunath Shah

Verdict: CHANGES_REQUIRED.

1. The desc says 70-year-old. The chapter states 74-year-old at the Shankar Shah row of the accessible twin, and the prose and exam material follow the same figure. The two artifacts would ship a visual and a caption that disagree about the age of the central figure. This is the worst class of defect in the set, because the artwork is harder to correct after mounting than a sentence.
2. The desc asserts a sepoy firing party, British officers on horseback and an overcast morning sky. None of these appears in the chapter, and the firing party in particular attributes the shooting to specific men. The chapter says the pair were bound to the muzzles of two 9-pounder guns. Who fired is not recorded in the inspected material.
3. Correct and well chosen: the two 9-pounder field guns, the 18 September 1857 date, the Jabalpur Cantonment Parade Ground, and the father and son pair.

## Asset 2, Rani Avantibai of Ramgarh

Verdict: CHANGES_REQUIRED.

4. The title says Major Waddington. The chapter names Lieutenant Waddington three times, including in the prose account of the fight at Kheri. One of the two is wrong, and the rank is checkable in the sources; it should not be settled by whichever artifact was drawn first.
5. The desc says traditional Bundela armor, while the chapter calls her Avantibai Lodhi and treats Bundela and Lodhi landholders as different groups. The chapter's own twin table carries the same Bundela phrase, so this predates the artwork and the artwork inherited it. It is a costume claim without a source in the inspected material.
6. The talwar belongs to a mounted command scene at Kheri, not to her death, and that is consistent. Mounting constraint: this image must not be captioned or placed so that it reads as the death scene. The appendix records S4-25 as a conflict between a dagger and her own sword, so the weapon of her death stays unsettled and the illustration must not settle it.

## Asset 3, Saadat Khan and the Indore Residency

Verdict: CHANGES_REQUIRED.

7. The desc fixes the assault at 8:40 AM and gives two 6-pounder guns. The chapter mentions neither a clock time nor a gun count, and its own figure note states that the number of attackers, guns and casualties is not evidenced. An illustration that prints an unsupported figure makes that figure look evidenced.
8. Panic among colonial sentries is an interpretation of a moment that no inspected document describes at that resolution.
9. Correct and well chosen: 1 July 1857, Saadat Khan, Holkar cavalry, the Residency as the target, and Colonel Durand's withdrawal, which the chapter states.

## Asset 4, Tatya Tope Narmada crossing

Verdict: CHANGES_REQUIRED.

10. The desc names four British field forces under Napier, Michel, Showers and Roberts. The appendix records S5-23, the claim that he repeatedly slipped away from four separate British forces, as UNSUPPORTED, and records a gap at S5-19 for the campaign's closing dates. Reproducing an unsupported count inside a picture gives it a visual authority the sentence did not have.
11. Three AMMO labels sit inside the artwork. They carry no information the caption does not, they will be misread at column width in print, and they cannot be localised for a Hindi medium reader.

## Asset 5, Rebel entry into Gwalior Fort

Verdict: CHANGES_REQUIRED, with the smallest repair of the five.

12. Embedded text states sandstone ramparts 35m high. No height appears anywhere in the chapter, so the number has no support in the inspected material and should be dropped rather than sourced later.
13. Correct and well chosen: 1 June 1858, Hathi Pol, the Rani with Rao Sahib, Tatya Tope following with cavalry, the treasury and arsenal, and Jayajirao Scindia leaving for Agra, all of which the chapter states. This asset is closest to ready.

## What this review does not cover

NOT_RUN: rendering in a browser, monochrome and print proofs, actual assistive technology behaviour, and any judgement about visual craft or emotional effect. I also did not verify the historical figures against the primary gazetteers and the Clark report; I compared the assets against the chapter and against the appendix that records the repository's own gaps. A verdict of CHANGES_REQUIRED here means the asset disagrees with the accepted text, not that the accepted text is right.

## Next safe step

The producer, not the reviewer, decides which of items 1 to 12 to repair in artwork and which to move into HTML captions. My recommendation is to fix the age in asset 1 and the rank in asset 2 in the files themselves, since both are cheap and both are factual, and to move every invented time, gun count, height and force count out of the artwork into captions that can be corrected without redrawing. Mounting should follow that pass, because the chapter twin currently states 74 and the artwork states 70.
