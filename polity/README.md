# Polity Notes

Print-first, offline study notes for Indian Polity, built as static HTML with hand-authored SVG diagrams. No build step, no dependencies, no CDN — open `index.html` directly from disk or serve the folder.

## Module 1 — The Constitution before the Constitution

| File | Chapter | Diagrams |
|---|---|---|
| `index.html` | Overview, syllabus map, 7-day study path, numbers | 1 |
| `01-historical-background.html` | 1773–1947: fifteen acts, company rule → crown rule | 9 |
| `02-making-of-constitution.html` | Constituent Assembly: demand, composition, committees, drafting | 6 |
| `03-elite-document.html` | The “elite document” debate: six charges, six counters | 2 |
| `04-mains-answer.html` | Mains lab: architecture, 249-word model answer, Hindi version | 2 |

Sources: StudyIQ “Crux — Historical Background” handout (chapters 1–2 track it closely), plus standard Polity references for exam framing and the comparative borrowings table. The lecture deck `9june-polity-evening.pdf` was unreachable (server error) and is **not** reflected in these notes.

## How it's built

- `assets/notes.css` — the entire design system: type scale, the six pedagogical containers (story / concept / legal / exam / trap / quote), act cards, tables, timelines, and a full `@media print` stylesheet on A4 with 16mm × 14mm margins.
- `assets/notes.js` — ~150 lines, vanilla: theme toggle (persisted), reading progress, scrollspy, mobile drawer, quiz reveal-all, heading permalinks, hub filter.
- SVG diagrams are **inline** in each page so they inherit the CSS custom properties, switch with dark mode, stay selectable as text, and print crisply at any size.

### Diagram conventions

| Class | Meaning |
|---|---|
| `.box-amber` | Company rule / something being *given* |
| `.box-indigo` | Crown rule / institutional structure |
| `.box-green` | Concession, achievement, or “the reply” in an argument |
| `.box-crimson` | Failure, trap, or “the charge” in an argument |
| `.box-gold` | A pivot or thesis |
| `.t-year` | Mono, bold, saffron/indigo/green by era |
| `.ln-dash` | A relation that is asserted but not structurally real (e.g. “responsible government” before 1919) |

## Printing to PDF

1. Open a chapter, click **Print**, choose A4 portrait, margins *Default*, and enable **Background graphics**.
2. Or from the command line with a headless Chrome:
   ```bash
   chrome --headless --disable-gpu --no-pdf-header-footer \
     --print-to-pdf=01-historical-background.pdf polity/01-historical-background.html
   ```
3. Diagrams are `page-break-inside: avoid`, so figures will not split across pages. If a figure lands awkwardly, print at 95% scale.

## Adding a chapter

1. Copy `01-historical-background.html` ; keep the `<header class="topbar">`, `.shell` grid, sidebar and `assets/` links.
2. Number the `id` of every `<h2>`/`<h3>` you want in the sidebar, then mirror them as `href="#id"` entries.
3. Add a `<figure class="fig">` with an inline `<svg viewBox="0 0 W H">` — always use a `viewBox` and no fixed `width`/`height` attributes so it scales.
4. Add the page to the top bar and to the `index.html` topic grid.
5. Run the checks below.

## Checks

```bash
# HTML/SVG well-formedness + text overflow in diagrams
python3 tools/check_polity.py
```

(Python-only, no dependencies. Reports unbalanced tags, invalid SVG, and any diagram text that overflows its `viewBox` or collides with another label.)

## Accessibility & performance

- Every `<svg>` carries `role="img"` and an `aria-label` describing the diagram.
- Colour is never the only signal — every coloured box also has a text label.
- Total page weight: ~15–90 KB per chapter, zero JavaScript libraries.
