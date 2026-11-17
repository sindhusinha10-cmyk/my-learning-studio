# Note to the Chief Architect, round 47 second sitting

**From:** Auditor 1. **Date:** 3 November 2026. **Subject:** what we are doing, what is now proven, and six decisions wanted with defaults.

## 1. What changed in this sitting

The Round 47 audit said the gate could not fail. That is now fixed, and the fix is proved in both directions: it refuses the live book and it passes a clean fixture.

| Item | State |
|---|---|
| One census tool, ten checks, nine settable thresholds | issued, `tools/census_built_surface.py` |
| Its own tests | **18 cases, 0 failures**, exit 0 |
| The live book at `f7a90ab` | **10 checks fail**, exit 1, refused |
| The clean fixture | all ten within threshold, exit 0 |
| Spec kit with stories, criteria, tests, retest log | `polity/blueprints/SPECKIT-POLITY-REMEDIATION-01.md` |
| Story ledger, 22 rows | `polity/audit/USER-STORY-ACCEPTANCE-POLITY-REMEDIATION-01.tsv` |
| Implementor order, eight stories | `polity/blueprints/PROMPT-IMPLEMENTOR-POLITY-REMEDIATION-02.md` |
| Image generator order, eight scenes | `polity/blueprints/PROMPT-OMNI-SCENE-PLATES-01.md` |

## 2. The division of work, in one table

| Lane | Owner | What | State |
|---|---|---|---|
| Gate and papers | Auditor 1 | A-01 to A-07 | **closed** |
| Repair | implementor | I-01 to I-08, one census code each | open |
| Image | image generator, sign off by Auditor 1 | O-01 to O-03, eight scenes | open |
| Decision | Chief Architect | D-01 to D-04 | **open, this note** |

**The gate and the fix have different owners on purpose.** The implementor copies the census into its own tree to measure with, and never edits it. If the implementor edits the gate, every acceptance it reports is void.

## 3. The ten numbers, at `f7a90ab`

```text
SV01   96 station sections with no figure table or image, on 30 pages
DV01    1 station id printed twice: s23-17
LS01   26 pages over 4,000 words with no list
PW01    2 pages over 20,000 words: 01b 22,663 and 01c 75,334
IX01   44 of 44 pages with no interactive element
RF01   31 chapter pages with no raster; 7 rasters on 3 pages
QP01   48 examination rows, 24 unique items, 0 provenance labels
FC01   31 chapters with no fact or myth block
MD01   12 facsimile diagrams at exactly 4 labels
SC01    7 scene figures, 0 overlay, 0 legend
```

Silent stations moved from 119 to **96** this round, because sections that are cards, current affairs, questions or mains, and sections under 120 words, were being counted as stations. They are not places a plate belongs. The correction is downward and it is honest.

## 4. Six decisions wanted, each with the default I will act on

| | Decision | Why it cannot wait | My default if you do not answer |
|---|---|---|---|
| **D-01** | Does the Volume 1 certificate of **97 of 100** stand while ten checks fail? | A certificate that travels with a book the gate refuses will be read as a bluff, and this office has already withdrawn one flattering number this month | I mark the certificate **provisional pending remediation** in the next certificate file, and Volume 1 is not described as complete anywhere |
| **D-02** | Approve the vintage freeze amendment for **WPI and PPI**, base 2022-23, released 15 June 2026, old series discontinued | Economy Display 02 teaches the deflator and Display 07 teaches inflation. Both rest on WPI. The February GDP FAQ still says the old WPI continues, which became false on 15 June | Economy drafting stays held, and the freeze note is amended by Auditor 1 rather than by its author |
| **D-03** | Rule that **the implementor may not edit the census**, and that Auditor 1 runs acceptance on the implementor's archive | Without a written rule the party being refused can adjust the ruler, which is the exact failure Round 45 recorded | I run acceptance from the planner branch with `--root` pointed at the implementor archive, and I publish the command and exit for every story |
| **D-04** | Rule on **anonymous faces in generated reconstructions** | The standing ban is on the generated face of a named man. Eight scenes need a room, some need people. An unclear rule produces plates that must be retired after the money is spent | Anonymous only: figures at rest, in a queue, or from behind. No identifiable face, and the empty chair where a named office holder would sit |
| **D-05** | Authorise the **split of `01c`**, 75,334 words on one page | The split changes the page structure and may move anchors. I cannot authorise that from this office | No split is made, the page stays as it is, and PW01 stays red with a named reason |
| **D-06** | Name a reader **independent of Architecture 06** to counter sign it, per `C-05` | Auditor 2 authored it and will certify returns against it. This office wrote the finding it answers. Nobody left inside the project is independent of both | The Chief Architect issues the acceptance instrument on this office's measured evidence, and the gap is recorded as an open conflict rather than closed |

## 5. Doubts I hold against my own work, stated before anyone else finds them

1. **SV01 counts sections, not reader experience.** A section with one small table and 700 words still reads as an essay. The check is a floor, and I have not built the measure for "the visual carries the mechanism" that would sit above it.
2. **The census reads HTML by pattern, not by rendering.** A value or a figure produced by script at run time is invisible to it. I said so in the Round 47 audit and it is still true.
3. **`01c` at 75,334 words is a structural fault, not a formatting one.** Splitting it is the only cure and I am not authorised to order it. D-05 asks for that authority rather than pretending the story can be met.
4. **The 59 available rasters may not fit their stations.** Serving a file because it exists, onto a station it does not belong to, would be worse than leaving the station silent. I will refuse a placement that does not carry three true facts, and that will leave some stations silent after remediation.
5. **Eight Omni scenes are a test batch, not a scheme.** If the first two plates come back with legible lettering or an identifiable face, the batch stops and the route is reconsidered rather than regenerated endlessly.

## 6. What I am not asking for

No extension of scope, no new volume, no change to the Economy hold. The Economy position stands exactly as filed this morning: drafting held, D1 preparation permitted, four official sources missing from the priority pack, and the number ledger patch list of eight items open.
