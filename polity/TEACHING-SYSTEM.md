# The Teaching System

**How these notes are written.** This file is the contract. If you are an AI or a human contributing a chapter, read this before writing a single line. It exists so that twenty-seven chapters written by ten different contributors read like one book.

Version 2.0 · supersedes the implicit conventions in `README.md`.

---

## 1. What we are building, and what we are not

We are building **a self-study replacement for a coaching lecture**, not a summary of a textbook.

A student should be able to open a chapter having read nothing, and finish it able to (a) answer a Prelims question on it, (b) write a Mains answer on it, and (c) explain it out loud to a friend. If a chapter cannot do those three things, it is not finished.

| We are | We are not |
|---|---|
| A book that explains **why** a provision exists | A list of provisions |
| Written in exam-ready English, with the **Constitution's own words** quoted | Paraphrase throughout |
| Visual: relationship, process, sequence | Bullet lists drawn inside rectangles |
| Honest about what is contested | Falsely certain |
| Complete on the syllabus | Complete on trivia |

### Three influences, three different jobs

| Source | What we take | What we do **not** take |
|---|---|---|
| **Bookstawa** (animated polity series) | Explanation method: start from the bare sentence, unpack each operative word, then show the doctrine turning on one case, then modern expansion. The "why does this exist" opening. | Its compression. Eight minutes is not a chapter. |
| **Vision IAS / Laxmikanth** | The **wording** an examiner expects: "the executive power of the Union", "procedure established by law", "reasonable classification", "colourable legislation". The fact-set and its order. | Their density without explanation, and their habit of listing without mechanism. |
| **The Constitution, statutes, judgments** | Verbatim text. Every operative phrase comes from here, not from a secondary source. | Nothing. This is the authority. |

The rule that follows from the third row: **if you cannot quote it, do not assert it.**

---

## 2. The page contract

Every chapter is built from the same eight blocks, in this order. The order is not decorative — it is the order in which understanding actually forms. Do not reorder it, and do not skip a block without writing `N/A — reason` in its place.

### Block 0 · The hook (≤ 90 words)
One paragraph of prose that opens a gap in the reader's mind. It poses the problem the chapter solves. Never "in this chapter we will learn". Never a summary of the syllabus.

> *Example (Emergency):* A constitution that can be suspended by the person it restrains is not obviously a constitution. Article 352 lets the President declare that the normal rules no longer apply — and until 1978, "normal rules" included the right to life.

### Block 1 · VERBATIM — the exact words
The provision, quoted from the Constitution or the statute, in a bordered quote block with the source cited as `Article 21 · Constitution of India`. Operative words are marked, not summarised. If the chapter covers five articles, quote the two that carry the doctrine in full and list the rest.

**Never** quote from memory. If the text cannot be verified, write `[verbatim not verified]` and paraphrase with the tag `[T]`.

### Block 2 · DECODE — the sentence, word by word
A three-to-five-row table. Left column: the operative phrase, exactly as quoted. Right column: what it does, what it excludes, and what question a court asks about it.

| Phrase | What it actually does |
|---|---|
| "no person" | Covers citizens **and** foreigners, and (after 2017) corporations in some respects — wider than Article 19, which is citizens-only. |
| "procedure established by law" | Four words that decide the whole chapter: the State may take life or liberty, but only through a procedure that a **valid law** prescribes. |

### Block 3 · MECHANISM — how it works
One diagram that shows the machine, plus ≤ 150 words of prose. This is where the reasoning lives. If a student cannot redraw the diagram from memory, the block has failed.

The prose must answer the **M-I-S-E** test (Section 4) at least once.

### Block 4 · DOCTRINE LADDER — what changed, and why
Cases, amendments or committee reports in chronological order. Each rung gets **one line of holding**, not a paragraph. The ladder must end with "today's position". Where two cases conflict, show the conflict — a superseded case is still examinable.

| Year | Case | Holding in one line |
|---|---|---|
| 1950 | *A. K. Gopalan* | Article 21 is a narrow guarantee of procedure only; Articles 19, 21 and 22 are watertight compartments. |
| 1978 | *Maneka Gandhi* | The procedure must be **fair, just and reasonable** — importing substantive due process; the compartments become a single scheme. |

### Block 5 · THE ARGUMENT — what is contested
A short prose section on the live debate: the criticism, the reply, and the residue. This is where Mains answers are actually won. Name the sides, do not adjudicate cheaply, and say what the Constitution leaves open.

### Block 6 · EXAM — the transaction with the examiner
Three sub-blocks, always:
- **Prelims** — the traps, each as a "wrong → right" pair, not a paragraph.
- **Mains — the Answer Canvas.** A practice question in the examiner's own phrasing, then a four-column skeleton: *Introduction · Body 1 · Body 2 · Conclusion*, with a phrase in each cell (not "write about X" — an actual opening clause). This format is taken from the Vision IAS Mains material and is the closest thing we have to a leaked marking scheme.
- **Two quotable sentences** — one framing, one closing. They must be original, not borrowed, and must survive being read aloud.

### Block 6b · LEXICON — the ten words that make it sound like an answer
A short table of the terms an examiner expects in this chapter, each with a one-clause gloss: *"colourable legislation — a law that pursues an object outside the legislature's competence under the guise of an entry it does have."*

Rules: ten to twenty terms, no term repeated from another chapter's lexicon unless its meaning differs there, and no term included that the chapter has not used in argument. The lexicon is where "UPSC wording" is actually installed; a student who can deploy these ten words in a sentence has the register.

### Block 7 · RECALL — the chapter as one picture
A mind map that compresses the chapter to a single visual. Then a self-test of ≤ 8 questions that test application, not recall of the headings. Answers are hidden behind `<details>`.

---

## 3. The wording ladder

The single biggest difference between these notes and a summary is that **every claim is worded at the highest rung available**.

| Rung | Source | Example | Tag |
|---|---|---|---|
| 1 | Constitution | "No person shall be deprived of his life or personal liberty except according to procedure established by law." | `[C]` |
| 2 | Statute | "A person shall be disqualified … if he is convicted of any offence and sentenced to imprisonment for not less than two years." | `[S]` |
| 3 | Judgment | "The procedure contemplated by Article 21 must be 'right and just and fair' and not arbitrary, fanciful or oppressive." — *Maneka Gandhi* | `[J]` |
| 4 | Committee / Commission | "The Governor should be appointed in consultation with the Chief Minister." — Sarkaria Commission | `[R]` |
| 5 | Textbook gloss | "Article 21 has been interpreted as the repository of unenumerated rights." | `[T]` |
| 6 | Current affairs | "The 2023 Act replaced the CJI with a Union minister on the selection committee." | `[N]` |

**Rules**
- A sentence with no rung is a sentence without a source. Delete it or tag it.
- Rungs 1–3 must be quoted with the exact words. Never "in *Maneka Gandhi*, the court said something similar to…".
- Do not mix rungs in one sentence without showing which is which.
- Mains answers may use rung 5 phrasing, but only after the student has seen rungs 1–3.

### The exam-English register

Write like a serious answer, not like a blog.

| Write | Not |
|---|---|
| "The State may deprive a person of liberty only under a valid law." | "The govt can't just throw you in jail." |
| "This provision has been read down to exclude arbitrary procedure." | "Courts fixed this." |
| "The classification must have a rational nexus with the object of the statute." | "The rule has to make sense." |

Second person is allowed for instruction ("you will see"), never for argument. No exclamation marks, no rhetorical questions in the body, no "let's understand".

---

## 4. The reasoning standard: M-I-S-E

The complaint that "the reasoning is not proper" is almost always one of four missing elements. Every substantive claim must carry at least two of them.

- **M — Mechanism.** *How* does it work? What moves, in what order, and what stops it?
  Bad: "Article 356 allows the Centre to dismiss a state government."
  Good: "Article 356 operates in three steps: the Governor reports or the Centre otherwise satisfies itself, the President issues a proclamation, and Parliament must approve it within two months — after which the state executive's powers are exercised by the President, exercisable through the Governor."

- **I — Instance.** *When did it happen?* A number, a year, a case, a state. An abstraction without an instance is a guess.
  Bad: "It has been used rarely."
  Good: "Used in 1959 against Kerala and in 1968 against Haryana — and after *Bommai* (1994), every invocation must survive a floor test."

  If you do not have the instance, write "no verified instance" rather than "rarely". **Never manufacture a use.**

- **S — Significance.** *So what?* Why does this matter for the design of the Constitution, or for a citizen, or for an answer?
  Bad: "This is an important provision."
  Good: "This is the provision that converts federalism from a description into a rule: without it, a state's legislative competence would be a matter of convention."

- **E — Edge case.** *Where does it break?* The exception, the proviso, the case that went the other way, the amendment that reversed it.
  Bad: "The Governor acts on the advice of ministers."
  Good: "…except where the Constitution requires him to act in his discretion — and Article 163(2) makes the Governor himself the judge of whether a matter falls in that category, which is why Sarkaria wanted 163(2) deleted."

### The three questions before publishing a paragraph
1. **Why so?** Does the paragraph explain a cause, or only report a state?
2. **How do we know?** Is there a rung attached?
3. **So what?** If this paragraph were deleted, would the reader lose an argument or only a fact?

If the answer to (3) is "only a fact", the fact belongs in a table, not in prose.

---

## 5. The diagram grammar

A diagram exists to show a **relationship**. If the relationship is "these four facts are all true", you owe the reader a table, not a picture.

### The twelve permitted forms

| Form | Use when the content is | Minimum requirement |
|---|---|---|
| **1 · Annotated text** | A single sentence carrying doctrine | The text, plus 2–4 leaders to callouts |
| **2 · Process flow** | A sequence with decisions | Boxes, arrows, one decision diamond |
| **3 · Comparison rail** | Two or three things that differ on the *same* criteria | Same rows on both sides, aligned |
| **4 · Timeline** | Events where order changes meaning | Dates above, consequence below |
| **5 · Authority chart** | Who appoints, who removes, who answers to whom | Named arrows: appoints / reports to / removable by |
| **6 · Decision tree** | A test a court or officer applies | Every leaf is an outcome |
| **7 · Case ladder** | Doctrine over time | Year, case, one-line holding, arrow of change |
| **8 · Map** | Territory, jurisdiction, spread | Labelled, not decorative |
| **9 · Axis / graph** | A quantity that moves | Both axes labelled, units stated |
| **10 · Mind map** | Chapter recall | One centre, 5–8 branches, no prose |
| **11 · Matrix** | Facts with two dimensions | Row and column headers carry meaning |
| **12 · Before / after** | What an amendment changed | Two states, one arrow, the cause named |

### Hard rules
- **No bullet list inside a rectangle.** If a box contains four bullets, it is a table with a border. Convert it or delete it.
- Every figure needs a `<figcaption>` beginning **Figure n.m**, followed by **the takeaway** — the one sentence a student should remember. Not a description of the figure: the *point* of it.
- Every `<svg>` needs `role="img"` and an `aria-label` that states the relationship, e.g. *"Flow showing that a valid Article 21 claim requires a law, a procedure, and a fairness test"*.
- Maximum **four** figures per chapter. A fifth is usually a table in disguise.
- SVG text: use `<tspan class="t-strong">` for emphasis, never `<b>`; no `&nbsp;`; no `<br>`; split long labels into separate `<text>` lines; inline `style="fill:var(--x)"` when a class would override.
- Colour carries meaning consistently across the whole course: amber = given/duty, indigo = institution, green = protection/concession, crimson = failure/trap, gold = thesis.

---

## 6. What to cut

The second complaint — "unnecessary things" — is a style failure with a known signature. Delete all of the following on sight.

| Cut | Why |
|---|---|
| Meta-commentary about sources ("the handout could not be fetched") | Belongs in the repo README, never in a chapter. |
| "Note that…", "It is important to note that…", "Interestingly…" | Filler. Say the thing. |
| Restating the heading in the first sentence of a section | Wastes the reader's first line. |
| Anecdotes with no doctrinal payload | A story must carry a rule or it is decoration. |
| Duplicated tables across chapters | Cross-link instead: "Art 32 vs 226 — see Ch. 17". |
| "Quick facts" boxes that repeat the table above them | Pick one home for every fact. |
| Adjective inflation: "very important", "crucial", "landmark" | Let the mechanism show the importance. |
| Numbered lists longer than seven | They are tables. |
| Hindi transliteration of English terms, unless it is a Hindi key-term block | Noise for an English reader. |

**The deduplication rule:** every fact has exactly **one home chapter**. Other chapters may mention it in one clause and link. The home is determined by where it is *explained*, not where it is first mentioned.

---

## 7. Navigation contract

Navigation is part of the teaching, not chrome. Every chapter must expose:

1. **Breadcrumb** — `Polity › Module 2 · The Constitutional Core › Citizenship`.
2. **Chapter contents at the top** — every `h2` and `h3`, two levels deep, as links.
3. **Sticky sidebar** — module-grouped course list (collapsible), with the current chapter expanded into its sections and the active section highlighted on scroll.
4. **Prev / next at the top and the bottom**, named ("Previous: The Preamble"), not just arrows.
5. **Reading progress** — a rail in the page, plus a section counter in the sidebar.
6. **Deep links work** — unique `id` on every heading; no duplicates anywhere in the document.
7. **Search** — one keystroke, searching titles and headings across the course.

A chapter that cannot be navigated is a chapter that will not be revised.

---

## 8. Chapter contract (the one-page checklist)

Hand this to whoever — or whatever — writes the chapter.

```
CHAPTER: <number> · <title>
Module: <M1–M6>
Sources used (with rungs): ...
Depth target: 2,500–4,000 words of prose (excluding tables and figures)

[ ] Hook ≤ 90 words, poses a problem, no syllabus talk
[ ] VERBATIM: at least one article quoted in full, source cited
[ ] DECODE table: every operative phrase from the quote
[ ] MECHANISM: one process/authority/test diagram + M-I-S-E prose
[ ] DOCTRINE LADDER: ≥ 3 rungs, each holding in one line, ends "today"
[ ] THE ARGUMENT: criticism, reply, residue — named, not softened
[ ] EXAM: ≥ 3 prelims traps as wrong→right pairs; Answer Canvas (question + 4-column skeleton); 2 original quotable sentences
[ ] LEXICON: 10–20 terms, each glossed in one clause, all used in the chapter's argument
[ ] RECALL: mind map + ≤ 8 application questions
[ ] 2–4 figures, each a permitted form, each with a takeaway caption
[ ] Every claim tagged [C]/[S]/[J]/[R]/[T]/[N] where it is not self-evident
[ ] No forbidden phrasing from §6
[ ] Every fact has one home; duplicates replaced by cross-links
[ ] All heading ids unique; all TOC links resolve
[ ] Passes tools/check_polity.py with zero problems
```

---

## 9. Worked example

**Topic:** Article 21, right to life.

❌ **Old style**
> Article 21 protects life and personal liberty. It applies to citizens and foreigners. In *Maneka Gandhi* the scope was expanded. It now includes the right to privacy, health and livelihood.

Three sentences, four facts, no mechanism, no quoted text, no reason for *Maneka*, and "expanded" doing the work of an argument.

✅ **New style**
> **Article 21.** "No person shall be deprived of his life or personal liberty except according to procedure established by law."
>
> Three words carry the chapter. **"No person"** — not "no citizen" — so the guarantee runs to foreigners and, in part, to companies; contrast Article 19, which is citizens-only. **"Deprived"** — the article does not grant life or liberty, it forbids their deprivation without a procedure; the right is a shield against the State, not a title deed. **"Procedure established by law"** — the State may take both, provided a valid law prescribes how.
>
> In 1950 the Supreme Court read those last four words as a bare requirement of *some* enacted procedure: in *A. K. Gopalan*, preventive detention was tested against Article 22 alone, and Article 21 asked only whether a law existed. That reading made the article circular — any statute, however harsh, satisfied it. In 1978 *Maneka Gandhi* broke the circle by adding a condition the text does not state: the procedure must be "right and just and fair". Since then, the enquiry has two limbs — **is there a law?** and **is the procedure under it fair?** — and the second limb is where almost every modern Article 21 case is won.

Same facts, but now the student has the sentence, the words that matter, the reason the doctrine moved, and the test to apply.

---

## 10. Contribution workflow

```bash
# 1. claim a chapter (edit the manifest in tools/build_polity.py)
# 2. write the partial
polity/src/<num>-<slug>.html      # hero + sections only; the shell is added at build

# 3. build and check
python3 tools/build_polity.py
python3 tools/check_polity.py      # must print "all clean"

# 4. render the figures and look at them
#    (resvg-py; see README)

# 5. commit
git add -A && git commit -m "polity: <num> <title> — v2 rewrite"
```

**Review questions before a chapter is accepted**
1. Could a student who has read only this chapter answer a Prelims question on it? Show the question.
2. Could they write 150 words of a Mains answer? Show the skeleton.
3. Is there a sentence in the chapter that would survive being deleted with no loss? Delete it.
4. Does any figure contain a bullet list? Rebuild it.
5. Is any claim untagged and unverifiable? Remove or verify it.

---

## 11. Non-negotiables

1. **Quote, don't paraphrase, when the wording is the law.**
2. **Never invent an instance** — a case, a year, a state, a number. "No verified instance" is always acceptable; a fabricated one never is.
3. **Say when it is contested.** The Constitution is argued about; pretending otherwise is the fastest way to write a bad answer.
4. **One fact, one home.**
5. **A diagram must show a relationship**, or it is a table.
6. **Depth over coverage** inside a chapter; coverage is the course's job, not the chapter's.

---

## 12. The three blocks added in v2.1

The eight blocks of §2 stand. Three are added, and the Lexicon gains a Hindi column. The full budgets are in `MASTER-PLAN.md` §4.

### Block 10 · CURRENT — two windows
Window A covers **2020–2024** and is written for what has *settled*. Window B covers **2024 to today** and is written for what is *live*. Each item is four lines — date · fact · why it matters here · source — and carries a flag from `CURRENT-AFFAIRS-REGISTER.md`.

An item is admitted only if it passes one of four tests: it changed the text, it settled a doctrine, it changed an institutional practice, or it supplies a number a Mains answer needs. Awards, personalities and party politics are excluded unless they illustrate a governance point.

Never write "recently" — write the date. Where an item has been superseded, keep it and mark it superseded: the examiner still asks about the old position.

### Block 11 · MADHYA PRADESH — a fixed eight-slot panel
The same eight slots in every chapter, so a reader always knows where to look: constitutional footprint · state institutions · MP and the courts · MP policy 2020–24 · MP policy 2024–today · MP data · MP in a Mains answer · MP vocabulary.

Two rules. **Every MP number is either `verified` with a source or marked `verify`** — never asserted from memory. And the panel must end with one sentence that shows how the MP material can be used in an answer; without that sentence the panel is trivia.

### Block 12 · SOURCES — the audit trail
The pages used, the rung table, and an "as of" date. This block is what makes the claim in `resource/README.md` checkable: a chapter that cannot list its pages has not used them.

### The Hindi column
Every lexicon row gains a हिन्दी gloss — recognition, not translation. Hindi never appears inside an SVG: the font stack in the renderer does not carry Devanagari, and a figure that renders boxes is worse than a figure in English.

## 13. Story figures — the animation contract

A figure may be animated only if the animation carries meaning. The mechanism is in `notes.css` §9 and `notes.js`; the authoring pattern is one attribute and one class per step:

```html
<figure class="fig story">
  <svg viewBox="…" role="img" data-story="1" aria-label="the relationship, as a sentence">
    <g class="s" style="--step:1"> … </g>
    <g class="s" style="--step:2"> … </g>
  </svg>
  <figcaption><span class="step-count">5 STEPS</span><b>Figure n.m</b> — the takeaway.</figcaption>
</figure>
```

Six rules:

1. **Six steps maximum.** Each is a complete thought.
2. **The static frame is the truth.** Print, reduced-motion and no-JS all show the finished diagram. Nothing is learned only from motion.
3. **One runner per figure at most** — a travelling dot on a flow. No decorative motion, no pulsing, no parallax.
4. **Every step must be legible in the still.** Render the figure with animations disabled and review the PNG; if the still is wrong, fix the still.
5. **A replay control is mandatory** (it is injected automatically) because the value of the animation is the second viewing.
6. **The caption still states the takeaway**, not "watch the animation".

**Tier 3 — the case story strip.** Three or four panels narrating claim → objection → holding → consequence. Used where the doctrine is a story rather than a structure: 08b (Article 21), 10 (the amendment ladder), 18 (the Emergency). One per chapter at most.

## 14. The gate

No chapter is written before its blueprint exists in `polity/blueprints/` and has been read. A blueprint that cannot state a figure's message in one sentence does not have a figure — it has a table. See `blueprints/08b-equality-and-freedom.md` for the form.

---

## Appendix · the class inventory

The pages are hand-written HTML over `assets/notes.css`. **No new classes without adding them to the stylesheet first** — an invented class silently renders as plain text, which is how v1 accumulated containers that looked like design and behaved like paragraphs.

| Group | Classes |
|---|---|
| Page shell | `.topbar` `.brand` `.toplinks` `.iconbtn` · `.shell` `.sidebar` `.main` · `.prevnext` `.footer` · `.readbar` |
| Hero | `.hero` `.eyebrow` `.dek` `.hero-meta` · `.badge` with `.amber` `.indigo` `.green` `.crimson` |
| Containers | `.c-story` (causal narrative) · `.c-concept` (definition) · `.c-legal` (verbatim + settled position) · `.c-exam` (exam lens) · `.c-trap` (a named wrong belief) · `.c-quote` (attributed quotation) |
| Structure | `.cards.c2/.c3/.c4` > `.card` · `.statgrid` > `.stat(.amber/.indigo/.green/.crimson)` · `.tbl-wrap` > `table.compact` · `.cols2` · `.timeline` > `li` · `.keyline` > `.chip` · `.mnemonic` |
| Figures | `figure.fig` > `svg` + `figcaption` · `.story` for a staged figure · `.replay` (injected) · `.step-count` |
| Quiz | `.quiz` > `details` > `summary` + `.ans` |
| SVG text | `.t-title` `.t-label` `.t-mute` `.t-year` `.t-strong` |
| SVG shape | `.box` `.box-tint` `.box-amber` `.box-indigo` `.box-green` `.box-crimson` `.box-gold` · `.ln` `.ln-strong` `.ln-dash` · `.arrow` |

Three rules that follow from the way CSS beats presentation attributes: put colour in `style="fill:var(--x)"` rather than in a `fill=` attribute when the element also carries a `.t-*` class; never use `&nbsp;` or `<br>` inside `<text>`; and remember that a class on a `<text>` overrides a presentation attribute, not the reverse.
