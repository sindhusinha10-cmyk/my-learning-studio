# General English: progress

A working log for the General English volume, written so that any claim in it can be reproduced by the
command printed beside it. The module serves the MPPSC Mains language paper and the State Public
Service Commissions.

## 1. What exists

| Path | What it is |
|---|---|
| `english/book/src/01-grammar-foundations.html` | Chapter 01, stations G01 to G04, one self-contained page |
| `english/work/PROGRESS.md` | this log |
| `english/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md` | six doubts, each with the reading applied |
| `tools/check_english.py` | the module's gate, seven rules, one control and ten seeds |
| `english/resource/` | **not present.** See section 4 |

## 2. State of the fifteen stations

| Station | Subject | Where | Words | Longest sentence | State |
|---|---|---|---:|---:|---|
| G01 | Tenses, sequence of tenses, conditionals | `01-grammar-foundations.html` | 547 | 27 | drafted |
| G02 | Subject and verb agreement, collective nouns | `01-grammar-foundations.html` | 488 | 28 | drafted |
| G03 | Active and passive voice | `01-grammar-foundations.html` | 498 | 28 | drafted |
| G04 | Direct and indirect speech | `01-grammar-foundations.html` | 457 | 25 | drafted |
| G05 | Prepositions and phrasal verbs | pending | | | not started |
| G06 | Articles, determiners, modifiers | pending | | | not started |
| G07 | Spotting errors | pending | | | not started |
| G08 | Transformation of sentences | pending | | | not started |
| G09 | Conjunctions and parallelism | pending | | | not started |
| G10 | Synonyms and antonyms in context | pending | | | not started |
| G11 | One word substitutions | pending | | | not started |
| G12 | Idioms and phrases | pending | | | not started |
| G13 | Confusing words and homophones | pending | | | not started |
| G14 | Comprehension and precis | pending | | | not started |
| G15 | Translation, English and Hindi | pending | | | not started |

Four of fifteen drafted. The four are the whole of Pillar 1 except G05 and G06.

## 3. The instrument

Every rule below is mechanical, and `python3 tools/check_english.py` is the only authority for it:

1. no em dash and no en dash, counted in the bytes;
2. every station is a `section class="station"` carrying an id, a `Gnn` station id and a number, and
   no station id appears twice;
3. 650 words a station, headings counted, the style block and SVG labels not;
4. 45 words a sentence, measured inside paragraphs, list items and captions, and not across a table,
   because a table is a grid of labels and reading it end to end measured a nine row table as one
   seventy word sentence;
5. the three parts, `rule`, `trap`, `application`, present and in that order;
6. a blacklist of coaching vocabulary refused by name;
7. every SVG text element declares a font-size of 11 or more;
8. a table in every station.

    python3 tools/check_english.py            ->  0    one page, four stations, no finding
    python3 tools/check_english.py --selftest ->  0    the control, then ten seeds, one rule each

The gate is not allowed to pass on an empty book: with no page in `english/book/src` it exits 2, and
with a page carrying no station it exits 1.

## 4. What is blocked, and what was done about it

**The four reference texts are not in the tree.** The assignment names `english/resource/sp bakshi
english.pdf`, `sc gupta english.pdf`, `Kiran's_SSC_English_Language_.pdf` and `DISHA SSC ENGLISH .pdf`.
Measured:

    ls english/resource                  ->  No such file or directory
    find . -iname "*.pdf" (excluding .git) ->  every hit is under polity/resource/

So the chapter was written from the standard grammar that all four texts carry, every example was
written for this chapter from administrative draft, and the footer of the page states exactly that. No
page citation is claimed for a passage that has not been opened, and no previous year question is
reproduced or attributed. When the copies arrive, each station gains a source line with the chapter and
the page.

## 5. Next three moves

1. G05 and G06 into `02-grammar-usage.html`, closing Pillar 1: fixed prepositions, phrasal verbs, the
   confused pairs, articles, determiners and misplaced modifiers.
2. G07 to G09 into `03-sentence-correction.html`, Pillar 2: the ten error archetypes, the three
   sentence types and their transformations, parallelism.
3. An `english/index.html` once there are two chapters, with the station map, so the volume can be read
   from one place.

## 6. How to check a claim in this file

    python3 tools/check_english.py                 the eight rules, and the station table with words
    python3 tools/check_english.py --selftest      the gate is a gate and not a green number
    python3 -c "b=open('english/book/src/01-grammar-foundations.html','rb').read(); print(b.count(b'\xe2\x80\x94'), b.count(b'\xe2\x80\x93'))"

The last prints two zeros or the file is wrong.

## 7. Auditor 2 implementor support package, 3 November 2026

The historical statement in section 4 belongs to the pre consolidation implementor tree. On the canonical branch the four reference PDFs are now present under `language/english/resource/`, with hashes recorded in `language/english/CONSOLIDATION-01.md`.

Auditor 2 has issued:

| Support file | Purpose |
|---|---|
| `language/english/work/IMPLEMENTOR-SUPPORT-PLAN-01.md` | Five chapter architecture, station designs for G01 to G15, assessment system and return sequence |
| `language/english/work/SOURCE-REGISTER-01.tsv` | Four deposited PDFs with hashes, page counts, bookmark counts, sampling result and permitted use |
| `language/english/work/STATION-SOURCE-MAP-01.tsv` | Candidate chapter and page locators for G01 to G15, expressly marked not opened |
| `language/english/prompts/IMPLEMENTOR-MASTER-PROMPT-01.md` | Copy ready implementor prompt for returns ENG-R0 to ENG-R8 |

Verified before issue:

```text
python3 tools/check_english.py -> exit 0; 1 page; 4 stations; 0 findings
python3 tools/check_english.py --selftest -> exit 0
```

The next accountable sequence is ENG-R0 canonical sync, ENG-R1 source mapping, ENG-R2 Chapter 01 source retrofit and ENG-R3 Chapter 02 for G05 to G06. No external raster image is requested for General English.

**Auditor verdict:** **G01 TO G04 REMAIN DRAFTED AND MECHANICALLY CLEAN. G05 TO G15 REMAIN UNBUILT. NO ENGLISH STATION IS ACCEPTED AS FINAL.**

## 8. Auditor 2 SVG prototype completion, 3 November 2026

Auditor 2 has created and reviewed fifteen standalone SVG prototypes, one for each station G01 to G15, under `language/english/assets/prototypes/`.

| Item | Result |
|---|---:|
| SVG prototypes | 15 |
| XML validation | 15 of 15 pass |
| Minimum source font in the 720 unit viewBox | 12 |
| Scripts, raster images and external links | 0 |
| Full, phone and grayscale renders | Completed |

The formal review is `language/english/work/SVG-PROTOTYPE-REVIEW-01.md`. The implementor index is `language/english/assets/prototypes/README.md`.

The first render found clipped G01 row labels, crowded G07 step labels, an overflowing G08 example, a G12 shape over text and a G14 heading overlap. All five defects were corrected and rerendered before issue.

**Auditor verdict:** **THE ENGLISH VISUAL DESIGN LAYER IS COMPLETE AT PROTOTYPE LEVEL. SOURCE MAPPING AND PRODUCTION REMAIN OPEN. NO ENGLISH STATION IS ACCEPTED AS FINAL.**

## 9. Auditor 2 explanation method study, 4 November 2026

The user supplied the 292 page scanned file `Aman Sir English Class Notes (sscstudy.com).pdf` for a study of its explanation method. The interim study is recorded in `language/english/work/EXPLANATION-METHOD-STUDY-01.md`.

The study separates four evidence classes: the supplied 292 page file identity, inspected handwritten page images or crops, numbered mirror pages sampled by partial OCR across the span, and the later 347 page printed edition. The printed edition is used only to understand the developed classroom method. Its page ranges are not transferred to the supplied scan. The OCR sample covers mirror pages 1, 2, 16, 20, 60, 80, 100, 120, 140, 160, 180, 200, 220, 240, 260, 280 and 292. It supports a cross span method finding, not exact chapter boundaries or quotation from garbled lines.

The principal finding is a sentence first teaching routine. A short definition is followed by one ordinary sentence, role labels under the words, a Roman Hindi explanation of why each label applies, and a second sentence in which one element changes. The samples also reuse one sentence while adding a new distinction, show the same verb in transitive and intransitive use, and place wrong and right forms in minimal pairs.

The proposed adaptation for discussion is:

1. Add a short `P00 Sentence anatomy` primer before G01 without renumbering the stations.
2. Keep the existing rule, trap and application parts, but open the rule with an annotated ordinary sentence and a recognition test.
3. Build traps as one change minimal pairs and state where each test stops working.
4. Transfer the mechanism into administrative prose only after the ordinary sentence is understood.
5. Decide separately whether selected Devanagari test lines should appear outside G15.
6. Add an ENG-R1 coverage crosswalk for pronoun, noun, adjective, modal, inversion, question tag and redundancy treatment before any station change.
7. Treat the cross span method as three gears: recognition for sentence anatomy, discrimination for close form choice, and transformation for voice, narration, tags and parallelism.
8. Treat sentence strips as editable SVG prototypes to be authored and reviewed by Auditor 2. No raster image generation is required for this adaptation.

The Aman notes remain a teaching method lead only. They are not a source for book rules, examples, exercises or examination claims. A complete all page study still requires a readable workspace copy of the 292 page PDF and a page group log.

**Auditor verdict:** **INTERIM METHOD STUDY ISSUED FOR USER DISCUSSION. NO STATION DESIGN HAS BEEN AMENDED. NO PRODUCTION HTML HAS BEEN EDITED. NO ENGLISH STATION IS ACCEPTED AS FINAL.**

## 10. User direction and adoption blueprint, 4 November 2026

The user has directed that the Aman Vashishth explanation way and system be followed as the English teaching spine, that a copy of the notes be kept as the organising reference if required, and that the other books be arranged into that system with examples. The stated aim is understanding by logic, not rote memorisation.

Auditor 2 has recorded the adoption model in `language/english/work/EXPLANATION-SYSTEM-ADOPTION-01.md`. The blueprint makes the official MPPSC lock the scope authority, the Aman system the explanation authority at method level, `ENG-SRC-02` the primary verification quarry, `ENG-SRC-01` the second check, and `ENG-SRC-03` with `ENG-SRC-04` question form references only. It maps P00 and G01 to G15 by recognition, discrimination and transformation gears.

The blueprint recommends P00 Sentence anatomy before G01, an ordinary annotated sentence at the opening of G01 to G09, bounded tests with printed limits, administrative transfer after the mechanism, and an ENG-R1 coverage crosswalk before any station retitle, split or addition. It allows Hindi outside G15 only as short proofed Devanagari test lines in P00 and at first use of a test.

A readable workspace copy of the 292 page notes remains required for the page group log and scan based chapter map. The copy is for private workspace analysis and must not be committed. No implementor prompt amendment has been issued in this step.

**Auditor verdict:** **USER DIRECTION RECORDED AND ADOPTION BLUEPRINT ISSUED FOR DISCUSSION. NO PRODUCTION HTML HAS BEEN EDITED. NO IMPLEMENTOR AMENDMENT HAS BEEN ISSUED. NO ENGLISH STATION IS ACCEPTED AS FINAL.**

## 11. P00 sentence anatomy SVG prototype, 4 November 2026

Following the instruction to continue, Auditor 2 advanced the next independent design item while the readable 292 page notes copy remains outstanding. The new editable SVG is `language/english/assets/prototypes/P00-sentence-anatomy-prototype.svg`. Its formal review and required text twin are recorded in `language/english/work/P00-PROTOTYPE-REVIEW-01.md`.

The prototype uses one fresh sentence, `The young clerk is reading a letter in the library.`, to teach finite verb phrase, subject phrase and head, verb object, preposition object, phrase and clause, and the distinction between form and job. Four ordered tests carry the recognition routine: tense, subject, object and relation. A closing panel states the limit of the doer test.

The first desktop render found two labels crossing or touching their card borders. Both were shortened and the file was rerendered at 1440 by 960 px, at 390 by 260 px and in grayscale. XML parsing passes; the file has 51 text elements, a minimum declared source font of 12, unique internal IDs, and zero scripts, raster image elements, external href references, em dashes and en dashes. The phone proof remains geometrically intact but is not approved as a final phone layout. Production must split the strip, tests and distinctions into three stacked panels as specified in the P00 review.

This is an SVG prototype authored and reviewed directly by Auditor 2. No raster image generation is required. P00 itself still requires adoption, an opened ENG-R1 source row and the official scope lock before production use.

**Auditor verdict:** **P00 SENTENCE STRIP PASSES DESIGN REVIEW FOR DISCUSSION AND CONDITIONAL IMPLEMENTOR USE. THE NOTES COPY AND ALL PAGE LOG REMAIN OUTSTANDING. NO PRODUCTION HTML HAS BEEN EDITED. NO ENGLISH STATION IS ACCEPTED AS FINAL.**

## 12. Integrated Cline, Kilo, BMAD and SpecKit programme, 4 November 2026

The user directed that English be completed by Cline in two parts and through both of its working ways. Kilo will complete the remaining Economics. Auditor 2 and the user will carry image prompt and supporting work. The Chief will be notified. English and Economics will proceed under one plan, design, implementation and validation programme using BMAD and SpecKit.

Auditor 2 treats the two Cline ways as **Plan Mode before Act Mode**. An uncommitted draft that assigned English to Kilo has been superseded before publication. Kilo is removed from English implementation and assigned the whole remaining Economics programme.

### English division issued

| Lane | Scope | First action |
|---|---|---|
| Cline A | Four book openings, P00 and G01 to G09, Chapters 01 to 03 | `CLINE-A-PLAN-PROMPT-01.md` in Plan Mode |
| Cline B | G10 to G15, official lock, Chapters 04 and 05, diagnostic, question register, index and shell | `CLINE-B-PLAN-PROMPT-01.md` in Plan Mode |
| Auditor 2 | BMAD and SpecKit control, source and official gates, SVG and prompt support, human proof and acceptance | Reconcile the two Plan returns |

The controlling division is `language/english/work/COMPLETION-DIVISION-01.md`. The machine readable board is `language/english/work/COMPLETION-BOARD-01.tsv`. Separate reports are seeded at `CLINE-A-PROGRESS-01.md` and `CLINE-B-PROGRESS-01.md`.

### English SpecKit pack issued

| Artefact | Function |
|---|---|
| `language/english/speckit/00-CONSTITUTION.md` | Product, evidence, station, visual and status law |
| `language/english/speckit/01-SPECIFICATION.md` | Users, scope, station outcomes and non functional standards |
| `language/english/speckit/02-TECHNICAL-PLAN.md` | File ownership, source intake, HTML and visual architecture |
| `language/english/speckit/03-TASKS.md` | Twenty accountable tasks in six waves |
| `language/english/speckit/04-TEST-AND-REGRESSION-PLAN.md` | Unit, acceptance, negative, visual, print and regression tests |
| `language/english/speckit/USER-STORY-AND-ACCEPTANCE-LEDGER-01.tsv` | Twenty nine stories with owners, criteria, negative tests and dependencies |
| `language/english/work/speckit_ledger_check.py` | Machine checker and selftest for stories, board and crosswalk |
| `language/english/work/COVERAGE-CROSSWALK-01.tsv` | Fifteen seeded operating units awaiting opened evidence |

### Planning verdict

English planning is **execution ready, not complete**. Architecture, Aman method adoption, prototypes, source routes and the new story system are ready. Source opening, crosswalk evidence, official deposits, the Aman all page log, production Chapters 02 to 05, assessment, index and print proof remain open. G15 remains separately blocked until an official bilingual basis is deposited.

No production HTML was edited in this programme return. No Cline work has yet been received.

**Auditor verdict:** **CLINE LANE A AND LANE B ARE ISSUED. PLAN MODE COMES BEFORE ACT MODE. BMAD AND SPECKIT GOVERN EVERY RETURN. KILO IS REMOVED FROM ENGLISH. NO ENGLISH STATION IS ACCEPTED.**

## 13. Active Auditor support and Chief Architect reactivation, 4 November 2026

The Project Lead directed Auditor 2 to help Cline and Kilo during implementation, to seek Chief Architect help where authority-side material or image creation is needed, and to remind the Chief of the original Chief and Polity role in full detail.

Auditor 2 has issued `book/AUDITOR2-ACTIVE-SUPPORT-PROTOCOL-01.md`. It authorises source decisions, official gate decisions, sentence strip help, visual patches, test fixtures and patch directives while Cline works. It preserves the boundary that Auditor 2 does not directly edit production chapter HTML.

Auditor 2 has also issued `book/CHIEF-ARCHITECT-REACTIVATION-AND-SUPPORT-PROMPT-04.md`. The prompt asks the Chief to identify authority-side English and bilingual deposits, audit the Aman evidence route, confirm the Cline allocation and help with any genuinely needed context image. The detailed prompt does not revive the stale `english/` root.

Six optional English context scenes were added as draft preparation in the amended 16:9 prompt annex. They are not controlled English assets and do not replace the sixteen SVG prototypes. G15 remains blocked until the official bilingual gate closes.

**Auditor verdict:** **ACTIVE CLINE SUPPORT AND CHIEF ESCALATION ARE ISSUED. NO ENGLISH IMAGE, STATION OR OFFICIAL CLAIM IS ADVANCED BY THIS SUPPORT RETURN. NO ENGLISH STATION IS ACCEPTED.**
