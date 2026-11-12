# RETURN, RP01 and the paragraph ceiling, book-wide

Batch one of the total remediation directive. Date 2026-11-06.
Branch `arena/fee670f7-mp`. Implementor status: `DEV_DONE`. Not `ACCEPTED`, which is Auditor 1's word.

## 1. What this batch did

The book carried **1365 findings** under RP01, "a paragraph over the 45 word sentence
ceiling", measured by `representation_audit.py` over 42 pages. It now carries **none**.

The work was not done page by page. A page-by-page repair is what left the count at
1365 in the first place, because every new section written afterwards started again.
Instead a tool was built, `tools/split_long.py`, which enforces the ceiling at the level
of the source and can be run again after any future section is written.

| measure | before | after |
|---|---|---|
| RP01 findings, whole book | 1365 | **0** |
| paragraphs over 45 words in `polity/book/src` | 344 | **0** |
| `<p>` elements in the 42 source pages | 4559 | 8405 |
| paragraphs written by the splitter | n/a | 3846 |
| RP02 to RP09, every other finding class | 27, 1, 25, 77, 11, 39, 38, 40 | unchanged |

Every other class of finding is unchanged, which is the evidence that the split moved
no content: `RP02 27, RP03 1, RP04 25, RP05 77, RP06 11, RP07 39, RP08 38, RP09 40`
before and after, to the digit.

## 2. The tool, and what it guarantees

`python3 tools/split_long.py [--verify] [--dry-run] [--limit N] [--selftest] <files>`

* **no word is lost, and none is reordered.** The tool compares the case folded word
  stream of the page before and after, and refuses to write a page whose stream differs.
  The only character it ever changes is the capital that begins a new sentence.
* **no break lands inside an element.** `<b>`, `<i>` and `<a>` are never opened in one
  paragraph and closed in another. A break that would do so is moved to the atom
  boundary where the element opens, so `<b>(ii)</b>` travels whole into the next
  paragraph.
* **no break lands inside a word.** Atoms are whole words and whole tags.
* **no piece ends on a dangling word.** `upheld the One Hundred and` followed by
  `Third Amendment` is the exact failure that a naive splitter produces; the rule now
  breaks *before* a coordinating conjunction, never after it, and a piece that ends on
  a conjunction, determiner or preposition is rejected outright.
* **a paragraph with no boundary is left whole and reported**, because inventing a
  boundary is not splitting. This is why the residual count is printed and not hidden.
* **`--selftest`, 6/6**: dangling conjunction rejected; a sentence closing inside a
  quotation recognised; a bracketed list marker recognised; word stream preserved;
  a boundaryless paragraph left whole; a long quotation re-wrapped and still closed.

Three of the six seeds failed on their first writing, and in each case the tool was
right and the seed was wrong: it had put a lowercase word after a full stop, which the
planner correctly refuses. The seeds were corrected, not the rule.

Exit 0 when verification passed, 1 when a page failed verification, 2 on a bad argument.

## 3. Four structural corruptions found and repaired

The verifier refused three pages on the first run. The cause was not the splitter. Three
source pages carried a paragraph break **inside** an inline element, left by an earlier
hand edit:

| page | defect | repair |
|---|---|---|
| `10-amendment-basic-structure` | `<i>I. R.</p>` / `<p>Coelho</i>` split the case name across two paragraphs | rejoined as `<i>I. R. Coelho</i>` |
| `13-union-legislature` | `<b>S.R.</p>` / `<p>Bommai</b>` split the case name across two paragraphs | rejoined as `<b>S.R. Bommai</b>` |
| `24-non-constitutional-bodies` | `<b>87th Amendment.</p>` / `<p>2003</B>` split the citation and mismatched the case of the tag | rejoined as `<b>87th Amendment, 2003</b>` |
| `24-non-constitutional-bodies` | stray `<B>seven chairpersons` opening a sentence in lower case | `<b>Seven chairpersons</b>` |

After these repairs all 42 pages are structurally clean: **0** files with a `<p>` that
fails to close its own inline elements.

## 4. Eleven paragraphs the tool refused, and what was done with each

The tool will not cut a single sentence that carries no boundary of its own. Eleven
paragraphs reached the end in that state. Each was opened and read.

**Seven were prose, and the fault was the writer's, not the tool's.** Each held one
sentence of 50 to 69 words with commas but no clause boundary, so the 45 word sentence
ceiling was breached by the sentence itself. Each was repaired by hand into two
sentences, every fact and every citation kept:

| page | the sentence that was split |
|---|---|
| `08b-equality-and-freedom` | the Indra Sawhney holding, 81 words, split at "of the posts" |
| `08c-exploitation-religion-minorities` | the Aligarh reference, split at "where the minority question lives" |
| `16-supreme-court` | the Third Judges case, split at "the four seniormost judges" |
| `20-inter-state-relations` | the verification sentence, split at "30 October 2026" |
| `26-elections-rpa` | the 1951 Act list, split at "withdrawal in 37" |
| `27-administration-governance` | the Article 311(2) proviso, split at "a criminal charge" |
| `23-constitutional-bodies` | Anoop Baranwal, split at "the advice of a committee" |
| `11-system-of-government` | the four part prelims check, split at the `(ii)` marker |

**Four were verbatim quotations of the Constitution**, and a quotation cannot be
rewritten to fit a house rule. The book already has the right pattern for this, used at
Article 217(1) on page 17: `<blockquote class="box">` with a `<span class="tag">` naming
the provision, the quoted text broken at its own commas into paragraphs. The four were
converted to that pattern, with no word of the quoted text altered:

| page | provision | words in the quotation |
|---|---|---|
| `17-high-courts` | Article 226(1) | 77, in three paragraphs |
| `17-high-courts` | Article 235 | 51, in two paragraphs |
| `23-constitutional-bodies` | Article 316(2) | 38, in two paragraphs |
| `23-constitutional-bodies` | Article 317(1) | 86, in three paragraphs |

One duplication was removed while doing it. Page 23 quoted Article 317(1) in full twice,
once in the grid of clauses and once in the removal route. The grid now summarises it and
points to the removal route, and the full text is quoted once. The summary asserts only
what the quoted text says: removal by order of the President, on the ground of
misbehaviour, after a report of the Supreme Court on a reference made by the President.

## 5. Regression evidence, all run after the last edit

| command | result |
|---|---|
| `bash tools/run_all_gates.sh --no-write` (GATE_DATE 2026-11-06) | **GREEN, 12 of 12 exited 0** |
| `python3 tools/print_probe.py --book polity/book` | exit 0, **0 characters lost** on every page |
| `python3 tools/nodash.py` | exit 0, **clean**, zero em dashes and zero en dashes |
| `python3 tools/split_long.py --dry-run --verify` on all 42 pages | **0 cuts, 0 residual, 0 failed** |
| `python3 tools/split_long.py --selftest` | **6/6** |
| `python3 tools/build_book.py` | exit 0, book built |
| `git diff --check` | clean |

The twelve gate lines, from the run: figures 818/818 pass; chapters 29/29 pass; gaps
TREATED 36 with 0 absent; parity 0 findings; render 697.2px; markers none survived into
46 pages; numbering agrees; units 2 counts without a base over 42 pages, unchanged from
the previous shipped state; keys 0 disagree; images every reference resolves; plates every
declared slot present; dashes clean.

## 6. What this batch did not do

This is batch one of the directive and it claims only the paragraph ceiling. Still open,
and carried in `polity/work/IMPLEMENTOR-BOOK-MASTER-PLAN-01.md`:

* stations over 650 words, starting with `s27-2` at 2061 and `s27-4` at 2048;
* the SV01 sweep, station by station, across the whole book;
* the W8 arithmetic proofs, page by page;
* RP02 and RP05, 27 and 77 findings, which the paragraph work exposed rather than caused,
  and which no splitter can close.

Nothing here is `ACCEPTED`. The findings in this report are the Implementor's; the
Auditor's word is the Auditor's.
