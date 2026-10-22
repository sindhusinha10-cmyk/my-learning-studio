# mp

Study material for UPSC preparation, built as static HTML with hand-authored SVG diagrams.

## Contents

| Folder | What it is |
|---|---|
| [`polity/`](polity/) | **Polity notes.** Module 1: the historical background of the Indian Constitution (1773–1947), the making of the Constitution (1946–50), the “elite document” debate, and a mains answer lab. 5 pages, 20 SVG diagrams, print-ready A4. Start at [`polity/index.html`](polity/index.html). |
| [`polity/PROMPT-PACK.md`](polity/PROMPT-PACK.md) | The reusable prompt + diagram recipe library used to build the notes, so further topics can be generated in the same style. |
| `tools/studyforge.html` | StudyForge v3.0 — the single-file note-generation app (Tailwind + Gemini), kept here as the reference implementation. |
| `tools/check_polity.py` | Dependency-free checker: HTML tag balance, SVG validity, diagram label overflow and collisions. |

## Run locally

```bash
# any static server works; the pages also open directly from disk
python3 -m http.server 8080
# → http://localhost:8080/polity/
```

## Validate the notes

```bash
python3 tools/check_polity.py     # → "checked 5 pages, 20 diagrams / all clean"
```

See [`polity/README.md`](polity/README.md) for the design system, print settings and how to add a chapter.
