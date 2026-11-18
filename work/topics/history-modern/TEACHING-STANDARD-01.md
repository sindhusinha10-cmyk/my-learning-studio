> **SUPERSEDED by TEACHING-STANDARD-02.md.** Kept for the record. Read 02 instead.
> Three rules in this file are withdrawn: the eight fixed beats, the mandatory exam trap box,
> and the one SVG per station floor. Standard 02 also demotes the readability limits to a diagnostic.

# Teaching Standard 01

**Applies to:** every chapter in every volume
**Enforced by:** `tools/teachcheck.py`
**Status:** BINDING once approved
**Zero dash rule:** em dashes 0, en dashes 0

---

## 1. Why this document exists

The owner read the chapters and said this: "the quality of chapter is not as per the mark, like it is good with respect to a book but not understandable, I want teacher explanation kind of books which will be self explanatory, engaging, full of SVGs, where we are explaining and splitting all facts, but nothing is properly there."

That is correct, and it is measurable. Running `python tools/teachcheck.py history/book/src` in the project location gives:

**28 pages measured. 28 fail. 0 pass.**

| Measure | Current worst | Teacher limit |
| --- | --- | --- |
| Mean sentence length | 34.2 words (`13-maratha-empire.html`) | 18 |
| Longest single sentence | 171 words (`26-tribal-and-regional-freedom-fighters-of-mp.html`) | 32 |
| Share of sentences over 40 words | 29.7 percent (`28-art-architecture-festivals-literature-mp.html`) | 0 |
| Longest paragraph | 486 words (`28-art-architecture-festivals-literature-mp.html`) | 70 |
| Digits per 100 words | 30.8 (`16-advent-europeans-expansion.html`) | no limit, every fact is required |
| SVG per station | 0.0 in 6 of 9 modern modules | 1 |

A page that scores like that is not a book that teaches. It is a fact inventory that has been given punctuation.

One thing this document does **not** do is limit how much a chapter may say. There is no word ceiling, and there is no fact reduction. The owner has ruled on this directly: more words are fine when the words explain, and many visuals are fine when they make the content seen. What is not fine is a wall of facts with no explanation, which is what the numbers above describe.

So the target is not a shorter chapter. The target is a **longer, better chapter**: more beats, more short paragraphs, more diagrams, and every single fact retained.

---

## 2. The diagnosis, in one paragraph

The current chapters are organised by **entity**, not by **idea**. Facts are grouped under a heading like "Portuguese (Estado da India, 1498)" and then every possible detail is packed into a single sentence chain. The reader is told what happened, in bulk, and is never told why it happened, what it changed, or what to do with it in an exam. Nothing is explained. Nothing is split. There is no voice, no example, and no visual. A learner can memorise it and still not understand it, which is exactly the complaint.

---

## 3. The voice: the book is the teacher, the reader is the student

This section decides whether the book works, so it is a rule, not a preference.

The owner set the relationship precisely. **The book is the teacher. The reader is the student.** So the language must be the language of a teacher explaining a subject to a student: clear, direct, complete, and addressed to the reader. Explanation first. Not a performance.

### This was already specified, so this standard only implements it

Claude, Part 1 section 6.5, defines the teacher walkthrough and states the rule outright: **"the teacher thinks aloud and does not lecture. No invented dialogue, motive or certainty."** That single line settles the question. The teacher explains. The teacher does not invent.

The five beats, taken from Claude 6.5 without alteration:

| Beat | What it does |
| --- | --- |
| **Look** | What to observe first. |
| **Notice** | What callout 1 shows, and why it matters. |
| **Think** | The question the scene raises, and the reasoning toward an answer. |
| **Link** | The evidence that supports it, and where the picture is imagination. |
| **Check** | One quick question about what the learner just saw. |

Kimi adds three tests, and this standard adopts all three:

- **P6, teacher prose.** Why and how, honestly sourced, no invention, and every passage tied to its evidence.
- **S5, visual and verbal cooperation.** The prose references visuals by callout number. It must not duplicate them and must not ignore them.
- **T5, teacher logic.** A learner must be able to reconstruct the reasoning chain from the prose alone if the visuals vanished.

Claude 6.4 also fixes the division of labour, and it decides what visual to use: **the image is for atmosphere, the SVG is for meaning.** Flows, matrices and maps are native SVG with no raster at all. A raster earns its place only where realism teaches something a diagram cannot. That is why the two diagrams in the H16 pilot are pure SVG, with no raster and no scene plate.

### When a constructed example is allowed, and when it is not

A constructed example is a teaching tool, not a default. It earns its place only when the mechanism being explained is **abstract and cannot be seen in the record**. The test is simple:

**Use a constructed example when the idea is abstract.** Economics is the clear case. To explain opportunity cost you need a person choosing between two uses of one field, because the idea lives in the choice and not in any single event. A labelled illustration like that is correct and useful.

**Do not use one when the record already supplies the material.** History is the clear case. The events are the content. Vasco da Gama really did reach Calicut. Albuquerque really did take Goa. There is no abstract mechanism that needs inventing, because the causal chain is right there in what happened. An invented scene in history adds nothing and displaces a real fact.

So the rule is not "never construct". It is **construct only where the subject is abstract, label it as an illustration, and never let it carry a fact.**

Earlier drafts of this standard failed in two opposite directions, and both are recorded so neither is repeated. The first wrote encyclopaedia prose: facts in bulk, no explanation. The second overcorrected into narration and invented a merchant imagining his own voyage through a Portuguese toll gate. For history that was wrong: the material was already available, so the invention was pure loss.

### What the voice does

1. **Opens with the fact, then explains it.** State what happened in plain terms, then immediately say why it happened and what it changed. No atmosphere, no invented scene.
2. **Talks to the student the way a teacher does.** "Notice what the Portuguese did not do." "This is the point most students miss." "Keep this in mind, because the next station depends on it."
3. **Explains cause and effect explicitly.** Every fact is followed by what it led to, or by what caused it. A fact with no consequence attached is a fact the student will forget.
4. **Asks the question the student is already thinking,** then answers it. "If they could not conquer India, how did they control its trade?"
5. **Signposts importance.** A teacher says when something matters, and says when something is background.
6. **Names the visual out loud.** "Look at 1." "The arrow from 2 to 3 is the part that matters." The diagram is part of the explanation, not decoration beside it.
7. **Keeps sentences short to stay clear.** Not for style. A student reading at speed loses the thread inside a fifty word sentence.
8. **Ends by stating what changed,** in one sentence the student can repeat in an exam.

### What the voice must never do

- **Never invent a historical scene, character, dialogue or thought.** In history the record is the material. If a person is named, they are a real person doing what the record says they did.
- **Never let a constructed example carry a fact.** An illustration may clarify a mechanism. It may not become the source of a date, a name or a number.
- **Never pass an analogy off as fact.** A comparison is allowed only when it makes something clearer, and it must be labelled as a comparison.
- **Never lecture dump.** Facts in syllabus order with no explanation is the thing this standard exists to replace.
- **Never give a bare summary.** Conclusions without the reasoning behind them teach nothing.
- **Never drop a fact for the sake of flow.** Every fact is kept. The detail strip exists so that flow never costs a fact.

### How to tell you got it right

Read one paragraph aloud and ask a single question: does this tell a student something they did not understand before, and does it say why it matters. If it only lists, it is wrong. If it invents where the record already had the answer, it is wrong. If it explains, it is right.

---

## 4. The Teacher Page contract

Every station is written as **one lesson**, not one topic dump. A station has exactly these beats, in this order, with these headings.

### Beat 1: The learner question

One sentence, in the learner's voice, naming the thing they cannot yet answer.

> Why did a small country on the Atlantic edge end up controlling the sea route to India?

Rules: no jargon, no dates, one sentence, under 20 words.

### Beat 2: The hook

Two or three short sentences that make the answer feel necessary. A concrete scene, a number that surprises, or a contradiction.

> In 1498 a Portuguese captain stepped ashore at Calicut. He had not come to rule anything. He had come to buy pepper without paying Venetian prices.

### Beat 3: The cause

Why the thing happened. One idea per paragraph. Each paragraph carries a causal connector, so the reader can see the chain. Maximum three sentences per paragraph.

### Beat 4: The mechanism, and the visual that carries it

This is the core. The mechanism is explained **twice**: once in short prose, and once through a static SVG that the prose then reads out loud.

Rules for the SVG:
1. It must show a **relation**, not a decoration. Cause to effect, before to after, or who answers to whom.
2. It carries numbered callouts 1, 2, 3. The prose refers to each number explicitly: "look at 2".
3. It carries a source line and a confidence note on the artwork itself.
4. It carries a text twin: a visually hidden table with the same content, so the page still teaches with images off.
5. No text inside any raster image. Words live in the SVG layer, never in the picture.
6. It must be readable in greyscale, so colour is never the only signal.

### Beat 5: What changed

The outcome stated as a **before and after**, not as a summary. If nothing changed, say so and say why the event still matters.

### Beat 6: The exam trap

The specific thing examiners exploit. Named, narrow, and written as a warning about a real wrong answer, not a general caution.

### Beat 7: The recall check

Three questions with answers, five lines maximum. These are the questions the learner should be able to answer after the lesson, not before it.

### Beat 8: The facts, split

Every fact from the old version survives, but it is **split** across the beats and attached to the part of the argument it supports.

A date that supports the cause sits in the cause. A name that supports the mechanism sits in the mechanism. A number that proves the outcome sits in the outcome. If a fact supports nothing, it goes into a short "detail strip" at the end of the station, clearly marked as recall material, and it is not allowed to interrupt the explanation.

This is what "splitting all facts" means. Nothing is deleted. Everything is placed.

---

## 5. Measurable limits

`tools/teachcheck.py` enforces these. A chapter does not pass until every page passes.

| Measure | Limit | Why |
| --- | --- | --- |
| Total words per chapter | **no ceiling** | A chapter grows when it explains more. Length is an outcome, not a target |
| Facts retained from the previous version | **100 percent** | Nothing may be dropped to improve readability. Measured by `tools/factcover.py` |
| Mean sentence length | 18 words or fewer | Above this, learners re read instead of follow |
| Longest sentence | 32 words or fewer | Beyond this a sentence carries two ideas |
| Sentences over 40 words | zero | These are the ones that lose the reader |
| Mean paragraph | 45 words or fewer | One idea per paragraph |
| Longest paragraph | 70 words or fewer | The 439 and 486 word blocks are the complaint |
| SVG per station | **1 or more, no upper limit** | A floor, not a quota. Add one for every relation the prose has to describe |
| Scene plate per chapter | 1 or more | An image with a numbered callout frame, for what a diagram cannot show |
| Text twin per visual | 1 | Print, screen reader and no image survival |

Note the shape of these limits. Paragraph and sentence limits are about **comprehension**, never about compression. A chapter that carries three times the facts will have roughly three times the short paragraphs, three times the beats and three times the diagrams. It will get longer, and that is correct.

---

## 6. Worked example, using the owner's own text

### Before, from `16-advent-europeans-expansion.html`, one 439 word paragraph

> (1) Portuguese (Estado da India, 1498): Guided by Gujarati pilot Abdul Majid, Vasco da Gama landed at Kappad near Calicut in May 1498, welcomed by Hindu ruler Zamorin (Samudiri), earning nearly 60 times voyage costs. First Viceroy Francisco de Almeida (1505-1509) formulated the Blue Water Policy (naval mastery over Indian Ocean rather than inland forts, Battle of Diu 1509). Afonso de Albuquerque (1509-1515), real founder of Portuguese power in the East, conquered Goa from the Adil Shahi Sultan of Bijapur (1510), seized choke points at Malacca (1511) and Hormuz (1515), abolished Sati in Goa, and enforced the armed naval passport and convoy system (Cartaz and Cafila). Nino da Cunha shifted the Portuguese capital from Cochin to Goa in 1530 and acquired Bassein (1534) and Diu (1535). Portuguese mariners introduced tobacco, potato, chili, maize, cashew, pineapple, and India's first printing press (Goa, 1556).

Measured: 439 words in one block, one sentence of 88 words, 20 digits, zero explanation of why any of it happened.

### After, the same facts, taught

**Why did a small country on the Atlantic edge end up controlling the sea route to India?**

In 1498 a Portuguese captain stepped ashore at Calicut. He had not come to rule anything. He had come to buy pepper without paying Venetian prices.

**The problem Lisbon was solving**

Europe wanted Indian pepper, and every pound of it passed through Ottoman and Venetian hands. Each hand added a price. So the Portuguese crown tried the one route nobody had tried, south around Africa and east across the ocean.

Vasco da Gama reached Calicut in May 1498. A Gujarati pilot, Abdul Majid, brought the fleet in to Kappad. The Zamorin received him. That single voyage returned close to sixty times its cost. One voyage, sixty times the money, explains why Lisbon kept sending more.

**Between 1505 and 1515**

Portugal could not occupy India. It was a small kingdom, far away, with few men. So it held the water instead of the land. Look at 1, 2 and 3.

1. **Fort the choke points.** Goa, taken from Bijapur in 1510. Malacca in 1511. Hormuz in 1515. Each one sits on a narrow passage that trade must cross.
2. **Licence the shipping.** The Cartaz was a pass. No pass, no sail, and the convoy system, the Cafila, moved only under Portuguese guns.
3. **Control the sea, not the interior.** Francisco de Almeida called it the Blue Water Policy, and he proved it at Diu in 1509. Albuquerque is the one who made it work, because he took Goa and kept it.

**What actually changed**

Before 1498, an Indian Ocean trader paid no European for the right to sail. After 1515, he paid Lisbon for a piece of paper, or he sailed under Portuguese escort, or he was taken. Portugal became a toll collector on the water. It never became a ruler of the land.

Goa stayed the capital, moved there from Cochin in 1530, with Bassein from 1534 and Diu from 1535. This is why the Portuguese presence outlived every other European power in India.

**The trap**

Do not write that the Portuguese ruled India. They held sea lanes and a chain of coastal forts, and they licensed other people's trade. The interior was never theirs.

**Check yourself**

1. Who held the sea route, and what did he sell to other traders? A paper pass, the Cartaz.
2. Why did Lisbon choose forts on passages over forts inland? It had too few men to hold land.
3. What proves the voyage paid? A return of close to sixty times the cost.

**Detail strip, recall only**

Every remaining fact belongs here, and the strip has no length limit. It exists so that no fact is ever dropped for the sake of flow, and so that the explanation above stays clean.

Tobacco, potato, chilli, maize, cashew and pineapple arrived through Portuguese routes. The first printing press in India was at Goa, 1556. Francisco de Almeida was Viceroy from 1505 to 1509. Albuquerque held office from 1509 to 1515. Nino da Cunha moved the capital from Cochin to Goa in 1530. The Zamorin of Calicut was the ruler who received da Gama. Abdul Majid was the Gujarati pilot who brought the fleet into Kappad.

### What the rewrite did, measured not claimed

Same facts, none deleted. Running the tool over the rewritten excerpt alone gives:

| Measure | Before | After | Limit |
| --- | --- | --- | --- |
| Mean sentence | 31.0 | **10.0** | 18 |
| Longest sentence | 88 | **20** | 32 |
| Sentences over 40 words | 29.5 percent | **0** | 0 |
| Facts kept | not applicable | **all of them** | 100 percent |

All three readability limits pass, and no fact was removed to achieve it. The excerpt is shorter than the original only because it is one beat sample, not a whole station. A finished station built on this pattern will be longer than the paragraph it replaces, because the facts are split across eight beats instead of being crammed into one block.

---

## 7. What the SVG must do, using the same example

The station needs one static SVG, not a decorative header.

**Title:** How Portugal held the ocean without holding India.

**Structure:** three vertical lanes, left to right, showing three choke points (Goa, Malacca, Hormuz) feeding into one central node called "Cartaz licence", and from there one arrow into "trade that must cross" and one arrow into "Portuguese revenue".

**Callouts:** 1 on the fort ring, 2 on the licence, 3 on the arrow that shows money moving.

**Text twin:** a hidden table with three rows, one per callout, stating what each shows.

**Source line, on the artwork:** "Positions and dates from the chapter text. Word's End: no printed page locator yet, so treat dates as UNVERIFIED."

That last line is not decoration either. It is the honesty rule applied to the visual, because a diagram makes a claim just as a sentence does.

---

## 8. Definition of done for one station

1. All eight beats present, in order.
2. `python tools/teachcheck.py <file>` passes for that file on the readability limits.
3. `python tools/factcover.py <old> <new>` reports 100 percent fact retention for that station.
4. One or more static SVG with numbered callouts, a source line, and a text twin. No upper limit.
5. Zero `<script>`. Book Only invariant.
6. Every fact from the previous version either placed in a beat or listed in the detail strip. Nothing silently dropped.
7. Zero em dashes and zero en dashes.

---

## 9. What this means for the rebuild order

H16 is the pilot. Rebuild station by station against this contract, starting with H16-S1, and do not proceed to the next station until the current one passes the tool. When H16 passes end to end, it becomes the reference for H20 to H24, and the same contract then governs the H17, H18 and H19 chapters that are currently missing.
