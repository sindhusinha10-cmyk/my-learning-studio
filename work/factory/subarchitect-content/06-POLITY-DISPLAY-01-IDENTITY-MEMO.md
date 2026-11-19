# Polity Display 01 Duplicate Identity Memo

Status: `SINGLE_MEASUREMENT`, recommendation `PROPOSED`
Deliverable: B of the Content and Research workstream
Owner: Sub-Architect for Content and Research
Date: 2026-11-18 (IST)
Basis: local HEAD `0ffc7bf3f2a118628b56f22e9a2dc50c2347442d`
Independent second measurement: `NOT_RUN`. The dispatch to a Polity Lead failed on orchestrator capacity, so this memo is one agent's measurements and has no independent confirmation. See `01-TEAM.md` section 7.

This memo does not declare a canonical family. It recommends one as `PROPOSED`. Only the owner can decide, under `D6`.

## 1. Files measured

All five are tracked in git at local HEAD, confirmed with `git ls-files polity/book/src`.

| Label in this memo | Path | Bytes | SHA-256 |
|---|---|---:|---|
| A1 | `polity/book/src/01a-trading-company.html` | 26,036 | `2b1e29c53ed0dda09659d18ee3b85358e7e6464e9f60d332bdbc54256ecb7e53` |
| A2 | `polity/book/src/01b-company-rule.html` | 267,533 | `9e0d0c90dd9b9209f9df819ca6093fce69d97a989732c9c0c42868cab9a73ffd` |
| A3 | `polity/book/src/01c-crown-and-transfer.html` | 499,063 | `9ca54a00c63bd5fe8b285ad8b5e7a288ebca5ae402bc8fa8b305cae1ecfe6280` |
| B1 | `polity/book/src/01a-historical-background.html` | 123,607 | `852cfdde2619ea6e6e8bfbbeda7cd4ef46b72e0636ce23b05fa1e74c3a8c0496` |
| B2 | `polity/book/src/01b-crown-rule.html` | 273,295 | `f6dda6fe3ffe94b69fd18ce9c8ab4dea094102435f72d96cc6207f9aa44f9622` |

`A` is the three file family named by `INV-POL-01`. `B` is the two file family that the inventory does not name.

## 2. Method

Python 3 with `hashlib`, `re`, and `itertools`, run against the working tree.

1. Read bytes, hash with SHA-256, and decode as UTF-8. All five decode as UTF-8 without error.
2. Strip `script`, `style`, and all tags, then normalise whitespace to produce visible text.
3. Tokenise visible text to lowercase alphanumeric words, apostrophes retained.
4. Build the set of 8 word shingles for each file and compute pairwise Jaccard and both containment ratios.
5. Extract `h1` to `h4` text, and for `h1` and `h2` also strip the leading numeric prefix for title matching.
6. Count structural features: `title` element, `style` blocks, `@media print`, `svg`, class `visual-twin`, `p`, `li`, `table`, U+2014, U+2013, and non ASCII characters.

Limits of the method: shingles measure textual repetition, not meaning. A high containment ratio shows that one file's word sequences largely reappear in the other. It does not show which file came first, which is better, or which is correct.

## 3. Size and structure

| File | Words | Paragraphs | List items | Tables | SVG | h1 | h2 | h3 | h4 | Total headings |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A1 | 3,541 | 72 | 33 | 5 | 0 | 1 | 2 | 8 | 2 | 13 |
| A2 | 16,652 | 255 | 194 | 20 | 6 | 1 | 11 | 24 | 5 | 41 |
| A3 | 55,187 | 989 | 595 | 77 | 2 | 1 | 29 | 108 | 33 | 171 |
| B1 | 15,949 | 190 | 77 | 15 | 0 | 1 | 10 | 31 | 7 | 49 |
| B2 | 36,543 | 340 | 128 | 41 | 0 | 1 | 29 | 70 | 7 | 107 |

Two observations follow immediately from the byte and word columns.

1. B1 is 123,607 bytes for 15,949 words, which is about 7.7 bytes per word. A2 is 267,533 bytes for 16,652 words, which is about 16.1 bytes per word. The two carry almost the same word count but B1 carries roughly half the markup. They are the same body in two markup builds, not two different chapters.
2. A3 carries 55,187 words, which is more than A1, A2, B1, and B2 combined for the Company period. Part 3 of the three file family is by far the largest surface.

## 4. Pairwise textual overlap

8 word shingles. `J` is Jaccard. `contA` is the fraction of the first file's shingles found in the second. `contB` is the reverse.

| Pair | J | contA | contB | Shared shingles |
|---|---:|---:|---:|---:|
| A2 and B1 | 0.291 | 0.449 | 0.454 | 7,206 |
| A3 and B2 | 0.440 | 0.512 | 0.758 | 27,466 |
| A1 and B1 | 0.039 | 0.217 | 0.046 | 728 |
| A2 and A3 | 0.006 | 0.025 | 0.007 | 395 |
| A1 and A2 | 0.014 | 0.080 | 0.017 | 267 |
| A1 and A3 | 0.005 | 0.087 | 0.005 | 291 |
| A3 and B1 | 0.012 | 0.016 | 0.053 | 846 |
| B1 and B2 | 0.002 | 0.005 | 0.002 | 85 |
| A2 and B2 | 0.001 | 0.003 | 0.002 | 56 |
| A1 and B2 | 0.000 | 0.000 | 0.000 | 1 |

Reading of the table:

1. A3 and B2 are the same material in two numbering schemes. 75.8 percent of B2's word sequences appear inside A3.
2. A2 and B1 are the same material in two markup builds and two numbering schemes. Roughly 45 percent of each reappears in the other.
3. A1 is almost unique. It is not contained in B1 beyond 21.7 percent, and it shares one shingle out of the whole file with B2. A1 has no counterpart in the two file family.
4. Cross family overlap is near zero everywhere else, which means the `A` family and the `B` family are not two halves of one document. Each family attempts the whole Display 01 range.

## 5. Section inventory and numbering

### 5.1 The A family numbers continuously

| File | h2 section numbers as written | Count | Range |
|---|---|---:|---|
| A1 | 1.1, 1.2 | 2 | 1.1 to 1.2 |
| A2 | 1.3 to 1.13 | 11 | 1.3 to 1.13 |
| A3 | 1.14 to 1.42 | 29 | 1.14 to 1.42 |

The three files together form a single unbroken run from 1.1 to 1.42 with no gap and no repeated number. Each file carries one `h1` that names its part:

1. A1: `A Licence Becomes a Power`.
2. A2: `A Power Becomes a Government`.
3. A3: `A Government Becomes a Constitution`.

### 5.2 The B family collides with itself

| Collision | B1 content at that number | B2 content at that number |
|---|---|---|
| 1.10 | `The Charter Act of 1813: the monopoly sold for a clause` | `1857 and the Government of India Act, 1858: the Crown takes over` |
| 1.11 | `The Charter Act of 1833: one government, one law-maker` | `The Indian Councils Act of 1861: the first Indian in the room` |
| 1.12 | `The Charter Act of 1853: legislation becomes a function` | `The Indian Councils Act of 1892: functions without power` |

Three numbers carry two different chapters at once inside one family. A reader who follows a section number across the two files arrives at the wrong content.

### 5.3 The B family also has a gap and a mixed numbering style

1. B2 has no section 1.27. Its run jumps from 1.26 to 1.28.
2. B2 mixes plain and letter suffixed numbers in one sequence: 1.9B, 1.10, 1.10B, 1.11, 1.12, 1.12B, 1.12C, 1.12D, 1.13, and later 1.18B, 1.18C, 1.19, 1.19A.
3. B1 also has a structural defect: its `h2` section 1.0 appears before its only `h1`. The document begins with a section, then a chapter title.

### 5.4 Section title overlap, number stripped

| Comparison | Sections in first | Sections in second | Identical titles | Only in first | Only in second |
|---|---:|---:|---:|---:|---:|
| A3 against B2 | 29 | 29 | 18 | 11 | 11 |
| A2 against B1 | 11 | 10 | 7 | 4 | 3 |

The eleven titles that exist only in A3:

1. `The map for this part, folded into the opening`
2. `The first budget, 1860: the purse becomes a lever of control`
3. `The ladder of self-government and the demand audit, 1885 to 1947`
4. `What was demanded, 1885 to 1947, and what came back`
5. `Category by category: ninety two years, six running accounts`
6. `The graft: how one statute's machinery is carried into another (Articles 372 and 395)`
7. `Current affairs: two windows, 2020 to 2024 and 2024 to today`
8. `Six sketches, forty five seconds each`
9. `Revision: fifteen verdicts, fifteen dates, three passes`
10. `Coverage: every statute in this chapter, and the section that uses it`
11. `The map for revision: eight stages, fifteen statutes, twelve numbers`

The eleven titles that exist only in B2:

1. `The map for this half, in two pages`
2. `The first budget, 1860: the purse becomes an instrument`
3. `The demand ledger, 1885 to 1947: what was asked, and what came back`
4. `Category by category: ninety two years, six ledgers`
5. `The graft: Article 372, Article 395, and the charge of copying`
6. `Mains: the model answer`
7. `The live edge: two windows of current affairs`
8. `The exam hall: forty prelims items, twelve mains questions, and the keys`
9. `The memory hall: fifteen sentences, fifteen dates, three passes`
10. `Coverage: what this chapter uses, and where it lands`
11. `The map: eight rungs, fifteen instruments, twelve numbers`

Most of these are renamed twins of each other. Two are genuinely different in kind: B2 has a `Mains: the model answer` section and an `The exam hall` question bank section, and A3 has a `Six sketches` section and a dedicated `Coverage` section. So neither file is a strict superset of the other even where they are clearly the same chapter.

The three Company period titles that exist only in A2 are `The diwani, 1765`, `The starting point, 1772`, and `The Acts ladder`. The three that exist only in B1 are `How the British arrived, 1600 to 1765`, `The baseline, 1600 to 1772`, and the comparison section under a different subtitle. These are the same sections under a different cut.

## 6. Structural readiness

| File | `title` element | `style` block | `@media print` | `visual-twin` | SVG | U+2014 | U+2013 | Tables |
|---|---|---|---|---|---|---|---|---|
| A1 | none | 0 | no | 0 | 0 | 0 | 0 | 5 |
| A2 | none | 0 | no | 0 | 6 | 0 | 0 | 20 |
| A3 | none | 0 | no | 0 | 2 | 0 | 0 | 77 |
| B1 | none | 0 | no | 0 | 0 | 0 | 0 | 15 |
| B2 | none | 0 | no | 0 | 0 | 0 | 0 | 41 |

Every one of the five is a content fragment, not a page. None has a document title, a stylesheet, a print rule, or an accessible twin. This matters for the canonical decision: whichever family is chosen, no existing file can be treated as a print ready surface, so the choice is about content ownership, not about which file can ship.

Non ASCII characters present: typographic apostrophe U+2019, middle dot U+00B7, double dagger U+2021, white heavy check mark U+2705, section sign U+00A7, and Devanagari text. The check mark glyph is used as a marker in three of the five files. That is a visual only encoding with no adjacent text equivalent, and it is a print and accessibility concern for whoever owns the chosen family.

Zero em dashes and zero en dashes were found in all five files.

## 7. Recommendation

`PROPOSED`, subject to owner decision `D6`, and to a second measurement that could not be obtained in this session.

Recommended canonical family: the three file family.

1. `polity/book/src/01a-trading-company.html`
2. `polity/book/src/01b-company-rule.html`
3. `polity/book/src/01c-crown-and-transfer.html`

Reasons, in order of weight:

1. It is the family the inventory already names in `INV-POL-01`, so adopting it needs the fewest record changes.
2. Its numbering is continuous from 1.1 to 1.42 with no collision and no gap, which the two file family cannot offer.
3. It carries the larger body of content, including two SVG figures where the two file family has none.
4. Its Part 3 covers the post 1858 institutional line in more sections, which is the Polity half of the 1858 boundary question.

Conditions attached to the recommendation:

1. Do not delete the two file family on the strength of this memo. There is no independent second measurement, and neither family is a strict superset.
2. Before any retirement, run a merge pass that extracts the two B2 sections with no A3 twin, `Mains: the model answer` and `The exam hall`, and checks whether A3 already covers that ground under a different heading. Record the outcome either way.
3. Record the B1 section `How the British arrived, 1600 to 1765` against A1 section 1.1, `How the British arrived, 1600 to 1757`. The date range differs between the two, and one of them is wrong. This memo does not decide which.
4. Treat every file in both families as `DRAFT_SURFACE_NOT_PAGE_READY`, because none carries a title, style, print rule, or twin.

## 8. What this measurement does not establish

1. It does not establish which file is canonical. That is owner authority.
2. It does not establish which file is newer, or which derives from which. Shingle containment shows direction of sharing only weakly, and this memo does not assert a direction.
3. It does not establish that any content in any file is correct, sourced, or safe to teach.
4. It does not establish any page, section, or quotation from any cited Act.
5. It does not establish editorial intent. The renumbering could be a revision, a fork by a different agent, or an export artefact.
6. It does not establish rights. All five files are project-internal drafts of unknown provenance.
7. It does not establish that the remaining Polity displays follow the same pattern. That is `NOT_RUN`.
8. It does not carry an independent second measurement. The Polity Lead dispatch returned no task ID.

## 9. What the owner must supply

1. Decision `D6`: which family is canonical, and whether a merge pass runs first.
2. A ruling on the `1600 to 1765` against `1600 to 1757` range difference.
3. Permission for a second measurement pass, from a different agent, on the same five files, so that this memo stops being a single measurement.

Until then, no Display 01 authoring may cite this memo as an identity decision.
