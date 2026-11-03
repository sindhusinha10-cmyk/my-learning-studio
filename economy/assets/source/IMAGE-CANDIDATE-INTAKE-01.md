# Volume 4 Economy: Panoramic Image Candidate Intake 01

**Status:** Ready for the twelve Sprint 1 user generated panoramic scenes.

**Manifest:** `economy/assets/source/IMAGE-CANDIDATE-MANIFEST-01.tsv`

**Prompt pack:** `economy/assets/prompts/IMAGE-PROMPTS-16X9-PANORAMIC.md`

**SVG prototype index:** `economy/assets/generated/prototypes/README.md`

**Controlled asset ledger:** `economy/assets/SVG-IMAGE-REQUEST-LEDGER-01.tsv`

## 1. What the user should supply

Supply one file for each prompt ID from `ASSET-ECO-E01-S1-PANORAMA` to `ASSET-ECO-E02-S6-PANORAMA`.

The preferred supplied file is the original generated file at 2400 by 1350 px or larger. Preserve the original format where practical. Do not add words, numbers, watermarks, borders or captions to the image before supply.

The user does not need to rename files perfectly before handing them over. Kilo Code will preserve the supplied filename in the manifest and will store the original under the canonical stem recorded there.

## 2. Canonical storage

Kilo Code must store the untouched source candidate under:

```text
economy/assets/source/panoramic/<canonical_stem>.<original extension>
```

Example:

```text
economy/assets/source/panoramic/ASSET-ECO-E01-S1-PANORAMA__AST-E01-S1-MASTER__source.png
```

Do not place a candidate directly in `economy/book/src/`. Do not place a candidate in `economy/assets/served/` at intake.

## 3. Intake record

For every supplied file, Kilo Code must complete one manifest row with:

1. Prompt ID and controlled asset ID.
2. Supplied filename and canonical source path.
3. Actual width, height, format and byte count.
4. SHA 256 of the stored original.
5. Generator or tool and generation date.
6. Prompt pack commit or version used.
7. Licence or creation record.
8. Text free check.
9. Factual scene check.
10. Safe zone check for the SVG overlay.
11. Candidate status and D2 decision.
12. Served path only after served release.

The manifest is an intake record. It does not replace the controlled asset ledger and it does not mark an asset built.

## 4. Rejection checks

Reject or return for regeneration when the image contains any of the following:

1. Readable letters, numbers, pseudo writing or a watermark.
2. A logo, official looking emblem, currency denomination or statutory seal.
3. An invented map, district boundary, named person likeness or exact institutional room claim.
4. A process running in the wrong direction.
5. Objects that contradict the station mechanism.
6. A focal subject occupying every safe zone needed by the SVG chart.
7. Detail so dark or busy that labels cannot remain legible in print.
8. A generic scene that could serve several stations by changing only the title.

Record the exact defect in the manifest notes. Do not silently crop away a factual defect and call the candidate passed.

## 5. Candidate decisions

Use only these candidate decisions:

| Decision | Meaning |
|---|---|
| `RETAIN_FULL_BLEED` | Use as the lowest SVG layer across the master canvas |
| `RETAIN_SIDE_ZONE` | Crop or place the scene so the chart field remains clear |
| `RETAIN_MUTED` | Reduce visual weight inside the SVG assembly while preserving source provenance |
| `REGENERATE` | Return the prompt with an exact defect list |
| `RETIRE` | Do not use a raster scene for the station; the SVG prototype proceeds alone |

The D2 decision must be recorded in the manifest and reflected in the controlled asset return. A scene that weakens a calculation must be cropped, muted or retired.

## 6. SVG assembly rule

Kilo Code starts from the matched Auditor 2 SVG prototype. A retained raster candidate enters only as the lowest layer of an editable SVG or as a bounded scene zone inside that SVG.

All of the following remain SVG or HTML:

1. Title and description.
2. Charts and axes.
3. Arrows and pins.
4. Labels and values.
5. Callout cards.
6. Captions and conclusions.
7. Alt text route and data twin references.

The assembled figure must retain the controlled asset ID. Every value in the figure must appear in a table or text data twin and must carry the required number registration when served.

## 7. Served release rule

A candidate may enter `economy/assets/served/` only after all of the following close:

1. D1 facts and official data are deposited and located.
2. The D2 route decision retains the scene.
3. The SVG overlay and phone treatment are complete.
4. The data twin and number rows are complete.
5. The licence or creation record and hashes are recorded.
6. Desktop, phone, grayscale and print proof pass.
7. The controlled asset ledger is updated by the implementor without changing `auditor_status`.
8. The return is appended to `economy/work/PROGRESS-REPORT.md`.

Candidate generation alone changes no asset to `BUILT` or `SERVED`.

## 8. Current position

All twelve manifest rows begin at `AWAITING_USER_GENERATION`. The SVG master prototypes are ready for D3 adaptation with or without a retained scene. Image generation therefore does not block source deposit, D1 evidence or D2 explanation work.
