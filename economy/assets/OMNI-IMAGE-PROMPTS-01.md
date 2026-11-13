# Volume 4 Economy: Omni and Google Flow Image Prompts 01

**Status:** Prompt release index. No queue prompt has status `RELEASED` yet. Thirty six Sprint 1 candidate prompt specifications were issued on 3 November 2026 for unserved background and motif generation.

**Decision queue:** `economy/assets/OMNI-IMAGE-PROMPT-QUEUE-01.tsv`

**Queue size:** 141 asset decisions

## 1. Release rule

An asset enters this file only after D1 evidence, D2 route selection, aspect ratio lock and Auditor 2 prohibited detail review.

The queue contains station scenes and subtopic components where a vector scene, licensed photograph or generated reconstruction must be compared. It does not authorise 141 generated images.

## 2. Prompt template

Each released prompt uses this exact structure:

```text
ASSET ID:
DISPLAY AND CHAPTER:
STATION AND SUBTOPIC:
PAGE HOME AND ANCHOR:
FACT THE IMAGE MUST HELP TEACH:
IMAGE TYPE: text free physical scene for SVG overlay
PLACE AND SETTING:
ACTORS: unnamed only unless a cleared identity is named in the asset ledger
ACTION:
OBJECTS THAT MUST APPEAR:
OBJECTS OR DETAILS THAT MUST NOT APPEAR:
PERIOD AND MATERIAL DETAILS:
CAMERA VIEW:
COMPOSITION AND NEGATIVE SPACE FOR SVG PINS:
ASPECT RATIO:
MINIMUM OUTPUT DIMENSIONS:
STYLE: clear educational reconstruction, natural proportions, no decorative stock look
TEXT RULE: no letters, no numbers, no signs, no logos, no watermark, no pseudo writing
SVG OVERLAY TO BE ADDED LATER:
CAPTION FACT:
ALT TEXT DRAFT:
SOURCE OR CREATION RECORD:
AUDITOR 2 RELEASE:
```

## 3. Batch release order

| Batch | Contents | Release condition |
|---|---|---|
| Omni Batch 00 | Four gold scene decisions from Display 02 and three contrasting physical stations | D1 and D2 pass, with human proof of the overlay method |
| Omni Batch 01 | Module opener scenes for Displays 01, 05, 09, 13, 17, 21 and 24 | Display 02 gold calibration passes |
| Omni Batch 02 | Remaining chapter scenes in display order | Each chapter D2 asset lock passes |
| Omni Batch 03 | Replacement or additional components found during creative review | Asset ledger amendment and regression proof pass |

## 4. Rejection rules

Reject an output when it contains pseudo text, an invented named person, wrong material culture, an impossible process, a decorative crowd, a wrong landscape or a scene that could belong to any chapter.

Reject an output when the SVG overlay would need to contradict the picture to teach the station fact.

## 5. Released prompts

None at Architecture 06 issue.

Released prompts will be appended by batch with asset ID, prompt text, output file, hash, dimensions, licence or creation record and Auditor 2 proof result.

## 6. Sprint 1 candidate prompt specification packs

| Pack | Entries | Controlled layer | Candidate position |
|---|---:|---|---|
| `economy/assets/prompts/IMAGE-PROMPTS-16X9-PANORAMIC.md` | 12 | Display 01 and 02 station master assets | Background candidates may be generated and stored as unserved source |
| `economy/assets/prompts/IMAGE-PROMPTS-4X3-MAINS-BOXES.md` | 12 | Display 01 and 02 hand redraw assets | Reference scene candidates only; the pen route must work with the raster hidden |
| `economy/assets/prompts/IMAGE-PROMPTS-1X1-SQUARE-BADGES.md` | 12 | Subsidiary motifs inside the linked station master assets | Generic educational motifs only; no official emblem or separate asset request |

Candidate generation does not change any `OMNI-IMAGE-PROMPT-QUEUE-01.tsv` row to `RELEASED`. Served release still requires D1 evidence, D2 route confirmation, SVG overlay and data twin completion, creation or licence record closure, hash recording and Auditor 2 proof.
