# Polity Notes

Print-first, offline study notes for Indian Polity — **29 chapters in six modules**, built as static HTML with hand-authored SVG diagrams. No build step is needed to read them, no dependencies, no CDN: open `index.html` directly from disk or serve the folder.

## The course

| Module | Chapters | Files | Diagrams |
|---|---|---|---|
| **M1 · Foundations** | 1–4 | `01-historical-background`, `02-making-of-constitution`, `03-elite-document`, `04-mains-answer` | 19 |
| **M2 · The Constitutional Core** | 5–10 | `05-preamble`, `06-citizenship`, `07-union-and-territories`, `08a-architecture-of-rights`, `08b-equality-and-freedom`, `08c-exploitation-religion-minorities`, `09-dpsp`, `10-amendment-basic-structure` | 21 |
| **M3 · Government Machinery** | 11–15 | `11-system-of-government`, `12-union-executive`, `13-union-legislature`, `14-state-executive`, `15-state-legislature` | 10 |
| **M4 · Judiciary & Emergency** | 16–18 | `16-supreme-court`, `17-high-courts`, `18-emergency` | 5 |
| **M5 · Federalism & Local Government** | 19–22 | `19-centre-state-relations`, `20-inter-state-relations`, `21-local-government`, `22-uts-scheduled-tribal-areas` | 9 |
| **M6 · Bodies, Elections & Governance** | 23–27 | `23-constitutional-bodies`, `24-non-constitutional-bodies`, `25-regulatory-quasi-judicial`, `26-elections-rpa`, `27-administration-governance` | 14 |
| **Hub** | — | `index` | 1 |

**79 diagrams in total.** Part III is split across 08a, 08b and 08c — see `WORK-ORDER.md` §M2-A.

`index.html` is the hub: course map, module table, a 30-day study path, the numbers grid, and the complete chapter grid.

### The book

`book/` is a different object from the notes: one continuous, printable chapter per file, written to be read rather than revised. Chapter 1 is complete — 24 sections, 7 diagrams and 7 plates, from the Acts of 1773 to the transfer of power. Build it with `python3 tools/build_book.py`; read it at `book/index.html`. The rules are in [`book/README.md`](book/README.md): one idea, one figure, one place (no plates of diagrams), and every diagram carries a `WHAT THIS SHOWS` band inside its own SVG.

### Status

Dashboard: `python3 tools/audit.py` (block coverage, source coverage, scale). Timeline: [`CURRENT-AFFAIRS-REGISTER.md`](CURRENT-AFFAIRS-REGISTER.md). Blueprints: [`blueprints/`](blueprints/). Research prompts: [`prompts/`](prompts/README.md). Sources and page index: [`resource/`](resource/README.md). Writing contract: [`TEACHING-SYSTEM.md`](TEACHING-SYSTEM.md). Per-chapter gaps: [`WORK-ORDER.md`](WORK-ORDER.md).

Chapters are being rebuilt to the v2 standard described in `TEACHING-SYSTEM.md`, in place, one at a time. **Rebuilt so far: 08a** (4,700 words, 4 figures, Answer Canvas, Lexicon, rung tags). 08b and 08c currently carry the v1 text for Articles 14–30 and are next.

### Chapter architecture

Every chapter follows the same nine-part spine, so the reader always knows what they are looking at:

1. **Hero** — chapter number, title, a one-sentence thesis, and the badges (articles, diagram count, exam use).
2. **Basics** — the provisions, in article order, in prose first.
3. **Figures** — two to four inline SVGs: comparison rails, flowcharts, timelines, org charts, arbitration ladders.
4. **Pedagogical containers** — `c-concept`, `c-trap`, `c-legal`, `c-exam`, `c-story`, chosen by what the point needs.
5. **Tables** — article-by-article facts, two-column traps, or case ladders.
6. **Exam lens** — the compact table of what the examiner does with this material, ending in a one-sentence Mains thesis.
7. **Self-test** — `<details>` quizzes with a *Reveal all* button.
8. **Navigation** — prev/next in manifest order.

### Sources

**Start here:** [`REBUILD-PLAN.md`](REBUILD-PLAN.md) — what is wrong, measured, and how each chapter is rebuilt. Then [`MASTER-PLAN.md`](MASTER-PLAN.md) — the production line, the twelve-block chapter, the current-affairs windows, the Madhya Pradesh panel, and the schedule.

Source hierarchy, page index and extraction tooling: **[`resource/README.md`](resource/README.md)** and [`resource/laxmikanth-index.md`](resource/laxmikanth-index.md). The reference shelf (Laxmikanth 8th ed., Vision IAS, J.N. Pandey, PMF IAS and others) lives in `resource/`; pull any page with `python3 tools/pull_source.py laxmikanth --pages 113-125`.

- Chapters 1–2 follow the StudyIQ “Crux — Historical Background” handout closely.
- Chapters 5–27 follow the StudyIQ GS-II polity handout series, chapter by chapter; figures, tables and the exam layer are built for these notes rather than copied.
- Facts added outside the handouts (comparative borrowings, post-2020 legislation such as the 2023 CEC and tribunal laws, the 2024 electoral-bond judgment) are flagged in the text.
- The lecture deck `9june-polity-evening.pdf` was unreachable (server error) and is **not** reflected in these notes.

## How it's built

- `src/*.html` — **content partials only** (hero + sections). This is what you edit.
- `tools/build_polity.py` — wraps each partial in the shared shell: topbar, sidebar generated from the page's own `<h2>`/`<h3>` ids, prev/next, the hub grid on the index, and the footer. Writes `polity/<same filename>.html`. The chapter manifest (`MODULES`, `CHAPTERS`) lives at the top of this script.
- `tools/check_polity.py` — HTML/SVG well-formedness, unbalanced tags, invalid SVG, and text that overflows or collides inside a diagram.
- `assets/notes.css` — the design system: type scale, six pedagogical containers, act cards, tables, timelines, and a full `@media print` stylesheet on A4 with 16mm × 14mm margins.
- `assets/notes.js` — vanilla: theme toggle (persisted), reading progress, scrollspy, mobile drawer, quiz reveal-all, heading permalinks, hub filter.

### Rebuilding

```bash
python3 tools/build_polity.py          # regenerate polity/*.html from polity/src/*.html
python3 tools/check_polity.py          # verify every built page and diagram
python3 tools/build_polity.py --check  # dry run: report what would change
```

### Diagram conventions

| Class | Meaning |
|---|---|
| `.box-amber` | Something being *given*, or a statutory-duty box |
| `.box-indigo` | Institution or structure |
| `.box-green` | Concession, achievement, or “the reply” in an argument |
| `.box-crimson` | Failure, trap, or “the charge” in an argument |
| `.box-gold` | A pivot or thesis |
| `.box-tint` | Aside, context |
| `.t-year` | Mono, bold, saffron/indigo/green by era |
| `.ln-dash` | A relation that is asserted but not structurally real |

Inside SVG: use `<tspan class="t-strong">` for bold runs, never `<b>`; use inline `style="fill:…"` rather than presentation attributes when a class would override it; no `&nbsp;` or `<br>`; break long labels into separate `<text>` lines.

## Printing to PDF

1. Open a chapter, click **Print**, choose A4 portrait, margins *Default*, and enable **Background graphics**.
2. Or from the command line with a headless Chrome:
   ```bash
   chrome --headless --disable-gpu --no-pdf-header-footer \
     --print-to-pdf=01-historical-background.pdf polity/01-historical-background.html
   ```
3. Diagrams are `page-break-inside: avoid`, so figures will not split across pages. If a figure lands awkwardly, print at 95% scale.

## Adding a chapter

1. Add the tuple to `CHAPTERS` in `tools/build_polity.py` (num, slug, title, module, dek, tags, minutes).
2. Write `polity/src/<num>-<slug>.html` containing only the hero and sections; the shell is added at build time.
3. Give every `<h2>`/`<h3>` you want in the sidebar a stable `id`.
4. Add a `<figure class="fig">` with an inline `<svg viewBox="0 0 W H">` — always a `viewBox`, no fixed `width`/`height`.
5. Rebuild and run the checker; then spot-render the new figures before committing.

## Accessibility & performance

- Every `<svg>` carries `role="img"` and an `aria-label` describing the diagram.
- Colour is never the only signal — every coloured box also has a text label.
- Total page weight: roughly 30–60 KB per chapter, zero JavaScript libraries.
