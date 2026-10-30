# 01. Handwritten Mains answers and hand made diagrams

## 1. Answer in one paragraph

Proper handwritten Mains answers are specified, but they are not yet served.
The planner branch holds the rule, the font files and the build rounds.
The implementor branch holds drills and one typed raw model.
The auditor branch holds the whole book audit position.
No branch holds a completed facsimile answer page.
No branch holds `tools/check_fonts.py`.
No branch holds `tools/check_facsimile.py`.
The publisher requirement therefore remains open.

## 2. What counts as proper

A proper model page must look like a candidate page.
It must also behave like accessible web text.
Those are separate tests.
A scanned image can pass the first test and fail the second.
Typed serif prose can pass the second test and fail the first.
The planner design correctly requires both.

| Required feature | Acceptance meaning |
|---|---|
| Ruled answer sheet | Cream sheet, ruled lines, red margin and page number. |
| Question spine | Service, paper, year, question number where real, marks and word limit. |
| Handwriting face | Kalam Regular as self hosted selectable text. |
| Answer body | Full prose inside the stated word band. |
| Hand made diagrams | Pen style SVG placed where the argument turns. |
| Examiner visibility | Thesis, structure, evidence and verdict readable within one minute. |
| Honest imperfections | Two or three restrained corrections, with no decorative clutter. |
| Word and time corner | Actual counted words and planned minutes. |
| Data twin | HTML data attributes for question, marks, words and source. |
| Hindi twin where required | Devanagari Kalam with conjuncts read on the rendered page. |
| Source discipline | A practice question is never labelled as a previous year question. |

## 3. Planner branch position

Planner head: `f9f6cd828ed09d9666141e3a45faffa302773380`.

### 3.1 Assets present

| Planner file | What it settles |
|---|---|
| `polity/blueprints/chapters/28-handwritten-rule.md` | The facsimile contract and the seven examiner marks. |
| `polity/research/FONT-DECISION-01.md` | Kalam Regular 2.001, OFL 1.1, subsets, sizes and CSS wiring. |
| `polity/assets/fonts/kalam-latin-400-normal.woff2` | Latin subset, 22,336 bytes. |
| `polity/assets/fonts/kalam-devanagari-400-normal.woff2` | Devanagari subset, 109,320 bytes. |
| `polity/assets/fonts/OFL.txt` | Font licence. |
| `polity/blueprints/rounds/R4-facsimile.md` | One English and one Hindi proof, plus font and facsimile checkers. |
| `polity/blueprints/rounds/R5-mains-method.md` | Method stations `29a-0` to `29a-3`. |
| `polity/blueprints/rounds/R6-mains-banks-and-models.md` | Banks, 12 practice models or 50 to 70 sourced models. |
| `polity/blueprints/BLUEPRINT-CH27-28-TAIL.md` | Chapter 27 and Chapter 28 architecture. |

### 3.2 Planner strengths

The font choice is no longer open.
The Devanagari problem has a tested route.
The plan forbids bitmap handwriting.
The plan forbids a typed arrow glyph inside the facsimile.
The plan separates method, bank and models.
The plan protects previous year status with a question ledger.
The plan requires the diagram inside the body.
That placement rule matches examiner reading.
It also prevents a decorative diagram at the top.

### 3.3 Planner gaps

| ID | Severity | Gap |
|---|---:|---|
| HW-01 | P1 | The planner has no rendered facsimile proof. A specification is not a page. |
| HW-02 | P1 | The planner has no `check_fonts.py`, `check_facsimile.py` or `check_exam_items.py`. |
| HW-03 | P2 | R6 says no model material exists. Fee holds one raw typed model in `polity/work/28/`. The planner inventory should name it as salvage material. |
| HW-04 | P2 | R5 describes the legacy Mains page as linked from nowhere. Fee root pages link it as Chapter 04 and again as Chapter 29. The migration plan must remove both public identities. |
| HW-05 | P2 | The diagram count differs between Chapter 01 drills and Chapter 28 models. The planner should state that the drill rule and model rule are different. |

## 4. Implementor branch position

Implementor head: `b6328a9ac59c9fbe4a8e01969f550e4a81446180`.

### 4.1 BY HAND blocks

Fee has exactly 40 source blocks with class `byhand`.
All 40 sit inside Display Chapter 01.
The distribution is 2 in `01a`, 10 in `01b` and 28 in `01c`.
The built reader repeats the same 40 blocks.
No other display chapter has a BY HAND block.

Each block normally carries four teaching parts.
It states a question.
It gives one margin sketch.
It gives a six bullet note card.
It gives a marks and word order table.
That is a strong drill format.
It teaches selection and sequence.
It does not print the full answer prose.
It therefore cannot be counted as 40 model answers.

The CSS uses a printed indigo panel.
Labels use ordinary page typography.
No Kalam face is loaded.
No ruled answer sheet is drawn.
The block does not imitate a candidate page.
Its present name is acceptable only if BY HAND means a practice drill.
The completion report must not call it a handwritten facsimile.

### 4.2 The sketch engine

Fee has `tools/handdraw.py`.
It also has `tools/byhand_sketches.py`.
The engine creates seeded wobbling strokes.
The same seed gives the same drawing on every build.
That is the right production property.
It supplies boxes, arrows, ticks, crosses and steps.
It can support simple candidate diagrams.

The engine has one blocking defect.
Its `SERIF` constant uses DejaVu Serif and Georgia.
Its labels therefore look typed.
A wobbling frame around typed words is not a hand made diagram.
The repair is small and should preserve the engine.
Add a facsimile mode with Kalam labels.
Use the planner ink colour for that mode.
Keep the seeded stroke system.
Keep labels short enough for a candidate to reproduce.
Measure every label at phone width.

### 4.3 The one raw full model

Fee has `polity/work/28/MAINS-MODEL-FROM-CH01C.html`.
It is source material, not a served Chapter 28 page.
It answers the 1935 blueprint question.
It carries a full typed answer.
It carries one figure placeholder inside the answer.
It then repeats the material as one BY HAND block.
The file is useful salvage.
It is not an R4 proof in its current form.

Four repairs are required.

1. The model label says 15 marks and 250 words.
2. Direct body text count gives 448 words.
3. The BY HAND table calls for one diagram.
4. The planner Chapter 28 rule calls for two diagrams at 15 marks.

The question text also places the diagram in the margin.
The planner rule places diagrams in the body.
Those instructions conflict.
R4 should resolve the conflict in favour of the Chapter 28 rule.
The rewritten answer should carry two distinct diagrams.
One diagram can show machinery carried from 1935 to 1950.
One diagram can show purpose reversed by the Assembly.
Each diagram must earn marks.
Neither may repeat the other.

### 4.4 The legacy Mains Answer Lab

Fee serves `polity/04-mains-answer.html` in the root site.
The index lists it as display 04.
The index also lists `29-mains-answer.html` as another Mains Answer Lab.
The final architecture places the Mains Answer Lab at Display Chapter 28.
The legacy page has 13 stations and useful method material.
It has a 248 word typed model.
It has a Hindi typed version.
It has a page plan figure.
It has no Kalam and no facsimile page.

One instruction is now directly unsafe.
Station `page` says a diagram is not to be drawn at 15 marks unless required.
The publisher requirement asks for hand made diagrams.
Planner R6 requires one diagram at 10 marks.
Planner R6 requires two diagrams at 15 marks.
The legacy sentence must be withdrawn during R5 migration.
Until migration, the root page should not be presented as the finished lab.
The safest interim label is legacy method draft.
Production labelling belongs to the implementor after planner approval.

### 4.5 Missing implementor files

| Required file or asset | Fee position |
|---|---|
| `polity/assets/fonts/kalam-latin-400-normal.woff2` | Absent |
| `polity/assets/fonts/kalam-devanagari-400-normal.woff2` | Absent |
| `polity/assets/fonts/OFL.txt` | Absent |
| `tools/check_fonts.py` | Absent |
| `tools/check_facsimile.py` | Absent |
| `tools/check_exam_items.py` | Absent |
| `polity/book/src/29a-mains-method.html` | Absent |
| `polity/book/src/29b-mains-upsc-bank.html` | Absent |
| `polity/book/src/29c-mains-models.html` | Absent |
| `polity/book/src/29d-mains-mppsc.html` | Absent |
| `polity/book/src/29e-mains-ledger.html` | Absent |
| Facsimile HTML template | Absent |
| Facsimile CSS class contract | Absent |
| Rendered English proof | Absent |
| Rendered Hindi proof | Absent |

### 4.6 Implementor findings

| ID | Severity | Finding |
|---|---:|---|
| HW-06 | P0 | Any claim that proper handwritten answers are already served would be false. |
| HW-07 | P1 | Kalam files and CSS wiring have not crossed from planner to fee. |
| HW-08 | P1 | No facsimile checker proves font loading, word count or diagram count. |
| HW-09 | P1 | The only full work model exceeds its printed word limit by 198 words. |
| HW-10 | P1 | The served legacy lab contradicts the current diagram rule. |
| HW-11 | P2 | Hand sketch labels use a serif face instead of a handwriting face. |
| HW-12 | P2 | BY HAND exists only in Chapter 01, although the whole book needs drills. |
| HW-13 | P2 | BY HAND check validates skeleton arithmetic, not actual model prose. |
| HW-14 | P2 | The work model is invisible to the planner inventory. |
| HW-15 | P3 | The hand sketch engine is worth retaining after a Kalam mode is added. |

## 5. Auditor branch position

Auditor head before this packet: `e544e657f99f6b4ada33c3e8205f19c62139af95`.

The whole book packet already accepts the planner handwritten system.
It does not contain the planner font files.
That absence is correct for an audit branch.
Fonts are production assets.
They belong on planner first and fee next.
The auditor should not create a third copy as a substitute.
The auditor can test a fee return at a fixed commit.
The auditor can also supply acceptance fixtures.
The auditor must not edit fee production pages.

One auditor side improvement is still needed.
The acceptance fixtures should be named before R4 starts.
They should include one broken font path.
They should include one answer outside its word band.
They should include one 15 mark answer with only one diagram.
They should include one typed arrow glyph.
They should include one Devanagari conjunct sample.
The R4 checker must fail each broken fixture.

## 6. Shelf handwritten PDFs

The shelf has two unique handwritten PDF sets.
One set has 96 pages.
One duplicate path has the same bytes.
The other set has 64 pages.
Both sets contain Hindi study notes.
The sampled pages contain lists and summary points.
They do not carry question spines.
They do not carry marks or word budgets.
They do not show examiner oriented answer structure.
The samples do not establish a hand diagram system.
They must not be treated as model Mains answers.
They must not be cited for facts.
Their only safe use is visual evidence of note taking.
Even that use needs manual reading.
The Kalam facsimile route supersedes them.

## 7. Required R4 proof set

### 7.1 English proof

Use the rewritten 1935 question only if it meets the band.
The answer must count between 235 and 265 words.
The count excludes the question spine and diagram labels.
The body carries two diagrams.
Diagram 1 sits after the machinery paragraph.
Diagram 2 sits after the reversal paragraph.
The answer closes with a verdict, not a summary list.
The corner prints counted words and minutes.
The HTML twin gives source status as a book practice question.

### 7.2 Hindi proof

Use a separate Hindi answer, not a machine translation.
The subject may reuse the elite document question.
The answer must be checked by a Hindi reader.
Every conjunct must be read on the rendered page.
The answer needs the same diagram discipline.
Hindi labels must use Kalam Devanagari.
Article names and technical terms should follow the official Hindi text.
The present Hindi Constitution shelf file is from 2015.
A current official Hindi text is still required for changed provisions.

### 7.3 Diagram contract

A candidate diagram has one relation.
It uses at most eight label words in a drill sketch.
It uses only numbers that the answer also explains.
It can be drawn within 45 seconds.
It avoids colour dependence.
It avoids tiny text.
It uses a hand arrow path, never a typed arrow glyph.
It carries an accessible label for screen readers.
Its visible labels use Kalam in facsimile mode.
Its strokes wobble without looking damaged.

## 8. Required checker behaviour

`tools/check_fonts.py` must do five things.

1. Find every built page with a font face rule.
2. Resolve each URL against that page directory.
3. Fail on the first missing font file.
4. Report any unreplaced `{{A}}` token.
5. Prove one broken sample exits 1 and the restored tree exits 0.

`tools/check_facsimile.py` must do ten things.

1. Count data marked facsimile blocks.
2. Read marks, words, minutes and source status.
3. Count visible answer words from the HTML twin.
4. Fail a body outside its word band.
5. Count body diagrams by marks.
6. Fail a diagram placed before the first body paragraph.
7. Fail a typed rightwards arrow character.
8. Fail raster handwriting images.
9. Fail a missing question spine.
10. Fail a PYQ label without a ledger row.

`tools/check_exam_items.py` must protect the question ledger.
It must reject duplicate question ids.
It must require service, year, paper and marks for a PYQ.
It must allow a practice row with an explicit practice label.
It must never infer PYQ status from a coaching compilation.

## 9. Completion claim allowed after each stage

| Stage | Claim allowed |
|---|---|
| Present fee `b6328a9` | Chapter 01 has 40 BY HAND drills. No facsimile model is served. |
| After R4 | The facsimile system is proved in English and Hindi. |
| After R5 | The Mains method chapter is served. Models are still limited. |
| After 12 approved practice models | Chapter 28 has a starter handwritten model set. |
| After R-36 and the full bank | Chapter 28 may claim a sourced PYQ model programme. |
| After R8 drills | Every chapter may claim station level hand practice. |

No shorter claim should be printed on a public index.
The root index needs the same discipline.
A drill, a method page and a model page are different products.
