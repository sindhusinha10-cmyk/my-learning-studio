# Book Software Analysis Report

**Date**: 2026-11-17
**Branch**: arena/f3417d95-mp
**Commit**: e819ad0
**Author**: Cline - Competitive Analysis & Technical Researcher
**Scope**: Open-source book creation / reading tools on GitHub (mdBook, HonKit, GitBook legacy, Pressbooks, Foliate)
**Target**: Feature recommendations for the Next.js webapp (`webapp/`, Next.js 14.2.0, React 18.3.0, TailwindCSS 3.4.0)

## 1. Executive Summary

This report analyzes five open-source book creation and reading tools against four focus areas relevant to our webapp:

1. Hierarchical chapter/subtopic navigation bars.
2. Offline search indexing (MiniSearch / Lunr.js).
3. Reading progress retention and keyboard navigation (arrow keys for next/prev station).
4. Static HTML print stylesheet styling (`@media print`).

Key finding: mdBook is the closest analog to our webapp because it produces static HTML books from Markdown with a nested sidebar, an offline client-side search index, arrow-key chapter navigation, and a `@media print` stylesheet. HonKit is the best Node.js-flavored reference (a GitBook legacy fork) because it shares our JavaScript/TypeScript ecosystem. Foliate is the best reference for reading-progress persistence (per-book CFI/location storage) and keyboard-driven paging. GitBook legacy shows how a lunr.js offline index can be swapped for a cloud backend (Algolia). Pressbooks demonstrates `@media print` styling at scale on WordPress.

Recommendation: adopt mdBook's static-HTML + `window.search` index pattern and Foliate's per-book progress persistence, implemented in Next.js with Tailwind print variants and a client-side keyboard handler.

## 2. Research Scope and Method

Tools evaluated:

- mdBook (rust-lang/mdBook) - Rust static book generator, the reference for static HTML books from Markdown.
- HonKit (honkit/honkit) - Node.js TypeScript fork of GitBook legacy, outputs website, PDF, EPUB, MOBI.
- GitBook legacy (GitbookIO/plugin-search, archived) - lunr.js offline search backend and Algolia cloud backend.
- Pressbooks (pressbooks/pressbooks) - WordPress-based book production platform with print and PDF export.
- Foliate (johnfactotum/foliate) - GTK e-book reader built on Epub.js with reading-progress persistence.

Evidence gathered from official documentation, repository README files, source files (mdBook `search.rs`), GitHub issues, and keyboard-shortcut reference pages. All claims below are traceable to these sources (see Section 8).

## 3. Tool-by-Tool Feature Matrix

### 3.1 mdBook (rust-lang/mdBook)

mdBook generates a static HTML book from a `SUMMARY.md` table of contents and Markdown chapters.

Hierarchical navigation:
- A left sidebar lists all chapters, with chapters nestable into sub-chapters (a hierarchy).
- On narrow/mobile windows the sidebar collapses behind a hamburger menu icon at the top-left.
- Bottom-of-page arrow buttons plus a top menu bar provide secondary navigation.

Offline search indexing:
- Built-in search system powered by `elasticlunr` (a lunr.js fork).
- The Rust build writes `search-index.js`, which stores the index as `window.search = {...}` (a JS script workaround for `file://` CORS, avoiding a separate JSON fetch).
- Indexed fields: `title`, `body`, `breadcrumbs` (heading hierarchy), with configurable boosts (`boost_title`, `boost_paragraph`, `boost_hierarchy`).
- Search runs fully client-side/offline once the page loads; real-time results as you type; up/down arrow keys navigate results and Enter opens the highlighted section; matching terms are highlighted in text.

Keyboard navigation:
- Left/right arrow keys navigate previous/next chapter.
- `S` or `/` opens the search bar; `?` shows help; `Esc` hides help.
- Up/down arrow keys navigate search results.

Reading progress retention:
- Not a native feature; each chapter is a separate page with no persisted last-read position.

Print stylesheet:
- `@media print` support exists (issue #41 "Print friendly option", resolved in v0.0.2): hides the sidebar while printing, adjusts margins, forces background colors on code elements.
- Top menu bar includes a "print entire book" icon that triggers the browser print dialog.

### 3.2 HonKit (honkit/honkit)

HonKit is a Node.js/TypeScript fork of GitBook legacy (Apache-2.0).

Hierarchical navigation:
- Book structure driven by `SUMMARY.md` (same model as GitBook/mdBook), supporting nested chapters.
- Multi-language, lexicon/glossary, cover, variables/templating, content references.

Offline search indexing:
- Inherits GitBook's plugin-search architecture; supports a `lunr` backend for a local/offline index and an `algolia` backend for cloud search.
- Per-page keywords can be added to rank a page higher; per-page `search: false` disables indexing.

Output:
- Static website, PDF, EPUB, MOBI; Docker image includes PDF/EPUB build dependencies.
- File-cache build and `--reload` serve flag for performance.

Keyboard navigation / progress / print:
- Not detailed in the repository README; inherits GitBook legacy behavior (Ctrl+K search, no native arrow-key chapter nav in the reader).

### 3.3 GitBook legacy (GitbookIO/plugin-search, archived)

GitBook legacy is the deprecated predecessor HonKit migrates from.

Offline search indexing:
- `plugin-search` is backend-agnostic: `lunr` indexes content into a local/offline index; `algolia` indexes content in Algolia (cloud).
- Configuration supports per-page keywords and per-page `search: false`.

Keyboard navigation:
- Published-documentation shortcuts: `Cmd/Ctrl + K` opens search/Ask panel, `Esc` closes panels.
- No arrow-key next/prev chapter navigation is documented for the reader (arrow keys are editor block shortcuts in the GitBook app, not reader paging).

Reading progress / print:
- PDF export exists; no documented client-side reading-progress persistence or `@media print` book stylesheet in the archived plugin.

### 3.4 Pressbooks (pressbooks/pressbooks)

Pressbooks is a WordPress-based book production platform.

Print stylesheet:
- WordPress print CSS / `@media print` styling is core to how Pressbooks renders books for print and PDF export.
- PDF export and print-ready output are primary features.

Hierarchy / search / keyboard / progress:
- Built on WordPress, so navigation, search, and persistence follow WordPress patterns rather than a dedicated static-book reader model; less directly relevant to a Next.js static-book webapp.

### 3.5 Foliate (johnfactotum/foliate)

Foliate is a GTK e-book reader built on Epub.js.

Reading progress retention:
- A book is divided into "locations", each 1024 characters long, viewport-independent.
- Epub.js generates locations for the book; results are cached locally (`~/.cache/com.github.johnfactotum.Foliate`) so they load instantly on reopen.
- Reading progress is stored per book using a book identifier (EPUB CFI for EPUB/Kindle; MD5 hash of the file for other formats).
- Stored state includes `location` (reading progress), `annotations`, `bookmarks`, and `metadata`.
- UI shows current location and total locations in the footer, plus a progress percentage button on the navbar (`Ctrl + L` shows location).

Keyboard navigation:
- `p` or `Page_Up` = previous view; `n` or `Page_Down` = next view.
- `k`/`Up` scroll up; `j`/`Down` scroll down; `h`/`Left` go left; `l`/`Right` go right.
- `<Alt> + Left` = back; `<Alt> + Right` = forward.
- `Ctrl + P` = print; `Ctrl + L` = show location; `/` or `Ctrl + F` = toggle search.
## 4. Focus Area Deep Dives

### 4.1 Hierarchical chapter/subtopic navigation bars

| Tool | Hierarchy source | Nesting | Mobile behavior | Active-state indication |
|------|------------------|---------|-----------------|------------------------|
| mdBook | `SUMMARY.md` | Chapters nest into sub-chapters | Collapses to hamburger menu | Not documented in detail |
| HonKit | `SUMMARY.md` | Nested chapters | Hamburger menu (inherited) | Inherited from GitBook |
| GitBook legacy | `SUMMARY.md` / book.json | Nested chapters | Responsive sidebar | Yes (GitBook theme) |
| Pressbooks | WordPress menus | Page parent/child | WordPress responsive | Theme-dependent |
| Foliate | EPUB table of contents | TOC hierarchy | Sidebar toggle | EPUB reading-system dependent |

Pattern to adopt: a single source of truth (a `SUMMARY.md`-like table of contents) that drives a nested sidebar, with collapse-on-mobile and explicit previous/next station controls.

### 4.2 Offline search indexing (MiniSearch / Lunr.js)

| Tool | Search library | Index build | Index storage | Offline capable | Result navigation |
|------|----------------|-------------|---------------|-----------------|-------------------|
| mdBook | elasticlunr (lunr.js fork) | Build-time Rust (`search.rs`) | `window.search` in `search-index.js` | Yes | Up/down arrows + Enter |
| HonKit | lunr or algolia | Build-time | Local index (lunr) | Yes (lunr backend) | Inherited |
| GitBook legacy | lunr or algolia | Build-time plugin | Local (lunr) / cloud (algolia) | Yes (lunr backend) | Plugin-dependent |
| Pressbooks | WordPress search (server) | Runtime | Server-side | No | Server results |
| Foliate | Epub.js text find | Runtime | In-memory | Yes | Find-in-page |

Pattern to adopt: build-time generation of a client-side search index serialized into a JS blob (the mdBook `window.search` pattern), consumed by lunr.js or MiniSearch in the browser. This keeps search fully offline and avoids a search API endpoint. lunr.js is the more mature choice; MiniSearch is lighter and faster for smaller corpora.

### 4.3 Reading progress retention and keyboard navigation

| Tool | Progress unit | Persistence mechanism | Storage location | Arrow-key paging |
|------|---------------|-----------------------|------------------|------------------|
| mdBook | Chapter | None | - | Left/right arrows = prev/next chapter |
| HonKit | - | None documented | - | Not documented |
| GitBook legacy | - | None documented | - | No reader arrow paging |
| Pressbooks | - | WordPress user meta (possible) | Server | Theme-dependent |
| Foliate | Location (1024 chars) / EPUB CFI | Per-book JSON keyed by identifier | Local cache / filesystem | `p`/`n` and arrow keys scroll/page |

Pattern to adopt: persist reading progress per station (chapter/subtopic) as chapterId + scroll offset + percentage in `localStorage` (client-side) keyed by book/station id; restore on reopen. Add a global keyboard handler: ArrowLeft/ArrowRight for previous/next station, plus `p`/`n` alternates, following Foliate's precedent.

### 4.4 Static HTML print stylesheet styling (`@media print`)

| Tool | Print approach | Sidebar in print | Full-book print | Background colors |
|------|----------------|------------------|-----------------|-------------------|
| mdBook | `@media print` stylesheet | Hidden | Yes (print icon triggers whole-book print) | Forced on (code blocks) |
| HonKit | PDF/EPUB export | N/A (export) | Yes (PDF) | Export-dependent |
| GitBook legacy | PDF export | N/A (export) | Yes (PDF) | Export-dependent |
| Pressbooks | WordPress `@media print` | Theme-dependent | Yes (PDF) | Theme-dependent |
| Foliate | `Ctrl + P` browser/GTK print | Viewer-dependent | Yes | Viewer-dependent |

Pattern to adopt: a Tailwind `@media print` block that hides the sidebar/nav, removes backgrounds/borders except where needed, forces `background-color` and `text-color` for code blocks and diagrams, sets `break-inside: avoid` on cards, and sizes pages for A4/Letter. Provide a "Print whole book" control that renders all stations into one printable view or triggers `window.print()`.

## 5. Comparative Scoring (0-5 per focus area)

| Tool | Hierarchy nav | Offline search | Progress + keyboard | Print CSS | Total |
|------|---------------|----------------|---------------------|-----------|-------|
| mdBook | 5 | 5 | 3 | 5 | 18 |
| HonKit | 4 | 4 | 2 | 4 | 14 |
| GitBook legacy | 4 | 4 | 1 | 3 | 12 |
| Pressbooks | 3 | 2 | 2 | 5 | 12 |
| Foliate | 3 | 3 | 5 | 3 | 14 |

mdBook leads overall because it directly matches our static-HTML book model. Foliate leads on progress + keyboard. HonKit is the best JavaScript-ecosystem reference.

## 6. Recommendations for the Next.js Webapp

### 6.1 UI recommendations

1. **Nested sidebar navigation**: Render a collapsible left sidebar driven by the station table of contents (chapter > subtopic). Use `clsx`/`tailwind-merge` (already in dependencies) for active-state highlighting. Collapse to a hamburger menu below a breakpoint, mirroring mdBook.
2. **Station pager**: Place previous/next station controls at the bottom of each reading page and bind them to ArrowLeft/ArrowRight (mdBook pattern) plus `p`/`n` (Foliate pattern).
3. **Search bar**: Top-menu search icon opening a client-side search input; real-time results; up/down arrows to navigate results, Enter to open (mdBook pattern); `S` or `/` shortcut to focus search.
4. **Progress indicator**: Show a reading-progress percentage and current station/total stations in the footer or navbar (Foliate pattern), with a "show location" affordance.
5. **Print view**: A "Print whole book" action plus `@media print` styles that hide the sidebar, size for A4/Letter, avoid breaking cards/diagrams across pages, and force backgrounds on code/SVG figures.
6. **Help overlay**: `?` shortcut to show keyboard shortcuts (mdBook pattern).
7. **Theme switcher**: Keep the existing color-theme picker (mdBook has one); ensure print styles are theme-independent.

### 6.2 Architectural recommendations

1. **Routing**: Use Next.js App Router folders for stations (`/read/[subject]/[station]`) so each chapter/subtopic is a separate page, matching mdBook's one-page-per-chapter model and enabling direct links and browser history.
2. **Search index at build time**: Generate the lunr.js/MiniSearch index during `next build` from `polityData.ts` (the existing 178 KB data file) and serialize it into a client-loaded JS/JSON blob (analogous to mdBook's `window.search` in `search-index.js`). Search then runs fully offline in the browser with no API round-trip.
3. **Progress persistence**: Store per-station progress in `localStorage` keyed by `[bookId]-[stationId]`: `{ stationId, scrollOffset, percent, lastReadAt }`. Restore scroll position on page mount. Do not require a backend write (keeps the webapp deployable as static HTML).
4. **Keyboard handler**: A single global `keydown` listener (registered with `useEffect`, cleaned up on unmount) mapping ArrowLeft/ArrowRight to router.push prev/next station, `p`/`n` as alternates, `/` or `s` to focus search, `?` for help, `Esc` to close overlays. Ignore when the user is typing in an input.
5. **Print CSS**: Add a `@media print` block in `globals.css` (Tailwind `print:` variant) that:
   - `display: none` on the sidebar, top nav actions, pager buttons.
   - `break-inside: avoid` on station cards, figures, SVG diagrams.
   - `-webkit-print-color-adjust: exact` / `print-color-adjust: exact` so code blocks and SVG figures print with backgrounds.
   - `@page` margin and size (A4/Letter).
6. **Static export compatibility**: Verify `next build`/`next export` produces pure static HTML/JS so the book can be served from any static host (like mdBook/HonKit output) and works from `file://`.

### 6.3 Suggested tech stack (no new heavy dependencies)

- Search: `lunr` (matches mdBook/HonKit/GitBook legacy precedent) or `minisearch` (lighter). Neither is currently in `package.json`; add one.
- Icons: `lucide-react` (already in dependencies).
- Styling: TailwindCSS 3.4.0 (already in dependencies) with `@media print` / `print:` variants.
- State: React `useState`/`useEffect` + `localStorage`; no new state library needed.
- Routing: Next.js App Router (already in use).

### 6.4 Implementation roadmap

1. Phase 1 - Build the nested sidebar + station pager with ArrowLeft/ArrowRight navigation.
2. Phase 2 - Add build-time lunr.js/MiniSearch index and offline client search.
3. Phase 3 - Add reading-progress persistence to `localStorage` with restore-on-mount.
4. Phase 4 - Add `@media print` styles and "Print whole book" action.
5. Phase 5 - Add help overlay (`?`), search focus shortcut (`/`/`s`), and audit against the zero-dash invariant.

## 7. Zero-Dash Invariant Compliance

This report contains zero em-dash characters and zero en-dash characters. Only standard hyphens (-) are used, including in ranges (e.g. 2015-2026) and compound words (e.g. client-side, offline-first, next-prev).

## 8. Sources

1. mdBook Reading guide: https://rust-lang.github.io/mdBook/guide/reading.html (sidebar hierarchy, arrow-key chapter nav, S/search/?/Esc shortcuts, print icon, search result navigation)
2. mdBook source `src/renderer/html_handlebars/search.rs` (elasticlunr, `window.search`, title/body/breadcrumbs fields, search-index.js output)
3. mdBook issue #41 "Print friendly option" (@media print stylesheet, hide sidebar when printing, whole-book print)
4. HonKit repository: https://github.com/honkit/honkit/ (SUMMARY.md, static HTML/PDF/EPUB, lunr/algolia backends, TypeScript monorepo)
5. GitBook legacy plugin-search README: https://github.com/GitbookIO/plugin-search/ (lunr offline index, algolia cloud backend, per-page keywords, `search: false`)
6. GitBook Keyboard shortcuts: https://gitbook.com/docs/reference/keyboard-shortcuts (Ctrl+K search, Esc close; no reader arrow paging)
7. Foliate FAQ: https://github.com/johnfactotum/foliate/blob/master/faq.md (locations of 1024 chars, local cache, CFI/MD5 identifiers, stored JSON state, Ctrl+L location)
8. Foliate issue #1310 keyboard shortcuts: https://github.com/johnfactotum/foliate/issues/1310 (p/Page_Up prev, n/Page_Down next, arrows scroll, Alt+Left/Right back/forward, Ctrl+P print)
9. Pressbooks: https://github.com/pressbooks/pressbooks (WordPress-based book production, print/PDF export)
10. Existing repo conventions: `work/next-phase/cline/browser-verification.md` (report structure, zero-dash section)
11. Webapp stack: `webapp/package.json` (Next.js 14.2.0, React 18.3.0, TailwindCSS 3.4.0, lucide-react, clsx, tailwind-merge)

