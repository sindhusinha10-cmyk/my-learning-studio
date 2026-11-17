# VALIDATION 03 · the 28-chapter blueprint at `7881020`

**Date.** 27 October 2026.
**Validated.** `polity/audit/ALL-CHAPTERS-BLUEPRINT-FOR-ARCHITECTURE-AI.md` on `arena/861081c9-mp` at `7881020`, with its companions `ALL-CHAPTERS-COVERAGE-PLAN.md` (123 lines), `all-chapters-book-matrix.csv` (27 rows by 18 book columns) and `CH01-REVIEW-fee670f7.md`.
**Checked against.** The live files on `arena/edcf8c4f-mp` at `45a5243`, and the served navigation in `polity/index.html`.

---

## Verdict

**Approve the structure. Do not send it to the Architecture AI until two things are decided**, because both change what every prompt must say: the two exam chapters cannot be one file each, and the official question papers they are built from are not on the shelf and are not on the acquisition list.

Everything the document claims about itself is true except four numbers. The structure is right, the display-numbering decision is right, and the permitted-claim line at the end ("no chapter beyond 01 to 03 is built or audited by virtue of this document") is the most honest sentence in the file.

---

## 1. What I verified true

| Claim | Check | Result |
|---|---|---|
| 28 chapter blueprints | counted `## Chapter NN (display)` headings | 28 |
| 26 content plus 2 exam | counted the register rows | 26 plus 27, 28 |
| 27 by 18 book matrix | read the CSV | 27 rows, 18 book columns |
| Display = file minus 1 for files 05 to 19 | read `<h2 id>` prefixes and `data-num` in every file | exact: 05 carries s4 and 4, 06 s5 and 5, 13 s12 and 12, 19 s18 and 18 |
| 487 lines | counted | 487. The message says 488 |
| zero dashes | scanned for U+2014 and U+2013 | 0 |
| the blueprint knows the dead cards | read Part 0 item 6 | yes: `28-elite-document.html`, `29-mains-answer.html` and `03-preamble.html` are all named, plus the Archive label on the Preamble |
| the coaching volume is a finding list only | read 1.2 layer 4 and Chapter 27 | yes, and never named in print |
| the permitted claim | read the last line | correct and unusually candid |

The document also catches things I had not written down: the Archive label on the Preamble card, and the fact that Chapter 03 scores 34% only because salient features has no station.

---

## 2. Must fix before the prompts are written

### M1. Chapters 27 and 28 cannot be one file each

Arithmetic, using the blueprint's own sizes:

- Chapter 27: 200 to 250 items. Each item is a printed question, four options, a key, a two to four line explanation, a trap note and a link. That is 110 to 130 words an item. Total **22,000 to 32,000 words**.
- Chapter 28: 120 to 150 questions with a three to five demand decode and a skeleton, plus 50 to 70 full models at 150 and 250 words. Total **30,000 to 40,000 words**.

For scale, the largest page in the book today is `19-centre-state-relations.html` at **11,047 words of prose** and 184 KB. So each exam chapter is two to three times the largest file in the book, in a single HTML page.

That breaks three standing rules at once: no unreadable paragraph, reading time that may lengthen but not collapse, and the page bill by fact density. "Print in sections" does not help, because it is the reading that fails, not the printing.

**Fix.** Split each exam chapter into lettered parts under one display number, which is exactly how 03a to 03c and 08a to 08c already work:

- Chapter 27: `28a-prelims-how-and-method`, `28b-prelims-upsc`, `28c-prelims-mppsc`, `28d-prelims-mocks`, `28e-prelims-ledger`.
- Chapter 28: `29a-mains-method`, `29b-mains-upsc-bank`, `29c-mains-models`, `29d-mains-mppsc`, `29e-mains-ledger`.

Display 27 and 28 stay single chapters. One full question still lives exactly once. File numbers are new, so nothing existing breaks.

### M2. The official papers are not in the acquisition list

Section 1.2 layer 1 says facts are governed by "official UPSC and MPPSC question papers and answer keys". Chapters 27 and 28 are built from nothing else. The acquisition list at the end of 1.2 names five things and **does not include them**:

1. updated English Constitution bare text
2. CAD or Granville Austin
3. one modern India history book
4. one Madhya Pradesh and MPPSC reference book
5. bare Acts for the RPA 1950 and 1951 and the Citizenship Act

The shelf holds exactly one previous-year source, the 530-page Ghatna Chakra compilation, which the blueprint itself bans as a source and will not name in print. So as of today **Chapter 27 cannot be built at all**, and that fact is not written anywhere in a document whose whole purpose is to stop the implementor improvising.

**Fix.** Add "official UPSC Prelims GS-I and Mains GS-II papers with keys, and MPPSC Prelims and Mains papers with keys, all years to be set by the editor" as acquisition item 1, and mark Chapter 27 BLOCKED in Part 2 and Part 3 until it arrives.

### M3. The station mapping is true for 15 files and false for 8

Part 0 item 5 says the offset "conveniently matches the internal station numbering already inside those files", and the briefing prompt tells the Architecture AI it holds "for files 05 to 27". I read every file:

| Files | Station ids found | `data-num` |
|---|---|---|
| 05 to 19 | s4 to s18, in order, display = file minus 1 | present, 4 to 18 |
| **20 to 27** | **none. Zero stations, no `data-num`, no numbering at all** | **absent** |
| 04-mains-answer | semantic ids only: `question`, `decode`, `architecture`, `model`, `why` | absent |

Files 20 to 27 are: inter-state, local government, UTs and tribal areas, constitutional bodies, non-constitutional bodies, regulatory, elections, administration. The blueprint calls them skeletons and plans full rebuilds, which is consistent, but the sentence as written is wrong and the Architecture AI is told to copy it into 28 prompts.

**Fix.** Say it precisely: the mapping holds for files 05 to 19; files 20 to 27 have no station sequence yet, so their new stations begin at the display number (`s19-0` in file 20, up to `s26-0` in file 27). File 04's semantic ids are retired with the migration.

### M4. The acceptance arithmetic is off by one, twice

| Chapter | Probes | Stated | Correct |
|---|---:|---|---|
| 02 | 196 | Absent 0, Thin under 10, Worked at least **186** | with Thin 9 or fewer, Worked is **187 or more** |
| 01 | 241 | Absent 0, Thin under 15, Worked at least **226** | with Thin 14 or fewer, Worked is **227 or more** |

And "Thin under 10" is used as a count in Part 3 and as a percentage in 1.3, where 10% of 196 is 19. The two readings give 177 or 187, not 186. This is the same off-by-one I flagged in the Chapter 02 master prompt, so it is a habit worth killing in the source.

**Fix.** One definition: "Thin at 10 percent or less of probes, rounded down, and Worked equals the remainder."

### M5. Two coverage instruments now give different numbers for the same chapter

The blueprint publishes Laxmikanth named-thing coverage per chapter: Parliament 25%, Supreme Court 23%, Local Government 22%, Administration 10%.

The repository already publishes a different instrument, `polity/COVERAGE.md`, generated by `tools/coverage.py`, and for Parliament (file 13) it reports **Articles 11 of 33, 6%**. Both are called coverage. The implementor will optimise the one in its prompt and be graded on the other.

**Fix.** Name the instrument in the register header and retire the other number, per the house rule that every published count states its instrument version. If `tools/coverage.py` is the acceptance tool, the blueprint's percentages must be relabelled or recomputed with it.

---

## 3. Should fix

1. **The index repair is larger than "index repairs".** The served navigation has 36 cards and already maps every card number to the file number. Under display numbering **23 cards get a new number**, three dead cards must be deleted or repointed, and two cards change content: slot 04 currently reads "Mains Answer Lab" pointing at `04-mains-answer.html` and must become the Preamble at `05-preamble.html`; slot 28 reads "An Elite Document" and must go, because that content is display 03. Put the mapping table in P-1 rather than the phrase "index renumbering".
2. **Chapter 03 has no Madhya Pradesh field.** I checked all 28 blocks: three lack it and 03 is one. Either name the Assembly members from the Central Provinces and Berar after verification, or record a written exemption with the reason. Do not invent them.
3. **22 of 28 blueprints carry no gold checkpoint line**, though 1.6 requires one after the first two or three stations. The Architecture AI is told to take the gold checkpoint from the blueprint, so 22 prompts will arrive without one.
4. **Seventeen chapter blocks are under 1,500 characters, about 200 words.** For the eight chapters with no stations at all, "Keep, complete" is not a station list. The 1.7 depth test says the prompt is unfinished if the implementor must invent a fact list, and for files 20 to 27 that is what "Keep, complete" asks it to do. Chapter 20 and Chapter 24 blocks show the level of detail the rest need.
5. **There is no finish line in editor-checkable units.** The phase plan names chapters but no exit artefact. At 26 chapters and three stations a turn this is over a hundred turns. Add one line per phase: for example, Phase 1 ends with five chapters at audit 75 or above, and the count of closed chapters is the only progress number reported.
6. **Two small ones.** The file is 487 lines, not 488. And "39 pages of links stay alive" should read 36 navigation cards, of which three are already dead, because a reader who checks will find three.

---

## 4. My calls on the five open decisions

You asked for calls, so these are mine, with the reason attached. They are recommendations, not rulings.

1. **Chapter 01 split: do not split now.** Three parts, 43 stations, 204 figures, 85,386 words, and the exam hall is about to move out into Chapters 27 and 28, which shrinks Part 3 by itself. Splitting costs navigation and buys nothing measurable. Revisit only if one station blocks rendering.
2. **Doctrine unblocking: targeted OCR, not full books.** Basu needs about 40 pages, not 513: the philosophy chapter, the Preamble, salient features and the amendment chapter. Of the 248-page copy, 22 pages already survive as OCR in `polity/work/01/ocr/dd-basu-248.txt`. Pandey should not be OCR'd at all: the file is a Hindi constitution text in a legacy font, which OCR will not fix. Acquire a clean English Pandey instead.
3. **Acquisition order, and add the sixth item.** (a) official UPSC and MPPSC papers with keys, which is missing from the list and blocks Chapters 27 and 28 entirely; (b) the Constitution bare text, which blocks the quote layer of every chapter; (c) the Madhya Pradesh and MPPSC book; (d) RPA and Citizenship bare Acts; (e) CAD or Austin; (f) one modern India history book for Chapter 01.
4. **Year spans: accept the recommendation with one condition.** UPSC Prelims 2011 onward is right because CSAT began in 2011 and the paper pattern has been stable since; UPSC Mains 2013 onward is right because GS-II begins there; MPPSC for all years that were **officially keyed**, which is fewer years than "all archived". Print the years covered on the chapter's own face. Hindi only where the official paper is Hindi or differs from the English, not a duplicate bank, or the chapter doubles for no examinable gain.
5. **Galleries: freeze `figures.html` and `scenes.html`** until the panel conversions and Phase 1 close. They are generated, every station edit rewrites them, and one station commit already carried a 1,425 line diff there. Rebuild once, at the end.

---

## 5. What to send back to the planner

```
Blueprint 7881020 validated against the live tree at 45a5243. The structure is approved: 28 chapters,
display = file minus 1 for files 05 to 19 verified in every file, 27 by 18 matrix confirmed, zero
dashes, and the permitted-claim line is right. Two things must be decided before the Architecture AI
starts, and four numbers corrected.

MUST FIX
1. Chapters 27 and 28 cannot be one file each. Your own sizes give 22,000 to 32,000 words for the
   Prelims bank and 30,000 to 40,000 for the Mains lab. The largest page in the book is 11,047 words
   of prose. Split each into lettered parts under one display number, exactly as 03a to 03c and 08a
   to 08c already work: 28a to 28e and 29a to 29e. Display 27 and 28 stay single chapters, and every
   full question still lives once.
2. Official UPSC and MPPSC papers with keys are not on your acquisition list, and Chapters 27 and 28
   are built from nothing else. The shelf has one previous-year book, which you ban as a source. Add
   them as acquisition item 1 and mark Chapter 27 BLOCKED until they arrive.
3. The station mapping is true for files 05 to 19 and false for files 20 to 27, which carry no station
   ids and no data-num at all. Change "for files 05 to 27" to: files 05 to 19 carry s4 to s18; files
   20 to 27 begin at the display number, s19-0 in file 20 up to s26-0 in file 27; file 04's semantic
   ids are retired with the migration.
4. Acceptance arithmetic, corrected twice. 196 probes with Absent 0 and Thin at 9 or fewer leaves 187
   Worked, not 186. 241 probes with Thin at 14 or fewer leaves 227, not 226. And define Thin once:
   at 10 percent of probes or less, rounded down.
5. Two coverage instruments now disagree. Your register says Parliament 25 percent; the repository's
   COVERAGE.md, generated by tools/coverage.py, says Articles 11 of 33 for the same chapter. Name the
   acceptance instrument and retire the other number.

SHOULD FIX
6. The index repair is 23 renumbered cards, three dead cards and two content swaps, not the phrase
   "index repairs". Slot 04 must become the Preamble at 05-preamble.html; slot 28, "An Elite
   Document", must be deleted because that content is display 03. Put the mapping in P-1.
7. Chapter 03 has no Madhya Pradesh field, and 22 of 28 blueprints have no gold checkpoint line, which
   1.6 requires. Both will be copied into the prompts.
8. Seventeen chapter blocks are about 200 words. For files 20 to 27, "Keep, complete" is not a
   station list. Use the Chapter 20 and Chapter 24 blocks as the standard.
9. Add a phase exit in editor-checkable units: five chapters at audit 75 or above closes Phase 1, and
   the count of closed chapters is the only progress number reported.

MY CALLS ON YOUR FIVE
1. Chapter 01: do not split. The exam hall leaves for Chapters 27 and 28 and shrinks Part 3 anyway.
2. OCR: targeted only. About 40 Basu pages, not 513. Do not OCR Pandey: the file is Hindi in a legacy
   font and OCR will not fix it. Acquire a clean English Pandey.
3. Order: official papers and keys first, then the Constitution bare text, then the Madhya Pradesh
   book, then the bare Acts, then CAD or Austin, then the history book.
4. Year spans: Prelims 2011 on, Mains 2013 on, MPPSC only officially keyed years, and print the years
   covered. Hindi only where the official paper is Hindi or differs, not a duplicated bank.
5. Freeze figures.html and scenes.html until Phase 1 closes. One station commit already moved 1,425
   lines there.
```
