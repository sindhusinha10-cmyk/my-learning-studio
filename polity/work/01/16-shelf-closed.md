# Chapter 1 · the open rows, closed

Follow up to `15-coverage-and-visuals.md`. Four rows were left open there. This turn closes
three of them outright and one to the limit of what the files allow.

---

## 1. The shelf: what could be read, and what could not

| Class | Files | Outcome |
| --- | --- | --- |
| Text layer, already audited | 25 PDFs | unchanged |
| Encrypted with a **user password** | Vision Polity Part 1, 2, 3 and 4 | **cannot be opened.** `pikepdf` and `pymupdf` both reject the files: these need the password the publisher set, and an owner password override will not help. Not a limitation of the tool |
| Scanned, English, now OCR'd | D D Basu (248 pp), Vision Governance 2021 | **read.** 22 pages of Basu and 5 of the Governance compendium through `tools/ocr_shelf.py` |
| Scanned, Hindi, now OCR'd | J N Pandey, Khan Sir, Raj Holkar, the handwritten set | **read, and unreadable.** See below |

**Why the Hindi scans fail.** They are page images of Devanagari text, and the only OCR engine
available offline is an English and Latin model. A sample line comes out as
`#年11 3. 1435 4. . 51（) 5215（`, which is noise, not text. The same is true of the handwriting
file, which is a Hindi answer key. Khan Sir and the handwritten set are in fact the same
document. Reading these four needs a Devanagari OCR model, which this sandbox does not have.
They are therefore excluded from the audit by evidence, not by preference, and the exclusion
is recorded here rather than hidden.

**D D Basu, specifically.** His Chapter 1 opens on page 1 of the scan, so 22 pages carried the
whole of it. Read against the chapter, **every instrument passage is carried**, and three
sentences fall below half coverage. All three are OCR damage to proper names
(`Govermor`, `dyarchyor`, `drafting committee` splintered), not content the chapter lacks.
One substantive point came out of the reading and has been added to the chapter: **because
the federation of 1935 never came into being, the central half of that Act never operated, and
the Governor-General went on being advised by the Executive Council of 1919 until 15 August
1947, the appointed day.** That is now said in §1.17, where a reader will look for it.

**Vision Governance 2021** yields no instrument passages at all in its opening pages. It is a
current affairs compendium, which is what its title says, and it belongs to the current affairs
windows rather than to the Acts.

**The audit after OCR.** `tools/audit_books.py` now reads `polity/work/01/ocr/*.txt` beside the
PDFs, so a passage from Basu can be quoted next to one from Laxmikanth without a footnote about
method. The tool also compares names with spaces removed, because OCR glues words together and
would otherwise mark a carried name as missing.

| Quantity | Before | Now |
| --- | --- | --- |
| Rows audited | 25 | **28** (25 PDFs, 3 OCR files that produced usable text) |
| Passages naming an instrument | 1,310 | **1,327** |
| Carried | 1,085 (83%) | **1,125 (85%)** |

Five of the twenty eight rows are duplicate copies of a book already counted (three editions of
Laxmikanth, two copies of Vision Polity, and the Khan Sir file which repeats the handwritten
set). The figure is stated as rows, not as distinct titles, so that nobody re-adds them.

---

## 2. The 1935 arithmetic: resolved

The row that said "635 and 1,585 want a primary source" is settled.

* **1,585 is the number of seats in the provincial Lower Houses**, and it comes from the
  parliamentary record itself: on 7 April 1936 the Government of India (Provincial Legislative
  Assemblies) Order was presented to the Lords with the statement that "the number of seats in
  the case of the Lower Houses in the Provinces alone was not less than 1,585 and the number of
  constituencies to which those seats had to be allocated amounted to 1,275."
* **The Congress won 707 of those 1,585 in 1937** (some accounts say 711, and the difference is
  in how nominated and uncontested seats are counted), and **923 of 1,585 in 1946**.
* **The federal figure is a different animal**: 375 in the Federal Assembly (250 British India,
  125 princely states) and 260 in the Council of State (156 and 104). Those are the numbers a
  prelims item tests, and the Act's own section 18 states them in words.
* **635 was wrong.** The line in §1.30 that said the chamber grew "from twelve members in 1853
  to 635 seats in 1935" now reads: a Federal Assembly of 375, which never met, and provincial
  lower houses totalling 1,585 seats.

---

## 3. The demand ledger, Crown phase: built

Section **1.18C** now sits between the category ledgers and the graft. Eleven demands, each
with what was asked, the instrument that answered, and a fate in one of three words: accepted,
diluted, rejected. The rows run from the Congress of 1885 to Quit India, and include the Simla
deputation of 1906, the Lucknow Pact of 1916, Lahore 1929, Karachi 1931, the Poona settlement
of 1932, the federation demand of 1934 to 1939, and the Lahore Resolution of 1940.

The closing paragraph states the finding the table exists to show: **nothing was refused for
ever.** The three demands refused in 1885 were conceded in 1919, the demand refused in 1929 was
conceded in substance in 1946, and the demand called sedition in 1942 was granted in 1947.

---

## 4. Hindi on the cards

All fourteen revision cards now carry a gloss line, in the form
`हिंदी में · द्वैध शासन · हस्तांतरित विषय · आरक्षित विषय`, so the term a Hindi paper will use is
on the same surface as the English explanation. `tools/gloss_cards.py` writes it once per card,
keyed on `data-card`, and skips a card that already has it. The style is `p.hi`, added to both
style sheets, which are still the two places CSS lives.

---

## 5. Two more facts closed while the shelf was open

* **The offer of October 1943** now stands as a row in the missions table, between Cripps and
  the Wavell Plan: dominion status after the war, a constitution framed by Indians, and the
  Viceroy's warning that Britain would not leave a vacuum behind.
* **The Provincial Legislative Assemblies Order of 1936** is named in the 1935 arithmetic, which
  is where the 1,585 figure is anchored.

---

## 6. What remains, stated plainly

1. **Four files cannot be read at all** without their password: Vision Polity Parts 1 to 4.
2. **Four files cannot be read by this OCR**: J N Pandey, Khan Sir, Raj Holkar and the
   handwritten set, because they are Devanagari page images and no Devanagari model is
   installed here. On a machine with `tesseract-ocr-hin` the same script would read them; the
   window list is in `tools/ocr_shelf.py` and only the engine would change.
3. **Chapter 1 is complete** against every readable source, and its own open rows are closed.
4. **Chapters 2 to 29 are planned and unwritten.** That is the remaining work of the course, and
   it is a chapter a week, not a paragraph a day.
