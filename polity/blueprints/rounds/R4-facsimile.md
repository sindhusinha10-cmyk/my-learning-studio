# R4 · the handwritten page, settled on a proof sheet

**Read also.** `00-INDEX.md` sections 2 and 3, and `polity/blueprints/chapters/28-handwritten-rule.md`.
**Depends on.** R3. **Blocks.** R5, R6 and half of R8.

---

## 1. What exists

**Zero facsimile pages.** Two SVG sketches of a page plan exist (`04-mains-answer.html` station `page`, and chapter 01's mains stations), and neither is a rendered answer. **The repository contains no font file and no `@font-face` anywhere**, so the handwriting face is an open decision, not a task.

## 2. What to change: one file, one page, not a chapter

Build **one** facsimile page, on a proof sheet at `polity/work/exam/facsimile-proof.html`, not in the served book. It exists to answer five questions, and each answer goes in the report.

### 2.1 The five questions

1. **Which handwriting face, and under what licence?** Preferred: one OFL face in `polity/assets/fonts/` with its `OFL.txt` and one `@font-face` rule. Fallback: a declared stack (`"Bradley Hand", "Segoe Print", "Kalam", cursive`) with a page note that the face varies by device. **Name the choice, the licence and the file size.** Never a font whose licence forbids embedding.
2. **Does it survive a phone?** Render at 1200, 768 and 360 px. The handwriting at **16 to 19 px** must stay legible at 360, and the ruled lines must still read behind the text.
3. **Is it text?** Select it, copy it, run a screen reader over it. If any of those fail, the page is wrong regardless of how it looks.
4. **Does the diagram sit where the argument turns?** One hand-drawn SVG in a 10 mark answer, two in a 15, drawn in place in the body, wobbly lines, uneven arrowheads, labels in the handwriting face.
5. **Do the seven marks read in under a minute?** The seven are in `28-handwritten-rule.md` section 5, and the proof carries a small numbered overlay (or a side panel) showing where each one is, so the auditor can check them.

### 2.2 The page, to the numbers

Cream paper `#fbf8f1`; ruled lines every **26 px**, 1 px, `#d9e2ea`; red margin line at **64 px**, 1 px, `#e0a0a0`; handwriting at **16 to 19 px**, line height **26 px**, ink `#1c2b4a`; the question on the spine with year, service, paper and marks; two or three struck words and one bracketed insertion; one arrow into the margin with a note; word count and minutes in the corner; page number bottom corner.

### 2.3 The content of the proof, and it must be real

**Use a real question from chapter 01's served mains stations**, with its marks and word budget, and **the answer written at that budget** from facts the page already carries. The proof is not a lorem ipsum: if the answer cannot be written from the book's own text, that is a finding and it goes in the report.

## 3. Research needed

**None for the template.** The model itself is drawn from facts already in the book, and every one of them already carries a source line on the page it comes from.

## 4. Implementation

1. One CSS block, in one place, so every later model inherits it.
2. One HTML component, `<figure class="facsimile">`, holding the spine, the ruled body and the corner marks.
3. The diagram as inline SVG, drawn by hand in the markup, not generated.
4. `check_facsimile.py` from R3 must pass it, and must fail a copy with the `<img>` swapped in.

## 5. SVG and images

**One hand-drawn diagram in the proof, two if the question is 15 marks.** No image, no canvas, no PDF, and no generated illustration. The ruled paper and the margin are **CSS or an SVG background, not a bitmap**.

## 6. Acceptance

1. The proof renders at three widths and is legible at 360.
2. The text is selectable and read aloud correctly.
3. `check_facsimile.py` passes it, and fails its own deliberately broken twin.
4. The seven marks are all findable, and the report says where each is.
5. The answer's word count is inside the band for its marks, counted by the tool.
6. The font decision is recorded with licence and size, or the fallback is stated as the choice.

## 7. Report

The eight lines, plus the five answers, the three renders, and the seven marks with their locations.

## 8. Do not

- Do not put the proof in the served book. **R6 does that, after audit.**
- Do not use an image of handwriting, a stock photograph, or a generated face.
- Do not choose a font whose licence forbids embedding, to make it look better.
- Do not write 30 models in this round. **One page, formally settled.**
