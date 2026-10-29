# Clarity audit, Chapter 01

The editor's finding of 26 October: the chapter contains passages that cannot be
understood on a first read, and the section on revenue is the example. This audit
confirms it, names the passages, names the five causes, and rewrites a
representative set without losing a single fact.

Measured on the implementor's head `bc1a3c0`, across the three parts, 82,228
words. The machine record is `polity/work/01/31-clarity-scan.csv`, produced by
`polity/audit/prototypes/clarity_scan.py`.

**Verdict: the facts are mostly right and the prose is often written to be
admired rather than used.** The faults are mechanical, they recur, and every one of
them can be repaired without dropping a fact.

---

## 1. The measurement

Two passes. A flag scan for seven mechanical symptoms, then a readability score on
every prose paragraph longer than sixty words.

| | Result |
|---|---|
| Prose paragraphs over 60 words | 189 |
| Median reading ease (Flesch) | 51.6, which is "difficult" |
| Worst paragraph | -17.7, which is unreadable |
| Paragraphs flagged | 155 blocks, of which 42 prose and 1 heading |
| Occurrences of "the chapter" describing itself | 58 |
| Occurrences of "machinery" | 68 |
| Occurrences of "which is the" | 35 |
| Longest single sentence | 70 words |

A Flesch score is not a verdict, and I have not scored on it alone. Every passage
below was read. The score found the candidates; the reading judged them.

---

## 2. The five faults

### A. Inventory sentences, which should be tables

Seven or eight clauses chained with semicolons in one sentence. It is the worst
fault in the chapter and the easiest to fix, because the material is already a
table and is being written as prose.

> **p3-s13.** "Every presence, meanwhile, has a successor in the 1950 text: the
> bicameral province becomes the State Legislative Council under Article 169;
> reserved seats become Articles 330 and 332; the franchise becomes Article 326;
> the Public Service Commissions become Articles 315 to 323; the Federal Court
> becomes the Supreme Court; the Auditor-General becomes the Comptroller and
> Auditor-General under Articles 148 to 151; and the Instrument of Instructions
> becomes the Directive Principles." Reading ease -17.7.

**Rewrite.** A two column table, seven rows: colonial presence, the article that
carries it. One sentence above it: "Seven institutions of the 1935 Act have a
successor in the 1950 text." Every fact survives, and the reader can see the
pattern, which is the point of the paragraph.

> **p3-s25.** "Bottom to top: talk (1861, the budget discussed), ask (1892,
> questions and resolutions), vote (1909 to 1919, elected members in a majority
> nowhere), control (1919 and 1935, ministers on transferred and then provincial
> subjects), money (1935 and 1950, the purse and then the republic)."

**Rewrite.** This is the ladder, and it is the best image in the chapter, written
as a sentence inside a cell. Five rungs on a plate: TALK, ASK, VOTE, CONTROL,
MONEY, each with its year and its one clause.

### B. The chapter talking about itself

Fifty eight occurrences. A candidate cannot use the sentence "the question that
organises the chapter is now answerable"; it tells him about the book, not about
India.

> **p3-s18.** "The question that organises the chapter is now answerable. The
> Constitution of 1950 did not begin from a blank page..."
> **p3-s18.** "This is the single most consequential negative decision in the whole
> document."
> **p3-s2, in a table cell.** "The source records the contemporary verdict, which is
> the examinable point..."

**Rewrite.** Delete the frame and state the thing. "The Constitution of 1950 began
from the Government of India Act 1935, adapted by the Independence Act and operated
for two and a half years by the Assembly." For the second: "Of all the refusals in
the Constitution this one decides what the electorate is: a single roll, Articles
325 and 326." For the third: put the quotation in the prose with its author and
drop "which is the examinable point", because the reader can tell.

### C. Headings that are riddles

Three in the chapter, and the one the editor named is the first.

| Now | Should be |
|---|---|
| Revenue: four streams, one of them invisible | Where the Company's money came from, 1772 |
| C · Output: new machinery, same state | What the Assembly kept, and what it changed |
| D · Two skeletons, to show how the marks are earned | Two model answers, and the marks each earns |

A heading is a signpost, not a subtitle. "One of them invisible" is a hook, and a
hook makes the reader work before he knows what he is reading about. The point
belongs in the first sentence of the section, where it can be explained.

### D. Compound sentences carrying three or four moves

> **p3-s11.** "After the third conference the Government published a White Paper on
> Constitutional Reforms in March 1933, referred it to a Joint Select Committee of
> both Houses of Parliament under the chairmanship of the Marquess of Linlithgow,
> received its report in November 1934, and introduced the Government of India
> Bill, which received royal assent on 2 August 1935." One sentence, 61 words,
> reading ease 14.6.

**Rewrite.** Four dated beats, which is what it is: March 1933, White Paper. April
1933, referred to the Joint Select Committee under Linlithgow. November 1934,
report. 2 August 1935, royal assent.

> **p2-s1.** "Revenue was collected by armed force while a third of the province
> died of famine, the proportion the standard accounts of 1770 give and one that
> the Company's own returns, compiled by collectors paid out of the revenue, put
> lower, and no single authority could be held answerable for either the collection
> or the deaths."

**Rewrite.** Two sentences, and the hedge becomes a fact. "Revenue was collected by
armed force while a third of the province died. The Company's own returns put the
figure lower, and the collectors who compiled them were paid out of the revenue,
so no authority could be held answerable for either the collection or the deaths."

### E. The epigram, and the editorial superlative

> **p2-s1.** "Nobody's, in law. Everybody's, in practice."
> **p2-s1.** "...the Nawab was reduced to a pensioner on a Company stipend, which
> is the honest description of what had been true since 1765."
> **p2-s6.** "That is why the abolition of the Maal Adalat, the revenue court, is a
> constitutional fact and not a housekeeping detail."
> **p3-s24.** "...the clearest evidence that the decolonisation of the Constitution
> was the easy part."

**Rewrite.** Each one is a good point wearing a costume. "No law assigned the
fourth stream to anyone; in practice every servant took it." "The Nawab had been a
pensioner in practice since 1765; the Act made it legal." "Abolishing the Maal
Adalat removed the only court that could ask a collector to justify a demand."
"The republic took seventy five years to replace the codes it inherited; the
Constitution took three."

---

## 3. The register

Eighteen blocks, in reading order, each with its fault letter. This is the work
list, and it is not exhaustive: the scan CSV holds all 155 flagged blocks.

| # | Location | What it is | Fault | The repair |
|---|---|---|---|---|
| 1 | p1-s2, 114w | the charter of 1600 and its terms | D | split at "The grant was of exclusive trade" |
| 2 | p1-s1 | "How the British arrived, in four moves" | C | name the four moves in the heading or use none |
| 3 | p2-s1 | heading "four streams, one of them invisible" | C | "Where the Company's money came from, 1772" |
| 4 | p2-s1 | "Nobody's, in law. Everybody's, in practice." | E | one plain sentence |
| 5 | p2-s1 | "which is the honest description of what had been true since 1765" | E | "the Act made legal what had been true since 1765" |
| 6 | p2-s1 | the famine hedge, 68 words | D | two sentences, the hedge becomes a fact |
| 7 | p2-s6 | "a constitutional fact and not a housekeeping detail" | E | state what the court did |
| 8 | p2-s9 | the Saint Helena paragraph, 139w | D | three sentences, drop the island's dimensions unless examined |
| 9 | p2-s10 | the civil service ladder as prose | A | four row table, 1773, 1833, 1853, 1861 |
| 10 | p3-s2 | "The source records the contemporary verdict, which is the examinable point" | B | quotation, author, full stop |
| 11 | p3-s2 | "C · Output: new machinery, same state" | C | "What the Assembly kept, and what it changed" |
| 12 | p3-s5 | "Four words describe the whole evolution..." | A | five rung ladder plate |
| 13 | p3-s11 | the Linlithgow sentence, 61w | D | four dated beats |
| 14 | p3-s13 | "Every presence, meanwhile, has a successor" | A | seven row two column table |
| 15 | p3-s18 | "The question that organises the chapter is now answerable" | B | delete, open on the Act of 1935 |
| 16 | p3-s18 | "the single most consequential negative decision in the whole document" | B, E | state what the decision does |
| 17 | p3-s23 | the Flag Satyagraha, 205w | D | sheet: table, three beats, 120 words |
| 18 | p3-s25 | "Bottom to top: talk, ask, vote, control, money" | A | the ladder plate, five rungs |

Two more, outside the prose count, because they are the same fault in a table: the
112 word cell in p2-s6 listing the terms of 1784, and the 73 word cell in p3-s2 on
the 1858 Act. Both are lists of terms written as sentences, and both become four
row tables.

---

## 4. Ten rules, for the rewrite

1. **One actor and one action per sentence.** If a sentence has two verbs and two
   subjects, it is two sentences.
2. **Forty five words is the ceiling.** Above that, split, whatever the grammar
   allows.
3. **No semicolon chain of three or more clauses.** That is a table asking to be
   drawn.
4. **A number in the sentence, not a gesture at a number.** "A third of the
   province" and not "a catastrophic mortality".
5. **A heading says what is inside.** No metaphor, no hook, no colon followed by a
   tease.
6. **The chapter does not talk about itself.** At most twice per part, and never as
   an opening sentence.
7. **No epigram.** If a sentence would look good on a poster, it is doing the wrong
   job.
8. **No editorial superlative**: no "single most", no "clearest evidence", no
   "honest description".
9. **"Machinery" is banned in prose.** Sixty eight uses. Name the parts instead:
   the board, the council, the court.
10. **Read it aloud once.** If you have to go back over a sentence, the sentence is
    at fault and not the reader.

---

## 5. What this does not ask for

It does not ask for shorter sections, fewer facts, or simpler history. It asks for
the same facts in sentences a candidate can hold in one pass. The standard repair
is not deletion, it is **tabulation**: nine of the eighteen blocks above are
already a table in disguise.

Two supporting findings, from the same pass. The citation marker `‡` appears inside
running sentences, which breaks the sentence as well as the eye; it belongs at the
end of the sentence or in the margin. And 35 sentences use "which is the" to tack on
a gloss; each one is a full stop that was avoided.

---

## 6. The tests this adds

Added to the acceptance list of the master brief:

22. No prose sentence exceeds 45 words, and no sentence carries a semicolon chain
    of three or more clauses.
23. No heading is a riddle: every heading states what the section contains.
24. "The chapter" describes itself at most twice per part, and never in the first
    sentence of a section.
25. The clarity scan is run before every push, and the count of flagged prose
    blocks does not rise.

The scan is `polity/audit/prototypes/clarity_scan.py`. It writes
`polity/work/01/31-clarity-scan.csv`, and the editor can run it on any branch
without reading this file.
