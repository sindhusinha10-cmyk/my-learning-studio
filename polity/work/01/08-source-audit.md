# Audit, 24 October 2026: coverage, register and navigation

*Three questions were asked. This file answers them with measurements, not assurances.*

---

## 1. Are all the topics covered? A 100 item check

**Method.** Every feature that the source lists for each instrument was turned into a
literal check against the chapter text, after stripping the markup. The check is
deliberately literal: if the chapter says "the presidencies were subordinated", the item
"Bombay and Madras subordinated" passes; if it says nothing, the item fails. Ten items
were added for Madhya Pradesh and three for current affairs.

**Result: 99 of 100 pass.** The single apparent failure is a false negative. The item was
"Directors required to report", searched for as *report on its revenue*; the chapter says
*"must report revenue, civil and military affairs to the British government"*. The
requirement is present.

### Per instrument

| Instrument | Items checked | Result |
|---|---|---|
| Pre-1773 baseline | 8 | all present |
| Regulating Act 1773 | 7 | all present |
| Amending Act 1781 | 5 | all present |
| Pitt's India Act 1784 | 3 | all present |
| Act of 1786 | 3 | all present |
| Charter Act 1793 | 7 | all present |
| Charter Act 1813 | 5 | all present |
| Charter Act 1833 | 5 | all present |
| Charter Act 1853 | 7 | all present (two added in this pass) |
| GOI Act 1858 | 5 | all present |
| Councils Acts 1861, 1892, 1909 | 13 | all present |
| GOI Act 1919 | 11 | all present |
| GOI Act 1935 | 11 | all present |
| Independence Act 1947 | 4 | all present |
| Madhya Pradesh | 6 | all present |
| Current affairs | 3 | all present |

### Two genuine gaps found, and closed

1. **1853, local representation.** The source records that four of the six new legislative
   councillors were *appointed by the local governments* of Bengal, Madras, Bombay and Agra.
   The chapter named the four presidencies but not the appointing authority. Corrected.
2. **1853, Stage C.** The section ended at the table with no output stage. A Stage C has
   been written: legislation becomes a function; recruitment passes to examination; and the
   twenty-year term is omitted, which places the Company on notice four years before 1857.

### What is outside this chapter, and honestly so

The corpus holds 27 files, one per chapter of Laxmikanth. Chapter one draws on file 01
(pages 25 to 35) and on Table 4.4 of file 04. The remaining 25 files belong to the other
chapters of the course and are not covered here, and cannot be.

**Course level finding, measured by file size of the delivered pages:**

| Chapter | Pages size | Chapter | Pages size |
|---|---|---|---|
| 01 Historical background | **274 KB** | 15 State legislature | 26 KB |
| 02 Making of the Constitution | 70 KB | 16 Supreme Court | 21 KB |
| 05 Preamble | 51 KB | 18 Emergency | 26 KB |
| 04 Mains answer bank | 39 KB | 22 UTs and scheduled areas | 28 KB |
| 03 Elite document | 37 KB | 27 Administration | 32 KB |

Chapter one is between four and twelve times the size of every other chapter. On the
evidence of file size, **the course is one chapter deep and twenty-six chapters thin.** That
is the largest outstanding item in the project, and no amount of work on chapter one changes
it.

---

## 2. Is the writing in the right register?

**What was wrong.** The prose had 326 em dashes, used as the main punctuation of
explanation, plus 22 set phrases that read as machine drafted: *this is the page to
photograph*, *read the table in both directions*, *note carefully*, *keep your eye on*,
*hold that*, *fix it in memory as*. Three markdown artefacts had leaked into the HTML
(asterisks around a word, a backticked keyword).

**What was done.**

- All 326 em dashes removed from prose, replaced by a full stop where the following words
  began a fresh clause and by a comma where they qualified the preceding one. The SVG
  labels were left alone, since they are set in a fixed box.
- The 22 phrases replaced with the plain equivalent. *Note carefully what that phrase does
  not mean* became *the phrase requires care*. *Hold that* became *the point returns later*.
- Markdown artefacts repaired.
- The rules are written down in `polity/STYLE.md`, with the prohibitions, the tested
  sentence patterns and before and after examples, so that Part 2 onwards is written in the
  same hand.

**Two checks now run mechanically:**

```
grep -c " - " polity/book/src/*.html          # 0 in prose
grep -n "\*[a-zA-Z]" polity/book/src/*.html  # no output
```

**What still reads as drafted.** The apparatus sections (§1.21 to §1.27) were written in
list form and remain list heavy. They are reference material rather than prose, and are
acceptable in that form, but §1.22, the model answer, will be rewritten in the answer
register when Part 4 is revised.

---

## 3. The left navigation

**What was wrong.** Three defects, all visible on the page.

1. **No grouping.** Twenty-seven flat links, so the reader could not tell where Part 1
   ended and Part 2 began.
2. **Wrong label for §1.10.** The numbering pattern used to strip the section number also
   stripped the year from *1857 and the Government of India Act, 1858*, leaving the link
   reading *"and the Government of India Act, 1858: the Crown takes over"*.
3. **Long labels.** Full chapter headings of nine or ten words wrapped across three lines,
   which made the list unreadable at a glance.

**What was done.**

- Six labelled groups: Part 1 Company rule 1773 to 1793; Part 2 Charter Acts 1813 to 1853;
  Part 3 Crown rule 1858 to 1932; Part 4 1935 to 1947; The Republic; Revision and apparatus.
- Short labels supplied per section through a `data-nav` attribute, and the number taken
  from the section marker rather than stripped by pattern, which fixes §1.10.
- The number now sits in a fixed-width column, the link is a single line, and the group
  heading carries a rule above it.

The change is in `tools/build_polity.py` and in `polity/assets/notes.css`, so every chapter
gets it, not just this one.

---

## 4. Outstanding, in order

1. Parts 2, 3 and 4 at the density of Part 1.
2. The Crown rule grid, 1858 to 1935.
3. Tables for the Simon Commission and the Award of 1932; a dated record for 1892.
4. Fifteen cues, of which six exist.
5. The remaining 26 chapters.
6. Madhya Pradesh current affairs, pending verified state data.
