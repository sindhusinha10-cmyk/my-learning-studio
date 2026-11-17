# The handwritten image brief for Omni: what may be generated, what may not, and the exact strings

**Planner, 2 November 2026. Issued as a publisher authorised generation brief.**
**Reads** `polity/current-affairs/CA-FACSIMILE-PLAN.md` section 1 (the page), `polity/blueprints/BLUEPRINT-CH27-28-TAIL.md` B4 and B5 (twelve models, the diagram rule), `polity/blueprints/IMAGE-AND-SVG-POLICY-01.md` (who may generate), and `polity/blueprints/RULINGS-HANDWRITTEN-RESOURCE-CURRENT-01.md` ruling 1.

---

## 1. The ruling that had to be taken first, and it is taken

`IMAGE-AND-SVG-POLICY-01.md` line 74 says that generating a scene image is a decision for **the publisher and not for the implementor or the auditor**. That is the only thing that was blocking a larger handwritten image programme. **The publisher has asked for more of them, so the block is lifted for the purpose named in this file and for nothing else.**

Two house rules are **not** lifted, because they are not style rules, they are truth rules:

1. **The answer text stays text.** `CA-FACSIMILE-PLAN.md` section 1: "the answer: selectable text, not an image, always." A generated page carrying a 200 word legal answer will contain a wrong Article number inside about four words. A wrong Article number in a picture of handwriting is a false statement about the law, printed in a form nobody can grep. **So no image may carry an answer body.**
2. **A fact enters the book only with a source opened for it**, and never from an image caption.

## 2. What can therefore be generated, counted

| What | Count now | Why it is safe |
|---|---:|---|
| **The hand drawn diagram inside a facsimile page** | **8**, one for each of the eight current affairs answers whose questions and fact rows are already written in the plan | every label is short, supplied verbatim, and countable; a diagram carries relations, not prose |
| **The paper stock the facsimile is set on** | 4 variants | it carries no text at all, so it can carry no falsehood |
| **Hindi labelled versions of the two State diagrams** | 2 | the label set is the same, transliterated, and checked for conjuncts |
| **The other 12 diagrams** | 0 now | the twelve ruled models have no question text yet, and no diagram may be generated before the question and its fact rows exist. That is `P17`, and it is blocked for a reason |
| **A full facsimile page as one image** | **0, refused** | it would put an answer body into a picture, which breaks rule 1 in section 1 |

**So the honest answer to "can we generate more": yes, 14 images today and 26 more the day the twelve models are written, and never the answer text.**

## 3. Why the brief supplies every string and forbids invention

An image model is good at paper, ink, arrows and layout, and unreliable at exact strings. Every failure it can produce is a failure of a **word**, not of a shape. So the brief supplies every label character for character, forbids any other text, and asks for a **transcription in the return**, which is diffed against the supplied list by hand before an image is accepted. One wrong character, one invented word, one missing arrow tail, and the image is regenerated.

## 4. The sheet the image must look like

Taken from the plan, so the image sits on the same paper as the CSS page it lives inside:

```
paper      cream  #fbf8f1
rules      pale blue grey  #d9e2ea, 26 px apart
margin     one vertical red line  #e0a0a0, 64 px from the left edge
ink        blue black  #1c2b4a, gel pen, natural hand, 0.6 mm
hand       upright, legible, adult school hand.  Not calligraphy.  Not cursive flourish.
photograph flat, straight on, even light, a faint shadow at the right edge, no hands, no pen,
           no desk, no phone, no coffee, no background objects
```

## 5. The eight diagram briefs, with the exact strings

Each one is a separate image. Every string below is the whole of the text the image may contain.

| # | Subject | Labels, exactly | Relations |
|---:|---|---|---|
| 1 | sub classification within the Scheduled Castes, 2024 | `Scheduled Castes` / `more backward` / `creamy layer` / `Article 341` | two tiers stacked, one arrow upward, `Article 341` boxed to the side with a dashed link |
| 2 | the Governor and assent | `Bill passed` / `Governor withholds` / `Bill returned` / `President` | a horizontal run of three boxes and one arrow back, a dashed arrow from `President` to `Bill passed` |
| 3 | electoral bonds | `donor` / `bond` / `bank` / `party` / `name not disclosed` | `donor` to `bank` to `party`, one crossed out arrow from `bank` to `name not disclosed` |
| 4 | the 106th Amendment | `one third seats` / `census` / `delimitation` / `rotation` | four boxes in a row, arrows left to right, the last box with a dashed loop back to the first |
| 5 | the Finance Commission | `Union taxes` / `Finance Commission` / `States` / `local bodies` | one trunk arrow splitting into two, the split marked with a small bracket |
| 6 | the data protection Act | `consent` / `Data Board` / `penalty` / `appeal` | a chain of four, `penalty` below the line, `appeal` as a dashed branch |
| 7 | a State welfare scheme and the Directive Principles | `scheme order` / `Article 39` / `Directive Principles` / `welfare` | one arrow from `scheme order` up to `Article 39`, a bracket joining `Directive Principles` and `welfare` |
| 8 | an inter State river agreement | `Madhya Pradesh` / `Uttar Pradesh` / `Ken` / `Betwa` / `Article 262` | two boxes for the States, one line joining them, the rivers drawn as two hand drawn wavy lines, `Article 262` boxed below |

**Hindi:** items 7 and 8 also in Devanagari, the same five and four labels transliterated, and no other text. Every conjunct is read on the first Hindi image before the second is generated.

## 6. Acceptance, and it is three checks

1. **A transcription in the return**, one line a label, and it matches the supplied list character for character.
2. **No text outside the supplied list**, including no signature, no watermark, no date, no page number.
3. **A human reads the image at its printed size**, 739 px wide at most, and can name every label without zooming.

An image that fails any one is regenerated, and the count of rejects is reported. **A garbled label is not a style issue; it is a fact the book would print wrongly.**

## 7. Where they land

Inside display 28, in the twelve models and the eight current affairs answers, as **the one hand drawn diagram per facsimile page**, placed where the argument turns. The plan already rules that a model page's diagram is not a figure for the ledger, so these do not move `figcheck` or the allowance ledger, and the report says how many a page carries.

## 8. What is refused, in one list

- an answer body inside an image
- a generated face of a named person
- a seal, a monogram, an emblem, a flag, a silhouette, a blob
- a signature, a watermark, a stamp, a date, a page number
- a photograph, a logo, a coaching brand, a QR code, a scribble that reads as text
- more arrows than the brief names
- a label shortened, translated or invented to make the drawing fit
- an image carrying a fact that no register row holds

## 9. One sentence

**Fourteen images are safe today because every one of them is a drawing with supplied labels and no prose, the answer text stays text, and the only thing an image model can get wrong here is a word, which is why every image comes back with its transcript and is diffed before it is used.**
