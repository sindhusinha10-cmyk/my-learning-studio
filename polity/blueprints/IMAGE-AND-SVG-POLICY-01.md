# Plates, SVGs and images: who may make what, where it lives, and what it must carry

**Planner, 1 November 2026. This replaces every earlier answer given in chat about who draws what. If a chat message disagrees, this file wins.**

## 1. The one paragraph

**Any plate or diagram the book needs may be made by the planner or by the implementor, and neither needs permission for the other's work.** What neither may do is **make a plate that carries no sourced fact, put a picture on a page without a register row, or add an allowance line.** The artist is not the question. **The evidence is the question.**

## 2. The two kinds of artefact, and they are governed differently

| | **A vector plate** | **A scene image** |
|---|---|---|
| What it is | an inline `<svg>` in a page, or an SVG built by `figkit` and drawn into the page | a raster file in `polity/assets/img`, shown through `<img>` or a `SCENE:` marker |
| Who may make it | **planner or implementor, freely** | **planner or implementor, from a cleared file only. The publisher ruled on 1 November: a sourced photograph or artwork of a named person, carried by a register row. A generated face of a named man is never made, and no emblem is drawn in place of one. See section 10.** |
| Where it lives | inside `polity/book/src/<page>.html`, or a layout function in `tools/figures_*.py` | `polity/assets/img/<slug>.<ext>` |
| Register row | **a plate declaration** (`PLATE-CONTEXT-STANDARD-01.md`) | **a row in `polity/audit/REPORT-IMAGES-01.md`** with sha256 |
| Allowance ledger | **one line if a structural check flags it, and a line must be retired to pay for it** | not applicable |
| Current state | **226 plates, 8 declared, 0 below the floor after R8** | **76 files: 9 served, 10 held, 57 retired, deletion at the end of R8** |

**A prototype is neither.** Prototypes live in `polity/audit/prototypes/`, are never served, carry no register row, and exist to prove a rule. **The dot map is a prototype today.**

## 3. What every plate must carry, before it may be drawn

**Ten lines. A plate that cannot answer all ten is not drawn.**

1. **The station it serves**, as an `h2` id, and the page.
2. **The facts it carries, listed**, each with the source opened for it.
3. **What the reader could not see before it.** If the answer is nothing, it is decoration and decoration is banned.
4. **The words inside the key.** Every colour, every arrow, every abbreviation spelled out **inside the figure**, because a reader with the page and nothing else must not need a legend elsewhere.
5. **A caption of fifteen words or more**, and a text key or data twin inside the same figure.
6. **The struck through previous value**, where the plate shows a number that changed.
7. **A context line**: what the struggle was, who the people are, what it produced. **Shape is not enough.**
8. **The smallest label size**, computed, at **11 rendered pixels or more** for a 980 display.
9. **The declaration**, in the form `PLATE-CONTEXT-STANDARD-01.md` sets, so `check_plate_context.py --strict --since <sha>` passes.
10. **The State's own case**, where the plate is about a subject the State has a story in.

## 4. The allowance ledger, and why it is the real constraint

**`tools/figure_allow.tsv` holds 93 lines. It may only shrink.** A plate that a structural check flags needs a line, and **the line is paid for by retiring one from a plate that has been fixed.** So a round that adds a plate **must name the plate it paid with**, in the report, by page and slug.

**No round may add a line "temporarily".** Temporarily is how 93 became 93 with three keys that moved.

## 5. What may never be made, by anyone

1. **A plate with no sourced fact.** A diagram of a scheme nobody opened is an illustration of a guess.
2. **A fact whose only home is a picture.** Every fact on a plate is also readable as text in the same figure.
3. **A plate that carries fewer facts than the table it replaced.**
4. **A picture taken from a caption.** A caption is not a source.
5. **A scene for a station that has no sourced fact**, per the image ruling.
6. **A decorative image.** No flags, no portraits used as wallpaper, no stock photographs.
7. **A second plate of an event the page already draws.** That is what killed the two dead markers in `01a` and `01b`, and the deletion of those markers is the precedent.
8. **A picture removed from a served page without a named carrier.** The carrier is the plate or the station that now holds the fact, and it is named in the commit.

## 6. Where a new plate goes, step by step

1. **Proposal**, one line in the round's report: station, the facts, the carrier, and the allowance line to be retired.
2. **Build it in the plate layer**: a layout function in `tools/figures_<chapter>.py` using `figkit`, so the same code draws it every build and no page carries a hand pasted `<svg>`.
3. **Declare it** in the form the plate standard sets.
4. **Run the four gates**: `check_plates`, `check_plate_context --strict --since`, `check_render`, `check_selfcontained`.
5. **Retire the allowance line** and record the diff.
6. **Report** the six numbers: facts carried, smallest label, caption words, key entries, declaration state, allowance lines before and after.

**A plate built outside that sequence does not enter the book, whoever built it.**

## 7. The division of labour, plainly

| Work | Planner | Implementor |
|---|---|---|
| a prototype to prove a rule | **yes** | yes |
| a plate on a served page | **no**, it is a chapter file | **yes** |
| fixing a plate below the floor | no | **yes**, in R8 |
| deciding that a plate is needed | **yes** | yes, proposed |
| retiring an allowance line | proposes | **yes**, executes |
| generating a scene image | **no** | **no**, the publisher rules first |
| annotating a served scene | no | **yes**, when R8 reaches it |

**The planner does not edit chapter files. That is the only hard rule in this table, and it is the publisher's own.**

## 7A. A person on a page

**One rule, and it is not negotiable: no picture of a named man is drawn, generated or improvised.** He is shown as a cleared photograph or a cleared artwork, with the holder, the shelfmark, the licence and the credit line printed in the frame or directly under it, or his row is set in type with a rule and no picture, and nothing is said about the absence. A ring, a seal, a monogram, a silhouette or a generic figure is not a picture of a man and may not stand where his face would go. Full clause set: `RULINGS-IMAGE-AND-GOVERNOR-GENERAL-01.md` clauses 2 and 4, and the only picture list is `PORTRAIT-REGISTER-01.tsv`.

## 8. Fixtures are not plates

`tools/fixtures/*.html` are pages built to trip a gate. They are excluded from every check by tag, they are never served, and they carry no register row. **A fixture that reaches `polity/book/src` is a defect.**

## 9. The five plate decisions already made, so nobody re-argues them

1. **The 57 images are not deleted before the plate that absorbed the fact proves the fact is on it.** The deletion is one commit at the end of R8.
2. **The dot map is 395 plain dots and 108 named chips**, not 503 labels in one grid.
3. **A retired image's fact must be findable as text on the page**, not only as a shape.
4. **No new allowance line, ever, for a plate made after 1 November 2026.**
5. **A plate's caption and key are part of the plate**, so a caption added later still needs the gate run.

## 10. The publisher's ruling of 1 November, in five lines

1. **No line of copy may talk about the page.** No seconds, no word counts, no component names, no place in the works, and never an apology for a picture. A caption states a fact that could be false. The gate is `tools/check_copy.py`.
2. **A picture must read with no context**, at thumbnail size, with the caption covered. If a stranger says "a seal", the picture fails and does not print.
3. **A photograph is evidence and is not written over.** A drawn plate still carries its text inside the frame; a photograph carries a five field block beside it: who, tenure, what the picture is, who holds it, what it shows.
4. **The men of 1773 to 1858 get their own chapter**, `01d-governors-general.html`, twenty portrait rows, and the pictures come first from the portrait register.
5. **The register is the only picture list.** A picture on a page without a register row is a defect, and the row is `to verify` until a catalogue page or a negative is opened for it.
