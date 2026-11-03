# General English: Auditor 2 SVG Prototype Review 01

**Status:** Fifteen SVG prototypes reviewed and passed for implementor prototype use.

**Prototype folder:** `language/english/assets/prototypes/`

**Index:** `language/english/assets/prototypes/README.md`

**Scope:** Stations G01 to G15.

**Production boundary:** Auditor 2 created reusable design prototypes. Auditor 2 did not edit production chapter HTML.

## 1. Design decision

Each station now has one standalone 720 by 480 SVG prototype matched to the mechanism in the support plan. The visual language follows the existing English chapter: warm paper background, slate, burgundy, serif examples and restrained sans serif labels.

The set completes the visual design layer for the English book. It does not complete source mapping, station prose, application keys or official examination alignment.

## 2. Review corrections

The first labelled render found four defects. All four were corrected and rerendered:

| File | Defect | Correction |
|---|---|---|
| G01 | Aspect row labels were clipped by the first grid column | Grid moved right and long labels received declared fitting |
| G07 | Five check labels crowded their boxes | Declared text fitting added to long node labels |
| G08 | The negative test example overflowed its card | Example reset on three shorter lines |
| G12 | The flame shape overlapped the idiom wording | Flame and stand moved below the text |
| G14 | Compression ledger heading overlapped the funnel | Heading centred over the ledger cards with declared fitting |

## 3. Mechanical and visual checks

| Check | Result |
|---|---|
| File count | 15 |
| Station coverage | G01 to G15, one prototype each |
| XML parse | 15 of 15 pass |
| ViewBox and dimensions | 720 by 480 in every file |
| Accessibility metadata | One title, one description, `role="img"` and labelled references in every file |
| Internal IDs | Unique within each file |
| External dependencies | Zero scripts, raster images and external links |
| Source font floor | 12 in the 720 unit viewBox |
| Full render | All files rendered with DejaVu Sans and DejaVu Serif |
| Phone render | All files rendered at 390 by 260 px as a defect finding proof |
| Grayscale render | Contact sheet remained readable without colour alone |
| Forbidden dash scan | Zero em dashes and zero en dashes |

The phone render is not a final layout instruction. During production, the implementor must keep the station table readable and split or restack dense diagrams where a 390 px viewport would make the labels too small.

## 4. Station verdicts

| Stations | Verdict | Implementor instruction |
|---|---|---|
| G01 to G04 | PASS AS RETROFIT PROTOTYPES | Use during ENG-R2 where the current chapter has a visual gap; do not duplicate the existing G03 diagram without a distinct purpose |
| G05 to G06 | PASS FOR CHAPTER 02 | Inline during ENG-R3 with the required station tables |
| G07 to G09 | PASS FOR CHAPTER 03 | Inline during ENG-R4 and preserve the diagnostic order |
| G10 to G13 | PASS FOR CHAPTER 04 | Inline during ENG-R5 with bounded original vocabulary cores |
| G14 | PASS FOR CHAPTER 05 | Use with an original passage and compression ledger; do not use a reference book passage |
| G15 | PASS WITH PRODUCTION CONDITION | Replace transliteration blocks with proofed Devanagari in production and verify official terminology separately |

## 5. Limits

1. A prototype does not prove that a grammar exception is complete. ENG-R1 source mapping still controls accuracy.
2. A prototype does not replace the station table required by the English checker.
3. Captions and application keys remain implementor production duties.
4. The G10 to G13 word selections must remain bounded and original. A prototype example does not authorise copying a commercial word list.
5. The G15 Hindi route cannot be accepted until official terminology and human Devanagari proof close.

## 6. Auditor verdict

The fifteen files are **PASS FOR IMPLEMENTOR PROTOTYPE USE**.

No English station becomes accepted through this review.

## 7. Addendum, 4 November 2026

A sixteenth prototype file has since been added for the proposed primer only: `P00-sentence-anatomy-prototype.svg`. It is reviewed separately in `language/english/work/P00-PROTOTYPE-REVIEW-01.md`. The addendum does not change the fifteen station prototype count or verdicts in this review. P00 remains subject to user adoption, an opened ENG-R1 source row and the phone split specified in its own review.
