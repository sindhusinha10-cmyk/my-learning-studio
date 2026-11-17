# Interactive SVG spec 01: the picture, the pins, and the five answers

**Written 30 October 2026 for the publisher's question:** can a scene image sit inside an SVG with the detail drawn on it, the why, the how, the who, the result and the facts, and can the same be done to every plate.

**Yes, and the working prototype is in the repository, not on paper:** `polity/audit/prototypes/scene-nandakumar.html` and `scene-nandakumar-annotated.svg`, both built from one data table by `build_scene_annot.py`. It is the 1775 courtroom, eight pins, six dates and a key.

**The one rule that decides everything below.** **The static plate is the artefact. The interaction is a second way to read the same content, never the only way to reach it.** A reader with no script, a printer, a screen reader and a phone must each get the whole plate.

---

## 1. What the prototype contains, measured

| | Value |
|---|---|
| Image | `01-p13-nandakumar.webp`, **1,200 by 669**, 194,322 bytes, already shipped on the page |
| Plate SVG | **12,877 bytes**, height 1,325, **66 text nodes** |
| Interactive page | **24,565 bytes**, **one script block, no library**, 8 pins |
| Pins | **8**, each carrying whom, what happened, why, result, the fact, and a source line |
| Smallest type | **14 source px**, which is 11 rendered px at a 980 display |
| Facts added that are not on the page | **none.** Two pins say "not named in the record", one says "to verify" |
| Script | one delegated click listener and one keyboard listener, about 30 lines |

**The cost of the whole annotation is 12.9 KB on a 194 KB image already on the page.** It is cheaper than any new drawing in the book.

## 2. The five layers of an annotated plate

Draw them in this order, and a plate may stop at layer 3 if it does not need layer 4.

| Layer | What it is | Must it survive with no script |
|---|---|---|
| **1. The image** | the scene, inside the SVG as `<image>`, with `preserveAspectRatio` set so a phone crop does not remove the people the pins point at | yes |
| **2. The pins** | numbered discs over the things that matter, **17 px radius at 1,240 wide**, white ring, drop shadow, number inside | yes |
| **3. The leader labels** | for the **three to five pins that carry the argument**, a dashed leader line and a dark label, so the plate reads without clicking | yes, and this is why the plate is never a puzzle |
| **4. The chain** | what the event produced, as dated cells under the image, so the result is on the plate and not only in a panel | yes |
| **5. The key** | one line per pin, the same words as the panel | yes |

**The panel is layer 6 and it is the only optional one.** It holds the long text, and the key holds the same text shortened. **The panel may repeat the key. It may never be the only place a fact appears.**

## 3. The five slots, on every pin

Identical to `PLATE-CONTEXT-STANDARD-01.md`, which now governs every plate in the book.

| Slot | On a scene pin | Example from the prototype |
|---|---|---|
| **WHO** | the person, named, with the office and the date that makes the name mean something | "Elijah Impey, first Chief Justice of the Supreme Court at Fort William, appointed 1774 under the Regulating Act of 1773." |
| **WHAT HAPPENED** | one sentence with a verb in it | "He presides. The Court he sits in was created by royal charter, and the Council that governed Bengal was created by statute." |
| **WHY** | the reason, which is the thing an examiner asks for | "One province now had two supremacies, with nothing saying which prevailed." |
| **RESULT** | what changed, with the year | "The Court hanged him in 1775." |
| **THE FACT** | the line a candidate can reproduce, and the source | "The Governor-General's friends called the hanging murder by law, and the quarrel became a statute in 1781." |

**And two honesty slots, which a scene needs and a data plate does not:**
- **"Not named in the record"** where the image shows someone the book cannot name. **Two pins say this.** A generated crowd is full of faces and none of them has an identity.
- **"Atmosphere"** where an object is in the picture for the room and not for the argument. The punkah says so in those words.
- **"to verify"** where the fact is real and the source is not yet opened. The counsel's name is marked this way.

## 4. The interaction set: three patterns, and no fourth

**Ruling: the book uses exactly these three, and each has a no-script twin.**

### 4.1 The pin panel (the prototype)
Click or keyboard-activate a pin; a panel fills with the five slots. **Twin:** the key under the plate, always visible.

### 4.2 The two-view toggle, table and plate
One button switches between **the table the plate was drawn from** and **the plate**, in place, from the same data. This is the most useful interaction in an exam book, because a candidate may read the table and revise from the drawing. **Twin:** both views are in the DOM and the toggle only changes which is shown, so a no-script reader gets both, one after the other.

### 4.3 The expandable station row
A question or a model answer opens where it stands, using `<details>` and `<summary>`, which need no script at all. **Twin:** it is the same element. **This is the pattern for the exam chapters, and it is the cheapest thing in this document.**

**No fourth pattern is authorised** without a ruling: no carousels, no sliders that hide content, no scroll driven reveals, no hover only anything, no tooltips carrying a fact.

## 5. The rules that keep it a book and not a site

1. **Nothing important on hover.** A touch screen has no hover and a printer has no pointer.
2. **Every pin reachable by keyboard**, in reading order, with a visible focus ring, and `aria-label` carrying the pin's name.
3. **The panel is `aria-live="polite"`**, so a screen reader announces the change once, and not twice.
4. **The plate prints whole.** Test it on paper: pins, leaders, chain and key all visible, and the panel absent and unnecessary.
5. **Motion budget: none.** A state change may recolour and may not move. No transition longer than 120 ms.
6. **No script in the plate itself.** The SVG carries no `<script>`; the page's single script lives in `notes.js`, is delegated, and is under 5 KB.
7. **The image loads with `loading="lazy"`,** declared width and height, and a caption that says it is a reconstruction.
8. **No external anything.** No font CDN, no icon library, no analytics, no embed.
9. **The plate is one figure element with one caption.** The panel and the key sit inside the same `<figure>`, so a reader never meets a plate and its explanation as two unrelated blocks.
10. **The table never leaves.** Where a plate replaces a table, the table stays in the page behind the toggle, and both are in the DOM.

## 6. What the tooling has to do

**`tools/check_annot.py`, written in R3, proven on a deliberately broken plate:**

1. **Every pin has all six fields**, none empty, none shorter than ten characters. A pin with only a name fails.
2. **Pin ids are unique**, and the key covers every pin id and no others.
3. **Every source line is either a chapter reference or contains `to verify`.** A pin with no source fails, and that is the gate that stops a scene becoming a place where facts go when they cannot be sourced.
4. **No `font-size` below the floor for the canvas**, computed as `11 x canvas_width / 980`. At 1,240 wide that is **14**, and the prototype meets it.
5. **The SVG contains no `<script>`**, and the page's script count did not rise.
6. **Every `<image>` has a resolvable href** from its own page, the same rule as `check_fonts.py`, and a `role` or `alt` on the figure.
7. **A no-script run**: the checker strips every `<script>` and asserts that each pin's `aria-label` and each key row are still present in the markup, so the plate loses nothing.

**`check_plate_context.py`** from the previous standard covers the data plates. This one covers the scenes.

## 7. How a scene gets annotated, in seven steps

1. **Open the caption.** The scene's own caption sentence is the seed: here it names Impey, Nandakumar, 1775 and the Amending Act of 1781.
2. **List the pins** by looking at the image: every person who acts, every object that carries meaning, and the door the argument leaves by. **Six to eight. Never more than ten**, because a plate of fifteen pins is a plate of none.
3. **Fill the five slots from the chapter's own text.** Not from memory, not from a general account.
4. **Mark the three silences**: not named in the record, atmosphere, to verify.
5. **Draw the chain** for what the event produced, from the chapter's own dates.
6. **Build both outputs** from one table, with `IMG_SRC` passed as an argument so the book and the prototype resolve the same image.
7. **Read the static plate on its own, on a phone.** If it does not teach without the panel, the pins are wrong and not the panel.

## 8. Where it binds

| Where | What happens |
|---|---|
| **All 41 scenes** at `polity/book/src` | each gains an annotation layer, **cheapest first**: the ones whose caption already names people and dates |
| **`R8-backfill.md`** | the round that carries names into plates also carries pins onto scenes, and it now has two instruments |
| **Chapter 02 plates 2 to 6** | a scene is not a data plate; the six tests apply unchanged and the annotation is additional |
| **R3** | `check_annot.py`, and the no-script assertion |
| **`PLATE-CONTEXT-STANDARD-01.md`** | unchanged, and this file extends it rather than replacing it |
| **The whole book measurement** | the scorecard gains **scenes annotated, scenes not**, which is a small column with a large effect on reading |
| **The mains facsimile, R4** | the hand drawn diagram stays hand drawn. **A printed scene may not go inside a handwritten page**, because a facsimile page is what a candidate could have written |

## 9. What this does not license

- **It does not license an interactive chapter.** The book stays a book; three patterns is the whole list.
- **It does not license a fact that lives only in a panel.** Layer 5 holds the same content.
- **It does not license a new image.** The annotation uses the pictures already in `polity/assets/img`, 76 files, 18,035,027 bytes.
- **It does not license guessing an identity.** Unnamed is a valid, printed answer.
- **It does not license removing the table.** The toggle needs both views.
