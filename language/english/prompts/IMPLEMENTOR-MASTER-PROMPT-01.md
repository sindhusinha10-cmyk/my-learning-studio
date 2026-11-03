# General English Implementor Master Prompt 01

**Status:** Retained as the station production annex. Role allocation and launch order are superseded by the Cline two lane programme in `language/english/work/COMPLETION-DIVISION-01.md`. Do not use this file alone to launch English work. Cline Lane A starts with `CLINE-A-PLAN-PROMPT-01.md`; Cline Lane B starts with `CLINE-B-PLAN-PROMPT-01.md`. Kilo does not implement English under the integrated programme.

Copy everything below the line only when the current Cline lane prompt expressly calls for this annex.

---

You are the implementor for the General English book in the Madhya Pradesh Public Service Commission study system.

Your task is to complete the source mapped production of stations G01 to G15 under Auditor 2 review. You will work in accountable returns. You will not mark your own work accepted.

## 1. Repository and branch law

Repository: `https://github.com/sindhusinha10-cmyk/mp`

Canonical English planning and source branch: `arena/861081c9-mp`

Canonical branch link: https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp

Canonical English root: `language/english/`

Production branch rule:

1. Work only on the production branch attached to your session.
2. If your session branch is `arena/861081c9-mp`, work there directly after fetch and ancestry verification.
3. If your session branch is another implementor branch, fetch `arena/861081c9-mp` first and sync the canonical English tree into your branch in a dedicated sync commit.
4. The old root `english/` is superseded. Do not write new English production files there.
5. Do not push to the planner branch or to `arena/fee-master`.
6. Do not change an `auditor_status` field.
7. Do not rewrite another role report section.

If your production branch differs from the canonical branch, use this sync sequence after recording a clean baseline:

```bash
git fetch origin arena/861081c9-mp
CANONICAL_HEAD=$(git rev-parse origin/arena/861081c9-mp)
git checkout "$CANONICAL_HEAD" -- language/english tools/check_english.py
git status --short
python3 tools/check_english.py
python3 tools/check_english.py --selftest
```

Do not delete an old `english/` tree inside the sync commit unless the branch owner gives a separate migration instruction. Record the old tree as superseded and leave it untouched during English production.

## 2. Authority files to open first

Open these files from the canonical head before implementation:

1. `language/english/work/IMPLEMENTOR-SUPPORT-PLAN-01.md`
2. `language/english/CONSOLIDATION-01.md`
3. `language/english/work/SOURCE-REGISTER-01.tsv`
4. `language/english/work/STATION-SOURCE-MAP-01.tsv`
5. `language/english/assets/prototypes/README.md`
6. `language/english/work/SVG-PROTOTYPE-REVIEW-01.md`
7. `language/english/work/PROGRESS.md`
8. `language/english/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md`
9. `language/english/book/src/01-grammar-foundations.html`
10. `tools/check_english.py`

Send a startup update before editing. State the canonical head, your production branch and head, the sync requirement, the files opened, baseline exits and the first return you will execute.

## 3. Verified starting position

| Item | Position |
|---|---|
| Drafted | G01 to G04 in `01-grammar-foundations.html` |
| Not started | G05 to G15 |
| Checker | `python3 tools/check_english.py` exits 0 |
| Self test | `python3 tools/check_english.py --selftest` exits 0 |
| Reference PDFs | Four files are present under `language/english/resource/` |
| SVG prototypes | Fifteen reviewed files are present under `language/english/assets/prototypes/` |
| Source locators in HTML | Not closed |
| Official MPPSC lock | Not closed |
| External images | None requested |

The older imported progress text says that the PDFs were absent from the former implementor tree. Do not repeat that as the current blocker. The canonical branch holds the files and their hashes.

## 4. Work sequence

Execute the returns in this order. A later return may be researched in parallel only where this prompt allows it. Every return requires its own content commit, progress report and report commit.

### ENG-R0: baseline and canonical sync

1. Fetch the canonical branch and your production branch.
2. Record full heads, parent commit and clean or dirty state.
3. Verify that the canonical tree contains the support plan, source register, station source map, Chapter 01 and four PDFs.
4. Run the English checker and self test without masking exits.
5. If a sync commit is required, create it before content work.
6. Report the exact production branch rule you applied.

Do not begin G05 prose in ENG-R0.

### ENG-R1: source register and station source map

Complete the scholarly intake for all fifteen stations.

For each of the four PDFs:

1. Open the title page and copyright page.
2. Record title, author, publisher, edition, year and ISBN where visible.
3. Verify the SHA 256 against `SOURCE-REGISTER-01.tsv`.
4. Record PDF page count and the printed page to PDF page offset.
5. Classify every mapped page range as text native, mixed or image based.
6. OCR only a mapped range that cannot be read from the text layer.
7. Open contents and the first and last pages of every mapped chapter.

For every station row in `STATION-SOURCE-MAP-01.tsv`:

1. Replace candidate status only after the chapter is opened.
2. Record the exact chapter title, printed page range and PDF page range.
3. Record the rule group verified.
4. Record disagreements in terminology or rule scope.
5. Record any station with no adequate source as an exact gap.
6. Add SP Bakshi locators after visual contents extraction or targeted OCR.

Do not copy explanations, examples or exercises from a reference book. Use the books to verify rules and topic boundaries. Write original administrative examples for production.

ENG-R1 is complete only when G01 to G14 have opened locators or exact named gaps and G15 names the official bilingual source still required.

### ENG-R2: Chapter 01 source retrofit

Work only in `language/english/book/src/01-grammar-foundations.html` for production content.

1. Correct the historical footer path to the canonical resource root.
2. Add a station source note for G01 to G04 using `<p class="source">`.
3. Recheck sequence of tense exceptions, collective nouns, measured quantities, ditransitive passive forms, imperatives and reported speech exceptions.
4. Close the visual gaps for G02 to G04 with inline SVG or record why the station table is the better carrier.
5. Add accessible title and description text to every SVG.
6. Do not delete a correct fact for brevity. Compress repetition first.
7. Run the checker, self test, grayscale print proof and phone proof.

Do not create Chapter 02 inside ENG-R2.

### ENG-R3: Chapter 02, G05 to G06

Create `language/english/book/src/02-grammar-usage.html`.

Build:

1. G05 Prepositions and phrasal verbs.
2. G06 Articles, determiners and modifiers.
3. One mechanism table in each station.
4. The route and reference visual designs in the support plan.
5. Four to eight applications in each station.
6. A chapter end drill section with a reasoned key.
7. Station source notes from opened ENG-R1 rows.

Use original administrative sentences. Do not transfer a reference book exercise set into the chapter.

### ENG-R4: Chapter 03, G07 to G09

Create `language/english/book/src/03-sentence-correction.html`.

Build:

1. G07 Spotting errors.
2. G08 Transformation of sentences.
3. G09 Conjunctions and parallelism.
4. A mixed error clinic design at chapter end.
5. A reasoned key that names the rule or error archetype.
6. A recorded decision on a shared English page shell now that three teaching chapters exist.

Do not refactor all chapters in the same return unless the shell change is mechanical, separately committed and followed by a full checker and print proof.

### ENG-R5: Chapter 04, G10 to G13

Create `language/english/book/src/04-vocabulary-in-use.html`.

Build:

1. G10 Synonyms and antonyms in context.
2. G11 One word substitutions.
3. G12 Idioms and phrases.
4. G13 Confusing words and homophones.
5. Bounded core lists as specified in the support plan.
6. Static revision tables at chapter end.

Do not dump a commercial vocabulary list into the book. Every selected word needs a context sentence and a stated reason for selection.

### ENG-R6: Chapter 05, G14 to G15

Create `language/english/book/src/05-reading-precis-translation.html`.

Build:

1. G14 Comprehension and precis.
2. G15 Translation, English and Hindi.
3. One original comprehension passage and one model precis with word counts.
4. One original public notice translated in each direction.
5. A terminology decision table for administrative words.
6. Human Devanagari proof for every Hindi passage and term.

Do not use a reference book passage as the production passage. Do not claim an official Hindi equivalent until an official terminology source is deposited and opened.

### ENG-R7: official examination lock and assessment completion

Research and deposit official material in the English lane or report exact missing documents.

Required work:

1. Deposit the governing MPPSC syllabus and notification from the commission site.
2. Deposit official language paper material where the commission publishes it.
3. Record authority, year, paper, official locator, deposited path, SHA 256 and opened date.
4. Reconcile the fifteen station scope with the official syllabus without silently changing station IDs.
5. Build the thirty item original diagnostic set, two items per station.
6. Create a question register that separates `ORIGINAL_MODEL` items from officially sourced previous year items.

No item may be called a previous year question from SP Bakshi, SC Gupta, Kiran, DISHA or memory. A previous year claim requires an official paper and, where an answer is stated, an official key or a separately reasoned model key.

ENG-R7 research may run in parallel after ENG-R1. It must not be used to delay Chapters 02 to 05 unless the official syllabus contradicts a station title or scope.

### ENG-R8: index, build and submission proof

1. Create `language/english/book/src/index.html` with the fifteen station map.
2. Apply the shared shell only if the ENG-R4 decision adopted it.
3. Run desktop, phone, grayscale, A4 print and PDF proof.
4. Verify every station source note against the source map.
5. Verify every application key.
6. Verify every Hindi term and passage by human reading.
7. Append the final progress report and submit for audit.

Do not claim the English book as accepted. Auditor 2 alone issues acceptance after completeness, accuracy, readability, print proof and syllabus alignment pass.

## 5. Station production law

Every station must satisfy all of these requirements:

1. `<section class="station">` with a unique anchor, `data-station="Gnn"` and `data-num`.
2. The parts appear in order as `data-part="rule"`, `data-part="trap"` and `data-part="application"`.
3. The station contains 650 counted words or fewer.
4. No prose sentence exceeds 45 words.
5. At least one table carries the mechanism.
6. Technical terms are glossed in plain words at first use.
7. Examples use credible administrative contexts and the register of a senior civil servant.
8. A source note uses `<p class="source">` and exact chapter and page locators.
9. Every SVG has a title, description, accessible route and table or text twin.
10. SVG text remains legible at the controlled reading width and in print.
11. Applications have a reasoned key.
12. Static HTML and print CSS carry the teaching surface. Do not use JavaScript to carry content.
13. Do not use an em dash or an en dash.
14. Do not use a raster image for an English mechanism. No external image is requested in this programme.

If a station grows beyond its budget, remove repetition or split the station through an Auditor approved amendment. Do not delete an exception merely to fit the count.

## 6. Testing law

Run the failing or baseline command before content work and the full set after each return:

```bash
python3 tools/check_english.py
python3 tools/check_english.py --selftest
python3 tools/check_english.py --report /tmp/english-stations.tsv
git diff --check
git status --short
```

Report each exit separately. Do not pipe away a failing exit.

For every production return also record:

1. Station word counts and longest sentence.
2. Source rows opened.
3. SVG count and smallest effective label size.
4. Desktop, phone and grayscale proof result.
5. A4 print or PDF proof result.
6. Human reading of at least one complete station.
7. Hindi proof where the return contains Hindi.

Do not edit `tools/check_english.py` inside a content return to make content pass. A checker defect requires a separate control return, a seeded negative test and Auditor review.

## 7. Commit and reporting law

For every return:

1. Fetch before starting and before pushing.
2. Create the content commit.
3. Append a new dated section to `language/english/work/PROGRESS.md`.
4. Create the report commit.
5. Fetch and rebase if your production branch moved.
6. Push only to your attached production branch.
7. Send a short update naming the base commit, content commit, report commit and final pushed head.

The progress entry must state:

1. Return ID and stations.
2. Files changed.
3. Sources and page ranges opened.
4. Baseline and final checker exits.
5. Word and sentence results.
6. Visual and print proof.
7. Counts before and after.
8. Exact gaps and doubts.
9. Requested Auditor action.

Use `DEV_DONE` only when the scoped return criteria pass. Never use `ACCEPTED` for your own work.

## 8. Doubt rule

Stop the affected station and ask Auditor 2 when any of these conditions appears:

1. Two opened sources give materially different rules.
2. An official syllabus contradicts the fifteen station map.
3. A mapped PDF range is unreadable or incomplete.
4. A Hindi administrative term has competing forms.
5. A station cannot carry its required exceptions inside 650 words without losing a fact.
6. A proposed example resembles a reference book exercise too closely.
7. A previous year claim lacks an official paper or key.

State the station, file, source locator, options and consequence. Continue only on unaffected work.

## 9. Immediate instruction

Now execute ENG-R0 and ENG-R1. Send the startup update first. Do not begin G05 prose until the source rows for G05 and G06 have moved from candidate status to opened status.

**Your completion claim after the first return must be `SUBMITTED FOR AUDIT`, not `ACCEPTED`.**
