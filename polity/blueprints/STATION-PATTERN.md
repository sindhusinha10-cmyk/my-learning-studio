# The station pattern, and the three layers of a drawing

Two things were missing from every chapter built so far, and both are now fixed rules rather than preferences. The first is the order in which a station teaches. The second is what a station is allowed to draw. Both come from the audit of 28 October 2026, which found that the pages were accurate and still hard to answer from: no station carried arithmetic, and the institutional chapters had no room in them.

Every teaching station, in every chapter, is built in this order.

| Element | What the reader gets | Rule |
|---|---|---|
| Answer in 20 seconds | the one line answer to the station's question | actor, verb, threshold or result, with no history first |
| Text first | the Article, rule or holding in plain words | quote only the words that decide the point, and name the clause |
| How it works | the sequence, the arithmetic or the route | a sequence goes in a Flow, a comparison goes in a Matrix, and neither is buried in prose |
| Worked example | one real bill, case, committee, court or Madhya Pradesh example | date it, and say what changed because of the rule |
| Trap pair | the wrong statement an examiner will offer, corrected | two lines: "Not X. Y, because Article or case." |
| Mains ingredient | the issue, the working problem, the reform or the evaluation line | full model answers stay in chapter 28; this station carries ingredients and a pointer |
| Prelims self check | three statement checks generated from the station's own facts | labelled as drill; official previous-year text stays in chapter 27 |

## The arithmetic rule

No majority, threshold, fund, quorum, bench or clock is taught by definition alone. Every one of them arrives with a worked sum, because the sum is what the examiner tests and what a candidate forgets under pressure.

The house example, reused wherever it fits: take a House of the People with 543 sanctioned seats, 3 vacancies and 400 members present and voting. A simple majority needs 201. An effective majority counts the 540 members then in office, so it needs 271. An absolute majority counts all 543 sanctioned seats, so it needs 272. Article 368 needs both tests, so 272 is the working number here. One worked example teaches four definitions and produces a table a candidate can reproduce in the hall.

## Sentence rules

1. Start with the actor: "The Council of States chooses", "The President recommends", "The House may reduce".
2. Put the number beside the body it counts: sanctioned strength, present strength, members present and voting, all the then members.
3. Split every sentence that carries a rule, an exception and a consequence. Those are three sentences, not one.
4. Gloss the term in brackets at first use, then use the term alone.
5. Every case gets four lines: issue, holding, limit, present status. A case under reference carries the status line.
6. Every Article gets four lines: text, actor, threshold, exception.
7. Do not write "final", "absolute" or "complete" unless the next line gives the limit.

No sentence over 45 words. The audit counted 9 over the limit in chapter 12, 26 in chapter 15 and 18 in chapter 16, and that is a repair list, not a style note.

## The three layers

The book already has nine or ten dense SVG figures per institutional chapter. The gap is not quantity and the answer is not more of the same: the present figures use a 980 unit canvas with 11 to 17 unit text, which on a phone becomes a shrunken poster. Each important station instead carries three linked layers.

| Layer | Job | Limit |
|---|---|---|
| Room scene SVG | spatial memory: who sits where, which door opens, who can stop the process | 7 labels inside the scene at most, and no paragraph inside the drawing |
| SmartArt SVG or HTML carrier | the exact sequence, matrix, threshold or timeline | Flow, Fork, Matrix, Ladder or Ruler, with every Article and number here |
| By hand strip | the 45 second sketch a student can reproduce in a mains answer | monochrome, 5 boxes or 4 rungs at most, no dependence on colour |

Every room scene carries the same grammar: actors as seats, desks or counters and never as decorative crowds; authority badges naming the Article, rule, section or case that gives the actor power; doors for permitted routes and locked doors for prohibited ones; clocks for the examinable time limits; an output tray showing the legal result; and a trap strip underneath with one wrong statement corrected.

A photograph is allowed only to identify a building, a person already in the historical record, or a physical object such as a ballot unit. A photograph is never evidence for a legal rule, words are never baked into a raster image, and teaching labels stay in SVG text or HTML beside the image.

On a narrow screen the room is redrawn as two stacked panels or replaced by labelled cards in reading order. The test is that a student reading on a phone sees the same facts at readable size, not the same poster at half scale.

## Who makes what: the research handover and the drawing handover

The division is fixed, because a chapter that is researched and built by the same hand has no check in it.

**The auditor produces, and nothing else.** For every station: the claim blocks with a source, a date and a confidence, each carrying its `HOME` line; the verbatim text of the provisions that matter; the judgments with citation, issue, holding and limit; the current affairs blocks with a window and a `REVIEW_BY`; the Madhya Pradesh blocks; the drill questions with their authority; the correction blocks that say what a page currently prints wrongly; and, for each diagram, a **specification in words**, which names the station, the carrier type, the labels that must appear, the numbers that must be inside the drawing, and the trap the drawing has to kill.

**The implementor produces, and nothing else.** The prose, in the chapter's own voice and to the station pattern above; the HTML; the SVG; the figure ids and the figure register entries; the plate placements; the chapter card; and the commit.

**The auditor never writes prose and never draws.** The implementor never invents a fact, a date, a number, a citation or a home.

### What a diagram specification must contain

Five things, or it is not a specification and the builder is entitled to send it back.

1. The station id it belongs to.
2. The carrier: Room, Flow, Matrix, Ladder, Ruler, Sheet, Chart, Map or Tile.
3. Every label that must appear, written out, and never more than 7 inside a room scene.
4. Every number that must be inside the drawing, with the source date if the number moves.
5. The wrong statement the drawing exists to kill.

### Images, SVG and plates

| Media | Where it is allowed | Rule |
|---|---|---|
| SVG diagram | every station that needs one | drawn from the specification, text as real SVG text so it can be searched and printed, no text baked into a raster |
| Room scene SVG | the stations that teach who sits where or which door opens | 7 labels maximum, with the door, clock and output tray grammar |
| By hand strip | beside every important room scene | monochrome, 5 boxes or 4 rungs, reproducible with a pen in about 45 seconds |
| Generated image | the three fixed plates P25 to P27 only | carries a reconstruction clause in its caption, never offered as evidence, never carrying a fact that is not also in the text |
| Photograph | identifying a building, a person already in the historical record, or a physical object such as a ballot unit | public domain or official source only, caption states the rule it helps the reader remember |
| Handwritten model page | chapter 28 only | a font on real text plus a hand drawn SVG, never a picture of writing |

A scene that needs more than one image becomes a sequence, not a collage. A named place is shown, not only named, but a drawing is never the authority for a rule: the rule lives in the text beside it.
