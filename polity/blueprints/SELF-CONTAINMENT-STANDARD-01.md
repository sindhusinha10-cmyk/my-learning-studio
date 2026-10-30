# Self-containment standard 01: the reader never leaves the page

**Written 30 October 2026 on the publisher's instruction, in his words:** *I am putting detail in the image, but context and explanation should be there as text as well in the book, otherwise it will be tough to understand. I do not want to perform a Google search for anything. All details have to be there in our book.*

**That instruction is a rule of the book, not a preference.** It settles the argument between "cut prose, carry facts in plates" and "explain everything": **the plate carries the facts, the text carries the explanation, and neither may be omitted.** A plate without an explanation is a diagram a reader cannot read; an explanation without the plate is prose a reader cannot picture.

---

## 1. The test, and it is one sentence

**A reader who has this page and nothing else, no internet, no other book, can understand the station and answer a question on it.**

Everything below is that sentence broken into checks. **Where the standard and a habit of writing disagree, the standard wins.**

## 2. The ten rules

### 2.1 Every fact on a plate is also readable as text

**The plate is the attractor, the text is the record.** Each plate carries, inside the same `<figure>`:

1. **a caption** in one sentence that says what the plate shows;
2. **a key** listing every entry with its fact, in words, generated from the same data as the drawing;
3. **a data twin** (`data-*` attributes or a text block) for whatever the drawing encodes as position, height or colour.

**A fact that exists only as a shape, a shade or a position is not in the book.** The six pressures page and the annotated courtroom both obey this already, and that is why they can be printed.

### 2.2 Nothing needs a lookup to be understood

**Sources exist to prove, not to explain.** A citation may follow an explanation and may never replace one.

| Fails | Passes |
|---|---|
| "See the Second Report, para 4." | "The Second Report (the report that recommended a statutory commission, 2007) put it in one line: ..." |
| "As held in the case." | "In Kesavananda Bharati (the 1973 case in which a 13 judge bench held that Parliament cannot destroy the Constitution's basic structure) the Court ..." |
| "Article 356." | "Article 356, which lets the President take over a State's government when its constitutional machinery has failed, ..." |

### 2.3 Every abbreviation is expanded at first use, on the same page

**Measured, and it is worse than expected: the book uses 120 distinct abbreviations across its 32 pages and expands 12 of them near first use.** That is **10 per cent**, and the other 90 are the ones a reader has to search.

**Rule.** The first time an abbreviation appears on a page it is followed by its expansion in brackets: **UPSC (Union Public Service Commission)**. If the abbreviation appears in a heading, it is expanded in the first line under it.

### 2.4 Every person is introduced before acting

**Already a standing instruction for scenes; now it applies to prose.** A name may not be the subject of a sentence before the page has said who the person was.

- **Fails:** "Impey refused to register the regulations."
- **Passes:** "Elijah Impey, the first Chief Justice of the Supreme Court at Calcutta, refused to register the regulations."

**One introduction per page is enough.** A name already introduced at station 2 need not be reintroduced at station 7, and a name introduced on another page must be reintroduced here, because a page is read on its own.

### 2.5 Every place is placed

A named place carries where it is: **"Supa, in Poona district"**, **"Bhognadih, in the Santhal Parganas"**. A reader should never have to look up whether a place is a town, a district or a province.

### 2.6 Every term of art is glossed at first use, in brackets, in plain words

**One plain noun phrase, and never a second term of art inside the bracket.**

- "a quasi-judicial body (a body that hears two sides and decides, but is not a court)"
- "a writ of quo warranto (an order asking by what authority someone holds an office)"

### 2.7 Nothing is assumed from a previous chapter without being restated in one line

A cross-reference may add depth and may never carry the meaning. **"Chapter 4 sets out the Preamble in full"** is a link; **"the Preamble, the paragraph that states the source of the Constitution's authority"** is the restatement that must come first.

### 2.8 A picture is explained in words

The scenes are generated reconstructions. **Each carries a caption that says what is happening, who is in it, and, where the record is silent, who is not named.** The annotation layer is the full version; the caption is the minimum.

### 2.9 Interaction never removes text

**A pin panel may repeat the key. It may never be the only place a fact lives**, and the no-script run in `check_annot.py` proves it.

### 2.10 The text may grow, and repetition may not

**This is where the standard meets "cut prose".**

| Cut | Never cut |
|---|---|
| A paragraph that restates a table the reader has just read | A sentence that explains why a thing exists |
| A list repeated in prose and in a plate | A gloss on a term of art |
| A sentence that says a subject is "important", "landmark", "multifaceted" | The actor in a sentence about an action |
| A second mention of a fact already stated in the same station | The one line that says what an abbreviation or a case stands for |

**Reading time is allowed to rise. Understanding is not allowed to depend on the internet.**

## 3. What this changes in the plate standards

**`PLATE-CONTEXT-STANDARD-01.md` already asks for WHAT, WHO, PRODUCED, NUMBER and WHY. This standard adds the sixth requirement, and it is a printing requirement rather than an editorial one: the plate's facts appear as text inside the same figure.**

So the six slots become: **WHAT, WHO, PRODUCED, NUMBER, WHY HERE, and its words in the key.**

**The six pressures page passes both standards** (181 text nodes, 7,837 characters, 39 of 39 names, and a key under it). **The annotated courtroom passes both** (eight pins, a key with one line per pin, and a panel that repeats).

## 4. The checker, and it is R3's item 9

**`tools/check_selfcontained.py`, proven on a deliberately broken page:**

1. **Abbreviations.** Every token of three to six capitals in the page text is checked for an expansion in brackets within 140 characters of its first occurrence on that page. **A page with an unexpanded abbreviation fails**, and the report prints the token and the line.
2. **Bare references.** A sentence containing `Article N`, `section N` or `para N` must contain a verb of action or a gloss in brackets. A bare reference in a list of references is permitted; a bare reference as the whole of a sentence is not.
3. **Plate key.** Every `<figure>` containing an `<svg>` must carry a `<figcaption>` of at least fifteen words **and** either a text key inside the figure or a `data-*` twin, and `check_annot.py` covers the annotated scenes.
4. **Cross-reference without restatement.** A link to another chapter must sit in a paragraph that also states the thing in words.
5. **Summary line.** The page reports, per chapter: abbreviations used, abbreviations expanded, plates with keys, plates without.

**The measurement this standard starts from, so progress is visible:**

| Measure | Today, at `bfe37cd` |
|---|---:|
| Distinct abbreviations across 32 pages | **120** |
| Expanded near first use | **12** |
| Share expanded | **10 per cent** |

**The target is 100 per cent, and it is reachable in one pass per page**, because the fix is a bracket.

## 5. Where it binds

| Where | What happens |
|---|---|
| **Every station, all 28 chapters** | the ten rules; the abbreviation pass is the cheapest first sweep in the book |
| **`R3-checkers.md`** | item 9, `check_selfcontained.py`, proven on a broken page |
| **`R8-backfill.md`** | the abbreviation pass runs with the pattern backfill, one page at a time |
| **`PLATE-CONTEXT-STANDARD-01.md`** | section 3 above, the sixth slot |
| **`INTERACTIVE-SVG-SPEC-01.md`** | already compliant, section 2.9 restates it |
| **Chapters 27 and 28** | every item's solution names its Act and section in words, and every model page glosses its terms |
| **The whole book measurement** | the scorecard gains a column: abbreviations expanded against abbreviations used |

## 6. What it does not license

- **It does not license padding.** A gloss is a bracket, not a paragraph.
- **It does not license repeating the plate's every number in prose.** The key is the text twin; the prose explains and the key records.
- **It does not overrule the 45 word sentence cap, the class word bands or the 11 rendered px floor.**
- **It does not license teaching jargon inside a gloss.** One plain phrase.
- **It does not make the book longer at the same information.** A gloss usually replaces a vague clause rather than adding one.
