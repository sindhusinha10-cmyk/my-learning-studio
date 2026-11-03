# General English: Implementor Support Plan 01

**Status:** Auditor 2 planning and design package. This document does not accept any English station as final.

**Canonical root:** `language/english/`

**Canonical planning branch:** `arena/861081c9-mp`

**Current implementor division:** Cline Lane A and Cline Lane B under `language/english/work/COMPLETION-DIVISION-01.md`. Lane A starts with `language/english/prompts/CLINE-A-PLAN-PROMPT-01.md`; Lane B starts with `language/english/prompts/CLINE-B-PLAN-PROMPT-01.md`. Act Mode follows plan reconciliation.

**SpecKit pack:** `language/english/speckit/00-CONSTITUTION.md` to `04-TEST-AND-REGRESSION-PLAN.md`, with `USER-STORY-AND-ACCEPTANCE-LEDGER-01.tsv`.

**Production annex:** `language/english/prompts/IMPLEMENTOR-MASTER-PROMPT-01.md` remains useful station law and is subordinate to the current Cline lane prompts.

**Active Auditor support:** `book/AUDITOR2-ACTIVE-SUPPORT-PROTOCOL-01.md` and `book/CHIEF-ARCHITECT-REACTIVATION-AND-SUPPORT-PROMPT-04.md`.

**Seeded source register:** `language/english/work/SOURCE-REGISTER-01.tsv`

**Seeded station source map:** `language/english/work/STATION-SOURCE-MAP-01.tsv`

**Reviewed SVG prototypes:** `language/english/assets/prototypes/`

**SVG prototype review:** `language/english/work/SVG-PROTOTYPE-REVIEW-01.md`

**Production boundary:** Auditor 2 supplies the audit, architecture, source route, station designs and acceptance gates. The English implementor writes and corrects production HTML.

## 1. Verified current state

| Item | Verified position |
|---|---|
| Canonical English root | `language/english/` |
| Drafted stations | G01 to G04 |
| Unstarted stations | G05 to G15 |
| Existing chapter | `language/english/book/src/01-grammar-foundations.html` |
| Existing mechanical gate | `python3 tools/check_english.py` exits 0 |
| Existing gate self test | `python3 tools/check_english.py --selftest` exits 0 |
| Reference PDFs physically present | 4 |
| Reference PDF hashes | Recorded in `language/english/CONSOLIDATION-01.md` and `SOURCE-REGISTER-01.tsv` |
| Official MPPSC syllabus or paper lock | Not yet deposited in the English lane |
| Station source locators in production HTML | Not yet closed |
| External raster images required | None for the English core |

The imported progress file still contains the older statement that the four PDFs were absent. That statement belongs to the pre consolidation implementor tree. It is no longer the physical position on the canonical branch.

The present production chapter retains a historical footer reference to the old English path. The producing implementor must correct that footer in the source retrofit return. Auditor 2 has not rewritten production HTML during planning.

## 2. Book architecture

The fifteen stations form five teaching chapters, followed by assessment and reference back matter. The order moves from sentence mechanics to correction, then to vocabulary, reading and bilingual transfer.

| Chapter | File | Stations | Teaching purpose |
|---|---|---|---|
| 01 Grammar Foundations | `language/english/book/src/01-grammar-foundations.html` | G01 to G04 | Time, agreement, voice and reported speech |
| 02 Grammar Usage | `language/english/book/src/02-grammar-usage.html` | G05 to G06 | Relations, reference, quantity and modifier placement |
| 03 Sentence Correction | `language/english/book/src/03-sentence-correction.html` | G07 to G09 | Error diagnosis, transformation and clause balance |
| 04 Vocabulary in Use | `language/english/book/src/04-vocabulary-in-use.html` | G10 to G13 | Meaning in context, precise substitution, idiom and word discrimination |
| 05 Reading, Precis and Translation | `language/english/book/src/05-reading-precis-translation.html` | G14 to G15 | Passage reasoning, compression and English to Hindi transfer |
| Reader index | `language/english/book/src/index.html` | All stations | Station map, chapter route and revision entry points |
| Back matter | To be placed inside chapter end sections first | All stations | Drill keys, diagnostic route, vocabulary revision and translation glossary |

A shared build shell becomes worthwhile at the third teaching chapter. The implementor must record that decision during the Chapter 03 return. Tooling must not delay the source map or Chapter 02.

## 3. Source doctrine

### 3.1 Source roles

| Source class | Permitted role | Prohibited use |
|---|---|---|
| SP Bakshi, SC Gupta, Kiran and DISHA PDFs | Verify rules, discover topic boundaries, compare terminology and locate candidate practice forms | Copy explanations, examples or exercise sets as book prose |
| Official MPPSC syllabus and notifications | Lock paper scope, marks pattern and station priority after deposit | Infer weightage from a commercial book |
| Official MPPSC papers and keys | Support previous year claims after exact deposit, hash and locator checks | Call a commercial compilation item an official previous year question |
| Original implementor examples | Teach through administrative prose and examination style applications | Present invented examples as quotations or official questions |
| Official Hindi terminology material | Verify administrative Hindi equivalents after deposit | Invent an official term from a literal translation |

The four deposited commercial references are useful because they expose the objective English field. They do not settle the MPPSC syllabus. The book must keep those two claims separate.

### 3.2 Source mapping method

For every station, the implementor must complete one row group in `STATION-SOURCE-MAP-01.tsv` before final prose:

1. Open the title page, copyright page and contents of each assigned source.
2. Record author, publisher, edition, year and ISBN where the opened pages supply them.
3. Record the printed page and PDF page separately.
4. Open the first and last page of every mapped chapter. A contents entry alone is not a claim that the chapter was read.
5. State the exact rule group verified from that locator.
6. Record disagreement between sources instead of silently choosing one wording.
7. Write fresh administrative examples for the book. Do not transfer distinctive sentences from a reference exercise.
8. Add a station source note in production HTML only after the map row is marked opened and checked.

The seeded map records candidate locators from contents and bookmarks. Candidate status is not evidence that a chapter has been opened.

### 3.3 Initial source coverage reading

| Source | PDF pages | Bookmarks | Planning use |
|---|---:|---:|---|
| SP Bakshi | 784 | 14 | Broad coverage check. Its contents pages need visual reading or targeted OCR before chapter mapping. |
| SC Gupta | 975 | 74 | Strongest immediate locator route. Contents expose 69 named chapters across grammar, vocabulary and composition. |
| Kiran SSC English | 1052 | 3 | Grammar introduction plus a large objective inventory. Use it to check question forms, not to copy questions. |
| DISHA SSC English | 137 | 19 | Compact topic checklist for objective forms and practice set structure. |

Text sampling found searchable text in body pages of all four files. Sampling is not full OCR proof. The implementor must report any mapped page range that is image only and must OCR only that required range.

## 4. Station designs

### 4.1 Existing stations requiring source retrofit

| Station | Retain | Add during retrofit | Visual completion |
|---|---|---|---|
| G01 Tenses, sequence and conditionals | Twelve form mechanism and administrative application | Source locators and a check of sequence exceptions | Retain or rebuild the tense timeline with a table twin |
| G02 Subject and verb agreement | Finite pattern approach and collective noun treatment | Source locators and a check of measured quantity and title subjects | Subject isolation ladder that removes intervening phrases |
| G03 Active and passive voice | Be plus past participle mechanism | Source locators and a check of ditransitive and imperative forms | Voice transformation conveyor with object movement |
| G04 Direct and indirect speech | Pronoun, tense and time word shifts | Source locators and a check of universal truth and immediate reporting exceptions | Three shift diagram for pronoun, tense and place or time words |

No fact should be removed during retrofit merely to create space. If a source check finds a missing exception, the implementor should compress repetition or move drill material to the chapter end bank.

### 4.2 G05 Prepositions and phrasal verbs

**Reader outcome:** The reader chooses a preposition from the relation expressed and reads a phrasal verb as a meaning unit.

**Rule core:** Place, time, movement, agency, instrument, source, goal and fixed partnerships after verbs, adjectives and nouns. Separate literal particles from idiomatic phrasal verbs. Show separable and inseparable transitive patterns without turning the station into a list.

**Required table:** Relation selector for `at`, `in`, `on`, `by`, `with`, `from`, `to` and `for`, followed by eight fixed administrative partnerships.

**Visual:** A route diagram with source, path and goal beside a time scale for point, day and period.

**Trap:** Word by word transfer from a Hindi postposition, an unnecessary preposition after a transitive verb, and a literal reading of a phrasal verb.

**Application:** Correct six original office sentences and state the relation in each correction. Add four phrasal verbs inside administrative contexts.

**Candidate source hunt:** SC Gupta Preposition and Phrasal Verbs. Kiran Preposition and the fill in the blanks inventory.

### 4.3 G06 Articles, determiners and modifiers

**Reader outcome:** The reader marks first mention, specific reference, general reference and quantity, then places a modifier beside the word it governs.

**Rule core:** `a`, `an`, `the` and zero article. Demonstratives, possessives, quantifiers, `each`, `every`, `few`, `a few`, `little` and `a little`. Misplaced and dangling modifiers.

**Required table:** Reference decision table and a quantity ladder that separates amount, number and sufficiency.

**Visual:** A reference funnel from new mention to identified object, with a side panel for general statements.

**Trap:** Choosing `a` or `an` from spelling rather than sound. Treating `the` as a mark of importance. Letting an opening phrase attach to the wrong subject.

**Application:** Edit one original district notice. Every correction must name reference, quantity or modifier attachment.

**Candidate source hunt:** SC Gupta Articles and Determiners or Adjectives. Kiran Articles, Adjective and Pronoun. SP Bakshi foundation units after contents extraction.

### 4.4 G07 Spotting errors

**Reader outcome:** The reader diagnoses the faulty mechanism before choosing a correction.

**Rule core:** Ten archetypes: agreement, tense, article or determiner, preposition, pronoun, word form, parallelism, modifier, voice or speech, and redundancy or word order.

**Method:** Find the finite verb. Isolate its subject. Bracket phrases and clauses. Check connectors and parallel forms. Read the corrected sentence as a whole.

**Required table:** Error archetype, visible signal, test and correction operation.

**Visual:** A diagnostic flow chart with five checks and a final whole sentence read back.

**Trap:** A nearest noun that is not the subject, an error free sentence, and a correction that repairs grammar while changing meaning.

**Application:** Eight original segmented sentences. The key must state the archetype and the governing rule.

**Candidate source hunt:** SC Gupta Spotting the Errors and miscellaneous correction exercises. Kiran Common Errors. DISHA Spotting Errors.

### 4.5 G08 Transformation of sentences

**Reader outcome:** The reader changes sentence form while preserving truth, emphasis limits and logical relation.

**Rule core:** Affirmative and negative, assertive, interrogative and exclamatory forms, simple, compound and complex sentences, and degrees of comparison. Cross refer to voice and narration instead of repeating G03 and G04.

**Required table:** Input form, operation, output form and meaning that must not change.

**Visual:** A transformation ladder with meaning held constant on a central rail.

**Trap:** A double negative that reverses the claim, a comparison that changes the set being compared, and a connector that turns time into cause.

**Application:** Rewrite four administrative sentences in two forms each. Add one sentence where transformation is not advisable and explain why.

**Candidate source hunt:** SC Gupta Transformation of Sentences. Kiran Transformation of Sentences and Classification of Sentences.

### 4.6 G09 Conjunctions and parallelism

**Reader outcome:** The reader joins equal elements in equal forms and subordinates background information under the main claim.

**Rule core:** Coordinating, subordinating and correlative conjunctions. Cause, contrast, condition, time, purpose and result. Parallel lists, comparisons and paired structures.

**Required table:** Connector, logical relation, clause weight and punctuation consequence.

**Visual:** A balance diagram for coordination and a main clause bridge for subordination.

**Trap:** `Although` paired with `but`, misplaced `not only` and `but also`, and a list that changes from noun to verb without reason.

**Application:** Combine eight short report fragments into four sentences. The key must state why each element is coordinated or subordinated.

**Candidate source hunt:** SC Gupta Conjunctions and Synthesis of Sentences. Kiran Conjunction. SP Bakshi sentence structure material after mapping.

### 4.7 G10 Synonyms and antonyms in context

**Reader outcome:** The reader selects a word by sense, intensity, register and company rather than by a single gloss.

**Rule core:** Denotation, connotation, gradable and complementary opposites, context clues, word family and collocation. Limit the station core to twenty four high utility administrative words.

**Required table:** Word, context sense, close synonym, opposite where valid, unsafe near option and reason.

**Visual:** A meaning spectrum for intensity and a register scale from informal to formal.

**Trap:** Two options sharing a broad Hindi gloss while differing in register or object. A word with more than one sense.

**Application:** Eight original context items. Distractors must be real near meanings, not random words.

**Candidate source hunt:** SC Gupta Synonyms and Antonyms. Kiran Synonyms and Antonyms. DISHA Synonyms and Antonyms.

### 4.8 G11 One word substitutions

**Reader outcome:** The reader compresses a definition into one precise word and can test that word inside a sentence.

**Rule core:** Person, place, act, quality, belief, government and study terms. Roots, prefixes and suffixes that make families memorable. Limit the station core to thirty terms.

**Required table:** Definition, one word answer, word part, part of speech and original sentence.

**Visual:** A word building tree with root at the centre and related forms on branches.

**Trap:** Near terms separated by object or agency, such as a person who speaks, writes, compiles or studies.

**Application:** Ten definitions followed by five sentence completion items. The key must show why the nearest wrong word fails.

**Candidate source hunt:** SC Gupta One Word Substitutions. Kiran One Word Substitution. DISHA One Word Substitution.

### 4.9 G12 Idioms and phrases

**Reader outcome:** The reader interprets a fixed figurative unit and rewrites it in plain administrative English.

**Rule core:** Fixed wording, figurative meaning, register, grammatical behaviour and safe context. Limit the station core to twenty four idioms.

**Required table:** Idiom, plain meaning, original context, literal misreading and register note.

**Visual:** A two panel SVG using simple shapes. One panel shows the literal picture. The second shows the intended judgement or action.

**Trap:** One changed word inside a fixed idiom, a literal Hindi equivalent, and use in a formal order where plain wording is safer.

**Application:** Eight context items and four plain English rewrites.

**Candidate source hunt:** SC Gupta Idioms and Phrases. Kiran Idioms and Phrases. DISHA Idioms and Phrases.

### 4.10 G13 Confusing words and homophones

**Reader outcome:** The reader separates sound, spelling, word class and meaning before selecting a form.

**Rule core:** Homophones, homographs, paronyms and commonly confused administrative pairs. Limit the station core to twenty four pairs or groups.

**Required table:** Pair, pronunciation relation, word class, meaning test and paired original sentences.

**Visual:** A fork diagram. One sound enters and branches into spelling, class and meaning.

**Trap:** A correct spelling used for the wrong office, action or principle. A pair separated only by countability or formality.

**Application:** Proofread one original notice containing eight seeded confusions. The key must state the meaning test.

**Candidate source hunt:** SC Gupta Homonyms, Heteronyms, Homographs, Paronyms and related word chapters. SP Bakshi word confusion material after mapping.

### 4.11 G14 Comprehension and precis

**Reader outcome:** The reader maps a passage before answering and compresses it without adding opinion.

**Rule core:** Main claim, support, contrast, example and conclusion. Literal, inferential and vocabulary in context questions. Title selection. Precis as selection, merger and rewording in a stated compression ratio.

**Required table:** Paragraph function map and a compression ledger showing idea units retained, merged or dropped.

**Visual:** A passage funnel from full text to claim skeleton to precis.

**Trap:** Copying a sentence because it sounds complete, retaining examples over claims, and importing the reader opinion into the precis.

**Application:** One original administrative passage, five questions and one model precis with word counts. Do not take the passage from a reference book.

**Candidate source hunt:** SC Gupta Precis Writing and Comprehension. Kiran Comprehension Test. DISHA Reading Comprehension. Precis coverage in Kiran and SP Bakshi must be opened and confirmed.

### 4.12 G15 Translation, English and Hindi

**Reader outcome:** The reader transfers meaning, tense, emphasis and administrative register rather than word order.

**Rule core:** Sentence unit, subject and verb order, tense and aspect, articles, passive and reported forms, honorific level, names, numerals, idioms and official terminology.

**Required table:** Source segment, literal risk, natural translation and terminology decision. Provide both English to Hindi and Hindi to English examples.

**Visual:** A meaning bridge with grammar operations placed between the two sentence forms.

**Trap:** Hindi word order carried into English, an article inserted by habit, a literal idiom, and an unofficial translation of an office title.

**Application:** Translate one short original public notice in each direction. Add a checked terminology table and a short note on two rejected literal versions.

**Candidate source hunt:** SC Gupta Translation and Tense and Hindi Words. Official Hindi terminology sources remain to be deposited. G15 cannot be accepted from commercial references alone.

## 5. Station production contract

Every production station must satisfy these duties in addition to the mechanical checker:

1. Use `<section class="station">` with a unique page anchor, `data-station="Gnn"` and a stable `data-num`.
2. Keep the three part order through `data-part="rule"`, `data-part="trap"` and `data-part="application"`.
3. Keep the station at or below 650 counted words and every prose sentence at or below 45 words.
4. Include at least one table that performs the teaching mechanism.
5. State technical terms in plain words at first use.
6. Use original administrative examples. A formal register is required throughout.
7. Include a source note in the form `<p class="source">` after the source map row is opened and checked.
8. Make every application answerable from the station rule. Put a reasoned key at the chapter end drill section.
9. Give every inline SVG an accessible title and description and a table or text twin.
10. Keep every SVG label at an effective rendered size of 11 px or more at the controlled reading width.
11. Use static HTML and print CSS. Teaching content must not depend on JavaScript.
12. Do not use an em dash or an en dash anywhere in the production file.

A station application inside the word budget should normally contain four to eight worked or partially worked items. Larger drill banks belong after the stations in a clearly named chapter drill section. The drill section must not be used to hide unfinished station teaching.

## 6. Assessment design

| Assessment layer | Design | Production rule |
|---|---|---|
| Station application | Four to eight items tied to the station mechanism | Reasoned key required |
| Chapter drill | Mixed items from the stations in that chapter | Key states rule and common wrong route |
| Diagnostic set | Thirty original items, two for each station | Add after all fifteen stations exist |
| Error clinic | Thirty mixed correction sentences after G09 | Classify by G07 archetype |
| Vocabulary revision | Core word tables from G10 to G13 | Static revision cards in HTML tables |
| Precis practice | Original passages with compression ledgers | Model answer and marking notes required |
| Translation practice | Notices and short official paragraphs in both directions | Terminology decision must be visible |
| Previous year set | Only from official deposited papers and keys | Exact paper, question and key locators required |

No question may be labelled as a previous year question from a commercial compilation alone. Until the official lock closes, every generated item is an original model item.

## 7. Return sequence

| Return | Scope | Required output | Exit gate |
|---|---|---|---|
| ENG-R0 | Canonical sync and baseline | Record branch heads, ancestry, clean tree, checker exits and production branch rule | Baseline reported without masking exits |
| ENG-R1 | Source register and station source map | Complete edition data, page offsets, opened locators and source disagreements | Every G01 to G15 row is opened or names an exact gap |
| ENG-R2 | G01 to G04 retrofit | Correct footer, add source notes, close visual gaps and recheck exceptions | Four stations pass the checker and human source proof |
| ENG-R3 | Chapter 02, G05 to G06 | New chapter file, station tables, SVG designs, applications and key | Six stations pass the checker |
| ENG-R4 | Chapter 03, G07 to G09 | New chapter file, error clinic design and shared shell decision | Nine stations pass the checker |
| ENG-R5 | Chapter 04, G10 to G13 | New chapter file, bounded vocabulary cores and revision tables | Thirteen stations pass the checker |
| ENG-R6 | Chapter 05, G14 to G15 | New chapter file, original passage, model precis and bilingual applications | Fifteen stations pass the checker |
| ENG-R7 | Official examination lock and assessment completion | Official syllabus, papers and keys inventory; diagnostic and question registers | No previous year claim lacks an official locator |
| ENG-R8 | Index, build and final proof | Reader index, shared shell if adopted, print proof, phone proof and final progress report | Submitted for Auditor 2 acceptance review |

The implementor may run ENG-R7 research in parallel after ENG-R1. It must not delay chapter production where the fifteen station scope is already fixed. Any syllabus conflict must be reported before station titles or counts change.

## 8. Image and visual position

No external raster image generation is requested for General English.

English mechanisms are better carried by tables, native HTML structures and editable inline SVG. A raster scene cannot teach agreement, reference, parallelism or translation more reliably than a labelled transformation diagram. The implementor should author SVG directly inside the chapter and keep every word as SVG or HTML text.

Auditor 2 has now issued fifteen reviewed standalone SVG prototypes, one for each station, under `language/english/assets/prototypes/`. The implementor should start from the matched prototype and preserve its reading order, accessible title and description during inline adaptation.

An optional text free scene may be considered later only where it carries a comprehension setting without supplying the answer. It is not part of the present production queue.

## 9. Acceptance checklist

Auditor 2 will test each return under these heads:

| Head | Pass requirement |
|---|---|
| Completeness | Every assigned station, table, visual, application and key is present |
| Accuracy | Rules, exceptions and translations agree with opened sources |
| Source integrity | Printed page, PDF page, chapter and source role are exact |
| Originality | Examples and passages are written for this book and do not reproduce reference exercises |
| Readability | Senior Civil Servant register, short sentences and glossed technical terms |
| Examination fitness | Applications test the mechanism named by the station |
| Print proof | Static page, tables and SVG remain legible in grayscale and on paper |
| Syllabus alignment | Official scope is used where deposited and uncertainty is named where not |

## 10. Immediate sprint

The next accountable sprint is ENG-R0 and ENG-R1, followed by ENG-R2 and ENG-R3.

The implementor should not begin G05 prose by memory while the source map rows remain at candidate status. The correct first production gain is a completed source map and a source checked Chapter 01. Chapter 02 follows in the same work programme after those rows close.

**Auditor verdict:** **ENGLISH IS READY FOR A SOURCE MAPPED IMPLEMENTATION SPRINT. G01 TO G04 ARE DRAFTED AND MECHANICALLY CLEAN. G05 TO G15 ARE NOT BUILT. NO ENGLISH STATION IS ACCEPTED AS FINAL.**
