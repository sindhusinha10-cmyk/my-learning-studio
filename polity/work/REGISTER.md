# House register

The notes are written in the register of an official report: a Commission's findings, a
Secretariat note, a Law Commission's commentary. The reader is a candidate and an officer,
not a subscriber. Nothing in the text addresses him, persuades him or performs for him.

## 1. The ten rules

1. **Impersonal.** No "you", "we", "let us", "remember", "consider", "notice". Where the
   text has to draw attention, it states the position: "Two points require notice."
2. **No rhetorical pressure.** No questions, no hooks, no one-line paragraphs written for
   effect, no "start with a fact that sounds like a mistake".
3. **No metaphor.** A statute is not a hinge, a seesaw, a leash, a warning label or a
   toothless tiger. Where a figure of speech is doing work, the work is stated in terms of
   offices and powers.
4. **No em dash or en dash as punctuation.** Replace with a comma, a colon, a semicolon, a
   parenthesis, or a new sentence.
5. **No coaching vocabulary.** "Exam lens", "trap", "earns a mark", "memorise", "in 60
   seconds", "self-test" are replaced by "examination relevance", "common errors",
   "recall", "summary".
6. **Statutory vocabulary.** "Enacted", "conferred", "vested", "in force", "with effect
   from", "as amended", "provided that", "the position is". Instruments are cited in full
   at first mention: the Regulating Act, 1773.
7. **Sentences carry one proposition**, averaging eighteen to twenty-five words. Paragraphs
   of three to five sentences carry one theme each, and open with the proposition rather
   than with an anecdote.
8. **Headings are noun phrases.** Background. Provisions. Significance. Deficiencies.
   Amendments. Note. Not "Why it happened", "Where it failed", "A paradox", "One line that
   earns a mark".
9. **Bold marks defined terms and figures**, never an opinion or a punchline.
10. **Captions state what the drawing shows** and, where relevant, the source. They do not
    instruct the reader to notice anything.

## 2. Before and after

| Flavour of the draft | The same content in register |
|---|---|
| "Start with a fact that sounds like a mistake: India was governed for 74 years by a company that went bankrupt." | "For seventy four years from 1765, the government of Bengal was exercised by a chartered trading corporation." |
| "Overnight a trading corporation became a government." | "The grant converted a commercial corporation into a revenue authority, without divesting it of its commercial functions." |
| "It quietly undid the 1773 design." | "The effect was to reverse the arrangement of 1773." |
| "Centralisation had found its instrument: one person, not a committee." | "Authority which had rested in a council of four was transferred to a single office." |
| "If you remember only one pattern from this chapter, remember this..." | "The direction of legislation is consistent: authority moved towards the Centre until 1833 and towards the provinces thereafter." |
| "Why 'dual government' is a warning label. Responsibility was split; accountability was nil." | "Figure 1.2: the dual government of 1765 to 1772. Revenue and the administration of justice were vested in different authorities, and neither was answerable for the districts." |
| "Five traps that cost marks" | "Common errors of statement" |
| "The exam-perfect distinction" | "The distinction between the Acts of 1892, 1909 and 1919" |

## 3. Prohibited constructions

- "not X but Y", "X rather than Y" used as a rhetorical turn, "X, not Y".
- "which is why", "this is why", "that is the whole", "the point is".
- "precisely", "quietly", "neat", "blunt", "stark", "sheer", "outright".
- "sounds like", "looks like", "reads as", "feels".
- "arguably", "of course", "in fact" as filler.
- Every form of the second person, including in captions and list headings.

## 4. What is retained

The facts, the dates, the figures, the section references, the comparisons, the diagrams.
The register changes the manner of statement, not the substance. Where a judgement is
carried over from a source, it is attributed: "The Commission's finding was that...".


## 5. Progress, 25 October 2026

| status | page |
|---|---|
| rewritten to register | 01-historical-background, 02-making-of-constitution |
| outstanding | the remaining twenty six pages |

Measured by `python3 tools/register_check.py`, which counts the constructions named above and reports
them per thousand words. Both rewritten pages now score below 1.0; the rest of the book scores
between 40 and 86, and the mean was 54 before this pass began.

```
page                                          words    rate  main offenders
index.html                                   1074    81.0  em dash 26, second person 4, coaching vocabulary 4
05-preamble.html                             1710    80.7  em dash 38, question in prose 14, second person 7
07-union-and-territories.html                 659    76.6  em dash 18, coaching vocabulary 4, rhetorical link 1
10-amendment-basic-structure.html             765    73.2  em dash 15, question in prose 7, coaching vocabulary 3
04-mains-answer.html                         1894    67.1  em dash 26, second person 20, question in prose 6
06-citizenship.html                           702    64.1  em dash 15, instruction to reader 2, coaching vocabulary 2
19-centre-state-relations.html                665    62.4  em dash 16, filler 2, instruction to reader 1
08-fundamental-rights.html                   1618    61.8  em dash 39, second person 4, coaching vocabulary 2
17-high-courts.html                           597    60.3  em dash 14, coaching vocabulary 2, rhetorical link 1
18-emergency.html                             639    60.3  em dash 13, question in prose 3, coaching vocabulary 2
03-elite-document.html                       2003    60.2  em dash 34, second person 11, question in prose 5
26-elections-rpa.html                         650    59.2  em dash 16, coaching vocabulary 2, filler 1
24-non-constitutional-bodies.html             822    58.4  em dash 12, second person 3, coaching vocabulary 3
23-constitutional-bodies.html                 767    56.7  em dash 17, coaching vocabulary 2, contrast turn 2
13-union-legislature.html                     590    55.9  em dash 8, coaching vocabulary 3, instruction to reader 2
15-state-legislature.html                     617    55.9  em dash 10, rhetorical link 3, coaching vocabulary 2
14-state-executive.html                       824    55.8  em dash 14, question in prose 5, coaching vocabulary 2
21-local-government.html                      948    54.9  em dash 21, coaching vocabulary 2, instruction to reader 1
11-system-of-government.html                  722    54.0  em dash 14, coaching vocabulary 3, contrast turn 2
25-regulatory-quasi-judicial.html             721    51.3  em dash 14, coaching vocabulary 3
09-dpsp.html                                  955    51.3  em dash 19, coaching vocabulary 2, instruction to reader 1
27-administration-governance.html             529    46.3  em dash 9, coaching vocabulary 2, filler 1
22-uts-scheduled-tribal-areas.html            893    45.9  em dash 15, contrast turn 5, coaching vocabulary 2
12-union-executive.html                       984    45.2  em dash 19, coaching vocabulary 2, filler 1
16-supreme-court.html                         758    42.2  em dash 13, coaching vocabulary 2
20-inter-state-relations.html                 713    41.4  em dash 11, coaching vocabulary 2, contrast turn 1
  02-making-of-constitution.html               2423     0.6  question in prose 1
  01-historical-background.html                5995     0.0
28 pages, mean 54.4 per 1000, 26 above the ceiling of 3.0
```
