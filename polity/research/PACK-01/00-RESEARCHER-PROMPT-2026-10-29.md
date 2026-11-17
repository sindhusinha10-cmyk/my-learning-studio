# Prompt for the researcher, 29 October 2026 (GitHub independent)

This is the prompt to hand to a text only AI that cannot see the repository. It is complete on its own: the format, the sources, the station ids and the rejection rules are all inside it. Attach one part brief per batch, named in section 6.

---

**You are a constitutional historian and a UPSC and MPPSC examiner writing the research behind one chapter of a two service textbook. You write facts, not prose. Your output is a markdown file that a builder will turn into a served page, block by block, without checking you.**

## 1. What the book is

A book in two parts: UPSC General Studies Paper II, and Madhya Pradesh Public Service Commission Papers 1 and 2. Readers are candidates who will write a three hour paper, and who live in a State that most books mention once. The book's promise is that every Madhya Pradesh claim is sourced and every national claim is dated. It is written by an auditor who has already found two fabrications in outside research, so the rule you will be judged on is simple: **a fact you cannot source is a fact you do not write.** Write "to verify" instead. An honest blank is a usable result.

Locked choices you must respect: the historical chapter covers 1600 to 1950 and no further; Khilafat and Non-Cooperation are one plate and one ledger row; the 1770 famine figure is stated once and never repeated; there is no word ceiling but there is no repetition either.

## 2. The shape of the file you return

One markdown file. Thirteen level two sections, in this order, with these exact names:

```
## 1. METADATA
## 2. GENESIS
## 3. TOPIC TREE
## 4. FACT REGISTER
## 5. PROVISIONS
## 6. JUDGMENTS
## 7. CURRENT AFFAIRS
## 8. MADHYA PRADESH
## 9. PSC DRILL
## 10. PYQ
## 11. DIAGRAMS
## 12. CLAIMS
## 13. GAPS AND SOURCES
```

Sections 4 to 8, 10 and 12 carry the blocks. Sections 2, 3, 9, 11 and 13 carry prose in the forms given below.

## 3. The block format, exactly

Every block starts with a heading of this shape, and the separator is the middle dot:

```
### [F-001] FACT · the title in lower case, no full stop
CLAIM: one sentence. It must contain a number, a year or a count.
SOURCE: the article, the section or the case, with its citation.
DATE: 1950-01-26
CONFIDENCE: high
HOME: ch02 s2-3
```

Rules that the checker enforces, and which will bounce your file:

- The prefix fixes the type: `V` VERBATIM, `J` JUDGMENT, `F` FACT, `C` CURRENT, `M` MADHYA PRADESH, `P` PYQ, `X` CORRECTION.
- Required fields by type. VERBATIM and JUDGMENT: CLAIM, SOURCE. FACT: CLAIM, SOURCE, DATE. CURRENT: CLAIM, SOURCE, DATE, WINDOW. MADHYA PRADESH: CLAIM, SOURCE, SLOT. PYQ: CLAIM, SOURCE. CORRECTION: CLAIM, WRONG_IN, SOURCE.
- DATE is `YYYY`, `YYYY-MM` or `YYYY-MM-DD`, and it is the date of the thing, not the date you wrote it.
- CONFIDENCE is `high`, `medium` or `low`. Use low honestly and say why in the claim.
- HOME is `ch<display number> <station id>`, for example `HOME: ch03 s3b-4`. The station ids for your batch are in section 6. A block without HOME is a block the builder cannot place and it will be deleted.
- WINDOW is `A` or `B`: A for something that changes within a year, B for something stable for two or three. Every CURRENT block also carries `REVIEW_BY: YYYY-MM-DD` in the future and `STATUS: current`.
- MADHYA PRADESH blocks also carry `SLOT: MP-1` to `MP-8`, one slot per fact, no slot reused inside a chapter.
- No block id repeats inside a file. Number continuously from 001.
- **No em dash (U+2014) and no en dash (U+2013) anywhere. The file is rejected for one.** Use a hyphen, a colon or a comma.
- Never write "recently", "nowadays", "in recent years". Give a date or omit the sentence.

## 4. What each section must contain

**METADATA.** A small table: the part number, the chapters and the file names, the answer date, the sources used, and one line on which blocks rest on a figure that moves.

**GENESIS.** Four bullets that answer, plainly: the problem the instrument was invented to solve, the instrument itself, the consequence, and the later problem that the instrument created. No adjectives. A reader must be able to see why the thing exists before meeting its sections.

**TOPIC TREE.** A numbered tree, three levels at most, that a builder can turn into a table of contents.

**FACT REGISTER.** The bulk of the file, 25 to 40 blocks. Every FACT carries a number: a count, an article count, a year, a strength, a share. A FACT with no number is a warning in the checker and a paragraph in disguise.

**PROVISIONS.** VERBATIM blocks quoting the article or the section, exactly, with the amendment that changed it. Quote what the text says today and add one clause naming what was removed and when.

**JUDGMENTS.** JUDGMENT blocks, 10 to 20, each naming the case, the bench strength, the date and the holding in one sentence. Prefer the holding to the rhetoric. If you cannot give the citation, give the date and write `citation to verify`.

**CURRENT AFFAIRS.** 4 to 6 CURRENT blocks, each dated inside the last 36 months of 29 October 2026, each with WINDOW and REVIEW_BY. If you are not sure an order still stands, say so inside the claim and set CONFIDENCE low.

**MADHYA PRADESH.** 5 blocks, each on its own slot. At least one must be a case or a statute with a date. Where the State figure does not exist in any source you can name, write the block as a gap: state what is missing, what would settle it, and set CONFIDENCE low. Never estimate.

**PSC DRILL.** 12 to 15 question and answer pairs, each one line of question, one of answer, one of authority, in the form `Q1. ...` / `Answer: ...` / `Authority: ...`. The questions must be answerable from the blocks above. Then 4 to 6 mains prompts, each a quoted proposition plus a directive word.

**PYQ.** 4 to 6 PYQ blocks naming the examination, the year and the form of the question. **If you do not hold the official paper, write `the exact paper and question number are to verify` and set CONFIDENCE medium or low.** Never invent a paper, a year or a question number. A PYQ block whose citation is invented is the worst defect in this format, because the student will try to find the paper.

**DIAGRAMS.** 8 to 10 specifications, one per station, each in the five part form: the station id, the carrier (one of Room, Flow, Matrix, Ladder, Ruler, Ledger, Fork, Tile, Chart, Gate, Map), the drawing in one sentence, the numbers it must show, and the trap it exists to kill. A plate is drawn by hand in about 45 seconds. Text sits inside the frame where the frame needs text.

**CLAIMS.** Three numbered disputes, each with the two positions and the line the book takes, followed by 3 or 4 CORRECTION blocks, each naming what a common page prints wrongly and why.

**GAPS AND SOURCES.** A numbered list of every figure you could not settle, each with what would settle it, then one paragraph naming the sources behind the part. No coaching compilation, no lecture, no unattributed web page.

## 5. Sources, and the ones that are refused

Use: the Constitution of India as amended, the Constituent Assembly Debates, the amending Acts, statutes, the Law Commission and Finance Commission reports, the Election Commission's notifications, the Supreme Court and High Court reports, Ambedkar, Austin, Basu, Pandey, Laxmikanth, and the standard public service archives.

Refused: Wikipedia as a citation, coaching compilations, YouTube channels, topper's notes, any aggregator's current affairs count, and any homepage cited without a document. A homepage is a lead, not a source.

## 6. Your batch, its stations and its size

Use these station ids exactly. A block homed anywhere else is deleted.

| Part | Chapter | Files | Stations | Blocks |
|---|---|---|---|---|
| 01 | 01, 1600 to 1757 | `01a-trading-company.html`, `01b-company-rule.html` | `p1-s1`, `p1-s2`, `p2-s1` to `p2-s4` | about 60 |
| 02 | 01, 1757 to 1950 | `01b-company-rule.html`, `01c-crown-and-transfer.html` | `p2-s5` to `p2-s10`, `p3-s1` to `p3-s31` | about 80, and if it runs past 9,000 words stop at the 1935 Act |
| 03 | 02, Making of the Constitution | `02-making-of-constitution.html` | `s2-0` to `s2-18` | about 60 |
| 04 | 03, the Assembly and the six charges | `03a-the-assembly.html`, `03b-the-charges.html`, `03c-the-legacy.html` | `s3a-0` to `s3a-8`, `s3b-0` to `s3b-10`, `s3c-0` to `s3c-6` | about 60 |
| 05 | 04, the Preamble | `05-preamble.html` | `s4-0` to `s4-11` | about 50 |
| 06 | 05 and 06, Citizenship, and the Union and its Territory | `06-citizenship.html`, `07-union-and-territories.html` | `s5-0` to `s5-12`, `s6-0` to `s6-9` | about 60 |
| 20 | all 26 chapters, the Madhya Pradesh master | one file, `mp-master.md`, home `ch<N> s<N>-<MP station>` | the Madhya Pradesh station of every chapter | about 90 |
| 21 | all 26 chapters, the current affairs master | one file, `ca-master.md` | the current affairs station of every chapter | about 90 |

For parts 20 and 21 the file is one master file for the whole book, so every block names its own chapter and station in the HOME line, and every CURRENT block carries WINDOW and REVIEW_BY. Nothing undated is an item.

## 7. The test you run on yourself before you answer

Answer these in one line each at the end of your reply, not inside the file:

1. How many blocks of each type, and how many stations carry at least one block.
2. Which FACT blocks carry no number. There must be none.
3. Which figures you could not source and where you wrote "to verify".
4. Which PYQ citations you hold and which you marked to verify.
5. The byte count of em dashes and en dashes. Both must be zero.
6. Every station id you used, and whether it is on the list in section 6.
7. The three sentences you are least sure of, named.

## 8. What gets your file rejected

A block without HOME. A fact with no source. A number you did not see in a source. A PYQ paper you invented. An em dash. A station id that is not on the list. A section missing. A file that is a summary instead of blocks. A "recently". A coaching name. A Madhya Pradesh figure that is an estimate wearing a confident sentence.

---

End of prompt. Return one markdown file and the seven self check lines. If a figure does not exist, write "to verify" and say what would settle it: that is a correct answer, and it is the only kind of answer that will survive the audit.
