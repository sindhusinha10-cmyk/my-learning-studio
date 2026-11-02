# Image generator prompt, scene plates batch 01

**Issued by:** Auditor 1. **Date:** 3 November 2026. **For:** the image generator, Omni or Google Flow, under the Economy and Polity asset systems.
**Governing documents:** `R-EX-14` overlay contract, `D-16` human proof by slug, asset register `polity/assets/img` conventions.
**This is the pasteable order. The batch is eight scenes. Nothing else is generated under this prompt.**

## Why a raster at all

A vector plate teaches a mechanism. It cannot teach a room. Where the station is about a place where a constitutional act happens, a person who has not been inside it reads the prose as an abstraction. The scene gives the room; the SVG overlay gives the facts; the legend gives both to a reader who cannot see the picture.

**A scene is never a decoration and never a substitute for a plate.** If a station's content is a process, a table or an account, it gets a vector plate and there is no Omni request.

## The eight scenes, one station each

All eight are stations the census reports as silent today. Each is a room, not a symbol.

| # | Page | Station | The room | The three facts the overlay will carry |
|---|---|---|---|---|
| 1 | `13-union-legislature.html` | `s12-4` Presiding officers | The Speaker's chair, the Table of the House, the mace in its place, benches in the well | Speaker's election and removal; the Speaker's casting vote; the Speaker's certification of a Money Bill |
| 2 | `16-supreme-court.html` | `s15-5` Seat, record and Article 129 | The Chief Justice's court: the bench, the bar, the record room door behind | the seat fixed by law under Article 130; the Court of Record under Article 129; the registry that keeps the record |
| 3 | `17-high-courts.html` | `s16-2` Appointment | A collegium table: five chairs, papers, no dais | the three senior judges plus the Chief Justice; the memorandum of procedure; the time taken from recommendation to warrant |
| 4 | `17-high-courts.html` | `s16-4` Tenure, transfer | A High Court bench seen from the bar, one empty chair | the retirement age of 62; transfer by the President after consultation; the consent that the law does not require |
| 5 | `14-state-executive.html` | `s13-8` Madhya Pradesh | A Raj Bhavan office in Bhopal: desk, seal case, a window on the lawn, a waiting bench | Article 200's three courses; reservation for the President; the State acts on advice |
| 6 | `21-local-government.html` | `s20-2` Reservation and term | A gram sabha seated on the ground in a village yard, women in the front row | one third seats reserved for women; the five year term; the election before expiry |
| 7 | `26-elections-rpa.html` | `s25-21` Voting behaviour | A polling station queue outside a school building, an EVM at the table inside | the elector's turn; the secrecy of the vote; the turnout as a percentage of electors, not of population |
| 8 | `25-regulatory-quasi-judicial.html` | `s24-2` The regulators | A regulator's hearing room: a long table, microphones, an empty public gallery | the regulator's statutory power; the appeal that lies to a tribunal; the annual report laid before Parliament |

**The fact column is a plan, not a source.** The exact wording of the three legends is taken from the station's own prose at build time and written into the asset register row before generation. The generator never invents a fact, a date, a number or a name.

## The generation rules, in the order they bind

1. **Zero typography in the raster.** No word, no letter, no numeral, no sign, no poster, no newspaper, no book spine with a title. A photograph of a noticeboard with writing on it is unusable.
2. **No identifiable face of a real person, and no identifiable face of a named figure from the book.** Anonymous people may appear at rest, in a queue, or from behind. Where a named office holder would sit, the chair is empty or the figure is turned away and small.
3. **A face must read as a face.** Not a silhouette, not a monogram, not a seal, not a blob, not a mannequin. If a figure is present it is drawn as a person.
4. **No emblem, seal, flag or logo of a real institution.** The room is the room; the insignia is a shape the overlay can name in words.
5. **Text free but not detail free.** Papers on a table, a mace, a microphone, a bench, a queue rope, a window: these carry meaning and are wanted.
6. **Aspect ratio 16:9, target 1400 by 781 pixels**, so the overlay `viewBox` is the pixel size and a marker lands on the same bench at 1400 px and at 390 px. Minimum 1200 by 675. The file name is `scene-<page>-<station>-<slug>.webp` and it is delivered under 300 KB.
7. **Photographic or painted realism, no cartoon**, no infographic, no split panel, no collage, no text panel, no watermark, no border.
8. **Nothing may be a scaled copy of an existing asset.** Each of the eight is a new file with its own register row: station, fact carried, creation route `GENERATED_RECONSTRUCTION`, licence `GENERATED`, date, and a note of what was prohibited.
9. **A generated reconstruction is not evidence.** The register row says so, and the caption never claims the picture is a photograph of the event.

## Acceptance, which is not a lint

A plate is accepted only when a person has opened it at its rendered measure, at the column width and at 390 px, and signed it off by slug. The census checks structure, not beauty. A plate that passes `SC01` and has not been looked at is not accepted.

Rejection reasons that are not negotiable: any legible letter; any identifiable named face; a seal or monogram standing in for an institution; a composition that would not be recognised as that room by someone who has been in it.

## The order

```text
SCENE PLATE BATCH 01 - Polity - from Auditor 1, 3 November 2026

Generate eight scene plates, one per station, no more and no fewer:

1  13-union-legislature   s12-4  Speaker's chair, Table of the House, mace,
                                 benches in the well
2  16-supreme-court       s15-5  Chief Justice's court, bench, bar, record
                                 room door
3  17-high-courts         s16-2  collegium table, five chairs, papers, no dais
4  17-high-courts         s16-4  High Court bench from the bar, one empty chair
5  14-state-executive     s13-8  Raj Bhavan office, Bhopal: desk, seal case,
                                 window on the lawn, waiting bench
6  21-local-government    s20-2  gram sabha seated in a village yard, women in
                                 the front row
7  26-elections-rpa       s25-21 polling queue outside a school, EVM on the
                                 table inside
8  25-regulatory           s24-2 regulator's hearing room, long table,
                                 microphones, empty public gallery

FOR EACH PLATE
- 16:9, 1400 by 781 pixels, delivered under 300 KB as
  scene-<page>-<station>-<slug>.webp
- ZERO letters, numbers, signs, posters, logos, seals or monograms in the image
- NO identifiable face of a real or named person; anonymous figures only, at
  rest, in a queue, or from behind
- A figure, where present, reads as a person, never as a silhouette or a blob
- Photographic or painted realism. No cartoon, no infographic, no split panel,
  no text panel, no border, no watermark
- The room must be recognisable to someone who has been in it

DELIVERY
- One file per station, new, never a reuse of an existing asset
- One register row each: station, fact to be carried, route
  GENERATED_RECONSTRUCTION, licence GENERATED, date, prohibited details listed
- Do not write the overlay text. The three legends come from the station prose
  and are written by the book side, not by the generator
- Do not caption the picture as a photograph of the event

STOP AND RETURN the batch to Auditor 1 for sign off by slug at rendered
measure, 739.0 px column and 390 px. An unsigned plate is not served.
```
