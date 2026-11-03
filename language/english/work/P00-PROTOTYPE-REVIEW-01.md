# General English: P00 Sentence Anatomy Prototype Review 01

**Status:** Auditor 2 design review for a discussion prototype. This review does not add P00 to the production book and does not accept any English station.

**Prototype:** `language/english/assets/prototypes/P00-sentence-anatomy-prototype.svg`

**Method authority:** `language/english/work/EXPLANATION-SYSTEM-ADOPTION-01.md`

**Date:** 4 November 2026.

## 1. Purpose

The prototype gives the proposed `P00 Sentence anatomy` primer one reusable sentence strip. It is designed to establish the metalanguage that G01 to G04 already require: finite verb, subject, subject head, verb object, preposition object, phrase and clause.

The figure uses one fresh ordinary sentence:

> The young clerk is reading a letter in the library.

The sentence and wording are original to this prototype. The Aman notes supply only the method finding recorded in the adoption blueprint: inspect one sentence, label the job of each part, ask a recognition question, and state the boundary of the test. No sentence, Hindi line, exercise or page design has been copied from those notes.

## 2. Teaching outcomes carried by the figure

| Outcome | Figure treatment | Learner test |
|---|---|---|
| Find the finite verb | `is` is marked finite and `reading` is marked main verb; the pair is bracketed as the finite verb phrase | What carries tense? |
| Find the subject and its head | `The young clerk` is bracketed as the subject phrase and `clerk` receives the head marker and stronger border | Who is reading? |
| Find the verb object | `a letter` is bracketed as the verb object | Reading what? |
| Separate the preposition object | `in the library` is bracketed as the preposition phrase and `the library` is marked as the object of `in` | Reading where? Which noun phrase follows `in`? |
| Separate clause from phrase | The whole sentence is identified as a clause; `in the library` is identified as a phrase | Does the unit contain a subject with a finite verb? |
| Separate form from job | In `Reading improves the draft.`, `Reading` is identified as the subject | What job is the form doing in this sentence? |
| State a test boundary | The closing panel states that the doer test has a limit | Could this subject receive the action instead? |

## 3. Required text twin

When the implementor uses this prototype, the production station must carry the following relations in an HTML table or equivalent text. The SVG must not be the only carrier of the explanation.

| Sentence part | Label | Reason |
|---|---|---|
| `The young clerk` | Subject phrase | It answers the question who is reading. |
| `clerk` | Head of the subject phrase | The phrase is built around this noun. |
| `is` | Finite auxiliary verb | It carries present tense and agrees with the singular subject. |
| `reading` | Main verb, present participle form | It supplies the main action and combines with `is`. |
| `is reading` | Finite verb phrase | The auxiliary makes the verb phrase finite in this clause. |
| `a letter` | Object of the verb | It answers the question reading what. |
| `in` | Preposition | It introduces a place relation. |
| `the library` | Object of the preposition `in` | It is the noun phrase governed by `in`. |
| `in the library` | Preposition phrase | It answers the question reading where and contains no finite verb. |
| `The young clerk is reading a letter in the library.` | Clause | It contains a subject and a finite verb phrase and can stand as a complete sentence. |
| `Reading` in `Reading improves the draft.` | Subject | The same verb form is doing a noun like subject job in that sentence. |

The text twin also prevents three common misreadings:

1. `library` is not the object of `reading`; it belongs inside the noun phrase governed by `in`.
2. `reading` alone is not marked as finite; `is` carries finiteness for the verb phrase.
3. `clerk`, not the nearest following verb form or a modifier, is the head of the subject phrase.

## 4. Annotation grammar

The prototype establishes a label order that later sentence strips should preserve:

1. Word tokens stay in sentence order on one baseline.
2. Small labels over a token identify a local property: head, finite form, main verb or object of a named preposition.
3. Brackets under token groups identify phrases and sentence jobs.
4. Numbered question cards follow the recommended solving order: tense, subject, object, relation.
5. Closing panels state the contrast and the boundary after the main sentence has been understood.
6. Borders, bracket shape, numbering and text labels carry the distinctions. Colour supports the grouping but is not the only signal.

## 5. Render review and corrections

The first desktop render found two text defects:

| Defect | Correction |
|---|---|
| `reading gives the action` crossed both sides of the first question card | Reset as `reading = main verb` |
| `Doer is an entry test only.` touched both sides of the boundary panel | Reset as `Doer test has a limit.` |

The corrected file was rerendered at desktop and phone sizes and converted to grayscale.

| Proof | Result |
|---|---|
| Desktop render, 1440 by 960 px | Pass. All tokens, brackets and cards remain inside their borders. |
| Phone render, 390 by 260 px | Geometry remains intact with no clipping or overlap, but the full figure is not approved as a final phone layout because the 12 unit labels become too small when the 720 unit figure is scaled down. |
| Grayscale render | Pass. Tokens, brackets, numbered order and panel headings remain intelligible without colour. |
| First render defects | Both corrected and checked in the rerender. |

## 6. Mechanical checks

| Check | Result |
|---|---:|
| XML parse | Pass |
| Declared size and viewBox | 720 by 480 |
| Text elements | 51 |
| Declared source font sizes | 12, 14, 17 and 20 |
| Minimum source font size | 12 |
| Accessibility metadata | One `title`, one `desc`, `role="img"` and `aria-labelledby="p00-title p00-desc"` |
| Internal IDs | 3, all unique |
| Scripts | 0 |
| Raster `image` elements | 0 |
| External `href` references | 0 |
| Em dashes and en dashes | 0 |

This is an **SVG item**. Auditor 2 authored the prototype directly as editable SVG. No raster image generation is required, and the implementor must not send it to an image generator.

## 7. Required phone production layout

The standalone SVG carries `data-phone-layout="SPLIT_INTO_STRIP_TESTS_AND_DISTINCTIONS"`. At phone width, the implementor must rebuild it as three stacked native HTML or inline SVG panels:

1. **Sentence strip panel:** place the four token groups on separate lines in sentence order: `The young clerk`, `is reading`, `a letter`, and `in the library`. Keep each bracket and job label with its group.
2. **Question panel:** place the four tests in a two by two grid or a vertical sequence. Keep the order tense, subject, object, relation.
3. **Distinction panel:** stack `Clause or phrase`, `Form or job`, and `Test boundary` in that order.

No phone label may fall below the production font floor. The HTML text twin remains available in normal reading order.

## 8. Source and adoption conditions

The prototype may move into production only if all of these conditions close:

1. The user adopts `P00 Sentence anatomy` as a primer before G01 without renumbering G01 to G15.
2. ENG-R1 adds a P00 row to the station source map and actually opens the assigned `ENG-SRC-02` locators and the second source check.
3. Terminology is checked against the opened source pages before any served source note is written. In particular, the production wording should keep the distinction between the finite auxiliary `is` and the whole finite verb phrase `is reading` exact.
4. The official MPPSC lock remains the scope authority. The prototype does not prove MPPSC priority.
5. Any Devanagari test line added later is short, purposeful and human proofed. The present prototype makes no Hindi wording claim.
6. The implementor preserves the text twin, caption, reading order and phone split. `data-prototype-status` may be removed only after the figure is placed and proofed in production.
7. No coaching name, channel handle or teacher brand appears on the served page.

## 9. Auditor verdict

**P00 PROTOTYPE PASSES DESIGN REVIEW FOR DISCUSSION AND CONDITIONAL IMPLEMENTOR USE.**

The verdict covers the sentence strip design and its text twin only. P00 has not been inserted into the book, no production HTML has been edited, source opening remains incomplete, and no English station is accepted as final.
