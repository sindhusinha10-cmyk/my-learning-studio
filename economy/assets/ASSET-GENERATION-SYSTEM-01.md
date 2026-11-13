# Volume 4 Economy: SVG and Image Asset Generation System 01

**Canonical ledger:** `economy/assets/SVG-IMAGE-REQUEST-LEDGER-01.tsv`

**Omni queue:** `economy/assets/OMNI-IMAGE-PROMPT-QUEUE-01.tsv`

**Prompt release file:** `economy/assets/OMNI-IMAGE-PROMPTS-01.md`

**Sprint 1 hybrid prompt specification packs:**

- `economy/assets/prompts/IMAGE-PROMPTS-16X9-PANORAMIC.md`
- `economy/assets/prompts/IMAGE-PROMPTS-4X3-MAINS-BOXES.md`
- `economy/assets/prompts/IMAGE-PROMPTS-1X1-SQUARE-BADGES.md`

**Sprint 1 Auditor 2 SVG prototypes:** `economy/assets/generated/prototypes/`

**Prototype index:** `economy/assets/generated/prototypes/README.md`

**Prototype review:** `economy/assets/SVG-PROTOTYPE-REVIEW-D01-D02-01.md`

**Panoramic candidate intake:** `economy/assets/source/IMAGE-CANDIDATE-INTAKE-01.md`

**Panoramic candidate manifest:** `economy/assets/source/IMAGE-CANDIDATE-MANIFEST-01.tsv`

## 1. Purpose

Every visual begins as a controlled asset request. No chapter builder invents a picture inside HTML and reports it later as a planned asset.

The ledger contains 936 requests: 156 station master plates, 156 hand redraw specifications and 624 subtopic components.

## 2. Asset identity

| ID pattern | Meaning |
|---|---|
| `AST-E02-S1-MASTER` | Station master explanatory plate |
| `AST-E02-S1-HAND` | Hand redraw specification |
| `AST-E02-S1.1-COMP` | Subtopic component inside the master plate or native HTML region |
| `AST-E02-S1.1-COMP-B` | Additional component created by a D2 amendment |

Every request states display, station, subtopic, chapter file, station anchor, representation, creation route, aspect ratio, facts to carry, source status and auditor status.

## 3. Creation routes

| Route | Creator | Used for |
|---|---|---|
| `KILO_VECTOR_SVG` | Kilo Code | Charts, accounts, maps, flows, matrices, timelines and mechanism plates |
| `KILO_VECTOR_SCENE_COMPONENT` | Kilo Code | Room, route, market, office and process scenes built as vector shapes |
| `KILO_VECTOR_OR_NATIVE_HTML_COMPONENT` | Kilo Code | Tables, equation blocks, category trees and small components |
| `KILO_VECTOR_SCENE_OR_OMNI_RASTER_DECISION_AT_D2` | Decision at D2 | Physical scene where vector and raster routes must be compared |
| `OMNI_OR_LICENSED_RASTER_CANDIDATE_AFTER_D1` | Omni, Google Flow or licensed source after release | Text free physical scene or background where raster adds recognition |
| `KILO_VECTOR_SPEC_THEN_MAINS_INK_REFERENCE` | Kilo Code, then Mains production | Hand redraw specification used by genuine ink answers |

A data chart is never sent to an image generator. A formula is never sent to an image generator. A map boundary is never invented by an image generator.

## 4. Specification before creation

A Kilo SVG specification must state:

1. Station and subtopic IDs.
2. Question the visual answers.
3. Facts and values to carry, with source locators.
4. Data twin location.
5. Labels written out in full.
6. Colour meaning.
7. Smallest source font size and expected rendered size.
8. Phone restack or split plan.
9. Caption with a falsifiable fact.
10. Wrong reading the visual must prevent.

An Omni prompt must additionally state place, architecture or landscape, actors without invented identities, clothing and object period where relevant, action, camera view, light, aspect ratio, minimum dimensions, prohibited objects and the exact SVG overlay plan.

## 5. Aspect ratio and size rules

| Asset type | Starting aspect | Target |
|---|---|---|
| Chart or data panel | 16:10 | SVG viewBox width 739 units preferred |
| Map or account plate | 4:3 | SVG viewBox width 739 units preferred |
| Scene, process or timeline | 16:9 | SVG viewBox width 739 units, or raster long edge at least 1600 px for a full scene |
| Hand redraw | 4:3 | Eight labels or fewer, pen reproducible |
| Sprint 1 master background candidate | 16:9 | Hybrid SVG viewBox 0 0 1200 675; raster candidate minimum 2400 x 1350 px |
| Sprint 1 Mains reference background candidate | 4:3 | Hybrid SVG viewBox 0 0 800 600; raster candidate minimum 2000 x 1500 px |
| Sprint 1 station motif candidate | 1:1 | Hybrid SVG viewBox 0 0 600 600; raster candidate minimum 1600 x 1600 px |
| Equation or table | Native HTML | No raster target |

Aspect ratio is a D2 decision. A change is recorded in the asset ledger before generation.

## 6. Raster and Omni law

1. Raster pixels contain zero readable or pseudo typography.
2. Numbers, labels, arrows, pins and conclusions remain SVG or HTML.
3. A generated scene is labelled as a reconstruction.
4. A generated scene cannot prove a named event, person, exact room or current condition.
5. A licensed or archival image is preferred where the image itself is evidence.
6. A named person requires a cleared source and licence. No invented face is accepted.
7. The image must carry a station fact. Atmosphere alone does not justify generation.
8. The served file is compressed, dimensioned and recorded by hash.

## 7. Prompt release workflow

```text
Asset request
-> D1 evidence and scene research
-> D2 route and aspect decision
-> Specification or prompt drafted
-> Chief Architect amendment window
-> Auditor 2 fact and prohibited detail review
-> Prompt released
-> Kilo SVG or Omni generation
-> Source asset stored
-> SVG overlay and caption built
-> Desktop, phone and print human proof
-> Served asset recorded
-> Auditor 2 verifies on reader surface
```

The 141 row Omni queue is a decision queue, not a prompt pack. Its prompt status remains `NOT_RELEASED_UNTIL_D1_FACT_LOCK`.

### Chief Architect hybrid amendment, 3 November 2026

The three Sprint 1 packs under `economy/assets/prompts/` separate prompt specification and candidate generation from served release. The external image pipeline may generate text free background or motif candidates from the 36 specified entries. Those files remain unserved source candidates until D1 evidence and the D2 route decision confirm that the scene is needed, the SVG overlay and data twin are complete, the creation or licence record is closed, and Auditor 2 has passed desktop, phone and print proof.

Kilo Code assembles a retained candidate through an SVG `image` element on the lowest layer. Vector charts, arrows, callout cards, labels, values and conclusions remain editable SVG or HTML above it. The candidate layer does not change a controlled asset creation route until the D2 decision is recorded in the asset ledger. A square motif is a subsidiary layer inside its linked master asset and is never an official emblem or a separate asset request.

### Auditor 2 SVG prototype route update, 3 November 2026

Auditor 2 has issued 38 reviewed SVG prototypes for Sprint 1: 14 panoramic plates, 12 hand routes and 12 square motifs. The controlling index is `economy/assets/generated/prototypes/README.md`, and the formal review is `economy/assets/SVG-PROTOTYPE-REVIEW-D01-D02-01.md`.

The 4:3 and 1:1 prompt packs are optional design references for Sprint 1. No external raster image is requested for those prototype routes. The 12 panoramic physical scenes remain candidate image requests, but they are not blockers to Kilo Code adapting the SVG master geometry. A prototype does not change `built_evidence_status` and does not authorise copying a file into `economy/assets/served/`.

The twelve panoramic rows in `economy/assets/source/IMAGE-CANDIDATE-MANIFEST-01.tsv` begin at `AWAITING_USER_GENERATION`. Kilo Code must complete the intake contract in `economy/assets/source/IMAGE-CANDIDATE-INTAKE-01.md` before any candidate enters a chapter figure.

## 8. Amendment rights

The Chief Architect may amend subject, composition, aspect ratio, route or priority. Auditor 2 may amend facts, labels, source requirements, prohibited details and acceptance tests.

Amendments are written into `chief_architect_amendment` or `auditor2_amendment` with date and reason. The previous instruction is not silently overwritten in the completion report.

## 9. Storage

```text
economy/assets/
  prompts/
    aspect ratio prompt specification packs
  source/
    original licensed files, Omni candidate outputs and production scans
    panoramic/
      untouched Sprint 1 panoramic source candidates after intake
  generated/
    SVG sources and intermediate generated files
    prototypes/
      Auditor 2 reviewed SVG prototypes, not served assets
  served/
    compressed files copied or generated for the reader build
```

The reader build may copy served assets into its output. The canonical request and hash remain in the asset ledger.

## 10. Human proof

Every built asset receives human proof by asset ID. The proof checks:

- Facts and labels against the data twin.
- Smallest rendered text.
- Colour meaning without relying on colour alone.
- Phone restack and print legibility.
- Alt text and caption.
- Raster typography and pseudo text.
- Whether the same picture could serve another station by changing only its title.

The final test fails a generic carrier even when geometry and fonts pass.
