# Prompt Pack — generating notes in this house style

> **This file is the style pack** — diagram grammar, prose voice, the master drafting prompt. It is *not* the research system.
> For **finding, verifying and dating the material**, use [`prompts/`](prompts/README.md): one brief per chapter, a fixed return contract, and `tools/ingest_research.py` to validate what comes back.

This file is the reusable half of the project. The HTML chapters are one *output*; this is the *recipe* that produced them, so the next topic (Fundamental Rights, Parliament, Federalism, …) can be generated into the same design system instead of starting from a blank page.

It is written to be pasted into the StudyForge pipeline (as an `AI_07A`-style task prompt) or straight into any capable model.

---

## 1. Diagram recipe library

Pick the diagram from the **shape of the content**, not from taste. This is the single biggest determinant of whether notes feel designed or decorated.

| If the content is… | Draw this | Example in this module |
|---|---|---|
| Events across time | **Swimlane timeline** — alternating above/below a spine, colour by era | Fig 1.1, 1.5, 2.6 |
| A demand → concession chain | **Flowchart with a return path** | Fig 2.1 (demands loop back and forward) |
| A power structure | **Org chart / hierarchy** | Fig 1.3, 1.4, 2.4 |
| Two institutions doing one job badly | **Split responsibility diagram + failure box** | Fig 1.2 (dual government), Fig 1.7 (dyarchy) |
| A mechanism with incentives | **Inputs → mechanism → behavioural consequence** | Fig 1.6 (separate electorates) |
| Overlapping jurisdictions | **Nested / three-column lists** | Fig 1.8 (three lists) |
| A quantitative change over time | **Schematic line, axis-labelled “not to scale”** | Fig 1.9 (centralisation seesaw) |
| An argument with two sides | **Balance scale, or converging triangles** | Fig 3.1, Fig 3.2 |
| Numbers with rhetorical force | **Stat grid** (HTML, not SVG) | §2.0 |
| A process with steps and a budget | **Block diagram with annotations** | Fig 4.1, Fig 4.2 |
| A set of related items with one centre | **Hub and spokes** | Fig 2.3 (Objectives Resolution) |

**Hard rules for every diagram**

1. `viewBox` only — never fixed `width`/`height`.
2 `role="img"` + a descriptive `aria-label`.
3. ≥ 11px text at a 980-wide viewBox; ≤ 3 lines of body text in a box.
4. Never put `<br>` inside `<text>` — use separate `<text>` elements (it breaks SVG parsing).
5. Colour is never the only signal: every coloured box also carries a word.
6. Every figure gets a caption that says **what to notice**, not what it is: “Note what is missing: any line between the Court and the Council.”
7. Any claim in a diagram must also appear in the prose, so the diagram is skippable.

---

## 2. The master prompt

Use `{{ }}` placeholders. This is long by design: length here is what keeps the output from drifting into generic coaching notes.

```text
You are producing one chapter of exam-grade Indian Polity notes as a single
self-contained HTML file, using an existing design system.

## Inputs
TOPIC: {{TOPIC}}
CHAPTER NUMBER: {{N}}
SOURCE MATERIAL (verbatim, may be partial): {{SOURCE_TEXT}}
EXAM: {{EXAM}}            (e.g. UPSC CSE Prelims + Mains GS-II)
DEPTH: {{DEPTH}}          (survey | standard | exhaustive)
CROSS-LINKS: {{PREV_FILE}}, {{NEXT_FILE}}, {{INDEX_FILE}}
FACTS I MUST NOT CONTRADICT: {{LOCKED_FACTS}}

## Non-negotiable structure
Produce HTML with this exact skeleton — copy it from {{TEMPLATE_FILE}}:
  <head> links assets/notes.css
  <header class="topbar"> … </header>
  <div class="shell"> <aside class="sidebar"> … </aside> <main> … </main> </div>
  <script src="assets/notes.js"></script>
Do not invent new CSS classes. Use only:
  .hero .eyebrow .dek .hero-meta .badge(.amber/.indigo/.green/.crimson/.year)
  .c-story .c-concept .c-legal .c-exam .c-trap .c-quote
  .act(.company/.crown/.freedom) > header(.yr,.t) .body
  .tbl-wrap table(.compact) .cols2
  figure.fig > svg + figcaption
  .timeline > li(.crown/.freedom) .when .what .why
  .cards.c2/.c3/.c4 > .card  .statgrid > .stat(.amber/.indigo/.green/.crimson)
  .keyline > .chip  .mnemonic  .quiz details > summary + .ans
  .prevnext  .footer  h2 > .num
  SVG classes: .box .box-tint .box-amber .box-indigo .box-green .box-crimson
               .box-gold .ln .ln-strong .ln-dash .arrow
               .t-title .t-label .t-mute .t-year .t-strong

## Chapter architecture (in order)
1. Hero: eyebrow = "Chapter {{N}} · {{TOPIC_SHORT}}", h1 = a claim not a label,
   dek = one sentence of stakes, 3–4 badges.
2. "The story in 60 seconds" — one `.c-story` that makes the topic causal.
   Never open with a definition.
3. Body sections, each with a numbered <h2 id="…">. For every act / institution /
   doctrine use an `.act` or `.c-legal` card with these four fixed heads:
   WHY IT HAPPENED · WHAT IT DID · WHY IT MATTERS · WHERE IT FAILED / TRAP.
4. A synthesis section: a timeline or comparison matrix that only works if the
   reader has read the body.
5. "Exam lens": what is actually asked, firsts, mnemonics, 4–5 named traps.
6. "Self-test": 6–8 <details> questions, answer first word in <b>.
7. `.prevnext` + `.footer`.

## Content rules
- Every paragraph must do work: cause, consequence, contrast, or exam use.
- Numbers beat adjectives. If you state a fact, give the figure and the year.
- Attribute contested claims: "the handout argues…", "Austin argues…".
- Mark anything beyond the source with a visible flag: "(add-on)".
- Ban: "It is important to note", "In conclusion", "various", "several",
  "played a pivotal role", "thus we can see".
- Each `.c-trap` must name a specific wrong belief, not a generic caution.
- Each `.c-exam` must contain a reusable sentence the student can write.

## Diagram rules
- {{N_DIAGRAMS}} diagrams minimum, chosen from this library:
  {{DIAGRAM_TYPES}} (see PROMPT-PACK §1).
- Inline SVG only. viewBox="0 0 980 H". Text ≥ 11px. ≤ 3 lines per box.
- No <br> inside <text>. Separate <text> per line.
- role="img" and aria-label on every <svg>.
- figcaption begins "<b>Figure {{N}}.k</b> — " and states what to notice.
- After writing, verify no text overflows its viewBox and no two labels share a
  baseline within a box. Reflow rather than shrink the font.

## Output contract
- Return ONE html file, no markdown fences, no commentary.
- It must open correctly from file:// with only assets/notes.css and
  assets/notes.js present.
- Run this checklist silently before answering, and fix failures:
  [ ] tag balance  [ ] every <h2 id> present in the sidebar  [ ] prevnext links
  [ ] no invented CSS classes  [ ] no fixed svg width/height  [ ] every figure
  has a caption  [ ] word count of hero dek < 40  [ ] zero banned phrases
```

---

## 3. Worked example — this module

The prompt above, instantiated for chapter 1, looks like this:

```text
TOPIC: Historical Background of the Indian Constitution, 1773–1947
CHAPTER NUMBER: 1
SOURCE MATERIAL: [StudyIQ Crux handout, 12 chunks, attached verbatim]
EXAM: UPSC CSE — Prelims GS-I (Polity) + Mains GS-II
DEPTH: exhaustive (15 acts, each with provisions/significance/failure)
N_DIAGRAMS: 9
DIAGRAM_TYPES: swimlane timeline ×2, failure-of-dual-system, org chart,
               mechanism-with-incentives, three-list nested, schematic line
LOCKED_FACTS: 1773 Regulating Act · Warren Hastings · 1781 Act of Settlement ·
  1784 double government · 1833 Bentinck / Macaulay / IPC 1860 ·
  1853 separation of legislative & executive · 1858 Canning, first Viceroy ·
  1861 three nominated Indians · 1892 budget debate only · 1909 16→60,
  Sinha, Minto "Father of the Communal Electorate" · 1919 dyarchy, Curtis,
  direct elections · 1935 three lists, 1937 Federal Court, 6 of 11 provinces
  bicameral, ~10% franchise · 1947 Mountbatten Plan, Radcliffe
```

That produced `01-historical-background.html`. The diagrams were chosen by asking, for each fact cluster, *what shape is this?* — a sequence, a structure, a failure, an incentive — never by asking *what would look good here?*.

---

## 4. Brief for the next topic

Copy this, fill six lines, and the rest is mechanical.

```text
Topic:
Source (file or verbatim text):
Chapter number:
Where it sits in the syllabus (Prelims / Mains paper / both):
Three facts I must not get wrong:
Mains-style question I want the chapter to answer:
```

Suggested order for this repository:

| # | Topic | Natural diagrams |
|---|---|---|
| 2 | Salient features of the Constitution | comparison matrix, “borrowed from” map |
| 3 | Preamble | annotated text, values tree |
| 4 | Fundamental Rights | part/Article map, writ flowchart, rights-limits seesaw |
| 5 | DPSP & Fundamental Duties | FR vs DPSP comparison, case timeline |
| 6 | Union Executive | org chart, appointment flowcharts |
| 7 | Parliament | law-making flowchart, budget cycle |
| 8 | Judiciary | court hierarchy, writ map, judicial review flow |
| 9 | Federalism | three lists, centre-state conflict timeline |
| 10 | Amendments & basic structure | amendment procedure flowchart, Kesavananda timeline |

---

## 5. Quality bar

A chapter is done when a reader who knows nothing can answer, from the diagrams alone:

1. **What caused this?** (the story container)
2. **What does it look like structurally?** (the org/flow diagram)
3. **What changed, and when?** (the timeline)
4. **What did it fail to do?** (the trap container)
5. **How is this examined?** (the exam lens + self-test)

If any of those five is missing, the chapter is not finished — no matter how many facts it contains.
