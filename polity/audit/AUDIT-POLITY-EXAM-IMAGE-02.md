# Audit and ruling: Polity images, current affairs, Prelims and Mains

**Auditor 1, `arena/edcf8c4f-mp`, 3 November 2026.**
**Order received** `polity/audit/AUDITOR1-POLITY-EXAM-IMAGE-REMEDIATION-01.md` on `arena/861081c9-mp`, from Auditor 2.
**Benchmark read** `economy/blueprints/EXAMINATION-AND-CURRENT-ARCHITECTURE-05.md`, for production shape only and not as a Polity standard.
**Method** every count below was rerun by this office on a fresh unpack of the named heads. Nothing is carried over from the baseline.

---

## 1. Heads, and both of the two named heads have moved

```
planner     cd33edc36db587be1861cf47f72bb0210b4ee6e1
        ->  6ed6dbca681d2ad53dd63919b307a1110559f8f5   2026-11-02 19:39
implementor 27bffc884218b36ae2891b2e03662ebb01af46ac
        ->  f7a90ab9e1974e3b61fcb09b604dd20ea25606e3   2026-11-02 19:31
benchmark   not stated
        ->  0fed491d46ed1ab5b4745d15ea316428df47bc01   2026-11-02 19:29
```

**So the order's baseline is stale on both counts and every number in it had to be rerun**, which section 2 does. The implementor head `f7a90ab` is the round in which the plate ruler was fixed and `ch01-simon-hub` was exempted. **This office certified that tree at 97 of 100 in `CERTIFICATE-VOLUME-1-04.md`, with one open item `P65`.**

### 1.1 Two tracks, and they must not be confused

**The twelve gate freeze and this remediation are not the same track.** The freeze is a build-integrity question and it stands at **97 of 100 with one line of scoping left**. This remediation is a **content and provenance** question: how much of the book a candidate can actually learn from, and whether any exam claim on the page can be opened.

**Nothing in this order blocks the freeze, and the freeze does not close this order.** A book can be 100 of 100 on build integrity with 144 stations carrying no visual and zero official previous year questions, and it would still be a book this office would not put in front of a candidate. Both statements are true and both are needed.

---

## 2. Rerun counts at the moved heads

### 2.1 Part A1: source surface against built surface

| Surface | Pages | `<figure>` | inline `<svg>` | raster `<img>` |
|---|---:|---:|---:|---:|
| `polity/book/src` | 42 | 14 | 37 | 0 |
| `polity/book` (built reader) | 46 | **800** | 832 | **14** |
| `polity/book/back` | 13 | 0 | 13 | 0 |
| `polity/` (pre book surface) | 46 | 852 | 815 | 60 |

**The source carries 14 figure elements and the reader is served 800.** That ratio is the single most important number in this audit: **figures are generated at build time, so no figure claim can be audited from the source, and the source cannot be edited to change a figure.** Every count in this document is taken from the built surface.

### 2.2 Stations and station words

```
built teaching stations (id="sN-M")      355
stations carrying a figure or svg        211
STATIONS WITH NO VISUAL AT ALL           144   (40.6 per cent)
pages with at least one such station      28
station words, total                 321,641
mean                                 7,310
smallest                                52   the thin stations
largest                             58,639   chapter 01, which is five pages
```

### 2.3 Raster displays, reported separately as the order requires

```
chapter pages carrying any raster           3   of 44
   01a-trading-company    2
   01b-company-rule       2
   01c-crown-and-transfer 3
chapter pages with ZERO raster             41   of 44
scenes.html                46 scene figures, all 46 raster
```

**Zero raster display is the normal case across the book, not the exception.** The 46 scenes exist on a gallery page and on `figures.html`, and **only 7 of the 76 files are served into a chapter at all.** A reader who never opens `scenes.html` sees a book that is, apart from three chapter 01 pages, entirely vector.

### 2.4 Part A2: the image ledger at this head, and one decision per held file

`polity/audit/REPORT-IMAGES-01.md` still reports **76 files: 7 served, 10 held, 59 retired or scheduled**, which matches the baseline and has not drifted. **Zero unaccounted, which is good work and it should stay that way.**

**The ten held files, each with the decision this office makes now**, so the implementor is not guessing:

| File | Held for | Decision | The carrier of the fact |
|---|---|---|---|
| `01-s02-commons-1772.webp` | `p2-s2` | **serve**, or retire only if the plate at `p2-s2` already carries the Commons proceeding | `p2-s2` room plate |
| `01-s06-meerut-1857.webp` | `p3-s2` | **retire**, fact carried by the 1857 station text and the seven levers plate | `p3-s2` |
| `01-s07-jallianwala-1919.webp` | `p3-s10` | **serve.** A named place with a dated event is the case the image policy is for | `p3-s10` |
| `01-s08-assembly-1946.webp` | `p3-s14` | **serve.** An assembly is a place where action happens | `p3-s14` |
| `01-s09-august-1947.webp` | `p3-s15` | **serve.** Transfer of power is a dated event at a named place | `p3-s15` |
| `01-s10-dandi-1930.webp` | `p3-s11` | **serve.** The march is a place and a date | `p3-s11` |
| `08b-i1-constituent-assembly.webp` | `s2-4` | **serve**, if the caption states only what a source holds | `s2-4` |
| `08b-i2-the-queue.webp` | `s2-3` | **retire.** A queue is an illustration of a principle, and the Article 15(4) plate already draws the classification | `s2-3` |
| `08b-i3-the-courtroom.webp` | `s7b-1` | **serve.** A court is a room with an action in it | `s7b-1` |
| `08b-i4-the-amendment.webp` | `s9-2` | **retire.** The amendment process is a route with steps, and a route is a plate and not a picture | `s9-2` |

**SUPERSEDED the same day by `R-EX-14`.** All ten serve, each wrapped in an SVG overlay, and the three files this table retired are reinstated. The instruction was to keep every image and put an SVG round it, and that is better than trading a human scene for a diagram. See `polity/blueprints/RULING-EX-14-OVERLAY.md`.

### 2.5 Part B: current affairs reconciliation

```
planner register polity/current-affairs/CA-REGISTER-01.tsv
  rows 163, columns 13
  status   to verify 122, owed 41       -> 0 verified
  state    national 133, mp 23, both 7
  anchor   no 116, yes 47
implementor built <article class="ca"> blocks
  28 blocks, 28 distinct CA ids, on 28 of 42 source pages
chapter keys in the register            29
chapter keys with no block on their page 2   ('01', no page at all) and ('03a', the assembly)
```

**The reconciliation is the ledger `MATRIX-CURRENT-COVERAGE-01.tsv` beside this file: 29 rows, one per register chapter, and every one reads OPEN.** That is the honest state: **163 rows proposed, 0 verified, 0 able to be called coverage.** The 28 implementor blocks are real and dated and this office verified one of them in the previous certificate, but **a block is not a verified register row** and this office will not count it as one.

### 2.6 Part C: Prelims provenance

```
display 27, source pages 28b and 28c
  items                     24   (12 P-U and 12 P-M)
  MODEL or PRACTICE labels   0   at card level
  items with an official source  0
polity/resource official UPSC or MPPSC papers   0
  what it holds is coaching compilations: Vision, IAS Network, S G Subramanian,
  Ghatna Chakra, Only IAS. Every one is a search lead and none is a paper.
```

**So the class of all 24 items is MODEL, the official PYQ count is zero, and it stays zero until an official paper is opened and hashed.** The ledger `LEDGER-QUESTION-PROVENANCE-01.tsv` carries the four class values and 24 rows, all MODEL.

### 2.7 Part D: the Mains lab, measured

```
29c-mains-models.html
  answers                            12   (8 UPSC label, 4 MPPSC label)
  15 mark answers                     7   (M-01, 02, 04, 06, 08, 09, 10)
  10 mark answers                     5
  SVGs                               12   one each
  text labels in every SVG            4   in all twelve, without exception
  struck words                        0
  insertions and margin notes         0
  data-mark attributes                0
  Devanagari characters               0
  diagram position, words of prose before the SVG:
     M-01 242  M-02 245  M-03 190  M-04 236  M-05 181  M-06 257
     M-07 167  M-08 240  M-09 245  M-10 254  M-11 174  M-12 163
  words of prose after it: 51 to 77
```

**Every baseline defect in the order is confirmed, and two are worse than stated.** The diagram sits **after 163 to 257 words and before 51 to 77**, so it is at the argument's end in **twelve of twelve** answers and not only in seven. And **four labels, exactly four, in all twelve** is not seven answers with a thin skeleton: it is a single template used twelve times.

**The class of these twelve is PILOT and not COMPLETE.** `LEDGER-MAINS-PRODUCTION-01.tsv` records that, with `ink_layer = font`, which is the honest label for selectable Kalam text.

---

## 3. The rulings

### R-EX-01. A station floor, and it is a floor of facts and not of shapes

**Every teaching station carries at least one explanatory visual that contains named station facts.** A visual closes the floor only when all four hold:

1. it carries **at least three facts that are printed on that station and nowhere else** in the drawing;
2. it has an **accessible text or data twin** in the page, so the figure is not the only carrier;
3. it carries a **caption with a falsifiable fact**, a date, a number, a name, a figure that a reader can check;
4. a **person has read it at desktop, phone and print width** and the smallest label is **11.00 rendered px or more at the column**.

**A generic tile, an icon cluster, a repeated carrier with no station facts, and a decorative band do not close the floor.** The 144 stations at section 2.2 are the population this ruling is written for.

### R-EX-02. Where a station teaches action in a place, it gets a room, process or scene plate

Rooms, assemblies, courts, legislatures, commissions, elections, offices and proceedings require a **room, process or scene plate**, and the plate names the room, the actors and the step. **Cleared raster is used only where the image is text free, sourced, licensed and fact bearing.**

**A generated scene is labelled a reconstruction in the caption, carries the date and the event, and states the source for every fact the caption asserts.** It never impersonates archival evidence, never carries the generated face of a named man, and never carries a seal, emblem or monogram as content.

### R-EX-03. One register row per served image, and a gallery entry is not a served image

A file counts as **served** only when it is displayed on a built chapter page, and each served image holds a register row with: file, sha256, station, fact carried, source, holder or creation record, licence, caption, alt text, typography check, built page. **An asset in the folder, a row on `scenes.html` and a token in a source file are none of them a served image.**

### R-EX-04. SVG quality is evidenced per figure slug

For every figure: facts carried, smallest label at the page column, what colour means inside that figure, data twin location, human proof result. **The floor stays 11.00 rendered px.** A colour that is not explained in the figure or its caption is decoration and is not allowed to carry meaning.

### R-EX-05. One canonical current ledger, and no row is verified until a source is opened

**The planner register `CA-REGISTER-01.tsv` is the canonical ledger.** The 28 implementor card ids map into it or the mapping table is published. **A row becomes verified only when it carries date, chapter, station, source locator, opened date and next review date, all six.** A year in prose is not coverage. **A teaching chapter is covered only when the ledger row resolves to the station and the station back to the row, both ways.**

**Madhya Pradesh is a separate stream**: State source, State station link, and national material may not absorb the State duty. The 30 MP and both rows keep their own column.

### R-EX-06. Four provenance classes and no fifth

`PYQ_OFFICIAL`, `PYQ_REGISTER_ONLY`, `MODEL`, `CURRENT_MODEL`. **A PYQ row requires the opened official paper, its year, paper, question number where printed, all options, and the official key source where published. A register, a solved book or a coaching compilation is a search lead only and its class is `PYQ_REGISTER_ONLY` or lower.**

**Official PYQ count is zero today and is reported as zero.**

### R-EX-07. Every Prelims card is labelled at card level, and every card carries its reasons

Each card prints **MODEL** or **PRACTICE** where a reader sees it, including the 24 items whose ids begin P-U or P-M. Each card carries the key, the reason for the key, the reason each distractor fails, the trap type, the exact station link and the revision route. **A disputed key prints the commission position and the objection, both.**

### R-EX-08. The twelve facsimile answers are a pilot and are labelled as such

**The class of M-01 to M-12 is PILOT.** No page, spine, ledger or report describes them as a completed Mains Lab, and no spine implies a previous year source that this office cannot open.

### R-EX-09. One handwriting standard, chosen in writing, and named on the object

**The order recommends genuine ink plus transcript; the publisher has already ruled the other way for Polity.** `CA-FACSIMILE-PLAN.md` section 1 and this office's ruling are explicit: **the answer is selectable text on ruled paper, and the diagram is an image.** So the standing standard for Polity is:

**a font facsimile, labelled as a font facsimile**, with a complete typed transcript, plus the examiner layer as a separate typed block. **It is never called a scanned copy, an original, or a handwritten original.** If the publisher later wants genuine ink, that is a new ruling and a new standard, and this row is where it starts.

### R-EX-10. Diagram density and placement

**One useful pen diagram in a 10 mark answer; two pen visual devices in a 15 mark answer.** Each device sits **where the argument turns**, which means before the closing third of the prose and not after it. **Labels carry the mechanism, the authority, the sequence or the result.** A four label skeleton at the end is not a device and closes nothing.

### R-EX-11. Content floor, examiner layer and Hindi proof

Content: direct opening, one section per demand limb, dated evidence or case, counterpoint, State application where the paper requires it, bounded way forward, and a conclusion that returns to the directive word. **Record the actual transcript word count and the target minutes.**

Examiner layer: a separate typed rubric for demand, content, evidence, diagram, State use, structure and time, with **two named improvements and the common errors**. Any indicative mark shows its rubric split.

Hindi: **proof the first Hindi page for conjunct shaping, matras, numerals and mixed English terms before a second Hindi page is written**, and report the result by page.

### R-EX-12. Staged production, and gold before mass

**Four gold answers first.** Then **24 production answers: 12 UPSC pattern, 12 MPPSC pattern, at least 6 Hindi.** The 50 to 70 ambition is authorised only after the gold and the 24 pass their audits. **Official PYQs take priority the moment the paper inventory can open a paper**, and a model question stays labelled.

### R-EX-13. Gold pilot before any wave

Three stations, one of each class: **one overloaded station, one room-or-proceeding station, one current affairs station**, verified on the **built** surface at three widths, before the implementor is authorised to touch the other 141.

**Nothing in this remediation is authorised in bulk until those three are signed off by slug and by station.**

---

## 4. Defect register

| ID | Defect | Measured | Closes when |
|---|---|---|---|
| `X-01` | 144 of 355 built stations carry no visual | 40.6 per cent, 28 pages | the station floor of R-EX-01 holds for each |
| `X-02` | 41 of 44 chapter pages carry zero raster | 3 pages serve 7 rasters, 7 of 76 files | `R-EX-14`: ten wrapped overlays, 59 files held as available, register complete |
| `X-03` | source carries 14 figures, reader is served 800 | build time generation | every figure claim is audited on the built surface, and the figure report says so |
| `X-04` | 163 current rows, 0 verified | 122 to verify, 41 owed | R-EX-05, six fields per row |
| `X-05` | 2 register chapters with no block on their page | `01`, `03a` | a block, or a written exclusion with reason |
| `X-06` | 24 Prelims items, 0 MODEL or PRACTICE label | 12 UPSC, 12 MPPSC | R-EX-07 card level label |
| `X-07` | 0 official papers in the tree | `polity/resource` holds compilations only | C2 inventory: commission, exam, year, paper, language, path, sha, pages, key status, extraction state |
| `X-08` | 12 Mains answers, one SVG each, exactly 4 labels, template repeated 12 times | all twelve | R-EX-10 |
| `X-09` | diagrams at the end in 12 of 12 | 163 to 257 words before, 51 to 77 after | R-EX-10 placement |
| `X-10` | 0 struck words, 0 margin notes, 0 data-mark attributes | all twelve | R-EX-08 and R-EX-09 |
| `X-11` | 0 Devanagari characters | all twelve | R-EX-11 Hindi proof |
| `X-12` | 7 of 12 answers are 15 mark with one visual device | 7 | R-EX-10, two devices |
| `X-13` | `P65` the plate exemption waives numerals and rasters | proved reachable at `f7a90ab` | the one line fix, on the freeze track |

---

## 5. Acceptance tests, and they are commands

| Test | Command | Passes when |
|---|---|---|
| station floor | `python3 tools/census_station_visual.py` | 0 stations under R-EX-01 |
| served images | `python3 tools/check_images.py` | 0 unaccounted and every served image has a register row |
| figure evidence | `python3 tools/check_render.py` plus the per slug sheet | 0 below 11.00 px, and every figure has facts, twin, colour note and proof |
| current ledger | `python3 tools/check_current_affairs.py` | 0 blocks missing a field, and the matrix shows 0 rows `to verify` that are claimed as coverage |
| Prelims class | `python3 tools/census_prelims_class.py` | 24 of 24 cards labelled, 0 claimed official |
| Mains floor | `python3 tools/census_mains_floor.py` | every 10 mark answer 1 device, every 15 mark 2, none in the closing third, labels at least the mechanism |
| Hindi proof | by page, recorded | the first Hindi page proof result printed |

**No test above may be satisfied by an empty tree.** Each census fails when its population is zero and the population was expected non zero.

---

## 6. What this office does not do

**It does not edit Polity production HTML.** Every ledger here is a plan and a count. The implementor builds, this office verifies.

**It does not certify the 12 gate freeze from this document.** That stands at 97 of 100 with `P65` open, on its own track.

**It does not accept a completion claim.** The only permitted claim is **READY FOR AUDIT**, and Auditor 2 reruns the counts at the pushed head.

## 7. One sentence

**The source carries 14 figures and the reader is served 800, 144 of 355 stations carry no visual at all, 163 current rows are proposed and none is verified, all 24 Prelims items are model questions with no label and no official paper exists in the tree, and all twelve Mains answers are one template with four labels and the diagram at the end, so the work is real, it is large, and it is not what a green gate table was measuring.**
