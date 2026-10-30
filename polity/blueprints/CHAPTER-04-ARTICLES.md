# Chapter 04, the article by article chapter: the blueprint

**Planner, 31 October 2026. Display 04, the one vacant number, between chapter 03 and the Preamble.**
**Built on `polity/research/ARTICLE-LEDGER-01.tsv`, 503 rows, generated from the official text.**
**Status: proposed. Nothing here is built. The research items are R-41 and R-42.**

## 1. The decision, and why 04 and not 29

**The book has a vacant display number, 04.** Chapters 01, 02 and 03 run, then 05 is the Preamble. **The article map belongs exactly there:** a reader finishes how the document was written, meets the whole skeleton, and then reads the Preamble, which makes sense once you know what the skeleton is.

**Taking 04 costs no renumbering.** Twenty five built pages keep their numbers. Display 27 stays the prelims bank and display 28 the mains lab, so the standing rule that question material goes last is untouched. **The book becomes 29 display chapters, not 28.**

## 2. The ledger this chapter is built on

| | |
|---|---:|
| Rows in the ledger | **503** |
| Plain numbered Articles, 1 to 395 | **395** |
| Articles carrying a letter, 2A to 394A | **108** |
| In force | **470** |
| Spent, repealed or omitted | **31** |
| Touched by at least one amendment | **168** |
| Absent from the transcript, added by hand | **2**, Articles 315 and 316 |

**Two findings from building it, both worth printing in the chapter's own notes.**

1. **The archive's Part XIV jumps from Article 314 to Article 317.** Articles **315 and 316**, the Public Service Commissions, are missing from that transcript. They are in force and they are examinable. **They are in the ledger marked `transcript gap` and they must be read from the printed Constitution before either is written into a page.** That is research item R-41.
2. **Articles 232, 238, 260 and 379 to 391 are spent**, repealed by the Constitution (Seventh Amendment) Act, 1956. **The dot map prints them hollow**, so a reader who counts sees 395 dots and not an unexplained hole.

**The ledger carries nine columns:** article, heading, category, purpose, part, chapter, status, words of text, and the amendments that touched it. **The heading column is quoted from the Constitution, never paraphrased.** That is the rule that keeps 503 entries honest.

## 3. The eleven purposes

**Eleven colours, not 395 numbers. This is the learnable layer the publisher asked for.**

| Code | Purpose | Articles | Range |
|---|---|---:|---|
| **A** | The Union and its territory | 5 | 1 to 4 |
| **B** | Citizenship | 7 | 5 to 11 |
| **C** | Rights and duties | 51 | 12 to 51 |
| **D** | The Union: executive, Parliament, courts | 104 | 52 to 151 |
| **E** | The States and local government | 146 | 152 to 243 |
| **F** | Union territories, scheduled areas, inter state | 24 | 244 to 263 |
| **G** | Property, contracts, services, tribunals | 68 | 264 to 323 |
| **H** | Elections and representation | 26 | 324 to 342 |
| **I** | Language | 11 | 343 to 351 |
| **J** | Emergencies | 10 | 352 to 360 |
| **K** | Protection, amendment, temporary and special provisions | 51 | 361 to 395 |

**The count is the teaching.** A reader who remembers **146, 104, 68, 51** has remembered that the Constitution spends most of itself on the States and the Union, on property and services, and on rights. **That is a fact no summary table in any coaching volume prints**, and it is arithmetic from the ledger.

## 4. The plates

**Eight plates. The first is the one the publisher described as "the dot".**

### 4.1 The dot map, built

`polity/audit/prototypes/article-dotmap.svg`, generated, 980 wide.

- **One dot per Article, 20 to a row, numbered exactly as the text numbers them, coloured by the eleven purposes, hollow where the Article is spent.**
- **395 dots, 108 lettered Articles as chips under the grid**, each named, because a label like 243ZG cannot sit inside a 45 pixel cell.
- **The key carries the words, not only the colours**, per the sixth slot of the self containment standard.
- **Number size is 11 pixels in a 980 viewBox at a 980 display**, which is the floor, and every dot is 26 pixels across, so the plate passes the render gate by construction.

### 4.2 The seven part plates

One per page, each a strip of that page's Articles, drawn as a bar where **length is the Article's own word count from the ledger** and **colour is the purpose**. **A long bar is a long Article**, and Article 368 at 342 words against Article 5 at 40 is visible at a glance. The key names the five longest and the five shortest on that page.

**Every plate carries context in words, not shape alone:** what this group of Articles was arguing about, who wrote it that way, and what it produced. That is the standing rule and it applies here more than anywhere.

## 5. The seven pages and their stations

**Thirty one stations, at most twenty Articles in a station, so no station breaches the 650 word rule.** Each station: the story sentence, then the entries, then the pattern drill.

| Page | Stations | Articles | What the page does |
|---|---|---:|---|
| **04a `s4a`** | 3 | all | the dot map; the eleven purposes and their counts; how to use the chapter and the ledger |
| **04b `s4b`** | 5 | 1 to 51 | foundations, citizenship, rights, duties, and the 44th and 86th Amendments that changed the last two |
| **04c `s4c`** | 6 | 52 to 151 | the Union: President, Council, Parliament, courts, CAG, services |
| **04d `s4d`** | 7 | 152 to 243ZT | the States, the Governor, the Assemblies, the courts, the panchayats, the municipalities, the cooperatives |
| **04e `s4e`** | 4 | 244 to 323B | scheduled areas, inter state, property, services, tribunals |
| **04f `s4f`** | 3 | 324 to 360 | elections, representation, language, emergency |
| **04g `s4g`** | 3 | 361 to 395 | protection of the President and Governors, amendment, transitional, repeal, and the three ledgers |

**No station carries more than twenty Articles**, because the entry template is 55 words and twenty entries is 1,100 words, which already needs splitting. **Where a station would exceed 650 words it splits, and the report names what moved.**

## 6. The entry template, and it is fixed

**Every Article gets exactly these six lines, in this order, and no Article gets a seventh.**

1. **The number and the official heading, quoted** from the ledger, never paraphrased. `335. Claims of Scheduled Castes and Scheduled Tribes to services and posts.`
2. **What it does, one sentence, plain words.** No clause quoted.
3. **Why it is there, one clause**, naming the mischief it answers.
4. **What changed**, from the ledger's amendment column, or `unchanged since 1950`.
5. **The case that reads it**, one line, only where a case actually construes the Article. **No case is invented to fill the slot.**
6. **Where it is explained in depth**, a chapter and station id. **This is the rule that stops the chapter repeating the book.**

**In brackets after the heading where it applies: the examination hook and the State case.** One per Article at most.

**A worked entry, for Article 335, which is one of the 67 the register found missing:**

> **335. Claims of Scheduled Castes and Scheduled Tribes to services and posts.** The State must consider the claims of Scheduled Castes and Scheduled Tribes when making appointments, while keeping efficiency of administration in view. It is there because Article 16(4) allowed reservation but said nothing about how much, and the drafters wanted a ceiling written into the text. Amended by the 82nd Amendment, 2000, which added the words about relaxation of qualifying marks. Read in *Jarnail Singh*, 2018. Explained in depth at `08b`, station on equality and reservation.

**Eighty eight words, six lines, one case, one cross reference, no repetition.**

## 7. The three ledgers, at the back of 04g

**These turn the chapter from a glossary into an instrument.**

| Ledger | Rows | What it gives a candidate |
|---|---:|---|
| **The case ledger** | about 120 | case, Article it reads, the one line holding, the year, and the station that explains it |
| **The amendment ledger** | 106 | number, year, and the Articles it touched, generated from the same amendments table the ledger used |
| **The reverse index** | about 120 | topic to Article: "recall of judges", "office of profit", "money bill", and the Article to read |

**The reverse index is the one that answers a prelims question in eight seconds**, and no other chapter in the book carries it.

## 8. The learning devices, and there are five

1. **The dot.** 395 dots, eleven colours, four counts to remember: 146, 104, 68, 51.
2. **The eleven sentences.** One sentence per purpose, naming its Articles, printed once at `s4a-2` and repeated in the chapter's opening and its close. **A reader who learns eleven sentences can reconstruct the document's shape.**
3. **The story spine.** Every page opens with ninety words on the argument that produced that group: why property needed five Articles and two amendments to remove, why the States got more text than the Union.
4. **The bar strip.** A long bar is a long Article, so effort is visible.
5. **The state dot.** The State's own case sits in the entry it touches: the Bhopal and Sagar treaties at A, the Ladli Behna litigation at 14 and 15, Jhabua and the Fifth Schedule at 244.

**No mnemonics.** The standing rules forbid coaching idiom, and eleven colours are a better memory device than a sentence of initials.

## 9. The gates this chapter must pass

| Gate | Test |
|---|---|
| **arithmetic** | the chapter's own count prints **503 = 395 + 108**, and every page's station counts sum to it |
| **heading fidelity** | every heading in a page is byte identical to the ledger's heading column |
| **no repetition** | every entry's sixth line resolves to a station id that exists, and **no entry restates more than two sentences of that station** |
| **render floor** | the dot map and the seven strips computed at **11 pixels or more** at a 980 display |
| **allowance** | **zero new allowance lines**; the cap stays 93 |
| **self containment** | every abbreviation expanded, every case named in full on first use, every Latin term glossed |
| **state case** | at least **four State facts** across the chapter, each named and dated |
| **register closure** | the **67 Articles** the missing facts register found absent are all printed here, and their register rows close as `printed` |

**That last row is why this chapter matters beyond the reader: it closes most of the 67 Article rows in one place.**

## 10. The research, and there are two items

**R-41, the headings and the two gaps.** Every one of the 503 headings is read against the printed Constitution, and **Articles 315 and 316 are transcribed from print**. A heading that cannot be read stays `to verify` with the date and the entry is not written.

**R-42, the cases.** About 120 cases must be attached to the Article each one reads, each with year and one line holding, each from an opened report. **A case that cannot be opened is not attached.** The 86 case rows in the missing facts register seed this list.

## 11. What this chapter may not do

- **May not become a commentary.** Fifty five words an entry, six lines, and the deep chapters stay the place where an Article is explained.
- **May not invent a heading, a case, an amendment or a date.** Every one comes from the ledger or from an opened source.
- **May not print a case as a case name alone.** A reader with the page and nothing else must be able to say what the case held.
- **May not change another chapter's numbering.**
- **May not carry a picture.** It is a map and a table chapter; the plates are vector plates.

## 12. The round

**R12, after R10 and before R8.** Thirty one stations, about **22,000 words**, **eight plates**, two research items, and the closure of the 67 Article rows. **One round, one commit, one report**, and the report prints the arithmetic: 503 rows, 503 printed, 0 unaccounted.
