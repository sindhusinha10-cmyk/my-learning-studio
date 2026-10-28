# `polity/resource/`: sources

Everything the notes are built from, in one place. Two rules:

1. **Nothing here is published.** This is evidence, not output. A chapter cites the Article, the case, or the report: never "as per Laxmikanth".
2. **Every factual sentence must be traceable to a file here.** If it is not traceable, it gets deleted, not softened.

## Where to start

| If you want… | Read |
|---|---|
| The page number for any Laxmikanth chapter | [`laxmikanth-index.md`](laxmikanth-index.md) |
| To pull the text of those pages | `python3 tools/pull_source.py laxmikanth --pages 113-125` |
| The extracted text, already pulled per chapter | `polity/corpus/NN-laxmikanth.txt` (`python3 tools/corpus.py`) |
| What we still have not covered | [`../COVERAGE.md`](../COVERAGE.md) (`python3 tools/coverage.py`) |
| The Mains register: how a question is phrased, how an answer is canvassed | [`mains365-2025/`](mains365-2025/) |
| The writing contract | [`../TEACHING-SYSTEM.md`](../TEACHING-SYSTEM.md) |
| The roadmap and the audit | [`../MASTER-PLAN.md`](../MASTER-PLAN.md) |

## The four layers, in order of authority

The mistake the current notes make is treating all sources as equal. They are not. When two sources disagree, the higher layer wins.

| # | Layer | Source | Authority over |
|---|---|---|---|
| 1 | **Text** | The Constitution, statutes, official reports | Everything. If Laxmikanth misstates a provision, the provision wins. |
| 2 | **Judgment** | Supreme Court, reported | The meaning of the text. Cite by name and year, never "the Supreme Court has held". |
| 3 | **Base text** | `laxmikanth` (1,186 pp, searchable) | **Wording and coverage.** His sentence, trimmed, is almost always the right register. |
| 4 | **Contemporary** | `mains365-2025/`, `vision2021`, `pmf`, `vision-pt365` | Facts, statistics and Mains framing after 2021: the part Laxmikanth cannot have. |

Rule of thumb: **Laxmikanth for what it is; the contemporary layer for what just happened; the text and the judgments for what is true.**

## Files

**The measured shelf is [`SHELF.md`](SHELF.md): thirty unique volumes, pages, characters a page, text layer, role and verdict, plus the ten files that are copies.** That table was taken with `pymupdf` on 29 October 2026, and it corrects three rows the earlier version of this file carried:

- **The four Vision 2021 parts are not encrypted.** They open without a password and carry 2,846 to 3,604 characters a page.
- **Both Basu copies are image only**, the 248 page one and the 513 page one, and the 513 page one was missing from this table altogether.
- **`Khan sir_Polity.pdf` and `7. Polity complete Hand Written.pdf` are the same file.**

The short list, by role:

| Role | Volumes |
|---|---|
| The spine | `Laxmikant 8th edition` (1,186 pp, text), with `Indian Polity 8e` (1,198 pp) as the second scan and `Indian Polity (M Laxmikanth)` (1,646 pp) as an earlier edition whose page numbers do not transfer |
| Doctrine | `JN Pandey` (550 pp, text), `S G Subramanian` (521 pp, text), `Basu` (248 and 513 pp, **image only, OCR running**) |
| The freshest facts | `UPSC Prelims 2026 Magnum` (PMF, 105 pp, text), `VISION IAS PT-365 2022` (60 pp), the four `Vision 2021` parts (822 pp, text) |
| Finders only, never cited | `Ghatna Chakra 2026` (530 pp), `SAMPOORNA 1 and 2`, `Disha Compendium`, the three Physics Wallah volumes, `CivilsDaily Smash Mains`, `Ufaber`, `Manuj Jindal`, the two IAS Network notes, `AKS Quick Revision`, `A Complete Solution to Important Judgements` |
| Unusable | `7. Polity complete Hand Written` (identical to `Khan sir_Polity`), `M.Laxmikant Polity Notes By Raj holkar`: handwriting at 15 to 21 characters a page |

**A finder is a lead and not an authority.** No coaching name, channel or topper's notes may appear in a page or a block. The volume is opened, the page is read, and the sentence cites the Constitution, the judgment or the report behind it.

**OCR.** `tools/ocr_volume.py` turns an image only volume into searchable text, page by page, resuming where it stopped. The OCR text is a page finder and never a quotation: the sample from Basu reads `OUTSTANDINGFEATURESOFOURCONSTTTUTION`, so a verbatim block is still read off the page image.

## `mains365-2025/`

Vision IAS *Polity MAINS 365*, classroom material June 2024 - May 2025: the document shared as a Drive link. **Partially captured**: only pages ~6-33 could be fetched, because the PDF parser stops at 30 pages.

- `extract-1-constitution.md`: §1.1-1.9: 75 years at a glance, caste census, reservation, domicile, citizenship and CAA, UCC, separation of powers, property rights, internal emergency, comparisons.
- `extract-2-legislature-judiciary.md`: §3.4-4.1: Deputy Speaker, women's representation, private members' bills, criminal justice system and the three new criminal codes.

**Missing, and it matters:** §11 is **Previous Year Questions 2013-2024, syllabus-wise** (p. 93), and §12 is the Appendix (p. 102). That PYQ bank is the single most useful artefact in anything shared so far: it gives the examiner's exact phrasing for every chapter. It cannot be fetched by URL. **To get it: download the PDF in a browser and drop it in this folder.**

### What we take from it

Not its organisation: ours is the provision; theirs is the news cycle. We take its **shape**, because that shape is the answer to "proper UPSC wording":

1. **"At a glance" tables**: provisions across the top, judgments underneath. This becomes the standard Prelims layer.
2. **`Why in the News → More on the News`**: anchors an abstract provision to a live trigger. Becomes the hook.
3. **Arguments for / against as a two-column table**: forces both sides to be stated at equal weight. Becomes the Argument block.
4. **`Way Forward`**: the committee layer (Sarkaria, Punchhi, Malimath, 2nd ARC, Law Commission). This is what turns description into a conclusion.
5. **`Key Words`**: ~20 glossed terms per section. Becomes our Lexicon block, and is where the register is actually installed.
6. **`Practice Question` + `Answer Canvas`**: the question *and* a four-column skeleton (Introduction · Body 1 · Body 2 · Conclusion) with a phrase in each cell. Becomes the Mains half of the Exam block.
7. **A named-authority closing line.** One correct Ambedkar or Austin line is worth three adjectives.

### What we do not take

- The news cycle as the *organising* principle.
- Unsourced claims (e.g. "Census is a Union subject"). We tag and verify.
- Its near-total absence of diagrams. That gap is exactly what our notes add.

## Attribution

These are third-party materials retained for research. No passage is reproduced in the published notes as copied text; facts are re-derived from the Constitution, statutes and judgments. Where a phrasing is owed to a secondary source, it is tagged rung 5 (`[T]`) under `TEACHING-SYSTEM.md` §3: see there for what that obliges.
