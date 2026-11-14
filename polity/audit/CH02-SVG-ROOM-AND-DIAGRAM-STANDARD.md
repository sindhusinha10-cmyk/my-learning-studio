# Chapter 02 · Making of the Constitution

## SVG room and diagram standard: full information inside the drawing

- **Chapter:** Chapter 02 · Making of the Constitution
- **Purpose:** Convert the publisher direction into a production rule for SVG rooms, diagrams and explanation plates
- **Auditor branch:** https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp
- **Implementor branch:** https://github.com/sindhusinha10-cmyk/mp/tree/arena%2Ffee670f7-mp
- **Validation base:** `polity/audit/CH02-IMPLEMENTOR-VALIDATION-e0a2635.md`
- **Prototype builder:** `polity/audit/prototypes/build_ch02_room_svgs.py`
- **Prototype preview:** `polity/audit/prototypes/ch02-room-svg-prototypes.html`
- **Room register:** `polity/work/02/35-room-svg-register.csv`
- **Production HTML edited by this standard:** none

# 1. Binding decision

**No naked diagram.**

Every important SVG must explain itself on the canvas. A reader who sees only the SVG should learn:

1. where the event happens;
2. when it happens;
3. who is present;
4. who is absent;
5. what document, motion, article or decision is on the table;
6. what happens first, next and last;
7. what number decides the point;
8. what changes because of the event;
9. which wrong answer the examiner expects;
10. which source must settle the drawing.

Full information text belongs inside the SVG. It must be designed as labelled zones, not pasted as one paragraph under a small chart.

The HTML caption and data twin remain compulsory. They duplicate the SVG information for search, accessibility, translation and checking. They do not replace the visible explanation.

# 2. What changes from the present Chapter 02 figures

The present set has useful charts. Most still ask the surrounding prose to complete the lesson.

The new rule is stronger:

- A room must look and read like a room.
- A committee must show its table, inputs, people and output.
- A debate must show the article, amendment, chair, reply and decision route.
- A signing must show the chair, the copies, the queue and the count.
- A Parliament scene in any later chapter must show the actual chamber roles and the business moving through it.
- A data chart must show date, denominator, comparison and consequence.
- A map must show the decision mechanism, not only coloured territory.
- An argument board must show the evidence that could change the verdict.

Decorative SVG is not enough. A full information SVG is a teaching page in vector form.

# 3. Prototype proof

Three master plates have been built as design proof:

| Prototype | File | SVG text nodes | Words inside SVG | What it proves |
|---|---|---:|---:|---|
| First sitting room | `ch02-room-01-first-sitting.svg` | 74 | about 293 | A chamber can carry offices, attendance, absence, sequence, authority and exam trap together |
| Drafting workshop | `ch02-room-02-drafting-workshop.svg` | 97 | about 300 | A committee room can carry inputs, seven seats, nine persons, public comment and draft growth together |
| Signing and commencement | `ch02-room-03-signing-commencement.svg` | 75 | about 275 | A room can be joined to a legal switchboard without sending the reader back to prose |

These files are prototypes, not production figures. They use the visual language proposed here. The facts still need claim IDs and paragraph locators under the validation report.

The minimum font in each prototype master is 11 units on a 1200 unit canvas. Production also needs a stacked mobile rendition. Shrinking the master to phone width is not an acceptable mobile design.

A narrow geometry proof is included at `ch02-room-01-first-sitting-mobile.svg`. It stacks the room, sequence, counts, authority, exam line and trap in reading order. It proves the order and grouping. Production mobile plates must still pass the 360 px type gate in section 7.2, by enlarging relative type or splitting the plate into linked panels.

# 4. The seven information layers

Every room or major diagram must contain these layers.

## Layer 1: Title as a claim

The title must say what the drawing proves.

Weak: `The first sitting`

Strong: `Inside the room: the first sitting, 9 December 1946`

The subtitle must state the view and any schematic limit.

Example: `A schematic top view. Offices and the register explain the event. Dot positions are count symbols, not the historic seating plan.`

## Layer 2: The scene field

Use 55 to 65 percent of the canvas for the room, map or mechanism.

A room needs physical anchors:

- walls or chamber boundary;
- chair or presiding desk;
- central table;
- document, bill, draft, register or amendment card;
- benches, seats, queue, doors or lobbies where relevant;
- gallery or public boundary where it changes the meaning;
- empty seats where absence matters.

Do not use fake faces to carry facts. Use office medallions, seat tags, name plates and document labels.

## Layer 3: Actors and offices

Every actor must answer three questions:

1. Who or what office is this?
2. What does this actor do in the scene?
3. What happens if this actor is absent?

Use direct labels on the object. Use numbered callouts only when the object is too small for its name.

Absence is an actor layer. Draw the empty bench, ghost seat, unsigned copy, missing State or unfilled office.

## Layer 4: Sequence panel

Place `WHAT HAPPENED` on the right or along the bottom.

Use four to seven numbered steps. Each step needs:

- a verb first title;
- one or two short lines;
- a visible connection to an object in the scene.

No step should be a paragraph. If a step needs more than 22 words, split the plate or put the extra evidence in the HTML data twin.

## Layer 5: Numbers with denominators

Numbers must sit beside the object they count.

Every count needs at least two of these:

- date;
- denominator;
- comparison;
- source status.

Example: `207 present: register count at the first sitting. 389 is the planned strength, not attendance.`

Do not print a percentage unless the denominator is visible or named in the same panel.

## Layer 6: Authority and outcome

Every room needs an `AUTHORITY` or `OUTCOME` strip.

It must answer:

- Under what plan, Article, rule or resolution is this body acting?
- What can it legally do at this moment?
- What changes when the scene ends?

This layer prevents a beautiful room from becoming a historical postcard.

## Layer 7: Exam line, trap and source

The footer has three fixed parts:

1. **EXAM LINE:** one sentence a candidate can reuse.
2. **TRAP:** the nearest wrong answer.
3. **SOURCE:** the document, volume or register that settles the plate.

Production figures also need claim IDs in the register. A prototype may say `locators attach before production`. A production figure may not.

# 5. Room plate grammar

## 5.1 Choose the view by the lesson

| Lesson | Best view | Use for |
|---|---|---|
| Composition, attendance, voting strength | Top view | First sitting, divisions, seat strength |
| Authority, ceremony, public visibility | Cutaway or floor level schematic | Adoption, signing, address, oath |
| Negotiation | Table view with position cards | Cabinet Mission, Partition decisions |
| Drafting | Workshop view | Committees, Drafting Committee, secretariat |
| Procedure | Chamber plus route arrows | Bill passage, amendment, budget, question hour |
| Two institutions | Split room | Constituent and legislative capacities, Parliament and court |

Do not force every scene into a semicircle. The geometry must help the explanation.

## 5.2 Standard room objects

Use only objects that the source supports or that are clearly generic furniture:

- **Chair:** authority to recognise speakers and put the question.
- **Table:** the exact document under consideration.
- **Register:** attendance, credentials or signatures.
- **Amendment slips:** words proposed, not just topics.
- **Benches:** Government, opposition, party blocs or unassigned seats, only as the date supports.
- **Empty block:** boycott, vacancy, unfilled nomination or absent State.
- **Secretariat desk:** papers, record, drafting and calling of names.
- **Clock or date chip:** exact time where the record gives it.
- **Door or lobby:** entry, division, signing queue or exit where procedure uses it.
- **Gallery:** public visibility only where relevant.

For a modern Parliament room, adapt the object list to the House and date. Show the Speaker or Chairman, Table of the House, treasury and opposition sides where applicable, ministers, Leader of the Opposition where relevant, secretaries, reporters, mace only where that House uses it, galleries, voting route and the bill or motion on the table.

Never copy modern chamber furniture into 1946. Never give the Constituent Assembly a Government and Opposition bench unless the station proves that language for that sitting.

## 5.3 Actor representation

Preferred order:

1. Named office tag.
2. Named seat medallion.
3. Bloc bench with count.
4. Abstract person marker.
5. Silhouette without a claimed likeness.

Do not draw a recognisable face unless likeness is the teaching point and it has passed the image register. The office is usually more important than the face.

Where exact seat positions are not recorded, say so inside the plate. Use a count lens beside the room rather than pretending that the first coloured dots are real seats.

## 5.4 Arrows must carry verbs

Every arrow needs a verb:

- calls;
- presents;
- moves;
- replies;
- divides;
- signs;
- returns;
- reports;
- recommends;
- commences;
- repeals.

An unlabelled arrow is decoration. A labelled arrow is procedure.

## 5.5 Documents must be readable as objects

Show document title, date and state:

- `Objectives Resolution: moved`;
- `Draft Constitution: February 1948`;
- `Amendment No. 109: moved`;
- `English handwritten copy`;
- `Article 394: sixteen provisions on`.

Do not draw pages covered in invented handwriting. SVG text may name the document and quote short verified words.

# 6. Full information text rules

## 6.1 Text is part of the geometry

Text should be placed where the eye needs it:

- on the chair;
- on the document;
- beside the empty seats;
- along the route;
- inside the sequence panel;
- under the number it explains.

Do not collect all explanation in one beige paragraph at the bottom. The present `WHAT THIS SHOWS` band may remain only as the final synthesis. It cannot be the only explanation.

## 6.2 Text budget

For a master room plate:

| Item | Target |
|---|---:|
| Canvas | 1200 by 800 or wider landscape |
| Text nodes | 45 to 110 |
| Words inside SVG | 220 to 340 |
| Numerals | At least 6 where the event has counts |
| Object label | Usually 1 to 6 words |
| Sequence step | Usually 8 to 22 words |
| Exam line | Maximum 24 words |
| Trap | Maximum 16 words |
| Core label size | At least 11 units on the 1200 unit master |
| Source line | At least 11 units |

If the plate needs more than 340 words, split it into Plate A and Plate B. Do not shrink the font to force the chapter into one canvas.

## 6.3 Sentence discipline inside SVG

Writing inside SVG follows the same teaching discipline as prose:

- one job per label;
- no unexplained abbreviation;
- dates written in full at first use;
- no slogan without evidence;
- no adjective carrying a number's work;
- no `many`, `most` or `large` where a count exists;
- no invented quotation;
- no text baked into a raster image.

## 6.4 Accessible twin

Every production SVG needs:

- `<title>`;
- `<desc>`;
- caption;
- visible note;
- HTML data twin;
- transcript of sequence steps;
- source line;
- mobile stacked rendition;
- print rendition.

The accessible twin repeats the information. It must not contain a fuller or different fact set from the visible plate.

# 7. Responsive and print forms

One data model must generate three surfaces.

## 7.1 Desktop master

- Landscape wall plate.
- Scene and sequence visible together.
- Reader can compare room and outcome without scrolling inside the figure.

## 7.2 Mobile stack

Recompose the same groups in this order:

1. title and date;
2. room scene;
3. what happened;
4. numbers;
5. authority and outcome;
6. exam line and trap.

Do not use horizontal dragging for a core teaching plate. Do not rely on pinch zoom.

At a 360 px viewport, core labels must render at about 10 CSS px or larger. Sequence text should render at about 11 CSS px or larger. If one tall SVG cannot meet that gate, split it into two or three linked panel SVGs with repeated title context.

## 7.3 Print plate

- A4 landscape or A3 teaching sheet.
- Minimum printed label target: 7.5 pt.
- Strong contrast in greyscale.
- No meaning carried by colour alone.
- Caption and source stay on the same page as the plate.

The builder should keep scene, sequence, numbers and footer as separate SVG groups with stable ids. That permits honest recomposition rather than three unrelated drawings.

# 8. Chapter 02 room and scene inventory

The full machine readable register is `polity/work/02/35-room-svg-register.csv`.

| Plate | Stations | Required demonstration |
|---|---|---|
| R02-01 Design conference | `s2-1`, `s2-2` | Mission table, 389 formula, provincial and princely streams, withdrawal route |
| R02-02 Electoral college chamber | `s2-2`, `s2-3`, `s3a-2` | Restricted roll, provincial legislators, community colleges, STV route and party result |
| R02-03 First sitting room | `s2-4`, `s3a-3` | Prototype built: chair, deputy, secretary, register, 389 symbols, 207 present and absence |
| R02-04 Objectives floor | `s2-5` | Nehru moves the Resolution; eight clauses travel to Preamble, Articles 248 and 51 and other homes |
| R02-05 Partition decision room | `s2-6`, `s3a-7` | Decision table, dated map, votes, referendums, accession and membership flow |
| R02-06 Committee forest | `s2-7`, `s3a-4` | Assembly hub, committee rooms, Advisory subcommittees and report routes |
| R02-07 Drafting workshop | `s2-7`, `s2-8`, `s3a-6` | Prototype built: inputs, table, seven seats, nine persons, comments and adopted text |
| R02-08 Public comment circuit | `s2-8` | Draft dispatch, official and public replies, printed return bundles and revision |
| R02-09 Second reading floor | `s2-9`, `s3a-5`, `s3a-6` | Article card, amendment slips, mover, reply, chair and decision route |
| R02-10 One chamber, two bodies | `s2-10` | Same room under constituent and legislative nameboards, with Prasad and Mavalankar lanes |
| R02-11 Signing and switchboard | `s2-11` | Prototype built: three copies, signing queue, 284, Article 394 and Article 395 |
| R02-12 Women in the House | `s3a-3` | Named status cards for election, attendance, debate, committees and signing |
| R02-13 Empty benches | `s3a-1`, `s3a-7`, `s3b-5` | Dated presence and absence of League and princely blocs with textual outcomes |
| R02-14 Amendment floor | `s3b-2`, `s3b-7` | Exact words, mover, reply, division state and surviving text |
| R02-15 Borrowing library | `s3b-4`, new `s3a-9` | Eleven source shelves joined to the Indian workbench of Articles |
| R02-16 Central India map room | `s2-16`, `s3c-3` | Predecessor units, member callouts, interventions and 1956 assembly of the State |
| R02-17 Parliament and court afterlife | `s3c-0`, `s3c-4` | Amendment chamber and courtroom routes from a 1949 choice to the present rule |
| R02-18 Memory hall | `s3c-5` | One spatial revision route through design, room, drafting, charges and three dates |

Stations that presently have a chart but no scene should not automatically keep the chart. Replace it when a room or mechanism plate explains the same point better.

# 9. Diagram families beyond rooms

Rooms are the priority, not the only visual form.

## 9.1 Data plates

Use for membership, sessions, draft size and election results.

Mandatory text:

- date or stage;
- denominator;
- old and new value;
- what changed;
- what did not change;
- source state.

A bar without a denominator fails.

## 9.2 Mechanism plates

Use for election, amendment, bill passage, public comment and commencement.

Mandatory text:

- input;
- actor;
- rule;
- decision point;
- output;
- failure or refusal route.

## 9.3 Map plates

Use for Partition, princely accession and Madhya Pradesh formation.

Mandatory text:

- date of the map;
- unit name at that date;
- mechanism by which the unit decided or joined;
- boundary status;
- membership consequence.

A coloured map without a mechanism panel fails.

## 9.4 Argument plates

Use for the six charges and legacy claims.

Mandatory text:

- claim at its strongest;
- best supporting fact;
- best limiting fact;
- Article or event that tests it;
- verdict;
- condition that would change the verdict.

## 9.5 Person plates

Use for women, officers, committee members and Madhya Pradesh members.

Mandatory fields:

- name;
- constituency or route into the room;
- office or committee;
- one dated intervention;
- attendance or signing status where relevant;
- one exam sentence.

A grid of names without work done is only a roll, not a teaching plate.

# 10. Parliament room rule for the whole book

The user's room direction applies beyond Chapter 02.

Whenever a station teaches something that happens in a Parliament chamber, State Legislature, court, committee room, council or constituent body, the default visual is a room plate.

The plate must be specific to:

- House;
- date;
- presiding officer;
- seating logic at that date;
- document or motion;
- procedure;
- galleries and officials where they matter;
- voting or decision route;
- result.

Generic chamber clip art fails. The room must change when the institution, date or procedure changes.

For a modern Parliament lesson, the implementor must choose between the old and new Parliament context according to the station date. The plate must not blend furniture, seating and technology from different periods.

# 11. Production workflow

## Step 1: Write the plate brief

Use one row in the room register. Fill every field before drawing.

## Step 2: Lock the claims

Attach claim IDs to every date, name, count, quotation and outcome.

Red status means research is missing. Amber means a source is named but the locator is not pinned. Green means the claim is entailed.

Only green plates enter production.

## Step 3: Draw the scene skeleton

Place room boundaries, chair, table, document and actor zones before adding decoration.

## Step 4: Add sequence and numbers

Number the event. Place each number beside its object.

## Step 5: Add authority, outcome and trap

Write these before polishing colours. If the plate does not teach without colour, it is not ready.

## Step 6: Render three forms

Generate desktop, mobile and print from the same grouped source.

## Step 7: Inspect at real sizes

Check at 1200 px, 768 px, 360 px and print proof. Look for clipped words, arrows crossing names, ghost seats that look occupied and panels that steal the scene.

## Step 8: Run gates

A room plate fails if any condition below is true:

1. fewer than 24 meaningful labels;
2. fewer than 6 numerals where the event has counts;
3. no date or place;
4. no sequence;
5. no outcome;
6. no authority;
7. no trap;
8. no source line;
9. unlabelled arrow;
10. exact seating implied without evidence;
11. absence not drawn where absence decides the lesson;
12. text below the size floor;
13. clipped or overlapping text;
14. meaning carried by colour alone;
15. no mobile stack;
16. no data twin;
17. a served number lacks a claim ID.

# 12. How this modifies the validation recommendations

The validation report warned that explanation was trapped inside SVG as small prose. That warning stands against unstructured text.

It should not be read as a direction to make SVG sparse.

The new settlement is:

- keep full information inside the SVG;
- organise it into scene labels, sequence, numbers, authority, outcome and trap;
- remove only duplicate or unstructured paragraph text;
- mirror the same information in HTML;
- recompose for mobile and print.

A sparse chart plus a long caption does not satisfy this standard. A dense but legible room plate does.

# 13. Implementor handover

Build in this order:

1. Correct and fact lock the three prototype plates.
2. Convert the prototype layout into reusable grouped components.
3. Build R02-04 Objectives floor.
4. Build R02-06 Committee forest.
5. Build R02-09 Second reading floor after the session and amendment registers lock.
6. Build R02-10 One chamber, two bodies.
7. Replace duplicate seat charts with one canonical data plate.
8. Complete the remaining register rows station by station.

Return each plate with:

- SVG source;
- desktop render;
- mobile render;
- print proof;
- data twin;
- claim ID list;
- unresolved fact list;
- checker output.

The test is simple. Hide the prose. If the SVG still teaches the event accurately, it passes the publisher's direction.
