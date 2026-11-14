# CH02 Scene System: Fifteen Monumental Scenes and Asset Discipline

State of assets, measured: the four production files contain zero raster images. All 25 visuals are inline SVG. The folder `image repo/02 chapter/` named in the master brief does not exist in this tree (only `image repo/01 chapter/` is present). Chapter 02 therefore has no period engravings ready for deployment, and every scene below must first be built as a hand authored SVG plate in the existing house style. If raster scene art is commissioned later, the raster rules in section 3 bind it. No station may wait on raster art: the SVG plate is the deliverable, raster is an optional enrichment.

## 1. The fifteen scenes

Each scene is assigned to exactly one home station. A scene plate always pairs with the analytical panel of its station (see the representation map): the scene shows the room, the panel carries the numbers. Scene captions state the date, the place and the decision, in that order.

| No. | Scene (date and place) | Home | What the plate must show | Panel it pairs with |
|---|---|---|---|---|
| 1 | The demand becomes a resolution: Congress adoption years, 1934 to 1938 | s2-1 | A hall in session voting by show of hands, banner free walls, period dress of the 1930s | Demand Ladder |
| 2 | The Cabinet Mission in Delhi, spring 1946 | s2-1 | Three British ministers at a table with Indian party delegations opposite, maps closed on the table | Demand Ladder |
| 3 | A provincial assembly elects by single transferable vote, July 1946 | s2-3 | Legislators marking numbered preference ballots at a long table, ballot boxes sealed | Result Ruler |
| 4 | The first sitting, Constitution Hall, 9 December 1946 at 11 in the morning | s2-4 | The semicircle with 207 seats occupied, one bench block conspicuously empty, the temporary chairman presiding | Officer Tiles |
| 5 | Nehru moves the Objectives Resolution, 13 December 1946 | s2-5 | One speaker at the table of the House, members listening, no text on any paper shown | Clause Matrix |
| 6 | The 3 June 1947 room, Viceroy House | s2-6 | Four parties around one table, a calendar and an unmarked outline map face down between them | Partition Ruler (existing Figure 5 stays the analytical home) |
| 7 | The midnight sitting and transfer of power, 14 to 15 August 1947 | s2-10 | The House at night, the new national flag of 22 July 1947 design above the chair (wheel, no charkha) | Dual function Fork |
| 8 | The Drafting Committee at work from 29 August 1947 | s3a-6 | Seven members around a table of draft bundles, one chief draftsman desk to the side, secretariat files behind | Drafting room Section Cut |
| 9 | Rau at the adviser's desk with comparative constitutions, October 1947 | s3a-6 | One desk, stacked foreign constitution volumes with blank spines, a world route map without labels | Drafting room Section Cut |
| 10 | The published draft reaches the public, February 1948 | s2-8 | A government press bundle being opened in a reading room, citizens and lawyers reading, printed lines shown as grey rules only | Production Flow |
| 11 | The due process division days, 6 to 13 December 1948 | s3b-2 | Members on their feet in argument, the chair calling the question | Evidence Matrix |
| 12 | The language settlement divisions, 14 September 1949 | s3b-2 | A division in progress, members file through the lobbies, tellers at the doors | Evidence Matrix |
| 13 | The Preamble vote and the God amendment division, 17 October 1949 | s2-5 | The House dividing, one member standing to demand the count | Clause Matrix |
| 14 | Ambedkar closing address, 25 November 1949, and adoption the next day | s2-9 | The chairman of the Drafting Committee addressing a full House, the bound draft volumes on the table | Readings Ladder with stat Tiles |
| 15 | The signing, 24 January 1950, with the calligraphed originals | s2-13 | Members signing in turn at a long table, two large bound volumes, a calligrapher pen and an illuminator brush resting beside them | Originals Tiles |

## 2. Historical accuracy rules for every scene

1. Flags by date: before 22 July 1947 no scene may show the national flag of India. Congress settings before that date use the 1931 charkha flag or no flag. From scene 7 onward the flag carries the 24 spoke wheel.
2. The room is the Constitution Hall (Central Hall) of the Council House in New Delhi for scenes 4, 5, 11 to 15: semicircular seating, chairman presiding from the raised chair, no modern microphones boom arms, no electronic voting boards, paper and ink on desks.
3. Identifiable persons may be shown only where the record places them (scene 5 Nehru, scene 8 the seven around their chairman, scene 14 Ambedkar). Where identity matters but likeness licensing is uncertain, draw the office, not the face: the chair, the table of the House, the signature desk.
4. Numbers visible in a scene must be true (207 seats occupied in scene 4 is drawn as a count caption, not faked inside the drawing).
5. Dress and props are 1946 to 1950 Indian and official British of the period: achkan and topi, saris, western suits of the period cut, fountain pens, tied file bundles with cloth tape, no ballpoint pens as hero props, no wristwatches with modern faces at readable size.

## 3. Zero typography rule for raster art (binding when raster is commissioned)

1. A generated or photographed raster image must never carry readable English or Hindi typography, dates, numerals or labels inside its pixels. Papers are shown blank or with grey rule lines. Book spines are blank. Signs and banners are plain cloth.
2. All annotation is added as vector SVG overlay text in the house classes, so it stays crisp at A4 print and passes the overflow and collision checks in `tools/check_polity.py`.
3. Every raster asset is filed in `image repo/02 chapter/` (to be created by the asset owner) with a name that carries the scene number and station, for example `scene-04-s2-4-first-sitting.jpg`, and is referenced from the chapter only through its SVG overlay figure wrapper.
4. No raster asset may be placed in the four production files until its paired panel is built, because the panel carries the examinable facts and the picture does not.

## 4. Character dossiers that scenes and Tiles share

Scene callouts and Tile panels draw on one dossier set, so a person is described identically everywhere. The dossier list for Chapter 02: Jawaharlal Nehru, Vallabhbhai Patel, Rajendra Prasad, B. R. Ambedkar, B. N. Rau, Sachchidananda Sinha, Frank Anthony, H. C. Mookherjee, V. T. Krishnamachari, G. V. Mavalankar, K. M. Munshi, N. Gopalaswami Ayyangar, Alladi Krishnaswamy Ayyar, H. V. Kamath, Kazi Syed Karimuddin, K. T. Shah, Ravi Shankar Shukla, Seth Govind Das, Hari Singh Gour, Prem Behari Narain Raizada, Vasant Krishan Vaidya, Nandalal Bose, Beohar Rammanohar Sinha. Each dossier is four fields only: role in this chapter, one date, one intervention, one exam sentence. Biographical material beyond those four fields belongs to other chapters.
