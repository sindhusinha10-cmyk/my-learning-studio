# Polity Notes v2 — the plan

**Status:** proposed, waiting on four decisions (§8). Nothing rewritten yet.
**Superseded in part by `MASTER-PLAN.md`** (production line, schedule, CA/MP blocks).
**Reads with:** `TEACHING-SYSTEM.md` (the writing contract), `WORK-ORDER.md` (what each of the 27 chapters is missing), `resource/laxmikanth-index.md` (page numbers), and `proto/art21.html` (a working sample of the target style).

---

## 1. What you asked for

| Your words | What it actually requires |
|---|---|
| "proper UPSC kind of wording … the exact wording required for UPSC for that topic" | A **verbatim layer** in every chapter: the article quoted, the operative words decoded, the judgment quoted. Today the notes paraphrase almost everything. |
| "explanation in animated way like Bookstawa … mindmap, infomap, diagrams, timeline, courtroom, graphs" | A **diagram grammar** with named forms, and a ban on pretending a bulleted box is a diagram. Today 37 of 77 figures contain no arrow, node or axis. |
| "the reasoning in current notes is not proper" | A **reasoning standard** (M-I-S-E) enforced paragraph by paragraph, and depth. Today most chapters are 700–1,100 words; a chapter cannot reason in that space. |
| "it has some unnecessary things" | A **cut list**, and a de-duplication rule: one fact, one home. |
| "proper navigation is not there like elite document" | A rebuilt navigation system — and yes, `03-elite-document` has a genuine bug (§3.5). |
| "other subject … lets plan their material as well" | The whole thing becomes an **engine**, not a one-off: same spec, new manifest (§7). |
| "note down the way of teaching … so that other ai can also start contributing" | `TEACHING-SYSTEM.md` — written, in the repo, §-numbered, with a chapter checklist another model can follow without asking questions. |

---

## 2. Audit — what is actually wrong

Measured from the current build (`28 pages, 77 diagrams`).

### 2.1 Depth collapses after Module 1

| Chapters | Words each | Verdict |
|---|---|---|
| 01–05 | 5,736 · 2,692 · 2,212 · 1,894 · 1,930 | Reasonable to strong |
| 06–27 | 694 – 1,823 (mean **914**) | Too thin to reason in |

Two examples of the collapse:

- **Ch. 13, Union Legislature**: 684 words for Articles 79–122 — the entire Parliament.
- **Ch. 16, Supreme Court**: 906 words for Articles 124–147, five jurisdictions and seventy years of doctrine.
- **Ch. 08, Fundamental Rights**: 1,823 words for Articles 12–35. Laxmikanth spends roughly ten times that.

A 900-word chapter can *list*. It cannot explain a mechanism, walk a case ladder, and stage an argument. That is precisely why the reasoning reads flat.

### 2.2 The figures are mostly tables with rounded corners

- 37 of 77 figures contain **no arrow, node or axis** — they are panels of bullet text inside a rectangle.
- Only 2 figures in the whole course use a decision shape; 0 use axes or a labelled map; 0 use a mind map.
- The result: a student cannot redraw a chapter from memory, which is the only test a diagram has to pass.

### 2.3 No verbatim layer

Across 35,644 words, the Constitution is quoted in full in a handful of places (Article 368, Article 37, Article 21's text appears once). Everything else is paraphrase. That is why the notes cannot produce "UPSC wording": the wording is not in them.

### 2.4 Reasoning is assertion-first

Representative, from Ch. 19 (Centre–State):

> "Article 249 is the one to remember. … It has been used rarely, but it is the answer to every prelims question of the form…"

Missing: *why* the Constituent Assembly gave this power to the Rajya Sabha (it compensates a chamber with no money power and no confidence motion); *what* the one-year clock does; *whether* it has ever been used (no verified instance — so the note's "used rarely" was an unfalsifiable claim). Three of the four M-I-S-E elements are absent, in a single paragraph that reads confidently.

### 2.5 Duplication and noise

- **Art 32 vs 226** explained in both Ch. 08 and Ch. 17.
- **Basic structure** appears in nine files; the doctrine is actually explained twice.
- **Meta-commentary about sources** — "the handout could not be fetched", "not in the handout", "add-on" — appears 6 times in Ch. 01 and 7 times on the index. That belongs in the README, not in a student's chapter.
- Repeated generic boxes ("Exam lens") that restate the table immediately above them.

### 2.6 Navigation

- Sidebar lists **only `h2`s** — the six "charges" inside Ch. 03 are invisible to it.
- The course list is **27 flat links**, no module grouping, no collapse, no current-section indicator.
- **`03-elite-document.html` has a duplicate `id="charge1"`** — the `h2` "The charge sheet" and the `h3` "Charge 1" collide, so the anchor jumps to the wrong place. This is the specific bug you noticed.
- No breadcrumb, no in-page contents at the top, no prev/next at the top, no search, no section counter.

---

## 3. The target: what a v2 chapter is

Full contract in `TEACHING-SYSTEM.md`. The short version — eight blocks, in this order:

```
0  HOOK          ≤ 90 words, poses the problem
1  VERBATIM      the article, quoted, source cited
2  DECODE        phrase → what it does, one row per operative word
3  MECHANISM     one process/authority/test diagram + M-I-S-E prose
4  DOCTRINE      case ladder, one-line holdings, ends "today's position"
5  ARGUMENT      criticism, reply, residue — named
6  EXAM          traps as wrong→right pairs; Mains skeleton + 2 quotable sentences
7  RECALL        mind map + ≤ 8 application questions
```

**Depth target: 2,500–4,000 words of prose per chapter** (excluding tables and figures). Across 27 chapters that is roughly 85,000–100,000 words — a real book, which is what "all facts, properly arranged" actually costs.

### 3.1 Navigation rebuild (concrete)

| Element | Today | v2 |
|---|---|---|
| Sidebar | 27 flat links | Module groups, collapsible; current chapter expanded to `h2`/`h3` depth |
| Current section | none | highlighted on scroll, with a section counter |
| Breadcrumb | none | `Polity › Module 2 · The Constitutional Core › Citizenship` |
| In-page contents | none | at the top of every chapter, two levels |
| Prev/next | bottom only | top **and** bottom, named ("Previous: The Preamble") |
| Search | none | `/` opens a static index of all titles + headings |
| Deep links | one duplicate id | build fails on duplicate ids |
| Reading position | progress bar | progress bar + "resume where you left off" |

### 3.2 Build-system changes

1. `build_polity.py` — generate breadcrumb, in-page contents, nested sidebar, prev/next at top, and a `search-index.json`.
2. `check_polity.py` — new gates:
   - duplicate `id` anywhere in a page → fail
   - every `href="#…"` resolves → fail if not
   - word floor per chapter (configurable; default 2,500) → warn
   - figure-form lint: a figure with ≥ 4 `<text>` lines and no arrow/node → warn "this is a table"
   - banned-phrase lint from `TEACHING-SYSTEM.md` §6 → warn
3. `notes.css` — new classes for the six blocks: `.verbatim`, `.decode`, `.ladder`, `.mise`, `.banned`. The existing `c-quote`, `c-legal`, `c-trap` stay for the argument layer.

---

## 4. The prototype

`polity/proto/art21.html` — **Article 21**, built to the v2 contract, so you can judge the target before we spend the budget on 27 chapters. It contains:

- the article quoted verbatim, with three annotated callouts;
- a decode table for "no person" / "deprived" / "procedure established by law";
- a two-limb test diagram (is there a law? is the procedure fair?) — the Maneka shift;
- a case ladder from *Gopalan* (1950) to *Puttaswamy* (2017);
- prelims traps as wrong→right pairs, a Mains skeleton with two quotable sentences;
- a mind map of the rights read into Article 21.

Open it and compare with the current `08-fundamental-rights.html`. If the prototype is right, we proceed; if the register is wrong, we change the spec, not the 27 chapters.

---

## 5. Work plan

Ordered by **exam weight × reasoning debt**. Each phase ends with a green build and a rendered check of every new figure.

### Phase 0 — foundations (1 session)
- [ ] Apply the four decisions in §8
- [ ] Build-system changes (§3.2)
- [ ] Fix `03-elite-document` duplicate id; add nested sidebar + breadcrumb + in-page contents to all 28 pages
- [ ] Ship the prototype for sign-off

### Phase 1 — the constitutional core (heaviest, highest yield)
| Chapter | Now | Target |
|---|---|---|
| 08 Fundamental Rights | 1,823 w / 3 figs | 8,000 w / 10 figs — split into 08a (Arts 12–18), 08b (19–22), 08c (23–32) |
| 10 Amendment & Basic Structure | 898 w / 3 figs | 3,500 w / 6 figs |
| 09 DPSP & Duties | 1,140 w / 3 figs | 3,000 w / 5 figs |
| 05 Preamble | 1,930 w / 4 figs | 2,500 w / 4 figs (light rewrite) |
| 06 Citizenship · 07 Territory | 822 / 776 w | 2,500 w each |

### Phase 2 — machinery and judiciary
11 (868) · 12 (1,124) · 13 (684) · 14 (943) · 15 (743) · 16 (906) · 17 (727) · 18 (775) → **2,500–3,500 w each**, with a "how a bill actually moves" flow, a "who appoints whom" authority chart, and a courtroom ladder per judicial chapter.

### Phase 3 — federalism and local government
19 (798) · 20 (844) · 21 (1,071) · 22 (985) → 2,500 w each, plus the two maps the course currently lacks (state reorganisation 1953–2019; Fifth/Sixth Schedule areas).

### Phase 4 — bodies, elections, governance
23 (889) · 24 (953) · 25 (850) · 26 (793) · 27 (694) → 2,500 w each, built around one classification matrix reused across all five chapters.

### Phase 5 — Module 1 rework
01–04 are the strongest chapters but predate the spec: strip the source meta-commentary, add the verbatim layer, convert the nine "act cards" into a single annotated timeline, keep the 249-word model answer and the Hindi version.

**Definition of done for every chapter:** passes the checklist in `TEACHING-SYSTEM.md` §8, `check_polity.py` clean, every figure rendered and eyeballed, committed on `arena/fee670f7-mp`.

---

## 6. What I could and could not read

| Source | Result |
|---|---|
| Crash course video (`3I_4r9AVQjs`, 1:40:30, 1.2M views) | **Read.** 27 topics, two-voice conversational script, explains *need* before *content* ("why did India need a written constitution?"), then numbers, then structure. Its topic order matches our 27-chapter manifest — good validation of the map. |
| Bookstawa playlist (68 videos) + one full video (*Article 21*, 8:08) | **Read.** The teaching move we should copy: bare sentence → unpack the four operative words → the case that broke the earlier reading (*Gopalan* → *Maneka*) → modern expansion → exam hook. |
| Vision IAS *Polity MAINS 365* (Drive, `18oBJBuQkBkYZZa0_fWJUxw8fvyFxchx7`) | **Read — partially.** 102 pages, but the PDF parser stops at 30, so pages ~6–33 are captured: sections 1.1–1.9 and 3.4–4.1. Stored in `resources/mains365-2025/`. This is the direct answer to "proper UPSC wording": it supplies the Answer Canvas, the Key Words block and the arguments-for/against table. |
| Vision IAS polity PDF (`cdn.visionias.in/…/5ca16-polity.pdf`) | **Blocked — HTTP 500 on five attempts.** Nothing taken. |
| Google Doc | **Read — it is a link directory**, not content: Telegram channels and Drive links (Laxmikanth 8th ed., Vision IAS foundation lectures, toppers' copies). Two useful conclusions: **Laxmikanth 8th edition** is the base text to follow for wording, and **toppers' answer copies** are the right model for the Mains register. The Telegram/Drive links themselves are not reachable from this environment. |

### The shelf arrived — what it changes

The `polity/resource/` folder now holds fourteen reference works the earlier plan assumed we would never have. The consequence is large and it is structural, not cosmetic:

| Now in hand | Consequence for the plan |
|---|---|
| **Laxmikanth, 8th ed., 1,186 pp, with a working text layer** | The "UPSC wording" problem is solved by *transcription rather than invention*. Each chapter is rebuilt on his sentences for the provision layer, then extended. [`resource/laxmikanth-index.md`](resource/laxmikanth-index.md) maps all 27 of our chapters to his chapter and page numbers; `tools/pull_source.py` pulls any range. |
| **PMF IAS Prelims 2026 Magnum** (2024–25) | The freshest fact layer — schemes, Acts, indices — so a chapter no longer has to be frozen at 2021. |
| **J.N. Pandey, 550 pp** | Doctrine and case detail deeper than Laxmikanth; use where a chapter must explain *why* a doctrine exists, not just that it does. |
| **Manuj Jindal (AIR 53) notes** | The topper's register — how an answer opens and closes. Feeds the Answer Canvas. |
| **Vision IAS 2021 Polity & Governance** | The governance half of GS-II, which Laxmikanth barely covers (Ch 27). |
| D.D. Basu (image-only), Vision 2021 Parts 1–4 (encrypted) | Unusable by machine. Not a blocker; noted in `resource/README.md`. |

Two consequences for phasing. First, **P1 no longer needs to start from a blank page** — Chapter 08 can be drafted against Laxmikanth ch. 8 (pages 113–159) and then extended, which is perhaps three times faster and materially more accurate than rewriting from our own earlier prose. Second, **the figure layer remains entirely ours**: not one of these fourteen books contains a diagram worth keeping, so the visual work is unchanged in cost and is now the only part of the plan that is pure authoring.

### Still missing, and how to get it

The last third of `MAINS 365` — sections 5 to 12 — contains **Previous Year Questions 2013–2024, syllabus-wise**. That is the highest-value single artefact in everything you have shared, because it tells us the *exact* phrasing of every question asked on each chapter. It cannot be fetched by URL (page cap). **To get it: download the PDF in a browser and drop it into `polity/resources/mains365-2025/`.** The same applies to the `cdn.visionias.in` polity PDF — a local file removes the 500 error entirely.

**Source policy proposed:** Constitution + statutes + judgments are the authority for rungs 1–3; Laxmikanth 8th ed. and Vision IAS for structure and rung-5 phrasing; the videos for teaching order, never for facts.

---

## 6b. What MAINS 365 changes in the spec

Read of sections 1.1–1.9 and 3.4–4.1 produced five concrete amendments, now folded into `TEACHING-SYSTEM.md`:

1. **Answer Canvas** replaces the loose "intro / body / conclusion" instruction in Block 6. Four columns, with an actual opening clause in each cell. Source pattern: *Introduction — "Recent context: caste census notification, October 2026…" · Body 1 — need · Body 2 — challenges · Conclusion — data-driven social reform.*
2. **A Key Words block (Block 6b)** is now mandatory: 10–20 terms, each glossed in one clause, every term used in the chapter's argument. This is where "UPSC register" is installed mechanically rather than hoped for.
3. **Arguments-for / against as a two-column table** becomes the default form for Block 5. The current notes argue in prose and lose the shape; the table forces both sides to be stated at equal weight.
4. **"At a glance" tables** are adopted as the standard Prelims layer: provisions across the top, judgments underneath. That is a better container than our free-form `compact` table and will be the default for provision-heavy chapters.
5. **A named-authority closing line** is now required in every chapter's conclusion ("In the words of Dr Ambedkar…"). One such line, correctly attributed, is worth more than three adjectives.

What we deliberately do **not** take: its news-cycle organisation (our spine is the provision), and its near-total absence of diagrams — that gap is precisely our contribution.

## 7. Other subjects

The engine — spec, build script, diagram grammar, checker — is subject-agnostic. Proposed tree:

```
gs/
  polity/        ← this, finished first
  modern-history/
  economy/
  geography/
  environment/
  science-tech/
  international-relations/
  society/
  ethics/
```

Each subject gets the same four files: `src/` partials, a manifest in the build script, a `TEACHING-SYSTEM.md` (shared, with a subject-specific §5 diagram addendum), and a `SOURCES.md`.

**Sequencing recommendation:** finish Polity v2 before opening a second subject. Half-finished subjects are worse than one finished one — and Polity is the subject where the wording standard is easiest to prove, because the Constitution supplies the verbatim layer for free. Modern History is the natural second (Bookstawa has a parallel series, and the reason-chain style suits it); Economy third (it needs the graph forms the diagram grammar already defines).

---

## 8. Decisions — answered

| Decision | Answer | Consequence |
|---|---|---|
| Language | **English body, Hindi gloss in the Lexicon** | Every chapter's Lexicon table gains a हिन्दी column. No Hindi inside SVG (font coverage), no bilingual duplication of prose. |
| Depth | **2,500–4,000 prose words** | ~90,000 words across the course. 08a came in at 4,700 including tables and lexicon — prose is ~3,400. That is the shape to expect. |
| Fundamental Rights | **Three chapters** | `08a` Architecture (Arts 12, 13, 32, 33–35) · `08b` Equality & Freedom (14–22) · `08c` Exploitation, Religion, Minorities (23–30). Course is now **29 chapters**. |
| Landing | **Rewrite in place, chapter by chapter** | Each chapter is committed on its own so the site is always readable and each can be reviewed as it lands. |

**Landed so far:** `08a` — 4,700 words, 4 figures, all four QA'd in isolation; 08b and 08c carry the ported v1 text and are next in the queue.

## 8b. Original decision sheet (kept for the record)

1. **Language.** The videos are Hindi; your earlier answer needed a Hindi version. Do the notes stay **English with a Hindi key-terms block**, become **bilingual paragraph by paragraph**, or **English only** with Hindi for the model answer?
2. **Depth.** Confirm the **2,500–4,000 words per chapter** target — it is roughly a 4× expansion and about 90,000 words across the course. Or keep it leaner (1,500–2,000) and accept that reasoning stays compressed.
3. **Split Fundamental Rights.** Ch. 08 is 1,823 words for Articles 12–35. Split into **three chapters** (12–18 / 19–22 / 23–32) — making the course 29 chapters — or keep one very long chapter?
4. **Order.** Do we rewrite **in place** chapter by chapter (course always readable, some chapters old-style for a while), or **freeze the current build as v1** and write v2 into a fresh tree, switching over at the end?

The prototype is already built and render-verified: `proto/art21.html` — hero, verbatim article, a two-gate Article 14 test, the seven-rung Article 21 ladder, and an eight-family mind map. Open it beside the current `08-fundamental-rights.html` and the difference in register should be obvious in about ten seconds.

If you would rather not decide all four, say **"defaults"** and I will take: English with a Hindi key-terms block · 2,500–4,000 words · three-way FR split · rewrite in place, chapter by chapter, committing after each.
