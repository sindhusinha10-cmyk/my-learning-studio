# Chapter 02 Motion Graphics Plan: A Nation Writes Itself Down

**Overall chapter.** Chapter 02, Making of the Constitution.
**Files covered.** Chapter 02, Making of the Constitution, 1946 to 1950; Chapter 03A, The Assembly: Who Was in the Room; Chapter 03B, "An Elite Document"? The Six Charges; Chapter 03C, The Legacy, the Exam and the Present.
**Served tree measured.** `arena/fee670f7-mp` at `b3e1d11`.
**Specification branch.** `arena/861081c9-mp`.
**Status.** Auditor plan and implementor specification. No production HTML is edited by this file.
**Companion standards.** `CH02-CREATIVE-MASTERPLAN.md`, `CH02-REPRESENTATION-REVIEW.md`, `ch02-scene-system.md` and `polity/work/02/32-creative-prototype.html`.

---

## 1. Decision

Yes. Motion graphics should be planned for Chapter 02, but not as one long video pasted above the text.

The correct product is a set of short, silent, step controlled SVG motion graphics inside the stations. Each one animates a change that static prose makes hard to see: a House changing size, a voter passing through two filters, a clause moving from committee to Article, a charge receiving evidence and a verdict, or three dates separating into adoption, signature and commencement.

The chapter already has the raw material:

| Measured asset | Current state |
|---|---:|
| Stations across the four files | 46 |
| Built SVG figures | 29 |
| Motion tokens in the source files | 0 |
| Fully specified room scenes waiting as still plates | 15 |
| Existing panel grammar | Flow, Fork, Matrix, Ladder, Ruler, Ledger, Section Cut, Tile |

Motion is therefore a new layer on figures that already exist or are already specified. It must not replace the static figure. The final frame of every motion graphic is the static figure a student can print, revise and copy by hand.

## 2. The motion thesis

**Watch the room change, then read why it mattered.**

The existing creative thesis remains: enter the room, check the record, judge the reckoning, carry the card. Motion gives each movement a different action.

| Movement | Files | Motion action | Student job |
|---|---|---|---|
| 1. The Room | 02 | Build, split, shrink and refill the Assembly | Follow who gained power to decide |
| 2. The Record | 03A | Count, filter, trace and timestamp | Verify the number before trusting the sentence |
| 3. The Reckoning | 03B | Present evidence, divide, balance and stamp | Judge each charge from the record |
| 4. The Afterlife | 03C | Repair, complete and carry forward | Convert the story into Prelims facts and a Mains answer |

A motion graphic is approved only if movement itself teaches a relation. If the same point is equally clear in a table, keep the table.

## 3. Format system

### 3.1 Four products made from the same scenes

| Product | Length | Use | Rule |
|---|---:|---|---|
| Chapter opener | 70 to 80 seconds | Opens file 02 and previews the whole argument | Silent by default, captions on, no fact appears only here |
| Station motion graphics | 25 to 60 seconds each | Sit inside the station that teaches the fact | Five beats, user controlled, final frame static |
| Draw with me strips | 20 to 35 seconds each | Mains revision at the card and memory hall stations | A hand style line is drawn in the order a student should copy it |
| Optional assembled film | 8 to 10 minutes | Download, classroom use or revision away from the page | Assembled later from approved station scenes, never authored separately |

Phase 1 should not record voiceover. The explanation is carried by short captions inside the page and by the transcript under each graphic. Audio can be added after the scripts pass fact audit, because a wrong spoken date is harder to correct than a wrong caption.

### 3.2 The five beat contract

Every station motion graphic uses the same five beats:

| Beat | Name | Visual job | Explanation job |
|---:|---|---|---|
| 1 | Question | Show the problem or the starting state | Ask the one question the graphic will settle |
| 2 | Build | Assemble actors, seats, files or clauses | Name the parts and the authority behind them |
| 3 | Change | Morph, move, divide, stamp or travel | Show the mechanism, not only the result |
| 4 | Consequence | Hold the new state long enough to read | State what became possible or impossible |
| 5 | Trap check | Reveal the tempting wrong pair or ask one question | Make the student use the graphic once before scrolling |

Production limits:

1. On screen text: maximum 12 words in a beat and 55 words in one graphic.
2. Narration or transcript: maximum 110 words for a 45 second graphic.
3. No sentence over 45 words.
4. Every number in motion also appears in the final static frame and in nearby HTML text or a table.
5. The student controls play, pause, previous beat, next beat and restart.
6. No sound starts automatically.
7. The graphic pauses when it leaves the viewport.
8. Print always receives beat 5, the completed static figure.

### 3.3 Motion vocabulary

Use a small repeated vocabulary so students learn the grammar once:

| Motion | Meaning in this chapter | Best use |
|---|---|---|
| Dot seats fill, split or leave | Membership changes | 389 to 299, 207 present, women in the room |
| A card travels along a path | A proposal or clause moves through institutions | Rau draft to adopted Article |
| A bar opens into sub bars | A total hides a politically important split | 296 into community seats |
| A calendar page turns | Sequence and delay matter | Demand, readings, signing |
| A stamp lands | A decision or verdict has been reached | Rejected amendment, charge verdicts |
| A scale tips and settles | Evidence is being weighed | Six charges, social revolution |
| A line is drawn by hand | The student should reproduce this in Mains | Seat ruler, readings steps, charge ledger |
| A door opens or stays shut | Entry, absence or exclusion | League boycott, princely states, public comment |

## 4. Master storyboard

### Wave 1: eight core graphics

These eight carry the chapter argument. Build them first.

| ID | Station | Time | Motion beats | Explanation the student must receive | Final static frame |
|---|---|---:|---|---|---|
| M02-00 | `s2-0` | 75 sec | A blank semicircle builds through Design, Election, Room, Draft and Text. The room shrinks in 1947, a draft travels across desks, 284 signature marks appear, and the book opens on 26 January 1950. | The Constitution was not created on one date. A British plan designed the body, Indians were elected indirectly, Partition changed the room, committees and readings made the text, and adoption, signature and commencement are three separate acts. | Five stage chain of custody |
| M02-02 | `s2-2`, `s3a-1` | 50 sec | 389 blocks form. The bar splits into 296 and 93. The 296 opens into 292 plus 4. The 292 opens into General 210, Muslim 78 and Sikh 4. A population ruler marks roughly one seat per million. | The Assembly was a population map drawn through communities and rulers. The denominator matters: the League won 73 of the 78 Muslim seats, while 93 princely state seats were nominated and were not filled by election. | Seat design ruler |
| M02-04 | `s2-4`, `s3a-3` | 40 sec | Constitution Hall semicircle fills to 207 dots. Nine dots turn gold for the women present. One bench block remains outlined and empty. The temporary chair nameplate changes from Sachchidananda Sinha to Rajendra Prasad. | On 9 December 1946 the question was not only who attended. It was also who refused to enter. The first day count is 207, including nine women, and Sinha presided only until the Assembly elected its President. | First day dot room |
| M02-05 | `s2-5` | 45 sec | Nehru resolution sheet opens on 13 December 1946. Ribbons named sovereignty, justice, equality, freedom and safeguards travel into a Preamble frame. The calendar reaches adoption on 22 January 1947. Later words appear behind a dated 1976 side gate. | The Objectives Resolution fixed the destination before the machinery was drafted. Much of the Preamble language grows from it. Socialist, secular and integrity entered the Preamble later, so the motion must not place the 1976 words inside the 1946 sheet. | Objectives to Preamble morph |
| M02-07 | `s2-7`, `s3a-4`, `s3a-6` | 55 sec | The House sends eight files to eight committee tables. Chair colour shows Nehru three, Patel two, Prasad two and Ambedkar one. The Advisory file opens into four sub committees. All files converge on the Drafting Committee table, where two member tiles are replaced. | A House of 299 did not draft in plenary session. Committees settled policy first, sub committees handled rights and minorities, and the Drafting Committee turned decisions into legal language. | Committee machine |
| M02-08 | `s2-8`, `s2-9`, `s3a-6` | 60 sec | One clause card travels from committee decision to Rau desk, Drafting Committee, published draft, public comments, first reading, clause by clause second reading, third reading and adopted Article. Counters settle at 165 days, 114 draft days, 7,635 amendments tabled and 2,473 debated. | The text was neither copied in one sitting nor voted through unread. Rau prepared a working draft, the committee revised it, the country commented, and the Assembly spent most of its draft time arguing clause by clause. | Clause journey flow |
| M02-13 | `s3b-0` to `s3b-10` | 60 sec | Six charge sheets enter a courtroom board. Evidence cards load both sides of a ledger for each charge. A verdict stamp lands: true for authorship, half true for four charges, false of the content for the lawyers charge. | The Assembly can be criticised accurately only charge by charge. It was indirectly chosen and socially narrow. It still abolished untouchability, rejected separate electorates, created universal franchise and recorded substantial dissent inside its own majority. | Six verdict wall |
| M02-15 | `s2-11`, `s3a-5` | 45 sec | Three calendar gates separate. Text adopted on 26 November 1949. A 59 day rail runs to 24 January 1950, where 284 signature strokes appear on the signed originals. A final two day step opens the Republic gate on 26 January 1950. | Adoption finished the text. Signature authenticated the originals. Commencement made the remaining provisions law. Mixing those acts is the commonest date error in the chapter. | Three date gate |

### Wave 2: evidence and argument graphics

| ID | Station | Time | Motion beats | Explanation | Student action |
|---|---|---:|---|---|---|
| M02-01 | `s2-1` | 45 sec | A compressed timeline climbs twelve rungs from 1895 to 1946. Grey rungs mark Indian opinion. Gold turns at 1940, 1942 and 1946 mark British acceptance, a failed mechanism and a published plan. | The demand was Indian and fifty years old. It became workable only when the argument moved from principle to seats and procedure. | Tap the first rung where Britain accepted the principle. |
| M02-03 | `s2-3`, `s3a-2` | 45 sec | A large but restricted voter crowd passes into provincial assemblies. Numbered preference ballots move through community trays. Result blocks settle at Congress 208, League 73 and others 15. One door to the Interim Government opens while the Assembly door stays shut for the League. | The Assembly was twice removed from the voter and communally filtered at the second step. Election and boycott are both parts of the mandate story. | Identify the filters removed by Articles 325 and 326 in the final text. |
| M02-06 | `s2-6`, `s3a-1` | 50 sec | An outline map and seat room run together. Members from territories that became Pakistan leave the Indian Assembly frame. Princely state members enter. The counter moves through the change and settles at 299, split 229 and 70. | Partition did not merely subtract members. It changed the political problem inside the room and made a stronger Centre and joint electorates easier to settle. | Explain why 389 minus 299 is a net change, not a list of ninety departures. |
| M02-10 | `s3a-3`, `s3a-7` | 45 sec | The first day dot room zooms from nine women present to fifteen women who served in all. Fifteen tiles unfold in reading order. The camera then pulls back to outlined absence zones for the League, princely subjects and Indians outside the limited franchise. | Representation has two records: the women who entered and spoke, and the far larger India that had no direct route into the room. Both must be carried into the verdict. | Pick one present voice and one absent constituency. |
| M02-11 | `s3b-2`, `s3b-7` | 50 sec | Amendment cards enter the floor on a 1948 to 1949 date rail. Three expand: K. T. Shah words, due process, and God in the Preamble. A division counter settles at 41 to 68 for the God amendment. Each losing card receives a negatived stamp but remains pinned to the record wall. | A dominant party did not end argument. The Assembly defeated proposals from inside its own majority and the Debates preserve the size of the losing side. | State what a defeated amendment proves and what it does not prove. |
| M02-12 | `s3b-4` | 55 sec | Eleven source passports arrive in five clusters. Each feature receives a stamp: adopted, adapted, transformed or refused. The features land in Article homes. A final due process card is stopped at the Indian gate and replaced by procedure established by law. | Borrowing is not the same as copying. The examination answer must name the source, the Indian Article and the change India made on entry. | Classify one feature before the stamp lands. |
| M02-14 | `s3b-8`, `s3b-9` | 45 sec | Four test groups open: Article 17; Article 15(2); Articles 23 and 24; and redistribution under Part IV. A property lock remains on the opposite side. The scene ends with repair tags dated later. | The social revolution claim is tested by clauses that cost the dominant social order something. The same text also protected property and deferred major reforms. | Name the payer for each clause. |
| M02-16 | `s3c-0`, `s3b-9` | 50 sec | A bound Constitution travels along a repair rail. Patches appear for the First Amendment, the 42nd and 44th Amendments, local government, Bommai and Puttaswamy. An Article 44 outline remains unfilled. | The afterlife both completes and corrects 1950. Later amendments and judgments are evidence about what the Assembly left unfinished. | Sort each later change into completion or repair. |
| M02-17 | `s2-16`, `s3c-3`, `s2-13` | 40 sec | A Madhya Pradesh thread moves from Central Provinces and Berar, Madhya Bharat and princely units to Constitution Hall. Pins settle on named members and the language debate. The line ends at Jabalpur, where a gold illumination border draws itself around the Preamble frame. | Madhya Pradesh is not an appendix. Its members entered national debates, its Hindi politics shaped the language settlement, and Beohar Rammanohar Sinha helped give the original its visual form. | Trace one person from State unit to Assembly intervention. |
| M02-18 | `s3c-5` | 60 sec | Pieces from earlier graphics fly into one wall chart: dates, numbers, committee tree, readings and verdict stamps. At three pauses the moving piece stops and the caption asks for the missing value. | Revision is reconstruction. If the student can rebuild the wall chart, the chapter facts are connected rather than memorised as a list. | Complete the three blank values before reveal. |

### Small utility motions

These are optional and should be built only after Waves 1 and 2 pass audit:

| ID | Station | Motion | Purpose |
|---|---|---|---|
| M02-09 | `s2-10` | The same chamber swaps nameplates between Constituent Assembly and Dominion Legislature, with Rajendra Prasad and G. V. Mavalankar shown by office. | Teaches the dual function without a paragraph. |
| M02-19 | `s2-13` | English and Hindi originals open side by side. Calligraphy strokes form, signatures appear, and a separate authority seal dated 1987 lands only on the Hindi legal status line. | Separates original calligraphy from later authoritative text status. |
| M02-20 | `s2-14` | Nine person tiles assemble into four work groups: preside, negotiate, draft and record. | Kills the one man made the Constitution error. |
| M02-21 | `s3c-1` | A blank Mains page receives introduction, evidence, counter evidence, verdict and conclusion blocks with a 250 word counter. | Converts the chapter verdict into answer architecture. |

## 5. Gold scripts

Build these three first. They test the three hardest motion types: number morph, process travel and argument judgement.

### Gold 1: M02-02, The Seat Morph

**Stations.** `s2-2` and `s3a-1`.
**Question.** Who was the Assembly designed to represent?
**Static final frame.** Seat design ruler.

| Time | Visual | On screen text | Explanation caption |
|---|---|---|---|
| 0 to 6 sec | 389 small seat blocks assemble into one House outline. | 389 seats designed | The Cabinet Mission fixed the Assembly at 389 seats on 16 May 1946. |
| 6 to 15 sec | The House splits into a large block of 296 and a separate block of 93. The 93 block receives nomination tags, not ballot marks. | 296 British India. 93 princely states. | British India supplied elected seats. The princely state seats were to be filled by nomination. |
| 15 to 26 sec | The 296 block opens into 292 provincial seats and 4 Chief Commissioner province seats. A population ruler stretches below. | Roughly one seat per million | Population fixed the provincial share, so larger provinces sent more members. |
| 26 to 39 sec | The 292 block opens into General 210, Muslim 78 and Sikh 4. The later result 73 appears inside the Muslim segment without replacing the denominator. | League: 73 of 78 Muslim seats | That denominator is the point. The League result proves its hold on the reserved Muslim electorate. |
| 39 to 50 sec | The full bar returns. Ballot icons appear only on the elected route; nomination tags remain on 93. | Elected, filtered and nominated | The design mixed indirect election, communal electorates and princely nomination. That mixture is the first charge against the Assembly. |

**Trap check.** "Were all 389 members elected?" Answer in caption: No. The 296 British Indian seats were filled indirectly through provincial assemblies, and the 93 princely state seats were nominated.

### Gold 2: M02-08, The Clause Journey

**Stations.** `s2-8`, `s2-9` and `s3a-6`.
**Question.** How did a political decision become an Article?
**Static final frame.** Clause journey flow.

| Time | Visual | On screen text | Explanation caption |
|---|---|---|---|
| 0 to 7 sec | A blank clause card is placed on a committee table. Three report folders close behind it. | First: settle the principle | Major committees settled the main policy choices before legal drafting began. |
| 7 to 16 sec | The card moves to B. N. Rau desk. Comparative constitution volumes remain blank spined. A draft bundle is tied. | Rau working draft: October 1947 | Rau prepared the first working draft for the Drafting Committee to revise. |
| 16 to 26 sec | The bundle reaches seven desks. Two nameplates are replaced. The card text changes from rough lines to numbered clause form. | Drafting Committee: 141 days | The committee sat for 141 days and turned decisions and Rau draft into a publishable text. |
| 26 to 36 sec | The draft leaves the room through a publication door. Comment envelopes return and are sorted into the second draft tray. | Draft published: February 1948 | Publication invited public and institutional comment, and a revised draft followed in October 1948. |
| 36 to 48 sec | The card enters the Assembly semicircle. It passes a general debate gate, then a long clause by clause corridor where amendment slips attach and fall away. | Second reading decided the text | The Assembly used 114 of its 165 sitting days on the Draft, most of them in detailed consideration. |
| 48 to 60 sec | A third reading seal lands. The card becomes a numbered Article page in the bound Constitution. Counters settle below. | 7,635 tabled. 2,473 debated. | The amendment counters show a working legislature, not a body merely signing a prepared script. |

**Trap check.** "Did Ambedkar write the Constitution alone?" Answer in caption: No. Committees settled policy, Rau prepared the working draft, the Drafting Committee revised it, and the Assembly debated and adopted the text.

### Gold 3: M02-13, The Six Charges Verdict Wall

**Stations.** `s3b-0` and `s3b-10`, with links into each charge station.
**Question.** Was the Constitution an elite document?
**Static final frame.** Six verdict wall.

| Time | Visual | On screen text | Explanation caption |
|---|---|---|---|
| 0 to 8 sec | Six charge sheets pin themselves to a plain courtroom board. No judge figure is shown. | Six charges. Six separate verdicts. | The chapter does not ask for loyalty. It asks what the record proves on each charge. |
| 8 to 18 sec | Charge one evidence fills a ledger: limited franchise, indirect election and nominated seats on one side; Article 326 on the other. A true stamp lands on authorship. | Charge 1: true of authorship | The Assembly was not directly elected by adult franchise. Its boldest reply was to give that franchise to the republic it created. |
| 18 to 30 sec | Charges two, four, five and six receive evidence cards on both sides. Division dots, committee files, empty League seats and deferred reform tags appear in sequence. Half true stamps land one by one. | Four charges: half true | Debate was real but unequal, borrowing was extensive but transformed, the League absence damaged legitimacy, and social change was begun but deferred. |
| 30 to 42 sec | Charge three opens four Article doors: 17, 15(2), 24 and redistribution. A false of the content stamp lands. | Lawyers charge: false of content | Legal form does not settle social purpose. Several clauses turned the State against caste exclusion, restricted public access and child labour. |
| 42 to 55 sec | All six sheets pull back into a wall. The earlier seat dots appear faintly behind the first sheet and the Article doors behind the third. | True in authorship. False in purpose. | That sentence is the Mains conclusion, but it earns marks only when the evidence for both halves is shown. |
| 55 to 60 sec | The wall freezes and station links glow under each charge. | Open one charge and test the stamp | The motion is a map of the argument, not a substitute for reading the evidence stations. |

**Trap check.** "Does a half true stamp mean the charge can be ignored?" Answer in caption: No. It means the evidence supports part of the charge and limits the rest.

## 6. Chapter opener script

**ID.** M02-00.
**Plays at.** Opening of file 02.
**Duration.** About 75 seconds.
**Sound.** Silent in Phase 1, captions visible.

| Time | Visual | Caption |
|---|---|---|
| 0 to 10 sec | A demand line climbs from 1895 to 1946 and stops at a sealed plan dated 16 May 1946. | For fifty years Indians demanded the right to write their own constitution. In 1946 a British plan finally fixed the body and its arithmetic. |
| 10 to 22 sec | Seat blocks form 389, split by election and nomination, then fill a semicircle with 207 present. | The Assembly was indirectly elected, communally filtered and partly nominated. It met in Constitution Hall on 9 December 1946. |
| 22 to 34 sec | Objectives Resolution ribbons move into a Preamble frame. A map line then redraws the room to 299. | It promised a sovereign republic derived from the people. Partition then changed both the country and the House that was writing for it. |
| 34 to 50 sec | Committee files converge, a clause travels through draft and readings, amendment counters settle. | Committees settled policy. Rau and the Drafting Committee produced the text. The Assembly spent 114 sitting days arguing over the Draft. |
| 50 to 65 sec | Six charge sheets appear behind the bound text and receive verdict stamps. | The record also leaves hard questions: limited franchise, one party dominance, borrowing, absence and deferred social change. |
| 65 to 75 sec | Calendar gates separate adoption, signature and commencement. The final frame becomes the five stage opener figure. | Adopted on 26 November 1949. Signed on 24 January 1950. In force on 26 January 1950. This chapter keeps those acts apart. |

## 7. How the motion layer should be built

### 7.1 Production form

Use inline SVG already generated by the figure system. Add motion states to the same figure rather than producing a separate video file.

Recommended source token:

```html
<!--MOTION:ch02-seat-morph-->
```

Recommended rendered structure:

```html
<figure class="motionfig" data-motion="ch02-seat-morph" data-step="1">
  <div class="motionhead">
    <span>Motion: The Seat Morph</span>
    <span>50 seconds, five beats</span>
  </div>
  <svg role="img" aria-label="...">
    <g data-beat="1">...</g>
    <g data-beat="2">...</g>
    <g data-beat="3">...</g>
    <g data-beat="4">...</g>
    <g data-beat="5">...</g>
  </svg>
  <p class="motioncap" aria-live="polite">Beat caption</p>
  <div class="motioncontrols">
    <button data-motion-prev>Previous</button>
    <button data-motion-play>Play</button>
    <button data-motion-next>Next</button>
    <button data-motion-restart>Restart</button>
  </div>
  <details class="motiontranscript">
    <summary>Read the explanation</summary>
    <ol>...</ol>
  </details>
  <figcaption>...</figcaption>
</figure>
```

Technical rules:

1. Animate `transform`, `opacity` and `stroke-dashoffset` first. Avoid layout animation.
2. Use one shared script for all motion figures. Do not copy a separate player into every station.
3. Store beat captions and timings in one data block per figure so the auditor can read the script without opening SVG geometry.
4. When JavaScript is absent, show beat 5 and the full transcript.
5. When `prefers-reduced-motion` is set, show the beats as a static storyboard strip.
6. On narrow screens, do not shrink the wide scene until labels fail. Reorder the same beats into a vertical sequence or crop into two panels.
7. Print CSS forces beat 5, hides controls and prints the transcript in condensed form only where the station card asks for it.
8. Keep each rendered motion figure under 150 KB before compression. Reuse symbols for seats, doors, stamps, files and calendar pages.
9. Optional MP4 or WebM exports are generated from the approved SVG states. They are distribution copies, not the source of truth.

### 7.2 Image and scene discipline

1. Existing SVG figures become final frames wherever possible.
2. The fifteen scene plates in `ch02-scene-system.md` supply room compositions. Motion may move doors, files, dots and stamps inside them.
3. Do not animate facial expressions or invented dialogue.
4. Show identifiable people mainly through office, nameplate, desk and recorded action. This avoids weak likeness and keeps the institution as the subject.
5. Flags obey the date rule already in the scene system. No 24 spoke national flag before 22 July 1947.
6. Raster images, if commissioned later, carry no readable words or numbers. All labels remain SVG or HTML text.
7. Direct quotations appear only where the chapter already carries a verified CAD citation. Motion captions otherwise paraphrase.

### 7.3 Figure register additions

Every motion figure needs these fields in the figure register:

| Field | Purpose |
|---|---|
| `motion_id` | Stable token such as `ch02-seat-morph` |
| `home_station` | One primary station; cross references listed separately |
| `beats` | Count and duration of each beat |
| `fact_ids` | Register or probe ids that pay for every number and date |
| `static_final_frame` | The existing or new figure id used in print |
| `transcript_words` | Checked against the duration limit |
| `reduced_motion` | Static storyboard present or absent |
| `review_by` | Required only where a current affairs beat carries a moving fact |

## 8. Build sequence

| Phase | Build | Audit test before moving on |
|---:|---|---|
| 0 | Lock scripts for M02-02, M02-08 and M02-13. Mark every date, number and name to its chapter source. | Script fact check with zero unsupported beats |
| 1 | Build the three gold motion graphics as SVG state figures. | Static contact sheet of all fifteen beats, phone width check, reduced motion check |
| 2 | Auditor Motion Round 01 on the gold three. | A first time reader answers the beat 5 question from the graphic alone |
| 3 | Build the remaining Wave 1 graphics: opener, first sitting, Objectives morph, committee machine and three date gate. | Figure register complete and no fact exists only in motion |
| 4 | Build Wave 2 evidence graphics file by file. | Station delta clean for numbers after every station |
| 5 | Build draw with me strips and the memory hall assembly. | A student can copy each strip by hand in about 45 seconds |
| 6 | Optional audio and video export. | Transcript, captions and fact script are identical across page, audio and video |

Do not animate all 46 stations. Stations whose job is a ledger, exam table, source list or closing card should remain still unless a small reveal makes the sequence materially clearer.

## 9. Acceptance gates

A motion graphic is ready for audit only when all nine lines pass:

1. **Fact gate.** Every date, count, name and verdict is already supported in the station or a named fact register row.
2. **Static gate.** Beat 5 works as a complete printed figure without play.
3. **Explanation gate.** Transcript sentences are 45 words or fewer, and difficult terms are glossed at first use.
4. **Question gate.** Beat 5 asks or answers one examination question.
5. **Accessibility gate.** Keyboard controls work, captions update politely, colour is not the only signal, and reduced motion receives a storyboard.
6. **Phone gate.** All essential labels remain readable at 360 CSS pixels wide.
7. **Performance gate.** No autoplay media download, no layout shift, and shared player code only.
8. **Print gate.** Controls disappear, the final frame appears, and figure numbering remains sequential.
9. **No loss gate.** Station delta reports zero missing numbers after the motion figure replaces or joins a static figure.

## 10. Implementor handover line

Build the gold three only: `ch02-seat-morph`, `ch02-clause-journey` and `ch02-verdict-wall`. Use the existing SVG figure family as the final frame, add five controlled beats per figure, and return a contact sheet of every beat at desktop and phone widths. Claim only **ready for audit**. Do not build the chapter opener or Wave 2 until Auditor Motion Round 01 closes.

**Bottom line.** Chapter 02 should not become a film with text attached. It should become a readable evidence chapter in which the hardest changes can be watched once, checked in a static frame, and then reproduced by hand in an answer.
