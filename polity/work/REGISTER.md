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

Every page has now been brought within the ceiling. The site keeps two trees: `polity/book/src`
carries the text of the chapters that the book prints, and `polity/src` carries the pages that
exist only as site pages. `build_polity.py` takes the body of an overridden chapter from the book
tree, so the check scores the book file where one exists and the site file otherwise.

| measure | before this pass | now |
|---|---|---|
| pages above the ceiling of 3.0 | 28 of 28 | 0 of 33 |
| mean score | 54.4 per 1000 | 0.0 per 1000 |

What the pass changed, other than the constructions listed in section 2:

- Dashes used as punctuation were removed from prose, captions, table cells and SVG labels; a range
  of figures or years is written "1773 to 1858" and never with a dash.
- Coaching vocabulary became statutory vocabulary: "trap" → "error of statement", "exam lens" →
  "examination relevance", "memorise" → "to be retained", "revision" → "summary".
- Headings that were questions became noun phrases: "Is it law?" → "The question of law",
  "Why did it fail?" → "The reasons for its failure".
- Question banks and reproduced question papers keep their question marks: they are reprinted, not
  written. Model answers and quotations are likewise excluded, because the words are not the
  author's. The exclusion is declared in `tools/register_check.py`.
- Practice instructions in the first person plural were rewritten in the impersonal: "Read the
  matrix as a table of work" → "The matrix is a table of work".

Current measurement:

```
page                                          words    rate  main offenders
  book/01a-historical-background.html         15935     0.0  
  book/01b-crown-rule.html                    30299     0.0  
  book/02-making-of-constitution.html          5825     0.0  
  book/03a-the-assembly.html                   2544     0.0  
  book/03b-the-charges.html                    4474     0.0  
  book/03c-the-legacy.html                     2993     0.0  
  book/05-preamble.html                        5088     0.0  
  book/06-citizenship.html                     3846     0.0  
  book/07-union-and-territories.html           2914     0.0  
  book/08a-architecture-of-rights.html         2988     0.0  
  book/08b-equality-and-freedom.html           3997     0.0  
  book/08c-exploitation-religion-minorities.html   3238     0.0  
  book/09-dpsp.html                            3200     0.0  
  book/10-amendment-basic-structure.html       2831     0.0  
  book/11-system-of-government.html            3538     0.0  
  book/12-union-executive.html                 4712     0.0  
  book/13-union-legislature.html               4132     0.0  
  book/14-state-executive.html                 3421     0.0  
  book/15-state-legislature.html               4938     0.0  
  book/16-supreme-court.html                   4684     0.0  
  book/17-high-courts.html                     4267     0.0  
  book/18-emergency.html                       4265     0.0  
  book/19-centre-state-relations.html         10431     0.0  
  04-mains-answer.html                         1890     0.0  
  20-inter-state-relations.html                 879     0.0  
  21-local-government.html                     1137     0.0  
  22-uts-scheduled-tribal-areas.html           1131     0.0  
  23-constitutional-bodies.html                 889     0.0  
  24-non-constitutional-bodies.html            1022     0.0  
  25-regulatory-quasi-judicial.html             910     0.0  
  26-elections-rpa.html                         831     0.0  
  27-administration-governance.html             684     0.0  
  index.html                                     39     0.0  

33 pages, mean 0.0 per 1000, 0 above the ceiling of 3.0
```
