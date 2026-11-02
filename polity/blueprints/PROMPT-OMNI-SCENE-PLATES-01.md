# Image generator prompt, scene plates batch 01, revision 02

**Issued by:** Auditor 1. **Date:** 3 November 2026. **Revision 02 supersedes revision 01 in full.**
**For:** the image generator (Omni Flow or equivalent), operated through Antigravity.
**Governing documents:** `R-EX-14` overlay contract, `D-16` human proof by slug, Chief Architect ruling of 3 November 2026 section 1.

## 0. What revision 01 got wrong, and how this fixes it

Revision 01 asked the generator to name files, keep a register, and deliver into the repository. **The generator has no git access and must never be asked for any.** This revision removes every repository duty from the generator's side and hands them to the ingestion step.

| Duty | Revision 01 (wrong) | Revision 02 (binding) |
|---|---|---|
| Generate the picture | generator | generator |
| File name, size, format, compression | generator | **Antigravity**, at ingestion |
| Zero text verification | generator promised it | **Antigravity checks it, Auditor 1 rechecks the committed file** |
| Commit to `image repo/` and `polity/assets/img/` | generator | **Antigravity** |
| Register row, hash, licence, date | generator | **Antigravity writes it, Auditor 1 verifies it against the file hash** |
| Sign off at rendered measure | undefined | **Auditor 1, by slug, on the committed asset** |

**The generator's whole job is the picture.** It returns images and a plain list of what each one shows. It commits nothing, names nothing, edits nothing, and reads no ledger.

## 1. Why a raster at all

A vector plate teaches a mechanism. It cannot teach a room. Where the station is about a place where a constitutional act happens, a reader who has never been inside that room reads the prose as an abstraction. The scene gives the place, the SVG overlay gives the facts, and the HTML legend gives the facts to a reader who cannot see the picture.

**A scene is never decoration and never a substitute for a plate.** If a station's content is a process, a table or an account, it gets a vector plate and no generation request is made.

## 2. The eight scenes, one station each

| # | Page | Station | The room | The three facts the overlay will carry |
|---|---|---|---|---|
| 1 | `13-union-legislature.html` | `s12-4` Presiding officers | Speaker's chair, Table of the House, the mace in its place, benches | Speaker's election and removal; the casting vote; certification of a Money Bill |
| 2 | `16-supreme-court.html` | `s15-5` Seat, record and Article 129 | The Chief Justice's court: bench, bar, record room door | seat fixed by law under Article 130; Court of Record under Article 129; the registry |
| 3 | `17-high-courts.html` | `s16-2` Appointment | A collegium table: five chairs, papers, no dais | three senior judges plus the Chief Justice; the memorandum of procedure; time to warrant |
| 4 | `17-high-courts.html` | `s16-4` Tenure, transfer | A High Court bench seen from the bar, one empty chair | retirement age of 62; transfer by the President after consultation; consent not required |
| 5 | `14-state-executive.html` | `s13-8` Madhya Pradesh | A Raj Bhavan office in Bhopal: desk, seal case, window, waiting bench | Article 200's three courses; reservation for the President; the State acts on advice |
| 6 | `21-local-government.html` | `s20-2` Reservation and term | A gram sabha seated in a village yard, women in the front row | one third of seats reserved for women; the five year term; election before expiry |
| 7 | `26-elections-rpa.html` | `s25-21` Voting behaviour | A polling queue outside a school, an EVM on the table inside | the elector's turn; secrecy of the vote; turnout as a share of electors |
| 8 | `25-regulatory-quasi-judicial.html` | `s24-2` The regulators | A regulator's hearing room: long table, microphones, empty public gallery | the statutory power; the appeal to a tribunal; the annual report to Parliament |

**The fact column is a plan, not a source.** The three legends are written by the book side from the station's own prose, never by the generator. The generator invents no fact, date, number or name.

## 3. The generation rules, in the order they bind

1. **Zero typography in the raster.** No word, letter, numeral, sign, poster, newspaper masthead, book spine with a title, or noticeboard with writing. A picture containing any of these is unusable and is not fixable later.
2. **No identifiable face of a real person, and no identifiable face of a named figure from the book.** Anonymous people may appear at rest, in a queue, or from behind. Where a named office holder would sit, **the chair is empty.**
3. **A face must read as a face.** Not a silhouette, monogram, seal, blob or mannequin.
4. **No emblem, seal, flag or logo of a real institution.** The room is the room; the overlay names the insignia in words.
5. **Text free is not detail free.** Papers on a table, a mace, a microphone, a bench, a queue rope, a window: these carry meaning and are wanted.
6. **Aspect ratio 16:9.** Composition and scale are chosen so that a 1400 by 781 crop loses nothing that matters. Antigravity performs the crop, resize and compression.
7. **Photographic or painted realism.** No cartoon, infographic, split panel, collage, text panel, border or watermark.
8. **Nothing may be a scaled copy of an existing asset.** Each is a new picture of a different room.
9. **A generated reconstruction is not evidence.** No file may be captioned as a photograph of the event.

## 4. The order, pasteable

```text
SCENE PLATE BATCH 01 - Polity - from Auditor 1, 3 November 2026 - revision 02

You generate images only. You do not commit, name, resize, compress or
register files. You return images and a list of what each one shows.

Generate eight scene plates, one per station, no more and no fewer:

1  13-union-legislature  s12-4  Speaker's chair, Table of the House, the mace
                                 in its place, benches in the well
2  16-supreme-court      s15-5  Chief Justice's court, bench, bar, the record
                                 room door behind
3  17-high-courts        s16-2  A collegium table: five chairs, papers on the
                                 table, no dais
4  17-high-courts        s16-4  A High Court bench seen from the bar, one
                                 empty chair
5  14-state-executive    s13-8  A Raj Bhavan office in Bhopal: desk, seal
                                 case, window on the lawn, waiting bench
6  21-local-government   s20-2  A gram sabha seated in a village yard, women
                                 in the front row
7  26-elections-rpa      s25-21 A polling queue outside a school, an EVM on
                                 the table inside
8  25-regulatory         s24-2  A regulator's hearing room: long table,
                                 microphones, an empty public gallery

FOR EVERY IMAGE
- 16:9 composition, landscape, composed to survive a 1400 by 781 crop
- ZERO letters, numbers, signs, posters, logos, seals or monograms
- NO identifiable face of a real or named person
- Anonymous figures only: at rest, in a queue, or from behind
- An empty chair wherever a named dignitary would sit
- A figure, where present, reads as a person, never as a silhouette, blob,
  monogram or mannequin
- Photographic or painted realism. No cartoon, infographic, split panel,
  collage, text panel, border or watermark
- The room must be recognisable to someone who has been in it
- No re-use or rescaling of an existing asset

RETURN
- The eight images, labelled 1 to 8
- For each: one plain sentence naming the room and what is in it
- Nothing else. No file names, no repository paths, no register, no commit,
  no branch, no pull request

HANDOVER
Antigravity ingests: resize to 1400x781 WebP under 300 KB, verify the zero
text rule against the delivered file, commit to image repo/ and
polity/assets/img/, and write one register row per file with its hash.

STOP. Auditor 1 signs off by slug on the committed asset at a 739.0 px column
and at 390 px. An unsigned plate is not served.
```

## 5. What happens after generation, and who owns it

| Step | Owner | What must be true |
|---|---|---|
| 1. Generate | generator | eight images, zero text, no named face |
| 2. Deliver | generator | images plus one sentence each, no repository contact |
| 3. Ingest | Antigravity | 1400 by 781 WebP, under 300 KB, named `scene-<page>-<station>-<slug>.webp`, committed to `image repo/` and `polity/assets/img/`, one register row with the file hash |
| 4. Verify the file, not the promise | Auditor 1 | open the committed file at 100 per cent, check every letter-shaped mark, check the hash against the register row |
| 5. Sign off | Auditor 1 | by slug, at 739.0 px column and at 390 px |
| 6. Serve | implementor | `<img>` base layer plus `<svg class="annot">` overlay plus `<ol class="legend">` with at least three facts, per `R-EX-14`; `SC01` must pass |

**A machine cannot certify that a raster is free of lettering.** The census can see a raster that is missing, and it can see an overlay that is thin, but it cannot read the picture. Step 4 is a person looking. That is why `D-16` says a lint is not acceptance.

## 6. Rejection, and who pays for it

A plate is refused, not repaired, when it contains: any legible letter; any identifiable face of a real or named person; a seal or monogram standing in for an institution; or a composition that someone who has been in that room would not recognise.

**Two failures in the first two plates stop the batch.** The route is then reconsidered rather than regenerated indefinitely, because a generator that cannot hold the zero text rule will not hold it on plate eight either.
